# Sổ tay Tin học 8 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Tin học"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def ad(s):
    """Địa chỉ ô có dấu $ (tuyệt đối/hỗn hợp) viết trong công thức TeX."""
    # số dấu $ phải chẵn: thêm \vphantom{\$} (vô hình) khi địa chỉ có lẻ dấu $
    return r"$\mathrm{" + s.replace("$", r"\$") + "}" + (r"\vphantom{\$}" if s.count("$") % 2 else "") + "$"

DL = ad("$")

def boxes(items, y=30, w=104, h=46, gap=16, W=360):
    """Hàng hộp nối bằng mũi tên: items là list (tiêu đề, dòng phụ)."""
    n = len(items); x = (W - (n * w + (n - 1) * gap)) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, ("s f1", "s f2")[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, W=400, w=90, y0=10):
    """Sơ đồ cây: một gốc, nhiều nhánh (mỗi nhánh: tiêu đề, dòng phụ 1, dòng phụ 2)."""
    n = len(kids); out = R(W / 2 - 75, y0, 150, 30, "s f1", 8) + T(W / 2, y0 + 20, root, "t b")
    step = W / n
    for i, kid in enumerate(kids):
        cx = step * i + step / 2
        out += L(W / 2, y0 + 30, cx, y0 + 60, "s") + R(cx - w / 2, y0 + 60, w, 62, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 80, kid[0], "t b")
        for j, sub in enumerate(kid[1:]): out += T(cx, y0 + 98 + 16 * j, sub, "t sm")
    return out

def flow(items, x=105, y0=6, w=150, h=24, gap=12):
    """Sơ đồ khối dọc: 'o' bắt đầu/kết thúc, 'r' xử lí, 'io' nhập/xuất."""
    out = ""; y = y0
    for i, (k, t) in enumerate(items):
        cx = x + w / 2
        if k == "o": out += E(cx, y + h / 2, w / 2, h / 2, "s f1")
        elif k == "io": out += P([(x + 10, y), (x + w + 10, y), (x + w - 10, y + h), (x - 10, y + h)], "s f2")
        else: out += R(x, y, w, h, "s", 4)
        out += T(cx, y + h * 0.68, t, "t sm")
        if i < len(items) - 1: out += Ar(cx, y + h, cx, y + h + gap)
        y += h + gap
    return out

def blk(x, y, w, t, c="s f2", h=22):
    """Một khối lệnh kiểu Scratch."""
    return R(x, y, w, h, c, 5) + T(x + 8, y + h * 0.7, t, "t sm", "start")

