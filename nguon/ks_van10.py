# Sổ tay Ngữ văn 10 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Ngữ văn"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

# (chép từ ks_van7.py, chỉnh nhẹ)
def boxes(items, y=40, w=104, h=46, gap=14, x0=None, cls=("s f1", "s f2")):
    n = len(items); tot = n * w + (n - 1) * gap; x = x0 if x0 is not None else (360 - tot) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, y0=14, w=106, rw=150):
    n = len(kids); out = R(180 - rw / 2, y0, rw, 30, "s f1", 8) + T(180, y0 + 20, root, "t b")
    step = 360 / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(180, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 44, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "")
    return out

def tr(root, kids, cap, w=106, rw=150): return S(360, 120, tree(root, kids, w=w, rw=rw), cap=cap)
def bx(items, cap, w=104, gap=14): return S(360, 100, boxes(items, y=28, w=w, gap=gap), cap=cap)
def tb(rows, cw, cap, rh=22):
    h = len(rows) * rh + 20; return S(360, h, table((360 - sum(cw)) / 2, 10, rows, cw, rh), cap=cap)
def timeline(pts, cap, y=60):
    # pts: [(x, nhãn trên, nhãn dưới)]
    out = Ar(14, y, 348, y, "s")
    for i, (x, a, b) in enumerate(pts):
        out += D(x, y) + T(x, y - 12, a, "t b") + T(x, y + 22, b, "t sm")
    return S(360, 100, out, cap=cap)

