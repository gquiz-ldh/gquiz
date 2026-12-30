# Sổ tay Ngữ văn 12 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Ngữ văn"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

# (hàm vẽ chép từ ks_van11.py, chỉnh nhẹ)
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
def outline(parts, cap, w=340):
    # dàn ý: [(tiêu đề, mô tả)] xếp dọc
    h = len(parts) * 34 + 16; out = ""
    for i, (a, b) in enumerate(parts):
        y = 8 + i * 34
        out += R(10, y, w, 28, "s f1" if i % 2 == 0 else "s f2", 6) + T(20, y + 19, a, "t b", "start") + T(106, y + 19, b, "t sm", "start")
    return S(360, h, out, cap=cap)
def vs(left, right, mid, cap, rows=3):
    # so sánh hai cột: left/right = (tiêu đề, [dòng]), mid = nhãn giữa
    h = 44 + rows * 20 + 14; out = R(10, 8, 150, h - 16, "s f1", 8) + R(200, 8, 150, h - 16, "s f2", 8)
    out += T(85, 28, left[0], "t b") + T(275, 28, right[0], "t b") + T(180, h / 2 + 4, mid, "t a")
    for i, s in enumerate(left[1]): out += T(85, 52 + i * 20, s, "t sm")
    for i, s in enumerate(right[1]): out += T(275, 52 + i * 20, s, "t sm")
    return S(360, h, out, cap=cap)

G12 = []

