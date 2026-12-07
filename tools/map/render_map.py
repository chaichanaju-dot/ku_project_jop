# render_map.py — แปลง map_data.json เป็นไฟล์ markdown ใน specs/แผนที่ไฟล์/
# ใช้: python -I render_map.py <map_data.json> <out_dir>
import json, sys, os, collections, re

DATA, OUT = sys.argv[1], sys.argv[2]
d = json.load(open(DATA, encoding='utf-8'))
F = sorted(d['files'], key=lambda x: x['path'])
os.makedirs(OUT, exist_ok=True)
BUILT = d['built']


def sz(n):
    if n >= 1e6:
        return '%.1f MB' % (n / 1e6)
    if n >= 1e3:
        return '%.0f KB' % (n / 1e3)
    return '%d B' % n


def esc(s):
    return (s or '').replace('|', '/').replace('\n', ' ')


# ---- ซ้ำ ----
by = collections.defaultdict(list)
for f in F:
    if f.get('sha1') and f['size'] > 0:
        by[(f['size'], f['sha1'])].append(f['path'])
DUP = {}
for v in by.values():
    if len(v) > 1:
        for p in v:
            DUP[p] = [q for q in v if q != p]

# ---- หมายเหตุที่ตรวจแล้ว (เทียบกับข้อความหน้าแรกที่ดึงได้ 7 ธ.ค. 2569 หรือกติกาใน CLAUDE.md) ----
NOTES = [
    ('รูปเล่ม Project v11', 'เล่มล่าสุดที่ผู้ใช้ยืนยัน (7 พ.ย. 2569)'),
    ('_v10_track', 'ประวัติ (เวอร์ชันมีรอยแก้ Track Changes ของ Claude)'),
    ('1_ฉบับที่ส่งอาจารย์แล้ว/', 'ฉบับที่ส่งแล้ว ห้ามแก้ (rule_of_tune)'),
    ('3_ฉบับร่างเก่า_v1-v5/', 'ร่างเก่า (ประวัติ)'),
    ('07_สำหรับผู้ดูแลและ_Claude/CLAUDE.md', 'ล้าสมัย — ให้ยึด CLAUDE.md ที่ราก · ไฟล์นี้ถูกแนบเข้าแชทเองเมื่อเปิดไฟล์ในโฟลเดอร์ 07'),
    ('07_สำหรับผู้ดูแลและ_Claude/INVENTORY.csv', 'ดัชนีเก่า 30 ต.ค. (69 แถว คำอธิบายหลายแถวมาจากชื่อไฟล์ ยังไม่ได้เปิดอ่านเนื้อหา) — ใช้แผนที่นี้แทน'),
    ('00_เริ่มตรงนี้.md', 'แผนที่เก่า บางส่วนล้าสมัย (ยังมี YOLO26-seg แยกชิ้นส่วน)'),
    ('/RT-DETR.pdf', 'ชื่อไฟล์ ≠ เนื้อหา: คือ Lv et al. (RT-DETR สำหรับรอยร้าวเสาตอม่อใต้น้ำ) ไม่ใช่ RT-DETR ต้นฉบับ'),
    ('/YOLOv4.pdf', 'ชื่อไฟล์ ≠ เนื้อหา: คือ Kao et al. (YOLOv4 กับภาพจากโดรน) ไม่ใช่เปเปอร์ YOLOv4 ต้นฉบับ'),
    ('/LiuFinetune.pdf', 'ชื่อไฟล์ ≠ เนื้อหา: ผู้แต่งคือ Chou, Chang, Liu (ไม่ใช่ Liu คนเดียว)'),
    ('/TsinghuaPerspective.pdf', 'ชื่อไฟล์ ≠ ชื่อเรื่อง: คือ "Image-based crack assessment of bridge piers using UAV and 3D scene reconstruction" (เล่มอ้างเป็น Liu 2020)'),
    ('/Multistage.pdf', 'ชื่อไฟล์ ≠ เนื้อหา: คือเปเปอร์รอยร้าวหลายขั้น (เล่มอ้างเป็น Zheng 2022) ไม่ใช่ Yasuno — เปเปอร์ Yasuno อยู่ที่ 4_ช่องว่างวิจัยฯ'),
    ('/Laser2026.pdf', 'เนื้อหาเดียวกับ metrology-06-00058-v2.pdf (A Lightweight UAV-Mounted Metrology System… เล่มอ้างเป็น Zuo 2026)'),
    ('/Drone2021.pdf', 'คือ Peng et al. (UAV-based machine vision… crack width) ตามข้อความหน้าแรก'),
    ('/VLMWiley.pdf', 'คือรีวิว VLM กับการตรวจสะพาน (Çelik et al.)'),
    ('1-s2.0-S0926580526000154-main.pdf', 'Automation in Construction 182 (2026) "UAV-based quantitative crack measurement for bridge…" (ผู้แต่งไม่ปรากฏในข้อความที่ดึงได้)'),
    ('6_เปเปอร์โมเดลที่ใช้_YOLO26_Qwen_SAM3/sam3.pdf', 'ภาพสแกน ค้นข้อความไม่ได้ · เนื้อหาน่าจะเป็น SAM 3 ฉบับ ICLR 2026 (ตามชื่อเรื่องใน metadata) ต่างจากฉบับ arXiv ที่ค้นข้อความได้ใน 7_เปเปอร์โหลดเพิ่ม_24ตค'),
]


