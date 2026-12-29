# Sổ tay Tin học 6 (Kết nối tri thức với cuộc sống, GDPT 2018)
from ku_common import *
from ks_van6 import CH, boxes, tree
from ks_anh6 import two
SUBJ = "Tin học"

def flow(items, y0=6, w=150, h=24, gap=12, x=105):
    """Sơ đồ khối dọc: items = [(kiểu, chữ)], kiểu 'o' bắt đầu/kết thúc, 'r' xử lí, 'd' điều kiện."""
    out = ""; y = y0
    for i, (k, t) in enumerate(items):
        cx = x + w / 2
        if k == "o": out += E(cx, y + h / 2, w / 2, h / 2, "s f1")
        elif k == "d": out += P([(cx, y - 3), (x + w + 10, y + h / 2), (cx, y + h + 3), (x - 10, y + h / 2)], "s f2")
        else: out += R(x, y, w, h, "s", 4)
        out += T(cx, y + h * 0.68, t, "t sm")
        if i < len(items) - 1: out += Ar(cx, y + h + (3 if k == "d" else 0), cx, y + h + gap)
        y += h + gap
    return out

G6 = [
CH(r"Chủ đề 1. Máy tính và cộng đồng", [
  r"Thông tin, dữ liệu và vai trò của thông tin.",
  r"Quá trình xử lí thông tin của con người và máy tính.",
  r"Biểu diễn thông tin bằng bit; các đơn vị đo dung lượng.",
 ], [
 U(r"Bài 1. Thông tin và dữ liệu", [
   r"<b>Thông tin</b> là những gì đem lại hiểu biết cho con người về thế giới xung quanh và về chính mình.",
   r"<b>Dữ liệu</b> là thông tin được ghi lại dưới dạng chữ, số, hình ảnh, âm thanh… Vật chứa dữ liệu: giấy, đĩa, thẻ nhớ, ổ cứng…",
   r"Cùng một dữ liệu có thể đem lại thông tin khác nhau cho những người khác nhau. Ví dụ: con số $38^\circ C$ trên nhiệt kế là dữ liệu; biết mình bị sốt là thông tin.",
   r"<b>Vai trò của thông tin</b>: giúp con người hiểu biết, đưa ra quyết định đúng (xem dự báo thời tiết để mang áo mưa…).",
  ], S(360, 110, boxes([("Dữ liệu", "số, chữ, ảnh"), ("Xử lí", "hiểu, phân tích"), ("Thông tin", "hiểu biết mới")], y=30)),
  [(r"Phân biệt dữ liệu, thông tin và vật mang tin", r"Dữ liệu là cái được ghi lại (con số, chữ, hình); thông tin là ý nghĩa ta hiểu được từ dữ liệu; vật mang tin là thứ chứa dữ liệu.",
    [(r"Đèn giao thông chuyển sang màu đỏ. Hãy chỉ ra dữ liệu, thông tin và quyết định của người đi đường.", [
      r"Dữ liệu: tín hiệu ánh sáng màu đỏ của đèn.",
      r"Thông tin: phải dừng lại, không được đi tiếp.",
      r"Quyết định: người đi đường dừng xe trước vạch dừng.",
      r"Vậy dữ liệu là màu đèn, thông tin là lệnh dừng, nhờ thông tin mà người đi đường đưa ra quyết định đúng."])]),
  ]),
 U(r"Bài 2. Xử lí thông tin", [
   r"Quá trình xử lí thông tin gồm 4 hoạt động: <b>thu nhận → xử lí → lưu trữ → truyền</b>.",
   r"<b>Máy tính</b> cũng xử lí thông tin: thiết bị vào (bàn phím, chuột, micro, máy quét) thu nhận; bộ xử lí (CPU) xử lí; bộ nhớ (RAM, ổ cứng) lưu trữ; thiết bị ra (màn hình, máy in, loa) đưa thông tin ra.",
   r"Máy tính xử lí nhanh, chính xác, lưu trữ được rất nhiều và làm việc liên tục, giúp con người hiệu quả hơn.",
  ], S(360, 110, boxes([("Thiết bị vào", "bàn phím, chuột"), ("Xử lí", "CPU"), ("Thiết bị ra", "màn hình, loa")], y=20), R(130, 82, 100, 22, "s", 6), T(180, 97, "Lưu trữ: bộ nhớ", "t sm"), L(180, 66, 180, 82, "s"), cap="Các thành phần xử lí thông tin của máy tính"),
  [(r"Phân loại thiết bị vào – ra", r"Thiết bị đưa dữ liệu vào máy là thiết bị vào; thiết bị đưa kết quả từ máy ra cho người dùng là thiết bị ra.",
    [(r"Phân loại: bàn phím, màn hình, máy in, chuột, loa, micro, webcam.", [
      r"Thiết bị vào (thu nhận): bàn phím, chuột, micro, webcam.",
      r"Thiết bị ra (đưa thông tin ra): màn hình, máy in, loa.",
      r"Vậy có 4 thiết bị vào và 3 thiết bị ra."])]),
  ]),
 U(r"Bài 3. Thông tin trong máy tính", [
   r"Máy tính biểu diễn thông tin bằng dãy <b>bit</b>; mỗi bit nhận một trong hai giá trị $0$ hoặc $1$.",
   r"Các đơn vị đo dung lượng: $1$ byte $= 8$ bit; $1$ KB $= 1024$ byte; $1$ MB $= 1024$ KB; $1$ GB $= 1024$ MB; $1$ TB $= 1024$ GB.",
   r"Với $n$ bit có thể biểu diễn $2^n$ trạng thái khác nhau. Ví dụ: 2 bit có 4 trạng thái $00, 01, 10, 11$.",
  ], S(360, 100, table(20, 14, [["Đơn vị", "Byte", "KB", "MB", "GB"], ["Bằng", "8 bit", "1024 B", "1024 KB", "1024 MB"]], [64, 64, 64, 64, 64]), cap="Các đơn vị đo dung lượng"),
  [(r"Đổi đơn vị dung lượng", r"Đổi sang đơn vị nhỏ hơn thì nhân 1024 (byte sang bit nhân 8); đổi sang đơn vị lớn hơn thì chia.",
    [(r"Một thẻ nhớ 4 GB chứa được bao nhiêu ảnh, mỗi ảnh 2 MB?", [
      r"Đổi $4$ GB $= 4 \times 1024 = 4096$ MB.",
      r"Số ảnh: $4096 : 2 = 2048$ ảnh.",
      r"Vậy thẻ nhớ chứa được khoảng 2048 ảnh."])]),
   (r"Đếm số trạng thái biểu diễn được", r"Với $n$ bit có $2^n$ dãy bit khác nhau.",
    [(r"Cần ít nhất bao nhiêu bit để mã hoá 6 màu khác nhau?", [
      r"2 bit cho $2^2 = 4$ trạng thái, chưa đủ 6.",
      r"3 bit cho $2^3 = 8$ trạng thái, đủ 6.",
      r"Vậy cần ít nhất 3 bit."])]),
  ]),
 ]),
CH(r"Chủ đề 2. Mạng máy tính và Internet", [
  r"Mạng máy tính, các thành phần của mạng; mạng có dây và không dây.",
  r"Internet và lợi ích của Internet.",
 ], [
 U(r"Bài 4. Mạng máy tính", [
   r"<b>Mạng máy tính</b> là nhóm các máy tính và thiết bị được kết nối để chia sẻ dữ liệu, thiết bị (máy in…) và trao đổi thông tin.",
   r"Thành phần: <b>thiết bị đầu cuối</b> (máy tính, điện thoại, máy in), <b>thiết bị kết nối</b> (cáp mạng, bộ chuyển mạch switch, bộ định tuyến router, điểm truy cập không dây), <b>phần mềm mạng</b>.",
   r"<b>Mạng có dây</b> dùng cáp; <b>mạng không dây</b> (Wi-Fi) dùng sóng, thuận tiện cho thiết bị di động.",
  ], S(360, 120, R(140, 50, 80, 26, "s f1", 6), T(180, 68, "Switch", "t b"), *[R(20 + i * 90, 6, 60, 24, "s", 4) + T(50 + i * 90, 23, n, "t sm") + L(50 + i * 90, 30, 180, 50, "s thin") for i, n in enumerate(["Máy 1", "Máy 2"])], R(290, 6, 60, 24, "s", 4), T(320, 23, "Máy in", "t sm"), L(320, 30, 220, 55, "s thin"), R(140, 92, 80, 24, "s f2", 6), T(180, 109, "Router", "t sm"), L(180, 76, 180, 92, "s"), cap="Một mạng máy tính đơn giản"),
  [(r"Nhận biết thành phần mạng", r"Xét thiết bị dùng để làm việc (đầu cuối) hay để nối các thiết bị (kết nối).",
    [(r"Phân loại: máy tính bàn, điện thoại, cáp mạng, router, máy in, switch.", [
      r"Thiết bị đầu cuối: máy tính bàn, điện thoại, máy in.",
      r"Thiết bị kết nối: cáp mạng, router, switch.",
      r"Vậy mạng gồm thiết bị đầu cuối, thiết bị kết nối và phần mềm mạng điều khiển việc trao đổi dữ liệu."])]),
  ]),
 U(r"Bài 5. Internet", [
   r"<b>Internet</b> là mạng kết nối hàng triệu máy tính và mạng máy tính trên khắp thế giới.",
   r"Đặc điểm: phạm vi toàn cầu, không thuộc sở hữu của ai, thông tin phong phú, dễ tham gia.",
   r"Lợi ích: tìm kiếm thông tin, học tập trực tuyến, liên lạc (thư điện tử, mạng xã hội), giải trí, mua bán.",
   r"Tác hại nếu dùng sai: nghiện game, thông tin sai lệch, lộ thông tin cá nhân; cần sử dụng có chừng mực.",
  ], S(360, 110, two("Lợi ích", "học tập, liên lạc", "Cần tránh", "nghiện, tin giả")),
  [(r"Nêu lợi ích và cách dùng Internet an toàn", r"Gắn mỗi lợi ích với một ví dụ cụ thể; kèm biện pháp phòng tránh tác hại.",
    [(r"Nêu hai lợi ích của Internet đối với học sinh và một điều cần tránh.", [
      r"Lợi ích 1: tra cứu tài liệu, xem bài giảng trực tuyến.",
      r"Lợi ích 2: trao đổi bài với thầy cô, bạn bè qua thư điện tử.",
      r"Cần tránh: dùng quá nhiều thời gian chơi game, tin vào thông tin chưa kiểm chứng.",
      r"Vậy Internet rất hữu ích nếu dùng đúng mục đích và có giới hạn thời gian."])]),
  ]),
 ]),
CH(r"Chủ đề 3. Tổ chức lưu trữ, tìm kiếm và trao đổi thông tin", [
  r"Mạng thông tin toàn cầu (WWW), trang web, trình duyệt.",
  r"Tìm kiếm thông tin bằng máy tìm kiếm; thư điện tử.",
 ], [
 U(r"Bài 6. Mạng thông tin toàn cầu", [
   r"<b>Trang web</b> là trang thông tin có thể chứa chữ, ảnh, âm thanh, video và <b>siêu liên kết</b> (liên kết đến trang khác).",
   r"<b>Website</b> là tập hợp các trang web liên quan, có chung địa chỉ. <b>WWW</b> (World Wide Web) là mạng thông tin toàn cầu gồm các website trên Internet.",
   r"<b>Trình duyệt</b> (Chrome, Edge, Firefox, Cốc Cốc…) là phần mềm để truy cập trang web; gõ địa chỉ (ví dụ <i>vnexpress.net</i>) vào thanh địa chỉ.",
  ], S(360, 110, R(20, 14, 320, 86, "s", 8), R(20, 14, 320, 22, "s f1", 8), T(34, 30, "https://www.example.vn", "t sm", "start"), T(180, 62, "Nội dung trang web", "t"), T(180, 86, "siêu liên kết →", "t sm a"), cap="Trình duyệt với thanh địa chỉ"),
  [(r"Phân biệt trang web, website, trình duyệt", r"Trang web là một trang; website là nhiều trang chung địa chỉ; trình duyệt là phần mềm để xem.",
    [(r"Chrome là gì? vnexpress.net là gì?", [
      r"Chrome dùng để mở và xem trang web ⇒ trình duyệt.",
      r"vnexpress.net gồm nhiều trang tin chung một địa chỉ ⇒ website.",
      r"Vậy Chrome là trình duyệt, còn vnexpress.net là một website."])]),
  ]),
 U(r"Bài 7. Tìm kiếm thông tin trên Internet", [
   r"<b>Máy tìm kiếm</b> (Google, Bing, Cốc Cốc…) giúp tìm trang web theo <b>từ khoá</b>.",
   r"Các bước: mở trình duyệt → vào máy tìm kiếm → gõ từ khoá → nhấn Enter → chọn kết quả phù hợp.",
   r"Chọn từ khoá ngắn gọn, đúng trọng tâm; đặt cụm từ trong dấu ngoặc kép <i>\"…\"</i> để tìm đúng cụm từ đó.",
   r"Cần kiểm tra độ tin cậy của nguồn (trang chính thống, có tác giả, ngày đăng).",
  ], S(360, 110, boxes([("Từ khoá", "gõ vào ô"), ("Tìm kiếm", "nhấn Enter"), ("Kết quả", "chọn trang")], y=30)),
  [(r"Chọn từ khoá phù hợp", r"Giữ lại các từ mang ý chính, bỏ từ thừa; dùng ngoặc kép khi cần đúng cụm từ.",
    [(r"Em muốn tìm thông tin về \"chiến thắng Bạch Đằng năm 938\". Nên gõ từ khoá thế nào?", [
      r"Ý chính: Bạch Đằng, 938.",
      r"Gõ từ khoá: <i>\"chiến thắng Bạch Đằng\" 938</i>.",
      r"Đọc kết quả từ trang chính thống (báo, trang giáo dục).",
      r"Vậy từ khoá nên ngắn gọn, chứa tên sự kiện và năm."])]),
  ]),
 U(r"Bài 8. Thư điện tử", [
   r"<b>Thư điện tử</b> (email) là dịch vụ gửi, nhận thư qua Internet. Địa chỉ thư có dạng <i>tên_đăng_nhập@tên_miền</i>, ví dụ <i>an.nguyen@gmail.com</i>.",
   r"Ưu điểm: nhanh, gửi cùng lúc cho nhiều người, đính kèm tệp, ít tốn kém.",
   r"Một thư gồm: người nhận, chủ đề, nội dung, tệp đính kèm (nếu có).",
   r"Lưu ý: giữ bí mật mật khẩu, không mở thư hay tệp đính kèm lạ, đăng xuất khi dùng máy chung.",
  ], S(360, 110, R(40, 10, 280, 90, "s", 8), T(56, 32, "Đến: ban.lop6a@gmail.com", "t sm", "start"), T(56, 54, "Chủ đề: Bài tập Tin học", "t sm", "start"), L(56, 64, 300, 64, "s thin"), T(56, 84, "Nội dung thư…  📎 baitap.docx", "t sm", "start"), cap="Các phần của một thư điện tử"),
  [(r"Nhận biết địa chỉ thư hợp lệ", r"Địa chỉ phải có đúng một kí tự @, phần trước là tên đăng nhập, phần sau là tên miền có dấu chấm, không có dấu cách.",
    [(r"Địa chỉ nào hợp lệ: (1) hoa.le@gmail.com; (2) hoa le@gmail.com; (3) hoa.legmail.com?", [
      r"(1) Có một @, không có dấu cách, tên miền gmail.com ⇒ hợp lệ.",
      r"(2) Có dấu cách ⇒ không hợp lệ.",
      r"(3) Thiếu kí tự @ ⇒ không hợp lệ.",
      r"Vậy chỉ địa chỉ (1) hợp lệ."])]),
  ]),
 ]),
CH(r"Chủ đề 4. Đạo đức, pháp luật và văn hoá trong môi trường số", [
  r"Tác hại, nguy cơ khi dùng Internet; cách bảo vệ thông tin và tài khoản cá nhân.",
 ], [
 U(r"Bài 9. An toàn thông tin trên Internet", [
   r"Nguy cơ: lộ thông tin cá nhân, bị lừa đảo, bị bắt nạt trên mạng, nhiễm virus, tiếp xúc nội dung xấu, nghiện Internet.",
   r"Bảo vệ: đặt <b>mật khẩu mạnh</b> (ít nhất 8 kí tự, có chữ hoa, chữ thường, số, kí hiệu), không chia sẻ mật khẩu, đăng xuất khi dùng xong.",
   r"Không kết bạn, gặp gỡ người lạ; không mở liên kết, tệp đáng ngờ; dùng phần mềm diệt virus.",
   r"Khi bị đe doạ hay bắt nạt trên mạng: giữ bằng chứng, báo ngay cho bố mẹ, thầy cô.",
  ], S(360, 110, R(110, 20, 140, 70, "s f1", 10), T(180, 50, "🔒 Mật khẩu mạnh", "t b"), T(180, 72, "Ab#2026xyz", "t sm"), cap="Mật khẩu mạnh kết hợp nhiều loại kí tự"),
  [(r"Đánh giá độ mạnh của mật khẩu", r"Kiểm tra: độ dài từ 8 kí tự; có chữ hoa, chữ thường, chữ số, kí hiệu; không dùng tên, ngày sinh.",
    [(r"Mật khẩu nào mạnh nhất: (1) 123456; (2) nam2013; (3) T!nHoc#6a?", [
      r"(1) Chỉ có số, quá ngắn, dễ đoán ⇒ yếu.",
      r"(2) Có tên và năm sinh, 7 kí tự ⇒ yếu.",
      r"(3) 9 kí tự, có chữ hoa, chữ thường, số, kí hiệu ⇒ mạnh.",
      r"Vậy mật khẩu (3) mạnh nhất."])]),
  ]),
 ]),
CH(r"Chủ đề 5. Ứng dụng tin học", [
  r"Sơ đồ tư duy; soạn thảo và định dạng văn bản; trình bày bảng; tìm kiếm và thay thế.",
 ], [
 U(r"Bài 10. Sơ đồ tư duy", [
   r"<b>Sơ đồ tư duy</b> trình bày thông tin bằng chủ đề chính ở giữa, các nhánh là ý chính, nhánh con là ý chi tiết; dùng từ khoá, màu sắc, hình ảnh.",
   r"Ưu điểm: dễ nhớ, dễ thấy mối liên hệ giữa các ý, giúp ghi chép, ôn tập.",
   r"Có thể vẽ trên giấy hoặc bằng phần mềm (MindMaple, XMind…), dễ sửa chữa, chia sẻ.",
  ], S(360, 120, E(180, 60, 52, 20, "s f1"), T(180, 65, "Tin học 6", "t b"), *[R(x, y, 86, 22, "s f2", 8) + T(x + 43, y + 15, n, "t sm") for (x, y, n) in [(14, 8, "Máy tính"), (260, 8, "Internet"), (14, 92, "Văn bản"), (260, 92, "Thuật toán")]], L(132, 52, 100, 26, "s"), L(228, 52, 260, 26, "s"), L(132, 68, 100, 96, "s"), L(228, 68, 260, 96, "s"), cap="Sơ đồ tư duy: chủ đề ở giữa, các nhánh tỏa ra"),
  [(r"Lập sơ đồ tư duy", r"Bước 1: viết chủ đề ở giữa. Bước 2: vẽ các nhánh ý chính. Bước 3: thêm nhánh con chi tiết, dùng từ khoá ngắn.",
    [(r"Lập dàn ý sơ đồ tư duy cho chủ đề \"Mạng máy tính\".", [
      r"Chủ đề giữa: Mạng máy tính.",
      r"Nhánh chính: Khái niệm; Thành phần; Phân loại; Lợi ích.",
      r"Nhánh con của Thành phần: thiết bị đầu cuối, thiết bị kết nối, phần mềm mạng.",
      r"Vậy sơ đồ có 1 chủ đề, 4 nhánh chính và các nhánh con ghi bằng từ khoá."])]),
  ]),
 U(r"Bài 11. Định dạng văn bản", [
   r"<b>Định dạng kí tự</b>: phông chữ, cỡ chữ, kiểu chữ (đậm <b>B</b>, nghiêng <i>I</i>, gạch chân <u>U</u>), màu chữ.",
   r"<b>Định dạng đoạn văn</b>: căn lề (trái, giữa, phải, đều hai bên), khoảng cách giữa các dòng, các đoạn, thụt lề.",
   r"<b>Định dạng trang</b>: hướng giấy (dọc, ngang), lề trang, khổ giấy (A4).",
   r"Phím tắt hay dùng: Ctrl+B (đậm), Ctrl+I (nghiêng), Ctrl+U (gạch chân), Ctrl+E (căn giữa), Ctrl+S (lưu).",
  ], S(360, 110, table(20, 16, [["Ctrl+B", "Ctrl+I", "Ctrl+U", "Ctrl+E"], ["Đậm", "Nghiêng", "Gạch chân", "Căn giữa"]], [80, 80, 80, 80], rh=30), cap="Một số phím tắt định dạng"),
  [(r"Chọn lệnh định dạng phù hợp", r"Xác định yêu cầu thuộc định dạng kí tự, đoạn hay trang rồi chọn lệnh tương ứng.",
    [(r"Muốn tiêu đề \"SỔ LƯU NIỆM\" in đậm, nằm giữa dòng và trang in theo chiều ngang thì làm gì?", [
      r"Chọn tiêu đề, nhấn Ctrl+B để in đậm (định dạng kí tự).",
      r"Nhấn Ctrl+E để căn giữa (định dạng đoạn).",
      r"Vào Layout → Orientation → Landscape để chọn hướng ngang (định dạng trang).",
      r"Vậy cần dùng ba loại định dạng: kí tự, đoạn văn và trang."])]),
  ]),
 U(r"Bài 12. Trình bày thông tin ở dạng bảng", [
   r"Bảng giúp trình bày thông tin cô đọng, dễ so sánh. Bảng gồm các <b>hàng</b>, <b>cột</b>; giao của hàng và cột là <b>ô</b>.",
   r"Tạo bảng: Insert → Table → chọn số cột, số hàng.",
   r"Chỉnh sửa: chèn/xoá hàng, cột; gộp ô (Merge Cells), tách ô (Split Cells); thay đổi độ rộng cột.",
  ], S(360, 120, table(30, 12, [["STT", "Họ tên", "Điểm"], ["1", "An", "9"], ["2", "Bình", "8"], ["3", "Chi", "10"]], [60, 140, 100]), cap="Bảng 3 cột, 4 hàng: mỗi ô là giao của một hàng và một cột"),
  [(r"Xác định số hàng, số cột cần tạo", r"Số cột bằng số mục thông tin; số hàng bằng số đối tượng cộng thêm 1 hàng tiêu đề.",
    [(r"Lập bảng điểm cho 30 học sinh gồm: STT, Họ tên, Toán, Văn, Tin. Cần bảng bao nhiêu hàng, bao nhiêu cột?", [
      r"Mỗi mục thông tin là một cột: 5 cột.",
      r"Mỗi học sinh một hàng, thêm 1 hàng tiêu đề: $30 + 1 = 31$ hàng.",
      r"Vậy cần bảng 5 cột và 31 hàng."])]),
  ]),
 U(r"Bài 13 – 14. Tìm kiếm và thay thế. Hoàn thiện sổ lưu niệm", [
   r"<b>Tìm kiếm</b> (Ctrl+F): tìm nhanh một từ, cụm từ trong văn bản.",
   r"<b>Thay thế</b> (Ctrl+H): nhập từ cần tìm (Find what) và từ thay thế (Replace with); <i>Replace</i> thay từng chỗ, <i>Replace All</i> thay tất cả.",
   r"Thực hành tổng hợp: soạn sổ lưu niệm có tiêu đề, đoạn văn, bảng, hình ảnh; định dạng đẹp, kiểm tra chính tả và lưu tệp.",
  ], S(360, 110, R(40, 14, 280, 84, "s", 8), T(56, 38, "Find what:  Ha Noi", "t sm", "start"), T(56, 62, "Replace with:  Hà Nội", "t sm", "start"), R(190, 72, 110, 20, "s f1", 6), T(245, 86, "Replace All", "t sm"), cap="Hộp thoại Tìm và thay thế"),
  [(r"Dùng thay thế để sửa lỗi hàng loạt", r"Ctrl+H → nhập từ sai ở Find what, từ đúng ở Replace with → Replace All.",
    [(r"Văn bản viết nhầm \"Ha Noi\" ở 15 chỗ. Sửa nhanh thành \"Hà Nội\" thế nào?", [
      r"Nhấn Ctrl+H mở hộp thoại Replace.",
      r"Gõ \"Ha Noi\" vào Find what, \"Hà Nội\" vào Replace with.",
      r"Nhấn Replace All, máy báo đã thay 15 chỗ.",
      r"Vậy dùng Replace All sửa tất cả lỗi chỉ trong một lần."])]),
  ]),
 ]),
CH(r"Chủ đề 6. Giải quyết vấn đề với sự trợ giúp của máy tính", [
  r"Thuật toán, mô tả thuật toán; ba cấu trúc điều khiển: tuần tự, rẽ nhánh, lặp; chương trình máy tính.",
 ], [
 U(r"Bài 15. Thuật toán", [
   r"<b>Thuật toán</b> là một dãy các chỉ dẫn rõ ràng, có trình tự để giải quyết một nhiệm vụ.",
   r"Thuật toán có <b>đầu vào</b> (input) và <b>đầu ra</b> (output).",
   r"Mô tả thuật toán bằng <b>ngôn ngữ tự nhiên</b> (liệt kê các bước) hoặc bằng <b>sơ đồ khối</b>: hình elip (bắt đầu/kết thúc), hình chữ nhật (xử lí), hình thoi (điều kiện), mũi tên (trình tự).",
  ], S(360, 150, flow([("o", "Bắt đầu"), ("r", "Nhập a, b"), ("r", "S ← a × b"), ("o", "In S, kết thúc")], y0=6, h=26, gap=10), cap="Sơ đồ khối tính diện tích hình chữ nhật"),
  [(r"Mô tả thuật toán bằng các bước", r"Xác định đầu vào, đầu ra; liệt kê các bước theo đúng thứ tự từ đầu vào đến đầu ra.",
    [(r"Mô tả thuật toán tính chu vi hình chữ nhật biết chiều dài $a$ và chiều rộng $b$.", [
      r"Đầu vào: $a$, $b$. Đầu ra: chu vi $P$.",
      r"Bước 1: nhập $a$, $b$.",
      r"Bước 2: tính $P = 2 \times (a + b)$.",
      r"Bước 3: thông báo $P$, kết thúc.",
      r"Vậy thuật toán gồm 3 bước; ví dụ $a = 5$, $b = 3$ thì $P = 16$."])]),
  ]),
 U(r"Bài 16. Các cấu trúc điều khiển", [
   r"<b>Cấu trúc tuần tự</b>: các bước thực hiện lần lượt từ trên xuống.",
   r"<b>Cấu trúc rẽ nhánh</b>: <i>Nếu</i> điều kiện đúng <i>thì</i> làm việc A, <i>nếu không thì</i> làm việc B.",
   r"<b>Cấu trúc lặp</b>: lặp lại một nhóm bước với số lần biết trước, hoặc lặp đến khi điều kiện được thoả mãn.",
  ], S(360, 130, P([(180, 10), (250, 40), (180, 70), (110, 40)], "s f2"), T(180, 45, "Điểm ≥ 5?", "t sm"), R(20, 86, 110, 26, "s", 6), T(75, 104, "In \"Đạt\"", "t sm"), R(230, 86, 110, 26, "s", 6), T(285, 104, "In \"Chưa đạt\"", "t sm"), Ar(110, 40, 75, 86), Ar(250, 40, 285, 86), T(80, 60, "Đúng", "t sm a"), T(282, 60, "Sai", "t sm a"), cap="Cấu trúc rẽ nhánh"),
  [(r"Nhận biết cấu trúc điều khiển", r"Có từ \"nếu… thì…\" ⇒ rẽ nhánh; có \"lặp lại\", \"cho đến khi\", \"mỗi\" ⇒ lặp; còn lại là tuần tự.",
    [(r"Các việc sau dùng cấu trúc nào: (1) Đánh răng: lấy bàn chải, bóp kem, chải, súc miệng; (2) Nếu trời mưa thì mang áo mưa; (3) Chạy 5 vòng sân.", [
      r"(1) Các bước làm lần lượt ⇒ tuần tự.",
      r"(2) Có điều kiện \"nếu trời mưa\" ⇒ rẽ nhánh.",
      r"(3) Lặp lại việc chạy 5 lần ⇒ lặp.",
      r"Vậy (1) tuần tự, (2) rẽ nhánh, (3) lặp."])]),
   (r"Thực hiện thuật toán có vòng lặp", r"Lập bảng theo dõi giá trị các biến sau mỗi lần lặp.",
    [(r"Thuật toán: S ← 0; lặp với i = 1, 2, 3, 4: S ← S + i; in S. Kết quả in ra là bao nhiêu?", [
      r"Sau i = 1: S = 1; i = 2: S = 3.",
      r"Sau i = 3: S = 6; i = 4: S = 10.",
      r"Vậy chương trình in ra $S = 10$."])]),
  ]),
 U(r"Bài 17. Chương trình máy tính", [
   r"<b>Chương trình máy tính</b> là dãy lệnh mà máy tính hiểu và thực hiện được; là bản mô tả thuật toán bằng ngôn ngữ lập trình.",
   r"<b>Ngôn ngữ lập trình</b>: Scratch (kéo thả khối lệnh), Python, C++…",
   r"Trong Scratch: khối <i>khi bấm vào lá cờ xanh</i> để bắt đầu; khối <i>nếu… thì… nếu không thì</i> (rẽ nhánh); khối <i>lặp lại … lần</i>, <i>liên tục</i> (lặp).",
   r"Máy tính thực hiện chương trình nhanh, chính xác, không mệt mỏi, nhưng chỉ làm đúng những gì được lập trình.",
  ], S(360, 120, R(80, 10, 200, 24, "s f1", 10), T(180, 27, "khi bấm vào lá cờ xanh", "t sm"), R(80, 38, 200, 24, "s f2", 4), T(180, 55, "lặp lại 4 lần", "t sm"), R(100, 64, 180, 22, "s", 4), T(190, 79, "đi 100 bước", "t sm"), R(100, 88, 180, 22, "s", 4), T(190, 103, "xoay phải 90 độ", "t sm"), cap="Chương trình Scratch vẽ hình vuông"),
  [(r"Đọc hiểu chương trình", r"Xác định khối bắt đầu, các khối lặp, rẽ nhánh rồi thực hiện từng lệnh theo thứ tự.",
    [(r"Chương trình trong hình làm nhân vật vẽ ra hình gì? Độ dài mỗi cạnh là bao nhiêu?", [
      r"Mỗi lần lặp: đi 100 bước rồi xoay phải $90^\circ$ ⇒ vẽ một cạnh và tạo góc vuông.",
      r"Lặp 4 lần ⇒ 4 cạnh bằng nhau, 4 góc vuông, nhân vật trở về chỗ cũ.",
      r"Vậy chương trình vẽ hình vuông cạnh 100 bước."])]),
  ]),
 ]),
]

G = {"6": G6}
