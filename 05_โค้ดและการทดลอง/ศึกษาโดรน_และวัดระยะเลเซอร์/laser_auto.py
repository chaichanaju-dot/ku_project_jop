"""laser_auto.py — อัตโนมัติ: ภาพที่มีเลเซอร์ 4 จุด -> สเกล มม./พิกเซล -> วัดรอย -> แบบวาด + รายงาน

ใช้ (ต้องมี numpy, opencv-python, scipy, scikit-image):
  python laser_auto.py ภาพเดียว.jpg                 # ภาพเดียวที่เห็นเลเซอร์ครบ 4 จุด (หาจุดด้วยสี)
  python laser_auto.py f1.jpg f2.jpg f3.jpg f4.jpg  # 4 ภาพ กล้องนิ่ง เลเซอร์ทีละจุด (หาจุดจากความต่างของภาพ ไม่ขึ้นกับสี)
  python laser_auto.py --selftest                   # ทดสอบกับภาพสังเคราะห์ที่รู้คำตอบ

ตัวเลือก: --d-in 2.5 (ค่าตั้งต้น) หรือ --d-mm 63.5 · --color red|green|auto · --crop 0.108,0.765 (ตัดเศษส่วนความสูง
ทิ้งแถบ UI ของสกรีนช็อต) · --mask M.png (หน้ากากรอยจากที่อื่น เช่น SAM ขาว=รอย ขนาดเท่าภาพ) · --dark-frac 0.85 ·
--pxmm 10 · --out โฟลเดอร์ (ค่าตั้งต้น laser_auto_out)

ผลลัพธ์ในโฟลเดอร์ --out: report.html (ไฟล์เดียว เปิดในเบราว์เซอร์ มีแบบวาด SVG ภาษาไทย) · result.json · report.md · annotated.png · rectified.png

ข้อสมมติสำคัญ (ถ้าไม่จริง ตัวเลขผิด): (1) จุดเลเซอร์ทั้ง 4 อยู่บนระนาบเดียวกับรอย (2) 4 จุดเป็นมุมของสี่เหลี่ยมจัตุรัสด้าน d จริง
(ลำแสงขนานกัน) (3) ผิวเรียบ ไม่โค้ง · เกณฑ์ธง (ด้านต่างกัน >10% ฯลฯ) เป็นค่าที่ตั้งเอง ไม่ใช่มาตรฐาน
ความกว้างรอย <3 พิกเซลในภาพเดิม = ธง "วัดไม่น่าเชื่อถือ" (ตามเกณฑ์ที่เล่มใช้ — Liu et al. 2020)
"""
import argparse
import itertools
import json
import math
import os
import sys

import cv2
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from skimage.morphology import skeletonize

INCH = 25.4
# สีเลเซอร์เป็น HSV ของ OpenCV (H 0–180) · แดงวนข้าม 180->0 จึงมี 2 ช่วง (laser_scale.py รับช่วงเดียว จึงใช้กับแดงไม่ได้)
COLORS = {
    "red": [((0, 100, 150), (10, 255, 255)), ((165, 100, 150), (180, 255, 255))],
    "green": [((35, 80, 200), (85, 255, 255))],
}
SIDE_SPREAD_WARN = 0.10     # ด้านสี่เหลี่ยมต่างกัน >10% ของค่าเฉลี่ย = ธง (ตั้งเอง)
MIN_WIDTH_PX = 3.0          # <3 พิกเซลในภาพเดิม = วัดไม่น่าเชื่อถือ


def imread(p):
    im = cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)
    if im is None:
        raise SystemExit(f"อ่านภาพไม่ได้: {p}")
    return im


def imwrite(p, im):
    cv2.imencode(os.path.splitext(p)[1] or ".png", im)[1].tofile(p)


# ============ 1) จุดเลเซอร์ ============

def order_pts(pts):
    """เรียงตามเข็มนาฬิกาบนจอ เริ่มที่จุดค่อนบนซ้ายสุด (ทนการหมุนภาพ)"""
    pts = np.asarray(pts, np.float32)
    c = pts.mean(0)
    pts = pts[np.argsort(np.arctan2(pts[:, 1] - c[1], pts[:, 0] - c[0]))]
    return np.roll(pts, -int(np.argmin(pts.sum(1))), axis=0)


def quad_qc(P):
    sides = [float(np.linalg.norm(P[(i + 1) % 4] - P[i])) for i in range(4)]
    cr = []
    for i in range(4):
        a, b, c = P[i], P[(i + 1) % 4], P[(i + 2) % 4]
        cr.append((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]))
    convex = all(x > 0 for x in cr) or all(x < 0 for x in cr)
    ang = []
    for i in range(4):
        v1, v2 = P[i - 1] - P[i], P[(i + 1) % 4] - P[i]
        ang.append(math.degrees(math.acos(max(-1, min(1, float(v1 @ v2) / (np.linalg.norm(v1) * np.linalg.norm(v2) + 1e-9))))))
    spread = (max(sides) - min(sides)) / (np.mean(sides) + 1e-9)
    return {"sides": sides, "diag": [float(np.linalg.norm(P[2] - P[0])), float(np.linalg.norm(P[3] - P[1]))],
            "angles": ang, "convex": bool(convex), "spread": float(spread),
            "squareness": float(spread + np.mean([abs(a - 90) for a in ang]) / 90)}


def refine_core(img, c, r):
    """จุดกลางแกนสว่างของจุดเลเซอร์ (ทุกช่องสีสว่าง) ภายในรัศมี r รอบ c — แสงฟุ้งแดงไม่สมมาตร จึงไม่ใช้ศูนย์กลางของกลุ่มสี"""
    h, w = img.shape[:2]
    x0, x1, y0, y1 = max(int(c[0] - r), 0), min(int(c[0] + r) + 1, w), max(int(c[1] - r), 0), min(int(c[1] + r) + 1, h)
    sub = img[y0:y1, x0:x1].min(axis=2).astype(np.float32)
    yy, xx = np.mgrid[y0:y1, x0:x1]
    near = (xx - c[0]) ** 2 + (yy - c[1]) ** 2 <= r * r
    mx = sub[near].max()
    sel = near & (sub >= mx - 15)
    wt = sub[sel] - (mx - 15) + 1
    return np.array([(xx[sel] * wt).sum() / wt.sum(), (yy[sel] * wt).sum() / wt.sum()], np.float32)


