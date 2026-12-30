# Sổ tay Địa lí 12 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
# Lưu ý hành chính: từ 01/7/2025 Việt Nam sắp xếp lại còn 34 đơn vị hành chính cấp tỉnh (28 tỉnh, 6 thành phố trực thuộc trung ương);
# số liệu theo vùng trong sổ tay dùng ranh giới vùng và thống kê trước khi sắp xếp (63 tỉnh) – có ghi năm.
from ku_common import *
SUBJ = "Địa lí"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def boxes(items, y=40, w=104, h=46, gap=14, W=360, cls=("s f1", "s f2")):
    """Hàng hộp nối bằng mũi tên: items là list (tiêu đề, dòng phụ)."""
    n = len(items); tot = n * w + (n - 1) * gap; x = (W - tot) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, y0=14, w=106, W=360, rw=160):
    """Sơ đồ cây 1 gốc – nhiều nhánh: kids là list (tiêu đề, dòng phụ)."""
    n = len(kids); out = R(W / 2 - rw / 2, y0, rw, 30, "s f1", 8) + T(W / 2, y0 + 20, root, "t b")
    step = W / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(W / 2, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 44, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "")
    return out

def hbars(x0, y0, wmax, rows, vmax, bh=18, gap=8, lw=110, unit=""):
    """Biểu đồ thanh ngang: rows là list (nhãn, giá trị); nhãn bên trái, giá trị cuối thanh."""
    out = L(x0 + lw, y0 - 4, x0 + lw, y0 + len(rows) * (bh + gap), "s")
    for i, (lab, v) in enumerate(rows):
        y = y0 + i * (bh + gap); w = wmax * v / vmax
        out += T(x0 + lw - 6, y + bh * 0.7, lab, "t sm", "end") + R(x0 + lw, y, w, bh, "s f1" if i % 2 == 0 else "s f2") + T(x0 + lw + w + 5, y + bh * 0.7, ("%g" % v).replace(".", ",") + unit, "t sm a", "start")
    return out

def lines2(x0, y0, w, h, years, s1, s2, vmax, step=None):
    """Hai đường biểu diễn theo năm (giá trị cùng đơn vị)."""
    out = L(x0, y0, x0 + w, y0, "s") + L(x0, y0, x0, y0 - h - 6, "s")
    step = step or vmax / 4; v = 0
    while v <= vmax + 1e-9:
        y = y0 - h * v / vmax; out += L(x0 - 4, y, x0, y, "s thin") + T(x0 - 7, y + 4, ("%g" % v).replace(".", ","), "t sm", "end"); v += step
    n = len(years); dx = w / (n - 1) if n > 1 else w
    p1 = [(x0 + i * dx, y0 - h * a / vmax) for i, a in enumerate(s1)]; p2 = [(x0 + i * dx, y0 - h * b / vmax) for i, b in enumerate(s2)]
    for i, yv in enumerate(years): out += T(x0 + i * dx, y0 + 15, yv, "t sm")
    out += P(p1, "s a", False) + "".join(D(a, b, "dot a") for a, b in p1) + (P(p2, "s d", False) + "".join(D(a, b) for a, b in p2) if s2 else "")
    return out, p1, p2

def stack(x0, y0, w, h, cols, names, labs, cls=("s f1", "s f2", "s", "s g")):
    """Cột chồng 100%: cols là list các list tỉ trọng (%), labs nhãn dưới cột."""
    n = len(cols); bw = w / (2 * n); out = L(x0, y0, x0 + w, y0, "s")
    for i, col in enumerate(cols):
        x = x0 + bw / 2 + i * 2 * bw; y = y0
        for j, v in enumerate(col):
            hh = h * v / 100; out += R(x, y - hh, bw, hh, cls[j % len(cls)])
            if v >= 7: out += T(x + bw / 2, y - hh / 2 + 4, ("%g" % v).replace(".", ","), "t sm")
            y -= hh
        out += T(x + bw / 2, y0 + 15, labs[i], "t sm")
    return out