G8 = [
CH(r"Chủ đề 1. Máy tính và cộng đồng", [
  r"Lịch sử phát triển của công cụ tính toán: từ công cụ thô sơ, máy tính cơ học đến máy tính điện tử.",
  r"Các thế hệ máy tính điện tử gắn với linh kiện chính: đèn điện tử chân không → bóng bán dẫn → mạch tích hợp → mạch tích hợp cỡ rất lớn.",
  r"Ảnh hưởng của máy tính điện tử đối với xã hội.",
 ], [
 U(r"Bài 1. Lược sử công cụ tính toán", [
   r"<b>Công cụ thô sơ</b>: con người đếm bằng ngón tay, que tính, sỏi, thắt nút dây. <b>Bàn tính</b> (abacus) xuất hiện từ thời cổ đại ở Lưỡng Hà, Trung Quốc…, tính cộng, trừ nhanh nhờ di chuyển các hạt. <b>Thước lôgarit</b> (đầu thế kỉ XVII) giúp nhân, chia, khai căn gần đúng.",
   r"<b>Máy tính cơ học</b>: năm 1642, Blaise Pascal chế tạo máy <i>Pascaline</i> dùng bánh răng để cộng, trừ; G. W. Leibniz cải tiến để nhân, chia (1673). Thế kỉ XIX, Charles Babbage thiết kế <i>máy phân tích</i> (Analytical Engine) có bộ nhớ, bộ xử lí, đọc lệnh từ bìa đục lỗ – được xem là ý tưởng của máy tính hiện đại; Ada Lovelace viết những chương trình đầu tiên cho máy này.",
   r"<b>Máy tính điện tử</b>: ENIAC (hoàn thành năm 1945, Hoa Kì) là một trong những máy tính điện tử đầu tiên, nặng khoảng 27 tấn, dùng gần 18 000 đèn điện tử. Máy tính điện tử được chia thành các <b>thế hệ</b> theo linh kiện chính: (1) đèn điện tử chân không (1945–1955); (2) bóng bán dẫn – transistor (1955–1965); (3) mạch tích hợp – IC (1965–1974); (4) mạch tích hợp cỡ rất lớn – VLSI, bộ vi xử lí (1974 đến nay); thế hệ thứ năm đang phát triển theo hướng trí tuệ nhân tạo, xử lí song song.",
   r"Qua mỗi thế hệ, máy tính <b>nhỏ hơn, nhanh hơn, rẻ hơn, tiêu thụ ít điện hơn và dễ dùng hơn</b>. Máy tính điện tử làm thay đổi sâu sắc xã hội: tự động hoá sản xuất, học tập và làm việc từ xa, thương mại điện tử, y tế, giao thông thông minh…; đồng thời đặt ra thách thức về việc làm, an toàn thông tin, nghiện thiết bị số.",
  ], S(420, 236,
       Ar(16, 62, 410, 62, "s"),
       *[C(x, 62, 6, "s f1" if i < 2 else "s f2") + T(x, 38 if i % 2 == 0 else 22, n, "t sm b") + T(x, 84, yv, "t sm") for i, (x, n, yv) in enumerate([(45, "Bàn tính", "cổ đại"), (125, "Thước lôgarit", "~1620"), (210, "Pascaline", "1642"), (295, "Máy Babbage", "1834"), (375, "ENIAC", "1945")])],
       table(30, 104, [["Thế hệ", "Thời gian", "Linh kiện chính"], ["1", "1945 – 1955", "Đèn điện tử chân không"], ["2", "1955 – 1965", "Bóng bán dẫn (transistor)"], ["3", "1965 – 1974", "Mạch tích hợp (IC)"], ["4", "1974 – nay", "Mạch tích hợp cỡ rất lớn (VLSI)"]], [60, 100, 220], rh=24),
       cap="Các mốc của công cụ tính toán và các thế hệ máy tính điện tử"),
  [(r"Sắp xếp các mốc phát triển của công cụ tính toán", r"Chia thành ba giai đoạn: công cụ thô sơ (que tính, bàn tính, thước lôgarit) → máy tính cơ học (bánh răng: Pascaline, máy Leibniz, máy Babbage) → máy tính điện tử (ENIAC và các thế hệ sau).",
    [(r"Sắp xếp theo thứ tự thời gian: ENIAC, bàn tính, máy Pascaline, máy tính xách tay dùng bộ vi xử lí, thước lôgarit.", [
      r"Công cụ thô sơ có sớm nhất: bàn tính (cổ đại), rồi thước lôgarit (đầu thế kỉ XVII).",
      r"Máy tính cơ học: Pascaline (1642).",
      r"Máy tính điện tử: ENIAC (1945) thuộc thế hệ 1; máy tính xách tay dùng bộ vi xử lí thuộc thế hệ 4 (sau 1974).",
      r"Vậy thứ tự là: bàn tính → thước lôgarit → Pascaline → ENIAC → máy tính xách tay."])]),
   (r"Nhận biết thế hệ máy tính theo linh kiện", r"Ghi nhớ cặp \"linh kiện – thế hệ\": đèn điện tử (1), bóng bán dẫn (2), mạch tích hợp IC (3), VLSI/bộ vi xử lí (4).",
    [(r"Một máy tính dùng hàng nghìn bóng bán dẫn thay cho đèn điện tử, nhỏ hơn và ít toả nhiệt hơn ENIAC. Máy thuộc thế hệ nào? Nêu một cải tiến của thế hệ tiếp theo.", [
      r"Linh kiện chính là bóng bán dẫn ⇒ thế hệ thứ hai (khoảng 1955–1965).",
      r"Thế hệ thứ ba thay bằng mạch tích hợp: nhiều bóng bán dẫn được gắn trên một miếng bán dẫn nhỏ, nên máy nhỏ hơn, nhanh hơn, rẻ hơn.",
      r"Vậy máy thuộc thế hệ thứ hai; thế hệ thứ ba cải tiến bằng mạch tích hợp (IC)."])]),
  ]),
 ]),
CH(r"Chủ đề 2. Tổ chức lưu trữ, tìm kiếm và trao đổi thông tin", [
  r"Đặc điểm của thông tin trong môi trường số; độ tin cậy của thông tin.",
  r"Khai thác thông tin số: tìm kiếm có chọn lọc, đánh giá và sử dụng thông tin để giải quyết vấn đề.",
 ], [
 U(r"Bài 2. Thông tin trong môi trường số", [
   r"<b>Thông tin số</b> là thông tin được lưu trữ, xử lí và truyền đi bằng thiết bị số (máy tính, điện thoại, máy chủ trên Internet…). Ví dụ: trang web, bài đăng mạng xã hội, ảnh, video, tệp văn bản.",
   r"<b>Đặc điểm</b> của thông tin số: (1) <b>nhiều người truy cập</b> cùng lúc, từ nhiều nơi; (2) <b>dễ nhân bản</b>, sao chép mà không giảm chất lượng; (3) <b>lan truyền nhanh</b> và rộng; (4) <b>lưu trữ lâu dài</b>, khó xoá bỏ hoàn toàn khi đã lan truyền; (5) <b>có công cụ tìm kiếm, xử lí</b> hiệu quả; (6) <b>có thể được bảo vệ</b> bằng quyền truy cập, bản quyền.",
   r"<b>Độ tin cậy</b>: thông tin số rất phong phú nhưng có cả thông tin sai lệch, tin giả, quảng cáo trá hình. Thông tin đáng tin cậy thường có <b>nguồn rõ ràng</b> (cơ quan nhà nước, tổ chức giáo dục, báo chí chính thống như các trang có đuôi <i>.gov.vn</i>, <i>.edu.vn</i>), có <b>tác giả, thời gian đăng</b>, nội dung <b>khách quan</b>, có số liệu và dẫn chứng.",
   r"<b>Cách kiểm tra</b>: xem ai đăng và đăng khi nào; đối chiếu với ít nhất hai nguồn khác; cảnh giác với tiêu đề giật gân, lời kêu gọi chia sẻ gấp, đường dẫn lạ; phân biệt <i>sự kiện</i> (kiểm chứng được) với <i>ý kiến</i> (quan điểm riêng).",
  ], S(420, 150, tree("Thông tin số", [("Truy cập", "nhiều người,", "mọi nơi"), ("Nhân bản", "sao chép", "dễ dàng"), ("Lan truyền", "nhanh,", "rộng khắp"), ("Lưu trữ", "lâu dài,", "khó xoá bỏ")], W=420, w=92), cap="Một số đặc điểm của thông tin số"),
  [(r"Đánh giá độ tin cậy của một nguồn tin", r"Trả lời lần lượt: Ai đăng (nguồn có chính thống không)? Đăng khi nào (còn mới không)? Có dẫn chứng, số liệu không? Có trùng khớp với nguồn đáng tin khác không? Nội dung có giật gân, kêu gọi chia sẻ không?",
    [(r"Một bài đăng trên mạng xã hội từ tài khoản lạ: \"KHẨN CẤP! Ngày mai toàn thành phố nghỉ học, chia sẻ ngay!\", không ghi nguồn. Em có nên tin và chia sẻ không?", [
      r"Nguồn: tài khoản lạ, không phải Sở Giáo dục hay nhà trường ⇒ chưa đáng tin.",
      r"Hình thức: chữ in hoa, kêu gọi chia sẻ gấp, không có văn bản dẫn chứng ⇒ dấu hiệu tin giả.",
      r"Kiểm tra: xem trang chính thức của Sở Giáo dục, nhà trường hoặc hỏi giáo viên chủ nhiệm.",
      r"Vậy không nên tin và không chia sẻ cho đến khi được nguồn chính thống xác nhận."])]),
   (r"Nhận biết đặc điểm của thông tin số qua tình huống", r"Gắn tình huống với đặc điểm: nhiều người xem cùng lúc (truy cập), sao chép (nhân bản), lan nhanh (lan truyền), không xoá được (lưu trữ lâu dài).",
    [(r"Bạn A đăng ảnh chế giễu bạn B rồi xoá sau 10 phút, nhưng ảnh vẫn bị nhiều người lưu lại và gửi tiếp. Tình huống thể hiện những đặc điểm nào của thông tin số?", [
      r"Nhiều người lưu lại ảnh ⇒ thông tin số dễ nhân bản.",
      r"Ảnh được gửi tiếp cho nhiều người trong thời gian ngắn ⇒ lan truyền nhanh.",
      r"Xoá bài gốc nhưng ảnh vẫn tồn tại ⇒ khó xoá bỏ hoàn toàn.",
      r"Vậy cần suy nghĩ kĩ trước khi đăng, vì thông tin số đã lan truyền thì rất khó thu hồi."])]),
  ]),
 U(r"Bài 3. Thực hành: Khai thác thông tin số", [
   r"<b>Tìm kiếm có chọn lọc</b>: xác định rõ thông tin cần tìm, chọn <b>từ khoá</b> ngắn gọn, đúng trọng tâm. Có thể dùng các cú pháp hỗ trợ của máy tìm kiếm: đặt cụm từ trong ngoặc kép <i>\"…\"</i> để tìm đúng cụm; <i>site:</i> để giới hạn trong một website hoặc tên miền; <i>filetype:</i> để tìm theo loại tệp; dấu trừ <i>-</i> trước một từ để loại bỏ từ đó.",
   r"<b>Đánh giá và chọn lọc kết quả</b>: ưu tiên trang chính thống; đọc kĩ phần mô tả trước khi mở; so sánh thông tin giữa nhiều trang; ghi lại nguồn (tên trang, địa chỉ, ngày truy cập) khi sử dụng.",
   r"<b>Sử dụng thông tin số để giải quyết vấn đề</b>: ví dụ tra bản đồ số để tìm đường và ước lượng thời gian di chuyển, so sánh thông số kĩ thuật để chọn mua thiết bị, tra cứu từ điển trực tuyến, tìm tài liệu học tập. Các bước: xác định vấn đề → tìm thông tin → đánh giá, chọn lọc → tổng hợp, đưa ra quyết định.",
   r"<b>Lưu trữ</b> thông tin tìm được một cách khoa học: đánh dấu trang (bookmark), lưu tệp vào thư mục đặt tên rõ ràng theo chủ đề, sao lưu lên ổ đĩa trực tuyến.",
  ], S(380, 150, table(15, 10, [["Cú pháp", "Ý nghĩa", "Ví dụ"], ["\"…\"", "đúng cả cụm từ", "\"vịnh Hạ Long\""], ["site:", "chỉ trong một trang", "site:edu.vn"], ["filetype:", "theo loại tệp", "filetype:pdf"], ["-từ", "loại bỏ từ", "jaguar -xe"]], [80, 140, 130], rh=26), cap="Một số cú pháp tìm kiếm thường dùng"),
  [(r"Xây dựng câu truy vấn tìm kiếm hiệu quả", r"Xác định ý chính → chọn từ khoá → thêm ngoặc kép cho cụm cố định, site: cho nguồn mong muốn, filetype: cho loại tài liệu, dấu trừ để bỏ kết quả lạc đề.",
    [(r"Em cần tìm tài liệu ôn tập Tin học 8 dạng PDF, chỉ trên các trang giáo dục có tên miền .edu.vn. Viết câu truy vấn phù hợp.", [
      r"Cụm từ cố định: \"Tin học 8\" (đặt trong ngoặc kép).",
      r"Thêm từ khoá: ôn tập.",
      r"Giới hạn nguồn: site:edu.vn; giới hạn loại tệp: filetype:pdf.",
      r"Vậy câu truy vấn là: <i>\"Tin học 8\" ôn tập site:edu.vn filetype:pdf</i>."])]),
   (r"Dùng thông tin số để ra quyết định", r"Liệt kê tiêu chí, tìm thông tin cho từng phương án từ nguồn tin cậy, lập bảng so sánh rồi chọn phương án đáp ứng tốt nhất.",
    [(r"Từ nhà đến bảo tàng, bản đồ số cho hai tuyến: tuyến 1 dài 6 km, mất 18 phút; tuyến 2 dài 5 km nhưng đang tắc, mất 25 phút. Em chọn tuyến nào nếu cần đến sớm?", [
      r"Tiêu chí chính: thời gian di chuyển ngắn nhất.",
      r"So sánh: 18 phút $\lt$ 25 phút, dù tuyến 1 dài hơn 1 km.",
      r"Vậy nên chọn tuyến 1; thông tin giao thông trực tuyến giúp quyết định tốt hơn so với chỉ xét quãng đường."])]),
  ]),
 ]),
CH(r"Chủ đề 3. Đạo đức, pháp luật và văn hoá trong môi trường số", [
  r"Nhận biết hành vi vi phạm đạo đức, pháp luật khi sử dụng công nghệ số; tôn trọng bản quyền; ứng xử văn minh trên mạng.",
 ], [
 U(r"Bài 4. Đạo đức và văn hoá trong sử dụng công nghệ kĩ thuật số", [
   r"<b>Hành vi vi phạm đạo đức, pháp luật</b> thường gặp: tung tin giả, xúc phạm, bắt nạt người khác trên mạng; tự ý đăng ảnh, thông tin cá nhân của người khác; truy cập trái phép tài khoản, máy tính; phát tán phần mềm độc hại; sao chép, sử dụng sản phẩm số (phần mềm, nhạc, phim, bài viết, ảnh) khi chưa được phép.",
   r"<b>Bản quyền</b>: tác giả có quyền đối với sản phẩm do mình tạo ra (được Luật Sở hữu trí tuệ bảo vệ). <b>Đạo văn</b> là lấy nội dung, ý tưởng của người khác làm của mình mà không ghi nguồn. Khi sử dụng tư liệu cần xin phép (nếu yêu cầu), <b>ghi rõ nguồn và tác giả</b>; ưu tiên tư liệu có giấy phép sử dụng tự do (ví dụ Creative Commons).",
   r"<b>Pháp luật</b>: Việt Nam có các luật và quy định về công nghệ thông tin, an ninh mạng, sở hữu trí tuệ; người vi phạm (đăng tin sai sự thật, xâm phạm bí mật cá nhân, vi phạm bản quyền…) có thể bị xử phạt hành chính, bồi thường hoặc truy cứu trách nhiệm hình sự tuỳ mức độ.",
   r"<b>Văn hoá ứng xử</b>: dùng ngôn ngữ lịch sự; tôn trọng sự riêng tư; không chia sẻ thông tin chưa kiểm chứng; không \"ném đá\" tập thể; khi bị bắt nạt trên mạng thì không đáp trả, lưu bằng chứng và báo với người lớn tin cậy.",
  ], S(380, 150, R(15, 10, 170, 130, "s f2", 10), T(100, 32, "Nên", "t b"), *[T(100, 56 + 22 * i, s, "t sm") for i, s in enumerate(["ghi rõ nguồn khi trích dẫn", "kiểm chứng rồi mới chia sẻ", "dùng lời lẽ lịch sự", "tôn trọng sự riêng tư"])],
       R(195, 10, 170, 130, "s f1", 10), T(280, 32, "Không nên", "t b a"), *[T(280, 56 + 22 * i, s, "t sm") for i, s in enumerate(["sao chép không xin phép", "tung, chia sẻ tin giả", "xúc phạm, bắt nạt", "đăng ảnh người khác"])],
       cap="Ứng xử nên và không nên trong môi trường số"),
  [(r"Nhận diện hành vi vi phạm trong môi trường số", r"Với mỗi hành vi, xét: có xâm phạm quyền của người khác (bản quyền, danh dự, riêng tư) không? Có gây hại, lan truyền sai sự thật không? Nếu có ⇒ vi phạm đạo đức và có thể vi phạm pháp luật.",
    [(r"Hành vi nào vi phạm: (1) tải ảnh trên mạng về dùng làm bài trình chiếu, ghi rõ nguồn, ảnh cho phép dùng tự do; (2) chép nguyên bài văn trên mạng để nộp như bài của mình; (3) chụp màn hình tin nhắn riêng của bạn rồi đăng lên nhóm lớp để chế giễu.", [
      r"(1) Ảnh cho phép dùng tự do và có ghi nguồn ⇒ không vi phạm.",
      r"(2) Lấy bài của người khác làm của mình ⇒ đạo văn, vi phạm bản quyền và đạo đức học tập.",
      r"(3) Công khai tin nhắn riêng để chế giễu ⇒ xâm phạm riêng tư, là hành vi bắt nạt trên mạng.",
      r"Vậy hành vi (2) và (3) là vi phạm, hành vi (1) là đúng."])]),
   (r"Xử lí tình huống ứng xử trên mạng", r"Bình tĩnh, không đáp trả bằng lời lẽ xấu; lưu bằng chứng; chặn hoặc báo cáo tài khoản; báo cho cha mẹ, thầy cô; không lan truyền tiếp.",
    [(r"Em nhận được tin nhắn từ tài khoản lạ đe doạ sẽ đăng ảnh của em nếu em không gửi mật khẩu tài khoản. Em làm gì?", [
      r"Không gửi mật khẩu, không trả lời hay thoả hiệp.",
      r"Chụp màn hình lưu bằng chứng, chặn và báo cáo tài khoản đó.",
      r"Báo ngay cho cha mẹ, thầy cô; khi cần, báo cơ quan công an.",
      r"Vậy cần giữ bình tĩnh, bảo vệ tài khoản, lưu bằng chứng và nhờ người lớn giúp đỡ."])]),
  ]),
 ]),
CH(r"Chủ đề 4. Ứng dụng tin học (bảng tính; soạn thảo văn bản và trình chiếu)", [
  r"Bảng tính: địa chỉ tương đối, tuyệt đối, hỗn hợp và sao chép công thức; sắp xếp, lọc dữ liệu; trình bày dữ liệu bằng biểu đồ.",
  r"Soạn thảo (nhánh a): danh sách liệt kê, hình ảnh, hình đồ hoạ; đầu trang, chân trang, số trang.",
  r"Trình chiếu (nhánh a): định dạng nâng cao cho trang chiếu; sử dụng bản mẫu.",
  r"Nhánh b (lựa chọn): làm quen với phần mềm chỉnh sửa ảnh.",
 ], [
 U(r"Bài 5. Sử dụng bảng tính giải quyết bài toán thực tế", [
   r"<b>Nhắc lại</b>: công thức bắt đầu bằng dấu <b>=</b>, có thể dùng số, địa chỉ ô, phép toán $+,\ -,\ *,\ /$ và hàm: SUM (tổng), AVERAGE (trung bình), MAX, MIN, COUNT (đếm ô chứa số). Ví dụ <i>=AVERAGE(C2:E2)</i>.",
   r"<b>Địa chỉ tương đối</b> (ví dụ A1): khi sao chép công thức, địa chỉ thay đổi theo vị trí ô mới – dời bao nhiêu hàng/cột thì địa chỉ dời bấy nhiêu. <b>Địa chỉ tuyệt đối</b> (ví dụ " + ad("$A$1") + r"): giữ nguyên khi sao chép. <b>Địa chỉ hỗn hợp</b> (" + ad("$A1") + r" hoặc " + ad("A$1") + r"): phần có dấu " + DL + r" đứng trước được giữ nguyên, phần còn lại thay đổi.",
   r"Trong ô đang sửa công thức, nhấn phím <b>F4</b> để chuyển nhanh giữa các dạng: A1 → " + ad("$A$1") + r" → " + ad("A$1") + r" → " + ad("$A1") + r" → A1.",
   r"<b>Khi nào dùng địa chỉ tuyệt đối?</b> Khi mọi công thức cùng tham chiếu đến <b>một ô cố định</b> (đơn giá, tỉ lệ thuế, tổng chung…). Lỗi hay gặp: quên dấu " + DL + r" nên khi sao chép xuống, địa chỉ ô cố định bị dời sang ô trống, kết quả bằng 0 hoặc sai.",
  ], S(400, 168, table(20, 10, [["", "A", "B", "C"], ["1", "Đơn giá", "5000", ""], ["2", "Mặt hàng", "Số lượng", "Thành tiền"], ["3", "Bút", "4", "=B3*&#36;B&#36;1"], ["4", "Vở", "10", "=B4*&#36;B&#36;1"], ["5", "Thước", "2", "=B5*&#36;B&#36;1"]], [30, 80, 80, 120], rh=24),
       Ar(345, 96, 345, 150), T(352, 112, "sao", "t sm a", "start"), T(352, 128, "chép", "t sm a", "start"), T(352, 144, "xuống", "t sm a", "start"),
       cap="B3 thay đổi theo hàng, ô đơn giá B1 (địa chỉ tuyệt đối) giữ nguyên"),
  [(r"Xác định công thức sau khi sao chép", r"Tính độ dời: số hàng và số cột từ ô gốc đến ô đích. Phần địa chỉ không có " + DL + r" đứng trước thì cộng thêm độ dời tương ứng; phần có " + DL + r" đứng trước giữ nguyên.",
    [(r"Ô C3 chứa công thức <i>=B3*</i>" + ad("$B$1") + r". Sao chép sang ô C5 thì được công thức gì? Nếu B1 = 5000, B5 = 2 thì C5 bằng bao nhiêu?", [
      r"Từ C3 đến C5: dời xuống 2 hàng, không đổi cột.",
      r"B3 là địa chỉ tương đối ⇒ thành B5; " + ad("$B$1") + r" tuyệt đối ⇒ giữ nguyên.",
      r"Công thức ở C5: <i>=B5*</i>" + ad("$B$1") + r", giá trị $2 \times 5000 = 10000$.",
      r"Vậy C5 chứa <i>=B5*</i>" + ad("$B$1") + r" và có giá trị 10 000."]),
     (r"Ô C2 chứa <i>=A2*</i>" + ad("B$1") + r". Sao chép sang ô D3 thì được công thức gì?", [
      r"Từ C2 đến D3: dời sang phải 1 cột và xuống 1 hàng.",
      r"A2 tương đối cả cột và hàng ⇒ B3.",
      ad("B$1") + r": cột B tương đối ⇒ C; hàng 1 có " + DL + r" ⇒ giữ nguyên ⇒ " + ad("C$1") + r".",
      r"Vậy ô D3 chứa <i>=B3*</i>" + ad("C$1") + r"."])]),
   (r"Lập công thức với ô cố định", r"Xác định ô chứa giá trị dùng chung → viết công thức cho ô đầu tiên, dùng địa chỉ tuyệt đối cho ô dùng chung → sao chép cho các ô còn lại.",
    [(r"Cột B (từ B3 đến B30) ghi số điện tiêu thụ (kWh) của các hộ, ô E1 ghi giá điện mỗi kWh. Viết công thức tính tiền điện ở C3 để sao chép xuống tới C30.", [
      r"Tiền điện = số kWh × giá điện; giá điện ở E1 dùng chung cho mọi hộ ⇒ cần địa chỉ tuyệt đối " + ad("$E$1") + r".",
      r"Tại C3 gõ <i>=B3*</i>" + ad("$E$1") + r" rồi kéo nút điền xuống C30.",
      r"Kiểm tra C30: công thức thành <i>=B30*</i>" + ad("$E$1") + r" – đúng.",
      r"Vậy công thức ở C3 là <i>=B3*</i>" + ad("$E$1") + r"."])]),
  ]),
 U(r"Bài 6. Sắp xếp và lọc dữ liệu", [
   r"<b>Sắp xếp</b> là thay đổi thứ tự các hàng theo giá trị của một (hoặc nhiều) cột: <b>tăng dần</b> (A → Z, nhỏ → lớn) hoặc <b>giảm dần</b> (Z → A, lớn → nhỏ). Cách làm: chọn một ô trong cột cần sắp xếp → <i>Data</i> → <i>Sort A to Z</i> (tăng) hoặc <i>Sort Z to A</i> (giảm). Cả hàng dữ liệu được di chuyển cùng nhau, không làm lệch thông tin.",
   r"<b>Sắp xếp theo nhiều cột</b>: <i>Data → Sort</i>, chọn cột thứ nhất ở <i>Sort by</i>, nhấn <i>Add Level</i> để thêm cột thứ hai ở <i>Then by</i>. Khi giá trị ở cột thứ nhất bằng nhau thì máy mới xét cột thứ hai.",
   r"<b>Lọc dữ liệu</b> là chỉ hiển thị các hàng thoả mãn điều kiện, các hàng khác bị <b>ẩn</b> (không bị xoá). Cách làm: chọn vùng dữ liệu → <i>Data → Filter</i>, xuất hiện nút mũi tên ở hàng tiêu đề; nhấn nút đó để chọn giá trị cần hiện, hoặc dùng <i>Number Filters</i> (lớn hơn, nhỏ hơn, nằm giữa, <i>Top 10</i>…) và <i>Text Filters</i>.",
   r"Bỏ lọc: chọn <i>Clear Filter</i> hoặc nhấn lại <i>Filter</i>. Lưu ý: vùng dữ liệu nên có một hàng tiêu đề, không có hàng/cột trống ở giữa.",
  ], S(400, 150, table(20, 14, [["Tên", "Điểm"], ["An", "7"], ["Bình", "9"], ["Chi", "6"], ["Dũng", "9"]], [60, 50], rh=24),
       Ar(150, 74, 250, 74), T(200, 64, "Điểm: giảm dần", "t sm a"), T(200, 92, "Tên: tăng dần", "t sm"),
       table(270, 14, [["Tên", "Điểm"], ["Bình", "9"], ["Dũng", "9"], ["An", "7"], ["Chi", "6"]], [60, 50], rh=24),
       cap="Sắp xếp theo Điểm giảm dần, nếu bằng điểm thì theo Tên tăng dần"),
  [(r"Chọn thao tác sắp xếp hay lọc", r"Yêu cầu \"xếp thứ tự, xếp hạng\" ⇒ sắp xếp; yêu cầu \"chỉ xem, chỉ hiện những hàng thoả mãn\" ⇒ lọc. Xác định cột và điều kiện tương ứng.",
    [(r"Bảng điểm lớp 8A có các cột Họ tên, Toán, Tin. (a) Muốn chỉ xem các bạn có điểm Tin từ 8 trở lên; (b) muốn xếp danh sách theo điểm Toán từ cao xuống thấp. Nêu cách làm.", [
      r"(a) Là lọc: <i>Data → Filter</i> → nhấn mũi tên ở cột Tin → <i>Number Filters → Greater Than Or Equal To</i> → nhập 8 → OK.",
      r"(b) Là sắp xếp: chọn một ô ở cột Toán → <i>Data → Sort Z to A</i> (giảm dần).",
      r"Vậy (a) dùng lọc với điều kiện Tin $\ge 8$, (b) dùng sắp xếp giảm dần theo cột Toán."])]),
   (r"Xác định kết quả sắp xếp nhiều cột", r"Sắp theo cột thứ nhất trước; chỉ những hàng trùng giá trị ở cột thứ nhất mới được sắp theo cột thứ hai.",
    [(r"Dữ liệu (Tên – Điểm): An 7; Bình 9; Chi 6; Dũng 9. Sắp xếp theo Điểm giảm dần, sau đó theo Tên tăng dần. Thứ tự kết quả?", [
      r"Điểm giảm dần: 9, 9, 7, 6.",
      r"Hai bạn cùng 9 điểm là Bình và Dũng, xếp theo tên tăng dần: Bình trước Dũng.",
      r"Vậy thứ tự là: Bình (9), Dũng (9), An (7), Chi (6)."])]),
  ]),
 U(r"Bài 7. Trình bày dữ liệu bằng biểu đồ", [
   r"<b>Biểu đồ</b> trình bày dữ liệu trực quan, dễ so sánh và nhận ra xu hướng. Các dạng thường dùng: <b>biểu đồ cột</b> (so sánh giá trị giữa các đối tượng), <b>biểu đồ đường</b> (sự thay đổi theo thời gian, xu hướng tăng giảm), <b>biểu đồ hình tròn</b> (tỉ lệ các phần trong một tổng thể, tổng 100%), <b>biểu đồ thanh ngang</b> (giống cột, hợp khi tên đối tượng dài).",
   r"<b>Thành phần</b> của biểu đồ: tiêu đề biểu đồ, trục ngang và trục đứng (với tên trục), các cột/đường/phần hình tròn biểu diễn dữ liệu, chú giải (cho biết màu nào ứng với dãy dữ liệu nào), nhãn dữ liệu (số ghi trên cột).",
   r"<b>Tạo biểu đồ</b>: chọn vùng dữ liệu (gồm cả hàng/cột tiêu đề) → <i>Insert</i> → chọn dạng biểu đồ trong nhóm <i>Charts</i>. Biểu đồ tự cập nhật khi dữ liệu thay đổi.",
   r"<b>Chỉnh sửa</b>: chọn biểu đồ, dùng nút <i>Chart Elements</i> (dấu +) để thêm/bớt tiêu đề, nhãn, chú giải; thẻ <i>Chart Design</i> để đổi kiểu (<i>Change Chart Type</i>), đổi hàng – cột (<i>Switch Row/Column</i>), đổi màu sắc.",
  ], S(400, 180, T(200, 18, "Số sách đọc trong tháng", "t b"), bars(50, 150, 300, 110, [12, 18, 9, 15], ["Tổ 1", "Tổ 2", "Tổ 3", "Tổ 4"], vmax=20), T(12, 90, "quyển", "t sm", "start"), cap="Biểu đồ cột so sánh số sách của các tổ"),
  [(r"Chọn dạng biểu đồ phù hợp", r"So sánh các đối tượng ⇒ cột (hoặc thanh ngang); thay đổi theo thời gian ⇒ đường; tỉ lệ các phần trong tổng thể ⇒ hình tròn.",
    [(r"Chọn biểu đồ cho: (1) nhiệt độ trung bình 12 tháng của Hà Nội; (2) tỉ lệ phần trăm học sinh tham gia các câu lạc bộ trong trường; (3) số học sinh giỏi của các lớp khối 8.", [
      r"(1) Dữ liệu thay đổi theo thời gian (tháng) ⇒ biểu đồ đường.",
      r"(2) Các phần của một tổng thể 100% ⇒ biểu đồ hình tròn.",
      r"(3) So sánh giữa các lớp ⇒ biểu đồ cột.",
      r"Vậy (1) đường, (2) hình tròn, (3) cột."])]),
   (r"Đọc và nhận xét biểu đồ", r"Đọc tiêu đề, tên trục, chú giải; tìm giá trị lớn nhất, nhỏ nhất; so sánh, tính chênh lệch hoặc tổng nếu cần.",
    [(r"Dựa vào biểu đồ trong hình: tổ nào đọc nhiều sách nhất, ít nhất? Cả lớp đọc bao nhiêu quyển?", [
      r"Cột cao nhất là Tổ 2 (18 quyển); thấp nhất là Tổ 3 (9 quyển).",
      r"Tổng: $12 + 18 + 9 + 15 = 54$ quyển.",
      r"Vậy Tổ 2 đọc nhiều nhất, Tổ 3 ít nhất, cả lớp đọc 54 quyển."])]),
  ]),
 U(r"Bài 8a. Làm việc với danh sách dạng liệt kê và hình ảnh trong văn bản", [
   r"<b>Danh sách liệt kê</b> giúp trình bày các ý rõ ràng: <b>danh sách kí hiệu</b> (<i>Bullets</i>, các ý ngang hàng, không cần thứ tự) và <b>danh sách số thứ tự</b> (<i>Numbering</i>, các bước cần làm theo thứ tự). Cách làm: chọn các đoạn → <i>Home</i> → nhóm <i>Paragraph</i> → <i>Bullets</i> hoặc <i>Numbering</i>; có thể chọn kiểu kí hiệu, kiểu số (1, 2, 3; a, b, c; I, II…). Nhấn <i>Tab</i> để tạo cấp con.",
   r"<b>Chèn hình ảnh</b>: <i>Insert → Pictures</i>, chọn ảnh từ máy tính. Thay đổi kích thước bằng các nút tròn ở góc (kéo góc để giữ tỉ lệ), xoay, cắt (<i>Crop</i>).",
   r"<b>Bố trí ảnh với văn bản</b> (<i>Wrap Text</i>): <i>In Line with Text</i> (ảnh như một kí tự trên dòng), <i>Square</i> (chữ bao quanh theo khung chữ nhật), <i>Tight</i> (chữ bao sát hình), <i>Behind Text</i> (ảnh nằm dưới chữ), <i>In Front of Text</i> (ảnh đè lên chữ).",
   r"<b>Hình đồ hoạ</b>: <i>Insert → Shapes</i> để vẽ hình chữ nhật, mũi tên, ngôi sao…; có thể gõ chữ vào hình, tô màu, viền; chọn nhiều hình rồi <i>Group</i> để nhóm thành một đối tượng, dễ di chuyển.",
  ], S(420, 140,
       R(10, 10, 125, 120, "s", 6), T(72, 30, "Bullets", "t b"), *[C(26, 50 + 21 * i, 3, "dot") + T(36, 54 + 21 * i, s, "t sm", "start") for i, s in enumerate(["Táo", "Cam", "Xoài", "Bưởi"])],
       R(147, 10, 125, 120, "s", 6), T(210, 30, "Numbering", "t b"), *[T(160, 54 + 21 * i, s, "t sm", "start") for i, s in enumerate(["1. Mở tệp", "2. Chọn ảnh", "3. Chỉnh cỡ", "4. Lưu tệp"])],
       R(284, 10, 126, 120, "s", 6), T(347, 30, "Square", "t b"), R(296, 46, 50, 44, "s f1", 3), T(321, 73, "ảnh", "t sm"),
       *[L(352, 50 + 10 * i, 400, 50 + 10 * i, "s g") for i in range(5)], *[L(296, 100 + 10 * i, 400, 100 + 10 * i, "s g") for i in range(3)],
       cap="Danh sách kí hiệu, danh sách số thứ tự và ảnh kiểu Square"),
  [(r"Chọn kiểu danh sách phù hợp", r"Các ý có thứ tự trước sau (các bước, xếp hạng) ⇒ Numbering; các ý ngang hàng ⇒ Bullets.",
    [(r"Trình bày: (1) các bước nấu cơm; (2) các loại quả có nhiều vitamin C. Mỗi nội dung nên dùng loại danh sách nào?", [
      r"(1) Các bước phải làm theo đúng thứ tự (vo gạo → đong nước → bật nồi) ⇒ danh sách số thứ tự.",
      r"(2) Các loại quả ngang hàng, đổi thứ tự không ảnh hưởng ⇒ danh sách kí hiệu.",
      r"Vậy (1) dùng Numbering, (2) dùng Bullets."])]),
   (r"Chọn cách bố trí ảnh", r"Ảnh nằm riêng trên dòng ⇒ In Line with Text; chữ bao quanh ảnh ⇒ Square/Tight; ảnh làm nền ⇒ Behind Text; ảnh đè lên chữ ⇒ In Front of Text.",
    [(r"Em muốn đặt ảnh một bông hoa làm hình nền mờ phía sau đoạn thơ. Chọn kiểu Wrap Text nào?", [
      r"Ảnh cần nằm dưới chữ, chữ vẫn hiện rõ phía trên.",
      r"Chọn ảnh → <i>Picture Format → Wrap Text → Behind Text</i>; có thể làm mờ ảnh (<i>Transparency</i>) để chữ dễ đọc.",
      r"Vậy chọn kiểu Behind Text."])]),
  ]),
 U(r"Bài 9a. Tạo đầu trang, chân trang cho văn bản", [
   r"<b>Đầu trang</b> (<i>Header</i>) và <b>chân trang</b> (<i>Footer</i>) là phần nằm ở lề trên và lề dưới của trang, thường chứa tên tài liệu, tên trường, tên tác giả, ngày tháng, <b>số trang</b>. Nội dung này được lặp lại tự động trên các trang.",
   r"<b>Cách tạo</b>: <i>Insert → Header</i> (hoặc <i>Footer</i>) → chọn mẫu → gõ nội dung; nháy đúp chuột vào vùng đầu/chân trang để sửa; nhấn <i>Close Header and Footer</i> (hoặc nháy đúp vào phần thân) để quay lại soạn thảo.",
   r"<b>Đánh số trang</b>: <i>Insert → Page Number</i> → chọn vị trí (đầu trang, cuối trang, lề) và kiểu số; <i>Format Page Numbers</i> để chọn kiểu số và số bắt đầu. Số trang tự động cập nhật khi thêm, bớt trang.",
   r"<b>Tuỳ chọn</b>: <i>Different First Page</i> – trang đầu (trang bìa) có đầu/chân trang khác hoặc để trống; <i>Different Odd &amp; Even Pages</i> – trang chẵn, trang lẻ khác nhau (khi in hai mặt).",
  ], S(380, 200, R(100, 8, 180, 186, "s", 4), R(108, 14, 164, 26, "s f1 d", 3), T(190, 31, "Đầu trang: Trường THCS…", "t sm"),
       *[L(116, 56 + 12 * i, 264, 56 + 12 * i, "s g") for i in range(9)], R(108, 160, 164, 26, "s f2 d", 3), T(190, 177, "Chân trang: Trang 2", "t sm"),
       T(92, 31, "Header", "t sm a", "end"), T(92, 177, "Footer", "t sm a", "end"), T(288, 125, "phần", "t sm", "start"), T(288, 141, "thân", "t sm", "start"),
       cap="Vị trí đầu trang, chân trang và phần thân văn bản"),
  [(r"Thiết lập đầu trang, chân trang theo yêu cầu", r"Xác định nội dung đặt ở đầu trang, chân trang; dùng Insert → Header/Footer/Page Number; dùng tuỳ chọn Different First Page nếu trang bìa không đánh số.",
    [(r"Báo cáo 10 trang: trang bìa không có đầu/chân trang; các trang khác có tên dự án ở đầu trang và số trang ở giữa chân trang. Nêu cách làm.", [
      r"<i>Insert → Header</i>, gõ tên dự án.",
      r"<i>Insert → Page Number → Bottom of Page</i>, chọn mẫu số ở giữa.",
      r"Trong thẻ <i>Header &amp; Footer</i>, đánh dấu <i>Different First Page</i> và để trống đầu/chân trang của trang bìa.",
      r"Vậy dùng Header, Page Number và tuỳ chọn Different First Page."])]),
  ]),
 U(r"Bài 10a. Định dạng nâng cao cho trang chiếu", [
   r"<b>Nguyên tắc trình bày</b>: mỗi trang chiếu tập trung một ý; chữ ngắn gọn (dạng ý chính, tránh câu dài); cỡ chữ đủ lớn (nội dung khoảng 24 pt trở lên, tiêu đề lớn hơn); phông chữ dễ đọc, không dùng quá 2–3 phông; <b>màu chữ tương phản với màu nền</b> (chữ tối trên nền sáng hoặc ngược lại).",
   r"<b>Màu nền và định dạng</b>: <i>Design → Format Background</i> để đặt màu nền, nền chuyển màu hoặc ảnh nền; áp dụng cho một trang hoặc mọi trang (<i>Apply to All</i>).",
   r"<b>Hình đồ hoạ, ảnh và thứ tự lớp</b>: chèn <i>Shapes</i>, ảnh; khi các đối tượng chồng lên nhau dùng <i>Bring Forward / Bring to Front</i> (đưa lên trên) hoặc <i>Send Backward / Send to Back</i> (đưa xuống dưới).",
   r"<b>Hiệu ứng</b>: <b>hiệu ứng chuyển trang</b> (thẻ <i>Transitions</i>) áp dụng cho cả trang khi chuyển sang trang đó; <b>hiệu ứng động</b> (thẻ <i>Animations</i>) áp dụng cho từng đối tượng (xuất hiện, nhấn mạnh, biến mất, di chuyển theo đường). Dùng hiệu ứng vừa phải, thống nhất, phục vụ nội dung, tránh rối mắt.",
  ], S(400, 130, table(10, 10, [["", "Chuyển trang", "Hiệu ứng động"], ["Áp dụng cho", "cả trang chiếu", "từng đối tượng"], ["Thẻ lệnh", "Transitions", "Animations"], ["Ví dụ", "Fade, Push", "Fly In, Zoom"]], [110, 135, 135], rh=27), cap="So sánh hiệu ứng chuyển trang và hiệu ứng động"),
  [(r"Nhận xét và sửa một trang chiếu chưa hợp lí", r"Kiểm tra lần lượt: lượng chữ, cỡ chữ, số phông, độ tương phản màu, số lượng hiệu ứng; sửa theo nguyên tắc trình bày.",
    [(r"Trang chiếu có nền xanh đậm, chữ đen cỡ 14 pt, 12 dòng văn bản dài, mỗi dòng một hiệu ứng khác nhau. Hãy nêu cách sửa.", [
      r"Chữ đen trên nền xanh đậm ⇒ kém tương phản: đổi chữ trắng hoặc đổi nền sáng.",
      r"Cỡ 14 pt quá nhỏ, 12 dòng quá nhiều ⇒ rút gọn thành 4–6 ý chính, cỡ chữ khoảng 24–28 pt, có thể tách thành hai trang.",
      r"Nhiều hiệu ứng khác nhau gây rối ⇒ dùng một kiểu hiệu ứng thống nhất.",
      r"Vậy cần tăng tương phản, rút gọn và phóng to chữ, giảm và thống nhất hiệu ứng."])]),
   (r"Phân biệt hiệu ứng chuyển trang và hiệu ứng động", r"Tác động lên cả trang khi chuyển trang ⇒ Transitions; tác động lên một đối tượng trong trang ⇒ Animations.",
    [(r"(1) Ảnh con chim bay từ trái sang phải trên trang; (2) cả trang mới hiện dần ra khi chuyển từ trang trước. Mỗi việc dùng thẻ nào?", [
      r"(1) Tác động lên một đối tượng (ảnh) ⇒ hiệu ứng động, thẻ Animations (ví dụ <i>Fly In</i> hoặc đường chuyển động).",
      r"(2) Tác động lên cả trang khi chuyển ⇒ hiệu ứng chuyển trang, thẻ Transitions (ví dụ <i>Fade</i>).",
      r"Vậy (1) dùng Animations, (2) dùng Transitions."])]),
  ]),
 U(r"Bài 11a. Sử dụng bản mẫu tạo bài trình chiếu", [
   r"<b>Bản mẫu</b> (<i>template</i>) là bài trình chiếu đã được thiết kế sẵn: màu nền, phông chữ, bố cục các trang, có thể có nội dung gợi ý. Dùng bản mẫu giúp tiết kiệm thời gian, các trang có <b>thiết kế thống nhất</b>, chuyên nghiệp.",
   r"<b>Tạo bài từ bản mẫu</b>: <i>File → New</i> → chọn một bản mẫu (hoặc tìm theo từ khoá như \"education\") → <i>Create</i>; sau đó thay nội dung gợi ý bằng nội dung của mình, xoá các trang thừa. Có thể áp dụng <b>chủ đề</b> (<i>Design → Themes</i>) và đổi biến thể màu (<i>Variants</i>) cho bài đang làm.",
   r"<b>Bố cục trang</b> (<i>Layout</i>): <i>Title Slide</i> (trang tiêu đề), <i>Title and Content</i> (tiêu đề và nội dung), <i>Two Content</i> (hai cột), <i>Section Header</i> (đầu mục)… Chọn <i>Home → New Slide</i> hoặc <i>Layout</i> để thêm/đổi bố cục phù hợp nội dung.",
   r"<b>Cấu trúc một bài trình chiếu</b>: trang tiêu đề → trang giới thiệu/mục lục → các trang nội dung → trang kết luận, cảm ơn. Nên lưu thêm bản dạng PDF khi chia sẻ.",
  ], S(400, 140, *[R(14 + 76 * i, 30, 64, 46, c, 4) + R(20 + 76 * i, 36, 52, 8, "s thin", 2) + L(22 + 76 * i, 56, 70 + 76 * i, 56, "s g") + L(22 + 76 * i, 64, 62 + 76 * i, 64, "s g") for i, c in enumerate(["s f1", "s f2", "s f1"])],
       T(122, 18, "Bản mẫu (File → New)", "t sm b"), Ar(240, 53, 280, 53), R(290, 20, 100, 66, "s f2", 4), R(298, 28, 84, 12, "s thin", 2), T(340, 62, "Bài của em", "t sm"),
       *[T(46 + 76 * i, 96, s, "t sm") for i, s in enumerate(["Tiêu đề", "Nội dung", "Kết luận"])], T(340, 106, "thiết kế", "t sm a"), T(340, 122, "thống nhất", "t sm a"),
       cap="Chọn bản mẫu, thay nội dung để có bài trình chiếu thống nhất"),
  [(r"Lập kế hoạch bài trình chiếu từ bản mẫu", r"Chọn bản mẫu hợp chủ đề → xác định số trang và bố cục từng trang → thay nội dung → kiểm tra, trình chiếu thử.",
    [(r"Em cần làm bài trình chiếu khoảng 6 trang giới thiệu về \"Vịnh Hạ Long\". Hãy lập dàn ý trang và nêu bố cục phù hợp.", [
      r"Trang 1: tiêu đề và tên nhóm – bố cục Title Slide.",
      r"Trang 2: vị trí, giới thiệu chung – Title and Content.",
      r"Trang 3–4: cảnh quan, hang động (ảnh và chú thích) – Two Content.",
      r"Trang 5: giá trị di sản và bảo vệ môi trường – Title and Content; Trang 6: kết luận, cảm ơn – Section Header.",
      r"Vậy bài gồm 6 trang dùng chung một bản mẫu, mỗi trang chọn bố cục phù hợp nội dung."])]),
  ]),
 U(r"Nhánh b (lựa chọn). Làm quen với phần mềm chỉnh sửa ảnh", [
   r"Ở nhánh b, học sinh học <b>phần mềm chỉnh sửa ảnh</b> (ví dụ GIMP – phần mềm miễn phí) thay cho phần soạn thảo, trình chiếu nâng cao. Các thao tác cơ bản: mở ảnh, cắt ảnh (<i>Crop</i>), thay đổi kích thước (<i>Scale Image</i>), xoay, lật ảnh; điều chỉnh độ sáng, độ tương phản, màu sắc; xuất ảnh (<i>Export As</i>) sang định dạng JPG, PNG.",
   r"<b>Vùng chọn</b>: chỉ phần ảnh được chọn mới bị tác động khi chỉnh sửa. Công cụ chọn: chữ nhật, elip, chọn tự do (lasso), chọn theo màu, chọn vùng tương đồng (đũa thần).",
   r"<b>Lớp ảnh</b> (<i>layer</i>): ảnh gồm nhiều lớp xếp chồng như các tấm kính trong suốt; lớp trên che lớp dưới ở những chỗ không trong suốt. Làm việc với lớp giúp ghép ảnh, thêm chữ mà không làm hỏng ảnh gốc; có thể ẩn/hiện, đổi thứ tự, chỉnh độ trong suốt của từng lớp.",
   r"Tệp dạng <b>XCF</b> của GIMP giữ nguyên các lớp để sửa tiếp; khi xuất ra JPG hoặc PNG các lớp được gộp lại thành một ảnh. Khi dùng ảnh của người khác để ghép phải tôn trọng bản quyền.",
  ], S(380, 160, *[P([(90 + 18 * i, 30 + 34 * i), (230 + 18 * i, 30 + 34 * i), (200 + 18 * i, 62 + 34 * i), (60 + 18 * i, 62 + 34 * i)], c) + T(145 + 18 * i, 51 + 34 * i, n, "t sm") for i, (c, n) in enumerate([("s", "Lớp chữ"), ("s f2", "Lớp ảnh ghép"), ("s f1", "Lớp nền")])],
       T(300, 70, "trên", "t sm a", "start"), Ar(290, 110, 290, 62), T(300, 120, "dưới", "t sm a", "start"), T(190, 18, "Ảnh nhiều lớp", "t b"),
       cap="Ảnh gồm các lớp xếp chồng lên nhau"),
  [(r"Chọn công cụ, thao tác chỉnh sửa ảnh", r"Xác định phần ảnh cần sửa (cả ảnh hay một vùng) → chọn vùng bằng công cụ phù hợp → thực hiện thao tác → xuất ảnh.",
    [(r"Em muốn ghép ảnh chân dung của mình vào ảnh phong cảnh rồi thêm dòng chữ \"Kỉ niệm lớp 8\", sau này còn sửa được chữ. Nêu cách làm.", [
      r"Mở ảnh phong cảnh làm lớp nền; mở ảnh chân dung dưới dạng lớp mới (<i>Open as Layers</i>).",
      r"Dùng công cụ chọn tự do để chọn người, xoá phần nền thừa, thay đổi kích thước và di chuyển cho hợp.",
      r"Dùng công cụ chữ tạo lớp chữ \"Kỉ niệm lớp 8\" ở trên cùng.",
      r"Lưu tệp XCF để giữ các lớp, xuất thêm bản PNG/JPG để chia sẻ.",
      r"Vậy làm việc với ba lớp (nền, người, chữ) và lưu dạng XCF để còn sửa được."])]),
  ]),
 ]),
CH(r"Chủ đề 5. Giải quyết vấn đề với sự trợ giúp của máy tính", [
  r"Thuật toán và chương trình; mô tả thuật toán bằng ngôn ngữ tự nhiên, sơ đồ khối và bằng Scratch.",
  r"Biểu diễn dữ liệu: hằng, biến, kiểu dữ liệu, biểu thức.",
  r"Ba cấu trúc điều khiển: tuần tự, rẽ nhánh, lặp. Kiểm thử và gỡ lỗi chương trình.",
 ], [
 U(r"Bài 12. Thuật toán, chương trình máy tính", [
   r"<b>Thuật toán</b> là dãy hữu hạn các chỉ dẫn rõ ràng, thực hiện theo trình tự xác định để giải quyết một bài toán; mỗi thuật toán có <b>đầu vào</b> (dữ liệu cho trước) và <b>đầu ra</b> (kết quả cần tìm).",
   r"Mô tả thuật toán bằng <b>ngôn ngữ tự nhiên</b> (liệt kê các bước) hoặc <b>sơ đồ khối</b>: hình elip – bắt đầu/kết thúc; hình bình hành – nhập/xuất dữ liệu; hình chữ nhật – xử lí; hình thoi – kiểm tra điều kiện; mũi tên – trình tự thực hiện.",
   r"<b>Chương trình máy tính</b> là thuật toán được viết bằng <b>ngôn ngữ lập trình</b> để máy tính hiểu và thực hiện. <b>Scratch</b> là ngôn ngữ lập trình trực quan: chương trình được ghép từ các khối lệnh kéo – thả, không phải gõ lệnh nên không mắc lỗi chính tả.",
   r"Trong Scratch, chương trình gắn với <b>nhân vật</b> hoặc <b>sân khấu</b>, thường bắt đầu bằng khối sự kiện <i>khi bấm vào lá cờ xanh</i>; khối <i>hỏi … và đợi</i> để nhập dữ liệu (kết quả lưu ở <i>trả lời</i>); khối <i>nói …</i> để đưa kết quả ra.",
  ], S(400, 206, flow([("o", "Bắt đầu"), ("io", "Nhập cạnh a"), ("r", "S ← a × a"), ("io", "Xuất S"), ("o", "Kết thúc")], x=40, y0=8, h=26, gap=10),
       blk(250, 30, 140, "khi bấm cờ xanh", "s f1"), blk(250, 56, 140, "hỏi Cạnh? và đợi"), blk(250, 82, 140, "nói trả lời × trả lời"),
       T(320, 128, "Chương trình", "t sm a"), T(320, 144, "Scratch tương ứng", "t sm a"), T(115, 200, "Sơ đồ khối", "t sm a"),
       cap="Thuật toán tính diện tích hình vuông: sơ đồ khối và chương trình Scratch"),
  [(r"Mô tả thuật toán và viết chương trình tương ứng", r"Xác định đầu vào, đầu ra → viết các bước bằng ngôn ngữ tự nhiên hoặc vẽ sơ đồ khối → chuyển mỗi bước thành khối lệnh Scratch.",
    [(r"Mô tả thuật toán đổi nhiệt độ từ độ C sang độ F theo công thức $F = C \times 1{,}8 + 32$ và cho biết kết quả khi nhập $C = 25$.", [
      r"Đầu vào: nhiệt độ $C$. Đầu ra: nhiệt độ $F$.",
      r"Bước 1: nhập $C$ (khối <i>hỏi … và đợi</i>).",
      r"Bước 2: tính $F = C \times 1{,}8 + 32$.",
      r"Bước 3: thông báo $F$ (khối <i>nói</i>), kết thúc.",
      r"Với $C = 25$: $F = 25 \times 1{,}8 + 32 = 45 + 32 = 77$.",
      r"Vậy thuật toán gồm 3 bước, với $25^\circ C$ chương trình nói ra $77^\circ F$."])]),
  ]),
 U(r"Bài 13. Biểu diễn dữ liệu", [
   r"<b>Hằng</b> là giá trị không thay đổi trong suốt chương trình (ví dụ số $3{,}14$, xâu \"Xin chào\"). <b>Biến</b> là tên dùng để lưu trữ dữ liệu, giá trị của biến <b>có thể thay đổi</b> khi chương trình chạy. Trong Scratch, tạo biến ở nhóm <i>Các biến số</i> → <i>Tạo một biến</i>; dùng khối <i>đặt [biến] thành …</i> để gán giá trị và <i>thay đổi [biến] một lượng …</i> để tăng/giảm.",
   r"<b>Kiểu dữ liệu</b> cơ bản: <b>số</b> (số nguyên, số thực), <b>xâu kí tự</b> (dãy kí tự như tên, câu chào; có thể <i>kết hợp</i> – nối hai xâu, lấy độ dài, lấy kí tự thứ $i$) và <b>lôgic</b> (chỉ có hai giá trị <i>đúng</i>/<i>sai</i>).",
   r"<b>Biểu thức số học</b>: phép $+,\ -,\ \times,\ :$ và phép chia lấy dư (<i>mod</i>), ví dụ $17 \bmod 5 = 2$; thực hiện theo thứ tự: trong ngoặc trước, nhân chia trước, cộng trừ sau. <b>Biểu thức so sánh</b> ($\gt,\ \lt,\ =$) cho kết quả đúng/sai.",
   r"<b>Biểu thức lôgic</b> dùng phép <i>và</i> (đúng khi cả hai vế đều đúng), <i>hoặc</i> (đúng khi ít nhất một vế đúng), <i>không</i> (đảo ngược giá trị). Ví dụ: $x$ là số chẵn khi $x \bmod 2 = 0$; tuổi từ 12 đến 15 là ($t \ge 12$) <i>và</i> ($t \le 15$).",
  ], S(400, 140, table(10, 12, [["Kiểu dữ liệu", "Ví dụ giá trị", "Phép toán"], ["Số", "15;  3,5;  −2", "+  −  ×  :  mod"], ["Xâu kí tự", "\"Xin chào\"", "kết hợp, độ dài"], ["Lôgic", "đúng; sai", "và, hoặc, không"]], [100, 130, 150], rh=28), cap="Các kiểu dữ liệu cơ bản trong Scratch"),
  [(r"Tính giá trị biểu thức", r"Thay giá trị của biến, tính theo thứ tự ưu tiên; với biểu thức lôgic, tính từng biểu thức so sánh rồi áp dụng và/hoặc/không.",
    [(r"Cho $a = 17$, $b = 5$. Tính: (1) $a \bmod b$; (2) $(a + b) : 2$; (3) ($a \gt 10$) và ($b \gt 10$); (4) ($a \gt 10$) hoặc ($b \gt 10$).", [
      r"(1) $17 = 5 \times 3 + 2$ ⇒ $a \bmod b = 2$.",
      r"(2) $(17 + 5) : 2 = 22 : 2 = 11$.",
      r"(3) $17 \gt 10$ đúng, $5 \gt 10$ sai ⇒ đúng <i>và</i> sai = sai.",
      r"(4) đúng <i>hoặc</i> sai = đúng.",
      r"Vậy kết quả lần lượt là 2; 11; sai; đúng."])]),
   (r"Theo dõi giá trị của biến", r"Lập bảng ghi giá trị biến sau mỗi lệnh gán (đặt…thành) hoặc thay đổi (thay đổi…một lượng).",
    [(r"Chương trình: đặt tổng thành 0; đặt i thành 1; lặp lại 4 lần: { thay đổi tổng một lượng i; thay đổi i một lượng 2 }. Cuối cùng tổng bằng bao nhiêu?", [
      r"Lần 1: tổng $= 0 + 1 = 1$, $i = 3$.",
      r"Lần 2: tổng $= 1 + 3 = 4$, $i = 5$.",
      r"Lần 3: tổng $= 4 + 5 = 9$, $i = 7$.",
      r"Lần 4: tổng $= 9 + 7 = 16$, $i = 9$.",
      r"Vậy tổng $= 16$ (tổng của 4 số lẻ đầu tiên)."])]),
  ]),
 U(r"Bài 14. Cấu trúc điều khiển", [
   r"<b>Cấu trúc tuần tự</b>: các lệnh thực hiện lần lượt từ trên xuống dưới.",
   r"<b>Cấu trúc rẽ nhánh</b>: <b>dạng thiếu</b> <i>nếu &lt;điều kiện&gt; thì &lt;lệnh&gt;</i> (điều kiện sai thì bỏ qua); <b>dạng đủ</b> <i>nếu &lt;điều kiện&gt; thì &lt;lệnh 1&gt; nếu không thì &lt;lệnh 2&gt;</i>. Điều kiện là biểu thức so sánh hoặc lôgic (đúng/sai).",
   r"<b>Cấu trúc lặp</b>: <b>lặp với số lần biết trước</b> – khối <i>lặp lại n lần</i>; <b>lặp với số lần không biết trước</b> – khối <i>lặp lại cho đến khi &lt;điều kiện&gt;</i> (kiểm tra điều kiện trước mỗi lần lặp, dừng khi điều kiện đúng); <b>lặp vô hạn</b> – khối <i>liên tục</i> (thường dùng cho trò chơi, hoạt hình).",
   r"Các cấu trúc có thể <b>lồng nhau</b>: trong thân vòng lặp có rẽ nhánh và ngược lại. Mọi thuật toán đều có thể xây dựng từ ba cấu trúc này.",
  ], S(400, 180, blk(60, 8, 220, "khi bấm vào lá cờ xanh", "s f1"), blk(60, 32, 220, "đặt n thành 1"),
       R(60, 56, 280, 22, "s f2", 5), T(68, 71, "lặp lại cho đến khi  n &gt; 20", "t sm", "start"), R(60, 78, 14, 56, "s f2", 0),
       blk(74, 80, 220, "đặt n thành n × 2"), R(74, 104, 250, 26, "s", 5), T(82, 121, "nếu  n = 8  thì  nói  \"Tám!\"", "t sm", "start"),
       R(60, 132, 280, 12, "s f2", 4), blk(60, 148, 220, "nói n", "s"),
       cap="Lặp lại cho đến khi, lồng cấu trúc rẽ nhánh"),
  [(r"Thực hiện chương trình có vòng lặp", r"Lập bảng theo dõi: trước mỗi vòng kiểm tra điều kiện (với <i>lặp lại cho đến khi</i>, điều kiện đúng thì dừng); trong mỗi vòng ghi lại giá trị biến.",
    [(r"Với chương trình trong hình: vòng lặp chạy bao nhiêu lần, nhân vật nói \"Tám!\" mấy lần và cuối cùng nói số nào?", [
      r"Ban đầu $n = 1$; điều kiện $n \gt 20$ sai nên vào vòng lặp.",
      r"Các giá trị $n$ sau mỗi vòng: 2, 4, 8, 16, 32.",
      r"Sau vòng thứ 5, $n = 32 \gt 20$ ⇒ dừng; trong vòng thứ 3, $n = 8$ nên nói \"Tám!\" một lần.",
      r"Vậy vòng lặp chạy 5 lần, nói \"Tám!\" 1 lần, cuối cùng nói 32."])]),
   (r"Chọn cấu trúc điều khiển phù hợp", r"Có lựa chọn theo điều kiện ⇒ rẽ nhánh (một lựa chọn: dạng thiếu; hai lựa chọn: dạng đủ); làm lại việc biết trước số lần ⇒ lặp n lần; lặp đến khi đạt điều kiện ⇒ lặp lại cho đến khi.",
    [(r"Viết ý tưởng chương trình: nhập điểm kiểm tra (0–10), nếu điểm từ 5 trở lên thì nói \"Đạt\", ngược lại nói \"Chưa đạt\"; hỏi lại cho đến khi người dùng nhập đúng một số trong khoảng 0–10.", [
      r"Kiểm tra dữ liệu: <i>lặp lại cho đến khi</i> ($d \ge 0$) <i>và</i> ($d \le 10$): hỏi điểm, gán $d$ ← trả lời.",
      r"Xếp loại: <i>nếu</i> $d \ge 5$ <i>thì</i> nói \"Đạt\" <i>nếu không thì</i> nói \"Chưa đạt\" (rẽ nhánh dạng đủ).",
      r"Vậy chương trình dùng cấu trúc tuần tự kết hợp lặp có điều kiện và rẽ nhánh dạng đủ. (Lưu ý: cần gán $d$ ban đầu bằng một giá trị ngoài khoảng, ví dụ $-1$, để vòng lặp hỏi ít nhất một lần.)"])]),
  ]),
 U(r"Bài 15. Gỡ lỗi", [
   r"<b>Lỗi chương trình</b> (bug) làm chương trình không chạy được hoặc cho kết quả sai. Các loại lỗi: <b>lỗi cú pháp</b> (viết sai quy tắc của ngôn ngữ – Scratch hầu như tránh được nhờ kéo thả khối), <b>lỗi lôgic</b> (chương trình vẫn chạy nhưng kết quả sai do thuật toán hoặc cách viết sai), <b>lỗi khi chạy</b> (ví dụ chia cho 0, vòng lặp không bao giờ dừng).",
   r"<b>Kiểm thử</b>: chạy chương trình với nhiều bộ dữ liệu đã biết trước kết quả đúng, gồm cả trường hợp thông thường và <b>trường hợp biên</b> (giá trị ở ranh giới điều kiện, số 0, số âm…). So sánh kết quả chạy với kết quả mong đợi để phát hiện lỗi.",
   r"<b>Gỡ lỗi</b> (debug): tìm vị trí và nguyên nhân lỗi rồi sửa. Cách làm: chạy từng phần, bấm vào từng khối để chạy riêng; <b>hiển thị giá trị biến</b> trên sân khấu hoặc thêm khối <i>nói</i> để theo dõi; kiểm tra lại điều kiện rẽ nhánh, điều kiện dừng của vòng lặp, giá trị khởi tạo của biến.",
   r"Sau khi sửa phải <b>kiểm thử lại</b> với tất cả bộ dữ liệu, vì sửa chỗ này có thể gây lỗi chỗ khác.",
  ], S(400, 170, *[R(x, y, 130, 40, c, 8) + T(x + 65, y + 25, t, "t b") for (x, y, c, t) in [(30, 15, "s f1", "Chạy thử"), (240, 15, "s f2", "Phát hiện lỗi"), (240, 115, "s f1", "Tìm nguyên nhân"), (30, 115, "s f2", "Sửa lỗi")]],
       Ar(160, 35, 240, 35), Ar(305, 55, 305, 115), Ar(240, 135, 160, 135), Ar(95, 115, 95, 55), T(200, 83, "lặp đến khi", "t sm a"), T(200, 99, "hết lỗi", "t sm a"),
       cap="Quy trình kiểm thử và gỡ lỗi"),
  [(r"Tìm và sửa lỗi lôgic", r"Chọn bộ dữ liệu có kết quả đúng đã biết → chạy chương trình → so sánh → theo dõi giá trị trung gian để tìm chỗ sai → sửa → kiểm thử lại.",
    [(r"Chương trình tính trung bình cộng hai số: nói $a + b : 2$. Nhập $a = 4$, $b = 6$ thì máy nói 7. Tìm lỗi và sửa.", [
      r"Kết quả mong đợi: $(4 + 6) : 2 = 5$, nhưng máy nói 7 ⇒ có lỗi lôgic.",
      r"Máy tính phép chia trước: $4 + 6 : 2 = 4 + 3 = 7$.",
      r"Sửa: đặt phép cộng vào trong khối riêng (tương ứng dấu ngoặc): $(a + b) : 2$.",
      r"Kiểm thử lại: $a = 4, b = 6$ ⇒ 5; $a = 3, b = 4$ ⇒ 3,5 – đúng.",
      r"Vậy lỗi do thứ tự phép toán, sửa thành $(a + b) : 2$."])]),
   (r"Chọn bộ dữ liệu kiểm thử ở trường hợp biên", r"Với điều kiện dạng $x \ge k$ hoặc $x \gt k$, thử các giá trị $k - 1$, $k$, $k + 1$ để phát hiện nhầm lẫn giữa $\gt$ và $\ge$.",
    [(r"Chương trình xếp loại: nếu điểm $\gt 8$ thì nói \"Giỏi\", nếu không thì nói \"Chưa giỏi\". Yêu cầu: từ 8 điểm trở lên là Giỏi. Cần thử với điểm nào để phát hiện lỗi?", [
      r"Ranh giới là 8 ⇒ thử 7, 8, 9.",
      r"Điểm 8: mong đợi \"Giỏi\" nhưng $8 \gt 8$ sai nên máy nói \"Chưa giỏi\" ⇒ phát hiện lỗi.",
      r"Sửa điều kiện thành điểm $\ge 8$ (trong Scratch: (điểm $\gt 8$) <i>hoặc</i> (điểm $= 8$), hoặc dùng <i>không</i> (điểm $\lt 8$)).",
      r"Vậy phải kiểm thử với giá trị biên 8, và sửa điều kiện thành điểm $\ge 8$."])]),
  ]),
 ]),
CH(r"Chủ đề 6. Hướng nghiệp với tin học", [
  r"Một số nghề trong ngành tin học và nghề ứng dụng tin học; bình đẳng giới trong tin học.",
 ], [
 U(r"Bài 16. Tin học và nghề nghiệp", [
   r"<b>Nghề trong ngành tin học</b> (tạo ra sản phẩm, dịch vụ tin học): kĩ sư phần mềm, lập trình viên; chuyên viên thiết kế, quản trị mạng máy tính; quản trị cơ sở dữ liệu; chuyên viên an ninh mạng, an toàn thông tin; kĩ sư phần cứng, kĩ thuật viên sửa chữa máy tính; nhà khoa học dữ liệu, kĩ sư trí tuệ nhân tạo; thiết kế đồ hoạ, phát triển trò chơi, thiết kế web.",
   r"<b>Nghề ứng dụng tin học</b>: hầu hết các nghề hiện nay đều dùng tin học – kế toán dùng phần mềm kế toán, bảng tính; bác sĩ dùng thiết bị chẩn đoán hình ảnh, hồ sơ bệnh án điện tử; kiến trúc sư dùng phần mềm thiết kế; giáo viên dùng phần mềm dạy học, lớp học trực tuyến; nông dân dùng cảm biến, ứng dụng theo dõi thời tiết.",
   r"<b>Phẩm chất, năng lực cần có</b> với nghề tin học: tư duy lôgic, khả năng giải quyết vấn đề, kiên trì, cẩn thận, ham học hỏi công nghệ mới, làm việc nhóm, tiếng Anh. Nhu cầu nhân lực ngành tin học cao và đa dạng.",
   r"<b>Bình đẳng giới</b>: nghề tin học phù hợp với cả nam và nữ. Nhiều phụ nữ có đóng góp lớn: Ada Lovelace – người viết chương trình đầu tiên cho máy phân tích của Babbage; Grace Hopper – tiên phong xây dựng trình biên dịch và ngôn ngữ lập trình. Không nên chọn nghề theo định kiến giới mà theo sở thích, năng lực.",
  ], S(420, 150, tree("Nghề tin học", [("Phần mềm", "lập trình,", "thiết kế web"), ("Mạng", "quản trị", "mạng"), ("An ninh", "bảo vệ", "thông tin"), ("Dữ liệu", "khoa học", "dữ liệu, AI")], W=420, w=92), cap="Một số nhóm nghề trong ngành tin học"),
  [(r"Phân loại nghề trong ngành tin học và nghề ứng dụng tin học", r"Sản phẩm chính của nghề là phần mềm, phần cứng, mạng, dữ liệu, dịch vụ tin học ⇒ nghề trong ngành tin học; tin học chỉ là công cụ hỗ trợ cho công việc chuyên môn khác ⇒ nghề ứng dụng tin học.",
    [(r"Phân loại: (1) lập trình viên trò chơi; (2) kế toán viên; (3) quản trị mạng của công ty; (4) bác sĩ chẩn đoán hình ảnh; (5) chuyên viên an ninh mạng.", [
      r"(1), (3), (5) tạo ra hoặc vận hành sản phẩm, dịch vụ tin học ⇒ nghề trong ngành tin học.",
      r"(2), (4) có chuyên môn chính là kế toán, y tế, dùng tin học làm công cụ ⇒ nghề ứng dụng tin học.",
      r"Vậy (1), (3), (5) thuộc ngành tin học; (2), (4) là nghề ứng dụng tin học."])]),
   (r"Liên hệ nghề nghiệp với năng lực bản thân", r"Nêu sở thích, điểm mạnh → tìm nghề có yêu cầu phù hợp → xác định kiến thức, kĩ năng cần rèn luyện từ bây giờ.",
    [(r"Bạn Lan thích vẽ, thích máy tính và hay làm bài trình chiếu đẹp. Gợi ý một nghề tin học phù hợp và việc bạn có thể chuẩn bị.", [
      r"Sở thích vẽ và máy tính ⇒ nghề thiết kế đồ hoạ hoặc thiết kế giao diện web, trò chơi.",
      r"Chuẩn bị: học tốt Tin học, Mĩ thuật; làm quen phần mềm chỉnh sửa ảnh, thiết kế; rèn tiếng Anh; tham gia câu lạc bộ, cuộc thi sáng tạo.",
      r"Vậy nghề thiết kế đồ hoạ phù hợp với Lan, và Lan có thể bắt đầu rèn luyện ngay từ lớp 8."])]),
  ]),
 ]),
]

G = {"8": G8}
