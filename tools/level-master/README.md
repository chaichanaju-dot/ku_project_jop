# Level Master (ตัวตรวจจับ ▽ ระดับ + ผังลำดับการทำงาน)

งานของวา 11 ธ.ค. 2569 สำหรับ Level Master ของ Constistant

- `level-mark-detector/` — crate Rust ตรวจจับ ▽ ระดับบนหน้า section/detail และเชื่อมกับชื่อหน้า
  - `cargo test` (9 ข้อ ผ่านบนภาพสังเคราะห์ ยังไม่เคยทดสอบกับหน้าแบบจริง)
  - ใช้: `level-mark-detector หน้า.png --page 15 --name "ผัง คาน,พื้นชั้นที่ 3" --type plan_structure`
  - หลายหน้า: `--manifest pages.json`
  - ไม่อ่านตัวเลขข้างเครื่องหมาย ส่ง `label_box` ให้โมเดลหรือ OCR อ่านต่อ
- `workflow/` — ผังลำดับการทำงาน (PDF A4 หน้าเดียว + HTML ต้นฉบับ) อ้างอิง Constistant main 1c692da

โค้ดต้นฉบับอยู่ใน worktree ของ Constistant branch `wa/pipeline-fixes-2026-12-11` (commit ในเครื่อง ยังไม่ push)