# Sổ tay Giáo dục kinh tế và pháp luật 12 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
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
def fig_growth():
    return bars(40, 140, 320, 110, [100, 106, 112.4, 119.1], [r"Năm 0", r"Năm 1", r"Năm 2", r"Năm 3"], vmax=125) + T(200, 172, r"GDP thực tế giả định (nghìn tỉ đồng)", "t sm")

def fig_dev():
    return (R(130, 10, 140, 30, "s f1", 8) + T(200, 30, r"Phát triển kinh tế", "t b")
            + L(200, 40, 70, 64) + L(200, 40, 200, 64) + L(200, 40, 330, 64)
            + R(10, 64, 120, 46, "s", 8) + T(70, 84, r"Tăng trưởng", "t b") + T(70, 101, r"quy mô sản lượng", "t sm")
            + R(140, 64, 120, 46, "s f2", 8) + T(200, 84, r"Cơ cấu kinh tế", "t b") + T(200, 101, r"hợp lí, tiến bộ", "t sm")
            + R(270, 64, 120, 46, "s", 8) + T(330, 84, r"Tiến bộ xã hội", "t b") + T(330, 101, r"đời sống, HDI", "t sm")
            + T(200, 136, r"Phát triển bền vững: kinh tế – xã hội – môi trường", "t sm a"))

def fig_levels():
    out = ""
    items = [r"Thoả thuận thương mại ưu đãi (PTA)", r"Khu vực mậu dịch tự do (FTA)", r"Liên minh thuế quan (CU)", r"Thị trường chung", r"Liên minh kinh tế – tiền tệ"]
    for i, t in enumerate(items):
        w = 380 - i * 50; x = 200 - w / 2; y = 170 - (i + 1) * 32
        out += R(x, y, w, 28, "s f1" if i % 2 == 0 else "s f2", 6) + T(200, y + 19, t, "t sm b")
    out += Ar(394, 166, 394, 12) + T(386, 12, r"mức độ cao dần", "t sm a", "end")
    return out

def fig_insurance():
    return tree(r"Các loại bảo hiểm", [(r"BH xã hội", r"hưu, ốm đau…"), (r"BH y tế", r"khám chữa bệnh"), (r"BH thất nghiệp", r"mất việc làm"), (r"BH thương mại", r"nhân thọ, tài sản")], w=106, W=440, rw=160)

def fig_ass():
    out = R(120, 8, 180, 30, "s f1", 8) + T(210, 28, r"Hệ thống an sinh xã hội", "t b")
    items = [(r"Việc làm,", r"giảm nghèo"), (r"Bảo hiểm", r"xã hội"), (r"Trợ giúp", r"xã hội"), (r"Dịch vụ", r"xã hội cơ bản")]
    for i, (a, b) in enumerate(items):
        x = 8 + i * 102
        out += L(210, 38, x + 48, 62) + R(x, 62, 96, 46, "s f2" if i % 2 else "s", 8) + T(x + 48, 81, a, "t sm b") + T(x + 48, 98, b, "t sm b")
    out += T(210, 132, r"Mục tiêu: không ai bị bỏ lại phía sau", "t sm a")
    return out

def fig_plan():
    return (boxes([(r"Ý tưởng", r"lợi thế, cơ hội"), (r"Mục tiêu", r"cụ thể, đo được"), (r"Phân tích", r"môi trường KD")], y=12, w=116, gap=16, W=400)
            + boxes([(r"Chiến lược", r"sản phẩm, giá…"), (r"Nguồn lực", r"vốn, nhân lực"), (r"Tài chính", r"thu, chi, lãi")], y=84, w=116, gap=16, W=400)
            + P([(332, 58), (332, 72), (66, 72), (66, 82)], "s a", False) + P([(62, 76), (66, 84), (70, 76)], "fa a")
            + T(200, 152, r"Các bước chính của bản kế hoạch kinh doanh", "t sm g"))

def fig_csr():
    out = ""
    lv = [(r"Nhân văn", r"tự nguyện, từ thiện"), (r"Đạo đức", r"trung thực, công bằng"), (r"Pháp lí", r"tuân thủ pháp luật"), (r"Kinh tế", r"có lãi, tạo việc làm")]
    for i, (a, b) in enumerate(lv):
        y = 10 + i * 38; w = 90 + i * 55
        out += R(132 - w / 2, y, w, 34, "s f2" if i % 2 == 0 else "s f1", 6) + T(132, y + 22, a, "t b") + T(270, y + 22, b, "t sm", "start")
    return out

def fig_budget():
    return bars(40, 130, 320, 100, [50, 30, 20], [r"Thiết yếu", r"Mong muốn", r"Tiết kiệm"], vmax=60) + T(200, 160, r"Một cách chia thu nhập tham khảo (đơn vị: %)", "t sm")

def fig_tax():
    return (R(10, 40, 120, 50, "s f1", 8) + T(70, 62, r"Công dân, DN", "t b") + T(70, 80, r"kinh doanh, thu nhập", "t sm")
            + R(270, 40, 120, 50, "s f2", 8) + T(330, 62, r"Ngân sách NN", "t b") + T(330, 80, r"thu chủ yếu từ thuế", "t sm")
            + Ar(130, 54, 268, 54) + T(200, 46, r"nộp thuế", "t sm a")
            + Ar(268, 78, 130, 78, "s") + T(200, 98, r"đường, trường, y tế…", "t sm")
            + T(200, 20, r"Tự do kinh doanh ngành nghề luật không cấm", "t sm b"))

def fig_own():
    return tree(r"Quyền sở hữu", [(r"Chiếm hữu", r"nắm giữ, quản lí"), (r"Sử dụng", r"khai thác công dụng"), (r"Định đoạt", r"bán, tặng, để lại…")], w=118, W=400, rw=150)

def fig_family():
    return (R(20, 20, 160, 74, "s f1", 8) + T(100, 42, r"Vợ – chồng", "t b") + T(100, 62, r"bình đẳng mọi mặt", "t sm") + T(100, 80, r"tài sản, nhân thân", "t sm")
            + R(220, 20, 160, 74, "s f2", 8) + T(300, 42, r"Cha mẹ – con", "t b") + T(300, 62, r"nuôi dạy, không", "t sm") + T(300, 80, r"phân biệt đối xử", "t sm")
            + T(200, 120, r"Kết hôn: nam từ đủ 20 tuổi, nữ từ đủ 18 tuổi", "t sm a")
            + T(200, 140, r"Tự nguyện · một vợ một chồng · bình đẳng", "t sm g"))

def fig_edu():
    return boxes([(r"Mầm non", r""), (r"Tiểu học", r"bắt buộc"), (r"THCS", r"phổ cập"), (r"THPT", r"GD nghề"), (r"Đại học", r"học suốt đời")], y=40, w=70, gap=10, W=400) + T(200, 26, r"Hệ thống giáo dục quốc dân – học tập là quyền và nghĩa vụ", "t sm b")

def fig_health():
    return (C(200, 72, 42, "s f1") + T(200, 68, r"Sức khoẻ", "t b") + T(200, 86, r"an sinh", "t b")
            + R(8, 20, 130, 34, "s", 8) + T(73, 42, r"khám, chữa bệnh", "t sm")
            + R(8, 92, 130, 34, "s", 8) + T(73, 114, r"tham gia BHYT", "t sm")
            + R(262, 20, 130, 34, "s f2", 8) + T(327, 42, r"phòng, chống dịch", "t sm")
            + R(262, 92, 130, 34, "s f2", 8) + T(327, 114, r"trợ giúp xã hội", "t sm")
            + L(138, 37, 162, 55) + L(138, 109, 162, 91) + L(262, 37, 238, 55) + L(262, 109, 238, 91)
            + T(200, 148, r"Quyền đi đôi với nghĩa vụ", "t sm a"))

def fig_heritage():
    return tree(r"Di sản văn hoá", [(r"Vật thể", r"di tích, cổ vật…"), (r"Phi vật thể", r"lễ hội, nghệ thuật…"), (r"Tư liệu", r"văn bản, hiện vật…")], w=118, W=400, rw=150)

def fig_env():
    return (R(20, 30, 110, 60, "s f1", 8) + T(75, 56, r"Quyền", "t b") + T(75, 76, r"sống trong MT lành", "t sm")
            + R(270, 30, 110, 60, "s f2", 8) + T(325, 56, r"Nghĩa vụ", "t b") + T(325, 76, r"giữ MT, tài nguyên", "t sm")
            + Ar(130, 60, 268, 60, "s") + Ar(270, 60, 132, 60, "s")
            + T(200, 52, r"đi đôi", "t sm a")
            + T(200, 118, r"Cấm: xả thải trái phép, săn bắt động vật quý hiếm…", "t sm g"))

def fig_intl():
    return (R(20, 30, 140, 60, "s f1", 8) + T(90, 54, r"Pháp luật", "t b") + T(90, 74, r"quốc tế", "t b")
            + R(240, 30, 140, 60, "s f2", 8) + T(310, 54, r"Pháp luật", "t b") + T(310, 74, r"quốc gia", "t b")
            + Ar(160, 48, 238, 48) + T(200, 40, r"nội luật hoá", "t sm a")
            + Ar(240, 74, 162, 74, "s") + T(200, 94, r"cơ sở xây dựng", "t sm")
            + T(200, 122, r"Nguồn: điều ước quốc tế, tập quán quốc tế", "t sm g"))

def fig_territory():
    return (P([(30, 120), (370, 120)], "s", False) + R(60, 60, 200, 60, "s f1") + T(160, 95, r"Vùng đất", "t b")
            + R(260, 60, 110, 60, "s f2") + T(315, 88, r"Nội thuỷ,", "t sm") + T(315, 104, r"lãnh hải", "t sm")
            + R(60, 18, 310, 40, "s d") + T(215, 42, r"Vùng trời", "t b")
            + R(60, 122, 310, 30, "s g") + T(215, 142, r"Lòng đất", "t sm b")
            + L(60, 12, 60, 158, "s a") + L(370, 12, 370, 158, "s a") + T(54, 90, r"biên giới", "t sm a", "end"))

def fig_sea():
    out = R(10, 30, 40, 70, "s f1") + T(30, 70, r"Đất", "t b")
    xs = [50, 76, 136, 196, 390]
    for i in range(4):
        out += R(xs[i], 30, xs[i + 1] - xs[i], 70, "s f2" if i % 2 == 0 else "s")
    out += T(63, 22, r"Nội thuỷ", "t sm") + T(106, 70, r"Lãnh hải", "t sm") + T(166, 70, r"Tiếp giáp", "t sm") + T(293, 70, r"Vùng đặc quyền kinh tế", "t sm")
    out += L(76, 26, 76, 112, "s a") + T(76, 126, r"đường cơ sở (0)", "t sm a")
    for x, t in [(136, "12"), (196, "24"), (388, "200")]:
        out += L(x, 100, x, 110, "s") + T(x, 124 if x != 388 else 124, t, "t sm b", "middle" if x != 388 else "end")
    out += T(200, 150, r"Khoảng cách tính từ đường cơ sở (hải lí)", "t sm g")
    return out

