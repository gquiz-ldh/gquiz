# Sổ tay Ngữ văn 11 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Ngữ văn"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

# (chép từ ks_van10.py, chỉnh nhẹ)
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

G11 = []

# ======================= TẬP MỘT =======================
G11 += [
CH(r"Bài 1. Câu chuyện và điểm nhìn trong truyện kể", [
  r"Đọc truyện hiện đại Việt Nam: <i>Vợ nhặt</i> (Kim Lân), <i>Chí Phèo</i> (Nam Cao) và văn bản thực hành đọc cùng chủ đề.",
  r"Kiến thức trọng tâm: <b>câu chuyện</b> và <b>truyện kể</b>; <b>người kể chuyện</b>, <b>điểm nhìn</b>, sự dịch chuyển điểm nhìn; <b>lời người kể chuyện</b>, <b>lời nhân vật</b>, <b>lời nửa trực tiếp</b>.",
  r"Viết: <b>văn bản nghị luận phân tích, đánh giá một tác phẩm truyện</b> (chủ đề và nét đặc sắc nghệ thuật); Nói và nghe: giới thiệu, đánh giá nội dung và nghệ thuật một tác phẩm truyện.",
 ], [
 U(r"Câu chuyện, truyện kể và điểm nhìn", [
   r"<b>Câu chuyện</b> là chuỗi sự kiện, biến cố xảy ra với nhân vật theo trật tự thời gian tự nhiên (cái được kể). <b>Truyện kể</b> là cách người kể sắp xếp, tổ chức lại câu chuyện ấy bằng lời văn (cách kể): có thể đảo trật tự thời gian, lược bớt, kéo dài, kể xen hồi ức. Cùng một câu chuyện có thể có nhiều truyện kể khác nhau.",
   r"<b>Điểm nhìn</b> là vị trí, góc độ từ đó người kể quan sát, cảm nhận và kể lại sự việc. Có <b>điểm nhìn bên ngoài</b> (chỉ thấy hành động, lời nói) và <b>điểm nhìn bên trong</b> (thấu suốt suy nghĩ, cảm xúc của nhân vật). Truyện hiện đại hay <b>dịch chuyển điểm nhìn</b> từ người kể sang nhân vật, từ nhân vật này sang nhân vật khác.",
   r"<b>Lời người kể chuyện</b> (kể, tả, bình luận) và <b>lời nhân vật</b> (đối thoại, độc thoại). <b>Lời nửa trực tiếp</b>: lời người kể nhưng mang giọng điệu, suy nghĩ của nhân vật, không có dấu hiệu dẫn — tạo sự hoà nhập giữa người kể và nhân vật, giúp khám phá nội tâm sâu sắc (rất đậm trong truyện Nam Cao).",
   r"Lưu ý hay nhầm: người kể ngôi thứ ba <b>không</b> có nghĩa là luôn đứng ngoài; người kể ngôi thứ ba vẫn có thể nhập vào điểm nhìn bên trong của nhân vật. Không đồng nhất người kể chuyện với tác giả.",
  ], tr("Truyện kể", [("Câu chuyện", "cái được kể"), ("Người kể", "ngôi 1 / ngôi 3"), ("Điểm nhìn", "trong / ngoài"), ("Lời văn", "kể, nhân vật")], "Các yếu tố cần phân tích trong truyện kể", w=82),
  [(r"Xác định người kể chuyện và điểm nhìn", r"Xem ai kể (xưng “tôi” hay giấu mình) → người kể biết đến đâu (chỉ thấy bề ngoài hay biết cả suy nghĩ) → có dịch chuyển điểm nhìn không → tác dụng.",
    [(r"Một đoạn truyện kể ở ngôi thứ ba, nhưng xen những câu như: “Hắn nghĩ: thế này thì còn ai cho hắn lương thiện nữa?” không có dấu ngoặc kép. Xác định loại lời văn và điểm nhìn.", [
      r"Người kể giấu mình, gọi nhân vật là “hắn” ⇒ người kể ngôi thứ ba.",
      r"Câu văn tái hiện suy nghĩ của nhân vật bằng giọng của nhân vật nhưng không có dấu hiệu lời dẫn trực tiếp ⇒ lời nửa trực tiếp.",
      r"Điểm nhìn đã dịch chuyển vào bên trong nhân vật, giúp người đọc thấu hiểu bi kịch nội tâm.",
      r"Vậy đây là lời nửa trực tiếp, điểm nhìn bên trong nhân vật dù người kể ở ngôi thứ ba."])]),
  ]),
 U(r"Vợ nhặt (Kim Lân)", [
   r"Kim Lân (1920–2007) là cây bút chuyên viết về nông thôn và người nông dân. <i>Vợ nhặt</i> có tiền thân là tiểu thuyết dang dở <i>Xóm ngụ cư</i> viết ngay sau Cách mạng tháng Tám; sau hoà bình (1954) tác giả viết lại thành truyện ngắn, in trong tập <i>Con chó xấu xí</i> (1962). Bối cảnh: <b>nạn đói năm Ất Dậu 1945</b> làm hơn hai triệu người chết.",
   r"<b>Tình huống truyện</b> độc đáo: Tràng — anh dân ngụ cư nghèo, xấu, ế vợ — “nhặt” được vợ chỉ qua mấy câu bông đùa và bốn bát bánh đúc giữa lúc cái đói đang đe doạ. Tình huống khiến mọi người ngạc nhiên (dân xóm, bà cụ Tứ, chính Tràng); vừa bi (giá trị con người rẻ rúng) vừa ấm áp (con người vẫn khao khát hạnh phúc, mái ấm).",
   r"Nhân vật: <b>Tràng</b> thô kệch nhưng tốt bụng, biến chuyển thành người có trách nhiệm; <b>người vợ nhặt</b> chao chát vì đói, về làm dâu thì hiền hậu, đúng mực; <b>bà cụ Tứ</b> — người mẹ nghèo thương con, nén nỗi lo, nói toàn chuyện vui, chuyện tương lai. Chi tiết nồi “chè khoán” cám và hình ảnh <b>đoàn người phá kho thóc Nhật, lá cờ đỏ</b> cuối truyện mở ra niềm tin vào sự đổi đời.",
   r"Nghệ thuật: người kể ngôi thứ ba, điểm nhìn linh hoạt (dịch chuyển qua Tràng, bà cụ Tứ); ngôn ngữ mộc mạc, đậm chất nông thôn Bắc Bộ; miêu tả tâm lí tinh tế. Giá trị <b>hiện thực</b> (tố cáo tội ác thực dân, phát xít) và <b>nhân đạo</b> (trân trọng khát vọng sống, tình người).",
  ], bx([("Nhặt vợ", "giữa nạn đói"), ("Về xóm", "ngạc nhiên"), ("Sáng hôm sau", "niềm tin, lá cờ")], "Mạch truyện Vợ nhặt", w=104),
  [(r"Phân tích tình huống truyện", r"Tóm tắt tình huống → chỉ ra cái lạ/nghịch lí → phản ứng của các nhân vật → ý nghĩa (làm bộc lộ tính cách, chủ đề).",
    [(r"Phân tích ý nghĩa tình huống “nhặt vợ” trong <i>Vợ nhặt</i>.", [
      r"Tình huống: giữa lúc người chết đói như ngả rạ, Tràng lại “nhặt” được vợ một cách dễ dàng.",
      r"Nghịch lí: lấy vợ là việc hệ trọng, nay thành chuyện “nhặt”; thêm miệng ăn khi chính mình còn chưa đủ ăn.",
      r"Phản ứng: dân xóm vừa vui vừa lo; bà cụ Tứ ngạc nhiên rồi xót thương; Tràng ngỡ ngàng mà sung sướng.",
      r"Ý nghĩa: tố cáo hiện thực nạn đói khiến giá trị con người rẻ mạt; đồng thời khẳng định khát vọng sống, khát vọng hạnh phúc và tình người không bị cái đói huỷ diệt.",
      r"Vậy tình huống vừa bi vừa ấm, làm nổi bật cả giá trị hiện thực lẫn giá trị nhân đạo của tác phẩm."])]),
  ]),
 U(r"Chí Phèo (Nam Cao)", [
   r"Nam Cao (1915/1917–1951), quê Lý Nhân, Hà Nam, nhà văn hiện thực xuất sắc, viết về người nông dân nghèo và trí thức tiểu tư sản. <i>Chí Phèo</i> (1941) ban đầu tên <i>Cái lò gạch cũ</i>, khi in nhà xuất bản đổi thành <i>Đôi lứa xứng đôi</i>, sau tác giả đặt lại là <i>Chí Phèo</i>.",
   r"Cuộc đời Chí: đứa con hoang bị bỏ ở lò gạch cũ, lớn lên làm canh điền hiền lành cho nhà Bá Kiến; bị Bá Kiến ghen tuông đẩy vào tù; ra tù trở thành “con quỷ dữ của làng Vũ Đại”, bị tha hoá cả nhân hình lẫn nhân tính, rạch mặt ăn vạ, làm tay sai cho Bá Kiến.",
   r"Bước ngoặt: gặp <b>Thị Nở</b>, được chăm sóc bằng <b>bát cháo hành</b> — Chí tỉnh rượu, nghe tiếng chim, tiếng người đi chợ, thèm lương thiện, mong làm hoà với mọi người. Bị bà cô Thị Nở ngăn cản, Chí rơi vào bi kịch <b>bị cự tuyệt quyền làm người</b>: “Ai cho tao lương thiện?”. Chí giết Bá Kiến rồi tự sát. Hình ảnh <b>cái lò gạch cũ</b> cuối truyện gợi vòng luẩn quẩn của số phận.",
   r"Nghệ thuật: điển hình hoá nhân vật; kết cấu vòng tròn, đầu truyện mở bằng tiếng chửi; người kể ngôi thứ ba với <b>điểm nhìn dịch chuyển</b> và lời nửa trực tiếp; ngôn ngữ sống động. Giá trị: tố cáo xã hội phong kiến – thực dân đẩy người nông dân vào con đường lưu manh hoá; phát hiện và khẳng định bản chất lương thiện của con người.",
  ], timeline([(40, "Lò gạch", "bị bỏ rơi"), (110, "Canh điền", "hiền lành"), (180, "Đi tù", "do Bá Kiến"), (250, "Quỷ dữ", "tha hoá"), (318, "Thị Nở", "thức tỉnh")], "Các chặng đời của Chí Phèo"),
  [(r"Phân tích sự thức tỉnh và bi kịch của nhân vật", r"Nêu hoàn cảnh thức tỉnh → biểu hiện (cảm giác, hồi ức, mong ước) → nguyên nhân bị cự tuyệt → hành động cuối và ý nghĩa.",
    [(r"Vì sao nói bát cháo hành là chi tiết quan trọng trong <i>Chí Phèo</i>?", [
      r"Lần đầu tiên Chí được chăm sóc bằng tình thương mà không phải do doạ dẫm, cướp giật.",
      r"Bát cháo đánh thức phần người: Chí ăn năn, mắt ươn ướt, mong Thị Nở “sang đây ở với tớ”, muốn làm hoà với mọi người.",
      r"Chi tiết khẳng định quan điểm nhân đạo của Nam Cao: bản chất lương thiện có thể bị vùi lấp nhưng không mất đi; tình người có sức cảm hoá.",
      r"Đồng thời tạo bước ngoặt, dẫn tới bi kịch bị cự tuyệt và kết cục bi thảm.",
      r"Vậy bát cháo hành là chi tiết nút thắt, thể hiện tư tưởng nhân đạo sâu sắc của tác phẩm."])]),
   (r"Chỉ ra sự dịch chuyển điểm nhìn", r"Tìm đoạn người kể đứng ngoài kể – tả; tìm đoạn chuyển vào suy nghĩ của nhân vật (lời nửa trực tiếp) → nêu tác dụng.",
    [(r"Đoạn mở đầu <i>Chí Phèo</i> (Chí vừa đi vừa chửi) có sự dịch chuyển điểm nhìn như thế nào?", [
      r"Đầu tiên người kể đứng ngoài miêu tả hành động: hắn vừa đi vừa chửi, chửi trời, chửi đời, chửi cả làng Vũ Đại.",
      r"Sau đó điểm nhìn chuyển vào ý nghĩ của Chí: hắn biết không ai lên tiếng, hắn “cũng không biết”… — giọng Chí hoà vào giọng người kể.",
      r"Có lúc điểm nhìn chuyển sang dân làng (“tức thật! ối thôi thế thì tức thật!”) cho thấy thái độ thờ ơ của xung quanh.",
      r"Vậy sự dịch chuyển điểm nhìn giúp vừa khắc hoạ hành động, vừa hé lộ nỗi cô độc, khao khát giao tiếp của Chí."])]),
  ]),
 U(r"Viết: nghị luận phân tích, đánh giá một tác phẩm truyện", [
   r"Yêu cầu: giới thiệu tác phẩm, tác giả; nêu <b>chủ đề</b>; phân tích, đánh giá <b>những nét đặc sắc nghệ thuật</b> (tình huống, cốt truyện, nhân vật, người kể chuyện, điểm nhìn, lời văn); khẳng định giá trị tác phẩm. Bằng chứng là chi tiết, câu văn trích từ truyện.",
   r"Khác với lớp 10, lớp 11 chú trọng phân tích <b>người kể chuyện, điểm nhìn, lời nửa trực tiếp</b> và tác dụng của chúng đối với việc thể hiện chủ đề.",
   r"Nói và nghe: trình bày bài giới thiệu, đánh giá truyện theo dàn ý; dùng phương tiện hỗ trợ (sơ đồ nhân vật, trích đoạn); người nghe ghi chép ý chính, nêu câu hỏi, nhận xét tôn trọng.",
   r"Lưu ý hay nhầm: tránh kể lại cốt truyện quá dài; mỗi đoạn thân bài nên có một luận điểm và có phân tích bằng chứng chứ không chỉ liệt kê.",
  ], outline([("Mở bài", "tác giả, tác phẩm, vấn đề nghị luận"), ("Thân bài 1", "chủ đề qua nhân vật, sự kiện"), ("Thân bài 2", "tình huống, điểm nhìn, lời văn"), ("Thân bài 3", "đánh giá: giá trị, đóng góp"), ("Kết bài", "khẳng định giá trị, liên hệ")], "Dàn ý mẫu bài phân tích tác phẩm truyện"),
  [(r"Lập dàn ý bài phân tích truyện", r"Xác định chủ đề → chọn 2–3 nét nghệ thuật đặc sắc → sắp xếp luận điểm theo dàn ý 3 phần → chọn bằng chứng tiêu biểu.",
    [(r"Lập dàn ý cho đề: “Phân tích, đánh giá chủ đề và nghệ thuật truyện ngắn <i>Vợ nhặt</i>”.", [
      r"Mở bài: giới thiệu Kim Lân — nhà văn của nông thôn; <i>Vợ nhặt</i> viết về nạn đói 1945.",
      r"Thân bài – chủ đề: khát vọng sống, khát vọng hạnh phúc và tình người giữa nạn đói (Tràng, người vợ nhặt, bà cụ Tứ).",
      r"Thân bài – nghệ thuật: tình huống “nhặt vợ” độc đáo; điểm nhìn dịch chuyển; miêu tả tâm lí; ngôn ngữ mộc mạc.",
      r"Thân bài – đánh giá: giá trị hiện thực và nhân đạo; cái nhìn lạc quan khác nhiều tác phẩm cùng đề tài.",
      r"Kết bài: khẳng định sức sống của tác phẩm và bài học về niềm tin, tình thương.",
      r"Vậy dàn ý gồm mở bài, ba luận điểm thân bài (chủ đề – nghệ thuật – đánh giá) và kết bài."])]),
  ]),
 ]),
]
G = {"11": G11}

