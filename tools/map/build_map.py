# build_map.py — สร้างข้อมูลแผนที่ไฟล์ของโปรเจกต์ (อ่านอย่างเดียว ไม่แก้ไฟล์ต้นฉบับ)
# ใช้: python -I build_map.py <root> <cache_dir> <out_json>
# - PDF/docx/pptx: ดึงข้อความเป็นไฟล์ .txt ใน cache_dir (มีเลขหน้า/สไลด์กำกับ) ไว้ให้ค้นด้วย Grep
# - ไฟล์ข้อความ: บันทึกหัวข้อ+เลขบรรทัด (ไม่ copy ลง cache เพราะ Grep ค้นต้นฉบับได้เลย)
# - ภาพ/ไฟล์อื่น: บันทึกที่อยู่ ขนาด เท่านั้น ไม่เปิดดู
# - rawdata/: นับสถิติเท่านั้น ไม่อ่านเนื้อหา ไม่อ่าน EXIF
import os, sys, json, re, hashlib, zipfile, time, traceback
from xml.etree import ElementTree as ET
import pymupdf

pymupdf.TOOLS.mupdf_display_errors(False)

ROOT, CACHE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
SKIP_ANYWHERE = {'.git', '__pycache__', '.vscode', 'node_modules', '_text_cache'}
TEXT_EXT = {'.md', '.txt', '.py', '.sh', '.html', '.css', '.json', '.yaml', '.yml', '.csv', '.mjs', '.js'}
IMG_EXT = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp', '.tif', '.tiff'}
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
ZW = re.compile('[​‌‍﻿]')


def clean(s):
    return ZW.sub('', s or '')


def squash(s, n):
    s = re.sub(r'\s+', ' ', clean(s)).strip()
    return s[:n]


def cache_write(rel, text):
    p = os.path.join(CACHE, rel + '.txt')
    try:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(text)
        return rel + '.txt'
    except Exception:
        h = hashlib.sha1(rel.encode('utf-8')).hexdigest()[:16]
        p2 = os.path.join(CACHE, '_long', h + '.txt')
        os.makedirs(os.path.dirname(p2), exist_ok=True)
        with open(p2, 'w', encoding='utf-8') as f:
            f.write('SOURCE: ' + rel + '\n' + text)
        return '_long/' + h + '.txt'


def do_pdf(path, rel):
    r = {}
    doc = pymupdf.open(path)
    if doc.is_encrypted and not doc.authenticate(''):
        return {'error': 'encrypted'}
    r['pages'] = len(doc)
    meta = doc.metadata or {}
    r['meta_title'] = squash(meta.get('title'), 200)
    r['meta_author'] = squash(meta.get('author'), 120)
    try:
        toc = doc.get_toc()
    except Exception:
        toc = []
    r['toc_n'] = len(toc)
    r['toc'] = [[l, squash(t, 120), p] for l, t, p in toc[:80]]
    parts, with_text, first = [], 0, ''
    for i in range(len(doc)):
        try:
            t = clean(doc[i].get_text())
        except Exception:
            t = ''
        if len(t.strip()) > 50:
            with_text += 1
            if not first:
                first = squash(t, 600)
        parts.append('\n=====PAGE %d=====\n%s' % (i + 1, t))
    r['pages_with_text'] = with_text
    frac = with_text / max(1, len(doc))
    r['text_layer'] = 'text' if frac >= 0.8 else ('partial' if frac >= 0.2 else 'scan_or_empty')
    r['first_text'] = first
    r['cache'] = cache_write(rel, ''.join(parts))
    doc.close()
    return r


def do_docx(path, rel):
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read('word/document.xml'))
    lines, heads = [], []
    for idx, p in enumerate(root.iter(W + 'p')):
        st = None
        e = p.find(W + 'pPr/' + W + 'pStyle')
        if e is not None:
            st = e.get(W + 'val')
        text = clean(''.join(t.text or '' for t in p.iter(W + 't')))
        if not text.strip():
            continue
        is_h = bool(st) and ('eading' in st or st in ('Title', 'a3'))
        if is_h:
            heads.append([len(lines) + 1, st, squash(text, 120)])
            lines.append('[H:%s] %s' % (st, text))
        else:
            lines.append(text)
    n_ins = sum(1 for _ in root.iter(W + 'ins'))
    n_del = sum(1 for _ in root.iter(W + 'del'))
    comments = []
    if 'word/comments.xml' in z.namelist():
        c = ET.fromstring(z.read('word/comments.xml'))
        for cm in c.iter(W + 'comment'):
            who = cm.get(W + 'author')
            txt = clean(''.join(t.text or '' for t in cm.iter(W + 't')))
            comments.append('[COMMENT by %s] %s' % (who, txt))
    body = '\n'.join(lines)
    if comments:
        body += '\n\n=====COMMENTS=====\n' + '\n'.join(comments)
    r = {
        'paragraphs': len(lines), 'headings_n': len(heads), 'headings': heads[:80],
        'tracked_ins': n_ins, 'tracked_del': n_del, 'comments': len(comments),
        'first_text': squash(' '.join(lines[:6]), 500),
    }
    r['cache'] = cache_write(rel, body)
    return r


