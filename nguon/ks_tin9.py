# Sổ tay Tin học 9 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
from ks_van6 import boxes, tree
from ks_anh6 import two
from ks_tin6 import flow
SUBJ = "Tin học"

def ad(s):
    """Địa chỉ/công thức có dấu $ (địa chỉ tuyệt đối) viết trong TeX; giữ số dấu $ chẵn."""
    return r"$\mathrm{" + s.replace("$", r"\$") + "}" + (r"\vphantom{\$}" if s.count("$") % 2 else "") + "$"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def sheet(rows, notes, x0=10, cw=(30, 100, 70, 90)):
    """Trang tính nhỏ: hàng 0 là tên cột A, B, C; cột 0 là số hàng. notes: các dòng công thức bên phải."""
    out = ""
    for r, row in enumerate(rows):
        x = x0
        for c, cell in enumerate(row):
            hd = (r == 0 or c == 0)
            out += R(x, 8 + r * 22, cw[c], 22, "s thin" + (" f1" if hd else "")) + T(x + cw[c] / 2, 8 + r * 22 + 15, cell, "t sm")
            x += cw[c]
    for i, n in enumerate(notes):
        out += T(x0, 8 + len(rows) * 22 + 20 + i * 18, n, "t sm a" if i == 0 else "t sm", "start")
    return out

DATA = [["", "A", "B", "C"], ["1", "Khoản", "Loại", "Số tiền"], ["2", "Lương", "Thu", "12000"],
        ["3", "Tiền điện", "Chi", "800"], ["4", "Ăn uống", "Chi", "4500"], ["5", "Bán hàng", "Thu", "3000"]]