def fig_wto():
    return rows([(r"Không phân biệt đối xử", r"MFN, đối xử quốc gia"), (r"Thương mại tự do hơn", r"giảm rào cản dần"), (r"Dễ dự đoán", r"minh bạch, ràng buộc"), (r"Cạnh tranh công bằng", r"hạn chế trợ cấp, bán phá giá"), (r"Ưu đãi phát triển", r"cho nước đang phát triển")], x=10, y=8, w=400, h=26, gap=5)

G12 = []

G12 += [
CH(r"Giáo dục kinh tế và pháp luật 12 – Chủ đề 1. Tăng trưởng và phát triển kinh tế", [
  r"Phân biệt tăng trưởng kinh tế và phát triển kinh tế; các chỉ tiêu GDP, GNI, GDP/người, GNI/người, HDI.",
  r"Mối quan hệ giữa tăng trưởng và phát triển; phát triển bền vững; vai trò của công dân.",
 ], [
 U(r"Bài 1. Tăng trưởng và phát triển kinh tế", [
   r"<b>Tăng trưởng kinh tế</b> là sự gia tăng quy mô sản lượng của nền kinh tế (tổng sản phẩm trong nước GDP, tổng thu nhập quốc dân GNI) trong một thời gian nhất định, thường là một năm, so với thời kì gốc. Tốc độ tăng trưởng GDP năm $t$: $g = \dfrac{GDP_t - GDP_{t-1}}{GDP_{t-1}} \times 100\%$ (thường tính theo GDP giá so sánh để loại trừ biến động giá).",
   r"<b>Các chỉ tiêu</b>: <i>GDP</i> – tổng giá trị thị trường của các sản phẩm cuối cùng được sản xuất ra <b>trên lãnh thổ</b> một nước trong một thời kì; <i>GNI</i> – tổng thu nhập do <b>công dân</b> một nước tạo ra (GNI = GDP + thu nhập thuần từ nước ngoài); <i>GDP/người</i>, <i>GNI/người</i> – bằng GDP hoặc GNI chia cho dân số, phản ánh mức sống bình quân.",
   r"<b>Phát triển kinh tế</b> là sự tăng trưởng kinh tế gắn liền với <b>cơ cấu kinh tế hợp lí, tiến bộ</b> (tăng tỉ trọng công nghiệp, dịch vụ, giảm tỉ trọng nông nghiệp; ngành có hàm lượng công nghệ cao) và <b>tiến bộ xã hội</b> (thu nhập thực tế tăng, giáo dục, y tế, tuổi thọ được nâng cao, giảm nghèo, bất bình đẳng). Chỉ số phát triển con người <b>HDI</b> tổng hợp ba mặt: sức khoẻ (tuổi thọ bình quân), giáo dục (số năm đi học), thu nhập (GNI/người); HDI nhận giá trị từ 0 đến 1.",
   r"<b>Quan hệ</b>: tăng trưởng là điều kiện cần (tiền đề vật chất) của phát triển nhưng chưa đủ; có thể có tăng trưởng mà không phát triển (ví dụ tăng sản lượng nhờ khai thác cạn kiệt tài nguyên, phân hoá giàu nghèo sâu sắc). <b>Phát triển bền vững</b> là phát triển đáp ứng nhu cầu hiện tại mà không làm tổn hại khả năng đáp ứng nhu cầu của thế hệ tương lai, kết hợp hài hoà tăng trưởng kinh tế, tiến bộ xã hội và bảo vệ môi trường.",
   r"<b>Vai trò</b>: phát triển kinh tế tạo việc làm, nâng cao thu nhập và chất lượng cuộc sống, tăng tiềm lực quốc gia. Công dân góp phần bằng cách học tập, lao động sáng tạo, sản xuất kinh doanh đúng pháp luật, tiêu dùng có trách nhiệm, bảo vệ môi trường.",
  ], S(400, 180, fig_growth(), cap="GDP thực tế tăng qua các năm (số liệu giả định)"),
  [(r"Tính tốc độ tăng trưởng và GDP/người", r"Áp dụng $g = \dfrac{GDP_t - GDP_{t-1}}{GDP_{t-1}} \times 100\%$; GDP/người = GDP : dân số. Chú ý đổi đơn vị trước khi chia.",
    [(r"GDP (giá so sánh) của một nước giả định năm 2 là 112,4 nghìn tỉ đồng, năm 3 là 119,1 nghìn tỉ đồng. Tính tốc độ tăng trưởng năm 3.", [
      r"$g = \dfrac{119{,}1 - 112{,}4}{112{,}4} \times 100\% = \dfrac{6{,}7}{112{,}4} \times 100\% \approx 6{,}0\%$.",
      r"Vậy tốc độ tăng trưởng kinh tế năm 3 khoảng 6,0% (số liệu giả định)."]),
     (r"Một quốc gia giả định có GDP 500 tỉ USD và dân số 100 triệu người. Tính GDP/người.", [
      r"Đổi: 500 tỉ USD = $500\,000$ triệu USD.",
      r"GDP/người = $\dfrac{500\,000 \text{ triệu USD}}{100 \text{ triệu người}} = 5\,000$ USD/người.",
      r"Vậy GDP bình quân đầu người là 5 000 USD/năm."])]),
   (r"Phân biệt tăng trưởng và phát triển kinh tế", r"Tăng trưởng chỉ xét quy mô sản lượng tăng. Phát triển phải có thêm cơ cấu kinh tế hợp lí và tiến bộ xã hội; bền vững khi môi trường được bảo vệ.",
    [(r"Tỉnh X nhiều năm liền GDP tăng nhanh nhờ khai thác rừng và khoáng sản ồ ạt, nhưng rừng đầu nguồn bị tàn phá, lũ lụt tăng, tỉ lệ hộ nghèo gần như không giảm. Nhận xét.", [
      r"GDP tăng nhanh ⇒ có tăng trưởng kinh tế.",
      r"Tài nguyên cạn kiệt, môi trường bị huỷ hoại, đời sống người dân không cải thiện ⇒ thiếu tiến bộ xã hội, không bền vững.",
      r"Vậy tỉnh X có tăng trưởng nhưng chưa phát triển kinh tế bền vững; cần chuyển dịch cơ cấu, gắn tăng trưởng với giảm nghèo và bảo vệ môi trường."])]),
  ]),
 ]),
CH(r"Chủ đề 2. Hội nhập kinh tế quốc tế", [
  r"Khái niệm, vai trò, các hình thức và cấp độ hội nhập kinh tế quốc tế.",
  r"Việt Nam trong tiến trình hội nhập; trách nhiệm của công dân, học sinh.",
 ], [
 U(r"Bài 2. Hội nhập kinh tế quốc tế", [
   r"<b>Hội nhập kinh tế quốc tế</b> là quá trình một quốc gia gắn kết nền kinh tế của mình với nền kinh tế các nước khác và nền kinh tế thế giới, dựa trên sự chia sẻ lợi ích, tuân thủ các chuẩn mực, luật lệ quốc tế chung. Đây là xu thế tất yếu do toàn cầu hoá, cách mạng khoa học – công nghệ và nhu cầu hợp tác phát triển.",
   r"<b>Hình thức (theo phạm vi)</b>: <i>song phương</i> (giữa hai quốc gia, ví dụ hiệp định thương mại tự do Việt Nam – một nước), <i>khu vực</i> (trong một khu vực địa lí hoặc nhóm nước, ví dụ ASEAN, APEC), <i>toàn cầu</i> (tham gia tổ chức kinh tế toàn cầu như Tổ chức Thương mại thế giới WTO). Lĩnh vực: thương mại quốc tế, đầu tư quốc tế, dịch vụ thu và chi ngoại tệ (du lịch, kiều hối…).",
   r"<b>Các cấp độ hội nhập</b> (từ thấp đến cao): thoả thuận thương mại ưu đãi (giảm thuế cho một số mặt hàng); khu vực mậu dịch tự do (xoá bỏ phần lớn thuế quan giữa các thành viên); liên minh thuế quan (thêm biểu thuế chung với nước ngoài khối); thị trường chung (tự do di chuyển hàng hoá, dịch vụ, vốn, lao động); liên minh kinh tế – tiền tệ (thống nhất chính sách kinh tế, đồng tiền chung, ví dụ khu vực đồng euro).",
   r"<b>Vai trò</b>: mở rộng thị trường xuất khẩu; thu hút vốn, công nghệ, kinh nghiệm quản lí; tạo việc làm; thúc đẩy cải cách, nâng cao năng lực cạnh tranh; nâng cao vị thế quốc gia. <b>Thách thức</b>: cạnh tranh gay gắt hơn, phụ thuộc thị trường bên ngoài, nguy cơ ô nhiễm do công nghệ lạc hậu chuyển vào. Việt Nam là thành viên ASEAN (1995), APEC (1998), WTO (2007) và nhiều hiệp định thương mại tự do thế hệ mới.",
   r"<b>Trách nhiệm của công dân, học sinh</b>: học tập nâng cao trình độ, ngoại ngữ, kĩ năng; tìm hiểu luật lệ quốc tế; ủng hộ hàng Việt có chất lượng; doanh nghiệp nâng cao chất lượng, đáp ứng tiêu chuẩn quốc tế, tuân thủ cam kết.",
  ], S(400, 176, fig_levels(), cap="Các cấp độ hội nhập kinh tế quốc tế từ thấp đến cao"),
  [(r"Nhận diện hình thức, cấp độ hội nhập", r"Đếm số bên tham gia (2 nước – song phương; nhóm nước trong khu vực – khu vực; toàn thế giới – toàn cầu). Xét mức độ: chỉ giảm thuế – ưu đãi/FTA; thêm biểu thuế chung – liên minh thuế quan; tự do lưu chuyển lao động, vốn – thị trường chung; đồng tiền chung – liên minh tiền tệ.",
    [(r"Các nước thành viên thoả thuận xoá bỏ thuế nhập khẩu với hầu hết hàng hoá trao đổi giữa họ, nhưng mỗi nước vẫn tự quyết định thuế với hàng hoá nước ngoài khối. Đây là cấp độ hội nhập nào?", [
      r"Xoá bỏ phần lớn thuế quan nội khối ⇒ ít nhất là khu vực mậu dịch tự do.",
      r"Chưa có biểu thuế chung với bên ngoài ⇒ chưa đến liên minh thuế quan.",
      r"Vậy đây là khu vực mậu dịch tự do (FTA)."])]),
   (TH, TH_M,
    [(r"Một hợp tác xã trồng thanh long muốn xuất khẩu sang thị trường khó tính nhưng nhiều lô hàng bị trả lại do dư lượng thuốc bảo vệ thực vật vượt chuẩn. Hợp tác xã nên làm gì?", [
      r"Hội nhập mở ra thị trường lớn nhưng đòi hỏi tuân thủ tiêu chuẩn của nước nhập khẩu.",
      r"Hợp tác xã cần sản xuất theo quy trình đạt chuẩn (như VietGAP, GlobalGAP), kiểm soát thuốc bảo vệ thực vật, truy xuất nguồn gốc.",
      r"Vậy nâng cao chất lượng, tuân thủ chuẩn mực quốc tế là cách để tận dụng cơ hội hội nhập."])]),
  ]),
 ]),
CH(r"Chủ đề 3. Bảo hiểm và an sinh xã hội", [
  r"Bảo hiểm: khái niệm, vai trò, các loại hình bảo hiểm (xã hội, y tế, thất nghiệp, thương mại).",
  r"An sinh xã hội: khái niệm, vai trò, các chính sách an sinh xã hội cơ bản ở Việt Nam.",
 ], [
 U(r"Bài 3. Bảo hiểm", [
   r"<b>Bảo hiểm</b> là sự cam kết bồi thường (chi trả) của tổ chức bảo hiểm cho người tham gia khi gặp rủi ro, tổn thất thuộc phạm vi bảo hiểm, với điều kiện người tham gia đã đóng một khoản phí (mức đóng) theo quy định. Bản chất: nhiều người cùng đóng góp vào một quỹ chung để bù đắp cho số ít người gặp rủi ro – \"số đông bù số ít\".",
   r"<b>Bảo hiểm xã hội</b> bảo đảm thay thế hoặc bù đắp một phần thu nhập của người lao động khi họ bị giảm hoặc mất thu nhập do ốm đau, thai sản, tai nạn lao động, bệnh nghề nghiệp, hết tuổi lao động hoặc chết. Gồm <i>BHXH bắt buộc</i> (người lao động và người sử dụng lao động phải tham gia; các chế độ: ốm đau, thai sản, tai nạn lao động – bệnh nghề nghiệp, hưu trí, tử tuất) và <i>BHXH tự nguyện</i> (người lao động tự chọn mức đóng, phương thức đóng; chủ yếu là chế độ hưu trí, tử tuất).",
   r"<b>Bảo hiểm y tế</b> là hình thức bảo hiểm bắt buộc, không vì mục đích lợi nhuận, chi trả chi phí khám, chữa bệnh cho người tham gia. <b>Bảo hiểm thất nghiệp</b> bù đắp một phần thu nhập khi người lao động mất việc làm (trợ cấp thất nghiệp), hỗ trợ tư vấn, giới thiệu việc làm, học nghề. <b>Bảo hiểm thương mại</b> do doanh nghiệp bảo hiểm cung cấp, vì mục đích lợi nhuận, tham gia tự nguyện: bảo hiểm nhân thọ, phi nhân thọ (tài sản, xe cơ giới, trách nhiệm dân sự…), sức khoẻ. Riêng bảo hiểm trách nhiệm dân sự của chủ xe cơ giới là bắt buộc.",
   r"<b>Vai trò</b>: với cá nhân – ổn định cuộc sống khi gặp rủi ro, hỗ trợ tài chính; với doanh nghiệp – khắc phục tổn thất, duy trì sản xuất; với xã hội – góp phần bảo đảm an sinh, tạo nguồn vốn đầu tư. Lưu ý: BHXH, BHYT do Nhà nước tổ chức, không vì lợi nhuận; bảo hiểm thương mại vì lợi nhuận.",
  ], S(440, 130, fig_insurance(), cap="Các loại hình bảo hiểm"),
  [(r"Nhận diện loại hình bảo hiểm phù hợp", r"Xác định rủi ro cần bảo vệ (mất thu nhập do tuổi già, ốm đau, mất việc; chi phí khám chữa bệnh; tổn thất tài sản…) và tính bắt buộc hay tự nguyện để chọn loại bảo hiểm.",
    [(r"Anh A làm công nhân có hợp đồng lao động 2 năm; chị B bán hàng tự do ở chợ, muốn có lương hưu khi về già; ông C muốn bảo vệ ngôi nhà trước rủi ro cháy nổ. Mỗi người phù hợp loại bảo hiểm nào?", [
      r"Anh A: thuộc đối tượng BHXH bắt buộc, BHYT, bảo hiểm thất nghiệp theo hợp đồng lao động.",
      r"Chị B: lao động tự do, có thể tham gia BHXH tự nguyện để hưởng lương hưu, cùng với BHYT.",
      r"Ông C: mua bảo hiểm tài sản (cháy nổ) – một loại bảo hiểm thương mại phi nhân thọ.",
      r"Vậy mỗi người chọn bảo hiểm theo rủi ro và đối tượng tham gia của mình."])]),
   (TH, TH_M,
    [(r"Giám đốc công ty D thoả thuận với công nhân: không đóng BHXH, cộng khoản tiền đó vào lương hằng tháng cho \"lợi cả đôi bên\". Nhận xét.", [
      r"Người sử dụng lao động và người lao động có hợp đồng thuộc diện BHXH bắt buộc phải đóng bảo hiểm theo quy định.",
      r"Thoả thuận không đóng là trốn đóng BHXH, vi phạm pháp luật; công nhân mất quyền hưởng các chế độ ốm đau, thai sản, tai nạn lao động, hưu trí.",
      r"Vậy công nhân không nên đồng ý; giám đốc phải đóng BHXH đầy đủ, nếu vi phạm có thể bị xử lí theo pháp luật."])]),
  ]),
 U(r"Bài 4. An sinh xã hội", [
   r"<b>An sinh xã hội</b> là sự bảo đảm của Nhà nước và xã hội đối với các thành viên trong xã hội thông qua hệ thống chính sách, chương trình nhằm phòng ngừa, giảm thiểu và khắc phục rủi ro, giúp người dân ổn định cuộc sống, đặc biệt là người yếu thế (người nghèo, người khuyết tật, người cao tuổi, trẻ em có hoàn cảnh đặc biệt…).",
   r"<b>Hệ thống chính sách an sinh xã hội ở Việt Nam</b> gồm các nhóm: (1) <i>hỗ trợ việc làm, đảm bảo thu nhập tối thiểu và giảm nghèo</i> (cho vay vốn ưu đãi, đào tạo nghề, giới thiệu việc làm); (2) <i>bảo hiểm xã hội</i> (BHXH, BHYT, bảo hiểm thất nghiệp); (3) <i>trợ giúp xã hội</i> (trợ cấp thường xuyên cho đối tượng bảo trợ xã hội, trợ giúp đột xuất khi thiên tai, dịch bệnh); (4) <i>dịch vụ xã hội cơ bản</i> (giáo dục tối thiểu, y tế tối thiểu, nhà ở, nước sạch, thông tin).",
   r"<b>Vai trò</b>: giúp người dân chống đỡ rủi ro, ổn định đời sống; góp phần giảm nghèo, thực hiện công bằng xã hội; ổn định chính trị – xã hội, thúc đẩy phát triển bền vững; thể hiện bản chất tốt đẹp của chế độ.",
   r"<b>Trách nhiệm công dân</b>: tuân thủ các quy định về an sinh xã hội (đóng bảo hiểm đầy đủ, không trục lợi chính sách); tích cực tham gia, ủng hộ các hoạt động an sinh (quỹ vì người nghèo, cứu trợ thiên tai); phê phán hành vi gian lận, lợi dụng chính sách.",
  ], S(420, 145, fig_ass(), cap="Bốn nhóm chính sách của hệ thống an sinh xã hội"),
  [(r"Xác định nhóm chính sách an sinh xã hội", r"Đọc mục đích của chính sách: tạo việc làm, giảm nghèo; bảo hiểm; trợ cấp, cứu trợ; hay bảo đảm dịch vụ cơ bản (học, khám chữa bệnh, nhà ở, nước sạch, thông tin) – rồi xếp vào nhóm.",
    [(r"Xếp các chính sách sau vào nhóm: (1) hỗ trợ gạo cứu đói cho người dân vùng lũ; (2) cho hộ nghèo vay vốn ưu đãi để chăn nuôi; (3) cấp thẻ BHYT miễn phí cho trẻ em dưới 6 tuổi; (4) xây dựng công trình nước sạch cho xã vùng cao.", [
      r"(1) Cứu trợ đột xuất ⇒ trợ giúp xã hội.",
      r"(2) Vay vốn tạo sinh kế ⇒ việc làm, thu nhập, giảm nghèo.",
      r"(3) Thẻ BHYT ⇒ bảo hiểm (bảo hiểm y tế).",
      r"(4) Nước sạch ⇒ dịch vụ xã hội cơ bản.",
      r"Vậy bốn chính sách thuộc bốn nhóm khác nhau của hệ thống an sinh xã hội."])]),
   (TH, TH_M,
    [(r"Gia đình ông E có kinh tế khá giả nhưng nhờ người quen làm giấy tờ để được xếp vào danh sách hộ nghèo nhận hỗ trợ. Em đánh giá thế nào?", [
      r"Ông E khai gian để hưởng chính sách dành cho người yếu thế.",
      r"Đây là hành vi trục lợi chính sách an sinh, làm mất cơ hội của người thật sự khó khăn; người giúp làm sai giấy tờ cũng vi phạm.",
      r"Vậy hành vi trên sai, cần bị phát hiện, thu hồi khoản hỗ trợ và xử lí theo quy định."])]),
  ]),
 ]),
]