def do_pptx(path, rel):
    z = zipfile.ZipFile(path)
    slides = sorted([n for n in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml$', n)],
                    key=lambda n: int(re.search(r'(\d+)', n.split('/')[-1]).group(1)))
    parts, titles = [], []
    for k, n in enumerate(slides, 1):
        root = ET.fromstring(z.read(n))
        txt = [clean(t.text or '') for t in root.iter(A + 't')]
        txt = [t for t in txt if t.strip()]
        parts.append('\n=====SLIDE %d=====\n%s' % (k, '\n'.join(txt)))
        titles.append([k, squash(' | '.join(txt[:2]), 100)])
    notes = sorted([n for n in z.namelist() if re.match(r'ppt/notesSlides/notesSlide\d+\.xml$', n)])
    for n in notes:
        root = ET.fromstring(z.read(n))
        txt = [clean(t.text or '') for t in root.iter(A + 't')]
        txt = [t for t in txt if t.strip()]
        if txt:
            parts.append('\n=====NOTES %s=====\n%s' % (n.split('/')[-1], '\n'.join(txt)))
    r = {'slides': len(slides), 'slide_titles': titles[:60], 'notes_files': len(notes)}
    r['cache'] = cache_write(rel, ''.join(parts))
    return r


def do_text(path, ext):
    raw = open(path, 'rb').read()
    s = raw.decode('utf-8-sig', errors='replace')
    lines = s.split('\n')
    r = {'lines': len(lines), 'chars': len(s)}
    nonempty = [squash(l, 160) for l in lines if l.strip()][:3]
    r['first_lines'] = nonempty
    if ext == '.md':
        hs = []
        for i, l in enumerate(lines, 1):
            m = re.match(r'^(#{1,6})\s+(.*)', l)
            if m:
                hs.append([i, len(m.group(1)), squash(m.group(2), 110)])
        r['headings_n'] = len(hs)
        r['headings'] = [h for h in hs if h[1] <= 3][:70]
    elif ext == '.py':
        r['defs'] = len(re.findall(r'^\s*def ', s, re.M))
        r['classes'] = len(re.findall(r'^\s*class ', s, re.M))
        m = re.search(r'("""|\'\'\')(.*?)\1', s, re.S)
        if m:
            r['docstring'] = squash(m.group(2), 220)
    elif ext == '.html':
        t = re.search(r'<title>(.*?)</title>', s, re.S | re.I)
        r['title'] = squash(t.group(1), 150) if t else ''
        hs = re.findall(r'<h([1-3])[^>]*>(.*?)</h\1>', s, re.S | re.I)
        r['headings'] = [[int(a), squash(re.sub('<[^>]+>', '', b), 90)] for a, b in hs[:25]]
    return r


def sha1(path):
    h = hashlib.sha1()
    with open(path, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 20), b''):
            h.update(blk)
    return h.hexdigest()


files, errors = [], []
t0 = time.time()
for dp, dns, fns in os.walk(ROOT):
    rel_dir = os.path.relpath(dp, ROOT).replace('\\', '/')
    dns[:] = [d for d in dns if d not in SKIP_ANYWHERE and not (rel_dir == '.' and d == 'rawdata')]
    for fn in fns:
        full = os.path.join(dp, fn)
        rel = (fn if rel_dir == '.' else rel_dir + '/' + fn)
        ext = os.path.splitext(fn)[1].lower()
        try:
            st = os.stat(full)
        except Exception as e:
            errors.append([rel, 'stat', str(e)])
            continue
        rec = {'path': rel, 'ext': ext or fn, 'size': st.st_size,
               'mtime': time.strftime('%Y-%m-%d', time.localtime(st.st_mtime))}
        try:
            rec['sha1'] = sha1(full)
        except Exception as e:
            errors.append([rel, 'sha1', str(e)])
        try:
            if ext == '.pdf':
                rec.update(do_pdf(full, rel)); rec['kind'] = 'pdf'
            elif ext == '.docx':
                rec.update(do_docx(full, rel)); rec['kind'] = 'docx'
            elif ext == '.pptx':
                rec.update(do_pptx(full, rel)); rec['kind'] = 'pptx'
            elif ext in TEXT_EXT or fn.startswith('.git'):
                rec.update(do_text(full, ext)); rec['kind'] = 'text'
            elif ext in IMG_EXT:
                rec['kind'] = 'image'
            else:
                rec['kind'] = 'other'
        except Exception as e:
            rec['error'] = '%s: %s' % (type(e).__name__, e)
            errors.append([rel, 'parse', rec['error']])
        files.append(rec)
    if len(files) % 50 == 0:
        print('progress', len(files), round(time.time() - t0), 's', flush=True)

# rawdata: นับสถิติเท่านั้น
raw = {}
rr = os.path.join(ROOT, 'rawdata')
if os.path.isdir(rr):
    for dp, dns, fns in os.walk(rr):
        rel = os.path.relpath(dp, rr).replace('\\', '/')
        top = '(root)' if rel == '.' else rel.split('/')[0]
        d = raw.setdefault(top, {'files': 0, 'bytes': 0, 'ext': {}})
        for fn in fns:
            try:
                sz = os.path.getsize(os.path.join(dp, fn))
            except Exception:
                sz = 0
            e = os.path.splitext(fn)[1].lower() or '(none)'
            d['files'] += 1
            d['bytes'] += sz
            d['ext'][e] = d['ext'].get(e, 0) + 1

json.dump({'built': time.strftime('%Y-%m-%d %H:%M'), 'root': ROOT, 'files': files,
           'rawdata': raw, 'errors': errors}, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
print('DONE files=%d errors=%d secs=%d' % (len(files), len(errors), time.time() - t0), flush=True)
