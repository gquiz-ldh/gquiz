# Kiểm thử

Cài một lần: `cd nguon/kiem-thu && npm install` (Playwright dùng Chromium có sẵn trên máy, hoặc chạy `npx playwright install chromium`).

| Lệnh (chạy trong `nguon/`) | Kiểm tra gì |
|---|---|
| `node kiem-thu/kiem-tra-nhanh.js` | Mở bản ngoại tuyến và bản Firebase, phải in `errors []` hai lần |
| `node kiem-thu/li-xi-giao-dien.js` | Lì xì Tết + ví giáo viên 1000 token trên bản thử `dist/fbtest.html` |
| `npx firebase emulators:exec --only firestore "node kiem-thu/luat-li-xi.js ../firestore.rules"` | Luật Firestore cho lì xì / ví (tương tự cho `luat-de-kiem-tra.js`, `luat-kiem-tra-mieng.js`) |

Các tệp thử luật nối tới trình giả lập ở cổng 8181: đặt `FIRESTORE_EMULATOR_HOST=127.0.0.1:8181` hoặc sửa `port` trong tệp cho khớp.
Luật `/gopy` của Cố vấn có bộ thử riêng: `covan/thu-luat.mjs`.