def notes_for(path):
    out = []
    for key, txt in NOTES:
        if key in path or ('/' + path).endswith(key):
            out.append(txt)
    return out


def row(f, name_only=True):
    k = f['kind']
    name = os.path.basename(f['path'])
    base = '- **%s** · %s · แก้ล่าสุด %s' % (esc(name), sz(f['size']), f['mtime'])
    parts = []
    if 'error' in f:
        parts.append('อ่านไม่ได้: ' + esc(f['error']))
    elif k == 'text':
        ext = f['ext']
        parts.append('%s %d บรรทัด' % (ext.lstrip('.'), f.get('lines', 0)))
        if ext == '.md':
            hs = f.get('headings', [])[:10]
            if hs:
                parts.append('หัวข้อ: ' + '; '.join('L%d %s' % (h[0], esc(h[2])[:70]) for h in hs))
            elif f.get('first_lines'):
                parts.append('เริ่มด้วย: ' + esc(f['first_lines'][0])[:120])
        elif ext == '.py':
            parts.append('def %d class %d' % (f.get('defs', 0), f.get('classes', 0)))
            if f.get('docstring'):
                parts.append('docstring: ' + esc(f['docstring'])[:140])
            elif f.get('first_lines'):
                parts.append('เริ่มด้วย: ' + esc(f['first_lines'][0])[:100])
        elif ext == '.html':
            if f.get('title'):
                parts.append('title: ' + esc(f['title'])[:100])
            hs = f.get('headings', [])[:6]
            if hs:
                parts.append('หัวข้อ: ' + '; '.join(esc(h[1])[:60] for h in hs))
        else:
            if f.get('first_lines'):
                parts.append('เริ่มด้วย: ' + esc(f['first_lines'][0])[:120])
    elif k == 'docx':
        parts.append('docx %d ย่อหน้า' % f.get('paragraphs', 0))
        hs = f.get('headings', [])[:8]
        if hs:
            parts.append('หัวข้อ %d รายการ เช่น: ' % f.get('headings_n', 0) + '; '.join(esc(h[2])[:60] for h in hs))
        elif f.get('first_text'):
            parts.append('เริ่มด้วย: ' + esc(f['first_text'])[:140])
        if f.get('tracked_ins') or f.get('tracked_del') or f.get('comments'):
            parts.append('รอยแก้ แทรก/ลบ %d/%d · คอมเมนต์ %d' % (f.get('tracked_ins', 0), f.get('tracked_del', 0), f.get('comments', 0)))
        parts.append('ค้นข้อความ: `_text_cache/%s`' % f['cache'])
    elif k == 'pptx':
        parts.append('pptx %d สไลด์' % f.get('slides', 0))
        st = f.get('slide_titles', [])[:8]
        if st:
            parts.append('สไลด์: ' + '; '.join('%d:%s' % (a, esc(b)[:45]) for a, b in st))
        parts.append('ค้นข้อความ: `_text_cache/%s`' % f['cache'])
    elif k == 'pdf':
        tl = f.get('text_layer')
        parts.append('pdf %s หน้า · ข้อความ: %s' % (f.get('pages'), {'text': 'ค้นได้', 'partial': 'บางหน้า', 'scan_or_empty': 'ภาพสแกน ค้นไม่ได้'}.get(tl, tl)))
        mt = f.get('meta_title', '')
        if mt and 'Microsoft Word' not in mt:
            parts.append('metadata: ' + esc(mt)[:120])
        if f.get('first_text'):
            parts.append('หน้าแรก: ' + esc(f['first_text'])[:170])
        toc = [t for t in f.get('toc', []) if t[0] == 1][:8]
        if f.get('toc_n'):
            parts.append('บุ๊กมาร์ก %d รายการ%s' % (f['toc_n'], (' เช่น: ' + '; '.join('%s (น.%s)' % (esc(t[1])[:45], t[2]) for t in toc)) if toc else ''))
        if f.get('cache') and tl != 'scan_or_empty':
            parts.append('ค้นข้อความ: `_text_cache/%s` (มี =====PAGE n=====)' % f['cache'])
    elif k == 'image':
        parts.append('ภาพ (ไม่ได้เปิดดู)')
    else:
        parts.append('ไฟล์ชนิด %s (ไม่ได้เปิดอ่าน)' % f['ext'])
    s = base + ' · ' + ' · '.join(parts)
    n = notes_for(f['path'])
    if n:
        s += '\n  - ⚑ ' + ' · '.join(n)
    if f['path'] in DUP:
        s += '\n  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: ' + '; '.join('`%s`' % x for x in DUP[f['path']][:4])
    return s


