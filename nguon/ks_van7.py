# Sổ tay Ngữ văn 7 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Ngữ văn"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def boxes(items, y=40, w=104, h=46, gap=14, x0=None, cls=("s f1", "s f2")):
    n = len(items); tot = n * w + (n - 1) * gap; x = x0 if x0 is not None else (360 - tot) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, y0=14, w=106):
    n = len(kids); out = R(180 - 70, y0, 140, 30, "s f1", 8) + T(180, y0 + 20, root, "t b")
    step = 360 / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(180, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 44, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "")
    return out

def tr(root, kids, cap, w=106): return S(360, 120, tree(root, kids, w=w), cap=cap)
def bx(items, cap, w=104): return S(360, 100, boxes(items, y=28, w=w), cap=cap)

G7 = [
CH(r"Bài 1. Bầu trời tuổi thơ", [
  r"Đọc: <b>truyện</b> — đề tài, chi tiết, tính cách nhân vật; ví dụ <i>Đi lấy mật</i> (trích <i>Đất rừng phương Nam</i>, Đoàn Giỏi).",
  r"Tiếng Việt: <b>mở rộng thành phần chính và trạng ngữ của câu bằng cụm từ</b>.",
  r"Viết: <b>bài văn kể lại sự việc có thật liên quan đến nhân vật hoặc sự kiện lịch sử</b>.",
 ], [
 U(r"Truyện: đề tài, chi tiết, tính cách nhân vật", [
   r"<b>Đề tài</b> là phạm vi đời sống được phản ánh trong tác phẩm (đề tài tuổi thơ, gia đình, thiên nhiên, chiến tranh…). Xác định đề tài bằng cách trả lời: truyện viết về ai, về điều gì?",
   r"<b>Chi tiết</b> là yếu tố nhỏ nhất tạo nên thế giới hình tượng (một cử chỉ, một câu nói, một đồ vật, một cảnh…). Chi tiết tiêu biểu góp phần thể hiện tính cách nhân vật và chủ đề.",
   r"<b>Tính cách nhân vật</b> là những đặc điểm riêng, ổn định của nhân vật, được thể hiện qua ngoại hình, hành động, lời nói, suy nghĩ và qua cách nhìn của nhân vật khác.",
   r"Trong <i>Đi lấy mật</i>, qua cái nhìn của bé An, thiên nhiên rừng U Minh hiện lên đẹp, hoang sơ; tía nuôi từng trải, Cò thông thạo rừng, An hồn nhiên, ham hiểu biết.",
  ], tr("Truyện", [("Đề tài", "viết về điều gì"), ("Chi tiết", "yếu tố nhỏ nhất"), ("Nhân vật", "tính cách")], "Các yếu tố cần chú ý khi đọc truyện"),
  [(r"Xác định đề tài và chi tiết tiêu biểu", r"Đề tài: tóm tắt truyện trong một câu “Truyện viết về…”. Chi tiết tiêu biểu: chọn chi tiết lặp lại, gây ấn tượng hoặc làm thay đổi nhân vật, rồi nêu tác dụng.",
    [(r"Một truyện kể về hai anh em trong đêm mưa lũ lo lắng cho đôi chim chìa vôi làm tổ trên bãi sông, rồi rủ nhau ra bến đò xem chim có an toàn không. Hãy xác định đề tài và một chi tiết tiêu biểu.", [
      r"Truyện viết về tuổi thơ của hai anh em và tình cảm của các em với loài chim nhỏ ⇒ đề tài: tuổi thơ, tình yêu thiên nhiên.",
      r"Chi tiết tiêu biểu: hai anh em không ngủ được, nửa đêm rủ nhau ra bãi sông giữa mưa lũ.",
      r"Tác dụng: cho thấy tâm hồn trong sáng, giàu lòng trắc ẩn của các em; làm nổi bật chủ đề yêu thương sự sống.",
      r"Vậy đề tài là tuổi thơ gắn với thiên nhiên; chi tiết ra bãi sông lúc nửa đêm thể hiện lòng nhân hậu của nhân vật."])]),
   (r"Nhận xét tính cách nhân vật", r"Liệt kê chi tiết (ngoại hình, hành động, lời nói, suy nghĩ) → khái quát nét tính cách → nêu cảm nhận.",
    [(r"Trong một đoạn truyện, bé An thấy đàn ong, hỏi liên tục: “Ong đâu? Sao không thấy?”, rồi tự nhủ “thì ra ong làm tổ như vậy”. Nhận xét tính cách bé An.", [
      r"Chi tiết lời nói: hỏi liên tục, háo hức muốn biết.",
      r"Chi tiết suy nghĩ: tự quan sát, tự rút ra hiểu biết mới.",
      r"Khái quát: An hồn nhiên, tò mò, ham hiểu biết, yêu thiên nhiên.",
      r"Vậy bé An là cậu bé hồn nhiên, ham học hỏi và nhạy cảm trước vẻ đẹp của rừng."])]),
  ]),
 U(r"Mở rộng thành phần chính và trạng ngữ bằng cụm từ", [
   r"Thành phần chính của câu (chủ ngữ, vị ngữ) và trạng ngữ có thể là một từ hoặc được <b>mở rộng thành cụm từ</b> (cụm danh từ, cụm động từ, cụm tính từ) để thông tin cụ thể, sinh động hơn.",
   r"<b>Cụm danh từ</b>: danh từ trung tâm + phụ ngữ (những chú ong <u>vàng</u> <u>nhỏ xíu</u>). <b>Cụm động từ</b>: động từ trung tâm + phụ ngữ (<u>đang</u> bay <u>về tổ</u>). <b>Cụm tính từ</b>: tính từ + phụ ngữ (<u>rất</u> xanh).",
   r"Trạng ngữ mở rộng: “Sáng” → “Vào một buổi sáng đầu mùa khô” — cho biết thời gian cụ thể hơn.",
  ], bx([("Câu gốc", "Ong bay."), ("Mở rộng CN", "Đàn ong rừng"), ("Mở rộng VN", "bay về tổ")], "Mở rộng câu bằng cụm từ", w=108),
  [(r"Mở rộng câu bằng cụm từ", r"Xác định thành phần (CN, VN, TN) → thêm phụ ngữ trước/sau từ trung tâm để tạo cụm → kiểm tra câu đúng ngữ pháp, nghĩa rõ hơn.",
    [(r"Mở rộng chủ ngữ và vị ngữ trong câu: “Chim hót.”", [
      r"Chủ ngữ “Chim” (danh từ) → cụm danh từ: “Những chú chim chích bông nhỏ xíu”.",
      r"Vị ngữ “hót” (động từ) → cụm động từ: “đang hót ríu rít trên cành bưởi”.",
      r"Câu mới: “Những chú chim chích bông nhỏ xíu đang hót ríu rít trên cành bưởi.”",
      r"Vậy nhờ mở rộng bằng cụm từ, câu miêu tả cụ thể, sinh động hơn."])]),
   (r"Chỉ ra cụm từ và tác dụng", r"Tìm từ trung tâm, gạch các phụ ngữ, gọi tên cụm; tác dụng: bổ sung thông tin gì (số lượng, đặc điểm, thời gian, nơi chốn…).",
    [(r"Chỉ ra cụm từ làm trạng ngữ trong câu: “Trong khu rừng tràm bạt ngàn ấy, chúng tôi đi suốt buổi trưa.”", [
      r"Trạng ngữ: “Trong khu rừng tràm bạt ngàn ấy”, chỉ nơi chốn.",
      r"Trạng ngữ có cụm danh từ “khu rừng tràm bạt ngàn ấy”, trung tâm là “rừng”.",
      r"Tác dụng: cho biết rõ không gian rộng lớn, hoang sơ của khu rừng.",
      r"Vậy trạng ngữ được mở rộng bằng cụm danh từ, giúp miêu tả không gian cụ thể hơn."])]),
  ]),
 U(r"Viết: kể lại sự việc có thật liên quan đến nhân vật, sự kiện lịch sử", [
   r"Yêu cầu: dùng ngôi kể phù hợp (thường ngôi thứ ba); giới thiệu được sự việc, nhân vật lịch sử; kể diễn biến theo trình tự hợp lí; sử dụng chi tiết có thật (thời gian, địa điểm, nhân vật); nêu ý nghĩa, cảm nghĩ.",
   r"Bố cục: <b>Mở bài</b> giới thiệu sự việc, nhân vật; <b>Thân bài</b> bối cảnh → diễn biến chính → kết quả; <b>Kết bài</b> ý nghĩa, tác động của sự việc, cảm nghĩ.",
   r"Lưu ý: tôn trọng sự thật lịch sử, có thể tham khảo sách, báo, tài liệu tin cậy; không bịa đặt chi tiết.",
  ], bx([("Mở bài", "giới thiệu"), ("Thân bài", "diễn biến"), ("Kết bài", "ý nghĩa")], "Bố cục bài văn kể sự việc lịch sử"),
  [(r"Lập dàn ý", r"Trả lời: Sự việc gì? Ai? Khi nào, ở đâu? Diễn ra thế nào? Kết quả? Ý nghĩa với dân tộc và với em?",
    [(r"Lập dàn ý bài văn kể lại chiến thắng Bạch Đằng năm 938 của Ngô Quyền.", [
      r"#Mở bài",
      r"Giới thiệu: năm 938, Ngô Quyền lãnh đạo quân dân ta đánh tan quân Nam Hán trên sông Bạch Đằng.",
      r"#Thân bài",
      r"Bối cảnh: quân Nam Hán do Lưu Hoằng Tháo chỉ huy kéo sang xâm lược theo đường biển.",
      r"Diễn biến: Ngô Quyền cho cắm cọc gỗ đầu bịt sắt dưới lòng sông; khi nước triều lên, ta nhử địch vào; triều rút, thuyền giặc va vào cọc, vỡ đắm; quân ta phản công.",
      r"Kết quả: quân Nam Hán thua to, Lưu Hoằng Tháo tử trận.",
      r"#Kết bài",
      r"Ý nghĩa: chấm dứt hơn một nghìn năm Bắc thuộc, mở ra thời kì độc lập lâu dài; em tự hào về trí thông minh, lòng dũng cảm của cha ông.",
      r"Vậy dàn ý gồm giới thiệu, bối cảnh – diễn biến – kết quả, và ý nghĩa lịch sử."])]),
  ]),
 ]),
CH(r"Bài 2. Khúc nhạc tâm hồn", [
  r"Đọc: <b>thơ bốn chữ, năm chữ</b> — số tiếng, vần, nhịp, hình ảnh, biện pháp tu từ; ví dụ <i>Gặp lá cơm nếp</i> (Thanh Thảo).",
  r"Tiếng Việt: <b>biện pháp tu từ</b> (so sánh, nhân hoá, điệp ngữ…) và <b>nghĩa của từ</b> trong ngữ cảnh.",
  r"Viết: <b>tập làm thơ bốn chữ, năm chữ</b>; <b>đoạn văn ghi lại cảm xúc sau khi đọc một bài thơ</b>.",
 ], [
 U(r"Thơ bốn chữ, thơ năm chữ", [
   r"<b>Thơ bốn chữ</b>: mỗi dòng 4 tiếng, nhịp thường 2/2; gần với đồng dao, vè. <b>Thơ năm chữ</b>: mỗi dòng 5 tiếng, nhịp 2/3 hoặc 3/2.",
   r"<b>Vần</b>: vần chân (ở cuối dòng), vần lưng (trong dòng); vần liền (hai dòng liên tiếp) hoặc vần cách. Vần tạo sự liên kết, nhạc điệu.",
   r"<b>Nhịp</b> thơ là cách ngắt chỗ ngừng trong dòng thơ, góp phần thể hiện cảm xúc.",
   r"Khi đọc: chú ý <b>hình ảnh</b>, <b>từ ngữ</b>, <b>biện pháp tu từ</b> và <b>cảm xúc</b> của nhân vật trữ tình. <i>Gặp lá cơm nếp</i> thể hiện nỗi nhớ mẹ, nhớ quê, tình yêu đất nước của người lính.",
  ], tr("Thơ 4, 5 chữ", [("Số tiếng", "4 hoặc 5 / dòng"), ("Vần", "chân, lưng"), ("Nhịp", "2/2; 2/3; 3/2")], "Đặc điểm hình thức thơ bốn chữ, năm chữ"),
  [(r"Xác định vần, nhịp", r"Đếm số tiếng mỗi dòng; gạch chân tiếng cuối dòng xem các tiếng nào cùng vần; ngắt nhịp theo nghĩa.",
    [(r"Xác định số tiếng, vần và nhịp trong khổ thơ sau (dấu / ngăn cách các dòng): “Ra đi mới hiểu / Lòng mình nhớ quê / Thèm bát xôi nếp / Mẹ nấu ngày về.”", [
      r"Khổ thơ gồm các dòng: “Ra đi mới hiểu / Lòng mình nhớ quê / Thèm bát xôi nếp / Mẹ nấu ngày về” — mỗi dòng 4 tiếng ⇒ thơ bốn chữ.",
      r"Tiếng cuối dòng 2 “quê” vần với tiếng cuối dòng 4 “về” (vần ê) ⇒ vần chân, vần cách.",
      r"Nhịp 2/2: Ra đi / mới hiểu; Lòng mình / nhớ quê.",
      r"Vậy khổ thơ bốn chữ, nhịp 2/2, gieo vần chân “quê – về”, tạo giọng tâm tình, tha thiết."])]),
   (r"Viết đoạn văn ghi lại cảm xúc về bài thơ", r"Câu mở: nêu tên bài, tác giả, cảm xúc chung. Thân đoạn: chọn hình ảnh, từ ngữ, biện pháp nghệ thuật ấn tượng → cảm nhận. Câu kết: khẳng định cảm xúc, liên hệ bản thân.",
    [(r"Nêu các ý chính cho đoạn văn ghi lại cảm xúc về bài thơ <i>Gặp lá cơm nếp</i>.", [
      r"Mở đoạn: bài thơ của Thanh Thảo khiến em xúc động trước nỗi nhớ mẹ, nhớ quê của người lính.",
      r"Thân đoạn: hình ảnh “bát xôi nếp”, “mùi lá cơm nếp” gợi kỉ niệm tuổi thơ bên mẹ; nỗi nhớ mẹ hoà vào tình yêu đất nước.",
      r"Nghệ thuật: thể thơ bốn chữ, nhịp 2/2 nhẹ nhàng; từ ngữ giản dị, gần gũi.",
      r"Kết đoạn: em thêm yêu mẹ, yêu quê hương và trân trọng những người lính.",
      r"Vậy đoạn văn cần có mở đoạn nêu cảm xúc, thân đoạn phân tích hình ảnh, nghệ thuật, và kết đoạn liên hệ bản thân."])]),
  ]),
 U(r"Biện pháp tu từ và nghĩa của từ trong ngữ cảnh", [
   r"<b>So sánh</b>: đối chiếu sự vật này với sự vật khác có nét tương đồng (như, là, tựa…). <b>Nhân hoá</b>: gọi, tả vật bằng từ ngữ dùng cho người. <b>Điệp ngữ</b>: lặp lại từ ngữ để nhấn mạnh.",
   r"<b>Ẩn dụ</b>: gọi tên sự vật này bằng tên sự vật khác có nét tương đồng. <b>Hoán dụ</b>: gọi tên sự vật bằng tên sự vật khác có quan hệ gần gũi (bộ phận – toàn thể, vật chứa – vật bị chứa…).",
   r"<b>Nghĩa của từ trong ngữ cảnh</b>: một từ có thể mang nghĩa gốc hoặc nghĩa chuyển; cần dựa vào câu, đoạn để hiểu đúng.",
   r"Cách nêu tác dụng: làm cho sự vật sinh động, gợi hình, gợi cảm + nhấn mạnh nội dung gì + thể hiện tình cảm gì.",
  ], tr("Biện pháp tu từ", [("So sánh", "như, là"), ("Nhân hoá", "vật như người"), ("Ẩn dụ", "tương đồng"), ("Điệp ngữ", "lặp lại")], "Một số biện pháp tu từ thường gặp", w=82),
  [(r"Chỉ ra và nêu tác dụng của biện pháp tu từ", r"Gọi tên biện pháp → chỉ ra từ ngữ thể hiện → tác dụng về hình ảnh, nhạc điệu và cảm xúc.",
    [(r"Chỉ ra biện pháp tu từ và tác dụng trong câu: “Mặt trời xuống biển như hòn lửa.”", [
      r"Câu có từ “như” đối chiếu “mặt trời” với “hòn lửa” ⇒ biện pháp so sánh.",
      r"Nét tương đồng: cùng đỏ rực, nóng, tròn.",
      r"Tác dụng: gợi hình ảnh mặt trời lúc hoàng hôn rực rỡ, kì vĩ; câu thơ sinh động, gợi cảm.",
      r"Vậy câu dùng biện pháp so sánh, làm nổi bật vẻ đẹp tráng lệ của biển lúc hoàng hôn."])]),
   (r"Giải thích nghĩa của từ trong ngữ cảnh", r"Đặt từ vào câu, xét đối tượng nó nói tới; phân biệt nghĩa gốc và nghĩa chuyển.",
    [(r"Từ “ăn” trong các câu sau mang nghĩa gì? a) Em ăn cơm. b) Tàu ăn hàng ở cảng. c) Da bạn ấy ăn nắng.", [
      r"a) “ăn” là đưa thức ăn vào miệng — nghĩa gốc.",
      r"b) “ăn hàng” là nhận hàng để chở — nghĩa chuyển.",
      r"c) “ăn nắng” là dễ bị đen khi phơi nắng — nghĩa chuyển.",
      r"Vậy cùng một từ “ăn” nhưng nghĩa phụ thuộc vào ngữ cảnh: a là nghĩa gốc, b và c là nghĩa chuyển."])]),
  ]),
 ]),
CH(r"Bài 3. Cội nguồn yêu thương", [
  r"Đọc: <b>truyện</b> — tính cách nhân vật, ngôi kể, chủ đề; ví dụ <i>Người thầy đầu tiên</i> (Ai-ma-tốp).",
  r"Tiếng Việt: <b>số từ, phó từ</b>.",
  r"Viết: <b>bài văn phân tích đặc điểm nhân vật trong một tác phẩm văn học</b>.",
 ], [
 U(r"Truyện: tính cách nhân vật và chủ đề", [
   r"Tính cách nhân vật thể hiện qua: ngoại hình, hành động, lời nói, suy nghĩ, mối quan hệ với nhân vật khác.",
   r"<b>Chủ đề</b> là vấn đề chính mà tác giả muốn đặt ra qua tác phẩm. Tìm chủ đề dựa vào nhan đề, nhân vật chính, sự việc tiêu biểu, kết thúc truyện.",
   r"<b>Ngôi kể và người kể</b>: một truyện có thể thay đổi người kể (ví dụ <i>Người thầy đầu tiên</i> có hai lớp người kể: người họa sĩ và bà An-tư-nai) giúp câu chuyện khách quan, giàu cảm xúc.",
   r"<i>Người thầy đầu tiên</i> ca ngợi thầy Đuy-sen tận tuỵ, giàu tình thương, hết lòng vì học trò; tình cảm thầy trò sâu nặng.",
  ], tr("Nhân vật", [("Ngoại hình", ""), ("Hành động", "lời nói"), ("Suy nghĩ", "cảm xúc")], "Các phương diện thể hiện nhân vật"),
  [(r"Xác định chủ đề của truyện", r"Trả lời: Truyện kể về ai, việc gì? Tác giả ca ngợi hay phê phán điều gì? Gửi gắm thông điệp gì?",
    [(r"Một truyện kể về người thầy ở vùng núi tự tay dựng trường, cõng học trò qua suối mùa đông giá rét, dạy chữ cho trẻ em nghèo. Xác định chủ đề.", [
      r"Nhân vật chính: người thầy; sự việc tiêu biểu: dựng trường, cõng học trò qua suối, dạy chữ.",
      r"Thái độ tác giả: trân trọng, ca ngợi sự hi sinh và tình thương của thầy.",
      r"Chủ đề: ca ngợi người thầy tận tuỵ, yêu thương học trò và vai trò của tri thức với cuộc đời.",
      r"Vậy chủ đề là tình thầy trò và tấm lòng tận hiến của người thầy."])]),
  ]),
 U(r"Số từ, phó từ", [
   r"<b>Số từ</b> là từ chỉ số lượng hoặc thứ tự của sự vật. Số từ chỉ số lượng đứng <b>trước</b> danh từ (ba quyển sách, vài con chim); số từ chỉ thứ tự đứng <b>sau</b> danh từ (tầng hai, lớp bảy).",
   r"<b>Phó từ</b> là từ chuyên đi kèm động từ, tính từ để bổ sung ý nghĩa: thời gian (đã, đang, sẽ), mức độ (rất, quá, lắm), phủ định (không, chưa, chẳng), tiếp diễn (vẫn, còn, cũng), cầu khiến (hãy, đừng, chớ), kết quả – hướng (mất, được, ra, vào).",
   r"Phó từ cũng có thể đi kèm danh từ để chỉ số lượng: những, các, mọi, mỗi.",
  ], tr("Từ loại", [("Số từ", "số lượng, thứ tự"), ("Phó từ", "đi kèm ĐT, TT")], "Số từ và phó từ", w=140),
  [(r"Tìm số từ, phó từ và nêu ý nghĩa", r"Số từ: gắn với danh từ, chỉ số lượng/thứ tự. Phó từ: đứng trước/sau động từ, tính từ; xác định ý nghĩa bổ sung.",
    [(r"Tìm số từ, phó từ trong câu: “Hai bạn ấy đã đến lớp rất sớm nhưng vẫn chưa thấy thầy.”", [
      r"Số từ: “Hai” — chỉ số lượng, đứng trước danh từ “bạn”.",
      r"Phó từ: “đã” (thời gian, đi với “đến”), “rất” (mức độ, đi với “sớm”), “vẫn” (tiếp diễn), “chưa” (phủ định, đi với “thấy”).",
      r"Vậy câu có 1 số từ “hai” và 4 phó từ “đã, rất, vẫn, chưa”."])]),
  ]),
 U(r"Viết: phân tích đặc điểm nhân vật trong tác phẩm văn học", [
   r"Yêu cầu: giới thiệu tác phẩm, nhân vật; nêu được các đặc điểm của nhân vật dựa trên <b>bằng chứng trong tác phẩm</b>; nhận xét nghệ thuật xây dựng nhân vật; nêu ý nghĩa.",
   r"Bố cục: <b>Mở bài</b> giới thiệu tác phẩm, nhân vật, ấn tượng chung; <b>Thân bài</b> mỗi đoạn một đặc điểm: luận điểm + dẫn chứng + phân tích; nghệ thuật; <b>Kết bài</b> khẳng định ý nghĩa nhân vật.",
  ], bx([("Đặc điểm", "luận điểm"), ("Dẫn chứng", "chi tiết"), ("Phân tích", "lí giải")], "Cách triển khai mỗi đoạn thân bài"),
  [(r"Lập dàn ý phân tích nhân vật", r"Liệt kê các đặc điểm của nhân vật (2–3 đặc điểm), với mỗi đặc điểm tìm 1–2 chi tiết dẫn chứng.",
    [(r"Lập dàn ý phân tích nhân vật thầy Đuy-sen trong <i>Người thầy đầu tiên</i>.", [
      r"#Mở bài",
      r"Giới thiệu tác phẩm của Ai-ma-tốp và nhân vật thầy Đuy-sen — người thầy giàu tình thương, giàu nghị lực.",
      r"#Thân bài",
      r"Đặc điểm 1 — Tận tuỵ, giàu nghị lực: một mình sửa sang chuồng ngựa cũ thành trường học, dạy trẻ dù thiếu thốn.",
      r"Đặc điểm 2 — Yêu thương học trò: cõng học trò qua suối giá lạnh, quan tâm, bảo vệ An-tư-nai.",
      r"Đặc điểm 3 — Có tầm nhìn: mong học trò được học hành, đổi đời; giúp An-tư-nai lên thành phố học.",
      r"Nghệ thuật: kể qua hồi tưởng của bà An-tư-nai, nhiều chi tiết cảm động.",
      r"#Kết bài",
      r"Thầy Đuy-sen là biểu tượng đẹp của người thầy; em biết ơn thầy cô của mình.",
      r"Vậy dàn ý gồm 3 đặc điểm, mỗi đặc điểm có dẫn chứng và phân tích."])]),
  ]),
 ]),
CH(r"Bài 4. Giai điệu đất nước", [
  r"Đọc: <b>thơ</b> (thơ tự do, thơ nhiều thể) — hình ảnh, nhịp điệu, cảm xúc về quê hương, đất nước.",
  r"Tiếng Việt: <b>nghĩa của từ ngữ</b>, <b>biện pháp tu từ</b> (ẩn dụ, hoán dụ).",
  r"Viết: <b>bài văn biểu cảm về con người hoặc sự việc</b>.",
 ], [
 U(r"Thơ về quê hương, đất nước", [
   r"Thơ trữ tình thể hiện <b>cảm xúc, suy nghĩ</b> của nhân vật trữ tình; cảm xúc được gợi qua hình ảnh, từ ngữ, nhịp điệu, biện pháp tu từ.",
   r"<b>Thơ tự do</b>: số chữ mỗi dòng không cố định, vần và nhịp linh hoạt, phù hợp diễn tả cảm xúc tự nhiên.",
   r"Khi đọc thơ về đất nước: chú ý hình ảnh thiên nhiên, con người, lịch sử; nhận ra tình yêu, niềm tự hào của tác giả.",
  ], tr("Đọc thơ", [("Hình ảnh", "cảnh, người"), ("Nhịp điệu", "vần, nhịp"), ("Cảm xúc", "yêu, tự hào")], "Các bước cảm nhận bài thơ"),
  [(r"Phân tích hình ảnh thơ", r"Chọn hình ảnh → miêu tả hình ảnh gợi ra điều gì → biện pháp nghệ thuật → cảm xúc của tác giả.",
    [(r"Cảm nhận hình ảnh trong câu thơ: “Đất nước bốn nghìn năm / Vất vả và gian lao / Đất nước như vì sao / Cứ đi lên phía trước.” (Thanh Hải)", [
      r"“Bốn nghìn năm” gợi chiều dài lịch sử; “vất vả và gian lao” gợi những khó khăn, chiến tranh mà dân tộc trải qua.",
      r"So sánh “Đất nước như vì sao” gợi vẻ đẹp sáng ngời, vĩnh cửu; “cứ đi lên phía trước” thể hiện sức sống, niềm tin.",
      r"Cảm xúc: tự hào, tin tưởng vào tương lai đất nước.",
      r"Vậy khổ thơ thể hiện niềm tự hào về lịch sử và niềm tin vào sự đi lên của đất nước."])]),
  ]),
 U(r"Viết: bài văn biểu cảm về con người hoặc sự việc", [
   r"Văn biểu cảm bày tỏ <b>tình cảm, cảm xúc</b> của người viết; có thể biểu cảm trực tiếp (nói thẳng cảm xúc) hoặc gián tiếp (qua miêu tả, tự sự).",
   r"Bố cục: <b>Mở bài</b> giới thiệu người/sự việc và ấn tượng chung; <b>Thân bài</b> kết hợp kể, tả những đặc điểm, kỉ niệm nổi bật, bày tỏ cảm xúc; <b>Kết bài</b> khẳng định tình cảm, mong ước.",
   r"Lưu ý: cảm xúc phải chân thành, có kỉ niệm cụ thể; tránh liệt kê khô khan.",
  ], bx([("Ấn tượng", "mở bài"), ("Kỉ niệm", "kể, tả + cảm xúc"), ("Tình cảm", "kết bài")], "Bố cục bài văn biểu cảm", w=108),
  [(r"Lập dàn ý bài văn biểu cảm", r"Chọn người/sự việc gắn bó → tìm 2–3 kỉ niệm, đặc điểm gây xúc động → với mỗi ý, viết câu bày tỏ cảm xúc.",
    [(r"Lập dàn ý bài văn biểu cảm về người bà.", [
      r"#Mở bài",
      r"Giới thiệu bà — người em yêu quý nhất, gắn với tuổi thơ của em.",
      r"#Thân bài",
      r"Hình ảnh bà: mái tóc bạc, đôi bàn tay nhăn nheo nhưng ấm áp ⇒ em thương bà vất vả.",
      r"Kỉ niệm: bà kể chuyện cổ tích mỗi tối, bà nấu chè khi em ốm ⇒ em biết ơn, hạnh phúc.",
      r"Những bài học bà dạy: sống thật thà, thương người ⇒ em kính trọng bà.",
      r"#Kết bài",
      r"Khẳng định tình yêu với bà; mong bà luôn mạnh khoẻ, hứa sẽ ngoan ngoãn.",
      r"Vậy dàn ý kết hợp kể, tả kỉ niệm với bày tỏ cảm xúc chân thành."])]),
  ]),
 ]),
CH(r"Bài 5. Màu sắc trăm miền", [
  r"Đọc: <b>văn bản thông tin</b> giới thiệu một quy tắc, luật lệ trong hoạt động, trò chơi, lễ hội; cách trình bày thông tin (theo trình tự thời gian, nhân quả, tầm quan trọng…).",
  r"Tiếng Việt: <b>dấu chấm phẩy</b>; <b>ngôn ngữ các vùng miền</b> (từ địa phương).",
  r"Viết: <b>bài văn thuyết minh về quy tắc hoặc luật lệ trong một hoạt động hay trò chơi</b>.",
 ], [
 U(r"Văn bản thông tin giới thiệu một quy tắc, luật lệ", [
   r"Mục đích: cung cấp thông tin chính xác, khách quan về cách thức, quy tắc, luật lệ của một hoạt động, trò chơi, lễ hội.",
   r"Hình thức: nhan đề, sa pô (đoạn tóm tắt), đề mục; phương tiện phi ngôn ngữ (ảnh, sơ đồ, bảng); số liệu cụ thể.",
   r"<b>Cách triển khai thông tin</b>: theo trình tự thời gian (các bước diễn ra), theo quan hệ nhân – quả, theo mức độ quan trọng, theo đối tượng phân loại.",
  ], tr("Văn bản thông tin", [("Nhan đề, sa pô", "đề mục"), ("Phi ngôn ngữ", "ảnh, sơ đồ"), ("Triển khai", "thời gian, nhân quả")], "Đặc điểm văn bản thông tin", w=110),
  [(r"Xác định cách triển khai thông tin", r"Tìm từ ngữ chỉ trình tự (đầu tiên, sau đó, cuối cùng), quan hệ nhân quả (vì, nên, do đó)… để nhận ra cách sắp xếp.",
    [(r"Văn bản giới thiệu hội thi thổi cơm: “Đầu tiên các đội lấy lửa; tiếp đó giã thóc, giần sàng lấy gạo; sau cùng vừa đi vừa nấu cơm.” Thông tin được triển khai theo cách nào? Tác dụng?", [
      r"Các từ “đầu tiên, tiếp đó, sau cùng” chỉ trình tự diễn ra.",
      r"Thông tin được triển khai theo trình tự thời gian (các bước của cuộc thi).",
      r"Tác dụng: người đọc hình dung rõ diễn biến, dễ theo dõi luật lệ của hội thi.",
      r"Vậy thông tin triển khai theo trình tự thời gian, giúp trình bày quy trình mạch lạc."])]),
  ]),
 U(r"Dấu chấm phẩy. Từ địa phương", [
   r"<b>Dấu chấm phẩy</b> dùng để: đánh dấu ranh giới giữa các vế của câu ghép phức tạp; ngăn cách các bộ phận trong một phép liệt kê phức tạp.",
   r"<b>Từ địa phương</b> là từ chỉ dùng ở một vùng miền (mạ/má = mẹ, heo = lợn, trái = quả). Dùng từ địa phương phù hợp giúp tạo màu sắc vùng miền; trong văn bản chung nên dùng từ toàn dân.",
  ], tr("Từ địa phương", [("Bắc", "bố, mẹ, lợn"), ("Trung", "bọ, mạ, chi"), ("Nam", "ba, má, heo")], "Một số từ địa phương ba miền"),
  [(r"Nêu công dụng dấu chấm phẩy", r"Xem dấu chấm phẩy ngăn cách các vế câu hay các bộ phận liệt kê (mỗi bộ phận thường đã có dấu phẩy bên trong).",
    [(r"Nêu công dụng dấu chấm phẩy trong câu: “Ở hội làng có nhiều trò chơi: đấu vật, kéo co, đu tiên; thổi cơm thi, bắt vịt; hát quan họ, hát chèo.”", [
      r"Câu liệt kê các nhóm trò chơi; mỗi nhóm có nhiều trò ngăn bằng dấu phẩy.",
      r"Dấu chấm phẩy ngăn cách các nhóm: trò chơi sức mạnh; trò chơi khéo léo; diễn xướng dân gian.",
      r"Vậy dấu chấm phẩy dùng để ngăn cách các bộ phận trong phép liệt kê phức tạp."])]),
  ]),
 U(r"Viết: thuyết minh về quy tắc, luật lệ trong hoạt động hay trò chơi", [
   r"Yêu cầu: giới thiệu tên hoạt động/trò chơi; nêu chuẩn bị (người chơi, dụng cụ, sân bãi); nêu <b>quy tắc, luật lệ</b> rõ ràng theo trình tự; nêu ý nghĩa.",
   r"Bố cục: <b>Mở bài</b> giới thiệu trò chơi; <b>Thân bài</b> chuẩn bị → cách chơi → luật (thắng, thua, phạm luật); <b>Kết bài</b> ý nghĩa, lưu ý an toàn.",
   r"Ngôn ngữ chính xác, khách quan; có thể kèm sơ đồ, hình ảnh.",
  ], bx([("Chuẩn bị", "người, dụng cụ"), ("Cách chơi", "các bước"), ("Luật", "thắng, thua")], "Thân bài văn thuyết minh trò chơi"),
  [(r"Lập dàn ý bài thuyết minh trò chơi", r"Trả lời: Trò chơi gì? Cần gì? Chơi thế nào (theo bước)? Khi nào thắng, thua, phạm luật? Ý nghĩa?",
    [(r"Lập dàn ý thuyết minh luật chơi kéo co.", [
      r"#Mở bài",
      r"Kéo co là trò chơi dân gian phổ biến trong các lễ hội và hoạt động tập thể.",
      r"#Thân bài",
      r"Chuẩn bị: một sợi dây thừng dài, chắc; vạch ranh giới ở giữa; hai đội số người bằng nhau.",
      r"Cách chơi: hai đội đứng hai bên vạch, nắm dây; khi có hiệu lệnh, cùng dùng sức kéo dây về phía mình.",
      r"Luật: đội kéo được người đầu tiên của đội bạn qua vạch là thắng; thường chơi 3 hiệp, thắng 2 hiệp là thắng chung cuộc; không quấn dây vào tay.",
      r"#Kết bài",
      r"Ý nghĩa: rèn sức khoẻ, tinh thần đoàn kết; lưu ý an toàn khi chơi.",
      r"Vậy dàn ý nêu đủ chuẩn bị, cách chơi, luật thắng thua và ý nghĩa."])]),
  ]),
 ]),
CH(r"Bài 6. Bài học cuộc sống", [
  r"Đọc: <b>truyện ngụ ngôn</b> (<i>Ếch ngồi đáy giếng</i>, <i>Đẽo cày giữa đường</i>…) và <b>tục ngữ</b>.",
  r"Tiếng Việt: <b>thành ngữ</b>; biện pháp <b>nói quá</b>.",
  r"Viết: <b>bài văn nghị luận về một vấn đề trong đời sống</b>.",
 ], [
 U(r"Truyện ngụ ngôn và tục ngữ", [
   r"<b>Truyện ngụ ngôn</b>: truyện ngắn, nhân vật thường là loài vật, đồ vật hoặc con người; mượn chuyện để đưa ra <b>bài học</b> về cách nhìn, cách nghĩ, cách ứng xử.",
   r"Đặc điểm: cốt truyện đơn giản, ngắn gọn; tình huống bất ngờ; nhân vật mang tính ẩn dụ; bài học thường được nêu ở cuối hoặc ngầm ẩn.",
   r"<b>Tục ngữ</b>: câu nói dân gian ngắn gọn, có vần, nhịp, đúc kết kinh nghiệm về tự nhiên, lao động sản xuất, con người và xã hội. Ví dụ: “Tấc đất tấc vàng”, “Uống nước nhớ nguồn”.",
  ], tr("Ngụ ngôn, tục ngữ", [("Ngụ ngôn", "chuyện → bài học"), ("Tục ngữ", "ngắn, vần, kinh nghiệm")], "Truyện ngụ ngôn và tục ngữ", w=150),
  [(r"Rút ra bài học từ truyện ngụ ngôn", r"Tóm tắt tình huống → nguyên nhân kết cục của nhân vật → bài học (ứng xử đúng là gì) → liên hệ bản thân.",
    [(r"Rút ra bài học từ truyện <i>Ếch ngồi đáy giếng</i>.", [
      r"Tình huống: ếch sống lâu trong giếng, tưởng bầu trời chỉ bằng chiếc vung, mình là chúa tể.",
      r"Kết cục: khi ra ngoài vẫn nghênh ngang, coi thường xung quanh nên bị trâu giẫm bẹp.",
      r"Nguyên nhân: hiểu biết hạn hẹp nhưng lại kiêu ngạo, chủ quan.",
      r"Vậy bài học là phải không ngừng mở rộng hiểu biết, không được chủ quan, kiêu ngạo."])]),
   (r"Giải thích ý nghĩa câu tục ngữ", r"Giải thích nghĩa đen (từng hình ảnh) → nghĩa bóng (bài học) → ứng dụng trong đời sống.",
    [(r"Giải thích câu tục ngữ “Uống nước nhớ nguồn”.", [
      r"Nghĩa đen: khi uống nước phải nhớ đến nguồn nước đã tạo ra dòng nước.",
      r"Nghĩa bóng: khi hưởng thành quả phải biết ơn những người đã tạo ra nó (ông bà, cha mẹ, thầy cô, các thế hệ đi trước).",
      r"Ứng dụng: thăm hỏi người có công, giữ gìn truyền thống, học tập tốt để đền đáp.",
      r"Vậy câu tục ngữ khuyên ta sống có lòng biết ơn."])]),
  ]),
 U(r"Thành ngữ. Nói quá", [
   r"<b>Thành ngữ</b> là cụm từ cố định, biểu thị một ý nghĩa hoàn chỉnh, thường có tính hình tượng: “ếch ngồi đáy giếng” (hiểu biết hạn hẹp), “đẽo cày giữa đường” (thiếu chính kiến).",
   r"Phân biệt: thành ngữ là <b>cụm từ</b> (chưa thành câu); tục ngữ là <b>câu</b> trọn vẹn, đúc kết kinh nghiệm.",
   r"<b>Nói quá</b> là biện pháp phóng đại mức độ, quy mô, tính chất của sự vật để nhấn mạnh, gây ấn tượng, tăng sức biểu cảm: “mồ hôi thánh thót như mưa ruộng cày”, “gánh vàng đi đổ sông Ngô”.",
  ], tr("Thành ngữ / tục ngữ", [("Thành ngữ", "cụm từ cố định"), ("Tục ngữ", "câu trọn vẹn")], "Phân biệt thành ngữ và tục ngữ", w=150),
  [(r"Giải thích thành ngữ và nhận diện nói quá", r"Thành ngữ: hiểu theo nghĩa hình tượng, không hiểu từng từ. Nói quá: tìm chỗ phóng đại so với thực tế, nêu tác dụng nhấn mạnh.",
    [(r"Giải thích thành ngữ và chỉ ra biện pháp nói quá: “Bạn ấy làm việc gì cũng <i>đẽo cày giữa đường</i>.” và “Nhà bạn ấy ở xa <i>tít mù khơi</i>.”", [
      r"“Đẽo cày giữa đường”: ai nói gì cũng nghe theo, không có chủ kiến, cuối cùng chẳng làm được việc gì.",
      r"“Xa tít mù khơi”: phóng đại khoảng cách xa đến mức không thấy ⇒ biện pháp nói quá.",
      r"Tác dụng nói quá: nhấn mạnh quãng đường rất xa, tăng sức biểu cảm.",
      r"Vậy câu 1 dùng thành ngữ phê phán sự thiếu chính kiến; câu 2 dùng nói quá nhấn mạnh độ xa."])]),
  ]),
 U(r"Viết: nghị luận về một vấn đề trong đời sống", [
   r"Bài văn nghị luận trình bày <b>ý kiến</b> (tán thành hoặc phản đối) về một vấn đề đời sống, dùng <b>lí lẽ</b> và <b>bằng chứng</b> để thuyết phục người đọc.",
   r"<b>Lí lẽ</b> là những lời giải thích, lập luận; <b>bằng chứng</b> là ví dụ, sự việc, số liệu cụ thể minh hoạ cho lí lẽ.",
   r"Bố cục: <b>Mở bài</b> nêu vấn đề và ý kiến của em; <b>Thân bài</b> giải thích vấn đề, các lí lẽ kèm bằng chứng, xem xét ý kiến trái chiều; <b>Kết bài</b> khẳng định lại ý kiến, bài học.",
  ], bx([("Ý kiến", "rõ ràng"), ("Lí lẽ", "vì sao"), ("Bằng chứng", "ví dụ, số liệu")], "Ba yếu tố của văn nghị luận"),
  [(r"Lập dàn ý bài nghị luận", r"Xác định vấn đề → nêu ý kiến → tìm 2–3 lí lẽ → mỗi lí lẽ một bằng chứng → dự kiến ý kiến trái chiều và phản bác.",
    [(r"Lập dàn ý bài văn trình bày ý kiến về việc học sinh nên đọc sách nhiều hơn.", [
      r"#Mở bài",
      r"Hiện nay nhiều học sinh dành nhiều thời gian cho điện thoại; em cho rằng học sinh nên đọc sách nhiều hơn.",
      r"#Thân bài",
      r"Lí lẽ 1: đọc sách mở rộng hiểu biết — bằng chứng: sách khoa học giúp em hiểu vì sao có mùa, có mưa.",
      r"Lí lẽ 2: đọc sách rèn khả năng diễn đạt, tư duy — bằng chứng: bạn đọc nhiều thường viết văn mạch lạc, giàu từ ngữ.",
      r"Lí lẽ 3: đọc sách bồi dưỡng tâm hồn — bằng chứng: truyện <i>Người thầy đầu tiên</i> giúp em biết ơn thầy cô.",
      r"Ý kiến trái chiều: “xem video cũng học được” — tuy nhiên sách giúp suy nghĩ sâu, tập trung hơn.",
      r"#Kết bài",
      r"Khẳng định: học sinh nên dành mỗi ngày ít nhất 30 phút đọc sách.",
      r"Vậy dàn ý gồm ý kiến rõ ràng, ba lí lẽ có bằng chứng và phần phản bác ý kiến trái chiều."])]),
  ]),
 ]),
CH(r"Bài 7. Thế giới viễn tưởng", [
  r"Đọc: <b>truyện khoa học viễn tưởng</b> — đề tài, sự kiện, tình huống, cốt truyện, nhân vật, không gian, thời gian; ví dụ <i>Cuộc chạm trán trên đại dương</i> (Giuyn Véc-nơ).",
  r"Tiếng Việt: <b>dấu chấm lửng</b>; <b>mạch lạc và liên kết</b>.",
  r"Viết: <b>tóm tắt văn bản theo những yêu cầu khác nhau về độ dài</b>.",
 ], [
 U(r"Truyện khoa học viễn tưởng", [
   r"<b>Truyện khoa học viễn tưởng</b> là loại truyện kể về những điều kì lạ, xảy ra trong tương lai hoặc thế giới khác, dựa trên những phát minh, giả thuyết của khoa học.",
   r"Đặc điểm: đề tài về khoa học, vũ trụ, đại dương, máy móc…; <b>không gian, thời gian</b> giả định (tàu ngầm dưới đáy biển, hành tinh xa); <b>tình huống</b> li kì, bất ngờ; nhân vật thường là nhà khoa học, nhà thám hiểm.",
   r"Giá trị: thể hiện khát vọng chinh phục tự nhiên, khơi gợi trí tưởng tượng, đặt ra vấn đề về khoa học và con người.",
  ], tr("KH viễn tưởng", [("Đề tài", "khoa học"), ("Tình huống", "li kì"), ("Không gian", "giả định")], "Đặc điểm truyện khoa học viễn tưởng", w=100),
  [(r"Chỉ ra yếu tố viễn tưởng", r"Tìm chi tiết mà khoa học hiện tại chưa thực hiện được hoặc thời điểm sáng tác chưa có; giải thích vì sao đó là yếu tố viễn tưởng.",
    [(r"Trong <i>Cuộc chạm trán trên đại dương</i>, các nhân vật phát hiện “con quái vật” thực chất là một chiếc tàu ngầm khổng lồ có thể lặn sâu, đi nhanh. Vì sao đây là yếu tố viễn tưởng?", [
      r"Truyện được viết năm 1870, khi chưa có tàu ngầm hiện đại hoạt động dưới biển sâu.",
      r"Chiếc tàu Nau-ti-lúx có tốc độ lớn, lặn rất sâu — vượt xa khả năng kĩ thuật thời đó.",
      r"Đây là sự tưởng tượng dựa trên hiểu biết khoa học, về sau đã trở thành hiện thực.",
      r"Vậy chiếc tàu ngầm là yếu tố viễn tưởng, thể hiện trí tưởng tượng và dự báo khoa học của tác giả."])]),
  ]),
 U(r"Dấu chấm lửng. Mạch lạc và liên kết", [
   r"<b>Dấu chấm lửng</b> (…) dùng để: biểu thị còn nhiều sự vật, hiện tượng chưa liệt kê hết; thể hiện lời nói bỏ dở, ngập ngừng, ngắt quãng; làm giãn nhịp câu, chuẩn bị cho sự xuất hiện của một từ ngữ bất ngờ, hài hước.",
   r"<b>Mạch lạc</b>: các câu, đoạn đều nói về một chủ đề, được sắp xếp theo trình tự hợp lí.",
   r"<b>Liên kết</b>: các câu, đoạn được nối với nhau bằng phép lặp từ ngữ, phép thế (dùng đại từ, từ đồng nghĩa), phép nối (dùng từ nối: và, nhưng, vì vậy, tuy nhiên…).",
  ], tr("Phép liên kết", [("Phép lặp", "lặp từ ngữ"), ("Phép thế", "đại từ, đồng nghĩa"), ("Phép nối", "nhưng, vì vậy")], "Các phép liên kết câu", w=110),
  [(r"Nêu công dụng dấu chấm lửng", r"Xem dấu chấm lửng đặt ở đâu: sau phép liệt kê, giữa lời nói ngập ngừng, hay trước từ ngữ bất ngờ.",
    [(r"Nêu công dụng dấu chấm lửng: a) “Trong vườn có cam, bưởi, ổi, xoài…”; b) “Con… con xin lỗi mẹ…”", [
      r"a) Dấu chấm lửng sau phép liệt kê ⇒ còn nhiều loại cây chưa kể hết.",
      r"b) Dấu chấm lửng xen giữa lời nói ⇒ lời nói ngập ngừng, ngắt quãng vì xúc động, ân hận.",
      r"Vậy a) biểu thị liệt kê chưa hết; b) thể hiện lời nói ngập ngừng."])]),
   (r"Chỉ ra phép liên kết", r"Tìm từ ngữ ở câu sau lặp lại, thay thế hoặc nối với câu trước.",
    [(r"Chỉ ra phép liên kết: “Tàu ngầm lao đi rất nhanh. Nó lặn sâu xuống đáy biển. Tuy nhiên, các nhà thám hiểm vẫn bình tĩnh.”", [
      r"“Nó” ở câu 2 thay thế cho “Tàu ngầm” ở câu 1 ⇒ phép thế.",
      r"“Tuy nhiên” nối câu 3 với các câu trước ⇒ phép nối.",
      r"Vậy đoạn văn dùng phép thế và phép nối để liên kết các câu."])]),
  ]),
 U(r"Viết: tóm tắt văn bản theo yêu cầu độ dài", [
   r"Tóm tắt là ghi lại <b>nội dung chính</b> của văn bản một cách ngắn gọn, trung thành với văn bản gốc, bằng lời văn của mình.",
   r"Các bước: đọc kĩ văn bản → xác định nhân vật, sự việc chính → sắp xếp theo trình tự → viết bản tóm tắt đúng độ dài yêu cầu (một câu, một đoạn khoảng 5–7 câu, khoảng 150 chữ…).",
   r"Bản tóm tắt ngắn chỉ giữ sự việc cốt lõi; bản dài hơn có thể thêm chi tiết tiêu biểu.",
  ], bx([("Đọc kĩ", "hiểu nội dung"), ("Sự việc chính", "sắp xếp"), ("Viết", "đúng độ dài")], "Các bước tóm tắt văn bản", w=106),
  [(r"Tóm tắt truyện ngắn gọn", r"Liệt kê 4–6 sự việc chính theo trình tự; nối thành đoạn; cắt bớt chi tiết phụ nếu yêu cầu ngắn hơn.",
    [(r"Tóm tắt truyện <i>Ếch ngồi đáy giếng</i> trong khoảng 3 câu.", [
      r"Sự việc 1: Ếch sống lâu ngày trong giếng, xung quanh chỉ có vài con vật nhỏ, nên tưởng bầu trời bé bằng chiếc vung và mình là chúa tể.",
      r"Sự việc 2: Trời mưa to, nước tràn giếng đưa ếch ra ngoài.",
      r"Sự việc 3: Ếch vẫn nghênh ngang, không để ý xung quanh nên bị một con trâu giẫm bẹp.",
      r"Vậy bản tóm tắt 3 câu gồm: ếch ở giếng tự cao, ra ngoài nhờ mưa, bị trâu giẫm vì chủ quan."])]),
  ]),
 ]),
CH(r"Bài 8. Trải nghiệm để trưởng thành", [
  r"Đọc: <b>văn bản nghị luận</b> — ý kiến, lí lẽ, bằng chứng; mối quan hệ giữa chúng và mục đích của người viết.",
  r"Tiếng Việt: <b>liên kết</b> trong văn bản; <b>thuật ngữ</b>.",
  r"Viết: <b>nghị luận về một vấn đề đời sống</b> (trình bày ý kiến phản đối một quan niệm, cách hiểu khác).",
 ], [
 U(r"Văn bản nghị luận: ý kiến, lí lẽ, bằng chứng", [
   r"<b>Văn bản nghị luận</b> nhằm thuyết phục người đọc về một ý kiến. Gồm <b>luận đề</b> (vấn đề bàn luận), <b>luận điểm</b> (ý kiến cụ thể), <b>lí lẽ</b>, <b>bằng chứng</b>.",
   r"Mối quan hệ: luận đề được làm rõ bởi các luận điểm; mỗi luận điểm được chứng minh bằng lí lẽ và bằng chứng.",
   r"Nhận biết mục đích người viết: khẳng định, phản bác, khuyên nhủ…; thái độ thể hiện qua từ ngữ.",
  ], S(360, 130, R(130, 10, 100, 28, "s f1", 8), T(180, 29, "Luận đề", "t b"), *[L(180, 38, x, 56, "s") for x in (70, 180, 290)],
      *[R(x - 50, 56, 100, 28, "s f2", 8) + T(x, 75, "Luận điểm", "t sm b") + L(x, 84, x, 96, "s") + R(x - 50, 96, 100, 28, "s", 8) + T(x, 115, "lí lẽ + bằng chứng", "t sm") for x in (70, 180, 290)], cap="Cấu trúc văn bản nghị luận"),
  [(r"Phân biệt lí lẽ và bằng chứng", r"Lí lẽ trả lời câu hỏi “vì sao” (giải thích, suy luận); bằng chứng là sự việc, ví dụ, số liệu có thật.",
    [(r"Trong đoạn: “Thất bại giúp con người trưởng thành. Bởi qua thất bại ta biết mình sai ở đâu để sửa. Ê-đi-xơn đã thử hàng nghìn lần mới làm ra bóng đèn điện.” — đâu là ý kiến, lí lẽ, bằng chứng?", [
      r"Ý kiến (luận điểm): “Thất bại giúp con người trưởng thành.”",
      r"Lí lẽ: “qua thất bại ta biết mình sai ở đâu để sửa” — giải thích vì sao.",
      r"Bằng chứng: Ê-đi-xơn thử hàng nghìn lần mới thành công — sự việc có thật.",
      r"Vậy đoạn văn có đủ ý kiến, lí lẽ và bằng chứng."])]),
  ]),
 U(r"Thuật ngữ", [
   r"<b>Thuật ngữ</b> là từ ngữ biểu thị khái niệm khoa học, công nghệ, thường dùng trong văn bản khoa học, thông tin. Ví dụ: quang hợp, nguyên tử, ẩn dụ, phân số.",
   r"Đặc điểm: mỗi thuật ngữ chỉ biểu thị <b>một khái niệm</b> (trong một lĩnh vực); <b>không có tính biểu cảm</b>.",
  ], tr("Thuật ngữ", [("Toán", "phân số"), ("KHTN", "quang hợp"), ("Ngữ văn", "ẩn dụ")], "Thuật ngữ thuộc các lĩnh vực khoa học"),
  [(r"Nhận diện thuật ngữ", r"Xét từ ngữ có biểu thị khái niệm khoa học không, có được định nghĩa chính xác không, thuộc lĩnh vực nào.",
    [(r"Trong câu “Lá cây hấp thụ ánh sáng nhờ diệp lục để thực hiện quang hợp”, từ nào là thuật ngữ? Thuộc lĩnh vực nào?", [
      r"“Diệp lục”: sắc tố màu lục ở thực vật — khái niệm sinh học.",
      r"“Quang hợp”: quá trình tổng hợp chất hữu cơ nhờ ánh sáng — khái niệm sinh học.",
      r"Vậy “diệp lục” và “quang hợp” là thuật ngữ thuộc lĩnh vực Sinh học."])]),
  ]),
 U(r"Viết: trình bày ý kiến phản đối một quan niệm", [
   r"Bài viết nêu rõ <b>quan niệm cần phản đối</b>, giải thích vì sao không đồng tình bằng lí lẽ và bằng chứng, đề xuất cách nhìn đúng đắn.",
   r"Cần tôn trọng người có ý kiến khác, tránh lời lẽ gay gắt; lập luận chặt chẽ, có sức thuyết phục.",
   r"Bố cục: <b>Mở bài</b> nêu quan niệm và thái độ phản đối; <b>Thân bài</b> chỉ ra chỗ sai của quan niệm + lí lẽ, bằng chứng + quan niệm đúng; <b>Kết bài</b> khẳng định, bài học.",
  ], bx([("Quan niệm", "cần phản đối"), ("Chỗ sai", "lí lẽ, bằng chứng"), ("Hiểu đúng", "đề xuất")], "Trình tự lập luận phản đối", w=106),
  [(r"Lập dàn ý phản đối một quan niệm", r"Nêu quan niệm → phân tích tác hại, chỗ chưa đúng → bằng chứng → đưa ra quan niệm đúng → lời khuyên.",
    [(r"Lập dàn ý phản đối ý kiến: “Học sinh chỉ cần học giỏi, không cần tham gia hoạt động tập thể.”", [
      r"#Mở bài",
      r"Nêu ý kiến trên và khẳng định em không đồng tình.",
      r"#Thân bài",
      r"Chỗ chưa đúng: coi trọng điểm số, bỏ qua kĩ năng sống và sự phát triển toàn diện.",
      r"Lí lẽ 1: hoạt động tập thể rèn kĩ năng giao tiếp, hợp tác — bằng chứng: làm việc nhóm trong dự án khoa học giúp các bạn biết phân công.",
      r"Lí lẽ 2: hoạt động tập thể giúp tinh thần thoải mái, học hiệu quả hơn — bằng chứng: sau buổi văn nghệ, cả lớp gắn bó, giúp nhau học.",
      r"Cách hiểu đúng: học tốt kết hợp tham gia hoạt động hợp lí.",
      r"#Kết bài",
      r"Khẳng định học sinh cần phát triển toàn diện; em sẽ cân đối học tập và hoạt động.",
      r"Vậy dàn ý chỉ ra chỗ sai, có lí lẽ, bằng chứng và đề xuất cách hiểu đúng."])]),
  ]),
 ]),
CH(r"Bài 9. Hoà điệu với tự nhiên", [
  r"Đọc: <b>văn bản thông tin</b> giải thích một hiện tượng tự nhiên; <b>tuỳ bút, tản văn</b> về thiên nhiên.",
  r"Tiếng Việt: <b>cước chú, tài liệu tham khảo</b> trong văn bản thông tin; <b>sơ đồ, bảng biểu</b> (phương tiện phi ngôn ngữ).",
  r"Viết: <b>bài văn thuyết minh giải thích một hiện tượng tự nhiên</b>; <b>bản tường trình</b>.",
 ], [
 U(r"Tuỳ bút, tản văn về thiên nhiên", [
   r"<b>Tuỳ bút</b> và <b>tản văn</b> là thể loại kí, ghi lại cảm xúc, suy nghĩ của tác giả về con người, sự vật; chất trữ tình đậm, cái “tôi” tác giả rõ nét.",
   r"Tuỳ bút thiên về cảm xúc phóng túng, ngôn ngữ giàu hình ảnh; tản văn thường ngắn gọn, nhẹ nhàng, gần gũi đời thường.",
   r"Khi đọc: tìm đối tượng được nói đến, chi tiết miêu tả, cảm xúc và suy ngẫm của tác giả, nét đặc sắc ngôn ngữ.",
  ], tr("Tuỳ bút, tản văn", [("Đối tượng", "cảnh vật"), ("Cái “tôi”", "cảm xúc"), ("Ngôn ngữ", "giàu hình ảnh")], "Đặc điểm tuỳ bút, tản văn", w=110),
  [(r"Cảm nhận chất trữ tình", r"Tìm câu văn bộc lộ trực tiếp cảm xúc, từ ngữ biểu cảm, hình ảnh so sánh → nêu cảm xúc của tác giả.",
    [(r"Cảm nhận đoạn văn: “Mùa xuân của tôi — mùa xuân Bắc Việt, mùa xuân của Hà Nội — là mùa xuân có mưa riêu riêu, gió lành lạnh…” (Vũ Bằng)", [
      r"Điệp ngữ “mùa xuân” lặp lại nhiều lần thể hiện nỗi nhớ da diết.",
      r"Hình ảnh “mưa riêu riêu, gió lành lạnh” — nét riêng của mùa xuân miền Bắc, gợi cảm giác dịu nhẹ.",
      r"Cái “tôi” xuất hiện trực tiếp (“mùa xuân của tôi”), giọng văn tha thiết.",
      r"Vậy đoạn văn thể hiện tình yêu và nỗi nhớ quê hương sâu nặng của tác giả."])]),
  ]),
 U(r"Viết: thuyết minh giải thích hiện tượng tự nhiên. Bản tường trình", [
   r"Bài thuyết minh giải thích hiện tượng tự nhiên: giới thiệu hiện tượng; trình bày <b>nguyên nhân</b>, <b>diễn biến</b>, <b>tác động</b>; có thể dùng hình ảnh, sơ đồ; thông tin chính xác, khách quan.",
   r"<b>Bản tường trình</b> là văn bản trình bày lại sự việc đã xảy ra (thí nghiệm, sự cố) để người có trách nhiệm nắm được. Gồm: quốc hiệu, tiêu ngữ; địa điểm, ngày tháng; tên văn bản; người nhận; nội dung (thời gian, địa điểm, diễn biến, hậu quả, đề nghị); chữ kí người viết.",
  ], bx([("Hiện tượng", "giới thiệu"), ("Nguyên nhân", "vì sao"), ("Tác động", "ảnh hưởng")], "Bài thuyết minh giải thích hiện tượng", w=108),
  [(r"Lập dàn ý giải thích hiện tượng tự nhiên", r"Trả lời: Hiện tượng gì? Xảy ra khi nào, ở đâu? Vì sao? Diễn ra thế nào? Tác động gì? Con người cần làm gì?",
    [(r"Lập dàn ý giải thích hiện tượng cầu vồng.", [
      r"#Mở bài",
      r"Cầu vồng là dải màu hình vòng cung đẹp thường xuất hiện sau cơn mưa.",
      r"#Thân bài",
      r"Thời điểm: khi trời vừa mưa xong hoặc mưa nhỏ, có nắng; người quan sát quay lưng về phía Mặt Trời.",
      r"Nguyên nhân: ánh sáng trắng Mặt Trời đi qua các giọt nước bị khúc xạ, phản xạ và tách thành nhiều màu (đỏ, cam, vàng, lục, lam, chàm, tím).",
      r"Đặc điểm: màu đỏ ở ngoài, tím ở trong; đôi khi có cầu vồng kép.",
      r"#Kết bài",
      r"Cầu vồng là hiện tượng quang học kì thú, cho thấy vẻ đẹp của tự nhiên.",
      r"Vậy dàn ý giải thích rõ thời điểm, nguyên nhân và đặc điểm của cầu vồng."])]),
  ]),
 ]),
CH(r"Bài 10. Trang sách và cuộc sống (ôn tập)", [
  r"Ôn tập các thể loại đã học: truyện, thơ bốn chữ – năm chữ, văn bản thông tin, truyện ngụ ngôn – tục ngữ, truyện khoa học viễn tưởng, văn nghị luận, tuỳ bút – tản văn.",
  r"Vận dụng: đọc mở rộng, giới thiệu một cuốn sách yêu thích.",
 ], [
 U(r"Ôn tập: nhận diện thể loại và kĩ năng đọc", [
   r"Bảng tổng hợp: <b>truyện</b> — cốt truyện, nhân vật, đề tài, chủ đề; <b>thơ</b> — vần, nhịp, hình ảnh, cảm xúc; <b>ngụ ngôn</b> — bài học; <b>KH viễn tưởng</b> — yếu tố khoa học, tưởng tượng; <b>nghị luận</b> — ý kiến, lí lẽ, bằng chứng; <b>thông tin</b> — cách triển khai, phương tiện phi ngôn ngữ; <b>tuỳ bút, tản văn</b> — cái tôi, cảm xúc.",
   r"Khi giới thiệu một cuốn sách: tên sách, tác giả; nội dung chính; điều ấn tượng (nhân vật, chi tiết, thông điệp); lí do em muốn giới thiệu.",
  ], S(360, 130, table(10, 10, [["Thể loại", "Yếu tố trọng tâm"], ["Truyện", "nhân vật, chủ đề"], ["Thơ", "vần, nhịp, cảm xúc"], ["Nghị luận", "lí lẽ, bằng chứng"], ["Thông tin", "cách triển khai"]], [120, 220], 22), cap="Bảng ôn tập thể loại"),
  [(r"Nhận diện thể loại văn bản", r"Dựa vào mục đích (kể, bày tỏ cảm xúc, thuyết phục, cung cấp thông tin) và đặc điểm hình thức để xác định thể loại.",
    [(r"Xác định thể loại: a) Văn bản hướng dẫn cách chơi cờ vua kèm sơ đồ bàn cờ; b) Văn bản nêu ý kiến “Học sinh không nên lạm dụng mạng xã hội” với lí lẽ, bằng chứng; c) Câu chuyện con cáo và chùm nho, cuối truyện rút ra bài học.", [
      r"a) Mục đích cung cấp thông tin, có sơ đồ ⇒ văn bản thông tin.",
      r"b) Mục đích thuyết phục, có ý kiến, lí lẽ, bằng chứng ⇒ văn bản nghị luận.",
      r"c) Truyện ngắn, nhân vật là con vật, rút ra bài học ⇒ truyện ngụ ngôn.",
      r"Vậy a là văn bản thông tin, b là văn nghị luận, c là truyện ngụ ngôn."])]),
  ]),
 ]),
]

G = {"7": G7}
