# Hướng dẫn viết một sổ tay kiến thức GQUIZ (một môn × một lớp)

Thư mục làm việc: `nguon/` (gọi là SP). Luôn `cd` vào SP trước khi chạy lệnh.

## Việc của bạn
Viết **đúng một tệp** `SP/ks_<slug><lớp>.py` (tên được giao). KHÔNG sửa, xoá hay tạo tệp nào khác (trừ ảnh/html `chk_*` do công cụ kiểm tạo). KHÔNG chạy `kt_build.py`, `build_html.sh`, `build_firebase.py`, không dùng git, không đăng gì lên mạng.

## Định dạng (xem mẫu)
- Mẫu tốt nhất: `ks_khtn7.py` (KHTN, có hình khoa học), `ks_van7.py` (Ngữ văn), `ks_anh6.py` (Tiếng Anh), `ks_lsdl6.py` (Lịch sử – Địa lí, có bản đồ/sơ đồ), `ks_tin6.py` (Tin học), `ks_gdcd6.py`, `ks_cn6.py`. Đọc mẫu cùng loại môn trước khi viết.
- Đầu tệp:
  ```python
  # Sổ tay <Môn> <lớp> (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
  from ku_common import *
  SUBJ = "<tên môn đúng như được giao>"
  def CH(t, k, units, f=""):
      return {"t": t, "k": k, "f": f, "u": units}
  G<lớp> = [ CH(...), ... ]
  G = {"<lớp>": G<lớp>}
  ```
- Một chương: `CH(r"Tên chương", [r"ý chính 1", r"ý chính 2"], [U(...), U(...)])`.
- Một bài: `U(r"Tên bài", [đoạn lí thuyết...], S(w, h, ...hình..., cap="chú thích"), [(r"Tên dạng bài", r"Phương pháp", [(r"Đề ví dụ", [r"bước 1", r"bước 2", ..., r"Vậy ..."])]), ...])`.
- Hàm vẽ (trong `kt_svg.py`, `ku_common.py`): `S(w,h,*body,cap=)`, `L` đoạn thẳng, `R` hình chữ nhật (rx bo góc), `C` tròn, `E` elip, `P(pts)` đa giác/đường gấp khúc, `T(x,y,chữ,lớp,canh)` chữ, `Ar` mũi tên, `D` chấm, `arc`, `bars` biểu đồ cột, `table` bảng, `numline` trục số. Lớp màu: nét `"s"`, `"s thin"`, `"s a"` (màu nhấn), tô `"s f1"`, `"s f2"` (KHÔNG có f3), nét đứt `"s d"`, nét xám `"s g"`; chữ `"t"`, `"t sm"` (nhỏ), `"t b"` (đậm), `"t it"` (nghiêng), `"t a"` (màu nhấn), `"t g"` (xám). Ghép bằng `+` hoặc truyền nhiều đối số vào `S`.

## Nội dung
- Chương trình **GDPT 2018, bộ Kết nối tri thức với cuộc sống**, ĐỦ các chương/chủ đề của cả năm học, đúng thứ tự sách. Mỗi bài trong sách nên có một `U` (gộp bài ôn tập/thực hành ngắn nếu hợp lý). Mục tiêu: khoảng 8–14 chương, 18–35 bài.
- Mỗi bài: ≥ 3 đoạn lí thuyết **chi tiết, chính xác** (định nghĩa, tính chất, công thức, ví dụ minh hoạ, lưu ý hay nhầm), 1 hình SVG minh hoạ **có ý nghĩa** (sơ đồ, bảng, biểu đồ, mô hình, trục thời gian, lược đồ…), 1–2 dạng bài, mỗi dạng có phương pháp và ≥ 1 ví dụ; lời giải là danh sách các bước, **bước cuối bắt đầu bằng "Vậy"**.
- Tự viết bằng lời của mình (không chép nguyên văn sách). Kiến thức phải đúng; số liệu, mốc lịch sử, công thức phải chính xác. Không có tên người thật đang sống (trừ nhân vật lịch sử, tác giả văn học), không thông tin cá nhân.
- **Tiếng Anh**: giải thích bằng tiếng Việt, ví dụ và bài tập bằng tiếng Anh (theo từng Unit của sách lớp đó: từ vựng chủ đề, ngữ pháp, phát âm).
- **Ngữ văn**: theo từng bài học (thể loại, văn bản đọc, tiếng Việt, viết, nói và nghe); có dàn ý mẫu khi là bài viết.
- Lớp 10–12 **Giáo dục công dân** = môn *Giáo dục kinh tế và pháp luật* nhưng SUBJ vẫn là `"Giáo dục công dân"`. Lớp 10–12 **Công nghệ**: chọn định hướng *Công nghệ (Thiết kế và Công nghệ / Công nghệ điện – điện tử)* cho 10–12 và ghi rõ trong tên chương. **Tin học** 10–12: phần chung cho mọi học sinh (định hướng Khoa học máy tính khi cần chọn).

## Quy tắc kỹ thuật (bắt buộc)
- Công thức trong `$...$` (TeX của MathJax), ví dụ `$v = \dfrac{s}{t}$`, hoá học `$\mathrm{H_2SO_4}$`, `$\mathrm{2H_2 + O_2 \xrightarrow{t^\circ} 2H_2O}$`. Trong `$...$` không có thẻ HTML. Không dùng `$` cho tiền tệ (viết "đô la", "USD").
- Dùng chuỗi thô `r"..."`. Định dạng chữ: `<b>…</b>`, `<i>…</i>`, `<br>` được phép.
- Trong nhãn hình `T(...)`: chữ `<` viết `&lt;`, `>` viết `&gt;`, `&` viết `&amp;`. Nhãn là công thức thì viết cả nhãn trong `$...$`, ví dụ `T(50, 20, r"$F_{hd}$", "t it")`.
- Hình: chọn `S(w, h)` vừa đủ (w 300–440, h 100–260), mọi nét và chữ nằm **trong** khung, chữ không đè lên nhau hay lên nét; mỗi chữ "t sm" rộng ~6,5 px/ký tự – tính trước khi đặt.

## Tự kiểm (bắt buộc, lặp đến khi đạt)
1. `cd SP && python3 -W error -c "import ks_<tên>"` – không lỗi cú pháp.
2. `python3 ks_check.py ks_<tên>.py` – phải in `✓ ĐẠT`.
3. Mở ảnh `SP/chk_ks_<tên>.png` bằng công cụ Read (ảnh dài thì xem được – nhãn công thức `$..$` hiện chữ thô là bình thường). Sửa mọi hình có chữ bị chồng, bị cắt ra ngoài khung, hình trống hay vô nghĩa. Chạy lại bước 2.

## Báo cáo cuối (ngắn)
Tên tệp, số chương / bài / dạng / ví dụ (dòng thống kê của ks_check), danh sách chương, và những điểm còn chưa chắc chắn (nếu có).
