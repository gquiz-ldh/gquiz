# Bàn giao: GQUIZ Cố vấn (29/12/2026)

Đọc tệp này trước khi làm tiếp. Trả lời thầy bằng tiếng Việt, xưng “em”, gọi “thầy”. Kho mã công khai: không ghi khoá, mật khẩu, thông tin học sinh.

## Yêu cầu thầy đã chốt
- Phần mềm tự đề xuất ý tưởng cập nhật GQUIZ; **thầy duyệt rồi mới sửa**.
- Nguồn ý tưởng: AI tự nghĩ, góp ý của học sinh/giáo viên, số liệu làm bài, thầy tự ghi.
- Chạy **độc lập với Claude**: GitHub Actions + Gemini bản miễn phí.

## Đã có trên main (merge ngày 29/12/2026, Pull request 1, 2, 5)
| Tệp | Việc |
|---|---|
| `covan/lib.mjs` | Gọi Gemini (tự chọn Flash mới nhất, hết lượt thì đổi mô hình), GitHub, đọc Firestore, che thông tin riêng, chia mã nguồn thành mục |
| `covan/ytuong.mjs` | Mỗi ngày mở một Issue ý tưởng; viết kế hoạch cho Issue thầy tự mở |
| `covan/lam.mjs` | Đọc bình luận `duyệt` / `sửa: …` / `bỏ`; AI viết bản sửa, kiểm tra vùng cấm, cú pháp, thử tối đa 3 lần |
| `covan/thu.mjs` | Chạy trang trong Chrome ngắt mạng, so lỗi với bản đang dùng |
| `covan/thu-nghiem.mjs` | Bộ thử giả lập: `node covan/thu-nghiem.mjs` |
| `covan/thu-luat.mjs` | Thử luật `/gopy` trong trình giả lập Firestore (lệnh ở dòng 2 của tệp) |
| `.github/workflows/covan-*.yml` | Lịch 6:12 sáng và xử lý bình luận, mở Pull request, tạo bản xem trước |
| `index.html`, `firestore.rules`, `sw.js` | Nút “Góp ý cho GQUIZ” + luật `/gopy` (mỗi người một góp ý mỗi ngày) |

Hướng dẫn cho thầy: `covan/HUONG-DAN.md`.

## Đã thử / chưa thử
- Đạt với dịch vụ giả lập: từ ý tưởng tới bản sửa, chặn người lạ, vùng cấm, nút góp ý không gây lỗi mới.
- Luật `/gopy`: 31 phép thử đều đạt trong trình giả lập Firestore (29/12/2026).
- Đã chạy thật ngày 29/12/2026: Gemini, đọc Firestore, mở phiếu, viết bản sửa, mở Pull request, tạo bản xem trước.
- Thầy đã thử nút “Làm lại câu sai” (phiếu 3) bằng tài khoản thật: đạt.

## Bài học
- Khoá Gemini đầu tiên bị Google từ chối (403), khoá tạo lại thì chạy được.
- Hết lượt ở mô hình mạnh thì phần mềm tự dùng bản Flash-Lite, chất lượng mã kém hơn.
- Mỗi lần `sửa: …`, AI viết lại từ đầu trên main, **không thấy** bản sửa trước. Yêu cầu trong phiếu phải tự đủ ý.
- Bản AI viết đạt phép thử tự động vẫn có thể sai (bản đầu của phiếu 3 dùng chung danh sách cho mọi tài khoản). Đọc mã trước khi thầy merge.

## Việc còn lại
1. Xem lịch 6:12 sáng có tự mở phiếu không (chưa chạy lần nào tính tới 29/12/2026).
2. Khi thầy nhờ: đọc và chạy thử Pull request do Cố vấn mở. Hỏi thầy trước khi mở Pull request; **chỉ thầy bấm Merge** (merge vào main là đưa thẳng lên trang học sinh đang dùng).
3. Sửa `index.html` thì tính lại `VER` trong `sw.js` = 10 ký tự đầu SHA-1 của `index.html`. Sửa luật `/gopy` thì chạy lại `covan/thu-luat.mjs`.

## Lưu ý
Một phiên Claude khác đang phát hành GQUIZ hằng ngày (Sổ tay kiến thức) từ mã nguồn riêng của nó, nên có thể **ghi đè** `index.html` trên main. Phiên đó cần đưa nút góp ý, nút “Làm lại câu sai” và các thay đổi của Cố vấn vào nguồn của nó trước khi phát hành.
