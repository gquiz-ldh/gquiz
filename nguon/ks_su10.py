# Sổ tay Lịch sử 10 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Lịch sử"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def boxes(items, W=400, y=30, h=46, gap=14, cls=("s f1", "s f2")):
    """Hàng hộp nối bằng mũi tên, tự chia đều theo bề rộng W: items là list (tiêu đề, dòng phụ)."""
    n = len(items); w = (W - 20 - gap * (n - 1)) / n; x = 10; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, W=400, y0=10, rw=170):
    """Sơ đồ cây 1 gốc – nhiều nhánh, mỗi nhánh (tiêu đề, dòng phụ 1, dòng phụ 2)."""
    n = len(kids); cx0 = W / 2; out = R(cx0 - rw / 2, y0, rw, 30, "s f1", 8) + T(cx0, y0 + 20, root, "t b")
    step = (W - 10) / n; w = step - 8
    for i, kid in enumerate(kids):
        a, b = kid[0], kid[1]; c = kid[2] if len(kid) > 2 else ""
        cx = 5 + step * i + step / 2; hh = 62 if c else 46
        out += L(cx0, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, hh, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "") + (T(cx, y0 + 109, c, "t sm") if c else "")
    return out

def tl(ev, W=420, y=56):
    """Trục thời gian: ev là list (năm, dòng 1, dòng 2)."""
    n = len(ev); step = (W - 30) / n; out = Ar(8, y, W - 8, y, "s")
    for i, e in enumerate(ev):
        x = 12 + step * (i + 0.5)
        out += C(x, y, 5, "s f1") + T(x, y - 14, e[0], "t b") + T(x, y + 24, e[1], "t sm") + (T(x, y + 40, e[2], "t sm") if len(e) > 2 else "")
    return out

def two(a, a2, a3, b, b2, b3, W=400):
    w = W / 2 - 25
    return (R(10, 14, w, 78, "s f1", 8) + T(10 + w / 2, 38, a, "t b") + T(10 + w / 2, 60, a2, "t sm") + T(10 + w / 2, 78, a3, "t sm")
            + R(W - 10 - w, 14, w, 78, "s f2", 8) + T(W - 10 - w / 2, 38, b, "t b") + T(W - 10 - w / 2, 60, b2, "t sm") + T(W - 10 - w / 2, 78, b3, "t sm")
            + Ar(10 + w + 4, 53, W - 14 - w, 53, "s a"))

