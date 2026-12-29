# Sổ tay Lịch sử và Địa lí 9 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Lịch sử và Địa lí"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def tl(evs, w=420, y=62, m=66):
    """Trục thời gian: evs = [(mốc, nhãn ngắn)], nhãn so le trên/dưới."""
    n = len(evs); out = Ar(8, y, w - 8, y, "s"); step = (w - 2 * m) / (n - 1)
    for i, (yr, lb) in enumerate(evs):
        x = m + i * step; out += C(x, y, 5, "s f1")
        if i % 2 == 0: out += T(x, y - 12, yr, "t b") + T(x, y - 30, lb, "t sm")
        else: out += T(x, y + 24, yr, "t b") + T(x, y + 42, lb, "t sm")
    return out

def chain(items, W=400, w=112, h=46, gap=16, y=30):
    """Chuỗi hộp nối mũi tên, căn giữa khung rộng W: items = [(tiêu đề, dòng phụ)]."""
    n = len(items); x = (W - (n * w + (n - 1) * gap)) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, "s f1" if i % 2 == 0 else "s f2", 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, W=400, w=118, y0=12):
    """Sơ đồ một gốc – nhiều nhánh, khung rộng W."""
    n = len(kids); cx0 = W / 2; out = R(cx0 - 90, y0, 180, 30, "s f1", 8) + T(cx0, y0 + 20, root, "t b"); step = W / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(cx0, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 44, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "")
    return out

def cmp2(a, al, b, bl, W=400):
    """Hai cột so sánh."""
    bw = (W - 30) / 2; out = ""
    for i, (tt, ls) in enumerate(((a, al), (b, bl))):
        x = 10 + i * (bw + 10); out += R(x, 8, bw, 26 + 18 * len(ls), "s f1" if i == 0 else "s f2", 8) + T(x + bw / 2, 26, tt, "t b")
        for j, s in enumerate(ls): out += T(x + bw / 2, 48 + 18 * j, s, "t sm")
    return out