G10 = [
# ======================= TẬP MỘT =======================
CH(r"Bài 1. Sức hấp dẫn của truyện kể (thần thoại, truyện truyền kì)", [
  r"Đọc: <b>thần thoại</b> — <i>Thần Trụ Trời</i> (thần thoại Việt Nam), <i>Prô-mê-tê và loài người</i> (thần thoại Hy Lạp); <b>truyện truyền kì</b> — <i>Tản Viên từ Phán sự lục</i> (Nguyễn Dữ).",
  r"Kiến thức chung về truyện: cốt truyện, nhân vật, không gian, thời gian, người kể chuyện.",
  r"Tiếng Việt: <b>lỗi dùng từ, lỗi về trật tự từ và cách sửa</b>.",
  r"Viết: <b>nghị luận phân tích, đánh giá một tác phẩm truyện</b>; Nói và nghe: giới thiệu, đánh giá nội dung và nghệ thuật một tác phẩm truyện.",
 ], [
 U(r"Thần thoại: Thần Trụ Trời, Prô-mê-tê và loài người", [
   r"<b>Thần thoại</b> là loại truyện dân gian ra đời sớm nhất, kể về các vị thần, nhằm <b>giải thích nguồn gốc thế giới, vũ trụ, loài người</b> và các hiện tượng tự nhiên, đồng thời thể hiện khát vọng chinh phục tự nhiên của người xưa.",
   r"Đặc trưng: <b>nhân vật</b> là thần, có hình dạng khổng lồ, sức mạnh phi thường, mang tính sáng tạo; <b>cốt truyện</b> đơn giản, thường gồm một hoặc vài sự kiện; <b>không gian</b> vũ trụ rộng lớn, mang tính nguyên sơ (trời, đất, biển); <b>thời gian</b> cổ sơ, không xác định (“thuở trời đất còn mù mịt…”).",
   r"<i>Thần Trụ Trời</i>: vị thần khổng lồ đào đất, đá đắp cột chống trời, tách trời và đất; khi trời đã cao, thần phá cột, đất đá văng ra thành núi, đồi; chỗ đào thành sông, biển. Truyện giải thích sự hình thành trời đất, núi sông, ca ngợi sức lao động sáng tạo.",
   r"<i>Prô-mê-tê và loài người</i>: thần Prô-mê-tê nặn ra con người theo hình dáng các vị thần và lấy trộm lửa trên trời đem xuống cho loài người, vì thế bị thần Dớt trừng phạt (xiềng trên núi Cô-ca-dơ, đại bàng ngày ngày mổ gan). Nhân vật tiêu biểu cho lòng yêu thương, dám hi sinh vì con người.",
   r"Lưu ý hay nhầm: thần thoại khác truyền thuyết — truyền thuyết gắn với nhân vật, sự kiện lịch sử (có “cốt lõi lịch sử”), còn thần thoại giải thích thế giới tự nhiên, thời gian cổ sơ.",
  ], tr("Thần thoại", [("Nhân vật", "thần, khổng lồ"), ("Cốt truyện", "đơn giản"), ("Không gian", "vũ trụ nguyên sơ"), ("Thời gian", "cổ sơ")], "Đặc trưng của thần thoại", w=82),
  [(r"Phân tích đặc trưng thần thoại qua một văn bản", r"Xác định: (1) nhân vật thần và đặc điểm phi thường; (2) cốt truyện, sự kiện chính; (3) không gian, thời gian; (4) điều truyện muốn giải thích; (5) ý nghĩa, khát vọng của người xưa.",
    [(r"Chỉ ra những đặc trưng thần thoại trong truyện <i>Thần Trụ Trời</i>.", [
      r"Nhân vật: thần Trụ Trời to lớn khác thường, một mình đắp cột chống trời — vẻ đẹp khổng lồ, sức mạnh phi thường.",
      r"Cốt truyện: đơn giản, xoay quanh việc thần đắp cột, tách trời đất rồi phá cột.",
      r"Không gian vũ trụ mờ mịt, thời gian “thuở ấy” khi trời đất chưa phân chia ⇒ không gian, thời gian cổ sơ.",
      r"Mục đích: giải thích sự hình thành trời, đất, núi, đồi, sông, biển; thể hiện khát vọng hiểu và chinh phục tự nhiên.",
      r"Vậy truyện mang đủ đặc trưng thần thoại: nhân vật thần khổng lồ, cốt truyện đơn giản, không gian – thời gian nguyên sơ, chức năng giải thích thế giới."])]),
   (r"Đánh giá ý nghĩa hình tượng nhân vật thần", r"Nêu hành động chính của thần → hành động đó mang lại gì cho con người → phẩm chất được ca ngợi → liên hệ giá trị ngày nay.",
    [(r"Hình tượng Prô-mê-tê có ý nghĩa gì?", [
      r"Hành động: nặn ra con người, đem lửa từ trời xuống trao cho loài người.",
      r"Lửa giúp con người sưởi ấm, nấu chín thức ăn, rèn công cụ ⇒ biểu tượng của văn minh, trí tuệ.",
      r"Chấp nhận bị trừng phạt khắc nghiệt ⇒ tinh thần dám hi sinh vì con người, thách thức quyền lực bất công.",
      r"Vậy Prô-mê-tê là biểu tượng của lòng nhân ái, của khát vọng khai sáng và tinh thần hi sinh vì nhân loại."])]),
  ]),
 U(r"Truyện truyền kì: Tản Viên từ Phán sự lục (Nguyễn Dữ)", [
   r"<b>Truyện truyền kì</b> là thể loại văn xuôi tự sự thời trung đại, viết bằng chữ Hán, dùng <b>yếu tố kì ảo</b> (thần, ma, cõi âm, giấc mộng…) đan xen với yếu tố hiện thực để phản ánh đời sống và gửi gắm tư tưởng.",
   r"Nguyễn Dữ (thế kỉ XVI) là tác giả <i>Truyền kì mạn lục</i> — tập truyện được mệnh danh “thiên cổ kì bút”. <i>Tản Viên từ Phán sự lục</i> (Chuyện chức phán sự đền Tản Viên) là một truyện trong tập.",
   r"Tóm tắt: Ngô Tử Văn, người tính tình cương trực, thấy hồn một tên tướng giặc phương Bắc chết trận chiếm đền thổ thần, tác oai tác quái, bèn đốt đền. Hồn tướng giặc kiện Tử Văn xuống Minh ti (cõi âm). Được thổ công chỉ bảo, Tử Văn đối chất, vạch trần tội ác của hồn giặc và thắng kiện; sau đó chàng được cử làm phán sự đền Tản Viên.",
   r"Giá trị: đề cao tinh thần khẳng khái, dám đấu tranh chống cái ác của kẻ sĩ; niềm tin công lí, chính nghĩa thắng gian tà; phê phán hiện thực xã hội (quan lại cõi âm cũng có thể bị lừa dối, như ở trần gian). Nghệ thuật: kết hợp kì ảo – hiện thực, cốt truyện hấp dẫn, nhiều kịch tính.",
  ], bx([("Đốt đền", "khẳng khái"), ("Bị kiện", "xuống Minh ti"), ("Thắng kiện", "chính nghĩa")], "Diễn biến chính của truyện", w=104),
  [(r"Phân tích yếu tố kì ảo trong truyện truyền kì", r"Liệt kê yếu tố kì ảo (nhân vật, không gian, sự việc) → chỉ ra quan hệ với yếu tố hiện thực → nêu tác dụng (tạo hấp dẫn, thể hiện tư tưởng, phê phán).",
    [(r"Chỉ ra và nêu tác dụng của các yếu tố kì ảo trong <i>Tản Viên từ Phán sự lục</i>.", [
      r"Nhân vật kì ảo: hồn tướng giặc, thổ công, Diêm Vương; không gian kì ảo: cõi âm (Minh ti).",
      r"Sự việc kì ảo: Tử Văn bị bắt xuống âm phủ để xử kiện rồi sống lại, được làm phán sự.",
      r"Tác dụng: tạo sức hấp dẫn, li kì; làm nổi bật phẩm chất cương trực của Tử Văn.",
      r"Đồng thời gián tiếp phản ánh hiện thực: kẻ ác gian xảo, cái thiện phải đấu tranh mới giành được công lí.",
      r"Vậy yếu tố kì ảo vừa tạo nên màu sắc truyền kì vừa thể hiện niềm tin vào chính nghĩa của tác giả."])]),
  ]),
 U(r"Tiếng Việt: lỗi dùng từ, lỗi về trật tự từ và cách sửa", [
   r"<b>Lỗi dùng từ</b> thường gặp: (1) <b>lặp từ</b> không cần thiết; (2) <b>lẫn lộn từ gần âm</b> (“bàng quang” – “bàng quan”, “tham quan” – “thăm quan”); (3) dùng từ <b>không đúng nghĩa</b> (“điểm yếu” dùng thay “nhược điểm” trong văn cảnh trang trọng chưa phù hợp, “yếu điểm” nghĩa là điểm quan trọng); (4) dùng từ <b>sai phong cách</b>, sai kết hợp (“chứng kiến cảnh đẹp” thay vì “ngắm”).",
   r"<b>Lỗi về trật tự từ</b>: sắp xếp từ ngữ sai làm câu tối nghĩa hoặc sai nghĩa. Ví dụ “Bạn ấy đã đọc một cuốn sách về lịch sử của một nhà văn trẻ” (mơ hồ: “của một nhà văn trẻ” bổ nghĩa cho “sách” hay “lịch sử”?).",
   r"<b>Cách sửa</b>: thay từ đúng nghĩa, phù hợp phong cách; bỏ từ thừa; đổi vị trí các thành phần để ý rõ ràng (“Bạn ấy đã đọc một cuốn sách của một nhà văn trẻ viết về lịch sử”).",
   r"Lưu ý: trong văn chương, lặp từ hay đảo trật tự từ có thể là <b>biện pháp tu từ</b> (điệp từ, đảo ngữ) có dụng ý nghệ thuật — không phải lỗi.",
  ], tb([["Câu có lỗi", "Lỗi", "Sửa"], ["Lời nói rất truyền cảm", "nghĩa từ", "giọng nói"], ["Họ rất bàng quang", "gần âm", "bàng quan"], ["Nó là yếu điểm của em", "nghĩa từ", "điểm yếu"]], [150, 80, 90], "Một số lỗi dùng từ và cách sửa"),
  [(r"Phát hiện và sửa lỗi dùng từ", r"Đọc kĩ, tìm từ dùng chưa đúng (nghĩa, âm, kết hợp, phong cách, lặp) → gọi tên lỗi → thay từ thích hợp → đọc lại cả câu.",
    [(r"Sửa lỗi: “Chúng ta cần phải khắc phục những yếu điểm để tiến bộ.”", [
      r"“Yếu điểm” là điểm quan trọng, cốt yếu — không phải điểm yếu.",
      r"Lỗi dùng từ sai nghĩa (nhầm từ Hán Việt gần nghĩa/gần âm).",
      r"Sửa: “Chúng ta cần khắc phục những điểm yếu (nhược điểm) để tiến bộ.” Đồng thời bỏ “phải” cho gọn vì “cần” đã đủ nghĩa.",
      r"Vậy thay “yếu điểm” bằng “điểm yếu/nhược điểm”."])]),
   (r"Phát hiện và sửa lỗi trật tự từ", r"Xác định thành phần bị đặt sai vị trí làm câu mơ hồ → đưa định ngữ, trạng ngữ về sát từ mà nó bổ nghĩa.",
    [(r"Sửa câu: “Em đã gặp một người bạn cũ trên đường đi học mặc áo xanh.”", [
      r"Cụm “mặc áo xanh” đặt cuối câu nên dễ hiểu là “đường đi học mặc áo xanh” — vô lí, mơ hồ.",
      r"Cụm này bổ nghĩa cho “người bạn cũ” nên cần đặt ngay sau cụm danh từ đó.",
      r"Sửa: “Trên đường đi học, em đã gặp một người bạn cũ mặc áo xanh.”",
      r"Vậy chuyển định ngữ về sát danh từ được bổ nghĩa, đưa trạng ngữ lên đầu câu."])]),
  ]),
 U(r"Viết: nghị luận phân tích, đánh giá một tác phẩm truyện", [
   r"Yêu cầu: nêu được <b>chủ đề</b>; phân tích, đánh giá được <b>những nét đặc sắc về nghệ thuật</b> (cốt truyện, nhân vật, người kể chuyện, chi tiết, ngôn ngữ…); có luận điểm rõ, lí lẽ xác đáng, bằng chứng lấy từ tác phẩm.",
   r"Bố cục: <b>Mở bài</b> giới thiệu tác giả, tác phẩm, nêu khái quát ý kiến; <b>Thân bài</b> phân tích chủ đề → phân tích nét đặc sắc nghệ thuật → đánh giá vai trò của nghệ thuật trong việc thể hiện chủ đề; <b>Kết bài</b> khẳng định giá trị, sức hấp dẫn của tác phẩm.",
   r"Nói và nghe: khi giới thiệu, đánh giá một truyện cần tóm tắt ngắn, nêu nhận xét có căn cứ, dùng ngôn ngữ cơ thể phù hợp; người nghe ghi chép ý chính, đặt câu hỏi, góp ý tôn trọng.",
   r"Lỗi hay gặp: kể lại truyện quá dài thay cho phân tích; tách rời nội dung và nghệ thuật; nhận xét chung chung, thiếu dẫn chứng.",
  ], bx([("Mở bài", "tác giả, tác phẩm"), ("Thân bài", "chủ đề + nghệ thuật"), ("Kết bài", "đánh giá chung")], "Bố cục bài nghị luận về tác phẩm truyện", w=106),
  [(r"Lập dàn ý bài phân tích một truyện", r"Đọc kĩ tác phẩm → xác định chủ đề → chọn 2–3 nét nghệ thuật nổi bật → sắp xếp luận điểm, chọn dẫn chứng → viết dàn ý ba phần.",
    [(r"Lập dàn ý: Phân tích, đánh giá truyện <i>Tản Viên từ Phán sự lục</i>.", [
      r"#Mở bài",
      r"Giới thiệu Nguyễn Dữ, <i>Truyền kì mạn lục</i>; nêu ý kiến: truyện ca ngợi người cương trực, khẳng định chính nghĩa thắng gian tà.",
      r"#Thân bài",
      r"Chủ đề: đề cao tinh thần dám đấu tranh chống cái ác của Ngô Tử Văn; niềm tin vào công lí.",
      r"Nghệ thuật 1: kết hợp yếu tố kì ảo (cõi âm, hồn ma, xử kiện) với hiện thực (tham nhũng, gian dối).",
      r"Nghệ thuật 2: cốt truyện giàu kịch tính, cao trào ở cảnh đối chất dưới Minh ti; nhân vật khắc họa qua hành động, lời nói.",
      r"Đánh giá: nghệ thuật truyền kì giúp chủ đề trở nên hấp dẫn, sâu sắc.",
      r"#Kết bài",
      r"Khẳng định giá trị của truyện và bài học về lẽ sống ngay thẳng.",
      r"Vậy dàn ý gồm ba phần, thân bài kết hợp phân tích chủ đề và nét đặc sắc nghệ thuật."])]),
  ]),
 ]),
CH(r"Bài 2. Vẻ đẹp của thơ ca", [
  r"Đọc: thơ Đường luật <i>Thu hứng</i> (Đỗ Phủ), thơ mới <i>Mùa xuân chín</i> (Hàn Mặc Tử), văn bản nghị luận văn học về thơ (<i>Bản hoà âm ngôn từ trong “Tiếng thu” của Lưu Trọng Lư</i>).",
  r"Kiến thức: yếu tố thơ — vần, nhịp, hình ảnh, nhân vật trữ tình, chủ thể trữ tình, thi luật.",
  r"Viết: <b>nghị luận phân tích, đánh giá một tác phẩm thơ</b>; Nói và nghe: giới thiệu, đánh giá một tác phẩm thơ.",
 ], [
 U(r"Thơ Đường luật: Thu hứng (Đỗ Phủ)", [
   r"<b>Thơ thất ngôn bát cú Đường luật</b>: 8 câu, mỗi câu 7 chữ; gieo vần bằng ở cuối các câu 1, 2, 4, 6, 8 (độc vận); luật bằng trắc chặt chẽ (“nhất tam ngũ bất luận, nhị tứ lục phân minh”); hai câu thực (3–4) và hai câu luận (5–6) phải <b>đối</b>.",
   r"Bố cục thường gặp: <b>đề</b> (câu 1–2), <b>thực</b> (3–4), <b>luận</b> (5–6), <b>kết</b> (7–8); hoặc chia hai phần: bốn câu đầu tả cảnh, bốn câu sau tả tình.",
   r"<i>Thu hứng</i> (Cảm xúc mùa thu) là bài thứ nhất trong chùm tám bài Đỗ Phủ (712–770) viết năm 766 ở Quỳ Châu khi phiêu bạt xa quê. Bốn câu đầu: cảnh thu hiu hắt — sương móc làm tiêu điều rừng phong, núi Vu, kẽm Vu hơi thu hiu hắt, sóng vọt lưng trời, mây sa giáp đất.",
   r"Bốn câu sau: tình thu — khóm cúc nở hoa lần nữa gợi giọt lệ ngày trước, con thuyền lẻ loi buộc chặt mối nhớ nhà, tiếng chày đập áo rét dồn dập ở thành Bạch Đế lúc chiều tối. Bài thơ thể hiện nỗi buồn thời thế, nỗi nhớ quê da diết, tấm lòng yêu nước thương đời.",
   r"Nghệ thuật: tả cảnh ngụ tình, bút pháp chấm phá, hình ảnh ước lệ; đối chỉnh; không gian mở rộng – thu hẹp tạo nên nỗi cô đơn; âm thanh tiếng chày ở kết bài “lấy động tả tĩnh”.",
  ], S(360, 120, R(20, 14, 150, 92, "s f1", 8), T(95, 36, "Câu 1–4", "t b"), T(95, 58, "CẢNH THU", "t a"), T(95, 80, "hiu hắt, dữ dội", "t sm"), T(95, 96, "rừng phong, sóng, mây", "t sm"),
       Ar(172, 60, 188, 60), R(190, 14, 150, 92, "s f2", 8), T(265, 36, "Câu 5–8", "t b"), T(265, 58, "TÌNH THU", "t a"), T(265, 80, "nhớ quê, buồn thời thế", "t sm"), T(265, 96, "khóm cúc, con thuyền", "t sm"), cap="Bố cục hai phần của Thu hứng: cảnh – tình"),
  [(r"Nhận diện thi luật thơ thất ngôn bát cú", r"Đếm số câu, số chữ → tìm vần (chữ cuối câu 1, 2, 4, 6, 8) → chỉ ra các cặp câu đối → xác định bố cục.",
    [(r"Chỉ ra đặc điểm thi luật của bài <i>Thu hứng</i> (bản dịch nghĩa / nguyên tác).", [
      r"Nguyên tác 8 câu, mỗi câu 7 chữ ⇒ thất ngôn bát cú Đường luật.",
      r"Vần bằng gieo ở cuối các câu 1, 2, 4, 6, 8 (trong nguyên tác: lâm, sâm, âm, tâm, châm — vần “âm”).",
      r"Đối: câu 3 – 4 (sóng vọt lưng trời / mây sa giáp đất), câu 5 – 6 (khóm cúc – giọt lệ / con thuyền – lòng nhớ nhà).",
      r"Bố cục: bốn câu đầu tả cảnh, bốn câu cuối tả tình.",
      r"Vậy bài thơ tuân thủ chặt chẽ thi luật Đường: 8 câu × 7 chữ, độc vận, đối ở thực và luận."])]),
   (r"Phân tích mối quan hệ cảnh – tình", r"Chỉ ra hình ảnh cảnh vật → đặc điểm (màu sắc, âm thanh, không gian) → tâm trạng ẩn sau → kết luận về bút pháp tả cảnh ngụ tình.",
    [(r"Cảnh thu trong bốn câu đầu <i>Thu hứng</i> gửi gắm tâm trạng gì?", [
      r"Cảnh: rừng phong tiêu điều, hơi thu hiu hắt, sóng vọt lên trời, mây sa xuống đất.",
      r"Đặc điểm: cảnh vừa buồn, lạnh, vừa dữ dội, đảo lộn trời đất.",
      r"Tâm trạng: nỗi buồn, cô đơn và lo âu trước thời cuộc loạn lạc (sau loạn An Lộc Sơn), lòng người cũng bất an như cảnh.",
      r"Vậy cảnh thu là “tâm cảnh”: buồn và dữ dội như chính nỗi lòng ưu thời mẫn thế của nhà thơ."])]),
  ]),
 U(r"Thơ hiện đại: Mùa xuân chín (Hàn Mặc Tử)", [
   r"Hàn Mặc Tử (1912–1940), một trong những nhà thơ tiêu biểu của phong trào Thơ mới, có hồn thơ mãnh liệt, kì lạ, kết hợp lãng mạn với tượng trưng, siêu thực. <i>Mùa xuân chín</i> in trong tập <i>Đau thương</i> (Thơ Điên).",
   r"Bức tranh xuân: nắng vàng, “làn khói mỏng”, sóng cỏ xanh tươi gợn tới trời; con người — các cô thôn nữ hát trên đồi, tiếng ca vắt vẻo; mùa xuân căng tràn sức sống như trái chín.",
   r"Nhan đề “Mùa xuân chín”: xuân ở độ viên mãn, đẹp nhất, nhưng “chín” cũng gợi sự sắp qua — vì thế xen niềm say mê là nỗi bâng khuâng, tiếc nuối. Khổ cuối là nỗi nhớ một hình bóng quê (“chị ấy”) và câu hỏi ngơ ngẩn, xót xa.",
   r"<b>Nhân vật trữ tình</b> (cái tôi trữ tình) là người trực tiếp bộc lộ cảm xúc trong bài thơ; <b>hình ảnh thơ</b> là các sự vật, cảm giác được tái hiện bằng ngôn từ; <b>nhịp thơ</b> thất ngôn thường 4/3 hoặc 3/4. Mùa xuân chín dùng thể thơ bảy chữ, giọng điệu say sưa rồi bâng khuâng.",
  ], S(360, 110, Ar(20, 60, 340, 60, "s g"), D(60, 60), D(180, 60), D(300, 60), T(60, 44, "Khổ 1–2", "t b"), T(60, 84, "cảnh xuân tươi", "t sm"),
       T(180, 44, "Khổ 3", "t b"), T(180, 84, "tiếng hát, con người", "t sm"), T(300, 44, "Khổ 4", "t b"), T(300, 84, "nỗi nhớ, bâng khuâng", "t sm"), cap="Mạch cảm xúc: say mê → bâng khuâng, tiếc nuối"),
  [(r"Phân tích mạch cảm xúc của bài thơ", r"Chia bài thơ theo các khổ → nêu hình ảnh, cảm xúc từng phần → chỉ ra sự vận động của cảm xúc → khái quát chủ đề.",
    [(r"Trình bày mạch cảm xúc của bài <i>Mùa xuân chín</i>.", [
      r"Khổ 1–2: say sưa trước cảnh xuân đầy sắc màu, ánh nắng, cỏ xanh tới trời.",
      r"Khổ 3: tiếng hát của con người hòa với mùa xuân, gợi sức sống và chút xa vắng.",
      r"Khổ 4: chuyển sang nỗi nhớ “chị ấy” nơi quê nhà, câu hỏi ngập ngừng về người xưa.",
      r"Cảm xúc vận động: từ say mê, rạo rực → bâng khuâng, tiếc nuối, khao khát giao cảm.",
      r"Vậy bài thơ thể hiện tình yêu thiên nhiên, cuộc sống tha thiết và nỗi buồn của một hồn thơ khát khao giao cảm với đời."])]),
  ]),
 U(r"Nghị luận văn học về thơ: Bản hoà âm ngôn từ trong “Tiếng thu”", [
   r"Văn bản nghị luận văn học phân tích bài thơ <i>Tiếng thu</i> của Lưu Trọng Lư, chỉ ra cách nhà thơ tạo nên một “bản hoà âm” bằng ngôn từ: các thanh bằng, vần, nhịp, điệp cấu trúc câu hỏi “Em không nghe…?” tạo âm hưởng xao xuyến, mơ hồ.",
   r"Cấu trúc văn bản nghị luận văn học: <b>luận đề</b> (vấn đề bàn luận), các <b>luận điểm</b> triển khai, <b>lí lẽ</b> và <b>bằng chứng</b> (trích thơ, phân tích ngôn từ cụ thể). Cách đọc: tìm luận đề → chia luận điểm → xem bằng chứng có thuyết phục không.",
   r"Bài học: muốn phân tích thơ cần chú ý cả <b>hình thức ngôn từ</b> (âm thanh, vần, nhịp, từ láy, cấu trúc câu) chứ không chỉ nội dung; nhận xét phải gắn với chữ nghĩa cụ thể trong bài.",
  ], S(360, 130, R(120, 10, 120, 28, "s f1", 8), T(180, 29, "Luận đề", "t b"), L(180, 38, 70, 58, "s"), L(180, 38, 180, 58, "s"), L(180, 38, 290, 58, "s"),
       R(20, 58, 100, 28, "s", 6), T(70, 77, "Luận điểm 1", "t sm"), R(130, 58, 100, 28, "s", 6), T(180, 77, "Luận điểm 2", "t sm"), R(240, 58, 100, 28, "s", 6), T(290, 77, "Luận điểm 3", "t sm"),
       R(20, 96, 320, 26, "s f2", 6), T(180, 114, "Lí lẽ + bằng chứng (trích thơ, phân tích từ ngữ)", "t sm"), cap="Cấu trúc văn bản nghị luận văn học"),
  [(r"Xác định luận đề, luận điểm của văn bản nghị luận văn học", r"Đọc nhan đề, mở đầu để tìm luận đề → đọc từng đoạn, rút ý chính làm luận điểm → chỉ ra bằng chứng đi kèm.",
    [(r"Một văn bản phân tích <i>Tiếng thu</i> có các đoạn: (1) âm hưởng của câu hỏi tu từ lặp lại; (2) hệ thống thanh bằng tạo cảm giác êm, mơ; (3) hình ảnh con nai vàng ngơ ngác. Xác định luận đề và luận điểm.", [
      r"Luận đề: vẻ đẹp nhạc điệu, sự hoà âm của ngôn từ trong <i>Tiếng thu</i>.",
      r"Luận điểm 1: cấu trúc câu hỏi “Em không nghe…?” lặp lại tạo nhịp điệu xao xuyến.",
      r"Luận điểm 2: dày đặc thanh bằng tạo âm hưởng nhẹ, mơ hồ như tiếng thu.",
      r"Luận điểm 3: hình ảnh nai vàng ngơ ngác góp phần hoàn chỉnh “bản hoà âm”.",
      r"Vậy luận đề là nhạc tính của bài thơ, được triển khai bằng ba luận điểm về câu, thanh điệu và hình ảnh."])]),
  ]),
 U(r"Viết: nghị luận phân tích, đánh giá một tác phẩm thơ", [
   r"Yêu cầu: giới thiệu bài thơ; phân tích được <b>nội dung chủ đề</b> (cảm xúc, tư tưởng) và <b>nét đặc sắc nghệ thuật</b> (thể thơ, vần, nhịp, hình ảnh, biện pháp tu từ, giọng điệu); đánh giá được giá trị của bài thơ.",
   r"Cách triển khai: có thể phân tích theo <b>mạch cảm xúc</b> (từng khổ/phần) hoặc theo <b>vấn đề</b> (nội dung → nghệ thuật). Mỗi luận điểm cần trích dẫn câu thơ ngắn và phân tích từ ngữ cụ thể.",
   r"Nói và nghe: giới thiệu, đánh giá một bài thơ — đọc diễn cảm vài câu tiêu biểu, nêu cảm nhận và đánh giá có căn cứ, tương tác với người nghe.",
  ], bx([("Đọc kĩ", "cảm xúc, hình ảnh"), ("Lập dàn ý", "luận điểm"), ("Viết, sửa", "dẫn chứng thơ")], "Quy trình viết bài phân tích thơ", w=104),
  [(r"Lập dàn ý bài phân tích thơ", r"Mở bài: giới thiệu tác giả, bài thơ, ấn tượng chung. Thân bài: phân tích theo mạch cảm xúc hoặc theo luận điểm nội dung – nghệ thuật. Kết bài: đánh giá giá trị.",
    [(r"Lập dàn ý: Phân tích bài thơ <i>Mùa xuân chín</i> của Hàn Mặc Tử.", [
      r"#Mở bài",
      r"Giới thiệu Hàn Mặc Tử – nhà thơ tài hoa của phong trào Thơ mới; <i>Mùa xuân chín</i> là bức tranh xuân tươi sáng nhuốm nỗi bâng khuâng.",
      r"#Thân bài",
      r"Luận điểm 1: cảnh xuân rực rỡ, căng đầy sức sống (nắng, khói mỏng, sóng cỏ tới trời) — phân tích từ ngữ, hình ảnh.",
      r"Luận điểm 2: con người trong mùa xuân — tiếng hát thôn nữ, sắc xuân lan tỏa vào lòng người.",
      r"Luận điểm 3: nỗi nhớ, tiếc nuối ở khổ cuối — câu hỏi tu từ, giọng thơ chùng xuống.",
      r"Nghệ thuật: thơ bảy chữ, hình ảnh mới lạ, từ láy, câu hỏi tu từ.",
      r"#Kết bài",
      r"Đánh giá: bài thơ thể hiện tình yêu đời tha thiết của một hồn thơ đau thương.",
      r"Vậy dàn ý đi theo mạch cảm xúc, có đánh giá nghệ thuật trong thân bài và kết bài."])]),
  ]),
 ]),
CH(r"Bài 3. Nghệ thuật thuyết phục trong văn nghị luận", [
  r"Đọc: <i>Hiền tài là nguyên khí của quốc gia</i> (Thân Nhân Trung), <i>Yêu và đồng cảm</i> (Phong Tử Khải), <i>Chữ bầu lên nhà thơ</i> (Lê Đạt).",
  r"Kiến thức: luận đề, luận điểm, lí lẽ, bằng chứng; mối quan hệ giữa chúng; cách lập luận thuyết phục.",
  r"Tiếng Việt: lỗi về mạch lạc, liên kết trong đoạn văn; Viết: <b>nghị luận về một vấn đề xã hội</b>; Nói và nghe: thuyết trình về một vấn đề xã hội.",
 ], [
 U(r"Văn nghị luận: Hiền tài là nguyên khí của quốc gia", [
   r"Văn bản trích bài kí đề danh tiến sĩ khoa Nhâm Tuất (1442), do <b>Thân Nhân Trung</b> soạn năm 1484 thời vua Lê Thánh Tông, khắc trên tấm bia đầu tiên ở Văn Miếu – Quốc Tử Giám (Hà Nội).",
   r"Luận đề: <b>hiền tài là nguyên khí của quốc gia</b> — “nguyên khí thịnh thì thế nước mạnh, rồi lên cao; nguyên khí suy thì thế nước yếu, rồi xuống thấp”. Từ đó các thánh đế minh vương đều chăm lo bồi dưỡng nhân tài.",
   r"Các luận điểm: (1) vai trò của hiền tài đối với đất nước; (2) nhà nước đã trọng đãi hiền tài (đề danh, ban tước, yến tiệc…) nhưng chưa đủ, nên cần khắc bia; (3) ý nghĩa của việc khắc bia: khuyến khích nhân tài, răn đe kẻ ác, làm cho người sau noi theo, giữ mạch nguyên khí lâu dài.",
   r"Nghệ thuật lập luận: chặt chẽ theo trình tự nêu luận đề → lí giải → kết luận; dùng hình ảnh so sánh (nguyên khí), lí lẽ kết hợp dẫn chứng thực tiễn; giọng văn trang trọng. Văn bản có ý nghĩa thời sự: coi trọng giáo dục, nhân tài là chiến lược quốc gia.",
  ], bx([("Hiền tài", "nguyên khí"), ("Trọng đãi", "đề danh, ban tước"), ("Khắc bia", "khuyến khích")], "Mạch lập luận của văn bản", w=104),
  [(r"Phân tích mối quan hệ luận đề – luận điểm – lí lẽ – bằng chứng", r"Vẽ sơ đồ: luận đề ở trên, các luận điểm ở dưới; dưới mỗi luận điểm ghi lí lẽ, bằng chứng; nhận xét tính chặt chẽ.",
    [(r"Chỉ ra luận điểm và lí lẽ chứng minh ý nghĩa của việc khắc bia tiến sĩ.", [
      r"Luận điểm: việc khắc bia đề danh có ý nghĩa to lớn và lâu dài.",
      r"Lí lẽ 1: khiến kẻ sĩ trông vào mà phấn chấn, hâm mộ, rèn luyện danh tiết.",
      r"Lí lẽ 2: ngăn ngừa điều ác, kẻ ác lấy đó làm răn, người thiện lấy đó làm gắng.",
      r"Lí lẽ 3: dẫn việc dĩ vãng, chỉ lối tương lai, góp phần làm vững mạch nước.",
      r"Vậy luận điểm được chứng minh bằng các lí lẽ chặt chẽ, hướng về lợi ích lâu dài của quốc gia."])]),
  ]),
 U(r"Văn nghị luận xã hội – nghệ thuật: Yêu và đồng cảm; Chữ bầu lên nhà thơ", [
   r"<i>Yêu và đồng cảm</i> (Phong Tử Khải, nhà văn, hoạ sĩ Trung Quốc): bàn về lòng đồng cảm — người nghệ sĩ và trẻ em có tấm lòng đồng cảm với vạn vật, nhìn thấy “sự sống” trong đồ vật, cây cỏ; đó là cội nguồn của cái đẹp và nghệ thuật. Lập luận bắt đầu từ câu chuyện đời thường (cậu bé giúp sắp xếp đồ đạc) rồi khái quát.",
   r"<i>Chữ bầu lên nhà thơ</i> (Lê Đạt, nhà thơ Việt Nam): bác bỏ quan niệm “nhà thơ do năng khiếu bẩm sinh, làm thơ bằng cảm hứng”; khẳng định nhà thơ phải lao động chữ nghĩa nhọc nhằn, “một nắng hai sương trên cánh đồng giấy”, và chính <b>chữ</b> mới “bầu” nên danh hiệu nhà thơ — không có danh hiệu suốt đời.",
   r"Cách thuyết phục: nêu quan niệm đối lập rồi bác bỏ; dùng lí lẽ sắc sảo, dẫn chứng từ các nhà văn nổi tiếng; ngôn ngữ giàu hình ảnh, cá tính. Người viết thể hiện rõ <b>quan điểm</b> và <b>thái độ</b> (tán thành, phản đối).",
   r"Phân biệt: <b>lí lẽ</b> là lời giải thích, lập luận để làm sáng tỏ luận điểm; <b>bằng chứng</b> là dẫn chứng cụ thể (sự kiện, số liệu, ý kiến, tác phẩm) chứng minh cho lí lẽ.",
  ], S(360, 120, R(14, 20, 150, 80, "s", 8), T(89, 42, "Quan niệm cũ", "t b"), T(89, 64, "thơ do bẩm sinh,", "t sm"), T(89, 80, "do cảm hứng", "t sm"),
       Ar(166, 60, 194, 60), T(180, 50, "bác bỏ", "t sm a"), R(196, 20, 150, 80, "s f1", 8), T(271, 42, "Quan niệm mới", "t b"), T(271, 64, "thơ là lao động", "t sm"), T(271, 80, "chữ nghĩa bền bỉ", "t sm"), cap="Lập luận bác bỏ trong Chữ bầu lên nhà thơ"),
  [(r"Nhận diện cách lập luận bác bỏ", r"Tìm ý kiến bị phản bác → các lí lẽ, bằng chứng tác giả dùng để bác bỏ → quan điểm mới được khẳng định → nhận xét sức thuyết phục.",
    [(r"Trong <i>Chữ bầu lên nhà thơ</i>, Lê Đạt bác bỏ quan niệm nào và bằng cách nào?", [
      r"Ý kiến bị bác bỏ: thơ chỉ là chuyện năng khiếu, cảm hứng; nhà thơ Việt Nam thường “chín sớm nên tàn lụi sớm”.",
      r"Cách bác bỏ: nêu dẫn chứng các nhà thơ lớn lao động bền bỉ suốt đời; dùng hình ảnh so sánh nhà thơ với người làm vườn chữ, “một nắng hai sương”.",
      r"Quan điểm khẳng định: nhà thơ phải lao động chữ, mỗi lần làm thơ là một lần ứng cử, chữ mới bầu lên nhà thơ.",
      r"Vậy tác giả dùng lập luận bác bỏ kết hợp lí lẽ, dẫn chứng và hình ảnh giàu sức gợi, tạo sức thuyết phục cao."])]),
  ]),
 U(r"Tiếng Việt: mạch lạc và liên kết trong văn bản", [
   r"<b>Mạch lạc</b>: các câu, đoạn cùng hướng về một chủ đề, sắp xếp theo trình tự hợp lí (thời gian, không gian, nhân quả, từ khái quát đến cụ thể…). <b>Liên kết</b>: các câu, đoạn được nối với nhau bằng phương tiện ngôn ngữ.",
   r"Phép liên kết: <b>lặp</b> (lặp từ ngữ), <b>thế</b> (dùng đại từ, từ đồng nghĩa thay thế), <b>nối</b> (quan hệ từ: vì vậy, tuy nhiên, ngoài ra…), <b>liên tưởng</b> (dùng từ cùng trường nghĩa).",
   r"Lỗi thường gặp: câu lạc chủ đề; trình tự ý lộn xộn; dùng sai từ nối (“tuy nhiên” nối hai ý cùng chiều); đại từ thay thế không rõ chỉ ai, cái gì.",
  ], tb([["Phép liên kết", "Ví dụ phương tiện"], ["Lặp", "lặp lại “hiền tài”"], ["Thế", "“ông”, “điều đó”"], ["Nối", "vì vậy, tuy nhiên"], ["Liên tưởng", "trường, lớp, thầy"]], [130, 180], "Các phép liên kết thường dùng"),
  [(r"Phát hiện và sửa lỗi mạch lạc, liên kết", r"Xác định chủ đề đoạn → loại câu lạc đề → kiểm tra quan hệ ý giữa các câu → chọn từ nối, đại từ thay thế đúng.",
    [(r"Sửa lỗi: “Đọc sách giúp mở rộng hiểu biết. Tuy nhiên, đọc sách còn bồi dưỡng tâm hồn. Bóng đá là môn thể thao vua.”", [
      r"Câu 1 và 2 cùng nói lợi ích của đọc sách (quan hệ bổ sung), nên dùng “tuy nhiên” (quan hệ tương phản) là sai.",
      r"Câu 3 nói về bóng đá — lạc chủ đề, phá vỡ mạch lạc.",
      r"Sửa: “Đọc sách giúp mở rộng hiểu biết. Không chỉ vậy, đọc sách còn bồi dưỡng tâm hồn.” và bỏ câu 3.",
      r"Vậy cần thay từ nối “tuy nhiên” bằng từ chỉ quan hệ bổ sung và bỏ câu lạc chủ đề."])]),
  ]),
 U(r"Viết và nói: nghị luận về một vấn đề xã hội", [
   r"Yêu cầu: nêu rõ <b>vấn đề xã hội</b> cần bàn; giải thích khái niệm; thể hiện <b>quan điểm</b> rõ ràng; luận điểm được sắp xếp hợp lí, lí lẽ chặt chẽ, bằng chứng tin cậy, tiêu biểu; xem xét <b>ý kiến trái chiều</b> (phản đề) để bài thuyết phục hơn; đề xuất giải pháp, bài học.",
   r"Dàn ý: <b>Mở bài</b> nêu vấn đề; <b>Thân bài</b> giải thích → thực trạng/biểu hiện → nguyên nhân → tác động (lợi, hại) → bàn luận mở rộng, phản biện → giải pháp; <b>Kết bài</b> khẳng định quan điểm, liên hệ bản thân.",
   r"Nói và nghe — thuyết trình về một vấn đề xã hội: chuẩn bị đề cương, dùng phương tiện hỗ trợ (hình ảnh, biểu đồ, slide), nói rõ ràng, giao tiếp bằng mắt, trả lời câu hỏi thẳng thắn, tôn trọng ý kiến khác.",
  ], bx([("Giải thích", "vấn đề là gì"), ("Bàn luận", "thực trạng, nguyên"), ("Giải pháp", "bài học")], "Các bước triển khai vấn đề xã hội", w=104),
  [(r"Lập dàn ý bài nghị luận xã hội", r"Đặt câu hỏi: là gì? biểu hiện? vì sao? tác động? ý kiến khác? làm gì? → mỗi câu trả lời thành một luận điểm, kèm bằng chứng.",
    [(r"Lập dàn ý: Trọng dụng nhân tài trong thời đại ngày nay.", [
      r"#Mở bài",
      r"Dẫn từ câu “Hiền tài là nguyên khí của quốc gia”; nêu vấn đề: trọng dụng nhân tài là yếu tố quyết định sự phát triển đất nước.",
      r"#Thân bài",
      r"Giải thích: nhân tài là người có tài năng và phẩm chất, có đóng góp lớn; trọng dụng là phát hiện, bồi dưỡng, sử dụng đúng chỗ, đãi ngộ xứng đáng.",
      r"Vai trò: nhân tài thúc đẩy khoa học, kinh tế, văn hoá; quốc gia phát triển đều coi trọng nhân lực chất lượng cao.",
      r"Thực trạng: còn hiện tượng “chảy máu chất xám”, sử dụng chưa đúng năng lực.",
      r"Phản đề: có ý kiến chỉ cần chú trọng số đông — cần kết hợp nâng cao dân trí với bồi dưỡng nhân tài.",
      r"Giải pháp: đầu tư giáo dục, môi trường làm việc tốt, chính sách đãi ngộ minh bạch.",
      r"#Kết bài",
      r"Khẳng định ý nghĩa; học sinh cần nỗ lực học tập, rèn luyện để trở thành người có ích.",
      r"Vậy dàn ý gồm giải thích – bàn luận – phản đề – giải pháp – liên hệ bản thân."])]),
  ]),
 ]),
CH(r"Bài 4. Sức sống của sử thi", [
  r"Đọc: <i>Héc-to từ biệt Ăng-đrô-mác</i> (trích <i>I-li-át</i>, Hô-me-rơ), <i>Đăm Săn đi bắt Nữ Thần Mặt Trời</i> (sử thi Ê-đê), <i>Ra-ma buộc tội</i> (trích <i>Ra-ma-ya-na</i>).",
  r"Đặc trưng sử thi: người anh hùng, cốt truyện, không gian, thời gian sử thi, lời kể và ngôn ngữ trang trọng.",
  r"Tiếng Việt: <b>biện pháp chêm xen, biện pháp liệt kê</b>; Viết: <b>bài luận về bản thân</b>; Nói và nghe: giới thiệu, đánh giá về một sử thi/nhân vật anh hùng.",
 ], [
 U(r"Đặc trưng của sử thi và người anh hùng sử thi", [
   r"<b>Sử thi</b> là tác phẩm tự sự dân gian có quy mô lớn, dùng văn vần hoặc văn xuôi (hoặc kết hợp), kể về những biến cố trọng đại, xây dựng hình tượng <b>người anh hùng</b> đại diện cho sức mạnh, khát vọng của cộng đồng.",
   r"Đặc điểm: <b>nhân vật</b> anh hùng có sức mạnh phi thường, phẩm chất cao đẹp; <b>không gian</b> rộng lớn, kì vĩ (trời, đất, núi rừng, chiến trường); <b>thời gian</b> quá khứ thời “tiền sử”/thời đại anh hùng; <b>lời kể</b> trang trọng, nhiều <b>so sánh phóng đại</b>, trùng điệp, ngôn ngữ giàu nhịp điệu; điểm nhìn của cộng đồng.",
   r"Ví dụ: sử thi Hy Lạp <i>I-li-át</i>, <i>Ô-đi-xê</i> (Hô-me-rơ); sử thi Ấn Độ <i>Ra-ma-ya-na</i>, <i>Ma-ha-bha-ra-ta</i>; sử thi Tây Nguyên <i>Đăm Săn</i> (Ê-đê), <i>Đẻ đất đẻ nước</i> (Mường).",
   r"Lưu ý: anh hùng sử thi là <b>con người</b> (dù có thể có quan hệ với thần linh), khác nhân vật thần thoại là thần; sử thi đề cao giá trị cộng đồng hơn số phận cá nhân.",
  ], tr("Sử thi", [("Anh hùng", "phi thường"), ("Không gian", "kì vĩ"), ("Thời gian", "quá khứ"), ("Lời kể", "trang trọng")], "Các yếu tố đặc trưng của sử thi", w=82),
  [(r"Nhận diện đặc trưng sử thi trong đoạn trích", r"Tìm nhân vật anh hùng và chi tiết miêu tả → không gian, thời gian → biện pháp so sánh, phóng đại, lặp → điểm nhìn cộng đồng.",
    [(r"Chỉ ra đặc trưng sử thi trong đoạn trích <i>Đăm Săn đi bắt Nữ Thần Mặt Trời</i>.", [
      r"Nhân vật: Đăm Săn là tù trưởng giàu mạnh, dũng mãnh, muốn bắt Nữ Thần Mặt Trời về làm vợ để chứng tỏ uy danh, mở rộng sự giàu mạnh.",
      r"Không gian: núi rừng, đường lên trời, rừng sáp đen — kì vĩ, huyền bí.",
      r"Lời kể: nhiều so sánh, phóng đại, đối đáp trang trọng, lặp lại theo lối hát kể.",
      r"Kết cục: Đăm Săn bị lún chết trong rừng sáp — bi kịch của khát vọng vượt quá giới hạn, nhưng vẫn là người anh hùng.",
      r"Vậy đoạn trích mang đủ đặc trưng sử thi: anh hùng phi thường, không gian kì vĩ, lời kể trang trọng giàu phóng đại."])]),
  ]),
 U(r"Đọc sử thi: Héc-to từ biệt Ăng-đrô-mác; Ra-ma buộc tội", [
   r"<i>Héc-to từ biệt Ăng-đrô-mác</i> (khúc ca VI, <i>I-li-át</i>): trước khi ra trận chống quân Hy Lạp, Héc-to – người anh hùng thành Tơ-roa – gặp vợ Ăng-đrô-mác và con trai ở cổng thành Xkê. Ăng-đrô-mác van xin chồng ở lại; Héc-to hiểu nguy cơ cái chết nhưng đặt <b>danh dự và trách nhiệm với cộng đồng</b> lên trên tình riêng.",
   r"Ý nghĩa: vẻ đẹp người anh hùng không chỉ ở sức mạnh mà ở <b>ý thức trách nhiệm</b>; tình cảm gia đình cảm động (chi tiết đứa con sợ chiếc mũ trụ, Héc-to cởi mũ ôm con) làm hình tượng thêm nhân văn.",
   r"<i>Ra-ma buộc tội</i> (<i>Ra-ma-ya-na</i>, tương truyền do Van-mi-ki): sau khi giết quỷ vương Ra-va-na cứu Xi-ta, Ra-ma lại nghi ngờ phẩm hạnh của vợ trước mặt mọi người. Xi-ta đau đớn, bước vào giàn lửa; thần Lửa A-nhi đưa nàng ra, chứng minh nàng trong sạch.",
   r"Ý nghĩa: Ra-ma hành động vì <b>danh dự</b> của người anh hùng và nhà vua theo quan niệm cộng đồng; Xi-ta tiêu biểu cho người phụ nữ thủy chung, giữ phẩm giá. Đoạn trích thể hiện xung đột giữa tình yêu cá nhân và bổn phận, danh dự.",
  ], S(360, 120, table(10, 10, [["", "Héc-to", "Ra-ma"], ["Xung đột", "tình nhà – bổn phận", "tình yêu – danh dự"], ["Lựa chọn", "ra trận", "buộc tội vợ"], ["Phẩm chất", "trách nhiệm", "danh dự, công lí"]], [80, 135, 125], 24), cap="So sánh hai người anh hùng sử thi"),
  [(r"Phân tích lựa chọn của người anh hùng sử thi", r"Nêu hoàn cảnh xung đột → lựa chọn của nhân vật → lí do (quan niệm cộng đồng) → đánh giá phẩm chất, ý nghĩa.",
    [(r"Vì sao Héc-to vẫn quyết ra trận dù biết Tơ-roa có thể thất thủ?", [
      r"Hoàn cảnh: Tơ-roa bị bao vây; vợ con cầu xin chàng ở lại.",
      r"Lí do: Héc-to thấy hổ thẹn với dân thành nếu lẩn tránh chiến trận; chàng đã quen chiến đấu ở hàng đầu để giành vinh quang cho cha và bản thân.",
      r"Ý thức: chàng đặt trách nhiệm với cộng đồng, danh dự người chiến binh lên trên hạnh phúc riêng, dù đau đớn nghĩ đến số phận vợ con.",
      r"Vậy lựa chọn của Héc-to thể hiện lí tưởng anh hùng sử thi: trách nhiệm và danh dự cao hơn tình riêng, nhưng vẫn rất giàu tình người."])]),
  ]),
 U(r"Tiếng Việt: biện pháp chêm xen và liệt kê", [
   r"<b>Chêm xen</b> là chêm vào câu một cụm từ (thường đặt giữa hai dấu phẩy, dấu gạch ngang hoặc ngoặc đơn) để bổ sung thông tin, thể hiện thái độ, cảm xúc hoặc giải thích. Ví dụ: “Héc-to — người anh hùng của thành Tơ-roa — ra trận.”",
   r"<b>Liệt kê</b> là sắp xếp nối tiếp nhiều từ, cụm từ cùng loại để diễn tả đầy đủ, sâu sắc các khía cạnh của sự vật, sự việc, tình cảm. Phân loại: liệt kê theo cặp / không theo cặp; liệt kê tăng tiến / không tăng tiến.",
   r"Tác dụng: chêm xen giúp bổ sung, nhấn mạnh, bộc lộ cảm xúc mà không phá vỡ mạch câu; liệt kê tạo ấn tượng về sự phong phú, dồn dập, tăng sức biểu cảm (rất hay gặp trong sử thi khi tả giàu có, sức mạnh).",
  ], S(360, 110, R(14, 16, 160, 80, "s f1", 8), T(94, 38, "Chêm xen", "t b"), T(94, 60, "— … — / ( … )", "t a"), T(94, 82, "bổ sung, bộc lộ", "t sm"),
       R(186, 16, 160, 80, "s f2", 8), T(266, 38, "Liệt kê", "t b"), T(266, 60, "A, B, C, D…", "t a"), T(266, 82, "đầy đủ, dồn dập", "t sm"), cap="Hai biện pháp tu từ cú pháp"),
  [(r"Xác định và nêu tác dụng của chêm xen, liệt kê", r"Tìm bộ phận chêm (giữa dấu phẩy, gạch ngang, ngoặc) hoặc chuỗi từ cùng loại → gọi tên → nêu tác dụng về nội dung và biểu cảm.",
    [(r"Chỉ ra biện pháp tu từ: “Nhà Đăm Săn có chiêng, có ché, có voi, có trâu, đông đúc tôi tớ — một tù trưởng giàu mạnh nhất vùng.”", [
      r"“có chiêng, có ché, có voi, có trâu, đông đúc tôi tớ” ⇒ liệt kê (theo kiểu lặp “có”).",
      r"“— một tù trưởng giàu mạnh nhất vùng” ⇒ thành phần chêm xen (sau dấu gạch ngang) bổ sung, đánh giá.",
      r"Tác dụng liệt kê: diễn tả đầy đủ sự giàu có, uy thế của Đăm Săn; nhịp dồn dập kiểu sử thi.",
      r"Tác dụng chêm xen: nhấn mạnh tầm vóc của nhân vật, bộc lộ thái độ ngưỡng mộ.",
      r"Vậy câu dùng liệt kê và chêm xen để ca ngợi sự giàu mạnh của người anh hùng."])]),
  ]),
 U(r"Viết: bài luận về bản thân", [
   r"<b>Bài luận về bản thân</b> là kiểu văn bản trình bày, lí giải về những phẩm chất, sở thích, ước mơ, trải nghiệm… của chính mình nhằm thuyết phục người đọc (thường dùng khi xin học bổng, ứng tuyển, giới thiệu bản thân).",
   r"Yêu cầu: chọn một vài <b>điểm nổi bật</b> (không kể lể mọi thứ); có <b>ý kiến</b> rõ về bản thân và lí lẽ, bằng chứng từ trải nghiệm có thật; trung thực, khiêm tốn mà tự tin; liên hệ với mục tiêu tương lai.",
   r"Bố cục: <b>Mở bài</b> giới thiệu khái quát điều muốn nói về mình; <b>Thân bài</b> 2–3 luận điểm (phẩm chất/năng lực), mỗi luận điểm có câu chuyện minh hoạ; <b>Kết bài</b> mục tiêu, định hướng, thông điệp.",
  ], bx([("Tự nhận thức", "điểm mạnh, yếu"), ("Trải nghiệm", "bằng chứng"), ("Định hướng", "mục tiêu")], "Ba trụ cột của bài luận về bản thân", w=104),
  [(r"Lập dàn ý bài luận về bản thân", r"Liệt kê phẩm chất nổi bật → chọn 2–3 điểm → tìm trải nghiệm chứng minh → nối với ước mơ, mục tiêu.",
    [(r"Lập dàn ý bài luận: “Điều làm nên con người tôi”.", [
      r"#Mở bài",
      r"Giới thiệu: tôi là người kiên trì và thích khám phá; hai điều đó được hình thành qua những trải nghiệm cụ thể.",
      r"#Thân bài",
      r"Luận điểm 1 – kiên trì: câu chuyện tập bơi nhiều tháng mới vượt qua nỗi sợ nước; bài học về sự bền bỉ.",
      r"Luận điểm 2 – thích khám phá: tham gia câu lạc bộ khoa học, tự làm mô hình lọc nước; điều học được.",
      r"Tự nhìn nhận điểm cần khắc phục: đôi khi cầu toàn, chậm tiến độ — cách điều chỉnh.",
      r"#Kết bài",
      r"Mục tiêu: theo học ngành môi trường, dùng sự kiên trì và ham khám phá để đóng góp cho cộng đồng.",
      r"Vậy dàn ý tập trung vào hai phẩm chất nổi bật, có trải nghiệm làm bằng chứng và hướng tới tương lai."])]),
  ]),
 ]),
CH(r"Bài 5. Tích trò sân khấu dân gian (chèo, tuồng)", [
  r"Đọc: chèo <i>Xúy Vân giả dại</i> (trích vở <i>Kim Nham</i>); tuồng hài <i>Huyện đường</i>, <i>Mắc mưu Thị Hến</i> (trích vở <i>Nghêu, Sò, Ốc, Hến</i>).",
  r"Kiến thức: tích trò, nhân vật, lời thoại, lời hát, động tác, vai trò của khán giả trong sân khấu dân gian.",
  r"Tiếng Việt: <b>trích dẫn, cước chú</b>; Viết: <b>báo cáo nghiên cứu về một vấn đề</b>; Nói và nghe: trình bày kết quả nghiên cứu.",
 ], [
 U(r"Chèo: Xúy Vân giả dại", [
   r"<b>Chèo</b> là loại hình sân khấu dân gian tổng hợp (hát, múa, nói, trò diễn) phát triển mạnh ở đồng bằng Bắc Bộ. <b>Tích trò</b> là cốt truyện của vở diễn, thường lấy từ truyện dân gian, truyện Nôm. Nhân vật chèo mang tính <b>ước lệ, ít thay đổi</b> theo các “vai”: thư sinh, nữ chín, nữ lệch, hề…",
   r"Đặc trưng: lời hát (làn điệu như sa mạc, con gà rừng…), lời nói (nói lối, nói thường), động tác múa và trò diễn; khán giả tham gia (hò reo, đế); không gian sân đình, sân khấu chiếu chèo.",
   r"<i>Xúy Vân giả dại</i>: Xúy Vân, vợ Kim Nham (chồng đi học xa), bị Trần Phương dụ dỗ, đã giả điên để thoát khỏi gia đình chồng. Trong cảnh giả dại, nàng vừa hát vừa múa, lời lẽ lúc tỉnh lúc dại, thổ lộ khát vọng hạnh phúc bị dồn nén và nỗi đau khổ, bế tắc của mình.",
   r"Ý nghĩa: vừa phê phán sự lầm lạc của Xúy Vân, vừa cảm thông với khát vọng tình yêu, hạnh phúc của người phụ nữ trong xã hội phong kiến. Nhân vật thuộc vai <b>nữ lệch</b>, thể hiện tài nghệ diễn xuất đặc sắc.",
  ], tr("Chèo", [("Hát", "làn điệu"), ("Múa", "động tác"), ("Nói", "nói lối"), ("Trò", "diễn, đế")], "Nghệ thuật tổng hợp của chèo", w=80),
  [(r"Phân tích tâm trạng nhân vật chèo qua lời hát", r"Tách các đoạn hát/nói → chỉ ra hình ảnh, so sánh, đối lập → nêu tâm trạng (tỉnh – dại) → đánh giá thái độ tác giả dân gian.",
    [(r"Qua lời hát giả dại, Xúy Vân bộc lộ tâm trạng gì?", [
      r"Lời hát lúc dại: những câu ngược đời, ví von kì quặc ⇒ vẻ điên loạn bề ngoài để lừa mọi người.",
      r"Lời hát lúc tỉnh: tự ví mình như người “chờ” đợi, lỡ làng; than thân vì duyên phận không như ý.",
      r"Tâm trạng: khát khao tình yêu, hạnh phúc lứa đôi; đồng thời đau khổ, bế tắc, mâu thuẫn giữa ước muốn và thực tại.",
      r"Vậy cảnh giả dại cho thấy bi kịch nội tâm của Xúy Vân; dân gian vừa phê phán vừa thương cảm nhân vật."])]),
  ]),
 U(r"Tuồng hài: Huyện đường, Mắc mưu Thị Hến", [
   r"<b>Tuồng</b> (hát bội, hát bộ) là sân khấu truyền thống, phổ biến ở miền Trung và Nam. Có <b>tuồng thầy</b> (tuồng cung đình, đề tài trung quân, anh hùng) và <b>tuồng đồ</b> (tuồng hài, đề tài đời thường, châm biếm).",
   r"<i>Nghêu, Sò, Ốc, Hến</i> là vở tuồng đồ nổi tiếng. Các nhân vật mang tên con vật (Nghêu, Sò, Ốc, Hến, Trùng Trục…) gợi tính cách. <i>Huyện đường</i>: cảnh xử kiện, quan huyện (Huyện Trìa) và các chức sắc lộ rõ sự tham lam, háo sắc, xử án tùy tiện.",
   r"<i>Mắc mưu Thị Hến</i>: Thị Hến – người phụ nữ goá chồng, thông minh, đáo để – dùng mưu khiến thầy Nghêu (thầy đồ giả đạo đức), Đề Hầu và Huyện Trìa lần lượt đến tán tỉnh, phải trốn chui trốn nhủi và tự phơi bày bộ mặt xấu xa.",
   r"Nghệ thuật: tiếng cười trào phúng qua mâu thuẫn giữa vẻ ngoài đạo mạo và bản chất bỉ ổi; tình huống trùng lặp, gây cười; ngôn ngữ dân dã, đối đáp nhanh. Ý nghĩa: phê phán quan lại, kẻ có chức quyền tha hoá; đề cao trí tuệ người dân.",
  ], S(360, 120, C(180, 60, 34, "s f1"), T(180, 56, "Thị Hến", "t b"), T(180, 72, "mưu trí", "t sm"),
       R(14, 14, 100, 34, "s", 6), T(64, 36, "Thầy Nghêu", "t b"), R(14, 72, 100, 34, "s", 6), T(64, 94, "Đề Hầu", "t b"), R(246, 42, 100, 34, "s", 6), T(296, 64, "Huyện Trìa", "t b"),
       Ar(114, 34, 148, 46), Ar(114, 86, 148, 72), Ar(246, 60, 216, 60), cap="Ba kẻ có chức quyền lần lượt mắc mưu Thị Hến"),
  [(r"Phân tích tiếng cười trong tuồng hài", r"Xác định đối tượng bị cười → mâu thuẫn tạo tiếng cười (lời nói – việc làm, địa vị – hành vi) → thủ pháp (tình huống, lời thoại) → ý nghĩa phê phán.",
    [(r"Tiếng cười trong <i>Mắc mưu Thị Hến</i> nhằm vào ai và được tạo ra như thế nào?", [
      r"Đối tượng: thầy Nghêu, Đề Hầu, Huyện Trìa — những kẻ có địa vị, chức quyền.",
      r"Mâu thuẫn: ngoài miệng nói đạo đức, phép nước; thực chất háo sắc, ăn hối lộ.",
      r"Thủ pháp: tình huống lặp lại (từng người đến rồi phải trốn khi người sau tới), lời thoại hai nghĩa, hành động lố bịch.",
      r"Kết quả: những kẻ tự cho mình là bề trên bị lật mặt, bị một người phụ nữ bình dân chi phối.",
      r"Vậy tiếng cười vừa giải trí vừa phê phán sâu sắc tầng lớp quan lại, chức sắc tha hoá."])]),
  ]),
 U(r"Viết và nói: báo cáo nghiên cứu; trích dẫn, cước chú", [
   r"<b>Báo cáo nghiên cứu</b> trình bày kết quả tìm hiểu về một vấn đề (ví dụ một loại hình sân khấu, một phong tục). Cấu trúc: <b>tên đề tài</b>; <b>đặt vấn đề</b> (lí do, mục đích, câu hỏi nghiên cứu); <b>phương pháp</b> (khảo sát, phỏng vấn, đọc tài liệu); <b>kết quả</b> (có số liệu, hình ảnh, bảng biểu); <b>kết luận</b>; <b>tài liệu tham khảo</b>.",
   r"<b>Trích dẫn</b>: đưa nguyên văn lời người khác vào văn bản, đặt trong ngoặc kép và ghi rõ nguồn (tác giả, năm, tài liệu, trang) — hoặc diễn đạt lại ý (trích gián tiếp) vẫn phải ghi nguồn. Mục đích: tăng độ tin cậy, tôn trọng bản quyền, tránh đạo văn.",
   r"<b>Cước chú</b> (chú thích chân trang): ghi chú giải thích thuật ngữ, nguồn tài liệu ở cuối trang, đánh số tương ứng. <b>Tài liệu tham khảo</b>: liệt kê theo thứ tự quy ước (tác giả, năm, tên tài liệu, nơi xuất bản).",
   r"Nói và nghe: trình bày kết quả nghiên cứu ngắn gọn, có slide minh hoạ, nêu rõ phương pháp và kết luận, sẵn sàng trả lời phản biện.",
  ], S(360, 130, R(60, 8, 240, 114, "s", 4), T(180, 28, "Tên đề tài", "t b"), L(76, 38, 284, 38, "s g"),
       T(76, 56, "1. Đặt vấn đề", "t sm", "start"), T(76, 72, "2. Phương pháp", "t sm", "start"), T(76, 88, "3. Kết quả, thảo luận", "t sm", "start"), T(76, 104, "4. Kết luận", "t sm", "start"),
       T(214, 56, "(trích dẫn)", "t sm a", "start"), T(214, 104, "TLTK", "t sm a", "start"), cap="Khung một báo cáo nghiên cứu"),
  [(r"Trích dẫn và ghi nguồn đúng quy cách", r"Chọn ý cần dẫn → trích nguyên văn (ngoặc kép) hoặc diễn ý → ghi nguồn ngay sau trích dẫn hoặc dùng số cước chú → liệt kê ở mục tài liệu tham khảo.",
    [(r"Em muốn dẫn ý “chèo là loại hình sân khấu tổng hợp hát, múa, nói, trò” từ một cuốn sách về sân khấu truyền thống. Trình bày cách trích dẫn.", [
      r"Nếu dùng nguyên văn: đặt câu trong ngoặc kép, sau đó ghi (Tên tác giả, năm xuất bản, tr. …).",
      r"Nếu diễn đạt lại: viết bằng lời của mình, vẫn ghi “theo …” kèm nguồn.",
      r"Có thể đánh số cước chú ¹ và ghi thông tin sách ở chân trang.",
      r"Cuối báo cáo: liệt kê cuốn sách trong mục tài liệu tham khảo.",
      r"Vậy mọi ý lấy từ người khác đều phải được trích dẫn và ghi nguồn rõ ràng."])]),
   (r"Lập đề cương báo cáo nghiên cứu", r"Xác định câu hỏi nghiên cứu → chọn phương pháp → dự kiến kết quả → bố cục các mục của báo cáo.",
    [(r"Lập đề cương báo cáo: “Sức sống của nghệ thuật chèo trong giới trẻ hiện nay”.", [
      r"#Đặt vấn đề",
      r"Lí do: chèo là di sản quý nhưng ít bạn trẻ quan tâm; câu hỏi: học sinh hiểu và yêu thích chèo đến mức nào?",
      r"#Phương pháp",
      r"Khảo sát phiếu hỏi 100 học sinh; phỏng vấn nghệ nhân; đọc tài liệu.",
      r"#Kết quả và kết luận",
      r"Trình bày số liệu bằng biểu đồ; nêu nguyên nhân; đề xuất (đưa chèo vào hoạt động trải nghiệm, video ngắn trên mạng).",
      r"Vậy đề cương gồm đặt vấn đề – phương pháp – kết quả – kết luận – tài liệu tham khảo."])]),
  ]),
 ]),
# ======================= TẬP HAI =======================
CH(r"Bài 6. Nguyễn Trãi – “Dành còn để trợ dân này”", [
  r"Đọc: văn bản về <b>tác gia Nguyễn Trãi</b>; <i>Bình Ngô đại cáo</i>; thơ Nôm <i>Bảo kính cảnh giới</i> (bài 43); thơ chữ Hán <i>Dục Thúy sơn</i>.",
  r"Kiến thức: cách đọc văn bản theo tác giả; thể cáo; thơ Nôm Đường luật thất ngôn xen lục ngôn.",
  r"Tiếng Việt: lỗi về câu (thiếu thành phần, sai logic) và cách sửa; Viết: <b>nghị luận về một vấn đề xã hội</b> (con người với lí tưởng, trách nhiệm); Nói và nghe: thảo luận.",
 ], [
 U(r"Tác gia Nguyễn Trãi", [
   r"Nguyễn Trãi (1380–1442), hiệu Ức Trai, quê gốc Chi Ngại (Chí Linh, Hải Dương), sau dời về Nhị Khê (Thường Tín, Hà Tây cũ). Con của Nguyễn Phi Khanh, cháu ngoại Trần Nguyên Đán. Đỗ Thái học sinh năm 1400 (thời nhà Hồ).",
   r"Cuộc đời: tham gia khởi nghĩa Lam Sơn, dâng <i>Bình Ngô sách</i>, là quân sư của Lê Lợi; sau chiến thắng bị nghi kị; năm 1442 chịu án oan <b>Lệ Chi viên</b> (tru di tam tộc); năm 1464 vua Lê Thánh Tông minh oan. Năm 1980, UNESCO vinh danh Nguyễn Trãi nhân kỉ niệm 600 năm năm sinh.",
   r"Sự nghiệp: <b>văn chính luận</b> kiệt xuất — <i>Quân trung từ mệnh tập</i>, <i>Bình Ngô đại cáo</i>; <b>thơ chữ Hán</b> — <i>Ức Trai thi tập</i>; <b>thơ Nôm</b> — <i>Quốc âm thi tập</i> (254 bài), đặt nền móng cho thơ tiếng Việt; ngoài ra <i>Dư địa chí</i>…",
   r"Tư tưởng chủ đạo: <b>nhân nghĩa</b> gắn với <b>yêu nước, thương dân</b> (“việc nhân nghĩa cốt ở yên dân”); tâm hồn yêu thiên nhiên tha thiết, nhân cách thanh cao. Nghệ thuật: văn chính luận lập luận chặt chẽ, giọng hùng hồn; thơ Nôm sáng tạo thể thất ngôn xen lục ngôn, đưa ngôn ngữ dân gian vào thơ.",
  ], timeline([(40, "1380", "sinh"), (110, "1400", "đỗ Thái học sinh"), (190, "1428", "Bình Ngô đại cáo"), (260, "1442", "án Lệ Chi viên"), (325, "1464", "minh oan")], "Các mốc chính trong cuộc đời Nguyễn Trãi"),
  [(r"Trình bày đặc điểm sự nghiệp văn học một tác gia", r"Nêu thể loại – tác phẩm chính → nội dung tư tưởng nổi bật → đặc sắc nghệ thuật → vị trí trong lịch sử văn học.",
    [(r"Vì sao nói Nguyễn Trãi là nhà văn chính luận kiệt xuất đồng thời là người đặt nền móng cho thơ tiếng Việt?", [
      r"Văn chính luận: <i>Quân trung từ mệnh tập</i> (thư từ, văn kiện gửi tướng giặc, mưu phạt tâm công) và <i>Bình Ngô đại cáo</i> — lập luận sắc bén, giọng điệu linh hoạt.",
      r"Thơ Nôm: <i>Quốc âm thi tập</i> là tập thơ Nôm sớm nhất còn lại, gồm 254 bài.",
      r"Sáng tạo: Việt hoá thơ Đường luật bằng thể thất ngôn xen lục ngôn, dùng nhiều từ thuần Việt, tục ngữ, ca dao.",
      r"Vậy Nguyễn Trãi vừa là bậc thầy văn chính luận vừa là người khai sáng, đặt nền cho thơ ca tiếng Việt."])]),
  ]),
 U(r"Bình Ngô đại cáo", [
   r"Hoàn cảnh: viết đầu năm 1428 (thay lời Lê Lợi) sau khi khởi nghĩa Lam Sơn đánh đuổi giặc Minh, nhằm <b>tuyên cáo</b> với toàn dân về việc dẹp yên giặc Ngô, mở ra kỉ nguyên độc lập. Được coi là “áng thiên cổ hùng văn”, <b>bản tuyên ngôn độc lập</b> thứ hai của dân tộc (sau <i>Nam quốc sơn hà</i>).",
   r"<b>Cáo</b> là thể văn nghị luận cổ, vua chúa hoặc thủ lĩnh dùng để trình bày chủ trương, công bố kết quả sự nghiệp cho mọi người biết; thường viết bằng <b>văn biền ngẫu</b> (câu đối nhau từng cặp), lời lẽ đanh thép, lí luận sắc bén.",
   r"Bố cục 4 phần: (1) nêu <b>luận đề chính nghĩa</b>: nhân nghĩa cốt ở yên dân, trừ bạo; Đại Việt là nước có văn hiến, cương vực, phong tục, lịch sử, hào kiệt riêng; (2) <b>tố cáo tội ác</b> giặc Minh; (3) tái hiện <b>quá trình khởi nghĩa</b> từ gian khổ đến thắng lợi; (4) <b>tuyên bố</b> độc lập, rút ra bài học lịch sử.",
   r"Nghệ thuật: kết hợp hài hoà yếu tố chính luận và văn chương; lập luận chặt chẽ (tiền đề → thực tiễn → kết luận); giọng văn biến hoá (tự hào, căm phẫn, hào hùng, trang trọng); hình ảnh phóng đại, so sánh kì vĩ; câu văn biền ngẫu cân đối.",
  ], S(360, 100, boxes([("Phần 1", "luận đề"), ("Phần 2", "tội ác giặc"), ("Phần 3", "khởi nghĩa"), ("Phần 4", "tuyên bố")], y=28, w=76, gap=12), cap="Bố cục bốn phần của Bình Ngô đại cáo"),
  [(r"Phân tích luận đề chính nghĩa", r"Chỉ ra hai tiền đề: tư tưởng nhân nghĩa và chân lí về sự tồn tại độc lập của Đại Việt → các yếu tố khẳng định chủ quyền → nhận xét nghệ thuật.",
    [(r"Đoạn mở đầu <i>Bình Ngô đại cáo</i> khẳng định chủ quyền Đại Việt dựa trên những yếu tố nào? So với <i>Nam quốc sơn hà</i> có gì mới?", [
      r"Tư tưởng nhân nghĩa: yên dân, trừ bạo — nền tảng chính nghĩa của cuộc khởi nghĩa.",
      r"Các yếu tố khẳng định: nền văn hiến lâu đời, cương vực lãnh thổ, phong tục tập quán, lịch sử riêng (các triều Triệu, Đinh, Lý, Trần sánh với Hán, Đường, Tống, Nguyên), hào kiệt đời nào cũng có.",
      r"So với <i>Nam quốc sơn hà</i> (chủ yếu dựa vào lãnh thổ và chủ quyền “trời định”), Nguyễn Trãi bổ sung văn hiến, phong tục, lịch sử, con người ⇒ quan niệm quốc gia toàn diện hơn.",
      r"Nghệ thuật: câu văn biền ngẫu, đặt các triều đại ta ngang hàng phương Bắc, giọng trang trọng, tự hào.",
      r"Vậy đoạn mở đầu nêu luận đề chính nghĩa vững chắc và phát triển quan niệm về quốc gia dân tộc một cách sâu sắc."])]),
  ]),
 U(r"Thơ Nguyễn Trãi: Bảo kính cảnh giới (bài 43), Dục Thúy sơn", [
   r"<i>Bảo kính cảnh giới</i> (Gương báu răn mình) bài 43, trong <i>Quốc âm thi tập</i>: thể <b>thất ngôn xen lục ngôn</b> (câu đầu và câu cuối 6 chữ). Bức tranh ngày hè rực rỡ, sống động: hoè lục đùn đùn, thạch lựu phun thức đỏ, sen hồng ngát hương, tiếng lao xao chợ cá, dắng dỏi cầm ve.",
   r"Tâm hồn nhà thơ: yêu thiên nhiên, cảm nhận bằng nhiều giác quan; yêu đời, yêu con người; ước có cây đàn của vua Thuấn gảy khúc Nam phong để “dân giàu đủ khắp đòi phương” ⇒ lí tưởng <b>vì dân</b> cao cả. Câu cuối 6 chữ ngắn gọn, dồn nén cảm xúc.",
   r"<i>Dục Thúy sơn</i> (Núi Dục Thúy, thơ chữ Hán, ở Ninh Bình): cảnh núi như búi tóc xanh soi bóng trên sông, như đoá sen nổi giữa mặt nước; nhà thơ hoài niệm về Trương Hán Siêu — người đã đề thơ ở núi. Bài thơ thể hiện tình yêu thiên nhiên và lòng trân trọng người hiền xưa.",
   r"Từ ngữ cổ cần biết: “rồi” (rỗi, nhàn), “hóng mát” (hưởng cảnh mát), “đùn đùn” (trỗi lên liên tiếp), “lao xao” (âm thanh ồn ã từ xa), “dắng dỏi” (âm thanh vang, cao), “đòi phương” (mọi nơi).",
  ], S(360, 110, table(20, 10, [["Hình ảnh", "Màu, âm, hương"], ["hoè lục đùn đùn", "màu xanh, sức sống"], ["thạch lựu, sen hồng", "đỏ, hồng, ngát hương"], ["chợ cá, cầm ve", "âm thanh rộn rã"]], [150, 170], 22), cap="Bức tranh ngày hè trong Bảo kính cảnh giới 43"),
  [(r"Phân tích bức tranh thiên nhiên và tâm hồn tác giả", r"Liệt kê hình ảnh theo các giác quan (thị giác, thính giác, khứu giác) → nhận xét đặc điểm (động, sức sống) → tâm hồn, lí tưởng của nhà thơ.",
    [(r"Bức tranh ngày hè trong <i>Bảo kính cảnh giới</i> (bài 43) thể hiện vẻ đẹp tâm hồn nào của Nguyễn Trãi?", [
      r"Thị giác: màu xanh hoè, đỏ thạch lựu, hồng sen ⇒ cảnh rực rỡ.",
      r"Thính giác: tiếng chợ cá lao xao, tiếng ve dắng dỏi ⇒ cuộc sống con người thanh bình.",
      r"Khứu giác: sen “tiễn mùi hương” ⇒ cảm nhận tinh tế.",
      r"Từ cảnh, nhà thơ ước có đàn Ngu cầm để dân giàu đủ khắp nơi ⇒ tấm lòng ưu ái, vì dân.",
      r"Vậy bài thơ cho thấy tâm hồn yêu thiên nhiên, yêu đời và lí tưởng nhân nghĩa vì dân của Nguyễn Trãi."])]),
  ]),
 U(r"Tiếng Việt và Viết: lỗi về câu; nghị luận về một vấn đề xã hội", [
   r"<b>Lỗi về câu</b> thường gặp: (1) <b>thiếu chủ ngữ</b> (do nhầm trạng ngữ là chủ ngữ: “Qua bài thơ cho thấy…”); (2) <b>thiếu vị ngữ</b> (câu chỉ có cụm danh từ dài); (3) <b>thiếu cả chủ ngữ và vị ngữ</b>; (4) <b>sai quan hệ logic</b> giữa các vế, dùng sai quan hệ từ.",
   r"Cách sửa: bỏ quan hệ từ đầu câu để trạng ngữ thành chủ ngữ (“Bài thơ cho thấy…”) hoặc thêm chủ ngữ (“Qua bài thơ, ta thấy…”); bổ sung vị ngữ; chọn quan hệ từ đúng (vì – nên, tuy – nhưng, nếu – thì).",
   r"Viết nghị luận về một vấn đề xã hội (gợi từ Nguyễn Trãi: lí tưởng sống, trách nhiệm với cộng đồng): nêu vấn đề, giải thích, bàn luận các khía cạnh, phản biện, rút ra bài học; Nói và nghe: thảo luận về vấn đề có nhiều ý kiến khác nhau, lắng nghe, tôn trọng, đi đến thống nhất.",
  ], bx([("Thiếu CN", "Qua…cho thấy"), ("Thiếu VN", "chỉ có cụm DT"), ("Sai logic", "sai quan hệ từ")], "Ba nhóm lỗi câu thường gặp", w=104),
  [(r"Sửa lỗi câu", r"Tìm chủ ngữ, vị ngữ → nếu thiếu thì bổ sung, nếu trạng ngữ “chiếm chỗ” chủ ngữ thì bỏ quan hệ từ hoặc thêm chủ ngữ → kiểm tra quan hệ logic.",
    [(r"Sửa câu: “Qua bài <i>Bảo kính cảnh giới</i> cho thấy tấm lòng yêu nước thương dân của Nguyễn Trãi.”", [
      r"“Qua bài Bảo kính cảnh giới” là trạng ngữ; câu không có chủ ngữ cho vị ngữ “cho thấy…”.",
      r"Cách 1: bỏ “Qua” ⇒ “Bài Bảo kính cảnh giới cho thấy tấm lòng…”.",
      r"Cách 2: thêm chủ ngữ ⇒ “Qua bài Bảo kính cảnh giới, ta thấy tấm lòng…”.",
      r"Vậy lỗi thiếu chủ ngữ được sửa bằng cách bỏ quan hệ từ hoặc thêm chủ ngữ."])]),
   (r"Lập dàn ý nghị luận xã hội gắn với bài học", r"Nêu vấn đề → giải thích → bàn luận (biểu hiện, ý nghĩa) → phản đề → bài học hành động.",
    [(r"Lập dàn ý: Suy nghĩ về lí tưởng sống “vì dân” qua câu thơ “Dân giàu đủ khắp đòi phương”.", [
      r"#Mở bài",
      r"Dẫn câu thơ của Nguyễn Trãi; nêu vấn đề: sống có lí tưởng, vì cộng đồng.",
      r"#Thân bài",
      r"Giải thích: mong ước mọi người dân đều ấm no, hạnh phúc — lí tưởng nhân nghĩa.",
      r"Bàn luận: lí tưởng giúp con người sống có mục đích; ví dụ người trẻ tình nguyện, nhà khoa học cống hiến.",
      r"Phản đề: phê phán lối sống ích kỉ, chỉ vì bản thân.",
      r"#Kết bài",
      r"Bài học: học tập tốt, tham gia hoạt động cộng đồng từ việc nhỏ.",
      r"Vậy dàn ý đi từ câu thơ đến vấn đề xã hội và bài học của bản thân."])]),
  ]),
 ]),
CH(r"Bài 7. Quyền năng của người kể chuyện", [
  r"Đọc: <i>Người cầm quyền khôi phục uy quyền</i> (trích <i>Những người khốn khổ</i>, V. Huy-gô), <i>Dưới bóng hoàng lan</i> (Thạch Lam), <i>Một chuyện đùa nho nhỏ</i> (A. Sê-khốp).",
  r"Kiến thức: người kể chuyện ngôi thứ nhất, ngôi thứ ba; điểm nhìn; lời người kể chuyện, lời nhân vật; sự thay đổi điểm nhìn.",
  r"Viết: <b>nghị luận phân tích, đánh giá một tác phẩm văn học</b> (chú trọng nghệ thuật kể chuyện); Nói và nghe: giới thiệu, đánh giá một tác phẩm truyện.",
 ], [
 U(r"Người kể chuyện và điểm nhìn", [
   r"<b>Người kể chuyện</b> là nhân vật do nhà văn tạo ra để kể lại câu chuyện. <b>Ngôi thứ nhất</b>: xưng “tôi”, thường là nhân vật trong truyện, kể những điều mình chứng kiến, trải qua — tạo cảm giác chân thực, bộc lộ nội tâm sâu. <b>Ngôi thứ ba</b>: giấu mình, gọi nhân vật bằng tên — có thể “biết hết” (toàn tri) hoặc giới hạn theo một nhân vật.",
   r"<b>Điểm nhìn</b> là vị trí, góc độ từ đó người kể quan sát, kể chuyện (điểm nhìn bên ngoài / bên trong nhân vật; điểm nhìn không gian, thời gian). Người kể có thể <b>dịch chuyển điểm nhìn</b> giữa các nhân vật để soi chiếu sự việc nhiều mặt.",
   r"<b>Lời người kể chuyện</b> và <b>lời nhân vật</b> (đối thoại, độc thoại); <b>lời nửa trực tiếp</b> là lời người kể mang giọng điệu, suy nghĩ của nhân vật — giúp đi sâu nội tâm.",
   r"Lưu ý hay nhầm: người kể chuyện không đồng nhất với tác giả, kể cả khi xưng “tôi”.",
  ], S(360, 120, R(14, 14, 160, 92, "s f1", 8), T(94, 34, "Ngôi thứ nhất", "t b"), T(94, 56, "xưng “tôi”", "t a"), T(94, 76, "chân thực, nội tâm", "t sm"), T(94, 92, "nhưng hiểu biết giới hạn", "t sm"),
       R(186, 14, 160, 92, "s f2", 8), T(266, 34, "Ngôi thứ ba", "t b"), T(266, 56, "giấu mình", "t a"), T(266, 76, "khách quan, linh hoạt", "t sm"), T(266, 92, "có thể biết hết", "t sm"), cap="Hai kiểu người kể chuyện"),
  [(r"Xác định ngôi kể, điểm nhìn và tác dụng", r"Tìm đại từ xưng hô của người kể → xác định ngôi → điểm nhìn đặt vào ai (bên trong/ngoài) → tác dụng với việc thể hiện nhân vật, chủ đề.",
    [(r"Truyện <i>Một chuyện đùa nho nhỏ</i> được kể theo ngôi nào, điểm nhìn của ai? Tác dụng?", [
      r"Người kể xưng “tôi” — chàng trai cùng Na-đi-a trượt tuyết ⇒ ngôi thứ nhất.",
      r"Điểm nhìn: từ chàng trai — người biết rõ “trò đùa” thì thầm “Anh yêu em, Na-đi-a” giữa tiếng gió; Na-đi-a thì không biết ai nói.",
      r"Tác dụng: tạo sự chân thực, hóm hỉnh; người đọc biết nhiều hơn Na-đi-a, vừa thấy buồn cười vừa thương cảm cô gái khao khát lời yêu.",
      r"Cuối truyện, người kể hồi tưởng sau nhiều năm ⇒ dư vị man mác về tuổi trẻ, tình yêu.",
      r"Vậy truyện dùng ngôi thứ nhất với điểm nhìn chàng trai, làm nổi bật tính chất “trò đùa” và những suy tư nhân văn."])]),
  ]),
 U(r"Đọc truyện: Người cầm quyền khôi phục uy quyền; Dưới bóng hoàng lan", [
   r"<i>Người cầm quyền khôi phục uy quyền</i> (V. Huy-gô, nhà văn lãng mạn Pháp, 1802–1885): cảnh Gia-ve – tên thanh tra cảnh sát – đến bắt Giăng Van-giăng bên giường bệnh của Phăng-tin; Phăng-tin vì quá hoảng sợ mà chết; Giăng Van-giăng vẫn tôn trọng, chăm lo cho người chết. Người kể ngôi thứ ba toàn tri, kết hợp nhiều điểm nhìn.",
   r"Nghệ thuật: bút pháp lãng mạn, <b>tương phản</b> mạnh (Gia-ve – ác, lạnh lùng, “cầm quyền” mà tàn nhẫn; Giăng Van-giăng – từ tù khổ sai trở thành người cao thượng); so sánh, phóng đại; ca ngợi tình thương, lên án xã hội bất công.",
   r"<i>Dưới bóng hoàng lan</i> (Thạch Lam, 1910–1942, nhóm Tự lực văn đoàn): Thanh trở về thăm bà ở ngôi nhà cũ có cây hoàng lan, gặp lại Nga; truyện gần như không có cốt truyện, chủ yếu là cảm xúc, không khí. Người kể ngôi thứ ba nhưng điểm nhìn đặt vào <b>bên trong</b> Thanh.",
   r"Giá trị: sự bình yên, ấm áp của gia đình, quê hương như chốn nương náu tâm hồn; tình cảm trong trẻo, e ấp giữa Thanh và Nga; văn phong nhẹ nhàng, giàu chất thơ, hình ảnh hương hoàng lan xuyên suốt.",
  ], S(360, 110, R(20, 16, 130, 34, "s", 6), T(85, 38, "Gia-ve", "t b"), R(210, 16, 130, 34, "s f1", 6), T(275, 38, "Giăng Van-giăng", "t b"),
       L(150, 33, 210, 33, "s d"), T(180, 28, "đối lập", "t sm a"), T(85, 72, "uy quyền lạnh lùng,", "t sm"), T(85, 88, "tàn nhẫn", "t sm"), T(275, 72, "nhân hậu, cao thượng,", "t sm"), T(275, 88, "trọng tình người", "t sm"), cap="Nghệ thuật tương phản trong đoạn trích của Huy-gô"),
  [(r"Phân tích tác dụng của điểm nhìn bên trong nhân vật", r"Chỉ ra những đoạn kể theo cảm nhận của nhân vật → các giác quan, suy nghĩ được thể hiện → tác dụng (bộc lộ nội tâm, tạo không khí, chủ đề).",
    [(r"Việc đặt điểm nhìn vào Thanh trong <i>Dưới bóng hoàng lan</i> có tác dụng gì?", [
      r"Mọi cảnh vật (ngôi nhà mát, hương hoàng lan, khu vườn) được cảm nhận qua tâm hồn Thanh.",
      r"Người đọc thấy rõ cảm giác bình yên, êm ả của Thanh khi về nhà và tình cảm kín đáo của chàng dành cho Nga.",
      r"Truyện không cần cốt truyện kịch tính mà vẫn giàu sức gợi nhờ dòng cảm xúc tinh tế.",
      r"Vậy điểm nhìn bên trong giúp truyện thấm đượm chất thơ, làm nổi bật chủ đề về gia đình, quê hương như chốn bình yên."])]),
  ]),
 U(r"Viết: phân tích, đánh giá một tác phẩm văn học (nghệ thuật kể chuyện)", [
   r"Yêu cầu: giới thiệu tác phẩm; nêu chủ đề; phân tích, đánh giá được <b>nghệ thuật kể chuyện</b> (ngôi kể, điểm nhìn, lời kể, cách tổ chức cốt truyện, tình huống); chỉ ra mối quan hệ giữa nghệ thuật kể và chủ đề; có bằng chứng từ văn bản.",
   r"Gợi ý câu hỏi: Ai kể? Kể ở ngôi nào? Điểm nhìn đặt ở đâu, có dịch chuyển không? Nếu thay người kể khác thì câu chuyện thay đổi ra sao? Cách kết thúc truyện tạo hiệu quả gì?",
   r"Nói và nghe: khi trình bày, nên đọc trích dẫn ngắn làm bằng chứng; khi nghe, ghi chú các luận điểm và đặt câu hỏi phản hồi về cách đánh giá.",
  ], bx([("Ai kể?", "ngôi, điểm nhìn"), ("Kể thế nào?", "lời kể, cốt truyện"), ("Để làm gì?", "chủ đề")], "Ba câu hỏi phân tích nghệ thuật kể chuyện", w=104),
  [(r"Lập dàn ý phân tích nghệ thuật kể chuyện", r"Mở bài giới thiệu → Thân bài: chủ đề; người kể và điểm nhìn; lời kể, tình huống, kết thúc → đánh giá → Kết bài.",
    [(r"Lập dàn ý: Phân tích nghệ thuật kể chuyện trong <i>Một chuyện đùa nho nhỏ</i> của Sê-khốp.", [
      r"#Mở bài",
      r"Giới thiệu Sê-khốp – bậc thầy truyện ngắn Nga; truyện hấp dẫn nhờ cách kể độc đáo.",
      r"#Thân bài",
      r"Chủ đề: khát khao yêu thương, hạnh phúc của con người và sự mong manh của tuổi trẻ.",
      r"Người kể ngôi thứ nhất – chàng trai, vừa trong cuộc vừa đứng ngoài “thí nghiệm”, giọng kể hóm hỉnh, có chút giễu cợt chính mình.",
      r"Tình huống lặp lại (các lần trượt tuyết) tạo nhịp truyện, tăng dần tâm trạng Na-đi-a.",
      r"Kết thúc mở với điểm nhìn hồi tưởng sau nhiều năm: trò đùa trở thành kỉ niệm buồn man mác.",
      r"#Kết bài",
      r"Đánh giá: nghệ thuật kể chuyện giản dị mà tinh tế, giúp truyện ngắn có sức gợi lớn.",
      r"Vậy dàn ý tập trung phân tích ngôi kể, tình huống, kết thúc và mối quan hệ với chủ đề."])]),
  ]),
 ]),
CH(r"Bài 8. Thế giới đa dạng của thông tin", [
  r"Đọc: <b>văn bản thông tin tổng hợp</b> (về văn hoá, khoa học, môi trường…) có kết hợp nhiều phương thức biểu đạt và phương tiện phi ngôn ngữ.",
  r"Tiếng Việt: <b>sử dụng phương tiện giao tiếp phi ngôn ngữ</b> (hình ảnh, số liệu, biểu đồ, sơ đồ).",
  r"Viết: <b>văn bản nội quy hoặc văn bản hướng dẫn nơi công cộng</b>; Nói và nghe: thảo luận về những vấn đề cần có giải pháp thống nhất.",
 ], [
 U(r"Văn bản thông tin tổng hợp", [
   r"<b>Văn bản thông tin tổng hợp</b> cung cấp thông tin về một vấn đề từ nhiều góc độ, thường <b>kết hợp nhiều phương thức</b> (thuyết minh là chính, kết hợp tự sự, miêu tả, biểu cảm, nghị luận) và nhiều cách triển khai (thời gian, nhân quả, so sánh – đối chiếu, phân loại).",
   r"Đặc điểm: nhan đề, sa-pô (đoạn tóm lược đầu bài), đề mục, các đoạn thông tin; <b>dữ liệu sơ cấp</b> (do người viết tự thu thập: khảo sát, phỏng vấn) và <b>dữ liệu thứ cấp</b> (lấy từ nguồn khác); chú thích nguồn đáng tin cậy.",
   r"Ví dụ văn bản về môi trường: tầng ozone bị suy giảm do các chất CFC; Nghị định thư Montreal (1987) cam kết loại bỏ các chất này, nhờ đó tầng ozone đang dần phục hồi — một thành công hiếm hoi của hợp tác quốc tế về môi trường.",
   r"Cách đọc: xác định mục đích, thông tin chính; nhận ra cách triển khai; đánh giá độ tin cậy của dữ liệu; liên hệ thực tế, rút ra thái độ hành động.",
  ], tr("Văn bản thông tin", [("Nhan đề", "sa-pô, đề mục"), ("Dữ liệu", "sơ cấp, thứ cấp"), ("Triển khai", "nhân quả, so sánh")], "Cấu tạo một văn bản thông tin tổng hợp", w=106, rw=170),
  [(r"Xác định thông tin chính và cách triển khai", r"Đọc nhan đề, sa-pô → tóm tắt mỗi đoạn một câu → xác định quan hệ giữa các đoạn (thời gian, nhân quả, so sánh…) → nêu mục đích văn bản.",
    [(r"Một văn bản gồm các đoạn: (1) tầng ozone bảo vệ Trái Đất khỏi tia cực tím; (2) chất CFC làm thủng tầng ozone; (3) các nước kí Nghị định thư Montreal; (4) tầng ozone đang phục hồi. Xác định cách triển khai.", [
      r"Đoạn 1 nêu vai trò; đoạn 2 nêu nguyên nhân suy giảm; đoạn 3 nêu giải pháp; đoạn 4 nêu kết quả.",
      r"Quan hệ: nguyên nhân → hậu quả → giải pháp → kết quả.",
      r"Mục đích: cung cấp thông tin và cổ vũ hợp tác bảo vệ môi trường.",
      r"Vậy văn bản triển khai theo quan hệ nhân quả kết hợp trình tự vấn đề – giải pháp."])]),
  ]),
 U(r"Tiếng Việt: phương tiện giao tiếp phi ngôn ngữ", [
   r"<b>Phương tiện phi ngôn ngữ</b> trong văn bản: hình ảnh, sơ đồ, bảng biểu, biểu đồ, số liệu, kí hiệu, màu sắc, kiểu chữ… Trong giao tiếp trực tiếp: cử chỉ, ánh mắt, nét mặt, giọng điệu.",
   r"Tác dụng: <b>trực quan hoá</b> thông tin, giúp người đọc dễ hiểu, dễ so sánh, ghi nhớ; tăng tính thuyết phục (số liệu); tiết kiệm lời.",
   r"Yêu cầu sử dụng: phù hợp nội dung, chính xác (số liệu có nguồn), rõ ràng (có tiêu đề, chú giải, đơn vị), đặt gần đoạn văn liên quan, không lạm dụng.",
   r"Chọn loại biểu đồ: <b>biểu đồ cột</b> so sánh giá trị các đối tượng; <b>biểu đồ đường</b> thể hiện xu hướng theo thời gian; <b>biểu đồ tròn</b> thể hiện tỉ lệ các thành phần của một tổng thể.",
  ], S(360, 140, bars(30, 112, 300, 80, [35, 50, 15], ["Đọc sách", "Xem video", "Khác"], gap=40), T(180, 132, "Hình thức giải trí của HS lớp 10A (%)", "t sm g"), cap="Biểu đồ cột – một phương tiện phi ngôn ngữ"),
  [(r"Đọc và nêu tác dụng phương tiện phi ngôn ngữ", r"Đọc tiêu đề, chú giải, đơn vị → rút ra thông tin chính (cao nhất, thấp nhất, xu hướng) → nêu tác dụng so với chỉ dùng lời văn.",
    [(r"Biểu đồ cho thấy: Đọc sách 35%, Xem video 50%, Khác 15%. Rút ra thông tin và nêu tác dụng của biểu đồ.", [
      r"Thông tin: xem video chiếm tỉ lệ cao nhất (50%), đọc sách 35%, các hình thức khác 15%.",
      r"Nhận xét: tổng 100%; xem video gấp khoảng 1,4 lần đọc sách.",
      r"Tác dụng: giúp người đọc nhận ra ngay sự chênh lệch, thông tin trực quan, thuyết phục hơn đoạn văn liệt kê số liệu.",
      r"Vậy biểu đồ giúp truyền tải số liệu khảo sát nhanh, rõ và dễ so sánh."])]),
  ]),
 U(r"Viết: văn bản nội quy, hướng dẫn nơi công cộng; Nói và nghe: thảo luận", [
   r"<b>Văn bản nội quy</b> quy định những điều phải làm, được làm, không được làm ở một nơi công cộng (thư viện, bể bơi, công viên…). <b>Văn bản hướng dẫn</b> chỉ dẫn cách thực hiện một hoạt động (sử dụng thiết bị, thoát hiểm…).",
   r"Yêu cầu: tên văn bản rõ; các điều khoản đánh số, ngắn gọn, dùng câu cầu khiến (“Giữ trật tự…”, “Không…”); ngôn ngữ chính xác, dễ hiểu; có thể kèm kí hiệu, hình ảnh minh hoạ; có thông tin cơ quan ban hành, thời gian hiệu lực, chế tài/khuyến cáo.",
   r"Nói và nghe — thảo luận vấn đề cần giải pháp thống nhất: nêu vấn đề rõ, mỗi người trình bày ý kiến có lí lẽ, lắng nghe, phản hồi tôn trọng, tổng hợp và biểu quyết đi đến giải pháp chung.",
  ], S(360, 140, R(90, 8, 180, 124, "s", 4), T(180, 28, "NỘI QUY THƯ VIỆN", "t b"), L(104, 36, 256, 36, "s g"),
       T(104, 56, "1. Giữ trật tự, nói khẽ.", "t sm", "start"), T(104, 74, "2. Không ăn uống.", "t sm", "start"), T(104, 92, "3. Giữ gìn sách.", "t sm", "start"), T(104, 110, "4. Trả sách đúng hạn.", "t sm", "start"), T(256, 126, "Ban quản lí", "t sm it", "end"), cap="Mô hình một văn bản nội quy"),
  [(r"Viết văn bản nội quy", r"Xác định nơi áp dụng, đối tượng → liệt kê quy định (thời gian, hành vi được/không được làm, trách nhiệm) → sắp xếp, đánh số → dùng câu ngắn, cầu khiến → ghi đơn vị ban hành.",
    [(r"Viết nội quy phòng máy tính của trường (5–6 điều).", [
      r"Tên văn bản: NỘI QUY PHÒNG MÁY TÍNH.",
      r"1. Học sinh vào phòng theo lịch, có giáo viên hướng dẫn. 2. Để giày dép, đồ ăn uống ở ngoài.",
      r"3. Không tự ý cài đặt, gỡ bỏ phần mềm; không truy cập trang web không lành mạnh.",
      r"4. Sử dụng máy đúng quy trình; báo ngay cho giáo viên khi có sự cố. 5. Tắt máy, sắp xếp ghế gọn gàng khi ra về.",
      r"6. Học sinh vi phạm tuỳ mức độ sẽ bị nhắc nhở hoặc xử lí theo quy định của nhà trường. — Ban Giám hiệu.",
      r"Vậy văn bản nội quy gồm tên, các điều khoản đánh số ngắn gọn, câu cầu khiến rõ ràng và đơn vị ban hành."])]),
  ]),
 ]),
CH(r"Bài 9. Ôn tập và đọc mở rộng cuối năm", [
  r"Hệ thống các thể loại đã học: thần thoại, truyền kì, sử thi, thơ (Đường luật, thơ mới), chèo – tuồng, văn nghị luận, truyện hiện đại, văn bản thông tin.",
  r"Hệ thống kiểu bài viết: phân tích tác phẩm truyện, thơ; nghị luận xã hội; bài luận về bản thân; báo cáo nghiên cứu; nội quy, hướng dẫn.",
 ], [
 U(r"Ôn tập: đặc trưng các thể loại văn học lớp 10", [
   r"<b>Truyện dân gian và trung đại</b>: thần thoại (thần, giải thích thế giới), sử thi (anh hùng, cộng đồng), truyền kì (kì ảo + hiện thực). <b>Truyện hiện đại</b>: chú ý người kể chuyện, điểm nhìn, tình huống, nhân vật.",
   r"<b>Thơ</b>: thơ Đường luật (thi luật chặt chẽ: vần, đối, bố cục) và thơ hiện đại (tự do hơn về số chữ, vần); yếu tố cần phân tích: nhân vật trữ tình, hình ảnh, vần, nhịp, biện pháp tu từ, mạch cảm xúc.",
   r"<b>Kịch bản dân gian</b> (chèo, tuồng): tích trò, nhân vật mang tính ước lệ, lời thoại, lời hát, tiếng cười hoặc bi kịch. <b>Văn nghị luận</b>: luận đề, luận điểm, lí lẽ, bằng chứng. <b>Văn bản thông tin</b>: mục đích, cách triển khai, phương tiện phi ngôn ngữ.",
  ], S(360, 160, table(10, 10, [["Thể loại", "Yếu tố trọng tâm"], ["Thần thoại", "thần, giải thích thế giới"], ["Sử thi", "anh hùng, cộng đồng"], ["Truyền kì", "kì ảo + hiện thực"], ["Thơ", "vần, nhịp, hình ảnh, cảm xúc"], ["Chèo, tuồng", "tích trò, vai, lời hát"]], [110, 230], 23), cap="Bảng ôn tập thể loại"),
  [(r"Nhận diện thể loại qua đặc điểm", r"Dựa vào nhân vật, mục đích, hình thức (văn vần/văn xuôi/kịch), yếu tố kì ảo, cách tổ chức văn bản để xác định thể loại.",
    [(r"Xác định thể loại: a) Truyện kể vị thần đội đá vá trời, giải thích vì sao có núi đồi; b) Tác phẩm dài kể chiến công của người anh hùng bộ tộc, lời kể trùng điệp, phóng đại; c) Vở diễn có làn điệu, vai hề, vai nữ lệch, khán giả đế theo.", [
      r"a) Nhân vật thần, giải thích tự nhiên ⇒ thần thoại.",
      r"b) Người anh hùng đại diện cộng đồng, lời kể trang trọng, phóng đại ⇒ sử thi.",
      r"c) Sân khấu dân gian có làn điệu, vai ước lệ, khán giả tham gia ⇒ chèo.",
      r"Vậy a là thần thoại, b là sử thi, c là chèo."])]),
  ]),
 U(r"Ôn tập: tiếng Việt và các kiểu bài viết", [
   r"Tiếng Việt lớp 10: lỗi dùng từ, lỗi trật tự từ; mạch lạc, liên kết; biện pháp chêm xen, liệt kê; trích dẫn, cước chú; lỗi về câu; phương tiện phi ngôn ngữ. Khi làm bài: đọc lại để tự sửa lỗi trước khi nộp.",
   r"Kiểu bài nghị luận văn học: phân tích, đánh giá <b>chủ đề và nét đặc sắc nghệ thuật</b>; luôn có trích dẫn và phân tích từ ngữ. Kiểu bài nghị luận xã hội: giải thích – bàn luận – phản đề – giải pháp – bài học.",
   r"Các kiểu bài khác: bài luận về bản thân (trải nghiệm làm bằng chứng); báo cáo nghiên cứu (đặt vấn đề – phương pháp – kết quả – kết luận – tài liệu tham khảo); nội quy, hướng dẫn (điều khoản ngắn gọn, câu cầu khiến).",
  ], bx([("Tìm hiểu đề", "kiểu bài, vấn đề"), ("Lập dàn ý", "luận điểm"), ("Viết, sửa", "chính tả, lỗi câu")], "Quy trình chung khi viết bài", w=104),
  [(r"Xác định kiểu bài và hướng triển khai", r"Đọc đề, gạch chân từ khoá (phân tích, đánh giá, suy nghĩ về, viết nội quy…) → xác định kiểu bài → chọn bố cục phù hợp.",
    [(r"Xác định kiểu bài: a) “Phân tích, đánh giá bài thơ <i>Thu hứng</i>”; b) “Suy nghĩ của anh/chị về vai trò của sự đồng cảm trong cuộc sống”; c) “Viết hướng dẫn sử dụng bình chữa cháy ở nhà trường”.", [
      r"a) Nghị luận phân tích, đánh giá một tác phẩm thơ ⇒ phân tích cảnh – tình, thi luật, đánh giá giá trị.",
      r"b) Nghị luận về một vấn đề xã hội ⇒ giải thích “đồng cảm”, bàn luận, phản đề, bài học.",
      r"c) Văn bản hướng dẫn nơi công cộng ⇒ các bước đánh số, câu cầu khiến, có thể kèm hình minh hoạ.",
      r"Vậy a là nghị luận văn học, b là nghị luận xã hội, c là văn bản hướng dẫn."])]),
  ]),
 ]),
]

G = {"10": G10}
