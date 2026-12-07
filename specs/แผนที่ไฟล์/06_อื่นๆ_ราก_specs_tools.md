# แผนที่ไฟล์ — ราก และโฟลเดอร์อื่นนอก 01–05 (06_, 07_, specs/, tools/, thai-docx-skill/, .claude/ และโฟลเดอร์ใหม่ใดๆ)

> สร้างอัตโนมัติจากการอ่านไฟล์จริง เมื่อ 2026-12-07 13:54 · โฟลเดอร์ใหม่ที่ไม่รู้จักถูกรวมไว้ที่นี่อัตโนมัติ
> ⚑ = หมายเหตุที่ตรวจแล้ว · ⧉ = ไฟล์เหมือนกันทุกไบต์ · "ค้นข้อความ" = ไฟล์ข้อความที่ดึงไว้ให้ Grep (ไม่ได้อ่านเนื้อหาด้วยโมเดลทั้งหมด) · รายการนี้ **ไม่ใช่สรุปเนื้อหา** ใช้บอกว่าอยู่ที่ไหนแล้วเปิดต้นฉบับ

## `.claude`  (1 ไฟล์ · 131 B)

- **settings.json** · 131 B · แก้ล่าสุด 2026-09-28 · json 10 บรรทัด · เริ่มด้วย: {

## `.claude/skills/thai-docx`  (1 ไฟล์ · 14 KB)

- **SKILL.md** · 14 KB · แก้ล่าสุด 2026-11-03 · md 287 บรรทัด · หัวข้อ: L8 /thai-docx — Thai academic Word (.docx) render pipeline, Empire house ; L30 Quick invocation; L35 Phase A — md → base docx (segment + pandoc + thaiDistribute + font + s; L38 Phase B — apply the house style in place (captions, 14pt, spacing, cen; L46 Running from outside Empire; L69 Pipeline; L71 Phase A — `render_chapter_docx.sh` (base docx); L82 Phase B — `apply_house_style.sh` (house style, in place, ordered); L98 Phase A' — a docx somebody else typed (no markdown source); L129 The one hard rule: string-edit, never XML-parse (for Phase B)
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/.claude/skills/thai-docx/SKILL.md`

## `(ราก)`  (9 ไฟล์ · 946 KB)
_ไฟล์ที่รากโปรเจกต์: CLAUDE.md (กติกา โหลดอัตโนมัติ), PLAN.md (แผนรออนุมัติ), 00_เริ่มตรงนี้.md, ความเห็นต่อร่างเล่ม 25 ต.ค._

- **.gitignore** · 3 KB · แก้ล่าสุด 2026-12-07 · gitignore 53 บรรทัด · เริ่มด้วย: # OS junk
- **00_เริ่มตรงนี้.md** · 13 KB · แก้ล่าสุด 2026-12-07 · md 74 บรรทัด · หัวข้อ: L1 00 เริ่มตรงนี้; L8 อยากทำอะไร → ไปที่ไหน; L31 แผนผังทั้งหมด; L69 ข้อควรระวัง
  - ⚑ แผนที่เก่า บางส่วนล้าสมัย (ยังมี YOLO26-seg แยกชิ้นส่วน)
- **CLAUDE.md** · 104 KB · แก้ล่าสุด 2026-12-07 · md 301 บรรทัด · หัวข้อ: L1 CLAUDE.md — โครงงาน T-BHI (KU 203499); L10 1. โครงงานนี้คืออะไร (สั้นที่สุด); L21 คน; L27 สถานะ ณ 7 พ.ย. 2569; L37 2. กฎที่ต้องทำตามเสมอ; L55 ดัชนี specs/ (โหลดอัตโนมัติด้วย import — ต้องรักษา INDEX.md ให้สั้น ตอ; L59 ภาษา/รูปแบบเล่ม (กติกาของอาจารย์ 10 ต.ค. + ประชุม 31 ต.ค.); L70 3. ระบบที่เสนอ (pipeline ตามเล่ม v9 — เทียบกับ PDF v11 แล้ว 7 พ.ย. ไม่; L88 ชิ้นส่วน 5 ประเภท / ความเสียหาย 6 ประเภท; L94 4. สะพานกรณีศึกษาและข้อมูล
- **PLAN.md** · 23 KB · แก้ล่าสุด 2026-12-07 · md 65 บรรทัด · หัวข้อ: L1 PLAN.md — แผนงานคำนวณ/ออกแบบที่รอผู้ใช้ตรวจก่อนลงมือ; L6 แผนปัจจุบัน; L8 แผนละเอียด 4 เรื่อง (ติดป้าย · เทรน VLM · ใช้ SAM · ออกแบบโปรแกรม T-BH; L14 โปรแกรมคำนวณ 2 วิธีคู่กัน (ก/ข) — ดูรายละเอียดเพิ่มที่ `05_…/แผนละเอีย; L15 โปรแกรมคำนวณ 2 วิธีคู่กัน: ก (ค่าต่ำสุด) + ข (ถ่วงพื้นที่) — เสนอเมื่อ; L45 แม่แบบแผน (คัดลอกไปใช้); L47 [ชื่องาน] — เสนอเมื่อ ปปปป-ดด-วว · สถานะ: รออนุมัติ / อนุมัติแล้ว / ปร; L56 งานที่คาดว่าจะต้องเขียนแผน (จากแผนงานตาราง 3.5 — ยังไม่ได้เสนอ); L63 ประวัติ
- **ความเห็นต่อร่างเล่ม Pre-project 2026-10-25.docx** · 426 KB · แก้ล่าสุด 2026-11-10 · docx 29 ย่อหน้า · เริ่มด้วย: พวกเราครับ ผมอ่านร่างเล่ม Pre-project บทที่ 1 ถึง 3 แล้ว ภาพรวมดีมาก แก้ตามความเห็นเรื่องสารบัญเกือบครบ อ้างอิงครบและเป็นงานล่าสุด ตาราง 2.9 · ค้นข้อความ: `_text_cache/ความเห็นต่อร่างเล่ม Pre-project 2026-10-25.docx.txt`
- **ตารางแบ่งหน่วยกิตรายวิชา_2026-12-02.xlsx** · 13 KB · แก้ล่าสุด 2026-12-07 · ไฟล์ชนิด .xlsx (ไม่ได้เปิดอ่าน)
- **วิชาที่ลงทั้งหมด_จัดหมวด_2026-12-02_v2.xlsx** · 16 KB · แก้ล่าสุด 2026-12-07 · ไฟล์ชนิด .xlsx (ไม่ได้เปิดอ่าน)
- **วิชาที่ลงทั้งหมด_แยกตามเทอม_2026-12-02.pdf** · 335 KB · แก้ล่าสุด 2026-12-07 · pdf 4 หน้า · ข้อความ: ค้นได้ · metadata: วิชาที่ลงทั้งหมด แยกตามเทอม · หน้าแรก: วิชาแยกตามเทอม # รหัสวิชา ชื่อวิชา หน่วยกิต เกรด/สถานะ เทอม หมวด นับ/นอกหลักสูตร ปีที่ 1 ภาคต้น (ต้น 66 · ปีการศึกษา 2566) 30 01208111 การเขียนแบบวิศวกรรม 3 A ต้น 66 เฉพา · ค้นข้อความ: `_text_cache/วิชาที่ลงทั้งหมด_แยกตามเทอม_2026-12-02.pdf.txt` (มี =====PAGE n=====)
- **วิชาที่ลงทั้งหมด_แยกตามเทอม_2026-12-02_v2.xlsx** · 13 KB · แก้ล่าสุด 2026-12-07 · ไฟล์ชนิด .xlsx (ไม่ได้เปิดอ่าน)

## `06_บันทึกงานรายวัน`  (22 ไฟล์ · 490 KB)
_บันทึกรายวัน (อ่านไฟล์ล่าสุดก่อนเริ่มงาน)_

- **2026-07-19.md** · 12 KB · แก้ล่าสุด 2026-10-30 · md 59 บรรทัด · หัวข้อ: L1 [ช่วงบ่าย-เย็น] Claude — session กับมะขาม; L31 [ช่วงบ่าย-เย็น] Claude — session กับ MK (แยกจากเซสชันข้างบน)
- **2026-07-25.md** · 11 KB · แก้ล่าสุด 2026-10-30 · md 75 บรรทัด · หัวข้อ: L1 2026-07-25; L3 [13:30-21:30] Claude — session กับ MK; L7 งานที่ทำ; L43 ไฟล์ที่เปลี่ยน; L51 ⚠️ ผลกระทบ/ข้อควรระวัง; L62 ค้างไว้ / ทำต่อ
- **2026-08-05.md** · 5 KB · แก้ล่าสุด 2026-10-30 · md 38 บรรทัด · หัวข้อ: L1 2026-08-05; L3 Claude — session กับ MK; L7 ผลลัพธ์; L11 ข้อสรุปหลัก; L19 สิ่งที่ต้องตามต่อ (บทที่ 11 ของ PDF — เปลี่ยนขอบเขตโปรเจกต์ ไม่ใช่แค่ต; L27 3 อย่างที่ควรทำก่อนอย่างอื่น; L33 หมายเหตุ
- **2026-09-04.md** · 4 KB · แก้ล่าสุด 2026-10-30 · md 25 บรรทัด · หัวข้อ: L1 2026-09-04; L3 [ช่วงบ่าย] Claude — session กับมะขาม
- **2026-09-27.md** · 5 KB · แก้ล่าสุด 2026-10-30 · md 26 บรรทัด · หัวข้อ: L1 2026-09-27; L3 [Claude — session กับมะขาม] สร้าง INVENTORY.csv ให้รีโปนี้เป็นครั้งแรก
- **2026-10-09.md** · 9 KB · แก้ล่าสุด 2026-10-30 · md 85 บรรทัด · หัวข้อ: L1 2026-10-09; L3 [~16:00] Claude — session กับมะขาม; L25 [~16:30] Claude — session กับมะขาม; L48 [~21:00] Claude — session กับมะขาม; L69 [~21:30] Claude — session กับมะขาม
- **2026-10-23.md** · 23 KB · แก้ล่าสุด 2026-10-30 · md 185 บรรทัด · หัวข้อ: L1 2026-10-23; L3 [~14:00–14:45] Claude — session กับมะขาม; L28 [~15:00–15:10] Claude — session กับมะขาม (ต่อจากรอบก่อน); L52 [~15:05–15:15] Claude — session กับมะขาม (ต่อ); L69 [~15:10] Claude — session กับมะขาม (ต่อ); L84 [~15:18] Claude — session กับมะขาม (ต่อ); L102 [~15:38] Claude — session กับมะขาม (ต่อ — ปิดรอบ); L120 Claude — ร่างบทที่ 3 เป็น Word (ต่อ); L138 Claude — ร่างบทที่ 3 v2 (ต่อ); L151 Claude — ร่างบทที่ 3 v3 (ต่อ)
- **2026-10-24.md** · 11 KB · แก้ล่าสุด 2026-10-30 · md 60 บรรทัด · หัวข้อ: L1 2026-10-24; L3 [~13:50–14:35] Claude — session กับมะขาม; L25 [16:10–21:20] Claude — session กับมะขาม (เล่ม Pre-project สายใหม่)
- **2026-10-30.md** · 7 KB · แก้ล่าสุด 2026-10-30 · md 36 บรรทัด · หัวข้อ: L1 2026-10-30; L3 [~20:00–21:00] Claude — session กับมะขาม; L20 [~21:00–22:00] Claude — session กับมะขาม (แก้เล่มตามความเห็นอาจารย์)
- **2026-10-31.md** · 22 KB · แก้ล่าสุด 2026-11-03 · md 107 บรรทัด · หัวข้อ: L1 2026-10-31; L3 [~14:30–15:30] Claude — session กับมะขาม (สไลด์ Methodology สำหรับ Pre; L45 [~20:30–20:45] Claude — session กับมะขาม (สรุปประชุมซ้อมพรีเซนต์กับ อ.; L68 [~20:45–21:15] Claude — session กับมะขาม (แก้สไลด์หน้า 11–14 ตามที่อาจ; L93 [~23:00–23:40] Claude — session กับมะขาม (ถามตอบเตรียม Q&A: ที่มาของค่
- **2026-11-01.md** · 10 KB · แก้ล่าสุด 2026-11-03 · md 54 บรรทัด · หัวข้อ: L1 2026-11-01; L3 [~00:00–00:35] Claude — session กับมะขาม (ตรวจที่มารูปในสไลด์ + ใส่อ้า; L23 [~17:40–18:25] Claude — session กับมะขาม (แก้เล่มตามประชุม 31 ต.ค. ด้ว; L38 [~20:40–21:00] Claude — session กับมะขาม (PDF สรุปทั้งงานแบบการ์ตูน ก่
- **2026-11-02.md** · 14 KB · แก้ล่าสุด 2026-11-03 · md 65 บรรทัด · หัวข้อ: L1 2026-11-02; L3 [~10:00–11:50] Claude — session กับมะขาม (เตรียมตอบคำถามก่อนพรีเซนต์ +; L26 [~13:20–14:00] Claude — session กับมะขาม (เล่ม v8: LLM → VLM + ลบ PDF ; L48 [~14:00–14:40] Claude — session กับมะขาม (ชื่อเรื่องใหม่จากแชตอาจารย์ 
- **2026-11-03.md** · 22 KB · แก้ล่าสุด 2026-11-03 · md 83 บรรทัด · หัวข้อ: L1 2026-11-03; L3 [~17:35–17:45] Claude — session กับมะขาม (รูป 3.3 เพิ่มขั้นประเมินสภาพ; L12 [~18:00–18:40] Claude — session กับมะขาม (ตรวจเล่ม v8 + จดรายการรอแก้); L25 [~19:00–19:30] Claude — session กับมะขาม (อ่านไฟล์ v8 ที่มะขามเซฟเอง); L35 [~19:30–19:41] Claude — session กับมะขาม (เล่ม v9: แก้ตามที่จดไว้ + Tr; L55 [~19:45–20:09] Claude — session กับมะขาม (ตอบคำถามเล่ม v9 · ค้นรูปฝึก 
- **2026-11-07.md** · 20 KB · แก้ล่าสุด 2026-11-07 · md 85 บรรทัด · หัวข้อ: L1 2026-11-07; L3 [~13:00–13:25] Claude — session กับมะขาม (เล่ม v10: แก้ข้อ A ตามที่จดไ; L30 [~13:25–13:45] Claude — session กับมะขาม; L67 [~15:00–16:00] Claude — session กับมะขาม (ตรวจ v11 · อ่านเล่มล่าสุด · 
- **2026-11-10.md** · 54 KB · แก้ล่าสุด 2026-11-25 · md 258 บรรทัด · หัวข้อ: L1 2026-11-10; L3 [ช่วงเช้า–บ่าย ตามจริงไม่ได้จับเวลา] Claude — session กับมะขาม (อ่านคว; L20 [ต่อ] Claude — เสนอแนวทาง 6 เรื่อง "ลงรายละเอียดหลังนำเสนอ" (ตอบในแชต ; L36 [ต่อ] Claude — ไฟล์ข้อเสนอแก้ช่วงคะแนน T-BHI (ตาราง 2.7 / 3.7.6); L49 [ต่อ] Claude — ไฟล์ตัวหาร/การรวมภาพ + เขียนไฟล์ T-BHI ใหม่ให้อ่านง่าย; L75 [~13:00–13:55] Claude — session กับมะขาม (อ่าน repo · เตรียมประชุมอาจา; L100 [~13:55–14:15] Claude — session กับมะขาม (ต่อเนื่อง: เลเซอร์ตกเฉียง → ; L124 [~14:15–14:50] Claude — session กับมะขาม (ต่อเนื่อง: อธิบายคำท้วงอาจาร; L147 [~14:50–15:00] Claude — session กับมะขาม (ต่อเนื่อง: ค้นเน็ตว่า y_e(k); L165 [~15:00–15:15] Claude — session กับมะขาม (ต่อเนื่อง: อธิบาย Pontis/FHW
- **2026-11-22.md** · 20 KB · แก้ล่าสุด 2026-12-07 · md 45 บรรทัด · หัวข้อ: L1 2026-11-22; L3 Claude — session กับมะขาม (สรุปถอดเสียงประชุมอาจารย์ที่ปรึกษา 10 พ.ย. 
- **2026-11-23.md** · 111 KB · แก้ล่าสุด 2026-12-07 · md 439 บรรทัด · หัวข้อ: L1 2026-11-23; L3 [~16:00] Claude — session กับมะขาม (ลองต่อภาพคานข้าง 21 ภาพ ตามที่ค้าง; L30 [~16:05–16:30] Claude — session กับมะขาม (ทำโปรแกรมต่อภาพแบบมีหน้าจอ); L61 [~16:30–16:40] Claude — session กับมะขาม (สรุป PDF ภาษาง่ายของโปรแกรมต; L77 [~16:40–17:45] Claude — session กับมะขาม (โปรแกรมต่อภาพ: หาลำดับภาพเอง; L122 [~17:45–18:10] Claude — session กับมะขาม (สรุปผลเป็น PDF + ตรวจข้อสันน; L151 [~18:10–19:00] Claude — session กับมะขาม (สรุปงานเป็นการ์ตูน + ค้นว่าภ; L176 [~19:10–20:05] Claude — session กับมะขาม (บันทึกที่มาของงานทั้งวัน — ล; L194 1. ที่มาของโจทย์ — ใครสั่งอะไร เมื่อไหร่; L227 2. ที่มาของภาพทดสอบ (ส่วนสำคัญที่สุด)
- **2026-11-24.md** · 8 KB · แก้ล่าสุด 2026-12-07 · md 31 บรรทัด · หัวข้อ: L1 2026-11-24; L3 [~10:00–11:00] Claude — session กับมะขาม (ถามตอบเรื่องสูตรในประชุม 10 
- **2026-11-25.md** · 39 KB · แก้ล่าสุด 2026-12-07 · md 180 บรรทัด · หัวข้อ: L1 2026-11-25; L3 [session] Claude — ดึงสูตร EHI / T-BHI จากไฟล์ต้นฉบับเพื่อตรวจตัวแปร; L26 [ต่อ] Claude — สร้างระบบ harness: specs/, PLAN.md, กติกาข้อ 11–14 ใน C; L51 [ต่อ] Claude — อ่าน Pellegrino.pdf ครบ 12 หน้า; L57 [ต่อ] Claude — ทำให้ specs/INDEX.md โหลดอัตโนมัติ (import ใน CLAUDE.md; L64 [ต่อ] Claude — ทำสรุปการ์ตูนฉบับลงลึก (เกณฑ์ + ข้อกำหนดทุกกรณี + pipel; L72 [ต่อ] Claude — เพิ่มข้อกำหนดทั้งหมด + เหตุผล + Q&A ลงสรุปการ์ตูน (15 →; L82 [~13:50–14:20] Claude — session กับมะขาม (ทำสรุปรวมเรื่องสูตร T-BHI แล; L109 [~14:40–14:50] Claude — session กับมะขาม (หาชุดรูปถ่ายสะพานเฉลิมพระเกี; L129 [~17:00–17:40] Claude — session กับมะขาม (แก้ pull ที่ abort + อ่านคู่
- **2026-12-02.md** · 43 KB · แก้ล่าสุด 2026-12-07 · md 183 บรรทัด · หัวข้อ: L1 2026-12-02; L3 [ช่วงบ่าย] Claude — session กับมะขาม (ปรับ Excel วิชาที่ลง จากภาพหน้าล; L31 [ต่อ] Claude — session กับมะขาม (ไฟล์ Excel แยกตามเทอม); L46 [ต่อ] Claude — session กับมะขาม (ประกาศคณะฉบับปัจจุบัน); L62 [ต่อ] Claude — session กับมะขาม (ครูยืนยันวิธีนับ: แบ่งหน่วยกิต → นอกห; L85 [ต่อ] Claude — session กับมะขาม (ตัดสินใจ: ถอนตัวเดียว + หา 2 นก. มาลง; L101 [ต่อ] Claude — session กับมะขาม (ทำ Excel ใหม่เป็นชื่อ _v2); L108 [ต่อ] Claude — session กับมะขาม (ตรวจทุกหมวดว่ามีปัญหา "คาบเกี่ยวขั้นต; L116 [ต่อ] Claude — session กับมะขาม (ไขปมเลือกเสรี "จดไว้ 21 vs นับได้ 24"; L123 [ต่อ] Claude — session กับมะขาม (Excel ตรวจวิชาคาบเกี่ยวขั้นต่ำ)
- **2026-12-07.md** · 33 KB · แก้ล่าสุด 2026-12-07 · md 141 บรรทัด · หัวข้อ: L1 2026-12-07; L3 [session] Claude — เปลี่ยนแนวทางคำนวณเป็น 2 วิธีคู่กัน (ก ค่าต่ำสุด + ; L31 [ต่อ] Claude — ผู้ใช้แจ้งอาจารย์เห็นชอบ · ปรับลำดับงานและกติกาการอ่านแ; L53 [ต่อ] Claude — ผู้ใช้ตอบข้อ 1 · สั่งยังไม่ให้เขียนโค้ด; L63 [ต่อ] Claude — ถาม-ตอบรายละเอียดวิธี ก แล้วเขียน `specs/11`; L77 [ต่อ] Claude — ผู้ใช้ยืนยันข้อ 13 (ค) · Spalling ทีหลัง; L86 [ต่อ] Claude — ทำแผนงานทั้งโครงงานตามแกนต์ v11 ปรับตามที่คุย แล้วเขียน; L100 [ต่อ] Claude — ลงรายละเอียด 4 เรื่อง: ติดป้าย · เทรน VLM · ใช้ SAM · อ; L114 [ต่อ] Claude — แผนที่ไฟล์ทั้งโปรเจกต์ + ข้อความที่ค้นได้ (ตามที่ผู้ใช้; L132 [ต่อ] Claude — ฝังต้นไม้โฟลเดอร์ย่อใน `specs/INDEX.md` (โหลดอัตโนมัติ)
- **README.md** · 4 KB · แก้ล่าสุด 2026-10-30 · md 46 บรรทัด · หัวข้อ: L1 Workmen's Diary; L7 กติกาการเขียน; L23 Template สำหรับ entry ใหม่; L26 [เวลา] ชื่อคน; L43 ทำไมต้องมีไดอารี่นี้

## `07_สำหรับผู้ดูแลและ_Claude`  (4 ไฟล์ · 81 KB)
_rule_of_tune.md (อ่านก่อนแตะต้นฉบับ) · INVENTORY.csv (เก่า) · CLAUDE.md (ล้าสมัย)_

- **CLAUDE.md** · 7 KB · แก้ล่าสุด 2026-10-30 · md 56 บรรทัด · หัวข้อ: L1 CLAUDE.md; L9 Project; L15 Scope and report structure (updated 2026-10-23); L25 Repo layout (reorganized 2026-10-30 — numbered Thai folders; see `00_เ; L43 Known housekeeping (ask before touching); L48 Workmen's Diary; L52 Working conventions
  - ⚑ ล้าสมัย — ให้ยึด CLAUDE.md ที่ราก · ไฟล์นี้ถูกแนบเข้าแชทเองเมื่อเปิดไฟล์ในโฟลเดอร์ 07
- **INVENTORY.csv** · 40 KB · แก้ล่าสุด 2026-11-03 · csv 71 บรรทัด · เริ่มด้วย: หมวด,path เต็ม (จาก root ของ ku_project_jop),ชื่อ,ประเภท,ขนาด,จำนวนไฟล์,คำอธิบายแบบง่าย (คนทั่วไปอ่านเข้าใจ),หมายเหตุ,สถ
  - ⚑ ดัชนีเก่า 30 ต.ค. (69 แถว คำอธิบายหลายแถวมาจากชื่อไฟล์ ยังไม่ได้เปิดอ่านเนื้อหา) — ใช้แผนที่นี้แทน
- **rule_of_tune.md** · 7 KB · แก้ล่าสุด 2026-10-30 · md 45 บรรทัด · หัวข้อ: L1 กฎการแตะต้อง Raw Data ของโปรเจกต์นี้; L9 กฎข้อที่ 1 (สำคัญสูงสุด); L23 กฎข้อที่ 2; L30 กฎข้อที่ 3 — ความถูกต้องของการอ้างอิง (citation integrity); L34 กฎข้อที่ 4 — Traceability; L38 บันทึกบทเรียน (Lessons learned); L42 ลำดับความสำคัญ
- **สถานการณ์การเรียน_จบปี4_2026-12-02.md** · 27 KB · แก้ล่าสุด 2026-12-07 · md 87 บรรทัด · หัวข้อ: L1 สถานการณ์การเรียนและการจบปี 4 (หลักสูตรวิศวกรรมโยธา 2565) — สรุป 2 ธ.ค; L7 1) หน่วยกิตตอนนี้; L13 2) จบปี 4 ได้ไหม; L35 3) วิชานอกหลักสูตร (เพดาน 24 หน่วยกิต) ⚠️; L63 4) ข้อบังคับมหาวิทยาลัยที่เกี่ยวข้อง (ตารางเปรียบเทียบข้อบังคับ 2559/2; L69 5) เรียนต่อปริญญาโท — ที่ถามค้างไว้; L74 6) สิ่งที่ยังไม่ยืนยัน; L85 ที่มา

## `specs`  (14 ไฟล์ · 195 KB)
_ดัชนีและฉบับย่อแยกหมวด (INDEX โหลดอัตโนมัติ) + แผนที่ไฟล์นี้_

- **01_BMMS_ระดับสภาพและเกณฑ์.md** · 9 KB · แก้ล่าสุด 2026-11-25 · md 70 บรรทัด · หัวข้อ: L1 01 — BMMS: ระดับสภาพ เกณฑ์ความกว้างรอยร้าว และนิยามความเสียหาย; L8 1. ระดับสภาพ (BMMS ตาราง 4-1, PDF หน้า 98–99) [A]; L22 2. ความกว้างรอยร้าว (มม.) — ตาราง 4-3 / 4-5 / 4-9 / 4-13 [A]; L40 3. เกณฑ์รายประเภทความเสียหาย (ระดับตาม BMMS) [A]; L54 4. การจับคู่องค์ประกอบ BMMS → 5 ประเภทของเล่ม (ตาราง 2.1) [C]; L66 5. ที่ค้าง/ข้อควรระวัง
- **02_สูตรและค่า_EHI_T-BHI.md** · 20 KB · แก้ล่าสุด 2026-12-07 · md 102 บรรทัด · หัวข้อ: L1 02 — สูตร EHI / T-BHI ค่า C ค่า W ช่วงคะแนน กฎบังคับสถานะ; L9 1. สูตร; L23 2. ค่า C (เอกสาร T-BHI ตาราง 4.12 หน้า 55); L33 3. น้ำหนัก W (Pellegrino et al. 2011 Table 3) — ตัวเลข W ตรงต้นฉบับ [A; L47 4. ช่วงคะแนนสถานะ ⚠ กำลังปรับ; L73 5. กฎบังคับสถานะ + ค่าความมั่นใจ; L80 6. ตัวอย่างคำนวณ (ค่าสมมติ — ผู้จัดทำคำนวณ รันสคริปต์ตรวจแล้ว 25 พ.ย. ; L88 7. ที่มาของแต่ละค่า (ตาราง 2.9 ของเล่ม / บท3_3.7 §1); L99 8. ตัวอย่างคำนวณจริงจากภายนอก (ไว้เทียบความเข้าใจ ไม่ใช่ต้นฉบับ AASHTO
- **03_กฎตัดสินระดับจากภาพ.md** · 9 KB · แก้ล่าสุด 2026-11-25 · md 49 บรรทัด · หัวข้อ: L1 03 — กฎแปลงความเสียหายที่เห็นในภาพ → ระดับ 0–5 (ตาราง 2.6 และ 3.7.1–3.; L7 1. กฎทั่วไป; L16 2. ตาราง 2.6 รายประเภท (ตามเล่ม v11); L27 3. ลำดับการคำนวณต่อชิ้นส่วน (3.7.2–3.7.4); L34 4. ข้อเสนอแก้กฎ (Claude 10 พ.ย. — **ยังไม่ผ่านทีม/อาจารย์ ห้ามลงเล่ม**; L43 5. กรณีทดสอบที่ควรมีตอนเขียนโปรแกรม (ยังไม่ได้เขียน — ดู CLAUDE.md กติ
- **04_เลเซอร์_ขนาดจริง_พิกเซล.md** · 12 KB · แก้ล่าสุด 2026-11-25 · md 59 บรรทัด · หัวข้อ: L1 04 — เลเซอร์ 4 จุด ขนาดจริง ขีดจำกัดพิกเซล และแผนทดสอบ (บท 2.5, 3.6); L6 1. หลักคิดและสูตร; L13 2. ขีดจำกัดพิกเซล (ตาราง 2.12 — ผู้จัดทำคำนวณจากสเปกกล้อง); L25 3. ข้อผิดพลาดเชิงเรขาคณิต (ผู้จัดทำคำนวณ — ข้อเสนอ 10 พ.ย. ยังไม่ผ่านท; L30 4. ชุดเลเซอร์ที่ต้องสร้าง (3.6.2) — รุ่นยังไม่ตัดสิน; L35 5. แผนทดสอบความแม่น (ตาราง 3.3, หัวข้อ 3.6.4); L48 6. หลักฐานเปเปอร์ (ตรวจกับต้นฉบับแล้วตาม CLAUDE.md ข้อ 6)
- **05_อุปกรณ์_DJI_และเครื่องคอมพิวเตอร์.md** · 7 KB · แก้ล่าสุด 2026-11-25 · md 49 บรรทัด · หัวข้อ: L1 05 — อุปกรณ์: DJI Matrice 4E, ชุดเลเซอร์, เครื่องคอมพิวเตอร์; L6 1. DJI Matrice 4E — กล้องมุมกว้าง (กล้องหลักของงาน); L20 2. เลเซอร์วัดระยะในตัว (จุดเดียว — ใช้คำนวณสเกลไม่ได้); L23 3. การบินและกิมบอล; L30 4. ข้อสังเกตต่อโครงงาน (ตีความโดย Claude 24 ต.ค. — ต้องตรวจก่อนใช้); L38 5. โดรนภาพชุดเดิม; L41 6. ชุดเลเซอร์ 4 จุดและ crack scale; L44 7. เครื่องคอมพิวเตอร์ (ตาราง 3.1)
- **06_ข้อมูลและการแบ่งชุด.md** · 11 KB · แก้ล่าสุด 2026-12-07 · md 41 บรรทัด · หัวข้อ: L1 06 — ข้อมูล สะพานกรณีศึกษา และกติกาแบ่งชุด; L6 1. สะพานกรณีศึกษา; L12 2. ชุดข้อมูลและกติกาแบ่ง (กติกาปัจจุบัน = อาจารย์ 3 พ.ย. + 6 พ.ย.); L27 3. ข้อมูลในเครื่อง; L35 4. ป้ายที่ต้องติด (เล่ม 3.5.2)
- **07_pipeline_และแบบจำลอง_AI.md** · 12 KB · แก้ล่าสุด 2026-11-25 · md 50 บรรทัด · หัวข้อ: L1 07 — Pipeline 6 ขั้น และแบบจำลอง AI (VLM, SAM, YOLO26); L6 1. Pipeline (ทำงานกับภาพต้นฉบับภาพเดียวกัน; ขั้น 3 และ 4 ขนานกัน); L20 2. VLM (3.5.3); L27 3. SAM (3.5.3); L34 4. ทางสำรอง YOLO26 แบบกรอบ (3.5.2); L38 5. การจับคู่ความเสียหาย–ชิ้นส่วน (3.5.4) และข้อจำกัด; L42 6. ผลที่คาดไว้ในเล่ม 3.8 (7 ข้อ — รายงานตามค่าจริง ไม่ตั้งเกณฑ์ผ่าน/ไม; L45 7. การเทียบวิศวกร (3.8)
- **08_วรรณกรรม_ตัวเลขที่ตรวจแล้ว_และข้อห้ามอ้าง.md** · 10 KB · แก้ล่าสุด 2026-11-25 · md 51 บรรทัด · หัวข้อ: L1 08 — วรรณกรรม: ตัวเลขที่ตรวจแล้ว ข้อห้ามอ้าง และกับดักชื่อไฟล์; L7 1. ตัวเลขที่ตรวจตรงต้นฉบับแล้ว (อ้างได้); L23 2. ข้อห้าม/ข้อควรระวังการอ้าง; L35 3. ชื่อไฟล์ ≠ เนื้อหา (ในโฟลเดอร์ `03_เปเปอร์งานวิจัย/`); L46 4. รายการที่เล่ม v11 อ้างอิง (ตรวจรายการเต็มจากไฟล์เล่ม); L49 5. โน้ตเปเปอร์ละเอียด (อยู่ที่เดิม ไม่ได้ย่อซ้ำ)
- **09_แผนงาน_สิ่งที่รอตัดสิน_และข้อเสนอค้าง.md** · 16 KB · แก้ล่าสุด 2026-12-07 · md 70 บรรทัด · หัวข้อ: L1 09 — แผนงาน สิ่งที่รออาจารย์ตัดสิน และข้อเสนอค้าง (สถานะ ณ 25 พ.ย. 256; L7 1. แผนงาน (ตาราง 3.5: ต.ค. 2569 – เม.ย. 2570); L26 2. รออาจารย์ / ยังไม่ตัดสิน (ห้ามตัดสินแทน); L37 3. รายการแก้เล่มที่ค้าง (CLAUDE.md ข้อ 10 — ผู้ใช้สั่ง "จำไว้ ยังไม่ให; L44 4. ข้อเสนอ 6 ไฟล์ (10 พ.ย. 2569 — ยังไม่ผ่านอาจารย์); L57 5. สถานะอื่นที่ควรรู้; L63 6. คำถามที่กรรมการน่าถาม (เตรียมตอบ) — อ้างเวลาประชุมซ้อม 31 ต.ค. (`01
- **10_ตำแหน่งต้นฉบับและเอกสารสำคัญ.md** · 13 KB · แก้ล่าสุด 2026-11-25 · md 64 บรรทัด · หัวข้อ: L1 10 — ตำแหน่งเอกสารต้นฉบับ: เปิดไฟล์ไหน หน้าไหน เมื่อต้องตรวจ; L6 1. เมื่อต้องตรวจตัวเลข/สูตร ให้เปิด…; L26 2. เล่มรายงานและความเห็นอาจารย์ (`01_เล่มรายงาน/`); L38 3. สรุป/บันทึกประกอบการเขียน (`02_…/`); L41 4. โค้ด (`05_โค้ดและการทดลอง/`); L49 5. ที่อื่น; L59 6. เทคนิคอ่านไฟล์ (สภาพแวดล้อม Windows 11)
- **11_วิธี_ก_ค่าต่ำสุด.md** · 18 KB · แก้ล่าสุด 2026-12-07 · md 61 บรรทัด · หัวข้อ: L1 11 — วิธี ก: ค่าต่ำสุดต่อชนิดชิ้นส่วน + T-BHI ถ่วง q·W (แนวทาง 7 ธ.ค. ; L8 1. ขั้นตอน; L18 2. ข้อตัดสินใจ; L33 3. กฎระดับต่อรายการ (ขั้น B); L40 4. ผลที่ตามมาของวิธี ก (ควรรู้); L49 5. พารามิเตอร์ (ไฟล์เดียว ไม่ฝังในโค้ดหรือเทสต์); L52 6. ตัวอย่างคำนวณมือ (ยังไม่ได้รันสคริปต์); L57 7. ค้างและกติกาทดสอบ
- **12_แผนงานละเอียด_ตามเล่ม_v11_ปรับ_7ธค.md** · 38 KB · แก้ล่าสุด 2026-12-07 · md 142 บรรทัด · หัวข้อ: L1 12 — แผนงานละเอียดทั้งโครงงาน (ตามตาราง 3.5 ของเล่ม v11 ปรับตามที่คุย ; L7 0. ผลการเทียบแผนเล่มกับที่เขียนไว้ใน CLAUDE.md; L11 1. ตารางสรุป (เดือนตามแกนต์ v11); L29 2. งานที่ตัดสินแล้ว ไม่ต้องถามซ้ำ (7 ธ.ค.); L32 3. รายละเอียดรายงาน; L35 งาน 2 — ติดตั้งและสอบเทียบเลเซอร์ 4 จุด (พ.ย.–ธ.ค.) [3.6.2]; L44 งาน 3 — บินนำร่อง (ธ.ค.) [3.3.3, 3.3.4, 3.4.1, 3.6.4]; L52 งาน 4 — เก็บข้อมูลภาคสนามรอบหลัก พร้อม crack scale (ม.ค.) [3.3.3–3.3.5; L60 งาน 5 — คัดเลือกภาพ ติดป้ายชนิดและกรอบชิ้นส่วน ติดป้ายโพลิกอนความเสียห; L72 งาน 6 — ฝึกตัวตรวจจับสำรอง YOLO26 แบบกรอบ (ธ.ค.–ก.พ.) [3.5.2]
- **INDEX.md** · 11 KB · แก้ล่าสุด 2026-12-07 · md 51 บรรทัด · หัวข้อ: L1 specs/INDEX.md — สารบัญ (โหลดอัตโนมัติผ่าน CLAUDE.md — ต้องสั้น); L24 ต้นไม้โฟลเดอร์ย่อ (สแกน 2026-12-07 · รายละเอียด: `แผนที่ไฟล์/00_ภาพรวม
- **MAP_เอกสารใหญ่.md** · 9 KB · แก้ล่าสุด 2026-11-25 · md 46 บรรทัด · หัวข้อ: L1 specs/MAP_เอกสารใหญ่.md — แผนที่เอกสารใหญ่ที่อยู่ที่เดิม (ไม่ได้ย่อซ้ำ; L6 ข. เอกสารใหญ่ในโปรเจกต์; L41 ค. ช่องว่างที่ specs/ ยังไม่ครอบคลุม (ยังไม่ได้ย่อ)

## `specs/แผนที่ไฟล์`  (6 ไฟล์ · 350 KB)

- **00_ภาพรวม.md** · 24 KB · แก้ล่าสุด 2026-12-07 · md 120 บรรทัด · หัวข้อ: L1 แผนที่ไฟล์ทั้งโปรเจกต์ (00_ภาพรวม); L6 1. วิธีดึงข้อมูลให้ถูกต้อง (ใช้ทุกครั้งที่ตอบเรื่องตัวเลข เกณฑ์ หรือกา; L14 2. สถิติรวม (นอก `rawdata/`); L20 3. ต้นไม้โฟลเดอร์และไฟล์แผนที่รายโฟลเดอร์; L57 4. PDF ที่เป็นภาพสแกน (ค้นข้อความไม่ได้ — ต้องเรนเดอร์ดูเป็นหน้า); L68 5. ไฟล์ที่เหมือนกันทุกไบต์ (ซ้ำ) — 29 กลุ่ม; L99 6. `rawdata/` — นับสถิติเท่านั้น (ไม่เปิดดูภาพ ไม่อ่านเนื้อหา ไม่อ่าน ; L106 7. สิ่งที่ผิดคาดหรือไม่พบ (ตรวจกับของจริง 7 ธ.ค. 2569); L113 8. ขีดจำกัดของแผนที่นี้ (บอกตามจริง)
- **01_เล่มรายงาน.md** · 62 KB · แก้ล่าสุด 2026-12-07 · md 158 บรรทัด · หัวข้อ: L1 แผนที่ไฟล์ — 01_เล่มรายงาน/; L6 `01_เล่มรายงาน/1_ฉบับที่ส่งอาจารย์แล้ว` (1 ไฟล์ · 874 KB); L11 `01_เล่มรายงาน/2_ความเห็นอาจารย์` (7 ไฟล์ · 18.1 MB); L22 `01_เล่มรายงาน/3_ฉบับร่างเก่า_v1-v5` (14 ไฟล์ · 16.5 MB); L53 `01_เล่มรายงาน/4_เกณฑ์และตัวอย่างเล่มจากภาควิชา` (6 ไฟล์ · 38.5 MB); L63 `01_เล่มรายงาน/5_ฉบับแก้ตามอาจารย์_30ตค` (5 ไฟล์ · 4.9 MB); L71 `01_เล่มรายงาน/5_ฉบับแก้ตามอาจารย์_30ตค/ฉบับก่อนหน้า_v6` (2 ไฟล์ · 3.1; L76 `01_เล่มรายงาน/6_สไลด์นำเสนอ_PreProject_2พย/ชุดสไลด์_Methodology` (3 ไ; L82 `01_เล่มรายงาน/6_สไลด์นำเสนอ_PreProject_2พย/ชุดสไลด์_Methodology/ภาพหน; L93 `01_เล่มรายงาน/6_สไลด์นำเสนอ_PreProject_2พย/ชุดสไลด์_Methodology/ภาพแต
- **02_สรุปและบันทึกประกอบการเขียน.md** · 47 KB · แก้ล่าสุด 2026-12-07 · md 69 บรรทัด · หัวข้อ: L1 แผนที่ไฟล์ — 02_สรุปและบันทึกประกอบการเขียน/; L6 `02_สรุปและบันทึกประกอบการเขียน/1_อ่านก่อนสอบ` (8 ไฟล์ · 8.5 MB); L18 `02_สรุปและบันทึกประกอบการเขียน/2_บันทึกการตัดสินใจและโน้ตเขียนเล่ม` (; L39 `02_สรุปและบันทึกประกอบการเขียน/2_บันทึกการตัดสินใจและโน้ตเขียนเล่ม/กา; L49 `02_สรุปและบันทึกประกอบการเขียน/2_บันทึกการตัดสินใจและโน้ตเขียนเล่ม/โน; L62 `02_สรุปและบันทึกประกอบการเขียน/3_แผนและสรุปเก่า` (1 ไฟล์ · 464 KB); L66 `02_สรุปและบันทึกประกอบการเขียน` (1 ไฟล์ · 55 KB)
- **03_เปเปอร์งานวิจัย.md** · 65 KB · แก้ล่าสุด 2026-12-07 · md 151 บรรทัด · หัวข้อ: L1 แผนที่ไฟล์ — 03_เปเปอร์งานวิจัย/; L6 `03_เปเปอร์งานวิจัย` (3 ไฟล์ · 33.1 MB); L14 `03_เปเปอร์งานวิจัย/0_เปเปอร์ที่ใช้อ้างอิงในเล่ม` (5 ไฟล์ · 51.0 MB); L33 `03_เปเปอร์งานวิจัย/1_บริบทโครงการ` (2 ไฟล์ · 19.0 MB); L38 `03_เปเปอร์งานวิจัย/2_เกณฑ์ตรวจสอบสะพาน` (3 ไฟล์ · 36.6 MB); L44 `03_เปเปอร์งานวิจัย/2_เกณฑ์ตรวจสอบสะพาน/z_อ้างอิงเพิ่มเติม (ดูผ่านๆได้; L48 `03_เปเปอร์งานวิจัย/2_เกณฑ์ตรวจสอบสะพาน/z_อ้างอิงเพิ่มเติม (ดูผ่านๆได้; L58 `03_เปเปอร์งานวิจัย/3_AI_ตรวจจับความเสียหาย` (3 ไฟล์ · 22.3 MB); L64 `03_เปเปอร์งานวิจัย/4_ช่องว่างวิจัยและวิธีการ` (3 ไฟล์ · 10.5 MB); L70 `03_เปเปอร์งานวิจัย/5_เปเปอร์เพิ่มจาก_Drive/Drone-Laser` (5 ไฟล์ · 80.
- **04_05_ข้อมูลโค้ดและการทดลอง.md** · 84 KB · แก้ล่าสุด 2026-12-07 · md 217 บรรทัด · หัวข้อ: L1 แผนที่ไฟล์ — 04_ภาพและข้อมูลสนาม/ และ 05_โค้ดและการทดลอง/; L6 `04_ภาพและข้อมูลสนาม/ชิ้นงานพิมพ์_3D` (3 ไฟล์ · 66 KB); L13 `05_โค้ดและการทดลอง/ทดลอง_YOLO_RT-DETR_และสรุปแผนเดิม` (4 ไฟล์ · 17 KB; L20 `05_โค้ดและการทดลอง/ทดลอง_YOLO_RT-DETR_และสรุปแผนเดิม/train` (1 ไฟล์ ·; L24 `05_โค้ดและการทดลอง/ทดลอง_YOLO_RT-DETR_และสรุปแผนเดิม/สรุป` (19 ไฟล์ ·; L46 `05_โค้ดและการทดลอง/ทดลอง_YOLO_รอบแรก` (7 ไฟล์ · 908 KB); L57 `05_โค้ดและการทดลอง/ทดลอง_YOLO_รอบแรก/src` (8 ไฟล์ · 54 KB); L68 `05_โค้ดและการทดลอง/ทดลอง_YOLO_รอบแรก/test/images` (2 ไฟล์ · 48 KB); L75 `05_โค้ดและการทดลอง/ทดลอง_YOLO_รอบแรก/test/labels` (3 ไฟล์ · 6 KB); L81 `05_โค้ดและการทดลอง/ทดลอง_YOLO_รอบแรก/train/images` (39 ไฟล์ · 881 KB)
- **06_อื่นๆ_ราก_specs_tools.md** · 67 KB · แก้ล่าสุด 2026-12-07 · md 191 บรรทัด · หัวข้อ: L1 แผนที่ไฟล์ — ราก, 06_, 07_, specs/, tools/, thai-docx-skill/, .claude/; L6 `.claude` (1 ไฟล์ · 131 B); L10 `.claude/skills/thai-docx` (1 ไฟล์ · 14 KB); L15 `(ราก)` (9 ไฟล์ · 946 KB); L29 `06_บันทึกงานรายวัน` (22 ไฟล์ · 490 KB); L55 `07_สำหรับผู้ดูแลและ_Claude` (4 ไฟล์ · 81 KB); L65 `specs` (14 ไฟล์ · 195 KB); L83 `specs/แผนที่ไฟล์` (6 ไฟล์ · 325 KB); L92 `thai-docx-skill/.claude/skills/thai-docx` (1 ไฟล์ · 14 KB); L97 `thai-docx-skill` (1 ไฟล์ · 2 KB)

## `thai-docx-skill/.claude/skills/thai-docx`  (1 ไฟล์ · 14 KB)

- **SKILL.md** · 14 KB · แก้ล่าสุด 2026-11-03 · md 287 บรรทัด · หัวข้อ: L8 /thai-docx — Thai academic Word (.docx) render pipeline, Empire house ; L30 Quick invocation; L35 Phase A — md → base docx (segment + pandoc + thaiDistribute + font + s; L38 Phase B — apply the house style in place (captions, 14pt, spacing, cen; L46 Running from outside Empire; L69 Pipeline; L71 Phase A — `render_chapter_docx.sh` (base docx); L82 Phase B — `apply_house_style.sh` (house style, in place, ordered); L98 Phase A' — a docx somebody else typed (no markdown source); L129 The one hard rule: string-edit, never XML-parse (for Phase B)
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `.claude/skills/thai-docx/SKILL.md`

## `thai-docx-skill`  (1 ไฟล์ · 2 KB)

- **README.md** · 2 KB · แก้ล่าสุด 2026-11-03 · md 40 บรรทัด · หัวข้อ: L1 thai-docx: ทำเอกสารคำสอนภาษาไทยเป็น Word; L9 สิ่งที่ต้องติดตั้งก่อน; L16 วิธีติดตั้งในโปรเจกต์; L27 ใช้เองโดยไม่ผ่าน Claude; L36 หมายเหตุ

## `thai-docx-skill/tools/teaching`  (18 ไฟล์ · 241 KB)

- **add_caption_spacing.py** · 3 KB · แก้ล่าสุด 2026-11-03 · py 80 บรรทัด · def 3 class 0 · docstring: Insert one blank line (empty paragraph) below every figure caption in a docx. "ใต้แคปชันรูปภาพ ให้เว้น 1 บรรทัด" — add a single blank paragr
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/add_caption_spacing.py`
- **add_figure_captions.py** · 5 KB · แก้ล่าสุด 2026-11-03 · py 124 บรรทัด · def 3 class 0 · docstring: Prepend an auto-updating "รูปที่ N.M" number to each figure caption in a docx. Each figure in our pandoc-built book sits in its own paragrap
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/add_figure_captions.py`
- **add_heading3_style.py** · 6 KB · แก้ล่าสุด 2026-11-03 · py 156 บรรทัด · def 4 class 0 · docstring: Promote level-3 subsections (N.N.N) to a real Heading3 style in a docx. The pandoc-built book renders subsection titles like "5.1.1 ที่มาและ
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/add_heading3_style.py`
- **apply_house_style.sh** · 3 KB · แก้ล่าสุด 2026-11-03 · sh 56 บรรทัด · เริ่มด้วย: #!/usr/bin/env bash
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/apply_house_style.sh`
- **center_figures_captions.py** · 4 KB · แก้ล่าสุด 2026-11-03 · py 118 บรรทัด · def 3 class 0 · docstring: Center every figure and its caption on the page in a docx. "จัดทุกแคปชัน+รูปภาพ ให้อยู่กึ่งกลางหน้ากระดาษ" — set <w:jc w:val="center"/> on b
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/center_figures_captions.py`
- **demote_false_headings.py** · 4 KB · แก้ล่าสุด 2026-11-03 · py 103 บรรทัด · def 1 class 0 · docstring: Take the Heading style off paragraphs that are not headings. add_heading3_style.py promotes a numbered subsection into a real Heading3. This
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/demote_false_headings.py`
- **post_render_thai.py** · 13 KB · แก้ล่าสุด 2026-11-03 · py 360 บรรทัด · def 16 class 0 · docstring: Post-render polish for Thai academic .docx produced by thai-academic-docx skill. Runs AFTER patch_seq.py. Applies two Thai-academic-house-st
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/post_render_thai.py`
- **prep_docx_md.py** · 2 KB · แก้ล่าสุด 2026-11-03 · py 61 บรรทัด · def 1 class 0 · docstring: Pre-process a chapter .md for the Thai docx (thaiDistribute) pipeline. Handles the few LaTeX-isms used by the /thai-latex PDF path that don'
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/prep_docx_md.py`
- **reference_template.docx** · 150 KB · แก้ล่าสุด 2026-11-03 · docx 1 ย่อหน้า · เริ่มด้วย: reference template · ค้นข้อความ: `_text_cache/thai-docx-skill/tools/teaching/reference_template.docx.txt`
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/reference_template.docx`
- **render_chapter_docx.sh** · 2 KB · แก้ล่าสุด 2026-11-03 · sh 65 บรรทัด · เริ่มด้วย: #!/usr/bin/env bash
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/render_chapter_docx.sh`
- **segment_docx_zwsp.py** · 7 KB · แก้ล่าสุด 2026-11-03 · py 175 บรรทัด · def 6 class 0 · docstring: Put the zero-width spaces back into Thai prose that was written straight into a docx. thaiDistribute justifies by spreading a line to the fu
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/segment_docx_zwsp.py`
- **set_body_justify.py** · 5 KB · แก้ล่าสุด 2026-11-03 · py 133 บรรทัด · def 4 class 0 · docstring: Put thaiDistribute justification on the body paragraphs of an existing docx. segment_docx_zwsp.py only re-segments paragraphs that already c
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/set_body_justify.py`
- **set_font_size.py** · 2 KB · แก้ล่าสุด 2026-11-03 · py 61 บรรทัด · def 1 class 0 · docstring: Swap one run font-size to another throughout a docx (body text + math). Targets run-level <w:sz>/<w:szCs> with a given half-point value and 
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/set_font_size.py`
- **set_paragraph_text.py** · 12 KB · แก้ล่าสุด 2026-11-03 · py 238 บรรทัด · def 4 class 0 · docstring: Replace a whole paragraph's text, for when the old wording has to go entirely. Diff-aligned find/replace is right for correcting numbers ins
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/set_paragraph_text.py`
- **set_table_cells.py** · 7 KB · แก้ล่าสุด 2026-11-03 · py 186 บรรทัด · def 6 class 0 · docstring: Rewrite the cells of a Word table by row, without disturbing anything else. The document-wide find/replace in replace_math_text.py is the wr
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/set_table_cells.py`
- **strip_orphan_media.py** · 3 KB · แก้ล่าสุด 2026-11-03 · py 87 บรรทัด · def 0 class 0 · docstring: Strip orphan media from a docx (in-place). pandoc --reference-doc carries ALL media from the reference docx into the output, even media our 
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/strip_orphan_media.py`
- **suppress_thai_proofing.py** · 4 KB · แก้ล่าสุด 2026-11-03 · py 101 บรรทัด · def 2 class 0 · docstring: Stop Word from underlining Thai text as misspelled, document-wide. The ZWSP we inject between Thai words (so `thaiDistribute` justify spread
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/suppress_thai_proofing.py`
- **thai_segment_zwsp.py** · 8 KB · แก้ล่าสุด 2026-11-03 · py 221 บรรทัด · def 12 class 0 · docstring: Pre-process a markdown file by segmenting Thai text with zero-width spaces. Why: XeTeX (even with polyglossia + Thai) does NOT word-segment 
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `tools/teaching/thai_segment_zwsp.py`

## `tools/map`  (4 ไฟล์ · 56 KB)

- **README.md** · 6 KB · แก้ล่าสุด 2026-12-07 · md 30 บรรทัด · หัวข้อ: L1 tools/map — สร้างแผนที่ไฟล์ของโปรเจกต์ + ข้อความค้นหาได้; L5 รันอย่างไร; L11 ทำอะไร; L20 ไม่แตะอะไร; L23 ข้อควรรู้
- **build_map.py** · 10 KB · แก้ล่าสุด 2026-12-07 · py 242 บรรทัด · def 8 class 0 · เริ่มด้วย: # build_map.py — สร้างข้อมูลแผนที่ไฟล์ของโปรเจกต์ (อ่านอย่างเดียว ไม่แก้ไฟล์ต้นฉบับ)
- **render_map.py** · 39 KB · แก้ล่าสุด 2026-12-07 · py 361 บรรทัด · def 6 class 0 · เริ่มด้วย: # render_map.py — แปลง map_data.json เป็นไฟล์ markdown ใน specs/แผนที่ไฟล์/
- **update_map.sh** · 1 KB · แก้ล่าสุด 2026-12-07 · sh 15 บรรทัด · เริ่มด้วย: #!/usr/bin/env bash

## `tools/teaching`  (18 ไฟล์ · 241 KB)
_สคริปต์สร้าง .docx ไทย (ซ้ำกับ thai-docx-skill/tools/teaching ทุกไฟล์ ทั้ง 18 ไฟล์เหมือนกันทุกไบต์)_

- **add_caption_spacing.py** · 3 KB · แก้ล่าสุด 2026-11-03 · py 80 บรรทัด · def 3 class 0 · docstring: Insert one blank line (empty paragraph) below every figure caption in a docx. "ใต้แคปชันรูปภาพ ให้เว้น 1 บรรทัด" — add a single blank paragr
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/add_caption_spacing.py`
- **add_figure_captions.py** · 5 KB · แก้ล่าสุด 2026-11-03 · py 124 บรรทัด · def 3 class 0 · docstring: Prepend an auto-updating "รูปที่ N.M" number to each figure caption in a docx. Each figure in our pandoc-built book sits in its own paragrap
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/add_figure_captions.py`
- **add_heading3_style.py** · 6 KB · แก้ล่าสุด 2026-11-03 · py 156 บรรทัด · def 4 class 0 · docstring: Promote level-3 subsections (N.N.N) to a real Heading3 style in a docx. The pandoc-built book renders subsection titles like "5.1.1 ที่มาและ
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/add_heading3_style.py`
- **apply_house_style.sh** · 3 KB · แก้ล่าสุด 2026-11-03 · sh 56 บรรทัด · เริ่มด้วย: #!/usr/bin/env bash
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/apply_house_style.sh`
- **center_figures_captions.py** · 4 KB · แก้ล่าสุด 2026-11-03 · py 118 บรรทัด · def 3 class 0 · docstring: Center every figure and its caption on the page in a docx. "จัดทุกแคปชัน+รูปภาพ ให้อยู่กึ่งกลางหน้ากระดาษ" — set <w:jc w:val="center"/> on b
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/center_figures_captions.py`
- **demote_false_headings.py** · 4 KB · แก้ล่าสุด 2026-11-03 · py 103 บรรทัด · def 1 class 0 · docstring: Take the Heading style off paragraphs that are not headings. add_heading3_style.py promotes a numbered subsection into a real Heading3. This
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/demote_false_headings.py`
- **post_render_thai.py** · 13 KB · แก้ล่าสุด 2026-11-03 · py 360 บรรทัด · def 16 class 0 · docstring: Post-render polish for Thai academic .docx produced by thai-academic-docx skill. Runs AFTER patch_seq.py. Applies two Thai-academic-house-st
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/post_render_thai.py`
- **prep_docx_md.py** · 2 KB · แก้ล่าสุด 2026-11-03 · py 61 บรรทัด · def 1 class 0 · docstring: Pre-process a chapter .md for the Thai docx (thaiDistribute) pipeline. Handles the few LaTeX-isms used by the /thai-latex PDF path that don'
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/prep_docx_md.py`
- **reference_template.docx** · 150 KB · แก้ล่าสุด 2026-11-03 · docx 1 ย่อหน้า · เริ่มด้วย: reference template · ค้นข้อความ: `_text_cache/tools/teaching/reference_template.docx.txt`
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/reference_template.docx`
- **render_chapter_docx.sh** · 2 KB · แก้ล่าสุด 2026-11-03 · sh 65 บรรทัด · เริ่มด้วย: #!/usr/bin/env bash
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/render_chapter_docx.sh`
- **segment_docx_zwsp.py** · 7 KB · แก้ล่าสุด 2026-11-03 · py 175 บรรทัด · def 6 class 0 · docstring: Put the zero-width spaces back into Thai prose that was written straight into a docx. thaiDistribute justifies by spreading a line to the fu
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/segment_docx_zwsp.py`
- **set_body_justify.py** · 5 KB · แก้ล่าสุด 2026-11-03 · py 133 บรรทัด · def 4 class 0 · docstring: Put thaiDistribute justification on the body paragraphs of an existing docx. segment_docx_zwsp.py only re-segments paragraphs that already c
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/set_body_justify.py`
- **set_font_size.py** · 2 KB · แก้ล่าสุด 2026-11-03 · py 61 บรรทัด · def 1 class 0 · docstring: Swap one run font-size to another throughout a docx (body text + math). Targets run-level <w:sz>/<w:szCs> with a given half-point value and 
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/set_font_size.py`
- **set_paragraph_text.py** · 12 KB · แก้ล่าสุด 2026-11-03 · py 238 บรรทัด · def 4 class 0 · docstring: Replace a whole paragraph's text, for when the old wording has to go entirely. Diff-aligned find/replace is right for correcting numbers ins
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/set_paragraph_text.py`
- **set_table_cells.py** · 7 KB · แก้ล่าสุด 2026-11-03 · py 186 บรรทัด · def 6 class 0 · docstring: Rewrite the cells of a Word table by row, without disturbing anything else. The document-wide find/replace in replace_math_text.py is the wr
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/set_table_cells.py`
- **strip_orphan_media.py** · 3 KB · แก้ล่าสุด 2026-11-03 · py 87 บรรทัด · def 0 class 0 · docstring: Strip orphan media from a docx (in-place). pandoc --reference-doc carries ALL media from the reference docx into the output, even media our 
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/strip_orphan_media.py`
- **suppress_thai_proofing.py** · 4 KB · แก้ล่าสุด 2026-11-03 · py 101 บรรทัด · def 2 class 0 · docstring: Stop Word from underlining Thai text as misspelled, document-wide. The ZWSP we inject between Thai words (so `thaiDistribute` justify spread
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/suppress_thai_proofing.py`
- **thai_segment_zwsp.py** · 8 KB · แก้ล่าสุด 2026-11-03 · py 221 บรรทัด · def 12 class 0 · docstring: Pre-process a markdown file by segmenting Thai text with zero-width spaces. Why: XeTeX (even with polyglossia + Thai) does NOT word-segment 
  - ⧉ ไฟล์เหมือนกันทุกไบต์กับ: `thai-docx-skill/tools/teaching/thai_segment_zwsp.py`

## `เล่มใหม่_2026-10-24/ส่งจาร`  (2 ไฟล์ · 2.8 MB)

- **รูปเล่ม Project บท1-3.docx** · 1.4 MB · แก้ล่าสุด 2026-11-03 · docx 808 ย่อหน้า · หัวข้อ 71 รายการ เช่น: บทที่ 1 บทนำ; 1.1 ความเป็นมาและความสำคัญของปัญหา; 1.2 วัตถุประสงค์ของโครงงาน; 1.3 ขอบเขตของโครงงาน; 1.4 ประโยชน์ที่คาดว่าจะได้รับ; บทที่ 2 ทฤษฎีและวรรณกรรมที่เกี่ยวข้อง; 2.1 ประเภท องค์ประกอบ และความเสียหายของสะพานคอนกรีต; 2.1.1 สะพานคอนกรีตเสริมเหล็กและสะพานคอนกรีตอัดแรง · ค้นข้อความ: `_text_cache/เล่มใหม่_2026-10-24/ส่งจาร/รูปเล่ม Project บท1-3.docx.txt`
- **สำรอง_ไฟล์ที่เปิดค้างในWord_1พย69_2.docx** · 1.4 MB · แก้ล่าสุด 2026-11-03 · docx 808 ย่อหน้า · หัวข้อ 71 รายการ เช่น: บทที่ 1 บทนำ; 1.1 ความเป็นมาและความสำคัญของปัญหา; 1.2 วัตถุประสงค์ของโครงงาน; 1.3 ขอบเขตของโครงงาน; 1.4 ประโยชน์ที่คาดว่าจะได้รับ; บทที่ 2 ทฤษฎีและวรรณกรรมที่เกี่ยวข้อง; 2.1 ประเภท องค์ประกอบ และความเสียหายของสะพานคอนกรีต; 2.1.1 สะพานคอนกรีตเสริมเหล็กและสะพานคอนกรีตอัดแรง · ค้นข้อความ: `_text_cache/เล่มใหม่_2026-10-24/ส่งจาร/สำรอง_ไฟล์ที่เปิดค้างในWord_1พย69_2.docx.txt`

## `ไฟล์เก่า_ไม่ใช้แล้ว_2026-12-02`  (2 ไฟล์ · 232 KB)

- **ตรวจวิชาคาบเกี่ยวขั้นต่ำ_2026-12-02.xlsx** · 17 KB · แก้ล่าสุด 2026-12-07 · ไฟล์ชนิด .xlsx (ไม่ได้เปิดอ่าน)
- **ตารางแบ่งหน่วยกิตรายวิชา_2026-12-02.pdf** · 216 KB · แก้ล่าสุด 2026-12-07 · pdf 5 หน้า · ข้อความ: ค้นได้ · metadata: วิชาที่ลงทั้งหมด แยกตามเทอม · หน้าแรก: แบ่งหน่วยกิตรายวิชา วิชา หน่ว ยกิต GE อยู่ดีมี สุข GE ผู้ ประกอบ การ GE ภาษา ไทย GE ภาษา ต่างประเทศ GE ภาษา สารสนเทศ GE พลเมื อง GE สุนท รี เลือก เสรี พื้นฐาน คณิต/ วิทย์ · ค้นข้อความ: `_text_cache/ไฟล์เก่า_ไม่ใช้แล้ว_2026-12-02/ตารางแบ่งหน่วยกิตรายวิชา_2026-12-02.pdf.txt` (มี =====PAGE n=====)
