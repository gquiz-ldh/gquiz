# Bàn giao: GQUIZ Cố vấn (29/12/2026)

Đọc tệp này trước khi làm tiếp. Trả lời thầy bằng tiếng Việt, xưng “em”, gọi “thầy”. Kho mã công khai: không ghi khoá, mật khẩu, thông tin học sinh.

## Yêu cầu thầy đã chốt
- Phần mềm tự đề xuất ý tưởng cập nhật GQUIZ; **thầy duyệt rồi mới sửa**.
- Nguồn ý tưởng: AI tự nghĩ, góp ý của học sinh/giáo viên, số liệu làm bài, thầy tự ghi.
- Chạy **độc lập với Claude**: GitHub Actions + Gemini bản miễn phí.

## Đã có trong nhánh `covan/phan-mem-co-van` (tách từ main 9e19b51, v116)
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
- **Chưa thử:** Gemini thật, Firestore thật, bản xem trước Firebase Hosting, mở Pull request từ Actions.

## Việc còn lại
1. (29/12/2026: main vẫn là 9e19b51, chưa cần hợp; kiểm tra lại ngay trước khi mở Pull request.) Lấy main mới nhất rồi hợp vào nhánh. Nếu `index.html` đổi: tính lại `VER` trong `sw.js` = 10 ký tự đầu SHA-1 của `index.html`, chạy lại bộ thử.
2. ✅ Đã thử luật `/gopy`. Khi sửa luật này thì chạy lại `covan/thu-luat.mjs`.
3. Hỏi thầy rồi mới mở Pull request; **chỉ thầy bấm Merge** (merge vào main là đưa thẳng lên trang học sinh đang dùng).
4. Thầy tự tạo secret `GEMINI_API_KEY` và bật quyền mở Pull request cho Actions (`HUONG-DAN.md`). Không hỏi xin khoá trong trò chuyện.
5. Chạy thử “Cố vấn – Ý tưởng mới” bằng Run workflow, sau đó thử `duyệt` một ý tưởng nhỏ.

## Lưu ý
Một phiên Claude khác đang phát hành GQUIZ hằng ngày (Sổ tay kiến thức) từ mã nguồn riêng của nó, nên có thể **ghi đè** `index.html` trên main. Phiên đó cần đưa nút góp ý và các thay đổi của Cố vấn vào nguồn của nó trước khi phát hành.
