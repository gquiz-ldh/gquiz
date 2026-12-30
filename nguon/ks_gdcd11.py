# Sổ tay Giáo dục kinh tế và pháp luật 11 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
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

def two(a, a2, b, b2, t=""):
    out = R(20, 25, 150, 60, "s f1", 8) + T(95, 48, a, "t b") + T(95, 68, a2, "t sm") + R(190, 25, 150, 60, "s f2", 8) + T(265, 48, b, "t b") + T(265, 68, b2, "t sm")
    if t: out += T(180, 108, t, "t sm a")
    return out

def rows(items, x=20, y=10, w=380, h=28, gap=6):
    """Các dòng hộp xếp dọc: (nhãn đậm, giải thích)."""
    out = ""
    for i, (a, b) in enumerate(items):
        yy = y + i * (h + gap)
        out += R(x, yy, w, h, "s f1" if i % 2 == 0 else "s f2", 6) + T(x + 10, yy + h * 0.66, a, "t b", "start") + T(x + w - 10, yy + h * 0.66, b, "t sm", "end")
    return out

TH = r"Xử lí tình huống"
TH_M = r"Bước 1: xác định chủ thể và hành vi trong tình huống. Bước 2: đối chiếu với kiến thức kinh tế hoặc quy định của Hiến pháp, pháp luật để đánh giá đúng – sai. Bước 3: nêu cách ứng xử phù hợp, đúng pháp luật."

# ---------- hình ----------
def axes(xl=r"Lượng (Q)", yl=r"Giá (P)"):
    return (Ar(50, 170, 340, 170, "s") + Ar(50, 170, 50, 18, "s")
            + T(56, 16, yl, "t sm", "start") + T(338, 190, xl, "t sm", "end"))

def fig_demand_shift():
    return (axes() + L(70, 40, 260, 160, "s") + L(120, 40, 310, 160, "s a")
            + T(258, 150, r"D₁", "t b", "end") + T(322, 156, r"D₂", "t b a", "start")
            + Ar(150, 92, 200, 92) + T(175, 82, r"cầu tăng", "t sm a"))

def fig_supply_demand():
    return (axes() + L(70, 40, 300, 160, "s a") + L(70, 160, 300, 40, "s")
            + T(312, 164, r"D", "t b") + T(312, 44, r"S", "t b")
            + L(50, 100, 185, 100, "s d") + L(185, 100, 185, 170, "s d") + D(185, 100)
            + T(185, 88, r"E", "t b") + T(44, 104, r"P₀", "t sm", "end") + T(185, 186, r"Q₀", "t sm")
            + T(250, 26, r"P &gt; P₀: thừa hàng", "t sm g"))

def fig_compete():
    return (R(10, 40, 110, 50, "s f1", 8) + T(65, 62, r"Chủ thể A", "t b") + T(65, 80, r"giá, chất lượng", "t sm")
            + R(250, 40, 110, 50, "s f1", 8) + T(305, 62, r"Chủ thể B", "t b") + T(305, 80, r"mẫu mã, dịch vụ", "t sm")
            + R(135, 40, 100, 50, "s f2", 8) + T(185, 62, r"Thị trường", "t b") + T(185, 80, r"khách hàng", "t sm")
            + Ar(120, 65, 133, 65) + Ar(250, 65, 237, 65)
            + T(185, 22, r"Ganh đua để giành điều kiện có lợi", "t sm a")
            + T(185, 112, r"Lành mạnh: thúc đẩy phát triển · Không lành mạnh: bị cấm", "t sm g"))

def fig_cpi():
    return bars(40, 130, 320, 100, [100, 104, 107.2, 111.5], [r"Năm 0", r"Năm 1", r"Năm 2", r"Năm 3"], vmax=120) + T(200, 166, r"Chỉ số giá tiêu dùng CPI giả định (năm 0 = 100)", "t sm")

def fig_inflation_levels():
    out = Ar(20, 60, 395, 60, "s")
    for x, t in [(30, "0%"), (130, "10%"), (290, "1000%")]:
        out += L(x, 54, x, 66, "s") + T(x, 82, t, "t sm")
    out += T(80, 46, r"vừa phải", "t b") + T(210, 46, r"phi mã", "t b") + T(345, 46, r"siêu lạm phát", "t b a")
    out += T(80, 104, r"dưới 10%/năm", "t sm g") + T(210, 104, r"10% → dưới 1000%", "t sm g") + T(345, 104, r"từ 1000% trở lên", "t sm g")
    return out

def fig_unemp():
    return table(30, 10, [[r"Theo tính chất", r"Theo nguồn gốc"], [r"Tự nguyện", r"Tạm thời"], [r"Không tự nguyện", r"Cơ cấu"], [r"", r"Chu kì"]], [180, 180], rh=26)

def fig_labor_market():
    return (R(8, 40, 136, 50, "s f1", 8) + T(76, 62, r"Người lao động", "t b") + T(76, 80, r"cung sức lao động", "t sm")
            + R(236, 40, 136, 50, "s f2", 8) + T(304, 62, r"Người sử dụng LĐ", "t b") + T(304, 80, r"cầu sức lao động", "t sm")
            + Ar(146, 52, 234, 52) + T(190, 44, r"sức lao động", "t sm a")
            + Ar(234, 80, 146, 80, "s") + T(190, 100, r"tiền lương, tiền công", "t sm")
            + T(190, 20, r"Thị trường lao động", "t b g"))