def find_dots_color(img, color="auto", min_area=30):
    """ภาพเดียว: หา 4 จุดจากสี · คืน (P เรียงแล้ว, ชื่อสีที่ใช้) หรือ (None, None)"""
    best = None
    for col in ([color] if color != "auto" else ["red", "green"]):
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        m = np.zeros(img.shape[:2], np.uint8)
        for lo, hi in COLORS[col]:
            m |= cv2.inRange(hsv, lo, hi)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        n, _, st, cen = cv2.connectedComponentsWithStats(m)
        blobs = sorted([(int(st[i, 4]), cen[i]) for i in range(1, n) if st[i, 4] >= min_area], key=lambda b: -b[0])[:8]
        if len(blobs) < 4:
            continue
        cands = []
        for comb in itertools.combinations(range(len(blobs)), 4):
            P = order_pts([blobs[i][1] for i in comb])
            q = quad_qc(P)
            areas = [blobs[i][0] for i in comb]
            if q["convex"]:
                cands.append((q["squareness"] + 0.1 * math.log(max(areas) / min(areas)), comb))
        if not cands:
            continue
        score, comb = min(cands)
        if best is None or score < best[0]:
            best = (score, col, [blobs[i] for i in comb])
    if best is None:
        return None, None
    _, col, bl = best
    pts = [refine_core(img, c, float(np.clip(0.5 * math.sqrt(a / math.pi), 12, 60))) for a, c in bl]
    return order_pts(pts), col


