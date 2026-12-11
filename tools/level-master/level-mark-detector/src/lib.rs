//! Level-mark (â–½) detector for section / detail drawing pages.
//!
//! Finds downward-pointing triangles in a grayscale page image, two ways:
//!   * `outline` â€“ a triangular *hole* (enclosed background region). Works even when the
//!     triangle's strokes touch a long level line or text, because the hole stays separate.
//!   * `solid`   â€“ a filled dark triangular blob.
//!
//! It does NOT read the number next to the mark. It returns the tip position and a
//! `label_box` (where the printed level usually is) so a model/OCR can read it afterwards.

pub mod page;

use serde::Serialize;

#[derive(Debug, Clone, Copy)]
pub struct Params {
    /// Pixel is "ink" when gray < threshold. `None` = Otsu.
    pub threshold: Option<u8>,
    pub min_side: u32,
    pub max_side: u32,
}

impl Default for Params {
    fn default() -> Self {
        Params { threshold: None, min_side: 8, max_side: 140 }
    }
}

#[derive(Debug, Clone, Serialize, PartialEq)]
pub struct Mark {
    pub kind: &'static str, // "outline" | "solid"
    pub x: u32,
    pub y: u32,
    pub w: u32,
    pub h: u32,
    /// Bottom tip of the triangle.
    pub tip: (f32, f32),
    /// Box to the right of the mark where the printed level normally sits: (x, y, w, h).
    pub label_box: (u32, u32, u32, u32),
    pub score: f32,
}

pub fn otsu(gray: &[u8]) -> u8 {
    let mut hist = [0u64; 256];
    for &g in gray {
        hist[g as usize] += 1;
    }
    let total = gray.len() as f64;
    let sum_all: f64 = hist.iter().enumerate().map(|(i, &c)| i as f64 * c as f64).sum();
    let (mut sum_b, mut w_b, mut best, mut thr) = (0.0, 0.0, -1.0, 128u8);
    for t in 0..256 {
        w_b += hist[t] as f64;
        if w_b == 0.0 {
            continue;
        }
        let w_f = total - w_b;
        if w_f == 0.0 {
            break;
        }
        sum_b += t as f64 * hist[t] as f64;
        let (m_b, m_f) = (sum_b / w_b, (sum_all - sum_b) / w_f);
        let var = w_b * w_f * (m_b - m_f) * (m_b - m_f);
        if var > best {
            best = var;
            thr = t as u8;
        }
    }
    thr
}

/// 4-connected components of pixels equal to `target` in `mask` (w*h).
/// Returns per-component pixel lists plus a flag telling whether it touches the image border.
fn components(mask: &[bool], w: usize, h: usize, target: bool) -> Vec<(Vec<(u32, u32)>, bool)> {
    let mut seen = vec![false; w * h];
    let mut out = Vec::new();
    let mut stack = Vec::new();
    for sy in 0..h {
        for sx in 0..w {
            let i = sy * w + sx;
            if seen[i] || mask[i] != target {
                continue;
            }
            let mut px = Vec::new();
            let mut border = false;
            seen[i] = true;
            stack.push((sx, sy));
            while let Some((x, y)) = stack.pop() {
                px.push((x as u32, y as u32));
                if x == 0 || y == 0 || x + 1 == w || y + 1 == h {
                    border = true;
                }
                let mut push = |nx: usize, ny: usize| {
                    let j = ny * w + nx;
                    if !seen[j] && mask[j] == target {
                        seen[j] = true;
                        stack.push((nx, ny));
                    }
                };
                if x > 0 { push(x - 1, y); }
                if y > 0 { push(x, y - 1); }
                if x + 1 < w { push(x + 1, y); }
                if y + 1 < h { push(x, y + 1); }
            }
            out.push((px, border));
        }
    }
    out
}