def fig_swot():
    out = ""
    cells = [(r"S – Điểm mạnh", r"lợi thế nội tại", "s f1"), (r"W – Điểm yếu", r"hạn chế bên trong", "s"),
             (r"O – Cơ hội", r"thuận lợi bên ngoài", "s f2"), (r"T – Thách thức", r"rủi ro bên ngoài", "s")]
    for i, (a, b, c) in enumerate(cells):
        x = 30 + (i % 2) * 170; y = 12 + (i // 2) * 62
        out += R(x, y, 160, 54, c, 8) + T(x + 80, y + 24, a, "t b") + T(x + 80, y + 43, b, "t sm")
    return out

def fig_ethics():
    return tree(r"Đạo đức kinh doanh", [(r"Trách nhiệm", r"với xã hội"), (r"Trung thực", r"không gian dối"), (r"Nguyên tắc", r"luật, hợp đồng"), (r"Tôn trọng", r"con người")], w=90, W=400, rw=170)

def fig_scale():
    out = L(190, 30, 190, 120, "s") + L(80, 40, 300, 40, "s") + P([(160, 130), (220, 130), (190, 110)], "s f1")
    out += L(80, 40, 60, 80, "s thin") + L(80, 40, 100, 80, "s thin") + P([(55, 80), (105, 80)], "s", False)
    out += L(300, 40, 280, 80, "s thin") + L(300, 40, 320, 80, "s thin") + P([(275, 80), (325, 80)], "s", False)
    out += T(80, 100, r"Quyền", "t b") + T(300, 100, r"Nghĩa vụ", "t b") + T(190, 20, r"Bình đẳng trước pháp luật", "t b a")
    out += T(80, 117, r"như nhau", "t sm") + T(300, 117, r"như nhau", "t sm")
    return out

G11 = []

G11 += [
CH(r"Giáo dục kinh tế và pháp luật 11 – Chủ đề 1. Cạnh tranh, cung, cầu trong kinh tế thị trường", [
  r"Cạnh tranh: khái niệm, nguyên nhân, vai trò; cạnh tranh không lành mạnh.",
  r"Cung, cầu: khái niệm, các nhân tố ảnh hưởng, quan hệ cung – cầu và vận dụng.",
 ], [
 U(r"Bài 1. Cạnh tranh trong nền kinh tế thị trường", [
   r"<b>Cạnh tranh</b> là sự ganh đua, đấu tranh giữa các chủ thể kinh tế (người sản xuất, người kinh doanh, người tiêu dùng) nhằm giành những điều kiện thuận lợi trong sản xuất, tiêu thụ hàng hoá, dịch vụ để thu được nhiều lợi ích nhất cho mình.",
   r"<b>Nguyên nhân dẫn đến cạnh tranh</b>: (1) sự tồn tại nhiều chủ sở hữu với tư cách là những đơn vị kinh tế độc lập, tự do sản xuất, kinh doanh, có lợi ích riêng; (2) điều kiện sản xuất (vốn, công nghệ, trình độ quản lí, lao động…) và lợi ích của mỗi chủ thể khác nhau, nên chi phí và kết quả khác nhau.",
   r"<b>Vai trò của cạnh tranh</b>: thúc đẩy cải tiến kĩ thuật, ứng dụng công nghệ, nâng cao năng suất, chất lượng; khai thác tối đa nguồn lực; người tiêu dùng có nhiều lựa chọn với giá hợp lí; nâng cao năng lực cạnh tranh của nền kinh tế khi hội nhập.",
   r"<b>Cạnh tranh không lành mạnh</b> là hành vi trái nguyên tắc thiện chí, trung thực, tập quán thương mại, gây thiệt hại cho doanh nghiệp khác hoặc người tiêu dùng: xâm phạm bí mật kinh doanh, chỉ dẫn gây nhầm lẫn, ép buộc khách hàng, gièm pha doanh nghiệp khác, khuyến mại gian dối, bán hàng đa cấp bất chính… Hậu quả: làm rối loạn thị trường, thiệt hại cho người tiêu dùng, cạn kiệt tài nguyên, ô nhiễm môi trường.",
   r"Lưu ý hay nhầm: cạnh tranh không xấu; chỉ cạnh tranh không lành mạnh mới bị pháp luật cấm. Giảm giá nhờ cải tiến công nghệ là cạnh tranh lành mạnh.",
  ], S(370, 124, fig_compete(), cap="Cạnh tranh giữa các chủ thể trên thị trường"),
  [(r"Phân biệt cạnh tranh lành mạnh – không lành mạnh", r"Hỏi: chủ thể giành lợi thế bằng nỗ lực chính đáng (công nghệ, chất lượng, dịch vụ, giá hợp lí) hay bằng thủ đoạn gian dối, gây hại cho người khác? Gian dối, gây hại ⇒ không lành mạnh.",
    [(r"Xét các hành vi: (1) công ty X đầu tư dây chuyền mới để hạ giá thành; (2) cửa hàng Y đăng tin sai sự thật rằng sản phẩm của đối thủ gây bệnh; (3) doanh nghiệp Z mua chuộc nhân viên đối thủ để lấy công thức sản xuất. Hành vi nào là cạnh tranh không lành mạnh?", [
      r"(1) Hạ giá nhờ đổi mới công nghệ ⇒ cạnh tranh lành mạnh.",
      r"(2) Cung cấp thông tin sai để gièm pha đối thủ ⇒ không lành mạnh.",
      r"(3) Xâm phạm bí mật kinh doanh ⇒ không lành mạnh.",
      r"Vậy hành vi (2) và (3) là cạnh tranh không lành mạnh, bị pháp luật nghiêm cấm."])]),
   (TH, TH_M,
    [(r"Hai quán trà sữa cạnh nhau. Quán A thuê người viết hàng loạt đánh giá một sao, bịa chuyện mất vệ sinh cho quán B trên mạng. Em nhận xét thế nào?", [
      r"Chủ thể: chủ quán A; hành vi: đưa thông tin sai lệch nhằm hạ uy tín đối thủ.",
      r"Đây là hành vi gièm pha, cạnh tranh không lành mạnh, gây thiệt hại cho quán B và đánh lừa người tiêu dùng.",
      r"Quán B có thể thu thập chứng cứ, phản ánh đến cơ quan có thẩm quyền; người tiêu dùng nên kiểm chứng thông tin trước khi tin.",
      r"Vậy quán A cần cạnh tranh bằng chất lượng, giá cả, dịch vụ thay vì thủ đoạn."])]),
  ]),
 U(r"Bài 2. Cung – cầu trong kinh tế thị trường", [
   r"<b>Cầu</b> là lượng hàng hoá, dịch vụ mà người tiêu dùng <b>muốn mua và có khả năng thanh toán</b> tương ứng với giá cả và thu nhập xác định trong một thời gian nhất định. Các nhân tố ảnh hưởng đến cầu: giá cả hàng hoá đó, thu nhập, giá các hàng hoá liên quan (thay thế, bổ sung), thị hiếu, kì vọng, quy mô dân số… Giá tăng thì lượng cầu giảm và ngược lại.",
   r"<b>Cung</b> là lượng hàng hoá, dịch vụ mà người sản xuất <b>muốn bán và có khả năng bán</b> ở các mức giá khác nhau trong một thời gian nhất định. Các nhân tố ảnh hưởng đến cung: giá cả hàng hoá đó, giá các yếu tố đầu vào, công nghệ, số lượng người bán, kì vọng, chính sách thuế, trợ cấp của Nhà nước… Giá tăng thì lượng cung tăng và ngược lại.",
   r"<b>Quan hệ cung – cầu</b>: cung – cầu tác động đến giá cả (cung lớn hơn cầu ⇒ giá giảm; cung nhỏ hơn cầu ⇒ giá tăng; cung bằng cầu ⇒ giá cân bằng); giá cả ảnh hưởng ngược lại đến cung – cầu (giá tăng ⇒ cung tăng, cầu giảm; giá giảm ⇒ cung giảm, cầu tăng).",
   r"<b>Vận dụng</b>: Nhà nước dùng quan hệ cung – cầu để điều tiết, bình ổn giá (dự trữ, nhập khẩu, giảm thuế…); doanh nghiệp quyết định mở rộng hay thu hẹp sản xuất; người tiêu dùng lựa chọn thời điểm mua, hàng thay thế hợp lí.",
   r"Lưu ý hay nhầm: \"muốn mua\" nhưng không có tiền thì không tính là cầu. Giá thay đổi làm <i>lượng cầu</i> thay đổi (trượt dọc đường cầu); thu nhập, thị hiếu thay đổi làm <i>đường cầu dịch chuyển</i>.",
  ], S(360, 200, fig_supply_demand(), cap="Đường cầu D, đường cung S và điểm cân bằng E"),
  [(r"Phân tích nhân tố làm thay đổi cung, cầu và giá", r"Xác định nhân tố tác động vào cung hay cầu, tăng hay giảm; rồi suy ra xu hướng của giá theo quan hệ cung – cầu.",
    [(r"Mùa hè nắng nóng kéo dài, nhu cầu mua điều hoà tăng mạnh trong khi các nhà máy chưa kịp tăng sản lượng. Giá điều hoà thay đổi thế nào? Doanh nghiệp nên làm gì?", [
      r"Nắng nóng (thời tiết, thị hiếu) làm cầu điều hoà tăng; cung tạm thời chưa đổi.",
      r"Cầu lớn hơn cung ⇒ giá điều hoà có xu hướng tăng.",
      r"Doanh nghiệp nên tăng sản lượng, nhập thêm hàng để đáp ứng nhu cầu, nhưng tính toán để tránh tồn kho khi hết mùa.",
      r"Vậy giá điều hoà tăng; người sản xuất mở rộng cung theo tín hiệu thị trường."]),
     (r"Giá thịt lợn tăng cao, nhiều gia đình chuyển sang mua thịt gà, cá. Giải thích hiện tượng này.", [
      r"Thịt gà, cá là hàng hoá thay thế cho thịt lợn.",
      r"Giá thịt lợn tăng ⇒ lượng cầu thịt lợn giảm, cầu hàng thay thế (gà, cá) tăng.",
      r"Vậy người tiêu dùng đã vận dụng quan hệ cung – cầu, lựa chọn hàng thay thế để tiết kiệm chi tiêu."])]),
  ]),
 ]),
CH(r"Chủ đề 2. Lạm phát, thất nghiệp", [
  r"Lạm phát: khái niệm, các loại theo mức độ, nguyên nhân, hậu quả, kiểm soát.",
  r"Thất nghiệp: khái niệm, các loại, nguyên nhân, hậu quả, kiểm soát.",
 ], [
 U(r"Bài 3. Lạm phát", [
   r"<b>Lạm phát</b> là sự tăng lên của mức giá chung của hầu hết hàng hoá, dịch vụ trong nền kinh tế một cách liên tục trong một thời gian nhất định. Khi lạm phát, sức mua của đồng tiền giảm. Lưu ý: giá một vài mặt hàng tăng (như rau tăng giá do bão) chưa phải là lạm phát.",
   r"<b>Đo lường</b>: thường dùng chỉ số giá tiêu dùng (CPI). Tỉ lệ lạm phát năm $t$: $\pi = \dfrac{CPI_t - CPI_{t-1}}{CPI_{t-1}} \times 100\%$.",
   r"<b>Các loại lạm phát theo mức độ</b>: lạm phát vừa phải (dưới 10%/năm, giá tăng chậm, có thể dự đoán, kinh tế ổn định); lạm phát phi mã (từ 10% đến dưới 1000%/năm, đồng tiền mất giá nhanh, người dân tích trữ hàng hoá, vàng, ngoại tệ); siêu lạm phát (từ 1000%/năm trở lên, nền kinh tế rối loạn nghiêm trọng).",
   r"<b>Nguyên nhân</b>: <i>lạm phát do cầu kéo</i> – tổng cầu tăng vượt khả năng cung ứng; <i>lạm phát do chi phí đẩy</i> – chi phí sản xuất (nguyên liệu, xăng dầu, tiền lương…) tăng đẩy giá lên; ngoài ra do lượng tiền phát hành quá mức cần thiết.",
   r"<b>Hậu quả</b>: thu nhập thực tế giảm, đời sống người lao động khó khăn; phân hoá giàu nghèo; sản xuất, đầu tư khó khăn do giá cả biến động. <b>Kiểm soát</b>: Nhà nước dùng chính sách tiền tệ (thắt chặt cung tiền, tăng lãi suất), chính sách tài khoá (cắt giảm chi tiêu công…), bình ổn giá. Công dân, doanh nghiệp: chi tiêu hợp lí, tiết kiệm, không đầu cơ, tích trữ.",
  ], S(400, 176, fig_cpi(), cap="CPI tăng liên tục qua các năm (số liệu giả định)"),
  [(r"Tính tỉ lệ lạm phát", r"Áp dụng $\pi = \dfrac{CPI_t - CPI_{t-1}}{CPI_{t-1}} \times 100\%$; so với các ngưỡng 10% và 1000% để xếp loại.",
    [(r"CPI giả định của một nước: năm 2 là 107,2; năm 3 là 111,5. Tính tỉ lệ lạm phát năm 3 và cho biết đây là loại lạm phát nào.", [
      r"$\pi = \dfrac{111{,}5 - 107{,}2}{107{,}2} \times 100\% = \dfrac{4{,}3}{107{,}2} \times 100\% \approx 4{,}0\%$.",
      r"4,0% dưới 10%/năm ⇒ lạm phát vừa phải.",
      r"Vậy tỉ lệ lạm phát năm 3 khoảng 4,0% – lạm phát vừa phải (số liệu giả định)."]),
     (r"Năm qua giá xăng dầu thế giới tăng mạnh, chi phí vận chuyển và sản xuất tăng, giá nhiều mặt hàng tăng theo. Đây là lạm phát do nguyên nhân nào?", [
      r"Giá tăng xuất phát từ chi phí đầu vào (xăng dầu, vận chuyển) tăng.",
      r"Người sản xuất buộc phải nâng giá bán để bù chi phí.",
      r"Vậy đây là lạm phát do chi phí đẩy."])]),
   (r"Nhận diện mức độ lạm phát", r"Dựa vào tỉ lệ lạm phát hằng năm: dưới 10% – vừa phải; 10% đến dưới 1000% – phi mã; từ 1000% trở lên – siêu lạm phát.",
    [(r"Ba quốc gia giả định có tỉ lệ lạm phát năm qua: A – 3%, B – 45%, C – 2500%. Xếp loại và nêu biểu hiện ở nước C.", [
      r"A: 3% ⇒ vừa phải; B: 45% ⇒ phi mã; C: 2500% ⇒ siêu lạm phát.",
      r"Ở C, tiền mất giá từng ngày, người dân tìm cách đổi tiền sang hàng hoá, vàng, ngoại tệ; sản xuất đình trệ.",
      r"Vậy A vừa phải, B phi mã, C siêu lạm phát."])]),
  ]),
 U(r"Bài 4. Thất nghiệp", [
   r"<b>Thất nghiệp</b> là tình trạng người lao động mong muốn có việc làm nhưng chưa tìm được việc làm. Người thất nghiệp phải thuộc lực lượng lao động: trong độ tuổi lao động, có khả năng lao động, có nhu cầu làm việc. Học sinh đang đi học, người nghỉ hưu không phải người thất nghiệp.",
   r"<b>Tỉ lệ thất nghiệp</b> $= \dfrac{\text{số người thất nghiệp}}{\text{lực lượng lao động}} \times 100\%$.",
   r"<b>Các loại thất nghiệp</b>: theo tính chất – <i>tự nguyện</i> (không muốn làm với mức lương hiện tại, chủ động nghỉ để tìm việc tốt hơn) và <i>không tự nguyện</i> (muốn làm, chấp nhận mức lương nhưng không tìm được việc); theo nguồn gốc – <i>tạm thời</i> (đang chuyển việc, mới tốt nghiệp đang tìm việc), <i>cơ cấu</i> (do thay đổi cơ cấu kinh tế, công nghệ khiến kĩ năng không còn phù hợp), <i>chu kì</i> (do kinh tế suy thoái).",
   r"<b>Nguyên nhân</b>: chủ quan – thiếu kĩ năng, trình độ, chưa phù hợp yêu cầu, vi phạm kỉ luật bị sa thải, tự ý nghỉ việc; khách quan – suy thoái kinh tế, mất cân đối cung – cầu lao động, thay đổi công nghệ.",
   r"<b>Hậu quả</b>: người thất nghiệp mất thu nhập, đời sống khó khăn, có thể nảy sinh tệ nạn xã hội; lãng phí nguồn lực, kinh tế tăng trưởng chậm. <b>Kiểm soát</b>: Nhà nước phát triển kinh tế tạo việc làm, hỗ trợ đào tạo nghề, bảo hiểm thất nghiệp, kết nối cung – cầu lao động; cá nhân chủ động học tập, nâng cao kĩ năng.",
  ], S(420, 120, fig_unemp(), cap="Phân loại thất nghiệp theo tính chất và theo nguồn gốc"),
  [(r"Tính tỉ lệ thất nghiệp", r"Xác định đúng lực lượng lao động (người có việc + người thất nghiệp), rồi chia số người thất nghiệp cho lực lượng lao động.",
    [(r"Một địa phương giả định có 50 000 người có việc làm và 2 000 người thất nghiệp; ngoài ra 8 000 học sinh, sinh viên đang đi học. Tính tỉ lệ thất nghiệp.", [
      r"Học sinh, sinh viên đang đi học không thuộc lực lượng lao động.",
      r"Lực lượng lao động = 50 000 + 2 000 = 52 000 (người).",
      r"Tỉ lệ thất nghiệp $= \dfrac{2\,000}{52\,000} \times 100\% \approx 3{,}8\%$.",
      r"Vậy tỉ lệ thất nghiệp khoảng 3,8% (số liệu giả định)."])]),
   (r"Xác định loại thất nghiệp", r"Hỏi: người đó muốn làm việc không (tự nguyện/không tự nguyện)? Thất nghiệp do đang chuyển việc (tạm thời), do kĩ năng không còn phù hợp cơ cấu mới (cơ cấu), hay do kinh tế suy thoái (chu kì)?",
    [(r"(1) Chị H nghỉ việc để tìm công việc lương cao hơn; (2) anh T làm thu ngân, mất việc vì siêu thị lắp quầy tự thanh toán; (3) nhiều công nhân mất việc khi kinh tế suy thoái, đơn hàng giảm.", [
      r"(1) Chủ động nghỉ để tìm việc tốt hơn ⇒ thất nghiệp tự nguyện (tạm thời).",
      r"(2) Công nghệ thay đổi, kĩ năng không còn phù hợp ⇒ thất nghiệp cơ cấu.",
      r"(3) Do suy thoái kinh tế ⇒ thất nghiệp chu kì.",
      r"Vậy (1) tự nguyện – tạm thời, (2) cơ cấu, (3) chu kì."])]),
  ]),
 ]),
CH(r"Chủ đề 3. Thị trường lao động và việc làm", [
  r"Lao động, việc làm; thị trường lao động và thị trường việc làm, mối quan hệ.",
  r"Xu hướng tuyển dụng; lựa chọn nghề nghiệp phù hợp.",
 ], [
 U(r"Bài 5. Thị trường lao động và việc làm", [
   r"<b>Lao động</b> là hoạt động có mục đích, có ý thức của con người nhằm tạo ra sản phẩm phục vụ nhu cầu đời sống. <b>Việc làm</b> là hoạt động lao động tạo ra thu nhập mà không bị pháp luật cấm.",
   r"<b>Thị trường lao động</b> là nơi diễn ra sự thoả thuận, trao đổi, mua bán sức lao động giữa người lao động (bên cung) và người sử dụng lao động (bên cầu), thông qua tiền lương, tiền công và các điều kiện làm việc. <b>Thị trường việc làm</b> là nơi gặp gỡ giữa người cần tìm việc và nơi tuyển dụng, thông qua trung tâm dịch vụ việc làm, hội chợ việc làm, trang tuyển dụng trực tuyến…",
   r"<b>Mối quan hệ</b>: thị trường lao động và thị trường việc làm gắn bó chặt chẽ; cung – cầu lao động được kết nối qua thị trường việc làm. Khi cung lao động lớn hơn cầu ⇒ khó tìm việc, có thể thất nghiệp tăng; cầu lớn hơn cung ⇒ doanh nghiệp thiếu lao động, tiền lương có xu hướng tăng.",
   r"<b>Xu hướng tuyển dụng hiện nay</b>: tăng nhu cầu lao động có chuyên môn, kĩ năng số, ngoại ngữ, kĩ năng mềm; lao động trong ngành dịch vụ tăng, nông nghiệp giảm; tăng việc làm tự do, làm việc từ xa; lao động phải thích ứng với tự động hoá, trí tuệ nhân tạo.",
   r"<b>Lựa chọn nghề nghiệp</b>: kết hợp sở thích, năng lực, điều kiện bản thân với nhu cầu của thị trường lao động; tìm hiểu thông tin nghề, chủ động rèn luyện kĩ năng từ khi còn là học sinh.",
  ], S(380, 112, fig_labor_market(), cap="Quan hệ trao đổi trên thị trường lao động (LĐ: lao động)"),
  [(r"Phân tích cung – cầu lao động và định hướng nghề", r"Xác định ngành có cầu lao động tăng hay giảm, cung lao động đáp ứng đến đâu; đối chiếu với năng lực, sở thích bản thân để chọn hướng học tập.",
    [(r"Một tỉnh có nhiều khu công nghiệp điện tử mới, thiếu kĩ thuật viên; trong khi nhiều cử nhân một số ngành kinh tế ra trường khó tìm việc. Em rút ra điều gì?", [
      r"Ngành điện tử: cầu lao động kĩ thuật lớn hơn cung ⇒ cơ hội việc làm cao.",
      r"Một số ngành khác: cung lớn hơn cầu ⇒ cạnh tranh việc làm gay gắt.",
      r"Học sinh nên tìm hiểu nhu cầu thị trường lao động, cân nhắc học nghề kĩ thuật nếu phù hợp năng lực, sở thích.",
      r"Vậy lựa chọn nghề cần kết hợp năng lực bản thân với nhu cầu của thị trường lao động."]),
     (r"Bạn N muốn chọn nghề chỉ vì \"nghề đó đang hot\", dù không có năng khiếu. Em góp ý thế nào?", [
      r"Nghề \"hot\" có cầu lớn nhưng cũng thu hút nhiều người theo học, cạnh tranh cao.",
      r"Không phù hợp năng lực, sở thích thì khó gắn bó, khó thành công.",
      r"Vậy N nên đánh giá bản thân, tìm hiểu kĩ thông tin nghề rồi mới quyết định."])]),
  ]),
 ]),
]

G11 += [
CH(r"Chủ đề 4. Ý tưởng, cơ hội kinh doanh và các năng lực cần thiết của người kinh doanh", [
  r"Ý tưởng kinh doanh, nguồn tạo ý tưởng; cơ hội kinh doanh và cách đánh giá.",
  r"Các năng lực cần thiết của người kinh doanh.",
 ], [
 U(r"Bài 6. Ý tưởng, cơ hội kinh doanh và các năng lực cần thiết của người kinh doanh", [
   r"<b>Ý tưởng kinh doanh</b> là những suy nghĩ, ý định sáng tạo về sản phẩm, dịch vụ, cách làm có thể đem lại lợi nhuận. Ý tưởng tốt cần có tính <i>mới mẻ, độc đáo</i>, <i>khả thi</i> (phù hợp nguồn lực), có <i>lợi thế cạnh tranh</i> và mang lại <i>lợi nhuận</i>, giá trị cho xã hội.",
   r"<b>Nguồn tạo ý tưởng kinh doanh</b>: từ <i>lợi thế nội tại</i> (đam mê, hiểu biết, kĩ năng, kinh nghiệm, vốn, mối quan hệ…) và từ <i>cơ hội bên ngoài</i> (nhu cầu thị trường chưa được đáp ứng, chính sách hỗ trợ của Nhà nước, sự phát triển của công nghệ, vị trí địa lí, nguồn nguyên liệu sẵn có…).",
   r"<b>Cơ hội kinh doanh</b> là những điều kiện, hoàn cảnh thuận lợi để thực hiện được mục tiêu kinh doanh. Một cơ hội tốt cần: có tính hấp dẫn (nhu cầu thực sự), tính ổn định, đúng thời điểm, và phù hợp với năng lực của người kinh doanh. Có thể dùng mô hình SWOT (điểm mạnh, điểm yếu, cơ hội, thách thức) để đánh giá.",
   r"<b>Năng lực cần thiết của người kinh doanh</b>: năng lực định hướng chiến lược; năng lực nắm bắt cơ hội; năng lực phân tích và sáng tạo; năng lực tổ chức, lãnh đạo; năng lực thiết lập quan hệ (hợp tác, giao tiếp); năng lực chuyên môn, nghiệp vụ; năng lực học tập suốt đời, chịu được rủi ro.",
   r"Học sinh có thể rèn luyện từ bây giờ: quan sát nhu cầu xung quanh, tập lập kế hoạch nhỏ (bán đồ handmade, hội chợ trường), học quản lí tài chính cá nhân, kĩ năng giao tiếp, làm việc nhóm.",
  ], S(380, 132, fig_swot(), cap="Mô hình SWOT đánh giá cơ hội kinh doanh"),
  [(r"Đánh giá ý tưởng, cơ hội kinh doanh", r"Liệt kê điểm mạnh, điểm yếu (bên trong) và cơ hội, thách thức (bên ngoài); kiểm tra tính mới, khả thi, lợi nhuận; kết luận có nên thực hiện, cần chuẩn bị gì.",
    [(r"Bạn M ở vùng trồng nhiều xoài, biết làm bánh và bán hàng trực tuyến. M có ý tưởng làm xoài sấy dẻo đóng gói bán qua mạng. Hãy phân tích bằng SWOT.", [
      r"Điểm mạnh: nguồn nguyên liệu sẵn, có kĩ năng chế biến và bán hàng trực tuyến.",
      r"Điểm yếu: vốn ít, chưa có thương hiệu, chưa có giấy chứng nhận an toàn thực phẩm.",
      r"Cơ hội: nhu cầu đồ ăn vặt tốt cho sức khoẻ tăng, thương mại điện tử phát triển.",
      r"Thách thức: nhiều đối thủ, xoài theo mùa, yêu cầu cao về bảo quản.",
      r"Vậy ý tưởng khả thi nếu M bắt đầu quy mô nhỏ, đảm bảo an toàn thực phẩm và xây dựng thương hiệu."])]),
   (r"Nhận diện năng lực của người kinh doanh", r"Đối chiếu hành động trong tình huống với từng nhóm năng lực: chiến lược, nắm bắt cơ hội, phân tích – sáng tạo, tổ chức – lãnh đạo, thiết lập quan hệ, chuyên môn.",
    [(r"Chị K nhận thấy nhiều người cao tuổi trong khu phố cần người đi chợ hộ, liền lập nhóm giao hàng, phân công từng người theo khu vực, đồng thời hợp tác với các sạp chợ quen. Chị K thể hiện những năng lực nào?", [
      r"Nhận ra nhu cầu chưa được đáp ứng ⇒ năng lực nắm bắt cơ hội.",
      r"Lập nhóm, phân công khu vực ⇒ năng lực tổ chức, lãnh đạo.",
      r"Hợp tác với các sạp chợ ⇒ năng lực thiết lập quan hệ.",
      r"Vậy chị K có năng lực nắm bắt cơ hội, tổ chức – lãnh đạo và thiết lập quan hệ."])]),
  ]),
 ]),
CH(r"Chủ đề 5. Đạo đức kinh doanh", [
  r"Khái niệm, vai trò, biểu hiện của đạo đức kinh doanh.",
  r"Phê phán hành vi vi phạm đạo đức kinh doanh.",
 ], [
 U(r"Bài 7. Đạo đức kinh doanh", [
   r"<b>Đạo đức kinh doanh</b> là tập hợp các nguyên tắc, chuẩn mực có tác dụng điều chỉnh, đánh giá, hướng dẫn và kiểm soát hành vi của các chủ thể kinh doanh, được xã hội thừa nhận.",
   r"<b>Biểu hiện</b>: <i>trách nhiệm</i> (với người tiêu dùng, người lao động, xã hội, môi trường); <i>trung thực</i> (thông tin đúng về sản phẩm, không gian lận, lừa dối); <i>nguyên tắc</i> (tuân thủ pháp luật, giữ chữ tín, thực hiện đúng hợp đồng); <i>tôn trọng con người</i> (tôn trọng khách hàng, đối tác, người lao động); gắn lợi ích của doanh nghiệp với lợi ích của khách hàng và xã hội.",
   r"<b>Vai trò</b>: điều chỉnh hành vi của chủ thể kinh doanh; góp phần nâng cao chất lượng sản phẩm, dịch vụ; tạo niềm tin, uy tín, thương hiệu, sự hài lòng của khách hàng; xây dựng môi trường kinh doanh lành mạnh, góp phần phát triển bền vững.",
   r"<b>Hành vi vi phạm</b>: sản xuất, buôn bán hàng giả, hàng kém chất lượng; quảng cáo sai sự thật; gian lận cân đo; trốn thuế; xả thải gây ô nhiễm; nợ lương, không đóng bảo hiểm cho người lao động… Những hành vi này vừa trái đạo đức, nhiều trường hợp còn vi phạm pháp luật.",
   r"Học sinh cần rèn luyện tính trung thực, trách nhiệm, chữ tín trong học tập và các hoạt động trải nghiệm kinh doanh; phê phán hành vi gian dối.",
  ], S(400, 128, fig_ethics(), cap="Các biểu hiện cơ bản của đạo đức kinh doanh"),
  [(r"Đánh giá hành vi theo chuẩn mực đạo đức kinh doanh", r"Đối chiếu hành vi với các biểu hiện: trách nhiệm, trung thực, nguyên tắc, tôn trọng con người. Chỉ ra chuẩn mực bị vi phạm và hậu quả; đề xuất cách làm đúng.",
    [(r"Một cơ sở sản xuất nước mắm pha thêm hoá chất tạo màu, tạo mùi, ghi nhãn \"nước mắm truyền thống nguyên chất\". Em nhận xét thế nào?", [
      r"Ghi nhãn sai sự thật ⇒ vi phạm tính trung thực.",
      r"Dùng hoá chất có thể gây hại sức khoẻ ⇒ thiếu trách nhiệm với người tiêu dùng.",
      r"Hậu quả: mất uy tín, có thể bị xử phạt theo pháp luật về an toàn thực phẩm, bảo vệ người tiêu dùng.",
      r"Vậy hành vi vi phạm nghiêm trọng đạo đức kinh doanh; người tiêu dùng nên phản ánh tới cơ quan chức năng."]),
     (r"Công ty X chủ động thu hồi lô sản phẩm bị lỗi, đổi mới miễn phí cho khách và xin lỗi công khai. Việc làm này thể hiện điều gì?", [
      r"Công ty chịu trách nhiệm về sản phẩm, trung thực với khách hàng.",
      r"Trước mắt tốn chi phí nhưng giữ được niềm tin, uy tín lâu dài.",
      r"Vậy đây là biểu hiện của đạo đức kinh doanh: trách nhiệm và trung thực."])]),
  ]),
 ]),
CH(r"Chủ đề 6. Văn hoá tiêu dùng", [
  r"Khái niệm, vai trò của văn hoá tiêu dùng; đặc điểm văn hoá tiêu dùng của người Việt Nam.",
  r"Người tiêu dùng thông minh, có văn hoá.",
 ], [
 U(r"Bài 8. Văn hoá tiêu dùng", [
   r"<b>Tiêu dùng</b> là hoạt động sử dụng hàng hoá, dịch vụ nhằm thoả mãn nhu cầu sản xuất và đời sống. <b>Văn hoá tiêu dùng</b> là một bộ phận của văn hoá dân tộc, thể hiện qua các giá trị, chuẩn mực, thói quen, phong tục trong hoạt động tiêu dùng của con người.",
   r"<b>Vai trò</b>: đối với sản xuất – định hướng, thúc đẩy doanh nghiệp sản xuất hàng hoá phù hợp nhu cầu, thị hiếu, có trách nhiệm; đối với người tiêu dùng – giúp lựa chọn tiêu dùng hợp lí, bảo vệ sức khoẻ, tiết kiệm; đối với văn hoá – góp phần giữ gìn, phát huy bản sắc dân tộc.",
   r"<b>Đặc điểm văn hoá tiêu dùng của người Việt Nam</b>: tiết kiệm, chuộng hàng bền, tốt, giá hợp lí; trọng tình cảm, quan tâm đến gia đình, cộng đồng; ưa chuộng sản phẩm truyền thống, đặc sản vùng miền, theo mùa vụ; ngày càng quan tâm đến chất lượng, thương hiệu, sản phẩm xanh, an toàn; mua sắm trực tuyến phát triển nhanh; hưởng ứng \"Người Việt Nam ưu tiên dùng hàng Việt Nam\".",
   r"<b>Người tiêu dùng có văn hoá</b>: tiêu dùng theo nhu cầu thực, có kế hoạch, không chạy theo đám đông, không lãng phí; ưu tiên sản phẩm có nguồn gốc rõ ràng, thân thiện môi trường; tẩy chay hàng giả, hàng nhái, sản phẩm có hại; biết bảo vệ quyền lợi của mình (giữ hoá đơn, khiếu nại khi bị xâm phạm).",
   r"Doanh nghiệp cần nắm bắt văn hoá tiêu dùng để thiết kế sản phẩm, quảng cáo phù hợp; Nhà nước khuyến khích tiêu dùng bền vững, xử lí hàng giả, hàng kém chất lượng.",
  ], S(400, 112, rows([(r"Nhu cầu thật?", r"cần hay chỉ thích"), (r"Nguồn gốc, chất lượng?", r"nhãn, hạn dùng, chứng nhận"), (r"Giá, môi trường?", r"hợp túi tiền, ít rác thải")], x=20, y=8, w=360, h=26, gap=8), cap="Ba câu hỏi của người tiêu dùng thông minh trước khi mua"),
  [(r"Đánh giá hành vi tiêu dùng", r"Xét hành vi có xuất phát từ nhu cầu thực, phù hợp khả năng tài chính, an toàn, thân thiện môi trường, tôn trọng thuần phong mĩ tục không. Từ đó đánh giá có văn hoá hay không và góp ý.",
    [(r"Bạn P thấy người nổi tiếng quảng cáo đôi giày mới nên vay tiền bạn bè để mua dù đã có hai đôi còn tốt. Em nhận xét và góp ý gì?", [
      r"Hành vi xuất phát từ việc chạy theo trào lưu, không phải nhu cầu thực.",
      r"Vay tiền để mua sắm vượt khả năng tài chính ⇒ tiêu dùng thiếu hợp lí, lãng phí.",
      r"Góp ý: lập kế hoạch chi tiêu, phân biệt \"cần\" và \"muốn\", tỉnh táo trước quảng cáo.",
      r"Vậy hành vi của P chưa thể hiện văn hoá tiêu dùng; P cần tiêu dùng có kế hoạch."]),
     (r"Gia đình em chuyển sang dùng túi vải, bình nước cá nhân, ưu tiên mua rau ở cơ sở có chứng nhận an toàn. Em đánh giá thế nào?", [
      r"Giảm rác thải nhựa ⇒ thân thiện môi trường.",
      r"Chọn sản phẩm có nguồn gốc rõ ràng ⇒ bảo vệ sức khoẻ.",
      r"Vậy đây là biểu hiện của văn hoá tiêu dùng xanh, thông minh, nên lan toả."])]),
  ]),
 ]),
]

G11 += [
CH(r"Chủ đề 7. Quyền bình đẳng của công dân", [
  r"Bình đẳng về quyền, nghĩa vụ và trách nhiệm pháp lí.",
  r"Bình đẳng giới trong các lĩnh vực; bình đẳng giữa các dân tộc, tôn giáo.",
 ], [
 U(r"Bài 9. Quyền bình đẳng của công dân trước pháp luật", [
   r"Hiến pháp năm 2013 khẳng định: mọi người đều bình đẳng trước pháp luật; không ai bị phân biệt đối xử trong đời sống chính trị, dân sự, kinh tế, văn hoá, xã hội.",
   r"<b>Bình đẳng về quyền và nghĩa vụ</b>: mọi công dân, không phân biệt dân tộc, giới tính, tôn giáo, thành phần, địa vị xã hội, đều được hưởng quyền và phải thực hiện nghĩa vụ theo quy định của pháp luật. Quyền của công dân không tách rời nghĩa vụ. Ví dụ: đủ 18 tuổi, mọi công dân đều có quyền bầu cử; mọi công dân có thu nhập chịu thuế đều phải nộp thuế.",
   r"<b>Bình đẳng về trách nhiệm pháp lí</b>: bất kì công dân nào vi phạm pháp luật đều phải chịu trách nhiệm về hành vi vi phạm của mình và bị xử lí theo quy định của pháp luật, không phân biệt người đó giữ chức vụ gì. Mức xử lí căn cứ vào tính chất, mức độ vi phạm, độ tuổi, lỗi… nên có thể khác nhau giữa các trường hợp — điều đó không trái nguyên tắc bình đẳng.",
   r"<b>Ý nghĩa</b>: là cơ sở để công dân thực hiện quyền, nghĩa vụ; góp phần xây dựng xã hội dân chủ, công bằng. Nhà nước bảo đảm bằng Hiến pháp, pháp luật và các điều kiện vật chất, tinh thần. Hành vi phân biệt đối xử, lợi dụng chức quyền để trốn tránh trách nhiệm là vi phạm pháp luật.",
   r"Lưu ý hay nhầm: bình đẳng không có nghĩa là mọi người được hưởng như nhau tuyệt đối; pháp luật có chính sách ưu tiên cho người yếu thế (trẻ em, người khuyết tật, đồng bào vùng khó khăn) để bảo đảm bình đẳng thực chất.",
  ], S(380, 140, fig_scale(), cap="Mọi công dân bình đẳng về quyền, nghĩa vụ và trách nhiệm pháp lí"),
  [(TH, TH_M,
    [(r"Ông A là giám đốc một công ty, lái xe ô tô vượt đèn đỏ. Khi bị cảnh sát giao thông dừng xe, ông yêu cầu bỏ qua vì mình \"có chức vụ\". Em nhận xét thế nào?", [
      r"Chủ thể: ông A; hành vi: vi phạm quy tắc giao thông, đòi được miễn xử lí.",
      r"Theo nguyên tắc bình đẳng về trách nhiệm pháp lí, mọi người vi phạm đều bị xử lí, không phân biệt chức vụ.",
      r"Cảnh sát giao thông phải lập biên bản xử phạt theo quy định; ông A cần chấp hành.",
      r"Vậy yêu cầu của ông A là sai, trái nguyên tắc công dân bình đẳng trước pháp luật."]),
     (r"Hai bạn H (15 tuổi) và K (20 tuổi) cùng tham gia một vụ trộm cắp nhưng bị áp dụng mức xử lí khác nhau. Như vậy có vi phạm quyền bình đẳng không?", [
      r"Pháp luật quy định trách nhiệm pháp lí căn cứ vào độ tuổi, tính chất, mức độ vi phạm, vai trò của mỗi người.",
      r"Người chưa thành niên được áp dụng chính sách xử lí riêng, nhằm giáo dục là chủ yếu.",
      r"Vậy mức xử lí khác nhau là phù hợp pháp luật, không vi phạm quyền bình đẳng."])]),
  ]),
 U(r"Bài 10. Bình đẳng giới trong các lĩnh vực", [
   r"<b>Bình đẳng giới</b> là việc nam, nữ có vị trí, vai trò ngang nhau, được tạo điều kiện và cơ hội phát huy năng lực của mình cho sự phát triển của cộng đồng, gia đình và thụ hưởng như nhau về thành quả của sự phát triển đó. Hiến pháp năm 2013 quy định: công dân nam, nữ bình đẳng về mọi mặt; Nhà nước có chính sách bảo đảm quyền và cơ hội bình đẳng giới; nghiêm cấm phân biệt đối xử về giới.",
   r"<b>Lĩnh vực chính trị</b>: nam, nữ bình đẳng trong tham gia quản lí nhà nước, bầu cử, ứng cử, đề bạt, bổ nhiệm. <b>Kinh tế</b>: bình đẳng trong thành lập doanh nghiệp, tiếp cận vốn, thị trường. <b>Lao động</b>: bình đẳng về tuyển dụng, tiền lương, điều kiện làm việc, cơ hội thăng tiến.",
   r"<b>Giáo dục và đào tạo</b>: bình đẳng về độ tuổi đi học, lựa chọn ngành nghề, tiếp cận chính sách học bổng. <b>Gia đình</b>: vợ, chồng bình đẳng trong quan hệ dân sự, sở hữu tài sản chung, quyết định nguồn lực trong gia đình, nuôi dạy con, chia sẻ việc nhà; con trai, con gái được đối xử như nhau.",
   r"<b>Biện pháp thúc đẩy bình đẳng giới</b>: pháp luật có thể quy định chính sách ưu tiên cho nữ (ví dụ tỉ lệ nữ đại biểu, bảo vệ lao động nữ mang thai, nuôi con nhỏ) — đây không bị coi là phân biệt đối xử về giới.",
   r"<b>Hành vi vi phạm</b>: không tuyển dụng vì lí do giới tính, trả lương khác nhau cho cùng công việc, ép con gái nghỉ học, bạo lực gia đình, lựa chọn giới tính thai nhi… Công dân cần thực hiện và phê phán các hành vi vi phạm bình đẳng giới.",
  ], S(400, 160, table(20, 8, [[r"Lĩnh vực", r"Biểu hiện bình đẳng giới"], [r"Chính trị", r"bầu cử, ứng cử, quản lí nhà nước"], [r"Kinh tế", r"thành lập doanh nghiệp, vay vốn"], [r"Lao động", r"tuyển dụng, tiền lương, thăng tiến"], [r"Giáo dục", r"học tập, chọn ngành nghề"], [r"Gia đình", r"tài sản, nuôi dạy con, việc nhà"]], [110, 250], rh=24), cap="Bình đẳng giới trong các lĩnh vực của đời sống"),
  [(r"Nhận diện hành vi vi phạm bình đẳng giới", r"Xác định lĩnh vực (chính trị, kinh tế, lao động, giáo dục, gia đình); xem có sự phân biệt đối xử chỉ vì giới tính không; phân biệt với chính sách ưu tiên hợp pháp.",
    [(r"Công ty Q đăng tin tuyển kế toán \"chỉ nhận nam\", dù công việc không đòi hỏi đặc thù về giới; ở nơi khác, một trường dành suất học bổng ưu tiên cho nữ sinh vùng khó khăn học ngành kĩ thuật. Đánh giá hai trường hợp.", [
      r"Công ty Q: từ chối ứng viên nữ chỉ vì giới tính ⇒ vi phạm bình đẳng giới trong lao động.",
      r"Học bổng cho nữ sinh vùng khó khăn là biện pháp thúc đẩy bình đẳng giới, không phải phân biệt đối xử.",
      r"Vậy công ty Q vi phạm, còn chính sách học bổng là hợp pháp, đáng khuyến khích."]),
     (r"Bố mẹ T cho anh trai T đi học đại học nhưng bắt T nghỉ học ở nhà phụ việc vì \"con gái học nhiều làm gì\". Em khuyên T thế nào?", [
      r"Hành vi vi phạm bình đẳng giới trong giáo dục và gia đình.",
      r"T có thể bày tỏ nguyện vọng, nhờ thầy cô, họ hàng, chính quyền địa phương giải thích cho bố mẹ.",
      r"Vậy con trai, con gái đều có quyền học tập như nhau, T nên bảo vệ quyền của mình bằng cách phù hợp."])]),
  ]),
 U(r"Bài 11. Bình đẳng giữa các dân tộc, tôn giáo", [
   r"<b>Bình đẳng giữa các dân tộc</b>: các dân tộc trong cộng đồng dân tộc Việt Nam, dù đa số hay thiểu số, trình độ phát triển cao hay thấp, đều được Nhà nước và pháp luật tôn trọng, bảo vệ, tạo điều kiện phát triển. Hiến pháp năm 2013 quy định các dân tộc bình đẳng, đoàn kết, tôn trọng và giúp nhau cùng phát triển; nghiêm cấm mọi hành vi kì thị, chia rẽ dân tộc.",
   r"<b>Nội dung</b>: <i>chính trị</i> – các dân tộc đều có quyền tham gia quản lí nhà nước và xã hội, bầu cử, ứng cử; <i>kinh tế</i> – Nhà nước có chính sách phát triển kinh tế, ưu tiên đầu tư cho vùng đồng bào dân tộc thiểu số; <i>văn hoá, giáo dục</i> – có quyền dùng tiếng nói, chữ viết, giữ gìn bản sắc, phát huy phong tục, truyền thống tốt đẹp; được bình đẳng trong hưởng thụ giáo dục (có trường dân tộc nội trú, chính sách cử tuyển…).",
   r"<b>Bình đẳng giữa các tôn giáo</b>: các tôn giáo được Nhà nước công nhận đều bình đẳng trước pháp luật, có quyền hoạt động trong khuôn khổ pháp luật; các cơ sở tôn giáo hợp pháp được pháp luật bảo hộ. Người có hoặc không có tín ngưỡng, tôn giáo, người theo các tôn giáo khác nhau phải tôn trọng lẫn nhau.",
   r"<b>Ý nghĩa</b>: là cơ sở của khối đại đoàn kết toàn dân tộc, góp phần ổn định chính trị, phát triển đất nước. <b>Vi phạm</b>: kì thị, miệt thị dân tộc khác; lợi dụng tôn giáo để chia rẽ, gây rối; phân biệt đối xử vì lí do tôn giáo.",
  ], S(400, 128, tree(r"Bình đẳng dân tộc", [(r"Chính trị", r"quản lí, bầu cử"), (r"Kinh tế", r"ưu tiên đầu tư"), (r"Văn hoá", r"tiếng nói, chữ viết"), (r"Giáo dục", r"nội trú, cử tuyển")], w=90, W=400, rw=160), cap="Nội dung bình đẳng giữa các dân tộc"),
  [(TH, TH_M,
    [(r"Trong lớp, một số bạn chế giễu cách nói tiếng Kinh chưa sõi của bạn Y – người dân tộc thiểu số mới chuyển đến. Em sẽ làm gì?", [
      r"Hành vi chế giễu là kì thị dân tộc, xúc phạm bạn, trái quy định về bình đẳng giữa các dân tộc.",
      r"Em nhắc nhở các bạn, giúp đỡ Y hoà nhập, học tập; báo với giáo viên chủ nhiệm nếu tình trạng tiếp diễn.",
      r"Vậy cần tôn trọng, đoàn kết, giúp đỡ bạn bè các dân tộc."]),
     (r"Gia đình em theo đạo Phật, gia đình hàng xóm theo đạo Công giáo. Một người khuyên em không chơi với bạn hàng xóm vì \"khác đạo\". Em có đồng ý không?", [
      r"Các tôn giáo bình đẳng trước pháp luật; người theo các tôn giáo khác nhau cần tôn trọng nhau.",
      r"Phân biệt đối xử vì lí do tôn giáo là sai, gây chia rẽ cộng đồng.",
      r"Vậy em không đồng ý, vẫn giữ tình bạn và tôn trọng niềm tin của nhau."])]),
  ]),
 ]),
]

def fig_vote():
    out = boxes([(r"Phổ thông", r"đủ 18 tuổi"), (r"Bình đẳng", r"1 người 1 phiếu"), (r"Trực tiếp", r"tự đi bầu"), (r"Bỏ phiếu kín", r"không ai biết")], y=40, w=100, gap=4, W=420, arrows=False)
    out += T(210, 24, r"Bốn nguyên tắc bầu cử", "t b a") + T(210, 112, r"Ứng cử: công dân đủ 21 tuổi trở lên", "t sm")
    return out

def fig_complaint():
    out = R(15, 10, 180, 30, "s f1", 8) + T(105, 30, r"KHIẾU NẠI", "t b") + R(225, 10, 180, 30, "s f2", 8) + T(315, 30, r"TỐ CÁO", "t b")
    rr = [(r"Ai?", r"cá nhân, tổ chức", r"cá nhân"),
          (r"Đối tượng", r"QĐ, hành vi hành chính", r"mọi hành vi vi phạm PL"),
          (r"Mục đích", r"khôi phục quyền của mình", r"ngăn chặn, xử lí vi phạm")]
    for i, (a, b, c) in enumerate(rr):
        y = 66 + i * 34
        out += T(210, y - 2, a, "t sm g") + T(105, y + 12, b, "t sm") + T(315, y + 12, c, "t sm")
        out += L(15, y + 20, 405, y + 20, "s g")
    return out

def fig_age():
    X = lambda a: 30 + (a - 16) * 32
    out = Ar(20, 60, 405, 60, "s")
    out += R(X(18), 52, X(25) - X(18), 16, "s f1") + R(X(25), 52, X(27) - X(25), 16, "s f2")
    for a in range(16, 28):
        out += L(X(a), 56, X(a), 64, "s thin")
    for a in (17, 18, 25, 27):
        out += T(X(a), 84, str(a), "t b")
    out += T(X(17), 40, r"đăng kí", "t sm a") + T((X(18) + X(25)) / 2, 40, r"gọi nhập ngũ", "t sm a") + T(X(26), 40, r"học CĐ, ĐH", "t sm")
    out += T(210, 108, r"Thời hạn phục vụ tại ngũ (thời bình): 24 tháng", "t sm")
    return out

G11 += [
CH(r"Chủ đề 8. Một số quyền dân chủ cơ bản của công dân", [
  r"Quyền tham gia quản lí nhà nước và xã hội; quyền bầu cử, ứng cử.",
  r"Quyền khiếu nại, tố cáo; quyền và nghĩa vụ bảo vệ Tổ quốc.",
 ], [
 U(r"Bài 12. Quyền và nghĩa vụ công dân trong tham gia quản lí nhà nước và xã hội", [
   r"Hiến pháp năm 2013 quy định công dân có quyền tham gia quản lí nhà nước và xã hội, tham gia thảo luận và kiến nghị với cơ quan nhà nước về các vấn đề của cơ sở, địa phương và cả nước. Công dân đủ 18 tuổi trở lên có quyền biểu quyết khi Nhà nước tổ chức trưng cầu ý dân.",
   r"<b>Nội dung quyền</b>: ở <i>phạm vi cả nước</i> – tham gia góp ý dự thảo Hiến pháp, luật, chính sách; biểu quyết khi trưng cầu ý dân; kiến nghị với đại biểu Quốc hội. Ở <i>phạm vi cơ sở</i> – thực hiện dân chủ theo phương châm \"dân biết, dân bàn, dân làm, dân kiểm tra\": được thông tin về chủ trương, chính sách; bàn và quyết định các công việc của thôn, tổ dân phố (đóng góp xây dựng công trình công cộng, hương ước…); giám sát hoạt động của chính quyền cơ sở.",
   r"<b>Nghĩa vụ</b>: thực hiện quyền đúng pháp luật, trung thực, khách quan; tuân thủ quyết định đã được thông qua; không lợi dụng quyền dân chủ để xâm phạm lợi ích của Nhà nước, quyền và lợi ích hợp pháp của người khác.",
   r"<b>Ý nghĩa</b>: thể hiện bản chất nhà nước của nhân dân, do nhân dân, vì nhân dân; giúp chính sách, pháp luật sát thực tế; tăng cường sự giám sát của nhân dân đối với bộ máy nhà nước. Học sinh có thể tham gia góp ý xây dựng nội quy trường, lớp; tham gia các hoạt động của địa phương.",
  ], S(420, 112, boxes([(r"Dân biết", r"được thông tin"), (r"Dân bàn", r"thảo luận"), (r"Dân làm", r"thực hiện"), (r"Dân kiểm tra", r"giám sát")], y=30, w=94, gap=12, W=420), T(210, 100, r"Thực hiện dân chủ ở phạm vi cơ sở", "t sm a"), cap="Phương châm thực hiện dân chủ ở cơ sở"),
  [(r"Nhận diện cách thức tham gia quản lí nhà nước", r"Xác định hành vi thuộc phạm vi cả nước hay cơ sở; thuộc hình thức thông tin, thảo luận – kiến nghị, biểu quyết hay giám sát; đánh giá có đúng pháp luật không.",
    [(r"(1) Ông B gửi ý kiến góp ý dự thảo luật qua cổng thông tin của Quốc hội; (2) người dân thôn X họp bàn và biểu quyết mức đóng góp làm đường liên thôn; (3) bà C lấy cớ góp ý để đăng bài bịa đặt, xúc phạm cán bộ xã.", [
      r"(1) Tham gia góp ý xây dựng pháp luật – phạm vi cả nước ⇒ đúng quyền.",
      r"(2) Bàn và quyết định công việc của cộng đồng – phạm vi cơ sở ⇒ đúng quyền.",
      r"(3) Lợi dụng quyền dân chủ để xúc phạm người khác ⇒ vi phạm pháp luật.",
      r"Vậy (1), (2) là thực hiện đúng quyền tham gia quản lí nhà nước; (3) là vi phạm."])]),
  ]),
 U(r"Bài 13. Quyền và nghĩa vụ công dân về bầu cử và ứng cử", [
   r"Hiến pháp năm 2013 quy định: công dân đủ 18 tuổi trở lên có quyền bầu cử và đủ 21 tuổi trở lên có quyền ứng cử vào Quốc hội, Hội đồng nhân dân. Đây là quyền chính trị cơ bản, là cách thức để nhân dân thực hiện quyền lực nhà nước thông qua đại diện của mình.",
   r"<b>Nguyên tắc bầu cử</b>: <i>phổ thông</i> (mọi công dân đủ tuổi đều được tham gia, trừ trường hợp pháp luật hạn chế), <i>bình đẳng</i> (mỗi cử tri một lá phiếu, giá trị như nhau), <i>trực tiếp</i> (cử tri tự mình đi bầu, không nhờ người khác bầu thay, trừ trường hợp không tự viết được phiếu thì nhờ người khác viết hộ nhưng tự bỏ phiếu), <i>bỏ phiếu kín</i> (không ai được biết cử tri bầu cho ai).",
   r"<b>Trường hợp không được ghi tên vào danh sách cử tri</b>: người bị kết án tử hình đang trong thời gian chờ thi hành án, người đang chấp hành hình phạt tù mà không được hưởng án treo, người bị tuyên bố mất năng lực hành vi dân sự, người bị tước quyền bầu cử theo bản án của Toà án.",
   r"<b>Quyền ứng cử</b>: công dân đủ 21 tuổi, có đủ tiêu chuẩn theo luật định có thể tự ứng cử hoặc được giới thiệu ứng cử. <b>Nghĩa vụ</b>: tham gia bầu cử đầy đủ, tìm hiểu kĩ ứng cử viên, chấp hành nội quy khu vực bỏ phiếu; không gian lận, mua chuộc, ép buộc người khác bầu theo ý mình.",
  ], S(420, 124, fig_vote(), cap="Nguyên tắc bầu cử và độ tuổi bầu cử, ứng cử"),
  [(r"Đánh giá việc thực hiện nguyên tắc bầu cử", r"Đối chiếu hành vi với bốn nguyên tắc: phổ thông, bình đẳng, trực tiếp, bỏ phiếu kín; kiểm tra độ tuổi (18 bầu cử, 21 ứng cử).",
    [(r"Ngày bầu cử, ông D bận nên đưa thẻ cử tri nhờ con trai (20 tuổi) bầu hộ. Con trai ông D còn ghé xem phiếu của người bên cạnh để \"tham khảo\". Hãy nhận xét.", [
      r"Nhờ người khác bỏ phiếu thay ⇒ vi phạm nguyên tắc trực tiếp.",
      r"Xem phiếu của người khác ⇒ vi phạm nguyên tắc bỏ phiếu kín.",
      r"Ông D cần sắp xếp tự đi bầu (có thể đi sớm); mỗi cử tri tự viết, bỏ phiếu của mình.",
      r"Vậy cả hai hành vi đều vi phạm pháp luật về bầu cử."]),
     (r"Bạn E vừa tròn 19 tuổi muốn tự ứng cử đại biểu Hội đồng nhân dân xã. E có đủ điều kiện về độ tuổi không?", [
      r"Theo Hiến pháp, công dân đủ 21 tuổi trở lên mới có quyền ứng cử.",
      r"E mới 19 tuổi: có quyền bầu cử nhưng chưa đủ tuổi ứng cử.",
      r"Vậy E chưa đủ điều kiện ứng cử, nhưng có quyền đi bầu cử."])]),
  ]),
 U(r"Bài 14. Quyền và nghĩa vụ công dân về khiếu nại, tố cáo", [
   r"<b>Khiếu nại</b> là việc công dân, cơ quan, tổ chức đề nghị cơ quan, tổ chức, cá nhân có thẩm quyền xem xét lại quyết định hành chính, hành vi hành chính (hoặc quyết định kỉ luật cán bộ, công chức) khi có căn cứ cho rằng quyết định, hành vi đó trái pháp luật, xâm phạm quyền, lợi ích hợp pháp của mình. Thời hiệu khiếu nại lần đầu theo Luật Khiếu nại là 90 ngày kể từ ngày nhận được hoặc biết được quyết định, hành vi hành chính.",
   r"<b>Tố cáo</b> là việc cá nhân báo cho cơ quan, tổ chức, cá nhân có thẩm quyền biết về hành vi vi phạm pháp luật của bất kì cơ quan, tổ chức, cá nhân nào gây thiệt hại hoặc đe doạ gây thiệt hại đến lợi ích của Nhà nước, quyền và lợi ích hợp pháp của cơ quan, tổ chức, cá nhân.",
   r"<b>Quyền của người khiếu nại, tố cáo</b>: được nhờ luật sư tư vấn (khiếu nại), được rút khiếu nại; được giữ bí mật danh tính và bảo vệ khi tố cáo; được biết kết quả giải quyết. <b>Nghĩa vụ</b>: trình bày trung thực, cung cấp thông tin, chứng cứ; chịu trách nhiệm trước pháp luật nếu cố ý khiếu nại, tố cáo sai sự thật; chấp hành quyết định giải quyết có hiệu lực.",
   r"<b>Ý nghĩa</b>: là công cụ để công dân bảo vệ quyền, lợi ích hợp pháp, góp phần phát hiện, ngăn chặn vi phạm pháp luật, giám sát hoạt động của bộ máy nhà nước. Nghiêm cấm cản trở, trả thù người khiếu nại, tố cáo; nghiêm cấm lợi dụng khiếu nại, tố cáo để vu khống, gây rối.",
  ], S(420, 170, fig_complaint(), cap="So sánh khiếu nại và tố cáo (QĐ: quyết định; PL: pháp luật)"),
  [(r"Phân biệt khiếu nại và tố cáo", r"Hỏi: người đó đề nghị xem xét lại một quyết định/hành vi hành chính xâm phạm quyền của chính mình (khiếu nại) hay báo cho cơ quan có thẩm quyền về hành vi vi phạm pháp luật của ai đó (tố cáo)?",
    [(r"(1) Ông G nhận quyết định thu hồi đất với mức bồi thường ông cho là trái quy định, ông gửi đơn đến Uỷ ban nhân dân huyện; (2) chị L phát hiện một cơ sở thường xuyên đổ trộm chất thải xuống kênh và báo cho cơ quan chức năng.", [
      r"(1) Ông G đề nghị xem xét lại quyết định hành chính xâm phạm quyền lợi của mình ⇒ khiếu nại.",
      r"(2) Chị L báo về hành vi vi phạm pháp luật gây hại cho cộng đồng ⇒ tố cáo.",
      r"Vậy (1) là khiếu nại, (2) là tố cáo; cả hai đều là quyền của công dân."])]),
   (TH, TH_M,
    [(r"Anh M bị chủ tịch xã ra quyết định xử phạt sai. Anh M khiếu nại, sau đó bị cán bộ này gây khó dễ khi làm thủ tục giấy tờ. Hành vi của cán bộ đúng hay sai? Anh M có thể làm gì?", [
      r"Pháp luật nghiêm cấm trù dập, trả thù người khiếu nại.",
      r"Hành vi gây khó dễ của cán bộ là vi phạm pháp luật.",
      r"Anh M có quyền tố cáo hành vi này với cơ quan có thẩm quyền (cấp trên của người bị tố cáo).",
      r"Vậy cán bộ đã vi phạm pháp luật; anh M có thể tiếp tục khiếu nại và tố cáo đúng quy định."])]),
  ]),
 U(r"Bài 15. Quyền và nghĩa vụ công dân trong bảo vệ Tổ quốc", [
   r"Hiến pháp năm 2013 quy định: bảo vệ Tổ quốc Việt Nam xã hội chủ nghĩa là nghĩa vụ thiêng liêng và quyền cao quý của công dân. Công dân phải trung thành với Tổ quốc, thực hiện nghĩa vụ quân sự và tham gia xây dựng nền quốc phòng toàn dân. Phản bội Tổ quốc là tội nặng nhất.",
   r"<b>Nội dung</b>: tham gia xây dựng nền quốc phòng toàn dân, an ninh nhân dân; thực hiện nghĩa vụ quân sự; tham gia lực lượng dân quân tự vệ, công an xã; bảo vệ an ninh chính trị, trật tự an toàn xã hội; tham gia bảo vệ chủ quyền, toàn vẹn lãnh thổ, biển đảo; học tập kiến thức quốc phòng – an ninh.",
   r"<b>Nghĩa vụ quân sự</b> (Luật Nghĩa vụ quân sự 2015): công dân nam đủ 17 tuổi phải đăng kí nghĩa vụ quân sự; độ tuổi gọi nhập ngũ từ đủ 18 tuổi đến hết 25 tuổi; công dân được đào tạo trình độ cao đẳng, đại học đã được tạm hoãn thì gọi đến hết 27 tuổi. Thời hạn phục vụ tại ngũ trong thời bình là 24 tháng. Công dân nữ trong độ tuổi, có chuyên môn phù hợp có thể tự nguyện phục vụ tại ngũ.",
   r"<b>Hành vi vi phạm</b>: trốn tránh đăng kí, khám sức khoẻ, nhập ngũ; chống đối, cản trở việc thực hiện nghĩa vụ quân sự; tuyên truyền xuyên tạc chủ quyền lãnh thổ. Học sinh cần học tốt môn Giáo dục quốc phòng và an ninh, rèn luyện sức khoẻ, sẵn sàng thực hiện nghĩa vụ.",
  ], S(420, 130, fig_age(), cap="Các mốc tuổi (năm tuổi) về nghĩa vụ quân sự"),
  [(r"Xác định nghĩa vụ quân sự theo độ tuổi", r"Đối chiếu tuổi: 17 tuổi đăng kí; 18 – 25 tuổi gọi nhập ngũ; đến 27 tuổi với người học cao đẳng, đại học đã tạm hoãn. Xét hành vi có trốn tránh nghĩa vụ không.",
    [(r"Anh P 19 tuổi nhận lệnh gọi nhập ngũ nhưng bỏ đi làm ăn xa, không đến khám sức khoẻ. Hành vi này đúng hay sai?", [
      r"Anh P 19 tuổi thuộc độ tuổi gọi nhập ngũ (18 – 25).",
      r"Không chấp hành lệnh gọi khám sức khoẻ là trốn tránh nghĩa vụ quân sự.",
      r"Anh P có thể bị xử phạt hành chính, trường hợp nghiêm trọng có thể bị truy cứu trách nhiệm hình sự.",
      r"Vậy hành vi của anh P vi phạm pháp luật về nghĩa vụ quân sự."]),
     (r"Bạn Q (nam, học lớp 11, vừa đủ 17 tuổi) hỏi mình có phải đăng kí nghĩa vụ quân sự không. Em trả lời thế nào?", [
      r"Luật quy định công dân nam đủ 17 tuổi phải đăng kí nghĩa vụ quân sự.",
      r"Đăng kí chưa phải là nhập ngũ; Q vẫn tiếp tục đi học bình thường.",
      r"Vậy Q cần đăng kí nghĩa vụ quân sự theo thông báo của địa phương."])]),
  ]),
 ]),
]

def fig_belief():
    out = R(10, 30, 120, 62, "s f1", 8) + T(70, 52, r"Tín ngưỡng", "t b") + T(70, 70, r"thờ cúng tổ tiên,", "t sm") + T(70, 84, r"anh hùng dân tộc", "t sm")
    out += R(150, 30, 120, 62, "s f2", 8) + T(210, 52, r"Tôn giáo", "t b") + T(210, 70, r"có giáo lí, giáo luật,", "t sm") + T(210, 84, r"tổ chức, nơi thờ tự", "t sm")
    out += R(290, 30, 120, 62, "s d", 8) + T(350, 52, r"Mê tín dị đoan", "t b a") + T(350, 70, r"tin mù quáng,", "t sm") + T(350, 84, r"gây hại – bị cấm", "t sm")
    out += T(140, 20, r"được pháp luật tôn trọng, bảo hộ", "t sm g") + T(350, 20, r"bị nghiêm cấm", "t sm a")
    return out

def fig_arrest():
    out = R(140, 8, 140, 30, "s f1", 8) + T(210, 28, r"Bắt người hợp pháp", "t b")
    kids = [(r"Quyết định", r"của Toà án"), (r"QĐ, phê chuẩn", r"của Viện kiểm sát"), (r"Trường hợp", r"theo BLTTHS")]
    for i, (a, b) in enumerate(kids):
        cx = 70 + i * 140
        out += L(210, 38, cx, 62, "s") + R(cx - 62, 62, 124, 44, "s f2" if i % 2 else "s", 8) + T(cx, 80, a, "t b") + T(cx, 97, b, "t sm")
    out += T(210, 128, r"BLTTHS: quả tang, khẩn cấp, truy nã", "t sm a")
    return out

def fig_home():
    out = P([(60, 70), (130, 20), (200, 70)], "s f1") + R(75, 70, 110, 70, "s f2") + R(115, 100, 30, 40, "s")
    out += T(130, 58, r"CHỖ Ở", "t b")
    out += T(225, 40, r"Được vào khi:", "t b", "start")
    out += T(225, 62, r"• chủ nhà đồng ý", "t sm", "start") + T(225, 82, r"• khám xét theo luật định", "t sm", "start")
    out += T(225, 102, r"  (có lệnh, đúng thủ tục)", "t sm g", "start") + T(225, 126, r"Tự ý xông vào: vi phạm", "t sm a", "start")
    return out

def fig_letter():
    out = R(40, 30, 130, 80, "s f1", 4) + P([(40, 30), (105, 75), (170, 30)], "s", False)
    out += R(200, 20, 56, 96, "s f2", 10) + R(210, 34, 36, 58, "s thin") + C(228, 104, 5, "s")
    out += R(275, 30, 110, 80, "s", 6) + T(330, 66, r"tin nhắn,", "t sm") + T(330, 84, r"email, mạng XH", "t sm")
    out += T(210, 140, r"Không ai được bóc mở, kiểm soát, thu giữ trái luật", "t sm a")
    return out

def fig_speech():
    return tree(r"Hiến pháp: quyền tự do", [(r"Ngôn luận", r"phát biểu ý kiến"), (r"Báo chí", r"viết, đăng bài"), (r"Tiếp cận TT", r"được cung cấp")], w=118, W=400, rw=180)

G11 += [
CH(r"Chủ đề 9. Một số quyền tự do cơ bản của công dân", [
  r"Quyền tự do tín ngưỡng, tôn giáo; quyền bất khả xâm phạm về thân thể; quyền được bảo hộ về tính mạng, sức khoẻ, danh dự, nhân phẩm.",
  r"Quyền bất khả xâm phạm về chỗ ở; bí mật thư tín, điện thoại, điện tín; tự do ngôn luận, báo chí, tiếp cận thông tin.",
 ], [
 U(r"Bài 16. Quyền và nghĩa vụ công dân về tự do tín ngưỡng và tôn giáo", [
   r"<b>Tín ngưỡng</b> là niềm tin của con người được thể hiện thông qua những lễ nghi gắn liền với phong tục, tập quán truyền thống (thờ cúng tổ tiên, thờ anh hùng dân tộc, Thành hoàng…). <b>Tôn giáo</b> là niềm tin của con người tồn tại với hệ thống quan niệm và hoạt động, gồm đối tượng tôn thờ, giáo lí, giáo luật, lễ nghi và tổ chức. <b>Mê tín dị đoan</b> là niềm tin mù quáng, phi khoa học (bói toán, yểm bùa, chữa bệnh bằng phù phép…) gây hậu quả xấu – bị phê phán, nghiêm cấm.",
   r"Hiến pháp năm 2013 quy định: mọi người có quyền tự do tín ngưỡng, tôn giáo, theo hoặc không theo một tôn giáo nào; các tôn giáo bình đẳng trước pháp luật; Nhà nước tôn trọng và bảo hộ quyền tự do tín ngưỡng, tôn giáo; không ai được xâm phạm tự do tín ngưỡng, tôn giáo hoặc lợi dụng tín ngưỡng, tôn giáo để vi phạm pháp luật.",
   r"<b>Nội dung quyền</b>: tự do bày tỏ niềm tin, thực hành lễ nghi tín ngưỡng, tôn giáo; tự do theo hoặc không theo, chuyển đổi tôn giáo; được sinh hoạt tôn giáo tại cơ sở hợp pháp. <b>Nghĩa vụ</b>: tôn trọng quyền của người khác; chấp hành pháp luật khi sinh hoạt tín ngưỡng, tôn giáo; không lợi dụng tôn giáo để tuyên truyền mê tín, chia rẽ, gây rối trật tự, chống phá Nhà nước.",
   r"<b>Hành vi vi phạm</b>: ép buộc người khác theo hoặc bỏ đạo; xúc phạm niềm tin tôn giáo; phá hoại cơ sở thờ tự; lợi dụng tôn giáo để trục lợi, hoạt động mê tín dị đoan.",
  ], S(420, 110, fig_belief(), cap="Phân biệt tín ngưỡng, tôn giáo và mê tín dị đoan"),
  [(r"Phân biệt tín ngưỡng, tôn giáo, mê tín dị đoan", r"Xét hoạt động có gắn với phong tục truyền thống (tín ngưỡng), có hệ thống giáo lí – tổ chức (tôn giáo), hay là niềm tin mù quáng gây hại (mê tín dị đoan).",
    [(r"(1) Gia đình thắp hương ngày giỗ ông bà; (2) bà K đi lễ nhà thờ mỗi Chủ nhật; (3) ông V mời thầy cúng \"trừ tà\" chữa bệnh cho con thay vì đưa đi viện.", [
      r"(1) Thờ cúng tổ tiên gắn với phong tục ⇒ tín ngưỡng.",
      r"(2) Sinh hoạt tôn giáo tại cơ sở hợp pháp ⇒ tôn giáo.",
      r"(3) Tin mù quáng, có thể nguy hại tính mạng ⇒ mê tín dị đoan.",
      r"Vậy (1), (2) được pháp luật bảo hộ; (3) cần phê phán, ngăn chặn."])]),
   (TH, TH_M,
    [(r"Một nhóm người đến xóm vận động mọi người bỏ thờ cúng tổ tiên, nói rằng ai theo họ sẽ \"được chữa khỏi bệnh, không cần uống thuốc\". Em ứng xử thế nào?", [
      r"Đây là lợi dụng niềm tin để tuyên truyền mê tín, có thể gây hại sức khoẻ, ép buộc người khác thay đổi niềm tin.",
      r"Không nghe theo, khuyên người thân tỉnh táo; báo cho chính quyền địa phương.",
      r"Vậy đây là hành vi lợi dụng tín ngưỡng, tôn giáo để vi phạm pháp luật."])]),
  ]),
 U(r"Bài 17. Quyền bất khả xâm phạm về thân thể của công dân", [
   r"<b>Quyền bất khả xâm phạm về thân thể</b>: không ai bị bắt, giam, giữ một cách tuỳ tiện, trái pháp luật. Hiến pháp năm 2013 quy định không ai bị bắt nếu không có quyết định của Toà án nhân dân, quyết định hoặc phê chuẩn của Viện kiểm sát nhân dân, trừ trường hợp phạm tội quả tang. Việc bắt, giam, giữ người do luật định.",
   r"<b>Các trường hợp bắt người theo Bộ luật Tố tụng hình sự</b>: bắt bị can, bị cáo để tạm giam (có quyết định của cơ quan có thẩm quyền, được Viện kiểm sát phê chuẩn khi luật yêu cầu); bắt người trong trường hợp khẩn cấp (có căn cứ người đó đang chuẩn bị phạm tội rất nghiêm trọng, đặc biệt nghiêm trọng, hoặc định bỏ trốn…); bắt người phạm tội quả tang; bắt người đang bị truy nã. Đối với người phạm tội quả tang, người đang bị truy nã thì <b>bất kì ai</b> cũng có quyền bắt và giải ngay đến cơ quan công an, Viện kiểm sát hoặc Uỷ ban nhân dân gần nhất.",
   r"<b>Ý nghĩa</b>: bảo vệ tự do cá nhân – quyền cơ bản, quan trọng nhất gắn với con người; ngăn chặn sự tuỳ tiện của người có chức quyền. <b>Hành vi vi phạm</b>: tự ý bắt, giam, giữ người trái luật (ví dụ: nhốt người nghi trộm cắp, giữ người để đòi nợ) – có thể bị truy cứu trách nhiệm hình sự.",
   r"<b>Nghĩa vụ</b>: tôn trọng thân thể người khác; tố giác hành vi bắt, giam, giữ người trái pháp luật; hợp tác với cơ quan chức năng khi họ thi hành công vụ đúng luật.",
  ], S(420, 140, fig_arrest(), cap="Căn cứ bắt người hợp pháp (QĐ: quyết định; BLTTHS: Bộ luật Tố tụng hình sự)"),
  [(TH, TH_M,
    [(r"Nghi bạn X lấy trộm điện thoại, chủ cửa hàng nhốt X trong kho suốt buổi chiều để \"tra hỏi\". Hành vi này đúng hay sai?", [
      r"Chủ cửa hàng không có thẩm quyền bắt, giam, giữ người; X không phạm tội quả tang (chỉ bị nghi ngờ).",
      r"Nhốt người trái phép là xâm phạm quyền bất khả xâm phạm về thân thể, có thể bị truy cứu trách nhiệm.",
      r"Cách đúng: báo cơ quan công an để xác minh.",
      r"Vậy hành vi của chủ cửa hàng vi phạm pháp luật."]),
     (r"Thấy một người đang giật túi xách của người đi đường, anh Y cùng mọi người giữ người đó lại rồi đưa đến công an phường. Anh Y làm vậy có vi phạm quyền bất khả xâm phạm về thân thể không?", [
      r"Người giật túi đang phạm tội quả tang.",
      r"Pháp luật cho phép bất kì ai cũng có quyền bắt người phạm tội quả tang và giải ngay đến cơ quan có thẩm quyền.",
      r"Vậy anh Y không vi phạm, mà còn góp phần bảo vệ trật tự xã hội (không được đánh đập người bị bắt)."])]),
  ]),
 U(r"Bài 18. Quyền được pháp luật bảo hộ về tính mạng, sức khoẻ, danh dự và nhân phẩm", [
   r"Hiến pháp năm 2013 quy định: mọi người có quyền sống, tính mạng con người được pháp luật bảo hộ, không ai bị tước đoạt tính mạng trái luật; mọi người được pháp luật bảo hộ về sức khoẻ, danh dự và nhân phẩm; không bị tra tấn, bạo lực, truy bức, nhục hình hay bất kì hình thức đối xử nào khác xâm phạm thân thể, sức khoẻ, xúc phạm danh dự, nhân phẩm.",
   r"<b>Bảo hộ tính mạng, sức khoẻ</b>: không ai được xâm phạm đến tính mạng, sức khoẻ của người khác (giết người, đánh người, đe doạ giết người, cố ý gây thương tích…). <b>Bảo hộ danh dự, nhân phẩm</b>: không ai được bịa đặt, loan truyền tin sai sự thật, làm nhục, vu khống, xúc phạm người khác, kể cả trên mạng xã hội.",
   r"<b>Ý nghĩa</b>: tính mạng, sức khoẻ, danh dự, nhân phẩm là những giá trị quý giá nhất của con người; quyền này bảo đảm mọi người được sống an toàn, được tôn trọng. Hành vi vi phạm tuỳ mức độ có thể bị xử lí hành chính, bồi thường dân sự hoặc truy cứu trách nhiệm hình sự.",
   r"<b>Nghĩa vụ</b>: tôn trọng tính mạng, sức khoẻ, danh dự của người khác; không bắt nạt, bạo lực học đường, không chia sẻ hình ảnh, thông tin làm nhục người khác; tố giác hành vi vi phạm; biết tự bảo vệ (lưu bằng chứng, báo thầy cô, gia đình, cơ quan chức năng).",
  ], S(400, 128, tree(r"Được pháp luật bảo hộ", [(r"Tính mạng", r"quyền sống"), (r"Sức khoẻ", r"không bạo lực"), (r"Danh dự", r"không vu khống"), (r"Nhân phẩm", r"không làm nhục")], w=88, W=400, rw=170), cap="Các giá trị nhân thân được pháp luật bảo hộ"),
  [(TH, TH_M,
    [(r"Một nhóm học sinh quay video bắt nạt bạn cùng lớp rồi đăng lên mạng xã hội kèm lời lẽ chế giễu. Em đánh giá và nên làm gì?", [
      r"Bắt nạt, đánh bạn ⇒ xâm phạm sức khoẻ; đăng video chế giễu ⇒ xúc phạm danh dự, nhân phẩm.",
      r"Nhóm học sinh phải chịu kỉ luật của nhà trường và trách nhiệm pháp lí tuỳ mức độ.",
      r"Em không chia sẻ video, báo cáo vi phạm với nền tảng, báo thầy cô và gia đình bạn bị hại, động viên bạn.",
      r"Vậy hành vi của nhóm học sinh vi phạm quyền được bảo hộ về sức khoẻ, danh dự, nhân phẩm."]),
     (r"Chị Z đăng bài tố cô hàng xóm \"ăn cắp\" mà không có bằng chứng, khiến nhiều người chỉ trích cô ấy. Hành vi của chị Z có vi phạm pháp luật không?", [
      r"Loan truyền thông tin chưa được kiểm chứng, quy kết người khác phạm tội là xúc phạm danh dự, có thể là vu khống.",
      r"Nếu nghi ngờ, chị Z cần báo cơ quan công an để xác minh.",
      r"Vậy chị Z đã xâm phạm danh dự, nhân phẩm của người khác và phải gỡ bài, xin lỗi, bồi thường nếu gây thiệt hại."])]),
  ]),
 U(r"Bài 19. Quyền bất khả xâm phạm về chỗ ở", [
   r"Hiến pháp năm 2013 quy định: công dân có quyền có nơi ở hợp pháp; mọi người có quyền bất khả xâm phạm về chỗ ở. Không ai được tự ý vào chỗ ở của người khác nếu không được người đó đồng ý. Việc khám xét chỗ ở do luật định.",
   r"<b>Nội dung</b>: chỗ ở của công dân được Nhà nước và mọi người tôn trọng; chỉ trong trường hợp được pháp luật cho phép, có lệnh của cơ quan có thẩm quyền và theo đúng trình tự, thủ tục thì mới được khám xét chỗ ở (ví dụ: có căn cứ trong nhà có công cụ, phương tiện phạm tội, tài liệu liên quan vụ án, hoặc có người đang bị truy nã lẩn trốn). Khi khám xét phải có người chứng kiến, lập biên bản.",
   r"<b>Ý nghĩa</b>: bảo đảm cuộc sống tự do, bình yên, riêng tư của mỗi người trong chính ngôi nhà của mình. <b>Hành vi vi phạm</b>: tự ý vào nhà người khác khi chưa được đồng ý; tự ý khám nhà để tìm đồ mất; chủ nhà trọ tự mở cửa phòng người thuê khi họ vắng mặt…",
   r"<b>Nghĩa vụ</b>: tôn trọng chỗ ở của người khác; khi muốn vào phải được chủ nhà cho phép; phê phán, tố giác hành vi xâm phạm chỗ ở trái pháp luật.",
  ], S(400, 150, fig_home(), cap="Khi nào được vào chỗ ở của người khác"),
  [(TH, TH_M,
    [(r"Bị mất xe đạp, ông N nghi hàng xóm lấy nên tự ý xông vào nhà hàng xóm lục soát khi họ đi vắng. Hành vi này đúng hay sai?", [
      r"Ông N không được chủ nhà đồng ý, cũng không có thẩm quyền khám xét.",
      r"Hành vi tự ý vào, lục soát nhà người khác xâm phạm quyền bất khả xâm phạm về chỗ ở.",
      r"Cách đúng: trình báo cơ quan công an để điều tra, xác minh.",
      r"Vậy hành vi của ông N vi phạm pháp luật."]),
     (r"Bà chủ nhà trọ dùng chìa khoá dự phòng mở phòng của sinh viên thuê trọ để \"kiểm tra\" khi họ vắng. Em nhận xét thế nào?", [
      r"Phòng trọ đang cho thuê là chỗ ở hợp pháp của người thuê.",
      r"Tự ý vào khi người thuê không đồng ý là xâm phạm chỗ ở.",
      r"Vậy chủ trọ đã vi phạm; nếu cần kiểm tra phải báo trước và được người thuê đồng ý."])]),
  ]),
 U(r"Bài 20. Quyền được bảo đảm an toàn và bí mật thư tín, điện thoại, điện tín", [
   r"Hiến pháp năm 2013 quy định: mọi người có quyền bí mật thư tín, điện thoại, điện tín và các hình thức trao đổi thông tin riêng tư khác. Không ai được bóc mở, kiểm soát, thu giữ trái luật thư tín, điện thoại, điện tín và các hình thức trao đổi thông tin riêng tư của người khác.",
   r"<b>Nội dung</b>: thư tín, điện thoại, điện tín, tin nhắn, thư điện tử, tài khoản mạng xã hội… của mỗi người được bảo đảm an toàn và bí mật. Chỉ những người có thẩm quyền theo quy định của pháp luật, trong trường hợp cần thiết (phục vụ điều tra, xử lí vụ án) và theo đúng trình tự, thủ tục mới được kiểm soát, thu giữ.",
   r"<b>Hành vi vi phạm</b>: đọc trộm thư, tin nhắn; nghe lén điện thoại; xâm nhập trái phép tài khoản mạng xã hội, email; chụp lại tin nhắn riêng rồi phát tán; nhân viên bưu chính bóc thư, chiếm đoạt bưu phẩm. Tuỳ mức độ có thể bị xử lí hành chính hoặc truy cứu trách nhiệm hình sự.",
   r"<b>Nghĩa vụ</b>: tôn trọng thông tin riêng tư của người khác (kể cả bạn bè, người thân); bảo mật mật khẩu của mình; tố giác hành vi xâm phạm. Cha mẹ quan tâm con cái nên trao đổi, định hướng thay vì tự ý đọc trộm tin nhắn.",
  ], S(420, 150, fig_letter(), cap="Thư tín, điện thoại và các hình thức trao đổi thông tin riêng tư khác"),
  [(TH, TH_M,
    [(r"Bạn A mượn điện thoại của B, tự ý mở tin nhắn của B, chụp lại đoạn trò chuyện rồi gửi vào nhóm lớp. Em nhận xét thế nào?", [
      r"Tin nhắn là thông tin riêng tư được pháp luật bảo đảm bí mật.",
      r"A tự ý đọc và phát tán tin nhắn của B ⇒ xâm phạm quyền bí mật thư tín, điện thoại, điện tín.",
      r"A cần gỡ bỏ, xin lỗi B; B có thể báo thầy cô, gia đình để giải quyết.",
      r"Vậy hành vi của A vi phạm pháp luật và đạo đức."]),
     (r"Cơ quan điều tra thu giữ điện thoại của một nghi phạm trong vụ lừa đảo theo quyết định đúng thủ tục. Việc này có vi phạm quyền bí mật thư tín không?", [
      r"Pháp luật cho phép người có thẩm quyền kiểm soát, thu giữ thông tin khi cần cho điều tra, theo đúng trình tự, thủ tục.",
      r"Việc thu giữ có quyết định hợp pháp, phục vụ vụ án.",
      r"Vậy việc thu giữ không vi phạm pháp luật."])]),
  ]),
 U(r"Bài 21. Quyền và nghĩa vụ công dân về tự do ngôn luận, báo chí và tiếp cận thông tin", [
   r"Hiến pháp năm 2013 quy định: công dân có quyền tự do ngôn luận, tự do báo chí, tiếp cận thông tin, hội họp, lập hội, biểu tình; việc thực hiện các quyền này do pháp luật quy định.",
   r"<b>Tự do ngôn luận</b>: công dân được tự do phát biểu ý kiến, bày tỏ quan điểm về các vấn đề chính trị, kinh tế, văn hoá, xã hội của đất nước (trong cuộc họp, qua đại biểu dân cử, trên báo chí, mạng xã hội…). <b>Tự do báo chí</b>: được sáng tạo tác phẩm báo chí, cung cấp thông tin cho báo chí, phản hồi thông tin trên báo chí, tiếp cận thông tin báo chí. <b>Tiếp cận thông tin</b>: được đọc, xem, nghe, sao chép, được cung cấp thông tin của cơ quan nhà nước theo quy định (trừ thông tin thuộc bí mật nhà nước và các trường hợp luật hạn chế).",
   r"<b>Nghĩa vụ</b>: thực hiện quyền trong khuôn khổ pháp luật; không lợi dụng tự do ngôn luận, báo chí để xuyên tạc, chống phá Nhà nước, kích động bạo lực, xâm phạm danh dự, nhân phẩm, bí mật đời tư của người khác; không đăng tải, chia sẻ tin giả, tin sai sự thật; không làm lộ bí mật nhà nước.",
   r"<b>Ý nghĩa</b>: giúp công dân tham gia xây dựng, giám sát hoạt động của Nhà nước, phát huy dân chủ; thông tin minh bạch giúp người dân bảo vệ quyền lợi. Mỗi người cần kiểm chứng nguồn tin trước khi chia sẻ, phát ngôn có trách nhiệm trên không gian mạng.",
  ], S(400, 128, fig_speech(), cap="Ba quyền tự do gắn với thông tin (TT: thông tin)"),
  [(r"Đánh giá việc thực hiện quyền tự do ngôn luận, báo chí, tiếp cận thông tin", r"Xét hành vi có phải bày tỏ ý kiến, tìm kiếm thông tin chính đáng không; có xâm phạm lợi ích Nhà nước, quyền của người khác, có là tin giả không. Kết luận đúng hay vi phạm.",
    [(r"(1) Bạn C phát biểu góp ý về việc sắp xếp giờ học trong buổi đối thoại với ban giám hiệu; (2) anh D đăng tin bịa đặt về dịch bệnh để câu lượt xem; (3) bà E đề nghị Uỷ ban nhân dân xã cung cấp quy hoạch sử dụng đất đã công khai.", [
      r"(1) Bày tỏ ý kiến đúng nơi, đúng cách ⇒ thực hiện đúng quyền tự do ngôn luận.",
      r"(2) Tung tin giả gây hoang mang ⇒ lợi dụng tự do ngôn luận, vi phạm pháp luật.",
      r"(3) Yêu cầu cung cấp thông tin công khai ⇒ thực hiện đúng quyền tiếp cận thông tin.",
      r"Vậy (1), (3) đúng pháp luật; (2) vi phạm và có thể bị xử lí."])]),
  ]),
 ]),
]

G = {"11": G11}