# ======================= TẬP MỘT =======================
G12 += [
CH(r"Bài 1. Khả năng lớn lao của tiểu thuyết", [
  r"Đọc: <i>Xuân Tóc Đỏ cứu quốc</i> (trích <i>Số đỏ</i> – Vũ Trọng Phụng), <i>Nỗi buồn chiến tranh</i> (trích – Bảo Ninh); thực hành đọc <i>Trên xuồng cứu nạn</i> (trích <i>Cuộc đời của Pi</i> – Y. Mác-tên).",
  r"Kiến thức trọng tâm: đặc trưng <b>tiểu thuyết</b> (dung lượng lớn, bức tranh đời sống rộng, nhân vật phức tạp); tiểu thuyết <b>trào phúng</b> và tiểu thuyết <b>hiện đại</b> (kết cấu phi tuyến, dòng ý thức, đa điểm nhìn).",
  r"Tiếng Việt: biện pháp tu từ <b>nói mỉa</b>, <b>nghịch ngữ</b>. Viết: <b>nghị luận so sánh, đánh giá hai tác phẩm truyện</b>; Nói và nghe: trình bày kết quả so sánh hai tác phẩm truyện.",
 ], [
 U(r"Tiểu thuyết và khả năng lớn lao của tiểu thuyết", [
   r"<b>Tiểu thuyết</b> là thể loại tự sự cỡ lớn, có khả năng phản ánh hiện thực đời sống ở <b>phạm vi rộng</b> (nhiều số phận, nhiều tầng lớp, một thời đại) và khám phá <b>chiều sâu đời sống cá nhân</b> (tâm lí, ý thức, những bí ẩn bên trong con người). Đó là “khả năng lớn lao” mà bài học hướng tới.",
   r"Các yếu tố cần chú ý: <b>cốt truyện</b> (có thể nhiều tuyến), <b>nhân vật</b> (thường phức tạp, phát triển, có khi là “nhân vật – loại”), <b>người kể chuyện và điểm nhìn</b>, <b>không gian – thời gian</b>, <b>ngôn ngữ, giọng điệu</b> (trào phúng, trữ tình, triết lí…).",
   r"<b>Tiểu thuyết trào phúng</b> dùng tiếng cười để phơi bày cái xấu, cái lố bịch (thủ pháp phóng đại, tương phản, giễu nhại). <b>Tiểu thuyết hiện đại</b> (thế kỉ XX) hay phá vỡ trình tự thời gian, đan xen hiện tại – hồi ức, dùng <b>dòng ý thức</b>, độc thoại nội tâm, đa điểm nhìn.",
   r"Lưu ý hay nhầm: dung lượng lớn không phải là dấu hiệu duy nhất; điều cốt lõi là tiểu thuyết tái hiện đời sống trong quá trình vận động, nhìn con người như một thế giới chưa hoàn tất. Khi đọc đoạn trích phải đặt nó trong toàn bộ tác phẩm.",
  ], tr("Tiểu thuyết", [("Bức tranh", "đời sống rộng"), ("Nhân vật", "phức tạp, sâu"), ("Kết cấu", "tuyến tính / phi"), ("Giọng điệu", "trào phúng…")], "Các phương diện cần phân tích khi đọc tiểu thuyết", w=82),
  [(r"Nhận diện đặc trưng tiểu thuyết qua một đoạn trích", r"Xác định bối cảnh, nhân vật, sự kiện chính → người kể, điểm nhìn → cách tổ chức thời gian → giọng điệu → chỉ ra đoạn trích cho thấy bức tranh đời sống / chiều sâu con người như thế nào.",
    [(r"Một đoạn tiểu thuyết kể về người lính sau chiến tranh, liên tục chuyển từ hiện tại sang kí ức chiến trường, xen những dòng suy tư đứt nối. Đoạn trích thể hiện đặc trưng nào của tiểu thuyết hiện đại?", [
      r"Thời gian không theo trình tự tuyến tính mà đan xen hiện tại – quá khứ ⇒ kết cấu phi tuyến.",
      r"Những suy tư đứt nối, liên tưởng tự do ⇒ kĩ thuật dòng ý thức, độc thoại nội tâm.",
      r"Trọng tâm là thế giới bên trong của nhân vật (chấn thương, kí ức) ⇒ khám phá chiều sâu con người cá nhân.",
      r"Vậy đoạn trích thể hiện kết cấu phi tuyến, dòng ý thức và khả năng khám phá nội tâm — đặc trưng của tiểu thuyết hiện đại."])]),
  ]),
 U(r"Xuân Tóc Đỏ cứu quốc (trích Số đỏ – Vũ Trọng Phụng)", [
   r"<b>Vũ Trọng Phụng</b> (1912–1939), “ông vua phóng sự đất Bắc”, cây bút hiện thực trào phúng xuất sắc. <i>Số đỏ</i> (đăng báo 1936, in sách 1938) là tiểu thuyết trào phúng đặc sắc bậc nhất văn học Việt Nam, đả kích phong trào “Âu hoá”, “thể thao”, “cải cách xã hội” giả dối của xã hội thành thị trước 1945.",
   r"Đoạn trích ở phần cuối tác phẩm: Xuân Tóc Đỏ — vốn là kẻ lưu manh, nhờ “số đỏ” mà leo lên làm “nhà cải cách”, “đốc tờ”, “danh thủ quần vợt” — được cử đấu quần vợt với các đấu thủ Xiêm. Vì được ra hiệu phải thua để giữ “hoà khí” giữa hai nước, Xuân thua; đám đông la ó, rồi Xuân lên diễn thuyết, biến trận thua thành sự <b>“hi sinh vì nước”</b> và được tôn là anh hùng <b>“cứu quốc”</b>.",
   r"Nghệ thuật trào phúng: <b>tình huống trớ trêu</b> (thua mà thành anh hùng), <b>phóng đại</b>, <b>giễu nhại</b> ngôn ngữ chính trị, đạo đức rỗng tuếch; <b>tương phản</b> giữa danh nghĩa cao cả và bản chất tầm thường. Tiếng cười vạch trần sự lố lăng của xã hội “thượng lưu” và trò bịp chính trị đương thời.",
   r"Lưu ý: “cứu quốc” trong nhan đề là cách nói mỉa — cụm từ cao cả được đặt vào việc nhảm nhí, tạo tiếng cười châm biếm sâu cay.",
  ], bx([("Xuân thua", "được ra hiệu thua"), ("Bị la ó", "đám đông phẫn nộ"), ("Diễn thuyết", "thành “cứu quốc”")], "Mạch sự kiện và tình huống trớ trêu trong đoạn trích", w=104),
  [(r"Phân tích tình huống và tiếng cười trào phúng", r"Tóm tắt tình huống → chỉ ra mâu thuẫn trào phúng (danh – thực, bề ngoài – bản chất) → thủ pháp (phóng đại, tương phản, giễu nhại, nói mỉa) → đối tượng bị đả kích → ý nghĩa.",
    [(r"Vì sao tình huống Xuân Tóc Đỏ thua trận mà được tôn vinh là “cứu quốc” tạo nên tiếng cười trào phúng sâu sắc?", [
      r"Mâu thuẫn: thất bại thể thao (bị dàn xếp) lại được đặt tên bằng danh từ thiêng liêng “cứu quốc”.",
      r"Tiếng cười hướng vào Xuân — kẻ cơ hội gặp thời — và đám đông a dua, dễ bị dắt mũi.",
      r"Sâu hơn, nó vạch trần sự giả dối của xã hội thực dân nửa phong kiến, nơi danh dự, yêu nước có thể bị đem ra mua bán, diễn kịch.",
      r"Vậy tình huống trớ trêu, kết hợp nói mỉa và phóng đại, tạo tiếng cười vừa hài hước vừa sâu cay, phê phán cả một xã hội."])]),
  ]),
 U(r"Nỗi buồn chiến tranh (Bảo Ninh) và Trên xuồng cứu nạn (Y. Mác-tên)", [
   r"<b>Bảo Ninh</b> (sinh 1952), từng là người lính trong kháng chiến chống Mỹ. Tiểu thuyết <i>Nỗi buồn chiến tranh</i> (in lần đầu 1990 với tên <i>Thân phận của tình yêu</i>) nhìn chiến tranh từ <b>chấn thương tinh thần</b> của người lính: nhân vật <b>Kiên</b> sau chiến tranh làm nhà văn, sống trong kí ức về đồng đội, về mối tình với Phương.",
   r"Nghệ thuật: kết cấu <b>phi tuyến tính</b>, đan cài nhiều lớp thời gian; <b>dòng ý thức</b>, hồi ức chồng lấn; giọng văn trầm buồn, day dứt. Tác phẩm cho thấy khả năng của tiểu thuyết khám phá vùng sâu thẳm của con người cá nhân: nỗi đau, sự mất mát, nhưng cũng là lòng nhân ái và khát vọng hoà bình.",
   r"<i>Cuộc đời của Pi</i> (Y. Mác-tên, nhà văn Ca-na-đa, giải Booker 2002): cậu bé Pi sống sót trên chiếc xuồng cứu nạn giữa Thái Bình Dương cùng con hổ Ri-chát Pác-cơ. Đoạn <i>Trên xuồng cứu nạn</i> thể hiện ý chí sinh tồn, niềm tin và mối quan hệ người – thiên nhiên; kết hợp yếu tố hiện thực chi tiết với chiều sâu biểu tượng, triết lí.",
   r"So sánh: cả hai tác phẩm đều đặt nhân vật vào tình thế cực hạn (chiến tranh, thảm hoạ) để khám phá con người; khác nhau ở bối cảnh, cách kể (Bảo Ninh: hồi ức đứt nối; Mác-tên: người kể xưng “tôi” tường thuật cuộc sinh tồn).",
  ], vs(("Nỗi buồn c.tranh", ["chấn thương kí ức", "kết cấu phi tuyến", "dòng ý thức"]), ("Trên xuồng c.nạn", ["sinh tồn cực hạn", "người kể “tôi”", "biểu tượng, triết lí"]), "và", "Hai cách khám phá con người trong tình thế cực hạn"),
  [(r"Phân tích nghệ thuật kể chuyện trong tiểu thuyết hiện đại", r"Xác định người kể, điểm nhìn → cách tổ chức thời gian (tuyến tính/phi tuyến) → kĩ thuật (dòng ý thức, hồi ức) → tác dụng với việc thể hiện nhân vật, chủ đề.",
    [(r"Nêu tác dụng của lối kể đan xen hiện tại và hồi ức trong <i>Nỗi buồn chiến tranh</i>.", [
      r"Hiện tại (Kiên sau chiến tranh) liên tục bị kí ức chiến trường xâm chiếm ⇒ thể hiện chấn thương không dứt.",
      r"Trật tự thời gian bị phá vỡ phù hợp với dòng tâm trạng hỗn độn, đau đớn của nhân vật.",
      r"Người đọc tự ghép nối các mảnh kí ức, từ đó cảm nhận sâu hơn cái giá của chiến tranh với số phận cá nhân.",
      r"Vậy lối kể đan xen giúp tái hiện chân thực thế giới nội tâm bị tổn thương và làm nổi bật chủ đề về nỗi đau chiến tranh."])]),
  ]),
 U(r"Tiếng Việt: biện pháp nói mỉa và nghịch ngữ", [
   r"<b>Nói mỉa</b> là cách nói ngược với ý thật (khen mà thật là chê, nói cao cả về điều tầm thường) nhằm châm biếm, chế giễu. Dấu hiệu: sự vênh lệch giữa lời nói và thực tế ngữ cảnh. Ví dụ: gọi kẻ lưu manh là “nhà cải cách”, gọi trận thua dàn xếp là “cứu quốc”.",
   r"<b>Nghịch ngữ</b> là kết hợp những từ ngữ có nghĩa trái ngược, tưởng như loại trừ nhau trong một cụm từ để diễn tả một thực tế phức tạp, nghịch lí. Ví dụ: “nỗi buồn đẹp”, “im lặng đến chói tai”, “cái chết sống mãi”.",
   r"Tác dụng: nói mỉa tạo tiếng cười châm biếm, thái độ phê phán; nghịch ngữ gây ấn tượng mạnh, gợi chiều sâu triết lí, cảm xúc mâu thuẫn. Cả hai rất hay gặp trong văn trào phúng và thơ hiện đại.",
   r"Lưu ý hay nhầm: nói mỉa phải dựa vào ngữ cảnh mới nhận ra (câu khen tách khỏi ngữ cảnh có thể là khen thật); nghịch ngữ khác với phép đối — nghịch ngữ đặt hai nghĩa trái ngược sát nhau trong cùng một cụm.",
  ], vs(("Nói mỉa", ["nói ngược ý thật", "dựa vào ngữ cảnh", "châm biếm, chế giễu"]), ("Nghịch ngữ", ["ghép từ trái nghĩa", "trong một cụm từ", "gợi nghịch lí sâu"]), "≠", "Phân biệt nói mỉa và nghịch ngữ"),
  [(r"Nhận diện và nêu tác dụng nói mỉa, nghịch ngữ", r"Tìm chỗ lời nói vênh với thực tế (nói mỉa) hoặc cụm từ chứa hai nghĩa đối lập (nghịch ngữ) → nêu ý thật/ý nghĩa mới → nêu tác dụng (thái độ, cảm xúc, triết lí).",
    [(r"Xác định biện pháp tu từ: a) “Thật là một vị anh hùng: thua trận mà dân chúng vẫn tung hô.” b) “Một niềm vui buồn bã dâng lên trong lòng người lính trở về.”", [
      r"a) Gọi người thua trận dàn xếp là “anh hùng” — nói ngược ý thật ⇒ nói mỉa, châm biếm sự giả dối.",
      r"b) “niềm vui buồn bã” kết hợp hai trạng thái đối lập ⇒ nghịch ngữ, diễn tả cảm xúc phức tạp: vui vì sống sót, buồn vì mất mát.",
      r"Vậy câu a dùng nói mỉa, câu b dùng nghịch ngữ."])]),
  ]),
 U(r"Viết: nghị luận so sánh, đánh giá hai tác phẩm truyện", [
   r"Yêu cầu: nêu được <b>cơ sở so sánh</b> (cùng đề tài, chủ đề, thể loại, nhân vật, thủ pháp…); chỉ ra <b>điểm giống</b> và <b>điểm khác</b> trên các phương diện nội dung và nghệ thuật; <b>lí giải</b> vì sao có sự khác biệt (hoàn cảnh, phong cách tác giả); <b>đánh giá</b> giá trị, đóng góp của mỗi tác phẩm.",
   r"Hai cách tổ chức thân bài: (1) <b>song hành</b> — so sánh từng phương diện, mỗi đoạn bàn cả hai tác phẩm; (2) <b>lần lượt</b> — phân tích tác phẩm A rồi B, sau đó tổng hợp giống – khác. Cách (1) thường làm nổi bật sự so sánh hơn.",
   r"Nói và nghe: trình bày kết quả so sánh theo dàn ý, có bảng/sơ đồ so sánh, dẫn chứng ngắn; người nghe ghi chép, đặt câu hỏi, phản hồi tôn trọng.",
   r"Lưu ý hay nhầm: không biến bài so sánh thành hai bài phân tích rời nhau; tránh so sánh để chê bai — mục đích là nhận ra nét độc đáo của từng tác phẩm.",
  ], outline([("Mở bài", "giới thiệu hai tác phẩm, vấn đề so sánh"), ("Thân bài 1", "cơ sở so sánh"), ("Thân bài 2", "điểm giống (nội dung, nghệ thuật)"), ("Thân bài 3", "điểm khác và lí giải"), ("Kết bài", "đánh giá giá trị, ý nghĩa")], "Dàn ý mẫu bài so sánh hai tác phẩm truyện"),
  [(r"Lập dàn ý bài so sánh hai truyện", r"Tìm điểm tương đồng làm cơ sở → chọn 2–3 phương diện so sánh → tìm điểm giống, khác → lí giải → đánh giá.",
    [(r"Lập dàn ý ý chính cho đề: “So sánh hình tượng người lính trong <i>Nỗi buồn chiến tranh</i> (Bảo Ninh) và một truyện viết về người lính mà em đã học”.", [
      r"Mở bài: giới thiệu hai tác phẩm, nêu vấn đề: hình tượng người lính.",
      r"Cơ sở so sánh: cùng đề tài chiến tranh, cùng xây dựng hình tượng người lính.",
      r"Giống: đều ca ngợi phẩm chất dũng cảm, tình đồng đội; đều trân trọng con người.",
      r"Khác: truyện thời chiến thường nhìn từ cảm hứng sử thi, lạc quan; Bảo Ninh nhìn từ chấn thương, số phận cá nhân, kết cấu phi tuyến. Lí giải: khác thời điểm sáng tác (thời chiến – thời hậu chiến, đổi mới).",
      r"Kết bài: mỗi tác phẩm có đóng góp riêng, cùng làm phong phú cái nhìn về chiến tranh.",
      r"Vậy dàn ý gồm cơ sở so sánh, điểm giống, điểm khác có lí giải và lời đánh giá chung."])]),
  ]),
 ]),

CH(r"Bài 2. Những thế giới thơ", [
  r"Đọc: <i>Tây Tiến</i> (Quang Dũng), <i>Đàn ghi ta của Lor-ca</i> (Thanh Thảo); thực hành đọc <i>Cảm hoài</i> (Đặng Dung).",
  r"Kiến thức trọng tâm: mỗi bài thơ là một <b>thế giới nghệ thuật</b> riêng (hình tượng, cảm xúc, ngôn ngữ, nhịp điệu); thơ <b>trung đại</b>, thơ <b>hiện đại</b> và thơ có yếu tố <b>tượng trưng, siêu thực</b>.",
  r"Tiếng Việt: tác dụng của một số biện pháp tu từ trong thơ. Viết: <b>nghị luận so sánh, đánh giá hai tác phẩm thơ</b>; Nói và nghe: trình bày kết quả so sánh hai tác phẩm thơ.",
 ], [
 U(r"Thế giới nghệ thuật thơ và bài thơ Tây Tiến (Quang Dũng)", [
   r"<b>Thế giới nghệ thuật</b> của bài thơ gồm: <b>hình tượng</b> (con người, thiên nhiên, sự vật được tái tạo), <b>cảm xúc – tư tưởng</b> của chủ thể trữ tình, <b>ngôn ngữ</b> (từ ngữ, biện pháp tu từ), <b>nhịp điệu, vần</b>, không gian – thời gian nghệ thuật. Đọc thơ là bước vào và giải mã thế giới ấy.",
   r"<b>Quang Dũng</b> (1921–1988), nghệ sĩ đa tài (thơ, văn, nhạc, hoạ). <i>Tây Tiến</i> viết năm <b>1948</b> tại Phù Lưu Chanh, khi tác giả đã rời đơn vị, nhớ về đoàn quân Tây Tiến (thành lập 1947, hoạt động ở biên giới Việt – Lào, miền Tây Bắc Bộ). Tên ban đầu: <i>Nhớ Tây Tiến</i>.",
   r"Nội dung: nỗi nhớ chơi vơi về <b>thiên nhiên miền Tây</b> vừa hùng vĩ, dữ dội (dốc thẳm, núi cao, thác gầm) vừa thơ mộng (đêm hội đuốc hoa, chiều sương Châu Mộc); hình tượng <b>người lính Tây Tiến</b> <b>bi tráng</b>: gian khổ, hi sinh (“không mọc tóc”, “mồ viễn xứ”) nhưng hào hoa, lãng mạn, kiêu hùng.",
   r"Nghệ thuật: <b>bút pháp lãng mạn</b> kết hợp hiện thực; cảm hứng bi tráng; từ Hán Việt trang trọng; phối hợp thanh bằng – trắc tạo nhạc điệu (câu nhiều thanh trắc gợi hiểm trở, câu toàn thanh bằng gợi êm ả); hình ảnh đối lập, phóng đại.",
  ], bx([("Nhớ thiên nhiên", "hùng vĩ, thơ mộng"), ("Nhớ kỉ niệm", "đêm hội, sông nước"), ("Người lính", "bi tráng, hào hoa")], "Mạch cảm xúc bài thơ Tây Tiến", w=104),
  [(r"Phân tích hình tượng trong thơ", r"Xác định hình tượng trung tâm → chỉ ra các nét đặc điểm qua từ ngữ, hình ảnh, biện pháp tu từ → cảm xúc của chủ thể trữ tình → giá trị (bút pháp, cảm hứng).",
    [(r"Phân tích vẻ đẹp bi tráng của hình tượng người lính trong <i>Tây Tiến</i>.", [
      r"Hiện thực gian khổ: sốt rét, thiếu thốn, hi sinh nơi biên cương (“mồ viễn xứ”, “áo bào thay chiếu”).",
      r"Không bi luỵ: cái chết được nâng lên thành sự hi sinh cao cả, “về đất” thanh thản; sông Mã “gầm lên khúc độc hành” như khúc tráng ca tiễn biệt.",
      r"Tâm hồn hào hoa, lãng mạn: “mắt trừng gửi mộng qua biên giới”, mơ về “dáng kiều thơm” Hà Nội.",
      r"Nghệ thuật: bút pháp lãng mạn, từ Hán Việt trang trọng, giọng thơ trang nghiêm.",
      r"Vậy người lính Tây Tiến mang vẻ đẹp bi tráng: hiện thực mất mát được thăng hoa bằng lí tưởng và tâm hồn lãng mạn."])]),
  ]),
 U(r"Đàn ghi ta của Lor-ca (Thanh Thảo)", [
   r"<b>Thanh Thảo</b> (sinh 1946), nhà thơ trưởng thành trong kháng chiến chống Mỹ, luôn tìm tòi đổi mới thi pháp. <i>Đàn ghi ta của Lor-ca</i> in trong tập <i>Khối vuông ru-bích</i> (1985). Đề tài: <b>Gác-xi-a Lor-ca</b> (1898–1936) — nhà thơ, nhạc sĩ, kịch tác gia Tây Ban Nha, bị chính quyền phát xít Phran-cô sát hại năm 1936.",
   r"Hình tượng Lor-ca: người nghệ sĩ <b>tự do</b>, khát khao cách tân nghệ thuật và đấu tranh chính trị, “đi lang thang về miền đơn độc” giữa “áo choàng đỏ gắt”; cái chết bi thảm, oan khuất; nhưng tiếng đàn ghi ta — biểu tượng nghệ thuật Lor-ca — vẫn <b>bất tử</b>.",
   r"Nghệ thuật: thơ tự do, không viết hoa đầu dòng, ít dấu câu; màu sắc <b>tượng trưng – siêu thực</b>; hình ảnh biểu tượng (tiếng đàn “bọt nước”, “cỏ mọc hoang”, “giọt nước mắt vầng trăng”); nhạc tính gợi âm thanh ghi ta (“li-la li-la li-la”). Bài thơ là tiếng nói <b>tri âm</b> với một nghệ sĩ lớn.",
   r"Lưu ý: đọc thơ tượng trưng – siêu thực không nên tìm nghĩa đơn nhất cho mỗi hình ảnh; cần nắm hệ thống biểu tượng và cảm xúc chủ đạo.",
  ], bx([("Lor-ca sống", "tự do, cách tân"), ("Cái chết", "bi kịch oan khuất"), ("Tiếng đàn", "nghệ thuật bất tử")], "Hành trình hình tượng Lor-ca trong bài thơ", w=104),
  [(r"Giải mã hình ảnh biểu tượng trong thơ hiện đại", r"Xác định hình ảnh → nghĩa thực → nghĩa biểu tượng (dựa vào ngữ cảnh, hệ thống hình ảnh) → cảm xúc, tư tưởng gửi gắm.",
    [(r"Nêu ý nghĩa biểu tượng của hình ảnh tiếng đàn ghi ta trong bài thơ.", [
      r"Nghĩa thực: cây đàn ghi ta — nhạc cụ gắn với văn hoá Tây Ban Nha, với nghệ thuật Lor-ca.",
      r"Nghĩa biểu tượng: đại diện cho tâm hồn, sự nghiệp nghệ thuật và khát vọng tự do của Lor-ca.",
      r"Khi Lor-ca chết, tiếng đàn hoá thành “bọt nước”, “cỏ mọc hoang” — nỗi đau, sự tiếc thương nhưng cũng là sức sống lan toả.",
      r"Vậy tiếng đàn ghi ta là biểu tượng cho nghệ thuật và con người Lor-ca, khẳng định nghệ thuật chân chính bất tử."])]),
  ]),
 U(r"Cảm hoài (Đặng Dung) – thế giới thơ trung đại", [
   r"<b>Đặng Dung</b> (? – 1414), con Đặng Tất, tham gia khởi nghĩa của nhà Hậu Trần chống quân Minh; khi thất bại, bị bắt và tự tận. <i>Cảm hoài</i> (Nỗi lòng) viết bằng chữ Hán, thể <b>thất ngôn bát cú Đường luật</b>, được coi là bài thơ tiêu biểu nhất của ông.",
   r"Nội dung: bi kịch người anh hùng <b>“thời thế lỡ”</b> — tuổi đã già, việc lớn chưa thành, thù nước chưa trả; nhưng khí phách vẫn hiên ngang, ý chí không tắt (hình ảnh “mài gươm dưới trăng” nổi tiếng). Cảm hứng bi tráng, mang tầm vóc vũ trụ.",
   r"Thế giới thơ trung đại: ngôn ngữ hàm súc, ước lệ, tượng trưng; dùng điển cố; cấu trúc đề – thực – luận – kết với luật đối chặt chẽ. Khi đọc cần chú ý <b>phiên âm, dịch nghĩa</b> và độ vênh giữa bản dịch thơ với nguyên tác.",
   r"So sánh với thơ hiện đại (<i>Tây Tiến</i>, <i>Đàn ghi ta của Lor-ca</i>): thơ trung đại trọng quy phạm, chủ thể “ta” mang tầm vóc cộng đồng; thơ hiện đại phóng khoáng về hình thức, cái tôi cá nhân và biểu tượng mới mẻ.",
  ], tb([["Phần", "Nội dung chính"], ["Đề", "thời thế lỡ, tuổi già"], ["Thực", "gặp thời / lỡ thời"], ["Luận", "chí lớn chưa thành"], ["Kết", "mài gươm dưới trăng"]], [70, 180], "Bố cục bài thất ngôn bát cú Cảm hoài"),
  [(r"Phân tích bài thơ Đường luật", r"Đọc phiên âm – dịch nghĩa – dịch thơ → chia bố cục (đề, thực, luận, kết hoặc 4 câu đầu – 4 câu cuối) → phân tích từ ngữ, hình ảnh, phép đối → khái quát cảm hứng, tư tưởng.",
    [(r"Phân tích ý nghĩa hình ảnh người anh hùng “mài gươm dưới trăng” ở cuối bài <i>Cảm hoài</i>.", [
      r"Bối cảnh: sự nghiệp thất bại, tuổi đã cao, thù nước chưa trả — tình thế bi kịch.",
      r"Hành động mài gươm thể hiện ý chí không khuất phục, vẫn chuẩn bị cho ngày phục thù.",
      r"Không gian “dưới trăng” làm hình ảnh mang tầm vóc vũ trụ, vừa cô đơn vừa kì vĩ.",
      r"Vậy hình ảnh khép lại bài thơ bằng khí phách hiên ngang, biến bi kịch thành vẻ đẹp bi tráng của người anh hùng thời loạn."])]),
  ]),
 U(r"Tiếng Việt và Viết: biện pháp tu từ trong thơ; so sánh hai tác phẩm thơ", [
   r"Một số biện pháp tu từ thường gặp trong thơ: <b>ẩn dụ, hoán dụ, so sánh, nhân hoá, điệp ngữ, đối, đảo ngữ, liệt kê, nói giảm nói tránh, câu hỏi tu từ</b>. Khi nêu tác dụng cần gắn với <b>hình tượng</b> và <b>cảm xúc</b> của bài thơ, không nói chung chung “tăng sức gợi hình gợi cảm”.",
   r"Ví dụ: <b>nói giảm</b> trong “anh về đất” (Tây Tiến) làm cái chết nhẹ nhàng, thanh thản; <b>nhân hoá</b> “sông Mã gầm lên” biến dòng sông thành chứng nhân tiễn biệt; <b>điệp từ</b> trong thơ Thanh Thảo tạo nhạc điệu ghi ta.",
   r"Bài <b>so sánh, đánh giá hai tác phẩm thơ</b>: xác định cơ sở so sánh (đề tài, hình tượng, cảm hứng…), so sánh trên phương diện nội dung (cảm xúc, tư tưởng) và nghệ thuật (thể thơ, ngôn ngữ, hình ảnh, nhịp điệu), lí giải khác biệt (thời đại, phong cách), đánh giá.",
   r"Lưu ý hay nhầm: chỉ nêu tên biện pháp mà không phân tích tác dụng thì chưa đạt; trong bài so sánh, luôn đặt hai tác phẩm cạnh nhau trên cùng một tiêu chí.",
  ], outline([("Mở bài", "hai bài thơ, vấn đề so sánh"), ("Cơ sở", "cùng đề tài / hình tượng"), ("Nội dung", "giống – khác về cảm xúc"), ("Nghệ thuật", "thể thơ, ngôn ngữ, hình ảnh"), ("Kết bài", "đánh giá nét độc đáo")], "Dàn ý bài so sánh, đánh giá hai tác phẩm thơ"),
  [(r"Nêu tác dụng của biện pháp tu từ trong thơ", r"Gọi tên biện pháp → chỉ rõ từ ngữ thể hiện → tác dụng về nội dung (khắc hoạ hình tượng, cảm xúc) → tác dụng về nghệ thuật (nhịp điệu, sức gợi).",
    [(r"Nêu tác dụng của cách nói “anh về đất” khi viết về sự hi sinh của người lính Tây Tiến.", [
      r"Biện pháp: nói giảm nói tránh (thay cho “chết”, “hi sinh”).",
      r"Tác dụng nội dung: giảm cảm giác đau thương, gợi sự trở về với đất mẹ, cái chết thanh thản, cao cả.",
      r"Tác dụng nghệ thuật: góp phần tạo giọng thơ trang trọng, cảm hứng bi tráng chứ không bi luỵ.",
      r"Vậy cách nói giảm “về đất” vừa thể hiện niềm thương tiếc vừa tôn vinh sự hi sinh của người lính."])]),
  ]),
 ]),
]
G = {"12": G12}