G11 += [
CH(r"Bài 2. Cấu tứ và hình ảnh trong thơ trữ tình", [
  r"Đọc: <i>Nhớ đồng</i> (Tố Hữu), <i>Tràng giang</i> (Huy Cận), <i>Đây mùa thu tới</i> (Xuân Diệu); thực hành đọc <i>Con đường mùa đông</i> (Pu-skin).",
  r"Kiến thức trọng tâm: <b>cấu tứ</b> (ý tưởng tổ chức bài thơ), <b>hình ảnh thơ</b>, nhân vật trữ tình, yếu tố tượng trưng; một số đặc điểm của thơ <b>Thơ mới</b> (1932–1945).",
  r"Tiếng Việt: <b>một số hiện tượng phá vỡ quy tắc ngôn ngữ thông thường</b>: đặc điểm và tác dụng.",
  r"Viết: <b>nghị luận phân tích, đánh giá một tác phẩm thơ</b>; Nói và nghe: giới thiệu, đánh giá nội dung và nghệ thuật một tác phẩm thơ.",
 ], [
 U(r"Cấu tứ, hình ảnh thơ và bài thơ Nhớ đồng (Tố Hữu)", [
   r"<b>Cấu tứ</b> là cách tổ chức, triển khai ý tưởng, cảm xúc chủ đạo của bài thơ — “cái sườn” nối các hình ảnh, chi tiết thành một chỉnh thể. Một số kiểu cấu tứ: theo mạch thời gian (quá khứ – hiện tại), theo không gian, theo sự đối lập (thực – mộng, trong – ngoài), xoay quanh một hình ảnh trung tâm.",
   r"<b>Hình ảnh thơ</b> là những sự vật, cảnh, người được tái hiện bằng ngôn từ, gợi cảm nhận cụ thể và mang ý nghĩa biểu tượng. Phân tích hình ảnh cần chú ý: hình ảnh thực hay tưởng tượng, biện pháp tu từ, ý nghĩa gợi ra, mối liên hệ với cảm xúc nhân vật trữ tình.",
   r"<i>Nhớ đồng</i> (1939) Tố Hữu viết khi bị giam ở nhà lao Thừa Phủ (Huế), in trong tập <i>Từ ấy</i>. Cấu tứ: từ <b>tiếng hò</b> vọng vào nhà giam ⇒ khơi dậy hồi ức về đồng quê, người thân, những con người lao khổ, về chính mình ngày giác ngộ lí tưởng ⇒ trở về thực tại tù đày cô đơn, khát khao tự do. Câu thơ lặp lại “Gì sâu bằng những trưa thương nhớ” như điệp khúc nối các mạch hồi tưởng.",
   r"Lưu ý: cấu tứ khác bố cục — bố cục là sự phân chia các phần, còn cấu tứ là ý tưởng xuyên suốt tạo nên sự thống nhất của các phần.",
  ], bx([("Tiếng hò", "khơi gợi"), ("Hồi tưởng", "đồng quê, lí tưởng"), ("Thực tại", "tù, khát tự do")], "Cấu tứ bài thơ Nhớ đồng", w=104),
  [(r"Xác định cấu tứ của bài thơ", r"Tìm hình ảnh/sự việc khơi nguồn cảm xúc → theo dõi sự vận động của cảm xúc (thời gian, không gian) → nêu ý tưởng xuyên suốt và tác dụng.",
    [(r"Xác định cấu tứ của bài <i>Nhớ đồng</i> và nêu tác dụng.", [
      r"Khơi nguồn: tiếng hò từ bên ngoài vọng vào nhà lao giữa buổi trưa.",
      r"Vận động: hồi tưởng cảnh quê, người quê, rồi nhớ lại chính mình thuở “băn khoăn đi kiếm lẽ yêu đời” và gặp lí tưởng; cuối cùng trở về thực tại cô đơn trong tù.",
      r"Điệp khúc về “trưa thương nhớ” và “tiếng hò” làm mạch nối giữa các đoạn.",
      r"Vậy bài thơ có cấu tứ hồi tưởng (hiện tại – quá khứ – hiện tại) khởi từ tiếng hò, thể hiện tình yêu quê hương gắn với khát vọng tự do của người chiến sĩ trẻ."])]),
  ]),
 U(r"Tràng giang (Huy Cận)", [
   r"Huy Cận (1919–2005), nhà thơ tiêu biểu của phong trào Thơ mới với tập <i>Lửa thiêng</i> (1940). <i>Tràng giang</i> viết năm 1939, cảm hứng từ cảnh sông Hồng mênh mông nhìn từ bến Chèm. Lời đề từ “Bâng khuâng trời rộng nhớ sông dài” gói trọn cảm xúc bài thơ.",
   r"Cấu tứ dựa trên sự đối lập giữa <b>không gian vũ trụ rộng lớn</b> (sông dài, trời rộng, nắng xuống, trời lên) và <b>những sự vật nhỏ bé, lạc loài</b> (con thuyền xuôi mái, cành củi khô, cồn nhỏ, cánh chim nhỏ). Qua đó bộc lộ <b>nỗi sầu nhân thế, nỗi cô đơn</b> của cái tôi trước vũ trụ và tình yêu quê hương đất nước thầm kín.",
   r"Hình ảnh: “củi một cành khô lạc mấy dòng” gợi kiếp người bé nhỏ trôi nổi; “bèo dạt về đâu hàng nối hàng” gợi sự chia lìa; “lớp lớp mây cao đùn núi bạc” — vũ trụ hùng vĩ; khổ cuối “không khói hoàng hôn cũng nhớ nhà” cách tân ý thơ Thôi Hiệu (<i>Hoàng Hạc lâu</i>).",
   r"Nghệ thuật: thơ bảy chữ, nhịp 4/3 hoặc 2/2/3; kết hợp <b>cổ điển</b> (thi liệu Đường thi, bút pháp chấm phá, tả cảnh ngụ tình) và <b>hiện đại</b> (cái tôi cô đơn, hình ảnh đời thường như “củi một cành khô”); nhiều từ láy (điệp điệp, song song, lơ thơ, đìu hiu).",
  ], tb([["Không gian lớn", "Sự vật nhỏ"], ["sông dài, trời rộng", "thuyền xuôi mái"], ["nắng xuống, trời lên", "củi một cành khô"], ["mây cao đùn núi bạc", "cánh chim nghiêng"]], [160, 160], "Sự đối lập trong cấu tứ Tràng giang"),
  [(r"Phân tích một hình ảnh thơ", r"Đọc kĩ câu thơ → giải nghĩa từ ngữ, biện pháp tu từ → nêu nghĩa thực và nghĩa biểu tượng → liên hệ cảm xúc của nhân vật trữ tình.",
    [(r"Phân tích hình ảnh “củi một cành khô lạc mấy dòng” trong <i>Tràng giang</i>.", [
      r"Nghĩa thực: một cành củi khô nhỏ bé trôi giữa dòng sông rộng.",
      r"Nghệ thuật: đảo ngữ, dồn nén các từ gợi sự ít ỏi (“một”, “cành”, “khô”), động từ “lạc” gợi sự vô định; đối lập với “mấy dòng” mênh mông.",
      r"Nghĩa biểu tượng: thân phận con người nhỏ bé, cô đơn, trôi nổi giữa dòng đời — nỗi sầu của cái tôi Thơ mới.",
      r"Hình ảnh đời thường, “phi thi liệu” đưa vào thơ mang dấu ấn hiện đại.",
      r"Vậy hình ảnh vừa tả thực vừa tượng trưng cho kiếp người lạc loài, thể hiện nỗi buồn sâu thẳm của nhân vật trữ tình."])]),
  ]),
 U(r"Đây mùa thu tới (Xuân Diệu) và Con đường mùa đông (Pu-skin)", [
   r"Xuân Diệu (1916–1985) — “nhà thơ mới nhất trong các nhà thơ mới” (Hoài Thanh). <i>Đây mùa thu tới</i> in trong tập <i>Thơ thơ</i> (1938). Bài thơ ghi lại những biến chuyển tinh tế của đất trời lúc <b>thu sang</b>: rặng liễu “đứng chịu tang”, sắc vàng, cành cây trơ trọi, gió se, mây xám, thiếu nữ buồn không nói.",
   r"Cấu tứ: đi từ cảnh (dấu hiệu thu tới trong thiên nhiên) đến tình (nỗi buồn mơ hồ của con người). Hình ảnh mang tính <b>tượng trưng, nhân hoá</b>; cảm nhận bằng nhiều giác quan; cách dùng từ mới lạ (“đìu hiu”, “rét mướt”, “buồn không nói”) thể hiện cái tôi nhạy cảm, khát sống, sợ thời gian trôi.",
   r"<i>Con đường mùa đông</i> (1826) của A. Pu-skin (1799–1837, “mặt trời của thi ca Nga”): nhân vật trữ tình ngồi trên cỗ xe tam mã giữa thảo nguyên đêm đông; tiếng chuông đơn điệu, bài ca người xà ích; nỗi buồn cô đơn và niềm mong ngày mai được gặp người thương (Ni-na). Cấu tứ: hành trình – thực tại buồn – hướng về ngày mai.",
   r"Lưu ý: khi đọc thơ dịch, chỉ nên phân tích hình ảnh, cấu tứ, cảm xúc; tránh phân tích vần, nhịp như nguyên tác.",
  ], tr("Mùa thu trong thơ", [("Cảnh", "liễu, lá vàng"), ("Cảm giác", "se lạnh, hiu hắt"), ("Tình", "buồn, tiếc nuối")], "Mạch cảnh – tình trong Đây mùa thu tới"),
  [(r"So sánh cấu tứ hai bài thơ", r"Xác định cấu tứ từng bài → tìm điểm giống (cảm hứng, hình ảnh) → điểm khác (cách triển khai, cảm xúc) → lí giải.",
    [(r"So sánh cấu tứ của <i>Đây mùa thu tới</i> và <i>Con đường mùa đông</i>.", [
      r"<i>Đây mùa thu tới</i>: cấu tứ theo sự biến đổi của cảnh vật, từ cảnh đến tình; điểm nhìn quan sát thiên nhiên.",
      r"<i>Con đường mùa đông</i>: cấu tứ theo một hành trình; cảnh đêm đông gắn với nỗi buồn của người lữ khách và hướng về ngày mai.",
      r"Giống: đều buồn, cô đơn, cảnh nhuốm tâm trạng; khác: một bên tĩnh – mơ hồ, một bên động – có niềm hi vọng.",
      r"Vậy hai bài có cấu tứ khác nhau nhưng đều dùng cảnh để bộc lộ thế giới nội tâm của nhân vật trữ tình."])]),
  ]),
 U(r"Tiếng Việt: hiện tượng phá vỡ quy tắc ngôn ngữ thông thường", [
   r"Trong văn chương, nhất là thơ, người viết có thể <b>cố ý phá vỡ quy tắc ngôn ngữ thông thường</b> để tạo hiệu quả nghệ thuật: gây ấn tượng, nhấn mạnh, gợi liên tưởng mới, thể hiện cá tính sáng tạo.",
   r"Các hiện tượng thường gặp: (1) <b>lặp</b> từ ngữ, cấu trúc nhiều lần; (2) <b>đảo trật tự</b> từ trong câu (đảo ngữ); (3) <b>kết hợp từ bất thường</b>, chuyển loại từ (dùng tính từ như động từ, danh từ như tính từ…); (4) <b>tạo từ mới</b>; (5) <b>ngắt dòng, ngắt nhịp</b> bất thường; (6) dùng dấu câu đặc biệt.",
   r"Ví dụ: “Củi một cành khô lạc mấy dòng” (đảo trật tự, nhấn sự nhỏ bé); “Sóng gợn tràng giang buồn điệp điệp” (từ láy lặp, nhịp trùng điệp); “Rặng liễu đìu hiu đứng chịu tang” (kết hợp bất thường: cây “chịu tang”).",
   r"Lưu ý: phá vỡ quy tắc khác với <b>mắc lỗi</b>: chỉ chấp nhận khi có dụng ý nghệ thuật rõ ràng, phù hợp ngữ cảnh văn chương; trong văn bản hành chính, khoa học thì phải dùng đúng chuẩn.",
  ], tr("Phá vỡ quy tắc", [("Lặp", "từ, cấu trúc"), ("Đảo trật tự", "nhấn mạnh"), ("Kết hợp lạ", "chuyển loại"), ("Ngắt dòng", "nhịp lạ")], "Một số hiện tượng phá vỡ quy tắc ngôn ngữ", w=82),
  [(r"Nhận diện và nêu tác dụng", r"Chỉ ra quy tắc thông thường → cách câu thơ đã “phá” quy tắc → tác dụng nghệ thuật trong ngữ cảnh.",
    [(r"Chỉ ra hiện tượng phá vỡ quy tắc và tác dụng trong câu: “Củi một cành khô lạc mấy dòng”.", [
      r"Trật tự thông thường: “Một cành củi khô lạc trên mấy dòng”.",
      r"Câu thơ đảo “củi” lên đầu và tách “một cành khô” ra sau ⇒ đảo trật tự từ.",
      r"Tác dụng: nhấn mạnh hình ảnh cành củi, đặt sự nhỏ bé, khô héo vào giữa dòng nước bao la, gợi thân phận lạc loài.",
      r"Vậy đây là hiện tượng đảo trật tự từ, tạo ấn tượng mạnh về nỗi cô đơn, nhỏ bé của kiếp người."])]),
  ]),
 U(r"Viết: nghị luận phân tích, đánh giá một tác phẩm thơ", [
   r"Bài viết cần: nêu chủ đề, cảm xúc chủ đạo; phân tích <b>cấu tứ</b>, <b>hình ảnh</b>, <b>ngôn ngữ</b> (từ ngữ, biện pháp tu từ, các hiện tượng phá vỡ quy tắc), <b>vần, nhịp</b>, thể thơ; đánh giá giá trị và nét riêng của tác giả.",
   r"Cách triển khai thân bài: có thể đi <b>theo mạch bài thơ</b> (từng khổ, từng đoạn) hoặc <b>theo luận điểm</b> (nội dung – nghệ thuật). Mỗi luận điểm phải có trích thơ và phân tích tín hiệu nghệ thuật cụ thể.",
   r"Nói và nghe: giới thiệu bài thơ bằng bài nói ngắn, có thể đọc diễn cảm đoạn tiêu biểu, chiếu sơ đồ cấu tứ; trả lời câu hỏi của người nghe.",
  ], outline([("Mở bài", "tác giả, bài thơ, ấn tượng chung"), ("Thân bài 1", "cấu tứ, mạch cảm xúc"), ("Thân bài 2", "hình ảnh, ngôn ngữ, vần nhịp"), ("Thân bài 3", "đánh giá giá trị, nét riêng"), ("Kết bài", "khẳng định, cảm nghĩ")], "Dàn ý bài phân tích tác phẩm thơ"),
  [(r"Viết đoạn phân tích một khổ thơ", r"Câu chủ đề nêu nhận xét → trích dẫn → phân tích tín hiệu nghệ thuật (hình ảnh, từ ngữ, nhịp) → chỉ ra cảm xúc → câu kết đánh giá.",
    [(r"Nêu các bước viết đoạn phân tích khổ đầu bài <i>Tràng giang</i>.", [
      r"Câu chủ đề: khổ đầu mở ra không gian sông nước mênh mang và nỗi buồn trùng điệp.",
      r"Phân tích: “sóng gợn… buồn điệp điệp” (từ láy gợi nỗi buồn nối tiếp); “thuyền xuôi mái nước song song” (thuyền và nước song song mà chia lìa); “củi một cành khô” (thân phận bé nhỏ).",
      r"Chỉ ra cảm xúc: nỗi buồn, cô đơn của cái tôi trước vũ trụ.",
      r"Câu kết: khổ thơ kết hợp bút pháp cổ điển và cảm quan hiện đại.",
      r"Vậy đoạn văn gồm câu chủ đề, dẫn chứng – phân tích tín hiệu nghệ thuật và câu kết đánh giá."])]),
  ]),
 ]),

CH(r"Bài 3. Cấu trúc của văn bản nghị luận", [
  r"Đọc: <i>Chiếu cầu hiền</i> (Ngô Thì Nhậm), <i>Tựa “Trích diễm thi tập”</i> (Hoàng Đức Lương), <i>Ba cống hiến vĩ đại của Các Mác</i> (Ph. Ăng-ghen) và văn bản thực hành đọc.",
  r"Kiến thức: <b>luận đề, luận điểm, lí lẽ, bằng chứng</b>; mối quan hệ giữa chúng; <b>mục đích, quan điểm</b> người viết; nghị luận trung đại (chiếu, tựa).",
  r"Tiếng Việt: <b>lỗi về thành phần câu và cách sửa</b>.",
  r"Viết: <b>nghị luận về một vấn đề xã hội</b>; Nói và nghe: thảo luận, tranh luận về một vấn đề có những ý kiến khác nhau.",
 ], [
 U(r"Cấu trúc văn bản nghị luận và Chiếu cầu hiền (Ngô Thì Nhậm)", [
   r"Văn bản nghị luận có cấu trúc tầng bậc: <b>luận đề</b> (vấn đề bao trùm) ⇒ các <b>luận điểm</b> (ý lớn làm rõ luận đề) ⇒ <b>lí lẽ</b> (lập luận, giải thích) và <b>bằng chứng</b> (sự việc, số liệu, trích dẫn). Mạch lập luận phải chặt chẽ, luận điểm sắp xếp hợp lí.",
   r"<i>Chiếu cầu hiền</i> do <b>Ngô Thì Nhậm</b> (1746–1803) viết thay vua Quang Trung (khoảng 1788–1789) nhằm kêu gọi các bậc hiền tài, đặc biệt là trí thức Bắc Hà còn ngần ngại, ra giúp triều đại mới. <b>Chiếu</b> là thể văn nhà vua dùng ban bố mệnh lệnh.",
   r"Hệ thống luận điểm: (1) người hiền phải được dùng cho đời, như sao sáng chầu về sao Bắc Thần; (2) thái độ của sĩ phu Bắc Hà: kẻ ở ẩn, kẻ làm quan cầm chừng, kẻ tự tử… ; (3) triều đại mới còn nhiều khó khăn, rất cần hiền tài; (4) cách tiến cử: tự dâng thư, quan lại tiến cử, tự tiến cử.",
   r"Nghệ thuật lập luận: lời lẽ vừa mềm mỏng vừa kiên quyết; dẫn điển tích (Khổng Tử, “nghìn dặm”…), câu hỏi tu từ, thái độ chân thành, khiêm nhường của nhà vua ⇒ tác động cả lí trí lẫn tình cảm người đọc.",
  ], S(360, 150, R(120, 10, 120, 28, "s f1", 8), T(180, 29, "Luận đề", "t b"),
       L(180, 38, 70, 62), L(180, 38, 180, 62), L(180, 38, 290, 62),
       R(20, 62, 100, 28, "s f2", 8), T(70, 81, "Luận điểm 1", "t sm"), R(130, 62, 100, 28, "s f2", 8), T(180, 81, "Luận điểm 2", "t sm"), R(240, 62, 100, 28, "s f2", 8), T(290, 81, "Luận điểm 3", "t sm"),
       L(70, 90, 70, 110), L(180, 90, 180, 110), L(290, 90, 290, 110),
       R(20, 110, 100, 28, "s", 8), T(70, 129, "lí lẽ, bằng chứng", "t sm"), R(130, 110, 100, 28, "s", 8), T(180, 129, "lí lẽ, bằng chứng", "t sm"), R(240, 110, 100, 28, "s", 8), T(290, 129, "lí lẽ, bằng chứng", "t sm"),
       cap="Cấu trúc tầng bậc của văn bản nghị luận"),
  [(r"Xác định luận đề, luận điểm và mối quan hệ", r"Đọc nhan đề, phần mở và kết để tìm luận đề → chia đoạn, tìm ý chính từng đoạn (luận điểm) → chỉ ra lí lẽ, bằng chứng → nhận xét mạch lập luận.",
    [(r"Xác định luận đề và nhận xét trình tự luận điểm trong <i>Chiếu cầu hiền</i>.", [
      r"Luận đề: kêu gọi người hiền tài ra giúp nước, giúp triều đại mới.",
      r"Trình tự: nêu quy luật (người hiền phải giúp đời) → phân tích thực trạng sĩ phu → nêu nhu cầu của đất nước → chỉ cách thức tiến cử.",
      r"Trình tự đi từ lí lẽ chung đến thực tế cụ thể rồi tới giải pháp, rất chặt chẽ và thuyết phục.",
      r"Vậy luận đề là cầu hiền tài; các luận điểm sắp xếp theo trình tự lí – thực – giải pháp, phục vụ mục đích kêu gọi."])]),
  ]),
 U(r"Tựa “Trích diễm thi tập” (Hoàng Đức Lương)", [
   r"Hoàng Đức Lương (thế kỉ XV) đỗ tiến sĩ năm 1478, sưu tầm thơ ca của các tác giả từ thời Trần đến thời Lê sơ thành tập <i>Trích diễm thi tập</i> (tập thơ hay được chọn lọc) và viết bài tựa năm 1497. <b>Tựa</b> là bài viết đặt ở đầu sách, nêu mục đích, nội dung, hoàn cảnh ra đời của cuốn sách.",
   r"Luận điểm 1: <b>những nguyên nhân khiến thơ văn đời trước không được lưu truyền</b>: thơ ca chỉ người tinh tường mới thưởng thức được; người học bận việc khác, ít để tâm; người có quan tâm thì ngại khó, không đủ sức; nhà nước không chú ý khắc in; thời gian và binh lửa làm thất lạc.",
   r"Luận điểm 2: <b>công việc sưu tầm và mục đích</b> của tác giả: đau xót, tự thấy trách nhiệm, sưu tầm, chọn lọc, sắp xếp thành sách để lưu giữ di sản văn hoá dân tộc.",
   r"Giá trị: thể hiện lòng yêu nước, tự hào và ý thức trân trọng, bảo tồn di sản văn học; lập luận chặt chẽ (nêu hiện tượng → lí giải nguyên nhân → giải pháp), giọng văn tâm huyết, có câu hỏi tu từ, so sánh.",
  ], bx([("Hiện tượng", "thơ văn mất"), ("Nguyên nhân", "hai loại"), ("Giải pháp", "sưu tầm, chọn")], "Mạch lập luận bài tựa", w=104),
  [(r"Phân tích cách triển khai lí lẽ và bằng chứng", r"Liệt kê lí lẽ ở từng luận điểm → phân loại (chủ quan/khách quan) → nhận xét tính thuyết phục, cảm xúc của người viết.",
    [(r"Các nguyên nhân thơ văn không được lưu truyền mà Hoàng Đức Lương nêu ra thuộc những loại nào? Nhận xét cách lập luận.", [
      r"Nguyên nhân chủ quan (từ con người): người thưởng thức ít; người học không để tâm; người quan tâm ngại khó; nhà nước chưa chú trọng in khắc.",
      r"Nguyên nhân khách quan: thời gian lâu ngày, binh lửa chiến tranh làm sách vở thất lạc.",
      r"Lập luận đi từ nhiều phía, có lí có tình, kết hợp câu hỏi tu từ để bày tỏ sự xót xa.",
      r"Vậy người viết nêu đủ nguyên nhân chủ quan và khách quan, lập luận toàn diện, thuyết phục, thể hiện tấm lòng với di sản văn hoá."])]),
  ]),
 U(r"Ba cống hiến vĩ đại của Các Mác (Ph. Ăng-ghen)", [
   r"Văn bản là bài phát biểu của <b>Ph. Ăng-ghen</b> tại lễ an táng Các Mác ở Luân Đôn (tháng 3 năm 1883) — một văn bản nghị luận kết hợp với điếu văn.",
   r"Ba cống hiến được nêu: (1) phát hiện ra <b>quy luật phát triển của lịch sử loài người</b> (con người trước hết phải ăn, uống, ở, mặc rồi mới làm chính trị, khoa học, nghệ thuật…); (2) phát hiện ra <b>quy luật vận động riêng của phương thức sản xuất tư bản chủ nghĩa</b> (giá trị thặng dư); (3) là <b>nhà cách mạng</b>, đem lí luận vào thực tiễn đấu tranh giải phóng giai cấp vô sản.",
   r"Nghệ thuật lập luận: dùng phép <b>so sánh</b> (như Đác-uyn phát hiện quy luật tiến hoá của giới tự nhiên); cấu trúc tăng tiến (“nhưng không chỉ có thế”, “nhưng đó chưa phải là điều chủ yếu”); kết hợp lí lẽ khách quan với cảm xúc tiếc thương, kính trọng.",
   r"Bài học: muốn đánh giá một con người, cần nêu luận điểm rõ ràng, sắp xếp theo trình tự hợp lí và có bằng chứng xác đáng.",
  ], bx([("Cống hiến 1", "quy luật lịch sử"), ("Cống hiến 2", "giá trị thặng dư"), ("Cống hiến 3", "nhà cách mạng")], "Ba luận điểm theo trình tự tăng tiến", w=104),
  [(r"Nhận xét trình tự sắp xếp luận điểm", r"Xác định các luận điểm → tìm từ ngữ chuyển ý → nêu nguyên tắc sắp xếp (thời gian, quan trọng, tăng tiến) → tác dụng.",
    [(r"Vì sao Ăng-ghen trình bày cống hiến “nhà cách mạng” sau cùng?", [
      r"Hai cống hiến đầu thuộc lĩnh vực khoa học lí luận; cống hiến thứ ba là hoạt động thực tiễn cách mạng.",
      r"Từ ngữ chuyển ý như “nhưng đó chưa phải là điều chủ yếu” cho thấy người viết coi hoạt động cách mạng là quan trọng nhất.",
      r"Sắp xếp theo trình tự tăng tiến giúp nhấn mạnh tầm vóc trọn vẹn của Mác: vừa là nhà khoa học vừa là nhà cách mạng.",
      r"Vậy luận điểm thứ ba được đặt cuối để tạo hiệu quả tăng tiến, khắc sâu ý nghĩa lớn nhất của cuộc đời Mác."])]),
  ]),
 U(r"Tiếng Việt: lỗi về thành phần câu và cách sửa", [
   r"Câu đúng ngữ pháp thường phải có đủ <b>thành phần chính</b> (chủ ngữ, vị ngữ) và các thành phần phụ đặt đúng chỗ, quan hệ ý nghĩa hợp lí.",
   r"Các lỗi thường gặp: (1) <b>thiếu chủ ngữ</b> (do nhầm trạng ngữ là chủ ngữ: “Qua bài thơ cho thấy…”); (2) <b>thiếu vị ngữ</b> (câu chỉ có cụm danh từ dài); (3) <b>thiếu cả chủ ngữ và vị ngữ</b> (chỉ có trạng ngữ); (4) <b>sai quan hệ</b> giữa các thành phần (chủ ngữ không phù hợp vị ngữ, sắp xếp sai vị trí).",
   r"Cách sửa: thêm thành phần còn thiếu; bỏ quan hệ từ làm mất chủ ngữ (“Qua bài thơ cho thấy” ⇒ “Bài thơ cho thấy” hoặc “Qua bài thơ, ta thấy”); viết lại câu cho mạch lạc; tách câu dài thành nhiều câu.",
   r"Mẹo kiểm tra: tự hỏi “Ai/cái gì?” (chủ ngữ) và “làm gì/thế nào/là gì?” (vị ngữ); nếu không trả lời được là câu thiếu thành phần.",
  ], tb([["Câu sai", "Lỗi", "Sửa"], ["Qua bài thơ cho thấy…", "thiếu CN", "Bài thơ cho thấy…"], ["Người dân cần cù…", "thiếu VN", "thêm vị ngữ"], ["Trong những năm qua.", "thiếu CN, VN", "thêm nòng cốt câu"]], [130, 86, 124], "Một số lỗi thành phần câu"),
  [(r"Phát hiện và sửa lỗi câu", r"Tìm chủ ngữ, vị ngữ → xác định thành phần thiếu hoặc quan hệ sai → sửa bằng cách thêm, bớt hoặc viết lại.",
    [(r"Sửa câu: “Với tác phẩm <i>Chí Phèo</i> đã thể hiện tấm lòng nhân đạo sâu sắc của Nam Cao.”", [
      r"Cụm “Với tác phẩm <i>Chí Phèo</i>” là trạng ngữ, không làm chủ ngữ được ⇒ câu thiếu chủ ngữ.",
      r"Cách 1: bỏ “Với”: “Tác phẩm <i>Chí Phèo</i> đã thể hiện tấm lòng nhân đạo sâu sắc của Nam Cao.”",
      r"Cách 2: thêm chủ ngữ: “Với tác phẩm <i>Chí Phèo</i>, Nam Cao đã thể hiện tấm lòng nhân đạo sâu sắc.”",
      r"Vậy câu mắc lỗi thiếu chủ ngữ, sửa bằng cách bỏ quan hệ từ “Với” hoặc thêm chủ ngữ “Nam Cao”."])]),
  ]),
 U(r"Viết: nghị luận về một vấn đề xã hội; Nói và nghe: tranh luận", [
   r"Bài nghị luận xã hội cần: nêu vấn đề rõ ràng; <b>giải thích</b> khái niệm; <b>bàn luận</b> các khía cạnh (biểu hiện, nguyên nhân, tác động); xem xét <b>ý kiến trái chiều</b> (phản đề) và bác bỏ hoặc bổ sung; đề xuất <b>giải pháp</b>, rút ra bài học.",
   r"Bằng chứng phải xác thực, tiêu biểu (số liệu, sự kiện, nhân vật), không bịa đặt; lí lẽ khách quan, tránh cảm tính, tránh quy kết.",
   r"<b>Tranh luận</b>: nêu rõ quan điểm của mình; lắng nghe để hiểu đúng ý kiến người khác; phản bác bằng lí lẽ, bằng chứng chứ không công kích cá nhân; biết thừa nhận điểm hợp lí của đối phương; dùng ngôn ngữ lịch sự, kiểm soát cảm xúc.",
  ], outline([("Mở bài", "nêu vấn đề, quan điểm"), ("Giải thích", "khái niệm, từ khoá"), ("Bàn luận", "biểu hiện, nguyên nhân, tác động"), ("Phản đề", "ý kiến khác, phản bác"), ("Giải pháp", "đề xuất, bài học bản thân"), ("Kết bài", "khẳng định quan điểm")], "Dàn ý bài nghị luận về một vấn đề xã hội"),
  [(r"Lập dàn ý bài nghị luận xã hội", r"Xác định vấn đề, quan điểm → giải thích → bàn luận (nhiều khía cạnh) → phản đề → giải pháp → kết.",
    [(r"Lập dàn ý cho đề: “Ý kiến của anh/chị về vai trò của người tài đối với sự phát triển của đất nước hiện nay”.", [
      r"Mở bài: dẫn từ tư tưởng “hiền tài là nguyên khí quốc gia”, nêu quan điểm: người tài là động lực phát triển.",
      r"Giải thích: người tài là người có năng lực xuất sắc, phẩm chất tốt, đóng góp cho xã hội.",
      r"Bàn luận: người tài sáng tạo khoa học, quản lí giỏi, nâng vị thế quốc gia; ví dụ các nhà khoa học, doanh nhân, vận động viên đem vinh quang cho đất nước.",
      r"Phản đề: có ý kiến chỉ cần số đông chăm chỉ là đủ ⇒ chưa toàn diện; cần cả người tài dẫn dắt lẫn sự đồng lòng.",
      r"Giải pháp: phát hiện, đào tạo, trọng dụng, đãi ngộ người tài; bản thân nỗ lực học tập, rèn luyện.",
      r"Vậy dàn ý gồm mở bài, giải thích, bàn luận, phản đề, giải pháp và kết bài khẳng định quan điểm."])]),
  ]),
 ]),
]

