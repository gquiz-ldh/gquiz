# Sổ tay Ngữ văn 6 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Ngữ văn"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def boxes(items, y=40, w=104, h=46, gap=14, x0=None, cls=("s f1", "s f2")):
    """Hàng hộp nối bằng mũi tên: items là list (tiêu đề, dòng phụ)."""
    n = len(items); tot = n * w + (n - 1) * gap; x = x0 if x0 is not None else (360 - tot) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, y0=14, w=106):
    """Sơ đồ cây 1 gốc – nhiều nhánh."""
    n = len(kids); out = R(180 - 70, y0, 140, 30, "s f1", 8) + T(180, y0 + 20, root, "t b")
    step = 360 / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(180, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 44, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "")
    return out

G6 = [
CH(r"Bài 1. Tôi và các bạn", [
  r"Thể loại trọng tâm: <b>truyện đồng thoại</b> — truyện viết cho thiếu nhi, nhân vật thường là loài vật hoặc đồ vật được nhân hoá.",
  r"Tiếng Việt: <b>từ đơn và từ phức</b> (từ ghép, từ láy); <b>nghĩa của từ</b>.",
  r"Viết: <b>bài văn kể lại một trải nghiệm</b> của em.",
 ], [
 U(r"Truyện và truyện đồng thoại", [
   r"<b>Truyện</b> là loại tác phẩm văn học kể lại một câu chuyện, có cốt truyện, nhân vật, không gian, thời gian, hoàn cảnh diễn ra sự việc.",
   r"<b>Cốt truyện</b> là chuỗi sự việc được sắp xếp theo một trình tự nhất định; sự việc có quan hệ nhân – quả.",
   r"<b>Nhân vật</b> được thể hiện qua hình dáng, cử chỉ, hành động, ngôn ngữ, ý nghĩ và qua nhận xét của các nhân vật khác.",
   r"<b>Người kể chuyện</b>: ngôi thứ nhất (xưng “tôi”, trực tiếp tham gia câu chuyện) hoặc ngôi thứ ba (giấu mình, gọi tên nhân vật).",
   r"<b>Truyện đồng thoại</b>: nhân vật là loài vật, đồ vật được nhân hoá, vừa mang đặc tính loài vật vừa mang đặc điểm của con người. Ví dụ: <i>Bài học đường đời đầu tiên</i> (trích <i>Dế Mèn phiêu lưu kí</i> – Tô Hoài).",
  ], S(360, 120, tree("Truyện", [("Cốt truyện", "chuỗi sự việc"), ("Nhân vật", "lời nói, hành động"), ("Người kể", "ngôi 1 / ngôi 3")]), cap="Các yếu tố cơ bản của truyện"),
  [(r"Xác định ngôi kể", r"Tìm đại từ người kể dùng để chỉ mình: xưng “tôi” và tham gia câu chuyện ⇒ ngôi thứ nhất; gọi tên nhân vật, đứng ngoài ⇒ ngôi thứ ba.",
    [(r"Truyện <i>Bài học đường đời đầu tiên</i> được kể theo ngôi thứ mấy? Tác dụng của ngôi kể đó là gì?", [
      r"Người kể xưng “tôi” — chính là Dế Mèn, nhân vật chính của truyện.",
      r"Người kể trực tiếp tham gia các sự việc (trêu chị Cốc, gây ra cái chết của Dế Choắt) ⇒ ngôi thứ nhất.",
      r"Tác dụng: câu chuyện chân thực, gần gũi; người đọc hiểu rõ suy nghĩ, cảm xúc, sự ân hận của Dế Mèn.",
      r"Vậy truyện kể theo ngôi thứ nhất, giúp bộc lộ trực tiếp tâm trạng và bài học của nhân vật."])]),
   (r"Phân tích nhân vật truyện đồng thoại", r"Tìm chi tiết về ngoại hình, hành động, lời nói, suy nghĩ → rút ra tính cách → nêu bài học.",
    [(r"Qua đoạn Dế Mèn trêu chị Cốc dẫn đến cái chết của Dế Choắt, em nhận xét gì về tính cách của Dế Mèn lúc đầu?", [
      r"Chi tiết ngoại hình, hành động: Dế Mèn tự hào về vẻ cường tráng, hay cà khịa với mọi người, coi thường Dế Choắt.",
      r"Chi tiết sự việc: Dế Mèn bày trò trêu chị Cốc rồi trốn vào hang, để Dế Choắt chịu đòn.",
      r"Từ đó thấy Dế Mèn kiêu căng, hống hách, xốc nổi, thiếu suy nghĩ.",
      r"Cuối truyện Dế Mèn hối hận, rút ra bài học về thói hung hăng bậy bạ.",
      r"Vậy lúc đầu Dế Mèn kiêu căng, xốc nổi; bài học là phải biết khiêm tốn, sống thân thiện, nghĩ kĩ trước khi làm."])]),
  ]),
 U(r"Từ đơn, từ phức. Nghĩa của từ", [
   r"<b>Từ đơn</b> là từ chỉ gồm một tiếng: nhà, cây, đi, đẹp.",
   r"<b>Từ phức</b> gồm hai tiếng trở lên, chia thành: <b>từ ghép</b> (các tiếng quan hệ với nhau về nghĩa: bàn ghế, xe đạp) và <b>từ láy</b> (các tiếng lặp lại âm hoặc vần: lấp lánh, xinh xắn, đo đỏ).",
   r"<b>Nghĩa của từ</b> là nội dung (sự vật, hoạt động, tính chất, quan hệ…) mà từ biểu thị. Cách giải thích: nêu khái niệm, dùng từ đồng nghĩa hoặc trái nghĩa.",
  ], S(360, 120, tree("Từ", [("Từ đơn", "1 tiếng"), ("Từ ghép", "quan hệ nghĩa"), ("Từ láy", "láy âm, vần")]), cap="Phân loại từ theo cấu tạo"),
  [(r"Phân loại từ đơn, từ ghép, từ láy", r"Đếm số tiếng: 1 tiếng ⇒ từ đơn. Từ 2 tiếng trở lên: các tiếng lặp âm/vần ⇒ từ láy; các tiếng có nghĩa và quan hệ về nghĩa ⇒ từ ghép.",
    [(r"Xếp các từ sau vào nhóm: <i>nhà, rực rỡ, sách vở, ríu rít, mẹ, hoa hồng, xinh xắn</i>.", [
      r"Từ một tiếng: nhà, mẹ ⇒ từ đơn.",
      r"Các tiếng có nghĩa, ghép lại theo quan hệ nghĩa: sách vở, hoa hồng ⇒ từ ghép.",
      r"Các tiếng lặp lại âm hoặc vần: rực rỡ (lặp âm r), ríu rít (lặp âm r), xinh xắn (lặp âm x) ⇒ từ láy.",
      r"Vậy từ đơn: nhà, mẹ; từ ghép: sách vở, hoa hồng; từ láy: rực rỡ, ríu rít, xinh xắn."])]),
   (r"Giải thích nghĩa của từ", r"Nêu nội dung khái niệm, hoặc dùng từ đồng nghĩa, trái nghĩa với từ cần giải thích.",
    [(r"Giải thích nghĩa của các từ: <i>hống hách</i>, <i>ăn năn</i>.", [
      r"Hống hách: tỏ ra có quyền thế, ra oai, bắt nạt người khác (giải thích bằng cách nêu khái niệm).",
      r"Ăn năn: hối hận, day dứt vì việc làm sai của mình (giải thích bằng từ đồng nghĩa “hối hận”).",
      r"Vậy hống hách là ra oai, bắt nạt người khác; ăn năn là hối hận về lỗi lầm đã gây ra."])]),
  ]),
 U(r"Viết bài văn kể lại một trải nghiệm", [
   r"Bài văn kể lại trải nghiệm: dùng <b>ngôi thứ nhất</b>, kể sự việc đã xảy ra với chính em, có ý nghĩa với em.",
   r"Bố cục: <b>Mở bài</b> giới thiệu trải nghiệm; <b>Thân bài</b> kể diễn biến theo trình tự (thời gian, không gian, nhân vật, sự việc chính); <b>Kết bài</b> nêu cảm xúc, ý nghĩa.",
   r"Quy trình: chuẩn bị → tìm ý, lập dàn ý → viết bài → kiểm tra, chỉnh sửa.",
  ], S(360, 100, boxes([("Mở bài", "giới thiệu"), ("Thân bài", "diễn biến"), ("Kết bài", "cảm xúc")], y=28), cap="Bố cục bài văn kể lại trải nghiệm"),
  [(r"Lập dàn ý bài văn kể trải nghiệm", r"Trả lời các câu hỏi: Chuyện gì? Ở đâu, khi nào? Có những ai? Diễn biến thế nào? Em cảm thấy và rút ra điều gì?",
    [(r"Lập dàn ý cho đề: <i>Kể lại một lần em mắc lỗi với bạn</i>.", [
      r"#Mở bài",
      r"Giới thiệu lần em mắc lỗi với bạn (ví dụ: làm hỏng chiếc bút bạn cho mượn) và ấn tượng chung về trải nghiệm đó.",
      r"#Thân bài",
      r"Hoàn cảnh: thời gian, địa điểm, người bạn liên quan.",
      r"Diễn biến: em mượn bút → vô ý làm gãy → giấu bạn → bạn buồn khi phát hiện.",
      r"Cao trào và kết quả: em suy nghĩ, quyết định xin lỗi và đền bạn; bạn tha thứ.",
      r"#Kết bài",
      r"Cảm xúc của em và bài học: biết nhận lỗi, trung thực với bạn bè.",
      r"Vậy dàn ý gồm ba phần, thân bài kể theo trình tự sự việc và có chi tiết tâm trạng của em."])]),
  ]),
 ]),
CH(r"Bài 2. Gõ cửa trái tim", [
  r"Thể loại trọng tâm: <b>thơ có yếu tố tự sự và miêu tả</b>.",
  r"Tiếng Việt: các <b>biện pháp tu từ so sánh, ẩn dụ</b>.",
  r"Viết: <b>đoạn văn ghi lại cảm xúc về một bài thơ</b>.",
 ], [
 U(r"Thơ có yếu tố tự sự, miêu tả", [
   r"<b>Thơ</b> là thể loại văn học có vần, nhịp, dùng ngôn ngữ cô đọng, giàu hình ảnh để bộc lộ cảm xúc. Bài thơ chia thành dòng (câu thơ) và khổ.",
   r"<b>Vần</b>: sự lặp lại phần vần giữa các tiếng; <b>nhịp</b>: chỗ ngắt khi đọc, tạo nhạc điệu.",
   r"<b>Yếu tố tự sự</b>: thơ kể lại một câu chuyện hay sự việc (có nhân vật, lời thoại). <b>Yếu tố miêu tả</b>: tái hiện cảnh vật, con người bằng hình ảnh cụ thể.",
   r"Tự sự và miêu tả giúp cảm xúc trong thơ trở nên cụ thể, sinh động. Ví dụ: <i>Chuyện cổ tích về loài người</i> (Xuân Quỳnh), <i>Mây và sóng</i> (R. Tagore).",
  ], S(360, 120, tree("Thơ", [("Vần, nhịp", "nhạc điệu"), ("Tự sự", "kể chuyện"), ("Miêu tả", "hình ảnh")]), cap="Một số yếu tố của thơ"),
  [(r"Chỉ ra yếu tố tự sự, miêu tả trong bài thơ", r"Tự sự: tìm nhân vật, sự việc, lời thoại; miêu tả: tìm từ ngữ gợi hình, gợi màu sắc, âm thanh.",
    [(r"Trong bài <i>Mây và sóng</i>, yếu tố tự sự được thể hiện như thế nào?", [
      r"Bài thơ có nhân vật: em bé, mẹ, những người sống trên mây và trong sóng.",
      r"Có câu chuyện: người trên mây, trong sóng rủ em bé đi chơi; em bé từ chối vì thương mẹ ở nhà.",
      r"Có lời thoại: lời rủ rê của người trên mây, trong sóng và lời đáp của em bé.",
      r"Vậy bài thơ dùng yếu tố tự sự (nhân vật, sự việc, lời thoại) để làm nổi bật tình yêu thương mẹ của em bé."])]),
  ]),
 U(r"Biện pháp tu từ so sánh và ẩn dụ", [
   r"<b>So sánh</b>: đối chiếu sự vật, sự việc này với sự vật, sự việc khác có nét tương đồng, thường dùng từ <i>như, giống như, là, bằng…</i> Ví dụ: “Trẻ em như búp trên cành”.",
   r"<b>Ẩn dụ</b>: gọi tên sự vật, hiện tượng này bằng tên sự vật, hiện tượng khác có nét tương đồng (so sánh ngầm, không có từ so sánh). Ví dụ: “Người Cha mái tóc bạc” (Bác Hồ).",
   r"Tác dụng: làm cho câu văn, câu thơ giàu hình ảnh, gợi cảm, gây ấn tượng.",
  ], S(360, 110, R(20, 25, 150, 60, "s f1", 8), T(95, 48, "So sánh", "t b"), T(95, 68, "A như B (nói rõ)", "t sm"), R(190, 25, 150, 60, "s f2", 8), T(265, 48, "Ẩn dụ", "t b"), T(265, 68, "gọi A bằng B (ngầm)", "t sm"), cap="Phân biệt so sánh và ẩn dụ"),
  [(r"Nhận diện và nêu tác dụng của so sánh, ẩn dụ", r"Tìm vế được so sánh – từ so sánh – vế dùng để so sánh; ẩn dụ: tìm từ được dùng thay tên sự vật khác. Tác dụng: gợi hình, gợi cảm, nhấn mạnh điều gì.",
    [(r"Chỉ ra và nêu tác dụng của biện pháp tu từ trong câu ca dao: “Công cha như núi Thái Sơn / Nghĩa mẹ như nước trong nguồn chảy ra”.", [
      r"Câu ca dao có từ so sánh “như” ⇒ biện pháp so sánh.",
      r"Công cha được so sánh với núi Thái Sơn (cao lớn, vững chãi); nghĩa mẹ được so sánh với nước trong nguồn (dồi dào, không bao giờ cạn).",
      r"Tác dụng: hình ảnh cụ thể, dễ hiểu; nhấn mạnh công ơn to lớn, vô tận của cha mẹ; nhắc nhở con cái biết hiếu thảo.",
      r"Vậy câu ca dao dùng biện pháp so sánh để ca ngợi công ơn cha mẹ."])]),
  ]),
 U(r"Viết đoạn văn ghi lại cảm xúc về một bài thơ", [
   r"Đoạn văn có ba phần: <b>câu mở đoạn</b> (giới thiệu tên bài thơ, tác giả, cảm xúc chung); <b>các câu thân đoạn</b> (trình bày cảm xúc về nội dung và nghệ thuật, có dẫn chứng); <b>câu kết đoạn</b> (khẳng định lại cảm xúc, ý nghĩa).",
   r"Dùng ngôi thứ nhất (“em”, “tôi”) để thể hiện cảm xúc; trích dẫn câu thơ đặt trong dấu ngoặc kép.",
  ], S(360, 100, boxes([("Mở đoạn", "tên bài, cảm xúc"), ("Thân đoạn", "dẫn chứng"), ("Kết đoạn", "khẳng định")], y=28), cap="Cấu trúc đoạn văn ghi lại cảm xúc"),
  [(r"Viết câu mở đoạn và lập ý cho đoạn văn", r"Câu mở đoạn nêu: tên bài thơ + tác giả + cảm xúc chung. Thân đoạn: chọn 2–3 hình ảnh hoặc câu thơ ấn tượng, nói rõ vì sao em xúc động.",
    [(r"Lập ý cho đoạn văn ghi lại cảm xúc về bài thơ <i>Mây và sóng</i>.", [
      r"#Mở đoạn",
      r"Bài thơ <i>Mây và sóng</i> của Ta-go để lại trong em xúc động sâu sắc về tình yêu thương mẹ của em bé.",
      r"#Thân đoạn",
      r"Cảm xúc về lời rủ rê hấp dẫn của mây và sóng: thế giới kì diệu, vui tươi.",
      r"Cảm xúc về lời từ chối “mẹ mình đang đợi ở nhà”: em bé thương mẹ, vượt qua cám dỗ.",
      r"Cảm xúc về trò chơi “con là mây, mẹ là trăng”, “con là sóng, mẹ là bến bờ”: tình mẹ con ấm áp, bất tận.",
      r"#Kết đoạn",
      r"Bài thơ nhắc em biết trân trọng, yêu thương mẹ hơn.",
      r"Vậy đoạn văn gồm câu mở đoạn, 3 ý thân đoạn có dẫn chứng và câu kết đoạn."])]),
  ]),
 ]),
CH(r"Bài 3. Yêu thương và chia sẻ", [
  r"Thể loại trọng tâm: <b>truyện</b> (truyện ngắn, truyện cổ tích nước ngoài) — nhân vật, lời người kể chuyện, lời nhân vật.",
  r"Tiếng Việt: <b>cụm danh từ</b>.",
 ], [
 U(r"Lời người kể chuyện và lời nhân vật", [
   r"<b>Lời người kể chuyện</b>: thuật lại sự việc, miêu tả nhân vật, cảnh vật trong truyện.",
   r"<b>Lời nhân vật</b>: lời nói trực tiếp của nhân vật, thường đặt sau dấu gạch ngang hoặc trong dấu ngoặc kép.",
   r"Văn bản tiêu biểu: <i>Cô bé bán diêm</i> (An-đéc-xen), <i>Gió lạnh đầu mùa</i> (Thạch Lam) — ca ngợi lòng yêu thương, sự sẻ chia với người nghèo khổ.",
  ], S(360, 110, R(20, 25, 150, 60, "s f1", 8), T(95, 48, "Lời người kể", "t b"), T(95, 68, "thuật, tả sự việc", "t sm"), R(190, 25, 150, 60, "s f2", 8), T(265, 48, "Lời nhân vật", "t b"), T(265, 68, "sau dấu gạch ngang", "t sm"), cap="Hai loại lời trong truyện"),
  [(r"Phân biệt lời người kể và lời nhân vật", r"Câu thuật lại, miêu tả ⇒ lời người kể. Câu nói trực tiếp của nhân vật (có dấu gạch ngang/ngoặc kép) ⇒ lời nhân vật.",
    [(r"Trong truyện <i>Cô bé bán diêm</i>, vì sao em bé quẹt những que diêm? Mỗi lần quẹt diêm em thấy gì?", [
      r"Hoàn cảnh: đêm giao thừa giá rét, em bé không bán được diêm, không dám về nhà, đói và lạnh.",
      r"Em quẹt diêm để sưởi ấm, và để được sống trong mộng tưởng.",
      r"Các lần quẹt diêm: lò sưởi ấm áp; bàn ăn có ngỗng quay; cây thông Nô-en; người bà hiền hậu; cuối cùng là hai bà cháu bay lên trời.",
      r"Các mộng tưởng tương ứng với mong ước: được ấm no, vui vẻ, được yêu thương.",
      r"Vậy em bé quẹt diêm vì rét và khao khát hạnh phúc; truyện thể hiện niềm thương cảm sâu sắc với trẻ em nghèo."])]),
  ]),
 U(r"Cụm danh từ", [
   r"<b>Cụm danh từ</b> gồm danh từ trung tâm và các từ ngữ phụ thuộc đứng trước, đứng sau nó. Ví dụ: “<i>những</i> <b>em bé</b> <i>nghèo khổ ấy</i>”.",
   r"Cấu tạo: <b>phần phụ trước</b> (số lượng: những, các, mọi, một, ba…) – <b>phần trung tâm</b> (danh từ) – <b>phần phụ sau</b> (đặc điểm, vị trí: nghèo khổ, ấy, này, kia…).",
   r"Cụm danh từ diễn tả ý nghĩa đầy đủ, cụ thể hơn một danh từ đơn lẻ.",
  ], S(360, 100, boxes([("Phụ trước", "những, các"), ("Trung tâm", "danh từ"), ("Phụ sau", "ấy, nhỏ bé")], y=28), cap="Cấu tạo của cụm danh từ"),
  [(r"Phân tích cấu tạo cụm danh từ", r"Tìm danh từ trung tâm → các từ đứng trước là phụ trước → các từ đứng sau là phụ sau.",
    [(r"Phân tích cụm danh từ: <i>tất cả những que diêm cuối cùng</i>.", [
      r"Danh từ trung tâm: “que diêm”.",
      r"Phần phụ trước: “tất cả những” (chỉ số lượng).",
      r"Phần phụ sau: “cuối cùng” (chỉ đặc điểm, vị trí).",
      r"Vậy cấu tạo: [tất cả những] – [que diêm] – [cuối cùng]."])]),
   (r"Mở rộng danh từ thành cụm danh từ", r"Thêm từ chỉ số lượng phía trước và từ chỉ đặc điểm, vị trí phía sau danh từ.",
    [(r"Mở rộng danh từ “ngôi nhà” thành cụm danh từ và đặt câu.", [
      r"Thêm phụ trước chỉ số lượng: “những ngôi nhà”.",
      r"Thêm phụ sau chỉ đặc điểm, vị trí: “những ngôi nhà sáng đèn ấy”.",
      r"Đặt câu: “Những ngôi nhà sáng đèn ấy tràn ngập không khí đêm giao thừa.”",
      r"Vậy cụm danh từ “những ngôi nhà sáng đèn ấy” cho thông tin cụ thể hơn danh từ “ngôi nhà”."])]),
  ]),
 ]),
CH(r"Bài 4. Quê hương yêu dấu", [
  r"Thể loại trọng tâm: <b>thơ lục bát</b> và ca dao.",
  r"Tiếng Việt: <b>từ đồng âm, từ đa nghĩa</b>.",
  r"Viết: <b>bài thơ lục bát</b> và <b>đoạn văn ghi lại cảm xúc về một bài thơ lục bát</b>.",
 ], [
 U(r"Thơ lục bát", [
   r"<b>Lục bát</b> là thể thơ truyền thống của dân tộc: các cặp câu gồm một dòng <b>6 tiếng</b> (lục) và một dòng <b>8 tiếng</b> (bát).",
   r"<b>Vần</b>: tiếng thứ 6 dòng lục vần với tiếng thứ 6 dòng bát; tiếng thứ 8 dòng bát vần với tiếng thứ 6 dòng lục tiếp theo.",
   r"<b>Thanh</b>: các tiếng 2, 6, 8 mang thanh bằng; tiếng thứ 4 mang thanh trắc. <b>Nhịp</b> phổ biến: 2/2/2, 4/4.",
   r"Văn bản tiêu biểu: chùm ca dao về quê hương, <i>Việt Nam quê hương ta</i> (Nguyễn Đình Thi).",
  ], S(360, 120, table(25, 20, [["Dòng", "2", "4", "6", "8"], ["Lục (6)", "B", "T", "B", "–"], ["Bát (8)", "B", "T", "B", "B"]], [90, 55, 55, 55, 55]), T(180, 110, "B: thanh bằng · T: thanh trắc", "t sm"), cap="Luật thanh của thơ lục bát"),
  [(r"Nhận biết vần, nhịp thơ lục bát", r"Đếm tiếng từng dòng (6 – 8); tìm tiếng 6 dòng lục và tiếng 6 dòng bát có vần giống nhau; ngắt nhịp chẵn.",
    [(r"Chỉ ra vần và nhịp trong câu ca dao: “Đường vô xứ Nghệ quanh quanh / Non xanh nước biếc như tranh họa đồ”.", [
      r"Dòng 1 có 6 tiếng (lục), dòng 2 có 8 tiếng (bát) ⇒ thể lục bát.",
      r"Vần: tiếng thứ 6 dòng lục “quanh” vần với tiếng thứ 6 dòng bát “tranh” (vần “anh”).",
      r"Nhịp: “Đường vô / xứ Nghệ / quanh quanh” (2/2/2); “Non xanh / nước biếc / như tranh / họa đồ” (2/2/2/2).",
      r"Vậy câu ca dao gieo vần “anh” (quanh – tranh), ngắt nhịp chẵn 2/2/2, gợi vẻ đẹp như tranh của xứ Nghệ."])]),
  ]),
 U(r"Từ đồng âm, từ đa nghĩa", [
   r"<b>Từ đồng âm</b>: những từ phát âm giống nhau nhưng nghĩa hoàn toàn khác nhau, không liên quan. Ví dụ: <i>đường</i> (đi) – <i>đường</i> (ăn).",
   r"<b>Từ đa nghĩa</b>: từ có một nghĩa gốc và một hay nhiều nghĩa chuyển; các nghĩa có liên quan với nhau. Ví dụ: <i>chân</i> (người) – <i>chân</i> bàn – <i>chân</i> núi.",
   r"Dựa vào ngữ cảnh để hiểu đúng nghĩa của từ.",
  ], S(360, 110, R(20, 25, 150, 60, "s f1", 8), T(95, 48, "Đồng âm", "t b"), T(95, 68, "nghĩa không liên quan", "t sm"), R(190, 25, 150, 60, "s f2", 8), T(265, 48, "Đa nghĩa", "t b"), T(265, 68, "nghĩa gốc → chuyển", "t sm"), cap="Phân biệt từ đồng âm và từ đa nghĩa"),
  [(r"Phân biệt từ đồng âm và từ đa nghĩa", r"Xét nghĩa các từ: có nét nghĩa chung (từ gốc chuyển sang) ⇒ đa nghĩa; nghĩa hoàn toàn khác nhau ⇒ đồng âm.",
    [(r"Từ “ngọt” trong các câu sau là từ đồng âm hay từ đa nghĩa? a) Quả cam này rất ngọt. b) Cô giáo nói ngọt ngào. c) Con dao cắt ngọt.", [
      r"Câu a: “ngọt” là vị như vị đường — nghĩa gốc.",
      r"Câu b: “ngọt” chỉ lời nói dễ nghe, dịu dàng — nghĩa chuyển, liên quan đến cảm giác dễ chịu của vị ngọt.",
      r"Câu c: “ngọt” chỉ dao sắc, cắt dễ dàng, êm — nghĩa chuyển, cũng gợi cảm giác dễ chịu.",
      r"Ba nghĩa có liên quan, cùng xuất phát từ nghĩa gốc.",
      r"Vậy “ngọt” là từ đa nghĩa."])]),
  ]),
 ]),
CH(r"Bài 5. Những nẻo đường xứ sở", [
  r"Thể loại trọng tâm: <b>du kí</b> và văn bản kí.",
  r"Viết: <b>bài văn tả cảnh sinh hoạt</b>.",
 ], [
 U(r"Kí và du kí", [
   r"<b>Kí</b> là thể loại văn học ghi chép về người thật, việc thật, chú trọng sự chân thực; người viết thường là người trực tiếp chứng kiến.",
   r"<b>Du kí</b> ghi lại hành trình, những điều mắt thấy tai nghe, cảm xúc của người viết trong chuyến đi đến một vùng đất.",
   r"Người kể thường xưng “tôi”; kết hợp kể, tả và bộc lộ cảm xúc. Văn bản tiêu biểu: <i>Cô Tô</i> (Nguyễn Tuân), <i>Hang Én</i> (Hà My).",
  ], S(360, 100, boxes([("Hành trình", "đi đâu"), ("Quan sát", "thấy, nghe"), ("Cảm xúc", "người viết")], y=28), cap="Đặc điểm của du kí"),
  [(r"Tìm hiểu cảnh vật trong du kí", r"Xác định địa điểm, thời gian → tìm chi tiết miêu tả (màu sắc, âm thanh, hình ảnh so sánh) → nêu cảm xúc của tác giả.",
    [(r"Trong <i>Cô Tô</i>, cảnh mặt trời mọc trên biển được miêu tả như thế nào? Tác giả có tình cảm gì?", [
      r"Thời gian, địa điểm: buổi sáng sau trận bão, tác giả dậy sớm ra đầu mũi đảo ngắm mặt trời mọc.",
      r"Chi tiết: chân trời, ngấn bể sạch như tấm kính; mặt trời nhú lên tròn trĩnh, phúc hậu như lòng đỏ quả trứng thiên nhiên.",
      r"Nghệ thuật: so sánh độc đáo, từ ngữ giàu màu sắc, gợi cảnh rực rỡ, tráng lệ.",
      r"Tình cảm: tác giả say mê, ngợi ca vẻ đẹp thiên nhiên biển đảo quê hương.",
      r"Vậy cảnh mặt trời mọc hiện lên rực rỡ, kì vĩ qua phép so sánh; thể hiện tình yêu thiên nhiên, đất nước của tác giả."])]),
  ]),
 U(r"Viết bài văn tả cảnh sinh hoạt", [
   r"<b>Cảnh sinh hoạt</b> là cảnh con người hoạt động trong một không gian, thời gian cụ thể (phiên chợ, buổi lao động, giờ ra chơi…).",
   r"Bố cục: <b>Mở bài</b> giới thiệu cảnh, thời gian, địa điểm; <b>Thân bài</b> tả bao quát rồi tả cụ thể (không gian, con người, hoạt động, âm thanh, màu sắc); <b>Kết bài</b> cảm nghĩ.",
   r"Trình tự tả: theo thời gian (trước – trong – sau) hoặc theo không gian (xa – gần, ngoài – trong).",
  ], S(360, 100, boxes([("Bao quát", "không gian"), ("Cụ thể", "người, việc"), ("Cảm nghĩ", "ấn tượng")], y=28), cap="Trình tự tả cảnh sinh hoạt"),
  [(r"Lập dàn ý bài văn tả cảnh sinh hoạt", r"Chọn cảnh → xác định trình tự tả → liệt kê chi tiết về con người, hoạt động, âm thanh, màu sắc → cảm nghĩ.",
    [(r"Lập dàn ý cho đề: <i>Tả cảnh giờ ra chơi ở trường em</i>.", [
      r"#Mở bài",
      r"Giới thiệu giờ ra chơi ở trường em — khoảng thời gian vui nhất trong buổi học.",
      r"#Thân bài",
      r"Tả bao quát: tiếng trống vang lên, học sinh ùa ra sân, sân trường rộn ràng, nắng sớm, hàng cây xanh mát.",
      r"Tả cụ thể theo không gian: nhóm bạn nhảy dây, đá cầu ở giữa sân; nhóm đọc sách dưới gốc cây; các bạn trò chuyện ở hành lang.",
      r"Âm thanh, màu sắc: tiếng cười nói, tiếng reo hò; áo trắng, khăn quàng đỏ.",
      r"Kết thúc: tiếng trống vào lớp, sân trường trở lại yên tĩnh.",
      r"#Kết bài",
      r"Cảm nghĩ: giờ ra chơi giúp em thư giãn, gắn bó với bạn bè và mái trường.",
      r"Vậy dàn ý tả theo trình tự thời gian kết hợp không gian, có chi tiết hoạt động và âm thanh, màu sắc."])]),
  ]),
 ]),
CH(r"Bài 6. Chuyện kể về những người anh hùng", [
  r"Thể loại trọng tâm: <b>truyền thuyết</b>.",
  r"Viết: <b>bài văn kể lại một truyền thuyết</b>.",
 ], [
 U(r"Truyền thuyết", [
   r"<b>Truyền thuyết</b> là loại truyện dân gian kể về các sự kiện, nhân vật lịch sử hoặc liên quan đến lịch sử, có nhiều yếu tố <b>kì ảo</b>.",
   r"Nhân vật chính thường có xuất thân, tài năng phi thường, lập chiến công lớn cho cộng đồng. Truyện thể hiện thái độ, cách đánh giá của nhân dân với sự kiện, nhân vật lịch sử.",
   r"Thường gắn với phong tục, lễ hội, địa danh, dấu tích còn lại (ví dụ: làng Cháy, tre đằng ngà, hội Gióng).",
   r"Văn bản tiêu biểu: <i>Thánh Gióng</i>, <i>Sơn Tinh, Thủy Tinh</i>.",
  ], S(360, 120, tree("Truyền thuyết", [("Nhân vật", "phi thường"), ("Yếu tố kì ảo", "hoang đường"), ("Dấu tích", "lễ hội, địa danh")]), cap="Đặc điểm của truyền thuyết"),
  [(r"Tìm chi tiết kì ảo và nêu ý nghĩa", r"Tìm chi tiết không có thật ngoài đời → nêu tác dụng: tô đậm vẻ phi thường của nhân vật, thể hiện ước mơ, niềm tin của nhân dân.",
    [(r"Nêu các chi tiết kì ảo về sự ra đời và lớn lên của Thánh Gióng. Các chi tiết đó có ý nghĩa gì?", [
      r"Sự ra đời: bà mẹ ướm chân vào vết chân to lạ ngoài đồng rồi thụ thai, mười hai tháng mới sinh ra Gióng.",
      r"Lên ba tuổi vẫn không biết nói, biết cười, chẳng biết đi.",
      r"Nghe sứ giả tìm người đánh giặc thì cất tiếng nói; sau đó lớn nhanh như thổi, vươn vai thành tráng sĩ.",
      r"Ý nghĩa: Gióng là người anh hùng phi thường; sức mạnh được nuôi dưỡng bởi cả làng (bà con góp gạo nuôi Gióng) — thể hiện sức mạnh đoàn kết của nhân dân khi đất nước bị xâm lăng.",
      r"Vậy các chi tiết kì ảo tô đậm vẻ phi thường của Gióng và ca ngợi tinh thần yêu nước, đoàn kết chống giặc."])]),
   (r"Giải thích hiện tượng tự nhiên qua truyền thuyết", r"Xác định hiện tượng được giải thích → chỉ ra nhân vật, sự việc tượng trưng → nêu ước mơ của người xưa.",
    [(r"Truyện <i>Sơn Tinh, Thủy Tinh</i> giải thích hiện tượng tự nhiên nào và thể hiện mong ước gì?", [
      r"Hiện tượng: hằng năm Thủy Tinh dâng nước đánh Sơn Tinh ⇒ giải thích hiện tượng lũ lụt hằng năm ở đồng bằng Bắc Bộ.",
      r"Thủy Tinh tượng trưng cho sức mạnh của mưa lũ; Sơn Tinh tượng trưng cho sức mạnh của nhân dân đắp đê chống lũ.",
      r"Sơn Tinh luôn thắng ⇒ thể hiện ước mơ chế ngự thiên tai và ca ngợi công cuộc trị thủy của người Việt cổ.",
      r"Vậy truyện giải thích hiện tượng lũ lụt và thể hiện khát vọng chiến thắng thiên tai."])]),
  ]),
 U(r"Viết bài văn kể lại một truyền thuyết", [
   r"Kể lại truyền thuyết bằng lời văn của em, dùng <b>ngôi thứ ba</b>; giữ đúng các sự việc chính và chi tiết kì ảo tiêu biểu.",
   r"Bố cục: <b>Mở bài</b> giới thiệu truyện, nhân vật; <b>Thân bài</b> kể các sự việc theo trình tự; <b>Kết bài</b> kết thúc truyện và nêu ý nghĩa hoặc cảm nghĩ.",
  ], S(360, 100, boxes([("Sự việc 1", "ra đời"), ("Sự việc 2", "lập công"), ("Kết thúc", "dấu tích")], y=28), cap="Kể theo trình tự các sự việc chính"),
  [(r"Tóm tắt sự việc chính của truyền thuyết", r"Liệt kê các sự việc theo trình tự mở đầu – diễn biến – kết thúc; mỗi sự việc một câu ngắn.",
    [(r"Tóm tắt các sự việc chính của truyện <i>Thánh Gióng</i> để chuẩn bị kể lại.", [
      r"Sự ra đời kì lạ của Gióng; lên ba vẫn không biết nói, cười, đi.",
      r"Giặc Ân xâm lược; Gióng cất tiếng nói nhận lời đi đánh giặc, xin ngựa sắt, roi sắt, áo giáp sắt.",
      r"Gióng lớn nhanh như thổi, bà con góp gạo nuôi; Gióng vươn vai thành tráng sĩ.",
      r"Gióng đánh tan giặc; roi sắt gãy thì nhổ tre bên đường quật giặc.",
      r"Thắng giặc, Gióng cởi áo giáp sắt, cưỡi ngựa bay về trời; vua phong Phù Đổng Thiên Vương.",
      r"Dấu tích: tre đằng ngà, ao hồ liên tiếp, làng Cháy.",
      r"Vậy truyện có 6 sự việc chính; khi kể cần giữ đủ và đúng trình tự này."])]),
  ]),
 ]),
CH(r"Bài 7. Thế giới cổ tích", [
  r"Thể loại trọng tâm: <b>truyện cổ tích</b>.",
  r"Tiếng Việt: <b>trạng ngữ</b>.",
  r"Viết: <b>bài văn kể lại một truyện cổ tích</b>.",
 ], [
 U(r"Truyện cổ tích", [
   r"<b>Truyện cổ tích</b> là loại truyện dân gian kể về số phận của những kiểu nhân vật quen thuộc: người mồ côi, người em, người dũng sĩ, người thông minh…",
   r"Thường có yếu tố kì ảo, cốt truyện xoay quanh xung đột thiện – ác; kết thúc có hậu: người tốt được đền đáp, kẻ ác bị trừng trị.",
   r"Thể hiện ước mơ của nhân dân về công bằng, lẽ phải và cái thiện chiến thắng cái ác. Văn bản tiêu biểu: <i>Thạch Sanh</i>, <i>Cây khế</i>, <i>Vua chích chòe</i>.",
  ], S(360, 110, R(20, 25, 150, 60, "s f1", 8), T(95, 48, "Cái thiện", "t b"), T(95, 68, "được đền đáp", "t sm"), R(190, 25, 150, 60, "s f2", 8), T(265, 48, "Cái ác", "t b"), T(265, 68, "bị trừng trị", "t sm"), L(170, 55, 190, 55, "s a"), cap="Xung đột thiện – ác trong truyện cổ tích"),
  [(r"Phân tích nhân vật trong truyện cổ tích", r"Đối chiếu hai tuyến nhân vật (thiện – ác) qua hành động, lời nói → nêu kết cục → nêu ước mơ của nhân dân.",
    [(r"So sánh nhân vật Thạch Sanh và Lý Thông. Kết thúc truyện thể hiện điều gì?", [
      r"Thạch Sanh: mồ côi, nghèo, thật thà, dũng cảm (diệt chằn tinh, đại bàng), nhân hậu (tha tội cho mẹ con Lý Thông, thết đãi quân mười tám nước).",
      r"Lý Thông: gian xảo, tham lam, vong ân bội nghĩa (lừa Thạch Sanh đi chết thay, cướp công).",
      r"Kết thúc: Thạch Sanh được kết hôn với công chúa, lên ngôi vua; mẹ con Lý Thông bị sét đánh chết, hóa kiếp bọ hung.",
      r"Kết thúc có hậu thể hiện quan niệm “ở hiền gặp lành”, ước mơ công lí: cái thiện chiến thắng cái ác.",
      r"Vậy Thạch Sanh đại diện cho cái thiện, Lý Thông cho cái ác; kết thúc truyện thể hiện ước mơ công bằng của nhân dân."])]),
  ]),
 U(r"Trạng ngữ", [
   r"<b>Trạng ngữ</b> là thành phần phụ của câu, nêu thông tin về <b>thời gian, nơi chốn, nguyên nhân, mục đích, phương tiện</b>… của sự việc.",
   r"Trạng ngữ thường đứng đầu câu, ngăn cách với nòng cốt câu bằng dấu phẩy; cũng có thể đứng giữa hoặc cuối câu.",
   r"Ví dụ: “<i>Ngày xưa</i>, ở quận Cao Bình có hai vợ chồng già.” (trạng ngữ chỉ thời gian).",
  ], S(360, 100, boxes([("Trạng ngữ", "khi nào? ở đâu?"), ("Chủ ngữ", "ai?"), ("Vị ngữ", "làm gì?")], y=28), cap="Vị trí thường gặp của trạng ngữ"),
  [(r"Xác định trạng ngữ và ý nghĩa", r"Tìm bộ phận đứng trước dấu phẩy trả lời câu hỏi khi nào, ở đâu, vì sao, để làm gì → xác định ý nghĩa.",
    [(r"Tìm trạng ngữ và cho biết ý nghĩa: “Vì tham lam, người anh bị rơi xuống biển.”", [
      r"Nòng cốt câu: “người anh (CN) / bị rơi xuống biển (VN)”.",
      r"Bộ phận phụ đứng đầu câu, trước dấu phẩy: “Vì tham lam”.",
      r"Bộ phận này trả lời câu hỏi “Vì sao người anh bị rơi xuống biển?”.",
      r"Vậy trạng ngữ là “Vì tham lam”, chỉ nguyên nhân."])]),
  ]),
 ]),
CH(r"Bài 8. Khác biệt và gần gũi", [
  r"Thể loại trọng tâm: <b>văn bản nghị luận</b>.",
  r"Tiếng Việt: <b>từ Hán Việt</b>.",
  r"Viết: <b>bài văn trình bày ý kiến về một hiện tượng</b> trong đời sống.",
 ], [
 U(r"Văn bản nghị luận", [
   r"<b>Văn bản nghị luận</b> nhằm thuyết phục người đọc, người nghe về một vấn đề.",
   r"Các yếu tố: <b>ý kiến</b> (quan điểm của người viết), <b>lí lẽ</b> (lời giải thích, lập luận vì sao ý kiến đúng), <b>bằng chứng</b> (ví dụ, số liệu, sự việc cụ thể chứng minh cho lí lẽ).",
   r"Ý kiến – lí lẽ – bằng chứng phải chặt chẽ, phù hợp với nhau.",
  ], S(360, 100, boxes([("Ý kiến", "quan điểm"), ("Lí lẽ", "giải thích"), ("Bằng chứng", "ví dụ, số liệu")], y=28), cap="Ba yếu tố của văn bản nghị luận"),
  [(r"Phân biệt ý kiến, lí lẽ, bằng chứng", r"Ý kiến: câu nêu quan điểm (nên, cần, đúng/sai). Lí lẽ: câu giải thích vì sao. Bằng chứng: ví dụ, số liệu, sự việc cụ thể.",
    [(r"Xác định ý kiến, lí lẽ, bằng chứng: “Đọc sách rất có ích. Sách giúp ta mở rộng hiểu biết và rèn luyện tư duy. Nhiều nhà khoa học như Ê-đi-xơn từng tự học qua sách.”", [
      r"Câu “Đọc sách rất có ích” nêu quan điểm của người viết ⇒ ý kiến.",
      r"Câu “Sách giúp ta mở rộng hiểu biết và rèn luyện tư duy” giải thích vì sao đọc sách có ích ⇒ lí lẽ.",
      r"Câu “Nhiều nhà khoa học như Ê-đi-xơn từng tự học qua sách” là ví dụ cụ thể ⇒ bằng chứng.",
      r"Vậy đoạn văn có đủ ba yếu tố: ý kiến – lí lẽ – bằng chứng."])]),
  ]),
 U(r"Từ Hán Việt", [
   r"<b>Từ Hán Việt</b> là từ mượn từ tiếng Hán, đọc theo cách phát âm của người Việt. Mỗi tiếng Hán Việt (yếu tố Hán Việt) thường có nghĩa riêng.",
   r"Một số yếu tố: <i>thiên</i> (trời), <i>địa</i> (đất), <i>gia</i> (nhà), <i>nhân</i> (người), <i>quốc</i> (nước), <i>thủy</i> (nước), <i>sơn</i> (núi), <i>hải</i> (biển).",
   r"Dùng từ Hán Việt tạo sắc thái trang trọng; nhưng không nên lạm dụng khi có từ thuần Việt phù hợp.",
  ], S(360, 120, table(30, 20, [["Yếu tố", "Nghĩa", "Từ ví dụ"], ["gia", "nhà", "gia đình"], ["sơn", "núi", "sơn hà"], ["hải", "biển", "hải quân"]], [80, 100, 120]), cap="Một số yếu tố Hán Việt thường gặp"),
  [(r"Giải nghĩa từ Hán Việt", r"Tách từ thành các yếu tố → nêu nghĩa từng yếu tố → ghép lại thành nghĩa của từ.",
    [(r"Giải nghĩa các từ: <i>thiên nhiên</i>, <i>quốc gia</i>, <i>hải đảo</i>.", [
      r"Thiên nhiên: “thiên” (trời) + “nhiên” (tự nhiên, vốn có) ⇒ toàn bộ thế giới tự nhiên vốn có, không do con người tạo ra.",
      r"Quốc gia: “quốc” (nước) + “gia” (nhà) ⇒ đất nước, nước nhà.",
      r"Hải đảo: “hải” (biển) + “đảo” (đảo) ⇒ các đảo ngoài biển.",
      r"Vậy nghĩa của từ Hán Việt được hiểu qua nghĩa của các yếu tố cấu tạo nên nó."])]),
  ]),
 U(r"Viết bài văn trình bày ý kiến về một hiện tượng", [
   r"Bài văn nêu rõ <b>hiện tượng</b> cần bàn, <b>ý kiến</b> của người viết, dùng <b>lí lẽ, bằng chứng</b> để thuyết phục.",
   r"Bố cục: <b>Mở bài</b> nêu hiện tượng và ý kiến; <b>Thân bài</b> nêu biểu hiện, nguyên nhân, tác hại/lợi ích, giải pháp (mỗi ý có lí lẽ, bằng chứng); <b>Kết bài</b> khẳng định lại ý kiến.",
  ], S(360, 100, boxes([("Biểu hiện", ""), ("Vì sao?", "nguyên nhân"), ("Tác hại", ""), ("Giải pháp", "")], y=30, w=84, gap=6), cap="Các ý chính của thân bài"),
  [(r"Lập dàn ý bài văn trình bày ý kiến", r"Nêu hiện tượng → ý kiến của em → biểu hiện → nguyên nhân → tác hại hoặc lợi ích → giải pháp → khẳng định.",
    [(r"Lập dàn ý: <i>Ý kiến của em về hiện tượng học sinh nghiện trò chơi điện tử</i>.", [
      r"#Mở bài",
      r"Nêu hiện tượng nhiều học sinh mải mê chơi trò chơi điện tử; ý kiến: đây là hiện tượng đáng lo ngại cần khắc phục.",
      r"#Thân bài",
      r"Biểu hiện: chơi nhiều giờ liền, bỏ bê học tập, thức khuya.",
      r"Nguyên nhân: trò chơi hấp dẫn, thiếu hoạt động vui chơi lành mạnh, thiếu sự quan tâm của gia đình.",
      r"Tác hại: ảnh hưởng sức khỏe (mắt, giấc ngủ), sa sút học tập, xa cách gia đình, bạn bè.",
      r"Giải pháp: tự đặt giới hạn thời gian chơi, tham gia thể thao, câu lạc bộ; gia đình và nhà trường cùng quan tâm.",
      r"#Kết bài",
      r"Khẳng định: cần sử dụng trò chơi điện tử hợp lí để không ảnh hưởng đến học tập và sức khỏe.",
      r"Vậy dàn ý gồm hiện tượng, ý kiến và 4 ý thân bài (biểu hiện – nguyên nhân – tác hại – giải pháp)."])]),
  ]),
 ]),
CH(r"Bài 9. Trái Đất – ngôi nhà chung", [
  r"Thể loại trọng tâm: <b>văn bản thông tin</b>.",
  r"Tiếng Việt: <b>mở rộng thành phần chính của câu bằng cụm từ</b>.",
  r"Viết: <b>biên bản</b> về một cuộc họp, thảo luận; <b>tóm tắt văn bản bằng sơ đồ</b>.",
 ], [
 U(r"Văn bản thông tin", [
   r"<b>Văn bản thông tin</b> cung cấp thông tin về sự vật, sự việc, hiện tượng một cách khách quan, chính xác.",
   r"Văn bản thông tin thường có: nhan đề, sa-pô (đoạn tóm tắt), đề mục, các đoạn văn, <b>phương tiện phi ngôn ngữ</b> (hình ảnh, sơ đồ, bảng biểu, số liệu).",
   r"Văn bản thuật lại một sự kiện thường kể theo trình tự thời gian. Văn bản tiêu biểu: <i>Trái Đất – cái nôi của sự sống</i>, <i>Các loài chung sống với nhau như thế nào?</i>",
  ], S(360, 120, R(90, 10, 180, 22, "s f1", 4), T(180, 26, "Nhan đề", "t b"), R(90, 38, 180, 18, "s f2", 4), T(180, 51, "Sa-pô", "t sm"), R(90, 62, 110, 50, "s", 4), T(145, 80, "Đề mục +", "t sm"), T(145, 96, "đoạn văn", "t sm"), R(206, 62, 64, 50, "s f1", 4), T(238, 90, "Hình ảnh", "t sm"), cap="Cấu trúc thường gặp của văn bản thông tin"),
  [(r"Xác định thông tin chính và tác dụng của phương tiện phi ngôn ngữ", r"Đọc nhan đề, sa-pô, đề mục → tìm thông tin chính mỗi phần → xét hình ảnh, số liệu bổ sung điều gì.",
    [(r"Văn bản <i>Trái Đất – cái nôi của sự sống</i> cung cấp những thông tin chính nào? Tác dụng của hình ảnh minh họa trong văn bản?", [
      r"Thông tin về vị trí của Trái Đất trong hệ Mặt Trời và điều kiện thuận lợi cho sự sống (nước, khí quyển, nhiệt độ).",
      r"Thông tin về sự sống đa dạng trên Trái Đất: thực vật, động vật, con người.",
      r"Thông tin về thực trạng: Trái Đất đang bị con người tàn phá, ô nhiễm; lời kêu gọi bảo vệ Trái Đất.",
      r"Hình ảnh minh họa giúp thông tin trực quan, dễ hiểu, hấp dẫn hơn.",
      r"Vậy văn bản cung cấp thông tin khoa học về Trái Đất và kêu gọi bảo vệ ngôi nhà chung; hình ảnh giúp minh họa sinh động."])]),
  ]),
 U(r"Mở rộng thành phần chính của câu bằng cụm từ", [
   r"Chủ ngữ, vị ngữ có thể là một từ hoặc một <b>cụm từ</b> (cụm danh từ, cụm động từ, cụm tính từ).",
   r"<b>Cụm động từ</b>: động từ trung tâm + các từ phụ (đã, đang, sẽ, vẫn… / đối tượng, địa điểm). <b>Cụm tính từ</b>: tính từ trung tâm + các từ phụ (rất, hơi, lắm, quá…).",
   r"Mở rộng thành phần chính bằng cụm từ giúp câu cung cấp thông tin đầy đủ, cụ thể hơn.",
  ], S(360, 110, T(180, 30, "Mưa rơi.", "t b"), Ar(180, 40, 180, 62), T(180, 85, "Những cơn mưa đầu mùa / đang rơi lộp độp trên mái nhà.", "t sm"), cap="Mở rộng chủ ngữ và vị ngữ bằng cụm từ"),
  [(r"Mở rộng chủ ngữ, vị ngữ", r"Thay chủ ngữ là danh từ bằng cụm danh từ; thay vị ngữ là động từ/tính từ bằng cụm động từ/cụm tính từ.",
    [(r"Mở rộng thành phần chính trong câu: “Rừng cháy.”", [
      r"Câu gốc: chủ ngữ “Rừng” (danh từ), vị ngữ “cháy” (động từ).",
      r"Mở rộng chủ ngữ thành cụm danh từ: “Nhiều cánh rừng nguyên sinh”.",
      r"Mở rộng vị ngữ thành cụm động từ: “đang bị cháy dữ dội vì nắng nóng kéo dài”.",
      r"Câu mới: “Nhiều cánh rừng nguyên sinh đang bị cháy dữ dội vì nắng nóng kéo dài.”",
      r"Vậy câu sau khi mở rộng cho biết cụ thể hơn về đối tượng và mức độ, nguyên nhân của sự việc."])]),
  ]),
 U(r"Viết biên bản", [
   r"<b>Biên bản</b> là văn bản ghi lại chính xác diễn biến, kết quả một cuộc họp, sự việc.",
   r"Các phần: <b>Quốc hiệu, tiêu ngữ</b>; tên biên bản; thời gian, địa điểm; thành phần tham dự (chủ trì, thư kí); <b>diễn biến, kết quả</b>; thời gian kết thúc; chữ kí của chủ trì và thư kí.",
   r"Yêu cầu: ghi trung thực, chính xác, ngắn gọn; không bày tỏ cảm xúc cá nhân.",
  ], S(360, 130, R(80, 8, 200, 116, "s", 4), T(180, 24, "CỘNG HÒA XHCN VIỆT NAM", "t sm"), T(180, 40, "BIÊN BẢN HỌP LỚP", "t b"), *[L(115, 55 + i * 14, 245, 55 + i * 14, "s") for i in range(4)], T(140, 116, "Chủ trì", "t sm"), T(220, 116, "Thư kí", "t sm"), cap="Hình thức một biên bản"),
  [(r"Ghi biên bản cuộc họp", r"Ghi đủ thông tin mở đầu → ghi diễn biến theo trình tự các ý kiến → ghi kết luận, kết quả → kí tên.",
    [(r"Nêu các nội dung cần ghi trong <i>Biên bản họp lớp bàn về kế hoạch trồng cây xanh</i>.", [
      r"#Phần mở đầu",
      r"Quốc hiệu, tiêu ngữ; tên biên bản; thời gian, địa điểm họp; thành phần: lớp 6A, chủ trì là lớp trưởng, thư kí là một bạn trong lớp.",
      r"#Phần nội dung",
      r"Lớp trưởng nêu mục đích cuộc họp; các bạn phát biểu ý kiến (loại cây, vị trí trồng, phân công).",
      r"Kết luận: thời gian trồng, số cây, phân công nhóm chuẩn bị dụng cụ, chăm sóc.",
      r"#Phần kết thúc",
      r"Thời gian kết thúc cuộc họp; chữ kí của chủ trì và thư kí.",
      r"Vậy biên bản ghi đủ ba phần, trung thực theo diễn biến cuộc họp."])]),
  ]),
 ]),
CH(r"Bài 10. Cuốn sách tôi yêu (ôn tập)", [
  r"Ôn tập, củng cố kĩ năng đọc các thể loại đã học: truyện, thơ, kí, văn bản nghị luận, văn bản thông tin.",
  r"Thực hành giới thiệu, chia sẻ về một cuốn sách yêu thích.",
 ], [
 U(r"Giới thiệu một cuốn sách yêu thích", [
   r"Khi giới thiệu sách cần nêu: tên sách, tác giả, thể loại; nội dung chính; nhân vật hoặc chi tiết ấn tượng; điều em học được; lời khuyên đọc.",
   r"Kết hợp nói rõ ràng, mạch lạc với cử chỉ, ánh mắt; có thể dùng hình ảnh bìa sách, sơ đồ tóm tắt.",
  ], S(360, 110, R(40, 15, 70, 90, "s f1", 4), T(75, 60, "Sách", "t b"), Ar(115, 60, 150, 60), R(155, 20, 180, 80, "s f2", 8), T(245, 42, "Tên – tác giả", "t sm"), T(245, 60, "Nội dung chính", "t sm"), T(245, 78, "Bài học – lời khuyên", "t sm"), cap="Dàn ý giới thiệu một cuốn sách"),
  [(r"Lập dàn ý giới thiệu sách", r"Mở đầu: chào, giới thiệu tên sách. Nội dung: tóm tắt, chi tiết ấn tượng, ý nghĩa. Kết thúc: lời khuyên đọc, cảm ơn.",
    [(r"Lập dàn ý giới thiệu cuốn <i>Dế Mèn phiêu lưu kí</i> (Tô Hoài).", [
      r"#Mở đầu",
      r"Chào các bạn; giới thiệu cuốn <i>Dế Mèn phiêu lưu kí</i> của nhà văn Tô Hoài — truyện đồng thoại nổi tiếng của văn học thiếu nhi Việt Nam.",
      r"#Nội dung",
      r"Tóm tắt: hành trình phiêu lưu của Dế Mèn, từ chàng dế kiêu căng thành người biết sống vì lẽ phải, mơ ước thế giới hòa bình.",
      r"Chi tiết ấn tượng: bài học đường đời đầu tiên sau cái chết của Dế Choắt; tình bạn với Dế Trũi.",
      r"Ý nghĩa: bài học về lòng khiêm tốn, tình bạn, tinh thần dũng cảm.",
      r"#Kết thúc",
      r"Khuyên các bạn tìm đọc; cảm ơn mọi người đã lắng nghe.",
      r"Vậy dàn ý gồm ba phần, phần nội dung có tóm tắt, chi tiết ấn tượng và ý nghĩa."])]),
  ]),
 ]),
]

G = {"6": G6}