/// Score how much a pixel set looks like a downward triangle (0..1, 0 = not). `None` = rejected.
fn downward_triangle_score(px: &[(u32, u32)], p: &Params) -> Option<(u32, u32, u32, u32, f32, f32, f32)> {
    let (mut x0, mut y0, mut x1, mut y1) = (u32::MAX, u32::MAX, 0, 0);
    for &(x, y) in px {
        x0 = x0.min(x); y0 = y0.min(y); x1 = x1.max(x); y1 = y1.max(y);
    }
    let (w, h) = (x1 - x0 + 1, y1 - y0 + 1);
    if w < p.min_side || h < p.min_side || w > p.max_side || h > p.max_side {
        return None;
    }
    let (wf, hf) = (w as f32, h as f32);
    let aspect = hf / wf;
    if !(0.6..=1.25).contains(&aspect) {
        return None;
    }
    let fill = px.len() as f32 / (wf * hf);
    if !(0.38..=0.62).contains(&fill) {
        return None;
    }
    // row widths (count of pixels per row) must shrink from top to bottom
    let mut rows = vec![0u32; h as usize];
    let (mut sx, mut sy) = (0f64, 0f64);
    for &(x, y) in px {
        rows[(y - y0) as usize] += 1;
        sx += x as f64;
        sy += y as f64;
    }
    let n = px.len() as f64;
    let cx = ((sx / n) as f32 - x0 as f32) / wf; // ~0.5
    let cy = ((sy / n) as f32 - y0 as f32) / hf; // ~0.333 for â–½
    if (cx - 0.5).abs() > 0.1 || !(0.26..=0.41).contains(&cy) {
        return None;
    }
    let third = (h as usize / 3).max(1);
    let top: f32 = rows[..third].iter().sum::<u32>() as f32 / third as f32;
    let bot: f32 = rows[rows.len() - third..].iter().sum::<u32>() as f32 / third as f32;
    if top < 0.6 * wf || bot > 0.45 * wf || top < 1.8 * bot.max(1.0) {
        return None;
    }
    let score = 1.0 - ((fill - 0.5).abs() / 0.12 + (cx - 0.5).abs() / 0.1 + (cy - 0.333).abs() / 0.08) / 3.0;
    Some((x0, y0, w, h, score.clamp(0.0, 1.0), cx, cy))
}

/// Detect â–½ marks in a row-major 8-bit grayscale buffer.
fn morph3(src: &[bool], w: usize, h: usize, all: bool) -> Vec<bool> {
    let mut out = vec![false; w * h];
    for y in 0..h {
        for x in 0..w {
            let mut hit_any = false;
            let mut hit_all = true;
            for dy in -1i32..=1 {
                for dx in -1i32..=1 {
                    let (nx, ny) = (x as i32 + dx, y as i32 + dy);
                    let v = nx >= 0 && ny >= 0 && (nx as usize) < w && (ny as usize) < h && src[ny as usize * w + nx as usize];
                    hit_any |= v;
                    hit_all &= v;
                }
            }
            out[y * w + x] = if all { hit_all } else { hit_any };
        }
    }
    out
}
fn erode3(src: &[bool], w: usize, h: usize) -> Vec<bool> { morph3(src, w, h, true) }
fn dilate3(src: &[bool], w: usize, h: usize) -> Vec<bool> { morph3(src, w, h, false) }

pub fn detect(gray: &[u8], w: usize, h: usize, p: &Params) -> Vec<Mark> {
    assert_eq!(gray.len(), w * h);
    let thr = p.threshold.unwrap_or_else(|| otsu(gray));
    // Otsu's t separates "<= t" (dark class) from "> t"; an explicit threshold uses the same rule
    let ink: Vec<bool> = gray.iter().map(|&g| g <= thr).collect();
    let mut marks = Vec::new();
    let mut push = |kind: &'static str, px: &[(u32, u32)]| {
        if let Some((x, y, bw, bh, score, _, _)) = downward_triangle_score(px, p) {
            marks.push(Mark {
                kind,
                x, y, w: bw, h: bh,
                tip: (x as f32 + bw as f32 / 2.0, (y + bh) as f32),
                label_box: (x + bw, y.saturating_sub(bh / 2), (bw * 6).min(w as u32), bh * 2),
                score,
            });
        }
    };
    // outline: enclosed background holes
    for (px, border) in components(&ink, w, h, false) {
        if !border && px.len() >= 12 {
            push("outline", &px);
        }
    }
    // solid: dark blobs. An opening (erode+dilate 3x3) first cuts thin lines (<=2 px) that a solid
    // triangle is often drawn on, so it separates from the level line instead of merging into it.
    let opened = dilate3(&erode3(&ink, w, h), w, h);
    for (px, _) in components(&opened, w, h, true) {
        push("solid", &px);
    }
    // an outline mark's inner hole and its solid ring can both fire; keep the better of overlapping ones
    marks.sort_by(|a, b| b.score.partial_cmp(&a.score).unwrap());
    let mut kept: Vec<Mark> = Vec::new();
    for m in marks {
        let dup = kept.iter().any(|k| {
            let (dx, dy) = ((k.tip.0 - m.tip.0).abs(), (k.tip.1 - m.tip.1).abs());
            dx < k.w.max(m.w) as f32 && dy < k.h.max(m.h) as f32 * 1.2
        });
        if !dup {
            kept.push(m);
        }
    }
    kept.sort_by_key(|m| (m.y, m.x));
    kept
}

#[cfg(test)]
mod tests {
    use super::*;