G11 += [
CH(r"Bài 4. Sự thật trong tác phẩm kí", [
  r"Đọc các văn bản kí (phóng sự, hồi kí, nhật kí, truyện kí), trong đó có <i>Và tôi vẫn muốn mẹ…</i> (X. A-lếch-xi-ê-vích).",
  r"Kiến thức: đặc trưng <b>kí</b> — tôn trọng <b>sự thật</b>, có <b>yếu tố hư cấu</b> ở mức độ cho phép; <b>tính phi hư cấu</b>; sự kết hợp tự sự, miêu tả, biểu cảm, nghị luận.",
  r"Viết: <b>báo cáo kết quả nghiên cứu</b> về một vấn đề; Nói và nghe: trình bày kết quả nghiên cứu.",
 ], [
 U(r"Đặc trưng của kí và các thể loại kí", [
   r"<b>Kí</b> là loại tác phẩm văn học ghi chép về người thật, việc thật, có tính <b>phi hư cấu</b> (không bịa đặt sự kiện); đồng thời thể hiện cảm xúc, suy nghĩ, đánh giá của người viết. Kí đứng giữa văn học và báo chí, lịch sử.",
   r"Các thể loại: <b>hồi kí</b> (kể lại những sự việc người viết đã trải qua trong quá khứ); <b>nhật kí</b> (ghi chép hằng ngày, có ngày tháng, mang tính riêng tư); <b>du kí</b> (ghi chép về chuyến đi); <b>phóng sự</b> (điều tra, phản ánh kịp thời một vấn đề xã hội nóng); <b>truyện kí</b> (kể về cuộc đời một con người có thật); <b>tùy bút, tản văn</b> (thiên về cảm xúc, suy tưởng).",
   r"Trong kí vẫn có thể có <b>hư cấu ở mức độ cho phép</b>: tưởng tượng chi tiết phụ, lời thoại, sắp xếp lại trình tự… nhưng không làm sai lệch sự thật cốt lõi. Ngôi kể thường là ngôi thứ nhất (người viết là nhân chứng).",
   r"Lưu ý hay nhầm: tính xác thực của kí không đồng nghĩa với khách quan tuyệt đối — sự thật luôn được nhìn qua lăng kính chủ quan của người viết.",
  ], tr("Kí (phi hư cấu)", [("Hồi kí", "nhớ lại"), ("Nhật kí", "ghi hằng ngày"), ("Phóng sự", "điều tra"), ("Du kí", "chuyến đi")], "Một số thể loại kí", w=82),
  [(r"Nhận diện thể loại kí và yếu tố phi hư cấu", r"Xem đối tượng ghi chép (người thật, việc thật?), thời điểm ghi, ngôi kể, mục đích → xác định thể loại → chỉ ra chi tiết xác thực (tên, địa danh, thời gian, số liệu).",
    [(r"Một văn bản ghi lại lời kể của những người từng là trẻ em trong chiến tranh, có tên tuổi, nghề nghiệp, năm sinh, địa danh cụ thể. Văn bản thuộc thể loại nào? Dấu hiệu phi hư cấu?", [
      r"Đối tượng: người thật, sự kiện có thật trong chiến tranh; người viết thu thập lời chứng.",
      r"Dấu hiệu xác thực: tên, tuổi, nghề nghiệp nhân chứng, địa danh, mốc thời gian.",
      r"Hình thức: kể theo lời nhân chứng ở ngôi thứ nhất, mang đặc điểm hồi kí – phóng sự tư liệu.",
      r"Vậy đây là tác phẩm kí (truyện kí tư liệu dạng lời chứng), tính phi hư cấu thể hiện ở các thông tin có thật, có thể kiểm chứng."])]),
  ]),
 U(r"Và tôi vẫn muốn mẹ… (X. A-lếch-xi-ê-vích)", [
   r"Xvét-la-na A-lếch-xi-ê-vích (sinh 1948), nhà văn, nhà báo Bê-la-rút, <b>giải Nô-ben Văn học 2015</b>, nổi tiếng với các tác phẩm “tiểu thuyết – phỏng vấn” ghi lại lời chứng của nhiều người. Văn bản trích từ cuốn <i>Những nhân chứng cuối cùng</i>, tập hợp hồi ức của những người từng là trẻ em trong Chiến tranh thế giới thứ hai.",
   r"Nội dung: qua lời kể của nhân chứng — khi chiến tranh xảy ra còn là một em bé — hiện lên những mất mát khủng khiếp: mất mẹ, mất nhà, sống trong cô nhi viện; nỗi khao khát được có mẹ ám ảnh suốt cả cuộc đời, kể cả khi đã trưởng thành.",
   r"Đặc sắc: lời kể ngôi thứ nhất chân thực, giản dị, những chi tiết nhỏ mà ám ảnh; tác giả gần như “ẩn mình”, để lời nhân chứng tự lên tiếng ⇒ sức tố cáo chiến tranh mạnh mẽ và giá trị nhân văn sâu sắc.",
   r"Ý nghĩa: chiến tranh để lại vết thương tinh thần không thể lành, nhất là với trẻ em; nhắc nhở trân trọng hoà bình, tình mẫu tử, tình người.",
  ], bx([("Lời chứng", "trẻ em thời chiến"), ("Mất mát", "mất mẹ, mất nhà"), ("Ám ảnh", "khao khát có mẹ")], "Mạch nội dung văn bản", w=104),
  [(r"Phân tích tính xác thực và sức tác động của kí", r"Chỉ ra chi tiết có thật → nhận xét cách kể (ngôi kể, giọng điệu) → chỉ ra cảm xúc, thông điệp → đánh giá sức tác động.",
    [(r"Vì sao văn bản <i>Và tôi vẫn muốn mẹ…</i> có sức lay động mạnh mẽ?", [
      r"Câu chuyện là trải nghiệm thật của nhân chứng, có tên tuổi, mốc thời gian cụ thể ⇒ người đọc tin cậy.",
      r"Lời kể ngôi thứ nhất của chính người trong cuộc, giọng giản dị, nhiều chi tiết đời thường ⇒ gần gũi, xúc động.",
      r"Góc nhìn trẻ em làm nổi bật sự tàn khốc, phi lí của chiến tranh với những người vô tội.",
      r"Thông điệp: lên án chiến tranh, trân trọng hoà bình và tình mẹ.",
      r"Vậy sức lay động đến từ sự thật được kể bằng lời chứng chân thành, góc nhìn trẻ thơ và thông điệp nhân văn."])]),
  ]),
 U(r"Viết và nói: báo cáo kết quả nghiên cứu", [
   r"<b>Báo cáo kết quả nghiên cứu</b> trình bày quá trình và kết quả tìm hiểu một vấn đề tự nhiên hoặc xã hội. Bố cục: <b>tên đề tài</b>; <b>đặt vấn đề</b> (lí do, mục đích, câu hỏi nghiên cứu); <b>phương pháp</b> (khảo sát, phỏng vấn, đọc tài liệu…); <b>kết quả</b> (số liệu, bảng biểu, phân tích); <b>kết luận, kiến nghị</b>; <b>tài liệu tham khảo</b>.",
   r"Yêu cầu: thông tin chính xác, khách quan; trích dẫn và <b>cước chú</b> đúng quy cách; dùng phương tiện phi ngôn ngữ (bảng, biểu đồ, hình ảnh) hợp lí; ngôn ngữ khoa học, rõ ràng.",
   r"Trình bày (nói): giới thiệu đề tài, tóm tắt phương pháp, nhấn mạnh kết quả chính bằng hình ảnh, biểu đồ; giữ thời gian; trả lời câu hỏi bằng bằng chứng từ nghiên cứu.",
   r"Lưu ý: không lấy kết quả của người khác mà không ghi nguồn (đạo văn); phân biệt dữ liệu thu được với nhận xét của người viết.",
  ], outline([("Đề tài", "tên vấn đề nghiên cứu"), ("Đặt vấn đề", "lí do, mục đích, câu hỏi"), ("Cách làm", "khảo sát, phỏng vấn, tài liệu"), ("Kết quả", "số liệu, bảng biểu, phân tích"), ("Kết luận", "trả lời câu hỏi, kiến nghị"), ("Tài liệu", "nguồn tham khảo")], "Cấu trúc báo cáo kết quả nghiên cứu"),
  [(r"Xây dựng đề cương báo cáo", r"Chọn vấn đề vừa sức → đặt câu hỏi nghiên cứu → chọn phương pháp thu thập → dự kiến cách trình bày kết quả → kết luận.",
    [(r"Lập đề cương báo cáo cho đề tài “Thói quen đọc sách của học sinh lớp 11 ở trường em”.", [
      r"Đặt vấn đề: tình trạng ít đọc sách; câu hỏi: học sinh đọc bao nhiêu, đọc gì, vì sao?",
      r"Phương pháp: phiếu khảo sát cho các lớp 11; phỏng vấn một số bạn và thầy cô thư viện.",
      r"Kết quả: thống kê số giờ đọc mỗi tuần, loại sách ưa thích, lí do; trình bày bằng biểu đồ cột, bảng.",
      r"Kết luận, kiến nghị: nhận xét thực trạng; đề xuất câu lạc bộ đọc sách, ngày hội sách; ghi tài liệu tham khảo.",
      r"Vậy đề cương gồm đặt vấn đề, phương pháp, kết quả, kết luận – kiến nghị và tài liệu tham khảo."])]),
  ]),
 ]),

CH(r"Bài 5. Nhân vật và xung đột trong bi kịch", [
  r"Đọc: <i>Sống, hay không sống — đó là vấn đề</i> (trích <i>Hăm-lét</i>, Sếch-xpia), <i>Vĩnh biệt Cửu Trùng Đài</i> (trích <i>Vũ Như Tô</i>, Nguyễn Huy Tưởng) và văn bản thực hành đọc.",
  r"Kiến thức: đặc trưng <b>bi kịch</b>: xung đột, nhân vật bi kịch, hành động, lời thoại (đối thoại, độc thoại, bàng thoại), chỉ dẫn sân khấu.",
  r"Viết: <b>nghị luận về một vấn đề xã hội đặt ra trong tác phẩm văn học</b>; Nói và nghe: thảo luận về một vấn đề trong tác phẩm.",
 ], [
 U(r"Đặc trưng của bi kịch", [
   r"<b>Bi kịch</b> là thể loại kịch tái hiện những <b>xung đột gay gắt, không thể điều hoà</b> giữa khát vọng cao đẹp của nhân vật với hiện thực hoặc giữa các mặt đối lập trong chính nhân vật, thường kết thúc bằng thất bại hay cái chết của nhân vật chính, gợi lòng thương cảm và sự suy ngẫm.",
   r"<b>Nhân vật bi kịch</b>: thường là người có phẩm chất, khát vọng lớn lao nhưng mắc sai lầm hoặc rơi vào hoàn cảnh nghiệt ngã. <b>Xung đột</b> là “linh hồn” của kịch, thúc đẩy hành động kịch và bộc lộ tính cách.",
   r"<b>Lời thoại</b>: đối thoại (giữa các nhân vật), <b>độc thoại</b> (nhân vật tự nói với mình, bộc lộ nội tâm), <b>bàng thoại</b> (nói riêng với khán giả). <b>Chỉ dẫn sân khấu</b> (in nghiêng, trong ngoặc) cho biết hành động, cử chỉ, bối cảnh.",
   r"Bố cục kịch thường chia <b>hồi</b> (màn) và <b>lớp</b> (cảnh). Hiệu ứng của bi kịch theo A-ri-xtốt là “thanh lọc” (catharsis) — làm trong sạch tâm hồn khán giả qua cảm xúc thương xót và sợ hãi.",
  ], tr("Bi kịch", [("Xung đột", "không điều hoà"), ("Nhân vật", "khát vọng lớn"), ("Lời thoại", "đối, độc thoại"), ("Kết cục", "thất bại, chết")], "Các yếu tố của bi kịch", w=82),
  [(r"Phân biệt các loại lời thoại và chỉ dẫn sân khấu", r"Xem lời nói hướng tới ai (nhân vật khác / chính mình / khán giả) → phân loại; phần in nghiêng trong ngoặc là chỉ dẫn sân khấu.",
    [(r"Trong cảnh nhân vật đứng một mình trên sân khấu, tự hỏi về lẽ sống chết, phần “(một mình)” in nghiêng đặt ở đầu lớp. Xác định loại lời thoại và chức năng phần in nghiêng.", [
      r"Nhân vật nói với chính mình, không hướng tới nhân vật khác ⇒ độc thoại.",
      r"Độc thoại bộc lộ trực tiếp suy tư, giằng xé nội tâm nhân vật.",
      r"Phần “(một mình)” in nghiêng là chỉ dẫn sân khấu, hướng dẫn cách dàn dựng, diễn xuất.",
      r"Vậy đây là lời độc thoại nội tâm, đi kèm chỉ dẫn sân khấu cho biết nhân vật ở một mình."])]),
  ]),
 U(r"Hăm-lét: Sống, hay không sống — đó là vấn đề (Sếch-xpia)", [
   r"Uy-li-am Sếch-xpia (1564–1616), nhà soạn kịch, nhà thơ vĩ đại của Anh thời Phục hưng. <i>Hăm-lét</i> (khoảng 1600–1601) là một trong bốn bi kịch lớn (cùng <i>Ô-ten-lô</i>, <i>Vua Lia</i>, <i>Mác-bét</i>).",
   r"Tóm tắt: hoàng tử Đan Mạch Hăm-lét biết tin cha bị chú ruột là Clô-đi-út giết để cướp ngôi và lấy mẹ chàng. Chàng giả điên để tìm sự thật và trả thù, nhưng luôn day dứt, do dự. Kết thúc, Hăm-lét giết được Clô-đi-út nhưng chính chàng, mẹ chàng và nhiều người khác cũng chết.",
   r"Đoạn độc thoại nổi tiếng “Sống, hay không sống” (hồi III, lớp 1) thể hiện <b>xung đột nội tâm</b>: nên cam chịu những bất công của cuộc đời hay đứng lên chống lại chúng; cái chết có phải giải thoát; con người do dự trước hành động vì sợ điều chưa biết. Đây là suy tư của con người thời Phục hưng về ý nghĩa tồn tại.",
   r"Xung đột: giữa <b>lí tưởng nhân văn</b> (công lí, trung thực, tình yêu) của Hăm-lét với <b>hiện thực</b> xấu xa, tàn bạo của triều đình Đan Mạch (“thời đại trật khớp”).",
  ], bx([("Sự thật", "cha bị hại"), ("Day dứt", "sống hay không"), ("Hành động", "trả thù, bi kịch")], "Diễn biến bi kịch Hăm-lét", w=104),
  [(r"Phân tích xung đột nội tâm qua độc thoại", r"Xác định hai lựa chọn đối lập → lí lẽ nhân vật đưa ra cho mỗi bên → nguyên nhân do dự → ý nghĩa (tính cách, tư tưởng thời đại).",
    [(r"Phân tích xung đột nội tâm của Hăm-lét trong đoạn độc thoại.", [
      r"Hai lựa chọn: cam chịu “những viên đá và mũi tên” của số phận, hay cầm vũ khí chống lại biển khổ đau.",
      r"Nhân vật nghĩ đến cái chết như giấc ngủ giải thoát nhưng sợ “giấc mơ” sau cái chết — điều chưa ai biết.",
      r"Chính suy nghĩ thấu đáo khiến quyết tâm hành động bị “nhuốm màu xanh xao” — Hăm-lét do dự.",
      r"Ý nghĩa: thể hiện con người tư duy, ý thức sâu sắc về tồn tại; bi kịch của người có lí tưởng giữa hiện thực tàn ác.",
      r"Vậy đoạn độc thoại bộc lộ xung đột giằng xé giữa cam chịu và hành động, làm nên chiều sâu tư tưởng của nhân vật."])]),
  ]),
 U(r"Vĩnh biệt Cửu Trùng Đài (Nguyễn Huy Tưởng)", [
   r"Nguyễn Huy Tưởng (1912–1960), nhà văn, nhà viết kịch có nhiều đóng góp cho văn học viết về lịch sử. Vở kịch <i>Vũ Như Tô</i> (1941) gồm 5 hồi, viết về sự kiện thời Lê Tương Dực (đầu thế kỉ XVI); đoạn trích <i>Vĩnh biệt Cửu Trùng Đài</i> là <b>hồi V</b>.",
   r"Nội dung: Vũ Như Tô — kiến trúc sư thiên tài — bị Lê Tương Dực ép xây Cửu Trùng Đài; ông muốn xây một công trình vĩ đại “tô điểm cho đất nước”, nhưng việc xây đài làm dân phu khổ cực, quốc khố cạn kiệt. Quân nổi loạn (Trịnh Duy Sản) nổi dậy, giết vua, giết Đan Thiềm, đốt Cửu Trùng Đài và giết Vũ Như Tô. Đến phút cuối ông vẫn không hiểu vì sao mình có tội.",
   r"Hai lớp xung đột: (1) <b>xung đột cơ bản</b> giữa nhân dân lầm than với hôn quân bạo chúa và bè lũ; (2) <b>xung đột giữa khát vọng nghệ thuật cao siêu thuần tuý</b> của người nghệ sĩ với <b>lợi ích thiết thực của nhân dân</b>. Đây là bi kịch của người nghệ sĩ “đặt nghệ thuật lên trên hết” mà xa rời nhân dân.",
   r"Đan Thiềm: người cung nữ “mắc bệnh tài hoa”, tri kỉ của Vũ Như Tô, hi sinh để bảo vệ người tài. Lời đề tặng của tác giả để ngỏ câu hỏi: Vũ Như Tô phải hay những kẻ giết Vũ Như Tô phải? Nghệ thuật: tạo kịch tính căng thẳng, ngôn ngữ giàu tính hành động, hình tượng Cửu Trùng Đài mang tính biểu tượng.",
  ], tb([["Phía", "Mục đích, khát vọng"], ["Vũ Như Tô", "xây đài, nghệ thuật vĩnh cửu"], ["Đan Thiềm", "bảo vệ người tài"], ["Quân nổi loạn", "chấm dứt lầm than"], ["Nhân dân", "cơm áo, cuộc sống"]], [110, 220], "Các phía trong xung đột kịch"),
  [(r"Phân tích xung đột và bi kịch của nhân vật", r"Nêu các mâu thuẫn → nhân vật đứng ở đâu trong xung đột → diễn biến dẫn tới kết cục → thái độ tác giả, thông điệp.",
    [(r"Vì sao Vũ Như Tô là nhân vật bi kịch?", [
      r"Ông có tài năng phi thường và khát vọng chân chính: xây công trình nghệ thuật làm rạng danh đất nước.",
      r"Nhưng ông thực hiện khát vọng ấy bằng tiền của, mồ hôi, xương máu của nhân dân, dựa vào hôn quân ⇒ đối lập với lợi ích nhân dân.",
      r"Xung đột không thể điều hoà dẫn tới kết cục: đài bị đốt, ông bị giết mà vẫn tin mình vô tội.",
      r"Thông điệp: nghệ thuật phải gắn với cuộc sống, vì con người; đồng thời trân trọng, tiếc thương người tài.",
      r"Vậy Vũ Như Tô là nhân vật bi kịch vì khát vọng cao đẹp nhưng đi ngược lợi ích nhân dân, dẫn đến sự huỷ diệt của chính ông và công trình."])]),
  ]),
 U(r"Viết: nghị luận về một vấn đề xã hội đặt ra trong tác phẩm văn học", [
   r"Kiểu bài này xuất phát từ <b>một vấn đề trong tác phẩm</b> (ví dụ: mối quan hệ nghệ thuật – cuộc sống trong <i>Vũ Như Tô</i>; lẽ sống và hành động trong <i>Hăm-lét</i>; tình người trong <i>Vợ nhặt</i>) để <b>bàn luận về vấn đề đó trong đời sống</b> hiện nay.",
   r"Yêu cầu: giới thiệu tác phẩm và vấn đề; phân tích ngắn gọn cách tác phẩm đặt ra vấn đề; mở rộng bàn luận trong thực tế bằng lí lẽ, bằng chứng đời sống; rút ra bài học. Phần phân tích tác phẩm chỉ là “điểm tựa”, trọng tâm là <b>bàn luận xã hội</b>.",
   r"Lưu ý hay nhầm: không biến bài viết thành bài phân tích văn học thuần tuý; không bỏ qua tác phẩm mà bàn chung chung.",
  ], bx([("Tác phẩm", "vấn đề đặt ra"), ("Đời sống", "bàn luận"), ("Bài học", "nhận thức")], "Hướng triển khai bài viết", w=104),
  [(r"Lập dàn ý bài nghị luận từ vấn đề trong tác phẩm", r"Rút vấn đề từ tác phẩm → giải thích → phân tích trong tác phẩm (ngắn) → bàn luận thực tế → phản đề → bài học.",
    [(r"Lập dàn ý: “Từ bi kịch của Vũ Như Tô, bàn về mối quan hệ giữa khát vọng cá nhân và lợi ích cộng đồng”.", [
      r"Mở bài: giới thiệu <i>Vũ Như Tô</i> và vấn đề khát vọng cá nhân – lợi ích cộng đồng.",
      r"Trong tác phẩm: khát vọng nghệ thuật chính đáng nhưng thực hiện bằng xương máu nhân dân ⇒ bị huỷ diệt.",
      r"Bàn luận: khát vọng cá nhân là động lực phát triển; nhưng cần hài hoà với lợi ích chung, không được chà đạp lên người khác; ví dụ các công trình, dự án cần tính đến đời sống người dân.",
      r"Phản đề: không vì thế mà phủ nhận, dập tắt mọi khát vọng lớn của cá nhân.",
      r"Bài học: nuôi dưỡng khát vọng gắn với trách nhiệm cộng đồng.",
      r"Vậy dàn ý đi từ vấn đề trong tác phẩm đến bàn luận đời sống và rút ra bài học."])]),
  ]),
 ]),
]

