#!/bin/bash
# Chạy TRƯỚC khi thêm thay đổi mới: dựng trang từ mã nguồn hiện tại rồi so với index.html / sw.js đang ở gốc kho.
# Nếu khác: ai đó (phần mềm Cố vấn, thầy, phiên khác) đã sửa thẳng index.html. Phải chép nguyên văn thay đổi đó
# thành một bản sửa *_patch.py (xem gopy_patch.py, retry_patch.py) rồi chạy lại đến khi GIỐNG HỆT, sau đó mới làm tiếp.
cd "$(dirname "$0")"
bash dung-trang.sh > /dev/null || exit 2
ok=0
for f in index.html sw.js; do
  if cmp -s "dist/$f" "../$f"; then echo "✓ $f giống hệt bản trên kho"; else echo "✗ $f KHÁC bản trên kho – xem: git log -p -- $f"; ok=1; fi
done
exit $ok