G9 = [
CH(r"Chủ đề 1. Máy tính và cộng đồng", [
  r"Bộ xử lí thông tin có mặt trong rất nhiều thiết bị quanh ta, không chỉ trong máy tính.",
  r"Máy tính và công nghệ số tác động mạnh mẽ (cả tích cực lẫn tiêu cực) đến con người và xã hội.",
 ], [
 U(r"Bài 1 (phần 1). Bộ xử lí thông tin ở quanh ta", [
   r"<b>Bộ xử lí thông tin</b> (bộ vi xử lí, vi điều khiển) là thành phần nhận dữ liệu vào, xử lí theo chương trình và đưa kết quả ra. Nó không chỉ nằm trong máy tính mà được gắn vào rất nhiều thiết bị: máy giặt, điều hoà, lò vi sóng, tivi thông minh, đồng hồ thông minh, ô tô, thang máy, đèn giao thông, camera an ninh…",
   r"Thiết bị có gắn bộ xử lí thường gọi là <b>thiết bị thông minh</b>: có thể tự động thực hiện công việc theo chương trình cài sẵn, nhận dữ liệu từ <b>cảm biến</b> (nhiệt độ, ánh sáng, chuyển động) và điều khiển hoạt động. Ví dụ: điều hoà đo nhiệt độ phòng rồi tự bật/tắt máy nén để giữ đúng nhiệt độ đặt.",
   r"<b>Khả năng của máy tính</b>: xử lí rất nhanh (hàng tỉ phép tính mỗi giây), chính xác, lưu trữ dữ liệu khổng lồ, làm việc liên tục không mệt mỏi, kết nối trao đổi dữ liệu qua mạng.",
   r"<b>Hạn chế</b>: máy tính chỉ làm đúng những gì được lập trình, phụ thuộc vào dữ liệu và chương trình do con người tạo ra; dữ liệu vào sai thì kết quả sai. Lưu ý: trí tuệ nhân tạo cũng là chương trình do con người xây dựng và có thể mắc lỗi.",
  ], S(360, 124, tree("Bộ xử lí", [("Gia dụng", "máy giặt"), ("Cá nhân", "đồng hồ"), ("Giao thông", "ô tô, camera")]), cap="Bộ xử lí thông tin được gắn trong nhiều loại thiết bị"),
  [(r"Nhận biết thiết bị có bộ xử lí thông tin", r"Thiết bị có bộ xử lí nếu nó tự nhận dữ liệu (nút bấm, cảm biến), xử lí theo chương trình và tự điều khiển/hiển thị kết quả. Thiết bị chỉ hoạt động cơ học thuần tuý thì không có.",
    [(r"Thiết bị nào có bộ xử lí thông tin: máy giặt tự động, cái kéo, đồng hồ thông minh, xe đạp thường, lò vi sóng?", [
      r"Máy giặt tự động: nhận chế độ giặt, tự cấp nước, quay, xả theo chương trình ⇒ có.",
      r"Đồng hồ thông minh: đo nhịp tim, đếm bước chân, hiển thị thông báo ⇒ có.",
      r"Lò vi sóng: nhận thời gian, công suất đặt, tự hẹn giờ ⇒ có.",
      r"Cái kéo, xe đạp thường: chỉ hoạt động cơ học ⇒ không có.",
      r"Vậy máy giặt tự động, đồng hồ thông minh, lò vi sóng có bộ xử lí thông tin."])]),
   (r"Mô tả hoạt động vào – xử lí – ra của thiết bị thông minh", r"Xác định: dữ liệu vào (từ cảm biến, nút bấm) → bộ xử lí làm gì → kết quả ra (điều khiển, hiển thị).",
    [(r"Mô tả hoạt động của đèn hành lang tự bật khi có người đi qua.", [
      r"Vào: cảm biến chuyển động phát hiện có người.",
      r"Xử lí: bộ xử lí kiểm tra \"có người và trời tối?\"; nếu đúng thì ra lệnh bật đèn, sau một khoảng thời gian không còn chuyển động thì tắt.",
      r"Ra: đèn sáng hoặc tắt.",
      r"Vậy đèn hành lang hoạt động theo mô hình vào – xử lí – ra nhờ bộ xử lí gắn bên trong."])]),
  ]),
 U(r"Bài 1 (phần 2). Tác động của công nghệ số", [
   r"<b>Công nghệ số</b> là công nghệ xử lí thông tin dưới dạng số (dãy bit) bằng máy tính và các thiết bị số. Thế giới kĩ thuật số là môi trường mà trong đó học tập, làm việc, giao tiếp, mua bán… đều có sự tham gia của thiết bị số và Internet.",
   r"<b>Tác động tích cực</b>: giáo dục (học trực tuyến, kho học liệu số), y tế (khám từ xa, hồ sơ bệnh án điện tử), kinh tế (thương mại điện tử, ngân hàng số, thanh toán không dùng tiền mặt), hành chính (dịch vụ công trực tuyến), giải trí và giao tiếp.",
   r"<b>Tác động tiêu cực</b>: nghiện thiết bị, game, mạng xã hội; ảnh hưởng sức khoẻ (mắt, cột sống, giấc ngủ); lộ lọt thông tin cá nhân, lừa đảo trực tuyến; tin giả; khoảng cách số giữa các vùng; một số công việc lặp lại bị máy móc thay thế.",
   r"Để khai thác công nghệ số hiệu quả: dùng có mục đích, có giới hạn thời gian, bảo vệ thông tin cá nhân, kiểm chứng thông tin, không ngừng học kĩ năng số.",
  ], S(360, 110, two("Tích cực", "học tập, y tế, kinh tế", "Tiêu cực", "nghiện, lộ dữ liệu"), cap="Hai mặt tác động của công nghệ số"),
  [(r"Phân tích tác động của một ứng dụng công nghệ số", r"Nêu lĩnh vực, lợi ích cụ thể, rủi ro cụ thể và biện pháp hạn chế rủi ro.",
    [(r"Phân tích tác động của việc thanh toán bằng mã QR trên điện thoại.", [
      r"Lợi ích: nhanh, không cần mang tiền mặt, có lịch sử giao dịch để quản lí chi tiêu.",
      r"Rủi ro: quét mã QR giả dẫn tới trang lừa đảo; mất điện thoại có thể bị lộ tài khoản.",
      r"Biện pháp: kiểm tra tên người nhận trước khi chuyển; đặt mật khẩu, xác thực sinh trắc học; không chia sẻ mã OTP.",
      r"Vậy thanh toán QR rất tiện lợi nhưng cần dùng cẩn trọng để tránh bị lừa đảo."])]),
   (r"Ước lượng khả năng xử lí của máy tính", r"Lấy khối lượng công việc chia cho tốc độ xử lí; so sánh với thời gian con người cần.",
    [(r"Một máy tính thực hiện $10^9$ phép cộng mỗi giây. Một người cộng tay mất 5 giây cho mỗi phép cộng. Để thực hiện $10^9$ phép cộng, người đó cần khoảng bao nhiêu năm (làm liên tục, 1 năm ≈ $3{,}15 \cdot 10^7$ giây)?", [
      r"Thời gian của người: $5 \cdot 10^9$ giây.",
      r"Đổi ra năm: $\dfrac{5 \cdot 10^9}{3{,}15 \cdot 10^7} \approx 159$ năm.",
      r"Vậy máy tính làm trong 1 giây việc mà một người phải làm liên tục khoảng 159 năm."])]),
  ]),
 ]),
CH(r"Chủ đề 2. Tổ chức lưu trữ, tìm kiếm và trao đổi thông tin", [
  r"Đặc điểm của thông tin trong môi trường số; độ tin cậy của nguồn tin.",
  r"Các tiêu chí đánh giá chất lượng thông tin: tính mới, chính xác, đầy đủ, sử dụng được.",
 ], [
 U(r"Bài 2. Thông tin trong môi trường số", [
   r"<b>Thông tin số</b> là thông tin được lưu trữ và trao đổi dưới dạng dữ liệu số (văn bản, ảnh, âm thanh, video số hoá) trên máy tính và Internet.",
   r"<b>Đặc điểm</b>: (1) đa dạng về hình thức, nhiều nguồn; (2) thu thập, tìm kiếm nhanh, dễ dàng; (3) lưu trữ được lượng rất lớn với chi phí thấp; (4) dễ chỉnh sửa, sao chép, lan truyền; (5) có tính bản quyền; (6) độ tin cậy rất khác nhau.",
   r"<b>Nguồn tin đáng tin cậy</b>: trang của cơ quan nhà nước (đuôi .gov.vn), cơ quan báo chí chính thống, trường đại học, viện nghiên cứu, tổ chức chuyên môn. Cần xem: tác giả là ai, đơn vị phát hành, ngày đăng, có trích dẫn nguồn không.",
   r"Lưu ý hay nhầm: tin có nhiều lượt chia sẻ <i>không</i> có nghĩa là tin đúng; ảnh, video cũng có thể bị cắt ghép hoặc tạo giả bằng trí tuệ nhân tạo. Nên đối chiếu nhiều nguồn độc lập trước khi tin và chia sẻ.",
  ], S(360, 150, E(180, 75, 52, 22, "s f1"), T(180, 80, "Thông tin số", "t b"),
       *[R(x, y, 120, 24, "s", 6) + T(x + 60, y + 16, t, "t sm") for (x, y, t) in [(6, 12, "Đa dạng"), (6, 63, "Tìm kiếm nhanh"), (6, 114, "Lưu trữ lớn"), (234, 12, "Dễ sửa, sao chép"), (234, 63, "Có bản quyền"), (234, 114, "Tin cậy khác nhau")]],
       L(126, 24, 145, 60, "s thin"), L(126, 75, 128, 75, "s thin"), L(126, 126, 145, 90, "s thin"), L(234, 24, 215, 60, "s thin"), L(232, 75, 234, 75, "s thin"), L(234, 126, 215, 90, "s thin"),
       cap="Sáu đặc điểm của thông tin trong môi trường số"),
  [(r"Đánh giá độ tin cậy của nguồn tin", r"Kiểm tra lần lượt: đơn vị/tác giả, mục đích đăng tin, thời gian, trích dẫn nguồn, đối chiếu với nguồn chính thống.",
    [(r"Một bài đăng trên mạng xã hội (tài khoản không rõ danh tính) báo: \"Ngày mai cả nước được nghỉ học vì bão\". Em xử lí thế nào?", [
      r"Nguồn: tài khoản ẩn danh, không phải cơ quan có thẩm quyền ⇒ độ tin cậy thấp.",
      r"Đối chiếu: xem trang của Sở/Bộ Giáo dục và Đào tạo, nhà trường, báo chính thống.",
      r"Nếu không có thông báo chính thức ⇒ không tin và không chia sẻ.",
      r"Vậy chỉ tin thông báo nghỉ học khi có xác nhận từ nguồn chính thống."])]),
   (r"Nhận diện đặc điểm của thông tin số", r"Đối chiếu tình huống với 6 đặc điểm: đa dạng, tìm nhanh, lưu trữ lớn, dễ sửa/lan truyền, có bản quyền, độ tin cậy khác nhau.",
    [(r"Một bức ảnh bị chỉnh sửa rồi được chia sẻ hàng nghìn lần chỉ sau một giờ. Tình huống thể hiện đặc điểm nào?", [
      r"Ảnh bị chỉnh sửa ⇒ thông tin số dễ chỉnh sửa.",
      r"Lan rộng rất nhanh ⇒ dễ sao chép, lan truyền.",
      r"Nội dung sai lệch ⇒ độ tin cậy không đảm bảo.",
      r"Vậy tình huống thể hiện đặc điểm dễ chỉnh sửa, lan truyền và độ tin cậy khác nhau của thông tin số."])]),
  ]),
 U(r"Bài 3. Thực hành: Đánh giá chất lượng thông tin", [
   r"Thông tin có chất lượng khi đáp ứng 4 tiêu chí: <b>tính mới</b> (cập nhật, còn giá trị tại thời điểm dùng), <b>tính chính xác</b> (đúng sự thật, nguồn tin cậy), <b>tính đầy đủ</b> (đủ để hiểu và ra quyết định), <b>tính sử dụng được</b> (phù hợp mục đích, dễ hiểu, khai thác được).",
   r"Trong giải quyết vấn đề, chất lượng thông tin quyết định chất lượng giải pháp: thông tin cũ, sai hoặc thiếu dẫn đến quyết định sai.",
   r"Quy trình đánh giá: xác định mục đích → tìm thông tin từ nhiều nguồn → kiểm tra từng tiêu chí → so sánh, chọn thông tin tốt nhất → ghi lại nguồn.",
  ], S(360, 134, table(10, 8, [["Tiêu chí", "Câu hỏi kiểm tra"], ["Tính mới", "Còn cập nhật, còn giá trị?"], ["Chính xác", "Đúng sự thật, nguồn tin cậy?"], ["Đầy đủ", "Đủ để ra quyết định?"], ["Sử dụng được", "Phù hợp mục đích, dễ hiểu?"]], [110, 230]), cap="Bốn tiêu chí đánh giá chất lượng thông tin"),
  [(r"Đánh giá thông tin theo 4 tiêu chí", r"Lần lượt trả lời câu hỏi kiểm tra cho từng tiêu chí; thông tin không đạt một tiêu chí thì cần tìm thêm hoặc thay nguồn khác.",
    [(r"Lớp định đi dã ngoại thứ Bảy tuần sau. Bạn An tìm được bản tin dự báo thời tiết của năm ngoái cùng ngày. Thông tin này có dùng được không?", [
      r"Tính mới: bản tin của năm ngoái ⇒ không còn giá trị.",
      r"Tính chính xác: thời tiết năm nay khác năm ngoái ⇒ không phản ánh đúng.",
      r"Cần thay bằng bản tin dự báo mới nhất của Trung tâm Dự báo khí tượng thuỷ văn quốc gia và theo dõi đến sát ngày đi.",
      r"Vậy thông tin trên không đạt chất lượng vì không mới và không chính xác cho mục đích."])]),
  ]),
 ]),
CH(r"Chủ đề 3. Đạo đức, pháp luật và văn hoá trong môi trường số", [
  r"Các văn bản pháp luật về sử dụng Internet ở Việt Nam.",
  r"Hành vi vi phạm pháp luật trên mạng và hậu quả; tôn trọng quyền tác giả.",
 ], [
 U(r"Bài 4 (phần 1). Pháp luật về sử dụng dịch vụ Internet", [
   r"Ở Việt Nam, việc sử dụng Internet được điều chỉnh bởi nhiều văn bản: <b>Luật An ninh mạng 2018</b>, <b>Luật An toàn thông tin mạng 2015</b>, <b>Luật Sở hữu trí tuệ</b>, <b>Bộ luật Hình sự</b>, <b>Luật Giao dịch điện tử</b> và các nghị định xử phạt vi phạm hành chính (như Nghị định 15/2020/NĐ-CP, được sửa đổi bởi Nghị định 14/2022/NĐ-CP).",
   r"<b>Luật An ninh mạng</b> nghiêm cấm: đăng tải, phát tán thông tin sai sự thật, xúc phạm danh dự, nhân phẩm người khác; tuyên truyền chống Nhà nước; lừa đảo, chiếm đoạt tài sản; tấn công, xâm nhập trái phép hệ thống thông tin.",
   r"<b>Luật Sở hữu trí tuệ</b> bảo hộ <b>quyền tác giả</b> đối với tác phẩm (bài viết, ảnh, nhạc, phim, phần mềm). Sao chép, đăng lại, dùng phần mềm bẻ khoá khi không được phép là vi phạm.",
   r"Người dùng có quyền được bảo vệ thông tin cá nhân; đồng thời có nghĩa vụ không chia sẻ trái phép thông tin của người khác.",
  ], S(360, 130, table(5, 8, [["Văn bản", "Nội dung chính"], ["Luật An ninh mạng 2018", "cấm tin giả, xúc phạm"], ["Luật Sở hữu trí tuệ", "bảo hộ quyền tác giả"], ["Bộ luật Hình sự", "tội phạm công nghệ cao"], ["Nghị định 15/2020", "xử phạt hành chính"]], [165, 185]), cap="Một số văn bản pháp luật liên quan đến Internet"),
  [(r"Xác định hành vi vi phạm pháp luật trên mạng", r"Xét hành vi có xâm phạm quyền, lợi ích của người khác hoặc của xã hội không (tin giả, xúc phạm, xâm phạm bản quyền, xâm nhập trái phép, lừa đảo); đối chiếu với luật tương ứng.",
    [(r"Hành vi nào vi phạm pháp luật: (a) tải phần mềm bẻ khoá về dùng; (b) chia sẻ bài báo kèm đường link gốc; (c) đăng ảnh bạn kèm lời lẽ xúc phạm; (d) đoán mật khẩu để vào tài khoản của bạn.", [
      r"(a) Vi phạm quyền tác giả đối với phần mềm (Luật Sở hữu trí tuệ).",
      r"(b) Chia sẻ đường link gốc, không sao chép nội dung ⇒ không vi phạm.",
      r"(c) Xúc phạm danh dự, nhân phẩm người khác ⇒ vi phạm Luật An ninh mạng.",
      r"(d) Truy cập trái phép tài khoản của người khác ⇒ vi phạm pháp luật.",
      r"Vậy các hành vi (a), (c), (d) vi phạm pháp luật."])]),
  ]),
 U(r"Bài 4 (phần 2). Hậu quả của vi phạm và cách ứng xử đúng", [
   r"Mọi hoạt động trên mạng đều để lại <b>dấu vết số</b> (tài khoản, địa chỉ IP, nhật kí máy chủ) nên người vi phạm có thể bị truy vết. Ẩn danh trên mạng không có nghĩa là không bị phát hiện.",
   r"Hậu quả: với người bị hại — tổn thương tinh thần, mất uy tín, mất tài sản; với người vi phạm — bị xử phạt hành chính (phạt tiền, buộc gỡ bỏ thông tin), bồi thường thiệt hại, hoặc bị truy cứu trách nhiệm hình sự nếu nghiêm trọng.",
   r"<b>Ứng xử đúng</b>: kiểm chứng trước khi chia sẻ; ghi nguồn khi trích dẫn; chỉ dùng phần mềm có bản quyền hoặc mã nguồn mở; không tham gia bình luận công kích; khi bị bắt nạt hay lừa đảo trên mạng: lưu bằng chứng, báo người lớn, nhà trường hoặc cơ quan công an.",
  ], S(360, 110, boxes([("Vi phạm", "chia sẻ tin giả"), ("Truy vết", "dấu vết số"), ("Xử lí", "phạt, bồi thường")], y=30), cap="Vi phạm trên mạng có thể bị truy vết và xử lí"),
  [(r"Đề xuất cách ứng xử trong tình huống trên mạng", r"Xác định vấn đề pháp lí → không làm hành vi vi phạm → chọn cách hành động an toàn, đúng luật → báo người có trách nhiệm khi cần.",
    [(r"Em muốn dùng một bức ảnh đẹp tìm thấy trên mạng cho bài thuyết trình của lớp. Em nên làm gì?", [
      r"Ảnh có thể được bảo hộ quyền tác giả.",
      r"Ưu tiên dùng ảnh có giấy phép sử dụng tự do (như Creative Commons) hoặc ảnh tự chụp.",
      r"Khi dùng ảnh của người khác cho mục đích học tập: ghi rõ tác giả, nguồn; không cắt bỏ tên tác giả hay dùng để kinh doanh.",
      r"Vậy cần chọn ảnh được phép dùng và luôn ghi nguồn để tôn trọng quyền tác giả."])]),
  ]),
 ]),
CH(r"Chủ đề 4. Ứng dụng tin học: Phần mềm mô phỏng và trình bày thông tin", [
  r"Phần mềm mô phỏng: khái niệm, lợi ích, hạn chế; khai thác phần mềm mô phỏng trong học tập.",
  r"Trình bày thông tin trực quan bằng bảng, biểu đồ, sơ đồ, hình ảnh khi trao đổi và hợp tác.",
 ], [
 U(r"Bài 5. Tìm hiểu phần mềm mô phỏng", [
   r"<b>Mô phỏng</b> là dùng mô hình (thường là mô hình toán học chạy trên máy tính) để tái hiện một hiện tượng, quá trình hay hệ thống thực tế. <b>Phần mềm mô phỏng</b> là phần mềm thực hiện việc đó, cho phép thay đổi tham số và quan sát kết quả.",
   r"Ví dụ: mô phỏng thí nghiệm Vật lí, Hoá học (như bộ mô phỏng PhET), mô phỏng lái xe, buồng lái máy bay, dự báo thời tiết, mô phỏng giao thông, chuyển động của các hành tinh, sự lây lan dịch bệnh.",
   r"<b>Lợi ích</b>: an toàn (thí nghiệm nguy hiểm, độc hại), tiết kiệm chi phí, quan sát được hiện tượng quá nhanh, quá chậm, quá nhỏ hoặc quá lớn; lặp lại nhiều lần với tham số khác nhau; dự đoán kết quả trước khi làm thật.",
   r"<b>Hạn chế</b>: mô hình chỉ gần đúng với thực tế, kết quả phụ thuộc giả thiết và dữ liệu đầu vào; không thay thế hoàn toàn được trải nghiệm thật (ví dụ học lái xe vẫn phải tập trên đường).",
  ], S(360, 110, boxes([("Hiện tượng", "trong thực tế"), ("Mô hình", "quy luật, công thức"), ("Mô phỏng", "trên máy tính")], y=30), cap="Từ hiện tượng thực tế đến mô phỏng trên máy tính"),
  [(r"Nêu lợi ích của mô phỏng trong một tình huống", r"Xác định nếu làm thật thì gặp khó khăn gì (nguy hiểm, tốn kém, không quan sát được, mất nhiều thời gian) ⇒ mô phỏng khắc phục điều đó.",
    [(r"Vì sao phi công phải tập nhiều giờ trên buồng lái mô phỏng trước khi lái máy bay thật?", [
      r"Bay thật rất tốn kém nhiên liệu, chi phí vận hành.",
      r"Tình huống khẩn cấp (hỏng động cơ, thời tiết xấu) rất nguy hiểm nếu tập thật nhưng tập được an toàn trên mô phỏng.",
      r"Có thể lặp lại một tình huống nhiều lần đến khi thành thạo.",
      r"Vậy buồng lái mô phỏng giúp phi công luyện tập an toàn, tiết kiệm và hiệu quả."])]),
  ]),
 U(r"Bài 6. Thực hành: Khai thác phần mềm mô phỏng", [
   r"Các bước khai thác một phần mềm mô phỏng: (1) khởi động, chọn mô phỏng phù hợp; (2) tìm hiểu giao diện: vùng mô phỏng, các thanh trượt/nút thay đổi tham số, chỗ hiển thị số đo; (3) thay đổi từng tham số, quan sát; (4) ghi kết quả vào bảng, rút ra nhận xét, quy luật.",
   r"Nguyên tắc thí nghiệm ảo: mỗi lần chỉ thay đổi <b>một</b> tham số, giữ nguyên các tham số khác để thấy rõ ảnh hưởng của tham số đó.",
   r"Ví dụ mô phỏng mạch điện (định luật Ohm): thay đổi hiệu điện thế $U$ hoặc điện trở $R$ và đọc cường độ dòng điện $I$; kết quả tuân theo $I = \dfrac{U}{R}$.",
  ], S(360, 150, L(60, 30, 300, 30, "s"), L(300, 30, 300, 120, "s"), L(300, 120, 60, 120, "s"), L(60, 30, 60, 62, "s"), L(60, 88, 60, 120, "s"),
       L(44, 62, 76, 62, "s"), L(52, 70, 68, 70, "s"), L(44, 78, 76, 78, "s"), L(52, 86, 68, 86, "s"), T(20, 78, "U", "t it"),
       R(140, 20, 70, 20, "s f1"), T(175, 15, "R = 12 Ω", "t sm"),
       C(300, 75, 14, "s f2"), T(300, 80, "A", "t b"), T(280, 80, "I", "t it", "end"),
       T(180, 80, "U = 6 V  ⇒  I = 0,5 A", "t sm a"), T(180, 140, "Kéo thanh trượt U, R và đọc số chỉ ampe kế", "t sm"), cap="Mô phỏng mạch điện kiểm tra định luật Ohm"),
  [(r"Tiến hành thí nghiệm ảo và rút ra quy luật", r"Giữ một đại lượng không đổi, thay đổi đại lượng kia; lập bảng số liệu; nhận xét quan hệ (tỉ lệ thuận/nghịch).",
    [(r"Trên mô phỏng mạch điện, giữ $R = 12\,\Omega$ và lần lượt đặt $U = 3$ V, $6$ V, $12$ V. Dự đoán số chỉ ampe kế và nhận xét.", [
      r"$U = 3$ V: $I = \dfrac{3}{12} = 0{,}25$ A.",
      r"$U = 6$ V: $I = 0{,}5$ A; $U = 12$ V: $I = 1$ A.",
      r"$U$ tăng gấp đôi thì $I$ tăng gấp đôi.",
      r"Vậy khi $R$ không đổi, cường độ dòng điện tỉ lệ thuận với hiệu điện thế."])]),
  ]),
 U(r"Bài 7. Trình bày thông tin trong trao đổi và hợp tác", [
   r"Khi trao đổi, hợp tác (thuyết trình, báo cáo nhóm), thông tin nên được trình bày <b>trực quan</b>: dùng bảng, biểu đồ, sơ đồ, hình ảnh, video, infographic thay cho văn bản dài.",
   r"Chọn dạng phù hợp: <b>bảng</b> — so sánh nhiều đối tượng theo nhiều tiêu chí; <b>biểu đồ cột</b> — so sánh số liệu; <b>biểu đồ đường</b> — xu hướng theo thời gian; <b>biểu đồ tròn</b> — tỉ lệ các phần của tổng thể; <b>sơ đồ tư duy, sơ đồ khối</b> — quan hệ, quy trình; <b>hình ảnh</b> — minh hoạ trực tiếp.",
   r"Yêu cầu: chính xác, ngắn gọn, nhất quán (màu sắc, phông chữ), dễ đọc, có tiêu đề và chú thích; ghi nguồn số liệu, hình ảnh; tôn trọng bản quyền.",
   r"Công cụ: phần mềm trình chiếu, soạn thảo, bảng tính, phần mềm vẽ sơ đồ tư duy; các công cụ cộng tác trực tuyến cho phép nhiều người cùng chỉnh sửa.",
  ], S(360, 130, R(8, 10, 108, 90, "s", 6), R(126, 10, 108, 90, "s", 6), R(244, 10, 108, 90, "s", 6),
       *[R(20 + c * 28, 22 + r * 20, 28, 20, "s thin" + (" f1" if r == 0 else "")) for r in range(3) for c in range(3)],
       L(140, 88, 222, 88, "s"), R(148, 58, 16, 30, "s f1"), R(172, 38, 16, 50, "s f2"), R(196, 68, 16, 20, "s f1"),
       E(298, 55, 26, 12, "s f1"), L(272, 55, 256, 30, "s thin"), L(272, 55, 256, 82, "s thin"), L(324, 55, 340, 30, "s thin"), L(324, 55, 340, 82, "s thin"),
       C(256, 30, 5, "s f2"), C(256, 82, 5, "s f2"), C(340, 30, 5, "s f2"), C(340, 82, 5, "s f2"),
       T(62, 118, "Bảng: so sánh", "t sm"), T(180, 118, "Biểu đồ: số liệu", "t sm"), T(298, 118, "Sơ đồ: quan hệ", "t sm"), cap="Ba dạng trình bày thông tin trực quan thường dùng"),
  [(r"Chọn dạng trình bày phù hợp", r"Xác định bản chất thông tin: so sánh nhiều tiêu chí ⇒ bảng; số liệu ⇒ biểu đồ (thay đổi theo thời gian ⇒ đường, tỉ lệ ⇒ tròn); quan hệ, quy trình ⇒ sơ đồ.",
    [(r"Chọn dạng trình bày cho: (1) tỉ lệ học sinh lớp chọn các câu lạc bộ; (2) nhiệt độ trung bình 12 tháng; (3) các bước làm thí nghiệm.", [
      r"(1) Tỉ lệ các phần trong tổng thể ⇒ biểu đồ tròn.",
      r"(2) Số liệu thay đổi theo thời gian ⇒ biểu đồ đường.",
      r"(3) Trình tự các bước ⇒ sơ đồ khối (sơ đồ quy trình).",
      r"Vậy chọn lần lượt: biểu đồ tròn, biểu đồ đường, sơ đồ khối."])]),
  ]),
 U(r"Bài 8. Thực hành: Sử dụng công cụ trực quan trình bày thông tin", [
   r"<b>Sơ đồ tư duy</b>: chủ đề chính ở trung tâm, các nhánh chính là ý lớn, nhánh con là ý chi tiết; dùng từ khoá ngắn, màu sắc, biểu tượng. Có thể vẽ bằng phần mềm sơ đồ tư duy hoặc công cụ SmartArt/Shapes của phần mềm văn phòng.",
   r"<b>Infographic</b> kết hợp số liệu, biểu tượng, hình ảnh và chữ ngắn để truyền tải thông tin cô đọng. Bố cục rõ ràng, đọc từ trên xuống hoặc trái sang phải.",
   r"Quy trình thực hành theo nhóm: phân công tìm và đánh giá thông tin → chọn dạng trình bày → mỗi người làm một phần trên tệp chung (cộng tác trực tuyến) → góp ý, chỉnh sửa → trình bày trước lớp.",
  ], S(360, 140, E(180, 70, 56, 18, "s f1"), T(180, 75, "Tiết kiệm nước", "t b"),
       *[L(a, b, c, d, "s") + R(x, y, 110, 24, "s f2" if i % 2 else "s", 10) + T(x + 55, y + 16, t, "t sm") for i, (a, b, c, d, x, y, t) in enumerate([(140, 57, 115, 30, 5, 10, "Vì sao cần?"), (140, 83, 115, 110, 5, 106, "Thực trạng"), (220, 57, 245, 30, 245, 10, "Ở gia đình"), (220, 83, 245, 110, 245, 106, "Ở trường học")])],
       cap="Sơ đồ tư duy: chủ đề ở giữa, các nhánh ý chính"),
  [(r"Lập sơ đồ tư duy cho một chủ đề", r"Viết chủ đề ở trung tâm → xác định 3–5 ý chính thành nhánh cấp 1 → thêm ý chi tiết ở nhánh cấp 2 → dùng từ khoá, màu, hình minh hoạ.",
    [(r"Lập sơ đồ tư duy cho chủ đề \"An toàn trên Internet\".", [
      r"Trung tâm: An toàn trên Internet.",
      r"Nhánh 1 – Mật khẩu: dài, khó đoán, không dùng chung.",
      r"Nhánh 2 – Thông tin cá nhân: không chia sẻ địa chỉ, số điện thoại.",
      r"Nhánh 3 – Lừa đảo: không bấm đường link lạ, không cung cấp mã OTP.",
      r"Nhánh 4 – Ứng xử: lịch sự, không bắt nạt, báo người lớn khi gặp nguy hiểm.",
      r"Vậy sơ đồ gồm 1 chủ đề trung tâm và 4 nhánh ý chính, mỗi nhánh có từ khoá chi tiết."])]),
  ]),
 ]),
CH(r"Chủ đề 4 (lựa chọn a). Bảng tính điện tử nâng cao: quản lí tài chính gia đình", [
  r"Xác thực dữ liệu (Data Validation) để hạn chế nhập sai.",
  r"Các hàm COUNTIF, SUMIF, IF; hoàn thiện bảng tính quản lí thu chi.",
 ], [
 U(r"Bài 9a. Sử dụng công cụ xác thực dữ liệu", [
   r"<b>Xác thực dữ liệu</b> là đặt điều kiện cho dữ liệu được nhập vào một vùng ô; nếu dữ liệu không thoả điều kiện, bảng tính báo lỗi hoặc cảnh báo. Lệnh: chọn vùng ô → <b>Data → Data Validation</b>.",
   r"Thẻ <b>Settings</b>, mục Allow: <i>Whole number</i> (số nguyên), <i>Decimal</i> (số thập phân), <i>List</i> (danh sách chọn, ví dụ \"Thu,Chi\"), <i>Date</i> (ngày), <i>Text length</i> (độ dài văn bản); mục Data: between (trong khoảng), greater than (lớn hơn)…",
   r"Thẻ <b>Input Message</b>: lời nhắc khi chọn ô. Thẻ <b>Error Alert</b>: thông báo khi nhập sai, kiểu <i>Stop</i> (không cho nhập), <i>Warning</i> (cảnh báo, vẫn cho chọn nhập), <i>Information</i> (chỉ thông báo).",
   r"Lưu ý: xác thực dữ liệu chỉ kiểm tra khi <b>gõ</b> dữ liệu mới; dữ liệu đã có sẵn hoặc được dán vào có thể không bị kiểm tra. Dùng <i>Clear All</i> để bỏ xác thực.",
  ], S(360, 140, R(10, 8, 230, 124, "s", 8), R(10, 8, 230, 22, "s f1", 8), T(125, 23, "Data Validation", "t b"),
       T(22, 50, "Allow:  List", "t sm", "start"), T(22, 72, "Source:  Thu,Chi", "t sm", "start"), T(22, 94, "Error Alert:  Stop", "t sm", "start"), R(150, 104, 76, 20, "s f2", 6), T(188, 118, "OK", "t sm"),
       R(256, 40, 90, 24, "s thin"), T(301, 56, "Chi  ▼", "t sm"), R(256, 64, 90, 22, "s thin f1"), T(301, 79, "Thu", "t sm"), R(256, 86, 90, 22, "s thin f1"), T(301, 101, "Chi", "t sm"), T(301, 128, "danh sách chọn", "t sm"), cap="Xác thực dữ liệu kiểu danh sách: ô chỉ nhận Thu hoặc Chi"),
  [(r"Thiết lập xác thực dữ liệu cho một vùng ô", r"Xác định kiểu dữ liệu hợp lệ (Allow) và điều kiện (Data, Minimum, Maximum hoặc Source) → đặt thông báo lỗi phù hợp.",
    [(r"Cột C (C2:C50) ghi số tiền (nghìn đồng), phải là số nguyên từ 0 đến 100000. Thiết lập thế nào?", [
      r"Chọn vùng C2:C50, vào Data → Data Validation.",
      r"Thẻ Settings: Allow = Whole number; Data = between; Minimum = 0; Maximum = 100000.",
      r"Thẻ Error Alert: Style = Stop; Message: \"Số tiền phải là số nguyên từ 0 đến 100000\".",
      r"Vậy nhập 120000 hoặc -5 hoặc 2,5 vào vùng C2:C50 sẽ bị từ chối."])]),
  ]),
 U(r"Bài 10a. Sử dụng hàm COUNTIF", [
   r"<b>Cú pháp</b>: $\mathrm{=COUNTIF(range,\ criteria)}$ — đếm số ô trong vùng <i>range</i> thoả điều kiện <i>criteria</i>.",
   r"Điều kiện có thể là: giá trị cụ thể (\"Chi\", 10), so sánh trong ngoặc kép (\"&gt;5000\", \"&lt;&gt;Thu\"), hoặc ghép với địa chỉ ô: \"&gt;\"&amp;E1. Chữ hoa, chữ thường không phân biệt.",
   r"Ví dụ: =COUNTIF(B2:B5,\"Chi\") đếm số khoản chi; =COUNTIF(C2:C5,\"&gt;=1000\") đếm số khoản từ 1000 trở lên.",
   r"Lưu ý hay nhầm: điều kiện là văn bản hoặc có phép so sánh phải đặt trong dấu ngoặc kép; khi sao chép công thức cần dùng địa chỉ tuyệt đối cho vùng dữ liệu, ví dụ " + ad("$B$2:$B$50") + ".",
  ], S(360, 192, sheet(DATA, ["=COUNTIF(B2:B5,\"Chi\")  → 2", "=COUNTIF(C2:C5,\"&gt;=3000\")  → 3"]), cap="Hàm COUNTIF đếm các ô thoả điều kiện (số tiền: nghìn đồng)"),
  [(r"Viết và tính hàm COUNTIF", r"Xác định vùng cần kiểm tra điều kiện → viết điều kiện → đếm các ô thoả.",
    [(r"Với bảng trong hình, tính =COUNTIF(C2:C5,\"&gt;=3000\") và =COUNTIF(B2:B5,\"Thu\").", [
      r"Vùng C2:C5 gồm 12000; 800; 4500; 3000. Các giá trị $\ge 3000$: 12000; 4500; 3000 ⇒ 3 ô.",
      r"Vùng B2:B5 gồm Thu, Chi, Chi, Thu ⇒ có 2 ô \"Thu\".",
      r"Vậy hai công thức cho kết quả lần lượt là 3 và 2."])]),
  ]),
 U(r"Bài 11a. Sử dụng hàm SUMIF", [
   r"<b>Cú pháp</b>: $\mathrm{=SUMIF(range,\ criteria,\ [sum\_range])}$ — tính tổng các ô trong <i>sum_range</i> ứng với những ô trong <i>range</i> thoả điều kiện <i>criteria</i>.",
   r"Nếu bỏ qua <i>sum_range</i> thì tính tổng chính các ô trong <i>range</i> thoả điều kiện. Ví dụ: =SUMIF(C2:C5,\"&gt;1000\") cộng các khoản lớn hơn 1000.",
   r"<i>range</i> và <i>sum_range</i> phải có cùng kích thước và tương ứng từng hàng. Ví dụ =SUMIF(B2:B5,\"Thu\",C2:C5): xét cột Loại, hàng nào là \"Thu\" thì cộng số tiền ở cột C của hàng đó.",
   r"Ứng dụng: tổng thu, tổng chi, tổng chi theo từng khoản trong bảng quản lí tài chính; số dư = tổng thu − tổng chi.",
  ], S(360, 192, sheet(DATA, ["=SUMIF(B2:B5,\"Thu\",C2:C5)  → 15000", "=SUMIF(B2:B5,\"Chi\",C2:C5)  → 5300"]), cap="Hàm SUMIF tính tổng thu và tổng chi"),
  [(r"Tính tổng có điều kiện", r"Tìm các hàng có ô trong <i>range</i> thoả điều kiện → cộng các giá trị tương ứng trong <i>sum_range</i>.",
    [(r"Với bảng trong hình, tính tổng thu, tổng chi và số dư.", [
      r"Tổng thu = SUMIF(B2:B5,\"Thu\",C2:C5) $= 12000 + 3000 = 15000$.",
      r"Tổng chi = SUMIF(B2:B5,\"Chi\",C2:C5) $= 800 + 4500 = 5300$.",
      r"Số dư $= 15000 - 5300 = 9700$.",
      r"Vậy tổng thu 15000, tổng chi 5300, số dư 9700 nghìn đồng."])]),
   (r"Phân biệt COUNTIF và SUMIF", r"Hỏi \"bao nhiêu khoản/lần\" ⇒ COUNTIF (đếm); hỏi \"tổng bao nhiêu tiền\" ⇒ SUMIF (cộng).",
    [(r"Cần biết: (1) có bao nhiêu khoản chi; (2) tổng tiền các khoản chi. Viết công thức.", [
      r"(1) Đếm ⇒ =COUNTIF(B2:B5,\"Chi\") cho 2.",
      r"(2) Cộng ⇒ =SUMIF(B2:B5,\"Chi\",C2:C5) cho 5300.",
      r"Vậy (1) dùng COUNTIF, (2) dùng SUMIF."])]),
  ]),
 U(r"Bài 12a. Sử dụng hàm IF", [
   r"<b>Cú pháp</b>: $\mathrm{=IF(logical\_test,\ value\_if\_true,\ value\_if\_false)}$ — nếu biểu thức logic đúng thì trả về giá trị thứ hai, sai thì trả về giá trị thứ ba.",
   r"Biểu thức logic dùng các phép so sánh: =, &gt;, &lt;, &gt;=, &lt;=, &lt;&gt;. Giá trị trả về là văn bản thì đặt trong ngoặc kép. Ví dụ: =IF(C2&gt;=5000,\"Lớn\",\"Nhỏ\").",
   r"<b>IF lồng nhau</b> khi có nhiều hơn hai trường hợp: =IF(D2&gt;=8,\"Tốt\",IF(D2&gt;=6.5,\"Khá\",IF(D2&gt;=5,\"Đạt\",\"Chưa đạt\"))). Xét điều kiện từ mức cao xuống thấp.",
   r"IF có thể kết hợp với hàm khác: =IF(SUMIF(...)&gt;10000,\"Vượt mức\",\"Trong mức\") để cảnh báo chi tiêu vượt kế hoạch.",
  ], S(360, 130, P([(180, 8), (262, 38), (180, 68), (98, 38)], "s f2"), T(180, 43, "C2 &gt;= 5000 ?", "t sm"),
       R(20, 90, 110, 26, "s", 6), T(75, 108, "\"Lớn\"", "t sm"), R(230, 90, 110, 26, "s", 6), T(285, 108, "\"Nhỏ\"", "t sm"),
       Ar(98, 38, 75, 90), Ar(262, 38, 285, 90), T(62, 60, "Đúng", "t sm a"), T(300, 60, "Sai", "t sm a"), cap="Hàm IF: =IF(C2>=5000,\"Lớn\",\"Nhỏ\")"),
  [(r"Tính kết quả hàm IF", r"Thay giá trị ô vào biểu thức logic, xác định đúng/sai rồi lấy giá trị tương ứng; với IF lồng nhau, xét lần lượt từ ngoài vào trong.",
    [(r"Ô D2 chứa điểm trung bình. Công thức =IF(D2&gt;=8,\"Tốt\",IF(D2&gt;=6.5,\"Khá\",IF(D2&gt;=5,\"Đạt\",\"Chưa đạt\"))) cho kết quả gì khi D2 = 7,2 và D2 = 4,8?", [
      r"D2 = 7,2: $7{,}2 \ge 8$ sai; $7{,}2 \ge 6{,}5$ đúng ⇒ \"Khá\".",
      r"D2 = 4,8: $4{,}8 \ge 8$ sai; $4{,}8 \ge 6{,}5$ sai; $4{,}8 \ge 5$ sai ⇒ \"Chưa đạt\".",
      r"Vậy kết quả lần lượt là \"Khá\" và \"Chưa đạt\"."])]),
   (r"Viết công thức IF theo yêu cầu", r"Xác định điều kiện, giá trị khi đúng, giá trị khi sai; nếu có $n$ trường hợp thì cần $n - 1$ hàm IF lồng nhau.",
    [(r"Ô E2 là tổng chi tháng, kế hoạch tối đa 8000. Viết công thức ở F2 hiện \"Vượt kế hoạch\" nếu chi lớn hơn 8000, ngược lại hiện \"Hợp lí\".", [
      r"Điều kiện: E2&gt;8000.",
      r"Đúng ⇒ \"Vượt kế hoạch\"; sai ⇒ \"Hợp lí\".",
      r"Vậy F2: =IF(E2&gt;8000,\"Vượt kế hoạch\",\"Hợp lí\")."])]),
  ]),
 U(r"Bài 13a. Hoàn thiện bảng tính quản lí tài chính gia đình", [
   r"Bảng tính quản lí tài chính gia đình thường gồm: trang <b>Thu chi</b> (ngày, khoản, loại, số tiền), trang <b>Tổng hợp</b> (tổng thu, tổng chi theo từng khoản, số dư) và <b>biểu đồ</b>.",
   r"Kết hợp các công cụ đã học: xác thực dữ liệu (cột Loại chỉ nhận Thu/Chi, số tiền ≥ 0), SUMIF tính tổng theo khoản, COUNTIF đếm số lần chi, IF cảnh báo khi chi vượt kế hoạch; dùng địa chỉ tuyệt đối khi sao chép công thức. Có thể tham chiếu sang trang khác, ví dụ ThuChi!B2:B100.",
   r"Biểu đồ: biểu đồ cột so sánh chi tiêu các khoản, biểu đồ tròn thể hiện tỉ lệ các khoản chi trong tổng chi. Cuối cùng định dạng bảng (đơn vị, viền, màu tiêu đề) và lưu tệp.",
  ], S(360, 160, bars(40, 128, 300, 96, [4500, 1200, 1500, 800], ["Ăn uống", "Điện nước", "Học tập", "Khác"]), T(340, 16, "đơn vị: nghìn đồng", "t sm", "end"), cap="Biểu đồ cột chi tiêu theo khoản trong một tháng"),
  [(r"Lập bảng tổng hợp chi theo khoản", r"Liệt kê các khoản ở một cột; dùng SUMIF với vùng điều kiện là cột Khoản (địa chỉ tuyệt đối) và điều kiện là ô chứa tên khoản; tính tỉ lệ = chi khoản / tổng chi.",
    [(r"Trang ThuChi có cột B (Khoản) và cột D (Số tiền), dữ liệu ở hàng 2 đến 100. Ở trang Tổng hợp, ô A2 ghi \"Ăn uống\". Viết công thức B2 tính tổng chi cho Ăn uống sao cho sao chép xuống B3, B4 vẫn đúng. Nếu kết quả các khoản là 4500; 1200; 1500; 800 thì khoản Ăn uống chiếm bao nhiêu phần trăm?", [
      r"Công thức B2: " + ad("=SUMIF(ThuChi!$B$2:$B$100,A2,ThuChi!$D$2:$D$100)") + r"; vùng dữ liệu tuyệt đối, A2 tương đối nên sao chép xuống tự đổi thành A3, A4.",
      r"Tổng chi $= 4500 + 1200 + 1500 + 800 = 8000$.",
      r"Tỉ lệ Ăn uống $= \dfrac{4500}{8000} \cdot 100\% = 56{,}25\%$.",
      r"Vậy khoản Ăn uống chiếm khoảng 56,25% tổng chi."])]),
  ]),
 ]),
CH(r"Chủ đề 4 (lựa chọn b). Phần mềm làm video", [
  r"Dành cho học sinh chọn nhánh b (thay cho bảng tính nâng cao): làm quen phần mềm làm video, dựng một video ngắn.",
 ], [
 U(r"Bài 9b – 13b. Tạo và chỉnh sửa video", [
   r"Quy trình làm video: lên <b>ý tưởng, kịch bản</b> (nội dung từng cảnh, lời dẫn) → chuẩn bị <b>tư liệu</b> (ảnh, đoạn phim, âm thanh có bản quyền phù hợp) → <b>dựng</b> trên phần mềm → xem lại, chỉnh sửa → <b>xuất</b> tệp video (thường là .mp4).",
   r"Giao diện phần mềm làm video thường có: thư viện tư liệu, cửa sổ xem trước và <b>dòng thời gian (timeline)</b> gồm các rãnh: video/ảnh, chữ (tiêu đề, phụ đề), âm thanh (nhạc nền, lời thuyết minh).",
   r"Các thao tác chính: cắt, tách, ghép đoạn phim; sắp xếp thứ tự cảnh; thêm hiệu ứng chuyển cảnh; chèn chữ, phụ đề; chèn và điều chỉnh âm lượng nhạc nền; điều chỉnh thời lượng ảnh.",
   r"Lưu ý: tôn trọng bản quyền âm nhạc, hình ảnh; không quay, đăng hình ảnh người khác khi chưa được đồng ý; dự án (project) khác tệp video xuất ra — muốn sửa tiếp phải mở tệp dự án.",
  ], S(360, 130, T(10, 30, "Video", "t sm", "start"), T(10, 66, "Chữ", "t sm", "start"), T(10, 102, "Âm thanh", "t sm", "start"),
       R(70, 16, 90, 22, "s f1", 4), T(115, 31, "Cảnh 1", "t sm"), R(160, 16, 80, 22, "s f2", 4), T(200, 31, "Cảnh 2", "t sm"), R(240, 16, 100, 22, "s f1", 4), T(290, 31, "Cảnh 3", "t sm"),
       R(70, 52, 90, 22, "s", 4), T(115, 67, "Tiêu đề", "t sm"), R(240, 52, 80, 22, "s", 4), T(280, 67, "Phụ đề", "t sm"),
       R(70, 88, 270, 22, "s f2", 4), T(150, 103, "Nhạc nền", "t sm"), L(232, 8, 232, 118, "s a"), T(232, 126, "vị trí phát", "t sm a"), cap="Dòng thời gian của phần mềm làm video"),
  [(r"Lập kịch bản và tính thời lượng video", r"Chia nội dung thành các cảnh, ghi thời lượng từng cảnh và thời gian chuyển cảnh; tổng thời lượng = tổng các cảnh (chuyển cảnh chồng lên hai cảnh thì trừ đi phần chồng).",
    [(r"Video giới thiệu trường gồm 6 ảnh, mỗi ảnh hiện 5 giây, cộng một đoạn phim 40 giây. Có 6 hiệu ứng chuyển cảnh, mỗi hiệu ứng chồng 1 giây lên hai cảnh liền kề. Video dài bao nhiêu?", [
      r"Thời lượng các cảnh: $6 \times 5 + 40 = 70$ giây.",
      r"Mỗi chuyển cảnh chồng làm giảm 1 giây: $70 - 6 = 64$ giây.",
      r"Vậy video dài 64 giây (khoảng 1 phút 4 giây)."])]),
  ]),
 ]),
CH(r"Chủ đề 5. Giải quyết vấn đề với sự trợ giúp của máy tính", [
  r"Quy trình giải quyết vấn đề; giải bài toán bằng máy tính: xác định bài toán, thiết kế thuật toán, viết chương trình, kiểm thử.",
  r"Chia bài toán thành bài toán nhỏ; dùng chương trình con (khối lệnh tự định nghĩa) trong Scratch.",
 ], [
 U(r"Bài 14. Giải quyết vấn đề", [
   r"<b>Quy trình giải quyết vấn đề</b> gồm 4 bước: (1) <b>xác định vấn đề</b> (hiểu rõ cần giải quyết gì, điều kiện, dữ liệu đã có); (2) <b>tìm và lựa chọn giải pháp</b> (đề xuất nhiều cách, so sánh, chọn cách tốt nhất); (3) <b>thực hiện giải pháp</b>; (4) <b>đánh giá kết quả</b>, điều chỉnh nếu chưa đạt.",
   r"Khi giải quyết vấn đề bằng máy tính, các bước tương ứng: xác định bài toán (đầu vào, đầu ra) → thiết kế thuật toán → viết chương trình → chạy thử, kiểm thử và sửa lỗi.",
   r"Máy tính hỗ trợ ở nhiều bước: tìm kiếm thông tin, tính toán, mô phỏng thử giải pháp, trình bày kết quả. Tuy nhiên con người vẫn là người xác định vấn đề và đánh giá giải pháp.",
  ], S(360, 150, flow([("r", "1. Xác định vấn đề"), ("r", "2. Tìm, chọn giải pháp"), ("r", "3. Thực hiện giải pháp"), ("r", "4. Đánh giá, điều chỉnh")], y0=6, w=180, x=90), L(270, 126, 310, 126, "s d"), L(310, 126, 310, 18, "s d"), Ar(310, 18, 272, 18, "s d"), cap="Quy trình bốn bước giải quyết vấn đề"),
  [(r"Áp dụng quy trình giải quyết vấn đề", r"Trình bày lần lượt 4 bước cho tình huống cụ thể; nêu rõ tiêu chí đánh giá ở bước 4.",
    [(r"Lớp em thường xuyên quên nộp bài tập đúng hạn. Hãy giải quyết vấn đề này theo quy trình 4 bước.", [
      r"Xác định vấn đề: nhiều bạn quên hạn nộp do không có nơi ghi hạn chung.",
      r"Giải pháp: (a) ghi lên bảng lớp; (b) tạo lịch chung trực tuyến có nhắc hạn tự động. Chọn (b) vì nhắc được cả khi ở nhà.",
      r"Thực hiện: lớp trưởng tạo lịch, nhập hạn nộp các môn, chia sẻ cho cả lớp.",
      r"Đánh giá: sau 1 tháng, so sánh số lượt nộp muộn trước và sau; nếu chưa giảm thì điều chỉnh (thêm nhắc trước 1 ngày).",
      r"Vậy áp dụng đủ 4 bước giúp giải quyết vấn đề có hệ thống và đánh giá được hiệu quả."])]),
  ]),
 U(r"Bài 15. Bài toán tin học", [
   r"<b>Bài toán tin học</b> là bài toán có thể giải bằng máy tính; được xác định bởi <b>đầu vào</b> (Input — dữ liệu cho trước) và <b>đầu ra</b> (Output — kết quả cần tìm).",
   r"Giải bài toán bằng máy tính: xác định bài toán → tìm thuật toán (mô tả bằng các bước hoặc sơ đồ khối) → viết chương trình → kiểm thử với nhiều bộ dữ liệu (cả trường hợp đặc biệt) → sửa lỗi.",
   r"<b>Chia bài toán thành bài toán nhỏ</b> (thiết kế từ trên xuống, phân rã): bài toán phức tạp được chia thành các bài toán con đơn giản hơn, giải riêng từng bài rồi ghép lại. Lợi ích: dễ hiểu, dễ kiểm tra, dễ chia việc trong nhóm, tái sử dụng được.",
  ], S(360, 124, tree("Vẽ ngôi nhà", [("Vẽ thân", "hình vuông"), ("Vẽ mái", "tam giác"), ("Vẽ cửa", "hình chữ nhật")]), cap="Chia bài toán vẽ ngôi nhà thành các bài toán con"),
  [(r"Xác định đầu vào, đầu ra của bài toán", r"Đầu vào: những gì đã biết, cần cung cấp cho máy; đầu ra: những gì cần tìm, máy phải trả lại.",
    [(r"Xác định Input, Output của bài toán: tính điểm trung bình môn của một học sinh từ điểm thường xuyên, giữa kì, cuối kì.", [
      r"Input: các điểm đánh giá thường xuyên, điểm giữa kì, điểm cuối kì.",
      r"Output: điểm trung bình môn (tính theo hệ số quy định).",
      r"Vậy Input là các đầu điểm, Output là điểm trung bình môn."])]),
   (r"Phân rã bài toán", r"Hỏi \"để làm việc này cần làm những việc nhỏ nào?\"; lặp lại đến khi mỗi việc đủ đơn giản để viết trực tiếp thành lệnh.",
    [(r"Phân rã bài toán: \"Quản lí điểm của lớp và xếp loại học sinh\".", [
      r"Bài toán con 1: nhập điểm của từng học sinh.",
      r"Bài toán con 2: tính điểm trung bình của từng học sinh.",
      r"Bài toán con 3: xếp loại dựa trên điểm trung bình.",
      r"Bài toán con 4: thống kê, in danh sách kết quả.",
      r"Vậy bài toán được chia thành 4 bài toán con, giải lần lượt rồi ghép lại."])]),
  ]),
 U(r"Bài 16. Thực hành: Lập chương trình máy tính", [
   r"Trong Scratch, có thể tạo <b>khối lệnh tự định nghĩa</b> (Khối của tôi → Tạo một khối) — đây là <b>chương trình con</b> giải một bài toán con; khối có thể có tham số (ví dụ độ dài cạnh). Khi cần, chỉ việc gọi tên khối.",
   r"<b>Biến</b> dùng để lưu giá trị thay đổi trong khi chạy (điểm số, tổng, số lần lặp). Các cấu trúc điều khiển: tuần tự, rẽ nhánh (nếu… thì… nếu không thì), lặp (lặp lại n lần, lặp đến khi, liên tục).",
   r"<b>Kiểm thử và gỡ lỗi</b>: chạy chương trình với nhiều bộ dữ liệu, so sánh với kết quả mong đợi; nếu sai, chạy từng phần, theo dõi giá trị biến để tìm và sửa lỗi.",
  ], S(360, 150, R(10, 10, 160, 24, "s f1", 10), T(90, 27, "định nghĩa hình vuông (a)", "t sm"), R(20, 38, 150, 22, "s f2", 4), T(95, 53, "lặp lại 4 lần", "t sm"), R(34, 62, 136, 22, "s", 4), T(102, 77, "di chuyển (a) bước", "t sm"), R(34, 86, 136, 22, "s", 4), T(102, 101, "xoay phải 90 độ", "t sm"),
       R(195, 10, 155, 24, "s f1", 10), T(272, 27, "khi bấm lá cờ xanh", "t sm"), R(205, 38, 145, 22, "s", 4), T(277, 53, "hình vuông (50)", "t sm"), R(205, 62, 145, 22, "s", 4), T(277, 77, "hình vuông (100)", "t sm"),
       T(90, 132, "chương trình con", "t sm a"), T(272, 132, "chương trình chính gọi 2 lần", "t sm a"), cap="Khối tự định nghĩa (chương trình con) có tham số a trong Scratch"),
  [(r"Đọc hiểu chương trình có chương trình con", r"Đọc khối định nghĩa để biết chương trình con làm gì; thay tham số khi gọi; thực hiện chương trình chính theo thứ tự.",
    [(r"Với chương trình trong hình, nhân vật vẽ những hình gì? Tổng quãng đường bút vẽ đi là bao nhiêu bước?", [
      r"Khối \"hình vuông (a)\" lặp 4 lần: đi a bước, xoay $90^\circ$ ⇒ vẽ hình vuông cạnh a.",
      r"Gọi hình vuông (50) và hình vuông (100) ⇒ hai hình vuông cạnh 50 và 100 chung một đỉnh.",
      r"Quãng đường: $4 \times 50 + 4 \times 100 = 600$ bước.",
      r"Vậy nhân vật vẽ hai hình vuông cạnh 50 và 100, đi tổng cộng 600 bước."])]),
   (r"Kiểm thử chương trình", r"Chọn bộ dữ liệu thử gồm trường hợp thường, trường hợp biên và trường hợp đặc biệt; tính trước kết quả đúng để so sánh.",
    [(r"Chương trình nhập điểm $d$ và in \"Đạt\" nếu $d > 5$, ngược lại in \"Chưa đạt\". Đề bài yêu cầu điểm từ 5 trở lên là Đạt. Hãy kiểm thử và sửa.", [
      r"Thử $d = 7$: in \"Đạt\" — đúng; thử $d = 3$: in \"Chưa đạt\" — đúng.",
      r"Thử trường hợp biên $d = 5$: chương trình in \"Chưa đạt\" nhưng yêu cầu là \"Đạt\" ⇒ lỗi.",
      r"Sửa điều kiện thành $d \ge 5$ (trong Scratch: \"không phải d &lt; 5\" hoặc \"d &gt; 5 hoặc d = 5\").",
      r"Vậy nhờ thử trường hợp biên $d = 5$ mà phát hiện và sửa được lỗi điều kiện."])]),
  ]),
 ]),
CH(r"Chủ đề 6. Hướng nghiệp với tin học", [
  r"Các nhóm nghề trong lĩnh vực tin học và ứng dụng tin học trong các nghề khác.",
  r"Bình đẳng giới trong lĩnh vực tin học; chuẩn bị năng lực cho nghề nghiệp tương lai.",
 ], [
 U(r"Bài 17 (phần 1). Các nghề trong lĩnh vực tin học", [
   r"Nhóm nghề <b>phát triển phần mềm</b>: lập trình viên, kĩ sư phần mềm, kiểm thử phần mềm, thiết kế giao diện người dùng.",
   r"Nhóm nghề <b>hạ tầng, mạng và an toàn thông tin</b>: quản trị mạng, quản trị hệ thống, chuyên gia an ninh mạng; nhóm <b>dữ liệu và trí tuệ nhân tạo</b>: quản trị cơ sở dữ liệu, nhà khoa học dữ liệu, kĩ sư học máy; ngoài ra có thiết kế đồ hoạ, phát triển trò chơi, sửa chữa bảo trì máy tính.",
   r"Yêu cầu chung: kiến thức tin học và toán, tư duy logic, khả năng tự học (công nghệ thay đổi nhanh), tiếng Anh, làm việc nhóm, trung thực và có trách nhiệm (đặc biệt khi xử lí dữ liệu của người khác).",
   r"Đào tạo: các ngành Khoa học máy tính, Kĩ thuật phần mềm, Hệ thống thông tin, Mạng máy tính, An toàn thông tin, Khoa học dữ liệu… ở đại học, cao đẳng, trường nghề.",
  ], S(360, 124, tree("Nghề tin học", [("Phần mềm", "lập trình viên"), ("An ninh mạng", "quản trị mạng"), ("Dữ liệu, AI", "khoa học dữ liệu")]), cap="Một số nhóm nghề trong lĩnh vực tin học"),
  [(r"Ghép nghề với công việc đặc trưng", r"Xác định công việc chính: viết/kiểm tra phần mềm, vận hành mạng, bảo vệ hệ thống, phân tích dữ liệu, thiết kế hình ảnh… rồi ghép với nghề tương ứng.",
    [(r"Ghép nghề với công việc: (1) quản trị mạng; (2) kiểm thử phần mềm; (3) nhà khoa học dữ liệu. Công việc: (a) phân tích dữ liệu bán hàng để dự báo nhu cầu; (b) cài đặt, giám sát router, máy chủ của công ty; (c) tìm lỗi của ứng dụng trước khi phát hành.", [
      r"(1) Quản trị mạng vận hành thiết bị mạng, máy chủ ⇒ (b).",
      r"(2) Kiểm thử phần mềm tìm lỗi ứng dụng ⇒ (c).",
      r"(3) Nhà khoa học dữ liệu phân tích, dự báo từ dữ liệu ⇒ (a).",
      r"Vậy ghép: 1 – b, 2 – c, 3 – a."])]),
  ]),
 U(r"Bài 17 (phần 2). Tin học trong các ngành nghề khác và bình đẳng giới", [
   r"Hầu hết các nghề hiện nay đều <b>ứng dụng tin học</b>: kế toán dùng phần mềm kế toán, bảng tính; bác sĩ dùng hồ sơ bệnh án điện tử, thiết bị chẩn đoán hình ảnh; kiến trúc sư dùng phần mềm thiết kế; nông dân dùng cảm biến, ứng dụng quản lí tưới tiêu; giáo viên dùng học liệu số.",
   r"Vì vậy, dù chọn nghề gì, học sinh cũng cần năng lực số: sử dụng phần mềm phổ biến, khai thác thông tin, giao tiếp hợp tác trên mạng, an toàn thông tin.",
   r"<b>Bình đẳng giới</b>: nghề tin học phù hợp với cả nam và nữ; năng lực không phụ thuộc giới tính. Định kiến \"con gái không hợp với công nghệ\" là sai và cần loại bỏ; mọi người đều có cơ hội học tập, làm việc và thăng tiến như nhau. Ada Lovelace (thế kỉ XIX) được xem là người viết chương trình máy tính đầu tiên.",
  ], S(360, 110, boxes([("Nghề nghiệp", "mọi lĩnh vực"), ("Năng lực số", "cần cho tất cả"), ("Bình đẳng", "nam và nữ")], y=30), cap="Tin học cần cho mọi nghề và cho mọi người"),
  [(r"Phân tích vai trò của tin học trong một nghề", r"Nêu công việc của nghề → phần mềm, thiết bị số được dùng → lợi ích → kĩ năng tin học người làm nghề cần có.",
    [(r"Phân tích vai trò của tin học trong nghề bán hàng trực tuyến.", [
      r"Công việc: giới thiệu sản phẩm, nhận đơn, giao hàng, chăm sóc khách hàng.",
      r"Công cụ: sàn thương mại điện tử, mạng xã hội, bảng tính quản lí đơn hàng, phần mềm chỉnh ảnh, làm video.",
      r"Lợi ích: tiếp cận nhiều khách hàng, quản lí đơn nhanh, theo dõi doanh thu.",
      r"Kĩ năng cần: dùng bảng tính (SUMIF, COUNTIF), trình bày thông tin trực quan, bảo vệ dữ liệu khách hàng.",
      r"Vậy tin học là công cụ không thể thiếu, quyết định hiệu quả của nghề bán hàng trực tuyến."])]),
  ]),
 ]),
]

G = {"9": G9}