G12 += [
CH(r"Chủ đề 4. Lập kế hoạch kinh doanh", [
  r"Ý tưởng kinh doanh, cơ hội kinh doanh; các yếu tố tạo nên ý tưởng kinh doanh tốt.",
  r"Nội dung và các bước lập một bản kế hoạch kinh doanh; ước tính doanh thu, chi phí, lợi nhuận.",
 ], [
 U(r"Bài 5. Lập kế hoạch kinh doanh", [
   r"<b>Ý tưởng kinh doanh</b> là những suy nghĩ, ý đồ sáng tạo về sản phẩm, dịch vụ, cách thức sản xuất, kinh doanh nhằm đáp ứng nhu cầu thị trường và mang lại lợi nhuận. Ý tưởng tốt cần: có lợi thế cạnh tranh, khả thi (đủ nguồn lực thực hiện), đáp ứng nhu cầu thực tế, có khả năng sinh lời.",
   r"<b>Nguồn gốc ý tưởng</b>: <i>lợi thế nội tại</i> (đam mê, hiểu biết, kĩ năng, vốn, đất đai, nguồn nhân lực…) và <i>cơ hội bên ngoài</i> (nhu cầu thị trường, chính sách hỗ trợ của Nhà nước, vị trí thuận lợi, nguồn nguyên liệu, tiến bộ công nghệ…). <b>Cơ hội kinh doanh</b> là những điều kiện, hoàn cảnh thuận lợi giúp chủ thể thực hiện được mục tiêu kinh doanh.",
   r"<b>Năng lực cần thiết của người kinh doanh</b>: năng lực thiết lập quan hệ (giao tiếp, hợp tác), năng lực quan sát và nắm bắt cơ hội, năng lực phân tích – sáng tạo, năng lực tổ chức – lãnh đạo, năng lực chuyên môn (hiểu sản phẩm, quản lí tài chính); kèm theo phẩm chất trung thực, kiên trì, dám chịu trách nhiệm.",
   r"<b>Kế hoạch kinh doanh</b> là văn bản mô tả quá trình kinh doanh trong một thời gian, gồm: ý tưởng và mục tiêu kinh doanh; phân tích môi trường (thị trường, khách hàng, đối thủ, điểm mạnh – điểm yếu – cơ hội – thách thức); chiến lược (sản phẩm, giá, phân phối, quảng bá); nguồn lực (vốn, nhân lực, cơ sở vật chất); kế hoạch tài chính (dự tính doanh thu, chi phí, lợi nhuận); các rủi ro và biện pháp phòng ngừa.",
   r"<b>Ước tính hiệu quả</b>: Lợi nhuận = Doanh thu − Chi phí; Doanh thu = giá bán × số lượng bán; Chi phí gồm chi phí cố định (thuê mặt bằng, khấu hao…) và chi phí biến đổi (nguyên liệu, bao bì… thay đổi theo sản lượng). Lưu ý: mục tiêu nên cụ thể, đo lường được, có thời hạn.",
  ], S(400, 160, fig_plan(), cap="Trình tự lập kế hoạch kinh doanh"),
  [(r"Tính doanh thu, chi phí, lợi nhuận dự kiến", r"Doanh thu = giá × lượng; Tổng chi phí = chi phí cố định + chi phí biến đổi/sản phẩm × lượng; Lợi nhuận = doanh thu − tổng chi phí. Hoà vốn khi lợi nhuận bằng 0.",
    [(r"Bạn K dự định bán nước ép trái cây: giá 20 000 đồng/cốc, chi phí nguyên liệu 8 000 đồng/cốc, chi phí cố định (thuê chỗ, máy ép khấu hao) 3 000 000 đồng/tháng. Nếu bán 600 cốc/tháng thì lãi bao nhiêu? Cần bán ít nhất bao nhiêu cốc để hoà vốn?", [
      r"Doanh thu: $600 \times 20\,000 = 12\,000\,000$ đồng.",
      r"Chi phí: $3\,000\,000 + 600 \times 8\,000 = 7\,800\,000$ đồng.",
      r"Lợi nhuận: $12\,000\,000 - 7\,800\,000 = 4\,200\,000$ đồng.",
      r"Hoà vốn: mỗi cốc lãi gộp $20\,000 - 8\,000 = 12\,000$ đồng; cần $3\,000\,000 : 12\,000 = 250$ cốc.",
      r"Vậy bán 600 cốc thì lãi 4,2 triệu đồng/tháng; cần bán ít nhất 250 cốc/tháng để hoà vốn."])]),
   (r"Đánh giá ý tưởng kinh doanh", r"Chỉ ra lợi thế nội tại và cơ hội bên ngoài; kiểm tra tính khả thi, nhu cầu thị trường, khả năng sinh lời, tính hợp pháp; nêu rủi ro cần lường trước.",
    [(r"Gia đình M có vườn bưởi đặc sản, M giỏi chụp ảnh và bán hàng trực tuyến; nhiều khách thành phố muốn mua bưởi sạch có nguồn gốc rõ ràng. M nảy ý tưởng bán bưởi qua mạng. Đánh giá ý tưởng này.", [
      r"Lợi thế nội tại: có nguồn hàng tại vườn, có kĩ năng truyền thông, bán hàng trực tuyến.",
      r"Cơ hội bên ngoài: nhu cầu hàng sạch, nguồn gốc rõ ràng; thương mại điện tử phát triển.",
      r"Rủi ro: bảo quản, vận chuyển, mùa vụ; cần đăng kí kinh doanh, nộp thuế theo quy định.",
      r"Vậy đây là ý tưởng khả thi, nên lập kế hoạch chi tiết về vận chuyển, giá bán và quảng bá."])]),
  ]),
 ]),
CH(r"Chủ đề 5. Trách nhiệm xã hội của doanh nghiệp", [
  r"Khái niệm, các loại trách nhiệm xã hội: kinh tế, pháp lí, đạo đức, nhân văn.",
  r"Ý nghĩa của việc thực hiện trách nhiệm xã hội; hậu quả khi doanh nghiệp vô trách nhiệm.",
 ], [
 U(r"Bài 6. Trách nhiệm xã hội của doanh nghiệp", [
   r"<b>Trách nhiệm xã hội của doanh nghiệp</b> là sự cam kết của doanh nghiệp trong việc đóng góp vào phát triển kinh tế bền vững, thông qua những hoạt động nâng cao chất lượng đời sống của người lao động, gia đình họ, cộng đồng và toàn xã hội, theo cách có lợi cho cả doanh nghiệp và sự phát triển chung.",
   r"<b>Các hình thức</b>: <i>trách nhiệm kinh tế</i> – sản xuất hàng hoá, dịch vụ xã hội cần với giá hợp lí, có lợi nhuận, tạo việc làm, trả lương thoả đáng; <i>trách nhiệm pháp lí</i> – tuân thủ pháp luật về kinh doanh, thuế, lao động, bảo vệ môi trường, bảo vệ người tiêu dùng; <i>trách nhiệm đạo đức</i> – kinh doanh trung thực, công bằng, tôn trọng con người dù luật không bắt buộc; <i>trách nhiệm nhân văn (từ thiện)</i> – tự nguyện đóng góp cho cộng đồng: tài trợ học bổng, cứu trợ thiên tai, xây nhà tình nghĩa…",
   r"<b>Ý nghĩa</b>: với doanh nghiệp – nâng cao uy tín, thương hiệu, thu hút khách hàng, nhà đầu tư, giữ chân người lao động giỏi, tăng năng lực cạnh tranh và lợi nhuận lâu dài; với xã hội – góp phần giải quyết vấn đề xã hội, bảo vệ môi trường, phát triển bền vững.",
   r"<b>Hậu quả khi thiếu trách nhiệm</b>: gây ô nhiễm, hàng kém chất lượng ảnh hưởng sức khoẻ người tiêu dùng, xâm phạm quyền người lao động; doanh nghiệp bị xử phạt, mất uy tín, có thể phá sản. Lưu ý hay nhầm: trách nhiệm xã hội không chỉ là làm từ thiện; doanh nghiệp làm từ thiện nhưng trốn thuế, xả thải vẫn là vô trách nhiệm.",
  ], S(420, 166, fig_csr(), cap="Bốn tầng trách nhiệm xã hội của doanh nghiệp"),
  [(r"Nhận diện hình thức trách nhiệm xã hội", r"Hành vi gắn với lợi nhuận, việc làm, lương ⇒ kinh tế; thực hiện nghĩa vụ luật định ⇒ pháp lí; vượt yêu cầu luật vì công bằng, trung thực ⇒ đạo đức; tự nguyện đóng góp cộng đồng ⇒ nhân văn.",
    [(r"Công ty Q: (1) nộp thuế đầy đủ, đóng BHXH cho công nhân; (2) chủ động thu hồi lô sản phẩm có lỗi dù chưa có khiếu nại; (3) trao học bổng cho học sinh nghèo vượt khó; (4) mở rộng nhà máy, tuyển thêm 200 lao động địa phương.", [
      r"(1) Thực hiện nghĩa vụ luật định ⇒ trách nhiệm pháp lí.",
      r"(2) Tự giác bảo vệ người tiêu dùng, trung thực ⇒ trách nhiệm đạo đức.",
      r"(3) Tự nguyện đóng góp cộng đồng ⇒ trách nhiệm nhân văn.",
      r"(4) Tạo việc làm, phát triển sản xuất ⇒ trách nhiệm kinh tế.",
      r"Vậy công ty Q thực hiện đầy đủ bốn hình thức trách nhiệm xã hội."])]),
   (TH, TH_M,
    [(r"Doanh nghiệp H thường xuyên quyên góp ủng hộ đồng bào vùng lũ được báo chí ca ngợi, nhưng bị phát hiện lén xả nước thải chưa xử lí ra sông. Nhận xét.", [
      r"Quyên góp là trách nhiệm nhân văn đáng ghi nhận.",
      r"Xả thải chưa xử lí vi phạm pháp luật bảo vệ môi trường, gây hại cho cộng đồng ⇒ không thực hiện trách nhiệm pháp lí, đạo đức.",
      r"Vậy doanh nghiệp H chưa thực hiện đúng trách nhiệm xã hội; phải bị xử lí, khắc phục ô nhiễm; từ thiện không thể bù cho vi phạm pháp luật."])]),
  ]),
 ]),
CH(r"Chủ đề 6. Quản lí thu, chi trong gia đình", [
  r"Các khoản thu, chi trong gia đình; ý nghĩa của quản lí thu, chi.",
  r"Cách lập và thực hiện kế hoạch thu, chi; trách nhiệm của các thành viên.",
 ], [
 U(r"Bài 7. Quản lí thu, chi trong gia đình", [
   r"<b>Quản lí thu, chi trong gia đình</b> là việc sắp xếp, kiểm soát các khoản thu và chi tiêu của gia đình một cách hợp lí, nhằm cân đối thu – chi, có tích luỹ, đảm bảo cuộc sống ổn định và thực hiện được mục tiêu tài chính của gia đình.",
   r"<b>Các khoản thu</b>: thu nhập từ lao động (tiền lương, tiền công), từ sản xuất kinh doanh, từ đầu tư (lãi tiết kiệm, cổ tức, cho thuê tài sản), trợ cấp, quà biếu, thừa kế… <b>Các khoản chi</b>: <i>chi thiết yếu</i> (ăn uống, nhà ở, điện nước, học tập, y tế, đi lại) và <i>chi không thiết yếu</i> (mua sắm theo sở thích, du lịch, giải trí); ngoài ra là khoản tiết kiệm, dự phòng.",
   r"<b>Lập kế hoạch thu, chi</b>: (1) xác định mục tiêu tài chính (ngắn hạn, dài hạn); (2) ghi chép, ước tính các khoản thu; (3) liệt kê các khoản chi, phân loại thiết yếu – không thiết yếu, ưu tiên khoản thiết yếu; (4) dành phần tiết kiệm ngay khi có thu nhập; (5) theo dõi, điều chỉnh. Một cách chia tham khảo là quy tắc 50/30/20: khoảng 50% cho nhu cầu thiết yếu, 30% cho mong muốn cá nhân, 20% tiết kiệm.",
   r"<b>Ý nghĩa và trách nhiệm</b>: giúp gia đình chủ động chi tiêu, tránh nợ nần, có quỹ dự phòng khi ốm đau, rủi ro, thực hiện được mục tiêu lớn (học tập, mua nhà). Mọi thành viên cùng tham gia: bàn bạc dân chủ, chi tiêu tiết kiệm; học sinh không đòi hỏi mua sắm vượt khả năng gia đình, biết tự quản lí tiền tiêu vặt.",
  ], S(400, 170, fig_budget(), cap="Quy tắc tham khảo 50/30/20"),
  [(r"Lập và đánh giá kế hoạch thu, chi", r"Tính tổng thu, tổng chi, chênh lệch (thu − chi). Nếu chi lớn hơn thu: cắt giảm chi không thiết yếu, tìm thêm nguồn thu. Có thể đối chiếu tỉ lệ với quy tắc 50/30/20.",
    [(r"Gia đình N có thu nhập 20 triệu đồng/tháng. Theo quy tắc 50/30/20, gia đình nên phân bổ thế nào? Nếu thực tế chi thiết yếu 12 triệu, chi mua sắm, giải trí 7 triệu thì còn tiết kiệm được bao nhiêu và nên điều chỉnh gì?", [
      r"Theo quy tắc: thiết yếu $50\% \times 20 = 10$ triệu; mong muốn $30\% \times 20 = 6$ triệu; tiết kiệm $20\% \times 20 = 4$ triệu.",
      r"Thực tế: tiết kiệm $= 20 - 12 - 7 = 1$ triệu đồng.",
      r"Chi mua sắm, giải trí vượt 1 triệu; chi thiết yếu vượt 2 triệu so với tham khảo.",
      r"Vậy gia đình chỉ tiết kiệm được 1 triệu; nên rà soát chi thiết yếu (điện, nước, ăn uống), giảm mua sắm, giải trí để nâng khoản tiết kiệm."])]),
   (TH, TH_M,
    [(r"P đòi bố mẹ mua điện thoại đắt tiền giống bạn bè trong khi gia đình đang dành dụm tiền chữa bệnh cho ông. Em khuyên P thế nào?", [
      r"Khoản chữa bệnh cho ông là chi thiết yếu, cần ưu tiên; điện thoại đắt tiền là chi không thiết yếu.",
      r"Đòi mua sắm vượt khả năng làm gia đình mất cân đối thu – chi.",
      r"Vậy P nên thông cảm với gia đình, dùng điện thoại phù hợp hoặc tự tiết kiệm dần, cùng bố mẹ chi tiêu hợp lí."])]),
  ]),
 ]),
]

