# GQUIZ Cố vấn – hướng dẫn

Mỗi sáng khoảng 6:12, phần mềm đọc số liệu và góp ý, nghĩ **một** ý tưởng cho GQUIZ rồi mở một phiếu trong mục **Issues**. Phần mềm chạy trên GitHub, dùng AI Gemini, không cần Claude.

## Cài đặt (một lần)

1. **Tạo khoá AI:** vào https://aistudio.google.com/apikey, tạo khoá trong một dự án **không bật thanh toán**. Nên dùng Gmail cá nhân: tài khoản trường có thể bị quản trị viên chặn. Vào kho gquiz trên GitHub: Settings → Secrets and variables → Actions → New repository secret. Tên: `GEMINI_API_KEY`. Dán khoá vào ô Secret. Không gửi khoá cho ai và không dán vào mã nguồn.
2. **Cho phép mở Pull request:** Settings → Actions → General → cuối trang, đánh dấu **Allow GitHub Actions to create and approve pull requests** → Save.
3. **Nhận thông báo:** ở trang chính của kho, bấm Watch → All Activity. Cài thêm ứng dụng GitHub trên điện thoại nếu muốn.
4. **Chạy thử ngay:** Actions → **Cố vấn – Ý tưởng mới** → Run workflow. Vài phút sau, mở mục Issues để xem phiếu.

Secret `FIREBASE_SERVICE_ACCOUNT` đã có sẵn thì phần mềm tự dùng để đọc số liệu.

## Dùng hằng ngày

Mở phiếu và viết một bình luận:

| Thầy viết | Phần mềm làm |
|---|---|
| `duyệt` | Viết bản sửa, chạy thử trong Chrome, gửi địa chỉ xem thử và Pull request |
| `sửa: nút to hơn, màu xanh` | Làm lại theo ý thầy |
| `bỏ` | Đóng phiếu |

Xem thử thấy ưng thì mở Pull request, bấm **Merge pull request**. Chỉ lúc này GQUIZ mới thay đổi. Muốn quay về bản cũ: mở lại Pull request đó, bấm **Revert** rồi Merge.

**Ý tưởng của thầy:** Issues → New issue → 💡 Ý tưởng của thầy cô. Phần mềm viết thành kế hoạch, thầy trả lời `duyệt` để làm.

## Giới hạn

- Kho mã công khai nên **phiếu ai cũng đọc được**. Đừng ghi tên học sinh, mật khẩu hay khoá vào phiếu. Người ngoài bình luận cũng không điều khiển được phần mềm.
- Phần mềm chỉ sửa `index.html`; không đụng tới tài khoản, mật khẩu, token, luật bảo mật và máy chủ.
- Gemini miễn phí có hạn mức mỗi ngày. Hết lượt thì phần mềm báo, hôm sau viết `duyệt` lại.
- Google có thể dùng dữ liệu gửi qua gói miễn phí để cải tiến sản phẩm. Phần mềm chỉ gửi số liệu đã gộp và góp ý đã che email, số điện thoại; tên người mà học sinh tự gõ trong góp ý thì không che được.
- Có 5 phiếu chờ duyệt thì phần mềm tạm nghỉ.
- Kho không có cập nhật nào trong 60 ngày thì GitHub tắt lịch tự chạy: vào Actions bấm Enable workflow để bật lại.
- **Mỗi lần nhờ Claude sửa GQUIZ**, hãy dặn lấy bản mới nhất trên GitHub trước, nếu không bản của Claude sẽ ghi đè các thay đổi từ Cố vấn.

**Tạm dừng:** Actions → Cố vấn – Ý tưởng mới → ⋯ → Disable workflow.
