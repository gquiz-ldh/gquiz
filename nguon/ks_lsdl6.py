# Sổ tay Lịch sử và Địa lí 6 (Kết nối tri thức với cuộc sống, GDPT 2018)
from ku_common import *
from ks_van6 import CH, boxes, tree
from ks_anh6 import timeline, two
SUBJ = "Lịch sử và Địa lí"

def globe(cx=180, cy=62, r=46):
    out = C(cx, cy, r, "s f2")
    for k in (-2, -1, 1, 2): y = cy - k * r / 3; w = math.sqrt(max(0, r * r - (y - cy) ** 2)); out += L(cx - w, y, cx + w, y, "s thin")
    out += L(cx - r, cy, cx + r, cy, "s a") + E(cx, cy, r / 2.4, r, "s thin") + L(cx, cy - r, cx, cy + r, "s a")
    return out

G6 = [
# ===================== PHÂN MÔN LỊCH SỬ =====================
CH(r"Lịch sử – Chương 1. Vì sao phải học lịch sử?", [
  r"Lịch sử là những gì đã diễn ra trong quá khứ; môn Lịch sử nghiên cứu, phục dựng quá khứ loài người.",
  r"Các nguồn sử liệu: hiện vật, chữ viết, truyền miệng, gốc và phái sinh.",
  r"Cách tính thời gian: âm lịch, dương lịch, Công lịch; thập kỉ, thế kỉ, thiên niên kỉ.",
 ], [
 U(r"Lịch sử và cuộc sống. Dựa vào đâu để biết lịch sử?", [
   r"<b>Lịch sử</b> là tất cả những gì đã xảy ra trong quá khứ. <b>Môn Lịch sử</b> tìm hiểu, phục dựng quá khứ của loài người.",
   r"Học lịch sử để biết cội nguồn dân tộc, hiểu hiện tại, rút kinh nghiệm cho tương lai.",
   r"<b>Tư liệu hiện vật</b>: di tích, đồ vật (trống đồng, rìu đá…). <b>Tư liệu chữ viết</b>: văn bia, sách, bản khắc. <b>Tư liệu truyền miệng</b>: truyền thuyết, ca dao.",
   r"<b>Tư liệu gốc</b> ra đời vào thời điểm diễn ra sự kiện, đáng tin cậy nhất; <b>tư liệu phái sinh</b> được biên soạn lại sau đó.",
  ], S(360, 130, tree("Tư liệu lịch sử", [("Hiện vật", "trống đồng"), ("Chữ viết", "văn bia"), ("Truyền miệng", "truyền thuyết")]), cap="Ba loại tư liệu lịch sử"),
  [(r"Phân loại tư liệu lịch sử", r"Xác định tư liệu là đồ vật – di tích (hiện vật), văn bản (chữ viết) hay lời kể (truyền miệng); xét thời điểm ra đời để biết là gốc hay phái sinh.",
    [(r"Cho các tư liệu: (1) Trống đồng Ngọc Lũ; (2) Bia Tiến sĩ ở Văn Miếu; (3) Truyền thuyết Thánh Gióng; (4) Sách giáo khoa Lịch sử 6. Hãy phân loại.", [
      r"(1) Trống đồng là đồ vật người xưa để lại ⇒ tư liệu hiện vật (gốc).",
      r"(2) Bia đá khắc chữ ⇒ tư liệu chữ viết (gốc).",
      r"(3) Truyền thuyết được kể lại qua nhiều đời ⇒ tư liệu truyền miệng.",
      r"(4) Sách giáo khoa được biên soạn sau này ⇒ tư liệu chữ viết phái sinh.",
      r"Vậy: hiện vật (1); chữ viết (2), (4); truyền miệng (3)."])]),
  ]),
 U(r"Thời gian trong lịch sử", [
   r"<b>Âm lịch</b> tính theo chu kì Mặt Trăng quay quanh Trái Đất; <b>dương lịch</b> tính theo chu kì Trái Đất quay quanh Mặt Trời.",
   r"<b>Công lịch</b> lấy năm tương truyền Chúa Giê-su ra đời làm năm 1 Công nguyên (CN). Trước đó là <b>trước Công nguyên (TCN)</b>; không có năm 0.",
   r"1 thập kỉ = 10 năm; 1 thế kỉ = 100 năm; 1 thiên niên kỉ = 1000 năm. Thế kỉ I gồm các năm 1 – 100; thế kỉ XXI gồm các năm 2001 – 2100.",
   r"Khoảng cách giữa năm $a$ TCN và năm $b$ CN là $a + b - 1$ năm (vì không có năm 0); giữa hai năm cùng CN là $b - a$.",
  ], S(360, 110, Ar(20, 60, 345, 60, "s"), L(180, 48, 180, 72, "s a"), T(180, 28, "Năm 1 (CN)", "t b"), T(90, 90, "TCN: càng xa càng lớn", "t sm"), T(270, 90, "CN: tăng dần", "t sm"), D(100, 60), T(100, 45, "179 TCN", "t sm"), D(300, 60), T(300, 45, "938", "t sm"), cap="Trục thời gian Công lịch"),
  [(r"Tính khoảng thời gian", r"Cùng CN: lấy năm sau trừ năm trước. Một năm TCN và một năm CN: cộng hai số rồi trừ 1. Đến nay: lấy năm hiện tại trừ năm sự kiện.",
    [(r"Năm 179 TCN Triệu Đà chiếm Âu Lạc; năm 938 Ngô Quyền đánh tan quân Nam Hán. Hai sự kiện cách nhau bao nhiêu năm? Năm 938 thuộc thế kỉ nào?", [
      r"Một năm TCN, một năm CN ⇒ khoảng cách là $179 + 938 - 1 = 1116$ năm.",
      r"Thế kỉ X gồm các năm 901 – 1000, năm 938 nằm trong khoảng này.",
      r"Vậy hai sự kiện cách nhau 1116 năm; năm 938 thuộc thế kỉ X."])]),
   (r"Xác định thế kỉ của một năm", r"Với năm CN: lấy số năm chia 100, nếu có dư thì cộng thêm 1 (năm tròn trăm thuộc thế kỉ bằng thương).",
    [(r"Năm 40 (khởi nghĩa Hai Bà Trưng) và năm 2000 thuộc thế kỉ nào?", [
      r"Năm 40: $40 : 100 = 0$ dư 40 ⇒ thế kỉ $0 + 1 =$ I.",
      r"Năm 2000: $2000 : 100 = 20$, không dư ⇒ thế kỉ XX.",
      r"Vậy năm 40 thuộc thế kỉ I, năm 2000 thuộc thế kỉ XX."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 2. Thời kì nguyên thủy", [
  r"Quá trình tiến hóa từ vượn người → Người tối cổ → Người tinh khôn.",
  r"Đời sống vật chất, tinh thần và tổ chức xã hội của người nguyên thủy.",
  r"Kim loại xuất hiện làm xã hội nguyên thủy chuyển biến và phân hóa.",
 ], [
 U(r"Nguồn gốc loài người và xã hội nguyên thủy", [
   r"Quá trình tiến hóa: <b>Vượn người</b> (khoảng 5–6 triệu năm trước) → <b>Người tối cổ</b> (khoảng 4 triệu năm trước, biết chế tác công cụ đá) → <b>Người tinh khôn</b> (khoảng 150 000 năm trước, cấu tạo cơ thể như người ngày nay).",
   r"Ở Việt Nam, dấu tích Người tối cổ tìm thấy ở Thẩm Khuyên, Thẩm Hai (Lạng Sơn), Núi Đọ (Thanh Hóa), An Khê (Gia Lai)…",
   r"Tổ chức xã hội: <b>bầy người nguyên thủy</b> → <b>thị tộc</b> (cùng huyết thống) → <b>bộ lạc</b> (nhiều thị tộc). Mọi người cùng làm, cùng hưởng.",
   r"Đời sống: săn bắt, hái lượm → trồng trọt, chăn nuôi; biết dùng lửa, làm đồ gốm, có tín ngưỡng, nghệ thuật (vẽ trên vách hang).",
  ], S(360, 100, boxes([("Vượn người", "~6 triệu năm"), ("Người tối cổ", "~4 triệu năm"), ("Người tinh khôn", "~150 000 năm")], y=28, w=114, gap=6)),
  [(r"Sắp xếp các giai đoạn tiến hóa và tổ chức xã hội", r"Nhớ trình tự: vượn người → Người tối cổ → Người tinh khôn; bầy người → thị tộc → bộ lạc.",
    [(r"Sắp xếp đúng thứ tự: thị tộc, bầy người nguyên thủy, bộ lạc. Nêu đặc điểm của thị tộc.", [
      r"Bầy người nguyên thủy là hình thức sớm nhất, gồm vài gia đình sống quây quần.",
      r"Tiếp đến là thị tộc: những người cùng huyết thống, cùng làm cùng hưởng.",
      r"Nhiều thị tộc sống cạnh nhau, có quan hệ họ hàng hợp thành bộ lạc.",
      r"Vậy thứ tự là: bầy người nguyên thủy → thị tộc → bộ lạc; thị tộc gồm những người cùng huyết thống, làm chung và hưởng thụ bằng nhau."])]),
  ]),
 U(r"Sự chuyển biến và phân hóa của xã hội nguyên thủy", [
   r"Khoảng thiên niên kỉ IV TCN, con người phát hiện ra <b>kim loại</b>: đồng đỏ → đồng thau → sắt.",
   r"Công cụ kim loại giúp khai hoang, mở rộng sản xuất, năng suất tăng ⇒ xuất hiện <b>của cải dư thừa</b>.",
   r"Một số người chiếm hữu của dư thừa thành giàu, xã hội <b>phân hóa giàu – nghèo</b>; gia đình phụ hệ thay thế thị tộc; xã hội nguyên thủy dần tan rã.",
   r"Ở Việt Nam: các nền văn hóa <b>Phùng Nguyên – Đồng Đậu – Gò Mun</b> rồi <b>Đông Sơn</b> (đồ đồng, đồ sắt phát triển).",
  ], S(360, 100, boxes([("Kim loại", "công cụ mới"), ("Dư thừa", "của cải"), ("Phân hóa", "giàu – nghèo")], y=28)),
  [(r"Giải thích chuỗi nguyên nhân – kết quả", r"Trình bày theo chuỗi: công cụ kim loại → năng suất tăng → của dư thừa → tư hữu → phân hóa xã hội.",
    [(r"Vì sao sự xuất hiện của kim loại làm xã hội nguyên thủy tan rã?", [
      r"Công cụ kim loại sắc bén, bền hơn đồ đá ⇒ khai phá được nhiều đất, năng suất tăng.",
      r"Sản phẩm làm ra nhiều hơn nhu cầu ⇒ có của cải dư thừa.",
      r"Người có quyền chiếm phần dư thừa làm của riêng ⇒ xuất hiện tư hữu, giàu nghèo.",
      r"Vậy sự bình đẳng trong thị tộc bị phá vỡ, xã hội nguyên thủy dần tan rã."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 3. Xã hội cổ đại", [
  r"Các quốc gia cổ đại phương Đông: Ai Cập, Lưỡng Hà, Ấn Độ, Trung Quốc – hình thành bên lưu vực các dòng sông lớn.",
  r"Các quốc gia cổ đại phương Tây: Hy Lạp, La Mã – hình thành ven biển Địa Trung Hải.",
 ], [
 U(r"Ai Cập, Lưỡng Hà, Ấn Độ và Trung Quốc cổ đại", [
   r"<b>Điều kiện tự nhiên</b>: ven các con sông lớn (sông Nin; Ơ-phrát và Ti-grơ; sông Ấn, sông Hằng; Hoàng Hà, Trường Giang), đất phù sa màu mỡ, dễ canh tác ⇒ nông nghiệp phát triển sớm.",
   r"<b>Nhà nước</b>: quân chủ chuyên chế, đứng đầu là vua (Pha-ra-ông ở Ai Cập, Thiên tử ở Trung Quốc) nắm mọi quyền lực.",
   r"<b>Thành tựu</b>: Ai Cập – kim tự tháp, chữ tượng hình, hệ đếm thập phân; Lưỡng Hà – chữ hình nêm, bộ luật Ha-mu-ra-bi; Ấn Độ – chữ số (kể cả số 0), Phật giáo; Trung Quốc – giấy, la bàn, thuốc súng, kĩ thuật in.",
   r"Trung Quốc: nhà Tần thống nhất năm 221 TCN (Tần Thủy Hoàng); sau đó là Hán, Tùy, Đường…",
  ], S(360, 130, table(15, 8, [["Quốc gia", "Sông", "Thành tựu"], ["Ai Cập", "Nin", "Kim tự tháp"], ["Lưỡng Hà", "Ơ-phrát, Ti-grơ", "Chữ hình nêm"], ["Ấn Độ", "Ấn, Hằng", "Chữ số, số 0"], ["Trung Quốc", "Hoàng Hà", "Giấy, la bàn"]], [90, 120, 120]), cap="Các quốc gia cổ đại phương Đông"),
  [(r"Nối quốc gia với thành tựu", r"Ghi nhớ mỗi quốc gia 1–2 thành tựu tiêu biểu nhất; dùng điều kiện tự nhiên để giải thích sự ra đời sớm.",
    [(r"Vì sao các quốc gia cổ đại phương Đông đều hình thành ở lưu vực các con sông lớn? Kể một thành tựu của Ai Cập và Ấn Độ.", [
      r"Ven sông có đất phù sa màu mỡ, mềm, dễ làm bằng công cụ còn thô sơ; có nước tưới.",
      r"Nông nghiệp phát triển sớm, cần làm thủy lợi chung ⇒ người dân quần tụ, nhà nước sớm ra đời.",
      r"Thành tựu: Ai Cập có kim tự tháp, chữ tượng hình; Ấn Độ sáng tạo chữ số trong đó có số 0.",
      r"Vậy điều kiện tự nhiên thuận lợi cho nông nghiệp là lí do chính khiến nhà nước hình thành sớm ven các sông lớn."])]),
  ]),
 U(r"Hy Lạp và La Mã cổ đại", [
   r"<b>Điều kiện tự nhiên</b>: nằm ven Địa Trung Hải, nhiều đồi núi, đất canh tác ít nhưng bờ biển khúc khuỷu, nhiều hải cảng ⇒ thủ công nghiệp và thương nghiệp đường biển phát triển.",
   r"<b>Tổ chức nhà nước</b>: Hy Lạp có các <b>thành bang</b>, tiêu biểu là A-ten với nền <b>dân chủ chủ nô</b> (Đại hội nhân dân); La Mã từ cộng hòa chuyển sang <b>đế chế</b>.",
   r"<b>Thành tựu</b>: chữ cái La-tinh, lịch dương, các định lí toán học (Py-ta-go, Ta-lét), đền Pác-tê-nông, đấu trường Cô-li-dê, thế vận hội Ô-lim-pích.",
  ], S(360, 100, two("Phương Đông", "sông lớn – nông nghiệp", "Hy Lạp, La Mã", "biển – thương nghiệp")),
  [(r"So sánh phương Đông và phương Tây cổ đại", r"So sánh theo các tiêu chí: điều kiện tự nhiên, kinh tế chính, thể chế nhà nước.",
    [(r"So sánh điều kiện tự nhiên và kinh tế của Ai Cập với Hy Lạp cổ đại.", [
      r"Ai Cập: ven sông Nin, đồng bằng phù sa màu mỡ ⇒ kinh tế chính là nông nghiệp.",
      r"Hy Lạp: nhiều đồi núi, ít đất trồng trọt nhưng giáp biển, nhiều vịnh ⇒ thủ công nghiệp và buôn bán đường biển phát triển.",
      r"Vậy Ai Cập là nền văn minh sông – nông nghiệp, còn Hy Lạp là nền văn minh biển – thương nghiệp."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 4. Đông Nam Á từ những thế kỉ tiếp giáp đầu Công nguyên đến thế kỉ X", [
  r"Sự ra đời của các quốc gia sơ kì và các vương quốc phong kiến ở Đông Nam Á.",
  r"Giao lưu văn hóa giữa Đông Nam Á với Ấn Độ và Trung Quốc.",
 ], [
 U(r"Các quốc gia ở Đông Nam Á và giao lưu văn hóa", [
   r"Đông Nam Á có khí hậu nhiệt đới gió mùa, nhiều sông lớn, là cầu nối giữa Ấn Độ Dương và Thái Bình Dương ⇒ sớm trồng lúa nước và buôn bán đường biển.",
   r"<b>Quốc gia sơ kì</b> (đầu Công nguyên): Văn Lang – Âu Lạc, Chăm-pa, Phù Nam, các vương quốc ở hải đảo.",
   r"<b>Vương quốc phong kiến</b> (thế kỉ VII – X): Chân Lạp, Sri Vi-giay-a (Sumatra), Ma-ta-ram (Java)…",
   r"<b>Giao lưu văn hóa</b>: tiếp nhận tôn giáo (Phật giáo, Hin-đu giáo), chữ viết (chữ Phạn) và kiến trúc từ Ấn Độ; Nho giáo, chữ Hán từ Trung Quốc – nhưng được bản địa hóa.",
  ], S(360, 110, R(8, 24, 124, 46, "s f1", 8), T(70, 44, "Ấn Độ", "t b"), T(70, 60, "tôn giáo, chữ Phạn", "t sm"), R(228, 24, 124, 46, "s f1", 8), T(290, 44, "Trung Quốc", "t b"), T(290, 60, "Nho giáo, chữ Hán", "t sm"), R(135, 70, 90, 34, "s f2", 8), T(180, 92, "Đông Nam Á", "t b"), Ar(100, 70, 140, 82), Ar(260, 70, 220, 82), cap="Đông Nam Á tiếp nhận văn hóa từ hai nền văn minh lớn"),
  [(r"Nhận biết ảnh hưởng văn hóa", r"Tôn giáo Hin-đu, Phật giáo, chữ Phạn, đền tháp ⇒ ảnh hưởng Ấn Độ; Nho giáo, chữ Hán ⇒ ảnh hưởng Trung Quốc.",
    [(r"Đền Bô-rô-bu-đua (In-đô-nê-xi-a) và tháp Chăm (Việt Nam) cho thấy ảnh hưởng văn hóa nào? Người Đông Nam Á tiếp nhận như thế nào?", [
      r"Bô-rô-bu-đua là đền Phật giáo; tháp Chăm thờ thần Hin-đu giáo ⇒ đều chịu ảnh hưởng Ấn Độ.",
      r"Người Đông Nam Á không tiếp nhận nguyên vẹn mà kết hợp với tín ngưỡng, phong cách bản địa.",
      r"Vậy đây là ảnh hưởng của văn hóa Ấn Độ được tiếp nhận có chọn lọc và bản địa hóa."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 5. Việt Nam từ khoảng thế kỉ VII TCN đến đầu thế kỉ X", [
  r"Nhà nước Văn Lang, Âu Lạc – nhà nước đầu tiên của người Việt.",
  r"Hơn 1000 năm Bắc thuộc và các cuộc đấu tranh giành độc lập.",
  r"Chiến thắng Bạch Đằng năm 938; vương quốc Chăm-pa và Phù Nam.",
 ], [
 U(r"Nhà nước Văn Lang, Âu Lạc", [
   r"<b>Văn Lang</b> (khoảng thế kỉ VII TCN): kinh đô Phong Châu (Phú Thọ), đứng đầu là Hùng Vương, giúp việc có Lạc hầu, Lạc tướng; cả nước chia 15 bộ do Lạc tướng đứng đầu; dưới bộ là chiềng, chạ (Bồ chính).",
   r"<b>Âu Lạc</b> (năm 208 TCN): Thục Phán – An Dương Vương, kinh đô Cổ Loa (Hà Nội), có thành Cổ Loa và nỏ Liên Châu.",
   r"Đời sống: trồng lúa nước, đúc đồng (trống đồng Đông Sơn), ở nhà sàn, ăn trầu, nhuộm răng, thờ cúng tổ tiên, lễ hội.",
   r"Năm 179 TCN, Triệu Đà chiếm Âu Lạc, nước ta bắt đầu thời kì Bắc thuộc.",
  ], S(360, 140, R(120, 8, 120, 26, "s f1", 6), T(180, 26, "Hùng Vương", "t b"), R(40, 52, 110, 26, "s f2", 6), T(95, 70, "Lạc hầu", "t sm"), R(210, 52, 110, 26, "s f2", 6), T(265, 70, "Lạc tướng (bộ)", "t sm"), R(190, 100, 150, 26, "s", 6), T(265, 118, "Bồ chính (chiềng, chạ)", "t sm"), L(180, 34, 95, 52, "s"), L(180, 34, 265, 52, "s"), L(265, 78, 265, 100, "s"), cap="Tổ chức nhà nước Văn Lang"),
  [(r"Vẽ và giải thích sơ đồ tổ chức nhà nước", r"Đặt người đứng đầu ở trên, các chức giúp việc ở giữa, đơn vị cơ sở ở dưới; nhận xét về mức độ đơn giản.",
    [(r"Trình bày tổ chức nhà nước Văn Lang và nhận xét.", [
      r"Đứng đầu là Hùng Vương, nắm mọi quyền hành; giúp việc có Lạc hầu.",
      r"Cả nước chia làm 15 bộ do Lạc tướng cai quản; ở chiềng, chạ có Bồ chính.",
      r"Bộ máy còn đơn giản, chưa có pháp luật và quân đội riêng.",
      r"Vậy nhà nước Văn Lang có tổ chức sơ khai nhưng là nhà nước đầu tiên của người Việt."])]),
  ]),
 U(r"Thời kì Bắc thuộc và các cuộc khởi nghĩa giành độc lập", [
   r"<b>Chính sách cai trị</b> của phong kiến phương Bắc: chia nước ta thành quận, huyện; bóc lột tô thuế, cống nạp nặng nề; đồng hóa (truyền chữ Hán, Nho giáo, ép theo phong tục Hán).",
   r"<b>Các cuộc khởi nghĩa tiêu biểu</b>: Hai Bà Trưng (năm 40), Bà Triệu (248), Lý Bí (542, lập nước Vạn Xuân năm 544), Mai Thúc Loan (713), Phùng Hưng (khoảng 776).",
   r"Nhân dân vẫn giữ tiếng Việt, phong tục (ăn trầu, nhuộm răng, thờ cúng tổ tiên), tiếp thu có chọn lọc văn hóa Hán.",
   r"<b>Bước ngoặt đầu thế kỉ X</b>: Khúc Thừa Dụ giành quyền tự chủ (905); Dương Đình Nghệ đánh quân Nam Hán (931); <b>Ngô Quyền</b> chiến thắng Bạch Đằng (938) bằng trận địa cọc ngầm, chấm dứt hơn 1000 năm Bắc thuộc.",
  ], S(360, 110, timeline([("40", "Hai Bà Trưng"), ("542", "Lý Bí"), ("938", "Bạch Đằng")], 2), cap="Một số mốc đấu tranh giành độc lập"),
  [(r"Lập bảng các cuộc khởi nghĩa", r"Lập bảng theo các cột: thời gian – người lãnh đạo – kết quả/ý nghĩa; sắp xếp theo thứ tự thời gian.",
    [(r"Nêu thời gian, người lãnh đạo và ý nghĩa của chiến thắng Bạch Đằng năm 938.", [
      r"Thời gian: cuối năm 938, trên sông Bạch Đằng.",
      r"Người lãnh đạo: Ngô Quyền, dùng kế cắm cọc gỗ đầu bịt sắt dưới lòng sông, lợi dụng thủy triều nhử địch vào bãi cọc.",
      r"Kết quả: quân Nam Hán thua to, Hoằng Tháo tử trận.",
      r"Vậy chiến thắng Bạch Đằng năm 938 chấm dứt hơn 1000 năm Bắc thuộc, mở ra thời kì độc lập lâu dài của dân tộc."])]),
   (r"Tính thời gian Bắc thuộc", r"Lấy năm kết thúc cộng năm bắt đầu (TCN) rồi trừ 1.",
    [(r"Thời kì Bắc thuộc kéo dài từ năm 179 TCN đến năm 938. Tính số năm.", [
      r"Năm bắt đầu là TCN, năm kết thúc là CN.",
      r"Số năm: $179 + 938 - 1 = 1116$ năm.",
      r"Vậy thời kì Bắc thuộc kéo dài khoảng 1116 năm (hơn 1000 năm)."])]),
  ]),
 U(r"Vương quốc Chăm-pa và Phù Nam", [
   r"<b>Chăm-pa</b>: hình thành từ nước Lâm Ấp (cuối thế kỉ II) ở miền Trung; kinh tế trồng lúa, khai thác lâm sản, buôn bán đường biển; theo Hin-đu giáo, có chữ Chăm cổ (từ chữ Phạn); di sản tiêu biểu: Thánh địa Mỹ Sơn (Quảng Nam).",
   r"<b>Phù Nam</b>: hình thành khoảng thế kỉ I ở Nam Bộ; thương cảng <b>Óc Eo</b> (An Giang) buôn bán sầm uất; theo Hin-đu giáo và Phật giáo; suy yếu và bị Chân Lạp thôn tính vào thế kỉ VII.",
  ], S(360, 100, two("Chăm-pa", "Mỹ Sơn – miền Trung", "Phù Nam", "Óc Eo – Nam Bộ")),
  [(r"So sánh hai vương quốc", r"So sánh theo vị trí, thời gian ra đời, kinh tế, văn hóa tiêu biểu.",
    [(r"Nêu điểm giống nhau về kinh tế và văn hóa của Chăm-pa và Phù Nam.", [
      r"Cả hai đều trồng lúa nước và phát triển buôn bán đường biển (giáp biển, có hải cảng).",
      r"Cả hai đều chịu ảnh hưởng văn hóa Ấn Độ: Hin-đu giáo, chữ viết gốc Phạn, kiến trúc đền tháp.",
      r"Vậy Chăm-pa và Phù Nam giống nhau ở nền kinh tế nông nghiệp – thương nghiệp biển và văn hóa ảnh hưởng Ấn Độ."])]),
  ]),
 ]),
# ===================== PHÂN MÔN ĐỊA LÍ =====================
CH(r"Địa lí – Chương 1. Bản đồ: phương tiện thể hiện bề mặt Trái Đất", [
  r"Hệ thống kinh, vĩ tuyến và tọa độ địa lí.",
  r"Kí hiệu, chú giải, tỉ lệ bản đồ; tìm đường đi trên bản đồ; lược đồ trí nhớ.",
 ], [
 U(r"Hệ thống kinh, vĩ tuyến. Tọa độ địa lí", [
   r"<b>Kinh tuyến</b>: đường nối hai cực Bắc – Nam. Kinh tuyến gốc ($0^\circ$) đi qua đài thiên văn Grin-uých (Anh). Bên phải là kinh tuyến Đông, bên trái là kinh tuyến Tây.",
   r"<b>Vĩ tuyến</b>: vòng tròn vuông góc với kinh tuyến. Vĩ tuyến gốc ($0^\circ$) là <b>Xích đạo</b>, chia Trái Đất thành bán cầu Bắc và bán cầu Nam.",
   r"<b>Tọa độ địa lí</b> của một điểm gồm <b>vĩ độ</b> (khoảng cách từ điểm đó đến Xích đạo) và <b>kinh độ</b> (khoảng cách đến kinh tuyến gốc). Ví dụ: Hà Nội $(21^\circ B; 105^\circ Đ)$.",
  ], S(360, 130, globe(), T(250, 64, "Xích đạo 0°", "t sm a", "start"), T(180, 128, "Kinh tuyến gốc 0°", "t sm a"), T(180, 12, "Cực Bắc", "t sm"), cap="Kinh tuyến và vĩ tuyến"),
  [(r"Đọc tọa độ địa lí", r"Viết vĩ độ trước (Bắc/Nam), kinh độ sau (Đông/Tây). Điểm nằm trên Xích đạo có vĩ độ $0^\circ$, trên kinh tuyến gốc có kinh độ $0^\circ$.",
    [(r"Điểm A nằm trên vĩ tuyến $20^\circ$ ở bán cầu Bắc và kinh tuyến $100^\circ$ ở phía Đông. Viết tọa độ của A. A thuộc bán cầu nào?", [
      r"Vĩ độ của A là $20^\circ B$, kinh độ là $100^\circ Đ$.",
      r"Viết tọa độ: $A(20^\circ B; 100^\circ Đ)$.",
      r"A ở phía bắc Xích đạo và phía đông kinh tuyến gốc.",
      r"Vậy A có tọa độ $(20^\circ B; 100^\circ Đ)$, thuộc bán cầu Bắc và bán cầu Đông."])]),
  ]),
 U(r"Kí hiệu, chú giải và tỉ lệ bản đồ. Tìm đường đi", [
   r"<b>Kí hiệu bản đồ</b>: kí hiệu điểm (sân bay, mỏ), kí hiệu đường (sông, ranh giới, đường giao thông), kí hiệu diện tích (vùng trồng lúa, rừng). <b>Bảng chú giải</b> giải thích ý nghĩa các kí hiệu.",
   r"<b>Tỉ lệ bản đồ</b> cho biết mức thu nhỏ: tỉ lệ $1 : 100\,000$ nghĩa là 1 cm trên bản đồ ứng với $100\,000$ cm $= 1$ km ngoài thực tế.",
   r"Khoảng cách thực tế $=$ khoảng cách trên bản đồ $\times$ mẫu số tỉ lệ (rồi đổi đơn vị).",
   r"Tìm đường đi: xác định điểm đi, điểm đến, hướng (dựa vào kinh, vĩ tuyến hoặc mũi tên chỉ hướng bắc), chọn đường ngắn và thuận tiện, đo khoảng cách theo tỉ lệ.",
  ], S(360, 110, L(20, 70, 320, 70, "s"), *[L(20 + i * 50, 64, 20 + i * 50, 76, "s") for i in range(7)], R(20, 64, 50, 6, "s f1"), R(120, 64, 50, 6, "s f1"), R(220, 64, 50, 6, "s f1"), T(20, 92, "0", "t sm"), T(70, 92, "1 km", "t sm"), T(170, 92, "3 km", "t sm"), T(270, 92, "5 km", "t sm"), T(180, 40, "Tỉ lệ thước: mỗi đoạn 1 cm = 1 km", "t sm"), cap="Thước tỉ lệ ứng với tỉ lệ 1 : 100 000"),
  [(r"Tính khoảng cách thực tế từ bản đồ", r"Nhân khoảng cách đo được (cm) với mẫu số tỉ lệ được số cm thực tế; chia $100\,000$ để đổi ra km.",
    [(r"Trên bản đồ tỉ lệ $1 : 6\,000\,000$, khoảng cách từ Hà Nội đến Hải Phòng đo được 1,7 cm. Tính khoảng cách thực tế (km).", [
      r"Khoảng cách thực tế $= 1{,}7 \times 6\,000\,000 = 10\,200\,000$ cm.",
      r"Đổi ra km: $10\,200\,000 : 100\,000 = 102$ km.",
      r"Vậy khoảng cách thực tế từ Hà Nội đến Hải Phòng khoảng 102 km."])]),
   (r"Tính khoảng cách trên bản đồ", r"Đổi khoảng cách thực tế ra cm rồi chia cho mẫu số tỉ lệ.",
    [(r"Hai địa điểm cách nhau 15 km. Trên bản đồ tỉ lệ $1 : 500\,000$ chúng cách nhau bao nhiêu cm?", [
      r"Đổi $15$ km $= 1\,500\,000$ cm.",
      r"Khoảng cách trên bản đồ $= 1\,500\,000 : 500\,000 = 3$ cm.",
      r"Vậy trên bản đồ hai địa điểm cách nhau 3 cm."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 2. Trái Đất: hành tinh của hệ Mặt Trời", [
  r"Vị trí, hình dạng, kích thước Trái Đất.",
  r"Chuyển động tự quay quanh trục và quanh Mặt Trời cùng các hệ quả.",
  r"Xác định phương hướng ngoài thực địa.",
 ], [
 U(r"Trái Đất trong hệ Mặt Trời. Chuyển động tự quay quanh trục", [
   r"Trái Đất là hành tinh thứ <b>3</b> theo thứ tự xa dần Mặt Trời, có dạng <b>hình cầu</b>, bán kính Xích đạo khoảng $6\,378$ km.",
   r"Trái Đất tự quay quanh trục theo hướng <b>từ tây sang đông</b>, một vòng hết <b>24 giờ</b>; trục nghiêng $66^\circ 33'$ so với mặt phẳng quỹ đạo.",
   r"<b>Hệ quả</b>: ngày đêm luân phiên; giờ trên Trái Đất khác nhau (chia 24 múi giờ, mỗi múi rộng $15^\circ$ kinh tuyến); sự lệch hướng chuyển động của các vật (bán cầu Bắc lệch phải, bán cầu Nam lệch trái).",
   r"Việt Nam thuộc múi giờ số <b>7</b>: giờ Việt Nam = giờ GMT + 7.",
  ], S(360, 120, C(70, 60, 26, "s f1"), T(70, 64, "Mặt Trời", "t sm"), Ar(100, 60, 160, 60), T(130, 50, "ánh sáng", "t sm"), C(220, 60, 40, "s f2"), P([(220 + 40 * math.sin(math.radians(a)), 60 - 40 * math.cos(math.radians(a))) for a in range(0, 181, 15)], "s f1 thin"), T(242, 64, "Ngày", "t sm"), T(200, 64, "Đêm", "t sm"), cap="Nửa được chiếu sáng là ngày, nửa kia là đêm"),
  [(r"Tính giờ ở các múi giờ", r"Đi về phía đông thì cộng, về phía tây thì trừ số múi giờ chênh lệch; giờ địa phương $=$ giờ GMT $\pm$ số múi.",
    [(r"Khi ở Luân Đôn (múi 0) là 8 giờ sáng thì ở Hà Nội (múi 7) và Tô-ky-ô (múi 9) là mấy giờ?", [
      r"Hà Nội ở phía đông, chênh 7 múi ⇒ $8 + 7 = 15$ giờ.",
      r"Tô-ky-ô chênh 9 múi ⇒ $8 + 9 = 17$ giờ.",
      r"Vậy lúc đó Hà Nội là 15 giờ, Tô-ky-ô là 17 giờ cùng ngày."])]),
  ]),
 U(r"Chuyển động quanh Mặt Trời. Xác định phương hướng", [
   r"Trái Đất chuyển động quanh Mặt Trời theo quỹ đạo hình elip, hướng <b>từ tây sang đông</b>, một vòng hết khoảng <b>365 ngày 6 giờ</b>; trục luôn nghiêng và không đổi hướng.",
   r"<b>Hệ quả</b>: sinh ra các <b>mùa</b> (hai bán cầu có mùa trái ngược nhau); hiện tượng ngày đêm dài ngắn khác nhau theo mùa và theo vĩ độ.",
   r"Các ngày đặc biệt: 21/3 (xuân phân) và 23/9 (thu phân) ngày dài bằng đêm; 22/6 (hạ chí) bán cầu Bắc có ngày dài nhất; 22/12 (đông chí) ngày ngắn nhất.",
   r"Xác định phương hướng ngoài thực địa: dùng <b>la bàn</b> (kim chỉ hướng bắc) hoặc quan sát <b>Mặt Trời</b> (mọc ở hướng đông, lặn ở hướng tây).",
  ], S(360, 120, E(180, 60, 130, 42, "s thin"), C(180, 60, 18, "s f1"), T(180, 64, "MT", "t sm"), C(50, 60, 9, "s f2"), T(50, 90, "22/6", "t sm"), C(310, 60, 9, "s f2"), T(310, 90, "22/12", "t sm"), C(180, 18, 9, "s f2"), T(222, 22, "23/9", "t sm"), C(180, 102, 9, "s f2"), T(222, 112, "21/3", "t sm"), cap="Vị trí Trái Đất vào các ngày đặc biệt"),
  [(r"Xác định phương hướng nhờ Mặt Trời", r"Buổi sáng đứng giang tay, tay phải chỉ hướng Mặt Trời mọc (đông) thì tay trái là tây, trước mặt là bắc, sau lưng là nam.",
    [(r"Buổi sáng, em đứng giơ tay phải về phía Mặt Trời mọc. Hãy xác định các hướng còn lại.", [
      r"Mặt Trời mọc ở hướng đông ⇒ tay phải chỉ hướng đông.",
      r"Tay trái chỉ hướng ngược lại ⇒ hướng tây.",
      r"Trước mặt là hướng bắc, sau lưng là hướng nam.",
      r"Vậy: phải – đông, trái – tây, trước mặt – bắc, sau lưng – nam."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 3. Cấu tạo của Trái Đất. Vỏ Trái Đất", [
  r"Cấu tạo Trái Đất gồm ba lớp; các mảng kiến tạo.",
  r"Quá trình nội sinh, ngoại sinh; động đất, núi lửa; các dạng địa hình và khoáng sản.",
 ], [
 U(r"Cấu tạo Trái Đất. Động đất và núi lửa", [
   r"Trái Đất gồm 3 lớp: <b>vỏ Trái Đất</b> (dày 5 – 70 km, rắn chắc), <b>man-ti</b> (dày gần 3000 km, quánh dẻo đến rắn), <b>nhân</b> (lỏng ở ngoài, rắn ở trong, nhiệt độ tới khoảng $5000^\circ C$).",
   r"Vỏ Trái Đất được ghép bởi các <b>mảng kiến tạo</b>; các mảng di chuyển tách xa hoặc xô vào nhau.",
   r"<b>Nội sinh</b> (sinh ra từ bên trong): làm uốn nếp, đứt gãy, tạo núi, gây động đất, núi lửa. <b>Ngoại sinh</b> (bên ngoài): phong hóa, xâm thực, bồi tụ, làm san bằng địa hình.",
   r"Động đất, núi lửa thường xảy ra ở nơi tiếp xúc các mảng kiến tạo (vành đai lửa Thái Bình Dương).",
  ], S(360, 130, C(120, 65, 58, "s f2"), C(120, 65, 38, "s f1"), C(120, 65, 18, "s"), T(230, 22, "Vỏ Trái Đất", "t sm", "start"), T(230, 62, "Man-ti", "t sm", "start"), T(230, 102, "Nhân", "t sm", "start"), L(176, 18, 226, 18, "s thin"), L(150, 58, 226, 58, "s thin"), L(130, 98, 226, 98, "s thin"), cap="Ba lớp cấu tạo của Trái Đất"),
  [(r"Phân biệt nội sinh và ngoại sinh", r"Xét nguồn năng lượng: từ trong lòng đất ⇒ nội sinh; từ Mặt Trời, gió, nước, sinh vật ⇒ ngoại sinh.",
    [(r"Các hiện tượng sau do quá trình nào: (1) núi lửa phun trào; (2) gió bào mòn đá thành nấm đá; (3) động đất; (4) sông bồi đắp phù sa?", [
      r"(1) và (3) do năng lượng trong lòng đất ⇒ nội sinh.",
      r"(2) do gió, (4) do dòng chảy ⇒ ngoại sinh.",
      r"Vậy (1), (3) là nội sinh; (2), (4) là ngoại sinh."])]),
  ]),
 U(r"Các dạng địa hình chính. Khoáng sản. Lát cắt địa hình", [
   r"<b>Núi</b>: cao trên 500 m so với mực nước biển (núi thấp dưới 1000 m, trung bình 1000 – 2000 m, cao trên 2000 m). <b>Đồi</b>: cao dưới 200 m so với vùng xung quanh, đỉnh tròn, sườn thoải.",
   r"<b>Cao nguyên</b>: cao trên 500 m, bề mặt bằng phẳng hoặc gợn sóng, sườn dốc. <b>Đồng bằng</b>: thấp, bằng phẳng, thường dưới 200 m.",
   r"<b>Độ cao tuyệt đối</b> tính từ mực nước biển; <b>độ cao tương đối</b> tính từ chân núi (vùng xung quanh).",
   r"<b>Khoáng sản</b>: năng lượng (than, dầu mỏ), kim loại (sắt, đồng), phi kim loại (đá vôi, apatit). Khoáng sản có hạn nên phải khai thác hợp lí.",
   r"Trên lược đồ, <b>đường đồng mức</b> nối các điểm cùng độ cao; các đường càng sát nhau thì sườn càng dốc.",
  ], S(360, 120, L(10, 100, 350, 100, "s"), P([(30, 100), (90, 40), (140, 70), (190, 20), (250, 100)], "s f2", False), L(190, 20, 190, 100, "s thin"), T(184, 64, "độ cao", "t sm", "end"), R(270, 70, 70, 30, "s f1"), T(305, 90, "cao nguyên", "t sm"), T(30, 115, "mực nước biển 0 m", "t sm", "start"), cap="Núi, cao nguyên và độ cao"),
  [(r"Tính độ cao tương đối, tuyệt đối", r"Độ cao tương đối $=$ độ cao tuyệt đối của đỉnh $-$ độ cao tuyệt đối của chân núi.",
    [(r"Một ngọn núi có đỉnh cao 1500 m so với mực nước biển, chân núi ở độ cao 300 m. Tính độ cao tương đối và cho biết đây là núi thấp, trung bình hay cao.", [
      r"Độ cao tương đối $= 1500 - 300 = 1200$ m.",
      r"Phân loại núi theo độ cao tuyệt đối: $1000 \le 1500 \le 2000$ ⇒ núi trung bình.",
      r"Vậy độ cao tương đối là 1200 m; đây là núi trung bình."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 4. Khí hậu và biến đổi khí hậu", [
  r"Khí quyển, các khối khí, khí áp và gió.",
  r"Nhiệt độ, mưa; thời tiết và khí hậu; các đới khí hậu.",
  r"Biến đổi khí hậu và ứng phó.",
 ], [
 U(r"Khí quyển. Khí áp và gió", [
   r"Khí quyển gồm khí nitơ (78%), ô-xi (21%), hơi nước và khí khác (1%). Các tầng: <b>đối lưu</b> (sát mặt đất, nơi sinh ra mây, mưa), <b>bình lưu</b> (có lớp ô-dôn), các tầng cao.",
   r"<b>Khối khí</b>: nóng, lạnh, đại dương, lục địa – mang đặc tính của nơi hình thành.",
   r"<b>Khí áp</b> là sức ép của không khí lên bề mặt Trái Đất; có các đai áp cao và áp thấp xen kẽ.",
   r"<b>Gió</b> thổi từ nơi áp cao về nơi áp thấp. Gió chính: <b>Tín phong</b> (từ $30^\circ$ về Xích đạo), <b>gió Tây ôn đới</b> (từ $30^\circ$ lên $60^\circ$), <b>gió Đông cực</b>.",
  ], S(360, 110, R(30, 30, 110, 46, "s f1", 8), T(85, 50, "Áp cao", "t b"), T(85, 66, "không khí nén", "t sm"), R(220, 30, 110, 46, "s f2", 8), T(275, 50, "Áp thấp", "t b"), T(275, 66, "không khí loãng", "t sm"), Ar(142, 53, 218, 53), T(180, 44, "gió", "t sm a"), cap="Gió thổi từ áp cao về áp thấp"),
  [(r"Xác định hướng gió", r"Tìm nơi áp cao và áp thấp; gió đi từ cao về thấp; ở bán cầu Bắc gió bị lệch về bên phải hướng chuyển động.",
    [(r"Vì sao Tín phong ở bán cầu Bắc có hướng đông bắc chứ không thổi thẳng theo hướng bắc – nam?", [
      r"Tín phong thổi từ đai áp cao chí tuyến ($30^\circ B$) về áp thấp Xích đạo, tức hướng bắc → nam.",
      r"Do Trái Đất tự quay, vật chuyển động ở bán cầu Bắc lệch về bên phải.",
      r"Hướng bắc – nam lệch phải trở thành hướng đông bắc – tây nam.",
      r"Vậy Tín phong ở bán cầu Bắc có hướng đông bắc do lực làm lệch hướng khi Trái Đất tự quay."])]),
  ]),
 U(r"Nhiệt độ, mưa. Thời tiết và khí hậu. Biến đổi khí hậu", [
   r"<b>Thời tiết</b>: trạng thái khí quyển trong thời gian ngắn, ở một nơi; <b>khí hậu</b>: tình hình thời tiết lặp lại trong nhiều năm.",
   r"Nhiệt độ không khí thay đổi theo vĩ độ (càng gần cực càng lạnh), độ cao (lên cao 100 m giảm khoảng $0{,}6^\circ C$), và gần hay xa biển.",
   r"Nhiệt độ trung bình ngày $=$ tổng nhiệt độ các lần đo : số lần đo. Lượng mưa năm $=$ tổng lượng mưa 12 tháng.",
   r"Các đới khí hậu: nhiệt đới, ôn đới, hàn đới (mỗi bán cầu).",
   r"<b>Biến đổi khí hậu</b>: Trái Đất nóng lên, nước biển dâng, thiên tai cực đoan tăng; nguyên nhân chủ yếu do con người thải khí nhà kính. Ứng phó: giảm nhẹ (tiết kiệm năng lượng, trồng rừng) và thích ứng.",
  ], S(360, 120, bars(30, 100, 300, 70, [16, 17, 20, 24, 28, 29, 29, 28, 27, 24, 21, 18], ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"], vmax=30, show=False, gap=6), T(180, 14, "Nhiệt độ trung bình các tháng (°C) – Hà Nội", "t sm"), cap="Nhiệt độ các tháng ở Hà Nội"),
  [(r"Tính nhiệt độ trung bình", r"Cộng nhiệt độ các lần đo (hoặc các tháng) rồi chia cho số lần đo.",
    [(r"Một trạm đo được nhiệt độ lúc 5 giờ: $20^\circ C$, 13 giờ: $28^\circ C$, 21 giờ: $24^\circ C$. Tính nhiệt độ trung bình ngày.", [
      r"Tổng nhiệt độ: $20 + 28 + 24 = 72$.",
      r"Nhiệt độ trung bình: $72 : 3 = 24$.",
      r"Vậy nhiệt độ trung bình ngày là $24^\circ C$."])]),
   (r"Nhiệt độ thay đổi theo độ cao", r"Lên cao 100 m nhiệt độ giảm $0{,}6^\circ C$: lấy chênh lệch độ cao chia 100 rồi nhân $0{,}6$.",
    [(r"Chân núi (0 m) có nhiệt độ $25^\circ C$. Tính nhiệt độ ở đỉnh núi cao 2000 m.", [
      r"Số lần 100 m: $2000 : 100 = 20$.",
      r"Nhiệt độ giảm: $20 \times 0{,}6 = 12^\circ C$.",
      r"Nhiệt độ ở đỉnh: $25 - 12 = 13^\circ C$.",
      r"Vậy nhiệt độ ở đỉnh núi khoảng $13^\circ C$."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 5. Nước trên Trái Đất", [
  r"Thủy quyển và vòng tuần hoàn lớn của nước.",
  r"Sông, hồ; biển và đại dương; nước ngầm và băng hà.",
 ], [
 U(r"Thủy quyển. Vòng tuần hoàn của nước. Sông và hồ", [
   r"<b>Thủy quyển</b> gồm nước mặn (khoảng 97%), nước ngọt (khoảng 3%: băng, nước ngầm, sông hồ…).",
   r"<b>Vòng tuần hoàn lớn</b>: nước biển bốc hơi → mây → gió đưa vào đất liền → mưa → theo sông, nước ngầm chảy ra biển.",
   r"<b>Sông</b>: dòng chảy thường xuyên; <b>hệ thống sông</b> gồm sông chính, phụ lưu (đổ vào), chi lưu (thoát nước). <b>Lưu vực</b> là vùng đất cung cấp nước cho sông. <b>Lưu lượng</b>: lượng nước chảy qua mặt cắt ngang trong 1 giây ($m^3/s$).",
   r"<b>Hồ</b>: vùng trũng chứa nước; có hồ tự nhiên và hồ nhân tạo (hồ thủy điện).",
  ], S(360, 120, R(10, 96, 140, 20, "s f2"), T(80, 110, "Biển", "t sm"), Ar(80, 92, 120, 40), T(70, 60, "bốc hơi", "t sm"), E(180, 30, 40, 14, "s f1"), T(180, 34, "mây", "t sm"), Ar(220, 34, 270, 50), L(280, 60, 280, 84, "s a"), T(310, 70, "mưa", "t sm"), P([(250, 100), (300, 90), (350, 100)], "s", False), Ar(250, 104, 155, 104), T(205, 118, "dòng sông", "t sm"), cap="Vòng tuần hoàn lớn của nước"),
  [(r"Mô tả vòng tuần hoàn của nước", r"Trình bày theo các khâu: bốc hơi – ngưng tụ thành mây – vận chuyển – mưa – dòng chảy trở về biển.",
    [(r"Trình bày vòng tuần hoàn lớn của nước.", [
      r"Nước từ biển và đại dương bốc hơi do nhiệt Mặt Trời.",
      r"Hơi nước bay lên cao, gặp lạnh ngưng tụ thành mây; gió đưa mây vào đất liền.",
      r"Mây gây mưa trên lục địa; nước mưa chảy thành sông, thấm thành nước ngầm.",
      r"Vậy nước theo sông và dòng ngầm trở về biển, khép kín vòng tuần hoàn lớn."])]),
  ]),
 U(r"Biển và đại dương. Nước ngầm và băng hà", [
   r"Có 4 đại dương: Thái Bình Dương (lớn nhất), Đại Tây Dương, Ấn Độ Dương, Bắc Băng Dương.",
   r"Độ muối trung bình của nước biển khoảng 35‰. Các vận động của nước biển: <b>sóng</b> (do gió), <b>thủy triều</b> (do sức hút của Mặt Trăng, Mặt Trời), <b>dòng biển</b> (dòng nóng, dòng lạnh).",
   r"<b>Nước ngầm</b> nằm trong các tầng đất đá, cung cấp nước sinh hoạt, sản xuất; cần chống ô nhiễm và khai thác quá mức.",
   r"<b>Băng hà</b> chiếm phần lớn nước ngọt, tập trung ở hai cực và núi cao; băng tan do Trái Đất nóng lên làm nước biển dâng.",
  ], S(360, 110, P([(10, 60), (40, 40), (70, 60), (100, 40), (130, 60), (160, 40), (190, 60), (220, 40), (250, 60), (280, 40), (310, 60), (340, 40)], "s", False), T(180, 90, "Sóng do gió; thủy triều do sức hút Mặt Trăng, Mặt Trời", "t sm"), cap="Các vận động của nước biển"),
  [(r"Tính độ muối", r"Độ muối (‰) $=$ số gam muối trong 1 lít (1000 g) nước biển.",
    [(r"Trong 2 lít nước biển có 70 g muối. Tính độ muối của nước biển đó.", [
      r"Lượng muối trong 1 lít: $70 : 2 = 35$ g.",
      r"35 g trong 1000 g nước ⇒ độ muối là 35‰.",
      r"Vậy độ muối của nước biển đó là 35‰, bằng độ muối trung bình của đại dương."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 6. Đất và sinh vật trên Trái Đất", [
  r"Lớp đất: thành phần, các nhân tố hình thành, các nhóm đất.",
  r"Sự sống trên Trái Đất; rừng nhiệt đới; các đới thiên nhiên.",
 ], [
 U(r"Lớp đất. Sự sống và rừng nhiệt đới", [
   r"<b>Đất</b> là lớp vật chất mỏng, tơi xốp trên bề mặt lục địa. Thành phần: khoáng (lớn nhất), chất hữu cơ (tạo độ phì), nước, không khí.",
   r"Nhân tố hình thành đất: đá mẹ, khí hậu, sinh vật, địa hình, thời gian (và con người).",
   r"Sinh vật phân bố khác nhau theo vĩ độ và độ cao do khí hậu, đất khác nhau.",
   r"<b>Rừng nhiệt đới</b> phân bố từ Xích đạo đến hai chí tuyến; nhiều tầng tán, đa dạng sinh học bậc nhất; đang bị suy giảm do khai thác, đốt rừng làm rẫy. Cần trồng và bảo vệ rừng.",
  ], S(360, 120, R(40, 10, 280, 22, "s f1"), T(180, 25, "Tầng chứa mùn (hữu cơ)", "t sm"), R(40, 32, 280, 34, "s f2"), T(180, 53, "Tầng tích tụ", "t sm"), R(40, 66, 280, 46, "s"), T(180, 93, "Tầng đá mẹ", "t sm"), cap="Các tầng đất"),
  [(r"Giải thích vai trò các thành phần của đất", r"Nêu thành phần → vai trò: chất khoáng nuôi cây, chất hữu cơ tạo độ phì, nước và không khí giúp cây sống.",
    [(r"Vì sao chất hữu cơ chiếm tỉ lệ nhỏ nhưng có vai trò rất quan trọng?", [
      r"Chất hữu cơ do xác sinh vật phân hủy tạo thành mùn.",
      r"Mùn cung cấp chất dinh dưỡng cho cây và làm đất tơi xốp, giữ nước.",
      r"Vậy chất hữu cơ quyết định độ phì của đất dù chỉ chiếm phần nhỏ."])]),
  ]),
 U(r"Các đới thiên nhiên trên Trái Đất", [
   r"<b>Đới nóng</b> (giữa hai chí tuyến): nóng quanh năm, mưa nhiều; rừng nhiệt đới, xa-van.",
   r"<b>Hai đới ôn hòa</b> (từ chí tuyến đến vòng cực): bốn mùa rõ rệt; rừng lá rộng, lá kim, thảo nguyên.",
   r"<b>Hai đới lạnh</b> (từ vòng cực đến cực): lạnh giá quanh năm; đài nguyên, băng tuyết.",
   r"Việt Nam nằm trong <b>đới nóng</b>.",
  ], S(360, 130, globe(cy=64, r=52), T(250, 26, "Đới lạnh", "t sm", "start"), T(250, 46, "Đới ôn hòa", "t sm", "start"), T(250, 66, "Đới nóng", "t sm a", "start"), T(250, 86, "Đới ôn hòa", "t sm", "start"), T(250, 106, "Đới lạnh", "t sm", "start"), cap="Các đới thiên nhiên"),
  [(r"Xác định đới thiên nhiên theo vĩ độ", r"Giữa $23^\circ 27'$B và N là đới nóng; từ $23^\circ 27'$ đến $66^\circ 33'$ là đới ôn hòa; trên $66^\circ 33'$ là đới lạnh.",
    [(r"Hà Nội ở vĩ độ khoảng $21^\circ B$, Mát-xcơ-va khoảng $56^\circ B$. Mỗi nơi thuộc đới nào?", [
      r"$21^\circ B$ nhỏ hơn $23^\circ 27'$ ⇒ Hà Nội thuộc đới nóng.",
      r"$56^\circ B$ nằm giữa $23^\circ 27'$ và $66^\circ 33'$ ⇒ Mát-xcơ-va thuộc đới ôn hòa.",
      r"Vậy Hà Nội thuộc đới nóng, Mát-xcơ-va thuộc đới ôn hòa bán cầu Bắc."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 7. Con người và thiên nhiên", [
  r"Dân số thế giới, sự phân bố dân cư, các thành phố lớn.",
  r"Mối quan hệ giữa con người và thiên nhiên; bảo vệ tự nhiên, khai thác thông minh tài nguyên.",
 ], [
 U(r"Dân số thế giới. Sự phân bố dân cư", [
   r"Dân số thế giới tăng nhanh, năm 2022 vượt <b>8 tỉ</b> người.",
   r"<b>Mật độ dân số</b> $=$ số dân : diện tích (người/$km^2$), cho biết mức độ tập trung dân cư.",
   r"Dân cư phân bố <b>không đều</b>: đông ở đồng bằng, ven biển, khí hậu ấm áp, kinh tế phát triển; thưa ở hoang mạc, vùng cực, núi cao.",
   r"Các thành phố lớn (siêu đô thị) như Tô-ky-ô, Niu Đê-li, Thượng Hải… tập trung nhiều ở châu Á.",
  ], S(360, 120, bars(40, 100, 280, 70, [1, 2.5, 6.1, 8], ["1804", "1950", "2000", "2022"], vmax=8.5, gap=20), T(180, 14, "Dân số thế giới (tỉ người)", "t sm"), cap="Dân số thế giới tăng nhanh"),
  [(r"Tính mật độ dân số", r"Lấy số dân chia cho diện tích (cùng đơn vị $km^2$), làm tròn theo yêu cầu.",
    [(r"Năm 2022 Việt Nam có khoảng 99,5 triệu người, diện tích khoảng $331\,000\ km^2$. Tính mật độ dân số.", [
      r"Mật độ $= 99\,500\,000 : 331\,000 \approx 300{,}6$.",
      r"Làm tròn đến hàng đơn vị: khoảng 301 người/$km^2$.",
      r"Vậy mật độ dân số Việt Nam năm 2022 khoảng 301 người/$km^2$."])]),
  ]),
 U(r"Con người và thiên nhiên. Bảo vệ tự nhiên", [
   r"Thiên nhiên cung cấp cho con người không gian sống, tài nguyên (đất, nước, rừng, khoáng sản); con người tác động vào thiên nhiên theo hai chiều: tích cực (trồng rừng, cải tạo đất) và tiêu cực (phá rừng, gây ô nhiễm).",
   r"Bảo vệ tự nhiên để giữ cân bằng sinh thái, bảo đảm sự sống và phát triển bền vững.",
   r"<b>Khai thác thông minh</b>: sử dụng tiết kiệm, tái chế, dùng năng lượng tái tạo (mặt trời, gió), khai thác đi đôi với phục hồi.",
  ], S(360, 100, two("Tích cực", "trồng rừng, tái chế", "Tiêu cực", "phá rừng, ô nhiễm")),
  [(r"Đề xuất giải pháp bảo vệ tự nhiên", r"Chỉ ra vấn đề → nguyên nhân → giải pháp cụ thể mà học sinh có thể làm.",
    [(r"Nêu ba việc làm của học sinh góp phần bảo vệ tự nhiên ở địa phương.", [
      r"Tiết kiệm điện, nước; tắt thiết bị khi không dùng.",
      r"Phân loại rác, hạn chế dùng túi ni-lông, tái sử dụng đồ dùng.",
      r"Tham gia trồng cây, giữ gìn vệ sinh trường lớp, không xả rác ra sông, hồ.",
      r"Vậy những việc nhỏ hằng ngày như tiết kiệm, phân loại rác, trồng cây đều góp phần bảo vệ tự nhiên."])]),
  ]),
 ]),
]

G = {"6": G6}