G12 += [
CH(r"Chủ đề 7. Quyền và nghĩa vụ của công dân về kinh tế", [
  r"Quyền tự do kinh doanh và nghĩa vụ nộp thuế của công dân.",
  r"Quyền sở hữu tài sản và nghĩa vụ tôn trọng tài sản của người khác.",
 ], [
 U(r"Bài 8. Quyền và nghĩa vụ công dân về kinh doanh và nộp thuế", [
   r"<b>Quyền tự do kinh doanh</b>: Hiến pháp năm 2013 quy định mọi người có quyền tự do kinh doanh trong những ngành nghề mà pháp luật không cấm. Công dân được tự chủ lựa chọn ngành nghề, quy mô, hình thức tổ chức kinh doanh (hộ kinh doanh, doanh nghiệp tư nhân, công ty…), địa bàn kinh doanh; được Nhà nước bảo hộ quyền sở hữu, cạnh tranh bình đẳng.",
   r"<b>Nghĩa vụ khi kinh doanh</b>: đăng kí kinh doanh theo quy định; kinh doanh đúng ngành nghề đã đăng kí, đáp ứng điều kiện với ngành nghề kinh doanh có điều kiện (như dược phẩm, xăng dầu); bảo đảm chất lượng hàng hoá, bảo vệ quyền lợi người tiêu dùng; bảo vệ môi trường; tuân thủ pháp luật về lao động, cạnh tranh, kế toán, thống kê; nộp thuế đầy đủ.",
   r"<b>Quyền và nghĩa vụ nộp thuế</b>: Hiến pháp quy định công dân có nghĩa vụ nộp thuế theo luật định. Người nộp thuế có quyền được hướng dẫn, cung cấp thông tin về thuế; được giữ bí mật thông tin; được miễn, giảm, hoàn thuế theo quy định; được khiếu nại, tố cáo hành vi sai trái. Nghĩa vụ: đăng kí thuế, khai thuế trung thực, nộp thuế đúng hạn, đủ số tiền; chấp hành quyết định xử lí vi phạm về thuế.",
   r"<b>Hậu quả của vi phạm</b>: kinh doanh không đăng kí, kinh doanh ngành nghề cấm (ma tuý, vũ khí…), buôn lậu, sản xuất hàng giả, trốn thuế đều bị xử lí kỉ luật, hành chính hoặc truy cứu trách nhiệm hình sự tuỳ mức độ. Lưu ý: thuế là nguồn thu chủ yếu của ngân sách nhà nước, dùng để xây dựng cơ sở hạ tầng, giáo dục, y tế, quốc phòng – nộp thuế cũng là đóng góp cho chính mình.",
  ], S(400, 110, fig_tax(), cap="Quyền tự do kinh doanh gắn với nghĩa vụ nộp thuế"),
  [(r"Đánh giá việc thực hiện quyền, nghĩa vụ về kinh doanh và nộp thuế", r"Kiểm tra: ngành nghề có bị cấm không, có đăng kí và đủ điều kiện không, có kê khai, nộp thuế đầy đủ không. Đối chiếu để kết luận đúng hay vi phạm.",
    [(r"(1) Chị A mở cửa hàng tạp hoá, đăng kí hộ kinh doanh và nộp thuế đúng hạn; (2) anh B kinh doanh thuốc tân dược khi chưa có chứng chỉ hành nghề; (3) công ty C lập hoá đơn khống để giảm số thuế phải nộp.", [
      r"(1) Kinh doanh ngành không cấm, đăng kí, nộp thuế ⇒ thực hiện đúng quyền và nghĩa vụ.",
      r"(2) Dược phẩm là ngành nghề kinh doanh có điều kiện; không đủ điều kiện mà vẫn kinh doanh ⇒ vi phạm.",
      r"(3) Gian lận hoá đơn để giảm thuế ⇒ vi phạm nghĩa vụ nộp thuế (trốn thuế).",
      r"Vậy (1) đúng pháp luật; (2) và (3) vi phạm, phải bị xử lí."])]),
   (TH, TH_M,
    [(r"Bố của bạn T bán hàng trực tuyến, doanh thu khá lớn nhưng cho rằng bán qua mạng thì không phải kê khai, nộp thuế. Bạn T nên nói gì với bố?", [
      r"Bán hàng trực tuyến cũng là hoạt động kinh doanh, có thu nhập.",
      r"Pháp luật yêu cầu người kinh doanh (kể cả trên mạng) kê khai, nộp thuế theo quy định; không kê khai có thể bị xử phạt.",
      r"Vậy T nên giải thích để bố tìm hiểu quy định, đăng kí, kê khai và nộp thuế đầy đủ."])]),
  ]),
 U(r"Bài 9. Quyền và nghĩa vụ công dân về sở hữu tài sản và tôn trọng tài sản của người khác", [
   r"<b>Quyền sở hữu tài sản</b> bao gồm ba quyền: <i>quyền chiếm hữu</i> (nắm giữ, chi phối tài sản), <i>quyền sử dụng</i> (khai thác công dụng, hưởng hoa lợi, lợi tức từ tài sản), <i>quyền định đoạt</i> (chuyển giao quyền sở hữu như bán, tặng cho, để thừa kế, hoặc từ bỏ, tiêu huỷ tài sản). Hiến pháp năm 2013 quy định mọi người có quyền sở hữu về thu nhập hợp pháp, của cải để dành, nhà ở, tư liệu sinh hoạt, tư liệu sản xuất, phần vốn góp trong doanh nghiệp; quyền sở hữu tư nhân và quyền thừa kế được pháp luật bảo hộ.",
   r"<b>Nghĩa vụ của chủ sở hữu</b>: thực hiện quyền sở hữu không được gây thiệt hại, làm ảnh hưởng đến lợi ích quốc gia, lợi ích công cộng, quyền và lợi ích hợp pháp của người khác; tuân thủ quy định về bảo vệ môi trường, trật tự, an toàn xã hội; đăng kí quyền sở hữu với tài sản phải đăng kí (nhà, đất, xe…); nộp thuế, lệ phí liên quan.",
   r"<b>Nghĩa vụ tôn trọng tài sản của người khác</b>: không xâm phạm tài sản của cá nhân, tổ chức, Nhà nước (không trộm cắp, chiếm đoạt, huỷ hoại); nhặt được của rơi phải trả lại người mất hoặc thông báo, giao nộp cho cơ quan có thẩm quyền; vay, mượn tài sản phải giữ gìn và trả đúng hạn; làm hư hỏng tài sản của người khác phải bồi thường.",
   r"<b>Lưu ý hay nhầm</b>: người được giao quản lí, người mượn tài sản có quyền chiếm hữu, sử dụng trong phạm vi được cho phép nhưng <b>không có quyền định đoạt</b> (không được tự ý bán, cầm cố). Người dưới 18 tuổi thực hiện giao dịch dân sự có giá trị lớn cần người đại diện theo pháp luật đồng ý.",
  ], S(400, 120, fig_own(), cap="Nội dung quyền sở hữu tài sản"),
  [(r"Xác định quyền chiếm hữu, sử dụng, định đoạt", r"Hỏi: chủ thể chỉ nắm giữ, quản lí (chiếm hữu)? khai thác công dụng, hưởng lợi (sử dụng)? hay chuyển giao, từ bỏ quyền sở hữu (định đoạt)? Người không phải chủ sở hữu chỉ có quyền khi được chủ sở hữu cho phép hoặc pháp luật quy định.",
    [(r"Anh D mượn xe máy của bạn để đi làm một tuần. Trong thời gian đó, anh D mang xe đi cầm đồ lấy tiền tiêu. Hành vi của anh D đúng hay sai?", [
      r"Khi mượn xe, anh D có quyền chiếm hữu và sử dụng xe theo thoả thuận (để đi làm).",
      r"Cầm cố xe là hành vi định đoạt – chỉ chủ sở hữu mới có quyền này.",
      r"Vậy anh D vi phạm quyền sở hữu của bạn, phải chuộc xe trả lại và bồi thường thiệt hại (nếu có); tuỳ mức độ có thể bị xử lí theo pháp luật."])]),
   (TH, TH_M,
    [(r"Trên đường đi học, E nhặt được một chiếc ví có giấy tờ tuỳ thân và tiền. Bạn đi cùng rủ E lấy tiền chia nhau rồi vứt ví. E nên làm gì?", [
      r"Tài sản bị đánh rơi vẫn thuộc quyền sở hữu của người mất.",
      r"Chiếm giữ trái phép tài sản nhặt được là vi phạm nghĩa vụ tôn trọng tài sản của người khác.",
      r"Vậy E cần từ chối, liên hệ trả lại theo thông tin trên giấy tờ hoặc giao nộp cho công an, chính quyền địa phương."])]),
  ]),
 ]),
CH(r"Chủ đề 8. Quyền và nghĩa vụ của công dân về văn hoá, xã hội", [
  r"Quyền và nghĩa vụ trong hôn nhân và gia đình; về học tập.",
  r"Quyền và nghĩa vụ về bảo vệ, chăm sóc sức khoẻ và đảm bảo an sinh xã hội.",
  r"Quyền và nghĩa vụ về bảo vệ di sản văn hoá; về bảo vệ môi trường và tài nguyên thiên nhiên.",
 ], [
 U(r"Bài 10. Quyền và nghĩa vụ công dân trong hôn nhân và gia đình", [
   r"<b>Nguyên tắc cơ bản</b>: hôn nhân tự nguyện, tiến bộ, một vợ một chồng, vợ chồng bình đẳng; hôn nhân giữa công dân Việt Nam thuộc các dân tộc, tôn giáo, giữa người theo tôn giáo và không theo tôn giáo, giữa công dân Việt Nam với người nước ngoài được tôn trọng và bảo vệ. Theo Luật Hôn nhân và gia đình năm 2014, điều kiện kết hôn: nam từ đủ 20 tuổi, nữ từ đủ 18 tuổi; tự nguyện quyết định; không bị mất năng lực hành vi dân sự; không thuộc trường hợp cấm kết hôn; việc kết hôn phải được đăng kí tại cơ quan nhà nước có thẩm quyền.",
   r"<b>Các trường hợp cấm</b>: kết hôn giả tạo, ly hôn giả tạo; tảo hôn, cưỡng ép kết hôn, lừa dối kết hôn, cản trở kết hôn; người đang có vợ, có chồng mà kết hôn hoặc chung sống như vợ chồng với người khác; kết hôn giữa những người cùng dòng máu về trực hệ, giữa những người có họ trong phạm vi ba đời…; bạo lực gia đình. Nhà nước không thừa nhận hôn nhân giữa những người cùng giới tính.",
   r"<b>Quan hệ vợ chồng</b>: bình đẳng về nhân thân (tôn trọng, chung thuỷ, cùng quyết định nơi cư trú, tôn trọng tự do tín ngưỡng, nghề nghiệp của nhau) và về tài sản (ngang nhau trong chiếm hữu, sử dụng, định đoạt tài sản chung; có quyền có tài sản riêng). <b>Cha mẹ và con</b>: cha mẹ nuôi dạy, chăm sóc con, không phân biệt đối xử giữa các con (con trai, con gái, con đẻ, con nuôi); con có bổn phận yêu quý, kính trọng, chăm sóc, phụng dưỡng cha mẹ. Ông bà – cháu, anh chị em cũng có quyền, nghĩa vụ thương yêu, giúp đỡ nhau.",
   r"<b>Vi phạm</b> các quy định về hôn nhân gia đình (tảo hôn, ngược đãi, bạo lực gia đình, không cấp dưỡng…) có thể bị xử lí hành chính hoặc hình sự. Học sinh cần chủ động tìm hiểu pháp luật, không tảo hôn, kính trọng, giúp đỡ ông bà, cha mẹ.",
  ], S(400, 150, fig_family(), cap="Các quan hệ cơ bản trong gia đình"),
  [(r"Nhận diện vi phạm về hôn nhân và gia đình", r"Đối chiếu tuổi kết hôn, sự tự nguyện, các trường hợp cấm, việc đăng kí kết hôn; quan hệ vợ chồng, cha mẹ – con có bình đẳng, tôn trọng không.",
    [(r"(1) Anh G (19 tuổi) và chị H (18 tuổi) đăng kí kết hôn; (2) ông K ép con gái 17 tuổi lấy chồng để nhận sính lễ; (3) chị L muốn bán mảnh đất là tài sản chung nhưng không hỏi ý kiến chồng.", [
      r"(1) Anh G chưa đủ 20 tuổi ⇒ chưa đủ tuổi kết hôn, việc đăng kí không được chấp nhận.",
      r"(2) Ép buộc và con chưa đủ 18 tuổi ⇒ cưỡng ép kết hôn, tảo hôn, vi phạm pháp luật.",
      r"(3) Định đoạt tài sản chung phải có sự thoả thuận của cả hai vợ chồng ⇒ chị L làm sai.",
      r"Vậy cả ba trường hợp đều chưa đúng quy định của pháp luật về hôn nhân và gia đình."])]),
  ]),
 U(r"Bài 11. Quyền và nghĩa vụ công dân về học tập", [
   r"Hiến pháp năm 2013 quy định công dân có quyền và nghĩa vụ học tập. <b>Quyền học tập</b>: mọi công dân đều bình đẳng về cơ hội học tập, không phân biệt dân tộc, tôn giáo, giới tính, nguồn gốc gia đình, địa vị xã hội, hoàn cảnh kinh tế; được học không hạn chế (từ thấp đến cao), học bất cứ ngành nghề nào phù hợp năng khiếu, khả năng, điều kiện; học thường xuyên, học suốt đời bằng nhiều hình thức (chính quy, thường xuyên, trực tuyến…).",
   r"<b>Chính sách của Nhà nước</b>: giáo dục tiểu học là bắt buộc; Nhà nước thực hiện phổ cập giáo dục mầm non cho trẻ em 5 tuổi và phổ cập giáo dục trung học cơ sở; có chính sách miễn, giảm học phí, học bổng, hỗ trợ cho học sinh dân tộc thiểu số, vùng khó khăn, gia đình chính sách, người khuyết tật; phát hiện và bồi dưỡng nhân tài.",
   r"<b>Nghĩa vụ học tập</b>: hoàn thành giáo dục bắt buộc theo quy định; tích cực học tập, rèn luyện, chấp hành nội quy nhà trường; tôn trọng nhà giáo, cán bộ, nhân viên; đoàn kết, giúp đỡ bạn bè; tham gia bảo vệ môi trường, giữ gìn tài sản của nhà trường. Gia đình có trách nhiệm tạo điều kiện cho con em học tập, hoàn thành giáo dục bắt buộc.",
   r"<b>Vi phạm</b>: cha mẹ bắt con nghỉ học bậc giáo dục bắt buộc để đi làm; phân biệt đối xử trong tuyển sinh; gian lận thi cử, quay cóp; xâm phạm thân thể, danh dự nhà giáo, người học… đều là vi phạm, bị xử lí theo quy định.",
  ], S(400, 100, fig_edu(), cap="Học tập là quyền và nghĩa vụ của công dân"),
  [(r"Đánh giá việc thực hiện quyền, nghĩa vụ học tập", r"Xác định chủ thể (người học, cha mẹ, nhà trường) và hành vi; xét có bảo đảm cơ hội bình đẳng, hoàn thành giáo dục bắt buộc, chấp hành nội quy, quy chế thi không.",
    [(r"(1) Bố mẹ M bắt M nghỉ học lớp 4 để ở nhà trông em; (2) N là học sinh khuyết tật được nhà trường hỗ trợ học hoà nhập; (3) bạn P mang tài liệu vào phòng thi.", [
      r"(1) Tiểu học là giáo dục bắt buộc; bắt con nghỉ học ⇒ cha mẹ vi phạm, xâm phạm quyền học tập của M.",
      r"(2) Bảo đảm bình đẳng cơ hội học tập cho người khuyết tật ⇒ đúng pháp luật.",
      r"(3) Mang tài liệu vào phòng thi ⇒ vi phạm quy chế thi, không thực hiện đúng nghĩa vụ học tập.",
      r"Vậy (2) đúng; (1) và (3) vi phạm quy định về quyền và nghĩa vụ học tập."])]),
  ]),
 U(r"Bài 12. Quyền và nghĩa vụ công dân về bảo vệ, chăm sóc sức khoẻ và đảm bảo an sinh xã hội", [
   r"<b>Quyền được bảo vệ, chăm sóc sức khoẻ</b>: mọi người có quyền được bảo vệ, chăm sóc sức khoẻ, bình đẳng trong việc sử dụng các dịch vụ y tế; được khám, chữa bệnh, được tôn trọng danh dự, bí mật về tình trạng sức khoẻ; được cung cấp thông tin, tham gia bảo hiểm y tế để được chi trả chi phí khám chữa bệnh.",
   r"<b>Nghĩa vụ</b>: thực hiện các quy định về khám, chữa bệnh; tham gia bảo hiểm y tế; giữ gìn vệ sinh, phòng, chống dịch bệnh (khai báo y tế, tiêm chủng theo quy định khi có dịch, cách li khi được yêu cầu); không sử dụng chất cấm; tôn trọng, không xâm phạm sức khoẻ của người khác; tôn trọng nhân viên y tế; thanh toán chi phí khám chữa bệnh theo quy định.",
   r"<b>Quyền được bảo đảm an sinh xã hội</b>: công dân có quyền được hỗ trợ việc làm, giảm nghèo; tham gia và hưởng các chế độ bảo hiểm xã hội; được trợ giúp xã hội khi gặp khó khăn; được tiếp cận dịch vụ xã hội cơ bản. <b>Nghĩa vụ</b>: tuân thủ quy định về an sinh xã hội, đóng bảo hiểm đầy đủ, không gian lận, trục lợi chính sách; tham gia hỗ trợ người yếu thế trong cộng đồng.",
   r"<b>Lưu ý</b>: hành hung nhân viên y tế, tung tin sai về dịch bệnh, trốn cách li khi có dịch, làm giả hồ sơ để hưởng trợ cấp… đều là vi phạm pháp luật, có thể bị xử lí hành chính hoặc hình sự.",
  ], S(400, 160, fig_health(), cap="Quyền và nghĩa vụ về sức khoẻ và an sinh xã hội"),
  [(TH, TH_M,
    [(r"Người nhà một bệnh nhân bực tức vì phải chờ lâu đã xô xát, đánh điều dưỡng tại bệnh viện. Nhận xét hành vi này.", [
      r"Người bệnh và người nhà có quyền được khám chữa bệnh nhưng có nghĩa vụ chấp hành nội quy cơ sở y tế, tôn trọng nhân viên y tế.",
      r"Hành hung điều dưỡng xâm phạm sức khoẻ, danh dự người khác, gây rối trật tự nơi khám chữa bệnh.",
      r"Vậy hành vi trên vi phạm pháp luật; nếu không hài lòng, người nhà nên phản ánh, góp ý đúng kênh với bệnh viện."]),
     (r"Bà Q (70 tuổi, sống một mình, không có lương hưu, thuộc hộ nghèo) được địa phương hỗ trợ trợ cấp xã hội hằng tháng và cấp thẻ BHYT. Việc này thể hiện quyền gì của công dân?", [
      r"Trợ cấp hằng tháng cho người cao tuổi khó khăn thuộc chính sách trợ giúp xã hội.",
      r"Thẻ BHYT giúp bà được chăm sóc sức khoẻ, khám chữa bệnh.",
      r"Vậy đây là biểu hiện quyền được bảo đảm an sinh xã hội và quyền được bảo vệ, chăm sóc sức khoẻ của công dân."])]),
  ]),
 U(r"Bài 13. Quyền và nghĩa vụ công dân về bảo vệ di sản văn hoá", [
   r"<b>Di sản văn hoá</b> là sản phẩm tinh thần, vật chất có giá trị lịch sử, văn hoá, khoa học, được lưu truyền từ thế hệ này qua thế hệ khác. Gồm <i>di sản văn hoá vật thể</i> (di tích lịch sử – văn hoá, danh lam thắng cảnh, di vật, cổ vật, bảo vật quốc gia), <i>di sản văn hoá phi vật thể</i> (tiếng nói, chữ viết, lễ hội, nghệ thuật trình diễn dân gian, tri thức dân gian, nghề thủ công truyền thống…); Luật Di sản văn hoá năm 2024 bổ sung thêm loại <i>di sản tư liệu</i>.",
   r"<b>Quyền</b>: công dân có quyền tiếp cận, tham quan, nghiên cứu, hưởng thụ giá trị di sản văn hoá; sở hữu hợp pháp di sản văn hoá (như cổ vật) theo quy định; tham gia các hoạt động bảo vệ, phát huy giá trị di sản; được khen thưởng khi có đóng góp, phát hiện, giao nộp di vật, cổ vật.",
   r"<b>Nghĩa vụ</b>: tôn trọng, bảo vệ và phát huy giá trị di sản văn hoá; chấp hành nội quy tại di tích; thông báo kịp thời và giao nộp di vật, cổ vật phát hiện được cho cơ quan nhà nước có thẩm quyền; ngăn chặn hoặc đề nghị xử lí các hành vi phá hoại, chiếm đoạt, sử dụng trái phép di sản.",
   r"<b>Hành vi bị cấm</b>: chiếm đoạt, làm sai lệch di sản; huỷ hoại, xâm hại di tích (viết, vẽ, khắc lên di tích; lấn chiếm đất di tích; đào bới trái phép); mua bán, trao đổi, vận chuyển trái phép di vật, cổ vật, bảo vật quốc gia, đưa trái phép ra nước ngoài; lợi dụng di sản để trục lợi, mê tín dị đoan.",
  ], S(400, 120, fig_heritage(), cap="Các loại di sản văn hoá"),
  [(r"Đánh giá hành vi đối với di sản văn hoá", r"Xác định đối tượng là di sản loại nào; hành vi là tham quan, giữ gìn, phát huy (đúng) hay xâm hại, chiếm đoạt, mua bán trái phép (vi phạm).",
    [(r"(1) Một số du khách khắc tên lên tường di tích; (2) ông R đào ao phát hiện bộ trống đồng cổ và báo ngay cho chính quyền xã; (3) câu lạc bộ ở địa phương mở lớp dạy hát dân ca cho thiếu nhi.", [
      r"(1) Khắc tên lên di tích ⇒ xâm hại di sản vật thể, vi phạm pháp luật.",
      r"(2) Báo và giao nộp cổ vật phát hiện được ⇒ thực hiện đúng nghĩa vụ, có thể được khen thưởng.",
      r"(3) Truyền dạy dân ca ⇒ bảo vệ, phát huy di sản văn hoá phi vật thể.",
      r"Vậy (2), (3) đúng; (1) vi phạm và cần bị xử lí."])]),
  ]),
 U(r"Bài 14. Quyền và nghĩa vụ công dân về bảo vệ môi trường và tài nguyên thiên nhiên", [
   r"<b>Quyền</b>: mọi người có quyền được sống trong môi trường trong lành; được cung cấp thông tin về môi trường; tham gia bảo vệ môi trường; khai thác, sử dụng hợp lí tài nguyên thiên nhiên theo quy định; khiếu nại, tố cáo, khởi kiện hành vi gây ô nhiễm, xâm hại môi trường.",
   r"<b>Nghĩa vụ</b>: bảo vệ môi trường và tài nguyên thiên nhiên; sử dụng tiết kiệm năng lượng, tài nguyên; phân loại, thu gom rác thải đúng nơi quy định; hạn chế đồ nhựa dùng một lần; cơ sở sản xuất phải xử lí chất thải đạt chuẩn trước khi thải ra môi trường; người gây ô nhiễm, suy thoái môi trường phải khắc phục và bồi thường thiệt hại.",
   r"<b>Hành vi bị nghiêm cấm</b>: vận chuyển, chôn lấp, xả thải chưa qua xử lí ra môi trường; khai thác trái phép tài nguyên (cát, sỏi, khoáng sản, gỗ); chặt phá rừng trái phép; săn bắt, buôn bán động vật hoang dã quý hiếm; đánh bắt thuỷ sản bằng chất nổ, xung điện; nhập khẩu chất thải trái phép…",
   r"<b>Ý nghĩa</b>: môi trường là không gian sống; tài nguyên là có hạn, nhiều loại không tái tạo. Bảo vệ môi trường là điều kiện cho phát triển bền vững, ứng phó biến đổi khí hậu. Học sinh có thể tham gia: trồng cây, tiết kiệm điện nước, tuyên truyền, phát hiện và báo cáo hành vi vi phạm.",
  ], S(400, 130, fig_env(), cap="Quyền và nghĩa vụ về môi trường (MT: môi trường)"),
  [(r"Nhận diện hành vi vi phạm về môi trường, tài nguyên", r"Đối chiếu hành vi với các hành vi bị cấm (xả thải, khai thác trái phép, săn bắt động vật quý hiếm, chặt phá rừng…) và với nghĩa vụ bảo vệ môi trường để kết luận.",
    [(r"(1) Xưởng mạ kim loại xả nước thải chưa xử lí xuống kênh; (2) nhóm học sinh tổ chức thu gom pin cũ để chuyển đến điểm xử lí; (3) ông S dùng kích điện bắt cá trên sông.", [
      r"(1) Xả thải chưa qua xử lí ⇒ vi phạm, gây ô nhiễm nguồn nước.",
      r"(2) Thu gom chất thải nguy hại đúng nơi xử lí ⇒ thực hiện tốt nghĩa vụ bảo vệ môi trường.",
      r"(3) Đánh bắt bằng xung điện ⇒ huỷ diệt nguồn lợi thuỷ sản, vi phạm pháp luật.",
      r"Vậy (1), (3) vi phạm phải bị xử lí; (2) là hành động đáng khuyến khích."])]),
  ]),
 ]),
]