G10 = [
# ===================== CHỦ ĐỀ 1 =====================
CH(r"Chủ đề 1. Lịch sử và Sử học", [
  r"Phân biệt <b>hiện thực lịch sử</b> (quá khứ khách quan) với <b>nhận thức lịch sử</b> (hiểu biết của con người về quá khứ).",
  r"Sử học: khái niệm, đối tượng, chức năng, nhiệm vụ, nguyên tắc (khách quan, trung thực, tiến bộ); các nguồn sử liệu và phương pháp nghiên cứu.",
  r"Tri thức lịch sử cần cho cuộc sống; học lịch sử suốt đời.",
 ], [
 U(r"Bài 1. Hiện thực lịch sử và nhận thức lịch sử", [
   r"<b>Lịch sử</b> là tất cả những gì đã diễn ra trong quá khứ. <b>Hiện thực lịch sử</b> là quá khứ tồn tại khách quan, độc lập với ý muốn con người, không thể thay đổi. <b>Nhận thức lịch sử</b> là những hiểu biết, hình dung, đánh giá của con người về quá khứ – thể hiện qua lời kể, sách sử, bài giảng, phim tư liệu…",
   r"Nhận thức lịch sử có thể khác nhau và thay đổi theo thời gian vì: nguồn sử liệu chưa đầy đủ, quan điểm – mục đích – phương pháp của người nghiên cứu khác nhau, bối cảnh xã hội thay đổi, phát hiện tư liệu mới. Nhiệm vụ của sử học là làm cho nhận thức tiệm cận gần nhất với hiện thực.",
   r"<b>Sử học</b> là khoa học nghiên cứu về quá khứ của loài người. <b>Đối tượng</b>: toàn bộ hoạt động của con người và xã hội loài người trong quá khứ (chính trị, kinh tế, văn hóa, xã hội…). <b>Chức năng</b>: khoa học (khôi phục, giải thích quá khứ) và xã hội (giáo dục, nêu gương, dự báo). <b>Nhiệm vụ</b>: cung cấp tri thức, giáo dục – nêu gương, dự báo tương lai.",
   r"<b>Nguyên tắc</b> cơ bản: khách quan, trung thực, tiến bộ. <b>Nguồn sử liệu</b>: chữ viết (sách, văn bia, văn bản…), hiện vật, truyền miệng (truyền thuyết, ca dao), hình ảnh – âm thanh; chia theo giá trị: <b>sử liệu gốc</b> (ra đời đúng thời điểm sự kiện, độ tin cậy cao) và <b>sử liệu phái sinh</b> (biên soạn lại dựa trên sử liệu gốc).",
   r"<b>Phương pháp</b> cơ bản: <b>phương pháp lịch sử</b> (trình bày theo trình tự thời gian, không gian, cụ thể, sinh động) và <b>phương pháp logic</b> (khái quát, rút ra bản chất, quy luật). Ngoài ra còn dùng phương pháp liên ngành (khảo cổ, thống kê, điền dã…).",
  ], S(420, 130, tree("Lịch sử", [("Hiện thực lịch sử", "quá khứ khách quan", "không thay đổi"), ("Nhận thức lịch sử", "hiểu biết của con người", "có thể thay đổi")], W=420, rw=120), cap="Hai nghĩa của khái niệm lịch sử"),
  [(r"Phân biệt hiện thực lịch sử và nhận thức lịch sử", r"Hỏi: điều này đã xảy ra khách quan (hiện thực) hay là cách con người kể lại, đánh giá, trình bày về nó (nhận thức)?",
    [(r"Xét hai ý: (1) Năm 938 Ngô Quyền đánh tan quân Nam Hán trên sông Bạch Đằng. (2) Bài viết đánh giá chiến thắng Bạch Đằng 938 «mở ra thời kì độc lập lâu dài của dân tộc». Ý nào là hiện thực, ý nào là nhận thức lịch sử?", [
      r"(1) là sự kiện đã diễn ra trong quá khứ, tồn tại khách quan ⇒ hiện thực lịch sử.",
      r"(2) là ý kiến đánh giá, thể hiện cách hiểu của người viết ⇒ nhận thức lịch sử.",
      r"Vậy (1) là hiện thực lịch sử, (2) là nhận thức lịch sử."])]),
   (r"Phân loại sử liệu", r"Xét hình thức (chữ viết / hiện vật / truyền miệng / hình ảnh) và thời điểm ra đời (gốc hay phái sinh).",
    [(r"Phân loại: (a) Bản <i>Tuyên ngôn Độc lập</i> do Chủ tịch Hồ Chí Minh viết năm 1945; (b) Trống đồng Ngọc Lũ; (c) Truyền thuyết Sơn Tinh – Thủy Tinh; (d) Một cuốn sách viết năm 2020 về Cách mạng tháng Tám.", [
      r"(a) văn bản ra đời đúng lúc sự kiện ⇒ sử liệu chữ viết, gốc.",
      r"(b) đồ vật do người xưa làm ra ⇒ sử liệu hiện vật, gốc.",
      r"(c) lưu truyền bằng lời qua nhiều đời ⇒ sử liệu truyền miệng.",
      r"(d) biên soạn sau sự kiện rất lâu ⇒ sử liệu chữ viết, phái sinh.",
      r"Vậy sử liệu gốc là (a), (b); phái sinh là (d); (c) là sử liệu truyền miệng."])]),
  ]),
 U(r"Bài 2. Tri thức lịch sử và cuộc sống", [
   r"<b>Tri thức lịch sử</b> là những hiểu biết về quá khứ của con người được tích lũy qua học tập, nghiên cứu, trải nghiệm. Tri thức lịch sử rất rộng lớn, đa dạng (lịch sử thế giới, dân tộc, địa phương, gia đình; lịch sử chính trị, kinh tế, văn hóa…).",
   r"Vai trò: giúp hiểu cội nguồn, hiểu hiện tại; đúc rút <b>bài học kinh nghiệm</b> (ví dụ «dựng nước đi đôi với giữ nước», «lấy dân làm gốc»); bồi dưỡng lòng yêu nước, tự hào dân tộc; định hướng cho tương lai. Câu của Xi-xê-rông: «Lịch sử là thầy dạy của cuộc sống».",
   r"Vì tri thức lịch sử rộng lớn và không ngừng được bổ sung, mỗi người cần <b>học tập lịch sử suốt đời</b>: ở trường (môn Lịch sử), qua sách báo, phim tư liệu, bảo tàng, di tích, Internet, các chuyến tham quan, trải nghiệm.",
   r"Thu thập, xử lí thông tin sử liệu: xác định nguồn, phân loại, đánh giá độ tin cậy (so sánh nhiều nguồn, ưu tiên sử liệu gốc), rút ra thông tin cần thiết; cẩn trọng với tin giả trên mạng xã hội.",
  ], S(420, 110, boxes([("Thu thập", "nhiều nguồn"), ("Phân loại", "gốc / phái sinh"), ("Đánh giá", "độ tin cậy"), ("Sử dụng", "rút bài học")], W=420), cap="Các bước xử lí thông tin lịch sử"),
  [(r"Rút ra bài học từ lịch sử", r"Nêu sự kiện → chỉ ra nguyên nhân thành công/thất bại → khái quát thành bài học → liên hệ hiện nay.",
    [(r"Từ việc nhà Trần ba lần đánh thắng quân Mông – Nguyên (thế kỉ XIII), hãy rút ra một bài học có ý nghĩa hiện nay.", [
      r"Nguyên nhân thắng lợi quan trọng: toàn dân đoàn kết, vua tôi đồng lòng (Hội nghị Diên Hồng), chiến lược đúng đắn.",
      r"Khái quát: sức mạnh đoàn kết toàn dân tộc là nhân tố quyết định thắng lợi.",
      r"Liên hệ: hiện nay cần phát huy khối đại đoàn kết để xây dựng và bảo vệ Tổ quốc.",
      r"Vậy bài học rút ra là phát huy sức mạnh đại đoàn kết toàn dân tộc, «lấy dân làm gốc»."])]),
   (r"Tính khoảng thời gian giữa các sự kiện", r"Hai năm cùng Công nguyên: lấy năm sau trừ năm trước. Một năm TCN ($a$) và một năm CN ($b$): khoảng cách $a + b - 1$ năm (không có năm 0).",
    [(r"Năm 208 TCN An Dương Vương lập nước Âu Lạc; năm 938 chiến thắng Bạch Đằng. Hai sự kiện cách nhau bao nhiêu năm?", [
      r"Một năm TCN và một năm CN ⇒ dùng công thức $a + b - 1$.",
      r"$208 + 938 - 1 = 1145$.",
      r"Vậy hai sự kiện cách nhau 1145 năm."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 2 =====================
CH(r"Chủ đề 2. Vai trò của Sử học", [
  r"Sử học có tính liên ngành: sử dụng thành tựu của nhiều ngành khoa học và ngược lại cung cấp tri thức cho các ngành khác.",
  r"Sử học gắn với công tác bảo tồn, phát huy giá trị di sản văn hóa, di sản thiên nhiên và phát triển du lịch.",
 ], [
 U(r"Bài 3. Sử học với các lĩnh vực khoa học khác", [
   r"Sử học mang tính <b>liên ngành</b>: đối tượng là toàn bộ đời sống con người nên cần sự hỗ trợ của nhiều ngành để khôi phục quá khứ đầy đủ, chính xác.",
   r"Sử học với <b>khoa học xã hội và nhân văn</b>: cung cấp bối cảnh, dữ liệu lịch sử cho văn học, địa lí, triết học, kinh tế học, luật học…; ngược lại sử dụng phương pháp của khảo cổ học, dân tộc học, ngôn ngữ học, nhân học… Ví dụ: văn học dân gian là nguồn sử liệu truyền miệng; địa danh học giúp tìm dấu vết cư trú.",
   r"Sử học với <b>khoa học tự nhiên và công nghệ</b>: dùng phương pháp <b>đồng vị phóng xạ $^{14}\mathrm{C}$</b> để xác định niên đại hiện vật hữu cơ; phân tích ADN tìm hiểu nguồn gốc cư dân; ảnh vệ tinh, GIS, viễn thám phát hiện di tích; tin học số hóa tư liệu.",
   r"Ngược lại, sử học giúp các ngành khoa học tự nhiên, công nghệ hiểu <b>lịch sử hình thành, phát triển</b> của chính ngành mình, rút kinh nghiệm và dự báo xu hướng (ví dụ lịch sử y học, lịch sử thiên văn học).",
  ], S(420, 150, C(210, 75, 40, "s f1"), T(210, 80, "Sử học", "t b"),
       R(10, 15, 140, 40, "s f2", 8), T(80, 32, "KH xã hội – nhân văn", "t sm"), T(80, 48, "văn học, địa lí…", "t sm"),
       R(270, 15, 140, 40, "s f2", 8), T(340, 32, "KH tự nhiên", "t sm"), T(340, 48, "vật lí ($^{14}$C), sinh học", "t sm"),
       R(10, 100, 140, 40, "s", 8), T(80, 117, "Khảo cổ, dân tộc học", "t sm"), T(80, 133, "ngôn ngữ học", "t sm"),
       R(270, 100, 140, 40, "s", 8), T(340, 117, "Công nghệ", "t sm"), T(340, 133, "GIS, số hóa, ADN", "t sm"),
       L(150, 40, 175, 58, "s a"), L(270, 40, 245, 58, "s a"), L(150, 115, 175, 95, "s a"), L(270, 115, 245, 95, "s a"), cap="Sử học – khoa học liên ngành"),
  [(r"Chỉ ra mối liên hệ giữa sử học và ngành khác", r"Xác định ngành khoa học tham gia, nêu phương pháp/tri thức nó đóng góp, kết quả giúp gì cho nhận thức lịch sử.",
    [(r"Các nhà khoa học xác định niên đại một mẩu than trong di chỉ khảo cổ bằng phương pháp $^{14}\mathrm{C}$. Đây là sự phối hợp giữa sử học với ngành nào và có ý nghĩa gì?", [
      r"Phương pháp $^{14}\mathrm{C}$ dựa trên sự phân rã phóng xạ – thành tựu của vật lí, hóa học (khoa học tự nhiên).",
      r"Hiện vật lấy từ di chỉ ⇒ có sự tham gia của khảo cổ học.",
      r"Kết quả cho biết niên đại di chỉ, giúp sử học xác định thời gian tồn tại của nền văn hóa.",
      r"Vậy đó là sự phối hợp liên ngành giữa sử học, khảo cổ học và khoa học tự nhiên, giúp xác định niên đại chính xác hơn."])]),
  ]),
 U(r"Bài 4. Sử học với một số lĩnh vực, ngành nghề hiện đại", [
   r"<b>Di sản văn hóa</b> gồm di sản văn hóa <b>vật thể</b> (di tích, cổ vật, danh lam thắng cảnh…) và <b>phi vật thể</b> (lễ hội, nghệ thuật trình diễn, tri thức dân gian…). <b>Di sản thiên nhiên</b>: cảnh quan, địa chất, hệ sinh thái có giá trị nổi bật. Sử học giúp xác định nguồn gốc, giá trị, quá trình hình thành của di sản ⇒ cơ sở để bảo tồn.",
   r"Nguyên tắc bảo tồn: giữ tối đa <b>yếu tố gốc</b>, đảm bảo tính nguyên trạng; tuân thủ Luật Di sản văn hóa; gắn bảo tồn với phát huy giá trị và lợi ích cộng đồng.",
   r"Một số di sản thế giới ở Việt Nam được UNESCO ghi danh: Quần thể di tích Cố đô Huế (1993), Vịnh Hạ Long (1994), Phố cổ Hội An và Khu đền tháp Mỹ Sơn (1999), Vườn quốc gia Phong Nha – Kẻ Bàng (2003), Khu trung tâm Hoàng thành Thăng Long (2010), Thành nhà Hồ (2011), Quần thể danh thắng Tràng An (2014); phi vật thể: Nhã nhạc cung đình Huế (2003), Không gian văn hóa Cồng chiêng Tây Nguyên (2005)…",
   r"Sử học với <b>du lịch</b>: lịch sử, văn hóa là nguồn tài nguyên quan trọng của du lịch (du lịch văn hóa, tâm linh, di sản); sử học cung cấp thông tin cho hướng dẫn viên, xây dựng sản phẩm du lịch. Ngược lại du lịch giúp quảng bá, tạo nguồn lực tài chính để bảo tồn di sản.",
  ], S(420, 150, table(10, 10, [["Năm", "Di sản UNESCO ở Việt Nam", "Loại"], ["1993", "Quần thể di tích Cố đô Huế", "văn hóa"], ["1994", "Vịnh Hạ Long", "thiên nhiên"], ["1999", "Hội An; Mỹ Sơn", "văn hóa"], ["2010", "Hoàng thành Thăng Long", "văn hóa"], ["2014", "Quần thể danh thắng Tràng An", "hỗn hợp"]], [60, 240, 100]), cap="Một số di sản thế giới ở Việt Nam"),
  [(r"Đề xuất biện pháp bảo tồn và phát huy giá trị di sản", r"Nêu giá trị di sản (lịch sử, văn hóa, kinh tế) → đề xuất biện pháp: nghiên cứu, tu bổ giữ yếu tố gốc, tuyên truyền, quản lí du lịch bền vững, huy động cộng đồng.",
    [(r"Đề xuất một số việc học sinh có thể làm để góp phần bảo tồn di tích lịch sử ở địa phương.", [
      r"Tìm hiểu lịch sử, giá trị của di tích để giới thiệu cho người khác.",
      r"Không viết, vẽ, xả rác lên di tích; nhắc nhở du khách giữ gìn cảnh quan.",
      r"Tham gia hoạt động tình nguyện, quảng bá di tích trên mạng xã hội với thông tin chính xác.",
      r"Vậy học sinh có thể bảo tồn di tích bằng việc tìm hiểu – giữ gìn – quảng bá đúng đắn giá trị của di tích."])]),
   (r"Tính số năm từ khi di sản được ghi danh", r"Lấy năm cần xét trừ năm ghi danh.",
    [(r"Vịnh Hạ Long được ghi danh năm 1994, Tràng An năm 2014. Hai lần ghi danh cách nhau bao nhiêu năm? Đến năm 2024 Vịnh Hạ Long đã được ghi danh bao nhiêu năm?", [
      r"Khoảng cách: $2014 - 1994 = 20$ năm.",
      r"Đến 2024: $2024 - 1994 = 30$ năm.",
      r"Vậy hai lần ghi danh cách nhau 20 năm; đến 2024 Vịnh Hạ Long tròn 30 năm là di sản thế giới."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 3 =====================
CH(r"Chủ đề 3. Một số nền văn minh thế giới thời kì cổ – trung đại", [
  r"Phân biệt văn hóa và văn minh; các nền văn minh phương Đông (Ai Cập, Trung Hoa, Ấn Độ) hình thành sớm bên lưu vực các con sông lớn.",
  r"Văn minh Hy Lạp – La Mã phát triển ven Địa Trung Hải, nền tảng của văn minh phương Tây.",
  r"Văn hóa Phục hưng (thế kỉ XIV – XVII) với tư tưởng nhân văn, mở đường cho thời cận đại.",
 ], [
 U(r"Bài 5. Khái niệm văn minh. Văn minh và văn hóa", [
   r"<b>Văn hóa</b> là tổng thể những giá trị vật chất và tinh thần do con người sáng tạo ra trong lịch sử; văn hóa xuất hiện <b>từ khi có con người</b>.",
   r"<b>Văn minh</b> là trạng thái tiến bộ cả về vật chất và tinh thần của xã hội loài người, khi đã vượt qua thời kì dã man, nguyên thủy. Dấu hiệu: xuất hiện <b>nhà nước</b>, <b>chữ viết</b>, <b>đô thị</b>. Văn minh ra đời khoảng thiên niên kỉ IV TCN (Ai Cập, Lưỡng Hà).",
   r"Điểm giống: đều là giá trị vật chất, tinh thần do con người sáng tạo. Điểm khác: văn hóa có từ khi loài người xuất hiện, văn minh là giai đoạn phát triển <b>cao</b> của văn hóa. Mọi dân tộc đều có văn hóa, nhưng văn minh chỉ xuất hiện khi xã hội đạt trình độ nhất định.",
   r"Thời cổ – trung đại có các trung tâm văn minh lớn: phương Đông (Ai Cập, Lưỡng Hà, Ấn Độ, Trung Hoa) và phương Tây (Hy Lạp, La Mã). Các nền văn minh phương Đông hình thành bên lưu vực sông lớn, kinh tế nông nghiệp; phương Tây hình thành ven biển, kinh tế thủ công, thương nghiệp.",
  ], S(420, 110, two("Văn hóa", "có từ khi có loài người", "mọi giá trị sáng tạo", "Văn minh", "giai đoạn phát triển cao", "nhà nước, chữ viết, đô thị", W=420), cap="Văn hóa và văn minh"),
  [(r"Phân biệt văn hóa và văn minh", r"So sánh theo: thời điểm xuất hiện, phạm vi, dấu hiệu nhận biết.",
    [(r"Thời kì đồ đá cũ, người nguyên thủy đã biết vẽ tranh trên vách hang. Đó là văn hóa hay văn minh? Vì sao?", [
      r"Tranh vẽ là sản phẩm tinh thần do con người sáng tạo ⇒ thuộc văn hóa.",
      r"Thời đồ đá cũ chưa có nhà nước, chữ viết, đô thị ⇒ chưa bước vào văn minh.",
      r"Vậy tranh vách hang là thành tựu văn hóa, chưa phải văn minh."])]),
  ]),
 U(r"Bài 6. Văn minh Ai Cập cổ đại", [
   r"<b>Cơ sở hình thành</b>: lưu vực <b>sông Nin</b> (Đông Bắc châu Phi) – đất phù sa màu mỡ, nguồn nước dồi dào; kinh tế nông nghiệp là chủ yếu. Khoảng 3200 TCN (cuối thiên niên kỉ IV TCN) vua Mê-nét thống nhất Ai Cập; đứng đầu là <b>Pha-ra-ông</b> nắm mọi quyền lực (quân chủ chuyên chế). Năm 30 TCN Ai Cập bị La Mã chinh phục.",
   r"<b>Chữ viết</b>: chữ tượng hình, viết trên giấy làm từ cây pa-pi-rút, khắc trên đá. Năm 1822 nhà khoa học Pháp Săm-pô-li-ông giải mã thành công nhờ phiến đá Rô-dét-ta.",
   r"<b>Khoa học</b>: hệ đếm thập phân; tính được diện tích tam giác, hình tròn (lấy $\pi \approx 3{,}16$); <b>lịch</b> 365 ngày, chia 12 tháng × 30 ngày + 5 ngày lễ; y học giỏi nhờ kĩ thuật ướp xác.",
   r"<b>Kiến trúc – điêu khắc</b>: kim tự tháp (lớn nhất là kim tự tháp Kê-ốp ở Gi-za, xây khoảng 2560 TCN, cao gần 147 m), tượng Nhân sư, đền Các-nác, Lúc-xo. <b>Tôn giáo</b>: đa thần, thờ thần Mặt Trời Ra; tin vào cuộc sống sau khi chết.",
  ], S(420, 150, P([(60, 130), (130, 30), (200, 130)], "s f1"), L(10, 130, 410, 130, "s"), T(130, 145, "Kim tự tháp (~147 m)", "t sm"),
       table(220, 20, [["Lĩnh vực", "Thành tựu"], ["Chữ viết", "tượng hình, pa-pi-rút"], ["Toán", r"thập phân, $\pi$≈3,16"], ["Lịch", "365 ngày, 12 tháng"]], [70, 120]), cap="Văn minh Ai Cập cổ đại"),
  [(r"Giải thích cơ sở hình thành văn minh", r"Nêu điều kiện tự nhiên (sông, đất, khí hậu) → kinh tế → xã hội, nhà nước → thành tựu bắt nguồn từ nhu cầu thực tế.",
    [(r"Vì sao người Ai Cập cổ đại sớm giỏi hình học và làm lịch?", [
      r"Sông Nin hằng năm dâng lũ bồi phù sa rồi rút, xóa mất ranh giới ruộng ⇒ cần đo đạc lại ruộng đất ⇒ hình học phát triển.",
      r"Nông nghiệp phụ thuộc mùa lũ ⇒ cần theo dõi chu kì thiên nhiên (sao Thiên Lang, Mặt Trời) ⇒ làm ra lịch.",
      r"Vậy hình học và lịch ra đời từ nhu cầu sản xuất nông nghiệp ven sông Nin."])]),
   (r"Tính khoảng thời gian (năm TCN)", r"Hai năm cùng TCN: lấy năm lớn trừ năm nhỏ; năm TCN đến năm CN: $a + b - 1$.",
    [(r"Ai Cập thống nhất khoảng năm 3200 TCN và bị La Mã chinh phục năm 30 TCN. Nhà nước Ai Cập cổ đại tồn tại độc lập khoảng bao lâu?", [
      r"Cả hai năm đều TCN ⇒ khoảng thời gian $= 3200 - 30$.",
      r"$3200 - 30 = 3170$ năm.",
      r"Vậy Ai Cập cổ đại tồn tại khoảng hơn 3100 năm (khoảng 3170 năm)."])]),
  ]),
 U(r"Bài 7. Văn minh Trung Hoa cổ – trung đại", [
   r"<b>Cơ sở</b>: lưu vực <b>Hoàng Hà</b> và <b>Trường Giang</b>; nông nghiệp trồng kê, lúa mì, lúa nước. Nhà nước ra đời khoảng thế kỉ XXI TCN (nhà Hạ). Năm 221 TCN <b>Tần Thủy Hoàng</b> thống nhất Trung Quốc, lập chế độ quân chủ trung ương tập quyền. Các triều đại tiêu biểu: Hán, Đường, Tống, Nguyên, Minh, Thanh.",
   r"<b>Chữ viết</b>: chữ <b>giáp cốt</b> (khắc trên mai rùa, xương thú, thời Thương) → kim văn → chữ Hán. <b>Văn học</b>: Kinh Thi; thơ Đường (Lý Bạch, Đỗ Phủ, Bạch Cư Dị); tiểu thuyết Minh – Thanh (Tam quốc diễn nghĩa, Thủy hử, Tây du kí, Hồng lâu mộng). <b>Sử học</b>: <i>Sử kí</i> của Tư Mã Thiên (thời Hán).",
   r"<b>Tư tưởng – tôn giáo</b>: Nho gia (Khổng Tử) đề cao tam cương, ngũ thường, trở thành hệ tư tưởng chính thống; Đạo gia (Lão Tử); Pháp gia; Phật giáo du nhập từ Ấn Độ.",
   r"<b>Khoa học – kĩ thuật</b>: <b>bốn phát minh</b> lớn – giấy (Thái Luân cải tiến năm 105), kĩ thuật in (in chữ rời của Tất Thăng, thế kỉ XI), la bàn, thuốc súng. Toán học: Tổ Xung Chi tính $\pi$ trong khoảng 3,1415926 – 3,1415927. Thiên văn: lịch nông nghiệp. Y học: châm cứu. Kiến trúc: <b>Vạn Lý Trường Thành</b>, Tử Cấm Thành.",
  ], S(420, 120, boxes([("Giấy", "Thái Luân, 105"), ("Kĩ thuật in", "chữ rời, TK XI"), ("La bàn", "đi biển"), ("Thuốc súng", "quân sự")], W=420, y=24), T(210, 100, "Bốn phát minh kĩ thuật lớn của Trung Hoa", "t it"), cap="Tứ đại phát minh"),
  [(r"Đánh giá ý nghĩa thành tựu", r"Nêu thành tựu → tác dụng trong nước → ảnh hưởng ra thế giới.",
    [(r"Nêu ý nghĩa của phát minh giấy và kĩ thuật in đối với văn minh nhân loại.", [
      r"Giấy rẻ, nhẹ, thay thế thẻ tre, lụa ⇒ việc ghi chép, lưu trữ dễ dàng.",
      r"Kĩ thuật in giúp nhân bản sách nhanh ⇒ tri thức được phổ biến rộng rãi.",
      r"Hai phát minh truyền sang các nước châu Á, châu Âu, thúc đẩy giáo dục, khoa học phát triển.",
      r"Vậy giấy và kĩ thuật in là đóng góp to lớn của Trung Hoa, góp phần truyền bá tri thức cho toàn nhân loại."])]),
   (r"Xác định thế kỉ", r"Năm CN: chia 100, có dư thì cộng 1. Năm TCN: làm tương tự, thêm «TCN».",
    [(r"Năm 221 TCN và năm 105 thuộc thế kỉ nào?", [
      r"$221 : 100 = 2$ dư 21 ⇒ thế kỉ III TCN.",
      r"$105 : 100 = 1$ dư 5 ⇒ thế kỉ II.",
      r"Vậy năm 221 TCN thuộc thế kỉ III TCN, năm 105 thuộc thế kỉ II."])]),
  ]),
 U(r"Bài 8. Văn minh Ấn Độ cổ – trung đại", [
   r"<b>Cơ sở</b>: lưu vực <b>sông Ấn</b> và <b>sông Hằng</b>; nông nghiệp là chính. Văn minh sông Ấn (Ha-rap-pa, Mô-hen-giô Đa-rô) xuất hiện khoảng 2500 TCN; sau đó người A-ri-a vào, hình thành chế độ <b>đẳng cấp Vác-na</b> (Bra-man, Ksa-tri-a, Vai-si-a, Su-đra). Các vương triều lớn: Mau-ry-a (A-sô-ca), Gúp-ta, Hồi giáo Đê-li, Mô-gôn.",
   r"<b>Chữ viết</b>: chữ Bra-mi, sau đó là chữ <b>Phạn</b> (Sanskrit). <b>Văn học</b>: kinh Vê-đa; hai sử thi <i>Ma-ha-bha-ra-ta</i> và <i>Ra-ma-y-a-na</i>; kịch <i>Sơ-cun-tơ-la</i> của Ka-li-đa-sa.",
   r"<b>Tôn giáo</b>: Bà La Môn giáo → <b>Hin-đu giáo</b>; <b>Phật giáo</b> do Thích Ca Mâu Ni sáng lập (thế kỉ VI TCN). Cả hai lan rộng sang Đông Nam Á, Đông Á. Thời trung đại, Hồi giáo du nhập.",
   r"<b>Khoa học</b>: phát minh <b>chữ số</b> (người Ả Rập truyền sang châu Âu nên gọi là «chữ số Ả Rập») và <b>số 0</b>; hệ thập phân. <b>Kiến trúc</b>: đại bảo tháp San-chi, chùa hang A-gian-ta, lăng Ta-giơ Ma-han (thời Mô-gôn, thế kỉ XVII).",
  ], S(420, 130, tree("Ấn Độ cổ – trung đại", [("Tôn giáo", "Hin-đu, Phật giáo"), ("Chữ viết", "Bra-mi, Phạn"), ("Khoa học", "chữ số, số 0"), ("Kiến trúc", "San-chi, Ta-giơ")], W=420), cap="Thành tựu văn minh Ấn Độ"),
  [(r"Chứng minh ảnh hưởng của văn minh Ấn Độ", r"Chỉ ra thành tựu của Ấn Độ → nơi tiếp nhận → biểu hiện cụ thể.",
    [(r"Chứng minh văn minh Ấn Độ có ảnh hưởng lớn đến Đông Nam Á.", [
      r"Tôn giáo: Phật giáo, Hin-đu giáo truyền bá rộng ở Đông Nam Á (Thái Lan, Mi-an-ma, Cam-pu-chia, Chăm-pa…).",
      r"Chữ viết: nhiều dân tộc Đông Nam Á sáng tạo chữ viết trên cơ sở chữ Phạn (chữ Chăm cổ, Khơ-me cổ…).",
      r"Kiến trúc: Ăng-co Vát, Bô-rô-bu-đua, tháp Chăm mang đậm phong cách Ấn Độ; văn học tiếp thu <i>Ra-ma-y-a-na</i>.",
      r"Vậy văn minh Ấn Độ ảnh hưởng sâu rộng đến tôn giáo, chữ viết, kiến trúc, văn học Đông Nam Á."])]),
  ]),
 U(r"Bài 9. Văn minh Hy Lạp – La Mã cổ đại", [
   r"<b>Cơ sở</b>: ven <b>Địa Trung Hải</b>, đất canh tác ít nhưng nhiều vịnh, cảng ⇒ thủ công nghiệp, thương nghiệp, hàng hải phát triển. Hy Lạp gồm nhiều thành bang (A-ten, Xpác-ta); La Mã từ một thành bang trên bán đảo I-ta-li-a trở thành đế quốc rộng lớn (đế quốc Tây La Mã sụp đổ năm 476).",
   r"<b>Chính trị</b>: nền <b>dân chủ chủ nô</b> A-ten (đỉnh cao thời Pê-ri-clét, thế kỉ V TCN): công dân nam trưởng thành tham gia Đại hội nhân dân. La Mã: cộng hòa rồi đế chế; <b>Luật Mười hai bảng</b> (khoảng 451 – 450 TCN), nền tảng luật pháp châu Âu.",
   r"<b>Chữ viết – khoa học</b>: hệ chữ cái <b>A-B-C</b> (Hy Lạp hoàn chỉnh trên cơ sở chữ Phê-ni-xi; người La Mã tạo chữ La-tinh). Toán học: Py-ta-go, Ơ-clít, Ác-si-mét; sử học: Hê-rô-đốt («cha đẻ của sử học»); y học: Hi-pô-crát; triết học: Xô-crát, Pla-tôn, A-ri-xtốt. La Mã làm lịch Giu-li-an (năm 45 TCN) 365 ngày, có năm nhuận.",
   r"<b>Văn học – nghệ thuật</b>: sử thi <i>I-li-át</i>, <i>Ô-đi-xê</i> (Hô-me); bi kịch Hy Lạp. Kiến trúc: đền Pác-tê-nông (A-ten), đấu trường Cô-li-dê, đền Pan-tê-ông (Rô-ma). Thể thao: Thế vận hội Ô-lim-pi-a (776 TCN). Tôn giáo: thần thoại Hy Lạp; Ki-tô giáo ra đời thế kỉ I ở Pa-le-xtin.",
  ], S(420, 120, two("Hy Lạp", "dân chủ A-ten, Pác-tê-nông", "Py-ta-go, Hô-me", "La Mã", "Luật 12 bảng, Cô-li-dê", "chữ La-tinh, lịch Giu-li-an", W=420), cap="Văn minh Hy Lạp – La Mã (La Mã kế thừa Hy Lạp)"),
  [(r"Liên hệ thành tựu cổ đại với ngày nay", r"Nêu thành tựu → dấu ấn còn lại trong đời sống hiện đại.",
    [(r"Nêu ba thành tựu của văn minh Hy Lạp – La Mã còn được sử dụng ngày nay.", [
      r"Chữ cái La-tinh: được nhiều ngôn ngữ dùng, kể cả chữ Quốc ngữ của Việt Nam.",
      r"Định lí Py-ta-go, hình học Ơ-clít vẫn học trong nhà trường.",
      r"Thế vận hội (Olympic) được phục hồi từ năm 1896; Dương lịch hiện nay phát triển từ lịch Giu-li-an.",
      r"Vậy chữ cái La-tinh, toán học và Thế vận hội, Dương lịch là những di sản Hy Lạp – La Mã còn sống động ngày nay."])]),
   (r"So sánh văn minh phương Đông và phương Tây cổ đại", r"So sánh theo: điều kiện tự nhiên, kinh tế, thể chế chính trị.",
    [(r"So sánh thể chế chính trị của Ai Cập cổ đại với A-ten cổ đại.", [
      r"Ai Cập: quân chủ chuyên chế, Pha-ra-ông nắm mọi quyền lực.",
      r"A-ten: dân chủ chủ nô, công dân (nam, tự do) bầu và tham gia các cơ quan nhà nước; nô lệ, phụ nữ, kiều dân không có quyền.",
      r"Vậy Ai Cập là quân chủ chuyên chế, A-ten là dân chủ chủ nô – tiến bộ hơn nhưng vẫn mang tính hạn chế."])]),
  ]),
 U(r"Bài 10. Văn minh Tây Âu thời Phục hưng", [
   r"<b>Bối cảnh</b>: thế kỉ XIV – XVII, giai cấp tư sản hình thành nhưng bị Giáo hội Ki-tô giáo và chế độ phong kiến kìm hãm về tư tưởng. Họ mượn việc «khôi phục» văn hóa Hy Lạp – La Mã cổ đại để đấu tranh, nên gọi là <b>Phục hưng</b>. Bắt đầu ở <b>I-ta-li-a</b> (Phi-ren-xê) rồi lan ra Tây Âu.",
   r"<b>Tư tưởng</b>: chủ nghĩa <b>nhân văn</b> – đề cao giá trị, khả năng con người, tự do cá nhân; phê phán Giáo hội, chống lại thần học kinh viện.",
   r"<b>Văn học</b>: Đan-tê (<i>Thần khúc</i>), Xéc-van-tét (<i>Đôn Ki-hô-tê</i>), Sếch-xpia (<i>Rô-mê-ô và Giu-li-ét</i>, <i>Hăm-lét</i>). <b>Nghệ thuật</b>: Lê-ô-na-đơ Vanh-xi (<i>Nàng Mô-na Li-da</i>, <i>Bữa ăn tối cuối cùng</i>), Mi-ken-lăng-giơ (tượng Đa-vít, trần nhà nguyện Xi-xtin), Ra-pha-en.",
   r"<b>Khoa học</b>: Cô-péc-ních đưa ra <b>thuyết nhật tâm</b> (công bố năm 1543); Bru-nô, Ga-li-lê bảo vệ và phát triển thuyết này. <b>Ý nghĩa</b>: cuộc đấu tranh tư tưởng đầu tiên của giai cấp tư sản chống phong kiến, giải phóng tư tưởng, mở đường cho văn minh công nghiệp cận đại.",
  ], S(420, 110, tl([("TK XIV", "bắt đầu ở", "I-ta-li-a"), ("1543", "thuyết nhật tâm", "Cô-péc-ních"), ("TK XVI", "lan khắp", "Tây Âu"), ("TK XVII", "kết thúc,", "mở đường cận đại")], W=420), cap="Tiến trình Phục hưng"),
  [(r"Phân tích tư tưởng nhân văn qua tác phẩm", r"Chỉ ra con người được miêu tả thế nào trong tác phẩm → đối lập với quan niệm của Giáo hội.",
    [(r"Vì sao nói <i>Nàng Mô-na Li-da</i> thể hiện tinh thần nhân văn của thời Phục hưng?", [
      r"Bức tranh vẽ một người phụ nữ bình thường, nụ cười tự nhiên, vẻ đẹp trần thế.",
      r"Thời trung đại, hội họa chủ yếu vẽ đề tài tôn giáo, coi nhẹ con người trần thế.",
      r"Tranh đề cao vẻ đẹp, cảm xúc của con người.",
      r"Vậy <i>Nàng Mô-na Li-da</i> tiêu biểu cho chủ nghĩa nhân văn: tôn vinh con người thay vì thần thánh."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 4 =====================
CH(r"Chủ đề 4. Các cuộc cách mạng công nghiệp trong lịch sử thế giới", [
  r"Cách mạng công nghiệp lần thứ nhất (nửa sau TK XVIII – nửa đầu TK XIX, khởi đầu ở Anh): máy móc thay lao động thủ công, máy hơi nước.",
  r"Cách mạng công nghiệp lần thứ hai (cuối TK XIX – đầu TK XX): điện, động cơ đốt trong, sản xuất dây chuyền.",
  r"Cách mạng công nghiệp lần thứ ba (nửa sau TK XX): điện tử, máy tính, Internet; lần thứ tư (đầu TK XXI): trí tuệ nhân tạo, kết nối vạn vật, dữ liệu lớn.",
 ], [
 U(r"Bài 11. Các cuộc cách mạng công nghiệp thời kì cận đại", [
   r"<b>CMCN lần thứ nhất</b> bắt đầu ở <b>Anh</b> từ những năm 60 của thế kỉ XVIII (Anh có vốn, nhân công, thị trường, thể chế tư sản sau cách mạng 1688). Thành tựu tiêu biểu: thoi bay của Giôn Cay (1733), máy kéo sợi Gien-ni của Giêm Ha-gri-vơ (1764), máy dệt chạy bằng sức nước của Ét-mơn Các-rai (1785); <b>máy hơi nước</b> của <b>Giêm Oát</b> (hoàn thiện, đưa vào sản xuất năm 1784).",
   r"Giao thông: tàu thủy chạy bằng hơi nước của Phơn-tơn (Mỹ, 1807); đầu máy xe lửa của Xti-phen-xơn (1814); tuyến đường sắt đầu tiên ở Anh (1825). Luyện kim, khai mỏ phát triển. Cách mạng lan sang Pháp, Đức, Mỹ…",
   r"<b>CMCN lần thứ hai</b>: khoảng 1870 – 1914 (cuối thế kỉ XIX – đầu thế kỉ XX), trung tâm là Mỹ, Đức. Thành tựu: <b>điện</b> (đèn điện của Ê-đi-xơn, 1879), điện thoại (Graham Ben, 1876), <b>động cơ đốt trong</b>, ô tô (Các Ben, 1886), máy bay (anh em Rai, 1903), thép, hóa chất, dầu mỏ; <b>dây chuyền sản xuất</b> (Pho, 1913).",
   r"<b>Ý nghĩa, tác động</b>: năng suất tăng vọt, chuyển từ lao động thủ công sang <b>máy móc</b>; đô thị hóa; hình thành hai giai cấp <b>tư sản công nghiệp</b> và <b>vô sản công nghiệp</b>. Mặt trái: ô nhiễm môi trường, bóc lột công nhân, cạnh tranh thị trường thúc đẩy chủ nghĩa thực dân xâm lược thuộc địa.",
  ], S(420, 110, tl([("1764", "máy kéo sợi", "Gien-ni"), ("1784", "máy hơi nước", "Giêm Oát"), ("1814", "đầu máy", "xe lửa"), ("1879", "đèn điện", "Ê-đi-xơn"), ("1913", "dây chuyền", "Pho")], W=420), cap="Một số mốc của CMCN lần thứ nhất và thứ hai"),
  [(r"Phân biệt hai cuộc CMCN thời cận đại", r"So sánh: thời gian, nơi khởi đầu, nguồn năng lượng/động lực, thành tựu tiêu biểu.",
    [(r"Xếp các phát minh sau vào CMCN lần 1 hoặc lần 2: máy hơi nước, đèn điện, đầu máy xe lửa, ô tô chạy xăng, máy kéo sợi Gien-ni.", [
      r"CMCN lần 1 (năng lượng hơi nước, cơ khí hóa): máy kéo sợi Gien-ni (1764), máy hơi nước (1784), đầu máy xe lửa (1814).",
      r"CMCN lần 2 (điện, động cơ đốt trong): đèn điện (1879), ô tô chạy xăng (1886).",
      r"Vậy lần 1: máy hơi nước, đầu máy xe lửa, máy kéo sợi Gien-ni; lần 2: đèn điện, ô tô chạy xăng."])]),
   (r"Giải thích vì sao CMCN diễn ra đầu tiên ở Anh", r"Nêu đủ các điều kiện: chính trị, vốn, nhân công, kĩ thuật, thị trường.",
    [(r"Vì sao nước Anh là nơi khởi đầu CMCN lần thứ nhất?", [
      r"Chính trị: cách mạng tư sản thành công (thế kỉ XVII) tạo thể chế thuận lợi.",
      r"Vốn: tích lũy từ buôn bán, cướp bóc thuộc địa; nhân công: nông dân mất ruộng do «rào đất cướp ruộng».",
      r"Kĩ thuật: ngành dệt có nhiều cải tiến; thị trường thuộc địa rộng lớn.",
      r"Vậy Anh có đủ điều kiện chính trị, vốn, nhân công, kĩ thuật, thị trường nên CMCN bắt đầu sớm nhất ở Anh."])]),
  ]),
 U(r"Bài 12. Các cuộc cách mạng công nghiệp thời kì hiện đại", [
   r"<b>CMCN lần thứ ba</b>: bắt đầu từ khoảng những năm 60 của thế kỉ XX đến cuối thế kỉ XX. Đặc trưng: <b>điện tử, công nghệ thông tin</b> để tự động hóa sản xuất. Thành tựu: bóng bán dẫn, vi mạch, <b>máy tính</b> (máy tính cá nhân phổ biến từ những năm 70 – 80), <b>Internet</b>, vệ tinh, năng lượng nguyên tử, vật liệu mới, công nghệ sinh học (cừu Đô-li nhân bản vô tính, 1996).",
   r"<b>CMCN lần thứ tư</b> (cách mạng 4.0): khởi đầu từ đầu thế kỉ XXI; khái niệm được nêu rộng rãi tại Diễn đàn Kinh tế thế giới năm 2016. Đặc trưng: <b>kết nối thực – ảo</b>, dựa trên công nghệ số. Thành tựu: <b>trí tuệ nhân tạo (AI)</b>, <b>Internet kết nối vạn vật (IoT)</b>, <b>dữ liệu lớn (Big Data)</b>, điện toán đám mây, rô-bốt, in 3D, công nghệ sinh học, năng lượng tái tạo.",
   r"<b>Tác động tích cực</b>: năng suất lao động và chất lượng cuộc sống tăng; kinh tế tri thức; toàn cầu hóa; thay đổi cách học tập, làm việc, giao tiếp (học trực tuyến, thương mại điện tử).",
   r"<b>Tác động tiêu cực</b>: thất nghiệp với lao động giản đơn; khoảng cách giàu nghèo, khoảng cách số; ô nhiễm, biến đổi khí hậu; nguy cơ mất an ninh mạng, lộ thông tin cá nhân, tin giả, nghiện mạng.",
  ], S(420, 110, boxes([("CMCN 1", "hơi nước"), ("CMCN 2", "điện"), ("CMCN 3", "điện tử, máy tính"), ("CMCN 4", "kết nối thực – ảo")], W=420, y=20), T(210, 92, "Động lực chủ yếu của bốn cuộc cách mạng công nghiệp", "t it"), cap="Bốn cuộc cách mạng công nghiệp"),
  [(r"Nhận diện thành tựu CMCN 3 và 4", r"CMCN 3: máy tính, Internet, tự động hóa. CMCN 4: AI, IoT, Big Data, rô-bốt thông minh, kết nối thực – ảo.",
    [(r"Xếp vào CMCN lần 3 hoặc lần 4: máy tính cá nhân, nhà thông minh điều khiển từ xa qua điện thoại, Internet, trợ lí ảo dùng trí tuệ nhân tạo.", [
      r"Máy tính cá nhân, Internet: thành tựu điện tử – tin học ⇒ CMCN lần 3.",
      r"Nhà thông minh (IoT) và trợ lí ảo (AI): kết nối thực – ảo ⇒ CMCN lần 4.",
      r"Vậy CMCN 3: máy tính cá nhân, Internet; CMCN 4: nhà thông minh, trợ lí ảo AI."])]),
   (r"Đề xuất cách thích ứng với CMCN 4.0", r"Xuất phát từ tác động tiêu cực → nêu giải pháp cho bản thân (học tập, kĩ năng, ứng xử trên mạng).",
    [(r"Là học sinh, em cần làm gì để thích ứng với cách mạng công nghiệp lần thứ tư?", [
      r"Học tốt ngoại ngữ, tin học, kĩ năng số; rèn tư duy sáng tạo, tự học suốt đời.",
      r"Sử dụng mạng an toàn: bảo vệ thông tin cá nhân, kiểm chứng tin tức, tránh nghiện mạng.",
      r"Rèn kĩ năng mềm (hợp tác, giải quyết vấn đề) – những điều máy móc khó thay thế.",
      r"Vậy học sinh cần chủ động trang bị tri thức, kĩ năng số và kĩ năng mềm, sử dụng công nghệ an toàn, có trách nhiệm."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 5 =====================
CH(r"Chủ đề 5. Văn minh Đông Nam Á thời kì cổ – trung đại", [
  r"Cơ sở hình thành: tự nhiên gió mùa, nông nghiệp lúa nước, cư dân bản địa và sự tiếp thu văn minh Ấn Độ, Trung Hoa.",
  r"Tiến trình: hình thành (đầu CN – TK VII), phát triển (VII – X), thịnh đạt (X – XV), suy thoái (XVI – XIX).",
  r"Thành tựu: tín ngưỡng, tôn giáo, chữ viết, văn học, kiến trúc (Ăng-co Vát, Bô-rô-bu-đua…).",
 ], [
 U(r"Bài 13. Cơ sở hình thành văn minh Đông Nam Á", [
   r"<b>Điều kiện tự nhiên</b>: khí hậu nhiệt đới gió mùa nóng ẩm, mưa nhiều; nhiều sông lớn (Mê Công, Mê Nam, I-ra-oa-đi, sông Hồng) bồi đắp đồng bằng; ven biển, nhiều đảo ⇒ nền <b>nông nghiệp lúa nước</b> và giao thương biển phát triển.",
   r"<b>Cư dân</b>: chủ nhân đầu tiên là người Ô-xtra-lô-ít, sau đó là Môn-gô-lô-ít; ngôn ngữ thuộc các ngữ hệ Nam Á, Nam Đảo, Thái – Ka-đai, Hán – Tạng… Đông Nam Á có nhiều nền văn hóa sớm: Đông Sơn, Sa Huỳnh, Óc Eo (Việt Nam), Bản Chiềng (Thái Lan)…",
   r"<b>Xã hội</b>: các vương quốc cổ ra đời khoảng thiên niên kỉ I TCN – những thế kỉ đầu CN: Văn Lang – Âu Lạc, Chăm-pa, Phù Nam, Đva-ra-va-ti, Pa-gan… Cơ cấu làng xã nông nghiệp bền chặt.",
   r"<b>Giao lưu văn hóa</b>: nằm trên con đường biển nối Ấn Độ – Trung Hoa ⇒ tiếp thu văn minh <b>Ấn Độ</b> (tôn giáo, chữ Phạn, kiến trúc) và <b>Trung Hoa</b> (Nho giáo, chữ Hán – nhất là Việt Nam) một cách chọn lọc, kết hợp với văn hóa bản địa.",
  ], S(420, 130, R(10, 18, 130, 44, "s f1", 8), T(75, 38, "Ấn Độ", "t b"), T(75, 54, "tôn giáo, chữ Phạn", "t sm"),
       R(280, 18, 130, 44, "s f1", 8), T(345, 38, "Trung Hoa", "t b"), T(345, 54, "Nho giáo, chữ Hán", "t sm"),
       R(135, 78, 150, 44, "s f2", 8), T(210, 98, "Đông Nam Á", "t b"), T(210, 114, "nền tảng bản địa", "t sm"),
       Ar(110, 62, 150, 82), Ar(310, 62, 270, 82), cap="Văn minh Đông Nam Á: bản địa + tiếp thu bên ngoài"),
  [(r"Giải thích vai trò của điều kiện tự nhiên", r"Nêu đặc điểm tự nhiên → hoạt động kinh tế → đặc trưng văn hóa.",
    [(r"Vì sao nói văn minh Đông Nam Á là «văn minh nông nghiệp lúa nước»?", [
      r"Khí hậu gió mùa nóng ẩm, mưa nhiều, đồng bằng phù sa màu mỡ rất thích hợp cây lúa nước.",
      r"Cư dân sớm trồng lúa, đắp đê, làm thủy lợi; cuộc sống định cư ở làng xã.",
      r"Tín ngưỡng, lễ hội gắn với nông nghiệp (cầu mưa, thờ thần lúa, lễ mừng cơm mới).",
      r"Vậy nông nghiệp lúa nước chi phối kinh tế, xã hội, văn hóa nên văn minh Đông Nam Á mang đặc trưng văn minh lúa nước."])]),
  ]),
 U(r"Bài 14. Hành trình phát triển và thành tựu của văn minh Đông Nam Á", [
   r"<b>Tiến trình</b>: từ đầu Công nguyên đến thế kỉ VII – <b>hình thành</b> (các vương quốc cổ); thế kỉ VII – X – các quốc gia phong kiến <b>hình thành và phát triển</b>; thế kỉ X – XV – <b>thời kì thịnh đạt</b> (Đại Việt, Ăng-co, Pa-gan, Su-khô-thai, Ma-ja-pa-hit, Lan Xang…); thế kỉ XVI – XIX – <b>suy thoái</b>, rồi bị thực dân phương Tây xâm lược.",
   r"<b>Tín ngưỡng – tôn giáo</b>: tín ngưỡng bản địa (thờ cúng tổ tiên, thờ thần tự nhiên, tín ngưỡng phồn thực); tôn giáo du nhập: Phật giáo, Hin-đu giáo (từ Ấn Độ), Nho giáo (Việt Nam), <b>Hồi giáo</b> (từ thế kỉ XIII, mạnh ở hải đảo), Ki-tô giáo (từ thế kỉ XVI, Phi-líp-pin).",
   r"<b>Chữ viết – văn học</b>: nhiều chữ viết dựa trên chữ Phạn: chữ Chăm cổ, Khơ-me cổ, Môn cổ, chữ Thái, chữ Lào; người Việt sáng tạo <b>chữ Nôm</b> từ chữ Hán. Văn học dân gian phong phú; văn học viết tiếp thu <i>Ra-ma-y-a-na</i> (Riêm Kê ở Cam-pu-chia, Ra-ma-ki-en ở Thái Lan).",
   r"<b>Kiến trúc – điêu khắc</b>: đền Bô-rô-bu-đua (Gia-va, Phật giáo, thế kỉ VIII – IX), quần thể <b>Ăng-co Vát</b> (Hin-đu giáo, thế kỉ XII), chùa Vàng Sơ-đa-gông (Mi-an-ma), Thạt Luổng (Lào, thế kỉ XVI), tháp Chăm Mỹ Sơn, Văn Miếu (Việt Nam).",
  ], S(420, 110, tl([("Đầu CN–VII", "hình thành", "vương quốc cổ"), ("VII – X", "phát triển", "nước phong kiến"), ("X – XV", "thịnh đạt", "Ăng-co, Đại Việt"), ("XVI – XIX", "suy thoái", "bị xâm lược")], W=420), cap="Tiến trình văn minh Đông Nam Á (thế kỉ)"),
  [(r"Nhận diện công trình và tôn giáo", r"Ghép công trình – quốc gia – tôn giáo – thời gian; chú ý: Bô-rô-bu-đua (Phật giáo), Ăng-co Vát (Hin-đu giáo, sau thành chùa Phật giáo).",
    [(r"Ăng-co Vát thuộc quốc gia nào, được xây dựng thời gian nào, ban đầu gắn với tôn giáo nào? Nó cách đền Bô-rô-bu-đua khoảng mấy thế kỉ?", [
      r"Ăng-co Vát ở Cam-pu-chia, xây dựng thế kỉ XII, ban đầu là đền Hin-đu giáo thờ thần Vi-snu.",
      r"Bô-rô-bu-đua (In-đô-nê-xi-a) xây khoảng thế kỉ VIII – IX.",
      r"Từ thế kỉ IX đến XII là khoảng 3 thế kỉ.",
      r"Vậy Ăng-co Vát của Cam-pu-chia, xây thế kỉ XII, gắn với Hin-đu giáo, ra đời sau Bô-rô-bu-đua khoảng 3 thế kỉ."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 6 =====================
CH(r"Chủ đề 6. Một số nền văn minh trên đất nước Việt Nam (trước năm 1858)", [
  r"Các nền văn minh cổ: Văn Lang – Âu Lạc (sông Hồng), Chăm-pa (miền Trung), Phù Nam (Nam Bộ).",
  r"Văn minh Đại Việt (938 – 1858): cơ sở hình thành, tiến trình và thành tựu trên mọi lĩnh vực.",
 ], [
 U(r"Bài 15. Một số nền văn minh cổ trên đất nước Việt Nam", [
   r"<b>Văn minh Văn Lang – Âu Lạc</b>: hình thành trên cơ sở văn hóa <b>Đông Sơn</b> ở lưu vực sông Hồng, sông Mã, sông Cả; nước Văn Lang ra đời khoảng thế kỉ VII TCN (các Vua Hùng, đóng đô ở Phong Châu). Khoảng năm 208 TCN, An Dương Vương lập nước Âu Lạc, đóng đô ở Cổ Loa. Năm 179 TCN Âu Lạc bị Triệu Đà thôn tính.",
   r"Thành tựu Văn Lang – Âu Lạc: nhà nước sơ khai (Vua Hùng – Lạc hầu, Lạc tướng – Bồ chính); nông nghiệp lúa nước dùng cày đồng; đúc đồng tinh xảo (<b>trống đồng Đông Sơn</b>, Ngọc Lũ); thành Cổ Loa và nỏ liên châu; tín ngưỡng thờ cúng tổ tiên, thờ Thần Mặt Trời; tục nhuộm răng, ăn trầu, xăm mình.",
   r"<b>Văn minh Chăm-pa</b>: trên cơ sở văn hóa <b>Sa Huỳnh</b> ở miền Trung; năm 192 Khu Liên lập nước Lâm Ấp (sau gọi là Chăm-pa). Kinh tế: lúa nước, khai thác lâm sản, buôn bán đường biển. Tiếp thu văn minh Ấn Độ: Hin-đu giáo, Phật giáo; <b>chữ Chăm cổ</b> từ chữ Phạn; kiến trúc đền tháp (Thánh địa <b>Mỹ Sơn</b>, tháp Pô Na-ga).",
   r"<b>Văn minh Phù Nam</b>: trên cơ sở văn hóa <b>Óc Eo</b> ở Nam Bộ, ra đời khoảng thế kỉ I, cực thịnh thế kỉ III – V, suy yếu và bị Chân Lạp thôn tính vào thế kỉ VII. Kinh tế nông nghiệp, thủ công, đặc biệt <b>thương nghiệp đường biển</b> (cảng thị Óc Eo); tiếp thu Hin-đu giáo, Phật giáo.",
  ], S(420, 140, table(10, 10, [["Nền văn minh", "Văn hóa nền tảng", "Địa bàn", "Ra đời"], ["Văn Lang – Âu Lạc", "Đông Sơn", "Bắc Bộ, Bắc Trung Bộ", "TK VII TCN"], ["Chăm-pa", "Sa Huỳnh", "Trung, Nam Trung Bộ", "năm 192"], ["Phù Nam", "Óc Eo", "Nam Bộ", "TK I"]], [110, 95, 130, 65], rh=28), cap="Ba nền văn minh cổ trên đất nước Việt Nam"),
  [(r"So sánh các nền văn minh cổ", r"Lập bảng: văn hóa nền tảng, địa bàn, kinh tế, ảnh hưởng bên ngoài; tìm điểm giống, khác.",
    [(r"Nêu điểm giống và khác nhau giữa văn minh Văn Lang – Âu Lạc với văn minh Chăm-pa, Phù Nam.", [
      r"Giống: đều dựa trên nông nghiệp lúa nước, có nhà nước, đời sống tinh thần phong phú, tín ngưỡng bản địa.",
      r"Khác: Văn Lang – Âu Lạc phát triển chủ yếu từ nội lực bản địa (văn hóa Đông Sơn); Chăm-pa, Phù Nam chịu ảnh hưởng mạnh văn minh Ấn Độ (tôn giáo, chữ viết, kiến trúc), thương nghiệp đường biển phát triển hơn.",
      r"Vậy ba nền văn minh cùng gốc nông nghiệp lúa nước nhưng Văn Lang – Âu Lạc mang tính bản địa đậm nét, còn Chăm-pa, Phù Nam chịu ảnh hưởng Ấn Độ rõ rệt."])]),
   (r"Tính khoảng thời gian", r"Hai năm TCN: lấy năm lớn trừ năm nhỏ; năm TCN – năm CN: $a + b - 1$.",
    [(r"Âu Lạc ra đời năm 208 TCN và bị Triệu Đà thôn tính năm 179 TCN. Nước Âu Lạc tồn tại bao nhiêu năm?", [
      r"Cả hai năm đều TCN ⇒ lấy $208 - 179$.",
      r"$208 - 179 = 29$ năm.",
      r"Vậy nước Âu Lạc tồn tại khoảng 29 năm."])]),
  ]),
 U(r"Bài 16. Cơ sở hình thành và tiến trình phát triển văn minh Đại Việt", [
   r"<b>Văn minh Đại Việt</b> là nền văn minh phát triển trong thời kì độc lập, tự chủ của quốc gia Đại Việt, từ thế kỉ X đến giữa thế kỉ XIX (trước năm 1858), với trung tâm là kinh đô <b>Thăng Long</b>. Tên Đại Việt có từ năm 1054 (vua Lý Thánh Tông).",
   r"<b>Cơ sở hình thành</b>: kế thừa văn minh Văn Lang – Âu Lạc; nền độc lập tự chủ giành được sau chiến thắng <b>Bạch Đằng năm 938</b>; tiếp thu có chọn lọc văn minh Trung Hoa (Nho giáo, chữ Hán, chế độ thi cử) và Ấn Độ (Phật giáo).",
   r"<b>Tiến trình</b>: thời Ngô – Đinh – Tiền Lê (thế kỉ X): định hình; thời <b>Lý – Trần – Hồ</b> (1009 – 1407): phát triển; năm 1010 Lý Công Uẩn dời đô ra Thăng Long; thời <b>Lê sơ</b> (1428 – 1527): phát triển đỉnh cao; thế kỉ XVI – XVIII (Mạc, Lê – Trịnh – Nguyễn, Tây Sơn): tiếp tục phát triển, nhiều yếu tố mới; thời Nguyễn (1802 – 1858): phát triển nhưng dần bộc lộ hạn chế.",
   r"Năm 1858 thực dân Pháp nổ súng xâm lược tại Đà Nẵng, mở đầu quá trình xâm lược Việt Nam ⇒ văn minh Đại Việt kết thúc, chuyển sang giai đoạn tiếp xúc với văn minh phương Tây.",
  ], S(420, 110, tl([("938", "Bạch Đằng,", "mở nền tự chủ"), ("1010", "dời đô", "ra Thăng Long"), ("1054", "quốc hiệu", "Đại Việt"), ("1428", "nhà Lê sơ", "thành lập"), ("1858", "Pháp", "xâm lược")], W=420), cap="Một số mốc của văn minh Đại Việt"),
  [(r"Sắp xếp mốc thời gian", r"Sắp xếp sự kiện theo năm tăng dần; năm cùng thế kỉ so sánh trực tiếp.",
    [(r"Sắp xếp theo thứ tự thời gian: Lý Công Uẩn dời đô ra Thăng Long; chiến thắng Bạch Đằng của Ngô Quyền; Lê Lợi lập nhà Lê sơ; đổi quốc hiệu là Đại Việt.", [
      r"Bạch Đằng: 938; dời đô: 1010; quốc hiệu Đại Việt: 1054; nhà Lê sơ: 1428.",
      r"Sắp theo năm tăng dần: 938 &lt; 1010 &lt; 1054 &lt; 1428.",
      r"Vậy thứ tự là: Bạch Đằng (938) → dời đô (1010) → quốc hiệu Đại Việt (1054) → nhà Lê sơ (1428)."])]),
   (r"Tính khoảng thời gian, xác định thế kỉ", r"Năm sau trừ năm trước; thế kỉ = (phần nguyên của năm : 100) + 1 nếu có dư.",
    [(r"Từ năm dời đô ra Thăng Long (1010) đến năm 2010 (Đại lễ kỉ niệm) là bao nhiêu năm? Năm 1010 thuộc thế kỉ nào?", [
      r"$2010 - 1010 = 1000$ năm.",
      r"$1010 : 100 = 10$ dư 10 ⇒ thế kỉ XI.",
      r"Vậy đến năm 2010 Thăng Long tròn 1000 năm; năm 1010 thuộc thế kỉ XI."])]),
  ]),
 U(r"Bài 17. Một số thành tựu của văn minh Đại Việt", [
   r"<b>Chính trị – luật pháp</b>: nhà nước quân chủ trung ương tập quyền, ngày càng hoàn chỉnh (đỉnh cao thời Lê Thánh Tông). Bộ luật thành văn đầu tiên: <b>Hình thư</b> (1042, thời Lý); thời Trần có Hình luật; thời Lê sơ có <b>Quốc triều hình luật</b> (Luật Hồng Đức); thời Nguyễn có <b>Hoàng Việt luật lệ</b> (Luật Gia Long, 1815).",
   r"<b>Kinh tế</b>: nông nghiệp lúa nước – khai hoang, đắp đê (thời Trần đặt chức <b>Hà đê sứ</b> năm 1248, đắp đê «quai vạc»), chính sách «ngụ binh ư nông»; thủ công nghiệp: gốm Bát Tràng, Chu Đậu, dệt, đúc đồng; thương nghiệp: cảng <b>Vân Đồn</b> (1149), Thăng Long, Phố Hiến, <b>Hội An</b> (thế kỉ XVII – XVIII).",
   r"<b>Giáo dục – khoa cử</b>: năm 1070 lập <b>Văn Miếu</b>, năm 1075 mở khoa thi đầu tiên, năm 1076 lập <b>Quốc Tử Giám</b>. Thời Lê sơ năm 1484 dựng bia tiến sĩ ở Văn Miếu. <b>Tư tưởng – tôn giáo</b>: tư tưởng yêu nước; Phật giáo thịnh thời Lý – Trần (Thiền phái Trúc Lâm của Trần Nhân Tông), Nho giáo chiếm địa vị độc tôn thời Lê sơ; tín ngưỡng dân gian.",
   r"<b>Chữ viết – văn học – sử học</b>: chữ Hán và <b>chữ Nôm</b>; tác phẩm: <i>Nam quốc sơn hà</i>, <i>Hịch tướng sĩ</i>, <i>Bình Ngô đại cáo</i> (1428), <i>Truyện Kiều</i>. Sử học: <i>Đại Việt sử kí</i> (Lê Văn Hưu, 1272), <i>Đại Việt sử kí toàn thư</i> (Ngô Sĩ Liên, 1479). Y học: Tuệ Tĩnh, Hải Thượng Lãn Ông. <b>Nghệ thuật</b>: chùa Một Cột (1049), tháp Phổ Minh, thành nhà Hồ (1397), kinh thành Huế; chèo, tuồng, múa rối nước.",
  ], S(420, 150, table(10, 10, [["Năm", "Thành tựu", "Triều đại"], ["1042", "bộ luật Hình thư", "Lý"], ["1070", "lập Văn Miếu", "Lý"], ["1075", "khoa thi đầu tiên", "Lý"], ["1272", "Đại Việt sử kí", "Trần"], ["1479", "Đại Việt sử kí toàn thư", "Lê sơ"]], [60, 240, 100]), cap="Một số thành tựu văn minh Đại Việt"),
  [(r"Phân loại thành tựu theo lĩnh vực", r"Xác định thành tựu thuộc chính trị – luật pháp, kinh tế, giáo dục, văn học – sử học hay nghệ thuật.",
    [(r"Xếp các thành tựu sau theo lĩnh vực: Quốc triều hình luật; Quốc Tử Giám; gốm Chu Đậu; <i>Đại Việt sử kí toàn thư</i>; chùa Một Cột.", [
      r"Luật pháp: Quốc triều hình luật.",
      r"Giáo dục: Quốc Tử Giám.",
      r"Kinh tế (thủ công nghiệp): gốm Chu Đậu.",
      r"Sử học: <i>Đại Việt sử kí toàn thư</i>; kiến trúc: chùa Một Cột.",
      r"Vậy năm thành tựu lần lượt thuộc luật pháp, giáo dục, thủ công nghiệp, sử học, kiến trúc."])]),
   (r"Đánh giá ý nghĩa văn minh Đại Việt", r"Nêu thành tựu → khẳng định bản lĩnh, tính độc lập, sáng tạo → ý nghĩa đối với hôm nay.",
    [(r"Việc sáng tạo và sử dụng chữ Nôm có ý nghĩa gì?", [
      r"Chữ Nôm do người Việt sáng tạo trên cơ sở chữ Hán để ghi tiếng Việt.",
      r"Nhiều tác phẩm văn học lớn viết bằng chữ Nôm (<i>Quốc âm thi tập</i>, <i>Truyện Kiều</i>), làm phong phú văn học dân tộc.",
      r"Thể hiện ý thức độc lập, tự chủ về văn hóa, tinh thần sáng tạo của dân tộc.",
      r"Vậy chữ Nôm là thành tựu khẳng định bản lĩnh văn hóa và ý thức tự chủ của người Việt."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 7 =====================
CH(r"Chủ đề 7. Cộng đồng các dân tộc Việt Nam", [
  r"Việt Nam có 54 dân tộc thuộc 5 ngữ hệ; dân tộc Kinh chiếm khoảng 85,3% dân số (Tổng điều tra 2019).",
  r"Đời sống vật chất, tinh thần đa dạng, thống nhất trong đa dạng.",
  r"Khối đại đoàn kết dân tộc là nhân tố quyết định thắng lợi trong dựng nước và giữ nước; chính sách dân tộc của Đảng, Nhà nước.",
 ], [
 U(r"Bài 18. Các dân tộc trên đất nước Việt Nam", [
   r"<b>Thành phần dân tộc</b>: Việt Nam có <b>54 dân tộc</b>. Theo Tổng điều tra dân số năm 2019, dân tộc <b>Kinh</b> chiếm khoảng <b>85,3%</b>; 53 dân tộc thiểu số chiếm khoảng 14,7%. Dân tộc thiểu số đông dân: Tày, Thái, Mường, Khơ-me, Hoa, Nùng, Mông…",
   r"<b>Phân loại theo ngôn ngữ</b>: 5 ngữ hệ – <b>Nam Á</b> (nhóm Việt – Mường, Môn – Khơ-me), <b>Thái – Ka-đai</b> (nhóm Tày – Thái, Ka-đai), <b>Mông – Dao</b>, <b>Nam Đảo</b> (Gia-rai, Ê-đê, Chăm…), <b>Hán – Tạng</b> (nhóm Hán, Tạng – Miến); gồm 8 nhóm ngôn ngữ.",
   r"<b>Đời sống vật chất</b>: người Kinh chủ yếu trồng lúa nước ở đồng bằng; các dân tộc miền núi làm nương rẫy, ruộng bậc thang, chăn nuôi, khai thác lâm sản; nhiều nghề thủ công (dệt thổ cẩm, đan lát). Nhà ở: người Kinh ở nhà trệt; nhiều dân tộc miền núi ở <b>nhà sàn</b>; Tây Nguyên có nhà rông. Trang phục, ẩm thực mang bản sắc riêng.",
   r"<b>Đời sống tinh thần</b>: tín ngưỡng thờ cúng tổ tiên, thờ đa thần (vạn vật hữu linh); tôn giáo: Phật giáo, Công giáo, Hồi giáo…; lễ hội (lễ hội Gầu Tào của người Mông, Ok Om Bok của người Khơ-me, lễ cúng cơm mới), kho tàng văn học dân gian, sử thi Tây Nguyên (Đăm San), cồng chiêng.",
  ], S(420, 150, R(10, 125, 400, 14, "s thin"), R(10, 125, 341, 14, "s f1"), T(180, 118, "Kinh ≈ 85,3%", "t sm b"), T(382, 118, "≈ 14,7%", "t sm"),
       tree("54 dân tộc – 5 ngữ hệ", [("Nam Á", ""), ("Thái–Ka-đai", ""), ("Mông–Dao", ""), ("Nam Đảo", ""), ("Hán–Tạng", "")], W=420, y0=4, rw=180), cap="Cơ cấu dân tộc Việt Nam (năm 2019)"),
  [(r"Xác định ngữ hệ của dân tộc", r"Nhớ các nhóm tiêu biểu: Việt – Mường, Môn – Khơ-me (Nam Á); Tày – Thái (Thái – Ka-đai); Mông, Dao (Mông – Dao); Chăm, Ê-đê, Gia-rai (Nam Đảo); Hoa (Hán – Tạng).",
    [(r"Các dân tộc Kinh, Thái, Ê-đê, Hoa thuộc ngữ hệ nào?", [
      r"Kinh thuộc nhóm Việt – Mường ⇒ ngữ hệ Nam Á.",
      r"Thái thuộc nhóm Tày – Thái ⇒ ngữ hệ Thái – Ka-đai.",
      r"Ê-đê ⇒ ngữ hệ Nam Đảo; Hoa ⇒ ngữ hệ Hán – Tạng.",
      r"Vậy Kinh – Nam Á, Thái – Thái – Ka-đai, Ê-đê – Nam Đảo, Hoa – Hán – Tạng."])]),
   (r"Tính số dân theo tỉ lệ", r"Số dân của nhóm = tổng dân số × tỉ lệ phần trăm.",
    [(r"Năm 2019 dân số Việt Nam khoảng 96,2 triệu người, dân tộc Kinh chiếm 85,3%. Tính gần đúng số người Kinh và số người dân tộc thiểu số.", [
      r"Người Kinh: $96{,}2 \times 85{,}3\% \approx 82{,}1$ triệu người.",
      r"Dân tộc thiểu số: $96{,}2 - 82{,}1 \approx 14{,}1$ triệu người.",
      r"Vậy năm 2019 có khoảng 82,1 triệu người Kinh và khoảng 14,1 triệu người dân tộc thiểu số."])]),
  ]),
 U(r"Bài 19. Khối đại đoàn kết dân tộc trong lịch sử Việt Nam", [
   r"<b>Cơ sở hình thành</b>: cùng chung sống trên một lãnh thổ, cùng nguồn gốc (truyền thuyết «Con Rồng cháu Tiên», «bọc trăm trứng»); nhu cầu trị thủy, làm thủy lợi và chống ngoại xâm buộc các cộng đồng phải đoàn kết; giao lưu kinh tế – văn hóa lâu đời.",
   r"<b>Vai trò trong dựng nước và giữ nước</b>: đoàn kết là nhân tố quyết định thắng lợi của các cuộc kháng chiến – khởi nghĩa Hai Bà Trưng (năm 40), kháng chiến chống Tống thời Lý (1075 – 1077) có sự tham gia của các tù trưởng miền núi, ba lần chống Mông – Nguyên thời Trần (thế kỉ XIII), khởi nghĩa Lam Sơn (1418 – 1427), Mặt trận Việt Minh (1941) lãnh đạo Cách mạng tháng Tám 1945, các cuộc kháng chiến chống Pháp, chống Mỹ.",
   r"<b>Chính sách dân tộc</b> của Đảng và Nhà nước hiện nay: các dân tộc <b>bình đẳng, đoàn kết, tôn trọng, giúp nhau cùng phát triển</b> (Hiến pháp 2013, Điều 5); ưu tiên phát triển kinh tế – xã hội vùng dân tộc thiểu số, miền núi; bảo tồn ngôn ngữ, văn hóa các dân tộc; <b>Mặt trận Tổ quốc Việt Nam</b> là liên minh chính trị, tổ chức của khối đại đoàn kết.",
   r"Tư tưởng Hồ Chí Minh: «Đoàn kết, đoàn kết, đại đoàn kết – Thành công, thành công, đại thành công». Ngày hội Đại đoàn kết toàn dân tộc: <b>18 – 11</b> (ngày thành lập Mặt trận dân tộc thống nhất đầu tiên, năm 1930). Học sinh cần tôn trọng sự khác biệt, chống kì thị, giúp đỡ bạn bè các dân tộc.",
  ], S(420, 110, tl([("40", "Hai Bà", "Trưng"), ("1075–1077", "chống Tống", "thời Lý"), ("TK XIII", "chống", "Mông – Nguyên"), ("1418–1427", "khởi nghĩa", "Lam Sơn"), ("1941", "Mặt trận", "Việt Minh")], W=420), cap="Đại đoàn kết dân tộc qua các thời kì"),
  [(r"Chứng minh vai trò của khối đại đoàn kết", r"Chọn sự kiện → nêu biểu hiện đoàn kết (các tầng lớp, các dân tộc tham gia) → kết quả.",
    [(r"Chứng minh khối đoàn kết các dân tộc góp phần vào thắng lợi của khởi nghĩa Lam Sơn (1418 – 1427).", [
      r"Khởi nghĩa nổ ra ở vùng miền núi Thanh Hóa, được đồng bào Mường, Thái… che chở, tiếp tế lương thực.",
      r"Hội thề Lũng Nhai (1416) tập hợp hào kiệt nhiều nơi; nhân dân cả nước hưởng ứng, cung cấp lực lượng.",
      r"Nhờ đó nghĩa quân vượt qua khó khăn, đánh thắng quân Minh, giành lại độc lập năm 1427.",
      r"Vậy sự đoàn kết giữa các dân tộc và tầng lớp nhân dân là nhân tố quan trọng đưa khởi nghĩa Lam Sơn đến thắng lợi."])]),
   (r"Tính khoảng thời gian giữa các sự kiện", r"Năm sau trừ năm trước.",
    [(r"Từ khởi nghĩa Hai Bà Trưng (năm 40) đến khi thành lập Mặt trận Việt Minh (1941) là bao nhiêu năm?", [
      r"Cả hai năm đều thuộc Công nguyên ⇒ lấy năm sau trừ năm trước.",
      r"$1941 - 40 = 1901$ năm.",
      r"Vậy hai sự kiện cách nhau 1901 năm."])]),
  ]),
 ]),
]
G = {"10": G10}
