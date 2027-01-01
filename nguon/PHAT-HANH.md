# GQUIZ – Mã nguồn và cách phát hành

Thư mục này chứa **toàn bộ mã nguồn và công cụ tạo trang** GQUIZ. Trang mà học sinh đang dùng (`index.html` ở gốc kho) được **dựng ra** từ đây, không sửa tay.

> Kho công khai: không ghi khoá, mật khẩu, thông tin học sinh vào bất kỳ tệp nào. Khoá tài khoản dịch vụ Firebase chỉ nằm trong **GitHub → Settings → Secrets → `FIREBASE_SERVICE_ACCOUNT`**.

## 1. Trang được dựng thế nào

```
math-quiz.pre70.html            bản gốc (đến v69)
  + chuỗi bản sửa *_patch.py     liệt kê theo thứ tự trong build_html.sh (v70 → nay)
  + các mô-đun *_mod.js          trò chơi lớn: Đấu súng 3D, Đua thú, phòng chơi, token, thách đấu
  + kt_mod.js                    sổ tay kiến thức (sinh ra bởi kt_build.py)
  = math-quiz.html               bản gốc hoàn chỉnh (dùng cho artifact trên claude.ai)
      → build_firebase.py → dist/index.html, dist/sw.js   (bản chạy trên GitHub Pages + Firebase Hosting)
      → build_firebase.py mock → dist/fbtest.html        (bản thử với Firebase giả lập mockfb.js)
      → build_offline.py → dist/gquiz-offline.html       (bản không cần mạng, gói kèm thư viện)
```

Sổ tay kiến thức:
- Toán: `kt67.py`, `kt89.py`, `kt1012.py` (chương) + `ku6.py … ku12.py` (từng bài) + `sol6.py … sol12.py` (lời giải từng bước), dùng chung `ku_common.py`, `kt_svg.py`.
- Các môn khác: mỗi môn × lớp một tệp `ks_<môn><lớp>.py` (mẫu: `ks_khtn6.py`).
- `kt_tex.js` + `mj_page.html` đổi công thức trong hình thành SVG bằng MathJax (cần Chromium qua Playwright).
- `hang-doi-so-tay.json`: các môn × lớp còn phải viết (`todo`) và đã xong (`done`).

## 2. Cài đặt (một lần)

Cần: Python 3.10+, Node.js 20+, npm, Chromium cho Playwright.

```bash
cd nguon
bash tai-thu-vien.sh                 # tải mathjax, pdf.js, three.js, xlsx… đúng phiên bản vào libs/
npm install -g playwright            # hoặc: cd kiem-thu && npm install && npx playwright install chromium
```

## 3. Dựng trang

```bash
cd nguon
bash dung-trang.sh
```

Kết quả: `math-quiz.html` và thư mục `dist/` (đều không đưa lên kho, đã có trong `.gitignore`).

## 4. Quy trình phát hành (làm đúng thứ tự)

1. **Lấy bản mới nhất:** `git checkout main && git pull`.
2. **Kiểm tra đồng bộ:** `bash nguon/kiem-tra-dong-bo.sh` → phải ra `✓ index.html giống hệt` và `✓ sw.js giống hệt`.
   - Nếu `✗`: có người (phần mềm **Cố vấn**, thầy, phiên khác) đã sửa thẳng `index.html`. Xem `git log -p -- index.html`, **chép nguyên văn** thay đổi đó thành một bản sửa mới (mẫu: `gopy_patch.py`, `retry_patch.py`), thêm vào cuối `build_html.sh`, chạy lại tới khi `✓`. Chỉ sau đó mới thêm thay đổi mới.
3. **Thêm thay đổi:** viết `ten_patch.py` mới, thêm vào cuối chuỗi trong `build_html.sh`:
   ```bash
   sed -i 's/&& python3 retry_patch.py/&& python3 retry_patch.py \&\& python3 ten_patch.py/' build_html.sh
   ```
   Mẫu một bản sửa: hàm `rep(old, new, cnt)` thay đúng `cnt` chỗ, báo lỗi nếu không khớp; có dòng `if "dấu hiệu" in s: sys.exit("đã áp dụng")` để chạy lại không bị áp hai lần.
4. **Dựng và thử:** `bash dung-trang.sh`, rồi các bài thử ở `kiem-thu/README.md` (ít nhất `node kiem-thu/kiem-tra-nhanh.js` phải in `errors []` hai lần).
5. **Luật Firestore:** sửa thẳng `../firestore.rules` (gốc kho). Thử bằng trình giả lập (xem `kiem-thu/README.md`).
6. **Chép lên gốc kho:** `bash chep-len-goc.sh` (chép `dist/index.html`, `dist/sw.js`; kiểm tra còn nút Góp ý, nút Làm lại câu sai, luật `/gopy`, email giáo viên đúng 1 chỗ).
7. **Commit, mở Pull request, thầy bấm Merge.** Khi vào `main`, GitHub Actions tự làm:
   - `firestore-rules.yml`: cập nhật luật Firestore (khi `firestore.rules` đổi);
   - `hosting.yml`: đưa trang lên **gquizvn.web.app** và **gquiz-167d4.web.app** (chỉ deploy từ thư mục sạch `_site/public`, không bao giờ deploy gốc kho vì có tệp khoá tạm `gha-creds-*.json`);
   - GitHub Pages: **gquiz-ldh.github.io/gquiz**.