# ---- จัดกลุ่มตามโฟลเดอร์ ----
groups = collections.OrderedDict()
for f in F:
    dn = os.path.dirname(f['path']) or '(ราก)'
    groups.setdefault(dn, []).append(f)

DIRDESC = {
    '(ราก)': 'ไฟล์ที่รากโปรเจกต์: CLAUDE.md (กติกา โหลดอัตโนมัติ), PLAN.md (แผนรออนุมัติ), 00_เริ่มตรงนี้.md, ความเห็นต่อร่างเล่ม 25 ต.ค.',
    '01_เล่มรายงาน/2_ความเห็นอาจารย์': 'ความเห็นอาจารย์: 30 ต.ค. (ภาพสแกน) · ประชุม 31 ต.ค. (สรุป+ถอดเสียงสแกน) · แชต 2 พ.ย. · ตอบกลับ v9 6 พ.ย.',
    '01_เล่มรายงาน/4_เกณฑ์และตัวอย่างเล่มจากภาควิชา': 'ไกด์ไลน์อาจารย์ (นำเสนอ 7+3 นาที) · คู่มือโครงสร้างเล่ม · เล่มตัวอย่าง · T-BHI_v2.docx',
    '01_เล่มรายงาน/7_ฉบับแก้ตามประชุม_31ตค': 'เล่มล่าสุด v11 (docx/pdf) + ประวัติ v9, v10_track + รายการแก้',
    '02_สรุปและบันทึกประกอบการเขียน/1_อ่านก่อนสอบ': 'สรุปการ์ตูน + สรุปงานทั้งหมด (อิงเล่ม v7 ล้าสมัยหลายข้อ)',
    '02_สรุปและบันทึกประกอบการเขียน/2_บันทึกการตัดสินใจและโน้ตเขียนเล่ม': 'สารบัญที่อาจารย์ปรับ · ตารางอ้างอิงเกณฑ์ 3.7 · ข้อเสนอ 10 พ.ย. · proposal คัดเปเปอร์ · สเปก DJI',
    '02_สรุปและบันทึกประกอบการเขียน/2_บันทึกการตัดสินใจและโน้ตเขียนเล่ม/โน้ตค้นคว้า_G1-G8': 'โน้ตสรุปเปเปอร์รายฉบับพร้อมเลขหน้า (G1 เกณฑ์ · G2 BMMS/JSCE/AASHTO · G3 บริบท · G4 AI · G5 เลเซอร์ · G6 โมเดล · G7 VLM · G8 SHM)',
    '03_เปเปอร์งานวิจัย/0_เปเปอร์ที่ใช้อ้างอิงในเล่ม': 'เปเปอร์ที่คัดแล้ว (ไฟล์ซ้ำกับ 5_เปเปอร์เพิ่มจาก_Drive หลายไฟล์)',
    '04_ภาพและข้อมูลสนาม/ชิ้นงานพิมพ์_3D': 'ไฟล์ 3mf (ชิ้นงานพิมพ์ 3 มิติ) ไม่ได้เปิดอ่าน',
    '05_โค้ดและการทดลอง/ทดลอง_YOLO_รอบแรก': 'การทดลอง YOLO รอบแรก (แผนเก่า ประวัติ)',
    '05_โค้ดและการทดลอง/ศึกษาโดรน_และวัดระยะเลเซอร์': 'ศึกษาโดรนและเลเซอร์: report.html, research_notes 01–08, src (crack_scale.py, laser_scale.py ทดสอบภาพสังเคราะห์เท่านั้น)',
    '05_โค้ดและการทดลอง/แผนละเอียด_7ธค': 'แผนละเอียด 4 เรื่อง (ติดป้าย · เทรน VLM · ใช้ SAM · โปรแกรม T-BHI) เขียน 7 ธ.ค. 2569 — ร่างรอผู้ใช้ตรวจ',
    '06_บันทึกงานรายวัน': 'บันทึกรายวัน (อ่านไฟล์ล่าสุดก่อนเริ่มงาน)',
    '07_สำหรับผู้ดูแลและ_Claude': 'rule_of_tune.md (อ่านก่อนแตะต้นฉบับ) · INVENTORY.csv (เก่า) · CLAUDE.md (ล้าสมัย)',
    'specs': 'ดัชนีและฉบับย่อแยกหมวด (INDEX โหลดอัตโนมัติ) + แผนที่ไฟล์นี้',
    'tools/teaching': 'สคริปต์สร้าง .docx ไทย (ซ้ำกับ thai-docx-skill/tools/teaching ทุกไฟล์ ทั้ง 18 ไฟล์เหมือนกันทุกไบต์)',
}


