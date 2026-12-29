# Sổ tay Giáo dục kinh tế và pháp luật 10 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Giáo dục công dân"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def boxes(items, y=40, w=104, h=46, gap=14, x0=None, W=360, cls=("s f1", "s f2"), arrows=True):
    """Hàng hộp (tiêu đề, dòng phụ), có thể nối bằng mũi tên."""
    n = len(items); tot = n * w + (n - 1) * gap; x = x0 if x0 is not None else (W - tot) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if arrows and i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, y0=12, w=106, W=360, rw=150):
    """Sơ đồ cây 1 gốc – nhiều nhánh, trải trên bề rộng W."""
    n = len(kids); cx0 = W / 2
    out = R(cx0 - rw / 2, y0, rw, 30, "s f1", 8) + T(cx0, y0 + 20, root, "t b")
    step = W / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(cx0, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 44, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "")
    return out

def two(a, a2, b, b2):
    return R(20, 25, 150, 60, "s f1", 8) + T(95, 48, a, "t b") + T(95, 68, a2, "t sm") + R(190, 25, 150, 60, "s f2", 8) + T(265, 48, b, "t b") + T(265, 68, b2, "t sm")

TH = r"Xử lí tình huống"
TH_M = r"Bước 1: xác định chủ thể và hành vi trong tình huống. Bước 2: đối chiếu với kiến thức kinh tế hoặc quy định của Hiến pháp, pháp luật để đánh giá đúng – sai. Bước 3: nêu cách ứng xử phù hợp, đúng pháp luật."

# ---------- hình ----------
def fig_cycle():
    out = boxes([("Sản xuất", "tạo ra của cải"), ("Phân phối", "trao đổi"), ("Tiêu dùng", "sử dụng")], y=20, w=104, gap=24)
    # mũi tên phản hồi: tiêu dùng → sản xuất
    out += L(292, 66, 292, 96, "s a") + L(292, 96, 68, 96, "s a") + Ar(68, 96, 68, 68)
    out += T(180, 112, r"tiêu dùng là mục đích, tạo đơn đặt hàng cho sản xuất", "t sm a")
    return out

def fig_market():
    return (R(20, 40, 110, 50, "s f1", 8) + T(75, 62, r"Người bán", "t b") + T(75, 80, r"(cung)", "t sm")
            + R(230, 40, 110, 50, "s f2", 8) + T(285, 62, r"Người mua", "t b") + T(285, 80, r"(cầu)", "t sm")
            + Ar(132, 52, 228, 52) + T(180, 44, r"hàng hoá", "t sm a")
            + Ar(228, 80, 132, 80, "s") + T(180, 98, r"tiền", "t sm")
            + T(180, 20, r"Thị trường: nơi gặp gỡ, trao đổi", "t sm g"))

def fig_supply_demand():
    return (Ar(50, 170, 335, 170, "s") + Ar(50, 170, 50, 18, "s")
            + T(56, 16, r"Giá (P)", "t sm", "start") + T(335, 190, r"Lượng (Q)", "t sm", "end")
            + L(70, 40, 300, 160, "s a") + L(70, 160, 300, 40, "s")
            + T(312, 164, r"D", "t b") + T(312, 44, r"S", "t b")
            + L(50, 100, 185, 100, "s d") + L(185, 100, 185, 170, "s d") + D(185, 100)
            + T(185, 88, r"E", "t b") + T(44, 104, r"P₀", "t sm", "end") + T(185, 186, r"Q₀", "t sm"))

def fig_credit():
    return (R(15, 40, 120, 50, "s f1", 8) + T(75, 62, r"Người cho vay", "t b") + T(75, 80, r"ngân hàng…", "t sm")
            + R(225, 40, 120, 50, "s f2", 8) + T(285, 62, r"Người vay", "t b") + T(285, 80, r"cá nhân, DN", "t sm")
            + Ar(137, 52, 223, 52) + T(180, 44, r"vốn (có hạn)", "t sm a")
            + Ar(223, 80, 137, 80, "s") + T(180, 100, r"gốc + lãi", "t sm")
            + T(180, 20, r"Dựa trên sự tin tưởng", "t sm g"))

def fig_pyramid():
    out = ""; labs = [r"Hiến pháp", r"Luật, bộ luật", r"Pháp lệnh; lệnh, quyết định CTN", r"Nghị định, quyết định TTg, thông tư", r"Văn bản HĐND, UBND"]
    for i, t in enumerate(labs):
        y1 = 10 + i * 38; y2 = y1 + 38; hw1 = 20 + (y1 - 10) * 0.85 if i else 0; hw2 = 20 + (y2 - 10) * 0.85
        out += P([(190 - hw1, y1), (190 + hw1, y1), (190 + hw2, y2), (190 - hw2, y2)], "s f1" if i % 2 == 0 else "s f2")
        out += T(190, y1 + 24 + (6 if i == 0 else 0), t, "t b" if i == 0 else "t sm")
    return out

def fig_timeline():
    out = Ar(15, 55, 370, 55, "s")
    for i, (y, s) in enumerate([("1946", "đầu tiên"), ("1959", "miền Bắc"), ("1980", "cả nước"), ("1992", "Đổi mới"), ("2013", "hiện hành")]):
        x = 42 + i * 74
        out += C(x, 55, 6, "s f1" if i == 4 else "s") + T(x, 38, y, "t b") + T(x, 80, s, "t sm")
    out += T(190, 104, r"Năm 2013: sửa đổi, bổ sung năm 2025", "t sm a")
    return out

def fig_state():
    out = R(160, 8, 100, 30, "s f1", 8) + T(210, 28, r"Nhân dân", "t b") + Ar(210, 38, 210, 66) + T(218, 56, r"bầu cử", "t sm a", "start")
    out += R(150, 68, 120, 30, "s f2", 8) + T(210, 88, r"Quốc hội", "t b")
    xs = [52, 156, 264, 368]
    for x, t in zip(xs, [r"Chủ tịch nước", r"Chính phủ", r"TAND tối cao", r"VKSND tối cao"]):
        out += Ar(210, 98, x, 146) + R(x - 48, 148, 96, 32, "s", 8) + T(x, 169, t, "t sm")
    out += T(412, 124, r"bầu, phê chuẩn", "t sm a", "end")
    return out

def fig_bars_budget():
    return bars(40, 120, 300, 90, [50, 30, 20], [r"Thiết yếu", r"Mong muốn", r"Tiết kiệm"]) + T(190, 145, r"Quy tắc 50/30/20 (đơn vị: % thu nhập)", "t sm")

