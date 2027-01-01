# Kiểm thử

Cài một lần: `cd nguon/kiem-thu && npm install` (Playwright dùng Chromium có sẵn trên máy, hoặc chạy `npx playwright install chromium`).

| Lệnh (chạy trong `nguon/`) | Kiểm tra gì |
|---|---|
| `node kiem-thu/kiem-tra-nhanh.js` | Mở bản ngoại tuyến và bản Firebase, phải in `errors []` hai lần |
| `node kiem-thu/li-xi-giao-dien.js` | Lì xì Tết + ví giáo viên 1000 token trên bản thử `dist/fbtest.html` |
| `node tol.js` | Lớp online: giáo viên + học sinh (bảng chung, hỏi cả lớp, giơ tay, trò chuyện, tin nhắn, thông báo) trên bản artifact với `kiem-thu/mock-claude.js` |
| `node tol2.js` | Học sinh tài khoản lớp nhắn tin + link vào lớp `#lop=…` + mã QR |
| `npx firebase emulators:exec --only firestore "node kiem-thu/luat-li-xi.js ../firestore.rules"` | Luật Firestore cho lì xì / ví (tương tự cho `luat-de-kiem-tra.js`, `luat-kiem-tra-mieng.js`) |

Các tệp thử luật nối tới trình giả lập ở cổng 8181: đặt `FIRESTORE_EMULATOR_HOST=127.0.0.1:8181` hoặc sửa `port` trong tệp cho khớp.
Luật `/gopy` của Cố vấn có bộ thử riêng: `covan/thu-luat.mjs`.

`kiem-thu/mock-claude.js` giả lập `window.claude` (db + user) của bản artifact, có luật giống bản Claude cho `dm/{self}` và `dmx`. Nếu Playwright trong `kiem-thu/node_modules` khác phiên bản trình duyệt trên máy, chạy bài thử bằng Playwright cài sẵn của máy (chép tệp ra ngoài thư mục `kiem-thu/`).