def write_group(fname, title, intro, prefixes, condense=()):
    lines = ['# %s' % title, '', '> สร้างอัตโนมัติจากการอ่านไฟล์จริง เมื่อ %s · %s' % (BUILT, intro), '> ⚑ = หมายเหตุที่ตรวจแล้ว · ⧉ = ไฟล์เหมือนกันทุกไบต์ · "ค้นข้อความ" = ไฟล์ข้อความที่ดึงไว้ให้ Grep (ไม่ได้อ่านเนื้อหาด้วยโมเดลทั้งหมด) · รายการนี้ **ไม่ใช่สรุปเนื้อหา** ใช้บอกว่าอยู่ที่ไหนแล้วเปิดต้นฉบับ', '']
    cnt = 0
    for dn, fl in groups.items():
        if not any(dn == p or dn.startswith(p + '/') or dn == p for p in prefixes):
            continue
        tot = sum(x['size'] for x in fl)
        lines.append('## `%s`  (%d ไฟล์ · %s)' % (dn, len(fl), sz(tot)))
        if dn in DIRDESC:
            lines.append('_%s_' % DIRDESC[dn])
        lines.append('')
        if any(dn.endswith(c) for c in condense) and len(fl) > 10:
            ex = ', '.join(os.path.basename(x['path'])[:40] for x in fl[:3])
            lines.append('- (รวมกลุ่ม) %d ไฟล์ชนิด %s ชื่อเช่น %s … ไม่ได้เปิดดูรายไฟล์' % (len(fl), fl[0]['kind'], ex))
            cnt += len(fl)
        else:
            for x in fl:
                lines.append(row(x))
                cnt += 1
        lines.append('')
    open(os.path.join(OUT, fname), 'w', encoding='utf-8').write('\n'.join(lines))
    return cnt


c1 = write_group('01_เล่มรายงาน.md', 'แผนที่ไฟล์ — 01_เล่มรายงาน/', 'ใช้คู่กับ 00_ภาพรวม.md', ['01_เล่มรายงาน'])
c2 = write_group('02_สรุปและบันทึกประกอบการเขียน.md', 'แผนที่ไฟล์ — 02_สรุปและบันทึกประกอบการเขียน/', 'ใช้คู่กับ 00_ภาพรวม.md', ['02_สรุปและบันทึกประกอบการเขียน'])
c3 = write_group('03_เปเปอร์งานวิจัย.md', 'แผนที่ไฟล์ — 03_เปเปอร์งานวิจัย/', 'ชื่อเรื่องที่แสดงมาจากข้อความหน้าแรกที่ดึงได้ ตรวจกรณีชื่อไฟล์ไม่ตรงเนื้อหาแล้ว (⚑)', ['03_เปเปอร์งานวิจัย'])
c4 = write_group('04_05_ข้อมูลโค้ดและการทดลอง.md', 'แผนที่ไฟล์ — 04_ภาพและข้อมูลสนาม/ และ 05_โค้ดและการทดลอง/', 'ภาพไม่ได้เปิดดูตามกติกาข้อมูลภาพ · รูป/ป้ายของชุดทดลอง YOLO รอบแรกรวมเป็นกลุ่ม', ['04_ภาพและข้อมูลสนาม', '05_โค้ดและการทดลอง'], condense=('train/images', 'train/labels'))
_claimed = ['01_เล่มรายงาน', '02_สรุปและบันทึกประกอบการเขียน', '03_เปเปอร์งานวิจัย', '04_ภาพและข้อมูลสนาม', '05_โค้ดและการทดลอง']
_other_dirs = [dn for dn in groups if not any(dn == q or dn.startswith(q + '/') for q in _claimed)]
c5 = write_group('06_อื่นๆ_ราก_specs_tools.md', 'แผนที่ไฟล์ — ราก และโฟลเดอร์อื่นนอก 01–05 (06_, 07_, specs/, tools/, thai-docx-skill/, .claude/ และโฟลเดอร์ใหม่ใดๆ)', 'โฟลเดอร์ใหม่ที่ไม่รู้จักถูกรวมไว้ที่นี่อัตโนมัติ', _other_dirs)

# ---- ตรวจความครอบคลุม ----
grouped_total = c1 + c2 + c3 + c4 + c5
# ไฟล์ใน specs/แผนที่ไฟล์ ที่เพิ่งสร้างไม่อยู่ในข้อมูลที่สแกน (สแกนก่อนสร้าง)
cover = (grouped_total, len(F))

# ---- 00_ภาพรวม ----
kinds = collections.Counter(f['kind'] for f in F)
pdfs = [f for f in F if f['kind'] == 'pdf']
tl = collections.Counter(f.get('text_layer') for f in pdfs)
pages = sum(f.get('pages', 0) for f in pdfs)
tops = collections.OrderedDict()
for f in F:
    t = f['path'].split('/')[0] if '/' in f['path'] else '(ราก)'
    e = tops.setdefault(t, {'n': 0, 'b': 0})
    e['n'] += 1
    e['b'] += f['size']