G12 += [
CH(r"Bài 3. Lập luận trong văn bản nghị luận", [
  r"Đọc: <i>Nhìn về vốn văn hoá dân tộc</i> (Trần Đình Hượu), <i>Mấy ý nghĩ về thơ</i> (Nguyễn Đình Thi); thực hành đọc <i>Năng lực sáng tạo</i> (Phan Đình Diệu).",
  r"Kiến thức trọng tâm: <b>lập luận</b> (luận đề, luận điểm, lí lẽ, bằng chứng, thao tác lập luận); cách nêu vấn đề, tính <b>khách quan</b> và <b>thuyết phục</b> của lập luận; mối quan hệ giữa quan điểm người viết và mục đích văn bản.",
  r"Tiếng Việt: <b>lỗi lô-gíc, lỗi câu mơ hồ</b> và cách sửa. Viết: <b>nghị luận về một vấn đề liên quan đến tuổi trẻ</b> (hoài bão, ước mơ); Nói và nghe: thảo luận, trình bày quan điểm về vấn đề ấy.",
 ], [
 U(r"Lập luận trong văn bản nghị luận", [
   r"<b>Lập luận</b> là cách tổ chức lí lẽ và bằng chứng để dẫn dắt người đọc đến kết luận mà người viết muốn khẳng định. Hệ thống: <b>luận đề</b> (vấn đề bao trùm) → <b>luận điểm</b> (ý kiến bộ phận) → <b>lí lẽ</b> và <b>bằng chứng</b> (số liệu, sự kiện, trích dẫn, ví dụ văn học).",
   r"<b>Thao tác lập luận</b>: giải thích, phân tích, chứng minh, so sánh, bình luận, bác bỏ. Cách lập luận: <b>diễn dịch</b>, <b>quy nạp</b>, <b>tổng – phân – hợp</b>, nêu phản đề rồi bác bỏ…",
   r"Một lập luận thuyết phục cần: luận điểm rõ, sắp xếp hợp lí; lí lẽ chặt chẽ, không mâu thuẫn; bằng chứng xác thực, tiêu biểu; thái độ <b>khách quan</b>, tôn trọng ý kiến khác; ngôn ngữ chính xác, có sức biểu cảm phù hợp.",
   r"Lưu ý hay nhầm: bằng chứng không thay được lí lẽ (liệt kê dẫn chứng mà không phân tích thì yếu); phân biệt <b>quan điểm</b> của người viết với <b>thông tin</b> khách quan trong văn bản.",
  ], tr("Luận đề", [("Luận điểm 1", "lí lẽ + bằng chứng"), ("Luận điểm 2", "lí lẽ + bằng chứng"), ("Luận điểm 3", "lí lẽ + bằng chứng")], "Hệ thống lập luận của văn bản nghị luận", w=110),
  [(r"Phân tích lập luận của văn bản nghị luận", r"Xác định luận đề → liệt kê luận điểm → tìm lí lẽ, bằng chứng cho mỗi luận điểm → nhận xét thao tác, cách sắp xếp → đánh giá tính thuyết phục.",
    [(r"Một bài viết cho rằng “đọc sách giúp người trẻ trưởng thành”: nêu số liệu khảo sát, kể trải nghiệm của một nhà khoa học, rồi phản bác ý kiến “thời mạng xã hội không cần đọc sách”. Nhận xét lập luận.", [
      r"Luận đề: đọc sách giúp người trẻ trưởng thành.",
      r"Bằng chứng: số liệu khảo sát (khách quan), trải nghiệm nhân vật cụ thể (sinh động).",
      r"Thao tác: chứng minh kết hợp bác bỏ ý kiến trái chiều ⇒ lập luận toàn diện hơn.",
      r"Vậy lập luận chặt chẽ, bằng chứng đa dạng và việc bác bỏ phản đề làm tăng sức thuyết phục."])]),
  ]),
 U(r"Nhìn về vốn văn hoá dân tộc (Trần Đình Hượu)", [
   r"<b>Trần Đình Hượu</b> (1926–1995), nhà nghiên cứu tư tưởng, văn hoá, văn học Việt Nam. Văn bản trích từ công trình <i>Đến hiện đại từ truyền thống</i> (1994), bàn về đặc điểm của vốn văn hoá truyền thống để kế thừa và phát triển trong thời hiện đại.",
   r"Luận điểm chính: văn hoá Việt Nam không có những thành tựu đồ sộ, nhưng có bản sắc riêng; người Việt <b>trọng thực tế, thiết thực</b>, ưa <b>hài hoà, vừa phải</b>, coi trọng tình nghĩa; tôn giáo không cuồng tín, triết học – khoa học kĩ thuật chưa phát triển mạnh; cái đẹp ưa xinh xắn, khéo léo hơn tráng lệ, phi thường. Văn hoá thể hiện rõ sức sống trong việc bảo vệ độc lập dân tộc.",
   r"Lập luận: nêu vấn đề <b>khách quan</b>, chỉ ra cả mặt mạnh lẫn hạn chế; so sánh với các nền văn hoá khác; dẫn chứng từ đời sống, tín ngưỡng, nghệ thuật. Thái độ tỉnh táo, trân trọng nhưng không tô vẽ.",
   r"Ý nghĩa: giúp người đọc có cái nhìn đúng về truyền thống để <b>kế thừa có chọn lọc</b>, khắc phục hạn chế trong quá trình hiện đại hoá.",
  ], vs(("Mặt mạnh", ["thiết thực, hài hoà", "trọng tình nghĩa", "sức sống bền bỉ"]), ("Hạn chế", ["thiếu tầm vóc lớn", "ít tư duy lí thuyết", "khoa học chưa mạnh"]), "↔", "Cách nhìn hai mặt của Trần Đình Hượu về vốn văn hoá"),
  [(r"Đánh giá tính khách quan của lập luận", r"Tìm những chỗ người viết nêu cả ưu và nhược điểm → xem bằng chứng có xác thực, đa chiều không → xem giọng điệu (trung tính hay cảm tính) → kết luận.",
    [(r"Vì sao nói lập luận trong <i>Nhìn về vốn văn hoá dân tộc</i> mang tính khách quan, khoa học?", [
      r"Tác giả không chỉ ca ngợi mà thẳng thắn chỉ ra hạn chế (chưa có thành tựu đồ sộ, khoa học – triết học chưa phát triển).",
      r"Nhận định dựa trên quan sát đời sống, tín ngưỡng, nghệ thuật và có so sánh với văn hoá khác.",
      r"Giọng văn điềm tĩnh, mục đích là để kế thừa và phát triển chứ không để tự hào hay tự ti.",
      r"Vậy lập luận khách quan, khoa học vì nhìn văn hoá cả hai mặt, có bằng chứng và hướng tới mục đích xây dựng."])]),
  ]),
 U(r"Mấy ý nghĩ về thơ (Nguyễn Đình Thi) và Năng lực sáng tạo (Phan Đình Diệu)", [
   r"<b>Nguyễn Đình Thi</b> (1924–2003), nghệ sĩ đa tài. <i>Mấy ý nghĩ về thơ</i> là bài tham luận tại Hội nghị tranh luận văn nghệ ở Việt Bắc (<b>1949</b>). Luận điểm: thơ là tiếng nói của <b>tâm hồn, cảm xúc</b>; hình ảnh thơ chứa cả hiện thực và tình cảm; ngôn ngữ thơ có <b>nhịp điệu</b> riêng (nhạc điệu của tâm hồn); bàn về thơ tự do, thơ không vần trong bối cảnh đổi mới thơ kháng chiến.",
   r"Lập luận của Nguyễn Đình Thi: kết hợp giải thích, phân tích, chứng minh bằng ví dụ thơ cụ thể; văn nghị luận giàu hình ảnh, cảm xúc (nghị luận của một nhà thơ).",
   r"<b>Phan Đình Diệu</b> (1936–2018), nhà toán học, tin học. <i>Năng lực sáng tạo</i> khẳng định sáng tạo là năng lực <b>vốn có</b> ở mỗi người, cần được nuôi dưỡng bằng tự do tư duy, môi trường giáo dục khuyến khích; phê phán lối học thuộc, áp đặt. Lập luận chặt chẽ, lí lẽ khoa học.",
   r"So sánh: hai văn bản đều dùng giải thích, phân tích, chứng minh với bằng chứng xác thực; khác ở đối tượng (thơ – năng lực con người) và giọng điệu (giàu cảm xúc – lí trí, khoa học).",
  ], vs(("Mấy ý nghĩ về thơ", ["bàn về thơ", "giàu hình ảnh", "cảm xúc nhà thơ"]), ("Năng lực sáng tạo", ["bàn về con người", "lí lẽ khoa học", "giọng điềm tĩnh"]), "và", "So sánh hai văn bản nghị luận trong Bài 3"),
  [(r"Xác định luận điểm và thao tác lập luận", r"Đọc đoạn văn → tìm câu chủ đề (luận điểm) → nhận diện thao tác (giải thích: là gì; phân tích: chia tách; chứng minh: dẫn chứng; so sánh: đối chiếu) → nêu tác dụng.",
    [(r"Đoạn văn: “Thơ là tiếng nói của tâm hồn. Có những bài thơ không có vần mà vẫn làm ta xao xuyến, vì nhịp điệu của nó là nhịp điệu của cảm xúc…” Xác định luận điểm và thao tác chính.", [
      r"Luận điểm: thơ là tiếng nói của tâm hồn (câu đầu, diễn dịch).",
      r"Thao tác: giải thích (thơ là gì) kết hợp chứng minh (bài thơ không vần vẫn gây xúc động).",
      r"Tác dụng: lí lẽ đi từ bản chất đến biểu hiện, giúp người đọc hiểu vì sao vần không phải yếu tố quyết định.",
      r"Vậy luận điểm là “thơ là tiếng nói của tâm hồn”, thao tác chính là giải thích và chứng minh."])]),
  ]),
 U(r"Tiếng Việt: lỗi lô-gíc, lỗi câu mơ hồ và cách sửa", [
   r"<b>Lỗi lô-gíc</b>: câu đúng ngữ pháp nhưng sai về quan hệ ý nghĩa — đặt ngang hàng khái niệm không cùng loại (“Em thích các môn Toán, Văn và môn học”), quan hệ nhân quả sai, kết hợp từ mâu thuẫn, kết luận không suy ra từ tiền đề.",
   r"<b>Lỗi câu mơ hồ</b>: câu có thể hiểu theo nhiều cách do dùng từ đa nghĩa, trật tự từ, thiếu dấu câu hoặc thiếu thành phần. Ví dụ: “Mẹ tôi mua cho em gái tôi một chiếc áo ở chợ rất đẹp” (đẹp là áo hay chợ?).",
   r"Cách sửa: thay từ/khái niệm cho cùng phạm trù; sắp xếp lại trật tự từ; thêm từ ngữ, dấu câu để xác định quan hệ; tách câu. Sau khi sửa câu phải hiểu được <b>một cách duy nhất</b> và hợp lí.",
   r"Lưu ý: văn nghị luận đòi hỏi chính xác cao, lỗi lô-gíc làm suy yếu cả lập luận; nhưng trong văn chương, sự “mơ hồ” có chủ ý (đa nghĩa) có thể là dụng ý nghệ thuật.",
  ], vs(("Lỗi lô-gíc", ["sai quan hệ ý nghĩa", "khái niệm lệch loại", "nhân quả sai"]), ("Câu mơ hồ", ["hiểu nhiều cách", "do trật tự, đa nghĩa", "thiếu dấu câu"]), "≠", "Hai loại lỗi thường gặp và nguyên nhân"),
  [(r"Phát hiện và sửa lỗi lô-gíc, lỗi mơ hồ", r"Đọc kĩ quan hệ giữa các thành phần → xác định lỗi (lô-gíc hay mơ hồ) → chỉ ra nguyên nhân → sửa bằng thay từ, đổi trật tự, thêm từ/dấu câu.",
    [(r"Chỉ ra và sửa lỗi: a) “Nhờ chăm chỉ học tập nên bạn ấy đã trượt kì thi.” b) “Tôi gặp người bạn của anh trai đang học đại học.”", [
      r"a) Quan hệ nhân quả mâu thuẫn (chăm chỉ ⇒ trượt) ⇒ lỗi lô-gíc. Sửa: “Dù chăm chỉ học tập, bạn ấy vẫn trượt kì thi.”",
      r"b) Không rõ ai đang học đại học (người bạn hay anh trai) ⇒ câu mơ hồ. Sửa: “Tôi gặp người bạn đang học đại học của anh trai tôi.”",
      r"Vậy câu a mắc lỗi lô-gíc (sửa quan hệ từ), câu b mắc lỗi mơ hồ (sửa trật tự từ)."])]),
  ]),
 U(r"Viết: nghị luận về một vấn đề liên quan đến tuổi trẻ (hoài bão, ước mơ)", [
   r"Yêu cầu: nêu rõ vấn đề; <b>giải thích</b> khái niệm (hoài bão, ước mơ…); <b>phân tích, chứng minh</b> các khía cạnh (biểu hiện, vai trò, ý nghĩa); <b>bàn luận mở rộng</b>, phản bác ý kiến trái chiều; đề xuất <b>giải pháp, bài học</b> cho bản thân.",
   r"Bằng chứng nên lấy từ đời sống thực tế, gương người trẻ, số liệu tin cậy; tránh dẫn chứng chung chung hoặc bịa đặt. Lí lẽ phải gắn với đặc điểm tuổi trẻ: nhiều năng lượng, khát vọng nhưng dễ dao động.",
   r"Nói và nghe: trình bày quan điểm, thảo luận nhóm; dùng lí lẽ, bằng chứng để bảo vệ ý kiến; lắng nghe, phản hồi lịch sự với ý kiến khác.",
   r"Lưu ý hay nhầm: không biến bài văn thành bài kể chuyện; phân biệt hoài bão với ảo tưởng (thiếu cơ sở, không hành động).",
  ], outline([("Mở bài", "nêu vấn đề hoài bão của tuổi trẻ"), ("Giải thích", "hoài bão, ước mơ là gì"), ("Bàn luận", "vai trò, biểu hiện, dẫn chứng"), ("Mở rộng", "phản bác: ảo tưởng, thờ ơ"), ("Kết bài", "bài học, hành động")], "Dàn ý mẫu bài nghị luận về một vấn đề của tuổi trẻ"),
  [(r"Lập dàn ý bài nghị luận về vấn đề tuổi trẻ", r"Xác định vấn đề → giải thích → phân tích vai trò/biểu hiện có dẫn chứng → phản đề → bài học, hành động.",
    [(r"Lập dàn ý cho đề: “Tuổi trẻ cần có hoài bão lớn”.", [
      r"Mở bài: nêu vấn đề — hoài bão là động lực của tuổi trẻ.",
      r"Giải thích: hoài bão là mong muốn, mục tiêu lớn lao, lâu dài mà con người theo đuổi.",
      r"Bàn luận: hoài bão giúp định hướng, tạo động lực vượt khó, cống hiến cho xã hội; dẫn chứng những người trẻ khởi nghiệp, nghiên cứu khoa học thành công.",
      r"Mở rộng: phê phán lối sống không mục tiêu; phân biệt hoài bão với ảo tưởng — cần kế hoạch và hành động.",
      r"Kết bài: bản thân xác định mục tiêu, rèn luyện từng ngày.",
      r"Vậy dàn ý gồm giải thích, bàn luận có dẫn chứng, mở rộng phản đề và bài học hành động."])]),
  ]),
 ]),

CH(r"Bài 4. Yếu tố kì ảo trong truyện kể", [
  r"Đọc: <i>Hải khẩu linh từ</i> (Đền thiêng cửa bể – Đoàn Thị Điểm), <i>Muối của rừng</i> (Nguyễn Huy Thiệp).",
  r"Kiến thức trọng tâm: <b>yếu tố kì ảo</b> trong truyện truyền kì trung đại và truyện hiện đại; chức năng của kì ảo (tạo hấp dẫn, gửi gắm tư tưởng, khám phá con người).",
  r"Tiếng Việt: nghệ thuật sử dụng <b>điển cố</b>. Viết: <b>nghị luận về việc vay mượn – cải biến – sáng tạo</b> trong một tác phẩm văn học; Nói và nghe: trình bày về vấn đề đó.",
 ], [
 U(r"Yếu tố kì ảo trong truyện kể", [
   r"<b>Yếu tố kì ảo</b> là những chi tiết, nhân vật, sự kiện siêu nhiên, không có thật hoặc không thể giải thích bằng quy luật tự nhiên (thần linh, hồn ma, biến hoá, điềm báo, giấc mộng…). Có mặt trong thần thoại, truyền thuyết, cổ tích, truyện truyền kì và cả truyện hiện đại.",
   r"<b>Truyện truyền kì</b> (trung đại, viết bằng chữ Hán): kết hợp yếu tố kì ảo với hiện thực lịch sử, xã hội; thường mượn khung chuyện dân gian hoặc sử sách để bày tỏ tư tưởng (đạo đức, nhân sinh). Tiêu biểu: <i>Truyền kì mạn lục</i> (Nguyễn Dữ), <i>Truyền kì tân phả</i> (Đoàn Thị Điểm).",
   r"Trong truyện hiện đại, kì ảo thường mang tính <b>biểu tượng</b>, nhoè ranh giới thực – ảo, gợi nhiều cách hiểu, hướng vào khám phá thế giới tinh thần con người.",
   r"Chức năng: tạo sự hấp dẫn, li kì; thể hiện ước mơ, quan niệm (công lí, nhân quả); tôn vinh hoặc phê phán; tạo chiều sâu triết lí. Lưu ý: không đồng nhất kì ảo với mê tín — đó là phương tiện nghệ thuật.",
  ], vs(("Truyền kì", ["thần linh, hồn, mộng", "gắn lịch sử, sử sách", "răn dạy, tôn vinh"]), ("Truyện hiện đại", ["chi tiết biểu tượng", "nhoè thực – ảo", "chiều sâu triết lí"]), "→", "Yếu tố kì ảo trong truyện trung đại và hiện đại"),
  [(r"Phân tích tác dụng của yếu tố kì ảo", r"Liệt kê chi tiết kì ảo → xác định vị trí trong cốt truyện → chức năng (hấp dẫn, thể hiện tư tưởng, khắc hoạ nhân vật) → ý nghĩa với chủ đề.",
    [(r"Trong một truyện truyền kì, người phụ nữ chết oan hiện về báo mộng, rồi được lập đền thờ. Nêu tác dụng của chi tiết kì ảo.", [
      r"Chi tiết báo mộng, hiển linh: tạo không khí linh thiêng, li kì, hấp dẫn người đọc.",
      r"Thể hiện quan niệm “người ngay chết thành thần”, ước mơ công lí: người tốt được ghi nhận, tôn vinh.",
      r"Đồng thời kín đáo bày tỏ niềm xót thương cho số phận người phụ nữ.",
      r"Vậy yếu tố kì ảo vừa tăng sức hấp dẫn vừa thể hiện tư tưởng nhân đạo và ước mơ công lí của tác giả."])]),
  ]),
 U(r"Hải khẩu linh từ (Đoàn Thị Điểm)", [
   r"<b>Đoàn Thị Điểm</b> (1705–1748), hiệu Hồng Hà nữ sĩ, nữ văn sĩ tài danh thế kỉ XVIII. <i>Hải khẩu linh từ</i> (Đền thiêng cửa bể) thuộc tập <i>Truyền kì tân phả</i>, viết bằng chữ Hán.",
   r"Cốt truyện: nàng <b>Bích Châu</b>, cung phi tài sắc, đức hạnh của vua Trần Duệ Tông; nàng dâng “Kê minh thập sách” can vua, nhưng không được nghe. Khi vua đem quân đi đánh Chiêm Thành, đoàn thuyền gặp sóng gió dữ ở cửa bể; thần biển đòi người, Bích Châu tự nguyện gieo mình xuống biển để cứu vua và ba quân. Về sau nàng hiển linh, được lập đền thờ.",
   r"Yếu tố kì ảo: giấc mộng, thần biển, sóng gió nổi rồi yên, sự hiển linh; đan xen với sự kiện lịch sử có thật (cuộc chinh phạt Chiêm Thành cuối thế kỉ XIV). Tác dụng: tôn vinh phẩm chất, đức hi sinh của người phụ nữ; bày tỏ cảm thông với số phận phụ nữ; gợi suy ngẫm về trách nhiệm của bậc quân vương.",
   r"Lưu ý: góc nhìn của một nữ tác giả viết về người phụ nữ là nét đặc biệt; tác phẩm vừa mang tư tưởng trung quân, vừa có cảm hứng nhân văn.",
  ], bx([("Can vua", "Kê minh thập sách"), ("Gieo mình", "cứu vua, ba quân"), ("Hiển linh", "được lập đền thờ")], "Các chặng chính trong cuộc đời Bích Châu", w=104),
  [(r"Phân tích nhân vật trong truyện truyền kì", r"Xác định lai lịch, phẩm chất qua hành động, lời nói → vai trò của chi tiết kì ảo đối với nhân vật → thái độ của tác giả.",
    [(r"Phân tích vẻ đẹp của nhân vật Bích Châu.", [
      r"Tài sắc, có hiểu biết chính sự: dâng kế sách can vua — trí tuệ và lòng trung.",
      r"Đức hi sinh: tự nguyện gieo mình xuống biển để cứu vua và quân sĩ.",
      r"Chi tiết kì ảo (thần biển, hiển linh) nâng nàng thành biểu tượng linh thiêng, được nhân dân tôn thờ.",
      r"Vậy Bích Châu là hình tượng người phụ nữ tài đức, giàu đức hi sinh, thể hiện tư tưởng trân trọng phụ nữ của Đoàn Thị Điểm."])]),
  ]),
 U(r"Muối của rừng (Nguyễn Huy Thiệp)", [
   r"<b>Nguyễn Huy Thiệp</b> (1950–2021), cây bút truyện ngắn tiêu biểu thời kì Đổi mới. <i>Muối của rừng</i> (1986) thuộc chùm truyện về rừng, kể chuyện <b>ông Diểu</b> đi săn khỉ trong rừng đầu xuân.",
   r"Diễn biến: ông Diểu bắn trúng khỉ đực; chứng kiến tình cảm của bầy khỉ (khỉ cái quay lại cứu khỉ đực), ông dần thức tỉnh, thương xót, cuối cùng băng bó, thả con khỉ. Trên đường về, ông thấy <b>hoa tử huyền</b> nở — loài hoa theo lời đồn sáu mươi năm mới nở một lần, báo điềm “thế gian sẽ thanh bình” (kèm điềm khác), ông thấy lòng nhẹ nhõm.",
   r"Ý nghĩa: hành trình <b>thức tỉnh lương tri</b>, con người hoà giải với thiên nhiên; thiên nhiên là “muối” — tinh tuý nuôi dưỡng tâm hồn. Chi tiết hoa tử huyền mang màu sắc <b>kì ảo</b>, tạo <b>kết thúc mở</b>, giàu tính biểu tượng.",
   r"Nghệ thuật: giọng văn vừa tả thực vừa giễu nhại nhẹ (giọng “cổ tích hiện đại”), lời bình luận xen kẽ; ngôn ngữ giản dị mà giàu triết lí.",
  ], bx([("Đi săn", "bắn khỉ đực"), ("Thức tỉnh", "xót thương bầy khỉ"), ("Hoa tử huyền", "lòng thanh thản")], "Hành trình thức tỉnh của ông Diểu", w=104),
  [(r"Phân tích chi tiết kì ảo trong truyện hiện đại", r"Nêu chi tiết → vị trí (thường ở bước ngoặt hoặc kết thúc) → ý nghĩa biểu tượng → góp phần thể hiện chủ đề và tạo dư âm.",
    [(r"Nêu ý nghĩa chi tiết hoa tử huyền nở ở cuối truyện <i>Muối của rừng</i>.", [
      r"Hoa tử huyền hiếm hoi, gắn với lời đồn điềm báo — chi tiết mang màu sắc kì ảo, huyền thoại.",
      r"Xuất hiện ngay sau khi ông Diểu tha con khỉ ⇒ như sự “đáp lời” của thiên nhiên trước lòng nhân hậu của con người.",
      r"Kết thúc mở: gợi niềm hi vọng về sự thanh bình, hài hoà giữa người và tự nhiên, để người đọc tự suy ngẫm.",
      r"Vậy hoa tử huyền là biểu tượng cho sự hoàn thiện nhân cách và hoà giải người – thiên nhiên, tạo kết thúc giàu dư âm."])]),
  ]),
 U(r"Tiếng Việt và Viết: điển cố; vay mượn – cải biến – sáng tạo", [
   r"<b>Điển cố</b> là sự việc, câu chuyện, nhân vật, câu chữ trong sách xưa (sử, kinh điển, văn chương) được dẫn ngắn gọn trong tác phẩm để gợi ý nghĩa sâu xa. Ví dụ: “nàng Ban, ả Tạ” (người phụ nữ tài hoa), “Tiểu Thanh” (người tài mệnh bạc), “mài gươm dưới nguyệt”.",
   r"Tác dụng: làm lời văn <b>hàm súc, trang trọng</b>, gợi liên tưởng phong phú; thể hiện vốn văn hoá của tác giả. Muốn hiểu cần tra cứu chú thích, nắm câu chuyện gốc rồi xét nghĩa trong ngữ cảnh mới.",
   r"<b>Vay mượn – cải biến – sáng tạo</b>: nhà văn có thể mượn cốt truyện, nhân vật, mô típ từ văn học dân gian, sử sách, tác phẩm khác (<i>Truyện Kiều</i> mượn cốt truyện của Thanh Tâm Tài Nhân; truyện truyền kì mượn truyền thuyết) rồi cải biến (thay đổi chi tiết, điểm nhìn, cách kể) và sáng tạo giá trị mới.",
   r"Bài nghị luận cần: chỉ ra cái được vay mượn → những điểm cải biến → đánh giá sự sáng tạo và ý nghĩa. Lưu ý: vay mượn không phải là đạo văn khi người viết sáng tạo được giá trị mới và không che giấu nguồn gốc.",
  ], bx([("Vay mượn", "cốt truyện, mô típ"), ("Cải biến", "chi tiết, cách kể"), ("Sáng tạo", "giá trị mới")], "Ba bước phân tích vay mượn – cải biến – sáng tạo"),
  [(r"Giải thích điển cố và nêu tác dụng", r"Xác định điển cố → kể ngắn câu chuyện gốc → nghĩa trong câu văn/thơ → tác dụng (hàm súc, trang trọng, gợi liên tưởng).",
    [(r"Giải thích điển cố “Tiểu Thanh” trong câu: “Đời nàng như phận Tiểu Thanh, tài hoa mà bạc mệnh.”", [
      r"Câu chuyện gốc: Tiểu Thanh là người con gái đời Minh (Trung Quốc) tài sắc, làm lẽ, bị vợ cả ghen ghét, chết trẻ; thơ bị đốt gần hết.",
      r"Nghĩa trong câu: so sánh số phận nhân vật với Tiểu Thanh ⇒ người tài hoa mà gặp bất hạnh.",
      r"Tác dụng: lời văn ngắn gọn mà hàm súc, gợi niềm thương cảm cho kiếp “tài mệnh tương đố”.",
      r"Vậy điển cố Tiểu Thanh chỉ người phụ nữ tài hoa bạc mệnh, giúp câu văn hàm súc, giàu cảm xúc."])]),
  ]),
 ]),

CH(r"Bài 5. Tiếng cười của hài kịch", [
  r"Đọc: <i>Nhân vật quan trọng</i> (trích <i>Quan thanh tra</i> – N. Gô-gôn), <i>Giấu của</i> (trích <i>Quẫn</i> – Lộng Chương).",
  r"Kiến thức trọng tâm: đặc trưng <b>hài kịch</b> — xung đột hài, nhân vật hài, tình huống, thủ pháp gây cười, lời thoại; mục đích phê phán cái xấu bằng tiếng cười.",
  r"Viết: <b>báo cáo nghiên cứu về một vấn đề tự nhiên hoặc xã hội</b>; Nói và nghe: trình bày báo cáo kết quả nghiên cứu.",
 ], [
 U(r"Đặc trưng của hài kịch", [
   r"<b>Hài kịch</b> là thể loại kịch dùng tiếng cười để phê phán những thói hư tật xấu, cái lố bịch, cái lỗi thời trong đời sống. Khác với bi kịch (gây xót thương, bi phẫn), hài kịch gây cười và thường có kết thúc có hậu cho cái tốt hoặc vạch mặt cái xấu.",
   r"<b>Xung đột hài</b>: mâu thuẫn giữa bản chất và vẻ ngoài, giữa mục đích và phương tiện, giữa ảo tưởng và thực tế. <b>Nhân vật hài</b>: thường mang một thói tật được phóng đại (khoác lác, hám danh, hà tiện, hối lộ, sợ hãi…).",
   r"<b>Thủ pháp gây cười</b>: tình huống hiểu lầm, nhầm lẫn; phóng đại, cường điệu; lặp lại; tương phản; lời thoại tự bộc lộ, nói hớ; hành động lố bịch. <b>Chỉ dẫn sân khấu</b> gợi cử chỉ, điệu bộ góp phần gây cười.",
   r"Lưu ý: tiếng cười hài kịch có nhiều cung bậc — từ hài hước nhẹ nhàng đến châm biếm, đả kích sâu cay; cần xác định <b>đối tượng</b> và <b>mục đích</b> của tiếng cười.",
  ], tr("Hài kịch", [("Xung đột hài", "bản chất–vẻ ngoài"), ("Nhân vật hài", "thói tật phóng đại"), ("Thủ pháp", "nhầm, tương phản")], "Các yếu tố tạo nên tiếng cười hài kịch", w=110),
  [(r"Xác định xung đột và thủ pháp gây cười", r"Tìm mâu thuẫn trung tâm → nhân vật mang thói tật gì → tình huống, thủ pháp gây cười → đối tượng và ý nghĩa phê phán.",
    [(r"Một vở kịch kể về ông trưởng phòng luôn khoe mình liêm khiết nhưng lén nhận phong bì; khi bị phát hiện, ông lại diễn thuyết về đạo đức. Xác định xung đột hài và thủ pháp.", [
      r"Xung đột: giữa lời nói (liêm khiết) và hành động (nhận hối lộ) ⇒ mâu thuẫn bản chất – vẻ ngoài.",
      r"Thủ pháp: tương phản, tự bộc lộ qua lời thoại; tình huống bị bắt quả tang vẫn lên giọng đạo đức gây cười.",
      r"Đối tượng phê phán: thói đạo đức giả, tham nhũng.",
      r"Vậy xung đột hài là mâu thuẫn giữa lời và việc, được thể hiện bằng tương phản và tự bộc lộ, nhằm phê phán thói đạo đức giả."])]),
  ]),
 U(r"Nhân vật quan trọng (trích Quan thanh tra – Gô-gôn)", [
   r"<b>N. Gô-gôn</b> (1809–1852), nhà văn hiện thực Nga. <i>Quan thanh tra</i> (1836) là hài kịch kinh điển đả kích bộ máy quan lại Nga thế kỉ XIX. Tình huống: các quan chức một thị trấn tỉnh lẻ nghe tin sắp có quan thanh tra vi hành, liền <b>nhầm</b> anh công chức quèn <b>Khle-xta-cốp</b> (đang hết tiền, nợ tiền trọ) là quan thanh tra.",
   r"Đoạn trích: Khle-xta-cốp được thị trưởng đón về nhà, khoác lác về cuộc sống thượng lưu ở Pê-téc-bua (quen biết quan to, dự tiệc sang, viết văn nổi tiếng…), càng nói càng bịa; các quan chức thì khúm núm, sợ hãi, tìm cách lấy lòng.",
   r"Tiếng cười: từ <b>tình huống nhầm lẫn</b> và sự <b>khoác lác – ảo tưởng</b> của Khle-xta-cốp, sự hèn nhát, xu nịnh của quan lại. Thủ pháp: phóng đại, lời thoại tự bộc lộ, chỉ dẫn sân khấu (run rẩy, đánh rơi…). Ý nghĩa: phơi bày bộ máy quan liêu tham nhũng, giả dối.",
   r"Lưu ý: Khle-xta-cốp không cố ý lừa đảo từ đầu — chính nỗi sợ và tật xấu của quan chức đã “tạo ra” vị quan thanh tra giả; đó là chiều sâu châm biếm của Gô-gôn.",
  ], bx([("Tin đồn", "quan thanh tra đến"), ("Nhầm lẫn", "Khle-xta-cốp"), ("Khoác lác", "quan lại xu nịnh")], "Tình huống nhầm lẫn trong Quan thanh tra", w=104),
  [(r"Phân tích nhân vật hài", r"Xác định thói tật trung tâm → phân tích lời thoại, hành động bộc lộ thói tật → thủ pháp phóng đại, tương phản → ý nghĩa phê phán.",
    [(r"Phân tích thói khoác lác của Khle-xta-cốp trong đoạn trích.", [
      r"Khle-xta-cốp tự nhận quen biết quan chức cao cấp, sống xa hoa, là tác giả nổi tiếng — toàn điều bịa đặt.",
      r"Càng được tâng bốc càng nói quá, đến mức mâu thuẫn, lố bịch ⇒ phóng đại gây cười.",
      r"Tương phản giữa thân phận thật (công chức quèn hết tiền) và hình ảnh tự vẽ ra.",
      r"Vậy thói khoác lác, ảo tưởng của Khle-xta-cốp, cùng sự cả tin hèn nhát của quan lại, tạo tiếng cười châm biếm xã hội quan liêu."])]),
  ]),
 U(r"Giấu của (trích Quẫn – Lộng Chương)", [
   r"<b>Lộng Chương</b> (1918–2003), nhà viết kịch nổi tiếng với các vở hài kịch. <i>Quẫn</i> là vở hài kịch phản ánh tâm lí, hành động của một gia đình tư sản trước chính sách <b>cải tạo công thương nghiệp</b> ở miền Bắc (cuối thập niên 1950).",
   r"Đoạn trích <i>Giấu của</i>: các nhân vật trong gia đình hoảng hốt, tìm đủ mọi cách giấu tài sản, nghi ngờ lẫn nhau, hành động vụng về, lẩn thẩn; tình huống “giấu” lại dẫn đến những nhầm lẫn, bại lộ đầy kịch tính.",
   r"Tiếng cười bắt nguồn từ <b>lòng tham, sự ích kỉ và nỗi sợ hãi</b> của nhân vật; từ mâu thuẫn giữa sự tính toán khôn khéo và kết quả ngớ ngẩn. Thủ pháp: tình huống, hành động lố bịch, lời thoại đối đáp nhanh, chỉ dẫn sân khấu giàu tính hành động.",
   r"So sánh với <i>Quan thanh tra</i>: cùng dùng tình huống và thói tật để gây cười, nhưng khác bối cảnh xã hội, đối tượng phê phán (quan lại Nga – tâm lí tư hữu, ích kỉ).",
  ], vs(("Quan thanh tra", ["quan lại Nga XIX", "nhầm lẫn, khoác lác", "đả kích sâu cay"]), ("Giấu của (Quẫn)", ["gia đình tư sản", "giấu của, sợ hãi", "châm biếm tâm lí"]), "và", "So sánh hai đoạn trích hài kịch trong Bài 5"),
  [(r"So sánh hai văn bản hài kịch", r"Chọn tiêu chí (tình huống, nhân vật, thủ pháp, đối tượng phê phán) → so sánh giống – khác → lí giải bằng bối cảnh → đánh giá.",
    [(r"So sánh đối tượng của tiếng cười trong <i>Nhân vật quan trọng</i> và <i>Giấu của</i>.", [
      r"Giống: đều cười vào thói tật của con người (khoác lác, hèn nhát, tham lam, ích kỉ) bằng tình huống trớ trêu.",
      r"Khác: Gô-gôn nhắm vào bộ máy quan lại tham nhũng, xu nịnh ở nước Nga thế kỉ XIX; Lộng Chương nhắm vào tâm lí tư hữu, sợ mất của của một gia đình tư sản trong thời kì cải tạo xã hội.",
      r"Lí giải: mỗi tác phẩm gắn với bối cảnh lịch sử – xã hội riêng.",
      r"Vậy hai vở cùng dùng tiếng cười phê phán thói xấu nhưng khác nhau ở đối tượng và bối cảnh xã hội."])]),
  ]),
 U(r"Viết và nói: báo cáo nghiên cứu về một vấn đề tự nhiên, xã hội", [
   r"<b>Báo cáo nghiên cứu</b> trình bày kết quả tìm hiểu một vấn đề theo quy trình khoa học. Cấu trúc: <b>tên đề tài</b>; <b>đặt vấn đề</b> (lí do, mục đích, câu hỏi nghiên cứu); <b>phương pháp</b> (khảo sát, phỏng vấn, đọc tài liệu, thực nghiệm); <b>kết quả</b> (số liệu, bảng biểu, phân tích); <b>kết luận, kiến nghị</b>; <b>tài liệu tham khảo</b>.",
   r"Yêu cầu ngôn ngữ: khách quan, chính xác, ngắn gọn; phân biệt dữ liệu và nhận định; trích dẫn nguồn đúng quy cách (tác giả, năm, tên tài liệu, nơi xuất bản/đường dẫn).",
   r"Trình bày báo cáo (nói): giới thiệu đề tài, tóm tắt phương pháp, nêu kết quả chính bằng biểu đồ/hình ảnh, kết luận; trả lời câu hỏi người nghe một cách cầu thị.",
   r"Lưu ý hay nhầm: không đưa ý kiến cá nhân vào phần kết quả; số liệu phải có nguồn; mẫu khảo sát quá nhỏ thì kết luận cần thận trọng.",
  ], outline([("Đặt vấn đề", "lí do, mục đích, câu hỏi"), ("Cách làm", "khảo sát, phỏng vấn, tài liệu"), ("Kết quả", "số liệu, bảng, biểu đồ"), ("Kết luận", "trả lời câu hỏi, kiến nghị"), ("Tài liệu", "nguồn tham khảo")], "Cấu trúc một báo cáo nghiên cứu"),
  [(r"Xây dựng đề cương báo cáo nghiên cứu", r"Chọn vấn đề vừa sức → đặt câu hỏi nghiên cứu → chọn phương pháp thu thập dữ liệu → dự kiến cách trình bày kết quả → kết luận.",
    [(r"Lập đề cương cho đề tài “Thói quen sử dụng điện thoại của học sinh lớp 12 trường em”.", [
      r"Đặt vấn đề: điện thoại ảnh hưởng tới học tập, sức khoẻ; câu hỏi: học sinh dùng bao lâu, vào mục đích gì, ảnh hưởng ra sao?",
      r"Phương pháp: phiếu khảo sát (ví dụ 100 học sinh), phỏng vấn giáo viên, tham khảo tài liệu về sức khoẻ.",
      r"Kết quả: bảng thời lượng sử dụng, biểu đồ mục đích (học tập, giải trí, mạng xã hội); phân tích ảnh hưởng.",
      r"Kết luận, kiến nghị: thời lượng hợp lí, giải pháp quản lí thời gian.",
      r"Vậy đề cương gồm đặt vấn đề, phương pháp, kết quả, kết luận – kiến nghị và tài liệu tham khảo."])]),
  ]),
 ]),
]