def dots_from_frames(frames):
    """4 ภาพ กล้องนิ่ง เลเซอร์ทีละจุด: พื้นหลัง = median (จุดอยู่คนละที่จึงหายไป) แล้วหาจุดจากส่วนต่างของแต่ละภาพ (ไม่ขึ้นกับสี)"""
    h, w = frames[0].shape[:2]
    assert all(f.shape[:2] == (h, w) for f in frames), "ขนาดภาพไม่เท่ากัน"
    g = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32) for f in frames]
    win = cv2.createHanningWindow((w, h), cv2.CV_32F)
    aligned, shifts = [frames[0]], [(0.0, 0.0)]
    for gi, f in zip(g[1:], frames[1:]):
        (dx, dy), _ = cv2.phaseCorrelate(g[0], gi, win)
        if abs(dx) > 0.5 or abs(dy) > 0.5:
            f = cv2.warpAffine(f, np.float32([[1, 0, -dx], [0, 1, -dy]]), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        aligned.append(f)
        shifts.append((float(dx), float(dy)))
    bg = np.median(np.stack(aligned).astype(np.float32), axis=0)
    pts = []
    for a in aligned:
        sm = cv2.GaussianBlur((a.astype(np.float32) - bg).max(axis=2), (0, 0), 25)
        cy, cx = np.unravel_index(np.argmax(sm), sm.shape)
        pts.append(refine_core(a, (cx, cy), 45))
    return order_pts(pts), bg.astype(np.uint8), shifts


# ============ 2) เรขาคณิต ============

def make_homography(P, d_mm, pxmm, margin_mm):
    m, s = margin_mm * pxmm, d_mm * pxmm
    H = cv2.getPerspectiveTransform(P.astype(np.float32), np.float32([[m, m], [m + s, m], [m + s, m + s], [m, m + s]]))
    return H, int(2 * m + s)


def local_scale(H, pt, pxmm):
    """สเกลเฉพาะที่ (มม./px ในภาพเดิม) ที่จุด pt = √|det J| ของการแปลงภาพ->ระนาบมม."""
    def tomm(p):
        v = H @ np.array([p[0], p[1], 1.0])
        return v[:2] / v[2] / pxmm
    e = 1.0
    jx = (tomm((pt[0] + e, pt[1])) - tomm((pt[0] - e, pt[1]))) / (2 * e)
    jy = (tomm((pt[0], pt[1] + e)) - tomm((pt[0], pt[1] - e))) / (2 * e)
    return float(math.sqrt(abs(jx[0] * jy[1] - jx[1] * jy[0])))


def diag_center(P):
    """จุดตัดของเส้นทแยง P0–P2 กับ P1–P3"""
    a, b, c, d = P[0], P[2], P[1], P[3]
    A = np.array([[b[0] - a[0], c[0] - d[0]], [b[1] - a[1], c[1] - d[1]]], np.float64)
    t = np.linalg.solve(A, np.array([c[0] - a[0], c[1] - a[1]], np.float64))
    return a + t[0] * (b - a)


# ============ 3) รอย ============

def segment_mark(img, P, dark_frac=0.85, ext_mask=None):
    """รอย = พิกเซลเข้มกว่า dark_frac x มัธยฐานพื้นในสี่เหลี่ยม (หรือใช้หน้ากากจากภายนอก) แล้วเอาก้อนใหญ่สุด"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    inside = np.zeros(gray.shape, np.uint8)
    cv2.fillConvexPoly(inside, P.astype(np.int32), 1)
    if ext_mask is not None:
        m = (ext_mask > 0) & inside.astype(bool)
    else:
        med = float(np.median(gray[inside > 0]))
        m = (gray < dark_frac * med) & inside.astype(bool)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    if n < 2:
        return None, None, False
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    mask = (lab == k).astype(np.uint8)
    core = cv2.erode(inside, np.ones((7, 7), np.uint8))
    touches = bool(((mask > 0) & (core == 0)).any())          # รอยชนขอบสี่เหลี่ยม = อาจถูกตัด
    return mask, cen[k], touches


def measure_mask(mrect, pxmm):
    """วัดในระนาบมม.: ความยาวตามเส้นกลาง (ทางยาวสุดบน skeleton) · ความกว้างตามเส้นกลาง · พื้นที่ · กรอบเล็กสุด"""
    ys, xs = np.nonzero(skeletonize(mrect.astype(bool)))
    if len(xs) < 2:
        return None
    idx = {(x, y): i for i, (x, y) in enumerate(zip(xs.tolist(), ys.tolist()))}
    ri, ci, wt = [], [], []
    for (x, y), i in idx.items():
        for dx, dy in ((1, 0), (0, 1), (1, 1), (1, -1)):
            j = idx.get((x + dx, y + dy))
            if j is not None:
                ri += [i, j]; ci += [j, i]; wt += [math.hypot(dx, dy)] * 2
    G = coo_matrix((wt, (ri, ci)), shape=(len(idx),) * 2).tocsr()
    d0 = dijkstra(G, indices=0)
    a = int(np.argmax(np.where(np.isinf(d0), -1, d0)))
    da, pred = dijkstra(G, indices=a, return_predecessors=True)
    b = int(np.argmax(np.where(np.isinf(da), -1, da)))
    path, k = [], b
    while k >= 0:
        path.append(k)
        k = int(pred[k])
    keys = list(idx.keys())
    path_xy = np.array([keys[i] for i in path[::-1]], np.float32)
    dist = cv2.distanceTransform(mrect, cv2.DIST_L2, 5)
    wpath = np.array([2 * dist[int(y), int(x)] - 1 for x, y in path_xy]) / pxmm   # กว้าง = 2*dist-1 (ดู crack_scale.crack_width_px)
    # ความยาว = เส้นกลางที่ทำให้เรียบ (ตัดอคติโซ่พิกเซล) + ระยะถึงขอบที่ปลายทั้งสอง (โครงกระดูกหดจากปลาย) = ปลายถึงปลาย — ตรงกับ laser_measure.html
    sm = np.array([path_xy[max(0, i - 4):i + 5].mean(axis=0) for i in range(len(path_xy))])
    sm[0], sm[-1] = path_xy[0], path_xy[-1]
    len_skel = float(np.hypot(*np.diff(sm, axis=0).T).sum()) / pxmm
    r_end = [max(0.0, float(dist[int(y), int(x)]) - 0.5) for x, y in (path_xy[0], path_xy[-1])]
    ext = sum(r_end) / pxmm
    length = len_skel + ext
    area = float(mrect.sum()) / pxmm ** 2
    rc = cv2.minAreaRect(np.column_stack(np.nonzero(mrect)[::-1]).astype(np.float32))
    cy, cx = np.mean(np.nonzero(mrect), axis=1)
    return {"length_mm": length, "length_centerline_mm": len_skel, "length_end_extension_mm": ext, "area_mm2": area, "w_median_mm": float(np.median(wpath)),
            "w_p95_mm": float(np.percentile(wpath, 95)), "w_max_mm": float(wpath.max()),
            "w_mean_mm": area / length if length > 0 else None,
            "box_long_mm": max(rc[1]) / pxmm, "box_short_mm": min(rc[1]) / pxmm, "rect": rc,
            "centroid_plane_px": (float(cx), float(cy)), "path_xy": path_xy, "kmax": int(np.argmax(wpath))}


# ============ 4) แบบวาด + รายงาน ============

def draw_annotated(mrect, mk, d_mm, pxmm, margin_mm, out_path):
    m, s = margin_mm * pxmm, d_mm * pxmm
    ys, xs = np.nonzero(mrect)
    pad = 8 * pxmm
    x0, x1 = int(max(min(m, xs.min()) - pad, 0)), int(min(max(m + s, xs.max()) + pad, mrect.shape[1]))
    y0, y1 = int(max(min(m, ys.min()) - pad, 0)), int(min(max(m + s, ys.max()) + pad, mrect.shape[0]))
    OX, OY, LEG = 60, 110, 330
    cw, ch = x1 - x0, y1 - y0
    cv = np.full((ch + OY + 50, cw + OX + LEG, 3), 255, np.uint8)
    T = lambda p: (int(round(p[0] - x0 + OX)), int(round(p[1] - y0 + OY)))
    for mm in range(-60, int(d_mm) + 61, 10):                                  # กริด 10 มม.
        gx, gy = T((m + mm * pxmm, 0))[0], T((0, m + mm * pxmm))[1]
        if OX <= gx <= OX + cw: cv2.line(cv, (gx, OY), (gx, OY + ch), (235, 235, 235), 1)
        if OY <= gy <= OY + ch: cv2.line(cv, (OX, gy), (OX + cw, gy), (235, 235, 235), 1)
    cv2.rectangle(cv, (OX, OY), (OX + cw, OY + ch), (200, 200, 200), 1)
    sq = [T((m, m)), T((m + s, m)), T((m + s, m + s)), T((m, m + s))]
    for i in range(4):                                                         # สี่เหลี่ยม d (เส้นประ)
        a_, b_ = np.array(sq[i], float), np.array(sq[(i + 1) % 4], float)
        L = int(np.linalg.norm(b_ - a_))
        for t in range(0, L, 28):
            cv2.line(cv, tuple((a_ + (b_ - a_) * t / L).astype(int)), tuple((a_ + (b_ - a_) * min(t + 14, L) / L).astype(int)), (90, 90, 90), 2, cv2.LINE_AA)
    cs, _ = cv2.findContours(mrect, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    sh = [c + np.array([[-x0 + OX, -y0 + OY]]) for c in cs]
    cv2.fillPoly(cv, sh, (150, 90, 40)); cv2.polylines(cv, sh, True, (90, 50, 20), 2, cv2.LINE_AA)
    bx = cv2.boxPoints(mk["rect"])
    for i in range(4):
        a_, b_ = bx[i], bx[(i + 1) % 4]
        L = int(np.hypot(*(b_ - a_)))
        for t in range(0, max(L, 1), 24):
            cv2.line(cv, T(a_ + (b_ - a_) * t / max(L, 1)), T(a_ + (b_ - a_) * min(t + 12, L) / max(L, 1)), (120, 120, 120), 2, cv2.LINE_AA)
    pth = mk["path_xy"]
    k = 15
    sm = np.column_stack([np.convolve(np.pad(pth[:, i], k // 2, mode="edge"), np.ones(k) / k, mode="valid") for i in (0, 1)]) if len(pth) > k else pth
    sm[0], sm[-1] = pth[0], pth[-1]
    cv2.polylines(cv, [np.array([T(p) for p in sm], np.int32)], False, (0, 140, 255), 3, cv2.LINE_AA)
    cm = T(pth[mk["kmax"]])
    cv2.circle(cv, cm, max(int(round(mk["w_max_mm"] * pxmm / 2)), 2), (0, 215, 255), 2, cv2.LINE_AA)
    for q in sq:
        cv2.circle(cv, q, 9, (60, 60, 230), -1, cv2.LINE_AA)
    sx, sy = OX + 20, OY + ch - 24                                             # สเกลบาร์ 10 มม.
    cv2.line(cv, (sx, sy), (sx + int(10 * pxmm), sy), (0, 0, 0), 3)
    P_ = lambda t, xy, sc=0.6, c=(20, 20, 20), th=1: cv2.putText(cv, t, xy, cv2.FONT_HERSHEY_SIMPLEX, sc, c, th, cv2.LINE_AA)
    P_("10 mm", (sx + int(10 * pxmm) + 8, sy + 6))
    P_(f"Laser square {d_mm / INCH:.2f} in = {d_mm:.1f} mm", (OX, 42), 0.8, (20, 20, 20), 2)
    P_("Measured from image (scale from the 4 laser dots). Not checked against a ruler.", (OX, 76), 0.5, (90, 90, 90))
    rows = [((0, 140, 255), "Length along curve", f"{mk['length_mm']:.1f} mm  ({mk['length_mm'] / INCH:.2f} in)"),
            ((120, 120, 120), "Bounding box", f"{mk['box_long_mm']:.1f} x {mk['box_short_mm']:.1f} mm"),
            ((0, 215, 255), "Max width (circle)", f"{mk['w_max_mm']:.1f} mm  ({mk['w_max_mm'] / INCH:.2f} in)"),
            ((150, 90, 40), "Width P95 along curve", f"{mk['w_p95_mm']:.1f} mm  ({mk['w_p95_mm'] / INCH:.2f} in)"),
            ((200, 160, 90), "Mean width (area/length)", f"{mk['w_mean_mm']:.1f} mm  ({mk['w_mean_mm'] / INCH:.2f} in)"),
            ((90, 90, 90), "Area", f"{mk['area_mm2']:.0f} mm2")]
    lx, y = OX + cw + 24, OY + 20
    for col, name, val in rows:
        cv2.rectangle(cv, (lx, y - 14), (lx + 16, y + 2), col, -1)
        P_(name, (lx + 26, y), 0.5, (70, 70, 70)); P_(val, (lx + 26, y + 26), 0.62, (10, 10, 10), 2)
        y += 66
    imwrite(out_path, cv)


def fmt_report(res):
    sc, q, mk, fl = res["scale"], res["quad"], res.get("mark"), res["flags"]
    L = ["# รายงานวัดจากเลเซอร์ 4 จุด (อัตโนมัติ)", "",
         f"- ภาพเข้า: {', '.join(res['inputs'])} · โหมด: {res['mode']}" + (f" · สีเลเซอร์ที่หาเจอ: {res['color']}" if res.get("color") else ""),
         f"- ระยะจริงระหว่างจุด d = {res['d_mm']:.2f} มม. ({res['d_mm'] / INCH:.2f} นิ้ว) — ค่าที่ผู้ใช้ป้อน ไม่ได้วัดโดยโปรแกรม", "",
         "## จุดเลเซอร์ (พิกเซลในภาพที่ใช้)", ""]
    for n, p in zip(["บนซ้าย", "บนขวา", "ล่างขวา", "ล่างซ้าย"], res["dots"]):
        L.append(f"- {n}: ({p[0]:.1f}, {p[1]:.1f})")
    L += ["", "## สเกล", "", f"- ด้านในภาพ (px): " + " / ".join(f"{x:.1f}" for x in q["sides"]) + f" · ต่างกัน {100 * q['spread']:.1f}% ของค่าเฉลี่ย",
          "- สเกลต่อด้าน (มม./px): " + " / ".join(f"{res['d_mm'] / x:.4f}" for x in q["sides"]),
          f"- **สเกลที่กึ่งกลางสี่เหลี่ยม (หลังโฮโมกราฟี): {sc['center']:.4f} มม./px** · ที่มุม: " + " / ".join(f"{x:.4f}" for x in sc["corners"]),
          f"- ค่าเฉลี่ย 4 ด้านแบบง่าย: {sc['mean_sides']:.4f} มม./px"]
    L += ["", "## รอย", ""]
    if mk is None:
        L.append("- **ไม่พบรอยในสี่เหลี่ยม**")
    else:
        L += [f"- ยาวตามแนวโค้ง **{mk['length_mm']:.1f} มม.** ({mk['length_mm'] / INCH:.2f} นิ้ว) · กรอบครอบ {mk['box_long_mm']:.1f} × {mk['box_short_mm']:.1f} มม.",
              f"- ความกว้างตามเส้นกลาง: **เปอร์เซ็นไทล์ 95 = {mk['w_p95_mm']:.1f} มม.** (สถิติที่เล่มใช้) · สูงสุด {mk['w_max_mm']:.1f} มม. · เฉลี่ยทั้งรอย (พื้นที่÷ยาว) {mk['w_mean_mm']:.1f} มม. · มัธยฐาน {mk['w_median_mm']:.1f} มม. (ไม่เสถียรถ้ารอยเรียวที่ปลาย ไม่ควรใช้เป็นค่าหลัก)",
              f"- พื้นที่ {mk['area_mm2']:.0f} มม.² · ศูนย์กลางห่างกึ่งกลางสี่เหลี่ยม: ขวา {mk['offset_x_mm']:+.1f} ลง {mk['offset_y_mm']:+.1f} มม.",
              f"- ความกว้าง P95 ในภาพเดิม ≈ {mk['w_p95_px']:.1f} พิกเซล (เกณฑ์วัดได้ ≥ {MIN_WIDTH_PX:g})"]
    L += ["", "## ธง/คำเตือน", ""] + ([f"- ⚠ {x}" for x in fl] or ["- ไม่มี"])
    L += ["", "## ข้อสมมติ", "", "- จุดเลเซอร์ 4 จุดและรอยอยู่บนระนาบเดียวกัน ผิวไม่โค้ง · 4 จุดเป็นมุมของสี่เหลี่ยมจัตุรัสด้าน d จริง (ลำแสงขนาน)",
          "- ตัวเลขนี้ยังไม่เทียบกับไม้บรรทัด/ค่าจริง · เกณฑ์ธงเป็นค่าที่ตั้งเอง ไม่ใช่มาตรฐาน"]
    return "\n".join(L) + "\n"


def html_report(res, mk, mrect, d_mm, pxmm, margin, rect_img):
    """รายงาน HTML ไฟล์เดียว (ฝังภาพ) · แบบวาดเป็น SVG หน่วยมม. ข้อความไทยวางวรรณยุกต์ถูกโดยเบราว์เซอร์"""
    import base64
    import html as H
    e = H.escape
    mmv = lambda v: v / pxmm - margin                   # พิกเซลระนาบ -> มม. จากมุมบนซ้ายของสี่เหลี่ยม
    P = lambda a: f"{mmv(a[0]):.2f},{mmv(a[1]):.2f}"
    ys, xs = np.nonzero(mrect)
    pad = 8.0
    x0, x1 = min(0.0, mmv(xs.min())) - pad, max(d_mm, mmv(xs.max())) + pad
    y0, y1 = min(0.0, mmv(ys.min())) - pad, max(d_mm, mmv(ys.max())) + pad
    cs, _ = cv2.findContours(mrect, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    blob = " ".join("M" + " L".join(P(q[0]) for q in cv2.approxPolyDP(c, 1.5, True)) + "Z" for c in cs)
    pth = mk["path_xy"]
    k = 15
    sm = np.column_stack([np.convolve(np.pad(pth[:, i], k // 2, mode="edge"), np.ones(k) / k, mode="valid") for i in (0, 1)]) if len(pth) > k else pth.copy()
    sm[0], sm[-1] = pth[0], pth[-1]
    center = " ".join(P(q) for q in sm)
    box = " ".join(P(q) for q in cv2.boxPoints(mk["rect"]))
    cx, cy = (mmv(pth[mk["kmax"]][0]), mmv(pth[mk["kmax"]][1]))
    grid = "".join(f'<line x1="{g}" y1="{y0:.1f}" x2="{g}" y2="{y1:.1f}"/>' for g in range(int(math.floor(x0 / 10)) * 10, int(x1) + 1, 10)) + \
           "".join(f'<line x1="{x0:.1f}" y1="{g}" x2="{x1:.1f}" y2="{g}"/>' for g in range(int(math.floor(y0 / 10)) * 10, int(y1) + 1, 10))
    dots = "".join(f'<circle cx="{a}" cy="{b}" r="1.3" class="dot"/>' for a, b in [(0, 0), (d_mm, 0), (d_mm, d_mm), (0, d_mm)])
    sx, sy = x0 + 4, y1 - 4
    svg = (f'<svg viewBox="{x0:.1f} {y0:.1f} {x1 - x0:.1f} {y1 - y0:.1f}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="แบบวาดรอยพร้อมขนาด">'
           f'<g class="grid">{grid}</g>'
           f'<rect x="0" y="0" width="{d_mm}" height="{d_mm}" class="sq"/>'
           f'<path d="{blob}" class="mark"/><polygon points="{box}" class="bbox"/>'
           f'<polyline points="{center}" class="cl"/><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{mk["w_max_mm"] / 2:.2f}" class="wmax"/>{dots}'
           f'<text x="{d_mm / 2:.1f}" y="-2.5" text-anchor="middle" class="t">{d_mm / INCH:.2f} นิ้ว = {d_mm:.1f} มม.</text>'
           f'<line x1="{sx}" y1="{sy}" x2="{sx + 10}" y2="{sy}" class="bar"/><text x="{sx + 12}" y="{sy + 1.1}" class="t">10 มม.</text></svg>')
    sc, q = res["scale"], res["quad"]
    inch = lambda v: f"{v / INCH:.2f}"
    cards = [("ยาวตามแนวโค้ง", mk["length_mm"], "cl"), ("กว้าง P95 (ค่าหลัก)", mk["w_p95_mm"], "mk"), ("กว้างสูงสุด", mk["w_max_mm"], "wm"),
             ("กว้างเฉลี่ย (พื้นที่ ÷ ยาว)", mk["w_mean_mm"], "mn")]
    card_html = "".join(f'<div class="card {c}"><div class="k">{n}</div><div class="v">{v:.1f} <small>มม.</small></div><div class="i">{inch(v)} นิ้ว</div></div>' for n, v, c in cards)
    card_html += f'<div class="card ar"><div class="k">พื้นที่</div><div class="v">{mk["area_mm2"]:.0f} <small>มม.²</small></div><div class="i">{mk["area_mm2"] / INCH ** 2:.2f} นิ้ว²</div></div>'
    sides = "".join(f"<tr><td>{n}</td><td>{x:.1f}</td><td>{d_mm / x:.4f}</td></tr>" for n, x in zip(["บน", "ขวา", "ล่าง", "ซ้าย"], q["sides"]))
    dot_rows = "".join(f"<tr><td>{n}</td><td>{p[0]:.1f}</td><td>{p[1]:.1f}</td></tr>" for n, p in zip(["บนซ้าย", "บนขวา", "ล่างขวา", "ล่างซ้าย"], res["dots"]))
    flags = "".join(f"<li>{e(f)}</li>" for f in res["flags"]) or "<li class='ok'>ไม่มีธง</li>"
    ok, buf = cv2.imencode(".jpg", rect_img, [cv2.IMWRITE_JPEG_QUALITY, 85])
    photo = base64.b64encode(buf.tobytes()).decode()
    css = """body{font-family:"Leelawadee UI","Sarabun",Tahoma,sans-serif;margin:0;background:#f4f5f7;color:#1c2330}
main{max-width:1080px;margin:0 auto;padding:28px 24px 60px}h1{margin:0 0 4px;font-size:28px}.sub{color:#5a6475;margin:0 0 20px}
h2{font-size:19px;margin:30px 0 10px}section{background:#fff;border:1px solid #e1e4ea;border-radius:10px;padding:18px 20px;margin-top:14px}
.cards{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}.card{border-left:6px solid #888;background:#fafbfc;border-radius:8px;padding:10px 12px}
.card .k{font-size:13px;color:#5a6475}.card .v{font-size:26px;font-weight:700}.card small{font-size:14px;font-weight:400}.card .i{font-size:13px;color:#6b7587}
.cl{border-color:#ff8c00}.mk{border-color:#285a96}.wm{border-color:#f2c200}.mn{border-color:#5a9bd0}.ar{border-color:#777}
.fig{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:20px;align-items:start}svg{width:100%;height:auto;background:#fff;border:1px solid #e1e4ea;border-radius:8px}
.grid line{stroke:#ececec;stroke-width:.15}.sq{fill:none;stroke:#666;stroke-width:.4;stroke-dasharray:2 1.2}.mark{fill:#285a96;stroke:#14325a;stroke-width:.3}
.bbox{fill:none;stroke:#777;stroke-width:.35;stroke-dasharray:2.4 1.4}.cl{stroke:#ff8c00;stroke-width:.7;fill:none;stroke-linecap:round;stroke-linejoin:round}
polyline.cl{border:0}.wmax{fill:none;stroke:#f2c200;stroke-width:.5}.dot{fill:#e53c3c;stroke:#962020;stroke-width:.2}.t{font-size:2.6px;fill:#333}.bar{stroke:#000;stroke-width:.6}
table{border-collapse:collapse;width:100%;font-size:14.5px}th,td{padding:6px 10px;border-bottom:1px solid #eceef2;text-align:right}th:first-child,td:first-child{text-align:left}th{color:#5a6475;font-weight:600}
.legend{font-size:14.5px;line-height:1.9}.legend i{display:inline-block;width:14px;height:14px;border-radius:3px;margin-right:8px;vertical-align:-2px}
ul.f{margin:0;padding-left:20px}ul.f li{margin:4px 0;color:#9a3b00}ul.f li.ok{color:#2a7a3b}.note{font-size:13.5px;color:#5a6475;line-height:1.7}
details{margin-top:6px}summary{cursor:pointer;font-weight:600}img{max-width:100%;border-radius:6px;margin-top:10px}@media(max-width:860px){.cards{grid-template-columns:repeat(2,1fr)}.fig{grid-template-columns:1fr}}"""
    return f"""<!doctype html><html lang="th"><meta charset="utf-8"><title>รายงานวัดจากเลเซอร์ 4 จุด</title><style>{css}</style><body><main>
<h1>รายงานวัดจากเลเซอร์ 4 จุด</h1>
<p class="sub">ภาพเข้า: {e(', '.join(res['inputs']))} · โหมด: {e(res['mode'])}{(' · สีเลเซอร์: ' + e(res['color'])) if res.get('color') else ''} · ระยะระหว่างจุดที่ผู้ใช้ป้อน d = {d_mm:.1f} มม. ({d_mm / INCH:.2f} นิ้ว)</p>
<div class="cards">{card_html}</div>
<section><h2 style="margin-top:0">แบบวาด (หน่วยมม. ระนาบที่แก้มุมมองแล้ว)</h2><div class="fig">{svg}
<div class="legend"><i style="background:#ff8c00"></i>เส้นกลางตามแนวโค้ง {mk['length_mm']:.1f} มม.<br><i style="background:#777"></i>กรอบครอบ {mk['box_long_mm']:.1f} × {mk['box_short_mm']:.1f} มม.<br>
<i style="background:#f2c200"></i>วงกลม = จุดที่กว้างสุด {mk['w_max_mm']:.1f} มม.<br><i style="background:#285a96"></i>รอย (พื้นที่ {mk['area_mm2']:.0f} มม.²)<br><i style="background:#e53c3c"></i>จุดเลเซอร์ 4 จุด<br>
<br>ศูนย์กลางรอยห่างกึ่งกลางสี่เหลี่ยม: ขวา {mk['offset_x_mm']:+.1f} ลง {mk['offset_y_mm']:+.1f} มม.<br>ความกว้าง P95 ในภาพเดิม ≈ {mk['w_p95_px']:.1f} พิกเซล (วัดได้เมื่อ ≥ {MIN_WIDTH_PX:g})</div></div></section>
<section><h2 style="margin-top:0">ธง/คำเตือน</h2><ul class="f">{flags}</ul></section>
<section><h2 style="margin-top:0">สเกล</h2><p><b>สเกลที่กึ่งกลางสี่เหลี่ยม (หลังโฮโมกราฟี) = {sc['center']:.4f} มม./พิกเซล</b> · ที่มุม {' / '.join(f'{x:.4f}' for x in sc['corners'])} · ค่าเฉลี่ย 4 ด้านแบบง่าย {sc['mean_sides']:.4f} · ด้านต่างกัน {100 * q['spread']:.1f}% ของค่าเฉลี่ย</p>
<table><tr><th>ด้าน</th><th>ยาวในภาพ (px)</th><th>สเกล มม./px = d ÷ ด้าน</th></tr>{sides}</table></section>
<section><h2 style="margin-top:0">ตำแหน่งจุดเลเซอร์ในภาพ</h2><table><tr><th>จุด</th><th>x (px)</th><th>y (px)</th></tr>{dot_rows}</table></section>
<section><h2 style="margin-top:0">ความกว้างตามเส้นกลาง</h2><p>P95 <b>{mk['w_p95_mm']:.1f} มม.</b> (สถิติที่เล่มใช้) · สูงสุด {mk['w_max_mm']:.1f} · เฉลี่ยทั้งรอย {mk['w_mean_mm']:.1f} · มัธยฐาน {mk['w_median_mm']:.1f} มม. — มัธยฐานไม่เสถียรเมื่อรอยเรียวที่ปลาย จึงไม่ใช้เป็นค่าหลัก</p>
<details><summary>ภาพที่แก้มุมมองแล้ว (ถ่ายตรง) — ภาพถ่ายจริงของระนาบ</summary><img alt="ภาพแก้มุมมอง" src="data:image/jpeg;base64,{photo}"></details></section>
<section class="note"><b>ข้อสมมติ</b> · จุดเลเซอร์ 4 จุดและรอยอยู่บนระนาบเดียวกัน ผิวไม่โค้ง · 4 จุดเป็นมุมของสี่เหลี่ยมจัตุรัสด้าน d จริง (ลำแสงขนาน) · ตัวเลขยังไม่เทียบกับไม้บรรทัดหรือค่าจริง ·
เกณฑ์ธงเป็นค่าที่ตั้งเอง ไม่ใช่มาตรฐาน · สร้างโดย laser_auto.py</section></main>"""


# ============ 5) ท่อหลัก ============

def run(imgs, d_mm, color="auto", crop=None, ext_mask=None, dark_frac=0.85, pxmm=10, out=None, names=None):
    flags = []
    if crop:
        h = imgs[0].shape[0]
        a, b = int(crop[0] * h), int(crop[1] * h)
        imgs = [i[a:b] for i in imgs]
        ext_mask = ext_mask[a:b] if ext_mask is not None else None
    if len(imgs) == 4:
        P, base, shifts = dots_from_frames(imgs)
        mode, col = "4 ภาพ (เลเซอร์ทีละจุด)", None
        if max(max(abs(dx), abs(dy)) for dx, dy in shifts) > 3:
            flags.append("กล้องขยับระหว่างภาพมากกว่า 3 พิกเซล — ตำแหน่งจุดอาจคลาด")
    elif len(imgs) == 1:
        P, col = find_dots_color(imgs[0], color)
        base, mode = imgs[0], "ภาพเดียว (หาจุดด้วยสี)"
        if P is None:
            raise SystemExit("หาจุดเลเซอร์ครบ 4 จุดไม่เจอ — ลอง --color red|green หรือส่ง 4 ภาพแบบเลเซอร์ทีละจุด")
    else:
        raise SystemExit("ส่งภาพ 1 ใบ (เห็นครบ 4 จุด) หรือ 4 ใบ (ทีละจุด) เท่านั้น")
    q = quad_qc(P)
    if not q["convex"]:
        raise SystemExit("4 จุดไม่เป็นสี่เหลี่ยมนูน — ไม่ใช่เลเซอร์ 4 จุดที่ถูกต้อง")
    if q["spread"] > SIDE_SPREAD_WARN:
        flags.append(f"ด้านสี่เหลี่ยมต่างกัน {100 * q['spread']:.1f}% (>{100 * SIDE_SPREAD_WARN:.0f}%) — กล้องเอียงมาก หรือ 4 จุดไม่ใช่จัตุรัสจริง (ลำแสงไม่ขนาน/ชี้มือ)")
    margin = 0.4 * d_mm
    H, size = make_homography(P, d_mm, pxmm, margin)
    ctr = diag_center(P)
    scale = {"center": local_scale(H, ctr, pxmm), "corners": [local_scale(H, p, pxmm) for p in P],
             "mean_sides": d_mm / float(np.mean(q["sides"]))}
    res = {"inputs": names or [], "mode": mode, "color": col, "d_mm": d_mm, "dots": P.tolist(), "quad": q, "scale": scale,
           "center_img": ctr.tolist(), "flags": flags}
    mask, cen, touches = segment_mark(base, P, dark_frac, ext_mask)
    mk = None
    if mask is None:
        flags.append("ไม่พบรอยในสี่เหลี่ยม (ลองปรับ --dark-frac หรือส่ง --mask)")
        mrect = None
    else:
        mrect = (cv2.warpPerspective(mask.astype(np.float32), H, (size, size), flags=cv2.INTER_LINEAR) > 0.5).astype(np.uint8)
        mk = measure_mask(mrect, pxmm)
        if mk is None:
            flags.append("รอยเล็กเกินจะหาเส้นกลาง")
        else:
            cx, cy = mk["centroid_plane_px"]
            mk["offset_x_mm"] = cx / pxmm - margin - d_mm / 2
            mk["offset_y_mm"] = cy / pxmm - margin - d_mm / 2
            mk["w_p95_px"] = mk["w_p95_mm"] / local_scale(H, cen, pxmm)
            if mk["w_p95_px"] < MIN_WIDTH_PX:
                flags.append(f"ความกว้างรอย (P95) ในภาพเดิมราว {mk['w_p95_px']:.1f} พิกเซล (<{MIN_WIDTH_PX:g}) — วัดไม่น่าเชื่อถือ")
            if touches:
                flags.append("รอยชนขอบสี่เหลี่ยม — อาจยาวเกินกรอบ ความยาวที่วัดอาจสั้นกว่าจริง")
    res["mark"] = {k: (v if k not in ("path_xy",) else None) for k, v in mk.items() if k != "rect"} if mk else None
    if out:
        os.makedirs(out, exist_ok=True)
        imwrite(os.path.join(out, "rectified.png"), cv2.warpPerspective(base, H, (size, size), flags=cv2.INTER_CUBIC, borderValue=(235, 235, 235)))
        if mk:
            draw_annotated(mrect, mk, d_mm, pxmm, margin, os.path.join(out, "annotated.png"))
        clean = json.loads(json.dumps(res, default=float))
        json.dump(clean, open(os.path.join(out, "result.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(os.path.join(out, "report.md"), "w", encoding="utf-8").write(fmt_report(res))
        if mk:
            open(os.path.join(out, "report.html"), "w", encoding="utf-8").write(
                html_report(res, mk, mrect, d_mm, pxmm, margin, cv2.warpPerspective(base, H, (size, size), flags=cv2.INTER_CUBIC, borderValue=(235, 235, 235))))
    return res


# ============ 6) ทดสอบกับภาพสังเคราะห์ที่รู้คำตอบ ============

def _synth(frames_mode, seed=0):
    """ระนาบ 140x140 มม. (4 px/มม.) มีรอยโค้งกว้าง 7 มม. + สี่เหลี่ยม 63.5 มม. -> ถ่ายเอียง -> ใส่จุดเลเซอร์แดงมีแสงฟุ้ง"""
    rng = np.random.default_rng(seed)
    PM, D = 4, 63.5
    plane = np.full((140 * PM, 140 * PM, 3), (128, 131, 130), np.uint8)
    t = np.linspace(0, 1, 600)[:, None]
    B = [np.array(p, float) for p in [(46, 55), (62, 46), (78, 74), (94, 90)]]    # Bezier ลูกบาศก์ (มม.) อยู่ในสี่เหลี่ยม 38.25–101.75
    pts = ((1 - t) ** 3 * B[0] + 3 * (1 - t) ** 2 * t * B[1] + 3 * (1 - t) * t ** 2 * B[2] + t ** 3 * B[3])
    length_true = float(np.linalg.norm(np.diff(pts, axis=0), axis=1).sum())
    poly = (pts * PM).astype(np.int32)
    cv2.polylines(plane, [poly], False, (70, 55, 50), 7 * PM)
    mk = np.zeros(plane.shape[:2], np.uint8); cv2.polylines(mk, [poly], False, 255, 7 * PM)
    area_true = float((mk > 0).sum()) / PM ** 2
    Hf = cv2.getPerspectiveTransform(np.float32([[0, 0], [560, 0], [560, 560], [0, 560]]), np.float32([[130, 110], [900, 70], [870, 930], [90, 890]]))
    img0 = cv2.warpPerspective(plane, Hf, (1000, 1000), flags=cv2.INTER_LINEAR, borderValue=(128, 131, 130))
    c0 = (140 - D) / 2
    corners_p = np.float32([[c0, c0], [c0 + D, c0], [c0 + D, c0 + D], [c0, c0 + D]]) * PM
    dots = cv2.perspectiveTransform(corners_p[None], Hf)[0]
    yy, xx = np.mgrid[0:1000, 0:1000].astype(np.float32)

    def with_dots(idx):
        im = img0.astype(np.float32)
        for i in idx:
            x, y = dots[i]
            g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * 18.0 ** 2))
            core = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * 3.0 ** 2))
            im[..., 2] += 120 * g; im[..., 1] -= 60 * g; im[..., 0] -= 60 * g
            im += 100 * core[..., None]
        im += rng.normal(0, 1.5, im.shape)
        return np.clip(im, 0, 255).astype(np.uint8)

    imgs = [with_dots([i]) for i in range(4)] if frames_mode else [with_dots(range(4))]
    cen_img = diag_center(order_pts(dots))
    s_true = local_scale(np.linalg.inv(Hf), cen_img, PM)
    return imgs, dict(dots=order_pts(dots), s_center=s_true, length=length_true + 7.0, area=area_true, width=7.0, d=D)   # ปลายมน: ยาวปลายถึงปลาย = เส้นกลาง + กว้าง


def selftest():
    ok = True
    for frames_mode in (False, True):
        imgs, tr = _synth(frames_mode)
        r = run(imgs, tr["d"], color="red")
        mk = r["mark"]
        dd = float(np.max(np.linalg.norm(np.array(r["dots"]) - tr["dots"], axis=1)))
        checks = [("จุดคลาด (px)", dd, 1.5), ("สเกลกึ่งกลางคลาด (%)", 100 * abs(r["scale"]["center"] / tr["s_center"] - 1), 1.0),
                  ("ความยาวคลาด (%)", 100 * abs(mk["length_mm"] / tr["length"] - 1), 6.0),
                  ("พื้นที่คลาด (%)", 100 * abs(mk["area_mm2"] / tr["area"] - 1), 4.0),
                  ("กว้างสูงสุดคลาด (%)", 100 * abs(mk["w_max_mm"] / tr["width"] - 1), 8.0),
                  ("กว้าง P95 คลาด (%)", 100 * abs(mk["w_p95_mm"] / tr["width"] - 1), 8.0),
                  ("กว้างเฉลี่ย (พื้นที่÷ยาว) คลาด (%)", 100 * abs(mk["w_mean_mm"] / tr["width"] - 1), 12.0)]
        print(f"[ทดสอบ {'4 ภาพ' if frames_mode else 'ภาพเดียว'}] จริง: สเกลกึ่งกลาง {tr['s_center']:.4f} ยาว {tr['length']:.1f} กว้าง {tr['width']:.1f} พื้นที่ {tr['area']:.0f} | ธง: {r['flags'] or '-'}")
        for n, v, lim in checks:
            good = v <= lim
            ok &= good
            print(f"   {'ผ่าน' if good else 'ตก '} {n}: {v:.2f} (เกณฑ์ ≤ {lim})")
    # กรณีต้องปฏิเสธ: ไม่มีจุดเลเซอร์เลย ต้องไม่คืนค่าเดา
    blank = np.full((500, 500, 3), 130, np.uint8)
    try:
        run([blank], 63.5)
        print("   ตก  ภาพว่างต้องถูกปฏิเสธ"); ok = False
    except SystemExit:
        print("   ผ่าน ภาพไม่มีเลเซอร์ถูกปฏิเสธ (ไม่เดา)")
    print("ผลรวม:", "ผ่านทุกข้อ" if ok else "มีข้อตก")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("images", nargs="*")
    ap.add_argument("--d-in", type=float, default=2.5)
    ap.add_argument("--d-mm", type=float)
    ap.add_argument("--color", default="auto", choices=["auto", "red", "green"])
    ap.add_argument("--crop", help="y0,y1 เป็นเศษส่วนความสูง เช่น 0.108,0.765")
    ap.add_argument("--mask")
    ap.add_argument("--dark-frac", type=float, default=0.85)
    ap.add_argument("--pxmm", type=float, default=10)
    ap.add_argument("--out", default="laser_auto_out")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        sys.exit(0 if selftest() else 1)
    if not a.images:
        ap.error("ต้องมีภาพ หรือใช้ --selftest")
    d = a.d_mm if a.d_mm else a.d_in * INCH
    crop = tuple(float(x) for x in a.crop.split(",")) if a.crop else None
    em = cv2.imdecode(np.fromfile(a.mask, np.uint8), cv2.IMREAD_GRAYSCALE) if a.mask else None
    r = run([imread(p) for p in a.images], d, a.color, crop, em, a.dark_frac, a.pxmm, a.out, [os.path.basename(p) for p in a.images])
    mk = r["mark"]
    print(f"สเกลกึ่งกลาง {r['scale']['center']:.4f} มม./px (ด้านเฉลี่ย {r['scale']['mean_sides']:.4f})")
    if mk:
        print(f"รอย: ยาว {mk['length_mm']:.1f} มม. กว้าง P95 {mk['w_p95_mm']:.1f} สูงสุด {mk['w_max_mm']:.1f} เฉลี่ย {mk['w_mean_mm']:.1f} มม. พื้นที่ {mk['area_mm2']:.0f} มม.²")
    for f in r["flags"]:
        print("⚠", f)
    print("ผลอยู่ที่", os.path.abspath(a.out))


if __name__ == "__main__":
    main()