L = []
L.append('# แผนที่ไฟล์ทั้งโปรเจกต์ (00_ภาพรวม)')
L.append('')
L.append('> สร้างเมื่อ **%s** จากการอ่านไฟล์จริงด้วยสคริปต์ (อ่านอย่างเดียว ไม่แก้ต้นฉบับ) · ถ้าไฟล์เปลี่ยนหลังวันนี้ แผนที่อาจล้าสมัย — ดูวันที่แก้ล่าสุดของไฟล์ในรายการ' % BUILT)
L.append('> **นี่คือแผนที่ ไม่ใช่สรุปเนื้อหา:** บอกว่าไฟล์ไหนอยู่ที่ไหน คืออะไร มีหัวข้อ/หน้าอะไร และค้นข้อความจริงได้จากไหน · เนื้อหาละเอียดดูที่ต้นฉบับ หรือไฟล์สรุปใน `specs/` และโน้ต G1–G8 (ซึ่งเป็นสรุปจากรอบก่อน ต้องตรวจต้นฉบับก่อนอ้าง)')
L.append('')
L.append('## 1. วิธีดึงข้อมูลให้ถูกต้อง (ใช้ทุกครั้งที่ตอบเรื่องตัวเลข เกณฑ์ หรือการอ้างอิง)')
L.append('1. ดูดัชนี `specs/INDEX.md` และแผนที่นี้ว่าเรื่องนั้นอยู่ไฟล์ไหน')
L.append('2. **ค้นข้อความจริง:** ข้อความของ PDF/docx/pptx ถูกดึงไว้ที่ `_text_cache/<path เดิม>.txt` (PDF มีบรรทัด `=====PAGE n=====` คั่นหน้า, pptx มี `=====SLIDE n=====`, docx มี `[H:สไตล์]` นำหน้าหัวข้อและส่วน `=====COMMENTS=====` ท้ายไฟล์) ใช้ Grep ค้นวลีหรือตัวเลข · ไฟล์ md/py/html ค้นที่ต้นฉบับได้เลย')
L.append('3. เปิดอ่านเฉพาะส่วนที่ค้นเจอ แล้วอ้าง **ไฟล์ + หน้า/บรรทัด**')
L.append('4. ถ้าค้นไม่เจอ หรือไฟล์เป็นภาพสแกน (ดูหัวข้อ 4) ให้บอกว่า "ยังไม่ได้ตรวจ" หรือเรนเดอร์หน้าเป็นภาพดู (ไม่ใช่ภาพโดรน/ภาพทีมสำรวจ)')
L.append('5. **ห้ามตอบตัวเลข เกณฑ์ หรือผลของเปเปอร์จากความจำ** ถ้าอิงไฟล์สรุป ให้บอกว่า "จากสรุป ยังไม่ตรวจต้นฉบับ"')
L.append('6. **ข้อควรระวังตอนค้นภาษาไทยในข้อความที่ดึงจาก PDF:** สระ "ำ" มักถูกดึงเป็น " า" (เช่น "คำนำ" เป็น "ค าน า") และวรรณยุกต์/สระบนอาจหาย — ค้นด้วยคำที่ไม่มี ำ หรือใช้ regex ที่ยอมให้มีช่องว่าง เช่น `ค.?า` · ค้นตัวเลขและคำอังกฤษได้ตรงกว่า')
L.append('')
L.append('## 2. สถิติรวม (นอก `rawdata/`)')
L.append('- ไฟล์ทั้งหมด **%d** (ข้อความ %d · PDF %d · ภาพ %d · docx %d · pptx %d · อื่นๆ %d) · อ่านได้ครบ ไม่มีข้อผิดพลาด %d รายการ' % (len(F), kinds['text'], kinds['pdf'], kinds['image'], kinds['docx'], kinds['pptx'], kinds['other'], len(d['errors'])))
L.append('- PDF %d ไฟล์ รวม **%d หน้า**: ค้นข้อความได้ %d ไฟล์ · ภาพสแกน %d ไฟล์ · บางหน้า %d ไฟล์' % (len(pdfs), pages, tl.get('text', 0), tl.get('scan_or_empty', 0), tl.get('partial', 0)))
L.append('- ข้อความที่ดึงไว้ใน `_text_cache/`: PDF %d + docx %d + pptx %d ไฟล์ (ไม่ขึ้น git — อยู่ใน .gitignore)' % (kinds['pdf'], kinds['docx'], kinds['pptx']))
L.append('- ความครอบคลุมของแผนที่: ไฟล์ที่สแกน %d ไฟล์ · ปรากฏในแผนที่ %d ไฟล์ (รายไฟล์หรือรวมกลุ่มที่ระบุจำนวน)' % (cover[1], cover[0]))
L.append('')
L.append('## 3. ต้นไม้โฟลเดอร์และไฟล์แผนที่รายโฟลเดอร์')
L.append('| โฟลเดอร์ระดับบน | ไฟล์ | ขนาด | ไฟล์แผนที่ |')
L.append('|---|---|---|---|')
MAPFILE = {
    '01_เล่มรายงาน': '01_เล่มรายงาน.md',
    '02_สรุปและบันทึกประกอบการเขียน': '02_สรุปและบันทึกประกอบการเขียน.md',
    '03_เปเปอร์งานวิจัย': '03_เปเปอร์งานวิจัย.md',
    '04_ภาพและข้อมูลสนาม': '04_05_ข้อมูลโค้ดและการทดลอง.md',
    '05_โค้ดและการทดลอง': '04_05_ข้อมูลโค้ดและการทดลอง.md',
}
for t, e in tops.items():
    L.append('| `%s` | %d | %s | `%s` |' % (t, e['n'], sz(e['b']), MAPFILE.get(t, '06_อื่นๆ_ราก_specs_tools.md')))
