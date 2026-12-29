#!/bin/bash
# Sau khi dựng và thử xong: chép bản Firebase lên gốc kho (index.html, sw.js). firestore.rules sửa thẳng ở gốc kho.
set -e
cd "$(dirname "$0")"
cp dist/index.html dist/sw.js ../
# email quản trị chỉ nằm đúng 1 chỗ: hàm teacherEmails() trong firestore.rules
n=$(grep -c "function teacherEmails() { return \['[^']*@[^']*'\]; }" ../firestore.rules || true)
[ "$n" = "1" ] || { echo "✗ firestore.rules phải có đúng 1 dòng teacherEmails() chứa email giáo viên (đang là $n)"; exit 1; }
for k in 'id="gyRow"' 'id="btnRetryWrong"'; do grep -q "$k" ../index.html || { echo "✗ mất $k"; exit 1; }; done
grep -q 'match /gopy/' ../firestore.rules || { echo "✗ mất luật /gopy"; exit 1; }
echo "✓ Đã chép. Kiểm tra: git -C .. status"