G10 = [
CH(r"Giáo dục kinh tế và pháp luật 10 – Chủ đề 1. Nền kinh tế và các chủ thể của nền kinh tế", [
  r"Ba hoạt động kinh tế cơ bản: sản xuất, phân phối – trao đổi, tiêu dùng.",
  r"Các chủ thể: chủ thể sản xuất, tiêu dùng, trung gian và Nhà nước.",
 ], [
 U(r"Bài 1. Các hoạt động kinh tế cơ bản trong đời sống xã hội", [
   r"<b>Nền kinh tế</b> là tổng thể các hoạt động sản xuất, phân phối – trao đổi và tiêu dùng của cải vật chất, dịch vụ trong một quốc gia, nhằm thoả mãn nhu cầu của con người.",
   r"<b>Hoạt động sản xuất</b> là hoạt động con người tác động vào tự nhiên, biến đổi các vật thể tự nhiên thành sản phẩm đáp ứng nhu cầu. Đây là hoạt động <b>cơ bản nhất, quyết định</b> các hoạt động khác: không có sản xuất thì không có gì để phân phối, trao đổi, tiêu dùng.",
   r"<b>Phân phối</b> là phân chia các yếu tố sản xuất (vốn, lao động, đất đai…) cho các ngành, đơn vị sản xuất và phân chia kết quả sản xuất cho tiêu dùng. <b>Trao đổi</b> là đưa sản phẩm đến người tiêu dùng, thường thông qua mua – bán trên thị trường. Đây là cầu nối giữa sản xuất và tiêu dùng.",
   r"<b>Tiêu dùng</b> là sử dụng sản phẩm để thoả mãn nhu cầu (tiêu dùng cho sản xuất và tiêu dùng cho sinh hoạt). Tiêu dùng là mục đích của sản xuất, đồng thời tạo \"đơn đặt hàng\" cho sản xuất: nhu cầu tăng thì sản xuất mở rộng.",
   r"Bốn khâu có quan hệ chặt chẽ: sản xuất quyết định phân phối, trao đổi, tiêu dùng; ngược lại phân phối, trao đổi, tiêu dùng tác động trở lại, thúc đẩy hoặc kìm hãm sản xuất.",
  ], S(360, 122, fig_cycle(), cap="Quan hệ giữa các hoạt động kinh tế cơ bản"),
  [(r"Nhận diện hoạt động kinh tế", r"Hỏi: hành vi đó tạo ra sản phẩm (sản xuất), phân chia/mua bán sản phẩm (phân phối – trao đổi) hay sử dụng sản phẩm (tiêu dùng)?",
    [(r"Xác định loại hoạt động: (1) bác nông dân trồng lúa; (2) thương lái thu mua lúa đem bán cho nhà máy; (3) gia đình em mua gạo về nấu cơm; (4) công ty chia lợi nhuận cho các cổ đông.", [
      r"(1) Tạo ra sản phẩm lúa gạo ⇒ hoạt động sản xuất.",
      r"(2) Đưa sản phẩm qua mua – bán ⇒ hoạt động trao đổi.",
      r"(3) Sử dụng sản phẩm cho sinh hoạt ⇒ hoạt động tiêu dùng.",
      r"(4) Phân chia kết quả sản xuất ⇒ hoạt động phân phối.",
      r"Vậy (1) sản xuất, (2) trao đổi, (3) tiêu dùng, (4) phân phối."])]),
  ]),
 U(r"Bài 2. Các chủ thể của nền kinh tế", [
   r"<b>Chủ thể sản xuất</b> (nhà đầu tư, doanh nghiệp, hộ kinh doanh, người lao động…) sản xuất hàng hoá, dịch vụ cung cấp cho thị trường. Họ phải sản xuất hàng hoá có ích, không gây hại cho con người, xã hội, môi trường.",
   r"<b>Chủ thể tiêu dùng</b> là người mua hàng hoá, dịch vụ để thoả mãn nhu cầu. Họ tạo động lực cho sản xuất phát triển và cần có trách nhiệm: tiêu dùng thông minh, tiết kiệm, vì sức khoẻ và môi trường.",
   r"<b>Chủ thể trung gian</b> là cá nhân, tổ chức làm cầu nối giữa sản xuất và tiêu dùng: thương nhân, môi giới, ngân hàng, sàn giao dịch, sàn thương mại điện tử… Họ giúp thông tin, hàng hoá, vốn lưu thông nhanh hơn; cần trung thực, tuân thủ pháp luật.",
   r"<b>Nhà nước</b> quản lí nền kinh tế bằng pháp luật, chính sách; tạo môi trường kinh doanh thuận lợi; khắc phục mặt hạn chế của thị trường (ô nhiễm, độc quyền, bất bình đẳng…); cung cấp hàng hoá công cộng và bảo đảm an sinh xã hội.",
  ], S(400, 128, tree(r"Chủ thể kinh tế", [(r"Sản xuất", r"làm ra hàng"), (r"Tiêu dùng", r"mua, sử dụng"), (r"Trung gian", r"cầu nối"), (r"Nhà nước", r"quản lí")], w=90, W=400), cap="Bốn chủ thể của nền kinh tế"),
  [(r"Xác định chủ thể và vai trò", r"Xác định cá nhân/tổ chức đang làm gì trong nền kinh tế, từ đó chỉ ra chủ thể và vai trò, trách nhiệm tương ứng.",
    [(r"Chị H mở xưởng may áo; anh K bán lại áo của chị H trên sàn thương mại điện tử; bạn M đặt mua một chiếc áo; cơ quan thuế thu thuế của xưởng may. Hãy xác định các chủ thể.", [
      r"Chị H tạo ra sản phẩm ⇒ chủ thể sản xuất.",
      r"Anh K và sàn thương mại điện tử đưa hàng đến người mua ⇒ chủ thể trung gian.",
      r"Bạn M mua để sử dụng ⇒ chủ thể tiêu dùng.",
      r"Cơ quan thuế thay mặt Nhà nước thu thuế, quản lí ⇒ chủ thể Nhà nước.",
      r"Vậy mỗi người giữ một vai trò khác nhau nhưng cùng tham gia vận hành nền kinh tế."]),
     (r"Một cửa hàng bán thực phẩm không rõ nguồn gốc với giá rẻ. Là người tiêu dùng, em nên làm gì?", [
      r"Hành vi của cửa hàng vi phạm trách nhiệm của chủ thể sản xuất, kinh doanh, gây nguy hại sức khoẻ.",
      r"Người tiêu dùng không mua, nhắc người thân không mua.",
      r"Có thể phản ánh với cơ quan chức năng về an toàn thực phẩm.",
      r"Vậy người tiêu dùng thông minh góp phần đẩy lùi hàng kém chất lượng."])]),
  ]),
 ]),
CH(r"Chủ đề 2. Thị trường và cơ chế thị trường", [
  r"Thị trường: khái niệm, các loại, chức năng.",
  r"Cơ chế thị trường, giá cả thị trường và quan hệ cung – cầu.",
 ], [
 U(r"Bài 3. Thị trường", [
   r"<b>Thị trường</b> là tổng hoà các mối quan hệ kinh tế, trong đó nhu cầu của các chủ thể được đáp ứng thông qua việc trao đổi, mua bán với sự xác định giá cả và số lượng hàng hoá, dịch vụ. Các yếu tố cơ bản: hàng hoá, tiền tệ, người mua, người bán (quan hệ cung – cầu, giá cả).",
   r"<b>Các loại thị trường</b>: theo đối tượng giao dịch (thị trường hàng hoá, thị trường dịch vụ); theo phạm vi (trong nước, quốc tế); theo vai trò của đối tượng (thị trường tư liệu sản xuất, tư liệu tiêu dùng); theo tính chất cạnh tranh (cạnh tranh hoàn hảo, độc quyền…); ngoài ra có thị trường lao động, tài chính, bất động sản, công nghệ…",
   r"<b>Chức năng của thị trường</b>: (1) <i>thừa nhận</i> giá trị và giá trị sử dụng của hàng hoá – hàng bán được nghĩa là được xã hội chấp nhận; (2) <i>thông tin</i> về giá cả, cung cầu, chất lượng… giúp người bán và người mua ra quyết định; (3) <i>điều tiết, kích thích hoặc hạn chế</i> sản xuất và tiêu dùng.",
   r"Lưu ý: chợ, siêu thị chỉ là nơi diễn ra trao đổi; thị trường có thể không cần địa điểm cụ thể (mua bán trực tuyến).",
  ], S(360, 112, fig_market(), cap="Các yếu tố cơ bản của thị trường"),
  [(r"Vận dụng chức năng của thị trường", r"Xác định thông tin thị trường (giá, cung, cầu) đang thay đổi thế nào, rồi suy ra quyết định hợp lí của người bán hoặc người mua.",
    [(r"Giá vải thiều năm nay giảm mạnh do được mùa, trong khi giá sầu riêng tăng cao. Người trồng trọt và người tiêu dùng nhận được thông tin gì?", [
      r"Thị trường thông tin: vải thiều đang dư cung, sầu riêng đang được ưa chuộng, khan hàng.",
      r"Người trồng: cân nhắc chế biến, bảo quản, tìm thị trường xuất khẩu cho vải; tìm hiểu kĩ trước khi chuyển đổi cây trồng, tránh chạy theo phong trào.",
      r"Người tiêu dùng: có thể mua nhiều vải hơn vì giá rẻ, hạn chế mua sầu riêng khi giá cao.",
      r"Vậy thị trường đã thực hiện chức năng thông tin và điều tiết sản xuất, tiêu dùng."])]),
  ]),
 U(r"Bài 4. Cơ chế thị trường", [
   r"<b>Cơ chế thị trường</b> là hệ thống các quan hệ kinh tế mang tính tự điều chỉnh, tuân theo yêu cầu của các quy luật kinh tế (quy luật giá trị, cung – cầu, cạnh tranh, lưu thông tiền tệ…).",
   r"<b>Ưu điểm</b>: kích thích sản xuất phát triển, cải tiến kĩ thuật, nâng cao năng suất, chất lượng; phân bổ nguồn lực linh hoạt; thoả mãn tốt nhu cầu đa dạng của con người. <b>Nhược điểm</b>: có thể gây ô nhiễm môi trường, cạn kiệt tài nguyên, khủng hoảng, phân hoá giàu nghèo, gian lận thương mại. Vì vậy cần có sự quản lí của Nhà nước.",
   r"<b>Giá cả thị trường</b> là giá bán thực tế của hàng hoá trên thị trường, do người mua và người bán thoả thuận. Giá chịu ảnh hưởng của cung – cầu: cung lớn hơn cầu thì giá có xu hướng giảm; cung nhỏ hơn cầu thì giá có xu hướng tăng; cung bằng cầu tạo giá cân bằng.",
   r"<b>Chức năng của giá cả</b>: cung cấp thông tin cho người sản xuất và tiêu dùng; là công cụ để Nhà nước quản lí, điều tiết nền kinh tế (bình ổn giá…).",
  ], S(360, 196, fig_supply_demand(), cap="Đường cầu D, đường cung S và điểm cân bằng E"),
  [(r"Phân tích tác động của cung – cầu đến giá", r"So sánh cung và cầu: cầu tăng (hoặc cung giảm) ⇒ giá tăng; cầu giảm (hoặc cung tăng) ⇒ giá giảm. Từ đó nêu cách ứng xử.",
    [(r"Gần Tết, nhu cầu mua hoa đào tăng mạnh trong khi lượng hoa có hạn. Giá hoa đào biến động thế nào? Sau ngày 30 Tết thì sao?", [
      r"Trước Tết: cầu lớn hơn cung ⇒ giá hoa đào tăng.",
      r"Sau 30 Tết: cầu giảm mạnh, hoa còn tồn nhiều (cung lớn hơn cầu) ⇒ giá giảm sâu.",
      r"Người bán nên tính toán số lượng, thời điểm bán; người mua cân nhắc thời điểm mua hợp lí.",
      r"Vậy giá cả biến động theo quan hệ cung – cầu trên thị trường."])]),
   (TH, TH_M,
    [(r"Khi dịch bệnh xảy ra, một số cửa hàng găm hàng khẩu trang rồi bán với giá gấp nhiều lần. Em đánh giá thế nào?", [
      r"Đây là lợi dụng nhược điểm của cơ chế thị trường (cầu tăng đột biến) để thu lợi bất chính.",
      r"Hành vi đầu cơ, găm hàng là trái đạo đức kinh doanh và có thể bị xử lí theo pháp luật về giá.",
      r"Nhà nước cần can thiệp bình ổn giá; người dân không mua tích trữ, phản ánh vi phạm.",
      r"Vậy cơ chế thị trường cần có sự quản lí của Nhà nước để hạn chế mặt tiêu cực."])]),
  ]),
 ]),
CH(r"Chủ đề 3. Ngân sách nhà nước và thuế", [
  r"Ngân sách nhà nước: khái niệm, đặc điểm, vai trò; quyền và nghĩa vụ của công dân.",
  r"Thuế: khái niệm, vai trò, các loại thuế phổ biến; nghĩa vụ nộp thuế.",
 ], [
 U(r"Bài 5. Ngân sách nhà nước", [
   r"<b>Ngân sách nhà nước</b> là toàn bộ các khoản thu, chi của Nhà nước được dự toán và thực hiện trong một khoảng thời gian nhất định (thường là một năm) do cơ quan nhà nước có thẩm quyền quyết định, để bảo đảm thực hiện các chức năng, nhiệm vụ của Nhà nước.",
   r"<b>Đặc điểm</b>: hoạt động thu, chi dựa trên luật định; Nhà nước là chủ thể duy nhất có quyền sở hữu và quyết định các khoản thu, chi; phục vụ lợi ích chung của quốc gia; các khoản thu không hoàn trả trực tiếp cho người nộp. Quốc hội quyết định dự toán và phê chuẩn quyết toán ngân sách nhà nước.",
   r"<b>Thu ngân sách</b> chủ yếu từ thuế; ngoài ra có phí, lệ phí, thu từ hoạt động kinh tế của Nhà nước, viện trợ… <b>Chi ngân sách</b>: chi đầu tư phát triển, chi thường xuyên (lương, giáo dục, y tế, quốc phòng…), chi trả nợ, chi dự trữ quốc gia…",
   r"<b>Vai trò</b>: huy động, phân phối nguồn tài chính; điều tiết vĩ mô nền kinh tế; điều tiết thu nhập, thực hiện công bằng xã hội; duy trì hoạt động của bộ máy nhà nước.",
   r"<b>Công dân</b> có quyền được sử dụng hàng hoá, dịch vụ công, được cung cấp thông tin, giám sát việc sử dụng ngân sách; có nghĩa vụ nộp thuế, phí, lệ phí đầy đủ, đúng hạn và chấp hành pháp luật về ngân sách.",
  ], S(400, 150, table(20, 10, [[r"Thu ngân sách", r"Chi ngân sách"], [r"Thuế (nguồn chủ yếu)", r"Chi đầu tư phát triển"], [r"Phí, lệ phí", r"Chi thường xuyên"], [r"Thu từ hoạt động kinh tế", r"Chi trả nợ, viện trợ"], [r"Viện trợ, vay…", r"Chi dự trữ quốc gia…"]], [180, 180], rh=26), cap="Các khoản thu, chi chủ yếu của ngân sách nhà nước"),
  [(r"Tính cân đối ngân sách", r"Bội chi (thâm hụt) = Tổng chi − Tổng thu (khi chi lớn hơn thu). Bội thu khi thu lớn hơn chi.",
    [(r"Giả sử dự toán một năm của một quốc gia: tổng thu 1 700 nghìn tỉ đồng, tổng chi 2 080 nghìn tỉ đồng. Ngân sách bội chi hay bội thu, bao nhiêu? Nêu một cách bù đắp.", [
      r"So sánh: chi (2 080) lớn hơn thu (1 700).",
      r"Bội chi = 2 080 − 1 700 = 380 (nghìn tỉ đồng).",
      r"Cách bù đắp: vay trong nước, vay nước ngoài (phát hành trái phiếu…), đồng thời tăng thu, tiết kiệm chi.",
      r"Vậy ngân sách bội chi 380 nghìn tỉ đồng (số liệu giả định)."])]),
   (TH, TH_M,
    [(r"Một cán bộ xã dùng tiền ngân sách để tổ chức du lịch cho gia đình. Hành vi này đúng hay sai?", [
      r"Ngân sách nhà nước phải được chi đúng mục đích, phục vụ lợi ích chung.",
      r"Dùng ngân sách cho việc riêng là sai phạm, có thể bị xử lí kỉ luật hoặc truy cứu trách nhiệm hình sự.",
      r"Công dân có quyền giám sát, phản ánh tới cơ quan có thẩm quyền.",
      r"Vậy hành vi trên vi phạm pháp luật về ngân sách nhà nước."])]),
  ]),
 U(r"Bài 6. Thuế", [
   r"<b>Thuế</b> là một khoản nộp bắt buộc mà các tổ chức, cá nhân phải nộp vào ngân sách nhà nước theo quy định của pháp luật, không mang tính hoàn trả trực tiếp cho người nộp.",
   r"<b>Vai trò</b>: là nguồn thu chủ yếu của ngân sách nhà nước; công cụ điều tiết kinh tế (khuyến khích hoặc hạn chế ngành nghề, hàng hoá); góp phần điều tiết thu nhập, thực hiện công bằng xã hội.",
   r"<b>Thuế trực thu</b>: người nộp thuế đồng thời là người chịu thuế – thuế thu nhập cá nhân, thuế thu nhập doanh nghiệp. <b>Thuế gián thu</b>: được cộng vào giá hàng hoá, dịch vụ; người tiêu dùng là người chịu thuế, người bán nộp thay – thuế giá trị gia tăng, thuế tiêu thụ đặc biệt (rượu, bia, thuốc lá…), thuế xuất khẩu, nhập khẩu, thuế bảo vệ môi trường.",
   r"<b>Quyền và nghĩa vụ</b>: công dân có nghĩa vụ nộp thuế theo luật định; có quyền được hướng dẫn, được giữ bí mật thông tin, được miễn, giảm thuế theo quy định, được khiếu nại, tố cáo hành vi vi phạm. Trốn thuế, gian lận thuế là vi phạm pháp luật.",
  ], S(380, 128, tree(r"Thuế", [(r"Trực thu", r"TNCN, TNDN"), (r"Gián thu", r"GTGT, TTĐB, XNK")], w=150, W=380, rw=120), cap="Hai nhóm thuế chính (TNCN: thu nhập cá nhân; TNDN: thu nhập doanh nghiệp)"),
  [(r"Tính thuế gián thu trong giá bán", r"Tiền thuế = giá chưa thuế × thuế suất; giá thanh toán = giá chưa thuế + tiền thuế.",
    [(r"Một chiếc quạt có giá chưa thuế 600 000 đồng, giả sử thuế suất thuế giá trị gia tăng là 10%. Tính tiền thuế, giá thanh toán và cho biết ai là người chịu thuế.", [
      r"Tiền thuế GTGT = 600 000 × 10% = 60 000 (đồng).",
      r"Giá thanh toán = 600 000 + 60 000 = 660 000 (đồng).",
      r"Người mua trả khoản thuế trong giá; cửa hàng kê khai và nộp thay vào ngân sách.",
      r"Vậy thuế 60 000 đồng, giá 660 000 đồng; người tiêu dùng là người chịu thuế."])]),
   (r"Phân loại thuế", r"Nếu người có thu nhập trực tiếp nộp và chịu thuế ⇒ trực thu; nếu thuế nằm trong giá hàng hoá ⇒ gián thu.",
    [(r"Xếp loại: (1) thuế thu nhập cá nhân của người làm công ăn lương; (2) thuế tiêu thụ đặc biệt với bia; (3) thuế nhập khẩu ô tô; (4) thuế thu nhập doanh nghiệp.", [
      r"(1), (4): người có thu nhập trực tiếp nộp và chịu ⇒ trực thu.",
      r"(2), (3): được tính vào giá bán, người mua chịu ⇒ gián thu.",
      r"Vậy (1), (4) là thuế trực thu; (2), (3) là thuế gián thu."])]),
  ]),
 ]),
CH(r"Chủ đề 4. Sản xuất kinh doanh và các mô hình sản xuất kinh doanh", [
  r"Vai trò của sản xuất kinh doanh; mô hình hộ kinh doanh, hợp tác xã, doanh nghiệp.",
 ], [
 U(r"Bài 7. Sản xuất kinh doanh và các mô hình sản xuất kinh doanh", [
   r"<b>Sản xuất kinh doanh</b> là hoạt động tạo ra sản phẩm (hàng hoá, dịch vụ) để bán trên thị trường nhằm thu lợi nhuận. <b>Vai trò</b>: tạo ra của cải cho xã hội, tạo việc làm, tăng thu nhập, đóng góp ngân sách, thúc đẩy kinh tế – xã hội phát triển.",
   r"<b>Hộ sản xuất kinh doanh (hộ kinh doanh)</b>: do một cá nhân hoặc các thành viên hộ gia đình làm chủ; quy mô nhỏ, vốn ít, dễ thành lập, linh hoạt; nhưng khó mở rộng, chịu trách nhiệm bằng toàn bộ tài sản.",
   r"<b>Hợp tác xã</b>: tổ chức kinh tế tập thể, do các thành viên tự nguyện thành lập, hợp tác tương trợ nhau; hoạt động theo nguyên tắc tự nguyện, dân chủ, bình đẳng, công khai; mỗi thành viên một phiếu biểu quyết, không phụ thuộc vốn góp.",
   r"<b>Doanh nghiệp</b>: tổ chức có tên riêng, tài sản, trụ sở, được đăng kí thành lập theo pháp luật để kinh doanh. Các loại: doanh nghiệp tư nhân, công ty trách nhiệm hữu hạn (một hoặc hai thành viên trở lên), công ty cổ phần, công ty hợp danh. Ưu điểm: quy mô lớn, huy động vốn tốt, quản lí chuyên nghiệp.",
  ], S(420, 112, table(10, 6, [[r"Mô hình", r"Chủ sở hữu", r"Đặc điểm nổi bật"], [r"Hộ kinh doanh", r"cá nhân, hộ gia đình", r"nhỏ, linh hoạt"], [r"Hợp tác xã", r"tập thể thành viên", r"tương trợ, dân chủ"], [r"Doanh nghiệp", r"cá nhân, tổ chức", r"quy mô, chuyên nghiệp"]], [110, 140, 150], rh=25), cap="So sánh ba mô hình sản xuất kinh doanh"),
  [(r"Lựa chọn mô hình kinh doanh", r"Căn cứ vào số vốn, số người tham gia, quy mô, mục tiêu để chọn mô hình phù hợp và nêu lí do.",
    [(r"Bà T muốn mở một quán bán bánh cuốn nhỏ do gia đình tự làm. Còn 20 hộ trồng chè trong xã muốn liên kết để cùng chế biến, tiêu thụ chè. Mỗi trường hợp nên chọn mô hình nào?", [
      r"Bà T: vốn ít, quy mô nhỏ, lao động gia đình ⇒ hộ kinh doanh.",
      r"20 hộ trồng chè: nhiều thành viên tự nguyện liên kết, tương trợ nhau ⇒ hợp tác xã.",
      r"Khi quy mô lớn, cần huy động nhiều vốn có thể chuyển thành doanh nghiệp.",
      r"Vậy bà T chọn hộ kinh doanh, các hộ trồng chè chọn hợp tác xã."])]),
  ]),
 ]),
CH(r"Chủ đề 5. Tín dụng và cách sử dụng các dịch vụ tín dụng", [
  r"Tín dụng: khái niệm, đặc điểm, vai trò.",
  r"Các dịch vụ tín dụng; sử dụng tín dụng có trách nhiệm.",
 ], [
 U(r"Bài 8. Tín dụng và vai trò của tín dụng", [
   r"<b>Tín dụng</b> là quan hệ kinh tế giữa người cho vay và người vay, trong đó người cho vay chuyển giao tiền hoặc tài sản cho người vay sử dụng trong một thời hạn nhất định, người vay có trách nhiệm hoàn trả cả vốn gốc và lãi khi đến hạn.",
   r"<b>Đặc điểm</b>: dựa trên sự tin tưởng; có tính tạm thời (chỉ chuyển giao quyền sử dụng trong thời hạn); có tính hoàn trả cả gốc và lãi.",
   r"<b>Vai trò</b>: là kênh dẫn vốn từ nơi thừa sang nơi thiếu, thúc đẩy sản xuất kinh doanh; giúp cá nhân, hộ gia đình đáp ứng nhu cầu tiêu dùng (mua nhà, học tập…); là công cụ để Nhà nước điều tiết kinh tế, hỗ trợ chính sách xã hội (vay vốn sinh viên, hộ nghèo…).",
   r"Lãi đơn (thường gặp): tiền lãi = vốn gốc × lãi suất × thời gian. Lưu ý cần đọc kĩ hợp đồng, lãi suất, phí phạt trả chậm; tránh vay \"tín dụng đen\" với lãi suất cắt cổ.",
  ], S(360, 112, fig_credit(), cap="Quan hệ tín dụng"),
  [(r"Tính lãi và số tiền phải trả", r"Lãi = gốc × lãi suất (theo năm) × số năm; tổng phải trả = gốc + lãi.",
    [(r"Anh P vay ngân hàng 50 triệu đồng, lãi suất 9%/năm, thời hạn 2 năm, trả lãi đơn và trả gốc, lãi một lần khi đáo hạn. Tính số tiền anh phải trả.", [
      r"Tiền lãi = 50 × 9% × 2 = 9 (triệu đồng).",
      r"Tổng phải trả = 50 + 9 = 59 (triệu đồng).",
      r"Anh P cần lập kế hoạch tích luỹ để trả đúng hạn, giữ uy tín tín dụng.",
      r"Vậy anh P phải trả 59 triệu đồng khi đến hạn."])]),
  ]),
 U(r"Bài 9. Dịch vụ tín dụng", [
   r"<b>Cho vay tín chấp</b>: vay dựa trên uy tín, thu nhập của người vay, không cần tài sản bảo đảm. Ưu điểm: thủ tục nhanh; hạn chế: hạn mức thấp, lãi suất thường cao hơn.",
   r"<b>Cho vay thế chấp</b>: người vay dùng tài sản (nhà, đất, ô tô…) làm bảo đảm. Ưu điểm: vay được nhiều, lãi suất thấp hơn, thời hạn dài; hạn chế: thủ tục phức tạp, nếu không trả được nợ có thể bị xử lí tài sản.",
   r"<b>Thẻ tín dụng</b>: cho phép chi tiêu trước, trả sau trong hạn mức; thường có thời gian miễn lãi nếu trả đủ đúng hạn, nhưng lãi suất và phí rất cao nếu trả chậm. <b>Mua trả góp</b>: nhận hàng trước, trả dần nhiều kì; tổng số tiền trả thường cao hơn giá mua ngay.",
   r"<b>Sử dụng có trách nhiệm</b>: chỉ vay khi thật cần và có khả năng trả; tìm hiểu kĩ điều kiện, lãi suất; trả nợ đúng hạn; giữ bí mật thông tin thẻ, mã OTP; không vay qua ứng dụng không rõ nguồn gốc.",
  ], S(420, 128, tree(r"Dịch vụ tín dụng", [(r"Tín chấp", r"uy tín"), (r"Thế chấp", r"tài sản"), (r"Thẻ tín dụng", r"chi trước"), (r"Trả góp", r"trả dần")], w=96, W=420), cap="Một số dịch vụ tín dụng phổ biến"),
  [(r"So sánh chi phí mua trả góp", r"Tính tổng số tiền phải trả khi trả góp = trả trước + số kì × tiền mỗi kì; so với giá mua ngay để thấy chi phí tín dụng.",
    [(r"Một chiếc điện thoại giá 8 triệu đồng. Mua trả góp: trả trước 2 triệu, sau đó trả 12 tháng, mỗi tháng 560 nghìn đồng. Tính số tiền chênh lệch.", [
      r"Tiền trả góp = 12 × 560 = 6 720 (nghìn đồng) = 6,72 triệu đồng.",
      r"Tổng trả = 2 + 6,72 = 8,72 (triệu đồng).",
      r"Chênh lệch = 8,72 − 8 = 0,72 (triệu đồng) = 720 nghìn đồng – đó là chi phí sử dụng tín dụng.",
      r"Vậy mua trả góp tốn thêm 720 nghìn đồng; chỉ nên chọn khi thật cần và chủ động được nguồn trả."])]),
   (TH, TH_M,
    [(r"Bạn N (17 tuổi) thấy quảng cáo \"vay nhanh không cần giấy tờ, giải ngân trong 5 phút\" trên mạng và định vay để mua trò chơi điện tử. Em khuyên N thế nào?", [
      r"Đây có dấu hiệu tín dụng đen: lãi suất rất cao, đòi nợ bằng biện pháp trái pháp luật, lộ thông tin cá nhân.",
      r"Mục đích vay không thiết yếu, N chưa có thu nhập để trả nợ.",
      r"N nên từ chối, bàn với cha mẹ, tiết kiệm dần nếu thật sự muốn mua.",
      r"Vậy không nên vay tiêu dùng qua kênh không rõ nguồn gốc."])]),
  ]),
 ]),
CH(r"Chủ đề 6. Lập kế hoạch tài chính cá nhân", [
  r"Kế hoạch tài chính cá nhân: khái niệm, các loại, các bước lập và thực hiện.",
 ], [
 U(r"Bài 10. Lập kế hoạch tài chính cá nhân", [
   r"<b>Kế hoạch tài chính cá nhân</b> là bản kế hoạch quản lí thu, chi, tiết kiệm, đầu tư… của mỗi người nhằm đạt được các mục tiêu tài chính đã đặt ra.",
   r"<b>Phân loại theo thời gian</b>: ngắn hạn (dưới 3 tháng), trung hạn (từ 3 đến 6 tháng), dài hạn (trên 6 tháng, có thể nhiều năm) – các mốc chỉ mang tính tương đối. <b>Ý nghĩa</b>: giúp chủ động chi tiêu, tránh lãng phí, nợ nần; hình thành thói quen tiết kiệm, tự lập.",
   r"<b>Các bước lập</b>: (1) xác định mục tiêu tài chính cụ thể (theo tiêu chí SMART: cụ thể, đo được, khả thi, phù hợp, có thời hạn); (2) xác định các khoản thu nhập; (3) liệt kê khoản chi, phân loại thiết yếu – không thiết yếu; (4) xác định số tiền tiết kiệm mỗi kì; (5) thực hiện và theo dõi, điều chỉnh.",
   r"<b>Một số quy tắc gợi ý</b>: quy tắc 50/30/20 (50% cho nhu cầu thiết yếu, 30% mong muốn cá nhân, 20% tiết kiệm); quy tắc 6 chiếc lọ (chia thu nhập vào các \"lọ\" thiết yếu, tiết kiệm dài hạn, giáo dục, hưởng thụ, đầu tư, cho đi). Nguyên tắc chung: tiết kiệm trước, chi tiêu sau.",
  ], S(360, 152, fig_bars_budget(), cap="Một cách phân bổ thu nhập"),
  [(r"Lập kế hoạch tiết kiệm", r"Số tiền tiết kiệm mỗi tháng = (mục tiêu − số đã có) : số tháng; kiểm tra xem có phù hợp với thu nhập không, nếu không thì điều chỉnh chi hoặc thời gian.",
    [(r"Bạn L muốn mua một chiếc xe đạp giá 3 600 000 đồng sau 6 tháng. L đã có 600 000 đồng, mỗi tháng được cho 1 200 000 đồng tiền ăn sáng, đi lại. L cần tiết kiệm bao nhiêu mỗi tháng? Có khả thi không?", [
      r"Số tiền còn thiếu = 3 600 000 − 600 000 = 3 000 000 (đồng).",
      r"Mỗi tháng cần tiết kiệm = 3 000 000 : 6 = 500 000 (đồng).",
      r"500 000 đồng chiếm khoảng 42% số tiền nhận được – khá cao; L có thể cắt giảm chi không thiết yếu, nhận thêm việc nhà để có thêm thu nhập, hoặc kéo dài thời gian lên 8 tháng (375 000 đồng/tháng).",
      r"Vậy L cần tiết kiệm 500 000 đồng/tháng và nên điều chỉnh kế hoạch cho phù hợp khả năng."])]),
  ]),
 ]),
CH(r"Chủ đề 7. Hệ thống chính trị nước Cộng hoà xã hội chủ nghĩa Việt Nam", [
  r"Cấu trúc: Đảng Cộng sản Việt Nam, Nhà nước, Mặt trận Tổ quốc Việt Nam và các tổ chức chính trị – xã hội.",
  r"Nguyên tắc hoạt động: Đảng lãnh đạo, tập trung dân chủ, pháp chế xã hội chủ nghĩa.",
 ], [
 U(r"Bài 11. Hệ thống chính trị nước Cộng hoà xã hội chủ nghĩa Việt Nam", [
   r"<b>Hệ thống chính trị</b> nước ta là một chỉnh thể thống nhất các tổ chức chính trị hợp pháp, gồm Đảng Cộng sản Việt Nam, Nhà nước Cộng hoà xã hội chủ nghĩa Việt Nam, Mặt trận Tổ quốc Việt Nam và các tổ chức chính trị – xã hội, nhằm thực hiện quyền làm chủ của nhân dân.",
   r"<b>Vị trí, vai trò</b>: Đảng Cộng sản Việt Nam là lực lượng lãnh đạo Nhà nước và xã hội; Nhà nước là trụ cột, quản lí xã hội bằng pháp luật; Mặt trận Tổ quốc Việt Nam là cơ sở chính trị của chính quyền nhân dân, đại diện, bảo vệ quyền và lợi ích hợp pháp của nhân dân, tham gia giám sát, phản biện xã hội. Các tổ chức chính trị – xã hội gồm Công đoàn Việt Nam, Hội Nông dân Việt Nam, Đoàn Thanh niên Cộng sản Hồ Chí Minh, Hội Liên hiệp Phụ nữ Việt Nam, Hội Cựu chiến binh Việt Nam.",
   r"<b>Nguyên tắc hoạt động</b>: bảo đảm sự lãnh đạo của Đảng; tập trung dân chủ; pháp chế xã hội chủ nghĩa (mọi tổ chức hoạt động trong khuôn khổ Hiến pháp, pháp luật); bảo đảm quyền lực thuộc về nhân dân.",
   r"<b>Trách nhiệm của công dân</b>: tin tưởng, ủng hộ, chấp hành chủ trương, chính sách; tham gia xây dựng chính quyền (bầu cử, góp ý); tham gia tổ chức Đoàn, Hội phù hợp; đấu tranh với các luận điệu xuyên tạc.",
  ], S(420, 128, tree(r"Hệ thống chính trị", [(r"Đảng CSVN", r"lãnh đạo"), (r"Nhà nước", r"quản lí"), (r"Mặt trận TQ", r"đoàn kết, giám sát")], w=128, W=420, rw=160), cap="Cấu trúc hệ thống chính trị Việt Nam"),
  [(r"Xác định tổ chức trong hệ thống chính trị", r"Đối chiếu tên tổ chức và chức năng với ba bộ phận: Đảng, Nhà nước, Mặt trận Tổ quốc và các tổ chức chính trị – xã hội.",
    [(r"Các tổ chức sau thuộc bộ phận nào: Quốc hội; Đoàn Thanh niên Cộng sản Hồ Chí Minh; Uỷ ban nhân dân tỉnh; Hội Liên hiệp Phụ nữ Việt Nam?", [
      r"Quốc hội, Uỷ ban nhân dân tỉnh là cơ quan nhà nước ⇒ thuộc Nhà nước.",
      r"Đoàn Thanh niên Cộng sản Hồ Chí Minh, Hội Liên hiệp Phụ nữ Việt Nam là tổ chức chính trị – xã hội, thuộc khối Mặt trận Tổ quốc Việt Nam.",
      r"Vậy hai tổ chức đầu và cuối khác khối: Quốc hội, UBND tỉnh – Nhà nước; Đoàn, Hội Phụ nữ – tổ chức chính trị – xã hội."])]),
  ]),
 ]),
CH(r"Chủ đề 8. Bộ máy nhà nước Cộng hoà xã hội chủ nghĩa Việt Nam", [
  r"Đặc điểm, cấu trúc, nguyên tắc hoạt động của bộ máy nhà nước.",
  r"Quốc hội, Chủ tịch nước, Chính phủ; Toà án nhân dân, Viện kiểm sát nhân dân; chính quyền địa phương.",
 ], [
 U(r"Bài 12. Đặc điểm, cấu trúc và nguyên tắc hoạt động của bộ máy nhà nước", [
   r"<b>Bộ máy nhà nước</b> là hệ thống các cơ quan nhà nước từ trung ương đến địa phương, được tổ chức và hoạt động theo nguyên tắc chung, thống nhất để thực hiện chức năng, nhiệm vụ của Nhà nước. Nhà nước ta là Nhà nước pháp quyền xã hội chủ nghĩa của nhân dân, do nhân dân, vì nhân dân.",
   r"<b>Đặc điểm</b>: quyền lực nhà nước là thống nhất, thuộc về nhân dân, có sự phân công, phối hợp, kiểm soát giữa các cơ quan trong việc thực hiện quyền lập pháp, hành pháp, tư pháp; bộ máy được tổ chức theo thứ bậc, cơ quan cấp dưới chịu sự chỉ đạo, giám sát của cấp trên.",
   r"<b>Cấu trúc</b>: cơ quan quyền lực (Quốc hội, Hội đồng nhân dân); cơ quan hành chính (Chính phủ, Uỷ ban nhân dân); cơ quan xét xử (Toà án nhân dân); cơ quan kiểm sát (Viện kiểm sát nhân dân); Chủ tịch nước là người đứng đầu Nhà nước. Ngoài ra Hiến pháp quy định Hội đồng bầu cử quốc gia, Kiểm toán nhà nước.",
   r"<b>Nguyên tắc hoạt động</b>: (1) quản lí xã hội bằng Hiến pháp và pháp luật (pháp chế); (2) tập trung dân chủ; (3) quyền lực nhà nước thống nhất, có phân công, phối hợp, kiểm soát; (4) Đảng Cộng sản Việt Nam lãnh đạo.",
  ], S(420, 148, table(15, 8, [[r"Hệ thống", r"Trung ương", r"Địa phương"], [r"Quyền lực", r"Quốc hội", r"Hội đồng nhân dân"], [r"Hành chính", r"Chính phủ", r"Uỷ ban nhân dân"], [r"Xét xử", r"TAND tối cao", r"Các toà án khác"], [r"Kiểm sát", r"VKSND tối cao", r"Các viện kiểm sát khác"]], [110, 120, 160], rh=26), cap="Cấu trúc bộ máy nhà nước (Chủ tịch nước đứng đầu Nhà nước)"),
  [(r"Xác định cơ quan và hệ thống", r"Dựa vào chức năng: làm luật, quyết định việc hệ trọng ⇒ quyền lực; tổ chức thi hành ⇒ hành chính; xét xử ⇒ toà án; thực hành quyền công tố, kiểm sát ⇒ viện kiểm sát.",
    [(r"Cơ quan nào thực hiện: (1) thông qua Luật Giáo dục; (2) ban hành nghị định hướng dẫn thi hành luật; (3) xét xử vụ án trộm cắp; (4) truy tố bị can ra trước toà?", [
      r"(1) Làm luật ⇒ Quốc hội (cơ quan quyền lực).",
      r"(2) Tổ chức thi hành luật ⇒ Chính phủ (cơ quan hành chính).",
      r"(3) Xét xử ⇒ Toà án nhân dân.",
      r"(4) Thực hành quyền công tố ⇒ Viện kiểm sát nhân dân.",
      r"Vậy mỗi cơ quan đảm nhận một chức năng riêng nhưng phối hợp thống nhất."])]),
  ]),
 U(r"Bài 13. Quốc hội, Chủ tịch nước, Chính phủ", [
   r"<b>Quốc hội</b> là cơ quan đại biểu cao nhất của nhân dân, cơ quan quyền lực nhà nước cao nhất. Chức năng: thực hiện quyền lập hiến, lập pháp; quyết định các vấn đề quan trọng của đất nước (ngân sách, chính sách dân tộc, chiến tranh – hoà bình…); giám sát tối cao hoạt động của Nhà nước. Nhiệm kì 5 năm; Uỷ ban thường vụ Quốc hội là cơ quan thường trực.",
   r"<b>Chủ tịch nước</b> là người đứng đầu Nhà nước, thay mặt nước ta về đối nội và đối ngoại; do Quốc hội bầu trong số đại biểu Quốc hội; công bố Hiến pháp, luật, pháp lệnh; thống lĩnh lực lượng vũ trang nhân dân; đề nghị Quốc hội bầu, miễn nhiệm Phó Chủ tịch nước, Thủ tướng…; quyết định đặc xá, cho nhập, thôi quốc tịch.",
   r"<b>Chính phủ</b> là cơ quan hành chính nhà nước cao nhất, thực hiện quyền hành pháp, là cơ quan chấp hành của Quốc hội; gồm Thủ tướng, các Phó Thủ tướng, Bộ trưởng và Thủ trưởng cơ quan ngang bộ. Chính phủ tổ chức thi hành Hiến pháp, pháp luật; quản lí kinh tế, văn hoá, xã hội, quốc phòng, an ninh, đối ngoại; chịu trách nhiệm và báo cáo công tác trước Quốc hội.",
  ], S(400, 112, boxes([(r"Quốc hội", r"lập hiến, lập pháp"), (r"Chủ tịch nước", r"nguyên thủ"), (r"Chính phủ", r"hành pháp")], y=30, w=120, gap=12, W=400, arrows=False), T(200, 100, r"Quốc hội bầu Chủ tịch nước, Thủ tướng", "t sm a"), cap="Ba thiết chế ở trung ương"),
  [(r"Nhận diện thẩm quyền", r"Gắn hoạt động với chức năng: làm luật, giám sát tối cao ⇒ Quốc hội; công bố luật, đặc xá, quốc tịch, thống lĩnh lực lượng vũ trang ⇒ Chủ tịch nước; tổ chức thi hành, quản lí điều hành ⇒ Chính phủ.",
    [(r"Ai có thẩm quyền: (1) quyết định đặc xá; (2) quyết định dự toán ngân sách nhà nước; (3) chỉ đạo phòng chống thiên tai trên cả nước?", [
      r"(1) Đặc xá thuộc thẩm quyền Chủ tịch nước.",
      r"(2) Quyết định dự toán ngân sách nhà nước là thẩm quyền của Quốc hội.",
      r"(3) Quản lí, điều hành, chỉ đạo thực hiện ⇒ Chính phủ.",
      r"Vậy (1) Chủ tịch nước, (2) Quốc hội, (3) Chính phủ."])]),
  ]),
 U(r"Bài 14. Toà án nhân dân và Viện kiểm sát nhân dân", [
   r"<b>Toà án nhân dân</b> là cơ quan xét xử của nước Cộng hoà xã hội chủ nghĩa Việt Nam, thực hiện quyền tư pháp; gồm Toà án nhân dân tối cao và các toà án khác do luật định. Nhiệm vụ: bảo vệ công lí, quyền con người, quyền công dân, chế độ xã hội chủ nghĩa, lợi ích của Nhà nước, quyền và lợi ích hợp pháp của tổ chức, cá nhân.",
   r"<b>Nguyên tắc xét xử</b>: Thẩm phán, Hội thẩm xét xử độc lập và chỉ tuân theo pháp luật; xét xử công khai (trừ trường hợp luật định); xét xử tập thể, quyết định theo đa số; bảo đảm tranh tụng; bảo đảm quyền bào chữa của bị can, bị cáo; chế độ hai cấp xét xử (sơ thẩm, phúc thẩm).",
   r"<b>Viện kiểm sát nhân dân</b> thực hành quyền công tố và kiểm sát hoạt động tư pháp; gồm Viện kiểm sát nhân dân tối cao và các viện kiểm sát khác do luật định. Nhiệm vụ: bảo vệ pháp luật, quyền con người, quyền công dân…, góp phần bảo đảm pháp luật được chấp hành nghiêm chỉnh, thống nhất. Hoạt động theo nguyên tắc Viện trưởng lãnh đạo, cấp dưới chịu sự lãnh đạo của cấp trên.",
  ], S(360, 112, two(r"Toà án", r"xét xử, tư pháp", r"Viện kiểm sát", r"công tố, kiểm sát"), T(180, 104, r"cùng bảo vệ công lí, pháp luật, quyền con người", "t sm a"), cap="Hai cơ quan tư pháp"),
  [(r"Phân biệt chức năng toà án – viện kiểm sát", r"Ra bản án, quyết định giải quyết vụ việc ⇒ toà án. Truy tố, buộc tội, kiểm sát việc tuân theo pháp luật trong điều tra, xét xử, thi hành án ⇒ viện kiểm sát.",
    [(r"Trong một vụ án hình sự: ai đọc cáo trạng buộc tội bị cáo; ai tuyên bản án; ai giám sát việc tạm giam có đúng pháp luật không?", [
      r"Đọc cáo trạng, buộc tội: Kiểm sát viên (Viện kiểm sát) – thực hành quyền công tố.",
      r"Tuyên án: Hội đồng xét xử (Toà án).",
      r"Kiểm sát việc tạm giam: Viện kiểm sát – kiểm sát hoạt động tư pháp.",
      r"Vậy Viện kiểm sát buộc tội và kiểm sát, Toà án xét xử và tuyên án."])]),
  ]),
 U(r"Bài 15. Chính quyền địa phương", [
   r"<b>Chính quyền địa phương</b> gồm <b>Hội đồng nhân dân</b> và <b>Uỷ ban nhân dân</b>, được tổ chức ở các đơn vị hành chính. Theo Hiến pháp 2013 (sửa đổi, bổ sung năm 2025), đơn vị hành chính được tổ chức thành hai cấp: cấp tỉnh (tỉnh, thành phố trực thuộc trung ương) và cấp dưới tỉnh (xã, phường, đặc khu) theo luật định. Lưu ý: sách giáo khoa biên soạn trước 2025 còn trình bày mô hình ba cấp tỉnh – huyện – xã.",
   r"<b>Hội đồng nhân dân</b> là cơ quan quyền lực nhà nước ở địa phương, đại diện cho ý chí, nguyện vọng và quyền làm chủ của nhân dân, do nhân dân địa phương bầu ra; quyết định các vấn đề của địa phương do luật định; giám sát việc tuân theo Hiến pháp, pháp luật ở địa phương.",
   r"<b>Uỷ ban nhân dân</b> do Hội đồng nhân dân cùng cấp bầu, là cơ quan chấp hành của Hội đồng nhân dân, cơ quan hành chính nhà nước ở địa phương; tổ chức thi hành Hiến pháp, pháp luật và nghị quyết của Hội đồng nhân dân; chịu trách nhiệm trước Hội đồng nhân dân và cơ quan hành chính cấp trên.",
   r"<b>Nguyên tắc</b>: tập trung dân chủ; phân định thẩm quyền giữa trung ương và địa phương; Hội đồng nhân dân, Uỷ ban nhân dân làm việc theo chế độ tập thể. Công dân tham gia bầu cử đại biểu Hội đồng nhân dân, góp ý, giám sát hoạt động của chính quyền.",
  ], S(380, 128, tree(r"Chính quyền địa phương", [(r"Hội đồng nhân dân", r"cơ quan quyền lực"), (r"Uỷ ban nhân dân", r"cơ quan hành chính")], w=150, W=380, rw=180), cap="Hai thiết chế của chính quyền địa phương"),
  [(r"Xác định cơ quan giải quyết công việc ở địa phương", r"Quyết định, giám sát ⇒ Hội đồng nhân dân; tổ chức thực hiện, cấp giấy tờ, xử lí vi phạm hành chính ⇒ Uỷ ban nhân dân.",
    [(r"(1) Thông qua nghị quyết về kế hoạch phát triển kinh tế – xã hội của tỉnh; (2) cấp giấy chứng nhận đăng kí kết hôn cho công dân; (3) chất vấn Chủ tịch UBND về tình trạng ô nhiễm. Cơ quan nào thực hiện?", [
      r"(1) Quyết định vấn đề quan trọng của địa phương ⇒ Hội đồng nhân dân tỉnh.",
      r"(2) Công việc hành chính, hộ tịch ⇒ Uỷ ban nhân dân cấp xã.",
      r"(3) Chất vấn là hoạt động giám sát của đại biểu ⇒ Hội đồng nhân dân.",
      r"Vậy (1), (3) do Hội đồng nhân dân; (2) do Uỷ ban nhân dân thực hiện."])]),
  ]),
 ]),
CH(r"Chủ đề 9. Pháp luật nước Cộng hoà xã hội chủ nghĩa Việt Nam", [
  r"Pháp luật: khái niệm, đặc điểm, vai trò.",
  r"Hệ thống pháp luật và văn bản quy phạm pháp luật; các hình thức thực hiện pháp luật.",
 ], [
 U(r"Bài 16. Pháp luật trong đời sống xã hội", [
   r"<b>Pháp luật</b> là hệ thống các quy tắc xử sự chung do Nhà nước ban hành hoặc thừa nhận và bảo đảm thực hiện, nhằm điều chỉnh các quan hệ xã hội theo mục tiêu, định hướng cụ thể.",
   r"<b>Đặc điểm</b>: (1) <i>tính quy phạm phổ biến</i> – là khuôn mẫu chung, áp dụng nhiều lần, ở mọi nơi, với mọi người trong phạm vi; (2) <i>tính quyền lực, bắt buộc chung</i> – do Nhà nước bảo đảm thực hiện, bằng cả biện pháp cưỡng chế; (3) <i>tính xác định chặt chẽ về hình thức</i> – thể hiện trong văn bản với ngôn ngữ chính xác, một nghĩa, ban hành theo trình tự, thủ tục luật định.",
   r"<b>Vai trò</b>: là phương tiện để Nhà nước quản lí xã hội; là phương tiện để công dân thực hiện và bảo vệ quyền, lợi ích hợp pháp của mình (ví dụ: khởi kiện khi bị xâm phạm).",
   r"<b>Phân biệt với đạo đức</b>: đạo đức được thực hiện tự giác nhờ lương tâm, dư luận; pháp luật do Nhà nước bảo đảm bằng sức mạnh cưỡng chế. Nhiều quy phạm đạo đức được Nhà nước đưa vào pháp luật (ví dụ: con cháu có bổn phận chăm sóc ông bà, cha mẹ).",
  ], S(420, 128, tree(r"Đặc điểm của pháp luật", [(r"Quy phạm", r"phổ biến"), (r"Quyền lực", r"bắt buộc chung"), (r"Hình thức", r"xác định chặt chẽ")], w=124, W=420, rw=190), cap="Ba đặc điểm của pháp luật"),
  [(r"Nhận diện đặc điểm của pháp luật", r"Áp dụng cho mọi người ⇒ quy phạm phổ biến; buộc phải làm, bị xử phạt nếu vi phạm ⇒ quyền lực, bắt buộc chung; quy định rõ trong văn bản, đúng thẩm quyền ⇒ xác định chặt chẽ về hình thức.",
    [(r"\"Người điều khiển xe mô tô, xe gắn máy phải đội mũ bảo hiểm\" và ai không đội đều bị xử phạt như nhau. Quy định này thể hiện đặc điểm nào?", [
      r"Áp dụng với mọi người điều khiển xe mô tô, xe gắn máy ⇒ tính quy phạm phổ biến.",
      r"Người vi phạm bị xử phạt, bất kể địa vị ⇒ tính quyền lực, bắt buộc chung.",
      r"Quy định được ghi trong luật, nghị định rõ ràng ⇒ tính xác định chặt chẽ về hình thức.",
      r"Vậy quy định thể hiện đủ ba đặc điểm của pháp luật."])]),
  ]),
 U(r"Bài 17. Hệ thống pháp luật và văn bản pháp luật Việt Nam", [
   r"<b>Hệ thống pháp luật</b> là tổng thể các quy phạm pháp luật có mối liên hệ nội tại thống nhất, được phân thành các chế định pháp luật và các ngành luật. <b>Quy phạm pháp luật</b> là quy tắc xử sự chung (đơn vị nhỏ nhất); <b>chế định pháp luật</b> là nhóm quy phạm điều chỉnh một nhóm quan hệ cùng loại (ví dụ chế định thừa kế); <b>ngành luật</b> là hệ thống quy phạm điều chỉnh một lĩnh vực quan hệ xã hội.",
   r"<b>Một số ngành luật</b>: luật hiến pháp, luật hành chính, luật hình sự, luật dân sự, luật lao động, luật hôn nhân và gia đình, luật đất đai, luật kinh tế, luật tố tụng hình sự, tố tụng dân sự…",
   r"<b>Văn bản quy phạm pháp luật</b> gồm: văn bản luật (Hiến pháp, bộ luật, luật, nghị quyết của Quốc hội) và văn bản dưới luật (pháp lệnh, nghị quyết của Uỷ ban thường vụ Quốc hội; lệnh, quyết định của Chủ tịch nước; nghị định của Chính phủ; quyết định của Thủ tướng; thông tư của Bộ trưởng; văn bản của Hội đồng nhân dân, Uỷ ban nhân dân…).",
   r"<b>Hiến pháp</b> có hiệu lực pháp lí cao nhất; văn bản cấp dưới phải phù hợp với văn bản cấp trên, không được trái Hiến pháp. Khi các văn bản quy định khác nhau về cùng một vấn đề thì áp dụng văn bản có hiệu lực pháp lí cao hơn.",
  ], S(380, 206, fig_pyramid(), cap="Thứ bậc hiệu lực của văn bản quy phạm pháp luật (rút gọn)"),
  [(r"Xác định cấp độ của văn bản", r"Xem tên loại văn bản và cơ quan ban hành; văn bản do Quốc hội ban hành (Hiến pháp, luật, bộ luật) là văn bản luật, còn lại là văn bản dưới luật.",
    [(r"Sắp xếp theo hiệu lực từ cao đến thấp: Nghị định của Chính phủ; Bộ luật Dân sự; Hiến pháp; Thông tư của Bộ Giáo dục và Đào tạo.", [
      r"Hiến pháp: luật cơ bản, hiệu lực cao nhất.",
      r"Bộ luật Dân sự: văn bản luật do Quốc hội ban hành.",
      r"Nghị định của Chính phủ: văn bản dưới luật, hướng dẫn thi hành luật.",
      r"Thông tư của Bộ trưởng: hướng dẫn chi tiết, thấp hơn nghị định.",
      r"Vậy thứ tự là: Hiến pháp → Bộ luật Dân sự → Nghị định → Thông tư."])]),
  ]),
 U(r"Bài 18. Thực hiện pháp luật", [
   r"<b>Thực hiện pháp luật</b> là quá trình hoạt động có mục đích, làm cho các quy định của pháp luật đi vào cuộc sống, trở thành hành vi hợp pháp của các cá nhân, tổ chức.",
   r"<b>Bốn hình thức</b>: (1) <i>Sử dụng pháp luật</i> – làm những gì pháp luật cho phép (thực hiện quyền), có thể làm hoặc không; (2) <i>Thi hành pháp luật</i> – chủ động làm những gì pháp luật bắt buộc (nghĩa vụ); (3) <i>Tuân thủ pháp luật</i> – không làm điều pháp luật cấm; (4) <i>Áp dụng pháp luật</i> – cơ quan, người có thẩm quyền căn cứ pháp luật ra quyết định làm phát sinh, thay đổi, chấm dứt quyền, nghĩa vụ cụ thể.",
   r"Ba hình thức đầu mọi cá nhân, tổ chức đều thực hiện; áp dụng pháp luật chỉ do cơ quan, người có thẩm quyền thực hiện (ví dụ: Chủ tịch UBND ra quyết định xử phạt).",
   r"<b>Ý nghĩa</b>: giúp pháp luật có hiệu lực thực tế; bảo vệ quyền, lợi ích hợp pháp; giữ trật tự, kỉ cương xã hội. Ngược lại, hành vi trái pháp luật, có lỗi, do người có năng lực trách nhiệm pháp lí thực hiện là vi phạm pháp luật và phải chịu trách nhiệm pháp lí.",
  ], S(420, 136, table(10, 6, [[r"Hình thức", r"Chủ thể", r"Cách xử sự"], [r"Sử dụng", r"mọi cá nhân, tổ chức", r"làm điều được phép"], [r"Thi hành", r"mọi cá nhân, tổ chức", r"làm điều phải làm"], [r"Tuân thủ", r"mọi cá nhân, tổ chức", r"không làm điều cấm"], [r"Áp dụng", r"cơ quan có thẩm quyền", r"ra quyết định cụ thể"]], [100, 150, 150], rh=25), cap="Bốn hình thức thực hiện pháp luật"),
  [(r"Nhận diện hình thức thực hiện pháp luật", r"Quyền ⇒ sử dụng; nghĩa vụ ⇒ thi hành; điều cấm mà không làm ⇒ tuân thủ; cơ quan có thẩm quyền ra quyết định ⇒ áp dụng.",
    [(r"(1) Anh A đi đăng kí nghĩa vụ quân sự đúng hạn; (2) chị B gửi đơn khiếu nại quyết định thu hồi đất; (3) bạn C không vượt đèn đỏ; (4) cảnh sát giao thông lập biên bản, ra quyết định xử phạt người vi phạm. Xác định hình thức.", [
      r"(1) Thực hiện nghĩa vụ ⇒ thi hành pháp luật.",
      r"(2) Thực hiện quyền khiếu nại ⇒ sử dụng pháp luật.",
      r"(3) Không làm điều cấm ⇒ tuân thủ pháp luật.",
      r"(4) Người có thẩm quyền ra quyết định cụ thể ⇒ áp dụng pháp luật.",
      r"Vậy (1) thi hành, (2) sử dụng, (3) tuân thủ, (4) áp dụng pháp luật."])]),
  ]),
 ]),
CH(r"Chủ đề 10. Hiến pháp nước Cộng hoà xã hội chủ nghĩa Việt Nam", [
  r"Hiến pháp là luật cơ bản, có hiệu lực pháp lí cao nhất.",
  r"Nội dung cơ bản của Hiến pháp năm 2013 về chế độ chính trị; quyền con người, quyền và nghĩa vụ cơ bản của công dân; kinh tế, văn hoá, giáo dục, khoa học, công nghệ, môi trường; bộ máy nhà nước.",
 ], [
 U(r"Bài 19. Giới thiệu về Hiến pháp nước Cộng hoà xã hội chủ nghĩa Việt Nam", [
   r"<b>Hiến pháp</b> là luật cơ bản của Nhà nước, có hiệu lực pháp lí cao nhất, quy định những vấn đề cơ bản, quan trọng nhất: chế độ chính trị, quyền con người, quyền và nghĩa vụ cơ bản của công dân, kinh tế, văn hoá, giáo dục, khoa học, công nghệ, môi trường, tổ chức bộ máy nhà nước.",
   r"<b>Lịch sử lập hiến</b>: nước ta đã có các bản Hiến pháp năm 1946, 1959, 1980, 1992 (sửa đổi năm 2001) và 2013. Hiến pháp năm 2013 gồm 11 chương, 120 điều; năm 2025 Quốc hội đã sửa đổi, bổ sung một số điều (về Mặt trận Tổ quốc, chính quyền địa phương…).",
   r"<b>Đặc điểm</b>: (1) là luật cơ bản, nền tảng của hệ thống pháp luật – mọi văn bản khác phải phù hợp Hiến pháp; (2) có hiệu lực pháp lí cao nhất; (3) quy trình làm, sửa đổi Hiến pháp đặc biệt: chỉ Quốc hội có quyền làm và sửa đổi, khi ít nhất hai phần ba tổng số đại biểu Quốc hội biểu quyết tán thành.",
   r"<b>Trách nhiệm của công dân</b>: tìm hiểu, tuân thủ, bảo vệ Hiến pháp; đấu tranh với hành vi vi phạm Hiến pháp.",
  ], S(380, 112, fig_timeline(), cap="Các bản Hiến pháp của Việt Nam"),
  [(r"Nhận biết đặc điểm của Hiến pháp", r"Đối chiếu nhận định với ba đặc điểm: luật cơ bản; hiệu lực cao nhất; trình tự làm, sửa đổi đặc biệt.",
    [(r"Một nghị định có nội dung trái với quy định của Hiến pháp. Nghị định đó có được áp dụng không? Vì sao?", [
      r"Hiến pháp có hiệu lực pháp lí cao nhất, là nền tảng của mọi văn bản pháp luật.",
      r"Văn bản trái Hiến pháp phải bị xử lí (đình chỉ, bãi bỏ) theo quy định.",
      r"Vậy nghị định trái Hiến pháp không được áp dụng."])]),
  ]),
 U(r"Bài 20. Nội dung cơ bản của Hiến pháp về chế độ chính trị", [
   r"<b>Tên nước, bản chất</b>: Nước Cộng hoà xã hội chủ nghĩa Việt Nam là nước độc lập, có chủ quyền, thống nhất và toàn vẹn lãnh thổ (đất liền, hải đảo, vùng biển, vùng trời). Nhà nước là Nhà nước pháp quyền xã hội chủ nghĩa của nhân dân, do nhân dân, vì nhân dân; tất cả quyền lực nhà nước thuộc về nhân dân.",
   r"<b>Phương thức thực hiện quyền lực</b>: nhân dân thực hiện quyền lực bằng dân chủ trực tiếp (bầu cử, trưng cầu ý dân, góp ý…) và dân chủ đại diện thông qua Quốc hội, Hội đồng nhân dân và các cơ quan khác của Nhà nước. Đảng Cộng sản Việt Nam là lực lượng lãnh đạo Nhà nước và xã hội, hoạt động trong khuôn khổ Hiến pháp và pháp luật.",
   r"<b>Chính sách đối nội, đối ngoại</b>: thực hiện đại đoàn kết dân tộc; các dân tộc bình đẳng, đoàn kết, tôn trọng, giúp nhau cùng phát triển. Thực hiện đường lối đối ngoại độc lập, tự chủ, hoà bình, hữu nghị, hợp tác, đa phương hoá, đa dạng hoá quan hệ.",
   r"<b>Biểu tượng quốc gia</b>: Quốc kì nền đỏ, giữa có ngôi sao vàng năm cánh; Quốc huy hình tròn, nền đỏ, có ngôi sao vàng, bông lúa, bánh xe răng, dòng chữ \"Cộng hoà xã hội chủ nghĩa Việt Nam\"; Quốc ca là nhạc và lời bài \"Tiến quân ca\"; Quốc khánh ngày 2 tháng 9 năm 1945; Thủ đô là Hà Nội.",
  ], S(420, 128, tree(r"Chế độ chính trị", [(r"Bản chất", r"của dân, vì dân"), (r"Quyền lực", r"thuộc nhân dân"), (r"Đối ngoại", r"hoà bình"), (r"Biểu tượng", r"quốc kì, quốc ca")], w=98, W=420, rw=150), cap="Một số nội dung cơ bản về chế độ chính trị"),
  [(r"Nhận diện nội dung về chế độ chính trị", r"Xác định câu, việc làm liên quan đến bản chất nhà nước, quyền lực nhân dân, đối nội – đối ngoại hay biểu tượng quốc gia.",
    [(r"Việc công dân đi bầu cử đại biểu Quốc hội và Hội đồng nhân dân thể hiện nội dung nào của chế độ chính trị? Ý nghĩa?", [
      r"Bầu cử là hình thức dân chủ trực tiếp để lựa chọn người đại diện.",
      r"Thông qua đại biểu được bầu, nhân dân thực hiện dân chủ đại diện tại Quốc hội, Hội đồng nhân dân.",
      r"Vậy bầu cử thể hiện nguyên tắc tất cả quyền lực nhà nước thuộc về nhân dân."])]),
   (TH, TH_M,
    [(r"Trên mạng xã hội, một tài khoản chia sẻ hình ảnh quốc kì bị cắt ghép, bôi xấu để câu tương tác. Em nên ứng xử thế nào?", [
      r"Quốc kì là biểu tượng thiêng liêng của quốc gia được Hiến pháp quy định.",
      r"Xúc phạm quốc kì là hành vi sai trái, có thể bị xử lí theo pháp luật.",
      r"Em không chia sẻ, báo cáo nội dung vi phạm với nền tảng và nhắc nhở bạn bè.",
      r"Vậy cần tôn trọng và bảo vệ các biểu tượng quốc gia."])]),
  ]),
 U(r"Bài 21. Nội dung cơ bản của Hiến pháp về quyền con người, quyền và nghĩa vụ cơ bản của công dân", [
   r"<b>Nguyên tắc</b>: quyền con người, quyền công dân được công nhận, tôn trọng, bảo vệ, bảo đảm theo Hiến pháp và pháp luật; chỉ có thể bị hạn chế theo quy định của luật trong trường hợp cần thiết vì lí do quốc phòng, an ninh quốc gia, trật tự, an toàn xã hội, đạo đức xã hội, sức khoẻ cộng đồng. Mọi người đều bình đẳng trước pháp luật; quyền công dân không tách rời nghĩa vụ công dân.",
   r"<b>Quyền dân sự, chính trị</b>: quyền sống; quyền bất khả xâm phạm về thân thể, được pháp luật bảo hộ về sức khoẻ, danh dự, nhân phẩm; quyền bất khả xâm phạm về chỗ ở; bí mật đời tư, thư tín; tự do đi lại, cư trú; tự do ngôn luận, báo chí, tiếp cận thông tin; tự do tín ngưỡng, tôn giáo; quyền bầu cử (đủ 18 tuổi) và ứng cử (đủ 21 tuổi) vào Quốc hội, Hội đồng nhân dân; quyền khiếu nại, tố cáo.",
   r"<b>Quyền kinh tế, văn hoá, xã hội</b>: quyền sở hữu, tự do kinh doanh; quyền làm việc; quyền được bảo đảm an sinh xã hội, chăm sóc sức khoẻ; quyền và nghĩa vụ học tập; quyền nghiên cứu khoa học, sáng tạo; quyền được sống trong môi trường trong lành.",
   r"<b>Nghĩa vụ cơ bản</b>: trung thành với Tổ quốc; bảo vệ Tổ quốc (thực hiện nghĩa vụ quân sự…); tuân theo Hiến pháp và pháp luật; nộp thuế theo luật định; bảo vệ môi trường; tôn trọng quyền, lợi ích của người khác.",
  ], S(360, 112, two(r"Quyền", r"sống, học tập, bầu cử…", r"Nghĩa vụ", r"bảo vệ Tổ quốc, nộp thuế…"), T(180, 104, r"quyền không tách rời nghĩa vụ", "t sm a"), cap="Quyền và nghĩa vụ cơ bản của công dân"),
  [(r"Xác định quyền, nghĩa vụ bị xâm phạm hoặc được thực hiện", r"Đọc tình huống, xác định quyền/nghĩa vụ cụ thể trong Hiến pháp, đánh giá hành vi đúng – sai và nêu cách bảo vệ.",
    [(r"Bà chủ nhà trọ tự ý mở cửa phòng và đọc nhật kí của sinh viên thuê trọ khi sinh viên vắng mặt. Hành vi này xâm phạm quyền gì? Sinh viên nên làm gì?", [
      r"Tự ý vào chỗ ở của người khác khi không được đồng ý ⇒ xâm phạm quyền bất khả xâm phạm về chỗ ở.",
      r"Đọc nhật kí ⇒ xâm phạm quyền bí mật đời tư.",
      r"Sinh viên có thể trao đổi, yêu cầu chấm dứt; nếu tái diễn thì báo chính quyền địa phương, công an.",
      r"Vậy hành vi của bà chủ trọ vi phạm quyền con người được Hiến pháp bảo vệ."])]),
   (r"Xác định độ tuổi thực hiện quyền bầu cử, ứng cử", r"Theo Hiến pháp 2013: đủ 18 tuổi trở lên có quyền bầu cử; đủ 21 tuổi trở lên có quyền ứng cử vào Quốc hội, Hội đồng nhân dân.",
    [(r"Trong cuộc bầu cử, anh X tròn 20 tuổi, chị Y tròn 17 tuổi, ông Z 45 tuổi. Ai có quyền bầu cử, ai có quyền ứng cử?", [
      r"Anh X (20 tuổi): đủ 18 ⇒ có quyền bầu cử; chưa đủ 21 ⇒ chưa có quyền ứng cử.",
      r"Chị Y (17 tuổi): chưa đủ 18 ⇒ chưa có quyền bầu cử.",
      r"Ông Z (45 tuổi): có cả quyền bầu cử và ứng cử (nếu không thuộc trường hợp bị pháp luật hạn chế).",
      r"Vậy anh X và ông Z được bầu cử; chỉ ông Z có quyền ứng cử."])]),
  ]),
 U(r"Bài 22. Nội dung cơ bản của Hiến pháp về kinh tế, văn hoá, giáo dục, khoa học, công nghệ, môi trường", [
   r"<b>Kinh tế</b>: nền kinh tế thị trường định hướng xã hội chủ nghĩa với nhiều hình thức sở hữu, nhiều thành phần kinh tế; kinh tế nhà nước giữ vai trò chủ đạo. Các chủ thể thuộc các thành phần kinh tế bình đẳng, hợp tác và cạnh tranh theo pháp luật. Đất đai, tài nguyên nước, khoáng sản… thuộc sở hữu toàn dân do Nhà nước đại diện chủ sở hữu và thống nhất quản lí.",
   r"<b>Văn hoá</b>: xây dựng và phát triển nền văn hoá Việt Nam tiên tiến, đậm đà bản sắc dân tộc, tiếp thu tinh hoa văn hoá nhân loại.",
   r"<b>Giáo dục</b>: phát triển giáo dục là quốc sách hàng đầu nhằm nâng cao dân trí, phát triển nguồn nhân lực, bồi dưỡng nhân tài; ưu tiên phát triển giáo dục ở miền núi, hải đảo, vùng đồng bào dân tộc thiểu số và vùng có điều kiện kinh tế – xã hội đặc biệt khó khăn.",
   r"<b>Khoa học, công nghệ</b>: phát triển khoa học và công nghệ là quốc sách hàng đầu, giữ vai trò then chốt trong phát triển kinh tế – xã hội. <b>Môi trường</b>: Nhà nước có chính sách bảo vệ môi trường, quản lí, sử dụng hiệu quả tài nguyên; tổ chức, cá nhân gây ô nhiễm, suy kiệt tài nguyên phải bị xử lí nghiêm, khắc phục, bồi thường.",
  ], S(420, 128, tree(r"Hiến pháp quy định", [(r"Kinh tế", r"nhiều sở hữu"), (r"Văn hoá", r"bản sắc"), (r"Giáo dục", r"quốc sách"), (r"KH, CN", r"quốc sách"), (r"Môi trường", r"bảo vệ")], w=78, W=420, rw=160), cap="Các lĩnh vực được Hiến pháp quy định (KH, CN: khoa học, công nghệ)"),
  [(TH, TH_M,
    [(r"Một cơ sở sản xuất xả nước thải chưa xử lí ra sông, làm cá chết hàng loạt. Đối chiếu Hiến pháp, hành vi này sai ở đâu và phải chịu hậu quả gì?", [
      r"Hiến pháp quy định bảo vệ môi trường là trách nhiệm của Nhà nước, tổ chức, cá nhân.",
      r"Xả thải chưa xử lí gây ô nhiễm ⇒ vi phạm pháp luật về bảo vệ môi trường.",
      r"Cơ sở phải bị xử lí nghiêm, có trách nhiệm khắc phục ô nhiễm và bồi thường thiệt hại.",
      r"Vậy hành vi trái Hiến pháp và pháp luật, người dân có quyền tố cáo với cơ quan chức năng."]),
     (r"Nhà nước miễn, giảm học phí, hỗ trợ học sinh vùng đặc biệt khó khăn. Việc làm này thể hiện nội dung nào của Hiến pháp?", [
      r"Hiến pháp quy định phát triển giáo dục là quốc sách hàng đầu.",
      r"Ưu tiên phát triển giáo dục ở vùng khó khăn nhằm bảo đảm công bằng trong tiếp cận giáo dục.",
      r"Vậy chính sách này thể hiện nội dung của Hiến pháp về giáo dục."])]),
  ]),
 U(r"Bài 23. Nội dung cơ bản của Hiến pháp về bộ máy nhà nước", [
   r"Hiến pháp năm 2013 quy định bộ máy nhà nước gồm: Quốc hội; Chủ tịch nước; Chính phủ; Toà án nhân dân; Viện kiểm sát nhân dân; chính quyền địa phương (Hội đồng nhân dân, Uỷ ban nhân dân); Hội đồng bầu cử quốc gia và Kiểm toán nhà nước.",
   r"<b>Mối quan hệ</b>: nhân dân bầu ra Quốc hội và Hội đồng nhân dân; Quốc hội bầu Chủ tịch nước, Thủ tướng Chính phủ, Chánh án Toà án nhân dân tối cao, Viện trưởng Viện kiểm sát nhân dân tối cao; phê chuẩn đề nghị bổ nhiệm Phó Thủ tướng, Bộ trưởng… Các cơ quan này chịu sự giám sát và báo cáo công tác trước Quốc hội.",
   r"<b>Nguyên tắc</b>: quyền lực nhà nước thống nhất, có phân công, phối hợp, kiểm soát giữa các cơ quan trong thực hiện quyền lập pháp (Quốc hội), hành pháp (Chính phủ), tư pháp (Toà án); tổ chức và hoạt động theo Hiến pháp, pháp luật, nguyên tắc tập trung dân chủ.",
   r"Công dân có trách nhiệm tìm hiểu, tham gia xây dựng bộ máy nhà nước (bầu cử, góp ý, giám sát); phê phán hành vi xâm phạm hoạt động của cơ quan nhà nước.",
  ], S(420, 186, fig_state(), cap="Quan hệ hình thành các cơ quan nhà nước ở trung ương"),
  [(r"Xác định quan hệ giữa các cơ quan", r"Dựa vào quan hệ \"bầu – chịu trách nhiệm – báo cáo\": cơ quan nào bầu ra thì chịu sự giám sát, báo cáo trước cơ quan đó.",
    [(r"Thủ tướng Chính phủ do ai bầu, chịu trách nhiệm và báo cáo công tác trước cơ quan nào? Đại biểu Quốc hội có thể làm gì nếu Chính phủ điều hành chưa tốt một lĩnh vực?", [
      r"Thủ tướng do Quốc hội bầu trong số đại biểu Quốc hội, theo đề nghị của Chủ tịch nước.",
      r"Thủ tướng chịu trách nhiệm trước Quốc hội, báo cáo công tác với Quốc hội, Uỷ ban thường vụ Quốc hội, Chủ tịch nước.",
      r"Đại biểu Quốc hội có quyền chất vấn Thủ tướng, thành viên Chính phủ; Quốc hội có thể lấy phiếu tín nhiệm, bỏ phiếu tín nhiệm.",
      r"Vậy Quốc hội bầu và giám sát tối cao hoạt động của Chính phủ."])]),
  ]),
 ]),
]

G = {"10": G10}