rawn = sum(v['files'] for v in d['rawdata'].values())
rawb = sum(v['bytes'] for v in d['rawdata'].values())
L.append('| `rawdata/` (ภาพโดรน) | %d | %.1f GB | ด้านล่าง (นับสถิติเท่านั้น) |' % (rawn, rawb / 1e9))
L.append('')
L.append('โฟลเดอร์ย่อยสำคัญ (รายการเต็มอยู่ในไฟล์แผนที่รายโฟลเดอร์):')
for dn, desc in DIRDESC.items():
    if dn in groups:
        L.append('- `%s` (%d ไฟล์) — %s' % (dn, len(groups[dn]), desc))
L.append('')
L.append('## 4. PDF ที่เป็นภาพสแกน (ค้นข้อความไม่ได้ — ต้องเรนเดอร์ดูเป็นหน้า)')
for f in pdfs:
    if f.get('text_layer') != 'text':
        L.append('- `%s` (%s หน้า · %s)' % (f['path'], f.get('pages'), f.get('text_layer')))
L.append('')
L.append('## 5. ไฟล์ที่เหมือนกันทุกไบต์ (ซ้ำ) — %d กลุ่ม' % len(set(tuple(sorted([p] + o)) for p, o in DUP.items())))
seen = set()
for p, o in DUP.items():
    k = tuple(sorted([p] + o))
    if k in seen:
        continue
    seen.add(k)
    L.append('- ' + ' = '.join('`%s`' % x for x in k))
L.append('')
L.append('## 6. `rawdata/` — นับสถิติเท่านั้น (ไม่เปิดดูภาพ ไม่อ่านเนื้อหา ไม่อ่าน EXIF)')
for k, v in d['rawdata'].items():
    exts = ', '.join('%s×%d' % (e, n) for e, n in sorted(v['ext'].items(), key=lambda x: -x[1])[:5])
    L.append('- `rawdata/%s` — %d ไฟล์ · %.2f GB · %s' % (k, v['files'], v['bytes'] / 1e9, exts))