    fn canvas(w: usize, h: usize) -> Vec<u8> { vec![255; w * h] }

    fn inside_down(px: f32, py: f32, cx: f32, top: f32, side: f32, hgt: f32) -> bool {
        // downward triangle: top edge at y=top width=side, apex at y=top+hgt
        if py < top || py > top + hgt { return false; }
        let half = side / 2.0 * (1.0 - (py - top) / hgt);
        (px - cx).abs() <= half
    }

    fn fill_tri(img: &mut [u8], w: usize, cx: f32, top: f32, side: f32, hgt: f32, v: u8) {
        for (i, g) in img.iter_mut().enumerate() {
            let (x, y) = ((i % w) as f32, (i / w) as f32);
            if inside_down(x, y, cx, top, side, hgt) { *g = v; }
        }
    }

    fn outline_tri(img: &mut [u8], w: usize, cx: f32, top: f32, side: f32, hgt: f32) {
        fill_tri(img, w, cx, top, side, hgt, 0);
        // carve the inside back to white â†’ ring of ~3px
        fill_tri(img, w, cx, top + 4.0, side - 12.0, hgt - 7.0, 255);
    }

    fn line(img: &mut [u8], w: usize, y: usize, x0: usize, x1: usize) {
        for x in x0..x1 { img[y * w + x] = 0; img[(y + 1) * w + x] = 0; }
    }

    #[test]
    fn finds_solid_triangle() {
        let (w, h) = (200, 120);
        let mut img = canvas(w, h);
        fill_tri(&mut img, w, 60.0, 30.0, 30.0, 26.0, 0);
        let m = detect(&img, w, h, &Params::default());
        assert_eq!(m.len(), 1, "{m:?}");
        assert_eq!(m[0].kind, "solid");
        assert!((m[0].tip.0 - 60.0).abs() < 3.0 && (m[0].tip.1 - 56.0).abs() < 3.0);
    }

    #[test]
    fn finds_outline_triangle_even_when_attached_to_a_long_line() {
        let (w, h) = (400, 140);
        let mut img = canvas(w, h);
        outline_tri(&mut img, w, 120.0, 40.0, 40.0, 34.0);
        line(&mut img, w, 40, 10, 390); // long level line along the top edge touching the triangle
        let m = detect(&img, w, h, &Params::default());
        assert_eq!(m.len(), 1, "{m:?}");
        assert_eq!(m[0].kind, "outline");
        assert!((m[0].tip.0 - 120.0).abs() < 4.0);
    }

    #[test]
    fn finds_solid_triangle_sitting_on_a_level_line() {
        let (w, h) = (400, 140);
        let mut img = canvas(w, h);
        fill_tri(&mut img, w, 120.0, 40.0, 40.0, 34.0, 0);
        line(&mut img, w, 40, 10, 390);
        let m = detect(&img, w, h, &Params::default());
        assert_eq!(m.len(), 1, "{m:?}");
        assert!((m[0].tip.0 - 120.0).abs() < 5.0 && (m[0].tip.1 - 74.0).abs() < 5.0, "{m:?}");
    }

    #[test]
    fn rejects_upward_triangle_square_and_circle() {
        let (w, h) = (300, 120);
        let mut img = canvas(w, h);
        // upward triangle (flip of the downward one)
        for y in 20..50usize {
            let half = (y - 20) as f32 / 30.0 * 15.0;
            for x in 0..300usize {
                if (x as f32 - 40.0).abs() <= half { img[y * w + x] = 0; }
            }
        }
        // square
        for y in 20..50 { for x in 100..130 { img[y * w + x] = 0; } }
        // circle
        for y in 0..h { for x in 0..w {
            let (dx, dy) = (x as f32 - 200.0, y as f32 - 35.0);
            if dx * dx + dy * dy <= 15.0 * 15.0 { img[y * w + x] = 0; }
        } }
        assert!(detect(&img, w, h, &Params::default()).is_empty());
    }

    #[test]
    fn finds_several_marks_sorted_top_to_bottom() {
        let (w, h) = (300, 300);
        let mut img = canvas(w, h);
        fill_tri(&mut img, w, 60.0, 200.0, 28.0, 24.0, 0);
        fill_tri(&mut img, w, 60.0, 40.0, 28.0, 24.0, 0);
        outline_tri(&mut img, w, 180.0, 120.0, 40.0, 34.0);
        let m = detect(&img, w, h, &Params::default());
        assert_eq!(m.len(), 3, "{m:?}");
        assert!(m[0].y < m[1].y && m[1].y < m[2].y);
    }

    #[test]
    fn blank_page_has_no_marks() {
        assert!(detect(&canvas(100, 100), 100, 100, &Params::default()).is_empty());
    }
}