# ======================= TẬP HAI =======================
G11 += [
CH(r"Bài 6. Nguyễn Du — “Những điều trông thấy mà đau đớn lòng”", [
  r"Đọc: tác gia <b>Nguyễn Du</b>; đoạn trích <i>Trao duyên</i> (<i>Truyện Kiều</i>); <i>Độc Tiểu Thanh kí</i> (Đọc “Tiểu Thanh kí”) và văn bản thực hành đọc.",
  r"Kiến thức: cuộc đời, sự nghiệp, giá trị nội dung và nghệ thuật thơ văn Nguyễn Du; truyện thơ Nôm; thơ chữ Hán Đường luật.",
  r"Viết: <b>nghị luận phân tích, đánh giá một tác phẩm thơ</b> (đoạn trích truyện thơ, thơ trung đại); Nói và nghe: giới thiệu một tác phẩm văn học.",
 ], [
 U(r"Tác gia Nguyễn Du", [
   r"<b>Nguyễn Du</b> (1765–1820), tự Tố Như, hiệu Thanh Hiên, quê làng Tiên Điền, huyện Nghi Xuân, Hà Tĩnh; sinh trong gia đình đại quý tộc có truyền thống văn học. Ông sống trong thời kì đầy biến động (Lê – Trịnh suy tàn, Tây Sơn, nhà Nguyễn), từng nhiều năm lưu lạc, sống gần nhân dân; làm quan triều Nguyễn, đi sứ Trung Quốc (1813–1814).",
   r"Sự nghiệp: <b>chữ Hán</b> — ba tập thơ <i>Thanh Hiên thi tập</i>, <i>Nam trung tạp ngâm</i>, <i>Bắc hành tạp lục</i>; <b>chữ Nôm</b> — <i>Truyện Kiều</i> (<i>Đoạn trường tân thanh</i>, 3254 câu lục bát), <i>Văn chiêu hồn</i> (<i>Văn tế thập loại chúng sinh</i>).",
   r"Nội dung: <b>chủ nghĩa nhân đạo</b> sâu sắc — cảm thông với số phận con người, đặc biệt người phụ nữ tài hoa bạc mệnh; trân trọng vẻ đẹp, khát vọng sống, tình yêu tự do; tố cáo thế lực đồng tiền, cường quyền chà đạp con người. Câu thơ “Những điều trông thấy mà đau đớn lòng” thể hiện tầm nhìn hiện thực và tấm lòng nhân ái.",
   r"Nghệ thuật: đỉnh cao ngôn ngữ văn học dân tộc, thể lục bát điêu luyện; nghệ thuật miêu tả nội tâm, bút pháp tả cảnh ngụ tình, khắc hoạ nhân vật bậc thầy. Nguyễn Du được tôn vinh là đại thi hào dân tộc, danh nhân văn hoá.",
  ], timeline([(30, "1765", "sinh"), (110, "1789–1802", "lưu lạc"), (200, "1802", "làm quan"), (270, "1813", "đi sứ"), (330, "1820", "mất")], "Những mốc chính cuộc đời Nguyễn Du"),
  [(r"Trình bày đặc điểm sáng tác của một tác gia", r"Cuộc đời ảnh hưởng tới sáng tác → các tác phẩm chính (chữ Hán, chữ Nôm) → nội dung chủ đạo → nghệ thuật → vị trí.",
    [(r"Vì sao nói chủ nghĩa nhân đạo là nội dung nổi bật trong sáng tác Nguyễn Du?", [
      r"Ông thấu hiểu nỗi khổ của con người nhờ cuộc đời trải nhiều biến cố, sống gần nhân dân.",
      r"<i>Truyện Kiều</i> xót thương số phận Thuý Kiều, trân trọng tài sắc và khát vọng tình yêu, tố cáo xã hội đồng tiền.",
      r"<i>Văn chiêu hồn</i> thương xót mọi kiếp người bất hạnh; thơ chữ Hán cảm thông với người nghèo, người tài hoa bạc mệnh (Tiểu Thanh).",
      r"Vậy chủ nghĩa nhân đạo bao trùm sáng tác Nguyễn Du: thương cảm, trân trọng và bênh vực con người."])]),
  ]),
 U(r"Trao duyên (trích Truyện Kiều)", [
   r"Vị trí: đoạn trích từ câu <b>723 đến 756</b> của <i>Truyện Kiều</i>. Gia đình gặp tai biến, Kiều quyết định bán mình chuộc cha; đêm trước khi theo Mã Giám Sinh, nàng nhờ em là Thuý Vân thay mình kết duyên với Kim Trọng.",
   r"Diễn biến: (1) Kiều <b>nhờ cậy</b> Vân bằng lời lẽ trang trọng (“cậy”, “chịu lời”, “lạy”, “thưa”), kể lại mối tình với Kim Trọng và lí do; (2) Kiều <b>trao kỉ vật</b> (chiếc thoa, bức tờ mây, phím đàn, mảnh hương nguyền) — “Duyên này thì giữ, vật này của chung” cho thấy sự giằng xé; (3) Kiều <b>dặn dò</b>, tưởng tượng cái chết của mình, rồi <b>độc thoại</b> hướng về Kim Trọng: “Ôi Kim Lang! Hỡi Kim Lang!”.",
   r"Ý nghĩa: bi kịch tình yêu tan vỡ; vẻ đẹp nhân cách Thuý Kiều — vị tha, hi sinh, sâu sắc, thông minh; trân trọng tình yêu tự do. Nghệ thuật: miêu tả nội tâm qua độc thoại, ngôn ngữ tinh tế (từ “cậy”, “chịu”), điển tích, thành ngữ, nhịp thơ biến đổi theo cảm xúc.",
   r"Lưu ý: cảm xúc của Kiều đi từ lí trí (thuyết phục em) đến đau đớn tột cùng (gọi tên Kim Trọng, nhận mình “phụ” chàng) — đây là đoạn thơ thể hiện tài phân tích tâm lí của Nguyễn Du.",
  ], bx([("Nhờ cậy", "thuyết phục Vân"), ("Trao kỉ vật", "giằng xé"), ("Độc thoại", "Ôi Kim Lang!")], "Ba chặng tâm trạng của Kiều", w=104),
  [(r"Phân tích từ ngữ thể hiện tâm trạng nhân vật", r"Chọn từ ngữ đắt giá → so sánh với từ đồng nghĩa → chỉ ra sắc thái → tâm trạng, tính cách nhân vật.",
    [(r"Phân tích cái hay của từ “cậy” và “chịu” trong câu “Cậy em em có chịu lời”.", [
      r"“Cậy” (khác “nhờ”): vừa nhờ vừa gửi gắm, tin tưởng tuyệt đối, hàm ý việc hệ trọng.",
      r"“Chịu” (khác “nhận”): ép buộc nhẹ nhàng, ngầm hiểu đây là việc thiệt thòi, Vân phải miễn cưỡng chấp nhận.",
      r"Hai từ cho thấy Kiều thấu hiểu sự hi sinh của em, lời lẽ khéo léo, tế nhị.",
      r"Vậy từ “cậy”, “chịu” thể hiện sự tin cậy, nỗi khó nói và sự tinh tế, sâu sắc của Thuý Kiều."])]),
  ]),
 U(r"Độc Tiểu Thanh kí (Nguyễn Du)", [
   r"Bài thơ chữ Hán, thể <b>thất ngôn bát cú Đường luật</b>, in trong <i>Thanh Hiên thi tập</i>. <b>Tiểu Thanh</b> là người con gái Trung Hoa thời Minh, tài sắc, làm lẽ, bị vợ cả ghen phải ở riêng trên núi Cô Sơn cạnh Tây Hồ, buồn mà chết trẻ; thơ bị đốt, chỉ còn sót lại ít bài.",
   r"Nội dung: hai câu đầu — cảnh Tây Hồ đã thành gò hoang, nhà thơ một mình thổn thức đọc “một tập sách” (phần dư của Tiểu Thanh); các câu giữa — cảm thương cho nàng: son phấn có thần chôn vẫn hận, văn chương không mệnh đốt còn vương; khái quát nỗi hận cổ kim; câu cuối — tự hỏi ba trăm năm sau ai khóc Tố Như.",
   r"Ý nghĩa: từ thương người (Tiểu Thanh) đến thương mình, thương mọi kiếp tài hoa bạc mệnh; khẳng định giá trị văn chương bất tử; thể hiện <b>tư tưởng nhân đạo</b> mới mẻ: trân trọng người tài, khao khát tri âm.",
   r"Nghệ thuật: đối chỉnh (son phấn – văn chương, thần – mệnh), hình ảnh tượng trưng, thủ pháp tương phản (xưa – nay), giọng thơ trầm buồn, câu hỏi tu từ kết bài.",
  ], tb([["Phần", "Nội dung chính"], ["Đề (1–2)", "cảnh Tây Hồ, đọc phần dư"], ["Thực (3–4)", "son phấn, văn chương"], ["Luận (5–6)", "hận cổ kim, tự nhận"], ["Kết (7–8)", "ai khóc Tố Như?"]], [100, 210], "Bố cục bài thơ theo Đường luật"),
  [(r"Phân tích hai câu kết của bài thơ", r"Dịch nghĩa → giải thích ý → biện pháp nghệ thuật → tâm sự tác giả → đánh giá.",
    [(r"Phân tích hai câu kết: “Bất tri tam bách dư niên hậu / Thiên hạ hà nhân khấp Tố Như?”", [
      r"Dịch nghĩa: không biết hơn ba trăm năm sau, thiên hạ ai người khóc Tố Như?",
      r"Nhà thơ đặt mình trong mối quan hệ với Tiểu Thanh: Tiểu Thanh mất khoảng ba trăm năm trước, nay Nguyễn Du khóc nàng; ba trăm năm sau, ai sẽ khóc mình?",
      r"Câu hỏi tu từ thể hiện nỗi cô đơn, khao khát tri âm của người nghệ sĩ.",
      r"Vậy hai câu kết chuyển từ thương người sang thương mình, bộc lộ nỗi cô đơn và tầm vóc nhân đạo của Nguyễn Du."])]),
  ]),
 U(r"Viết và nói: phân tích, đánh giá một tác phẩm thơ trung đại", [
   r"Với thơ trung đại cần chú ý: <b>thể loại</b> (Đường luật: đề – thực – luận – kết, niêm, luật, đối, vần; lục bát; song thất lục bát), <b>thi liệu, điển tích, ước lệ</b>, <b>bút pháp tả cảnh ngụ tình</b>, ngôn ngữ chữ Hán (đọc cả phiên âm, dịch nghĩa, dịch thơ).",
   r"Khi phân tích đoạn trích truyện thơ: nêu vị trí đoạn trích; phân tích diễn biến tâm trạng nhân vật; nghệ thuật ngôn từ, độc thoại nội tâm; giá trị nhân đạo.",
   r"Lưu ý hay nhầm: bản dịch thơ có thể làm mất sắc thái — nên đối chiếu với dịch nghĩa khi phân tích từ ngữ.",
  ], outline([("Mở bài", "tác giả, tác phẩm, vấn đề"), ("Thân bài 1", "hoàn cảnh, vị trí, mạch ý"), ("Thân bài 2", "phân tích nội dung từng phần"), ("Thân bài 3", "thể thơ, đối, điển tích, ngôn từ"), ("Kết bài", "giá trị, vị trí của tác phẩm")], "Dàn ý phân tích tác phẩm thơ trung đại"),
  [(r"Lập dàn ý phân tích đoạn trích truyện thơ", r"Vị trí đoạn trích → chia đoạn theo diễn biến tâm trạng → phân tích từng đoạn có trích dẫn → đánh giá nghệ thuật, giá trị.",
    [(r"Lập dàn ý: “Phân tích diễn biến tâm trạng Thuý Kiều trong đoạn trích <i>Trao duyên</i>”.", [
      r"Mở bài: giới thiệu Nguyễn Du, <i>Truyện Kiều</i>, vị trí đoạn trích (câu 723–756).",
      r"Thân bài 1: Kiều nhờ cậy, thuyết phục Thuý Vân — lời lẽ khéo léo, lí trí.",
      r"Thân bài 2: trao kỉ vật — tâm trạng giằng xé, tiếc nuối.",
      r"Thân bài 3: dặn dò, độc thoại hướng về Kim Trọng — đau đớn tột cùng.",
      r"Đánh giá: nghệ thuật miêu tả nội tâm, ngôn từ; giá trị nhân đạo. Kết bài: khẳng định giá trị đoạn trích.",
      r"Vậy dàn ý triển khai theo ba chặng tâm trạng, kết hợp phân tích nghệ thuật và đánh giá."])]),
  ]),
 ]),

CH(r"Bài 7. Ghi chép và tưởng tượng trong kí", [
  r"Đọc: <i>Ai đã đặt tên cho dòng sông?</i> (Hoàng Phủ Ngọc Tường) và các văn bản <b>tùy bút, tản văn</b> khác.",
  r"Kiến thức: <b>tùy bút, tản văn</b> — sự kết hợp giữa <b>ghi chép</b> sự thật và <b>tưởng tượng, liên tưởng</b>, cái tôi trữ tình của người viết.",
  r"Viết: <b>nghị luận phân tích, đánh giá một tác phẩm kí</b> (tùy bút, tản văn); Nói và nghe: giới thiệu một tác phẩm kí.",
 ], [
 U(r"Tùy bút, tản văn và Ai đã đặt tên cho dòng sông? (Hoàng Phủ Ngọc Tường)", [
   r"<b>Tùy bút</b>: thể kí ghi chép những con người, sự việc có thật nhưng chú trọng <b>bộc lộ cảm xúc, suy tưởng</b> của người viết; mạch văn tự do, giàu chất thơ. <b>Tản văn</b>: bài viết ngắn, nhẹ nhàng, từ một sự việc, hình ảnh đời thường mà gửi gắm suy ngẫm. Cả hai kết hợp tự sự, miêu tả, biểu cảm, nghị luận.",
   r"Hoàng Phủ Ngọc Tường (1937–2023), nhà văn chuyên viết bút kí, tùy bút, đặc biệt về Huế. <i>Ai đã đặt tên cho dòng sông?</i> viết năm 1981 tại Huế, kết hợp vốn hiểu biết sâu rộng về địa lí, lịch sử, văn hoá, thơ ca với trí tưởng tượng phong phú.",
   r"Hình tượng sông Hương qua thủy trình: <b>ở thượng nguồn</b> — bản trường ca của rừng già, cô gái Di-gan phóng khoáng, người mẹ phù sa; <b>về đồng bằng, ngoại vi Huế</b> — người gái đẹp ngủ mơ màng được người tình đánh thức; <b>giữa lòng thành phố</b> — dòng sông như tìm thấy chính mình, chảy chậm, “điệu slow tình cảm”; <b>rời Huế</b> — lưu luyến như người tình chung thủy. Sông Hương còn gắn với <b>lịch sử</b> (dòng sông biên giới, những chiến công) và <b>thi ca, âm nhạc</b> xứ Huế.",
   r"Nghệ thuật: so sánh, nhân hoá, liên tưởng độc đáo; ngôn ngữ giàu hình ảnh, nhạc điệu; cái tôi tài hoa, uyên bác. Nhan đề là câu hỏi mở, kết thúc bằng huyền thoại về tên sông Hương (người làng nấu nước hoa đổ xuống sông).",
  ], bx([("Đầu nguồn", "rừng già, Di-gan"), ("Trong lòng Huế", "điệu slow"), ("Rời Huế", "người tình")], "Hành trình sông Hương", w=104),
  [(r"Phân biệt yếu tố ghi chép và tưởng tượng trong kí", r"Tìm thông tin có thể kiểm chứng (địa danh, lịch sử, địa lí) → tìm liên tưởng, so sánh, cảm xúc chủ quan → nêu tác dụng của sự kết hợp.",
    [(r"Chỉ ra sự kết hợp ghi chép và tưởng tượng khi tác giả viết về sông Hương ở thượng nguồn.", [
      r"Ghi chép: sông chảy qua rừng già, qua nhiều ghềnh thác, có những vực xoáy, đoạn êm đềm — đặc điểm địa lí có thật.",
      r"Tưởng tượng: so sánh sông như “bản trường ca của rừng già”, như “cô gái Di-gan phóng khoáng và man dại”, như “người mẹ phù sa”.",
      r"Tác dụng: hình tượng vừa chân thực vừa giàu chất thơ; bộc lộ tình yêu và sự am hiểu của tác giả với sông Hương, với Huế.",
      r"Vậy đoạn văn kết hợp hài hoà sự thật địa lí với liên tưởng, nhân hoá giàu tưởng tượng — đặc trưng của tùy bút."])]),
  ]),
 U(r"Viết: nghị luận phân tích, đánh giá một tác phẩm kí", [
   r"Bài viết cần: giới thiệu tác phẩm, thể loại (tùy bút, tản văn, bút kí, phóng sự…); phân tích <b>nội dung</b> (đối tượng được ghi chép, thông điệp); phân tích <b>nghệ thuật</b> (sự kết hợp ghi chép – tưởng tượng, cái tôi người viết, ngôn ngữ, giọng điệu, biện pháp tu từ); đánh giá giá trị.",
   r"Chú ý đặc trưng: chỉ ra <b>tính xác thực</b> (sự thật) và dấu ấn <b>chủ quan</b> (cảm xúc, liên tưởng) — đó là điều làm nên sức hấp dẫn của kí.",
   r"Nói và nghe: giới thiệu tác phẩm kí bằng hình ảnh minh hoạ (ảnh, bản đồ địa danh), đọc diễn cảm đoạn tiêu biểu.",
  ], outline([("Mở bài", "tác giả, tác phẩm, thể loại"), ("Thân bài 1", "đối tượng ghi chép, nội dung"), ("Thân bài 2", "ghi chép – tưởng tượng, cái tôi"), ("Thân bài 3", "ngôn ngữ, giọng điệu, đánh giá"), ("Kết bài", "giá trị, ấn tượng")], "Dàn ý phân tích tác phẩm kí"),
  [(r"Xây dựng luận điểm cho bài phân tích kí", r"Xác định đối tượng và thông điệp → tìm nét nghệ thuật đặc trưng thể loại → mỗi nét là một luận điểm, kèm bằng chứng.",
    [(r"Đề xuất các luận điểm cho đề: “Phân tích vẻ đẹp của sông Hương trong <i>Ai đã đặt tên cho dòng sông?</i>”.", [
      r"Luận điểm 1: sông Hương — vẻ đẹp tự nhiên đa dạng theo thủy trình.",
      r"Luận điểm 2: sông Hương — dòng sông của lịch sử và văn hoá, thi ca, âm nhạc.",
      r"Luận điểm 3: nghệ thuật — liên tưởng, nhân hoá, ngôn ngữ tài hoa; cái tôi uyên bác, say đắm.",
      r"Vậy bài viết có thể triển khai ba luận điểm: thiên nhiên, lịch sử – văn hoá và nghệ thuật viết kí."])]),
  ]),
 ]),
]