# ======================= TẬP HAI =======================
G12 += [
CH(r"Bài 6. Hồ Chí Minh – “Văn hoá phải soi đường cho quốc dân đi”", [
  r"Đọc: tác gia <b>Hồ Chí Minh</b>; <i>Tuyên ngôn Độc lập</i>; <i>Mộ</i> (Chiều tối), <i>Nguyên tiêu</i> (Rằm tháng giêng); <i>Những trò lố hay là Va-ren và Phan Bội Châu</i>.",
  r"Kiến thức trọng tâm: quan điểm sáng tác, sự nghiệp và phong cách nghệ thuật Hồ Chí Minh; văn chính luận, thơ chữ Hán, truyện kí viết bằng tiếng Pháp.",
  r"Tiếng Việt: các biện pháp làm <b>tăng tính khẳng định, phủ định</b> trong văn bản nghị luận. Viết: <b>báo cáo kết quả bài tập dự án</b>; Nói và nghe: trình bày kết quả bài tập dự án.",
 ], [
 U(r"Tác gia Hồ Chí Minh", [
   r"<b>Hồ Chí Minh</b> (1890–1969), tên khai sinh Nguyễn Sinh Cung, quê Kim Liên, Nam Đàn, Nghệ An; năm 1911 ra đi tìm đường cứu nước; lãnh tụ của cách mạng Việt Nam, đồng thời là nhà văn, nhà thơ lớn. Năm 1990, UNESCO ra nghị quyết kỉ niệm 100 năm ngày sinh, ghi nhận Người là anh hùng giải phóng dân tộc và nhà văn hoá kiệt xuất.",
   r"<b>Quan điểm sáng tác</b>: văn chương là vũ khí phục vụ sự nghiệp cách mạng, nhà văn là “chiến sĩ”; coi trọng <b>tính chân thật</b> và <b>tính dân tộc</b>; khi viết luôn xác định “Viết cho ai? Viết để làm gì? Viết cái gì? Viết thế nào?”. Câu nói “Văn hoá phải soi đường cho quốc dân đi” (Hội nghị Văn hoá toàn quốc, 1946) khẳng định vai trò dẫn đường của văn hoá.",
   r"<b>Sự nghiệp</b>: văn chính luận (<i>Bản án chế độ thực dân Pháp</i>, <i>Tuyên ngôn Độc lập</i>, <i>Lời kêu gọi toàn quốc kháng chiến</i>); truyện và kí (<i>Những trò lố hay là Va-ren và Phan Bội Châu</i>, <i>Vi hành</i>…); thơ ca (<i>Nhật kí trong tù</i> chữ Hán; thơ thời kì ở Việt Bắc như <i>Nguyên tiêu</i>, <i>Cảnh khuya</i>).",
   r"<b>Phong cách</b>: đa dạng mà thống nhất — chính luận ngắn gọn, lập luận chặt chẽ, giàu sức thuyết phục; truyện kí hiện đại, trào phúng sắc sảo; thơ hàm súc, kết hợp cổ điển và hiện đại, giữa chất thép và tâm hồn nghệ sĩ.",
  ], tr("Sự nghiệp văn học", [("Chính luận", "Tuyên ngôn ĐL"), ("Truyện, kí", "Những trò lố…"), ("Thơ ca", "Nhật kí trong tù")], "Ba mảng sáng tác chính của Hồ Chí Minh", w=110),
  [(r"Trình bày quan điểm sáng tác và liên hệ tác phẩm", r"Nêu quan điểm → giải thích → chọn tác phẩm minh hoạ, chỉ ra quan điểm chi phối đối tượng, mục đích, cách viết → kết luận.",
    [(r"Quan điểm “Viết cho ai? Viết để làm gì?” chi phối <i>Tuyên ngôn Độc lập</i> như thế nào?", [
      r"Viết cho ai: đồng bào cả nước và nhân dân thế giới, đặc biệt các nước Đồng minh và thực dân Pháp có âm mưu quay lại.",
      r"Viết để làm gì: tuyên bố độc lập, bác bỏ luận điệu của thực dân, tranh thủ sự ủng hộ quốc tế.",
      r"Viết thế nào: dẫn tuyên ngôn của Mỹ, Pháp; lập luận chặt chẽ, bằng chứng xác thực, lời văn đanh thép.",
      r"Vậy quan điểm sáng tác giúp Người xác định rõ đối tượng, mục đích, từ đó chọn cách viết phù hợp, làm nên sức thuyết phục của bản Tuyên ngôn."])]),
  ]),
 U(r"Tuyên ngôn Độc lập", [
   r"Hoàn cảnh: Cách mạng tháng Tám thành công; ngày <b>2/9/1945</b>, tại quảng trường <b>Ba Đình</b> (Hà Nội), Chủ tịch Hồ Chí Minh đọc bản <i>Tuyên ngôn Độc lập</i>, khai sinh nước Việt Nam Dân chủ Cộng hoà. Bản tuyên ngôn được soạn tại số nhà 48 Hàng Ngang.",
   r"Bố cục: (1) <b>Cơ sở pháp lí</b> — dẫn <i>Tuyên ngôn Độc lập</i> (1776) của Mỹ và <i>Tuyên ngôn Nhân quyền và Dân quyền</i> (1791) của Pháp, khẳng định quyền bình đẳng, quyền sống, tự do, mưu cầu hạnh phúc; (2) <b>Cơ sở thực tế</b> — tố cáo tội ác thực dân Pháp hơn 80 năm, Pháp bán nước ta hai lần cho Nhật, nhân dân ta giành chính quyền từ tay Nhật; (3) <b>Lời tuyên bố</b> độc lập và quyết tâm giữ vững độc lập.",
   r"Nghệ thuật lập luận: dùng chính lời của đối phương (“gậy ông đập lưng ông”); suy rộng từ quyền con người ra <b>quyền dân tộc</b> — đóng góp tư tưởng lớn; bằng chứng xác thực, lí lẽ đanh thép; ngôn ngữ chính xác, giàu sức biểu cảm, giọng văn hùng hồn.",
   r"Giá trị: văn kiện lịch sử khẳng định quyền độc lập; áng văn chính luận mẫu mực. Lưu ý: năm Tuyên ngôn Nhân quyền và Dân quyền của Pháp được trích là năm <b>1791</b> (Hiến pháp Pháp 1791 có lời mở đầu là bản Tuyên ngôn 1789).",
  ], bx([("Cơ sở pháp lí", "TN của Mỹ, Pháp"), ("Thực tế", "tội ác, sự thật"), ("Tuyên bố", "độc lập, quyết tâm")], "Bố cục lập luận của Tuyên ngôn Độc lập", w=108, gap=10),
  [(r"Phân tích nghệ thuật lập luận văn chính luận", r"Xác định mục đích, đối tượng → chỉ ra hệ thống luận điểm → phân tích cách dẫn chứng, lí lẽ, ngôn ngữ → đánh giá sức thuyết phục.",
    [(r"Nêu ý nghĩa của việc mở đầu <i>Tuyên ngôn Độc lập</i> bằng trích dẫn tuyên ngôn của Mỹ và Pháp.", [
      r"Đây là những văn kiện được thế giới thừa nhận ⇒ tạo cơ sở pháp lí vững chắc, không ai chối cãi được.",
      r"Dùng lời của chính nước Pháp để bác bỏ hành động xâm lược của thực dân Pháp ⇒ lập luận sắc bén.",
      r"Đặt cách mạng Việt Nam ngang hàng với các cuộc cách mạng lớn; từ quyền con người suy rộng thành quyền dân tộc.",
      r"Vậy cách mở đầu vừa khéo léo vừa kiên quyết, tạo nền tảng pháp lí và sức thuyết phục cho toàn bộ bản Tuyên ngôn."])]),
  ]),
 U(r"Mộ (Chiều tối) và Nguyên tiêu (Rằm tháng giêng)", [
   r"<i>Mộ</i> (Chiều tối) thuộc tập <i>Nhật kí trong tù</i> (viết bằng chữ Hán, 1942–1943, khi Người bị chính quyền Tưởng Giới Thạch giam giữ ở Quảng Tây). Bài thơ tứ tuyệt: cảnh chiều tối nơi núi rừng (cánh chim mỏi, chòm mây trôi) và cảnh cô gái xóm núi xay ngô, <b>lò than đã rực hồng</b>.",
   r"Vận động của hình tượng trong <i>Mộ</i>: từ chiều tối đến tối, từ bóng tối đến ánh sáng (chữ “hồng” — “nhãn tự”), từ buồn đến ấm áp ⇒ tâm hồn yêu thiên nhiên, yêu con người lao động, tinh thần lạc quan, hướng về sự sống dù đang bị đày ải.",
   r"<i>Nguyên tiêu</i> (Rằm tháng giêng) viết năm <b>1948</b> ở chiến khu Việt Bắc, thời kì đầu kháng chiến chống Pháp. Cảnh đêm rằm tràn ngập ánh trăng, sông nước, bầu trời xuân; giữa cảnh ấy, người chiến sĩ “bàn việc quân”, khuya về “trăng ngân đầy thuyền” ⇒ kết hợp phong thái ung dung của thi nhân và bản lĩnh nhà cách mạng.",
   r"Nghệ thuật chung: thể thơ tứ tuyệt chữ Hán, bút pháp <b>cổ điển</b> (thi liệu trăng, mây, chim, sông) kết hợp tinh thần <b>hiện đại</b> (con người là trung tâm, hướng về ánh sáng, sự sống). Lưu ý: <i>Nguyên tiêu</i> <b>không</b> thuộc <i>Nhật kí trong tù</i>.",
  ], vs(("Mộ (1942–1943)", ["trong tù, Quảng Tây", "tối → lửa hồng", "lạc quan, nhân ái"]), ("Nguyên tiêu (1948)", ["chiến khu Việt Bắc", "trăng xuân, việc quân", "ung dung, bản lĩnh"]), "và", "Hai bài thơ chữ Hán của Hồ Chí Minh"),
  [(r"Phân tích sự vận động của hình tượng thơ", r"Chỉ ra điểm khởi đầu và kết thúc của hình tượng (thời gian, không gian, ánh sáng, tâm trạng) → phân tích từ ngữ then chốt → ý nghĩa: quan niệm, tâm hồn tác giả.",
    [(r"Phân tích sự vận động của hình tượng thơ trong bài <i>Mộ</i>.", [
      r"Hai câu đầu: chiều muộn, cánh chim mỏi về rừng, chòm mây trôi lững lờ — gợi buồn, mệt mỏi của người tù trên đường chuyển lao.",
      r"Hai câu cuối: cô gái xay ngô, ngô xay xong thì lò than đã rực hồng — thời gian chuyển sang tối nhưng không gian lại bừng sáng, ấm áp.",
      r"Chữ “hồng” là nhãn tự: hình tượng vận động từ bóng tối ra ánh sáng, từ cô đơn đến ấm áp sự sống.",
      r"Vậy sự vận động ấy thể hiện tinh thần lạc quan, luôn hướng về sự sống và con người của Hồ Chí Minh."])]),
  ]),
 U(r"Những trò lố hay là Va-ren và Phan Bội Châu", [
   r"Truyện ngắn viết bằng tiếng Pháp năm <b>1925</b> tại Pháp, nhân sự kiện An-be Va-ren sang nhậm chức Toàn quyền Đông Dương và nhà yêu nước <b>Phan Bội Châu</b> bị thực dân bắt (1925), đưa về nước xét xử.",
   r"Nội dung: tác giả <b>hư cấu</b> cuộc gặp giữa Va-ren và Phan Bội Châu trong nhà tù; Va-ren — một kẻ từng tự xưng đảng viên Xã hội, nay phản bội lí tưởng — huênh hoang dụ dỗ, hứa hẹn; Phan Bội Châu hoàn toàn <b>im lặng</b>, khinh bỉ, khiến mọi “trò lố” của Va-ren trở nên lố bịch.",
   r"Nghệ thuật: trào phúng sắc sảo, giọng văn hóm hỉnh, giễu nhại; tương phản giữa hai nhân vật (lắm lời – im lặng, hèn hạ – cao cả); người kể giả định, phỏng đoán (“chắc rằng”, “có lẽ”) tạo không khí khách quan giả mà đầy mỉa mai.",
   r"Ý nghĩa: vạch trần bản chất phản bội, giả dối của Va-ren và chính sách thực dân; ca ngợi khí phách hiên ngang của Phan Bội Châu; thể hiện tài năng truyện ngắn hiện đại của Nguyễn Ái Quốc.",
  ], vs(("Va-ren", ["huênh hoang, lắm lời", "phản bội lí tưởng", "lố bịch"]), ("Phan Bội Châu", ["im lặng khinh bỉ", "khí phách hiên ngang", "cao cả"]), "↔", "Nghệ thuật tương phản trong truyện"),
  [(r"Phân tích nghệ thuật trào phúng trong truyện", r"Xác định đối tượng trào phúng → thủ pháp (tương phản, giễu nhại, nói mỉa, hư cấu tình huống) → hiệu quả tiếng cười → ý nghĩa tư tưởng.",
    [(r"Nêu ý nghĩa của sự im lặng của Phan Bội Châu trước Va-ren.", [
      r"Im lặng là thái độ khinh bỉ, không thèm đối thoại với kẻ phản bội.",
      r"Tạo tương phản: Va-ren càng nói nhiều, càng hứa hẹn thì càng lố bịch, trơ trẽn.",
      r"Im lặng biến “cuộc gặp” thành màn độc diễn lố lăng của Va-ren — đúng như nhan đề “những trò lố”.",
      r"Vậy sự im lặng là vũ khí đấu tranh, thể hiện khí phách của Phan Bội Châu và là điểm then chốt của tiếng cười trào phúng."])]),
  ]),
 U(r"Tiếng Việt và Viết: tăng tính khẳng định, phủ định; báo cáo dự án", [
   r"Biện pháp <b>tăng tính khẳng định</b>: dùng từ ngữ khẳng định mạnh (“chắc chắn”, “nhất định”, “quyết”), <b>phủ định của phủ định</b> (“không ai không…”, “không thể không…”), điệp ngữ, câu cảm thán, liệt kê bằng chứng. Ví dụ: “Sự thật là dân ta đã lấy lại nước Việt Nam từ tay Nhật, chứ không phải từ tay Pháp.”",
   r"Biện pháp <b>tăng tính phủ định</b>: từ phủ định mạnh (“tuyệt nhiên không”, “chẳng hề”, “không bao giờ”), câu hỏi tu từ mang ý phủ định, cấu trúc “không… mà…”, “chứ không phải…”.",
   r"Tác dụng: làm quan điểm rõ ràng, dứt khoát, tăng sức thuyết phục, bác bỏ mạnh mẽ ý kiến sai. <b>Báo cáo kết quả bài tập dự án</b>: nêu tên dự án, mục tiêu, thành viên – phân công, quá trình thực hiện, sản phẩm, đánh giá (thuận lợi, khó khăn, bài học), kiến nghị.",
   r"Lưu ý: dùng quá nhiều từ khẳng định tuyệt đối khi thiếu bằng chứng sẽ phản tác dụng; báo cáo dự án khác báo cáo nghiên cứu ở chỗ chú trọng quá trình làm việc nhóm và sản phẩm.",
  ], outline([("Giới thiệu", "tên dự án, mục tiêu, nhóm"), ("Quá trình", "các bước, phân công, thời gian"), ("Sản phẩm", "kết quả cụ thể, minh chứng"), ("Đánh giá", "thuận lợi, khó khăn, bài học"), ("Kiến nghị", "hướng phát triển")], "Cấu trúc báo cáo kết quả bài tập dự án"),
  [(r"Nhận diện biện pháp tăng tính khẳng định/phủ định", r"Tìm từ ngữ, cấu trúc đặc biệt (phủ định kép, từ khẳng định mạnh, câu hỏi tu từ, “chứ không phải”) → xác định khẳng định hay phủ định → tác dụng trong lập luận.",
    [(r"Phân tích biện pháp trong câu: “Không một ai có thể phủ nhận quyền tự do của dân tộc ta.”", [
      r"Cấu trúc “không một ai… có thể phủ nhận” — phủ định của phủ định.",
      r"Ý nghĩa: khẳng định tuyệt đối quyền tự do là điều ai cũng phải thừa nhận.",
      r"Tác dụng: giọng điệu dứt khoát, đanh thép, tăng sức thuyết phục hơn câu khẳng định thông thường.",
      r"Vậy câu dùng phủ định kép để tăng tính khẳng định cho luận điểm."])]),
  ]),
 ]),

CH(r"Bài 7. Sự thật trong tác phẩm kí", [
  r"Đọc: <i>Nghệ thuật băm thịt gà</i> (trích <i>Việc làng</i> – Ngô Tất Tố), <i>Bước vào đời</i> (trích <i>Nhớ nghĩ chiều hôm</i> – Đào Duy Anh).",
  r"Kiến thức trọng tâm: <b>phóng sự</b> và <b>hồi kí</b> — tính xác thực, người trần thuật, cái tôi tác giả, sự kết hợp tự sự – miêu tả – nghị luận – biểu cảm.",
  r"Tiếng Việt: ngôn ngữ <b>trang trọng</b> và ngôn ngữ <b>thân mật</b>. Viết: nghị luận về một vấn đề liên quan đến tuổi trẻ (cách ứng xử trong các mối quan hệ gia đình, xã hội); Nói và nghe: trình bày quan điểm về vấn đề đó.",
 ], [
 U(r"Phóng sự, hồi kí và sự thật trong kí", [
   r"<b>Kí</b> là loại hình văn học <b>phi hư cấu</b>, ghi chép người thật, việc thật; giá trị nằm ở <b>tính xác thực</b> và cách nhìn, thái độ của người viết. Một số thể: phóng sự, hồi kí, nhật kí, tuỳ bút, bút kí, du kí.",
   r"<b>Phóng sự</b>: thể kí điều tra, phản ánh kịp thời những vấn đề nóng của đời sống xã hội; người viết trực tiếp quan sát, thu thập dữ kiện, có thể nhập vai; kết hợp tường thuật – miêu tả – bình luận; thường có tính phê phán. Tiêu biểu: Ngô Tất Tố, Vũ Trọng Phụng, Tam Lang.",
   r"<b>Hồi kí</b>: người viết kể lại những sự việc đã trải qua hoặc chứng kiến trong quá khứ, thường xưng “tôi”; sự thật được nhìn qua kí ức nên có tính chủ quan, nhưng phải trung thực. Giá trị: tư liệu về thời đại và chân dung tinh thần của tác giả.",
   r"Lưu ý hay nhầm: kí có thể dùng một số yếu tố tưởng tượng, liên tưởng nhưng không được bịa đặt sự kiện; phân biệt người kể “tôi” trong hồi kí (chính tác giả) với người kể “tôi” trong truyện (nhân vật hư cấu).",
  ], vs(("Phóng sự", ["điều tra, thời sự", "dữ kiện, quan sát", "tính phê phán"]), ("Hồi kí", ["kể lại quá khứ", "xưng “tôi” – tác giả", "kí ức, chiêm nghiệm"]), "kí", "Hai thể kí trọng tâm của Bài 7"),
  [(r"Nhận diện thể kí và yếu tố sự thật", r"Xét đối tượng (sự việc thời sự hay kí ức) → người kể → dấu hiệu xác thực (thời gian, địa điểm, nhân vật thật, số liệu) → thái độ người viết → xác định thể kí.",
    [(r"Một văn bản ghi chép tỉ mỉ các hủ tục ăn uống ở làng quê năm 1940, có số liệu, nhân vật thật, giọng mỉa mai. Một văn bản khác, tác giả già kể về những năm đầu đi làm. Xác định thể loại.", [
      r"Văn bản 1: phản ánh vấn đề xã hội đương thời, có dữ kiện điều tra, giọng phê phán ⇒ phóng sự.",
      r"Văn bản 2: kể lại quá khứ của chính tác giả, xưng “tôi”, mang tính chiêm nghiệm ⇒ hồi kí.",
      r"Cả hai đều phi hư cấu, giá trị dựa trên sự thật.",
      r"Vậy văn bản 1 là phóng sự, văn bản 2 là hồi kí."])]),
  ]),
 U(r"Nghệ thuật băm thịt gà (Ngô Tất Tố)", [
   r"<b>Ngô Tất Tố</b> (1893–1954), nhà văn, nhà báo, học giả; nổi tiếng với tiểu thuyết <i>Tắt đèn</i>, phóng sự <i>Việc làng</i> (1940), <i>Tập án cái đình</i>. <i>Việc làng</i> phơi bày những hủ tục nặng nề ở nông thôn Bắc Bộ trước Cách mạng.",
   r"Đoạn trích kể về tục chia phần thịt gà ở chốn đình trung: con gà nhỏ phải chia đủ cho nhiều người theo ngôi thứ, nên người băm thịt phải có “nghệ thuật” — băm sao cho mỗi miếng đều có “phần” và giữ đúng thứ bậc; sự chia chác ấy dẫn tới tranh giành, cãi vã, kiện tụng vì “miếng” ăn mà thực chất là vì <b>danh phận</b>.",
   r"Nghệ thuật: chi tiết thực, cụ thể, có tính điều tra; giọng văn <b>mỉa mai, trào phúng</b> (gọi việc băm thịt là “nghệ thuật”); kết hợp tự sự, miêu tả và bình luận. Ý nghĩa: phê phán hủ tục, thói tranh giành ngôi thứ “miếng giữa làng hơn sàng xó bếp”, gánh nặng đè lên người nông dân.",
   r"Lưu ý: nhan đề là cách nói mỉa — việc tầm thường được gọi là “nghệ thuật”, qua đó bộc lộ thái độ phê phán.",
  ], bx([("Con gà nhỏ", "nhiều người chia"), ("Băm “khéo”", "đúng ngôi thứ"), ("Tranh giành", "vì danh phận")], "Hủ tục chia phần qua đoạn trích", w=104),
  [(r"Phân tích giá trị hiện thực và thái độ người viết trong phóng sự", r"Xác định vấn đề xã hội được phản ánh → chi tiết, dữ kiện tiêu biểu → giọng điệu, lời bình luận → thái độ, ý nghĩa phê phán.",
    [(r"Thái độ của Ngô Tất Tố được thể hiện như thế nào qua nhan đề <i>Nghệ thuật băm thịt gà</i>?", [
      r"Gọi việc băm thịt gà là “nghệ thuật” là cách nói mỉa, nâng việc tầm thường lên cao trọng.",
      r"Qua đó tác giả giễu cợt sự cầu kì, lố bịch của tục chia phần theo ngôi thứ.",
      r"Sâu xa là phê phán hủ tục làng xã, sự tranh giành danh phận làm khổ người dân quê.",
      r"Vậy nhan đề thể hiện thái độ mỉa mai, phê phán sâu sắc của nhà phóng sự đối với hủ tục nông thôn."])]),
  ]),
 U(r"Bước vào đời (Đào Duy Anh)", [
   r"<b>Đào Duy Anh</b> (1904–1988), nhà sử học, nhà nghiên cứu văn hoá, ngôn ngữ, từ điển học lớn (<i>Việt Nam văn hoá sử cương</i>, <i>Hán – Việt từ điển</i>…). Hồi kí <i>Nhớ nghĩ chiều hôm</i> (viết những năm 1970, xuất bản 1989) ghi lại cuộc đời và những suy ngẫm của ông.",
   r"Đoạn trích <i>Bước vào đời</i>: tác giả nhớ lại những năm tháng tuổi trẻ — học hành, đi làm, tiếp xúc với sách báo, các phong trào yêu nước và tư tưởng mới đầu thế kỉ XX, những lựa chọn đầu tiên trên con đường lập thân.",
   r"Đặc điểm hồi kí: người kể “tôi” là tác giả; sự thật lịch sử (bối cảnh xã hội, nhân vật có thật) đan xen với cảm xúc, nhận xét của người viết khi nhìn lại từ tuổi già; giọng văn điềm đạm, chân thành, giàu tính chiêm nghiệm.",
   r"Ý nghĩa: cung cấp tư liệu quý về một thời kì lịch sử, đồng thời cho thấy hành trình trưởng thành, khát vọng tri thức của một trí thức yêu nước — gợi bài học cho người trẻ hôm nay về việc chọn hướng đi.",
  ], timeline([(60, "Tuổi trẻ", "học hành"), (180, "Bước vào đời", "đi làm, tư tưởng mới"), (300, "Chiều hôm", "viết hồi kí")], "Hai lớp thời gian trong hồi kí: thời được kể và thời kể"),
  [(r"Phân tích sự kết hợp sự thật và cái tôi trong hồi kí", r"Chỉ ra sự kiện, nhân vật có thật → chỉ ra lời nhận xét, cảm xúc của người viết ở thời điểm kể → phân tích hai điểm nhìn (quá khứ – hiện tại) → giá trị.",
    [(r"Vì sao nói hồi kí <i>Bước vào đời</i> vừa có giá trị tư liệu vừa có giá trị văn học?", [
      r"Giá trị tư liệu: ghi lại bối cảnh xã hội, phong trào, nhân vật có thật đầu thế kỉ XX qua người trong cuộc.",
      r"Giá trị văn học: cái tôi tác giả với cảm xúc, suy ngẫm, cách kể chân thành, chọn lọc chi tiết.",
      r"Sự kết hợp điểm nhìn tuổi trẻ (trải nghiệm) và tuổi già (chiêm nghiệm) tạo chiều sâu.",
      r"Vậy hồi kí có giá trị kép: tư liệu lịch sử xác thực và chân dung tinh thần sinh động của một trí thức."])]),
  ]),
 U(r"Tiếng Việt và Viết: ngôn ngữ trang trọng, thân mật; nghị luận về ứng xử", [
   r"<b>Ngôn ngữ trang trọng</b>: dùng trong giao tiếp chính thức (văn bản hành chính, phát biểu, nghi lễ, với người trên/người lạ): từ ngữ chuẩn mực, nhiều từ Hán Việt, câu đầy đủ, xưng hô lịch sự. <b>Ngôn ngữ thân mật</b>: dùng trong giao tiếp thân tình (gia đình, bạn bè): khẩu ngữ, từ địa phương, câu tỉnh lược, từ tình thái, xưng hô gần gũi.",
   r"Lựa chọn phong cách ngôn ngữ phụ thuộc <b>quan hệ</b> giữa người nói – người nghe, <b>hoàn cảnh</b>, <b>mục đích</b>. Dùng sai (thân mật trong buổi lễ, quá trang trọng với bạn thân) gây phản cảm hoặc xa cách.",
   r"Bài nghị luận về <b>cách ứng xử trong các mối quan hệ gia đình, xã hội</b>: giải thích vấn đề, phân tích biểu hiện (ứng xử với cha mẹ, thầy cô, bạn bè, cộng đồng, trên mạng), nguyên nhân, hậu quả của ứng xử thiếu văn hoá, giải pháp và bài học.",
   r"Nói và nghe: trình bày quan điểm rõ ràng, có lí lẽ – bằng chứng, dùng ngôn ngữ phù hợp hoàn cảnh (trang trọng khi thuyết trình), tôn trọng người nghe.",
  ], vs(("Trang trọng", ["chính thức, nghi lễ", "từ chuẩn, Hán Việt", "câu đầy đủ"]), ("Thân mật", ["gia đình, bạn bè", "khẩu ngữ, tình thái", "câu tỉnh lược"]), "≠", "Ngôn ngữ trang trọng và ngôn ngữ thân mật"),
  [(r"Chuyển đổi và nhận xét phong cách ngôn ngữ", r"Xác định hoàn cảnh, quan hệ giao tiếp → nhận diện dấu hiệu từ ngữ, câu, xưng hô → nhận xét sự phù hợp → chuyển đổi nếu cần.",
    [(r"Một học sinh mở đầu bài phát biểu ở lễ khai giảng: “Ê mọi người, hôm nay tụi mình khai giảng nè!” Nhận xét và sửa.", [
      r"Hoàn cảnh: buổi lễ chính thức, có thầy cô, khách mời ⇒ cần ngôn ngữ trang trọng.",
      r"Câu đã dùng khẩu ngữ, xưng hô thân mật (“ê”, “tụi mình”, “nè”) ⇒ không phù hợp.",
      r"Sửa: “Kính thưa các thầy cô giáo, thưa các bạn học sinh thân mến! Hôm nay, chúng ta cùng hân hoan dự lễ khai giảng năm học mới.”",
      r"Vậy câu gốc dùng ngôn ngữ thân mật sai hoàn cảnh, cần chuyển sang ngôn ngữ trang trọng."])]),
  ]),
 ]),
]