G9 = [
# ===================== PHÂN MÔN LỊCH SỬ =====================
CH(r"Lịch sử – Chương 1. Thế giới từ năm 1918 đến năm 1945", [
  r"Nước Nga Xô viết và Liên Xô: Chính sách cộng sản thời chiến, Chính sách kinh tế mới (NEP), công cuộc xây dựng chủ nghĩa xã hội.",
  r"Châu Âu và Mỹ: cao trào cách mạng 1918 – 1923, đại khủng hoảng 1929 – 1933, chủ nghĩa phát xít ở Đức, Ý; Chính sách mới của Mỹ.",
  r"Châu Á: Nhật Bản quân phiệt hoá; phong trào độc lập dân tộc ở Trung Quốc, Ấn Độ, Đông Nam Á.",
  r"Chiến tranh thế giới thứ hai (1939 – 1945): nguyên nhân, diễn biến chính, kết cục và hậu quả.",
 ], [
 U(r"Bài 1. Nước Nga và Liên Xô từ năm 1918 đến năm 1945", [
   r"Sau Cách mạng tháng Mười (1917), nước Nga Xô viết phải đối phó với nội chiến và can thiệp của 14 nước đế quốc (1918 – 1920). Nhà nước thực hiện <b>Chính sách cộng sản thời chiến</b>: quốc hữu hoá xí nghiệp, trưng thu lương thực thừa của nông dân, nghĩa vụ lao động bắt buộc ⇒ huy động tối đa sức người, sức của để chiến thắng.",
   r"Hết chiến tranh, kinh tế kiệt quệ, nông dân bất bình. Tháng <b>3/1921</b>, Đảng Bôn-sê-vích thông qua <b>Chính sách kinh tế mới (NEP)</b>: thay trưng thu lương thực thừa bằng <b>thuế lương thực</b>; cho tự do buôn bán; cho tư nhân thuê xí nghiệp nhỏ; khuyến khích tư bản nước ngoài đầu tư. Kinh tế phục hồi nhanh.",
   r"Ngày <b>30/12/1922</b>, <b>Liên bang Cộng hoà xã hội chủ nghĩa Xô viết (Liên Xô)</b> thành lập, ban đầu gồm Nga, U-crai-na, Bê-lô-rút-xi-a và Ngoại Cáp-ca-dơ.",
   r"Từ năm 1925, Liên Xô tiến hành <b>công nghiệp hoá xã hội chủ nghĩa</b> (ưu tiên công nghiệp nặng), <b>tập thể hoá nông nghiệp</b>; thực hiện hai kế hoạch 5 năm (1928 – 1932, 1933 – 1937). Năm 1937, Liên Xô trở thành cường quốc công nghiệp đứng đầu châu Âu, thứ hai thế giới; Hiến pháp mới ban hành năm <b>1936</b>. Hạn chế: nóng vội, mất cân đối, vi phạm dân chủ.",
  ], S(420, 112, tl([("1918–1920", "Cộng sản thời chiến"), ("3/1921", "Chính sách NEP"), ("30/12/1922", "Liên Xô ra đời"), ("1928–1937", "Hai kế hoạch 5 năm"), ("1936", "Hiến pháp mới")]), cap="Các mốc chính của nước Nga – Liên Xô 1918 – 1945"),
  [(r"So sánh chính sách và giải thích lí do thay đổi", r"Đặt hai chính sách cạnh nhau theo các tiêu chí: hoàn cảnh, nội dung chính, tác dụng; nêu lí do chuyển đổi gắn với hoàn cảnh mới.",
    [(r"Vì sao năm 1921 nước Nga Xô viết chuyển từ Chính sách cộng sản thời chiến sang Chính sách kinh tế mới? Nội dung nào của NEP thể hiện rõ nhất sự thay đổi trong nông nghiệp?", [
      r"Cộng sản thời chiến phù hợp hoàn cảnh chiến tranh, nhưng việc trưng thu lương thực thừa khiến nông dân không còn động lực sản xuất.",
      r"Năm 1921 chiến tranh kết thúc, kinh tế kiệt quệ, nhiều nơi nổ ra bạo loạn ⇒ cần chính sách mới để khôi phục kinh tế.",
      r"Trong nông nghiệp, NEP thay trưng thu bằng thuế lương thực; nộp thuế xong nông dân được tự do bán phần còn lại.",
      r"Vậy NEP ra đời để khôi phục kinh tế sau chiến tranh; điểm thay đổi rõ nhất là thay trưng thu lương thực thừa bằng thuế lương thực."])]),
   (r"Tính khoảng thời gian giữa các sự kiện", r"Hai năm cùng Công nguyên: lấy năm sau trừ năm trước.",
    [(r"Liên Xô thành lập năm 1922 và tan rã năm 1991. Liên Xô tồn tại khoảng bao nhiêu năm? Từ khi thông qua NEP đến khi Liên Xô thành lập là bao lâu?", [
      r"Thời gian tồn tại: $1991 - 1922 = 69$ năm.",
      r"Từ 3/1921 đến 12/1922 là khoảng 1 năm 9 tháng.",
      r"Vậy Liên Xô tồn tại khoảng 69 năm; Liên Xô ra đời khoảng 1 năm 9 tháng sau khi thông qua NEP."])]),
  ]),
 U(r"Bài 2. Châu Âu và nước Mỹ từ năm 1918 đến năm 1945", [
   r"<b>Cao trào cách mạng 1918 – 1923</b> ở châu Âu (tiêu biểu: Cách mạng tháng 11/1918 ở Đức). Tháng <b>3/1919</b>, <b>Quốc tế Cộng sản</b> (Quốc tế thứ ba) thành lập ở Mát-xcơ-va, lãnh đạo phong trào cách mạng thế giới.",
   r"Giai đoạn 1924 – 1929 các nước tư bản ổn định, phát triển. Tháng <b>10/1929</b>, khủng hoảng bùng nổ ở Mỹ rồi lan ra toàn thế giới tư bản: <b>đại khủng hoảng kinh tế 1929 – 1933</b> (sản xuất đình đốn, hàng chục triệu người thất nghiệp).",
   r"Lối thoát khủng hoảng khác nhau: Anh, Pháp, Mỹ cải cách kinh tế – xã hội; <b>Đức, Ý, Nhật</b> phát xít hoá bộ máy nhà nước. Ở Ý, Mút-xô-li-ni lập chính quyền phát xít từ năm 1922; ở Đức, Hít-le lên làm Thủ tướng ngày <b>30/1/1933</b>, thiết lập nền chuyên chính độc tài, chuẩn bị chiến tranh. Ở Pháp, <b>Mặt trận nhân dân</b> thắng cử năm 1936, ngăn chặn chủ nghĩa phát xít.",
   r"<b>Nước Mỹ</b>: thập niên 1920 kinh tế phồn vinh; ngày 24/10/1929 khủng hoảng bắt đầu từ sàn chứng khoán Phố Uôn. Từ năm <b>1933</b>, Tổng thống Ru-dơ-ven thực hiện <b>Chính sách mới</b>: Nhà nước can thiệp sâu vào kinh tế (luật ngân hàng, phục hưng công nghiệp, điều chỉnh nông nghiệp), tạo việc làm ⇒ nước Mỹ thoát khủng hoảng.",
  ], S(400, 110, chain([("1918–1923", "cao trào CM"), ("1924–1929", "ổn định"), ("1929–1933", "đại khủng hoảng")], W=400), T(200, 98, "Lối thoát: cải cách (Anh, Pháp, Mỹ) hoặc phát xít hoá (Đức, Ý, Nhật)", "t sm a"), cap="Châu Âu và Mỹ giữa hai cuộc chiến tranh thế giới"),
  [(r"Phân tích hệ quả của đại khủng hoảng", r"Nêu biểu hiện của khủng hoảng → hai con đường thoát khỏi khủng hoảng → hệ quả quốc tế (hình thành hai khối đế quốc đối lập, nguy cơ chiến tranh).",
    [(r"Đại khủng hoảng 1929 – 1933 dẫn đến những hệ quả gì đối với tình hình thế giới?", [
      r"Kinh tế tư bản suy sụp, đời sống nhân dân khó khăn, mâu thuẫn xã hội gay gắt.",
      r"Đức, Ý, Nhật chọn con đường phát xít hoá, đẩy mạnh chạy đua vũ trang, đòi chia lại thế giới.",
      r"Hình thành hai khối đối lập: khối phát xít (Đức – Ý – Nhật) và khối Anh – Pháp – Mỹ.",
      r"Vậy đại khủng hoảng đẩy nhanh sự ra đời của chủ nghĩa phát xít và làm nguy cơ chiến tranh thế giới mới ngày càng rõ rệt."])]),
  ]),
 U(r"Bài 3. Châu Á từ năm 1918 đến năm 1945", [
   r"<b>Nhật Bản</b>: sau Chiến tranh thế giới thứ nhất kinh tế phát triển nhưng không ổn định; khủng hoảng 1929 – 1933 làm Nhật quân phiệt hoá bộ máy nhà nước, đẩy mạnh xâm lược: <b>18/9/1931</b> đánh chiếm vùng Đông Bắc Trung Quốc, <b>7/7/1937</b> mở cuộc chiến tranh xâm lược toàn Trung Quốc.",
   r"<b>Trung Quốc</b>: <b>Phong trào Ngũ Tứ (4/5/1919)</b> mở đầu cao trào chống đế quốc, phong kiến; tháng <b>7/1921</b>, Đảng Cộng sản Trung Quốc thành lập. Quốc – Cộng hợp tác lần thứ nhất (1924 – 1927), nội chiến (1927 – 1937), rồi hợp tác lần thứ hai chống Nhật.",
   r"<b>Ấn Độ</b>: phong trào do Đảng Quốc đại lãnh đạo, tiêu biểu là M. Gan-đi với chủ trương <b>đấu tranh bất bạo động</b>, bất hợp tác với thực dân Anh.",
   r"<b>Đông Nam Á</b>: giai cấp vô sản trưởng thành, các đảng cộng sản ra đời (In-đô-nê-xi-a 5/1920, Việt Nam 1930, Mã Lai, Phi-líp-pin 1930…); phong trào tư sản phát triển (Đảng Dân tộc In-đô-nê-xi-a do Xu-các-nô lãnh đạo). Năm <b>1932</b>, cách mạng ở Xiêm chuyển sang chế độ <b>quân chủ lập hiến</b>.",
  ], S(400, 120, tree("Châu Á 1918 – 1945", [("Nhật Bản", "quân phiệt hoá"), ("Trung Quốc", "Ngũ Tứ 1919"), ("Ấn Độ", "bất bạo động")], W=400, w=120), cap="Những nét chính của châu Á giữa hai cuộc chiến tranh"),
  [(r"Nhận xét đặc điểm phong trào độc lập ở châu Á", r"Xét lực lượng lãnh đạo (tư sản hay vô sản), hình thức đấu tranh và kết quả để rút ra điểm mới.",
    [(r"Nêu điểm mới của phong trào độc lập dân tộc ở Đông Nam Á sau năm 1918.", [
      r"Trước 1918, phong trào chủ yếu do sĩ phu phong kiến hoặc tư sản lãnh đạo.",
      r"Sau 1918, giai cấp công nhân trưởng thành; nhiều đảng cộng sản ra đời và lãnh đạo đấu tranh (In-đô-nê-xi-a 1920, Việt Nam 1930…).",
      r"Phong trào tư sản vẫn tiếp tục với chính đảng có tổ chức (Đảng Dân tộc In-đô-nê-xi-a).",
      r"Vậy điểm mới là giai cấp vô sản bước lên vũ đài chính trị, các đảng cộng sản thành lập, phong trào phát triển theo hai khuynh hướng tư sản và vô sản."])]),
  ]),
 U(r"Bài 4. Chiến tranh thế giới thứ hai (1939 – 1945)", [
   r"<b>Nguyên nhân</b>: mâu thuẫn về quyền lợi, thuộc địa giữa các nước đế quốc; đại khủng hoảng làm xuất hiện chủ nghĩa phát xít; chính sách nhân nhượng của Anh, Pháp (Hiệp ước Muy-ních 9/1938) tạo điều kiện cho Đức bành trướng.",
   r"<b>Diễn biến chính</b>: <b>1/9/1939</b> Đức tấn công Ba Lan, chiến tranh bùng nổ; <b>22/6/1941</b> Đức tấn công Liên Xô; <b>7/12/1941</b> Nhật tấn công Trân Châu Cảng, Mỹ tham chiến; <b>1/1/1942</b> mặt trận Đồng minh chống phát xít hình thành. Chiến thắng <b>Xta-lin-grát</b> (2/1943) tạo bước ngoặt.",
   r"<b>Kết thúc</b>: 6/6/1944 Đồng minh đổ bộ Noóc-măng-đi (Pháp); <b>9/5/1945</b> Đức đầu hàng không điều kiện; Mỹ ném bom nguyên tử xuống Hi-rô-si-ma (6/8) và Na-ga-xa-ki (9/8); Liên Xô tiến công quân Nhật ở Đông Bắc Trung Quốc; <b>15/8/1945</b> Nhật tuyên bố đầu hàng (kí văn kiện ngày 2/9/1945).",
   r"<b>Hậu quả</b>: là cuộc chiến tranh lớn nhất lịch sử, khoảng 60 triệu người chết, 90 triệu người tàn tật; chủ nghĩa phát xít bị tiêu diệt; Liên Xô, Mỹ, Anh giữ vai trò quyết định, Liên Xô và nhân dân các nước là lực lượng trụ cột đánh bại phát xít.",
  ], S(420, 112, tl([("1/9/1939", "Đức đánh Ba Lan"), ("22/6/1941", "Đức đánh Liên Xô"), ("7/12/1941", "Trân Châu Cảng"), ("2/1943", "Xta-lin-grát"), ("9/5/1945", "Đức đầu hàng"), ("15/8/1945", "Nhật đầu hàng")], m=60), cap="Các mốc chính của Chiến tranh thế giới thứ hai"),
  [(r"Sắp xếp sự kiện theo trình tự thời gian", r"Ghi mốc thời gian bên cạnh mỗi sự kiện rồi sắp xếp tăng dần; nhớ các mốc mở đầu – bước ngoặt – kết thúc.",
    [(r"Sắp xếp theo đúng trình tự: (a) Nhật tấn công Trân Châu Cảng; (b) Đức tấn công Ba Lan; (c) chiến thắng Xta-lin-grát; (d) Đức đầu hàng; (e) Đức tấn công Liên Xô.", [
      r"(b) 1/9/1939; (e) 22/6/1941; (a) 7/12/1941; (c) 2/1943; (d) 9/5/1945.",
      r"Xếp tăng dần theo thời gian: b → e → a → c → d.",
      r"Vậy trình tự đúng là: (b) → (e) → (a) → (c) → (d)."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 2. Việt Nam từ năm 1918 đến năm 1945", [
  r"Cuộc khai thác thuộc địa lần thứ hai (1919 – 1929) làm xã hội Việt Nam phân hoá sâu sắc; phong trào dân tộc dân chủ phát triển theo hai khuynh hướng.",
  r"Nguyễn Ái Quốc tìm ra con đường cứu nước, chuẩn bị về tư tưởng, chính trị, tổ chức; Đảng Cộng sản Việt Nam ra đời (đầu năm 1930).",
  r"Các cao trào cách mạng 1930 – 1931, 1936 – 1939 và Cách mạng tháng Tám năm 1945 thành công, nước Việt Nam Dân chủ Cộng hoà ra đời (2/9/1945).",
 ], [
 U(r"Bài 5. Phong trào dân tộc dân chủ những năm 1918 – 1930", [
   r"Sau Chiến tranh thế giới thứ nhất, thực dân Pháp tiến hành <b>khai thác thuộc địa lần thứ hai (1919 – 1929)</b>, đầu tư mạnh vào đồn điền cao su và khai thác mỏ (than) ⇒ kinh tế có chuyển biến nhưng vẫn lạc hậu, lệ thuộc Pháp.",
   r"Xã hội phân hoá: địa chủ phong kiến cấu kết với Pháp; nông dân bị bần cùng hoá; <b>giai cấp công nhân</b> tăng nhanh về số lượng; xuất hiện <b>tư sản</b> (phân hoá thành tư sản mại bản và tư sản dân tộc) và <b>tiểu tư sản</b> thành thị.",
   r"<b>Khuynh hướng dân chủ tư sản</b>: tư sản dân tộc tẩy chay tư sản Hoa kiều (1919), chấn hưng nội hoá, thành lập Đảng Lập hiến (1923); tiểu tư sản: tiếng bom Sa Diện của Phạm Hồng Thái (1924), đấu tranh đòi thả Phan Bội Châu (1925), để tang Phan Châu Trinh (1926). <b>Việt Nam Quốc dân đảng</b> (25/12/1927) do Nguyễn Thái Học lãnh đạo, tổ chức <b>khởi nghĩa Yên Bái (2/1930)</b> nhưng thất bại.",
   r"<b>Khuynh hướng vô sản</b>: phong trào công nhân từ tự phát chuyển dần sang tự giác, tiêu biểu là cuộc bãi công của thợ máy <b>Ba Son</b> (8/1925) do Tôn Đức Thắng tổ chức; phong trào “vô sản hoá” (1928).",
  ], S(400, 132, cmp2("Khuynh hướng tư sản", ["tẩy chay Hoa kiều (1919)", "Đảng Lập hiến (1923)", "VN Quốc dân đảng (1927)", "khởi nghĩa Yên Bái (1930)"], "Khuynh hướng vô sản", ["công nhân Ba Son (8/1925)", "Hội VN Cách mạng Thanh niên", "“vô sản hoá” (1928)", "→ thành lập Đảng (1930)"]), cap="Hai khuynh hướng của phong trào dân tộc dân chủ 1918 – 1930"),
  [(r"Phân loại phong trào theo khuynh hướng", r"Xem lực lượng tham gia và mục tiêu: do tư sản, tiểu tư sản lãnh đạo theo con đường dân chủ tư sản hay do công nhân và tổ chức cách mạng theo con đường vô sản.",
    [(r"Xếp các sự kiện sau vào đúng khuynh hướng: (1) bãi công Ba Son; (2) khởi nghĩa Yên Bái; (3) phong trào chấn hưng nội hoá; (4) phong trào “vô sản hoá”.", [
      r"(1) Do công nhân thực hiện, có mục đích chính trị ⇒ khuynh hướng vô sản.",
      r"(2) Do Việt Nam Quốc dân đảng lãnh đạo ⇒ khuynh hướng dân chủ tư sản.",
      r"(3) Do tư sản dân tộc phát động ⇒ khuynh hướng dân chủ tư sản.",
      r"(4) Do Hội Việt Nam Cách mạng Thanh niên chủ trương ⇒ khuynh hướng vô sản.",
      r"Vậy khuynh hướng vô sản gồm (1), (4); khuynh hướng dân chủ tư sản gồm (2), (3)."])]),
  ]),
 U(r"Bài 6. Hoạt động của Nguyễn Ái Quốc và sự thành lập Đảng Cộng sản Việt Nam", [
   r"Năm 1911, Nguyễn Tất Thành ra đi tìm đường cứu nước. Năm 1919, lấy tên Nguyễn Ái Quốc gửi <b>Bản yêu sách của nhân dân An Nam</b> tới Hội nghị Véc-xai. Tháng <b>7/1920</b>, Người đọc <b>Sơ thảo lần thứ nhất những luận cương về vấn đề dân tộc và thuộc địa</b> của Lê-nin, tìm thấy con đường cứu nước: con đường cách mạng vô sản.",
   r"Tháng <b>12/1920</b>, tại Đại hội Tua, Người tán thành Quốc tế Cộng sản và tham gia sáng lập Đảng Cộng sản Pháp. Năm 1921 lập Hội Liên hiệp thuộc địa, ra báo <i>Người cùng khổ</i>; viết <i>Bản án chế độ thực dân Pháp</i>. Năm 1923 sang Liên Xô; cuối năm 1924 về Quảng Châu (Trung Quốc).",
   r"Tháng <b>6/1925</b>, Người thành lập <b>Hội Việt Nam Cách mạng Thanh niên</b>, ra báo <i>Thanh niên</i>, mở lớp huấn luyện cán bộ; tác phẩm <i>Đường Kách mệnh</i> (1927). Năm 1929 xuất hiện ba tổ chức cộng sản: Đông Dương Cộng sản đảng, An Nam Cộng sản đảng, Đông Dương Cộng sản liên đoàn.",
   r"Từ <b>6/1 đến 7/2/1930</b>, Nguyễn Ái Quốc chủ trì <b>Hội nghị hợp nhất</b> tại Hương Cảng (Trung Quốc), thành lập <b>Đảng Cộng sản Việt Nam</b>, thông qua Chính cương vắn tắt, Sách lược vắn tắt. Ý nghĩa: bước ngoặt vĩ đại, là kết quả của sự kết hợp chủ nghĩa Mác – Lê-nin với phong trào công nhân và phong trào yêu nước.",
  ], S(420, 112, tl([("1911", "Ra đi tìm đường"), ("7/1920", "Đọc Luận cương"), ("12/1920", "Đại hội Tua"), ("6/1925", "Hội VNCM Thanh niên"), ("1929", "3 tổ chức cộng sản"), ("đầu 1930", "Thành lập Đảng")], m=62), cap="Con đường đi đến thành lập Đảng"),
  [(r"Tính khoảng thời gian, xác định mốc", r"Lấy năm sau trừ năm trước; với mốc trong năm thì tính thêm tháng.",
    [(r"Từ khi Nguyễn Tất Thành ra đi tìm đường cứu nước (1911) đến khi tìm thấy con đường cứu nước (1920) và đến khi thành lập Đảng (1930) là bao nhiêu năm?", [
      r"Đến khi tìm thấy con đường cứu nước: $1920 - 1911 = 9$ năm.",
      r"Đến khi thành lập Đảng: $1930 - 1911 = 19$ năm.",
      r"Vậy mất 9 năm để tìm ra con đường cứu nước và 19 năm để đi đến thành lập Đảng Cộng sản Việt Nam."])]),
   (r"Giải thích ý nghĩa sự kiện", r"Trả lời theo ba tầng: đối với giai cấp công nhân/dân tộc, đối với đường lối cách mạng, đối với quan hệ quốc tế.",
    [(r"Vì sao nói sự ra đời của Đảng Cộng sản Việt Nam là bước ngoặt vĩ đại của cách mạng Việt Nam?", [
      r"Chấm dứt thời kì khủng hoảng về đường lối cứu nước và giai cấp lãnh đạo kéo dài từ cuối thế kỉ XIX.",
      r"Cách mạng Việt Nam từ đây có một đảng lãnh đạo với cương lĩnh đúng đắn, trở thành một bộ phận của cách mạng thế giới.",
      r"Đây là sự chuẩn bị tất yếu, có tính quyết định cho những thắng lợi về sau.",
      r"Vậy sự ra đời của Đảng là bước ngoặt vĩ đại vì đã giải quyết cuộc khủng hoảng đường lối và mở ra con đường đúng cho cách mạng Việt Nam."])]),
  ]),
 U(r"Bài 7. Phong trào cách mạng Việt Nam thời kì 1930 – 1939", [
   r"<b>Phong trào 1930 – 1931</b>: bùng nổ do tác động của khủng hoảng kinh tế và chính sách khủng bố của Pháp sau khởi nghĩa Yên Bái, dưới sự lãnh đạo của Đảng. Đỉnh cao ở <b>Nghệ An, Hà Tĩnh</b>: ngày 12/9/1930 khoảng 8 000 nông dân Hưng Nguyên biểu tình; chính quyền Xô viết ra đời ở nhiều làng xã (<b>Xô viết Nghệ – Tĩnh</b>).",
   r"Tháng <b>10/1930</b>, Hội nghị Ban Chấp hành Trung ương lần thứ nhất đổi tên thành <b>Đảng Cộng sản Đông Dương</b>, thông qua <b>Luận cương chính trị</b> do Trần Phú khởi thảo. Phong trào bị đàn áp; 1932 – 1935 là thời kì phục hồi, Đại hội lần thứ nhất của Đảng họp ở Ma Cao (3/1935).",
   r"<b>Phong trào 1936 – 1939</b>: Mặt trận nhân dân Pháp lên cầm quyền, Đại hội VII Quốc tế Cộng sản chủ trương lập mặt trận chống phát xít. Đảng xác định mục tiêu trước mắt là đòi <b>tự do, dân chủ, cơm áo, hoà bình</b>; lập Mặt trận Dân chủ Đông Dương (3/1938); hình thức đấu tranh công khai, hợp pháp (phong trào Đông Dương đại hội, mít tinh ngày 1/5/1938 ở Hà Nội).",
   r"Ý nghĩa: phong trào 1930 – 1931 là cuộc <b>tập dượt đầu tiên</b>, phong trào 1936 – 1939 là cuộc <b>tập dượt thứ hai</b> chuẩn bị cho Cách mạng tháng Tám; xây dựng được đội quân chính trị quần chúng đông đảo.",
  ], S(400, 132, cmp2("1930 – 1931", ["kẻ thù: đế quốc, phong kiến", "khẩu hiệu: độc lập, ruộng đất", "đỉnh cao: Xô viết Nghệ – Tĩnh", "hình thức: bạo lực, bí mật"], "1936 – 1939", ["kẻ thù: phản động thuộc địa", "khẩu hiệu: dân chủ, cơm áo", "Mặt trận Dân chủ Đông Dương", "hình thức: công khai, hợp pháp"]), cap="So sánh hai cao trào cách mạng"),
  [(r"So sánh hai phong trào cách mạng", r"Lập bảng theo tiêu chí: hoàn cảnh, kẻ thù, nhiệm vụ – khẩu hiệu, mặt trận, hình thức đấu tranh, ý nghĩa.",
    [(r"Vì sao trong giai đoạn 1936 – 1939, Đảng tạm gác khẩu hiệu “đánh đổ đế quốc Pháp, tịch thu ruộng đất của địa chủ”?", [
      r"Bối cảnh: chủ nghĩa phát xít là nguy cơ chính đe doạ hoà bình thế giới; ở Pháp, Mặt trận nhân dân lên cầm quyền, nới rộng một số quyền tự do.",
      r"Kẻ thù trước mắt của nhân dân Đông Dương là bọn phản động thuộc địa và tay sai, chứ chưa phải toàn bộ thực dân Pháp.",
      r"Tạm gác khẩu hiệu cũ giúp tập hợp rộng rãi mọi lực lượng, tận dụng điều kiện đấu tranh công khai.",
      r"Vậy Đảng tạm gác khẩu hiệu để phù hợp hoàn cảnh mới, chĩa mũi nhọn vào kẻ thù trước mắt và đòi các quyền dân sinh, dân chủ."])]),
  ]),
 U(r"Bài 8. Cách mạng tháng Tám năm 1945", [
   r"Tháng 9/1940 Nhật vào Đông Dương, nhân dân ta chịu cảnh “một cổ hai tròng”. Hội nghị Trung ương 6 (11/1939) và đặc biệt <b>Hội nghị Trung ương 8 (5/1941)</b> do Nguyễn Ái Quốc chủ trì ở Pác Bó (Cao Bằng) đặt <b>nhiệm vụ giải phóng dân tộc lên hàng đầu</b>, thành lập <b>Mặt trận Việt Minh</b> (19/5/1941).",
   r"Chuẩn bị lực lượng: xây dựng lực lượng chính trị, vũ trang, căn cứ địa; ngày <b>22/12/1944</b> thành lập Đội Việt Nam Tuyên truyền Giải phóng quân. Ngày <b>9/3/1945</b> Nhật đảo chính Pháp; Đảng ra chỉ thị “Nhật – Pháp bắn nhau và hành động của chúng ta”, phát động cao trào kháng Nhật cứu nước; Khu giải phóng Việt Bắc thành lập (6/1945).",
   r"Ngày 15/8/1945 Nhật đầu hàng Đồng minh. Hội nghị toàn quốc của Đảng (14 – 15/8) và Quốc dân Đại hội (16/8) ở <b>Tân Trào</b> quyết định tổng khởi nghĩa. Giành chính quyền ở Hà Nội (<b>19/8</b>), Huế (<b>23/8</b>), Sài Gòn (<b>25/8</b>); trong 15 ngày (14 – 28/8) cả nước giành chính quyền. Ngày 30/8 vua Bảo Đại thoái vị.",
   r"Ngày <b>2/9/1945</b>, tại Quảng trường Ba Đình, Chủ tịch Hồ Chí Minh đọc <b>Tuyên ngôn độc lập</b>, khai sinh nước <b>Việt Nam Dân chủ Cộng hoà</b>. Nguyên nhân thắng lợi: truyền thống yêu nước, sự lãnh đạo đúng đắn của Đảng, quá trình chuẩn bị 15 năm, thời cơ thuận lợi (Nhật đầu hàng).",
  ], S(420, 112, tl([("19/5/1941", "Mặt trận Việt Minh"), ("22/12/1944", "Đội VNTTGPQ"), ("9/3/1945", "Nhật đảo chính Pháp"), ("19/8/1945", "Khởi nghĩa Hà Nội"), ("2/9/1945", "Tuyên ngôn độc lập")]), cap="Các mốc chuẩn bị và tiến hành Cách mạng tháng Tám"),
  [(r"Xác định và giải thích thời cơ cách mạng", r"Thời cơ “ngàn năm có một” xuất hiện khi kẻ thù cũ đã đổ, kẻ thù mới chưa đến; chỉ ra mốc bắt đầu và kết thúc của thời cơ.",
    [(r"Vì sao nói thời cơ của Cách mạng tháng Tám là “ngàn năm có một”? Thời cơ ấy tồn tại trong khoảng thời gian nào?", [
      r"Ngày 15/8/1945 Nhật đầu hàng Đồng minh, quân Nhật ở Đông Dương tan rã, chính quyền tay sai hoang mang.",
      r"Quân Đồng minh (Anh, Trung Hoa Dân quốc) chưa kịp vào Đông Dương giải giáp quân Nhật.",
      r"Lực lượng cách mạng đã sẵn sàng sau quá trình chuẩn bị lâu dài.",
      r"Vậy thời cơ “ngàn năm có một” tồn tại từ khi Nhật đầu hàng (giữa tháng 8/1945) đến trước khi quân Đồng minh vào (cuối tháng 8/1945)."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 3. Thế giới từ năm 1945 đến năm 1991", [
  r"Trật tự hai cực I-an-ta và Chiến tranh lạnh giữa Mỹ và Liên Xô (1947 – 1989).",
  r"Liên Xô, Đông Âu: xây dựng chủ nghĩa xã hội, khủng hoảng và sụp đổ (1989 – 1991).",
  r"Mỹ, Tây Âu phát triển mạnh; liên kết châu Âu. Mỹ La-tinh và châu Á: phong trào giải phóng dân tộc, xây dựng đất nước; ASEAN ra đời (1967).",
 ], [
 U(r"Bài 9. Chiến tranh lạnh (1947 – 1989)", [
   r"Hội nghị I-an-ta (2/1945) của Liên Xô, Mỹ, Anh hình thành <b>trật tự hai cực I-an-ta</b> do Liên Xô và Mỹ đứng đầu. <b>Liên hợp quốc</b> chính thức thành lập ngày 24/10/1945.",
   r"<b>Chiến tranh lạnh</b> là cuộc đối đầu căng thẳng giữa hai phe (tư bản chủ nghĩa do Mỹ đứng đầu và xã hội chủ nghĩa do Liên Xô đứng đầu) trên mọi lĩnh vực, nhưng hai siêu cường không trực tiếp đánh nhau. Mở đầu bằng <b>Học thuyết Tru-man (3/1947)</b>.",
   r"Biểu hiện: Kế hoạch Mác-san (6/1947); thành lập khối quân sự NATO (4/1949) – Tổ chức Hiệp ước Vác-sa-va (5/1955); Hội đồng tương trợ kinh tế SEV (1/1949); chạy đua vũ trang; bức tường Béc-lin (1961); khủng hoảng tên lửa Cu-ba (1962); các cuộc chiến tranh cục bộ (Triều Tiên, Việt Nam…).",
   r"Tháng <b>12/1989</b>, tại Man-ta, lãnh đạo Liên Xô và Mỹ tuyên bố <b>chấm dứt Chiến tranh lạnh</b>; năm 1991 Liên Xô tan rã, trật tự hai cực sụp đổ.",
  ], S(420, 112, tl([("3/1947", "Học thuyết Tru-man"), ("4/1949", "NATO ra đời"), ("5/1955", "Hiệp ước Vác-sa-va"), ("1962", "Khủng hoảng Cu-ba"), ("12/1989", "Gặp gỡ Man-ta")]), cap="Một số mốc của Chiến tranh lạnh"),
  [(r"Nhận diện biểu hiện của Chiến tranh lạnh", r"Phân loại các sự kiện theo lĩnh vực: chính trị – tư tưởng, kinh tế, quân sự; chỉ ra tính chất đối đầu giữa hai phe.",
    [(r"Hãy ghép cặp các tổ chức đối lập của hai phe trong Chiến tranh lạnh: NATO, SEV, Kế hoạch Mác-san, Tổ chức Hiệp ước Vác-sa-va.", [
      r"Về quân sự: NATO (1949, phe Mỹ) đối lập với Tổ chức Hiệp ước Vác-sa-va (1955, phe Liên Xô).",
      r"Về kinh tế: Kế hoạch Mác-san (1947, Mỹ viện trợ Tây Âu) đối lập với SEV (1949, hợp tác các nước xã hội chủ nghĩa).",
      r"Vậy hai cặp đối lập là NATO – Vác-sa-va (quân sự) và Kế hoạch Mác-san – SEV (kinh tế)."])]),
  ]),
 U(r"Bài 10. Liên Xô và các nước Đông Âu từ năm 1945 đến năm 1991", [
   r"<b>Liên Xô</b>: hoàn thành kế hoạch khôi phục kinh tế 1946 – 1950 trước thời hạn; năm 1949 chế tạo thành công bom nguyên tử; năm <b>1957</b> phóng vệ tinh nhân tạo đầu tiên; ngày <b>12/4/1961</b>, Ga-ga-rin bay vòng quanh Trái Đất. Từ giữa những năm 1970 trở thành cường quốc công nghiệp thứ hai thế giới.",
   r"<b>Đông Âu</b>: 1944 – 1946 thành lập các nhà nước dân chủ nhân dân; tiến hành cải cách ruộng đất, quốc hữu hoá, xây dựng chủ nghĩa xã hội với sự giúp đỡ của Liên Xô.",
   r"<b>Khủng hoảng</b>: từ những năm 1970, chậm cải cách trước khủng hoảng năng lượng 1973 và cách mạng khoa học – kĩ thuật; cơ chế quan liêu bao cấp. Năm 1985, Goóc-ba-chốp tiến hành <b>cải tổ</b> nhưng thất bại.",
   r"<b>Sụp đổ</b>: 1989 – 1990 chế độ xã hội chủ nghĩa ở Đông Âu sụp đổ (nước Đức thống nhất 3/10/1990); 19/8/1991 đảo chính thất bại; 21/12/1991 thành lập Cộng đồng các quốc gia độc lập (SNG); <b>25/12/1991</b> Liên Xô chấm dứt tồn tại. Nguyên nhân sâu xa: mô hình chủ nghĩa xã hội có nhiều khuyết tật, chậm sửa chữa.",
  ], S(420, 112, tl([("1949", "Bom nguyên tử"), ("1957", "Vệ tinh nhân tạo"), ("12/4/1961", "Ga-ga-rin vào vũ trụ"), ("1985", "Bắt đầu cải tổ"), ("25/12/1991", "Liên Xô tan rã")]), cap="Liên Xô 1945 – 1991"),
  [(r"Phân tích nguyên nhân sụp đổ", r"Chia thành nguyên nhân sâu xa (mô hình, cơ chế) và nguyên nhân trực tiếp (sai lầm khi cải tổ, chống phá từ bên ngoài).",
    [(r"Trình bày nguyên nhân dẫn đến sự sụp đổ của chế độ xã hội chủ nghĩa ở Liên Xô và Đông Âu.", [
      r"Mô hình chủ nghĩa xã hội có nhiều thiếu sót: kinh tế quan liêu bao cấp, thiếu dân chủ.",
      r"Chậm sửa chữa, không theo kịp cách mạng khoa học – kĩ thuật và cuộc khủng hoảng năng lượng 1973.",
      r"Cải tổ mắc sai lầm, xa rời nguyên tắc; các thế lực chống chủ nghĩa xã hội trong và ngoài nước chống phá.",
      r"Vậy sự sụp đổ là sự sụp đổ của một mô hình chủ nghĩa xã hội chưa khoa học, chứ không phải sự cáo chung của lí tưởng xã hội chủ nghĩa."])]),
  ]),
 U(r"Bài 11. Nước Mỹ và các nước Tây Âu từ năm 1945 đến năm 1991", [
   r"<b>Mỹ</b>: sau chiến tranh trở thành nước giàu mạnh nhất, khoảng năm 1948 chiếm hơn 1/2 sản lượng công nghiệp thế giới, nắm khoảng 3/4 dự trữ vàng thế giới; là trung tâm kinh tế – tài chính lớn nhất; đi đầu cách mạng khoa học – kĩ thuật.",
   r"Đối nội: duy trì chế độ hai đảng (Dân chủ, Cộng hoà), phân biệt chủng tộc vẫn tồn tại (phong trào đấu tranh của người Mỹ gốc Phi do M. L. Kinh lãnh đạo). Đối ngoại: <b>chiến lược toàn cầu</b> nhằm làm bá chủ thế giới, chống phong trào cách mạng.",
   r"<b>Tây Âu</b>: phục hồi kinh tế nhờ viện trợ Mác-san; những năm 1950 – 1973 phát triển nhanh, trở thành một trong ba trung tâm kinh tế – tài chính thế giới (Mỹ, Tây Âu, Nhật Bản).",
   r"<b>Liên kết khu vực</b>: Cộng đồng Than – Thép châu Âu (1951) → <b>Cộng đồng Kinh tế châu Âu – EEC</b> (Hiệp ước Rô-ma, 25/3/1957) → Cộng đồng châu Âu – EC (1967) → <b>Liên minh châu Âu – EU</b> (Hiệp ước Ma-xtrích, có hiệu lực từ 1/11/1993).",
  ], S(420, 110, chain([("1951", "Than – Thép"), ("1957", "EEC"), ("1967", "EC"), ("1993", "EU")], W=420, w=84, gap=24), cap="Quá trình liên kết châu Âu"),
  [(r"Giải thích sự phát triển kinh tế", r"Nêu các nguyên nhân khách quan (điều kiện, thời cơ) và chủ quan (khoa học – kĩ thuật, quản lí, vai trò nhà nước).",
    [(r"Vì sao sau Chiến tranh thế giới thứ hai, kinh tế Mỹ phát triển vượt bậc?", [
      r"Lãnh thổ rộng, tài nguyên phong phú, nhân lực dồi dào, trình độ kĩ thuật cao.",
      r"Không bị chiến tranh tàn phá, lại thu lợi lớn nhờ buôn bán vũ khí.",
      r"Áp dụng thành tựu khoa học – kĩ thuật; trình độ tập trung tư bản cao; nhà nước điều tiết hiệu quả.",
      r"Vậy kinh tế Mỹ phát triển nhờ điều kiện tự nhiên – xã hội thuận lợi, lợi dụng chiến tranh và ứng dụng khoa học – kĩ thuật."])]),
  ]),
 U(r"Bài 12. Khu vực Mỹ La-tinh và châu Á từ năm 1945 đến năm 1991", [
   r"<b>Mỹ La-tinh</b>: được coi là “sân sau” của Mỹ. Tiêu biểu là cách mạng Cu-ba: ngày 26/7/1953 Phi-đen Cát-xtơ-rô tấn công pháo đài Môn-ca-đa; ngày <b>1/1/1959</b> chế độ độc tài Ba-ti-xta bị lật đổ, Cu-ba trở thành “lá cờ đầu” của phong trào giải phóng dân tộc ở khu vực.",
   r"<b>Trung Quốc</b>: ngày <b>1/10/1949</b>, nước Cộng hoà Nhân dân Trung Hoa thành lập; từ tháng <b>12/1978</b> tiến hành <b>cải cách – mở cửa</b>, kinh tế tăng trưởng nhanh. <b>Ấn Độ</b>: độc lập ngày 15/8/1947, thành lập nước cộng hoà ngày 26/1/1950; thực hiện “cách mạng xanh” trong nông nghiệp.",
   r"<b>Đông Nam Á</b>: nhiều nước giành độc lập năm 1945 (In-đô-nê-xi-a 17/8, Việt Nam 2/9, Lào 12/10). Ngày <b>8/8/1967</b>, <b>ASEAN</b> thành lập tại Băng Cốc với 5 nước: In-đô-nê-xi-a, Ma-lai-xi-a, Phi-líp-pin, Xin-ga-po, Thái Lan; Hiệp ước Ba-li (1976) xác định nguyên tắc quan hệ.",
   r"<b>Nhật Bản, Hàn Quốc</b>: Nhật phát triển “thần kì” (khoảng 1960 – 1973), trở thành một trung tâm kinh tế – tài chính; Hàn Quốc đạt “kì tích sông Hàn”, trở thành nước công nghiệp mới (NIC).",
  ], S(400, 120, tree("ASEAN (8/8/1967)", [("In-đô-nê-xi-a", ""), ("Ma-lai-xi-a", ""), ("Phi-líp-pin", ""), ("Xin-ga-po", ""), ("Thái Lan", "")], W=400, w=74), T(200, 108, "5 nước sáng lập – tuyên bố Băng Cốc", "t sm a"), cap="Các nước sáng lập ASEAN"),
  [(r"Tính khoảng thời gian, nhận xét quá trình", r"Tính số năm giữa các mốc; liên hệ để rút ra nhận xét về tốc độ, xu hướng.",
    [(r"ASEAN thành lập năm 1967; Việt Nam gia nhập năm 1995; Cam-pu-chia (thành viên thứ 10) gia nhập năm 1999. Tính thời gian từ khi thành lập đến khi Việt Nam gia nhập và đến khi ASEAN có 10 thành viên.", [
      r"Đến khi Việt Nam gia nhập: $1995 - 1967 = 28$ năm.",
      r"Đến khi đủ 10 thành viên: $1999 - 1967 = 32$ năm.",
      r"Vậy Việt Nam gia nhập ASEAN 28 năm sau khi tổ chức ra đời; sau 32 năm ASEAN mở rộng thành “ASEAN 10”."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 4. Việt Nam từ năm 1945 đến năm 1991", [
  r"Năm đầu sau Cách mạng tháng Tám: xây dựng chính quyền, giải quyết giặc đói, giặc dốt, giặc ngoại xâm.",
  r"Kháng chiến chống thực dân Pháp (1946 – 1954), thắng lợi Điện Biên Phủ và Hiệp định Giơ-ne-vơ.",
  r"Xây dựng miền Bắc, kháng chiến chống Mỹ cứu nước (1954 – 1975), giải phóng hoàn toàn miền Nam, thống nhất đất nước.",
  r"Việt Nam 1976 – 1991: thống nhất về nhà nước, bảo vệ biên giới, công cuộc Đổi mới từ năm 1986.",
 ], [
 U(r"Bài 13. Việt Nam trong năm đầu sau Cách mạng tháng Tám", [
   r"Tình thế “<b>ngàn cân treo sợi tóc</b>”: hơn 20 vạn quân Trung Hoa Dân quốc vào miền Bắc (từ vĩ tuyến 16 trở ra), quân Anh vào miền Nam mở đường cho Pháp trở lại; nạn đói, ngân sách trống rỗng, khoảng 90% dân số mù chữ.",
   r"<b>Xây dựng chính quyền</b>: <b>Tổng tuyển cử ngày 6/1/1946</b> bầu Quốc hội khoá I; Quốc hội thông qua Hiến pháp đầu tiên (11/1946). <b>Giải quyết nạn đói</b>: “hũ gạo cứu đói”, tăng gia sản xuất, giảm tô. <b>Nạn dốt</b>: Nha Bình dân học vụ (8/9/1945). <b>Tài chính</b>: “Tuần lễ vàng”, “Quỹ độc lập”, phát hành tiền Việt Nam.",
   r"<b>Chống ngoại xâm</b>: ngày 23/9/1945, Nam Bộ kháng chiến chống Pháp. Trước 6/3/1946: hoà hoãn với Trung Hoa Dân quốc để tập trung chống Pháp ở miền Nam.",
   r"Khi Pháp và Trung Hoa Dân quốc kí Hiệp ước Hoa – Pháp (2/1946), ta chủ trương hoà với Pháp để đuổi quân Trung Hoa Dân quốc: kí <b>Hiệp định Sơ bộ (6/3/1946)</b> và <b>Tạm ước (14/9/1946)</b> ⇒ có thêm thời gian chuẩn bị kháng chiến.",
  ], S(400, 120, tree("Khó khăn sau 2/9/1945", [("Giặc đói", "hũ gạo cứu đói"), ("Giặc dốt", "Bình dân học vụ"), ("Ngoại xâm", "hoà hoãn – kháng chiến")], W=400, w=128), cap="Ba thứ “giặc” và biện pháp giải quyết"),
  [(r"Giải thích sách lược đối ngoại", r"Xác định kẻ thù chính trong từng giai đoạn; chỉ ra mục đích của việc hoà hoãn (tránh đối phó cùng lúc nhiều kẻ thù, tranh thủ thời gian).",
    [(r"Vì sao ngày 6/3/1946 ta lại kí Hiệp định Sơ bộ với Pháp?", [
      r"Theo Hiệp ước Hoa – Pháp (28/2/1946), Pháp được đưa quân ra miền Bắc thay quân Trung Hoa Dân quốc.",
      r"Ta phải chọn: chiến đấu cùng lúc với hai kẻ thù hoặc hoà với Pháp để đuổi quân Trung Hoa Dân quốc về nước.",
      r"Hoà với Pháp giúp tránh thế bất lợi, có thêm thời gian củng cố lực lượng.",
      r"Vậy kí Hiệp định Sơ bộ là sách lược đúng đắn: “hoà để tiến”, loại bớt kẻ thù và tranh thủ thời gian chuẩn bị kháng chiến lâu dài."])]),
  ]),
 U(r"Bài 14. Việt Nam từ năm 1946 đến năm 1954", [
   r"Pháp bội ước, tấn công ta. Đêm <b>19/12/1946</b>, Chủ tịch Hồ Chí Minh ra <b>Lời kêu gọi toàn quốc kháng chiến</b>. Đường lối kháng chiến: <b>toàn dân, toàn diện, trường kì, tự lực cánh sinh</b> và tranh thủ sự ủng hộ quốc tế.",
   r"<b>Chiến dịch Việt Bắc thu – đông 1947</b>: đánh bại cuộc tiến công lên căn cứ địa Việt Bắc của Pháp, buộc Pháp chuyển sang đánh lâu dài. <b>Chiến dịch Biên giới thu – đông 1950</b> (mở màn ở Đông Khê): ta giành thế chủ động trên chiến trường chính Bắc Bộ, khai thông biên giới Việt – Trung.",
   r"Tháng 2/1951, <b>Đại hội đại biểu toàn quốc lần thứ II</b> của Đảng (Chiêm Hoá, Tuyên Quang), Đảng ra hoạt động công khai với tên Đảng Lao động Việt Nam. Pháp – Mỹ đề ra kế hoạch Na-va (1953); ta mở cuộc tiến công chiến lược Đông – Xuân 1953 – 1954.",
   r"<b>Chiến dịch Điện Biên Phủ</b> (13/3 – <b>7/5/1954</b>, 56 ngày đêm, 3 đợt) tiêu diệt toàn bộ tập đoàn cứ điểm. Ngày <b>21/7/1954</b> kí <b>Hiệp định Giơ-ne-vơ</b>: công nhận độc lập, chủ quyền, thống nhất, toàn vẹn lãnh thổ của Việt Nam, Lào, Cam-pu-chia; lấy vĩ tuyến 17 làm giới tuyến quân sự tạm thời.",
  ], S(420, 112, tl([("19/12/1946", "Toàn quốc kháng chiến"), ("thu–đông 1947", "Việt Bắc"), ("thu–đông 1950", "Biên giới"), ("7/5/1954", "Điện Biên Phủ"), ("21/7/1954", "Hiệp định Giơ-ne-vơ")], m=70), cap="Các mốc lớn của cuộc kháng chiến chống Pháp"),
  [(r"Tính thời gian của chiến dịch, cuộc kháng chiến", r"Đếm số ngày: số ngày còn lại của tháng đầu + số ngày các tháng giữa + số ngày của tháng cuối (tính cả ngày đầu nếu đề yêu cầu).",
    [(r"Chiến dịch Điện Biên Phủ diễn ra từ 13/3 đến 7/5/1954. Hãy kiểm tra cách nói “56 ngày đêm”.", [
      r"Tháng 3: từ ngày 13 đến 31 có $31 - 13 + 1 = 19$ ngày.",
      r"Tháng 4 có 30 ngày; tháng 5: từ ngày 1 đến 7 có 7 ngày.",
      r"Tổng: $19 + 30 + 7 = 56$ ngày.",
      r"Vậy chiến dịch kéo dài đúng 56 ngày đêm (tính cả ngày mở màn và ngày kết thúc)."])]),
  ]),
 U(r"Bài 15. Việt Nam từ năm 1954 đến năm 1965", [
   r"Sau Hiệp định Giơ-ne-vơ, đất nước tạm thời chia cắt: <b>miền Bắc</b> hoàn toàn giải phóng, đi lên chủ nghĩa xã hội; <b>miền Nam</b> do Mỹ và chính quyền Ngô Đình Diệm kiểm soát, Mỹ âm mưu biến miền Nam thành thuộc địa kiểu mới.",
   r"<b>Miền Bắc</b>: hoàn thành cải cách ruộng đất (có sai lầm và đã được sửa chữa), khôi phục kinh tế, cải tạo xã hội chủ nghĩa (1958 – 1960). Đại hội Đảng lần thứ III (9/1960) đề ra nhiệm vụ cách mạng hai miền; thực hiện <b>kế hoạch 5 năm lần thứ nhất (1961 – 1965)</b>.",
   r"<b>Miền Nam</b>: phong trào <b>“Đồng khởi”</b> (1959 – 1960), tiêu biểu ở Bến Tre (17/1/1960), chuyển cách mạng từ thế giữ gìn lực lượng sang thế tiến công; ngày <b>20/12/1960</b> thành lập <b>Mặt trận Dân tộc Giải phóng miền Nam Việt Nam</b>.",
   r"Mỹ thực hiện chiến lược <b>“Chiến tranh đặc biệt” (1961 – 1965)</b>: dùng quân đội Sài Gòn là chủ yếu, dưới sự chỉ huy của cố vấn Mỹ, dựa vào vũ khí, phương tiện Mỹ; xương sống là “ấp chiến lược”. Ta thắng ở <b>Ấp Bắc</b> (2/1/1963), Bình Giã (cuối 1964 – đầu 1965)… làm chiến lược này phá sản.",
  ], S(400, 132, cmp2("Miền Bắc 1954 – 1965", ["cải cách ruộng đất", "cải tạo XHCN 1958 – 1960", "Đại hội III (9/1960)", "kế hoạch 5 năm 1961 – 1965"], "Miền Nam 1954 – 1965", ["chống Mỹ – Diệm", "Đồng khởi 1959 – 1960", "Mặt trận DTGP (20/12/1960)", "đánh bại “Chiến tranh đặc biệt”"]), cap="Nhiệm vụ cách mạng hai miền"),
  [(r"Phân tích âm mưu – thủ đoạn của một chiến lược chiến tranh", r"Nêu: âm mưu (mục đích), lực lượng chủ yếu, thủ đoạn chính; sau đó nêu chiến thắng tiêu biểu làm phá sản chiến lược.",
    [(r"Nêu công thức của chiến lược “Chiến tranh đặc biệt” và chiến thắng mở đầu làm phá sản chiến lược này.", [
      r"Lực lượng chủ yếu: quân đội Sài Gòn; chỉ huy: hệ thống cố vấn Mỹ; vũ khí, phương tiện: của Mỹ.",
      r"Âm mưu: “dùng người Việt đánh người Việt”; thủ đoạn chính: dồn dân lập “ấp chiến lược”, dùng chiến thuật “trực thăng vận”, “thiết xa vận”.",
      r"Chiến thắng Ấp Bắc (Mỹ Tho, 2/1/1963) chứng minh quân dân miền Nam có thể đánh bại các chiến thuật mới của địch.",
      r"Vậy “Chiến tranh đặc biệt” = quân đội Sài Gòn + cố vấn Mỹ + vũ khí Mỹ; Ấp Bắc là chiến thắng mở đầu làm lung lay chiến lược này."])]),
  ]),
 U(r"Bài 16. Việt Nam từ năm 1965 đến năm 1975", [
   r"<b>“Chiến tranh cục bộ” (1965 – 1968)</b>: quân Mỹ, quân đồng minh và quân đội Sài Gòn; ta thắng ở <b>Vạn Tường</b> (Quảng Ngãi, 8/1965), đánh bại hai cuộc phản công mùa khô; <b>Tổng tiến công và nổi dậy Tết Mậu Thân 1968</b> buộc Mỹ “xuống thang”, chấp nhận đàm phán ở Pa-ri.",
   r"<b>“Việt Nam hoá chiến tranh” (1969 – 1973)</b>: quân đội Sài Gòn là chủ yếu, có hoả lực, không quân Mỹ hỗ trợ. Ngày 6/6/1969, Chính phủ Cách mạng lâm thời Cộng hoà miền Nam Việt Nam ra đời; cuộc tiến công chiến lược năm 1972.",
   r"<b>Miền Bắc</b> vừa sản xuất vừa chiến đấu chống hai lần chiến tranh phá hoại bằng không quân của Mỹ (1965 – 1968 và 1972), làm nghĩa vụ hậu phương lớn. Trận “<b>Điện Biên Phủ trên không</b>” (18 – 29/12/1972) buộc Mỹ kí <b>Hiệp định Pa-ri (27/1/1973)</b>, rút hết quân về nước.",
   r"<b>Tổng tiến công và nổi dậy Xuân 1975</b>: chiến dịch Tây Nguyên (mở màn Buôn Ma Thuột 10/3), chiến dịch Huế – Đà Nẵng (giải phóng Đà Nẵng 29/3), <b>chiến dịch Hồ Chí Minh</b> (26/4 – <b>30/4/1975</b>). Đến 2/5/1975 miền Nam hoàn toàn giải phóng, kết thúc 21 năm kháng chiến chống Mỹ.",
  ], S(420, 112, tl([("1965–1968", "Chiến tranh cục bộ"), ("Tết 1968", "Tổng tiến công"), ("27/1/1973", "Hiệp định Pa-ri"), ("10/3/1975", "Buôn Ma Thuột"), ("30/4/1975", "Giải phóng Sài Gòn")]), cap="Các mốc chính của cuộc kháng chiến chống Mỹ (1965 – 1975)"),
  [(r"So sánh các chiến lược chiến tranh của Mỹ", r"Lập bảng: thời gian, lực lượng chủ yếu, vai trò quân Mỹ, thắng lợi tiêu biểu của ta.",
    [(r"So sánh “Chiến tranh cục bộ” với “Chiến tranh đặc biệt” về lực lượng tham chiến.", [
      r"“Chiến tranh đặc biệt”: quân đội Sài Gòn là chủ yếu, quân Mỹ chỉ làm cố vấn.",
      r"“Chiến tranh cục bộ”: quân Mỹ, quân đồng minh trực tiếp tham chiến cùng quân đội Sài Gòn, trong đó quân Mỹ giữ vai trò quan trọng.",
      r"Giống nhau: đều là chiến tranh xâm lược thực dân kiểu mới, nhằm biến miền Nam thành thuộc địa kiểu mới của Mỹ.",
      r"Vậy điểm khác cơ bản là trong “Chiến tranh cục bộ” quân Mỹ trực tiếp tham chiến, quy mô và tính chất ác liệt lớn hơn."])]),
   (r"Tính độ dài một cuộc kháng chiến", r"Lấy năm kết thúc trừ năm bắt đầu.",
    [(r"Cuộc kháng chiến chống Mỹ cứu nước tính từ năm 1954 đến năm 1975 kéo dài bao nhiêu năm? Từ Hiệp định Pa-ri đến ngày giải phóng miền Nam là bao lâu?", [
      r"Kháng chiến chống Mỹ: $1975 - 1954 = 21$ năm.",
      r"Từ 27/1/1973 đến 30/4/1975 là khoảng 2 năm 3 tháng.",
      r"Vậy cuộc kháng chiến kéo dài 21 năm; sau Hiệp định Pa-ri khoảng 2 năm 3 tháng thì miền Nam được giải phóng."])]),
  ]),
 U(r"Bài 17. Việt Nam từ năm 1976 đến năm 1991", [
   r"<b>Thống nhất đất nước về mặt nhà nước</b>: Hội nghị Hiệp thương chính trị (11/1975); <b>Tổng tuyển cử bầu Quốc hội chung ngày 25/4/1976</b>; Quốc hội khoá VI (7/1976) đặt tên nước là <b>Cộng hoà xã hội chủ nghĩa Việt Nam</b>, thủ đô Hà Nội, Sài Gòn – Gia Định đổi tên thành Thành phố Hồ Chí Minh.",
   r"<b>Bảo vệ Tổ quốc</b>: chiến tranh bảo vệ biên giới Tây Nam chống tập đoàn Khơ-me Đỏ; giúp nhân dân Cam-pu-chia giải phóng Phnôm Pênh (7/1/1979). Chiến đấu bảo vệ biên giới phía Bắc (từ 17/2/1979).",
   r"1976 – 1985: thực hiện các kế hoạch 5 năm (1976 – 1980, 1981 – 1985), đạt một số thành tựu nhưng mắc sai lầm về cơ chế quan liêu, bao cấp; giữa những năm 1980 đất nước <b>khủng hoảng kinh tế – xã hội</b> (lạm phát rất cao).",
   r"Đại hội Đảng lần thứ VI (<b>12/1986</b>) đề ra đường lối <b>Đổi mới</b>, trọng tâm là đổi mới kinh tế: xoá bỏ cơ chế quan liêu bao cấp, phát triển kinh tế hàng hoá nhiều thành phần theo cơ chế thị trường có sự quản lí của Nhà nước. Thành tựu bước đầu: từ năm 1989 Việt Nam xuất khẩu gạo; lạm phát được kiềm chế.",
  ], S(400, 110, chain([("1976–1985", "bao cấp, khủng hoảng"), ("12/1986", "Đại hội VI – Đổi mới"), ("1989", "xuất khẩu gạo")], W=400, w=120), cap="Từ khủng hoảng đến Đổi mới"),
  [(r"Giải thích sự cần thiết của Đổi mới", r"Xuất phát từ khủng hoảng trong nước + tác động của tình hình thế giới (cách mạng khoa học – kĩ thuật, cải tổ ở Liên Xô, cải cách ở Trung Quốc).",
    [(r"Vì sao Việt Nam phải tiến hành Đổi mới từ năm 1986?", [
      r"Trong nước: kinh tế – xã hội khủng hoảng kéo dài, sản xuất trì trệ, lạm phát cao, đời sống nhân dân khó khăn.",
      r"Nguyên nhân chính là sai lầm do chủ quan, nóng vội, duy trì quá lâu cơ chế quan liêu bao cấp.",
      r"Thế giới: cách mạng khoa học – kĩ thuật phát triển, nhiều nước xã hội chủ nghĩa tiến hành cải cách.",
      r"Vậy Đổi mới là yêu cầu bức thiết để đưa đất nước ra khỏi khủng hoảng và phát triển."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 5. Thế giới từ năm 1991 đến nay", [
  r"Trật tự thế giới mới hình thành theo xu hướng đa cực; xu thế hoà bình, hợp tác và phát triển, nhưng xung đột, khủng bố vẫn diễn ra.",
  r"Liên bang Nga, Mỹ, Trung Quốc sau năm 1991; ASEAN mở rộng thành ASEAN 10 và xây dựng Cộng đồng ASEAN (2015).",
 ], [
 U(r"Bài 18. Trật tự thế giới mới từ năm 1991 đến nay. Liên bang Nga và nước Mỹ", [
   r"Sau khi trật tự hai cực sụp đổ, thế giới chuyển dần sang trật tự <b>đa cực</b> với nhiều trung tâm (Mỹ, Liên minh châu Âu, Trung Quốc, Nga, Nhật Bản…). Mỹ muốn xác lập trật tự đơn cực nhưng không thực hiện được.",
   r"Xu thế chung: các nước tập trung <b>phát triển kinh tế</b>, quan hệ hoà dịu, hợp tác; tuy nhiên vẫn có xung đột sắc tộc, tôn giáo, tranh chấp lãnh thổ; chủ nghĩa khủng bố (sự kiện 11/9/2001 ở Mỹ).",
   r"<b>Liên bang Nga</b>: là “quốc gia kế tục Liên Xô”. Thập niên 1990 (thời En-xin) kinh tế khó khăn, chính trị bất ổn; từ năm 2000 (thời Pu-tin) kinh tế phục hồi, vị thế quốc tế được nâng lên.",
   r"<b>Mỹ</b>: vẫn là nền kinh tế lớn nhất thế giới, đi đầu khoa học – công nghệ; chịu tác động của khủng hoảng tài chính 2008; tham gia nhiều liên kết, chi phối nhiều tổ chức quốc tế.",
  ], S(400, 120, tree("Thế giới sau 1991", [("Đa cực", "nhiều trung tâm"), ("Hợp tác", "ưu tiên kinh tế"), ("Thách thức", "xung đột, khủng bố")], W=400, w=124), cap="Xu thế phát triển của thế giới sau Chiến tranh lạnh"),
  [(r"Nhận biết xu thế phát triển của thế giới", r"Nêu xu thế chủ đạo (hoà bình, hợp tác, phát triển) và các thách thức; liên hệ cơ hội cho Việt Nam.",
    [(r"Xu thế hoà bình, hợp tác và phát triển sau năm 1991 tạo cơ hội gì cho Việt Nam?", [
      r"Các nước ưu tiên phát triển kinh tế, mở rộng hợp tác ⇒ Việt Nam có điều kiện thu hút vốn, công nghệ, mở rộng thị trường.",
      r"Quan hệ quốc tế hoà dịu ⇒ Việt Nam bình thường hoá quan hệ với nhiều nước, gia nhập các tổ chức khu vực, quốc tế.",
      r"Thách thức: cạnh tranh gay gắt, nguy cơ tụt hậu, các vấn đề an ninh phi truyền thống.",
      r"Vậy xu thế mới giúp Việt Nam hội nhập sâu rộng, nhưng phải chủ động nắm bắt thời cơ và vượt qua thách thức."])]),
  ]),
 U(r"Bài 19. Trung Quốc và các nước Đông Nam Á từ năm 1991 đến nay", [
   r"<b>Trung Quốc</b> tiếp tục cải cách – mở cửa: tăng trưởng kinh tế cao trong thời gian dài, gia nhập WTO (12/2001), từ năm 2010 trở thành nền kinh tế lớn thứ hai thế giới; năm 2003 phóng tàu Thần Châu 5 đưa người vào vũ trụ; thu hồi Hồng Công (1/7/1997) và Ma Cao (20/12/1999).",
   r"<b>ASEAN mở rộng</b>: Bru-nây (1984), <b>Việt Nam (28/7/1995)</b>, Lào và Mi-an-ma (7/1997), Cam-pu-chia (4/1999) ⇒ “ASEAN 10”.",
   r"ASEAN thông qua <b>Hiến chương ASEAN</b> (2007); ngày <b>31/12/2015</b> chính thức thành lập <b>Cộng đồng ASEAN</b> với ba trụ cột: Cộng đồng Chính trị – An ninh, Cộng đồng Kinh tế, Cộng đồng Văn hoá – Xã hội.",
   r"Các nước Đông Nam Á đạt nhiều thành tựu kinh tế (Xin-ga-po là nước phát triển cao), nhưng còn chênh lệch trình độ giữa các nước, vấn đề Biển Đông, khủng hoảng tài chính 1997 – 1998.",
  ], S(400, 120, tree("Cộng đồng ASEAN (31/12/2015)", [("Chính trị –", "An ninh"), ("Kinh tế", "thị trường chung"), ("Văn hoá –", "Xã hội")], W=400, w=124), cap="Ba trụ cột của Cộng đồng ASEAN"),
  [(r"Lập niên biểu quá trình mở rộng ASEAN", r"Liệt kê nước – năm gia nhập theo thứ tự thời gian; tính khoảng cách các mốc khi đề yêu cầu.",
    [(r"Sắp xếp theo thứ tự gia nhập ASEAN: Lào, Việt Nam, Bru-nây, Cam-pu-chia. Nước nào là thành viên thứ 10?", [
      r"Bru-nây: 1984; Việt Nam: 1995; Lào: 1997; Cam-pu-chia: 1999.",
      r"Sau 5 nước sáng lập, Bru-nây là thành viên thứ 6, Việt Nam thứ 7, Lào và Mi-an-ma thứ 8, 9, Cam-pu-chia thứ 10.",
      r"Vậy thứ tự là Bru-nây → Việt Nam → Lào → Cam-pu-chia; Cam-pu-chia là thành viên thứ 10."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 6. Việt Nam từ năm 1991 đến nay", [
  r"Tiếp tục công cuộc Đổi mới: phát triển kinh tế thị trường định hướng xã hội chủ nghĩa, công nghiệp hoá, hiện đại hoá.",
  r"Hội nhập quốc tế: bình thường hoá quan hệ với Trung Quốc (1991), Mỹ (1995); gia nhập ASEAN (1995), APEC (1998), WTO (2007).",
 ], [
 U(r"Bài 20. Việt Nam từ năm 1991 đến nay", [
   r"Đại hội Đảng lần thứ VII (6/1991) thông qua <b>Cương lĩnh xây dựng đất nước trong thời kì quá độ lên chủ nghĩa xã hội</b>; Hiến pháp năm 1992 và Hiến pháp năm 2013. Đất nước ra khỏi khủng hoảng kinh tế – xã hội (1996), đẩy mạnh <b>công nghiệp hoá, hiện đại hoá</b>.",
   r"<b>Kinh tế</b>: tăng trưởng khá cao, liên tục; cơ cấu chuyển dịch theo hướng tăng tỉ trọng công nghiệp, dịch vụ; từ năm 2008 Việt Nam ra khỏi nhóm nước thu nhập thấp. <b>Xã hội</b>: giảm nghèo nhanh, phổ cập giáo dục, nâng cao chất lượng cuộc sống.",
   r"<b>Đối ngoại</b>: bình thường hoá quan hệ với Trung Quốc (11/1991), với Mỹ (7/1995); gia nhập <b>ASEAN (28/7/1995)</b>, <b>APEC (11/1998)</b>, <b>WTO (11/1/2007)</b>; là Ủy viên không thường trực Hội đồng Bảo an Liên hợp quốc (2008 – 2009, 2020 – 2021).",
   r"Hạn chế: kinh tế phát triển chưa bền vững, năng suất lao động còn thấp; ô nhiễm môi trường; tham nhũng, lãng phí; nguy cơ tụt hậu so với các nước trong khu vực.",
  ], S(420, 112, tl([("11/1991", "Bình thường hoá với TQ"), ("7/1995", "Bình thường hoá với Mỹ"), ("28/7/1995", "Gia nhập ASEAN"), ("11/1998", "Gia nhập APEC"), ("11/1/2007", "Gia nhập WTO")], m=72), cap="Các mốc hội nhập quốc tế của Việt Nam"),
  [(r"Đánh giá thành tựu hội nhập", r"Nêu sự kiện – thời gian – ý nghĩa; nhận xét xu hướng (đa phương hoá, đa dạng hoá quan hệ).",
    [(r"Việc gia nhập WTO năm 2007 có ý nghĩa gì đối với Việt Nam? Tính số năm từ khi gia nhập ASEAN đến khi gia nhập WTO.", [
      r"WTO là tổ chức thương mại toàn cầu; gia nhập giúp Việt Nam mở rộng thị trường xuất khẩu, thu hút đầu tư, tham gia sâu vào chuỗi giá trị toàn cầu.",
      r"Đồng thời doanh nghiệp phải cạnh tranh gay gắt hơn, buộc phải nâng cao chất lượng, đổi mới công nghệ.",
      r"Số năm: $2007 - 1995 = 12$ năm.",
      r"Vậy gia nhập WTO đánh dấu Việt Nam hội nhập toàn diện vào kinh tế thế giới, 12 năm sau khi gia nhập ASEAN."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 7. Cách mạng khoa học – kĩ thuật và xu thế toàn cầu hoá", [
  r"Cách mạng khoa học – kĩ thuật lần thứ hai (từ những năm 40 thế kỉ XX) và Cách mạng công nghiệp lần thứ tư: thành tựu và tác động.",
  r"Toàn cầu hoá: khái niệm, biểu hiện, tác động hai mặt; cơ hội và thách thức với Việt Nam.",
 ], [
 U(r"Bài 21. Cách mạng khoa học – kĩ thuật và xu thế toàn cầu hoá", [
   r"<b>Cách mạng khoa học – kĩ thuật lần thứ hai</b> bắt đầu từ những năm 40 của thế kỉ XX; từ những năm 1970, cách mạng công nghệ trở thành cốt lõi. Đặc điểm: <b>khoa học trở thành lực lượng sản xuất trực tiếp</b>, thời gian từ phát minh đến ứng dụng rút ngắn.",
   r"Thành tựu: máy tính điện tử, Internet, vật liệu mới, năng lượng mới (nguyên tử, Mặt Trời), chinh phục vũ trụ (1957 vệ tinh nhân tạo, 1969 con người lên Mặt Trăng), “cách mạng xanh”, công nghệ sinh học (cừu Đô-li – 1996, bản đồ gen người hoàn thành năm 2003). <b>Cách mạng công nghiệp lần thứ tư</b> (đầu thế kỉ XXI): trí tuệ nhân tạo, Internet vạn vật, dữ liệu lớn.",
   r"<b>Toàn cầu hoá</b> là quá trình tăng lên mạnh mẽ những mối liên hệ, ảnh hưởng, phụ thuộc lẫn nhau giữa các nước. Biểu hiện: thương mại quốc tế tăng nhanh; công ty xuyên quốc gia lớn mạnh; sáp nhập công ty; các tổ chức kinh tế, tài chính quốc tế và khu vực (WTO – 1995, EU, ASEAN, APEC…).",
   r"Tác động hai mặt: <b>tích cực</b> – thúc đẩy sản xuất, tăng trưởng, chuyển dịch cơ cấu kinh tế; <b>tiêu cực</b> – gia tăng bất bình đẳng, nguy cơ đánh mất bản sắc, lệ thuộc. Với Việt Nam: vừa là <b>cơ hội</b> (vốn, công nghệ, thị trường) vừa là <b>thách thức</b> (cạnh tranh, tụt hậu).",
  ], S(400, 112, cmp2("Toàn cầu hoá: cơ hội", ["thu hút vốn, công nghệ", "mở rộng thị trường", "học hỏi kinh nghiệm quản lí"], "Toàn cầu hoá: thách thức", ["cạnh tranh gay gắt", "nguy cơ tụt hậu", "giữ gìn bản sắc dân tộc"]), cap="Tác động hai mặt của toàn cầu hoá đối với Việt Nam"),
  [(r"Phân tích tác động hai mặt", r"Chia làm hai phần tích cực – tiêu cực; mỗi ý gắn với ví dụ cụ thể; rút ra thái độ đúng (tận dụng cơ hội, vượt qua thách thức).",
    [(r"Học sinh cần làm gì để thích ứng với Cách mạng công nghiệp lần thứ tư?", [
      r"Cách mạng 4.0 đòi hỏi nguồn nhân lực có kĩ năng số, ngoại ngữ, khả năng tự học và sáng tạo.",
      r"Học sinh cần học tốt các môn khoa học, tin học, ngoại ngữ; rèn kĩ năng làm việc nhóm, tư duy phản biện.",
      r"Sử dụng Internet, mạng xã hội an toàn, có trách nhiệm; giữ gìn bản sắc văn hoá dân tộc.",
      r"Vậy học sinh cần chủ động học tập, rèn kĩ năng số và kĩ năng mềm để trở thành người lao động có năng lực trong thời đại mới."])]),
  ]),
 ]),
# ===================== PHÂN MÔN ĐỊA LÍ =====================
CH(r"Địa lí – Chương 1. Địa lí dân cư Việt Nam", [
  r"Việt Nam có 54 dân tộc; dân số đông (khoảng 98,5 triệu người năm 2021), cơ cấu dân số đang biến đổi.",
  r"Dân cư phân bố không đều giữa đồng bằng – miền núi, thành thị – nông thôn; hai loại hình quần cư.",
  r"Nguồn lao động dồi dào; vấn đề việc làm và chất lượng lao động. (Số liệu tỉnh/vùng theo sách, trước khi sắp xếp đơn vị hành chính năm 2025.)",
 ], [
 U(r"Bài 1. Dân tộc và dân số", [
   r"Việt Nam có <b>54 dân tộc</b>; dân tộc Kinh chiếm khoảng <b>85,3%</b> dân số (năm 2019), các dân tộc thiểu số khoảng 14,7%. Người Kinh sống chủ yếu ở đồng bằng, trung du, ven biển; các dân tộc thiểu số chủ yếu ở miền núi, trung du. Các dân tộc đoàn kết, mỗi dân tộc có bản sắc văn hoá riêng.",
   r"Năm <b>2021</b>, dân số Việt Nam khoảng <b>98,5 triệu người</b>, đứng thứ 3 Đông Nam Á; năm 2023 vượt mốc 100 triệu. Tỉ lệ gia tăng dân số tự nhiên đã giảm, năm 2021 khoảng <b>0,9%</b>.",
   r"$\text{Tỉ lệ gia tăng tự nhiên (\%)} = \dfrac{\text{Tỉ suất sinh thô (‰)} - \text{Tỉ suất tử thô (‰)}}{10}$.",
   r"<b>Cơ cấu dân số</b>: Việt Nam bước vào thời kì <b>cơ cấu dân số vàng</b> từ năm 2007 (nhóm tuổi lao động đông) và đang <b>già hoá</b> (tỉ lệ người từ 65 tuổi trở lên tăng). Tỉ số giới tính khi sinh còn mất cân bằng (năm 2019 khoảng 111,5 bé trai/100 bé gái).",
  ], S(400, 150, bars(50, 120, 320, 90, [86.0, 90.7, 96.2, 98.5], ["2010", "2015", "2019", "2021"], vmax=100), T(200, 145, "Dân số Việt Nam (triệu người)", "t sm"), cap="Dân số Việt Nam một số năm (Tổng cục Thống kê, làm tròn)"),
  [(r"Tính tỉ lệ gia tăng dân số tự nhiên", r"Lấy tỉ suất sinh thô trừ tỉ suất tử thô (đơn vị ‰) rồi chia 10 để đổi ra %.",
    [(r"Năm 2021, tỉ suất sinh thô của nước ta khoảng 15,7‰, tỉ suất tử thô khoảng 6,4‰. Tính tỉ lệ gia tăng dân số tự nhiên.", [
      r"Hiệu: $15{,}7 - 6{,}4 = 9{,}3$‰.",
      r"Đổi ra %: $9{,}3 : 10 = 0{,}93\%$.",
      r"Vậy tỉ lệ gia tăng dân số tự nhiên năm 2021 khoảng 0,93%."])]),
  ]),
 U(r"Bài 2. Phân bố dân cư, quần cư; lao động và việc làm", [
   r"$\text{Mật độ dân số} = \dfrac{\text{Số dân}}{\text{Diện tích}}$ (người/km²). Năm 2021, mật độ dân số nước ta khoảng <b>297 người/km²</b>, thuộc loại cao trên thế giới.",
   r"<b>Phân bố không đều</b>: tập trung ở đồng bằng, ven biển (Đồng bằng sông Hồng hơn 1 000 người/km²), thưa ở miền núi (Tây Nguyên khoảng 110 người/km²). Năm 2021, tỉ lệ dân thành thị khoảng <b>37%</b>, dân nông thôn khoảng 63%.",
   r"<b>Quần cư nông thôn</b>: làng, ấp (Kinh), bản (Tày, Thái…), buôn, plây (Tây Nguyên), phum, sóc (Khơ-me); hoạt động chủ yếu là nông, lâm, ngư nghiệp. <b>Quần cư thành thị</b>: mật độ cao, nhà ở san sát, hoạt động công nghiệp, dịch vụ. Hà Nội và TP Hồ Chí Minh là đô thị đặc biệt.",
   r"<b>Lao động</b>: lực lượng lao động năm 2021 khoảng 50,6 triệu người, dồi dào, cần cù; hạn chế: tỉ lệ có bằng cấp, chứng chỉ còn thấp (khoảng 26%). Cơ cấu lao động chuyển dịch: giảm tỉ trọng nông – lâm – thuỷ sản (khoảng 29% năm 2021), tăng công nghiệp – xây dựng và dịch vụ. <b>Việc làm</b> là vấn đề gay gắt: thiếu việc làm ở nông thôn, thất nghiệp ở thành thị.",
  ], S(400, 130, table(10, 10, [["Vùng", "Mật độ (người/km²)"], ["Đồng bằng sông Hồng", "≈ 1 090"], ["Đông Nam Bộ", "≈ 780"], ["Trung du và miền núi Bắc Bộ", "≈ 135"], ["Tây Nguyên", "≈ 110"]], [220, 160]), cap="Mật độ dân số một số vùng (năm 2021, làm tròn)"),
  [(r"Tính mật độ dân số", r"Đổi đơn vị cho thống nhất (người và km²), lấy số dân chia diện tích.",
    [(r"Năm 2021, Đồng bằng sông Hồng có khoảng 23,2 triệu người, diện tích khoảng 21,3 nghìn km². Tính mật độ dân số và so sánh với cả nước (297 người/km²).", [
      r"Mật độ $= \dfrac{23\,200\,000}{21\,300} \approx 1\,089$ người/km².",
      r"So sánh: $1\,089 : 297 \approx 3{,}7$ lần.",
      r"Vậy mật độ dân số Đồng bằng sông Hồng khoảng 1 089 người/km², gấp khoảng 3,7 lần trung bình cả nước."])]),
   (r"Tính tỉ lệ dân thành thị", r"Tỉ lệ (%) = số dân thành thị : tổng số dân × 100.",
    [(r"Năm 2021, số dân thành thị nước ta khoảng 36,6 triệu người trên tổng số 98,5 triệu người. Tính tỉ lệ dân thành thị.", [
      r"Tỉ lệ $= \dfrac{36{,}6}{98{,}5} \times 100 \approx 37{,}2\%$.",
      r"Vậy tỉ lệ dân thành thị khoảng 37%, nghĩa là phần lớn dân cư vẫn sống ở nông thôn."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 2. Địa lí các ngành kinh tế", [
  r"Nông nghiệp, lâm nghiệp, thuỷ sản: các nhân tố ảnh hưởng, sự phát triển và phân bố.",
  r"Công nghiệp: các nhân tố, các ngành trọng điểm, trung tâm công nghiệp; phát triển xanh.",
  r"Dịch vụ: giao thông vận tải, bưu chính viễn thông, thương mại, du lịch. Năm 2021, dịch vụ chiếm khoảng 41% GDP.",
 ], [
 U(r"Bài 3. Nông nghiệp", [
   r"<b>Nhân tố tự nhiên</b>: đất (phù sa ở đồng bằng – cây lương thực; feralit, badan ở miền núi, cao nguyên – cây công nghiệp), khí hậu nhiệt đới ẩm gió mùa (cây trồng đa dạng, có thể thâm canh nhiều vụ, nhưng nhiều thiên tai), nguồn nước. <b>Nhân tố kinh tế – xã hội</b>: lao động, chính sách, thị trường, khoa học – công nghệ.",
   r"<b>Trồng trọt</b>: lúa là cây chủ lực; năm 2021 sản lượng lúa khoảng <b>43,9 triệu tấn</b>, diện tích khoảng 7,2 triệu ha. Hai vùng trọng điểm lúa: <b>Đồng bằng sông Cửu Long</b> (lớn nhất) và <b>Đồng bằng sông Hồng</b>. Cây công nghiệp: cà phê (Tây Nguyên), cao su (Đông Nam Bộ, Tây Nguyên), chè (Trung du và miền núi Bắc Bộ), hồ tiêu, điều. Cây ăn quả: ĐBSCL, Đông Nam Bộ, Bắc Giang…",
   r"<b>Chăn nuôi</b>: lợn, gia cầm nuôi nhiều ở đồng bằng; trâu ở Trung du và miền núi Bắc Bộ, bò ở Bắc Trung Bộ, Duyên hải Nam Trung Bộ, Tây Nguyên. Xu hướng: chăn nuôi trang trại, công nghiệp, an toàn sinh học.",
   r"$\text{Năng suất} = \dfrac{\text{Sản lượng}}{\text{Diện tích}}$ (tạ/ha). Xu hướng phát triển: <b>nông nghiệp xanh, hữu cơ, công nghệ cao</b>, gắn với chuỗi giá trị và thích ứng biến đổi khí hậu.",
  ], S(400, 120, tree("Nông nghiệp Việt Nam", [("Cây lúa", "ĐBSCL, ĐBSH"), ("Cây CN", "cà phê, cao su, chè"), ("Chăn nuôi", "lợn, gia cầm, trâu bò")], W=400, w=126), cap="Các ngành chính của nông nghiệp"),
  [(r"Tính năng suất cây trồng", r"Đổi sản lượng ra tạ (1 tấn = 10 tạ) rồi chia cho diện tích (ha).",
    [(r"Năm 2021, nước ta có diện tích lúa khoảng 7,24 triệu ha, sản lượng khoảng 43,85 triệu tấn. Tính năng suất lúa.", [
      r"Năng suất $= \dfrac{43{,}85}{7{,}24} \approx 6{,}06$ tấn/ha.",
      r"Đổi ra tạ: $6{,}06 \times 10 \approx 60{,}6$ tạ/ha.",
      r"Vậy năng suất lúa năm 2021 khoảng 60,6 tạ/ha."])]),
  ]),
 U(r"Bài 4. Lâm nghiệp và thuỷ sản", [
   r"<b>Rừng</b> gồm ba loại theo mục đích sử dụng: <b>rừng sản xuất</b> (khai thác gỗ, lâm sản), <b>rừng phòng hộ</b> (đầu nguồn, ven biển – chống lũ, xói mòn, cát bay), <b>rừng đặc dụng</b> (vườn quốc gia, khu bảo tồn: Cúc Phương, Cát Tiên…). Năm 2021, độ che phủ rừng khoảng <b>42%</b>.",
   r"Hoạt động lâm nghiệp: trồng rừng, khai thác gỗ và chế biến lâm sản, bảo vệ rừng. Gỗ và sản phẩm gỗ là mặt hàng xuất khẩu chủ lực.",
   r"<b>Thuỷ sản</b>: có nhiều thuận lợi (vùng biển rộng, nhiều ngư trường, nhiều sông, hồ, bãi triều, đầm phá). Năm 2021, tổng sản lượng thuỷ sản khoảng <b>8,8 triệu tấn</b>, trong đó <b>nuôi trồng</b> khoảng 4,9 triệu tấn, lớn hơn khai thác (khoảng 3,9 triệu tấn).",
   r"Các ngư trường trọng điểm: Cà Mau – Kiên Giang, Ninh Thuận – Bình Thuận – Bà Rịa – Vũng Tàu, Hải Phòng – Quảng Ninh, Hoàng Sa – Trường Sa. Đồng bằng sông Cửu Long dẫn đầu nuôi trồng (cá tra, tôm).",
  ], S(400, 150, bars(70, 118, 260, 88, [3.9, 4.9], ["Khai thác", "Nuôi trồng"], vmax=5.5, gap=50), T(200, 143, "Sản lượng thuỷ sản năm 2021 (triệu tấn)", "t sm"), cap="Cơ cấu sản lượng thuỷ sản (năm 2021, làm tròn)"),
  [(r"Tính cơ cấu (tỉ trọng)", r"Tỉ trọng thành phần (%) = giá trị thành phần : tổng × 100; tổng các tỉ trọng bằng 100%.",
    [(r"Năm 2021, sản lượng thuỷ sản khai thác khoảng 3,94 triệu tấn, nuôi trồng khoảng 4,85 triệu tấn. Tính tỉ trọng mỗi loại và nhận xét.", [
      r"Tổng sản lượng: $3{,}94 + 4{,}85 = 8{,}79$ triệu tấn.",
      r"Nuôi trồng: $\dfrac{4{,}85}{8{,}79} \times 100 \approx 55{,}2\%$; khai thác: $100 - 55{,}2 = 44{,}8\%$.",
      r"Vậy nuôi trồng chiếm khoảng 55,2%, khai thác khoảng 44,8%: nuôi trồng đã vượt khai thác."])]),
  ]),
 U(r"Bài 5. Công nghiệp", [
   r"<b>Nhân tố</b>: tài nguyên khoáng sản đa dạng (than, dầu khí, bô-xít, sắt…), nguồn thuỷ năng lớn; nguồn lao động đông, giá rẻ; thị trường rộng; chính sách thu hút đầu tư nước ngoài; cơ sở hạ tầng ngày càng hoàn thiện.",
   r"<b>Công nghiệp khai thác nhiên liệu</b>: than (chủ yếu ở Quảng Ninh), dầu khí (thềm lục địa phía Nam). <b>Sản xuất điện</b>: thuỷ điện (Sơn La – 2 400 MW, Hoà Bình – 1 920 MW trên sông Đà; Y-a-ly trên sông Xê Xan), nhiệt điện (Phả Lại, Uông Bí, Phú Mỹ, Cà Mau), điện gió và điện mặt trời phát triển nhanh ở Ninh Thuận, Bình Thuận.",
   r"<b>Công nghiệp chế biến, chế tạo</b> chiếm tỉ trọng lớn nhất: chế biến lương thực – thực phẩm; dệt, may, da giày; <b>sản xuất điện tử, máy vi tính</b> (Bắc Ninh, Thái Nguyên, TP Hồ Chí Minh) là mặt hàng xuất khẩu hàng đầu.",
   r"<b>Phân bố</b>: tập trung ở Đồng bằng sông Hồng và Đông Nam Bộ. Hai trung tâm công nghiệp lớn nhất: <b>TP Hồ Chí Minh</b> và <b>Hà Nội</b>; các trung tâm lớn khác: Hải Phòng, Bình Dương, Đồng Nai, Bà Rịa – Vũng Tàu, Đà Nẵng… Xu hướng: <b>công nghiệp xanh</b>, tiết kiệm năng lượng, giảm phát thải.",
  ], S(400, 132, table(10, 10, [["Nhà máy thuỷ điện", "Sông", "Công suất"], ["Sơn La", "Đà", "2 400 MW"], ["Hoà Bình", "Đà", "1 920 MW"], ["Lai Châu", "Đà", "1 200 MW"], ["Y-a-ly", "Xê Xan", "720 MW"]], [170, 100, 110]), cap="Một số nhà máy thuỷ điện lớn"),
  [(r"Xác định nhân tố ảnh hưởng đến phân bố công nghiệp", r"Gắn ngành với nguồn nguyên, nhiên liệu (khai thác, thuỷ điện), với thị trường và lao động (chế biến, dệt may, điện tử).",
    [(r"Vì sao các nhà máy thuỷ điện lớn tập trung ở Trung du và miền núi Bắc Bộ và Tây Nguyên, còn các nhà máy nhiệt điện chạy bằng than lại tập trung ở Quảng Ninh và lân cận?", [
      r"Thuỷ điện cần sông có độ dốc lớn, lưu lượng nước nhiều ⇒ phân bố ở miền núi (sông Đà, sông Xê Xan…).",
      r"Nhiệt điện than cần nguồn than lớn, vận chuyển thuận lợi ⇒ gần mỏ than Quảng Ninh (Phả Lại, Uông Bí).",
      r"Vậy phân bố các nhà máy điện gắn chặt với nguồn năng lượng: thuỷ năng ở vùng núi, than ở Quảng Ninh."])]),
  ]),
 U(r"Bài 6. Dịch vụ: giao thông vận tải, bưu chính viễn thông", [
   r"<b>Vai trò của dịch vụ</b>: kết nối sản xuất với tiêu dùng, các vùng với nhau và với thế giới; tạo việc làm. Năm 2021, khu vực dịch vụ chiếm khoảng <b>41% GDP</b>, công nghiệp – xây dựng khoảng 38%, nông – lâm – thuỷ sản khoảng 12%.",
   r"<b>Đường bộ</b> chuyên chở nhiều hàng hoá, hành khách nhất; tuyến quan trọng: <b>quốc lộ 1</b> (Lạng Sơn – Cà Mau), đường Hồ Chí Minh, các tuyến cao tốc (Bắc – Nam). <b>Đường sắt Thống Nhất</b> Hà Nội – TP Hồ Chí Minh dài khoảng 1 726 km.",
   r"<b>Đường biển</b>: cảng lớn Hải Phòng, Cái Lân, Đà Nẵng, Sài Gòn, Cái Mép – Thị Vải. <b>Đường hàng không</b>: các sân bay quốc tế Nội Bài, Đà Nẵng, Tân Sơn Nhất, Cam Ranh… <b>Đường ống</b> vận chuyển dầu, khí.",
   r"<b>Bưu chính viễn thông</b> phát triển nhanh, hiện đại: mạng di động 4G phủ rộng, 5G đang triển khai; Internet, thương mại điện tử, chuyển đổi số tăng mạnh.",
  ], S(400, 150, bars(60, 118, 300, 90, [12.4, 37.9, 40.9, 8.8], ["N–L–TS", "CN–XD", "Dịch vụ", "Thuế SP"], vmax=45), T(200, 143, "Cơ cấu GDP năm 2021 (%)", "t sm"), cap="Cơ cấu GDP theo khu vực kinh tế (năm 2021)"),
  [(r"Nhận xét biểu đồ cơ cấu kinh tế", r"Đọc giá trị từng thành phần, so sánh lớn – nhỏ, rút ra đặc điểm; nếu có nhiều năm thì nêu xu hướng tăng/giảm.",
    [(r"Dựa vào biểu đồ cơ cấu GDP năm 2021, nhận xét vị trí của khu vực dịch vụ.", [
      r"Dịch vụ chiếm 40,9% – lớn nhất trong các khu vực.",
      r"Công nghiệp – xây dựng 37,9%, nông – lâm – thuỷ sản chỉ 12,4%.",
      r"Tổng dịch vụ và công nghiệp – xây dựng là $40{,}9 + 37{,}9 = 78{,}8\%$.",
      r"Vậy dịch vụ là khu vực có tỉ trọng lớn nhất trong GDP, phù hợp xu hướng công nghiệp hoá, hiện đại hoá."])]),
  ]),
 U(r"Bài 7. Thương mại và du lịch", [
   r"<b>Nội thương</b>: thị trường thống nhất, hàng hoá phong phú; phát triển mạnh siêu thị, trung tâm thương mại, thương mại điện tử. Hà Nội và TP Hồ Chí Minh là hai trung tâm thương mại lớn nhất.",
   r"<b>Ngoại thương</b>: năm 2021, tổng kim ngạch xuất nhập khẩu khoảng <b>668 tỉ USD</b> (xuất khẩu khoảng 336 tỉ USD, nhập khẩu khoảng 332 tỉ USD) ⇒ xuất siêu khoảng 4 tỉ USD. Mặt hàng xuất khẩu chủ lực: điện thoại, máy tính – điện tử, dệt may, giày dép, gỗ, nông – thuỷ sản. Thị trường xuất khẩu lớn nhất: Hoa Kỳ; nhập khẩu lớn nhất: Trung Quốc.",
   r"<b>Du lịch</b>: tài nguyên tự nhiên (bãi biển, hang động, vịnh: Hạ Long, Phong Nha – Kẻ Bàng) và văn hoá (Cố đô Huế, Phố cổ Hội An, Thánh địa Mỹ Sơn, Hoàng thành Thăng Long, Thành nhà Hồ, Tràng An; lễ hội, ẩm thực). Năm 2019 đón khoảng 18 triệu lượt khách quốc tế; giảm mạnh do đại dịch COVID-19 (2020 – 2021) rồi phục hồi.",
   r"$\text{Cán cân xuất nhập khẩu} = \text{Giá trị xuất khẩu} - \text{Giá trị nhập khẩu}$: dương là xuất siêu, âm là nhập siêu.",
  ], S(400, 150, bars(80, 118, 240, 90, [336, 332], ["Xuất khẩu", "Nhập khẩu"], vmax=360, gap=50), T(200, 143, "Năm 2021 (tỉ USD, làm tròn)", "t sm"), cap="Giá trị xuất khẩu và nhập khẩu năm 2021"),
  [(r"Tính cán cân và tỉ lệ xuất khẩu", r"Cán cân = xuất – nhập; tỉ trọng xuất khẩu trong tổng kim ngạch = xuất : (xuất + nhập) × 100.",
    [(r"Năm 2021, giá trị xuất khẩu khoảng 336,3 tỉ USD, nhập khẩu khoảng 332,2 tỉ USD. Tính cán cân xuất nhập khẩu và tỉ trọng xuất khẩu trong tổng kim ngạch.", [
      r"Cán cân: $336{,}3 - 332{,}2 = 4{,}1$ tỉ USD > 0 ⇒ xuất siêu.",
      r"Tổng kim ngạch: $336{,}3 + 332{,}2 = 668{,}5$ tỉ USD.",
      r"Tỉ trọng xuất khẩu: $\dfrac{336{,}3}{668{,}5} \times 100 \approx 50{,}3\%$.",
      r"Vậy năm 2021 nước ta xuất siêu khoảng 4,1 tỉ USD; xuất khẩu chiếm khoảng 50,3% tổng kim ngạch."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 3. Sự phân hoá lãnh thổ (các vùng kinh tế)", [
  r"Theo sách, nước ta có 6 vùng kinh tế – xã hội; Bắc Trung Bộ và Duyên hải Nam Trung Bộ được học riêng (số tỉnh theo phân chia trước tháng 7/2025).",
  r"Mỗi vùng: vị trí, phạm vi; điều kiện tự nhiên và tài nguyên; dân cư, xã hội; sự phát triển và phân bố kinh tế; các trung tâm kinh tế.",
  r"Phát triển tổng hợp kinh tế biển và bảo vệ chủ quyền biển đảo.",
 ], [
 U(r"Bài 8. Vùng Trung du và miền núi Bắc Bộ", [
   r"Gồm 14 tỉnh, diện tích khoảng 95,2 nghìn km² – <b>lớn nhất</b> cả nước; giáp Trung Quốc, Lào, Đồng bằng sông Hồng, Bắc Trung Bộ và vịnh Bắc Bộ. Chia hai tiểu vùng: <b>Đông Bắc</b> (núi trung bình, thấp, hướng vòng cung) và <b>Tây Bắc</b> (núi cao, hiểm trở; đỉnh Phan-xi-păng 3 143 m).",
   r"<b>Thế mạnh</b>: khoáng sản phong phú nhất nước (than Quảng Ninh, a-pa-tit Lào Cai, sắt Thái Nguyên, thiếc Cao Bằng…); <b>thuỷ năng lớn</b> (sông Đà: thuỷ điện Hoà Bình, Sơn La, Lai Châu); khí hậu có mùa đông lạnh – trồng chè, rau ôn đới, cây dược liệu; đồng cỏ nuôi trâu, bò; du lịch (vịnh Hạ Long, Sa Pa).",
   r"Dân cư thưa (khoảng 135 người/km² năm 2021), nhiều dân tộc (Tày, Nùng, Thái, Mường, Dao, Mông…), đời sống còn khó khăn. Trung tâm kinh tế: Thái Nguyên, Việt Trì, Hạ Long, Lạng Sơn, Lào Cai.",
   r"Hạn chế: địa hình chia cắt, giao thông khó khăn; thiên tai (lũ quét, sạt lở, sương muối); rừng bị suy giảm cần bảo vệ.",
  ], S(400, 132, cmp2("Đông Bắc", ["núi thấp, cánh cung", "than, sắt, thiếc", "chè, du lịch Hạ Long", "nhiệt điện, khai khoáng"], "Tây Bắc", ["núi cao, hiểm trở", "thuỷ điện sông Đà", "chăn nuôi bò, rau ôn đới", "du lịch Sa Pa, Mộc Châu"]), cap="Hai tiểu vùng của Trung du và miền núi Bắc Bộ"),
  [(r"Tính mật độ, so sánh vùng", r"Mật độ = số dân : diện tích; so sánh với cả nước để rút ra nhận xét.",
    [(r"Năm 2021, vùng có khoảng 12,9 triệu dân, diện tích khoảng 95,2 nghìn km². Tính mật độ dân số và so sánh với cả nước (297 người/km²).", [
      r"Mật độ $= \dfrac{12\,900\,000}{95\,200} \approx 135{,}5$ người/km².",
      r"So sánh: 135,5 < 297, chưa bằng một nửa mức trung bình cả nước.",
      r"Vậy Trung du và miền núi Bắc Bộ có mật độ khoảng 136 người/km², dân cư thưa thớt so với cả nước."])]),
  ]),
 U(r"Bài 9. Vùng Đồng bằng sông Hồng", [
   r"Gồm 11 tỉnh, thành phố (có Hà Nội, Hải Phòng), diện tích khoảng 21,3 nghìn km²; giáp Trung du và miền núi Bắc Bộ, Bắc Trung Bộ và vịnh Bắc Bộ, có đảo Cát Bà, Bạch Long Vĩ.",
   r"<b>Điều kiện tự nhiên</b>: đất phù sa màu mỡ do sông Hồng và sông Thái Bình bồi đắp; khí hậu có mùa đông lạnh ⇒ phát triển <b>vụ đông</b> với rau ôn đới, ngô, khoai tây; tài nguyên: than nâu, khí tự nhiên, đá vôi, sét; bờ biển thuận lợi cho cảng và du lịch.",
   r"<b>Dân cư</b>: đông nhất và mật độ cao nhất cả nước (khoảng 1 090 người/km² năm 2021); lao động có trình độ; nhiều di tích, làng nghề. Hạn chế: sức ép dân số lên việc làm, môi trường.",
   r"<b>Kinh tế</b>: công nghiệp phát triển sớm, điện tử ở Bắc Ninh, Hà Nội; nông nghiệp có <b>năng suất lúa cao nhất cả nước</b>; dịch vụ: Hà Nội là trung tâm chính trị, kinh tế, văn hoá; Hải Phòng là cảng biển lớn ở miền Bắc. Trung tâm kinh tế: Hà Nội, Hải Phòng.",
  ], S(400, 120, tree("Đồng bằng sông Hồng", [("Hà Nội", "thủ đô, đa ngành"), ("Hải Phòng", "cảng biển lớn"), ("Bắc Ninh", "điện tử")], W=400, w=124), cap="Các trung tâm kinh tế tiêu biểu"),
  [(r"Giải thích đặc điểm kinh tế – xã hội của vùng", r"Liên hệ đặc điểm cần giải thích với các nhân tố: tự nhiên (đất, khí hậu), dân cư, lịch sử khai thác, vị trí.",
    [(r"Vì sao Đồng bằng sông Hồng có mật độ dân số cao nhất cả nước?", [
      r"Đất phù sa màu mỡ, nguồn nước dồi dào, thuận lợi trồng lúa nước – nghề cần nhiều lao động.",
      r"Lịch sử khai thác lâu đời, là cái nôi của nền văn minh lúa nước sông Hồng.",
      r"Có thủ đô Hà Nội và nhiều đô thị, khu công nghiệp thu hút lao động.",
      r"Vậy nhờ điều kiện tự nhiên thuận lợi, lịch sử định cư lâu đời và kinh tế phát triển, vùng có mật độ dân số cao nhất cả nước."])]),
  ]),
 U(r"Bài 10. Vùng Bắc Trung Bộ", [
   r"Gồm 6 tỉnh từ <b>Thanh Hoá đến Thừa Thiên Huế</b>; lãnh thổ hẹp ngang, kéo dài; phía tây là dãy Trường Sơn Bắc giáp Lào, phía đông là biển. Là cầu nối Bắc – Nam, cửa ngõ ra biển của Lào.",
   r"<b>Tự nhiên</b>: từ tây sang đông: núi, gò đồi – đồng bằng nhỏ hẹp – biển, đảo. Mùa hạ chịu <b>gió phơn Tây Nam (gió Lào)</b> khô nóng; mùa mưa vào thu – đông, nhiều <b>bão, lũ</b>; vùng cát ven biển. Tài nguyên: rừng (diện tích lớn), sắt (Thạch Khê – Hà Tĩnh), đá vôi, titan.",
   r"<b>Kinh tế</b>: nông nghiệp – trồng lúa ở đồng bằng Thanh – Nghệ – Tĩnh, cây công nghiệp, chăn nuôi bò; lâm nghiệp; nuôi trồng và khai thác thuỷ sản. Công nghiệp: xi măng, lọc hoá dầu <b>Nghi Sơn</b> (Thanh Hoá), luyện thép Vũng Áng (Hà Tĩnh).",
   r"<b>Du lịch</b>: di sản thế giới Phong Nha – Kẻ Bàng, Cố đô Huế, Thành nhà Hồ; bãi biển Sầm Sơn, Cửa Lò. Trung tâm kinh tế: Thanh Hoá, Vinh, Huế.",
  ], S(400, 110, chain([("Phía tây", "núi, gò đồi"), ("Đồng bằng", "nhỏ hẹp"), ("Phía đông", "biển, đảo")], W=400, w=112), T(200, 100, "Lát cắt tây → đông: phát triển kinh tế núi – đồng bằng – biển", "t sm a"), cap="Cấu trúc lãnh thổ Bắc Trung Bộ"),
  [(r"Phân tích ảnh hưởng của thiên tai", r"Xác định thiên tai đặc trưng → nguyên nhân (vị trí, địa hình, khí hậu) → ảnh hưởng → biện pháp.",
    [(r"Vì sao Bắc Trung Bộ phải chú trọng trồng rừng phòng hộ?", [
      r"Vùng thường xuyên chịu bão, lũ; sông ngắn, dốc nên lũ lên nhanh.",
      r"Ven biển có nhiều cồn cát, cát bay, cát chảy lấn đồng ruộng.",
      r"Rừng đầu nguồn điều tiết nước, chống lũ, xói mòn; rừng ven biển chắn gió, chắn cát.",
      r"Vậy trồng và bảo vệ rừng phòng hộ giúp giảm thiệt hại do thiên tai và bảo vệ môi trường sống của vùng."])]),
  ]),
 U(r"Bài 11. Vùng Duyên hải Nam Trung Bộ", [
   r"Gồm 8 tỉnh, thành phố từ <b>Đà Nẵng đến Bình Thuận</b>; có hai quần đảo <b>Hoàng Sa</b> (thành phố Đà Nẵng) và <b>Trường Sa</b> (tỉnh Khánh Hoà) – có ý nghĩa đặc biệt về quốc phòng, kinh tế biển.",
   r"<b>Tự nhiên</b>: núi, gò đồi phía tây; đồng bằng nhỏ hẹp bị chia cắt; bờ biển khúc khuỷu với nhiều vũng, vịnh (Vân Phong, Cam Ranh, Dung Quất) thuận lợi xây cảng nước sâu; Ninh Thuận, Bình Thuận khô hạn nhất nước. Khó khăn: hạn hán, hoang mạc hoá, bão.",
   r"<b>Kinh tế biển</b> là thế mạnh: khai thác, nuôi trồng thuỷ sản (tôm hùm, cá), làm muối (Sa Huỳnh, Cà Ná), du lịch biển (Nha Trang, Đà Nẵng, Mũi Né), cảng biển. Công nghiệp: lọc dầu <b>Dung Quất</b> (Quảng Ngãi), các khu kinh tế ven biển; năng lượng tái tạo (điện gió, mặt trời ở Ninh Thuận, Bình Thuận).",
   r"Di sản văn hoá thế giới: Phố cổ Hội An, Thánh địa Mỹ Sơn (Quảng Nam). Trung tâm kinh tế: <b>Đà Nẵng</b> (lớn nhất), Quy Nhơn, Nha Trang, Phan Thiết.",
  ], S(400, 120, tree("Kinh tế biển Nam Trung Bộ", [("Thuỷ sản", "đánh bắt, nuôi"), ("Du lịch", "Nha Trang, Hội An"), ("Cảng – CN", "Dung Quất, Vân Phong")], W=400, w=128), cap="Các thế mạnh kinh tế biển của vùng"),
  [(r"Giải thích thế mạnh kinh tế của vùng", r"Từ điều kiện tự nhiên (bờ biển, khí hậu, ngư trường) suy ra ngành có lợi thế.",
    [(r"Vì sao nghề làm muối phát triển mạnh ở Duyên hải Nam Trung Bộ (Sa Huỳnh, Cà Ná)?", [
      r"Khí hậu nắng nóng quanh năm, lượng mưa thấp, đặc biệt ở Ninh Thuận, Bình Thuận.",
      r"Nước biển có độ mặn cao, ít sông lớn đổ ra biển.",
      r"Bờ biển có nhiều bãi phẳng thuận lợi làm ruộng muối.",
      r"Vậy nhờ nắng nhiều, ít mưa, nước biển mặn, vùng có điều kiện lí tưởng cho nghề làm muối."])]),
  ]),
 U(r"Bài 12. Vùng Tây Nguyên", [
   r"Gồm 5 tỉnh: <b>Kon Tum, Gia Lai, Đắk Lắk, Đắk Nông, Lâm Đồng</b>; diện tích khoảng 54,5 nghìn km²; là vùng <b>duy nhất không giáp biển</b>; giáp Lào, Cam-pu-chia; có vị trí chiến lược về quốc phòng.",
   r"<b>Tự nhiên</b>: các cao nguyên xếp tầng, <b>đất badan</b> màu mỡ diện tích lớn; khí hậu cận xích đạo, có mùa khô kéo dài (thiếu nước tưới); rừng còn nhiều; thuỷ năng trên các sông Xê Xan, Xrê Pốk, Đồng Nai; khoáng sản <b>bô-xít</b> trữ lượng lớn.",
   r"<b>Kinh tế</b>: vùng chuyên canh cây công nghiệp lâu năm lớn nhất: <b>cà phê</b> (Đắk Lắk nhiều nhất), cao su, hồ tiêu, chè (Lâm Đồng); rau, hoa ôn đới (Đà Lạt). Thuỷ điện (Y-a-ly…), khai thác bô-xít sản xuất alumin (Tân Rai, Nhân Cơ).",
   r"<b>Dân cư</b>: thưa nhất (khoảng 110 người/km² năm 2021), nhiều dân tộc (Gia-rai, Ê-đê, Ba-na, Xơ-đăng, Cơ-ho…). <b>Không gian văn hoá Cồng chiêng Tây Nguyên</b> được UNESCO công nhận (2005). Trung tâm: Buôn Ma Thuột, Pleiku, Đà Lạt.",
  ], S(400, 120, tree("Tây Nguyên", [("Đất badan", "cà phê, cao su"), ("Thuỷ năng", "Xê Xan, Xrê Pốk"), ("Bô-xít", "sản xuất alumin")], W=400, w=126), cap="Các thế mạnh tài nguyên của Tây Nguyên"),
  [(r"Tính mật độ dân số, nhận xét", r"Mật độ = số dân : diện tích; so với cả nước và các vùng khác.",
    [(r"Năm 2021, Tây Nguyên có khoảng 6,1 triệu người, diện tích khoảng 54,5 nghìn km². Tính mật độ dân số và cho biết vì sao phải phát triển cây công nghiệp gắn với bảo vệ rừng.", [
      r"Mật độ $= \dfrac{6\,100\,000}{54\,500} \approx 112$ người/km² – thấp nhất trong các vùng.",
      r"Mở rộng diện tích cây công nghiệp ồ ạt dẫn đến phá rừng, làm cạn kiệt nước ngầm trong mùa khô.",
      r"Vậy mật độ khoảng 112 người/km²; phát triển cây công nghiệp phải gắn với bảo vệ rừng để giữ nguồn nước và cân bằng sinh thái."])]),
  ]),
 U(r"Bài 13. Vùng Đông Nam Bộ", [
   r"Gồm 6 tỉnh, thành phố: <b>TP Hồ Chí Minh, Bình Dương, Bình Phước, Tây Ninh, Đồng Nai, Bà Rịa – Vũng Tàu</b>; diện tích khoảng 23,6 nghìn km²; vị trí thuận lợi giao lưu trong nước và quốc tế (cảng, sân bay).",
   r"<b>Tự nhiên</b>: địa hình thoải, đất badan và đất xám thuận lợi cho cây công nghiệp (<b>cao su</b> nhiều nhất cả nước, điều, hồ tiêu); khí hậu cận xích đạo; thềm lục địa giàu <b>dầu khí</b>; sông Đồng Nai có giá trị thuỷ điện (Trị An).",
   r"<b>Kinh tế</b>: vùng phát triển năng động nhất, đóng góp lớn nhất vào GDP và xuất khẩu; công nghiệp – xây dựng chiếm tỉ trọng cao; nhiều khu công nghiệp, khu chế xuất; thu hút vốn đầu tư nước ngoài nhiều nhất. Dịch vụ: thương mại, tài chính, du lịch; cảng Sài Gòn, Cái Mép – Thị Vải; sân bay Tân Sơn Nhất (Long Thành đang xây dựng).",
   r"<b>TP Hồ Chí Minh</b> là trung tâm kinh tế lớn nhất nước. Các trung tâm khác: Biên Hoà, Thủ Dầu Một, Vũng Tàu. Vấn đề: ô nhiễm môi trường, ùn tắc giao thông, sức ép dân số đô thị.",
  ], S(400, 130, table(10, 10, [["Thế mạnh", "Biểu hiện"], ["Dầu khí", "thềm lục địa Bà Rịa – Vũng Tàu"], ["Cây công nghiệp", "cao su, điều, hồ tiêu"], ["Công nghiệp", "KCN Bình Dương, Đồng Nai"], ["Dịch vụ", "TP Hồ Chí Minh, cảng Cái Mép"]], [130, 250]), cap="Thế mạnh của Đông Nam Bộ"),
  [(r"Giải thích sự phát triển năng động", r"Nêu lợi thế về vị trí, tài nguyên, lao động – thị trường, cơ sở hạ tầng, chính sách.",
    [(r"Vì sao Đông Nam Bộ thu hút đầu tư nước ngoài nhiều nhất cả nước?", [
      r"Vị trí thuận lợi, có cảng biển, sân bay quốc tế, mạng lưới giao thông phát triển.",
      r"Nguồn lao động dồi dào, có tay nghề; thị trường tiêu thụ lớn; có TP Hồ Chí Minh là trung tâm kinh tế lớn nhất.",
      r"Cơ sở hạ tầng, khu công nghiệp hoàn thiện; chính sách năng động.",
      r"Vậy nhờ vị trí, hạ tầng, nhân lực và môi trường đầu tư thuận lợi, Đông Nam Bộ thu hút nhiều vốn nước ngoài nhất."])]),
  ]),
 U(r"Bài 14. Vùng Đồng bằng sông Cửu Long", [
   r"Gồm 13 tỉnh, thành phố, diện tích khoảng 40,9 nghìn km²; giáp Cam-pu-chia, Đông Nam Bộ, biển Đông và vịnh Thái Lan. Thành phố Cần Thơ là trung tâm kinh tế lớn nhất vùng.",
   r"<b>Tự nhiên</b>: đồng bằng châu thổ rộng lớn do sông Cửu Long (Mê Công) bồi đắp; đất phù sa ngọt ven sông, đất phèn, đất mặn; khí hậu cận xích đạo; sông ngòi, kênh rạch chằng chịt; nguồn lợi thuỷ sản dồi dào. Khó khăn: <b>lũ</b> theo mùa, thiếu nước ngọt mùa khô, <b>xâm nhập mặn</b>, sạt lở; chịu tác động mạnh của biến đổi khí hậu, nước biển dâng.",
   r"<b>Kinh tế</b>: vùng trọng điểm lúa lớn nhất (năm 2021 khoảng 24 triệu tấn, hơn 50% sản lượng cả nước), xuất khẩu gạo chủ yếu; dẫn đầu nuôi trồng thuỷ sản (cá tra, tôm); vùng cây ăn quả lớn. Công nghiệp chế biến lương thực – thực phẩm chiếm tỉ trọng cao.",
   r"Thích ứng biến đổi khí hậu: chuyển đổi mô hình sản xuất (lúa – tôm, cây ăn quả chịu mặn), “sống chung với lũ”, xây dựng hệ thống thuỷ lợi kiểm soát mặn.",
  ], S(400, 150, bars(70, 118, 260, 90, [24.3, 19.6], ["ĐBSCL", "Các vùng còn lại"], vmax=27, gap=50), T(200, 143, "Sản lượng lúa năm 2021 (triệu tấn, làm tròn)", "t sm"), cap="ĐBSCL chiếm hơn một nửa sản lượng lúa cả nước"),
  [(r"Tính tỉ trọng của vùng so với cả nước", r"Tỉ trọng (%) = giá trị của vùng : giá trị cả nước × 100.",
    [(r"Năm 2021, sản lượng lúa ĐBSCL khoảng 24,3 triệu tấn, cả nước khoảng 43,9 triệu tấn. Tính tỉ trọng của vùng.", [
      r"Tỉ trọng $= \dfrac{24{,}3}{43{,}9} \times 100 \approx 55{,}4\%$.",
      r"Phần còn lại của các vùng khác: $100 - 55{,}4 = 44{,}6\%$.",
      r"Vậy ĐBSCL chiếm khoảng 55% sản lượng lúa cả nước – vùng trọng điểm lúa lớn nhất."])]),
  ]),
 U(r"Bài 15. Phát triển tổng hợp kinh tế biển và bảo vệ chủ quyền biển đảo", [
   r"Nước ta có đường bờ biển dài khoảng <b>3 260 km</b>, 28 tỉnh, thành phố giáp biển; vùng biển rộng khoảng 1 triệu km² với hàng nghìn đảo lớn nhỏ, có hai quần đảo <b>Hoàng Sa</b> và <b>Trường Sa</b>.",
   r"<b>Các vùng biển</b> (theo Công ước Liên hợp quốc về Luật biển 1982 và Luật Biển Việt Nam 2012): nội thuỷ (phía trong đường cơ sở); <b>lãnh hải</b> rộng 12 hải lí; vùng tiếp giáp lãnh hải (đến 24 hải lí tính từ đường cơ sở); <b>vùng đặc quyền kinh tế</b> (đến 200 hải lí tính từ đường cơ sở); thềm lục địa.",
   r"<b>Kinh tế biển tổng hợp</b>: khai thác, nuôi trồng và chế biến hải sản; du lịch biển – đảo; khai thác khoáng sản (dầu khí, muối, cát, titan); giao thông vận tải biển. Phát triển tổng hợp giúp khai thác hiệu quả tài nguyên và bảo vệ môi trường.",
   r"<b>Bảo vệ chủ quyền</b>: giải quyết tranh chấp bằng biện pháp hoà bình theo luật pháp quốc tế; tăng cường lực lượng bảo vệ; phát triển kinh tế trên các đảo; mỗi người dân, học sinh cần hiểu biết, tuyên truyền về chủ quyền biển đảo.",
  ], S(420, 120, R(10, 20, 50, 60, "s f2"), T(35, 54, "Đất liền", "t sm"), L(60, 16, 60, 84, "s a"), T(60, 98, "Đường cơ sở", "t sm a"), R(60, 30, 70, 40, "s f1"), T(95, 54, "Lãnh hải", "t sm"), R(130, 30, 70, 40, "s"), T(165, 50, "Tiếp", "t sm"), T(165, 63, "giáp LH", "t sm"), R(200, 30, 210, 40, "s f2"), T(305, 54, "Vùng đặc quyền kinh tế", "t sm"), T(130, 14, "12", "t sm"), T(200, 14, "24", "t sm"), T(410, 14, "200 hải lí", "t sm", "end"), Ar(60, 110, 410, 110, "s thin"), cap="Các vùng biển tính từ đường cơ sở (sơ đồ không theo tỉ lệ)"),
  [(r"Tính khoảng cách các vùng biển", r"Nhớ mốc tính từ đường cơ sở: 12 – 24 – 200 hải lí; 1 hải lí ≈ 1,852 km.",
    [(r"Vùng tiếp giáp lãnh hải rộng bao nhiêu hải lí? Lãnh hải rộng khoảng bao nhiêu ki-lô-mét?", [
      r"Vùng tiếp giáp lãnh hải nằm từ ranh giới ngoài lãnh hải (12 hải lí) đến 24 hải lí: rộng $24 - 12 = 12$ hải lí.",
      r"Lãnh hải rộng 12 hải lí $\approx 12 \times 1{,}852 \approx 22{,}2$ km.",
      r"Vậy vùng tiếp giáp lãnh hải rộng 12 hải lí; lãnh hải rộng khoảng 22,2 km."])]),
  ]),
 ]),
]
G = {"9": G9}
