#!/usr/bin/env bash
# update_map.sh — สร้างแผนที่ไฟล์ + ข้อความค้นหาได้ ใหม่ทั้งหมด (อ่านอย่างเดียว ไม่แก้ไฟล์ต้นฉบับ)
# รันจากที่ไหนก็ได้:  bash tools/map/update_map.sh
# ผลลัพธ์:
#   _text_cache/            ข้อความที่ดึงจาก PDF/docx/pptx (ไม่ขึ้น git)
#   _text_cache/_map_data.json  ข้อมูลดิบของแผนที่ (ไม่ขึ้น git)
#   specs/แผนที่ไฟล์/*.md   แผนที่ (สร้างอัตโนมัติ — แก้มือแล้วจะถูกเขียนทับ)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
mkdir -p "$ROOT/_text_cache"
python -I "$HERE/build_map.py" "$ROOT" "$ROOT/_text_cache" "$ROOT/_text_cache/_map_data.json"
python -I "$HERE/render_map.py" "$ROOT/_text_cache/_map_data.json" "$ROOT/specs/แผนที่ไฟล์"
echo "เสร็จ — แผนที่อยู่ที่ specs/แผนที่ไฟล์/00_ภาพรวม.md"