G11 += [
CH(r"Bài 8. Cấu trúc của văn bản thông tin", [
  r"Đọc các <b>văn bản thông tin tổng hợp</b> (bài báo, bài viết phổ biến khoa học, văn hoá, xã hội) có kết hợp nhiều phương thức biểu đạt và phương tiện phi ngôn ngữ.",
  r"Kiến thức: <b>cấu trúc</b> văn bản thông tin (nhan đề, sa pô, đề mục, đoạn văn, phần kết); các <b>cách triển khai</b> thông tin; mối quan hệ giữa chi tiết và ý chính.",
  r"Tiếng Việt: <b>một số cách giải thích nghĩa của từ</b>.",
  r"Viết: <b>văn bản thuyết minh tổng hợp</b> có lồng ghép các yếu tố miêu tả, tự sự, biểu cảm, nghị luận; Nói và nghe: thuyết trình về một vấn đề.",
 ], [
 U(r"Cấu trúc và cách triển khai văn bản thông tin", [
   r"<b>Văn bản thông tin tổng hợp</b> cung cấp thông tin về một đối tượng, sự kiện, vấn đề từ nhiều góc độ, có thể lồng ghép <b>tự sự, miêu tả, biểu cảm, nghị luận</b> để tăng tính hấp dẫn, nhưng mục đích chính vẫn là cung cấp thông tin chính xác.",
   r"Cấu trúc thường gặp: <b>nhan đề</b> (nêu đề tài), <b>sa pô</b> (đoạn tóm tắt in đậm đầu bài), <b>đề mục</b> (tiêu đề các phần), các <b>đoạn</b> triển khai, phần <b>kết</b>; kèm <b>phương tiện phi ngôn ngữ</b>: ảnh, sơ đồ, bảng số liệu, biểu đồ, chú thích.",
   r"Cách triển khai thông tin: theo <b>trật tự thời gian</b>; <b>quan hệ nguyên nhân – kết quả</b>; <b>so sánh – đối chiếu</b>; <b>vấn đề – giải pháp</b>; <b>phân loại</b> đối tượng; <b>mức độ quan trọng</b>. Một văn bản có thể kết hợp nhiều cách.",
   r"Khi đọc: xác định thông tin chính, mối liên hệ giữa các chi tiết; đánh giá độ tin cậy (nguồn, số liệu, tác giả); phân biệt <b>dữ kiện</b> (có thể kiểm chứng) với <b>ý kiến</b> (quan điểm người viết).",
  ], S(360, 150, R(90, 8, 180, 22, "s f1", 6), T(180, 23, "Nhan đề", "t b"),
       R(70, 36, 220, 22, "s f2", 6), T(180, 51, "Sa pô (tóm tắt)", "t sm"),
       R(20, 66, 200, 22, "s", 6), T(120, 81, "Đề mục 1 + đoạn văn", "t sm"),
       R(20, 94, 200, 22, "s", 6), T(120, 109, "Đề mục 2 + đoạn văn", "t sm"),
       R(232, 66, 108, 50, "s d", 6), T(286, 87, "ảnh, bảng,", "t sm"), T(286, 103, "biểu đồ", "t sm"),
       R(20, 122, 320, 22, "s f1", 6), T(180, 137, "Kết: tổng kết, nguồn tham khảo", "t sm"),
       cap="Cấu trúc thường gặp của văn bản thông tin"),
  [(r"Xác định cách triển khai thông tin", r"Tìm các từ ngữ chỉ quan hệ (trước hết, sau đó / vì, nên / trong khi đó / giải pháp là…) → xác định cách triển khai từng phần → tác dụng.",
    [(r"Một bài báo trình bày: tình trạng rác thải nhựa tăng nhanh; nguyên nhân (thói quen dùng đồ một lần, thu gom kém); hậu quả (ô nhiễm biển, sức khoẻ); giải pháp (hạn chế túi ni lông, phân loại rác). Xác định cách triển khai.", [
      r"Phần nguyên nhân – hậu quả: triển khai theo <b>quan hệ nguyên nhân – kết quả</b>.",
      r"Toàn bài đi từ thực trạng đến giải pháp: triển khai theo <b>vấn đề – giải pháp</b>.",
      r"Cách kết hợp giúp người đọc hiểu rõ bản chất vấn đề và biết cách hành động.",
      r"Vậy bài báo kết hợp hai cách triển khai: nguyên nhân – kết quả và vấn đề – giải pháp."])]),
  ]),
 U(r"Tiếng Việt: một số cách giải thích nghĩa của từ", [
   r"Giải thích nghĩa của từ giúp đọc hiểu chính xác và dùng từ đúng. Các cách thường dùng: (1) <b>nêu khái niệm</b> mà từ biểu thị (“tùy bút: thể kí ghi chép tự do, giàu cảm xúc”); (2) dùng <b>từ đồng nghĩa</b> hoặc <b>trái nghĩa</b> (“hiền tài: người tài giỏi, đức độ” — “bạc mệnh: không may mắn”); (3) <b>phân tích nghĩa của các yếu tố cấu tạo</b> (đặc biệt từ Hán Việt: “thiên cổ” = thiên “nghìn” + cổ “xưa”).",
   r"Ngoài ra có thể giải thích bằng <b>miêu tả</b> đặc điểm sự vật, nêu <b>ví dụ</b>, hoặc dựa vào <b>ngữ cảnh</b> để xác định nghĩa (nghĩa gốc, nghĩa chuyển).",
   r"Lưu ý: từ Hán Việt có yếu tố đồng âm khác nghĩa (“thiên” trong “thiên nhiên” = trời; trong “thiên niên kỉ” = nghìn; trong “thiên vị” = lệch) ⇒ cần dựa vào cả từ và ngữ cảnh; không nên giải thích một từ bằng chính từ đó.",
  ], tb([["Cách giải thích", "Ví dụ"], ["Nêu khái niệm", "bi kịch: kịch có xung đột không điều hoà"], ["Đồng / trái nghĩa", "cương trực = thẳng thắn"], ["Phân tích yếu tố", "tri âm = tri (biết) + âm (tiếng)"], ["Dựa ngữ cảnh", "“thiên”: trời / nghìn / lệch"]], [110, 230], "Các cách giải thích nghĩa của từ"),
  [(r"Giải thích nghĩa của từ trong văn bản", r"Xác định từ loại, từ thuần Việt hay Hán Việt → chọn cách giải thích phù hợp → kiểm tra bằng cách thay vào câu.",
    [(r"Giải thích nghĩa các từ: “tri âm”, “bạc mệnh”, “nguyên khí”.", [
      r"“Tri âm” (phân tích yếu tố): tri = biết, âm = tiếng (đàn) ⇒ người hiểu được tiếng lòng mình, bạn tâm giao.",
      r"“Bạc mệnh” (phân tích yếu tố + trái nghĩa): bạc = mỏng, mệnh = số phận ⇒ số phận hẩm hiu, trái nghĩa với “phúc hậu, may mắn”.",
      r"“Nguyên khí” (nêu khái niệm): khí chất ban đầu làm nên sự sống còn và phát triển; “hiền tài là nguyên khí quốc gia” = người tài là yếu tố quyết định sức mạnh đất nước.",
      r"Vậy có thể dùng phân tích yếu tố Hán Việt, từ trái nghĩa và nêu khái niệm để giải thích các từ trên."])]),
  ]),
 U(r"Viết: văn bản thuyết minh tổng hợp; Nói và nghe: thuyết trình", [
   r"<b>Văn bản thuyết minh tổng hợp</b> giới thiệu một đối tượng (danh lam, lễ hội, nghề truyền thống, vấn đề khoa học, xã hội) một cách đầy đủ, chính xác, có <b>lồng ghép</b> miêu tả (cho sinh động), tự sự (kể câu chuyện, sự tích), biểu cảm (bộc lộ tình cảm), nghị luận (đánh giá giá trị).",
   r"Yêu cầu: thông tin có nguồn đáng tin cậy; bố cục rõ, có đề mục; kết hợp phương tiện phi ngôn ngữ; các yếu tố lồng ghép phải <b>phục vụ</b> mục đích cung cấp thông tin, không lấn át.",
   r"Thuyết trình: mở đầu thu hút; triển khai theo dàn ý với dẫn chứng, hình ảnh; kết luận ngắn gọn; dùng ngôn ngữ cơ thể, giao tiếp bằng mắt; trả lời câu hỏi rõ ràng.",
  ], outline([("Mở bài", "giới thiệu đối tượng"), ("Thân bài 1", "nguồn gốc, lịch sử (tự sự)"), ("Thân bài 2", "đặc điểm, cấu tạo (miêu tả)"), ("Thân bài 3", "giá trị, ý nghĩa (nghị luận)"), ("Kết bài", "cảm xúc, thông điệp (biểu cảm)")], "Dàn ý văn bản thuyết minh tổng hợp"),
  [(r"Lập dàn ý bài thuyết minh có lồng ghép các phương thức", r"Chọn đối tượng → chia các khía cạnh thông tin → xác định chỗ lồng ghép tự sự, miêu tả, biểu cảm, nghị luận → phương tiện phi ngôn ngữ.",
    [(r"Lập dàn ý thuyết minh về một nghề truyền thống ở địa phương (ví dụ nghề làm gốm).", [
      r"Mở bài: giới thiệu làng nghề gốm và vị trí của nghề.",
      r"Nguồn gốc: kể truyền thuyết, lịch sử hình thành làng nghề (lồng ghép tự sự).",
      r"Quy trình: chọn đất, nhào, tạo dáng, phơi, vẽ, tráng men, nung; tả màu men, dáng sản phẩm (lồng ghép miêu tả); kèm ảnh, sơ đồ quy trình.",
      r"Giá trị: kinh tế, văn hoá; thách thức và giải pháp bảo tồn (lồng ghép nghị luận). Kết bài: tình cảm tự hào (biểu cảm).",
      r"Vậy dàn ý cung cấp đủ thông tin về nghề, các yếu tố tự sự, miêu tả, nghị luận, biểu cảm lồng ghép đúng chỗ."])]),
  ]),
 ]),

CH(r"Bài 9. Lựa chọn và hành động", [
  r"Đọc tác phẩm kịch, truyện về <b>sự lựa chọn của con người</b> trước những tình huống thử thách; văn bản tiêu biểu: <i>Hồn Trương Ba, da hàng thịt</i> (Lưu Quang Vũ — trích cảnh cuối “Tôi muốn được là tôi toàn vẹn”).",
  r"Kiến thức: <b>hành động kịch</b>, xung đột, <b>tình huống lựa chọn</b>, ý nghĩa triết lí của tác phẩm.",
  r"Viết: <b>nghị luận phân tích, đánh giá một tác phẩm kịch</b>; Nói và nghe: thảo luận về một vấn đề đặt ra trong tác phẩm.",
 ], [
 U(r"Hồn Trương Ba, da hàng thịt (Lưu Quang Vũ)", [
   r"Lưu Quang Vũ (1948–1988), nhà thơ, nhà viết kịch tài năng, có nhiều vở kịch gây tiếng vang những năm 1980. <i>Hồn Trương Ba, da hàng thịt</i> viết năm 1981, công diễn lần đầu năm 1984, dựa trên một truyện cổ dân gian.",
   r"Tóm tắt: Trương Ba — người làm vườn hiền lành, giỏi cờ — chết do sự tắc trách của quan nhà trời; Đế Thích sửa sai bằng cách cho hồn ông nhập vào xác anh hàng thịt vừa chết. Sống “bên trong một đằng, bên ngoài một nẻo”, hồn dần bị thân xác thô lỗ chi phối, người thân xa lánh. Cảnh cuối: hồn đối thoại với xác, rồi quyết định <b>trả lại xác</b>, không nhập vào xác cu Tị, chấp nhận chết để được là mình toàn vẹn.",
   r"Xung đột: giữa <b>hồn và xác</b> (linh hồn thanh cao – thể xác thô lỗ, bản năng); giữa <b>sống thật</b> và <b>sống giả</b>, vay mượn. Lựa chọn của Trương Ba là hành động cao đẹp: thà chết còn hơn sống không là mình.",
   r"Ý nghĩa triết lí: con người phải được sống là chính mình, sống hài hoà giữa tâm hồn và thể xác; sống nhờ, sống vay mượn là bi kịch; phải đấu tranh với hoàn cảnh để giữ nhân cách; phê phán thói tắc trách, sửa sai bằng cách tạm bợ.",
  ], bx([("Chết oan", "do nhà trời"), ("Sống nhờ", "trong xác khác"), ("Lựa chọn", "là mình toàn vẹn")], "Diễn biến bi kịch Trương Ba", w=104),
  [(r"Phân tích ý nghĩa một lựa chọn của nhân vật", r"Nêu hoàn cảnh buộc phải lựa chọn → các phương án → nhân vật chọn gì, vì sao → ý nghĩa với tính cách và tư tưởng tác phẩm.",
    [(r"Vì sao hồn Trương Ba quyết định trả xác cho anh hàng thịt và không nhập vào xác cu Tị?", [
      r"Hoàn cảnh: sống trong xác anh hàng thịt khiến hồn bị tha hoá, người thân đau khổ, chính ông chán ghét bản thân.",
      r"Nhập xác cu Tị thì vẫn là sống nhờ, lại gây thêm đau khổ và giả dối cho người khác.",
      r"Ông chọn trả xác, xin cho cu Tị sống lại, chấp nhận cái chết để giữ trọn vẹn nhân cách và đem lại điều tốt cho người khác.",
      r"Ý nghĩa: khẳng định giá trị sống thật, sống là chính mình; vẻ đẹp nhân cách và sự tỉnh táo của Trương Ba.",
      r"Vậy lựa chọn của Trương Ba là hành động dũng cảm, thể hiện triết lí “được là mình toàn vẹn” của vở kịch."])]),
  ]),
 U(r"Viết: nghị luận phân tích, đánh giá một tác phẩm kịch", [
   r"Bài viết cần: giới thiệu vở kịch, đoạn trích (vị trí hồi, lớp); phân tích <b>xung đột</b>, <b>hành động</b>, <b>nhân vật</b> qua lời thoại (đối thoại, độc thoại) và chỉ dẫn sân khấu; nêu <b>chủ đề, tư tưởng</b>; đánh giá giá trị nghệ thuật và ý nghĩa đối với hiện tại.",
   r"Đặc trưng kịch phải được chú ý: phân tích ngôn ngữ nhân vật như hành động (lời thoại bộc lộ tính cách, thúc đẩy xung đột); vai trò của <b>tình huống kịch</b> và <b>kết thúc</b>.",
   r"Nói và nghe: thảo luận nhóm về vấn đề trong vở kịch (ví dụ: sống là chính mình); có thể đóng vai, đọc phân vai đoạn trích.",
  ], outline([("Mở bài", "tác giả, vở kịch, đoạn trích"), ("Thân bài 1", "tình huống, xung đột kịch"), ("Thân bài 2", "nhân vật qua lời thoại, hành động"), ("Thân bài 3", "chủ đề, tư tưởng, nghệ thuật"), ("Kết bài", "giá trị, ý nghĩa hôm nay")], "Dàn ý phân tích tác phẩm kịch"),
  [(r"Phân tích nhân vật kịch qua lời thoại", r"Chọn lời thoại tiêu biểu → xác định loại lời thoại, ngữ cảnh → phân tích từ ngữ, giọng điệu → tính cách, xung đột được bộc lộ.",
    [(r"Phân tích ý nghĩa lời thoại của hồn Trương Ba: “Không thể bên trong một đằng, bên ngoài một nẻo được. Tôi muốn được là tôi toàn vẹn.”", [
      r"Ngữ cảnh: Trương Ba nói với Đế Thích sau khi đã trải qua đau khổ khi sống nhờ xác anh hàng thịt.",
      r"Câu đầu phủ định dứt khoát, khẳng định sự thống nhất giữa bên trong và bên ngoài, tâm hồn và thể xác.",
      r"Câu sau nêu khát vọng tha thiết được sống thật với chính mình; điệp từ “tôi” nhấn mạnh ý thức cá nhân.",
      r"Lời thoại là tuyên ngôn của nhân vật, đồng thời là tư tưởng chủ đề của tác phẩm.",
      r"Vậy lời thoại thể hiện quyết định dứt khoát và khát vọng sống toàn vẹn — thông điệp cốt lõi của vở kịch."])]),
  ]),
 ]),

CH(r"Ôn tập cuối năm", [
  r"Hệ thống thể loại đã học: truyện (điểm nhìn, người kể), thơ trữ tình (cấu tứ, hình ảnh), văn nghị luận (cấu trúc), kí (sự thật, ghi chép – tưởng tượng), bi kịch và kịch, văn bản thông tin.",
  r"Hệ thống tiếng Việt và các kiểu bài viết, kĩ năng nói và nghe lớp 11.",
 ], [
 U(r"Ôn tập: thể loại và tiếng Việt lớp 11", [
   r"<b>Truyện</b>: phân biệt câu chuyện – truyện kể; người kể, điểm nhìn (trong/ngoài, dịch chuyển), lời nửa trực tiếp. <b>Thơ trữ tình</b>: cấu tứ, hình ảnh, nhân vật trữ tình; thơ trung đại (Đường luật, lục bát) và Thơ mới.",
   r"<b>Nghị luận</b>: luận đề – luận điểm – lí lẽ – bằng chứng, trình tự sắp xếp. <b>Kí</b>: phi hư cấu, hư cấu ở mức cho phép, ghi chép – tưởng tượng. <b>Kịch</b>: xung đột, nhân vật, lời thoại, chỉ dẫn sân khấu; bi kịch. <b>Văn bản thông tin</b>: cấu trúc, cách triển khai, phương tiện phi ngôn ngữ.",
   r"Tiếng Việt: hiện tượng phá vỡ quy tắc ngôn ngữ thông thường; lỗi thành phần câu; cách giải thích nghĩa của từ. Luôn đặt hiện tượng ngôn ngữ trong ngữ cảnh để đánh giá tác dụng.",
  ], S(360, 170, table(15, 10, [["Thể loại", "Yếu tố trọng tâm", "Tác phẩm"], ["Truyện", "điểm nhìn, người kể", "Chí Phèo, Vợ nhặt"], ["Thơ", "cấu tứ, hình ảnh", "Tràng giang"], ["Nghị luận", "luận đề, luận điểm", "Chiếu cầu hiền"], ["Kí", "sự thật, tưởng tượng", "Ai đã đặt tên…"], ["Kịch", "xung đột, lời thoại", "Vũ Như Tô"]], [70, 130, 130], 24), cap="Bảng ôn tập thể loại lớp 11"),
  [(r"Nhận diện thể loại và yếu tố trọng tâm", r"Dựa vào hình thức (văn xuôi, thơ, kịch), mục đích (kể, bày tỏ, thuyết phục, cung cấp thông tin), tính hư cấu → xác định thể loại và yếu tố cần phân tích.",
    [(r"Xác định thể loại và yếu tố cần phân tích: a) Văn bản có các nhân vật đối đáp, có chỉ dẫn in nghiêng; b) Bài viết ghi chép về một con sông có thật, giàu liên tưởng; c) Bài văn nêu ý kiến, có luận điểm, dẫn chứng.", [
      r"a) Có lời thoại, chỉ dẫn sân khấu ⇒ kịch: phân tích xung đột, nhân vật, lời thoại.",
      r"b) Người thật việc thật, giàu cảm xúc, liên tưởng ⇒ kí (tùy bút/bút kí): phân tích ghi chép – tưởng tượng, cái tôi.",
      r"c) Mục đích thuyết phục ⇒ văn nghị luận: phân tích luận đề, luận điểm, lí lẽ, bằng chứng.",
      r"Vậy a là kịch, b là kí, c là văn nghị luận, mỗi loại có trọng tâm phân tích riêng."])]),
  ]),
 U(r"Ôn tập: các kiểu bài viết và nói – nghe", [
   r"Các kiểu bài viết lớp 11: nghị luận phân tích, đánh giá tác phẩm <b>truyện, thơ, kí, kịch</b>; <b>nghị luận về một vấn đề xã hội</b> và <b>vấn đề xã hội đặt ra trong tác phẩm văn học</b>; <b>báo cáo kết quả nghiên cứu</b>; <b>văn bản thuyết minh tổng hợp</b>.",
   r"Quy trình chung: tìm hiểu đề (kiểu bài, vấn đề, phạm vi) → tìm ý, lập dàn ý → viết → đọc lại, sửa lỗi (dùng từ, thành phần câu, liên kết).",
   r"Nói và nghe: giới thiệu, đánh giá tác phẩm; thảo luận, tranh luận; trình bày kết quả nghiên cứu; thuyết trình. Luôn chuẩn bị dàn ý, phương tiện hỗ trợ, tôn trọng người nghe và ý kiến khác.",
  ], bx([("Tìm hiểu đề", "kiểu bài, vấn đề"), ("Lập dàn ý", "luận điểm"), ("Viết, sửa", "từ, câu, liên kết")], "Quy trình viết bài", w=104),
  [(r"Xác định kiểu bài viết", r"Gạch chân từ khoá trong đề (phân tích, đánh giá / bàn luận / báo cáo / thuyết minh) và đối tượng (tác phẩm, vấn đề) → xác định kiểu bài và bố cục.",
    [(r"Xác định kiểu bài: a) “Phân tích, đánh giá đoạn trích <i>Vĩnh biệt Cửu Trùng Đài</i>”; b) “Từ <i>Chí Phèo</i>, bàn về sức mạnh của tình thương trong cuộc sống”; c) “Giới thiệu một lễ hội truyền thống ở quê em”.", [
      r"a) Nghị luận phân tích, đánh giá một tác phẩm kịch: xung đột, nhân vật, lời thoại, tư tưởng.",
      r"b) Nghị luận về một vấn đề xã hội đặt ra trong tác phẩm văn học: phân tích ngắn trong tác phẩm rồi bàn luận đời sống.",
      r"c) Văn bản thuyết minh tổng hợp: nguồn gốc, diễn biến, giá trị, lồng ghép miêu tả, tự sự, biểu cảm.",
      r"Vậy a là nghị luận về tác phẩm kịch, b là nghị luận xã hội từ tác phẩm, c là thuyết minh tổng hợp."])]),
  ]),
 ]),
]
