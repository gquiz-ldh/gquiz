#!/bin/bash
# Dựng toàn bộ GQUIZ từ mã nguồn:
#   math-quiz.html        – bản artifact (claude.ai) / bản gốc
#   dist/index.html, dist/sw.js – bản Firebase (GitHub Pages + Firebase Hosting)
#   dist/fbtest.html      – bản thử với Firebase giả lập (mockfb.js)
#   dist/gquiz-offline.html – bản dùng không cần mạng
set -e
cd "$(dirname "$0")"
[ -d libs/mj/package ] || bash tai-thu-vien.sh
python3 kt_build.py          # sổ tay kiến thức → kt_mod.js (cần Node + Playwright để vẽ công thức trong hình)
bash build_html.sh           # math-quiz.pre70.html + chuỗi bản sửa *_patch.py → math-quiz.html
python3 build_firebase.py
python3 build_firebase.py mock
python3 build_offline.py
echo "Xong: math-quiz.html, dist/"