L.append('- นามสกุล `.mrk .nav .obs .bin` ในโฟลเดอร์ Land/Water: ตามนามสกุลน่าจะเป็นบันทึกการบิน/ข้อมูล GNSS ของโดรน (ยังไม่ได้เปิดดู)')
L.append('')
L.append('## 7. สิ่งที่ผิดคาดหรือไม่พบ (ตรวจกับของจริง 7 ธ.ค. 2569)')
L.append('- `04_ภาพและข้อมูลสนาม/` มีแค่ชิ้นงานพิมพ์ 3 มิติ 3 ไฟล์ — **ไม่พบ** โฟลเดอร์ภาพทีมสำรวจและภาพโดรน Agisoft ที่ `.gitignore` กล่าวถึง')
L.append('- **ไม่พบ** `05_โค้ดและการทดลอง/โค้ดและโมเดลของรุ่นพี่/` (ชุดข้อมูลรุ่นพี่อยู่ใน `rawdata/งานของรุ่นพี่/`) และ **ไม่พบ** `99_ไฟล์ซ้ำ_ลบได้/`')
L.append('- `05_…/ทดลอง_YOLO_รอบแรก/`: มีภาพเหมือนกันทุกไบต์อยู่ทั้งใน test/images และ train/images (2 คู่) — เป็นการทดลองเก่า (ประวัติ) แต่ข้อมูลรั่วข้ามชุดถ้าจะนำมาใช้ซ้ำ')
L.append('- `CLAUDE.md` ฉบับเก่าใน `07_…/` ถูกแนบเข้าแชทเองเมื่อเปิดไฟล์ในโฟลเดอร์นั้น (ล้าสมัย)')
L.append('- ไฟล์ซ้ำ (ดูรายการเต็มในหัวข้อ 5): เปเปอร์ 5 กลุ่มซ้ำระหว่าง `0_เปเปอร์ที่ใช้อ้างอิงในเล่ม` กับ `5_เปเปอร์เพิ่มจาก_Drive` และซ้ำกันเองในโฟลเดอร์ย่อยของ `5_…` อีก 2 กลุ่ม (Li 2022, metrology) · Pellegrino และ AASHTO ซ้ำระหว่างรากของ 03 กับ `z_อ้างอิงเพิ่มเติม/มาตรฐานต้นฉบับ` · สคริปต์ `tools/teaching` ซ้ำกับ `thai-docx-skill/tools/teaching` ทั้ง 18 ไฟล์')
L.append('')
L.append('## 8. ขีดจำกัดของแผนที่นี้ (บอกตามจริง)')
L.append('- **ภาพ %d ไฟล์นอก rawdata ไม่ได้เปิดดู** และ rawdata ไม่ได้เปิดเลย (กติกาข้อมูลภาพ)' % kinds['image'])
L.append('- ข้อความ PDF ดึงด้วย PyMuPDF ไม่ได้ OCR — ภาพสแกนค้นไม่ได้ · ตาราง/สมการ/รูปในเอกสารอาจอ่านเพี้ยนหรือไม่อยู่ในข้อความ ต้องดูหน้าจริงเมื่อสำคัญ')
L.append('- docx: ข้อความที่ถูกลบในโหมดรอยแก้ **ไม่อยู่** ในไฟล์ที่ค้นได้ (แต่ข้อความที่แทรกอยู่) · คอมเมนต์ถูกต่อท้ายไว้ · ตัวคั่นคำ ZWSP ถูกลบแล้ว')
L.append('- หัวข้อที่แสดงมาจากบุ๊กมาร์ก/สไตล์หัวข้อ/เครื่องหมาย # ของไฟล์เอง — ไฟล์ที่ไม่มีโครงสร้างจะมีแค่ประโยคแรก')
L.append('- ไม่อยู่ในรายการ: `_text_cache/` (ข้อความที่ดึง สร้างระหว่างสแกน) · ไฟล์ที่สร้างหรือแก้หลังการสแกนครั้งล่าสุดจะยังไม่ปรากฏจนกว่าจะรันใหม่')
L.append('- ผมยังไม่ได้อ่านเนื้อหาทุกไฟล์ด้วยโมเดล ตามที่ตกลง (แผนที่ + ค้นข้อความ) · สั่งอ่านละเอียดรายไฟล์ได้แยกต่างหาก')
L.append('- **อัปเดตแผนที่นี้:** สคริปต์อยู่ที่ `tools/map/` รัน `bash tools/map/update_map.sh` (ดู `tools/map/README.md`) — **ไฟล์ในโฟลเดอร์นี้สร้างอัตโนมัติ ถ้าแก้มือแล้วรันใหม่จะถูกเขียนทับ** หมายเหตุที่เขียนมือ (⚑ และคำอธิบายโฟลเดอร์) อยู่ในตัวแปร NOTES และ DIRDESC ของ `render_map.py` ให้แก้ที่นั่น')
open(os.path.join(OUT, '00_ภาพรวม.md'), 'w', encoding='utf-8').write('\n'.join(L))


# ---- ต้นไม้ย่อ ฝังลงใน specs/INDEX.md (ระหว่างเครื่องหมาย TREE:BEGIN/END) ----
def _cnt(prefix):
    n = 0
    for f in F:
        p = f['path']
        if p == prefix or p.startswith(prefix + '/'):
            n += 1
    return n