G12 = [
# ======================================================================
CH(r"Chương 1. Địa lí tự nhiên – Vị trí địa lí và thiên nhiên nhiệt đới ẩm gió mùa", [
  r"Việt Nam nằm ở rìa đông bán đảo Đông Dương, trung tâm Đông Nam Á, hoàn toàn trong vùng nội chí tuyến bán cầu Bắc, trong khu vực gió mùa châu Á, giáp Biển Đông.",
  r"Vị trí đó quy định tính chất nhiệt đới ẩm gió mùa của thiên nhiên, thể hiện qua khí hậu, địa hình, sông ngòi, đất và sinh vật; ảnh hưởng sâu sắc đến sản xuất và đời sống.",
 ], [
 U(r"Bài 1. Vị trí địa lí và phạm vi lãnh thổ", [
   r"<b>Vị trí địa lí</b>: Việt Nam nằm ở rìa phía đông bán đảo Đông Dương, gần trung tâm khu vực Đông Nam Á. Hệ toạ độ phần đất liền: điểm cực Bắc khoảng 23°23'B (Lũng Cú, Hà Giang cũ – nay thuộc tỉnh Tuyên Quang), điểm cực Nam khoảng 8°34'B (Đất Mũi, Cà Mau), điểm cực Tây khoảng 102°09'Đ (Sín Thầu, Điện Biên), điểm cực Đông khoảng 109°28'Đ (Vạn Thạnh, Khánh Hoà). Vùng biển kéo dài tới khoảng 6°50'B và từ khoảng 101°Đ đến 117°20'Đ. Phần lớn lãnh thổ nằm trong múi giờ thứ 7 (GMT+7).",
   r"<b>Phạm vi lãnh thổ</b> gồm vùng đất, vùng biển và vùng trời. <b>Vùng đất</b>: diện tích khoảng 331 nghìn km² (gồm đất liền và hải đảo); đường biên giới trên đất liền dài hơn 4 600 km, giáp Trung Quốc (khoảng 1 450 km), Lào (khoảng 2 340 km), Cam-pu-chia (khoảng 1 140 km); đường bờ biển dài khoảng 3 260 km từ Móng Cái đến Hà Tiên. <b>Vùng trời</b> là khoảng không gian bao trùm trên lãnh thổ đất liền và lãnh hải.",
   r"<b>Vùng biển</b> (theo Công ước của Liên hợp quốc về Luật biển năm 1982 và Luật Biển Việt Nam năm 2012), tính từ <b>đường cơ sở</b>: <b>nội thuỷ</b> (phía trong đường cơ sở); <b>lãnh hải</b> rộng 12 hải lí; <b>vùng tiếp giáp lãnh hải</b> rộng 12 hải lí tiếp theo (cách đường cơ sở 24 hải lí); <b>vùng đặc quyền kinh tế</b> hợp với lãnh hải thành vùng rộng 200 hải lí; <b>thềm lục địa</b> là đáy biển và lòng đất dưới đáy biển kéo dài tự nhiên của lục địa. 1 hải lí = 1 852 m. Vùng biển Việt Nam rộng khoảng 1 triệu km², có hai quần đảo xa bờ Hoàng Sa và Trường Sa.",
   r"<b>Ảnh hưởng của vị trí</b>: (1) <b>tự nhiên</b>: nằm trong vùng nội chí tuyến nên nhận lượng bức xạ lớn, khí hậu nhiệt đới; trong khu vực gió mùa châu Á và giáp Biển Đông nên có khí hậu ẩm, gió mùa; nằm nơi giao thoa các luồng di cư sinh vật nên sinh vật đa dạng; vành đai sinh khoáng Thái Bình Dương – Địa Trung Hải nên giàu khoáng sản; nhưng chịu nhiều thiên tai (bão, lũ, hạn hán). (2) <b>kinh tế – văn hoá – xã hội – quốc phòng</b>: nằm trên các tuyến hàng hải, hàng không quốc tế, thuận lợi giao lưu, hội nhập; có vị trí chiến lược về quốc phòng ở Đông Nam Á.",
   r"<b>Lưu ý hành chính</b>: từ ngày 01/7/2025, Việt Nam sắp xếp lại còn <b>34 đơn vị hành chính cấp tỉnh</b> (28 tỉnh và 6 thành phố trực thuộc trung ương: Hà Nội, Hải Phòng, Huế, Đà Nẵng, Thành phố Hồ Chí Minh, Cần Thơ) và tổ chức chính quyền địa phương hai cấp (tỉnh – xã). Khi đọc tài liệu cũ (63 tỉnh), cần đối chiếu tên tỉnh mới.",
  ], S(430, 170,
     R(10, 40, 26, 82, "s f2"), T(23, 140, "Đất liền", "t sm"),
     L(36, 30, 36, 112, "s a"), T(32, 22, "Đường cơ sở", "t sm a", "start"),
     T(414, 22, "Nội thuỷ: vùng nước phía trong đường cơ sở", "t sm g", "end"),
     R(36, 46, 44, 60, "s f1"), T(58, 80, "12 hl", "t sm"), T(62, 124, "Lãnh hải", "t sm"),
     R(80, 46, 44, 60, "s"), T(102, 80, "12 hl", "t sm"), T(112, 140, "Tiếp giáp", "t sm"),
     R(124, 46, 290, 60, "s f2"), T(269, 72, "Vùng đặc quyền kinh tế", "t b"), T(269, 92, "(cùng lãnh hải rộng 200 hải lí từ đường cơ sở)", "t sm"),
     Ar(36, 160, 414, 160, "s"), T(225, 154, "200 hải lí", "t sm"),
     cap="Các vùng biển của Việt Nam tính từ đường cơ sở (sơ đồ, không theo tỉ lệ)"),
  [(r"Xác định phạm vi các vùng biển", r"Mốc tính là đường cơ sở: lãnh hải 0–12 hải lí; vùng tiếp giáp 12–24 hải lí; vùng đặc quyền kinh tế đến 200 hải lí. Đổi hải lí ra km: nhân với 1,852.",
    [(r"Một tàu cá đang ở cách đường cơ sở 50 hải lí. Tàu đang ở vùng biển nào? Khoảng cách đó bằng bao nhiêu km?", [
      r"50 hải lí &gt; 24 hải lí nên tàu đã ra ngoài lãnh hải và vùng tiếp giáp lãnh hải.",
      r"50 hải lí &lt; 200 hải lí nên tàu ở trong vùng đặc quyền kinh tế.",
      r"Đổi: $50 \times 1{,}852 = 92{,}6$ km.",
      r"Vậy tàu ở vùng đặc quyền kinh tế, cách đường cơ sở khoảng 92,6 km."])]),
   (r"Giải thích ảnh hưởng của vị trí địa lí", r"Gắn từng đặc điểm vị trí (nội chí tuyến, gió mùa châu Á, giáp Biển Đông, nơi giao thoa sinh vật, vành đai sinh khoáng, đường giao thông quốc tế) với hệ quả tự nhiên hoặc kinh tế – xã hội tương ứng.",
    [(r"Vì sao thiên nhiên Việt Nam không bị khô hạn như nhiều nước cùng vĩ độ ở Tây Á, Bắc Phi?", [
      r"Các khu vực cùng vĩ độ ở Tây Á, Bắc Phi chịu ảnh hưởng của áp cao cận chí tuyến và gió Tín phong khô nên hình thành hoang mạc.",
      r"Việt Nam nằm trong khu vực gió mùa châu Á, giáp Biển Đông rộng lớn; các khối khí qua biển mang lại lượng mưa lớn và độ ẩm cao.",
      r"Vậy nhờ vị trí trong khu vực gió mùa và giáp biển, thiên nhiên Việt Nam mang tính nhiệt đới ẩm, không bị hoang mạc hoá."])]),
  ]),
 U(r"Bài 2. Thiên nhiên nhiệt đới ẩm gió mùa và ảnh hưởng đến sản xuất, đời sống", [
   r"<b>Khí hậu nhiệt đới ẩm gió mùa</b>: <b>tính nhiệt đới</b> – tổng bức xạ lớn, cân bằng bức xạ luôn dương, nhiệt độ trung bình năm trên 20°C (trừ vùng núi cao), số giờ nắng khoảng 1 400 – 3 000 giờ/năm; <b>tính ẩm</b> – lượng mưa trung bình năm 1 500 – 2 000 mm (sườn đón gió có thể 3 500 – 4 000 mm), độ ẩm không khí trên 80%, cân bằng ẩm luôn dương; <b>tính gió mùa</b> – một năm có hai mùa gió chính.",
   r"<b>Gió mùa mùa đông</b> (khoảng tháng 11 – tháng 4): khối khí lạnh từ áp cao Xi-bia thổi theo hướng đông bắc, tạo mùa đông lạnh ở miền Bắc (nửa đầu lạnh khô, nửa sau lạnh ẩm có mưa phùn); từ dãy Bạch Mã trở vào, Tín phong bán cầu Bắc chiếm ưu thế, gây mưa cho ven biển Trung Bộ và mùa khô ở Nam Bộ, Tây Nguyên. <b>Gió mùa mùa hạ</b> (khoảng tháng 5 – tháng 10): hướng tây nam (đầu mùa là khối khí nhiệt đới từ vịnh Ben-gan gây hiệu ứng phơn khô nóng cho Bắc Trung Bộ, Tây Bắc; giữa và cuối mùa là gió mùa Tây Nam từ bán cầu Nam, gây mưa lớn cho cả nước), ở Bắc Bộ gió thổi theo hướng đông nam.",
   r"<b>Các thành phần tự nhiên khác</b>: <b>địa hình</b> bị xâm thực mạnh ở đồi núi (đất trượt, đá lở, địa hình các-xtơ), bồi tụ nhanh ở đồng bằng hạ lưu sông (đồng bằng sông Hồng, sông Cửu Long lấn ra biển); <b>sông ngòi</b> dày đặc (khoảng 2 360 con sông dài từ 10 km trở lên), nhiều nước, giàu phù sa, chế độ nước theo mùa (mùa lũ – mùa cạn); <b>đất feralit</b> là loại đất chính ở vùng đồi núi (chua, màu đỏ vàng); <b>sinh vật</b>: rừng nhiệt đới ẩm gió mùa thường xanh là hệ sinh thái tiêu biểu.",
   r"<b>Ảnh hưởng đến sản xuất và đời sống</b>: thuận lợi – nhiệt ẩm dồi dào cho cây trồng phát triển quanh năm, thâm canh, tăng vụ, đa dạng cơ cấu cây trồng vật nuôi; phát triển lâm nghiệp, thuỷ sản, du lịch. Khó khăn – thời tiết thất thường, nhiều thiên tai (bão, lũ lụt, hạn hán, rét đậm rét hại, sương muối), sâu bệnh, ẩm cao làm khó bảo quản máy móc, nông sản; ảnh hưởng giao thông, sức khoẻ.",
  ], S(420, 200,
     bars(46, 160, 160, 120, [16.4, 17.0, 20.2, 23.7, 27.3, 28.8, 28.9, 28.2, 27.2, 24.6, 21.4, 18.2], ["1", "", "3", "", "5", "", "7", "", "9", "", "11", ""], vmax=30, gap=3, show=False),
     T(126, 185, "Hà Nội: TB năm ≈ 23,5°C", "t sm"),
     bars(246, 160, 160, 120, [25.8, 26.7, 27.9, 28.9, 28.3, 27.5, 27.1, 27.1, 26.8, 26.7, 26.4, 25.7], ["1", "", "3", "", "5", "", "7", "", "9", "", "11", ""], vmax=30, c="s f2", gap=3, show=False),
     T(326, 185, "TP. Hồ Chí Minh: TB năm ≈ 27°C", "t sm"),
     T(52, 30, "°C", "t sm", "start"), T(40, 44, "30", "t sm", "end"), T(36, 164, "0", "t sm", "end"),
     T(126, 20, "biên độ ≈ 12,5°C", "t sm a"), T(326, 20, "biên độ ≈ 3°C", "t sm a"),
     cap="Nhiệt độ trung bình các tháng (giá trị trung bình nhiều năm, làm tròn)"),
  [(r"Nhận xét và giải thích chế độ nhiệt", r"Tính nhiệt độ trung bình năm, biên độ nhiệt năm (tháng cao nhất – tháng thấp nhất), số tháng dưới 20°C ⇒ giải thích bằng vĩ độ và ảnh hưởng của gió mùa Đông Bắc.",
    [(r"Hà Nội: nhiệt độ tháng 1 là 16,4°C, tháng 7 là 28,9°C; TP. Hồ Chí Minh: tháng 12 là 25,7°C, tháng 4 là 28,9°C. Tính biên độ nhiệt năm và giải thích sự khác nhau.", [
      r"Hà Nội: $28{,}9 - 16{,}4 = 12{,}5$°C; TP. Hồ Chí Minh: $28{,}9 - 25{,}7 = 3{,}2$°C.",
      r"Hà Nội ở vĩ độ cao hơn, chịu ảnh hưởng mạnh của gió mùa Đông Bắc nên mùa đông lạnh, biên độ lớn.",
      r"TP. Hồ Chí Minh gần xích đạo, ít chịu gió mùa Đông Bắc, góc nhập xạ lớn quanh năm nên nóng quanh năm, biên độ nhỏ.",
      r"Vậy biên độ nhiệt năm của Hà Nội (12,5°C) lớn gấp gần 4 lần TP. Hồ Chí Minh (3,2°C) do khác nhau về vĩ độ và ảnh hưởng của gió mùa Đông Bắc."])]),
   (r"Xác định ảnh hưởng của gió mùa theo mùa và vùng", r"Xác định thời gian, nguồn gốc, hướng gió ⇒ tính chất (lạnh/nóng, khô/ẩm) ⇒ hệ quả với từng vùng (mưa, khô, rét, phơn).",
    [(r"Vì sao đầu mùa hạ, vùng đồng bằng ven biển Bắc Trung Bộ có thời tiết khô nóng?", [
      r"Đầu mùa hạ, khối khí nhiệt đới ẩm từ vịnh Ben-gan theo hướng tây nam xâm nhập vào nước ta.",
      r"Khối khí vượt dãy Trường Sơn Bắc, gây mưa ở sườn tây; khi xuống sườn đông, không khí bị đốt nóng, độ ẩm giảm (hiệu ứng phơn).",
      r"Vậy đồng bằng ven biển Bắc Trung Bộ khô nóng (gió Lào) do hiệu ứng phơn của gió tây nam khi vượt dãy Trường Sơn."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 2. Sự phân hoá thiên nhiên; tài nguyên và môi trường", [
  r"Thiên nhiên Việt Nam phân hoá theo chiều Bắc – Nam (ranh giới dãy Bạch Mã), theo chiều Đông – Tây và theo độ cao (ba đai cao); hình thành ba miền địa lí tự nhiên.",
  r"Tài nguyên đất, nước, rừng, sinh vật, khoáng sản cần được sử dụng hợp lí; bảo vệ môi trường, phòng chống thiên tai và ứng phó với biến đổi khí hậu là nhiệm vụ cấp bách.",
 ], [
 U(r"Bài 3. Sự phân hoá đa dạng của thiên nhiên", [
   r"<b>Phân hoá theo chiều Bắc – Nam</b> (do vĩ độ và gió mùa Đông Bắc), ranh giới là dãy Bạch Mã (khoảng 16°B). <b>Phần lãnh thổ phía Bắc</b>: thiên nhiên nhiệt đới ẩm gió mùa có mùa đông lạnh; nhiệt độ trung bình năm trên 20°C, có 2 – 3 tháng nhiệt độ dưới 18°C, biên độ nhiệt năm lớn; cảnh quan tiêu biểu là đới rừng nhiệt đới gió mùa, có thêm loài cận nhiệt, ôn đới. <b>Phần lãnh thổ phía Nam</b>: thiên nhiên cận xích đạo gió mùa; nhiệt độ trung bình năm trên 25°C, không có tháng nào dưới 20°C, biên độ nhỏ, hai mùa mưa – khô rõ rệt; cảnh quan đới rừng cận xích đạo gió mùa, nhiều loài nhiệt đới, xích đạo.",
   r"<b>Phân hoá theo chiều Đông – Tây</b> (do địa hình và tác động của biển, gió mùa): <b>vùng biển và thềm lục địa</b> (thềm lục địa phía bắc và phía nam mở rộng, nông; miền Trung thu hẹp, sâu); <b>vùng đồng bằng ven biển</b> (Bắc Bộ, Nam Bộ rộng, bằng phẳng; Trung Bộ hẹp ngang, bị chia cắt, nhiều cồn cát, đầm phá); <b>vùng đồi núi</b> (phân hoá phức tạp: Đông Bắc lạnh sớm, mùa đông kéo dài; Tây Bắc mùa đông ngắn hơn nhưng lạnh ở vùng núi cao; Đông Trường Sơn mưa vào thu – đông, Tây Nguyên mưa vào mùa hạ).",
   r"<b>Phân hoá theo độ cao</b> (do nhiệt độ giảm và lượng mưa, độ ẩm thay đổi theo độ cao): (1) <b>đai nhiệt đới gió mùa</b> – miền Bắc dưới 600 – 700 m, miền Nam dưới 900 – 1 000 m; đất phù sa, feralit; rừng nhiệt đới. (2) <b>đai cận nhiệt đới gió mùa trên núi</b> – từ giới hạn trên đến khoảng 2 600 m; đất feralit có mùn, đất mùn; rừng cận nhiệt lá rộng, lá kim. (3) <b>đai ôn đới gió mùa trên núi</b> – trên 2 600 m, chỉ có ở dãy Hoàng Liên Sơn; đất mùn thô; thực vật ôn đới (đỗ quyên, lãnh sam, thiết sam).",
   r"<b>Ba miền địa lí tự nhiên</b>: (1) <b>Miền Bắc và Đông Bắc Bắc Bộ</b> – đồi núi thấp, các dãy núi hình cánh cung, mùa đông lạnh nhất nước; (2) <b>Miền Tây Bắc và Bắc Trung Bộ</b> – địa hình cao nhất nước, núi hướng tây bắc – đông nam, có đủ ba đai cao; (3) <b>Miền Nam Trung Bộ và Nam Bộ</b> – khí hậu cận xích đạo, có các khối núi cổ, cao nguyên badan, đồng bằng châu thổ rộng lớn. <b>Thực hành</b> (Bài 4): viết báo cáo về sự phân hoá tự nhiên theo dàn ý: biểu hiện ⇒ nguyên nhân ⇒ ý nghĩa với sản xuất.",
  ], S(440, 200,
     P([(14, 180), (80, 140), (140, 30), (190, 110), (236, 180)], "s f2"),
     L(50, 158, 222, 158, "s d"), L(118, 70, 166, 70, "s d"),
     T(125, 174, "nhiệt đới", "t sm b"), T(140, 120, "cận nhiệt", "t sm b"), T(156, 48, "ôn đới", "t sm b", "start"),
     T(250, 48, "Đai ôn đới gió mùa trên núi", "t sm b", "start"), T(250, 64, "trên 2 600 m (Hoàng Liên Sơn)", "t sm", "start"),
     T(250, 104, "Đai cận nhiệt đới gió mùa", "t sm b", "start"), T(250, 120, "trên núi: đến khoảng 2 600 m", "t sm", "start"),
     T(250, 150, "Đai nhiệt đới gió mùa", "t sm b", "start"), T(250, 166, "miền Bắc: dưới 600 – 700 m", "t sm", "start"), T(250, 182, "miền Nam: dưới 900 – 1 000 m", "t sm", "start"),
     cap="Ba đai cao (đai ôn đới chỉ có ở dãy Hoàng Liên Sơn)"),
  [(r"Phân biệt thiên nhiên hai phần lãnh thổ Bắc – Nam", r"So sánh theo các tiêu chí: nhiệt độ trung bình năm, số tháng lạnh dưới 18°C, biên độ nhiệt, mùa, cảnh quan ⇒ nguyên nhân: vĩ độ, gió mùa Đông Bắc, dãy Bạch Mã chắn gió.",
    [(r"Huế có nhiệt độ trung bình năm khoảng 25,2°C, tháng 1 khoảng 20°C; Quy Nhơn khoảng 26,8°C, tháng 1 khoảng 23°C. Giải thích vì sao mùa đông ở Huế lạnh hơn rõ rệt.", [
      r"Huế nằm ở phía bắc dãy Bạch Mã, vẫn chịu ảnh hưởng (đã suy yếu) của gió mùa Đông Bắc.",
      r"Quy Nhơn nằm ở phía nam dãy Bạch Mã, gió mùa Đông Bắc bị chặn lại, vĩ độ thấp hơn nên nhận nhiều nhiệt hơn.",
      r"Vậy dãy Bạch Mã là ranh giới khí hậu: phía bắc còn có mùa đông lạnh, phía nam nóng quanh năm, nên Huế có tháng 1 lạnh hơn Quy Nhơn."])]),
   (r"Xác định đai cao theo độ cao và vị trí", r"Miền Bắc: dưới 600 – 700 m ⇒ nhiệt đới; miền Nam: dưới 900 – 1 000 m ⇒ nhiệt đới; đến 2 600 m ⇒ cận nhiệt; trên 2 600 m ⇒ ôn đới (chỉ Hoàng Liên Sơn).",
    [(r"Xác định đai cao của: Sa Pa (khoảng 1 600 m, Tây Bắc), Đà Lạt (khoảng 1 500 m, Tây Nguyên), đỉnh Phan-xi-păng (3 143 m).", [
      r"Sa Pa 1 600 m &gt; 600 – 700 m và &lt; 2 600 m ⇒ đai cận nhiệt đới gió mùa trên núi.",
      r"Đà Lạt 1 500 m &gt; 900 – 1 000 m và &lt; 2 600 m ⇒ đai cận nhiệt đới gió mùa trên núi.",
      r"Phan-xi-păng 3 143 m &gt; 2 600 m ⇒ đai ôn đới gió mùa trên núi.",
      r"Vậy Sa Pa và Đà Lạt thuộc đai cận nhiệt, đỉnh Phan-xi-păng thuộc đai ôn đới gió mùa trên núi."])]),
  ]),
 U(r"Bài 5. Vấn đề sử dụng hợp lí tài nguyên thiên nhiên và bảo vệ môi trường", [
   r"<b>Tài nguyên đất</b>: tổng diện tích tự nhiên khoảng 33,1 triệu ha; đất nông nghiệp (gồm đất sản xuất nông nghiệp, lâm nghiệp, nuôi trồng thuỷ sản…) chiếm phần lớn. Vấn đề: thoái hoá đất (xói mòn ở đồi núi, nhiễm mặn, nhiễm phèn ở đồng bằng, hoang mạc hoá ở Nam Trung Bộ), đất nông nghiệp bị thu hẹp do đô thị hoá. Giải pháp: quy hoạch sử dụng đất, chống xói mòn (trồng rừng, ruộng bậc thang, nông – lâm kết hợp), cải tạo đất mặn, phèn, bón phân hợp lí.",
   r"<b>Tài nguyên rừng</b>: diện tích rừng khoảng 14,9 triệu ha, tỉ lệ che phủ rừng khoảng 42% (năm 2023), tăng mạnh so với năm 1983 (khoảng 7,2 triệu ha, che phủ 22%), nhưng chất lượng rừng tự nhiên còn thấp, rừng giàu ít. Rừng gồm ba loại theo mục đích sử dụng: <b>rừng đặc dụng</b> (vườn quốc gia, khu bảo tồn), <b>rừng phòng hộ</b> (đầu nguồn, ven biển), <b>rừng sản xuất</b>. <b>Đa dạng sinh học</b> cao nhưng suy giảm: nhiều loài nguy cấp, hệ sinh thái rừng ngập mặn, rạn san hô bị thu hẹp ⇒ mở rộng hệ thống vườn quốc gia, khu bảo tồn; thực thi Luật Lâm nghiệp (2017), Luật Đa dạng sinh học (2008).",
   r"<b>Tài nguyên nước</b>: tổng lượng nước mặt khoảng 840 tỉ m³/năm, nhưng khoảng 60% bắt nguồn từ ngoài lãnh thổ; phân bố không đều theo mùa và vùng (mùa khô thiếu nước, xâm nhập mặn ở Đồng bằng sông Cửu Long), ô nhiễm nước ở đô thị, khu công nghiệp. <b>Khoáng sản</b>: đa dạng (than, dầu khí, bô-xít, sắt, a-pa-tit, đá vôi…) nhưng phần lớn trữ lượng nhỏ, phân tán; cần khai thác tiết kiệm, chế biến sâu, phục hồi môi trường sau khai thác.",
   r"<b>Bảo vệ môi trường</b>: các vấn đề lớn là ô nhiễm (nước, không khí ở đô thị lớn, rác thải nhựa), suy giảm tài nguyên và <b>biến đổi khí hậu</b> (nhiệt độ tăng, nước biển dâng, thiên tai cực đoan). Giải pháp: hoàn thiện pháp luật (Luật Bảo vệ môi trường năm 2020), phát triển kinh tế tuần hoàn, năng lượng tái tạo, cam kết phát thải ròng bằng 0 vào năm 2050; phòng chống thiên tai theo phương châm “bốn tại chỗ” (chỉ huy, lực lượng, vật tư – phương tiện, hậu cần tại chỗ).",
  ], S(420, 190,
     bars(50, 150, 340, 110, [7.2, 9.2, 10.9, 13.4, 14.6, 14.9], ["1983", "1995", "2000", "2010", "2020", "2023"], vmax=16, gap=22),
     T(16, 34, "triệu ha", "t sm", "start"),
     T(220, 180, "Diện tích rừng của Việt Nam (triệu ha, số liệu làm tròn)", "t sm"),
     cap="Diện tích rừng phục hồi mạnh từ năm 1983 đến nay"),
  [(r"Tính và nhận xét tỉ lệ che phủ rừng", r"Tỉ lệ che phủ (%) = diện tích rừng / diện tích tự nhiên × 100%. So sánh các năm, chú ý phân biệt tăng về diện tích với chất lượng rừng.",
    [(r"Năm 2023 diện tích rừng nước ta khoảng 14,86 triệu ha (tính cả rừng trồng chưa khép tán, tỉ lệ che phủ công bố khoảng 42%); diện tích tự nhiên khoảng 33,1 triệu ha. Tính tỉ lệ diện tích rừng so với diện tích tự nhiên và nhận xét so với năm 1983 (22%).", [
      r"Tỉ lệ $= \dfrac{14{,}86}{33{,}1} \times 100\% \approx 44{,}9\%$ (con số công bố 42% chỉ tính rừng đã đủ tiêu chí che phủ).",
      r"So với năm 1983 (22%), tỉ lệ che phủ đã tăng gần gấp đôi nhờ trồng rừng, giao đất giao rừng, bảo vệ rừng.",
      r"Tuy vậy, rừng giàu và rừng nguyên sinh còn ít, nhiều rừng trồng có giá trị đa dạng sinh học thấp.",
      r"Vậy diện tích rừng tương đương khoảng 45% diện tích tự nhiên (che phủ công bố 42%), tăng mạnh về lượng nhưng cần nâng cao chất lượng rừng."])]),
   (r"Đề xuất giải pháp cho một vấn đề môi trường", r"Xác định vấn đề ⇒ nguyên nhân (tự nhiên, con người) ⇒ giải pháp theo nhóm: pháp luật – kĩ thuật – kinh tế – tuyên truyền, hợp tác quốc tế.",
    [(r"Đề xuất giải pháp ứng phó với xâm nhập mặn mùa khô ở Đồng bằng sông Cửu Long.", [
      r"Nguyên nhân: mùa khô kéo dài, lượng nước thượng nguồn sông Mê Công giảm, nước biển dâng, khai thác nước ngầm quá mức.",
      r"Giải pháp kĩ thuật: xây cống ngăn mặn, hồ trữ nước ngọt; chuyển đổi cơ cấu cây trồng, vật nuôi (lúa – tôm, giống lúa chịu mặn).",
      r"Giải pháp quản lí: dự báo mặn, điều chỉnh lịch thời vụ, hợp tác với các nước trong Ủy hội sông Mê Công.",
      r"Vậy cần kết hợp công trình thuỷ lợi, chuyển đổi sản xuất thích ứng và hợp tác quốc tế để ứng phó với xâm nhập mặn."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 3. Địa lí dân cư", [
  r"Việt Nam đông dân (khoảng 100,3 triệu người năm 2023), nhiều dân tộc, gia tăng dân số đã giảm, cơ cấu dân số vàng nhưng đang già hoá; dân cư phân bố chưa hợp lí.",
  r"Nguồn lao động dồi dào, chất lượng đang nâng lên; cơ cấu lao động chuyển dịch theo hướng công nghiệp hoá; đô thị hoá diễn ra nhanh nhưng tỉ lệ dân thành thị còn thấp.",
 ], [
 U(r"Bài 6. Dân số Việt Nam", [
   r"<b>Quy mô và gia tăng</b>: dân số khoảng 100,3 triệu người (năm 2023), đứng thứ 3 Đông Nam Á, khoảng thứ 15 thế giới. Theo các cuộc tổng điều tra: 1979 – 52,7 triệu; 1989 – 64,4 triệu; 1999 – 76,3 triệu; 2009 – 86,0 triệu; 2019 – 96,2 triệu. Tỉ lệ gia tăng dân số tự nhiên đã giảm mạnh (khoảng 2,6% giai đoạn 1979 – 1989, xuống dưới 1% những năm gần đây) nhờ chính sách dân số; nhưng mỗi năm dân số vẫn tăng gần 1 triệu người do quy mô lớn. Tổng tỉ suất sinh khoảng 1,96 con/phụ nữ (2023), thấp hơn mức sinh thay thế (2,1).",
   r"<b>Cơ cấu dân số</b>: (1) theo tuổi – nước ta đang trong thời kì <b>cơ cấu dân số vàng</b> (từ khoảng năm 2007, số người 15 – 64 tuổi gấp đôi số người phụ thuộc) và bắt đầu <b>già hoá</b> (năm 2019: 0 – 14 tuổi khoảng 24,3%, 15 – 64 tuổi khoảng 68,0%, từ 65 tuổi khoảng 7,7%). (2) theo giới – tương đối cân bằng, nhưng <b>tỉ số giới tính khi sinh</b> cao (khoảng 111 – 112 bé trai/100 bé gái). (3) theo dân tộc – 54 dân tộc, người Kinh khoảng 85,3% (2019), các dân tộc thiểu số sống chủ yếu ở trung du, miền núi.",
   r"<b>Phân bố dân cư</b>: mật độ trung bình khoảng 300 người/km² (2023), thuộc loại cao trên thế giới; phân bố <b>không đều</b>: đồng bằng, ven biển đông đúc (Đồng bằng sông Hồng trên 1 000 người/km²), trung du, miền núi thưa thớt (Tây Nguyên, Tây Bắc dưới 120 người/km²); giữa thành thị (khoảng 38%) và nông thôn (khoảng 62%). Nguyên nhân: điều kiện tự nhiên, lịch sử khai thác lãnh thổ, trình độ phát triển kinh tế.",
   r"<b>Ảnh hưởng và chiến lược</b>: dân số đông tạo nguồn lao động và thị trường lớn, nhưng gây sức ép lên việc làm, tài nguyên, môi trường, chất lượng sống; già hoá đặt ra vấn đề an sinh xã hội. Chiến lược Dân số Việt Nam đến năm 2030: duy trì mức sinh thay thế, đưa tỉ số giới tính khi sinh về mức cân bằng tự nhiên, tận dụng cơ cấu dân số vàng, thích ứng với già hoá, phân bố dân cư hợp lí, nâng cao chất lượng dân số.",
  ], S(420, 190,
     bars(50, 150, 340, 110, [52.7, 64.4, 76.3, 86.0, 96.2, 100.3], ["1979", "1989", "1999", "2009", "2019", "2023"], vmax=110, gap=22),
     T(16, 34, "triệu người", "t sm", "start"),
     T(220, 180, "Dân số Việt Nam qua các năm (triệu người)", "t sm"),
     cap="Quy mô dân số tăng liên tục nhưng tốc độ tăng chậm dần"),
  [(r"Tính tốc độ tăng và tỉ lệ gia tăng dân số", r"Tốc độ tăng (lần hoặc %) = giá trị năm sau / năm gốc. Tỉ lệ gia tăng tự nhiên (%) = tỉ suất sinh thô – tỉ suất tử thô (‰) chia 10. Tỉ lệ tăng trung bình năm ≈ (số tăng / số năm) / dân số đầu kì × 100%.",
    [(r"Năm 2023 tỉ suất sinh thô khoảng 15,7‰, tỉ suất tử thô khoảng 6,2‰. Tính tỉ lệ gia tăng dân số tự nhiên. Dân số năm 2009 là 86,0 triệu, năm 2019 là 96,2 triệu: trung bình mỗi năm tăng bao nhiêu?", [
      r"Tỉ lệ gia tăng tự nhiên $= \dfrac{15{,}7 - 6{,}2}{10} = 0{,}95\%$.",
      r"Số dân tăng giai đoạn 2009 – 2019: $96{,}2 - 86{,}0 = 10{,}2$ triệu người.",
      r"Trung bình mỗi năm: $10{,}2 : 10 = 1{,}02$ triệu người.",
      r"Vậy tỉ lệ gia tăng tự nhiên khoảng 0,95% và giai đoạn 2009 – 2019 dân số tăng trung bình khoảng 1 triệu người/năm."])]),
   (r"Nhận xét cơ cấu dân số theo tuổi", r"So sánh tỉ trọng ba nhóm tuổi qua các năm: nhóm 0 – 14 giảm, nhóm 65+ tăng ⇒ già hoá; nhóm 15 – 64 lớn ⇒ cơ cấu dân số vàng. Nêu thuận lợi – khó khăn.",
    [(r"Cơ cấu dân số theo tuổi (%): năm 1999 – 33,1; 61,1; 5,8 và năm 2019 – 24,3; 68,0; 7,7 (lần lượt 0 – 14; 15 – 64; 65+). Nhận xét.", [
      r"Nhóm 0 – 14 tuổi giảm 8,8 điểm phần trăm; nhóm 65+ tăng 1,9 điểm phần trăm ⇒ dân số đang già hoá.",
      r"Nhóm 15 – 64 tuổi tăng lên 68,0% ⇒ tỉ số phụ thuộc thấp, đang trong thời kì cơ cấu dân số vàng.",
      r"Vậy cơ cấu dân số chuyển từ trẻ sang vàng và đang già hoá: cần tận dụng nguồn lao động dồi dào và chuẩn bị an sinh cho người cao tuổi."])]),
  ]),
 U(r"Bài 7. Lao động và việc làm", [
   r"<b>Nguồn lao động</b>: lực lượng lao động từ 15 tuổi trở lên khoảng 52,4 triệu người (năm 2023), mỗi năm tăng thêm khoảng nửa triệu. <b>Mặt mạnh</b>: dồi dào, cần cù, sáng tạo, có kinh nghiệm sản xuất nông – lâm – ngư nghiệp, tiếp thu nhanh khoa học – kĩ thuật; chất lượng ngày càng nâng lên. <b>Hạn chế</b>: tỉ lệ lao động qua đào tạo có bằng cấp, chứng chỉ còn thấp (khoảng 27% năm 2023), thiếu lao động trình độ cao, tác phong công nghiệp và thể lực còn hạn chế; phân bố tập trung ở đồng bằng, đô thị.",
   r"<b>Cơ cấu lao động</b>: (1) theo ngành – giảm tỉ trọng nông – lâm – thuỷ sản (khoảng 49,5% năm 2010 xuống khoảng 26,9% năm 2023), tăng công nghiệp – xây dựng (khoảng 21,0% lên 33,4%) và dịch vụ (khoảng 29,5% lên 39,7%); (2) theo thành phần kinh tế – khu vực ngoài Nhà nước chiếm phần lớn (khoảng 80%), khu vực có vốn đầu tư nước ngoài tăng nhanh; (3) theo thành thị – nông thôn – lao động nông thôn vẫn chiếm khoảng 60% nhưng đang giảm.",
   r"<b>Việc làm</b>: tỉ lệ thất nghiệp chung thấp (khoảng 2,3% năm 2023), ở thành thị cao hơn nông thôn; tình trạng thiếu việc làm phổ biến hơn ở nông thôn do tính mùa vụ; thu nhập còn thấp, nhiều lao động phi chính thức. <b>Hướng giải quyết</b>: phân bố lại dân cư và lao động, đa dạng hoá hoạt động sản xuất (nghề thủ công, dịch vụ ở nông thôn), thu hút đầu tư, đẩy mạnh đào tạo nghề, giáo dục hướng nghiệp, xuất khẩu lao động có tổ chức, hỗ trợ khởi nghiệp.",
  ], S(420, 200,
     stack(20, 160, 210, 130, [[49.5, 21.0, 29.5], [26.9, 33.4, 39.7]], [], ["2010", "2023"]),
     R(250, 50, 14, 14, "s f1"), T(270, 61, "Nông – lâm – thuỷ sản", "t sm", "start"),
     R(250, 76, 14, 14, "s f2"), T(270, 87, "Công nghiệp – xây dựng", "t sm", "start"),
     R(250, 102, 14, 14, "s"), T(270, 113, "Dịch vụ", "t sm", "start"),
     T(210, 192, "Cơ cấu lao động đang làm việc theo ngành (%)", "t sm"),
     cap="Lao động chuyển dịch từ nông nghiệp sang công nghiệp và dịch vụ"),
  [(r"Nhận xét sự chuyển dịch cơ cấu lao động", r"Tính mức thay đổi (điểm phần trăm) của từng khu vực ⇒ xu hướng ⇒ giải thích bằng công nghiệp hoá, đô thị hoá, năng suất lao động nông nghiệp tăng.",
    [(r"Cơ cấu lao động theo ngành năm 2010 và 2023 (%): nông – lâm – thuỷ sản 49,5 và 26,9; công nghiệp – xây dựng 21,0 và 33,4; dịch vụ 29,5 và 39,7. Nhận xét và giải thích.", [
      r"Nông – lâm – thuỷ sản giảm $49{,}5 - 26{,}9 = 22{,}6$ điểm phần trăm.",
      r"Công nghiệp – xây dựng tăng 12,4 điểm phần trăm; dịch vụ tăng 10,2 điểm phần trăm.",
      r"Nguyên nhân: công nghiệp hoá, hiện đại hoá, thu hút đầu tư nước ngoài, đô thị hoá, cơ giới hoá nông nghiệp giải phóng lao động.",
      r"Vậy cơ cấu lao động chuyển dịch tích cực theo hướng công nghiệp hoá, nhưng tỉ trọng lao động nông nghiệp vẫn còn cao (hơn 1/4)."])]),
  ]),
 U(r"Bài 8. Đô thị hoá", [
   r"<b>Đặc điểm đô thị hoá ở Việt Nam</b>: (1) diễn ra từ lâu (thành Cổ Loa thế kỉ III TCN là đô thị đầu tiên) nhưng chậm, trình độ còn thấp; (2) <b>tỉ lệ dân thành thị tăng</b>: khoảng 19,5% (1990), 24,1% (2000), 30,5% (2010), 34,4% (2019), 38,1% (2023) – vẫn thấp hơn trung bình thế giới (khoảng 57%); (3) phân bố đô thị không đều, tập trung ở Đồng bằng sông Hồng và Đông Nam Bộ; (4) lối sống thành thị lan toả về nông thôn; cơ sở hạ tầng đô thị được nâng cấp nhưng chưa theo kịp tốc độ gia tăng dân số đô thị.",
   r"<b>Mạng lưới đô thị</b>: năm 2023 có khoảng 900 đô thị, được phân thành 6 loại: <b>loại đặc biệt</b> (Hà Nội, TP. Hồ Chí Minh), loại I, II, III, IV, V dựa vào vị trí, chức năng, quy mô dân số, mật độ dân số, tỉ lệ lao động phi nông nghiệp, trình độ hạ tầng. Theo cấp quản lí, đô thị gồm thành phố trực thuộc trung ương, thành phố thuộc tỉnh, thị xã, thị trấn. Lưu ý: từ 01/7/2025, nước ta có 6 thành phố trực thuộc trung ương (Hà Nội, Hải Phòng, Huế, Đà Nẵng, TP. Hồ Chí Minh, Cần Thơ) và bỏ cấp huyện nên hệ thống đơn vị hành chính đô thị đang được sắp xếp lại.",
   r"<b>Ảnh hưởng của đô thị hoá</b>: tích cực – thúc đẩy chuyển dịch cơ cấu kinh tế, tạo việc làm, tăng thu nhập; đô thị đóng góp phần lớn GDP, là thị trường tiêu thụ và nơi tập trung lao động kĩ thuật, khoa học – công nghệ. Tiêu cực – nếu tự phát gây quá tải hạ tầng, ùn tắc giao thông, ô nhiễm môi trường, thiếu nhà ở, thất nghiệp, tệ nạn xã hội. <b>Giải pháp</b>: quy hoạch đô thị đồng bộ, phát triển đô thị xanh, thông minh, gắn đô thị hoá với công nghiệp hoá, phát triển kinh tế nông thôn để hạn chế di cư tự phát.",
  ], S(420, 190,
     lines2(60, 150, 320, 110, ["1990", "2000", "2010", "2019", "2023"], [19.5, 24.1, 30.5, 34.4, 38.1], [], 40, 10)[0],
     T(70, 88, "19,5", "t sm a", "start"), T(140, 74, "24,1", "t sm a"), T(220, 57, "30,5", "t sm a"), T(300, 46, "34,4", "t sm a"), T(380, 36, "38,1", "t sm a"),
     T(20, 30, "%", "t sm", "start"),
     T(220, 182, "Tỉ lệ dân thành thị của Việt Nam (%)", "t sm"),
     cap="Tỉ lệ dân thành thị tăng liên tục nhưng còn thấp"),
  [(r"Tính tỉ lệ dân thành thị và nhận xét", r"Tỉ lệ dân thành thị (%) = dân số thành thị / tổng dân số × 100%. So sánh các năm và với thế giới; liên hệ trình độ công nghiệp hoá.",
    [(r"Năm 2023, dân số thành thị khoảng 38,2 triệu người, tổng dân số khoảng 100,3 triệu người. Tính tỉ lệ dân thành thị và nhận xét.", [
      r"Tỉ lệ $= \dfrac{38{,}2}{100{,}3} \times 100\% \approx 38{,}1\%$.",
      r"So với năm 2010 (30,5%) tăng khoảng 7,6 điểm phần trăm, cho thấy đô thị hoá đang đẩy nhanh.",
      r"Nhưng vẫn thấp hơn mức trung bình thế giới (khoảng 57%) do nông nghiệp còn thu hút nhiều lao động.",
      r"Vậy tỉ lệ dân thành thị khoảng 38,1%: đô thị hoá tăng nhanh nhưng trình độ còn thấp."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 4. Chuyển dịch cơ cấu kinh tế", [
  r"Cơ cấu kinh tế chuyển dịch theo hướng công nghiệp hoá, hiện đại hoá: giảm tỉ trọng nông – lâm – thuỷ sản, tăng công nghiệp – xây dựng và dịch vụ.",
  r"Chuyển dịch diễn ra theo ba mặt: ngành kinh tế, thành phần kinh tế và lãnh thổ kinh tế.",
 ], [
 U(r"Bài 10. Chuyển dịch cơ cấu kinh tế", [
   r"<b>Ý nghĩa</b>: chuyển dịch cơ cấu kinh tế hợp lí giúp tăng trưởng nhanh, bền vững, khai thác hiệu quả nguồn lực, hội nhập quốc tế; là tiền đề để thực hiện mục tiêu đến năm 2045 trở thành nước phát triển, thu nhập cao. Quy mô GDP năm 2023 khoảng 430 tỉ USD; tốc độ tăng GDP giai đoạn 2011 – 2023 trung bình khoảng 6%/năm.",
   r"<b>Chuyển dịch cơ cấu ngành</b>: tỉ trọng nông – lâm – thuỷ sản giảm (khoảng 15,4% năm 2010 xuống khoảng 12,0% năm 2023), công nghiệp – xây dựng tăng (khoảng 33,0% lên 37,1%), dịch vụ tăng (khoảng 40,6% lên 42,5%); phần còn lại là thuế sản phẩm trừ trợ cấp sản phẩm. Trong từng ngành cũng chuyển dịch: nông nghiệp tăng tỉ trọng thuỷ sản, chăn nuôi; công nghiệp tăng chế biến, chế tạo, giảm khai khoáng; dịch vụ phát triển tài chính, du lịch, logistics, kinh tế số.",
   r"<b>Chuyển dịch cơ cấu thành phần kinh tế</b>: kinh tế Nhà nước giữ vai trò chủ đạo (khoảng 1/5 GDP), kinh tế ngoài Nhà nước (tư nhân, cá thể, tập thể) chiếm tỉ trọng lớn nhất (khoảng một nửa GDP) và được xác định là động lực quan trọng; khu vực có vốn đầu tư nước ngoài (FDI) tăng nhanh (khoảng 1/5 GDP), chiếm khoảng 70% kim ngạch xuất khẩu. <b>Chuyển dịch cơ cấu lãnh thổ</b>: hình thành các vùng động lực, vùng kinh tế trọng điểm, khu công nghiệp, khu kinh tế ven biển, khu công nghệ cao; vùng chuyên canh nông nghiệp; các đô thị lớn trở thành trung tâm tăng trưởng.",
  ], S(420, 200,
     stack(30, 160, 230, 130, [[15.4, 33.0, 40.6, 11.0], [12.0, 37.1, 42.5, 8.4]], [], ["2010", "2023"]),
     R(278, 40, 14, 14, "s f1"), T(298, 51, "Nông – lâm – thuỷ sản", "t sm", "start"),
     R(278, 64, 14, 14, "s f2"), T(298, 75, "CN – xây dựng", "t sm", "start"),
     R(278, 88, 14, 14, "s"), T(298, 99, "Dịch vụ", "t sm", "start"),
     R(278, 112, 14, 14, "s g"), T(298, 123, "Thuế SP trừ trợ cấp", "t sm", "start"),
     T(145, 192, "Cơ cấu GDP theo ngành (%, làm tròn)", "t sm"),
     cap="Chuyển dịch cơ cấu GDP theo ngành, 2010 và 2023"),
  [(r"Chọn biểu đồ và nhận xét cơ cấu kinh tế", r"Thể hiện cơ cấu ở 1–2 năm ⇒ biểu đồ tròn; 3 năm trở lên ⇒ biểu đồ miền hoặc cột chồng 100%. Nhận xét: ngành lớn nhất, xu hướng tăng/giảm, mức thay đổi (điểm %).",
    [(r"Cơ cấu GDP năm 2010 và 2023 (%): nông – lâm – thuỷ sản 15,4 và 12,0; công nghiệp – xây dựng 33,0 và 37,1; dịch vụ 40,6 và 42,5; thuế sản phẩm trừ trợ cấp 11,0 và 8,4. Chọn biểu đồ và nhận xét.", [
      r"Hai năm, thể hiện cơ cấu ⇒ biểu đồ tròn (hai hình tròn) hoặc cột chồng 100%.",
      r"Nông – lâm – thuỷ sản giảm 3,4 điểm %; công nghiệp – xây dựng tăng 4,1 điểm %; dịch vụ tăng 1,9 điểm % và luôn lớn nhất.",
      r"Xu hướng phù hợp với công nghiệp hoá, hiện đại hoá; tuy vậy tốc độ chuyển dịch còn chậm.",
      r"Vậy nên vẽ biểu đồ tròn; cơ cấu kinh tế chuyển dịch theo hướng giảm khu vực I, tăng khu vực II và III."])]),
   (r"Xác định mặt chuyển dịch cơ cấu kinh tế", r"Ngành (nông nghiệp – công nghiệp – dịch vụ); thành phần (Nhà nước – ngoài Nhà nước – FDI); lãnh thổ (vùng, khu công nghiệp, vùng chuyên canh).",
    [(r"Các hiện tượng sau thể hiện mặt chuyển dịch nào: (1) tỉ trọng khu vực FDI trong xuất khẩu tăng; (2) hình thành nhiều khu kinh tế ven biển; (3) tỉ trọng thuỷ sản trong nông nghiệp tăng?", [
      r"(1) Liên quan đến thành phần sở hữu ⇒ chuyển dịch cơ cấu thành phần kinh tế.",
      r"(2) Liên quan đến không gian phân bố sản xuất ⇒ chuyển dịch cơ cấu lãnh thổ.",
      r"(3) Thay đổi trong nội bộ ngành nông – lâm – thuỷ sản ⇒ chuyển dịch cơ cấu ngành.",
      r"Vậy (1) thành phần kinh tế, (2) lãnh thổ, (3) ngành kinh tế."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 5. Địa lí các ngành kinh tế – Nông nghiệp, lâm nghiệp, thuỷ sản", [
  r"Nông nghiệp nước ta có nhiều thế mạnh (đất, khí hậu nhiệt đới ẩm gió mùa, lao động, thị trường); đang chuyển sang sản xuất hàng hoá, ứng dụng công nghệ cao, thích ứng biến đổi khí hậu.",
  r"Lâm nghiệp và thuỷ sản có vai trò kinh tế và môi trường; tổ chức lãnh thổ nông nghiệp gồm các hình thức hộ gia đình, trang trại, hợp tác xã, vùng chuyên canh và các vùng nông nghiệp.",
 ], [
 U(r"Bài 11. Vấn đề phát triển nông nghiệp", [
   r"<b>Điều kiện phát triển</b>: (1) tự nhiên – đất phù sa ở đồng bằng (khoảng 3 triệu ha) thích hợp cây lúa, cây hằng năm; đất feralit ở đồi núi thích hợp cây công nghiệp lâu năm, cây ăn quả, đồng cỏ; khí hậu nhiệt đới ẩm gió mùa phân hoá cho phép trồng nhiều vụ, đa dạng cây trồng (cả cận nhiệt, ôn đới); nguồn nước dồi dào; nhưng thiên tai, sâu bệnh gây khó khăn. (2) kinh tế – xã hội – lao động đông, giàu kinh nghiệm; thị trường trong nước lớn và xuất khẩu mở rộng; chính sách (khoán, giao đất, xây dựng nông thôn mới), khoa học – công nghệ, cơ sở hạ tầng ngày càng hoàn thiện.",
   r"<b>Ngành trồng trọt</b> chiếm tỉ trọng lớn nhất trong nông nghiệp. <b>Cây lương thực</b>: lúa là cây chủ lực – năm 2023 diện tích khoảng 7,1 triệu ha, sản lượng khoảng 43,5 triệu tấn, năng suất khoảng 61 tạ/ha; hai vùng trọng điểm là Đồng bằng sông Cửu Long (hơn 50% sản lượng) và Đồng bằng sông Hồng; xuất khẩu gạo khoảng 8,1 triệu tấn (2023), thuộc nhóm hàng đầu thế giới. <b>Cây công nghiệp</b>: lâu năm (cà phê, cao su, hồ tiêu, điều, chè) tập trung ở Tây Nguyên, Đông Nam Bộ, Trung du và miền núi Bắc Bộ; hằng năm (mía, lạc, đậu tương). Việt Nam đứng thứ hai thế giới về xuất khẩu cà phê. <b>Cây ăn quả</b> phát triển mạnh (sầu riêng, thanh long, xoài, vải, nhãn…).",
   r"<b>Ngành chăn nuôi</b>: tỉ trọng đang tăng; chuyển từ chăn nuôi nông hộ sang trang trại, công nghiệp. Lợn (khoảng 25 – 26 triệu con) và gia cầm (hơn 500 triệu con) nuôi nhiều ở các đồng bằng; trâu, bò nuôi nhiều ở trung du, miền núi, Bắc Trung Bộ, Duyên hải Nam Trung Bộ; bò sữa phát triển ở ven các đô thị lớn và cao nguyên. Khó khăn: dịch bệnh (dịch tả lợn châu Phi), giá thức ăn chăn nuôi cao, ô nhiễm môi trường. <b>Định hướng</b>: nông nghiệp hàng hoá quy mô lớn, nông nghiệp công nghệ cao, hữu cơ, tuần hoàn, nâng cao giá trị gia tăng, xây dựng thương hiệu nông sản.",
  ], S(420, 200,
     table(10, 12, [["Chỉ tiêu (cây lúa)", "Năm 2010", "Năm 2023"], ["Diện tích (triệu ha)", "7,49", "7,12"], ["Sản lượng (triệu tấn)", "40,0", "43,5"], ["Năng suất (tạ/ha)", "53,4", "61,1"], ["Xuất khẩu gạo (triệu tấn)", "khoảng 6,9", "khoảng 8,1"]], [170, 115, 115], rh=28),
     T(210, 172, "Diện tích giảm nhưng sản lượng vẫn tăng nhờ thâm canh, tăng năng suất", "t sm g"),
     cap="Sản xuất lúa của Việt Nam (số liệu làm tròn)"),
  [(r"Tính năng suất và nhận xét sản xuất lúa", r"Năng suất (tạ/ha) = sản lượng (tấn) / diện tích (ha) × 10. Nhận xét: diện tích – sản lượng – năng suất; giải thích bằng thâm canh, giống mới, thuỷ lợi, cơ giới hoá.",
    [(r"Năm 2023, diện tích lúa khoảng 7,12 triệu ha, sản lượng khoảng 43,5 triệu tấn. Tính năng suất lúa và so sánh với năm 2010 (53,4 tạ/ha).", [
      r"Năng suất $= \dfrac{43{,}5 \text{ triệu tấn}}{7{,}12 \text{ triệu ha}} \approx 6{,}11$ tấn/ha $= 61{,}1$ tạ/ha.",
      r"So với năm 2010 tăng $61{,}1 - 53{,}4 = 7{,}7$ tạ/ha.",
      r"Nguyên nhân: giống lúa năng suất cao, chất lượng tốt; thuỷ lợi; cơ giới hoá; kĩ thuật canh tác tiên tiến.",
      r"Vậy năng suất lúa năm 2023 khoảng 61,1 tạ/ha, tăng 7,7 tạ/ha so với năm 2010 dù diện tích giảm."])]),
   (r"Giải thích sự phân bố cây trồng, vật nuôi", r"Gắn sản phẩm với điều kiện: đất (phù sa – lúa; badan – cà phê, cao su), khí hậu (cận nhiệt – chè), nước, đồng cỏ, thị trường, truyền thống.",
    [(r"Vì sao Tây Nguyên là vùng trồng cà phê lớn nhất nước ta?", [
      r"Đất badan màu mỡ, tầng phong hoá sâu, phân bố tập trung trên các cao nguyên rộng.",
      r"Khí hậu cận xích đạo có mùa khô thuận lợi cho phơi sấy, bảo quản; cao nguyên trên 1 000 m mát mẻ trồng được cà phê chè.",
      r"Có kinh nghiệm sản xuất, thị trường xuất khẩu rộng, cơ sở chế biến phát triển.",
      r"Vậy nhờ đất badan, khí hậu phù hợp và thị trường, Tây Nguyên trở thành vùng cà phê lớn nhất (chiếm phần lớn diện tích cả nước)."])]),
  ]),
 U(r"Bài 12. Vấn đề phát triển ngành lâm nghiệp và ngành thuỷ sản", [
   r"<b>Lâm nghiệp</b> có vai trò kinh tế (cung cấp gỗ, lâm sản, nguyên liệu cho công nghiệp chế biến, xuất khẩu) và môi trường (phòng hộ đầu nguồn, chống xói mòn, điều hoà khí hậu, bảo tồn đa dạng sinh học, hấp thụ carbon). Điều kiện: 3/4 diện tích là đồi núi, khí hậu thuận lợi cho rừng sinh trưởng; nhiều loại gỗ, lâm sản quý. Hoạt động: <b>trồng rừng</b> (mỗi năm khoảng 230 – 250 nghìn ha rừng trồng tập trung), <b>khai thác, chế biến gỗ và lâm sản</b> (khai thác chủ yếu từ rừng trồng), <b>bảo vệ rừng</b>. Xuất khẩu gỗ và lâm sản khoảng 14,4 tỉ USD (2023), thuộc nhóm hàng đầu thế giới.",
   r"<b>Thuỷ sản</b> – điều kiện: bờ biển dài khoảng 3 260 km, vùng biển rộng, có các ngư trường trọng điểm (Hải Phòng – Quảng Ninh, Hoàng Sa – Trường Sa, Ninh Thuận – Bình Thuận – Bà Rịa – Vũng Tàu (tên cũ), Cà Mau – Kiên Giang (tên cũ)); nhiều sông ngòi, đầm phá, vũng vịnh, rừng ngập mặn thuận lợi nuôi trồng; nhân dân giàu kinh nghiệm; thị trường mở rộng. Khó khăn: bão, gió mùa Đông Bắc; tàu thuyền nhỏ, công nghệ chế biến còn hạn chế; môi trường suy thoái, nguồn lợi ven bờ giảm.",
   r"<b>Tình hình phát triển</b>: tổng sản lượng thuỷ sản tăng nhanh, từ khoảng 5,1 triệu tấn (2010) lên khoảng 9,3 triệu tấn (2023), trong đó <b>nuôi trồng</b> (khoảng 5,4 triệu tấn) đã vượt <b>khai thác</b> (khoảng 3,9 triệu tấn). Đồng bằng sông Cửu Long dẫn đầu nuôi trồng (cá tra, tôm). Xuất khẩu thuỷ sản khoảng 9 tỉ USD (2023). Hướng phát triển: khai thác xa bờ gắn với bảo vệ chủ quyền biển đảo, chống khai thác bất hợp pháp, không báo cáo và không theo quy định (IUU) để gỡ “thẻ vàng” của Ủy ban châu Âu (từ năm 2017), nuôi trồng theo tiêu chuẩn quốc tế, bảo vệ nguồn lợi.",
  ], S(420, 200,
     lines2(60, 150, 320, 110, ["2010", "2015", "2020", "2023"], [2.41, 3.05, 3.85, 3.9], [2.73, 3.53, 4.56, 5.4], 6, 1.5)[0],
     T(20, 30, "triệu tấn", "t sm", "start"),
     L(250, 172, 270, 172, "s a"), T(274, 176, "Khai thác", "t sm", "start"), L(150, 172, 170, 172, "s d"), T(174, 176, "Nuôi trồng", "t sm", "start"),
     T(386, 48, "5,4", "t sm", "start"), T(386, 76, "3,9", "t sm a", "start"),
     cap="Sản lượng thuỷ sản khai thác và nuôi trồng (triệu tấn, làm tròn)"),
  [(r"Tính cơ cấu sản lượng thuỷ sản", r"Tỉ trọng (%) = sản lượng thành phần / tổng sản lượng × 100%. Chọn biểu đồ: cơ cấu 1–2 năm ⇒ tròn; động thái nhiều năm ⇒ đường hoặc cột.",
    [(r"Năm 2023, sản lượng thuỷ sản nuôi trồng khoảng 5,4 triệu tấn, khai thác khoảng 3,9 triệu tấn. Tính tỉ trọng nuôi trồng và nhận xét so với năm 2010 (nuôi trồng 2,73; khai thác 2,41 triệu tấn).", [
      r"Tổng năm 2023: $5{,}4 + 3{,}9 = 9{,}3$ triệu tấn; tỉ trọng nuôi trồng $= \dfrac{5{,}4}{9{,}3} \times 100\% \approx 58{,}1\%$.",
      r"Năm 2010: tổng $5{,}14$ triệu tấn; tỉ trọng nuôi trồng $= \dfrac{2{,}73}{5{,}14} \times 100\% \approx 53{,}1\%$.",
      r"Tỉ trọng nuôi trồng tăng khoảng 5 điểm %, do nuôi trồng chủ động hơn, thị trường xuất khẩu tôm, cá tra mở rộng, còn khai thác ven bờ bị hạn chế bởi nguồn lợi suy giảm.",
      r"Vậy năm 2023 nuôi trồng chiếm khoảng 58,1% sản lượng thuỷ sản, tăng so với năm 2010 (khoảng 53,1%)."])]),
  ]),
 U(r"Bài 13. Tổ chức lãnh thổ nông nghiệp", [
   r"<b>Các hình thức tổ chức lãnh thổ nông nghiệp</b>: (1) <b>hộ gia đình</b> – hình thức phổ biến nhất, quy mô nhỏ; (2) <b>trang trại</b> – sản xuất hàng hoá quy mô lớn hơn, thuê lao động, tập trung ở Đông Nam Bộ, Đồng bằng sông Cửu Long, Tây Nguyên; (3) <b>hợp tác xã nông nghiệp</b> kiểu mới – liên kết hộ nông dân, cung cấp dịch vụ, tiêu thụ sản phẩm; (4) <b>vùng chuyên canh</b>, cánh đồng lớn, vùng nông nghiệp ứng dụng công nghệ cao – sản xuất tập trung gắn với chế biến.",
   r"<b>Các vùng nông nghiệp</b> (theo các vùng kinh tế): Trung du và miền núi Bắc Bộ (chè, cây dược liệu, cây ăn quả cận nhiệt, trâu, bò); Đồng bằng sông Hồng (lúa, rau vụ đông, lợn, gia cầm, thuỷ sản); Bắc Trung Bộ và Duyên hải Nam Trung Bộ (lạc, mía, bò, thuỷ sản, rừng); Tây Nguyên (cà phê, cao su, hồ tiêu, chè, rau hoa ôn đới, bò); Đông Nam Bộ (cao su, điều, hồ tiêu, cây ăn quả, chăn nuôi công nghiệp); Đồng bằng sông Cửu Long (lúa, cây ăn quả, thuỷ sản, vịt).",
   r"<b>Xu hướng</b>: chuyển từ sản xuất nhỏ, tự cấp tự túc sang sản xuất hàng hoá, chuyên môn hoá theo vùng; đẩy mạnh liên kết theo chuỗi giá trị (nông dân – hợp tác xã – doanh nghiệp), phát triển nông nghiệp công nghệ cao, hữu cơ, xây dựng nông thôn mới. <b>Thực hành</b> (Bài 14): vẽ biểu đồ, nhận xét và giải thích tình hình phát triển ngành thuỷ sản hoặc sản xuất nông nghiệp của một vùng.",
  ], S(420, 170, tree("Tổ chức lãnh thổ nông nghiệp", [("Hộ gia đình", "phổ biến nhất"), ("Trang trại", "hàng hoá lớn"), ("Hợp tác xã", "liên kết hộ"), ("Chuyên canh", "vùng tập trung")], w=96, W=420, rw=220), T(210, 152, "Xu hướng: chuyên môn hoá, liên kết chuỗi giá trị, công nghệ cao", "t sm g"), cap="Các hình thức tổ chức lãnh thổ nông nghiệp ở nước ta"),
  [(r"Xác định sản phẩm chuyên môn hoá của vùng", r"Từ điều kiện tự nhiên (đất, khí hậu, nước, địa hình) và kinh tế – xã hội (lao động, thị trường, truyền thống) của vùng ⇒ sản phẩm chuyên môn hoá.",
    [(r"Vì sao Trung du và miền núi Bắc Bộ là vùng trồng chè lớn nhất nước ta?", [
      r"Đất feralit trên đồi núi thấp, thoát nước tốt; khí hậu có mùa đông lạnh, thích hợp cây chè (cây cận nhiệt).",
      r"Người dân có truyền thống, kinh nghiệm trồng và chế biến chè (chè Thái Nguyên, chè Shan tuyết…); thị trường trong nước và xuất khẩu.",
      r"Vậy nhờ đất, khí hậu cận nhiệt và kinh nghiệm sản xuất, vùng này chuyên môn hoá cây chè."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 6. Địa lí các ngành kinh tế – Công nghiệp", [
  r"Cơ cấu ngành công nghiệp nước ta tương đối đa dạng, đang chuyển dịch theo hướng tăng công nghiệp chế biến, chế tạo, giảm khai khoáng; khu vực có vốn đầu tư nước ngoài chiếm tỉ trọng lớn.",
  r"Các ngành nổi bật: khai thác than, dầu khí; sản xuất điện; điện tử – máy tính; sản xuất đồ uống, chế biến thực phẩm; dệt may, giày dép. Tổ chức lãnh thổ công nghiệp gồm điểm, khu, trung tâm, vùng công nghiệp.",
 ], [
 U(r"Bài 15. Cơ cấu ngành công nghiệp", [
   r"<b>Cơ cấu theo ngành</b> (theo hệ thống ngành kinh tế Việt Nam) gồm 4 nhóm: (1) khai khoáng; (2) <b>công nghiệp chế biến, chế tạo</b>; (3) sản xuất và phân phối điện, khí đốt, nước nóng, hơi nước và điều hoà không khí; (4) cung cấp nước, quản lí và xử lí rác thải, nước thải. Công nghiệp chế biến, chế tạo chiếm tỉ trọng lớn nhất (khoảng trên 80% giá trị sản xuất) và ngày càng tăng; khai khoáng giảm. Trong chế biến, chế tạo, nổi bật là điện tử – máy tính, chế biến thực phẩm, dệt may, da giày, cơ khí, hoá chất.",
   r"<b>Cơ cấu theo thành phần kinh tế</b>: khu vực Nhà nước giảm tỉ trọng; khu vực ngoài Nhà nước tăng; <b>khu vực có vốn đầu tư nước ngoài</b> chiếm tỉ trọng lớn và tăng nhanh, nhất là ở điện tử, dệt may, da giày. <b>Cơ cấu theo lãnh thổ</b>: công nghiệp tập trung cao ở Đồng bằng sông Hồng và vùng phụ cận, Đông Nam Bộ; các vùng trung du, miền núi, Tây Nguyên còn ít phát triển.",
   r"<b>Hướng hoàn thiện cơ cấu</b>: phát triển công nghiệp chế biến, chế tạo có giá trị gia tăng cao, công nghiệp hỗ trợ, công nghiệp công nghệ cao (bán dẫn, trí tuệ nhân tạo…), năng lượng tái tạo; giảm dần gia công, lắp ráp; đổi mới công nghệ, chuyển đổi số, sản xuất xanh; phân bố công nghiệp hợp lí giữa các vùng. Các nhân tố ảnh hưởng: tài nguyên, lao động, thị trường, vốn – công nghệ, chính sách và cơ sở hạ tầng.",
  ], S(420, 160, tree("Cơ cấu ngành công nghiệp", [("Khai khoáng", "giảm tỉ trọng"), ("Chế biến", "lớn nhất, tăng"), ("Điện, khí", "năng lượng"), ("Nước, rác", "môi trường")], w=98, W=420, rw=200), T(210, 148, "Theo thành phần: Nhà nước – ngoài Nhà nước – có vốn đầu tư nước ngoài", "t sm g"), cap="Bốn nhóm ngành công nghiệp cấp I"),
  [(r"Nhận xét sự chuyển dịch cơ cấu công nghiệp", r"So sánh tỉ trọng các nhóm ngành hoặc thành phần qua các năm ⇒ xu hướng ⇒ giải thích (công nghiệp hoá, thu hút FDI, cạn kiệt tài nguyên, nhu cầu thị trường).",
    [(r"Cho biết: tỉ trọng khai khoáng trong giá trị sản xuất công nghiệp giảm, chế biến, chế tạo tăng. Giải thích xu hướng này.", [
      r"Khai khoáng giảm do tài nguyên có hạn, chính sách hạn chế xuất khẩu khoáng sản thô, yêu cầu bảo vệ môi trường.",
      r"Chế biến, chế tạo tăng do thu hút mạnh vốn đầu tư nước ngoài, thị trường xuất khẩu mở rộng, lao động dồi dào, chủ trương công nghiệp hoá.",
      r"Vậy cơ cấu công nghiệp chuyển dịch theo hướng hiện đại: giảm khai thác tài nguyên, tăng chế biến sâu và sản phẩm giá trị cao."])]),
  ]),
 U(r"Bài 16. Một số ngành công nghiệp", [
   r"<b>Công nghiệp khai thác nhiên liệu</b>: <b>than</b> – tập trung chủ yếu ở Quảng Ninh (than antraxit), sản lượng than sạch khoảng 45 – 50 triệu tấn/năm những năm gần đây; <b>dầu khí</b> – khai thác chủ yếu ở thềm lục địa phía Nam (bể Cửu Long, Nam Côn Sơn…), từ năm 1986 (mỏ Bạch Hổ); sản lượng dầu thô khoảng 8 – 9 triệu tấn/năm, khí tự nhiên khoảng 7 – 8 tỉ m³/năm; có các nhà máy lọc dầu Dung Quất (Quảng Ngãi), Nghi Sơn (Thanh Hoá).",
   r"<b>Công nghiệp sản xuất điện</b>: sản lượng điện tăng nhanh (khoảng 91,7 tỉ kWh năm 2010, khoảng 281 tỉ kWh năm 2023). Cơ cấu nguồn: nhiệt điện (than, khí) lớn nhất, thuỷ điện (Sơn La 2 400 MW, Hoà Bình 1 920 MW, Lai Châu 1 200 MW… trên hệ thống sông Đà), điện gió, điện mặt trời tăng nhanh ở Nam Trung Bộ, Tây Nguyên. Đường dây 500 kV Bắc – Nam (từ năm 1994, mạch 3 hoàn thành năm 2024) nối hệ thống điện quốc gia.",
   r"<b>Công nghiệp sản xuất sản phẩm điện tử, máy vi tính</b>: ngành mũi nhọn, phát triển nhanh nhờ vốn FDI; xuất khẩu điện tử, máy tính và linh kiện khoảng 57 tỉ USD, điện thoại và linh kiện khoảng 52 tỉ USD (2023); tập trung ở Bắc Ninh, Thái Nguyên, Hà Nội, TP. Hồ Chí Minh. <b>Sản xuất đồ uống, chế biến thực phẩm</b> dựa vào nguồn nguyên liệu nông – thuỷ sản dồi dào, phân bố rộng. <b>Dệt, may và giày, dép</b>: sử dụng nhiều lao động, xuất khẩu dệt may khoảng 33 tỉ USD, giày dép khoảng 20 tỉ USD (2023); phụ thuộc nguyên phụ liệu nhập khẩu.",
  ], S(420, 190,
     bars(50, 150, 340, 110, [91.7, 157.9, 235.4, 281], ["2010", "2015", "2020", "2023"], vmax=300, gap=40),
     T(16, 34, "tỉ kWh", "t sm", "start"),
     T(220, 180, "Sản lượng điện của Việt Nam (tỉ kWh, làm tròn)", "t sm"),
     cap="Sản lượng điện tăng gấp hơn 3 lần trong giai đoạn 2010 – 2023"),
  [(r"Tính tốc độ tăng trưởng sản lượng", r"Tốc độ tăng trưởng (%) = giá trị năm sau / giá trị năm gốc × 100% (năm gốc = 100%). Vẽ biểu đồ đường nếu so sánh tốc độ nhiều sản phẩm.",
    [(r"Sản lượng điện năm 2010 khoảng 91,7 tỉ kWh, năm 2023 khoảng 281 tỉ kWh. Tính tốc độ tăng trưởng năm 2023 so với năm 2010 và giải thích.", [
      r"Tốc độ tăng trưởng $= \dfrac{281}{91{,}7} \times 100\% \approx 306\%$ (gấp khoảng 3,1 lần).",
      r"Nguyên nhân: nhu cầu điện cho công nghiệp, đô thị hoá, đời sống tăng; xây dựng nhiều nhà máy nhiệt điện, thuỷ điện; phát triển nhanh điện gió, điện mặt trời.",
      r"Vậy năm 2023 sản lượng điện bằng khoảng 306% năm 2010, tăng nhanh đáp ứng công nghiệp hoá."])]),
   (r"Giải thích phân bố một ngành công nghiệp", r"Ngành gắn với nguyên liệu (khai khoáng, thuỷ điện, chế biến nông sản) phân bố gần nguồn nguyên liệu; ngành cần nhiều lao động, công nghệ (điện tử, dệt may) phân bố ở nơi có lao động, hạ tầng, thị trường.",
    [(r"Vì sao các nhà máy thuỷ điện lớn của nước ta tập trung trên sông Đà?", [
      r"Sông Đà chảy qua vùng núi cao Tây Bắc, lòng sông dốc, nhiều thác ghềnh ⇒ trữ năng thuỷ điện rất lớn.",
      r"Lưu lượng nước lớn nhờ lượng mưa nhiều; có các thung lũng hẹp thuận lợi xây đập.",
      r"Vậy nhờ địa hình dốc và lưu lượng lớn, sông Đà có tiềm năng thuỷ điện lớn nhất, nên có các nhà máy Hoà Bình, Sơn La, Lai Châu."])]),
  ]),
 U(r"Bài 17. Tổ chức lãnh thổ công nghiệp", [
   r"<b>Khái niệm</b>: tổ chức lãnh thổ công nghiệp là sự sắp xếp, phối hợp các cơ sở sản xuất công nghiệp trên một lãnh thổ để sử dụng hợp lí nguồn lực, đạt hiệu quả cao về kinh tế – xã hội – môi trường. Các nhân tố ảnh hưởng: vị trí địa lí, tài nguyên, dân cư – lao động, thị trường, cơ sở hạ tầng, vốn, chính sách, hợp tác quốc tế.",
   r"<b>Các hình thức</b> (từ đơn giản đến phức tạp): (1) <b>điểm công nghiệp</b> – một vài xí nghiệp gần nguồn nguyên liệu, nhiên liệu, ít liên hệ với nhau (phổ biến ở miền núi); (2) <b>khu công nghiệp</b> – ranh giới rõ, chuyên sản xuất hàng công nghiệp, có hạ tầng chung (năm 2023 cả nước có khoảng 420 khu công nghiệp đã thành lập); (3) <b>khu công nghệ cao</b> (Hoà Lạc – Hà Nội, TP. Hồ Chí Minh, Đà Nẵng); <b>khu kinh tế</b> (khu kinh tế ven biển, khu kinh tế cửa khẩu); (4) <b>trung tâm công nghiệp</b> – gắn với đô thị vừa và lớn, gồm nhiều khu, điểm công nghiệp (Hà Nội, TP. Hồ Chí Minh, Hải Phòng…); (5) <b>vùng công nghiệp</b> – lãnh thổ rộng lớn có nhiều trung tâm.",
   r"<b>Phân bố</b>: hoạt động công nghiệp tập trung nhất ở Đồng bằng sông Hồng và phụ cận (từ Hà Nội toả đi các hướng: Hải Phòng – Hạ Long, Bắc Ninh – Lạng Sơn, Thái Nguyên, Phú Thọ, Ninh Bình – Thanh Hoá) và ở Đông Nam Bộ (TP. Hồ Chí Minh – Đồng Nai – Bình Dương cũ – Bà Rịa – Vũng Tàu cũ; nay Bình Dương, Bà Rịa – Vũng Tàu đã nhập vào TP. Hồ Chí Minh); Duyên hải miền Trung có các khu kinh tế ven biển (Nghi Sơn, Dung Quất, Chu Lai…). Miền núi, Tây Nguyên công nghiệp còn phân tán.",
  ], S(420, 130, boxes([("Điểm CN", "vài xí nghiệp"), ("Khu CN", "ranh giới rõ"), ("Trung tâm CN", "gắn đô thị"), ("Vùng CN", "lãnh thổ rộng")], y=36, w=96, gap=10, W=420), Ar(40, 104, 380, 104, "s"), T(210, 98, "mức độ tập trung, quy mô và tính phức tạp tăng dần", "t sm g"), cap="Các hình thức tổ chức lãnh thổ công nghiệp"),
  [(r"Phân biệt các hình thức tổ chức lãnh thổ công nghiệp", r"Dựa vào quy mô, ranh giới, mối liên hệ giữa các xí nghiệp, gắn với đô thị hay không, mức độ phức tạp.",
    [(r"Phân biệt khu công nghiệp và trung tâm công nghiệp.", [
      r"Khu công nghiệp: có ranh giới địa lí xác định, không có dân cư sinh sống, chuyên sản xuất công nghiệp và dịch vụ hỗ trợ, hưởng chính sách ưu đãi riêng.",
      r"Trung tâm công nghiệp: gắn với đô thị vừa và lớn, gồm nhiều khu, điểm công nghiệp và xí nghiệp có mối liên hệ chặt chẽ về sản xuất, kĩ thuật, công nghệ; có ngành chuyên môn hoá.",
      r"Vậy khu công nghiệp là một đơn vị sản xuất có ranh giới rõ, còn trung tâm công nghiệp là hình thức cao hơn, gắn với đô thị và bao gồm nhiều khu, điểm công nghiệp."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 7. Địa lí các ngành kinh tế – Dịch vụ", [
  r"Giao thông vận tải và bưu chính viễn thông là hạ tầng thiết yếu, phát triển nhanh theo hướng hiện đại (cao tốc, cảng nước sâu, sân bay, mạng 4G/5G, chuyển đổi số).",
  r"Thương mại (nội thương, ngoại thương) và du lịch tăng trưởng mạnh; Việt Nam là nền kinh tế có độ mở lớn, giàu tài nguyên du lịch tự nhiên và văn hoá.",
 ], [
 U(r"Bài 19. Giao thông vận tải và bưu chính viễn thông", [
   r"<b>Đường bộ</b> có mạng lưới rộng khắp, chiếm tỉ trọng lớn nhất về khối lượng hàng hoá và hành khách vận chuyển. Các tuyến trục: <b>quốc lộ 1</b> (dài khoảng 2 300 km, từ cửa khẩu Hữu Nghị đến Năm Căn, Cà Mau), <b>đường Hồ Chí Minh</b> (dọc phía tây, thúc đẩy phát triển miền núi); các tuyến ngang nối cảng biển với cửa khẩu. <b>Đường cao tốc</b> phát triển nhanh: khoảng 2 000 km năm 2024, mục tiêu khoảng 5 000 km năm 2030 (cao tốc Bắc – Nam phía đông…).",
   r"<b>Đường sắt</b>: tổng chiều dài khoảng 3 100 km, tuyến Thống Nhất Hà Nội – TP. Hồ Chí Minh dài 1 726 km; năm 2024 Quốc hội thông qua chủ trương đầu tư đường sắt tốc độ cao trên trục Bắc – Nam; đường sắt đô thị ở Hà Nội, TP. Hồ Chí Minh đã vận hành một số tuyến. <b>Đường biển</b>: luân chuyển hàng hoá (tấn.km) lớn nhất nhờ cự li dài, chủ yếu vận tải quốc tế; các cảng lớn Hải Phòng (Lạch Huyện), Cái Mép – Thị Vải, Đà Nẵng, Quy Nhơn, Vân Phong. <b>Đường hàng không</b>: phát triển nhanh, có các cảng hàng không quốc tế Nội Bài, Tân Sơn Nhất, Đà Nẵng…; sân bay Long Thành đang xây dựng. Ngoài ra có đường sông (Bắc Bộ, Nam Bộ) và đường ống (dẫn dầu, khí).",
   r"<b>Bưu chính</b> mở rộng dịch vụ chuyển phát, thương mại điện tử, logistics. <b>Viễn thông</b> phát triển vượt bậc, đi thẳng vào công nghệ số; mạng 4G phủ gần như toàn quốc, mạng 5G được thương mại hoá từ cuối năm 2024; hệ thống cáp quang biển quốc tế, vệ tinh viễn thông VINASAT. Khoảng 4/5 dân số sử dụng Internet (2023). Viễn thông là nền tảng cho chuyển đổi số, chính phủ số, kinh tế số.",
  ], S(420, 160, tree("Giao thông vận tải", [("Đường bộ", "khối lượng lớn"), ("Đường sắt", "Thống Nhất"), ("Đường biển", "luân chuyển lớn"), ("Hàng không", "nhanh, hiện đại")], w=100, W=420, rw=180), T(210, 150, "+ đường sông, đường ống; bưu chính viễn thông là hạ tầng số", "t sm g"), cap="Các loại hình giao thông vận tải nước ta"),
  [(r"Tính cự li vận chuyển trung bình", r"Cự li vận chuyển trung bình (km) = khối lượng luân chuyển (tấn.km) / khối lượng vận chuyển (tấn). Loại hình có cự li dài nhất thường là đường biển (vận tải quốc tế).",
    [(r"Một năm, đường biển vận chuyển 120 triệu tấn hàng, luân chuyển 180 tỉ tấn.km; đường bộ vận chuyển 1 500 triệu tấn, luân chuyển 120 tỉ tấn.km (số liệu giả định). Tính cự li trung bình mỗi loại.", [
      r"Đường biển: $\dfrac{180 \cdot 10^9}{120 \cdot 10^6} = 1\,500$ km.",
      r"Đường bộ: $\dfrac{120 \cdot 10^9}{1\,500 \cdot 10^6} = 80$ km.",
      r"Đường biển phục vụ vận tải đường dài, quốc tế; đường bộ phục vụ cự li ngắn, linh hoạt.",
      r"Vậy cự li trung bình của đường biển là 1 500 km, đường bộ là 80 km."])]),
  ]),
 U(r"Bài 20. Thương mại và du lịch", [
   r"<b>Nội thương</b>: thị trường thống nhất, hàng hoá phong phú; tổng mức bán lẻ hàng hoá và doanh thu dịch vụ tiêu dùng tăng nhanh (khoảng 6,2 triệu tỉ đồng năm 2023); có nhiều thành phần tham gia (chủ yếu ngoài Nhà nước); hình thức hiện đại (siêu thị, trung tâm thương mại, thương mại điện tử) phát triển mạnh, tập trung ở Đông Nam Bộ và Đồng bằng sông Hồng.",
   r"<b>Ngoại thương</b>: tổng kim ngạch xuất nhập khẩu khoảng 683 tỉ USD năm 2023 (xuất khẩu khoảng 355,5; nhập khẩu khoảng 327,5) và khoảng 786 tỉ USD năm 2024; xuất siêu liên tục từ năm 2016. Hàng xuất khẩu chủ lực: điện thoại, điện tử – máy tính, máy móc thiết bị, dệt may, giày dép, gỗ, thuỷ sản, nông sản (gạo, cà phê, rau quả). Nhập khẩu chủ yếu là máy móc, nguyên liệu, linh kiện. Thị trường xuất khẩu lớn nhất: Hoa Kỳ; nhập khẩu lớn nhất: Trung Quốc; Việt Nam tham gia nhiều hiệp định thương mại tự do (CPTPP, EVFTA, RCEP…).",
   r"<b>Du lịch</b>: tài nguyên tự nhiên (bãi biển, hang động, vườn quốc gia, vịnh Hạ Long) và văn hoá (di tích, lễ hội, làng nghề, ẩm thực) phong phú; nhiều di sản thế giới được UNESCO công nhận như vịnh Hạ Long – quần đảo Cát Bà, Phong Nha – Kẻ Bàng, Quần thể danh thắng Tràng An, Quần thể di tích Cố đô Huế, Phố cổ Hội An, Thánh địa Mỹ Sơn, Hoàng thành Thăng Long, Thành nhà Hồ. Khách quốc tế: khoảng 18 triệu lượt (2019), giảm mạnh do đại dịch COVID-19, phục hồi lên khoảng 12,6 triệu (2023) và 17,6 triệu lượt (2024). Các trung tâm du lịch lớn: Hà Nội, TP. Hồ Chí Minh, Huế, Đà Nẵng; phát triển du lịch bền vững, du lịch xanh.",
  ], S(420, 190,
     bars(50, 150, 340, 110, [18.0, 3.8, 3.7, 12.6, 17.6], ["2019", "2020", "2022", "2023", "2024"], vmax=20, gap=26),
     T(16, 34, "triệu lượt", "t sm", "start"),
     T(220, 180, "Khách du lịch quốc tế đến Việt Nam (triệu lượt, làm tròn)", "t sm"),
     cap="Du lịch quốc tế giảm sâu do đại dịch rồi phục hồi"),
  [(r"Tính cán cân xuất nhập khẩu", r"Cán cân = xuất khẩu – nhập khẩu (dương: xuất siêu; âm: nhập siêu). Tỉ lệ xuất/nhập (%) = XK / NK × 100%. Tỉ trọng XK = XK / tổng kim ngạch × 100%.",
    [(r"Năm 2023, xuất khẩu khoảng 355,5 tỉ USD, nhập khẩu khoảng 327,5 tỉ USD. Tính tổng kim ngạch, cán cân thương mại và tỉ trọng xuất khẩu.", [
      r"Tổng kim ngạch $= 355{,}5 + 327{,}5 = 683$ tỉ USD.",
      r"Cán cân $= 355{,}5 - 327{,}5 = 28$ tỉ USD &gt; 0 ⇒ xuất siêu.",
      r"Tỉ trọng xuất khẩu $= \dfrac{355{,}5}{683} \times 100\% \approx 52{,}0\%$.",
      r"Vậy tổng kim ngạch 683 tỉ USD, xuất siêu 28 tỉ USD, xuất khẩu chiếm khoảng 52,0%."])]),
   (r"Nhận xét biến động số khách du lịch", r"So sánh các mốc, tính mức giảm/tăng (lần hoặc %) và gắn với sự kiện (đại dịch, chính sách thị thực, quảng bá).",
    [(r"Khách quốc tế: 18,0 triệu (2019), 3,7 triệu (2022), 17,6 triệu (2024). Nhận xét.", [
      r"Năm 2022 chỉ bằng $\dfrac{3{,}7}{18{,}0} \approx 20{,}6\%$ năm 2019 do ảnh hưởng của đại dịch COVID-19.",
      r"Năm 2024 gấp $\dfrac{17{,}6}{3{,}7} \approx 4{,}8$ lần năm 2022 nhờ mở cửa, nới lỏng thị thực, quảng bá du lịch.",
      r"Vậy du lịch quốc tế giảm rất mạnh trong đại dịch rồi phục hồi nhanh, năm 2024 gần bằng mức trước đại dịch."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 8. Địa lí các vùng kinh tế – Trung du và miền núi Bắc Bộ, Đồng bằng sông Hồng", [
  r"Trung du và miền núi Bắc Bộ có thế mạnh khoáng sản, thuỷ điện, cây công nghiệp cận nhiệt, chăn nuôi gia súc lớn, lâm nghiệp, du lịch; khó khăn về địa hình, hạ tầng, thiên tai.",
  r"Đồng bằng sông Hồng có vị trí thuận lợi, dân cư đông, thủ đô Hà Nội là trung tâm; đang chuyển dịch cơ cấu kinh tế theo hướng công nghiệp, dịch vụ hiện đại.",
 ], [
 U(r"Bài 22. Khai thác thế mạnh ở Trung du và miền núi Bắc Bộ", [
   r"<b>Khái quát</b>: diện tích khoảng 95 nghìn km² (lớn nhất nước), dân số khoảng 13 triệu người (2023, theo ranh giới vùng trước 7/2025); giáp Trung Quốc, Lào, có nhiều cửa khẩu; nhiều dân tộc ít người (Tày, Nùng, Thái, Mường, Mông, Dao…). Gồm hai tiểu vùng Đông Bắc và Tây Bắc. Lưu ý: theo quy hoạch vùng thời kì 2021 – 2030, Quảng Ninh được xếp vào vùng Đồng bằng sông Hồng; từ 7/2025 nhiều tỉnh trong vùng đã sáp nhập.",
   r"<b>Thế mạnh khoáng sản và thuỷ điện</b>: giàu khoáng sản bậc nhất – than (Quảng Ninh, Thái Nguyên), a-pa-tit (Lào Cai), đồng (Sinh Quyền – Lào Cai), sắt, thiếc, chì – kẽm, đá vôi; <b>thuỷ năng lớn nhất nước</b> trên hệ thống sông Hồng, đặc biệt sông Đà (thuỷ điện Hoà Bình 1 920 MW, Sơn La 2 400 MW – lớn nhất Đông Nam Á, Lai Châu 1 200 MW), sông Gâm (Tuyên Quang), sông Chảy (Thác Bà). Khai thác cần gắn với bảo vệ môi trường, tái định cư cho người dân.",
   r"<b>Thế mạnh nông – lâm nghiệp, du lịch</b>: khí hậu có mùa đông lạnh, đất feralit ⇒ vùng chè lớn nhất cả nước (Thái Nguyên, Phú Thọ, Hà Giang cũ…), cây dược liệu (tam thất, đỗ trọng), rau quả cận nhiệt và ôn đới (Sa Pa, Mộc Châu), cây ăn quả (vải, cam, mận); các cao nguyên có đồng cỏ ⇒ nuôi trâu, bò, bò sữa (Mộc Châu); lâm nghiệp (trồng rừng, rừng phòng hộ đầu nguồn). Du lịch sinh thái, văn hoá: Sa Pa, cao nguyên đá Đồng Văn, hồ Ba Bể, thác Bản Giốc, Điện Biên Phủ. <b>Khó khăn</b>: địa hình hiểm trở, giao thông khó khăn, rét đậm rét hại, lũ quét, sạt lở; thiếu lao động kĩ thuật.",
  ], S(420, 160, tree("Thế mạnh Trung du và miền núi Bắc Bộ", [("Khoáng sản", "than, a-pa-tit"), ("Thuỷ điện", "sông Đà"), ("Cây cận nhiệt", "chè, dược liệu"), ("Chăn nuôi", "trâu, bò")], w=96, W=420, rw=280), T(210, 150, "+ lâm nghiệp, du lịch sinh thái – văn hoá, kinh tế cửa khẩu", "t sm g"), cap="Các thế mạnh kinh tế chủ yếu của vùng"),
  [(r"Giải thích thế mạnh của vùng", r"Thế mạnh = điều kiện thuận lợi (tự nhiên + kinh tế – xã hội) ⇒ ngành phát triển; luôn nêu thêm khó khăn và giải pháp.",
    [(r"Vì sao Trung du và miền núi Bắc Bộ có tiềm năng thuỷ điện lớn nhất nước ta?", [
      r"Địa hình núi cao, chia cắt mạnh nên sông có độ dốc lớn, nhiều thác ghềnh.",
      r"Lượng mưa lớn, sông ngòi dày đặc, lưu lượng nước lớn (hệ thống sông Hồng, đặc biệt sông Đà).",
      r"Vậy nhờ độ dốc lớn và lượng nước dồi dào, vùng có trữ năng thuỷ điện lớn nhất, với các nhà máy Hoà Bình, Sơn La, Lai Châu."])]),
  ]),
 U(r"Bài 23. Phát triển kinh tế – xã hội ở Đồng bằng sông Hồng", [
   r"<b>Khái quát</b>: diện tích khoảng 21,3 nghìn km², dân số khoảng 23,7 triệu người (2023, theo ranh giới quy hoạch gồm cả Quảng Ninh), <b>mật độ dân số cao nhất nước</b> (khoảng 1 100 người/km²). Có thủ đô Hà Nội – trung tâm chính trị, kinh tế, văn hoá, khoa học của cả nước; Hải Phòng – thành phố cảng. Vị trí thuận lợi: giáp Trung du miền núi Bắc Bộ, Bắc Trung Bộ, Vịnh Bắc Bộ; đầu mối giao thông quan trọng.",
   r"<b>Thế mạnh</b>: đất phù sa sông Hồng, sông Thái Bình màu mỡ; khí hậu có mùa đông lạnh cho phép trồng cây vụ đông (rau ôn đới, khoai tây); khoáng sản (than nâu, đá vôi, sét, khí tự nhiên ở Tiền Hải); biển thuận lợi đánh bắt, nuôi trồng thuỷ sản, du lịch (vịnh Hạ Long, Cát Bà), cảng biển. Lao động dồi dào, trình độ cao; cơ sở hạ tầng, đô thị phát triển; thu hút mạnh vốn đầu tư nước ngoài. <b>Hạn chế</b>: dân số đông gây sức ép việc làm, nhà ở, môi trường; đất nông nghiệp bị thu hẹp; thiên tai (bão, lũ, rét); thiếu nguyên liệu cho công nghiệp.",
   r"<b>Phát triển kinh tế</b>: cơ cấu kinh tế chuyển dịch theo hướng giảm tỉ trọng nông – lâm – thuỷ sản, tăng công nghiệp – xây dựng và dịch vụ. Công nghiệp: điện tử (Bắc Ninh, Hà Nội, Hải Phòng), cơ khí, ô tô, dệt may, chế biến thực phẩm; nhiều khu công nghiệp và khu công nghệ cao Hoà Lạc. Dịch vụ: tài chính – ngân hàng, thương mại, du lịch, logistics với cảng Hải Phòng (Lạch Huyện), sân bay Nội Bài. Nông nghiệp: vùng lúa thứ hai cả nước, rau vụ đông, chăn nuôi lợn, gia cầm. <b>Định hướng</b>: phát triển kinh tế tri thức, đô thị thông minh, công nghiệp công nghệ cao, giải quyết việc làm.",
  ], S(420, 190,
     hbars(0, 24, 200, [("ĐB sông Hồng", 1100), ("Đông Nam Bộ", 800), ("ĐB sông Cửu Long", 430), ("Cả nước", 303), ("TD &amp; MN Bắc Bộ", 137), ("Tây Nguyên", 113)], 1100, bh=16, gap=7, lw=120),
     T(210, 184, "Mật độ dân số một số vùng, năm 2023 (người/km², làm tròn)", "t sm"),
     cap="Đồng bằng sông Hồng có mật độ dân số cao nhất cả nước"),
  [(r"Tính mật độ dân số và nhận xét", r"Mật độ dân số (người/km²) = số dân / diện tích. Chú ý đổi đơn vị (triệu người, nghìn km²). So sánh với cả nước và vùng khác.",
    [(r"Năm 2023, Đồng bằng sông Hồng có dân số khoảng 23,7 triệu người, diện tích khoảng 21,3 nghìn km². Tính mật độ dân số và so sánh với cả nước (khoảng 303 người/km²).", [
      r"Mật độ $= \dfrac{23{,}7 \cdot 10^6}{21{,}3 \cdot 10^3} \approx 1\,113$ người/km².",
      r"So với cả nước: $1\,113 : 303 \approx 3{,}7$ lần.",
      r"Nguyên nhân: đồng bằng màu mỡ, lịch sử khai thác lâu đời, nghề trồng lúa nước cần nhiều lao động, đô thị và công nghiệp phát triển.",
      r"Vậy mật độ dân số vùng khoảng 1 113 người/km², gấp khoảng 3,7 lần trung bình cả nước."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 9. Địa lí các vùng kinh tế – Bắc Trung Bộ, Duyên hải Nam Trung Bộ, Tây Nguyên", [
  r"Bắc Trung Bộ hình thành cơ cấu nông – lâm – ngư nghiệp theo chiều tây – đông; Duyên hải Nam Trung Bộ phát triển tổng hợp kinh tế biển; Tây Nguyên khai thác thế mạnh cây công nghiệp lâu năm, lâm nghiệp, thuỷ điện, khoáng sản.",
  r"Các vùng đều chịu nhiều thiên tai (bão, lũ, hạn hán); phát triển cần gắn với bảo vệ rừng, tài nguyên biển và an ninh quốc phòng.",
 ], [
 U(r"Bài 24. Phát triển nông nghiệp, lâm nghiệp và thuỷ sản ở Bắc Trung Bộ", [
   r"<b>Khái quát</b>: lãnh thổ hẹp ngang, kéo dài từ dãy Tam Điệp đến dãy Bạch Mã; diện tích khoảng 51 nghìn km², dân số khoảng 11 triệu người (2023, ranh giới cũ gồm 6 tỉnh từ Thanh Hoá đến Thừa Thiên Huế; từ 7/2025 còn Thanh Hoá, Nghệ An, Hà Tĩnh, Quảng Trị và thành phố Huế). Phía tây là núi (Trường Sơn Bắc), giữa là gò đồi, phía đông là đồng bằng nhỏ hẹp và biển. Khí hậu chịu gió phơn tây nam khô nóng, bão, lũ, mùa mưa vào thu – đông.",
   r"<b>Lâm nghiệp</b>: diện tích rừng lớn, tỉ lệ che phủ thuộc loại cao nhất nước (trên 50%), nhiều gỗ quý, lâm sản; có vườn quốc gia Bến En, Pù Mát, Vũ Quang, Phong Nha – Kẻ Bàng, Bạch Mã. Phát triển rừng phòng hộ đầu nguồn (giảm lũ quét), rừng phòng hộ ven biển (chắn cát bay, gió bão), rừng sản xuất gắn với chế biến gỗ. <b>Nông nghiệp</b>: vùng gò đồi chăn nuôi trâu, bò, trồng cây công nghiệp (cao su, hồ tiêu, chè); đồng bằng ven biển trồng lúa, lạc, mía, cây hằng năm (đất cát pha); vùng có đàn trâu, bò lớn.",
   r"<b>Thuỷ sản</b>: tỉnh nào cũng giáp biển; khai thác hải sản (ngày càng ra xa bờ), nuôi trồng thuỷ sản nước lợ, nước mặn ở các đầm phá (phá Tam Giang – Cầu Hai), cửa sông. Khó khăn: ít ngư trường lớn, tàu thuyền nhỏ, bão. <b>Ý nghĩa</b>: hình thành <b>cơ cấu nông – lâm – ngư nghiệp</b> theo chiều tây – đông (rừng – gò đồi – đồng bằng – biển) giúp khai thác tổng hợp tài nguyên, tạo thế liên hoàn, bảo vệ môi trường và thúc đẩy công nghiệp chế biến.",
  ], S(420, 160, boxes([("Núi phía tây", "rừng, gia súc"), ("Gò đồi", "cây CN, trâu bò"), ("Đồng bằng", "lúa, lạc, mía"), ("Biển", "thuỷ sản")], y=40, w=94, gap=14, W=420), Ar(30, 118, 390, 118, "s"), T(210, 110, "từ tây sang đông", "t sm g"), T(210, 145, "Cơ cấu nông – lâm – ngư nghiệp liên hoàn của Bắc Trung Bộ", "t sm"), cap="Cơ cấu kinh tế theo chiều tây – đông"),
  [(r"Giải thích vai trò của rừng ở Bắc Trung Bộ", r"Nêu đặc điểm tự nhiên (địa hình hẹp ngang, sông ngắn dốc, cát ven biển, bão) ⇒ vai trò phòng hộ và kinh tế của từng loại rừng.",
    [(r"Vì sao việc phát triển rừng phòng hộ có ý nghĩa đặc biệt ở Bắc Trung Bộ?", [
      r"Địa hình hẹp ngang, sông ngắn và dốc nên lũ lên nhanh; rừng đầu nguồn giúp điều tiết nước, giảm lũ quét, chống xói mòn.",
      r"Ven biển có nhiều cồn cát, gió bão mạnh; rừng phòng hộ ven biển chắn cát bay, cát chảy, bảo vệ đồng ruộng, khu dân cư.",
      r"Vậy rừng phòng hộ giúp giảm nhẹ thiên tai và bảo vệ môi trường sống, sản xuất ở Bắc Trung Bộ."])]),
  ]),
 U(r"Bài 25. Phát triển kinh tế biển ở Duyên hải Nam Trung Bộ", [
   r"<b>Khái quát</b>: gồm dải đất hẹp ven biển từ Đà Nẵng đến Bình Thuận (ranh giới trước 7/2025), diện tích khoảng 44 nghìn km², dân số khoảng 9,5 triệu người (2023); có quần đảo Hoàng Sa (đặc khu thuộc thành phố Đà Nẵng) và quần đảo Trường Sa (đặc khu thuộc tỉnh Khánh Hoà). Bờ biển khúc khuỷu, nhiều vũng vịnh, thềm lục địa hẹp và sâu, khí hậu khô hạn nhất nước (Ninh Thuận, Bình Thuận cũ).",
   r"<b>Các ngành kinh tế biển</b>: (1) <b>khai thác và nuôi trồng hải sản</b> – có các ngư trường lớn (Ninh Thuận – Bình Thuận – Bà Rịa – Vũng Tàu cũ, Hoàng Sa – Trường Sa), nhiều loài cá có giá trị (cá ngừ đại dương); nuôi tôm hùm, tôm sú ở các đầm, vịnh; (2) <b>du lịch biển đảo</b> – Đà Nẵng, Hội An, Nha Trang, Mũi Né, Quy Nhơn; (3) <b>giao thông vận tải biển</b> – nhiều cảng nước sâu: Đà Nẵng, Dung Quất, Quy Nhơn, Vân Phong (cảng trung chuyển quốc tế), Cam Ranh; (4) <b>khai thác khoáng sản biển</b> – muối (Sa Huỳnh, Cà Ná), cát trắng, ti-tan; dầu khí ở thềm lục địa phía nam.",
   r"<b>Các ngành khác gắn với biển</b>: công nghiệp lọc hoá dầu (Dung Quất), khu kinh tế ven biển (Chu Lai, Dung Quất, Nhơn Hội, Vân Phong…), điện gió, điện mặt trời phát triển mạnh nhờ nắng gió nhiều. <b>Ý nghĩa</b>: phát triển tổng hợp kinh tế biển giúp chuyển dịch cơ cấu kinh tế, tạo việc làm, đồng thời khẳng định chủ quyền biển đảo. Vấn đề cần giải quyết: bảo vệ nguồn lợi, chống ô nhiễm biển, phòng tránh bão, hạn hán, hoang mạc hoá.",
  ], S(420, 160, tree("Kinh tế biển Duyên hải Nam Trung Bộ", [("Hải sản", "cá ngừ, tôm hùm"), ("Du lịch biển", "Nha Trang"), ("Cảng biển", "Vân Phong"), ("Khoáng sản", "muối, ti-tan")], w=100, W=420, rw=280), T(210, 150, "+ lọc hoá dầu Dung Quất, khu kinh tế ven biển, điện gió, điện mặt trời", "t sm g"), cap="Các ngành kinh tế biển của vùng"),
  [(r"Giải thích điều kiện phát triển ngành kinh tế biển", r"Gắn từng ngành với điều kiện: vũng vịnh nước sâu ⇒ cảng; bãi biển đẹp, nắng nhiều ⇒ du lịch; ngư trường ⇒ hải sản; nhiệt độ cao, ít mưa ⇒ làm muối.",
    [(r"Vì sao Duyên hải Nam Trung Bộ có nghề làm muối phát triển (Cà Ná, Sa Huỳnh)?", [
      r"Khí hậu nóng, nhiều nắng, lượng mưa thấp (Ninh Thuận cũ là nơi khô hạn nhất nước), độ bốc hơi lớn.",
      r"Nước biển có độ muối cao, ít cửa sông lớn đổ ra nên nước ít bị nhạt; có các bãi ven biển bằng phẳng.",
      r"Vậy nhờ nắng nhiều, mưa ít, nước biển mặn, vùng có điều kiện lí tưởng cho nghề làm muối."])]),
  ]),
 U(r"Bài 26. Khai thác thế mạnh để phát triển kinh tế ở Tây Nguyên", [
   r"<b>Khái quát</b>: diện tích khoảng 54,5 nghìn km², dân số khoảng 6,2 triệu người (2023, theo ranh giới 5 tỉnh trước 7/2025; từ 7/2025, các tỉnh Tây Nguyên được sáp nhập với các tỉnh duyên hải hoặc với nhau nên ranh giới vùng sẽ được điều chỉnh). Là vùng duy nhất không giáp biển, giáp Lào và Cam-pu-chia; vị trí chiến lược về quốc phòng; nhiều dân tộc ít người (Gia-rai, Ê-đê, Ba-na, Cơ-ho…).",
   r"<b>Cây công nghiệp lâu năm</b>: thế mạnh hàng đầu nhờ đất badan (khoảng 1,36 triệu ha, chiếm khoảng 66% diện tích đất badan cả nước), khí hậu cận xích đạo có mùa khô, phân hoá theo độ cao. Cà phê chiếm khoảng 90% diện tích cả nước (cà phê vối ở Đắk Lắk, Gia Lai; cà phê chè ở Lâm Đồng), ngoài ra cao su, hồ tiêu, chè, điều; sầu riêng phát triển mạnh. <b>Lâm nghiệp</b>: rừng còn nhiều nhất nước (khoảng 2,5 triệu ha), nhiều gỗ quý; cần chống phá rừng, khai thác hợp lí, gắn với giao khoán bảo vệ rừng cho người dân.",
   r"<b>Thuỷ điện và khoáng sản</b>: các sông Sê San, Xrê Pôk, Đồng Nai có tiềm năng thuỷ điện lớn (Yaly 720 MW trên sông Sê San; Buôn Kuốp, Đồng Nai…), vừa cung cấp điện vừa cung cấp nước tưới mùa khô. Bô-xít trữ lượng lớn (hàng tỉ tấn), có hai dự án sản xuất alumin Tân Rai (Lâm Đồng) và Nhân Cơ (Đắk Nông cũ). <b>Du lịch</b>: Đà Lạt, hồ Lắk, không gian văn hoá Cồng chiêng Tây Nguyên (di sản văn hoá phi vật thể). Khó khăn: mùa khô thiếu nước, cơ sở hạ tầng hạn chế, thiếu lao động kĩ thuật.",
  ], S(420, 180,
     hbars(10, 26, 220, [("Tây Nguyên", 640), ("Đông Nam Bộ", 35), ("Các vùng khác", 35)], 640, bh=22, gap=14, lw=100, unit=""),
     T(210, 152, "Diện tích cà phê, năm 2023 (nghìn ha, ước tính làm tròn)", "t sm"),
     T(210, 172, "Tổng cả nước khoảng 710 nghìn ha", "t sm g"),
     cap="Tây Nguyên là vùng chuyên canh cà phê lớn nhất"),
  [(r"Tính tỉ trọng của vùng so với cả nước", r"Tỉ trọng (%) = giá trị của vùng / giá trị cả nước × 100%. Nhận xét vai trò của vùng (chiếm trên 50% ⇒ vùng dẫn đầu, chuyên môn hoá).",
    [(r"Năm 2023, diện tích cà phê của Tây Nguyên khoảng 640 nghìn ha, cả nước khoảng 710 nghìn ha. Tính tỉ trọng và nhận xét.", [
      r"Tỉ trọng $= \dfrac{640}{710} \times 100\% \approx 90{,}1\%$.",
      r"Tây Nguyên chiếm khoảng 9/10 diện tích cà phê cả nước ⇒ vùng chuyên canh cà phê lớn nhất.",
      r"Vậy Tây Nguyên chiếm khoảng 90% diện tích cà phê cả nước nhờ đất badan và khí hậu thuận lợi."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 10. Địa lí các vùng kinh tế – Đông Nam Bộ, Đồng bằng sông Cửu Long, các vùng kinh tế trọng điểm", [
  r"Đông Nam Bộ là vùng kinh tế phát triển nhất, dẫn đầu về công nghiệp, dịch vụ, thu hút đầu tư; Đồng bằng sông Cửu Long là vùng trọng điểm lúa, thuỷ sản, cây ăn quả, đang chủ động thích ứng biến đổi khí hậu.",
  r"Các vùng kinh tế trọng điểm (vùng động lực) đóng góp phần lớn GDP, là đầu tàu tăng trưởng và lan toả phát triển.",
 ], [
 U(r"Bài 27. Phát triển kinh tế – xã hội ở Đông Nam Bộ", [
   r"<b>Khái quát</b>: diện tích khoảng 23,6 nghìn km², dân số khoảng 18,8 triệu người (2023, theo ranh giới 6 tỉnh, thành phố trước 7/2025; từ 7/2025 Bình Dương và Bà Rịa – Vũng Tàu nhập vào TP. Hồ Chí Minh, Bình Phước nhập vào Đồng Nai, Tây Ninh nhập với Long An). Đây là vùng có quy mô kinh tế lớn nhất, đóng góp khoảng 30% GDP và phần lớn thu ngân sách cả nước; TP. Hồ Chí Minh là trung tâm kinh tế lớn nhất.",
   r"<b>Thế mạnh</b>: vị trí trung tâm phía Nam, gần các tuyến hàng hải quốc tế; đất badan, đất xám phù sa cổ thích hợp cây công nghiệp; khí hậu cận xích đạo; dầu khí ở thềm lục địa; nguồn nước (hệ thống sông Đồng Nai); lao động đông, trình độ cao, thu hút lao động cả nước; cơ sở hạ tầng hiện đại; thu hút nhiều vốn FDI nhất. <b>Công nghiệp</b>: khai thác dầu khí, điện (Phú Mỹ – khí; Trị An – thuỷ điện), điện tử, cơ khí, hoá chất, dệt may, da giày, chế biến thực phẩm; nhiều khu công nghiệp, khu chế xuất, khu công nghệ cao TP. Hồ Chí Minh.",
   r"<b>Dịch vụ</b>: dẫn đầu cả nước về thương mại, tài chính – ngân hàng, logistics (cảng Cái Mép – Thị Vải, sân bay Tân Sơn Nhất, sân bay Long Thành đang xây), du lịch. <b>Nông nghiệp</b>: vùng cao su lớn nhất, điều, hồ tiêu, cây ăn quả; chăn nuôi công nghiệp; thuỷ lợi Dầu Tiếng. <b>Vấn đề</b>: quá tải hạ tầng đô thị, ùn tắc, ô nhiễm, ngập lụt, thiếu nhà ở cho người lao động ⇒ phát triển theo chiều sâu, kinh tế số, đô thị thông minh, công nghiệp công nghệ cao, bảo vệ môi trường.",
  ], S(420, 160, tree("Đông Nam Bộ – vùng kinh tế phát triển nhất", [("Công nghiệp", "dầu khí, điện tử"), ("Dịch vụ", "tài chính, cảng"), ("Nông nghiệp", "cao su, điều"), ("Thu hút FDI", "nhiều nhất")], w=100, W=420, rw=300), T(210, 150, "Trung tâm: TP. Hồ Chí Minh – đầu tàu kinh tế cả nước", "t sm g"), cap="Thế mạnh kinh tế của Đông Nam Bộ"),
  [(r"Giải thích vì sao vùng dẫn đầu cả nước về kinh tế", r"Nêu lần lượt: vị trí – tài nguyên – dân cư, lao động – cơ sở hạ tầng – vốn, chính sách – thị trường; mỗi ý gắn với ngành được thúc đẩy.",
    [(r"Vì sao Đông Nam Bộ thu hút vốn đầu tư nước ngoài nhiều nhất cả nước?", [
      r"Vị trí địa lí thuận lợi, có TP. Hồ Chí Minh là trung tâm kinh tế, đầu mối giao thông quốc tế (cảng biển, sân bay).",
      r"Lao động dồi dào, có trình độ; thị trường tiêu thụ lớn; cơ sở hạ tầng, khu công nghiệp hoàn chỉnh.",
      r"Chính quyền năng động, môi trường đầu tư thông thoáng, có nhiều ngành công nghiệp hỗ trợ.",
      r"Vậy nhờ vị trí, lao động, hạ tầng và chính sách, Đông Nam Bộ là vùng thu hút FDI hàng đầu cả nước."])]),
  ]),
 U(r"Bài 28. Sử dụng hợp lí tự nhiên để phát triển kinh tế ở Đồng bằng sông Cửu Long", [
   r"<b>Khái quát</b>: diện tích khoảng 40,9 nghìn km² (khoảng 12% diện tích cả nước), dân số khoảng 17,4 triệu người (2023, theo ranh giới 13 tỉnh, thành phố trước 7/2025; từ 7/2025 vùng còn 5 tỉnh, thành phố gồm Cần Thơ, An Giang, Đồng Tháp, Vĩnh Long, Cà Mau). Là châu thổ do sông Mê Công bồi đắp, địa hình thấp và bằng phẳng, có ba mặt giáp biển.",
   r"<b>Thế mạnh</b>: đất phù sa ngọt (khoảng 1,2 triệu ha) màu mỡ ⇒ trồng lúa; khí hậu cận xích đạo nóng quanh năm; sông ngòi, kênh rạch chằng chịt; vùng biển rộng, nhiều bãi tôm, cá; rừng ngập mặn ven biển. Vùng sản xuất hơn 50% sản lượng lúa và khoảng 90% lượng gạo xuất khẩu, khoảng 70% sản lượng thuỷ sản nuôi trồng (cá tra, tôm), nhiều cây ăn quả (xoài, sầu riêng, bưởi…). <b>Hạn chế</b>: đất phèn (khoảng 1,6 triệu ha), đất mặn (khoảng 0,75 triệu ha) chiếm diện tích lớn; mùa khô kéo dài gây thiếu nước ngọt, <b>xâm nhập mặn</b>; lũ; sụt lún, sạt lở bờ sông, bờ biển; nước biển dâng do biến đổi khí hậu.",
   r"<b>Sử dụng hợp lí tự nhiên</b>: theo hướng <b>chủ động thích ứng, thuận thiên</b> (Nghị quyết 120/NQ-CP năm 2017): chuyển đổi cơ cấu sản xuất theo ba vùng sinh thái (nước ngọt – lúa, cây ăn quả; nước lợ – mô hình lúa – tôm; nước mặn – thuỷ sản, rừng ngập mặn); sống chung với lũ, tận dụng lợi ích của lũ (phù sa, thuỷ sản); cải tạo đất phèn, mặn; xây dựng hệ thống thuỷ lợi kiểm soát mặn, trữ nước ngọt; bảo vệ rừng ngập mặn; hợp tác quốc tế trong khai thác nguồn nước sông Mê Công.",
  ], S(420, 160, boxes([("Nước ngọt", "lúa, cây ăn quả"), ("Nước lợ", "lúa – tôm"), ("Nước mặn", "tôm, rừng ngập mặn")], y=36, w=124, gap=14, W=420), T(210, 112, "Chuyển đổi sản xuất theo ba vùng sinh thái – thích ứng biến đổi khí hậu", "t sm"), T(210, 132, "(từ thượng nguồn ra phía biển)", "t sm g"), cap="Mô hình thuận thiên ở Đồng bằng sông Cửu Long"),
  [(r"Tính tỉ trọng sản lượng lúa của vùng", r"Tỉ trọng (%) = sản lượng của vùng / cả nước × 100%; so sánh với tỉ trọng diện tích tự nhiên để thấy mức độ chuyên môn hoá.",
    [(r"Năm 2023, sản lượng lúa Đồng bằng sông Cửu Long khoảng 24,4 triệu tấn, cả nước khoảng 43,5 triệu tấn. Tính tỉ trọng và nhận xét (diện tích vùng chiếm khoảng 12% cả nước).", [
      r"Tỉ trọng $= \dfrac{24{,}4}{43{,}5} \times 100\% \approx 56{,}1\%$.",
      r"Vùng chỉ chiếm khoảng 12% diện tích tự nhiên nhưng sản xuất hơn một nửa sản lượng lúa.",
      r"Vậy Đồng bằng sông Cửu Long chiếm khoảng 56,1% sản lượng lúa, là vùng trọng điểm lương thực số một cả nước."])]),
   (r"Đề xuất giải pháp ứng phó với thiên tai của vùng", r"Xác định vấn đề (mặn, phèn, lũ, sạt lở, sụt lún) ⇒ nguyên nhân ⇒ giải pháp công trình và phi công trình, chuyển đổi sản xuất.",
    [(r"Nêu giải pháp chủ yếu để sống chung với lũ ở Đồng bằng sông Cửu Long.", [
      r"Xây dựng cụm, tuyến dân cư vượt lũ, nhà trên cột; đường giao thông kết hợp đê bao.",
      r"Điều chỉnh lịch thời vụ (thu hoạch lúa hè thu trước lũ), khai thác lợi thế mùa lũ: nuôi thuỷ sản, đánh bắt cá, nhận phù sa, rửa phèn.",
      r"Vậy sống chung với lũ là vừa phòng tránh thiệt hại, vừa tận dụng nguồn lợi do lũ mang lại."])]),
  ]),
 U(r"Bài 29. Phát triển các vùng kinh tế trọng điểm", [
   r"<b>Khái niệm</b>: vùng kinh tế trọng điểm là vùng hội tụ đầy đủ các điều kiện phát triển, có ý nghĩa quyết định đối với nền kinh tế cả nước; ranh giới có thể thay đổi theo thời gian. Đặc điểm: quy mô lớn, tập trung tiềm lực kinh tế, có tỉ trọng GDP lớn, tốc độ tăng trưởng nhanh, thu hút đầu tư, hỗ trợ các vùng khác phát triển.",
   r"<b>Bốn vùng kinh tế trọng điểm</b> (theo địa giới hành chính trước 7/2025): (1) <b>Bắc Bộ</b> – 7 tỉnh, thành phố, trung tâm là Hà Nội, Hải Phòng, Quảng Ninh: thế mạnh công nghiệp điện tử, cơ khí, dịch vụ, du lịch; (2) <b>miền Trung</b> – 5 tỉnh, thành phố, trung tâm là Đà Nẵng: kinh tế biển, lọc hoá dầu, du lịch; (3) <b>phía Nam</b> – 8 tỉnh, thành phố, trung tâm là TP. Hồ Chí Minh: quy mô GDP lớn nhất, dầu khí, công nghiệp, dịch vụ hiện đại; (4) <b>vùng Đồng bằng sông Cửu Long</b> – 4 tỉnh, thành phố, trung tâm là Cần Thơ: nông nghiệp hàng hoá, chế biến nông – thuỷ sản.",
   r"<b>Định hướng mới</b>: theo Quy hoạch tổng thể quốc gia thời kì 2021 – 2030, tầm nhìn đến năm 2050, nước ta hình thành các <b>vùng động lực quốc gia</b> và các cực tăng trưởng (Hà Nội, TP. Hồ Chí Minh…), hành lang kinh tế Bắc – Nam, phát triển theo hướng đổi mới sáng tạo, kinh tế số, kinh tế xanh, tăng liên kết vùng. Sau khi sắp xếp còn 34 tỉnh, thành phố (từ 7/2025), không gian các vùng tiếp tục được điều chỉnh cho phù hợp.",
  ], S(420, 170, table(10, 12, [["Vùng KTTĐ", "Trung tâm", "Thế mạnh nổi bật"], ["Bắc Bộ", "Hà Nội, Hải Phòng", "điện tử, cơ khí, dịch vụ"], ["Miền Trung", "Đà Nẵng", "kinh tế biển, du lịch"], ["Phía Nam", "TP. Hồ Chí Minh", "GDP lớn nhất, dầu khí"], ["ĐB sông Cửu Long", "Cần Thơ", "lúa, thuỷ sản, chế biến"]], [120, 125, 155], rh=28), T(210, 165, "Theo địa giới hành chính trước tháng 7/2025", "t sm g"), cap="Bốn vùng kinh tế trọng điểm của nước ta"),
  [(r"Nhận xét vai trò của vùng kinh tế trọng điểm", r"Tính tỉ trọng của vùng trong GDP, xuất khẩu, vốn FDI cả nước ⇒ nhận xét vai trò đầu tàu; so sánh giữa các vùng.",
    [(r"Giả sử năm X, GDP cả nước là 10 000 nghìn tỉ đồng, trong đó vùng KTTĐ phía Nam đóng góp 3 600 nghìn tỉ đồng, vùng KTTĐ Bắc Bộ 2 700 nghìn tỉ đồng (số liệu giả định). Tính tỉ trọng và nhận xét.", [
      r"Phía Nam: $\dfrac{3\,600}{10\,000} \times 100\% = 36\%$; Bắc Bộ: $\dfrac{2\,700}{10\,000} \times 100\% = 27\%$.",
      r"Hai vùng cộng lại chiếm 63% GDP cả nước, trong đó vùng phía Nam lớn nhất.",
      r"Vậy các vùng kinh tế trọng điểm đóng góp phần lớn GDP, giữ vai trò đầu tàu của nền kinh tế."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 11. Phát triển kinh tế và đảm bảo an ninh quốc phòng ở Biển Đông và các đảo, quần đảo", [
  r"Vùng biển và các đảo, quần đảo có vai trò to lớn về kinh tế, môi trường và quốc phòng; phát triển tổng hợp kinh tế biển gắn với bảo vệ chủ quyền.",
  r"Việt Nam có đủ cơ sở pháp lí và chứng cứ lịch sử khẳng định chủ quyền đối với hai quần đảo Hoàng Sa và Trường Sa; giải quyết tranh chấp bằng biện pháp hoà bình trên cơ sở luật pháp quốc tế.",
 ], [
 U(r"Bài 30. Phát triển kinh tế và đảm bảo an ninh quốc phòng ở Biển Đông và các đảo, quần đảo", [
   r"<b>Khái quát Biển Đông</b>: là biển rộng (khoảng 3,44 triệu km²), tương đối kín, nằm trong vùng nhiệt đới ẩm gió mùa; được bao bọc bởi nhiều nước (Việt Nam, Trung Quốc, Phi-líp-pin, Ma-lai-xi-a, Bru-nây, In-đô-nê-xi-a…). Vùng biển Việt Nam rộng khoảng 1 triệu km², có hàng nghìn đảo lớn nhỏ (đảo lớn nhất là Phú Quốc), hai quần đảo xa bờ Hoàng Sa (đặc khu Hoàng Sa, thành phố Đà Nẵng) và Trường Sa (đặc khu Trường Sa, tỉnh Khánh Hoà). Biển Đông nằm trên tuyến hàng hải quốc tế nhộn nhịp bậc nhất thế giới.",
   r"<b>Phát triển các ngành kinh tế biển</b>: (1) <b>khai thác tài nguyên sinh vật</b> – hải sản (cá, tôm, mực…), ưu tiên đánh bắt xa bờ, nuôi trồng trên biển; (2) <b>khai thác khoáng sản</b> – dầu khí ở thềm lục địa phía Nam, muối, cát trắng, ti-tan; (3) <b>du lịch biển đảo</b> – nhiều bãi biển, vịnh, đảo đẹp (Hạ Long, Nha Trang, Phú Quốc, Côn Đảo); (4) <b>giao thông vận tải biển</b> – hệ thống cảng biển, dịch vụ hàng hải; ngoài ra năng lượng tái tạo biển (điện gió ngoài khơi). Phát triển kinh tế biển phải bền vững theo Nghị quyết 36-NQ/TW (2018) về Chiến lược phát triển bền vững kinh tế biển Việt Nam đến năm 2030, tầm nhìn đến năm 2045.",
   r"<b>Đảm bảo an ninh quốc phòng</b>: các đảo, quần đảo là hệ thống căn cứ tiền tiêu bảo vệ đất liền, là cơ sở để khẳng định chủ quyền đối với vùng biển và thềm lục địa. Cơ sở pháp lí: Công ước của Liên hợp quốc về Luật biển năm 1982 (UNCLOS; Việt Nam phê chuẩn năm 1994), Luật Biển Việt Nam (2012), Tuyên bố về ứng xử của các bên ở Biển Đông (DOC, 2002), đang đàm phán Bộ quy tắc ứng xử (COC). Nguyên tắc: kiên quyết, kiên trì bảo vệ chủ quyền; giải quyết tranh chấp bằng biện pháp hoà bình; phát triển kinh tế gắn với quốc phòng (khu kinh tế – quốc phòng, đội tàu cá vững mạnh, lực lượng kiểm ngư, cảnh sát biển). Mỗi công dân cần hiểu biết, tuyên truyền và bảo vệ chủ quyền biển đảo.",
  ], S(420, 160, tree("Kinh tế biển tổng hợp", [("Sinh vật biển", "hải sản"), ("Khoáng sản", "dầu khí, muối"), ("Du lịch", "biển, đảo"), ("Giao thông", "cảng biển")], w=96, W=420, rw=200), T(210, 150, "gắn với bảo vệ chủ quyền, an ninh quốc phòng và môi trường biển", "t sm g"), cap="Phát triển tổng hợp kinh tế biển ở Biển Đông"),
  [(r"Giải thích ý nghĩa của các đảo, quần đảo", r"Nêu ý nghĩa theo ba mặt: kinh tế (tài nguyên, du lịch, hậu cần nghề cá) – quốc phòng (tiền tiêu, căn cứ) – chủ quyền (cơ sở xác lập vùng biển, thềm lục địa).",
    [(r"Vì sao phải khẳng định chủ quyền của nước ta đối với các đảo và quần đảo?", [
      r"Các đảo, quần đảo là bộ phận lãnh thổ không thể tách rời; là cơ sở để xác định đường cơ sở, vùng biển và thềm lục địa của nước ta.",
      r"Chúng là hệ thống tiền tiêu bảo vệ đất liền, là nơi trú đậu, hậu cần cho tàu cá, có tài nguyên và giá trị du lịch lớn.",
      r"Khẳng định chủ quyền bằng con đường hoà bình, dựa trên luật pháp quốc tế (UNCLOS 1982) giúp giữ vững môi trường hoà bình, ổn định để phát triển.",
      r"Vậy khẳng định chủ quyền đối với các đảo, quần đảo là bảo vệ toàn vẹn lãnh thổ, quyền lợi kinh tế biển và an ninh quốc gia."])]),
  ]),
 U(r"Bài 31. Tìm hiểu địa lí địa phương (tỉnh, thành phố)", [
   r"<b>Mục tiêu</b>: vận dụng kiến thức địa lí Việt Nam để tìm hiểu tỉnh, thành phố nơi mình sống; lưu ý từ 01/7/2025 cả nước có 34 tỉnh, thành phố, nhiều tỉnh được hợp nhất nên cần dùng tên gọi, diện tích, dân số theo đơn vị hành chính mới (số liệu cũ phải ghi rõ năm và địa giới).",
   r"<b>Dàn ý tìm hiểu</b>: (1) vị trí địa lí, phạm vi lãnh thổ, sự phân chia hành chính; (2) điều kiện tự nhiên và tài nguyên (địa hình, khí hậu, sông ngòi, đất, sinh vật, khoáng sản, biển) – thuận lợi, khó khăn; (3) dân cư và lao động (số dân, mật độ, đô thị hoá, dân tộc, chất lượng lao động); (4) kinh tế (cơ cấu, ngành thế mạnh, phân bố); (5) định hướng phát triển và liên hệ bản thân.",
   r"<b>Cách thực hiện</b>: thu thập tài liệu từ cổng thông tin của tỉnh, niên giám thống kê, bản đồ; xử lí số liệu (tính tỉ trọng, mật độ, tốc độ tăng); vẽ biểu đồ phù hợp; trình bày báo cáo hoặc bài thuyết trình có hình ảnh, bản đồ; trích dẫn nguồn và năm của số liệu.",
  ], S(420, 130, boxes([("Vị trí", "lãnh thổ"), ("Tự nhiên", "tài nguyên"), ("Dân cư", "lao động"), ("Kinh tế", "định hướng")], y=36, w=88, gap=18, W=420), T(210, 112, "Thu thập – xử lí số liệu – vẽ biểu đồ – viết báo cáo", "t sm g"), cap="Các bước tìm hiểu địa lí địa phương"),
  [(r"Chọn biểu đồ phù hợp khi viết báo cáo", r"Quy mô qua nhiều năm ⇒ cột; tốc độ tăng trưởng ⇒ đường; cơ cấu 1–2 năm ⇒ tròn; cơ cấu nhiều năm ⇒ miền; hai đại lượng khác đơn vị ⇒ kết hợp cột – đường.",
    [(r"Một tỉnh có số liệu dân số và tỉ lệ dân thành thị các năm 2015, 2020, 2023. Chọn biểu đồ thể hiện cả hai chỉ tiêu.", [
      r"Dân số (nghìn người) và tỉ lệ dân thành thị (%) có hai đơn vị khác nhau.",
      r"Số dân thể hiện bằng cột (trục trái), tỉ lệ dân thành thị bằng đường (trục phải).",
      r"Vậy nên chọn biểu đồ kết hợp cột và đường."])]),
  ]),
 ]),
]
G = {"12": G12}
