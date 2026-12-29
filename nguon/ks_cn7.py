# Sổ tay Công nghệ 7 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Công nghệ"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def boxes(items, y=40, w=104, h=46, gap=14, x0=None, W=360, cls=("s f1", "s f2")):
    """Hàng hộp nối bằng mũi tên: items là list (tiêu đề, dòng phụ)."""
    n = len(items); tot = n * w + (n - 1) * gap; x = x0 if x0 is not None else (W - tot) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, y0=12, w=106, W=360, rw=170):
    """Sơ đồ cây 1 gốc – nhiều nhánh; kids là list (tiêu đề, dòng phụ 1, [dòng phụ 2])."""
    n = len(kids); cx0 = W / 2; out = R(cx0 - rw / 2, y0, rw, 30, "s f1", 8) + T(cx0, y0 + 20, root, "t b")
    step = W / n
    for i, kid in enumerate(kids):
        cx = step * i + step / 2; a = kid[0]; subs = kid[1:]
        hh = 30 + 16 * len(subs)
        out += L(cx0, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, hh, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 77, a, "t b")
        for j, b in enumerate(subs): out += T(cx, y0 + 94 + 16 * j, b, "t sm")
    return out

# ---------- các hình riêng ----------
def soil():
    # thành phần đất trồng (tỉ lệ thể tích gần đúng của đất tốt)
    parts = [(45, "Chất khoáng", "s f2"), (5, "Hữu cơ", "s f1"), (25, "Nước", "s"), (25, "Không khí", "s thin")]
    x = 20; out = T(168, 20, "hữu cơ 5%", "t sm a")
    for v, lab_, c in parts:
        w = 320 * v / 100; out += R(x, 28, w, 34, c)
        out += T(x + w / 2, 50, "%d%%" % v, "t sm b") if v > 5 else ""
        x += w
    out += T(92, 80, "Chất khoáng", "t sm") + T(220, 80, "Nước", "t sm") + T(300, 80, "Không khí", "t sm")
    out += L(20, 90, 180, 90, "s a") + T(100, 104, "phần rắn", "t sm a") + L(180, 90, 260, 90, "s a") + T(220, 104, "phần lỏng", "t sm a")
    out += L(260, 90, 340, 90, "s a") + T(300, 104, "phần khí", "t sm a")
    out += boxes([("Cày đất", "lật, làm tơi"), ("Bừa, đập đất", "làm nhỏ, phẳng"), ("Lên luống", "dễ tưới, tiêu")], y=118, w=106, h=44, gap=16)
    return out

def cutting():
    out = R(110, 100, 140, 48, "s f2", 4) + T(180, 166, "giá thể ẩm (đất trộn cát, trấu)", "t sm")
    out += L(180, 128, 180, 22, "s") + L(174, 132, 186, 124, "s a")  # vết cắt vát
    out += E(160, 32, 18, 8, "s f1") + E(200, 46, 18, 8, "s f1") + E(160, 62, 18, 8, "s f1")
    out += L(178, 130, 164, 142, "s thin") + L(182, 130, 196, 142, "s thin") + L(180, 131, 180, 144, "s thin")
    out += T(130, 18, "lá cắt bớt 1/2", "t sm", "end") + L(132, 20, 144, 28, "s thin")
    out += T(230, 74, "cành bánh tẻ", "t sm", "start") + L(184, 80, 226, 72, "s thin")
    out += T(230, 90, "dài 10–15 cm", "t sm", "start")
    out += T(262, 128, "rễ mới mọc", "t sm a", "start") + L(197, 140, 258, 126, "s thin")
    out += T(98, 128, "cắt vát", "t sm a", "end") + L(100, 125, 172, 129, "s thin")
    return out

def plant_hole():
    out = L(20, 70, 130, 70, "s") + L(230, 70, 340, 70, "s")
    out += P([(130, 70), (130, 150), (230, 150), (230, 70)], "s d", False)
    out += R(158, 98, 44, 52, "s f1", 6) + L(180, 98, 180, 40, "s") + E(170, 48, 12, 5, "s f2") + E(192, 58, 12, 5, "s f2")
    out += P([(130, 70), (158, 98), (158, 150), (130, 150)], "s f2") + P([(230, 70), (202, 98), (202, 150), (230, 150)], "s f2")
    out += T(180, 168, "hố ≈ 30–40 cm", "t sm")
    out += T(118, 60, "mặt đất", "t sm", "end")
    out += T(240, 110, "bầu đất (bỏ vỏ)", "t sm", "start") + L(204, 120, 238, 110, "s thin")
    out += T(240, 140, "đất lấp, nén chặt", "t sm", "start") + L(222, 140, 238, 140, "s thin")
    out += T(206, 42, "cây con", "t sm", "start")
    return out

def pond():
    out = P([(20, 40), (70, 40), (110, 140), (250, 140), (290, 40), (340, 40)], "s", False)
    out += P([(84, 72), (110, 140), (250, 140), (276, 72)], "s f2")
    out += R(110, 140, 140, 10, "s f1") + T(180, 166, "lớp bùn đáy (vét bớt, chỉ để 20–30 cm)", "t sm")
    out += L(300, 72, 300, 140, "s a") + T(306, 110, "sâu", "t sm a", "start") + T(306, 126, "1,2–1,5 m", "t sm a", "start")
    out += L(296, 72, 304, 72, "s a") + L(296, 140, 304, 140, "s a")
    out += T(180, 100, "nước xanh nõn chuối", "t sm") + T(180, 116, "pH 6,5–8,5", "t sm")
    out += T(45, 30, "bờ ao", "t sm") + T(180, 62, "mặt nước", "t sm g")
    return out

def secchi():
    out = L(40, 60, 320, 60, "s g") + T(318, 52, "mặt nước", "t sm g", "end")
    out += L(120, 14, 120, 130, "s") + E(120, 132, 30, 7, "s f1")
    out += P([(90, 132), (120, 132), (120, 125)], "s f2") + P([(120, 132), (150, 132), (120, 139)], "s f2")
    out += L(80, 60, 80, 132, "s a") + L(74, 60, 86, 60, "s a") + L(74, 132, 86, 132, "s a")
    out += T(70, 100, "độ trong", "t sm a", "end")
    out += T(170, 92, "Đĩa Secchi trắng – đen", "t sm", "start") + T(170, 108, "thả đến khi vừa mất hút", "t sm", "start")
    out += T(170, 124, "tốt nhất: 20–30 cm", "t sm b", "start")
    return out

def causes():
    out = R(120, 10, 120, 30, "s f1", 8) + T(180, 30, "Bệnh vật nuôi", "t b")
    out += L(180, 40, 95, 58) + L(180, 40, 265, 58)
    out += R(15, 58, 160, 92, "s", 8) + T(95, 78, "Sinh học", "t b")
    for j, s in enumerate(["vi khuẩn, virus", "kí sinh trùng (giun, ve)", "→ thường lây lan, thành dịch"]): out += T(95, 98 + 17 * j, s, "t sm" + (" a" if j == 2 else ""))
    out += R(185, 58, 160, 92, "s f2", 8) + T(265, 78, "Phi sinh học", "t b")
    for j, s in enumerate(["thời tiết, chấn thương", "ngộ độc, thiếu chất", "→ không lây lan"]): out += T(265, 98 + 17 * j, s, "t sm" + (" a" if j == 2 else ""))
    return out