8. (Tuỳ chọn) Bản artifact trên claude.ai: chỉ làm được trong Claude – gói `math-quiz.html` vào trang và đăng lại artifact GQUIZ.

### Những thứ không được ghi đè
- Nút **“Góp ý cho GQUIZ”** (`gopy_patch.py`) và luật `match /gopy/` trong `firestore.rules`.
- Nút **“Làm lại câu sai”** (`retry_patch.py`).
- Thư mục **`covan/`** (phần mềm Cố vấn) và mọi tệp trong `.github/`.
- Email giáo viên quản trị chỉ ở **một** chỗ: hàm `teacherEmails()` trong `firestore.rules`.

## 5. Token

- Hiện tại ví token (`wallets/{uid}`) do **trình duyệt ghi**, luật Firestore kiểm tra từng lần cộng/trừ (miễn phí mỗi ngày: giáo viên 1000, học sinh 100; thưởng tối đa 20/lần, 1000/ngày; chia 80/20 khi dùng câu hỏi của giáo viên khác; mã nạp; cửa hàng Đấu súng).
- **Lì xì Tết** (`lixi_patch.py` + hàm `lixiOk` trong `firestore.rules`): từ 29/12/2026 đến hết 15/2/2027, mỗi học sinh một bao/ngày, 5–200 token. Số token = bậc theo 3 ký tự đầu của SHA-256(`uid:ngày:gquiz-lixi`), nên luật tự tính lại được, không ai chọn được bao to. Muốn đổi ngày: sửa `LX_FROM/LX_TO` trong `lixi_patch.py` **và** hai số `20261229`, `20270215` trong `firestore.rules`.
- **Máy chủ token (Cloud Functions)** đã viết xong nhưng **đang tạm dừng** (cần gói Blaze, thẻ chưa xác minh được):
  - mã máy chủ: `../functions/` (`tokcore.js` là lõi, có bộ thử trong `kiem-thu/`), workflow `functions.yml`;
  - bản sửa trang dùng máy chủ: `tok4_patch.py` (chưa nằm trong `build_html.sh`);
  - luật khoá ví: `may-chu/luat-token-khi-co-may-chu.rules`.
  - Để bật: nâng Firebase lên Blaze; thêm cho tài khoản dịch vụ `firebase-adminsdk-fbsvc` các vai trò *Administrateur Cloud Functions*, *Utilisateur du compte de service*, *Administrateur Service Usage*, *Administrateur Artifact Registry*; chạy workflow “Cập nhật máy chủ token” (Run workflow) tới khi xanh; **sau đó** mới thêm `tok4_patch.py` vào cuối `build_html.sh`, thay đoạn luật token, phát hành. (Làm ngược thứ tự thì token sẽ hỏng với mọi người.)
  - Trước khi bật máy chủ, mỗi lần merge thay đổi trong `functions/` sẽ có một lần chạy `functions.yml` báo đỏ – bình thường.

## 6. Ghi chú khác
- `build_firebase.py`: cấu hình Firebase web (`apiKey` của `gquiz-167d4` là khoá công khai, vốn đã có trong `index.html`). Phần AI (Gemini) đang tắt, `AI_CFG` để trống – không điền khoá thật vào kho công khai.
- `sw.js` (cache cho điện thoại) có `VER` = 10 ký tự đầu SHA-1 của `index.html`, `build_firebase.py` tự tính.
- Chủ đề Tết đang bật mặc định (`tet_patch.py`, dùng lại các lớp `xmas`). Sau Tết có thể thêm một bản sửa đổi chủ đề.
- Phiên bản cuối do Claude phát hành: **v116** (lì xì Tết, giáo viên 1000 token), sau đó Cố vấn thêm Góp ý và Làm lại câu sai.

## 7. Lớp online (v124–v125)
- `olc_mod.js` + `olc_patch.py`: buổi học trực tuyến, bảng chung, hỏi cả lớp, giơ tay, trò chuyện, tin nhắn riêng, thông báo.
- **Link vào lớp** `#lop=<mã buổi học>` (nút 🔗 Link vào lớp, có mã QR): học sinh bấm là vào thẳng buổi học, kể cả khi khác lớp. Nút 🎥 Tạo phòng riêng tạo một phòng Jitsi (`meet.jit.si/GQUIZ-<lớp>-<8 ký tự ngẫu nhiên>`).
- **Tài khoản lớp nhắn tin** (chỉ bản Claude): hộp thư ở `dm/<mã tài khoản Claude của máy>/a/<tên đăng nhập>`; mục lục `dmx/acc~<tên>~<mã máy>` chỉ có tên, lớp, thời điểm (luật artifact `dmx`: đọc view, ghi interact). Đường tới hộp thư luôn lấy từ tên mục. Bản Firebase: tài khoản lớp chưa nhắn riêng được.
- Bài thử: `node tol.js`, `node tol2.js` (xem `kiem-thu/README.md`).