G12 += [
CH(r"Chủ đề 9. Một số vấn đề cơ bản của luật quốc tế", [
  r"Khái niệm, vai trò, các nguyên tắc cơ bản của pháp luật quốc tế; quan hệ với pháp luật quốc gia.",
  r"Công pháp quốc tế về dân cư, lãnh thổ, biên giới quốc gia và các vùng biển theo Công ước Luật Biển 1982.",
  r"Các nguyên tắc cơ bản của WTO; hợp đồng thương mại quốc tế.",
 ], [
 U(r"Bài 15. Những vấn đề chung về pháp luật quốc tế", [
   r"<b>Pháp luật quốc tế</b> là hệ thống các nguyên tắc, quy phạm pháp luật do các quốc gia và chủ thể khác của luật quốc tế thoả thuận xây dựng nên trên cơ sở tự nguyện, bình đẳng, nhằm điều chỉnh các quan hệ phát sinh giữa họ trong mọi lĩnh vực của đời sống quốc tế. Chủ thể chủ yếu là các quốc gia; ngoài ra có tổ chức quốc tế liên chính phủ, các dân tộc đang đấu tranh giành quyền tự quyết.",
   r"<b>Nguồn của pháp luật quốc tế</b>: <i>điều ước quốc tế</i> (thoả thuận bằng văn bản giữa các chủ thể: hiệp ước, công ước, hiệp định, nghị định thư…) và <i>tập quán quốc tế</i> (quy tắc xử sự hình thành trong thực tiễn, được thừa nhận rộng rãi là có tính ràng buộc). <b>Vai trò</b>: duy trì hoà bình, an ninh quốc tế; thúc đẩy hợp tác; bảo vệ quyền và lợi ích hợp pháp của các quốc gia, quyền con người.",
   r"<b>Các nguyên tắc cơ bản</b> (theo Hiến chương Liên hợp quốc): bình đẳng về chủ quyền giữa các quốc gia; không dùng vũ lực hoặc đe doạ dùng vũ lực; hoà bình giải quyết tranh chấp quốc tế; không can thiệp vào công việc nội bộ của quốc gia khác; các quốc gia có nghĩa vụ hợp tác; dân tộc bình đẳng và tự quyết; tận tâm, thiện chí thực hiện các cam kết quốc tế (pacta sunt servanda).",
   r"<b>Quan hệ với pháp luật quốc gia</b>: pháp luật quốc gia là cơ sở để xây dựng, thực hiện pháp luật quốc tế (quốc gia tham gia đàm phán, kí kết điều ước theo lợi ích của mình); pháp luật quốc tế thúc đẩy hoàn thiện pháp luật quốc gia (quốc gia nội luật hoá, sửa đổi luật cho phù hợp cam kết). Ở Việt Nam, khi văn bản pháp luật trong nước và điều ước quốc tế mà Việt Nam là thành viên có quy định khác nhau về cùng một vấn đề thì áp dụng điều ước quốc tế (trừ Hiến pháp).",
  ], S(400, 132, fig_intl(), cap="Quan hệ giữa pháp luật quốc tế và pháp luật quốc gia"),
  [(r"Nhận diện nguyên tắc cơ bản của pháp luật quốc tế", r"Xác định hành vi của quốc gia: có dùng vũ lực, can thiệp nội bộ, bất bình đẳng, vi phạm cam kết không; hay đàm phán hoà bình, hợp tác, tôn trọng chủ quyền – rồi đối chiếu nguyên tắc tương ứng.",
    [(r"Hai quốc gia láng giềng có tranh chấp về một đoạn biên giới. Họ thành lập uỷ ban liên hợp, đàm phán nhiều năm và kí hiệp định phân định biên giới. Việc làm này thể hiện nguyên tắc nào?", [
      r"Hai bên không dùng vũ lực mà đàm phán, thương lượng.",
      r"Đây là phương thức hoà bình giải quyết tranh chấp; sau khi kí, hai bên phải tận tâm thực hiện hiệp định.",
      r"Vậy việc làm thể hiện nguyên tắc hoà bình giải quyết tranh chấp quốc tế (và tận tâm thực hiện cam kết quốc tế)."])]),
  ]),
 U(r"Bài 16. Công pháp quốc tế về dân cư, lãnh thổ và biên giới quốc gia", [
   r"<b>Dân cư</b> là tổng hợp những người cư trú, sinh sống trên lãnh thổ một quốc gia, chịu sự điều chỉnh của pháp luật nước đó; gồm công dân nước sở tại, người nước ngoài, người không quốc tịch. <b>Quốc tịch</b> là mối quan hệ pháp lí – chính trị gắn bó giữa một cá nhân với một nhà nước, làm phát sinh quyền và nghĩa vụ giữa hai bên. Luật Quốc tịch Việt Nam theo nguyên tắc một quốc tịch (có một số ngoại lệ do luật quy định). Quốc tịch có thể có do sinh ra, do nhập quốc tịch, do trở lại quốc tịch…",
   r"<b>Chế độ pháp lí đối với người nước ngoài</b>: <i>đối xử quốc gia</i> (người nước ngoài được hưởng quyền như công dân nước sở tại trong một số lĩnh vực, trừ quyền chính trị như bầu cử), <i>đối xử tối huệ quốc</i> (được hưởng ưu đãi không kém công dân các nước thứ ba), <i>đối xử đặc biệt</i> (ưu đãi, miễn trừ dành cho viên chức ngoại giao, lãnh sự). Quốc gia bảo hộ công dân của mình ở nước ngoài.",
   r"<b>Lãnh thổ quốc gia</b> là một phần của Trái Đất thuộc chủ quyền hoàn toàn và đầy đủ của một quốc gia, gồm: <i>vùng đất</i> (đất liền, đảo, quần đảo), <i>vùng nước</i> (nội thuỷ, lãnh hải, nước biên giới, sông hồ…), <i>vùng trời</i> (khoảng không phía trên vùng đất và vùng nước), <i>vùng lòng đất</i> (phần dưới vùng đất và vùng nước). Lãnh thổ là bất khả xâm phạm.",
   r"<b>Biên giới quốc gia</b> là đường và mặt thẳng đứng theo đường đó để xác định giới hạn lãnh thổ đất liền, đảo, vùng biển, lòng đất, vùng trời của một quốc gia. Gồm biên giới trên bộ, trên biển (ranh giới ngoài của lãnh hải), trên không và trong lòng đất. Các quốc gia xác định biên giới bằng điều ước quốc tế; mọi công dân có nghĩa vụ bảo vệ chủ quyền, lãnh thổ, tôn trọng quy chế khu vực biên giới.",
  ], S(400, 165, fig_territory(), cap="Các bộ phận cấu thành lãnh thổ quốc gia"),
  [(r"Xác định bộ phận lãnh thổ, chế độ pháp lí", r"Xác định khu vực (đất, nước, trời, lòng đất) hoặc chủ thể (công dân, người nước ngoài, nhà ngoại giao) để chỉ ra chủ quyền và chế độ đối xử áp dụng.",
    [(r"Một máy bay quân sự nước ngoài bay vào vùng trời phía trên đảo của quốc gia X mà không được phép. Hành vi này đúng hay sai? Vì sao?", [
      r"Đảo thuộc vùng đất của quốc gia X; vùng trời phía trên đảo là bộ phận lãnh thổ quốc gia X.",
      r"Lãnh thổ thuộc chủ quyền hoàn toàn, đầy đủ của quốc gia; tàu bay nước ngoài vào vùng trời phải được phép.",
      r"Vậy hành vi trên xâm phạm chủ quyền lãnh thổ (vùng trời) của quốc gia X, trái pháp luật quốc tế."])]),
  ]),
 U(r"Bài 17. Công pháp quốc tế về các vùng biển theo Công ước của Liên hợp quốc về Luật Biển năm 1982", [
   r"Công ước của Liên hợp quốc về Luật Biển năm 1982 (UNCLOS) quy định các vùng biển tính từ <b>đường cơ sở</b> (đường dùng làm mốc để tính chiều rộng các vùng biển). Đơn vị đo: hải lí, 1 hải lí = 1 852 m. <b>Nội thuỷ</b> là vùng nước phía trong đường cơ sở, thuộc chủ quyền hoàn toàn, tuyệt đối như lãnh thổ đất liền.",
   r"<b>Lãnh hải</b> rộng 12 hải lí tính từ đường cơ sở; quốc gia ven biển có chủ quyền đầy đủ (cả vùng trời, đáy biển, lòng đất dưới đáy biển), nhưng tàu thuyền nước ngoài được hưởng <i>quyền đi qua không gây hại</i>. Ranh giới ngoài của lãnh hải là biên giới quốc gia trên biển. <b>Vùng tiếp giáp lãnh hải</b> nằm ngoài lãnh hải, có ranh giới ngoài cách đường cơ sở 24 hải lí; quốc gia ven biển có quyền kiểm soát để ngăn ngừa, xử lí vi phạm về hải quan, thuế, y tế, xuất nhập cảnh.",
   r"<b>Vùng đặc quyền kinh tế</b> nằm ngoài và tiếp liền lãnh hải, rộng tối đa 200 hải lí tính từ đường cơ sở; quốc gia ven biển có <i>quyền chủ quyền</i> về thăm dò, khai thác, bảo tồn, quản lí tài nguyên và <i>quyền tài phán</i> về lắp đặt công trình, nghiên cứu khoa học biển, bảo vệ môi trường; các nước khác có quyền tự do hàng hải, hàng không, đặt cáp, ống dẫn ngầm. <b>Thềm lục địa</b>: đáy biển và lòng đất dưới đáy biển kéo dài tự nhiên của lục địa, tối thiểu 200 hải lí từ đường cơ sở, có thể mở rộng nhưng không quá 350 hải lí từ đường cơ sở hoặc không quá 100 hải lí từ đường đẳng sâu 2 500 m.",
   r"<b>Lưu ý hay nhầm</b>: nội thuỷ và lãnh hải là lãnh thổ (có chủ quyền); vùng tiếp giáp, vùng đặc quyền kinh tế, thềm lục địa là vùng biển quốc gia có <i>quyền chủ quyền và quyền tài phán</i>, không phải lãnh thổ. Việt Nam là thành viên UNCLOS 1982; mọi công dân có trách nhiệm bảo vệ chủ quyền biển, đảo, ủng hộ giải quyết tranh chấp bằng biện pháp hoà bình.",
  ], S(400, 160, fig_sea(), cap="Các vùng biển theo UNCLOS 1982"),
  [(r"Tính khoảng cách, xác định vùng biển", r"Đổi khoảng cách ra hải lí (1 hải lí = 1 852 m) tính từ đường cơ sở; so với các mốc 12 (lãnh hải), 24 (tiếp giáp), 200 hải lí (đặc quyền kinh tế) để xác định vùng và quyền của quốc gia ven biển.",
    [(r"Một tàu cá nước ngoài đang đánh bắt hải sản ở vị trí cách đường cơ sở của Việt Nam khoảng 37 km mà không được phép. Tàu đang ở vùng biển nào và có vi phạm không?", [
      r"Đổi: $37\,000 : 1\,852 \approx 20$ hải lí.",
      r"20 hải lí nằm ngoài lãnh hải (12) và trong ranh giới 24 hải lí ⇒ thuộc vùng tiếp giáp lãnh hải, cũng nằm trong vùng đặc quyền kinh tế.",
      r"Trong vùng đặc quyền kinh tế, quyền khai thác tài nguyên sinh vật thuộc quốc gia ven biển.",
      r"Vậy tàu đang ở vùng tiếp giáp lãnh hải (trong vùng đặc quyền kinh tế) của Việt Nam; đánh bắt không phép là vi phạm."])]),
  ]),
 U(r"Bài 18. Các nguyên tắc cơ bản của Tổ chức Thương mại thế giới và hợp đồng thương mại quốc tế", [
   r"<b>Tổ chức Thương mại thế giới (WTO)</b> thành lập năm 1995, là tổ chức quốc tế điều chỉnh quan hệ thương mại giữa các thành viên; Việt Nam là thành viên chính thức từ năm 2007. <b>Các nguyên tắc cơ bản</b>: (1) <i>không phân biệt đối xử</i>, gồm đối xử tối huệ quốc (MFN – ưu đãi dành cho một thành viên phải dành cho mọi thành viên) và đối xử quốc gia (NT – hàng hoá, dịch vụ nhập khẩu được đối xử không kém hàng trong nước sau khi đã qua biên giới); (2) <i>thương mại ngày càng tự do hơn</i> thông qua đàm phán giảm dần rào cản; (3) <i>minh bạch, dễ dự đoán</i>; (4) <i>cạnh tranh công bằng</i>; (5) <i>ưu đãi cho các nước đang phát triển và chậm phát triển</i>.",
   r"<b>Hợp đồng thương mại quốc tế</b> là sự thoả thuận giữa các thương nhân có trụ sở thương mại ở các quốc gia khác nhau về việc xác lập, thay đổi, chấm dứt quyền và nghĩa vụ trong hoạt động thương mại (mua bán hàng hoá, cung ứng dịch vụ…). Các nguyên tắc: tự do hợp đồng, thiện chí – trung thực, tận tâm thực hiện cam kết (pacta sunt servanda). Luật áp dụng có thể là điều ước quốc tế, pháp luật quốc gia do các bên chọn, tập quán thương mại quốc tế.",
   r"<b>Nội dung chủ yếu của hợp đồng mua bán hàng hoá quốc tế</b>: tên hàng, số lượng, chất lượng, giá cả, phương thức thanh toán, điều kiện giao hàng (thường dẫn chiếu Incoterms), bảo hiểm, giải quyết tranh chấp (thương lượng, hoà giải, trọng tài, toà án), luật áp dụng. Hợp đồng nên lập thành văn bản rõ ràng để làm căn cứ khi có tranh chấp.",
   r"<b>Ý nghĩa</b>: các nguyên tắc WTO bảo đảm môi trường thương mại công bằng, ổn định; hiểu và tuân thủ giúp doanh nghiệp Việt Nam tận dụng cơ hội, tự bảo vệ trước các vụ kiện chống bán phá giá, trợ cấp; công dân, doanh nghiệp cần nắm vững pháp luật khi tham gia giao dịch quốc tế.",
  ], S(420, 172, fig_wto(), cap="Các nguyên tắc cơ bản của WTO"),
  [(r"Nhận diện nguyên tắc WTO", r"Ưu đãi một thành viên phải mở cho mọi thành viên ⇒ MFN; hàng nhập khẩu bị đánh thuế nội địa, quy chuẩn khắt khe hơn hàng trong nước ⇒ vi phạm NT; công bố công khai chính sách ⇒ minh bạch; thời gian chuyển tiếp dài hơn cho nước nghèo ⇒ ưu đãi phát triển.",
    [(r"Nước A (thành viên WTO) giảm thuế nhập khẩu cà phê cho nước B, nhưng giữ nguyên thuế cao với cà phê từ nước C (cũng là thành viên WTO, không có hiệp định thương mại tự do riêng với A). Nước A đã vi phạm nguyên tắc nào?", [
      r"Ưu đãi về thuế dành cho thành viên B phải được dành cho mọi thành viên khác (trừ ngoại lệ như FTA).",
      r"A đối xử với cà phê của C kém hơn của B ⇒ phân biệt đối xử giữa các thành viên.",
      r"Vậy nước A vi phạm nguyên tắc đối xử tối huệ quốc (MFN) thuộc nguyên tắc không phân biệt đối xử."])]),
   (TH, TH_M,
    [(r"Công ty V (Việt Nam) kí hợp đồng bán gạo cho một công ty nước ngoài, đã giao hàng đúng chất lượng, thời hạn nhưng bên mua chậm thanh toán nhiều tháng. Công ty V nên làm gì?", [
      r"Hai bên là thương nhân ở hai quốc gia khác nhau ⇒ đây là hợp đồng thương mại quốc tế, phải tận tâm thực hiện.",
      r"Bên mua chậm thanh toán là vi phạm hợp đồng.",
      r"Công ty V căn cứ điều khoản giải quyết tranh chấp: thương lượng, hoà giải; nếu không thành thì đưa ra trọng tài hoặc toà án đã thoả thuận, yêu cầu thanh toán và bồi thường.",
      r"Vậy công ty V cần dùng biện pháp pháp lí theo hợp đồng để bảo vệ quyền lợi của mình."])]),
  ]),
 ]),
]

G = {"12": G12}