G12 += [
CH(r"Bài 8. Dữ liệu trong văn bản thông tin", [
  r"Đọc: các văn bản thông tin tổng hợp trong sách (<i>Pa-ra-na</i>; <i>Giáo dục khai phóng ở Việt Nam nhìn từ Đông Kinh Nghĩa Thục</i>; <i>Đời muối</i>).",
  r"Kiến thức trọng tâm: <b>dữ liệu</b> (sơ cấp, thứ cấp), độ <b>tin cậy</b> của dữ liệu; cách trình bày dữ liệu (số liệu, bảng, biểu đồ, hình ảnh); quan điểm, thái độ người viết trong văn bản thông tin.",
  r"Tiếng Việt: <b>tôn trọng và bảo vệ quyền sở hữu trí tuệ</b>. Viết: <b>thư trao đổi về công việc hoặc một vấn đề đáng quan tâm</b>; Nói và nghe: <b>tranh biện</b> về một vấn đề đời sống.",
 ], [
 U(r"Dữ liệu và độ tin cậy của văn bản thông tin", [
   r"<b>Dữ liệu</b> là các sự kiện, số liệu, hình ảnh, trích dẫn… được dùng làm cơ sở cho thông tin. <b>Dữ liệu sơ cấp</b>: do người viết trực tiếp thu thập (khảo sát, phỏng vấn, quan sát, thí nghiệm). <b>Dữ liệu thứ cấp</b>: lấy từ nguồn đã công bố (sách, báo, báo cáo thống kê, công trình nghiên cứu).",
   r"Đánh giá <b>độ tin cậy</b>: nguồn có uy tín không (cơ quan thống kê, tổ chức khoa học, tác giả chuyên môn); dữ liệu có mới, cụ thể, kiểm chứng được không; có mâu thuẫn với nguồn khác không; người viết có lợi ích riêng, có chọn lọc thiên lệch không.",
   r"Văn bản thông tin tổng hợp thường kết hợp nhiều phương thức (thuyết minh, tự sự, miêu tả, nghị luận) và phương tiện phi ngôn ngữ (bảng, biểu đồ, ảnh). Người đọc cần tách <b>thông tin khách quan</b> và <b>quan điểm, đánh giá</b> của người viết.",
   r"Lưu ý hay nhầm: dữ liệu có nguồn chưa chắc đã đúng nếu đã cũ hoặc bị trích sai ngữ cảnh; một con số đơn lẻ không đủ để khái quát.",
  ], tr("Dữ liệu", [("Sơ cấp", "khảo sát, phỏng vấn"), ("Thứ cấp", "sách, báo, báo cáo"), ("Độ tin cậy", "nguồn, thời điểm")], "Phân loại và đánh giá dữ liệu", w=110),
  [(r"Phân loại dữ liệu và đánh giá độ tin cậy", r"Xác định ai thu thập dữ liệu (người viết hay nguồn khác) → sơ cấp / thứ cấp → xét nguồn, thời điểm, cách kiểm chứng → kết luận độ tin cậy.",
    [(r"Một bài báo về ô nhiễm nhựa dùng: (1) kết quả phóng viên tự khảo sát 50 hộ dân ven biển; (2) số liệu từ báo cáo của một tổ chức môi trường quốc tế năm 2023; (3) một bình luận ẩn danh trên mạng xã hội. Phân loại và đánh giá.", [
      r"(1) Phóng viên tự thu thập ⇒ dữ liệu sơ cấp; đáng tin ở mức mô tả địa phương nhưng mẫu nhỏ, khó khái quát.",
      r"(2) Lấy từ báo cáo đã công bố ⇒ dữ liệu thứ cấp; nguồn uy tín, khá mới ⇒ độ tin cậy cao.",
      r"(3) Bình luận ẩn danh ⇒ không rõ nguồn, không kiểm chứng ⇒ độ tin cậy thấp, chỉ nên dùng minh hoạ ý kiến.",
      r"Vậy (1) là sơ cấp, (2) là thứ cấp đáng tin nhất, (3) thiếu tin cậy."])]),
  ]),
 U(r"Giáo dục khai phóng ở Việt Nam nhìn từ Đông Kinh Nghĩa Thục", [
   r"<b>Đông Kinh Nghĩa Thục</b> là trường học do các sĩ phu yêu nước mở tại Hà Nội năm <b>1907</b> (thục trưởng Lương Văn Can, giám học Nguyễn Quyền…), không thu học phí, dạy chữ Quốc ngữ, khoa học thực dụng, tư tưởng mới; có ban diễn thuyết, ban tu thư, cổ động đổi mới phong tục (cắt tóc ngắn, mặc áo ngắn, dùng hàng nội). Trường bị thực dân Pháp đóng cửa cuối năm 1907.",
   r"<b>Giáo dục khai phóng</b>: nền giáo dục hướng tới phát triển con người toàn diện, biết tư duy độc lập, phản biện, có tinh thần tự do và trách nhiệm xã hội — thay vì chỉ học thuộc, học để làm quan. Văn bản cho thấy Đông Kinh Nghĩa Thục mang tinh thần khai phóng sớm trong lịch sử giáo dục Việt Nam.",
   r"Cách dùng dữ liệu: dẫn sự kiện lịch sử, tư liệu về chương trình học, tài liệu của nhà trường; so sánh với nền giáo dục khoa cử cũ và giáo dục hiện đại; rút ra bài học cho giáo dục hôm nay.",
   r"Đánh giá: văn bản là văn bản thông tin có yếu tố nghị luận — người viết vừa cung cấp dữ liệu lịch sử vừa bày tỏ quan điểm về đổi mới giáo dục.",
  ], vs(("Giáo dục khoa cử", ["học thuộc kinh sử", "để thi đỗ làm quan", "chữ Hán"]), ("Đông Kinh N.T.", ["Quốc ngữ, thực học", "khai dân trí", "tư tưởng mới"]), "→", "Tinh thần đổi mới của Đông Kinh Nghĩa Thục"),
  [(r"Xác định thông tin chính và quan điểm người viết", r"Tìm đề tài và thông tin cơ bản (ai, khi nào, ở đâu, làm gì) → dữ liệu minh chứng → câu văn bày tỏ đánh giá → khái quát quan điểm.",
    [(r"Trong văn bản về Đông Kinh Nghĩa Thục, câu “Đó là một mô hình giáo dục khai phóng sớm, đáng để hôm nay suy ngẫm” là thông tin hay quan điểm? Vì sao?", [
      r"Câu không nêu sự kiện kiểm chứng được mà đưa ra nhận định, đánh giá (“mô hình khai phóng sớm”, “đáng suy ngẫm”).",
      r"Nhận định dựa trên dữ liệu đã trình bày trước (chương trình học, mục đích khai dân trí).",
      r"Thể hiện thái độ trân trọng và mong muốn rút bài học cho giáo dục hiện nay.",
      r"Vậy đó là quan điểm của người viết, được xây dựng trên cơ sở dữ liệu lịch sử."])]),
  ]),
 U(r"Tiếng Việt: tôn trọng và bảo vệ quyền sở hữu trí tuệ", [
   r"<b>Quyền sở hữu trí tuệ</b> là quyền của tổ chức, cá nhân đối với tài sản trí tuệ: <b>quyền tác giả</b> (tác phẩm văn học, nghệ thuật, khoa học), quyền liên quan, quyền sở hữu công nghiệp (sáng chế, nhãn hiệu…), quyền đối với giống cây trồng. Ở Việt Nam được quy định trong Luật Sở hữu trí tuệ.",
   r"Khi viết: <b>trích dẫn</b> nguyên văn phải đặt trong ngoặc kép và ghi nguồn; <b>diễn giải</b> ý người khác cũng phải ghi nguồn; lập danh mục tài liệu tham khảo (tác giả, năm, tên tài liệu, nơi xuất bản/đường dẫn, ngày truy cập).",
   r"<b>Đạo văn</b>: dùng ý tưởng, câu chữ, hình ảnh, số liệu của người khác mà không ghi nguồn, coi như của mình. Hậu quả: vi phạm đạo đức học thuật, có thể vi phạm pháp luật; làm mất uy tín.",
   r"Lưu ý: ghi nguồn không có nghĩa được chép tràn lan — phần trích dẫn phải hợp lí, phục vụ lập luận của mình; ảnh, nhạc trên mạng cũng có quyền tác giả.",
  ], bx([("Trích dẫn", "ngoặc kép + nguồn"), ("Diễn giải", "vẫn ghi nguồn"), ("Tài liệu TK", "đủ thông tin")], "Ba thao tác tôn trọng quyền tác giả khi viết", w=104),
  [(r"Nhận diện vi phạm và cách trích dẫn đúng", r"Xem đoạn viết có dùng ý/câu chữ của người khác không → có ghi nguồn không → nếu thiếu, sửa bằng trích dẫn trực tiếp hoặc gián tiếp kèm nguồn.",
    [(r"Một bạn chép nguyên một đoạn trong bài báo vào bài thuyết trình, không ghi tên tác giả. Nhận xét và sửa.", [
      r"Chép nguyên văn mà không ghi nguồn ⇒ hành vi đạo văn, vi phạm quyền tác giả.",
      r"Cách sửa 1: đặt đoạn trích trong ngoặc kép, ghi rõ tác giả, tên bài báo, tên báo, ngày đăng.",
      r"Cách sửa 2: tóm tắt ý bằng lời của mình và vẫn ghi nguồn; bổ sung vào danh mục tài liệu tham khảo.",
      r"Vậy cần trích dẫn có ngoặc kép và nguồn hoặc diễn giải kèm nguồn để tôn trọng quyền tác giả."])]),
  ]),
 U(r"Viết thư trao đổi và Nói: tranh biện", [
   r"<b>Thư trao đổi về công việc hoặc một vấn đề đáng quan tâm</b>: gửi tới cá nhân, tổ chức để trình bày, đề xuất, góp ý. Cấu trúc: địa điểm, thời gian; lời chào, xưng hô phù hợp; lí do viết thư; nội dung trao đổi (thực trạng, ý kiến, đề xuất có lí lẽ, dữ liệu); lời cảm ơn, mong hồi âm; kí tên.",
   r"Yêu cầu: mục đích rõ, ngôn ngữ lịch sự, trang trọng; thông tin chính xác; đề xuất cụ thể, khả thi; tôn trọng người nhận.",
   r"<b>Tranh biện</b>: hai đội (ủng hộ – phản đối) đưa lí lẽ, bằng chứng bảo vệ quan điểm về một vấn đề; có quy trình: nêu quan điểm, lập luận, phản biện, tổng kết. Cần nghe kĩ để phản bác đúng trọng tâm, tranh luận ý kiến chứ không công kích cá nhân.",
   r"Lưu ý hay nhầm: thư trao đổi không phải đơn từ (đơn có mẫu hành chính, mục đích đề nghị giải quyết quyền lợi); tranh biện không nhằm “thắng bằng mọi giá” mà để làm sáng tỏ vấn đề.",
  ], outline([("Mở đầu", "địa điểm, ngày, lời chào"), ("Lí do", "vì sao viết thư"), ("Nội dung", "thực trạng, ý kiến, đề xuất"), ("Kết thư", "cảm ơn, mong hồi âm, kí tên")], "Bố cục thư trao đổi về công việc / vấn đề"),
  [(r"Lập dàn ý thư trao đổi", r"Xác định người nhận và mục đích → nêu lí do → trình bày thực trạng có dữ liệu → đề xuất cụ thể → kết thư lịch sự.",
    [(r"Lập dàn ý thư gửi Ban Giám hiệu đề xuất lắp thêm thùng phân loại rác trong trường.", [
      r"Mở đầu: địa điểm, ngày tháng; “Kính gửi Ban Giám hiệu…”; giới thiệu người viết (lớp, vai trò).",
      r"Lí do: rác thải nhựa trong trường tăng, chưa được phân loại.",
      r"Nội dung: dữ liệu khảo sát của lớp (số thùng hiện có, lượng rác nhựa); đề xuất số thùng, vị trí đặt, phân công lớp tuyên truyền.",
      r"Kết thư: cảm ơn, mong nhận được phản hồi; kí tên.",
      r"Vậy dàn ý gồm mở đầu, lí do, nội dung có dữ liệu – đề xuất, và kết thư lịch sự."])]),
  ]),
 ]),

CH(r"Bài 9. Văn học và cuộc đời", [
  r"Đọc: <i>Vội vàng</i> (Xuân Diệu), <i>Trở về</i> (Thạch Lam) và văn bản kết nối bàn về mối quan hệ văn học – cuộc đời.",
  r"Kiến thức trọng tâm: văn học bắt nguồn từ cuộc đời, phản ánh và tác động trở lại cuộc đời; vai trò của người đọc trong việc kiến tạo ý nghĩa tác phẩm.",
  r"Tiếng Việt: <b>giữ gìn và phát triển tiếng Việt</b>. Viết: <b>bài phát biểu trong lễ phát động một phong trào hoặc hoạt động xã hội</b>; Nói và nghe: thuyết trình về <b>cơ hội và thách thức đối với đất nước</b>.",
 ], [
 U(r"Văn học và cuộc đời; bài thơ Vội vàng (Xuân Diệu)", [
   r"Văn học lấy chất liệu từ <b>cuộc đời</b>, phản ánh hiện thực qua lăng kính chủ quan của nhà văn; đồng thời tác động trở lại cuộc đời bằng chức năng <b>nhận thức, giáo dục, thẩm mĩ</b>. Mỗi thời đại, mỗi người đọc có thể khám phá ý nghĩa mới trong tác phẩm.",
   r"<b>Xuân Diệu</b> (1916–1985), “nhà thơ mới nhất trong các nhà thơ mới” (Hoài Thanh). <i>Vội vàng</i> in trong tập <i>Thơ thơ</i> (1938). Bài thơ thể hiện quan niệm sống mới: thời gian tuyến tính, một đi không trở lại, tuổi trẻ ngắn ngủi ⇒ phải <b>sống vội vàng, cuồng nhiệt</b>, tận hưởng vẻ đẹp trần thế.",
   r"Bố cục: (1) khát vọng níu giữ vẻ đẹp (“tắt nắng”, “buộc gió”); (2) bức tranh thiên nhiên mùa xuân như “bữa tiệc trần gian” (ong bướm, hoa đồng nội, “tháng giêng ngon như một cặp môi gần”); (3) nỗi băn khoăn về thời gian trôi; (4) lời giục giã “mau đi thôi!”, khát khao “ôm”, “riết”, “say”, “thâu”, “cắn” vào cuộc sống.",
   r"Nghệ thuật: cái tôi cá nhân mạnh mẽ; hình ảnh mới lạ, lấy con người làm chuẩn mực cái đẹp; điệp ngữ, nhịp thơ dồn dập, động từ mạnh; kết hợp mạch cảm xúc và mạch lí luận. Lưu ý: “sống vội vàng” không phải hưởng thụ ích kỉ mà là quý trọng từng khoảnh khắc sống có ý nghĩa.",
  ], bx([("Níu giữ", "tắt nắng, buộc gió"), ("Bữa tiệc", "xuân trần gian"), ("Giục giã", "mau đi thôi!")], "Mạch cảm xúc bài thơ Vội vàng", w=104),
  [(r"Phân tích quan niệm sống thể hiện trong bài thơ", r"Tìm câu thơ thể hiện quan niệm → phân tích cơ sở (cảm nhận thời gian, giá trị cuộc sống) → biểu hiện qua hình ảnh, từ ngữ → đánh giá ý nghĩa tích cực, hạn chế.",
    [(r"Quan niệm về thời gian và lối sống trong <i>Vội vàng</i> có gì mới so với thơ trung đại?", [
      r"Thơ trung đại thường quan niệm thời gian tuần hoàn, con người hoà vào vũ trụ, ít bộc lộ cái tôi.",
      r"Xuân Diệu cảm nhận thời gian tuyến tính, một đi không trở lại, đo bằng sinh mệnh cá nhân (“lòng tôi rộng nhưng lượng trời cứ chật”).",
      r"Từ đó đề xuất lối sống vội vàng, cuồng nhiệt, tận hưởng tuổi trẻ và vẻ đẹp trần thế.",
      r"Vậy quan niệm của Xuân Diệu mới mẻ, đề cao giá trị cá nhân và cuộc sống trần thế, khuyến khích sống hết mình, có ý nghĩa."])]),
  ]),
 U(r"Trở về (Thạch Lam)", [
   r"<b>Thạch Lam</b> (1910–1942), thành viên Tự lực văn đoàn, cây bút truyện ngắn trữ tình, tinh tế, giàu lòng thương người. Ông quan niệm văn chương phải làm người đọc “thấy những vẻ đẹp chính đáng của cuộc đời” và “làm cho lòng người trong sạch và phong phú hơn”.",
   r"Truyện <i>Trở về</i>: Tâm — một người con rời quê ra thành phố, làm ăn khấm khá, lấy vợ giàu, sống xa hoa — sau nhiều năm mới về thăm mẹ già nghèo ở quê. Trước tình thương nồng hậu của mẹ, Tâm tỏ ra lạnh nhạt, dửng dưng, vội vã đưa tiền rồi đi, coi quê nhà như xa lạ.",
   r"Ý nghĩa: phê phán lối sống vô cảm, sự tha hoá của con người khi chạy theo vật chất, đánh mất tình mẫu tử và cội nguồn; trân trọng tình mẹ bao dung. Nghệ thuật: truyện ít sự kiện, chú trọng diễn biến tâm lí; chi tiết nhỏ giàu sức gợi; giọng văn nhẹ nhàng mà thấm thía.",
   r"Liên hệ “văn học và cuộc đời”: câu chuyện thời xưa vẫn mang tính thời sự — nhắc người đọc hôm nay đừng để nhịp sống hiện đại làm phai nhạt tình thân.",
  ], vs(("Người mẹ", ["nghèo, già yếu", "thương con, mong đợi", "bao dung"]), ("Tâm", ["giàu có, thành thị", "lạnh nhạt, vội vã", "xa rời cội nguồn"]), "↔", "Tương phản giữa hai nhân vật trong truyện Trở về"),
  [(r"Phân tích nhân vật qua chi tiết tâm lí", r"Chọn chi tiết (cử chỉ, lời nói, ý nghĩ) → nhận xét tâm lí, tính cách → nguyên nhân → thái độ của tác giả và thông điệp.",
    [(r"Phân tích thái độ của Tâm khi trở về thăm mẹ.", [
      r"Tâm về quê vì một việc ngẫu nhiên chứ không vì nhớ mẹ; nhìn cảnh nhà nghèo với vẻ khó chịu.",
      r"Mẹ hỏi han ân cần, Tâm trả lời qua loa, không muốn nghe chuyện quê; vội đưa tiền rồi ra đi — coi tiền thay cho tình cảm.",
      r"Nguyên nhân: lối sống thị thành, giàu sang đã làm tâm hồn Tâm khô cằn, ích kỉ.",
      r"Vậy thái độ lạnh nhạt của Tâm cho thấy sự tha hoá về tình cảm; qua đó Thạch Lam phê phán lối sống vô cảm và đề cao tình mẫu tử."])]),
  ]),
 U(r"Tiếng Việt và Viết: giữ gìn tiếng Việt; bài phát biểu phát động", [
   r"<b>Giữ gìn và phát triển tiếng Việt</b>: dùng tiếng Việt đúng chuẩn (phát âm, chính tả, từ ngữ, ngữ pháp); tránh lạm dụng từ nước ngoài, “ngôn ngữ mạng” trong hoàn cảnh trang trọng; tiếp nhận có chọn lọc từ mới, thuật ngữ để làm giàu tiếng Việt; tôn trọng sự đa dạng phương ngữ.",
   r"<b>Bài phát biểu trong lễ phát động một phong trào/hoạt động xã hội</b>: mở đầu chào hỏi trang trọng, giới thiệu bản thân; nêu ý nghĩa, mục đích phong trào; nội dung, hình thức tham gia, thời gian; lời kêu gọi giàu cảm xúc, cảm ơn.",
   r"Yêu cầu: ngắn gọn (thường 3–5 phút), ngôn ngữ trang trọng nhưng truyền cảm; có dữ liệu thuyết phục; câu kêu gọi rõ ràng. <b>Thuyết trình về cơ hội và thách thức đối với đất nước</b>: nêu bối cảnh, phân tích cơ hội (hội nhập, công nghệ…), thách thức (cạnh tranh, môi trường…), trách nhiệm của người trẻ.",
   r"Lưu ý: bài phát biểu viết để <b>nói</b> nên câu không quá dài, có điểm nhấn, lặp lại ý chính, chú ý giao lưu với người nghe.",
  ], outline([("Mở đầu", "kính thưa…, giới thiệu bản thân"), ("Ý nghĩa", "vì sao phát động phong trào"), ("Nội dung", "hoạt động, cách tham gia"), ("Kêu gọi", "lời hiệu triệu, cảm ơn")], "Bố cục bài phát biểu lễ phát động"),
  [(r"Sửa lỗi dùng tiếng Việt chưa chuẩn", r"Xác định từ ngữ lai tạp, sai chính tả, khẩu ngữ không hợp hoàn cảnh → thay bằng từ tiếng Việt tương đương chuẩn mực → kiểm tra lại sự phù hợp.",
    [(r"Sửa câu trong bài phát biểu: “Phong trào này rất là ok, các bạn nhớ join đầy đủ để cùng nhau góp sức cho môi trường nha!”", [
      r"Lỗi: dùng từ nước ngoài không cần thiết (“ok”, “join”) và khẩu ngữ (“rất là”, “nha”) trong hoàn cảnh trang trọng.",
      r"Thay: “ok” → “ý nghĩa”; “join” → “tham gia”; bỏ “rất là”, “nha”.",
      r"Câu sửa: “Đây là một phong trào rất ý nghĩa; mong các bạn tích cực tham gia để cùng chung tay bảo vệ môi trường!”",
      r"Vậy cần thay từ lai tạp và khẩu ngữ bằng từ tiếng Việt chuẩn mực, phù hợp lễ phát động."])]),
  ]),
 ]),
]