G7 = [
CH(r"Chương I. Mở đầu về trồng trọt", [
  r"Vai trò, triển vọng của trồng trọt; các nhóm cây trồng, phương thức trồng trọt và ngành nghề liên quan.",
  r"Quy trình trồng trọt: làm đất, bón phân lót → gieo trồng → chăm sóc, phòng trừ sâu bệnh → thu hoạch.",
  r"Nhân giống cây trồng bằng giâm cành; dự án trồng rau an toàn.",
 ], [
 U(r"Bài 1. Giới thiệu về trồng trọt", [
   r"<b>Vai trò</b>: trồng trọt cung cấp lương thực, thực phẩm cho con người; thức ăn cho chăn nuôi; nguyên liệu cho công nghiệp chế biến (đường, chè, cà phê, cao su…); nông sản xuất khẩu (gạo, cà phê, hồ tiêu, điều); tạo việc làm và góp phần bảo vệ môi trường.",
   r"<b>Triển vọng</b>: Việt Nam có khí hậu nhiệt đới gió mùa, đất đai đa dạng, người lao động cần cù; trồng trọt đang chuyển sang ứng dụng công nghệ cao (nhà kính, tưới nhỏ giọt, cảm biến, thuỷ canh), sản xuất theo tiêu chuẩn VietGAP, hữu cơ, gắn với chế biến và xuất khẩu.",
   r"<b>Các nhóm cây trồng</b> (theo mục đích sử dụng): cây lương thực (lúa, ngô, khoai, sắn), cây thực phẩm (rau, đậu), cây công nghiệp (chè, cà phê, cao su, mía, hồ tiêu), cây ăn quả (cam, xoài, nhãn, thanh long), cây hoa – cây cảnh, cây dược liệu (đinh lăng, nghệ, sâm).",
   r"<b>Phương thức trồng trọt</b>: trồng ngoài tự nhiên (chi phí thấp, phụ thuộc thời tiết); trồng trong nhà có mái che (nhà kính, nhà lưới – chủ động điều khiển nhiệt độ, ánh sáng, hạn chế sâu bệnh, năng suất cao nhưng đầu tư lớn); kết hợp cả hai.",
   r"<b>Ngành nghề</b>: kĩ sư trồng trọt (hướng dẫn kĩ thuật trồng, chăm sóc), kĩ sư bảo vệ thực vật (phòng trừ sâu bệnh), kĩ sư chọn tạo giống cây trồng. Người làm nghề cần yêu thiên nhiên, chăm chỉ, có kiến thức sinh học, hoá học.",
  ], S(400, 140, tree("Nhóm cây trồng", [("Lương thực", "lúa, ngô"), ("Thực phẩm", "rau, đậu"), ("Công nghiệp", "chè, cà phê"), ("Ăn quả", "cam, xoài")], w=92, W=400), cap="Phân loại cây trồng theo mục đích sử dụng"),
  [(r"Xếp cây trồng vào nhóm", r"Xác định bộ phận và mục đích sử dụng chính của sản phẩm: làm lương thực, thực phẩm, nguyên liệu chế biến công nghiệp, quả để ăn, làm cảnh hay làm thuốc.",
    [(r"Xếp các cây sau vào nhóm: lúa, cà phê, bắp cải, thanh long, đinh lăng, cao su.", [
      r"Lúa cho hạt gạo làm lương thực ⇒ cây lương thực.",
      r"Cà phê, cao su cho nguyên liệu chế biến công nghiệp ⇒ cây công nghiệp.",
      r"Bắp cải dùng làm rau ăn ⇒ cây thực phẩm; thanh long ⇒ cây ăn quả; đinh lăng ⇒ cây dược liệu.",
      r"Vậy: lương thực – lúa; công nghiệp – cà phê, cao su; thực phẩm – bắp cải; ăn quả – thanh long; dược liệu – đinh lăng."])]),
   (r"Chọn phương thức trồng trọt", r"So sánh điều kiện (vốn, thời tiết, giá trị sản phẩm) với ưu, nhược điểm của trồng ngoài tự nhiên và trồng trong nhà có mái che.",
    [(r"Một hộ ở Đà Lạt muốn trồng dâu tây quanh năm, ít sâu bệnh, bán giá cao. Nên chọn phương thức nào?", [
      r"Dâu tây giá trị cao, dễ hỏng do mưa và sâu bệnh.",
      r"Nhà kính (nhà màng) che mưa, chủ động điều kiện, hạn chế sâu bệnh, cho thu hoạch quanh năm.",
      r"Chi phí đầu tư lớn nhưng được bù bởi giá trị sản phẩm cao.",
      r"Vậy nên trồng dâu tây trong nhà có mái che (nhà kính) kết hợp tưới nhỏ giọt."])]),
  ]),
 U(r"Bài 2. Làm đất trồng cây", [
   r"<b>Đất trồng</b> là lớp bề mặt tơi xốp của vỏ Trái Đất, trên đó cây có thể sinh sống và tạo ra sản phẩm. Đất cung cấp nước, chất dinh dưỡng, không khí và giữ cho cây đứng vững.",
   r"<b>Thành phần đất</b>: phần rắn (chất khoáng và chất hữu cơ) cung cấp chất dinh dưỡng; phần lỏng (nước trong đất) hoà tan chất dinh dưỡng; phần khí (không khí trong khe hở) cung cấp oxygen cho rễ hô hấp. Đất tốt có tỉ lệ cân đối, tơi xốp, giữ nước và thoáng khí.",
   r"<b>Quy trình làm đất</b>: <b>cày đất</b> (xáo trộn lớp đất mặt sâu 20–30 cm, lật úp cỏ dại, làm đất tơi xốp) → <b>bừa, đập đất</b> (làm nhỏ đất, san phẳng, thu gom cỏ dại, trộn đều phân) → <b>lên luống</b> (dễ chăm sóc, tưới và tiêu nước; với cây trồng cạn như rau, khoai, ngô).",
   r"<b>Bón phân lót</b>: bón trước khi gieo trồng (rải trên mặt ruộng rồi cày bừa vùi, hoặc bón vào hốc, rạch), thường dùng phân chuồng ủ hoai, phân lân, phân hữu cơ để cung cấp dinh dưỡng ngay từ đầu.",
   r"Lưu ý: không cày quá sâu ở đất có tầng mặt mỏng; lên luống theo hướng Bắc – Nam để cây nhận ánh sáng đều; luống cao ở nơi trũng, dễ ngập.",
  ], S(360, 170, soil(), cap="Thành phần đất trồng và quy trình làm đất"),
  [(r"Giải thích tác dụng của các khâu làm đất", r"Gắn mỗi khâu với tác dụng đối với đất và rễ cây: tơi xốp – thoáng khí – sạch cỏ – dễ tưới tiêu.",
    [(r"Vì sao trước khi trồng rau cải phải cày, bừa và lên luống?", [
      r"Cày làm đất tơi xốp, thoáng khí, vùi lấp cỏ dại ⇒ rễ rau phát triển tốt.",
      r"Bừa làm nhỏ, phẳng đất, trộn đều phân bón ⇒ hạt nảy mầm đều.",
      r"Lên luống giúp tưới, tiêu nước dễ, không bị úng, thuận tiện chăm sóc.",
      r"Vậy làm đất kĩ tạo điều kiện tốt nhất cho rau cải sinh trưởng và cho năng suất cao."])]),
   (r"Tính lượng phân bón lót", r"Lượng phân = định mức (kg/m² hoặc kg/sào) × diện tích; đổi đơn vị diện tích nếu cần (1 sào Bắc Bộ = 360 m²).",
    [(r"Bón lót phân chuồng hoai cho luống rau theo định mức 2 kg/m². Vườn có 5 luống, mỗi luống dài 10 m, rộng 1,2 m. Cần bao nhiêu phân?", [
      r"Diện tích một luống: $10 \cdot 1{,}2 = 12$ m².",
      r"Diện tích 5 luống: $5 \cdot 12 = 60$ m².",
      r"Lượng phân: $60 \cdot 2 = 120$ kg.",
      r"Vậy cần 120 kg phân chuồng hoai để bón lót."])]),
  ]),
 U(r"Bài 3. Gieo trồng, chăm sóc và phòng trừ sâu bệnh cho cây trồng", [
   r"<b>Gieo trồng</b>: chọn đúng <b>thời vụ</b> (khoảng thời gian thích hợp với khí hậu và đặc tính cây); kiểm tra hạt giống (tỉ lệ nảy mầm cao, không sâu bệnh) và xử lí hạt (phơi, ngâm nước ấm, dùng hoá chất) để hạt nảy mầm nhanh, đều. Có thể <b>gieo hạt</b> (vãi, theo hàng, theo hốc) hoặc <b>trồng cây con</b>; đảm bảo mật độ, khoảng cách, độ nông sâu phù hợp.",
   r"Tỉ lệ nảy mầm: $\text{TLNM} = \dfrac{\text{số hạt nảy mầm}}{\text{tổng số hạt đem thử}} \cdot 100\%$. Hạt giống tốt thường có tỉ lệ nảy mầm trên 80–90%.",
   r"<b>Chăm sóc</b>: tỉa cây yếu, dặm cây vào chỗ thiếu; làm cỏ, vun xới (diệt cỏ dại, làm đất thoáng, chống đổ); tưới, tiêu nước hợp lí (tưới gốc, tưới phun, tưới nhỏ giọt, tưới thấm; tháo nước khi úng); <b>bón phân thúc</b> trong thời gian cây sinh trưởng (thường dùng phân đạm, kali, phân hoá học dễ tan).",
   r"<b>Nguyên tắc phòng trừ sâu bệnh</b>: phòng là chính; trừ sớm, kịp thời, nhanh chóng và triệt để; sử dụng tổng hợp các biện pháp.",
   r"<b>Biện pháp</b>: canh tác (vệ sinh đồng ruộng, luân canh, gieo đúng thời vụ), dùng giống chống chịu sâu bệnh, thủ công (bắt sâu, ngắt lá bệnh, bẫy đèn), sinh học (dùng thiên địch như ong mắt đỏ, bọ rùa; chế phẩm vi sinh), hoá học (thuốc bảo vệ thực vật – chỉ dùng khi cần, đúng thuốc, đúng liều, đúng lúc, đúng cách, đảm bảo thời gian cách li).",
  ], S(400, 140, tree("Phòng trừ sâu bệnh", [("Canh tác", "luân canh"), ("Giống", "kháng bệnh"), ("Thủ công", "bắt, ngắt"), ("Sinh học", "thiên địch"), ("Hoá học", "thuốc BVTV")], w=74, W=400), cap="Các biện pháp phòng trừ sâu bệnh hại cây trồng"),
  [(r"Tính tỉ lệ nảy mầm", r"Đếm số hạt nảy mầm trong mẫu thử, chia cho tổng số hạt rồi nhân 100%; so sánh với yêu cầu để quyết định có dùng làm giống hay không.",
    [(r"Thử 200 hạt đậu xanh, sau 4 ngày có 176 hạt nảy mầm. Tính tỉ lệ nảy mầm. Lô hạt có nên dùng làm giống không (yêu cầu ≥ 85%)?", [
      r"$\text{TLNM} = \dfrac{176}{200} \cdot 100\% = 88\%$.",
      r"$88\% \ge 85\%$ nên đạt yêu cầu.",
      r"Vậy tỉ lệ nảy mầm là 88%, lô hạt dùng được làm giống."])]),
   (r"Chọn biện pháp phòng trừ phù hợp", r"Ưu tiên biện pháp an toàn (canh tác, thủ công, sinh học); chỉ dùng thuốc hoá học khi sâu bệnh phát triển mạnh, theo nguyên tắc 4 đúng.",
    [(r"Ruộng rau cải xuất hiện ít sâu xanh ăn lá, rau sắp đến ngày thu hoạch. Nên xử lí thế nào?", [
      r"Sâu ít ⇒ dùng biện pháp thủ công: bắt sâu, ngắt bỏ lá bị hại.",
      r"Có thể dùng chế phẩm sinh học (ví dụ chế phẩm Bt) an toàn cho người.",
      r"Không phun thuốc hoá học vì rau sắp thu hoạch, không đảm bảo thời gian cách li.",
      r"Vậy nên bắt sâu thủ công kết hợp chế phẩm sinh học để có rau an toàn."])]),
  ]),
 U(r"Bài 4. Thu hoạch sản phẩm trồng trọt", [
   r"<b>Yêu cầu</b>: thu hoạch đúng thời điểm (đúng độ chín, sau thời gian cách li thuốc bảo vệ thực vật), nhanh gọn, cẩn thận để giảm hao hụt và giữ chất lượng sản phẩm.",
   r"<b>Phương pháp</b>: <b>hái</b> (cam, chè, đậu, cà chua), <b>nhổ</b> (lạc, cà rốt, su hào), <b>đào</b> (khoai lang, sắn, khoai tây), <b>cắt</b> (lúa, rau cải, bắp cải, chuối). Ngày nay nhiều khâu đã được cơ giới hoá: máy gặt đập liên hợp, máy thu hoạch mía, máy hái chè.",
   r"<b>Dụng cụ</b>: kéo cắt cành, liềm, dao, cuốc, xẻng, rổ, sọt, thùng nhựa có lót; nên thu hoạch vào lúc trời mát, tránh mưa.",
   r"Sau thu hoạch cần <b>sơ chế, bảo quản</b> (làm sạch, phân loại, làm khô, bảo quản lạnh) và có thể <b>chế biến</b> (sấy, muối chua, làm mứt) để kéo dài thời gian sử dụng, tăng giá trị.",
  ], S(360, 130, table(10, 8, [["Phương pháp", "Ví dụ", "Dụng cụ"], ["Hái", "cam, chè, cà chua", "kéo, rổ, thang"], ["Nhổ", "lạc, cà rốt", "tay, xẻng nhỏ"], ["Đào", "khoai lang, sắn", "cuốc, mai, xẻng"], ["Cắt", "lúa, bắp cải", "liềm, dao, máy gặt"]], [90, 130, 120], rh=23), cap="Các phương pháp thu hoạch"),
  [(r"Chọn phương pháp thu hoạch", r"Xét bộ phận cần lấy (quả, củ, thân, lá, hạt) và vị trí của nó (trên cây, sát mặt đất, sâu trong đất) để chọn hái, nhổ, đào hay cắt.",
    [(r"Chọn phương pháp thu hoạch cho: khoai lang, xoài, lúa, củ cải.", [
      r"Khoai lang cho củ nằm sâu trong đất ⇒ đào.",
      r"Xoài cho quả trên cây ⇒ hái (dùng kéo hoặc sào có lưới).",
      r"Lúa lấy hạt trên bông, cây mọc thành khóm ⇒ cắt (liềm, máy gặt).",
      r"Củ cải có củ nông, thân lá chắc ⇒ nhổ.",
      r"Vậy: khoai lang – đào; xoài – hái; lúa – cắt; củ cải – nhổ."])]),
  ]),
 U(r"Bài 5. Nhân giống cây trồng bằng phương pháp giâm cành", [
   r"<b>Giâm cành</b> là phương pháp nhân giống vô tính: cắt một đoạn cành (thân) tách khỏi cây mẹ, cắm vào giá thể (đất, cát, trấu…) để đoạn cành ra rễ, phát triển thành cây mới.",
   r"<b>Ưu điểm</b>: cây con giữ nguyên đặc tính tốt của cây mẹ, nhanh cho thu hoạch, tạo được nhiều cây con trong thời gian ngắn, kĩ thuật đơn giản. Áp dụng cho cây dễ ra rễ: hoa hồng, cúc, rau muống, rau ngót, sắn, mía, dâu tằm, chanh…",
   r"<b>Quy trình</b>: (1) chọn cành giâm: cành bánh tẻ (không quá non, không quá già), khoẻ, không sâu bệnh; (2) cắt cành giâm dài khoảng 10–15 cm, có 2–4 lá, cắt vát; cắt bớt khoảng 1/2 phiến lá để giảm thoát hơi nước; (3) xử lí cành giâm: nhúng gốc vào thuốc kích thích ra rễ; (4) cắm cành giâm nghiêng hoặc thẳng vào giá thể ẩm, sâu 3–5 cm; (5) chăm sóc: tưới ẩm, che nắng, phun sương giữ ẩm cho lá.",
   r"Lưu ý: cắt vát để tăng diện tích tiếp xúc, cành ra nhiều rễ; dùng dao, kéo sắc để không dập vỏ; không tưới quá nhiều gây úng thối gốc cành.",
  ], S(360, 175, cutting(), cap="Cành giâm cắm vào giá thể"),
  [(r"Giải thích các yêu cầu kĩ thuật giâm cành", r"Liên hệ mỗi thao tác với khả năng ra rễ và sự mất nước của cành (cành chưa có rễ nên không hút nước được nhiều).",
    [(r"Vì sao khi giâm cành phải cắt bớt phiến lá và chọn cành bánh tẻ?", [
      r"Cành giâm chưa có rễ, hút nước rất ít; lá thoát hơi nước nhiều làm cành héo ⇒ cắt bớt lá để giảm thoát hơi nước.",
      r"Cành quá non dễ héo, thối; cành quá già khó ra rễ.",
      r"Cành bánh tẻ có đủ chất dự trữ và khả năng ra rễ tốt.",
      r"Vậy cắt bớt lá giúp cành không bị héo, còn chọn cành bánh tẻ giúp cành nhanh ra rễ, tỉ lệ sống cao."])]),
   (r"Tính tỉ lệ sống của cành giâm", r"Tỉ lệ sống = số cành ra rễ, sống ÷ tổng số cành giâm × 100%.",
    [(r"Giâm 60 cành hoa hồng, sau 3 tuần có 51 cành ra rễ. Tính tỉ lệ sống.", [
      r"Tỉ lệ sống $= \dfrac{51}{60} \cdot 100\% = 85\%$.",
      r"Vậy tỉ lệ cành giâm sống là 85%."])]),
  ]),
 U(r"Bài 6. Dự án: Trồng rau an toàn", [
   r"<b>Rau an toàn</b> là rau có dư lượng thuốc bảo vệ thực vật, nitrat, kim loại nặng và vi sinh vật gây hại trong giới hạn cho phép, không gây hại cho người dùng.",
   r"<b>Các bước</b>: chọn loại rau phù hợp mùa vụ và điều kiện (rau cải, xà lách, rau muống…) → chuẩn bị đất hoặc giá thể sạch, dụng cụ (thùng xốp, chậu) → gieo hạt hoặc trồng cây con → chăm sóc (tưới nước sạch, bón phân hữu cơ hoai, phòng trừ sâu bệnh bằng biện pháp thủ công, sinh học) → thu hoạch đúng lúc.",
   r"Nguyên tắc: dùng nước tưới sạch; không dùng phân tươi; hạn chế phân hoá học, ngừng bón đạm trước khi thu hoạch; không dùng thuốc hoá học hoặc chỉ dùng thuốc ít độc và đảm bảo thời gian cách li.",
   r"Báo cáo dự án gồm: mục tiêu, kế hoạch (công việc – người phụ trách – thời gian), nhật kí theo dõi cây, chi phí, kết quả và bài học kinh nghiệm.",
  ], S(360, 110, boxes([("Chuẩn bị", "đất, giống"), ("Gieo trồng", "đúng mật độ"), ("Chăm sóc", "tưới, bón"), ("Thu hoạch", "đúng lúc")], y=32, w=78, gap=12), cap="Các bước trồng rau an toàn"),
  [(r"Tính chi phí và lợi nhuận dự án", r"Lập bảng các khoản chi (giống, giá thể, phân, dụng cụ); tính doanh thu = sản lượng × giá bán; lợi nhuận = doanh thu − chi phí.",
    [(r"Nhóm trồng rau cải trong thùng xốp: hạt giống 20 000 đồng, giá thể 60 000 đồng, phân hữu cơ 40 000 đồng, thùng xốp 80 000 đồng. Thu được 12 kg rau, bán 25 000 đồng/kg. Tính lợi nhuận.", [
      r"Tổng chi phí: $20\,000 + 60\,000 + 40\,000 + 80\,000 = 200\,000$ đồng.",
      r"Doanh thu: $12 \cdot 25\,000 = 300\,000$ đồng.",
      r"Lợi nhuận: $300\,000 - 200\,000 = 100\,000$ đồng (thùng xốp còn dùng được cho vụ sau).",
      r"Vậy nhóm lãi 100 000 đồng."])]),
  ]),
 U(r"Ôn tập chương I. Quy trình trồng trọt", [
   r"Quy trình trồng trọt gồm 4 khâu nối tiếp: <b>làm đất, bón phân lót</b> → <b>gieo trồng</b> → <b>chăm sóc</b> (tỉa dặm, làm cỏ vun xới, tưới tiêu, bón thúc, phòng trừ sâu bệnh) → <b>thu hoạch</b>.",
   r"Phân biệt <b>bón lót</b> (trước khi gieo trồng, chủ yếu phân hữu cơ, phân lân – phân khó tan, tác dụng lâu dài) và <b>bón thúc</b> (trong quá trình cây sinh trưởng, chủ yếu phân đạm, kali dễ tan – cây dùng được ngay).",
   r"Mật độ trồng: số cây trên đơn vị diện tích; với trồng theo hàng: $\text{số cây} = \dfrac{\text{diện tích}}{\text{khoảng cách hàng} \times \text{khoảng cách cây}}$.",
  ], S(360, 110, boxes([("Làm đất", "bón lót"), ("Gieo trồng", "thời vụ"), ("Chăm sóc", "bón thúc"), ("Thu hoạch", "đúng độ chín")], y=32, w=78, gap=12), cap="Bốn khâu của quy trình trồng trọt"),
  [(r"Tính số cây giống cần trồng", r"Đổi đơn vị về mét; diện tích mỗi cây chiếm = khoảng cách hàng × khoảng cách cây; số cây = diện tích ruộng ÷ diện tích mỗi cây.",
    [(r"Trồng ngô trên mảnh đất 400 m², hàng cách hàng 70 cm, cây cách cây 25 cm (mỗi hốc 1 cây). Cần bao nhiêu cây?", [
      r"Diện tích mỗi cây: $0{,}7 \cdot 0{,}25 = 0{,}175$ m².",
      r"Số cây: $400 : 0{,}175 \approx 2\,286$ cây.",
      r"Vậy cần khoảng 2 286 cây ngô (nên chuẩn bị dư khoảng 5–10% để trồng dặm)."])]),
   (r"Phân biệt bón lót và bón thúc", r"Dựa vào thời điểm bón và loại phân.",
    [(r"Bác nông dân rải phân chuồng hoai rồi cày vùi trước khi cấy lúa; 15 ngày sau cấy lại rải phân đạm. Hai lần đó là bón gì?", [
      r"Lần 1: bón trước khi cấy, phân chuồng hoai ⇒ bón lót.",
      r"Lần 2: bón khi cây đang sinh trưởng, phân đạm dễ tan ⇒ bón thúc.",
      r"Vậy lần đầu là bón lót, lần sau là bón thúc."])]),
  ]),
 ]),
CH(r"Chương II. Trồng, chăm sóc và bảo vệ rừng", [
  r"Khái niệm, vai trò của rừng; ba loại rừng: sản xuất, phòng hộ, đặc dụng.",
  r"Thời vụ, kĩ thuật trồng rừng bằng cây con có bầu, chăm sóc rừng sau trồng; bảo vệ rừng.",
 ], [
 U(r"Bài 7. Giới thiệu về rừng", [
   r"<b>Rừng</b> là một hệ sinh thái gồm các loài thực vật rừng, động vật rừng, nấm, vi sinh vật, đất rừng và các yếu tố môi trường khác, trong đó cây gỗ, tre nứa hoặc cây họ cau là thành phần chính, có độ che phủ tán rừng từ 10% trở lên (theo Luật Lâm nghiệp 2017, diện tích liền vùng từ 0,3 ha trở lên).",
   r"<b>Vai trò</b>: cung cấp gỗ, lâm sản ngoài gỗ (tre, nứa, dược liệu, mật ong); cung cấp oxygen, hấp thụ khí carbon dioxide, điều hoà khí hậu; giữ đất, chống xói mòn, hạn chế lũ lụt, sạt lở; chắn gió, chắn cát ven biển; là nơi sống của nhiều loài sinh vật (bảo tồn đa dạng sinh học); phục vụ du lịch, nghiên cứu; tạo việc làm cho người dân.",
   r"<b>Ba loại rừng</b> (theo mục đích sử dụng): <b>rừng sản xuất</b> – chủ yếu cung cấp gỗ, lâm sản (rừng keo, bạch đàn, thông); <b>rừng phòng hộ</b> – bảo vệ nguồn nước, đất, chống xói mòn, sạt lở, lũ, chắn sóng, chắn cát (rừng đầu nguồn, rừng ngập mặn ven biển); <b>rừng đặc dụng</b> – bảo tồn thiên nhiên, nguồn gen, nghiên cứu, du lịch (vườn quốc gia Cúc Phương, Cát Tiên, khu bảo tồn).",
   r"Lưu ý hay nhầm: rừng ngập mặn ven biển chủ yếu là rừng phòng hộ (chắn sóng, gió bão), còn vườn quốc gia là rừng đặc dụng dù có thể đón khách du lịch.",
  ], S(360, 148, tree("Rừng (theo mục đích)", [("Sản xuất", "gỗ, lâm sản", "keo, bạch đàn"), ("Phòng hộ", "đầu nguồn,", "ven biển"), ("Đặc dụng", "vườn quốc gia,", "khu bảo tồn")], w=110), cap="Ba loại rừng ở Việt Nam"),
  [(r"Nhận biết loại rừng", r"Xác định mục đích chính của khu rừng: khai thác lâm sản ⇒ sản xuất; bảo vệ đất, nước, chắn gió cát ⇒ phòng hộ; bảo tồn, nghiên cứu ⇒ đặc dụng.",
    [(r"Cho biết loại rừng: (a) rừng keo trồng để làm gỗ dăm, (b) rừng đước ven biển Cà Mau chắn sóng, (c) Vườn quốc gia Cúc Phương.", [
      r"(a) Trồng để khai thác gỗ ⇒ rừng sản xuất.",
      r"(b) Chắn sóng, gió, bảo vệ bờ biển ⇒ rừng phòng hộ.",
      r"(c) Bảo tồn hệ sinh thái, nguồn gen quý ⇒ rừng đặc dụng.",
      r"Vậy (a) sản xuất, (b) phòng hộ, (c) đặc dụng."])]),
   (r"Giải thích vai trò của rừng", r"Nêu tác động của rừng tới đất, nước, khí hậu, sinh vật và con người; so sánh khi còn rừng và khi mất rừng.",
    [(r"Vì sao phá rừng đầu nguồn làm lũ quét, sạt lở ở vùng núi tăng lên?", [
      r"Tán rừng giữ lại một phần nước mưa, thảm mục và rễ cây giúp nước thấm vào đất, chảy chậm.",
      r"Rễ cây giữ chặt đất, chống xói mòn.",
      r"Mất rừng, nước mưa chảy tràn nhanh trên mặt đất dốc, cuốn theo đất đá.",
      r"Vậy phá rừng đầu nguồn làm nước tập trung nhanh và đất mất liên kết, gây lũ quét, sạt lở."])]),
  ]),
 U(r"Bài 8. Trồng, chăm sóc và bảo vệ rừng", [
   r"<b>Thời vụ trồng rừng</b>: miền Bắc trồng vào mùa xuân và mùa thu; miền Trung, miền Nam trồng vào mùa mưa. Thời tiết ẩm, mát giúp cây con dễ sống.",
   r"<b>Trồng cây con có bầu</b>: tạo lỗ trong hố đất (hố khoảng 30×30×30 cm hoặc 40×40×40 cm, đã bón lót) → rạch bỏ vỏ bầu (không làm vỡ bầu đất) → đặt bầu vào lỗ ngay ngắn → lấp đất kín bầu → nén chặt đất xung quanh → vun gốc. <b>Cây con rễ trần</b>: đặt cây thẳng, rễ không bị gập, lấp đất kín cổ rễ, nén chặt, vun gốc; nên trồng ngay sau khi nhổ.",
   r"<b>Chăm sóc rừng sau trồng</b>: làm hàng rào bảo vệ, phát quang cây dại, làm cỏ, xới đất vun gốc, bón phân, tỉa cây xấu và dặm cây chết. Thường chăm sóc liên tục 3–4 năm đầu, mỗi năm 1–3 lần.",
   r"<b>Bảo vệ rừng</b>: ngăn chặn chặt phá, khai thác trái phép, đốt rừng làm nương rẫy; phòng cháy, chữa cháy rừng (nhất là mùa khô); phòng trừ sâu bệnh hại rừng; giao khoán rừng cho hộ dân; tuyên truyền, xử lí nghiêm vi phạm. Học sinh có thể tham gia trồng cây, không đốt lửa trong rừng, báo tin khi phát hiện cháy hoặc chặt phá.",
  ], S(360, 178, plant_hole(), cap="Đặt bầu cây con vào hố, lấp đất và nén chặt"),
  [(r"Sắp xếp quy trình trồng rừng", r"Nhớ thứ tự: tạo lỗ → rạch vỏ bầu → đặt bầu → lấp đất → nén chặt → vun gốc; giải thích ý nghĩa từng bước.",
    [(r"Một bạn đặt cả bầu (chưa rạch vỏ nilon) xuống hố rồi lấp đất. Việc làm đó sai ở đâu? Hậu quả gì?", [
      r"Bạn đã bỏ qua bước rạch bỏ vỏ bầu.",
      r"Vỏ nilon cản rễ cây đâm ra đất xung quanh, rễ bị cuộn trong bầu, cây chậm lớn, dễ chết; nilon còn gây ô nhiễm đất.",
      r"Cần rạch bỏ vỏ bầu nhẹ nhàng, giữ nguyên bầu đất rồi mới đặt vào hố.",
      r"Vậy phải rạch bỏ vỏ bầu trước khi đặt cây để rễ phát triển bình thường."])]),
   (r"Tính số cây và mật độ trồng rừng", r"Mỗi cây chiếm diện tích = khoảng cách hàng × khoảng cách cây; 1 ha = 10 000 m²; số cây = diện tích ÷ diện tích mỗi cây.",
    [(r"Trồng keo theo khoảng cách 2,5 m × 2,5 m. Tính số cây cần cho 1 ha; nếu tỉ lệ cây chết 10% thì cần chuẩn bị bao nhiêu cây để trồng dặm?", [
      r"Diện tích mỗi cây: $2{,}5 \cdot 2{,}5 = 6{,}25$ m².",
      r"Số cây trên 1 ha: $10\,000 : 6{,}25 = 1\,600$ cây.",
      r"Số cây dặm: $10\% \cdot 1\,600 = 160$ cây.",
      r"Vậy cần 1 600 cây/ha và chuẩn bị thêm 160 cây để trồng dặm."])]),
  ]),
 U(r"Ôn tập chương II. Rừng và bảo vệ rừng", [
   r"Rừng là hệ sinh thái; có ba loại: sản xuất, phòng hộ, đặc dụng. Vai trò: kinh tế (gỗ, lâm sản), môi trường (điều hoà khí hậu, giữ đất, giữ nước, chống thiên tai), xã hội (việc làm, du lịch, văn hoá).",
   r"Trồng rừng đúng thời vụ, đúng kĩ thuật; chăm sóc 3–4 năm đầu; bảo vệ rừng là trách nhiệm của toàn xã hội.",
   r"Nguyên nhân rừng bị suy giảm: khai thác quá mức, đốt nương làm rẫy, cháy rừng, chuyển đổi đất rừng sang mục đích khác, sâu bệnh, thiên tai.",
  ], S(360, 110, boxes([("Trồng rừng", "đúng thời vụ"), ("Chăm sóc", "3–4 năm đầu"), ("Bảo vệ", "chống cháy, phá")], y=32), cap="Trồng – chăm sóc – bảo vệ rừng"),
  [(r"Đề xuất biện pháp bảo vệ rừng", r"Chỉ ra nguyên nhân gây hại cho rừng trong tình huống, đề xuất biện pháp phù hợp với khả năng của từng đối tượng.",
    [(r"Mùa khô, nhóm bạn đi cắm trại gần rừng thông muốn đốt lửa nướng thức ăn. Em sẽ khuyên các bạn thế nào?", [
      r"Mùa khô, lá thông khô và nhựa thông rất dễ bắt lửa, gió có thể làm lửa lan nhanh thành cháy rừng.",
      r"Không đốt lửa trong hoặc sát bìa rừng; mang theo thức ăn đã chế biến sẵn.",
      r"Nếu thấy khói, lửa phải báo ngay cho kiểm lâm, chính quyền địa phương (gọi 114).",
      r"Vậy em khuyên các bạn tuyệt đối không đốt lửa gần rừng để phòng cháy rừng."])]),
  ]),
 ]),
CH(r"Chương III. Mở đầu về chăn nuôi", [
  r"Vai trò, triển vọng của chăn nuôi; vật nuôi phổ biến và đặc trưng vùng miền; phương thức chăn nuôi.",
  r"Nuôi dưỡng, chăm sóc vật nuôi non, đực giống, cái sinh sản; vệ sinh chuồng trại.",
  r"Nguyên nhân gây bệnh, phòng và trị bệnh cho vật nuôi.",
 ], [
 U(r"Bài 9. Giới thiệu về chăn nuôi", [
   r"<b>Vai trò</b>: cung cấp thực phẩm giàu dinh dưỡng (thịt, trứng, sữa); nguyên liệu cho công nghiệp (da, lông, sừng); phân bón cho trồng trọt; sức kéo (trâu, bò, ngựa); hàng xuất khẩu; tạo việc làm, tăng thu nhập.",
   r"<b>Vật nuôi phổ biến</b>: <b>gia súc</b> – động vật có vú nuôi (lợn, trâu, bò, dê, ngựa, thỏ); <b>gia cầm</b> – loài chim nuôi (gà, vịt, ngan, ngỗng, chim cút). <b>Vật nuôi đặc trưng vùng miền</b>: gà Đông Tảo (Hưng Yên), gà Hồ (Bắc Ninh), lợn Móng Cái (Quảng Ninh), lợn cỏ, bò vàng Việt Nam, dê núi, vịt cỏ, ngựa bạch…",
   r"<b>Phương thức chăn nuôi</b>: <b>nông hộ</b> (quy mô nhỏ trong gia đình, chi phí thấp, tận dụng phụ phẩm nhưng năng suất thấp, khó kiểm soát dịch bệnh, dễ ô nhiễm) và <b>trang trại</b> (quy mô lớn, tập trung, áp dụng kĩ thuật, năng suất cao nhưng vốn lớn, cần xử lí chất thải). Có thể nuôi chăn thả, nuôi nhốt hoặc bán chăn thả.",
   r"<b>Triển vọng</b>: chăn nuôi theo hướng công nghiệp, công nghệ cao (chuồng kín điều hoà, máng ăn uống tự động, cảm biến), sản xuất an toàn sinh học, VietGAHP, xử lí chất thải bằng biogas. <b>Ngành nghề</b>: kĩ sư chăn nuôi, bác sĩ thú y, kĩ thuật viên.",
  ], S(360, 148, tree("Vật nuôi phổ biến", [("Gia súc", "lợn, trâu, bò,", "dê, ngựa"), ("Gia cầm", "gà, vịt, ngan,", "ngỗng, cút"), ("Đặc trưng", "gà Đông Tảo,", "lợn Móng Cái")], w=110), cap="Vật nuôi phổ biến và vật nuôi đặc trưng vùng miền"),
  [(r"Phân biệt gia súc, gia cầm", r"Gia súc là động vật có vú (đẻ con, nuôi con bằng sữa); gia cầm là chim (đẻ trứng, có lông vũ, có cánh).",
    [(r"Xếp các vật nuôi: lợn, ngan, dê, chim cút, thỏ, ngỗng vào nhóm gia súc hoặc gia cầm.", [
      r"Lợn, dê, thỏ là động vật có vú ⇒ gia súc.",
      r"Ngan, chim cút, ngỗng là loài chim ⇒ gia cầm.",
      r"Vậy gia súc: lợn, dê, thỏ; gia cầm: ngan, chim cút, ngỗng."])]),
   (r"So sánh phương thức chăn nuôi", r"Lập bảng so sánh quy mô, vốn, kĩ thuật, năng suất, khả năng kiểm soát dịch bệnh và môi trường.",
    [(r"Nêu ưu, nhược điểm của nuôi gà thả vườn trong nông hộ so với nuôi gà công nghiệp trong trang trại.", [
      r"Nông hộ: vốn ít, tận dụng thức ăn thừa, thịt gà chắc, ngon; nhưng năng suất thấp, gà dễ nhiễm bệnh, khó quản lí.",
      r"Trang trại: nuôi số lượng lớn, tăng trọng nhanh, kiểm soát thức ăn, vaccine tốt; nhưng vốn lớn, cần xử lí chất thải, nguy cơ dịch lây lan nhanh nếu lơ là.",
      r"Vậy nông hộ phù hợp quy mô nhỏ, ít vốn; trang trại phù hợp sản xuất hàng hoá lớn."])]),
  ]),
 U(r"Bài 10. Nuôi dưỡng, chăm sóc vật nuôi", [
   r"<b>Nuôi dưỡng</b> là cung cấp thức ăn, nước uống đủ về số lượng và chất lượng; <b>chăm sóc</b> là tạo điều kiện sống thuận lợi (chuồng trại, vệ sinh, vận động, phòng bệnh) để vật nuôi sinh trưởng, phát triển tốt.",
   r"<b>Vật nuôi non</b> (chức năng điều tiết thân nhiệt, tiêu hoá, miễn dịch chưa hoàn chỉnh): giữ ấm; cho bú <b>sữa đầu</b> càng sớm càng tốt (giàu chất dinh dưỡng và kháng thể); tập ăn sớm; cho vận động, tiếp xúc ánh nắng sớm; giữ vệ sinh, chuồng khô ráo; tiêm phòng đầy đủ.",
   r"<b>Vật nuôi đực giống</b>: cho ăn thức ăn giàu chất đạm, khoáng, vitamin; cho vận động thường xuyên; kiểm tra thể trọng và chất lượng tinh dịch; không để quá béo hay quá gầy. <b>Vật nuôi cái sinh sản</b>: giai đoạn mang thai cần đủ dinh dưỡng nuôi thai và cơ thể mẹ; giai đoạn nuôi con cần nhiều dinh dưỡng để tạo sữa; chăm sóc, vệ sinh, cho vận động hợp lí.",
   r"<b>Vệ sinh chuồng trại</b>: chuồng thoáng mát mùa hè, ấm áp mùa đông, đủ ánh sáng, khô ráo; hướng chuồng thường là hướng Nam hoặc Đông Nam; dọn phân, rửa chuồng thường xuyên, định kì tiêu độc khử trùng.",
  ], S(360, 112, table(8, 8, [["Đối tượng", "Yêu cầu chính khi nuôi dưỡng, chăm sóc"], ["Vật nuôi non", "giữ ấm, bú sữa đầu, tập ăn sớm"], ["Đực giống", "giàu đạm, khoáng; vận động nhiều"], ["Cái sinh sản", "đủ chất nuôi thai, tạo sữa"]], [100, 244], rh=24), cap="Nuôi dưỡng, chăm sóc theo từng đối tượng vật nuôi"),
  [(r"Giải thích biện pháp chăm sóc vật nuôi non", r"Dựa vào đặc điểm cơ thể vật nuôi non (thân nhiệt, tiêu hoá, miễn dịch) để giải thích từng biện pháp.",
    [(r"Vì sao lợn con mới đẻ cần được bú sữa đầu ngay và phải được sưởi ấm?", [
      r"Khả năng miễn dịch của lợn con chưa hoàn chỉnh; sữa đầu chứa nhiều kháng thể và chất dinh dưỡng giúp lợn con chống bệnh.",
      r"Khả năng điều tiết thân nhiệt kém, lợn con dễ bị lạnh, tiêu chảy.",
      r"Vậy cho bú sữa đầu sớm và sưởi ấm giúp lợn con khoẻ mạnh, tăng tỉ lệ sống."])]),
   (r"Tính lượng thức ăn cho vật nuôi", r"Lượng thức ăn = mức ăn mỗi con mỗi ngày × số con × số ngày; đổi đơn vị kg ↔ tấn nếu cần.",
    [(r"Một hộ nuôi 12 con lợn thịt, mỗi con ăn trung bình 2,5 kg thức ăn/ngày. Tính lượng thức ăn cần trong 30 ngày và tiền mua nếu giá 11 000 đồng/kg.", [
      r"Một ngày: $12 \cdot 2{,}5 = 30$ kg.",
      r"30 ngày: $30 \cdot 30 = 900$ kg.",
      r"Tiền thức ăn: $900 \cdot 11\,000 = 9\,900\,000$ đồng.",
      r"Vậy cần 900 kg thức ăn, hết 9 900 000 đồng."])]),
  ]),
 U(r"Bài 11. Phòng và trị bệnh cho vật nuôi", [
   r"<b>Vật nuôi bị bệnh</b> khi có sự rối loạn chức năng sinh lí trong cơ thể do tác động của yếu tố gây bệnh, làm giảm khả năng thích nghi với môi trường, giảm sức sản xuất và giá trị kinh tế. Dấu hiệu: bỏ ăn, ủ rũ, sốt, tiêu chảy, ho, chảy nước mũi, lông xù…",
   r"<b>Nguyên nhân</b>: <b>sinh học</b> – vi khuẩn, virus, kí sinh trùng (giun, sán, ve, rận); bệnh do vi sinh vật gây ra thường lây lan nhanh thành dịch (dịch tả lợn châu Phi, cúm gia cầm, lở mồm long móng). <b>Phi sinh học</b> – thời tiết khắc nghiệt (nóng, lạnh), chấn thương, ngộ độc thức ăn, thiếu hoặc thừa chất dinh dưỡng; không lây lan.",
   r"<b>Phòng bệnh</b> (phòng hơn chữa): nuôi dưỡng, chăm sóc tốt; vệ sinh, tiêu độc chuồng trại; <b>tiêm vaccine</b> đúng lịch; cách li vật nuôi mới mua và vật nuôi ốm; không mua bán, ăn thịt vật nuôi bệnh; báo cán bộ thú y khi có dịch.",
   r"<b>Trị bệnh</b>: phát hiện sớm, mời cán bộ thú y chẩn đoán; dùng thuốc đúng loại, đúng liều, đúng cách theo hướng dẫn; tiêu huỷ vật nuôi chết vì bệnh dịch đúng quy định. Vaccine dùng để <b>phòng</b> (tạo miễn dịch), không dùng để chữa vật nuôi đang mắc bệnh.",
  ], S(360, 160, causes(), cap="Nguyên nhân gây bệnh ở vật nuôi"),
  [(r"Xác định nguyên nhân và biện pháp", r"Từ dấu hiệu và hoàn cảnh, xác định bệnh do yếu tố sinh học (có lây lan) hay phi sinh học; chọn biện pháp phòng, trị tương ứng.",
    [(r"Trong đợt rét đậm, nhiều trâu ở bản bị run, gầy yếu, một số con chết. Nguyên nhân là gì? Cần làm gì?", [
      r"Bệnh xuất hiện do thời tiết rét đậm ⇒ nguyên nhân phi sinh học (không lây lan).",
      r"Cần che chắn chuồng kín gió, lót ổ rơm, đốt sưởi ở nơi an toàn; khoác áo bao tải cho trâu.",
      r"Cho ăn đủ thức ăn, nước uống ấm, bổ sung muối; không chăn thả khi nhiệt độ dưới khoảng $10^\circ C$.",
      r"Vậy trâu bị bệnh do rét đậm, phải giữ ấm và tăng cường dinh dưỡng."])]),
   (r"Xử lí khi có dịch bệnh", r"Nhận biết bệnh truyền nhiễm; nhớ nguyên tắc: báo thú y – cách li – tiêu độc – tiêu huỷ đúng quy định – không bán chạy.",
    [(r"Đàn gà của một hộ đột ngột chết nhiều, nghi mắc cúm gia cầm. Gia đình nên làm gì?", [
      r"Cúm gia cầm do virus, lây lan nhanh và có thể lây sang người ⇒ phải xử lí khẩn cấp.",
      r"Báo ngay cho cán bộ thú y, chính quyền địa phương; cách li đàn gà, không bán, không ăn thịt gà ốm, chết.",
      r"Tiêu huỷ gà bệnh, chết theo hướng dẫn; tiêu độc chuồng trại; người tiếp xúc đeo khẩu trang, găng tay.",
      r"Vậy phải báo thú y, cách li, tiêu huỷ và tiêu độc để dập dịch, bảo vệ người và đàn vật nuôi khác."])]),
  ]),
 U(r"Ôn tập chương III. Chăn nuôi", [
   r"Chăn nuôi cung cấp thực phẩm, nguyên liệu, phân bón, sức kéo, hàng xuất khẩu. Hai phương thức chính: nông hộ và trang trại.",
   r"Nuôi dưỡng, chăm sóc phải phù hợp từng đối tượng: vật nuôi non, đực giống, cái sinh sản; chuồng trại sạch, thoáng, ấm.",
   r"Phòng bệnh hơn chữa bệnh: nuôi tốt – vệ sinh – tiêm vaccine – cách li; trị bệnh theo hướng dẫn của thú y.",
  ], S(360, 110, boxes([("Nuôi dưỡng", "thức ăn, nước"), ("Chăm sóc", "chuồng, vệ sinh"), ("Phòng bệnh", "vaccine")], y=32), cap="Ba việc then chốt để vật nuôi khoẻ"),
  [(r"Tính hiệu quả kinh tế chăn nuôi", r"Lợi nhuận = doanh thu − tổng chi phí (con giống, thức ăn, thuốc thú y, điện nước…).",
    [(r"Nuôi 100 con gà: tiền giống 1 500 000 đồng, thức ăn 6 000 000 đồng, thuốc và vaccine 500 000 đồng. Xuất bán 95 con, mỗi con 2 kg, giá 55 000 đồng/kg. Tính lợi nhuận.", [
      r"Tổng chi phí: $1\,500\,000 + 6\,000\,000 + 500\,000 = 8\,000\,000$ đồng.",
      r"Khối lượng bán: $95 \cdot 2 = 190$ kg; doanh thu: $190 \cdot 55\,000 = 10\,450\,000$ đồng.",
      r"Lợi nhuận: $10\,450\,000 - 8\,000\,000 = 2\,450\,000$ đồng.",
      r"Vậy hộ lãi 2 450 000 đồng."])]),
  ]),
 ]),
CH(r"Chương IV. Nuôi thuỷ sản", [
  r"Vai trò của nuôi thuỷ sản; một số loài thuỷ sản có giá trị kinh tế; bảo vệ môi trường và nguồn lợi thuỷ sản.",
  r"Quy trình kĩ thuật nuôi cá ao: chuẩn bị ao, thả cá giống, chăm sóc – quản lí, thu hoạch; kiểm tra chất lượng nước.",
 ], [
 U(r"Bài 12. Ngành thuỷ sản ở Việt Nam", [
   r"<b>Vai trò của thuỷ sản</b>: cung cấp thực phẩm giàu đạm, dễ tiêu (cá, tôm, mực, ngao); nguyên liệu cho chế biến xuất khẩu và công nghiệp (thức ăn chăn nuôi, dược phẩm, mĩ phẩm); tạo việc làm cho người dân ven sông, ven biển; góp phần bảo vệ chủ quyền biển đảo.",
   r"Việt Nam có bờ biển dài khoảng 3 260 km, nhiều sông ngòi, ao hồ, đầm phá ⇒ thuận lợi cho khai thác và nuôi trồng thuỷ sản nước ngọt, nước lợ, nước mặn. Thuỷ sản là một trong những mặt hàng xuất khẩu chủ lực.",
   r"<b>Một số loài có giá trị kinh tế</b>: cá nước ngọt (cá tra, cá basa, cá rô phi, cá chép, cá trắm cỏ, cá mè), giáp xác (tôm sú, tôm thẻ chân trắng, tôm càng xanh, cua), nhuyễn thể (ngao, nghêu, hàu, sò), cá biển (cá song, cá giò).",
   r"<b>Bảo vệ môi trường và nguồn lợi thuỷ sản</b>: không khai thác bằng chất nổ, xung điện, hoá chất; không đánh bắt cá con, mùa sinh sản; dùng lưới đúng kích cỡ mắt; xử lí nước thải trước khi thải ra môi trường; bảo vệ rừng ngập mặn; thả bổ sung giống vào tự nhiên.",
  ], S(360, 148, tree("Thuỷ sản có giá trị", [("Cá", "tra, basa,", "rô phi, chép"), ("Giáp xác", "tôm sú, tôm thẻ,", "tôm càng, cua"), ("Nhuyễn thể", "ngao, nghêu,", "hàu, sò")], w=110), cap="Một số nhóm thuỷ sản có giá trị kinh tế"),
  [(r"Nhận xét hành vi khai thác thuỷ sản", r"Đối chiếu hành vi với các quy định bảo vệ nguồn lợi: phương tiện, thời điểm, kích cỡ con khai thác, tác động tới môi trường.",
    [(r"Một số người dùng kích điện bắt cá trên sông. Việc làm đó đúng hay sai? Vì sao?", [
      r"Xung điện giết chết hoặc làm tổn thương mọi loài, mọi kích cỡ trong vùng nước, kể cả cá con, trứng cá.",
      r"Làm cạn kiệt nguồn lợi, phá hoại cân bằng sinh thái; nguy hiểm tới tính mạng người sử dụng.",
      r"Đây là hành vi bị pháp luật nghiêm cấm.",
      r"Vậy dùng kích điện bắt cá là sai, cần ngăn chặn và báo với chính quyền."])]),
  ]),
 U(r"Bài 13. Quy trình kĩ thuật nuôi thuỷ sản", [
   r"Quy trình nuôi cá ao: <b>chuẩn bị ao nuôi</b> → <b>chọn và thả giống</b> → <b>chăm sóc, quản lí</b> → <b>thu hoạch</b>.",
   r"<b>Chuẩn bị ao</b>: ao có diện tích phù hợp, bờ chắc, có cống cấp – thoát nước; tháo cạn, vét bớt bùn đáy (để lại khoảng 20–30 cm), tu sửa bờ; bón vôi bột khoảng 7–10 kg/100 m² để khử chua, diệt mầm bệnh; phơi đáy ao vài ngày; lấy nước vào ao qua lưới lọc, mực nước khoảng 1,2–1,5 m.",
   r"<b>Thả cá giống</b>: chọn giống khoẻ, đồng đều, không dị hình, không xây xát; thả vào sáng sớm hoặc chiều mát; ngâm túi cá trong nước ao khoảng 15–20 phút cho cân bằng nhiệt độ rồi mới thả từ từ; thả đúng mật độ.",
   r"<b>Chăm sóc, quản lí</b>: cho ăn theo nguyên tắc <b>“4 định”</b>: định chất lượng, định số lượng, định thời gian, định vị trí; lượng thức ăn tinh thường bằng 2–5% khối lượng cá trong ao mỗi ngày, điều chỉnh theo thời tiết và mức ăn của cá. Theo dõi màu nước, nhiệt độ, hoạt động của cá; khi cá nổi đầu (thiếu oxygen) phải thay nước, sục khí; phòng bệnh cho cá.",
   r"<b>Thu hoạch</b>: <b>đánh tỉa – thả bù</b> (bắt cá lớn, thả bổ sung cá nhỏ; cho sản phẩm thường xuyên) hoặc <b>thu toàn bộ</b> (tháo cạn ao, bắt hết cá; sau đó chuẩn bị ao cho vụ mới).",
  ], S(360, 175, pond(), cap="Mặt cắt ao nuôi cá đã chuẩn bị"),
  [(r"Tính lượng vôi, số cá giống", r"Lượng vôi = định mức × (diện tích ÷ 100 m²); số cá giống = mật độ (con/m²) × diện tích.",
    [(r"Ao nuôi rộng 600 m². Bón vôi 8 kg/100 m², thả cá mật độ 2 con/m². Tính lượng vôi và số cá giống.", [
      r"Lượng vôi: $8 \cdot \dfrac{600}{100} = 48$ kg.",
      r"Số cá giống: $2 \cdot 600 = 1\,200$ con.",
      r"Vậy cần 48 kg vôi bột và 1 200 con cá giống."])]),
   (r"Tính lượng thức ăn hằng ngày", r"Khối lượng cá trong ao = số cá × khối lượng trung bình một con; lượng thức ăn = tỉ lệ % × khối lượng cá.",
    [(r"Ao có 1 200 con cá, khối lượng trung bình 0,25 kg/con. Cho ăn 3% khối lượng cá mỗi ngày, chia 2 lần. Mỗi lần cho ăn bao nhiêu kg?", [
      r"Khối lượng cá: $1\,200 \cdot 0{,}25 = 300$ kg.",
      r"Thức ăn mỗi ngày: $3\% \cdot 300 = 9$ kg.",
      r"Mỗi lần: $9 : 2 = 4{,}5$ kg (cho ăn đúng giờ, đúng vị trí).",
      r"Vậy mỗi lần cho ăn 4,5 kg thức ăn."])]),
  ]),
 U(r"Bài 14. Dự án: Kiểm tra môi trường nước nuôi thuỷ sản", [
   r"Chất lượng nước quyết định sức khoẻ, tốc độ lớn và tỉ lệ sống của thuỷ sản. Các chỉ tiêu cần theo dõi: <b>nhiệt độ</b>, <b>độ trong</b>, <b>màu nước</b>, <b>độ pH</b>, lượng oxygen hoà tan.",
   r"<b>Nhiệt độ</b>: đo bằng nhiệt kế ở độ sâu khoảng 20–30 cm, nhiều thời điểm trong ngày; đa số cá nuôi ở nước ta phát triển tốt khoảng $25 - 30^\circ C$. <b>Độ trong</b>: đo bằng đĩa Secchi (đĩa sơn trắng – đen xen kẽ, buộc dây có vạch chia cm) – thả từ từ đến khi vừa không nhìn thấy vạch trắng – đen thì đọc độ sâu; độ trong thích hợp khoảng 20–30 cm.",
   r"<b>Màu nước</b>: màu xanh nõn chuối hoặc vàng lục là tốt (nhiều tảo có lợi, thức ăn tự nhiên); màu đen, nâu đen, có mùi hôi là xấu (nhiều chất hữu cơ thối rữa) ⇒ cần thay nước. <b>pH</b>: thử bằng giấy quỳ hoặc bộ thử, thích hợp khoảng 6,5–8,5; pH thấp (chua) thì bón vôi.",
   r"Dự án: chọn ao (hoặc bể) → đo các chỉ tiêu theo kế hoạch → ghi kết quả vào bảng → so sánh với giá trị thích hợp → đề xuất biện pháp điều chỉnh → báo cáo.",
  ], S(360, 150, secchi(), cap="Đo độ trong của nước bằng đĩa Secchi"),
  [(r"Đánh giá chất lượng nước ao", r"So sánh từng kết quả đo với khoảng thích hợp; chỉ tiêu nào không đạt thì đề xuất biện pháp: độ trong thấp ⇒ giảm thức ăn, thay nước; độ trong cao ⇒ bón phân gây màu; pH thấp ⇒ bón vôi.",
    [(r"Kết quả đo một ao cá: nhiệt độ $28^\circ C$, độ trong 12 cm, nước màu nâu đen có mùi hôi, pH 6. Nhận xét và đề xuất.", [
      r"Nhiệt độ $28^\circ C$ nằm trong khoảng $25 - 30^\circ C$ ⇒ đạt.",
      r"Độ trong 12 cm < 20 cm, màu nâu đen, mùi hôi ⇒ nước bẩn, nhiều chất hữu cơ ⇒ không đạt.",
      r"pH 6 < 6,5 ⇒ nước hơi chua ⇒ không đạt.",
      r"Biện pháp: thay bớt nước, giảm lượng thức ăn, sục khí; bón vôi để nâng pH.",
      r"Vậy chỉ nhiệt độ đạt; cần thay nước, giảm thức ăn và bón vôi để cải thiện ao."])]),
  ]),
 U(r"Ôn tập chương IV. Nuôi thuỷ sản", [
   r"Thuỷ sản cung cấp thực phẩm, hàng xuất khẩu, việc làm; Việt Nam có nhiều điều kiện thuận lợi để nuôi thuỷ sản.",
   r"Quy trình nuôi cá ao: chuẩn bị ao (tháo cạn, vét bùn, bón vôi, phơi đáy, lấy nước) → thả giống → chăm sóc (4 định), quản lí nước → thu hoạch (đánh tỉa thả bù hoặc thu toàn bộ).",
   r"Các chỉ tiêu nước quan trọng và giá trị thích hợp được tóm tắt ở bảng; phải bảo vệ môi trường nước và nguồn lợi thuỷ sản.",
  ], S(360, 140, table(30, 8, [["Chỉ tiêu", "Dụng cụ", "Thích hợp"], ["Nhiệt độ", "nhiệt kế", "25–30 °C"], ["Độ trong", "đĩa Secchi", "20–30 cm"], ["Màu nước", "quan sát", "xanh nõn chuối"], ["pH", "giấy quỳ, bộ thử", "6,5–8,5"]], [90, 110, 100], rh=24), cap="Các chỉ tiêu môi trường nước ao nuôi cá"),
  [(r"Tính hiệu quả nuôi cá", r"Sản lượng = số cá thu được × khối lượng trung bình; số cá thu = số thả × tỉ lệ sống; lợi nhuận = doanh thu − chi phí.",
    [(r"Thả 1 200 con cá giống, tỉ lệ sống 85%, khi thu hoạch mỗi con nặng trung bình 0,8 kg, giá bán 40 000 đồng/kg. Tổng chi phí 20 000 000 đồng. Tính lợi nhuận.", [
      r"Số cá thu được: $1\,200 \cdot 85\% = 1\,020$ con.",
      r"Sản lượng: $1\,020 \cdot 0{,}8 = 816$ kg.",
      r"Doanh thu: $816 \cdot 40\,000 = 32\,640\,000$ đồng.",
      r"Lợi nhuận: $32\,640\,000 - 20\,000\,000 = 12\,640\,000$ đồng.",
      r"Vậy lợi nhuận là 12 640 000 đồng."])]),
  ]),
 ]),
]

G = {"7": G7}