# (path หรือ None, ข้อความ, ระดับย่อหน้า) — ถ้า path เป็น None จะพิมพ์ข้อความตรงๆ
TREE = [
    ('01_เล่มรายงาน', 'เล่ม ความเห็นอาจารย์ สไลด์', 0),
    ('01_เล่มรายงาน/7_ฉบับแก้ตามประชุม_31ตค', '**เล่มล่าสุด v11** + ประวัติ', 1),
    ('01_เล่มรายงาน/2_ความเห็นอาจารย์', 'ความเห็น/ประชุม/แชตอาจารย์ (2 ไฟล์สแกน)', 1),
    ('01_เล่มรายงาน/1_ฉบับที่ส่งอาจารย์แล้ว', '**ห้ามแก้**', 1),
    (None, '3_ร่างเก่า 4_ไกด์ไลน์ภาควิชา 5_v6–v7 6_สไลด์', 1),
    ('02_สรุปและบันทึกประกอบการเขียน', 'สรุปเล่ม v11 เชิงลึก (ที่ราก) · การ์ตูน · โน้ต', 0),
    ('02_สรุปและบันทึกประกอบการเขียน/2_บันทึกการตัดสินใจและโน้ตเขียนเล่ม', '**โน้ต G1–G8** · ข้อเสนอ 10 พ.ย. · ตารางเกณฑ์ 3.7', 1),
    ('03_เปเปอร์งานวิจัย', 'เปเปอร์/มาตรฐานต้นฉบับ **ห้ามแก้**', 0),
    ('03_เปเปอร์งานวิจัย/2_เกณฑ์ตรวจสอบสะพาน', 'BMMS · เอกสาร T-BHI · AASHTO · JSCE ฯลฯ', 1),
    ('03_เปเปอร์งานวิจัย/1_บริบทโครงการ', 'วช.68 · โปรเจกต์รุ่นพี่', 1),
    (None, '0_ 3_–7_ เปเปอร์ที่คัด/AI/โมเดล (6_ สแกนเกือบทั้งหมด)', 1),
    ('04_ภาพและข้อมูลสนาม', 'แค่ชิ้นงานพิมพ์ 3 มิติ (ภาพสำรวจ/Agisoft ไม่อยู่ในเครื่อง)', 0),
    ('05_โค้ดและการทดลอง', 'โค้ด ทดลอง แผน', 0),
    ('05_โค้ดและการทดลอง/ศึกษาโดรน_และวัดระยะเลเซอร์', 'research_notes · src', 1),
    ('05_โค้ดและการทดลอง/แผนละเอียด_7ธค', 'แผน 4 เรื่อง (ร่าง)', 1),
    (None, 'ทดลอง_YOLO_* = แผนเก่า', 1),
    ('06_บันทึกงานรายวัน', 'บันทึกรายวัน', 0),
    ('07_สำหรับผู้ดูแลและ_Claude', '**rule_of_tune.md** · ที่เหลือเก่า', 0),
    ('specs', 'ดัชนีนี้ · ฉบับย่อ · แผนที่ไฟล์/', 0),
    ('tools', 'teaching/ · map/', 0),
    ('thai-docx-skill', 'สกิล docx (ซ้ำ tools/teaching)', 0),
    ('เล่มใหม่_2026-10-24', 'docx 2 ไฟล์ (ยังไม่ตรวจเนื้อหา)', 0),
]
ngroups = len(set(tuple(sorted([p] + o)) for p, o in DUP.items()))
nscan = sum(1 for f in pdfs if f.get('text_layer') != 'text')
tl = ['<!-- TREE:BEGIN (สร้างอัตโนมัติโดย tools/map/render_map.py — ห้ามแก้มือในบล็อกนี้) -->',
      '## ต้นไม้โฟลเดอร์ย่อ (สแกน %s · รายละเอียด: `แผนที่ไฟล์/00_ภาพรวม.md` · อัปเดต: `bash tools/map/update_map.sh`)' % BUILT[:10]]
for path, desc, lvl in TREE:
    ind = '  ' * lvl
    if path is None:
        tl.append('%s- %s' % (ind, desc))
    else:
        nm = path.split('/')[-1] if lvl else path
        tl.append('%s- `%s/` %d ไฟล์ — %s' % (ind, nm, _cnt(path), desc))
_rootf = [f['path'] for f in F if '/' not in f['path']]
tl.append('- ราก (%d ไฟล์): %s%s' % (len(_rootf), ' · '.join((x if len(x) <= 30 else x[:28] + '…') for x in _rootf[:10]), ' · …' if len(_rootf) > 10 else ''))
_treetops = {q for q, _, l in TREE if q and l == 0}
_others = [(t, e['n']) for t, e in tops.items() if t != '(ราก)' and t not in _treetops]
if _others:
    tl.append('- โฟลเดอร์อื่นที่ไม่อยู่ในรายการข้างบน: ' + ' · '.join('`%s/` %d ไฟล์' % (t, n) for t, n in _others))
tl.append('- `rawdata/` ภาพโดรน %d ไฟล์ %.0f GB ห้าม git/เปิดภาพ/อัป · `_text_cache/` ข้อความ PDF/docx/pptx ไว้ Grep (ไม่ขึ้น git)' % (rawn, rawb / 1e9))
tl.append('- ระวัง: PDF สแกน %d ไฟล์ค้นไม่ได้ · ไฟล์ซ้ำทุกไบต์ %d กลุ่ม (รายการเต็มในแผนที่ข้อ 4–5)' % (nscan, ngroups))
IDX = os.path.join(os.path.dirname(OUT), 'INDEX.md')
if os.path.exists(IDX):
    s = open(IDX, encoding='utf-8', newline='').read()
    m = re.search(r'<!-- TREE:BEGIN.*?<!-- TREE:END -->', s, re.S)
    if m:
        new = '\n'.join(tl) + '\n<!-- TREE:END -->'
        if '\r\n' in s:
            new = new.replace('\n', '\r\n')
        s2 = s[:m.start()] + new + s[m.end():]
        if s2 != s:
            open(IDX, 'w', encoding='utf-8', newline='').write(s2)
        print('INDEX tree updated: %d bytes (block), INDEX total %d bytes' % (len(new.encode('utf-8')), len(s2.encode('utf-8'))))
    else:
        print('INDEX: ไม่พบเครื่องหมาย TREE:BEGIN/END — ข้ามการฝังต้นไม้')
print('cover', cover, 'groups', c1, c2, c3, c4, c5)