G12 += [
CH(r"Ôn tập và ôn thi tốt nghiệp THPT", [
  r"Hệ thống thể loại, kiến thức tiếng Việt và kiểu bài viết của lớp 12 (và cả cấp THPT).",
  r"Cấu trúc đề thi tốt nghiệp THPT môn Ngữ văn theo chương trình 2018 (từ năm 2025): tự luận, 120 phút; <b>Đọc hiểu 4,0 điểm</b>, <b>Viết 6,0 điểm</b> (đoạn văn nghị luận khoảng 200 chữ: 2,0 điểm; bài văn nghị luận khoảng 600 chữ: 4,0 điểm); ngữ liệu ngoài sách giáo khoa.",
 ], [
 U(r"Ôn tập: thể loại, tiếng Việt lớp 12", [
   r"<b>Tiểu thuyết</b>: bức tranh đời sống rộng, nhân vật phức tạp, kết cấu (tuyến tính/phi tuyến), trào phúng (<i>Số đỏ</i>) và hiện đại (<i>Nỗi buồn chiến tranh</i>). <b>Truyện có yếu tố kì ảo</b>: truyền kì (<i>Hải khẩu linh từ</i>) và hiện đại (<i>Muối của rừng</i>). <b>Thơ</b>: thế giới hình tượng — trung đại (<i>Cảm hoài</i>, thơ chữ Hán Hồ Chí Minh), hiện đại (<i>Tây Tiến</i>, <i>Vội vàng</i>), tượng trưng – siêu thực (<i>Đàn ghi ta của Lor-ca</i>).",
   r"<b>Nghị luận</b>: lập luận, tính khách quan (<i>Nhìn về vốn văn hoá dân tộc</i>), văn chính luận (<i>Tuyên ngôn Độc lập</i>). <b>Hài kịch</b>: xung đột hài, thủ pháp gây cười (<i>Quan thanh tra</i>, <i>Quẫn</i>). <b>Kí</b>: phóng sự, hồi kí (<i>Việc làng</i>, <i>Nhớ nghĩ chiều hôm</i>). <b>Văn bản thông tin</b>: dữ liệu sơ cấp – thứ cấp, độ tin cậy.",
   r"<b>Tiếng Việt lớp 12</b>: nói mỉa, nghịch ngữ; biện pháp tu từ trong thơ; lỗi lô-gíc, câu mơ hồ; điển cố; tăng tính khẳng định/phủ định; ngôn ngữ trang trọng – thân mật; quyền sở hữu trí tuệ, trích dẫn; giữ gìn và phát triển tiếng Việt.",
  ], S(360, 196, table(10, 10, [["Thể loại", "Trọng tâm", "Tác phẩm"], ["Tiểu thuyết", "kết cấu, trào phúng", "Số đỏ"], ["Thơ", "thế giới hình tượng", "Tây Tiến"], ["Nghị luận", "lập luận, khách quan", "Tuyên ngôn ĐL"], ["Truyện kì ảo", "chi tiết kì ảo", "Muối của rừng"], ["Hài kịch", "xung đột hài", "Quan thanh tra"], ["Kí", "sự thật, cái tôi", "Việc làng"]], [86, 140, 114], 24), cap="Bảng ôn tập thể loại lớp 12"),
  [(r"Nhận diện thể loại và biện pháp tu từ trong ngữ liệu mới", r"Dựa vào hình thức và mục đích văn bản → xác định thể loại → tìm dấu hiệu tu từ (vênh nghĩa, kết hợp trái nghĩa, điển cố…) → nêu tác dụng gắn với nội dung.",
    [(r"Ngữ liệu: một đoạn văn xuôi kể việc một quan chức “tận tuỵ” đến mức ngủ gật trong mọi cuộc họp; văn bản có lời thoại và chỉ dẫn in nghiêng. Xác định thể loại và biện pháp tu từ trong từ “tận tuỵ”.", [
      r"Có lời thoại, chỉ dẫn sân khấu, mâu thuẫn gây cười ⇒ hài kịch.",
      r"“Tận tuỵ” đặt cạnh hành động ngủ gật — lời khen trái thực tế ⇒ nói mỉa.",
      r"Tác dụng: tạo tiếng cười châm biếm thói quan liêu, vô trách nhiệm.",
      r"Vậy văn bản là hài kịch và từ “tận tuỵ” được dùng theo lối nói mỉa để châm biếm."])]),
  ]),
 U(r"Ôn thi: đọc hiểu và đoạn văn nghị luận văn học (khoảng 200 chữ)", [
   r"<b>Đọc hiểu</b> (4,0 điểm, thường 5 câu theo mức độ nhận biết → thông hiểu → vận dụng): xác định thể loại, phương thức biểu đạt, người kể/điểm nhìn, chi tiết, biện pháp tu từ; hiểu nội dung, thông điệp; nhận xét, đánh giá; liên hệ bản thân. Trả lời đúng trọng tâm, trích dẫn từ ngữ liệu làm căn cứ.",
   r"<b>Đoạn văn nghị luận văn học</b> (khoảng 200 chữ, 2,0 điểm): phân tích/đánh giá một khía cạnh của ngữ liệu (nhân vật, chi tiết, hình ảnh, đặc sắc nghệ thuật…). Hình thức: một đoạn văn có câu mở đoạn nêu vấn đề, thân đoạn có lí lẽ + dẫn chứng từ văn bản, câu kết đoạn khái quát.",
   r"Cách trình bày đoạn: diễn dịch, quy nạp, tổng – phân – hợp; độ dài vừa phải (không viết thành nhiều đoạn); kết hợp phân tích nội dung và nghệ thuật.",
   r"Lưu ý hay nhầm: không trả lời đọc hiểu quá dài; không viết đoạn văn chỉ tóm tắt nội dung; dẫn chứng phải lấy từ ngữ liệu đề cho.",
  ], tb([["Phần", "Câu", "Điểm"], ["I. Đọc hiểu", "5 câu", "4,0"], ["II.1 Đoạn văn NL", "≈ 200 chữ", "2,0"], ["II.2 Bài văn NL", "≈ 600 chữ", "4,0"]], [120, 100, 60], "Cấu trúc đề thi tốt nghiệp THPT môn Ngữ văn (từ năm 2025)", rh=24),
  [(r"Viết đoạn văn nghị luận văn học khoảng 200 chữ", r"Xác định đối tượng phân tích → câu mở đoạn nêu nhận định → 2–3 ý phân tích, mỗi ý có dẫn chứng từ ngữ liệu → đánh giá nghệ thuật → câu kết khái quát.",
    [(r"Lập ý cho đoạn văn (khoảng 200 chữ) phân tích hình ảnh “lò than rực hồng” trong bài <i>Mộ</i> (Chiều tối) của Hồ Chí Minh.", [
      r"Câu mở: hình ảnh lò than rực hồng là điểm sáng kết thúc bài thơ, thể hiện tinh thần lạc quan của tác giả.",
      r"Ý 1: hình ảnh xuất hiện khi trời đã tối — ánh lửa xua tan bóng tối, cái lạnh của núi rừng.",
      r"Ý 2: lò than gắn với cô gái xay ngô, với cuộc sống lao động bình dị, ấm áp ⇒ tình yêu con người.",
      r"Ý 3: chữ “hồng” là nhãn tự, thơ vận động từ tối đến sáng, từ buồn đến vui ⇒ hướng về sự sống.",
      r"Câu kết: hình ảnh nhỏ mà kết tinh tâm hồn lạc quan, nhân ái của người chiến sĩ – thi sĩ.",
      r"Vậy đoạn văn gồm câu mở nêu nhận định, ba ý phân tích có dẫn chứng và câu kết khái quát."])]),
  ]),
 U(r"Ôn thi: bài văn nghị luận xã hội (khoảng 600 chữ)", [
   r"<b>Bài văn nghị luận</b> (khoảng 600 chữ, 4,0 điểm) thường bàn về một vấn đề xã hội gắn với người trẻ (lối sống, khát vọng, ứng xử, trách nhiệm, công nghệ, môi trường…), có thể gợi từ ngữ liệu đọc hiểu.",
   r"Bố cục 3 phần: <b>mở bài</b> (dẫn dắt, nêu vấn đề); <b>thân bài</b> (giải thích; phân tích, chứng minh các khía cạnh bằng lí lẽ và dẫn chứng thực tế; bàn luận mở rộng, phản đề; giải pháp/bài học); <b>kết bài</b> (khẳng định, liên hệ bản thân).",
   r"Tiêu chí điểm cao: xác định đúng vấn đề; luận điểm rõ, lập luận chặt chẽ; dẫn chứng tiêu biểu, có thật, cập nhật; có quan điểm riêng, sáng tạo; diễn đạt trôi chảy, đúng chính tả, ngữ pháp; đảm bảo dung lượng.",
   r"Lưu ý hay nhầm: không lạc đề sang vấn đề rộng hơn; tránh dẫn chứng sáo mòn hoặc bịa đặt; phân bổ thời gian hợp lí (khoảng 20 phút đọc hiểu, 30 phút đoạn văn, 60 phút bài văn, còn lại soát lỗi).",
  ], outline([("Mở bài", "dẫn dắt, nêu vấn đề nghị luận"), ("Giải thích", "khái niệm, từ khoá"), ("Bàn luận", "lí lẽ, dẫn chứng thực tế"), ("Mở rộng", "phản đề, giải pháp"), ("Kết bài", "khẳng định, liên hệ bản thân")], "Dàn ý chung bài văn nghị luận xã hội khoảng 600 chữ"),
  [(r"Lập dàn ý bài nghị luận xã hội", r"Gạch chân từ khoá → giải thích → xác định 2–3 luận điểm bàn luận → tìm dẫn chứng thực tế → phản đề, giải pháp → bài học.",
    [(r"Lập dàn ý cho đề: “Suy nghĩ của anh/chị về ý kiến: Người trẻ cần biết nói ‘không’ với những điều sai trái”.", [
      r"Mở bài: dẫn dắt từ những cám dỗ, áp lực đám đông người trẻ thường gặp; nêu vấn đề.",
      r"Giải thích: nói “không” là từ chối, phản đối điều sai trái (gian lận, bạo lực học đường, tin giả, tệ nạn…).",
      r"Bàn luận: giúp giữ gìn nhân cách, bảo vệ bản thân, lan toả lẽ phải; dẫn chứng học sinh dũng cảm báo cáo gian lận, từ chối chia sẻ tin giả.",
      r"Mở rộng: phê phán thói a dua, im lặng vô cảm; nói “không” cần khéo léo, đúng lúc, có hiểu biết, không cực đoan.",
      r"Kết bài: rèn bản lĩnh, hiểu biết để dám nói “không” trước cái sai.",
      r"Vậy dàn ý gồm giải thích, bàn luận có dẫn chứng, mở rộng phản đề và bài học hành động."])]),
  ]),
 ]),
]
