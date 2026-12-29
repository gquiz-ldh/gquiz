# Sổ tay Ngữ văn 8 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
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
    n = len(kids); out = R(180 - 75, y0, 150, 30, "s f1", 8) + T(180, y0 + 20, root, "t b")
    step = 360 / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(180, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 44, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "")
    return out

def tr(root, kids, cap, w=106): return S(360, 120, tree(root, kids, w=w), cap=cap)
def bx(items, cap, w=104): return S(360, 100, boxes(items, y=28, w=w), cap=cap)
def tb(rows, cw, cap, rh=22):
    tw = sum(cw); h = len(rows) * rh + 20
    return S(360, h, table((360 - tw) / 2, 10, rows, cw, rh), cap=cap)

G8 = [
# ===================== TẬP MỘT =====================
CH(r"Bài 1. Câu chuyện của lịch sử", [
  r"Đọc: <b>truyện lịch sử</b> — cốt truyện, bối cảnh, nhân vật, ngôn ngữ; ví dụ <i>Lá cờ thêu sáu chữ vàng</i> (Nguyễn Huy Tưởng), <i>Quang Trung đại phá quân Thanh</i> (trích <i>Hoàng Lê nhất thống chí</i>, Ngô gia văn phái).",
  r"Tiếng Việt: <b>biệt ngữ xã hội</b> và <b>từ ngữ địa phương</b>.",
  r"Viết: <b>bài văn kể lại một chuyến đi</b> (tham quan một di tích lịch sử, văn hoá). Nói và nghe: trình bày, thảo luận về một vấn đề.",
 ], [
 U(r"Truyện lịch sử: bối cảnh, cốt truyện, nhân vật, ngôn ngữ", [
   r"<b>Truyện lịch sử</b> là tác phẩm tự sự tái hiện những sự kiện, nhân vật có thật trong quá khứ, kết hợp sự thật lịch sử với hư cấu nghệ thuật của nhà văn. Hư cấu không được làm sai lệch bản chất sự kiện.",
   r"<b>Bối cảnh</b>: hoàn cảnh lịch sử rộng (thời đại, biến cố) và hoàn cảnh cụ thể (thời gian, địa điểm). <b>Cốt truyện</b> thường xoay quanh biến cố lớn của dân tộc (chống giặc ngoại xâm, thay đổi triều đại). <b>Nhân vật</b> gồm nhân vật lịch sử có thật và nhân vật hư cấu, được khắc hoạ qua hành động, lời nói, nội tâm.",
   r"<b>Ngôn ngữ</b> truyện lịch sử thường dùng từ ngữ cổ, cách xưng hô, tên chức tước phù hợp thời đại, tạo không khí lịch sử.",
   r"<i>Lá cờ thêu sáu chữ vàng</i>: thiếu niên Trần Quốc Toản vì nhỏ tuổi không được dự bàn việc nước ở bến Bình Than, uất ức bóp nát quả cam vua ban; về nhà, chàng tập hợp gia nhân, dựng cờ “Phá cường địch, báo hoàng ân” để đi đánh giặc ⇒ lòng yêu nước, chí khí lớn của tuổi trẻ.",
   r"<i>Quang Trung đại phá quân Thanh</i> (hồi 14): khắc hoạ người anh hùng Nguyễn Huệ quyết đoán, mưu lược, hành quân thần tốc, đánh tan quân Thanh dịp Tết Kỷ Dậu (1789); đối lập là sự hèn nhát, tháo chạy của Tôn Sĩ Nghị và vua tôi Lê Chiêu Thống.",
  ], tr("Truyện lịch sử", [("Bối cảnh", "thời đại, sự kiện"), ("Nhân vật", "có thật + hư cấu"), ("Ngôn ngữ", "màu sắc cổ")], "Các yếu tố đặc trưng của truyện lịch sử"),
  [(r"Phân tích nhân vật trong truyện lịch sử", r"Đặt nhân vật vào bối cảnh lịch sử → tìm chi tiết về hành động, lời nói, nội tâm → khái quát phẩm chất → liên hệ ý nghĩa với thời đại.",
    [(r"Chi tiết Trần Quốc Toản bóp nát quả cam lúc nào không hay nói lên điều gì về nhân vật?", [
      r"Bối cảnh: giặc Nguyên Mông lăm le xâm lược, vua và triều thần họp bàn việc nước; Quốc Toản muốn được góp ý nhưng bị coi là còn nhỏ.",
      r"Chi tiết: chàng uất ức, nghiến răng, tay bóp chặt đến nát quả cam vua ban mà không hay biết.",
      r"Ý nghĩa: cho thấy lòng căm thù giặc, nỗi sốt ruột muốn được đánh giặc lớn đến mức quên cả bản thân.",
      r"Vậy chi tiết bóp nát quả cam thể hiện tinh thần yêu nước nồng nàn và khí phách hiên ngang của người thiếu niên anh hùng."])]),
   (r"Phân biệt sự thật lịch sử và hư cấu", r"Đối chiếu với sử liệu: sự kiện, nhân vật, mốc thời gian có thật là sự thật lịch sử; lời thoại, tâm trạng, chi tiết đời thường thường là hư cấu.",
    [(r"Trong truyện về Quang Trung, yếu tố nào là sự thật lịch sử, yếu tố nào có thể là hư cấu?", [
      r"Sự thật lịch sử: Nguyễn Huệ lên ngôi hoàng đế năm 1788, tiến quân ra Bắc, đại thắng quân Thanh ở Ngọc Hồi – Đống Đa đầu xuân 1789.",
      r"Hư cấu/sáng tạo: lời nói cụ thể của nhân vật, một số chi tiết miêu tả cảnh, tâm trạng.",
      r"Hư cấu giúp nhân vật sinh động nhưng không làm sai lệch kết quả và ý nghĩa sự kiện.",
      r"Vậy truyện lịch sử dựa vào sự thật lịch sử làm cốt lõi, hư cấu chỉ để tô đậm hình tượng nhân vật."])]),
  ]),
 U(r"Biệt ngữ xã hội và từ ngữ địa phương", [
   r"<b>Biệt ngữ xã hội</b> là từ ngữ chỉ được dùng trong một nhóm người nhất định (theo nghề nghiệp, lứa tuổi, tầng lớp…). Ví dụ: học sinh nói “gậy” (điểm 1), “ngỗng” (điểm 2); giới trẻ dùng “trẻ trâu”…",
   r"<b>Từ ngữ địa phương</b> là từ ngữ chỉ dùng ở một (hoặc vài) vùng miền. Ví dụ: “mô, tê, răng, rứa” (miền Trung); “heo, trái, ba má” (Nam Bộ) tương ứng “lợn, quả, bố mẹ” (toàn dân).",
   r"Tác dụng trong văn chương: tô đậm màu sắc địa phương, đặc điểm nhân vật, tầng lớp xã hội. Lưu ý: trong giao tiếp trang trọng, văn bản khoa học, hành chính hạn chế dùng; khi dùng nên giải thích nghĩa.",
  ], tb([["Từ địa phương", "Vùng", "Từ toàn dân"], ["mô, răng", "Trung Bộ", "đâu, sao"], ["heo", "Nam Bộ", "lợn"], ["ba má", "Nam Bộ", "bố mẹ"], ["mần", "Trung, Nam", "làm"]], [110, 100, 100], "Đối chiếu từ ngữ địa phương với từ toàn dân"),
  [(r"Nhận diện và giải thích tác dụng", r"Tìm từ không thuộc vốn từ toàn dân → xác định nhóm/vùng sử dụng → nêu nghĩa tương đương → nêu tác dụng trong ngữ cảnh.",
    [(r"Trong câu: “Răng mi không về ăn cơm, mạ chờ mãi đó!”, hãy chỉ ra từ ngữ địa phương và tác dụng.", [
      r"Từ địa phương: “răng” (sao), “mi” (mày), “mạ” (mẹ) — vùng Bắc Trung Bộ.",
      r"Tác dụng: tạo giọng điệu thân mật, gần gũi; cho thấy nhân vật là người miền Trung.",
      r"Vậy các từ “răng, mi, mạ” là từ ngữ địa phương, góp phần tô đậm màu sắc vùng miền và đặc điểm nhân vật."])]),
  ]),
 U(r"Viết: kể lại một chuyến đi (tham quan di tích lịch sử, văn hoá)", [
   r"Yêu cầu: kể theo ngôi thứ nhất; giới thiệu chuyến đi (thời gian, địa điểm, người đi cùng); kể trình tự hành trình theo thời gian hoặc không gian; miêu tả cảnh quan, những điều quan sát được; kết hợp cảm xúc và hiểu biết về di tích.",
   r"Bố cục: <b>Mở bài</b> giới thiệu chuyến đi và ấn tượng chung; <b>Thân bài</b> lí do – chuẩn bị – trên đường đi – tham quan từng điểm (nét đặc sắc, câu chuyện lịch sử gắn với di tích) – hoạt động đáng nhớ; <b>Kết bài</b> ý nghĩa của chuyến đi, cảm xúc, bài học.",
   r"Lưu ý: chọn chi tiết có thật, tiêu biểu; tránh liệt kê khô khan; thông tin lịch sử phải chính xác (tra cứu trước).",
  ], bx([("Mở bài", "đi đâu, khi nào"), ("Thân bài", "hành trình"), ("Kết bài", "ý nghĩa")], "Bố cục bài văn kể lại một chuyến đi"),
  [(r"Lập dàn ý bài văn kể chuyến đi", r"Xác định: đi đâu, khi nào, với ai? Trình tự các điểm tham quan? Điều gì ấn tượng nhất? Em học được gì?",
    [(r"Lập dàn ý bài văn kể lại chuyến tham quan Văn Miếu – Quốc Tử Giám.", [
      r"#Mở bài",
      r"Giới thiệu: chuyến tham quan do lớp tổ chức vào một sáng mùa xuân; ấn tượng đầu tiên về khu di tích cổ kính giữa lòng Hà Nội.",
      r"#Thân bài",
      r"Đến cổng Văn Miếu, nghe hướng dẫn viên giới thiệu: Văn Miếu xây năm 1070 thời Lý Thánh Tông; năm 1076 lập Quốc Tử Giám — được xem là trường đại học đầu tiên của nước ta.",
      r"Đi qua Khuê Văn Các, ngắm giếng Thiên Quang; xem các bia tiến sĩ đặt trên lưng rùa đá, ghi tên những người đỗ đạt.",
      r"Vào khu Đại Thành, thắp hương tưởng nhớ các bậc tiên hiền, thầy Chu Văn An.",
      r"Kỉ niệm đáng nhớ: cả lớp chụp ảnh, cùng tìm hiểu ý nghĩa truyền thống hiếu học.",
      r"#Kết bài",
      r"Cảm nghĩ: tự hào về truyền thống hiếu học; tự nhủ cố gắng học tập.",
      r"Vậy dàn ý kể theo trình tự hành trình, kết hợp miêu tả, thông tin lịch sử và cảm xúc."])]),
  ]),
 ]),
CH(r"Bài 2. Vẻ đẹp cổ điển", [
  r"Đọc: <b>thơ Đường luật</b> (thất ngôn bát cú, tứ tuyệt); ví dụ <i>Thu điếu</i> (Nguyễn Khuyến), <i>Thiên Trường vãn vọng</i> (Trần Nhân Tông); văn bản <i>Ca Huế trên sông Hương</i>.",
  r"Tiếng Việt: <b>từ tượng hình, từ tượng thanh</b>; <b>biện pháp tu từ đảo ngữ, câu hỏi tu từ</b>.",
  r"Viết: <b>tập làm bài thơ tứ tuyệt/thất ngôn bát cú</b>; <b>viết đoạn văn phân tích một bài thơ Đường luật</b>.",
 ], [
 U(r"Thơ Đường luật: thất ngôn bát cú và tứ tuyệt", [
   r"<b>Thất ngôn bát cú Đường luật</b>: 8 câu, mỗi câu 7 chữ; bố cục <b>đề – thực – luận – kết</b> (mỗi phần 2 câu); hai câu thực và hai câu luận phải <b>đối</b> nhau; gieo một vần (vần bằng) ở cuối câu 1, 2, 4, 6, 8; tuân theo luật bằng – trắc (“nhất, tam, ngũ bất luận; nhị, tứ, lục phân minh”), niêm giữa các câu.",
   r"<b>Thất ngôn tứ tuyệt</b>: 4 câu, mỗi câu 7 chữ; bố cục khai – thừa – chuyển – hợp; vần ở cuối câu 1, 2, 4.",
   r"<i>Thu điếu</i> (Nguyễn Khuyến): cảnh thu làng quê Bắc Bộ qua ao thu, chiếc thuyền câu bé tẻo teo, sóng biếc, lá vàng, trời xanh ngắt; vần “eo” (veo, teo, vèo, teo, bèo) gợi không gian thu hẹp, tĩnh lặng; ẩn sau là tâm trạng cô đơn, u uẩn của nhà nho trước thời thế.",
   r"<i>Thiên Trường vãn vọng</i> (Trần Nhân Tông, tứ tuyệt chữ Hán): bức tranh chiều quê bình yên ở phủ Thiên Trường — khói chiều, bóng mục đồng, cò trắng sà xuống ruộng — thể hiện tình yêu quê hương, tâm hồn gắn bó với cuộc sống thôn dã của vị vua.",
  ], tb([["Phần", "Câu", "Nội dung"], ["Đề", "1 – 2", "giới thiệu đề tài"], ["Thực", "3 – 4", "miêu tả cụ thể (đối)"], ["Luận", "5 – 6", "bàn luận, mở rộng (đối)"], ["Kết", "7 – 8", "khép lại, tâm trạng"]], [70, 70, 170], "Bố cục bài thơ thất ngôn bát cú Đường luật"),
  [(r"Nhận diện thể thơ và bố cục", r"Đếm số câu, số chữ; xác định vần; chia bố cục; tìm các cặp câu đối.",
    [(r"Bài <i>Thu điếu</i> thuộc thể thơ nào? Chỉ ra vần và một cặp câu đối.", [
      r"Bài thơ có 8 câu, mỗi câu 7 chữ ⇒ thất ngôn bát cú Đường luật.",
      r"Vần “eo” gieo ở cuối các câu 1, 2, 4, 6, 8 (trong veo, tẻo teo, khẽ đưa vèo, vắng teo, đâu bèo).",
      r"Cặp đối ở hai câu thực: “sóng biếc” đối “lá vàng”; “theo làn hơi gợn tí” đối “trước gió khẽ đưa vèo”.",
      r"Vậy <i>Thu điếu</i> là thơ thất ngôn bát cú Đường luật, độc vận “eo”, có phép đối chỉnh ở câu thực."])]),
   (r"Phân tích tình cảm, cảm xúc của tác giả", r"Tìm hình ảnh thiên nhiên → nhận xét đặc điểm không gian, âm thanh, màu sắc → suy ra tâm trạng (“tả cảnh ngụ tình”).",
    [(r"Cảnh vật trong <i>Thu điếu</i> gợi tâm trạng gì của nhà thơ?", [
      r"Cảnh: ao thu lạnh, nước trong; thuyền câu nhỏ; sóng gợn rất khẽ; lá vàng đưa “vèo”; ngõ trúc vắng teo.",
      r"Không gian tĩnh lặng, thu nhỏ; chuyển động rất nhẹ ⇒ lấy động tả tĩnh.",
      r"Hai câu kết: tựa gối ôm cần lâu mà cá không đớp ⇒ người câu không chủ ý câu cá, đang chìm trong suy tư.",
      r"Vậy cảnh thu đẹp nhưng vắng lặng thể hiện tình yêu thiên nhiên và tâm sự buồn, cô đơn của nhà thơ trước thời cuộc."])]),
  ]),
 U(r"Từ tượng hình, từ tượng thanh. Đảo ngữ, câu hỏi tu từ", [
   r"<b>Từ tượng hình</b> gợi tả hình ảnh, dáng vẻ, trạng thái (lom khom, lác đác, gập ghềnh, lênh khênh). <b>Từ tượng thanh</b> mô phỏng âm thanh (róc rách, ào ào, tích tắc). Cả hai giúp miêu tả cụ thể, sinh động, giàu sức gợi.",
   r"<b>Đảo ngữ</b>: thay đổi trật tự thông thường của các thành phần câu (thường đưa vị ngữ lên trước chủ ngữ) để nhấn mạnh đặc điểm, hành động, tạo nhịp điệu. Ví dụ: “Lom khom dưới núi, tiều vài chú” (Bà Huyện Thanh Quan) — nhấn dáng vẻ nhỏ bé, vất vả.",
   r"<b>Câu hỏi tu từ</b>: câu có hình thức câu hỏi nhưng không nhằm hỏi, mà để khẳng định, phủ định, bộc lộ cảm xúc. Ví dụ: “Ai làm cho bể kia đầy / Cho ao kia cạn, cho gầy cò con?” (ca dao) — bộc lộ nỗi xót thương.",
  ], tb([["Phương tiện", "Tác dụng", "Ví dụ"], ["Từ tượng hình", "gợi hình dáng", "lom khom, lác đác"], ["Từ tượng thanh", "mô phỏng âm thanh", "róc rách, ào ào"], ["Đảo ngữ", "nhấn mạnh", "Lác đác bên sông…"], ["Câu hỏi tu từ", "bộc lộ cảm xúc", "Ai làm cho…?"]], [105, 115, 120], "Từ ngữ và biện pháp tu từ giàu sức gợi"),
  [(r"Chỉ ra và nêu tác dụng của đảo ngữ", r"Xác định trật tự bình thường (CN – VN) → chỉ ra phần bị đảo → nêu điều được nhấn mạnh và hiệu quả biểu cảm.",
    [(r"Chỉ ra đảo ngữ và tác dụng trong câu: “Lác đác bên sông, chợ mấy nhà.”", [
      r"Trật tự thông thường: “Chợ mấy nhà lác đác bên sông.”",
      r"Từ tượng hình “lác đác” (vị ngữ) được đưa lên đầu câu ⇒ đảo ngữ.",
      r"Tác dụng: nhấn mạnh sự thưa thớt, vắng vẻ của cảnh chợ; gợi nỗi buồn, cô quạnh của người lữ khách.",
      r"Vậy biện pháp đảo ngữ kết hợp từ tượng hình làm nổi bật cảnh hoang vắng và tâm trạng buồn của chủ thể trữ tình."])]),
  ]),
 U(r"Viết: làm thơ và phân tích một bài thơ Đường luật", [
   r"Tập làm thơ tứ tuyệt hoặc thất ngôn bát cú: chọn đề tài gần gũi (cảnh quê, mùa, tình cảm); đảm bảo số câu, số chữ; gieo vần bằng ở cuối các câu quy định; chú ý luật bằng – trắc ở chữ thứ 2, 4, 6; với bát cú cần đối ở câu 3–4, 5–6.",
   r"<b>Đoạn văn phân tích một bài thơ</b>: câu mở đoạn nêu tên bài, tác giả, nhận định chung; các câu phát triển phân tích nội dung (cảnh, tình) và nghệ thuật (thể thơ, vần, đối, từ ngữ, biện pháp tu từ) kèm dẫn chứng; câu kết đoạn khẳng định giá trị.",
   r"Lưu ý: luôn gắn nghệ thuật với tác dụng thể hiện nội dung, tránh tách rời; trích dẫn chính xác, ngắn gọn.",
  ], bx([("Mở đoạn", "nhận định"), ("Phát triển", "phân tích"), ("Kết đoạn", "đánh giá")], "Cấu trúc đoạn văn phân tích bài thơ"),
  [(r"Viết đoạn văn phân tích bài thơ", r"Chọn một luận điểm → dẫn câu thơ → phân tích từ ngữ, hình ảnh, biện pháp → nêu tác dụng → khái quát.",
    [(r"Lập ý cho đoạn văn phân tích bức tranh chiều quê trong <i>Thiên Trường vãn vọng</i>.", [
      r"Câu mở: <i>Thiên Trường vãn vọng</i> của Trần Nhân Tông vẽ nên bức tranh chiều quê bình yên, thơ mộng.",
      r"Phân tích: khói chiều lẫn sương mờ, cảnh vật nửa thực nửa hư; mục đồng thổi sáo dắt trâu về; cò trắng từng đôi sà xuống đồng ⇒ cảnh có người, có vật, hài hoà.",
      r"Nghệ thuật: thể tứ tuyệt hàm súc, bút pháp chấm phá, lấy động tả tĩnh.",
      r"Câu kết: bài thơ cho thấy tâm hồn gắn bó với quê hương, cuộc sống bình dị của vị vua anh minh.",
      r"Vậy đoạn văn cần kết hợp phân tích hình ảnh với nghệ thuật và khái quát tình cảm của tác giả."])]),
  ]),
 ]),
CH(r"Bài 3. Lời sông núi", [
  r"Đọc: <b>văn bản nghị luận</b> (trung đại và hiện đại): <i>Hịch tướng sĩ</i> (Trần Quốc Tuấn), <i>Tinh thần yêu nước của nhân dân ta</i> (Hồ Chí Minh), <i>Chiếu dời đô</i> (Lý Công Uẩn).",
  r"Tiếng Việt: <b>đoạn văn diễn dịch, quy nạp, song song, phối hợp</b>.",
  r"Viết: <b>văn bản nghị luận về một vấn đề của đời sống</b> (con người trong mối quan hệ với cộng đồng, đất nước). Nói và nghe: trình bày ý kiến về một vấn đề xã hội.",
 ], [
 U(r"Văn bản nghị luận: luận đề, luận điểm, lí lẽ, bằng chứng", [
   r"<b>Luận đề</b> là vấn đề chính được bàn luận; <b>luận điểm</b> là các ý kiến triển khai luận đề; <b>lí lẽ</b> là những lập luận giải thích, chứng minh; <b>bằng chứng</b> là sự việc, số liệu, dẫn chứng xác thực. Cần phân biệt <b>lí lẽ, bằng chứng khách quan</b> (có thể kiểm chứng) và <b>ý kiến chủ quan</b> của người viết.",
   r"<i>Hịch tướng sĩ</i> (1284–1285): thể hịch — văn nghị luận thời xưa, dùng để kêu gọi, cổ vũ, thường viết bằng văn biền ngẫu. Lập luận: nêu gương trung thần nghĩa sĩ → tố cáo tội ác giặc, bộc lộ nỗi lòng (“ta thường tới bữa quên ăn…”) → phê phán lối sống hưởng lạc của tướng sĩ → chỉ ra hai con đường, kêu gọi học binh thư.",
   r"<i>Chiếu dời đô</i> (1010): thể chiếu — văn bản vua ban mệnh lệnh. Lí lẽ: dẫn việc các triều đại Trung Hoa dời đô để mưu nghiệp lớn; phê phán hai triều Đinh, Lê đóng đô ở Hoa Lư; khẳng định thành Đại La ở trung tâm, đất rộng bằng phẳng, thuận lợi mọi mặt.",
   r"<i>Tinh thần yêu nước của nhân dân ta</i> (1951): luận điểm “Dân ta có một lòng nồng nàn yêu nước. Đó là truyền thống quý báu của ta”; bằng chứng từ lịch sử (Bà Trưng, Bà Triệu, Trần Hưng Đạo, Lê Lợi, Quang Trung) và hiện tại kháng chiến; kết luận: phải làm cho tinh thần yêu nước được thực hành vào công việc kháng chiến.",
  ], S(360, 130, R(120, 8, 120, 28, "s f1", 8), T(180, 27, "Luận đề", "t b"), *[L(180, 36, x, 54, "s") for x in (70, 180, 290)],
       *[R(x - 50, 54, 100, 26, "s f2", 6) + T(x, 72, "Luận điểm", "t sm") for x in (70, 180, 290)],
       *[L(x, 80, x - 22, 98, "s thin") + L(x, 80, x + 22, 98, "s thin") + T(x - 25, 112, "lí lẽ", "t sm") + T(x + 25, 112, "b.chứng", "t sm") for x in (70, 180, 290)], cap="Hệ thống lập luận của văn bản nghị luận"),
  [(r"Xác định luận điểm, lí lẽ, bằng chứng", r"Đọc từng phần, tìm câu nêu ý khái quát (luận điểm) → tìm câu giải thích (lí lẽ) → tìm dẫn chứng cụ thể (bằng chứng).",
    [(r"Trong <i>Chiếu dời đô</i>, lí do nào khiến Lý Công Uẩn chọn thành Đại La làm kinh đô?", [
      r"Về vị trí: ở trung tâm trời đất, thế “rồng cuộn hổ ngồi”, đúng ngôi nam bắc đông tây, tiện hướng nhìn sông dựa núi.",
      r"Về địa hình: đất rộng mà bằng, cao mà thoáng, dân cư khỏi chịu cảnh ngập lụt.",
      r"Về kinh tế – văn hoá: muôn vật phong phú tốt tươi, là nơi hội tụ trọng yếu.",
      r"Vậy Đại La được chọn vì thuận lợi về vị trí, địa thế, đời sống, xứng đáng là kinh đô bậc nhất của đế vương muôn đời."])]),
   (r"Phân tích nghệ thuật lập luận", r"Chỉ ra trình tự lập luận, cách kết hợp lí lẽ với tình cảm, các biện pháp (so sánh, liệt kê, câu hỏi tu từ, đối) và hiệu quả thuyết phục.",
    [(r"Vì sao <i>Hịch tướng sĩ</i> có sức thuyết phục mạnh mẽ?", [
      r"Lập luận chặt chẽ: từ gương xưa đến thực tại, từ tội ác giặc đến trách nhiệm tướng sĩ.",
      r"Kết hợp lí và tình: lời bộc bạch đau đớn, căm uất của chủ tướng khiến tướng sĩ xúc động.",
      r"Giọng điệu linh hoạt: khi thiết tha, khi nghiêm khắc phê phán; dùng phép liệt kê, đối, so sánh.",
      r"Vậy bài hịch thuyết phục nhờ lập luận chặt chẽ, lí lẽ sắc bén và tình cảm yêu nước nồng nàn của Trần Quốc Tuấn."])]),
  ]),
 U(r"Đoạn văn diễn dịch, quy nạp, song song, phối hợp", [
   r"<b>Diễn dịch</b>: câu chủ đề đứng đầu đoạn, các câu sau triển khai, cụ thể hoá. <b>Quy nạp</b>: các câu đầu nêu ý cụ thể, câu chủ đề khái quát ở cuối đoạn.",
   r"<b>Song song</b>: không có câu chủ đề; các câu ngang hàng, cùng bổ sung cho một ý chung. <b>Phối hợp</b>: câu chủ đề ở đầu đoạn và được nhắc lại, khẳng định ở cuối đoạn.",
   r"Cách nhận biết: tìm câu mang ý khái quát nhất (câu chủ đề) và vị trí của nó; nếu không có thì xét quan hệ giữa các câu.",
  ], tb([["Kiểu đoạn", "Vị trí câu chủ đề"], ["Diễn dịch", "đầu đoạn"], ["Quy nạp", "cuối đoạn"], ["Song song", "không có"], ["Phối hợp", "đầu và cuối đoạn"]], [130, 170], "Bốn kiểu đoạn văn theo vị trí câu chủ đề"),
  [(r"Xác định kiểu đoạn văn", r"Tìm câu chủ đề → xác định vị trí → kết luận kiểu đoạn.",
    [(r"Đoạn văn: “Đọc sách giúp ta mở rộng hiểu biết. Sách đưa ta đến những vùng đất xa xôi. Sách cho ta gặp những con người ở nhiều thời đại. Sách còn bồi đắp tâm hồn ta.” thuộc kiểu nào?", [
      r"Câu đầu “Đọc sách giúp ta mở rộng hiểu biết” nêu ý khái quát ⇒ câu chủ đề.",
      r"Các câu sau nêu biểu hiện cụ thể, làm rõ câu đầu; cuối đoạn không nhắc lại ý khái quát.",
      r"Vậy đây là đoạn văn diễn dịch."])]),
  ]),
 U(r"Viết: nghị luận về một vấn đề đời sống (con người với cộng đồng, đất nước)", [
   r"Yêu cầu: nêu rõ vấn đề; thể hiện ý kiến (tán thành/phản đối) rõ ràng; dùng lí lẽ thuyết phục, bằng chứng tin cậy; xem xét ý kiến trái chiều; đề xuất giải pháp, bài học.",
   r"Bố cục: <b>Mở bài</b> giới thiệu vấn đề, nêu ý kiến; <b>Thân bài</b> giải thích – các luận điểm (lí lẽ + bằng chứng) – phản bác ý kiến khác – giải pháp; <b>Kết bài</b> khẳng định ý kiến, liên hệ bản thân.",
   r"Các vấn đề thường gặp: trách nhiệm của tuổi trẻ với đất nước, tinh thần tình nguyện, giữ gìn bản sắc văn hoá, bảo vệ môi trường quê hương.",
  ], bx([("Mở bài", "nêu vấn đề"), ("Thân bài", "lí lẽ + b.chứng"), ("Kết bài", "khẳng định")], "Bố cục bài văn nghị luận về vấn đề đời sống"),
  [(r"Lập dàn ý bài nghị luận xã hội", r"Giải thích vấn đề → vì sao (ý nghĩa, vai trò) → biểu hiện → phê phán mặt trái → giải pháp và liên hệ.",
    [(r"Lập dàn ý: Trách nhiệm của học sinh đối với đất nước hôm nay.", [
      r"#Mở bài",
      r"Dẫn từ truyền thống yêu nước; nêu ý kiến: mỗi học sinh cần ý thức trách nhiệm với đất nước ngay từ việc nhỏ.",
      r"#Thân bài",
      r"Giải thích: trách nhiệm là bổn phận góp phần xây dựng, bảo vệ đất nước phù hợp lứa tuổi.",
      r"Vì sao: học sinh là chủ nhân tương lai; sức mạnh đất nước bắt nguồn từ ý thức mỗi người.",
      r"Biểu hiện: học tập tốt, rèn luyện đạo đức, giữ gìn văn hoá, bảo vệ môi trường, tham gia tình nguyện; bằng chứng: các phong trào thanh niên tình nguyện, mùa hè xanh.",
      r"Phản bác: một bộ phận thờ ơ, cho rằng việc nước là của người lớn — quan niệm sai.",
      r"#Kết bài",
      r"Khẳng định lại ý kiến; nêu hành động cụ thể của bản thân.",
      r"Vậy dàn ý cần có ý kiến rõ ràng, luận điểm mạch lạc, bằng chứng xác thực và liên hệ bản thân."])]),
  ]),
 ]),
CH(r"Bài 4. Tiếng cười trào phúng trong thơ", [
  r"Đọc: <b>thơ trào phúng</b>; ví dụ <i>Lễ xướng danh khoa Đinh Dậu</i> (Trần Tế Xương), <i>Lai Tân</i> (Hồ Chí Minh), <i>Vịnh cây vông</i> (Nguyễn Công Trứ); văn bản nghị luận về giọng điệu tiếng cười trong thơ trào phúng.",
  r"Tiếng Việt: <b>sắc thái nghĩa của từ ngữ</b> và <b>lựa chọn từ ngữ phù hợp</b>.",
  r"Viết: <b>bài văn nghị luận về một vấn đề của đời sống</b> (phê phán thói xấu); nói và nghe: trình bày ý kiến về một vấn đề xã hội.",
 ], [
 U(r"Thơ trào phúng: đối tượng, thủ pháp, giọng điệu", [
   r"<b>Thơ trào phúng</b> dùng tiếng cười để phê phán, châm biếm những thói hư tật xấu, cái lố bịch, giả dối trong xã hội. Hai cấp độ: <b>hài hước</b> (cười vui, nhẹ nhàng) và <b>châm biếm, đả kích</b> (sâu cay, phê phán mạnh).",
   r"<b>Thủ pháp</b>: phóng đại, đối lập, tương phản, chơi chữ, nói mỉa, dùng từ ngữ thông tục; nhân vật/đối tượng được khắc hoạ với nét kệch cỡm, mâu thuẫn giữa vẻ ngoài và bản chất.",
   r"<i>Lễ xướng danh khoa Đinh Dậu</i> (Tú Xương, 1897): cảnh trường thi Nam Định nhốn nháo, lôi thôi; quan sứ và bà đầm được rước long trọng, trong khi sĩ tử “lôi thôi”, quan trường “ậm ọe” ⇒ phê phán chế độ thi cử suy đồi, nỗi nhục mất nước.",
   r"<i>Lai Tân</i> (Hồ Chí Minh, trong <i>Nhật kí trong tù</i>): ba câu đầu kể việc ban trưởng nhà giam đánh bạc, cảnh trưởng ăn tiền phạm nhân, huyện trưởng hút thuốc phiện; câu cuối “Lai Tân y cựu thái bình thiên” (vẫn thái bình như cũ) ⇒ châm biếm sâu cay bộ máy quan lại thối nát.",
  ], tr("Thơ trào phúng", [("Đối tượng", "thói xấu, cái lố"), ("Thủ pháp", "đối lập, phóng đại"), ("Giọng điệu", "hài hước, mỉa mai")], "Đặc điểm của thơ trào phúng", w=112),
  [(r"Phân tích tiếng cười trào phúng", r"Xác định đối tượng bị cười → chỉ ra mâu thuẫn trào phúng (bề ngoài/bản chất) → thủ pháp tạo tiếng cười → ý nghĩa phê phán.",
    [(r"Phân tích tiếng cười trong câu kết bài <i>Lai Tân</i>.", [
      r"Ba câu đầu kể sự thật: quan lại đánh bạc, ăn hối lộ, hút thuốc phiện — những kẻ giữ pháp luật lại vi phạm pháp luật.",
      r"Câu kết nhận xét “vẫn thái bình như cũ” — lời khen bề ngoài trái ngược với bản chất thối nát.",
      r"Thủ pháp: đối lập, giọng điệu thản nhiên, mỉa mai kín đáo.",
      r"Vậy câu kết tạo tiếng cười châm biếm sâu cay, vạch trần bản chất mục nát của chế độ Tưởng Giới Thạch."])]),
  ]),
 U(r"Sắc thái nghĩa của từ ngữ và lựa chọn từ ngữ", [
   r"<b>Sắc thái nghĩa</b> là phần nghĩa bổ sung cho nghĩa cơ bản, thể hiện thái độ, cảm xúc, đánh giá: trang trọng – thông thường (phu nhân / vợ), tích cực – tiêu cực (hi sinh / chết; ngoan cường / ngoan cố), mạnh – nhẹ (nhìn / nhòm / ngó).",
   r"<b>Từ đồng nghĩa không hoàn toàn</b> thường khác nhau về sắc thái; phải chọn từ phù hợp ngữ cảnh, đối tượng, mục đích giao tiếp.",
   r"Trong thơ trào phúng, tác giả cố ý dùng từ có sắc thái mỉa mai, thông tục (“ậm ọe”, “lôi thôi”) để hạ thấp đối tượng.",
  ], tb([["Từ", "Sắc thái"], ["hi sinh", "trang trọng, kính trọng"], ["chết", "trung tính"], ["toi mạng", "khinh bỉ"], ["qua đời", "nhẹ nhàng, lịch sự"]], [100, 180], "Cùng nghĩa cơ bản nhưng khác sắc thái"),
  [(r"So sánh sắc thái và chọn từ", r"Tìm nghĩa chung → chỉ ra điểm khác (thái độ, mức độ, phong cách) → đặt vào ngữ cảnh để chọn.",
    [(r"Chọn từ thích hợp: “Các chiến sĩ đã anh dũng … để bảo vệ Tổ quốc.” (chết / hi sinh / toi mạng)", [
      r"Ba từ cùng chỉ việc mất đi sự sống.",
      r"“Hi sinh” mang sắc thái trang trọng, ngợi ca — phù hợp khi nói về chiến sĩ; “chết” trung tính; “toi mạng” khinh bỉ.",
      r"Vậy chọn từ “hi sinh”."])]),
  ]),
 U(r"Viết: nghị luận về một vấn đề đời sống (một thói xấu)", [
   r"Yêu cầu: nêu được thói xấu cần phê phán; giải thích, chỉ ra biểu hiện, nguyên nhân, tác hại; có lí lẽ, bằng chứng; đề xuất cách khắc phục; giọng văn khách quan, không xúc phạm cá nhân.",
   r"Bố cục: <b>Mở bài</b> giới thiệu thói xấu và thái độ phê phán; <b>Thân bài</b> giải thích – biểu hiện – nguyên nhân – tác hại – phản bác cách nghĩ bao biện – giải pháp; <b>Kết bài</b> khẳng định, lời khuyên.",
   r"Thói xấu thường gặp: lười biếng, dối trá, khoe khoang, sống ảo, vô cảm, đua đòi, ỷ lại.",
  ], bx([("Biểu hiện", "nhận diện"), ("Nguyên nhân", "vì sao"), ("Tác hại", "hậu quả")], "Ba ý trọng tâm khi phê phán một thói xấu", w=104),
  [(r"Lập dàn ý bài văn phê phán thói xấu", r"Trả lời: thói xấu là gì? Biểu hiện? Vì sao? Tác hại? Cần làm gì?",
    [(r"Lập dàn ý: Phê phán thói khoe khoang trên mạng xã hội.", [
      r"#Mở bài",
      r"Mạng xã hội phổ biến kéo theo thói khoe khoang; nêu thái độ: cần phê phán và tránh xa.",
      r"#Thân bài",
      r"Giải thích: khoe khoang là phô trương quá mức của cải, thành tích, đời tư để được chú ý, ngưỡng mộ.",
      r"Biểu hiện: đăng ảnh hàng hiệu, “sống ảo”, phóng đại thành tích, so bì lượt thích.",
      r"Nguyên nhân: tâm lí muốn được công nhận, thiếu tự tin, ảnh hưởng trào lưu.",
      r"Tác hại: lãng phí thời gian, tiền bạc; gây áp lực, ghen tị; dễ bị lừa đảo, lộ thông tin cá nhân.",
      r"Giải pháp: sống chân thật, khiêm tốn; dùng mạng xã hội có chừng mực; bảo vệ thông tin riêng.",
      r"#Kết bài",
      r"Khẳng định khiêm tốn là đức tính quý; liên hệ bản thân.",
      r"Vậy dàn ý cần chỉ rõ biểu hiện, nguyên nhân, tác hại và giải pháp của thói xấu."])]),
  ]),
 ]),
CH(r"Bài 5. Những câu chuyện hài", [
  r"Đọc: <b>hài kịch</b> và <b>truyện cười</b>; ví dụ <i>Trưởng giả học làm sang</i> (Mô-li-e), chùm truyện cười dân gian Việt Nam.",
  r"Tiếng Việt: <b>nghĩa tường minh và nghĩa hàm ẩn</b>.",
  r"Viết: <b>bài văn nghị luận về một vấn đề của đời sống</b> (một thói xấu được phê phán qua hài kịch, truyện cười). Nói và nghe: trình bày ý kiến về một vấn đề.",
 ], [
 U(r"Hài kịch và truyện cười", [
   r"<b>Hài kịch</b> là thể loại kịch dùng tiếng cười để chế giễu thói xấu, cái lố bịch. Đặc điểm: <b>xung đột</b> giữa cái xấu và cái tốt, giữa ảo tưởng và thực tế; <b>nhân vật</b> mang thói xấu được phóng đại; <b>hành động, lời thoại</b> gây cười; kết thúc thường có hậu, cái xấu bị lật tẩy.",
   r"<b>Thủ pháp trào phúng</b>: cường điệu, tạo tình huống trớ trêu, ngôn ngữ nhân vật mâu thuẫn với địa vị, nhại.",
   r"<i>Trưởng giả học làm sang</i> (Mô-li-e, Pháp, thế kỉ XVII): ông Giuốc-đanh giàu có, muốn học đòi làm quý tộc, bị bác phó may lợi dụng: may áo hoa ngược mà vẫn khen là mốt quý tộc, được gọi “cụ lớn, đức ông” liền thưởng tiền ⇒ chế giễu sự ngu dốt, học đòi, háo danh.",
   r"<b>Truyện cười dân gian</b>: ngắn gọn, tình huống bất ngờ, kết thúc bằng chi tiết “gây cười” bộc lộ thói xấu (khoe của, tham lam, sĩ diện, dốt nát…). Ví dụ: <i>Lợn cưới áo mới</i> — hai anh khoe của gặp nhau.",
  ], tr("Hài kịch", [("Xung đột", "cái xấu – thực tế"), ("Nhân vật", "thói xấu phóng đại"), ("Tiếng cười", "phê phán")], "Đặc điểm của hài kịch", w=114),
  [(r"Phân tích nhân vật hài kịch", r"Xác định thói xấu → chỉ ra lời nói, hành động gây cười → phân tích mâu thuẫn trào phúng → nêu ý nghĩa phê phán.",
    [(r"Ông Giuốc-đanh trong cảnh thử áo đáng cười ở điểm nào?", [
      r"Áo may hoa ngược, bác phó may chỉ nói “quý tộc đều mặc như thế” là ông tin ngay ⇒ ngu dốt, cả tin.",
      r"Được thợ phụ gọi “ông lớn”, “cụ lớn”, “đức ông”, ông liên tục thưởng tiền ⇒ háo danh, thích được tâng bốc.",
      r"Mâu thuẫn: muốn tỏ ra sang trọng nhưng hành động lại lố bịch.",
      r"Vậy Giuốc-đanh là nhân vật hài kịch điển hình cho thói học đòi, háo danh của tầng lớp trưởng giả."])]),
  ]),
 U(r"Nghĩa tường minh và nghĩa hàm ẩn", [
   r"<b>Nghĩa tường minh</b> là phần thông tin được diễn đạt trực tiếp bằng từ ngữ trong câu. <b>Nghĩa hàm ẩn</b> là phần thông tin không nói trực tiếp, người nghe phải suy ra từ ngữ cảnh.",
   r"Ví dụ: “Trời tối rồi đấy.” — tường minh: thông báo trời đã tối; hàm ẩn (tuỳ ngữ cảnh): nhắc con về nhà, nhắc bật đèn…",
   r"Người nói dùng hàm ẩn để tế nhị, lịch sự, tránh nói thẳng, hoặc tạo hài hước, châm biếm. Người nghe cần dựa vào hoàn cảnh, quan hệ, giọng điệu để hiểu đúng. Truyện cười thường gây cười nhờ nghĩa hàm ẩn.",
  ], S(360, 110, R(20, 30, 130, 50, "s f1", 8), T(85, 52, "Câu nói", "t b"), T(85, 70, "“Trời tối rồi.”", "t sm"),
       Ar(150, 45, 205, 30), Ar(150, 65, 205, 82), R(205, 12, 140, 36, "s", 8), T(275, 28, "Tường minh", "t b"), T(275, 42, "trời đã tối", "t sm"),
       R(205, 64, 140, 36, "s f2", 8), T(275, 80, "Hàm ẩn", "t b"), T(275, 94, "về nhà đi con", "t sm"), cap="Một câu nói có thể mang hai lớp nghĩa"),
  [(r"Xác định nghĩa hàm ẩn", r"Nêu nghĩa tường minh → đặt vào ngữ cảnh (ai nói, nói với ai, lúc nào) → suy ra ý muốn thật sự.",
    [(r"Trong truyện <i>Lợn cưới áo mới</i>, anh kia trả lời: “Từ lúc tôi mặc cái áo mới này, tôi chẳng thấy con lợn nào chạy qua đây cả!” Câu nói có nghĩa hàm ẩn gì?", [
      r"Nghĩa tường minh: không thấy con lợn nào chạy qua.",
      r"Phần thừa “từ lúc tôi mặc cái áo mới này” không cần cho câu trả lời.",
      r"Hàm ẩn: anh ta muốn khoe chiếc áo mới của mình.",
      r"Vậy câu nói hàm ẩn ý khoe khoang, tạo tiếng cười chế giễu thói khoe của."])]),
  ]),
 U(r"Viết: phân tích, bàn luận qua tác phẩm hài (thói háo danh, học đòi)", [
   r"Từ tác phẩm hài, người viết có thể triển khai bài nghị luận về thói xấu được phản ánh (háo danh, học đòi, sĩ diện, khoe khoang).",
   r"Cách làm: dẫn từ nhân vật trong tác phẩm làm bằng chứng mở đầu → mở rộng sang đời sống hiện nay → phân tích biểu hiện, tác hại → đề xuất cách sửa.",
   r"Lưu ý: kết hợp bằng chứng văn học và bằng chứng thực tế; tránh kể lại tác phẩm quá dài.",
  ], bx([("Từ tác phẩm", "nhân vật"), ("Đến đời sống", "biểu hiện"), ("Bài học", "giải pháp")], "Hướng triển khai từ tác phẩm hài đến đời sống", w=108),
  [(r"Viết đoạn mở bài và luận điểm", r"Dẫn dắt từ tác phẩm → nêu vấn đề → nêu ý kiến; mỗi luận điểm gồm câu chủ đề, lí lẽ, bằng chứng.",
    [(r"Viết ý cho bài: “Bàn về thói háo danh qua nhân vật ông Giuốc-đanh”.", [
      r"Mở bài: Mô-li-e đã khiến khán giả bật cười với ông Giuốc-đanh; tiếng cười ấy nhắc ta về thói háo danh vẫn tồn tại ngày nay.",
      r"Luận điểm 1: háo danh là ham danh tiếng hão, muốn người khác tôn vinh dù không có thực chất.",
      r"Luận điểm 2: biểu hiện ngày nay: mua bằng cấp, chạy danh hiệu, khoe thành tích ảo.",
      r"Luận điểm 3: tác hại: dễ bị lợi dụng như Giuốc-đanh, mất lòng tin, kìm hãm sự phát triển thật sự.",
      r"Vậy bài viết dùng nhân vật văn học làm bằng chứng để phê phán thói háo danh và khuyên sống thực chất."])]),
  ]),
 ]),
# ===================== TẬP HAI =====================
CH(r"Bài 6. Chân dung cuộc sống", [
  r"Đọc: <b>truyện</b> (truyện ngắn hiện đại Việt Nam và nước ngoài) — chủ đề, thông điệp, nhân vật, ngôi kể, điểm nhìn; ví dụ <i>Mắt sói</i> (Đa-ni-en Pen-nắc), <i>Lặng lẽ Sa Pa</i> (Nguyễn Thành Long), <i>Chiếc lá cuối cùng</i> (O. Hen-ri).",
  r"Tiếng Việt: <b>trợ từ, thán từ</b>.",
  r"Viết: <b>bài văn phân tích một tác phẩm văn học</b> (truyện). Nói và nghe: giới thiệu một cuốn sách (truyện).",
 ], [
 U(r"Truyện: chủ đề, thông điệp, điểm nhìn", [
   r"<b>Chủ đề</b> là vấn đề trung tâm tác phẩm đặt ra; <b>thông điệp</b> là tư tưởng, bài học tác giả muốn gửi gắm. Một truyện có thể có nhiều thông điệp tuỳ góc nhìn người đọc.",
   r"<b>Ngôi kể</b> (thứ nhất/thứ ba) và <b>điểm nhìn</b> (đứng ở vị trí nào để quan sát, kể) chi phối cách câu chuyện hiện ra. Thay đổi điểm nhìn giúp nhân vật được soi chiếu nhiều chiều.",
   r"<i>Lặng lẽ Sa Pa</i>: qua cái nhìn của ông họa sĩ và cô kĩ sư, hiện lên anh thanh niên làm công tác khí tượng một mình trên đỉnh Yên Sơn cao 2600 m — yêu nghề, chu đáo, khiêm tốn ⇒ ca ngợi những con người lặng lẽ cống hiến.",
   r"<i>Chiếc lá cuối cùng</i>: cụ Bơ-mơn vẽ chiếc lá thường xuân trên tường trong đêm mưa tuyết để cứu Giôn-xi khỏi ý nghĩ sẽ chết khi chiếc lá cuối cùng rụng; cụ bị sưng phổi và qua đời ⇒ “kiệt tác” của tình thương và đức hi sinh; kết thúc bất ngờ (đảo ngược tình huống).",
  ], tr("Đọc hiểu truyện", [("Chủ đề", "vấn đề chính"), ("Điểm nhìn", "ai quan sát"), ("Thông điệp", "điều gửi gắm")], "Ba điểm then chốt khi đọc truyện lớp 8"),
  [(r"Xác định chủ đề, thông điệp", r"Tóm tắt truyện → xác định vấn đề nổi bật → rút ra thông điệp gắn với cuộc sống hôm nay.",
    [(r"Nêu chủ đề và thông điệp của <i>Chiếc lá cuối cùng</i>.", [
      r"Tóm tắt: Giôn-xi ốm nặng, tin mình sẽ chết khi chiếc lá cuối cùng rụng; cụ Bơ-mơn âm thầm vẽ chiếc lá trong đêm, Giôn-xi hồi sinh, còn cụ qua đời.",
      r"Chủ đề: tình yêu thương, sự hi sinh cao cả giữa những người nghèo khổ.",
      r"Thông điệp: tình thương có thể đem lại sự sống; nghệ thuật chân chính vì con người; không được buông xuôi hi vọng.",
      r"Vậy truyện ca ngợi tình người và đức hi sinh, nhắn nhủ con người phải biết hi vọng và yêu thương."])]),
   (r"Phân tích tác dụng của điểm nhìn", r"Xác định ai kể, nhìn từ đâu → điều gì được thấy/không được thấy → hiệu quả với nhân vật và chủ đề.",
    [(r"Vì sao trong <i>Lặng lẽ Sa Pa</i> nhân vật anh thanh niên được nhìn qua nhân vật khác?", [
      r"Truyện kể ngôi thứ ba, điểm nhìn chủ yếu đặt vào ông hoạ sĩ (và cô kĩ sư).",
      r"Anh thanh niên hiện lên khách quan qua cảm nhận ngưỡng mộ của người khác; anh lại khiêm tốn, không tự kể công.",
      r"Hiệu quả: chân dung đẹp mà chân thực, làm nổi bật chủ đề người lao động thầm lặng.",
      r"Vậy điểm nhìn từ nhân vật khác giúp khắc hoạ anh thanh niên khách quan, sâu sắc và giàu sức thuyết phục."])]),
  ]),
 U(r"Trợ từ, thán từ", [
   r"<b>Trợ từ</b> là từ đi kèm một từ ngữ trong câu để nhấn mạnh hoặc biểu thị thái độ đánh giá sự vật, sự việc. Ví dụ: <i>những, cái, chính, ngay, đích, có</i> (“Nó ăn <b>những</b> hai bát cơm” — nhấn mạnh nhiều).",
   r"<b>Thán từ</b> là từ dùng để bộc lộ cảm xúc (<i>ôi, than ôi, chao ôi, ái, ồ</i>) hoặc để gọi đáp (<i>này, ơi, vâng, dạ</i>). Thán từ có thể tách thành câu đặc biệt hoặc làm thành phần biệt lập cảm thán.",
   r"Phân biệt: “<b>những</b>” là trợ từ khi nhấn mạnh (“những ba quyển”), là lượng từ khi chỉ số nhiều (“những quyển sách”).",
  ], tb([["Loại", "Chức năng", "Ví dụ"], ["Trợ từ", "nhấn mạnh, đánh giá", "những, chính, ngay"], ["Thán từ cảm xúc", "bộc lộ cảm xúc", "ôi, chao ôi"], ["Thán từ gọi đáp", "gọi, đáp", "này, vâng, dạ"]], [110, 120, 110], "Trợ từ và thán từ"),
  [(r"Nhận diện trợ từ, thán từ", r"Bỏ từ đó đi: nghĩa sự việc không đổi nhưng mất sắc thái nhấn mạnh ⇒ trợ từ; từ đứng riêng bộc lộ cảm xúc/gọi đáp ⇒ thán từ.",
    [(r"Chỉ ra trợ từ, thán từ: “Chao ôi! Chính em đã vẽ bức tranh ấy ư?”", [
      r"“Chao ôi”: bộc lộ cảm xúc ngạc nhiên ⇒ thán từ.",
      r"“Chính”: nhấn mạnh chủ thể “em” ⇒ trợ từ.",
      r"“Ư” ở cuối câu: tạo câu hỏi, biểu thị sự ngạc nhiên — đây là tình thái từ, không phải trợ từ nhấn mạnh.",
      r"Vậy câu có thán từ “chao ôi” và trợ từ “chính”."])]),
  ]),
 U(r"Viết: phân tích một tác phẩm văn học (truyện)", [
   r"Yêu cầu: giới thiệu tác giả, tác phẩm; nêu chủ đề; phân tích những nét đặc sắc về nội dung và nghệ thuật (cốt truyện, nhân vật, điểm nhìn, chi tiết, ngôn ngữ) bằng dẫn chứng; đánh giá giá trị.",
   r"Bố cục: <b>Mở bài</b> giới thiệu tác giả, tác phẩm, nêu khái quát giá trị; <b>Thân bài</b> tóm tắt ngắn → phân tích chủ đề qua nhân vật, chi tiết → phân tích nghệ thuật; <b>Kết bài</b> khẳng định giá trị, tác động tới bản thân.",
   r"Nói và nghe: <b>giới thiệu về một cuốn sách</b> — tên sách, tác giả, nội dung chính, điểm hấp dẫn, lí do giới thiệu; dùng hình ảnh bìa, đoạn trích ngắn để tăng sức hấp dẫn.",
  ], bx([("Mở bài", "giới thiệu"), ("Thân bài", "nội dung, n.thuật"), ("Kết bài", "đánh giá")], "Bố cục bài văn phân tích tác phẩm truyện"),
  [(r"Lập dàn ý phân tích truyện", r"Tóm tắt → xác định 2–3 luận điểm về nội dung, 1 luận điểm về nghệ thuật → chọn dẫn chứng tiêu biểu.",
    [(r"Lập dàn ý phân tích truyện <i>Chiếc lá cuối cùng</i> (O. Hen-ri).", [
      r"#Mở bài",
      r"O. Hen-ri — nhà văn Mỹ nổi tiếng với truyện ngắn kết thúc bất ngờ; <i>Chiếc lá cuối cùng</i> là bài ca về tình yêu thương.",
      r"#Thân bài",
      r"Tóm tắt ngắn câu chuyện ở khu Grin-uých.",
      r"Luận điểm 1: Giôn-xi tuyệt vọng, gắn sự sống của mình với chiếc lá — hình ảnh con người yếu đuối trước bệnh tật, nghèo khó.",
      r"Luận điểm 2: Cụ Bơ-mơn — người hoạ sĩ nghèo, bề ngoài thô ráp nhưng giàu tình thương; vẽ chiếc lá trong đêm mưa tuyết, hi sinh vì người khác ⇒ kiệt tác của đời mình.",
      r"Luận điểm 3: Xiu — tình bạn chân thành, chăm sóc Giôn-xi.",
      r"Nghệ thuật: kết thúc đảo ngược bất ngờ; giấu chi tiết cụ Bơ-mơn vẽ lá đến cuối truyện; chi tiết chiếc lá giàu ý nghĩa biểu tượng.",
      r"#Kết bài",
      r"Khẳng định giá trị nhân đạo; bài học về hi vọng và yêu thương.",
      r"Vậy dàn ý phân tích cả nhân vật, chủ đề và nghệ thuật kết thúc bất ngờ của truyện."])]),
  ]),
 ]),
CH(r"Bài 7. Tin yêu và ước vọng", [
  r"Đọc: <b>thơ tự do</b>; ví dụ <i>Đồng chí</i> (Chính Hữu), <i>Lá đỏ</i> (Nguyễn Đình Thi); truyện <i>Những ngôi sao xa xôi</i> (Lê Minh Khuê).",
  r"Tiếng Việt: <b>các thành phần biệt lập</b> (tình thái, cảm thán, phụ chú, gọi – đáp).",
  r"Viết: <b>tập làm thơ tự do</b>; <b>viết đoạn văn ghi lại cảm nghĩ về một bài thơ tự do</b>. Nói và nghe: thảo luận về một vấn đề.",
 ], [
 U(r"Thơ tự do", [
   r"<b>Thơ tự do</b> không quy định số câu, số chữ trong mỗi dòng; vần, nhịp linh hoạt (có thể không có vần); số dòng trong khổ tuỳ ý. Tuy “tự do” về hình thức nhưng vẫn cần nhạc điệu, hình ảnh và cảm xúc đậm đặc.",
   r"Khi đọc thơ tự do cần chú ý: <b>chủ thể trữ tình</b>, mạch cảm xúc, hình ảnh, biện pháp tu từ, cách ngắt dòng, vắt dòng, điệp ngữ, nhịp điệu tạo nên giọng thơ.",
   r"<i>Đồng chí</i> (1948): tình đồng chí của người lính nông dân thời kháng chiến chống Pháp — bắt nguồn từ cảnh nghèo giống nhau, cùng chung lí tưởng, sẻ chia gian khổ; dòng thơ hai chữ “Đồng chí!” đứng riêng như một nốt nhấn; hình ảnh kết “đầu súng trăng treo” vừa thực vừa lãng mạn.",
   r"<i>Lá đỏ</i> (1974): cuộc gặp gỡ thoáng qua giữa người lính hành quân và cô gái thanh niên xung phong bên đường Trường Sơn; hình ảnh lá đỏ, đoàn quân “vẫn đi” thể hiện niềm tin chiến thắng.",
  ], tb([["Tiêu chí", "Thơ Đường luật", "Thơ tự do"], ["Số chữ/dòng", "cố định (7)", "không cố định"], ["Số dòng", "4 hoặc 8", "tuỳ ý"], ["Vần, luật", "chặt chẽ", "linh hoạt"], ["Đối", "bắt buộc (bát cú)", "không bắt buộc"]], [100, 120, 110], "So sánh thơ Đường luật và thơ tự do"),
  [(r"Phân tích tình cảm, cảm xúc trong thơ tự do", r"Xác định chủ thể trữ tình → theo dõi mạch cảm xúc qua từng đoạn → phân tích hình ảnh, nhịp, biện pháp tu từ → khái quát.",
    [(r"Phân tích ý nghĩa dòng thơ “Đồng chí!” trong bài thơ cùng tên.", [
      r"Dòng thơ chỉ có hai chữ, kết thúc bằng dấu chấm than, đứng riêng thành một dòng.",
      r"Vị trí: sau những câu thơ kể về cơ sở hình thành tình cảm (cùng quê nghèo, chung nhiệm vụ, chung chăn).",
      r"Ý nghĩa: như một tiếng gọi thiêng liêng, kết tinh mọi tình cảm; là bản lề nối hai phần bài thơ.",
      r"Vậy dòng thơ đặc biệt “Đồng chí!” khẳng định sự gắn bó thiêng liêng của những người lính và tạo điểm nhấn cảm xúc cho bài thơ."])]),
  ]),
 U(r"Thành phần biệt lập", [
   r"<b>Thành phần biệt lập</b> không tham gia diễn đạt nghĩa sự việc của câu. Gồm: <b>tình thái</b> (thể hiện cách nhìn của người nói về sự việc: chắc chắn, có lẽ, hình như, dường như); <b>cảm thán</b> (bộc lộ tâm lí: chao ôi, trời ơi, ôi).",
   r"<b>Phụ chú</b>: bổ sung chi tiết cho nội dung chính, thường đặt giữa hai dấu gạch ngang, hai dấu phẩy, dấu ngoặc đơn. <b>Gọi – đáp</b>: tạo lập hoặc duy trì quan hệ giao tiếp (này, ơi, thưa ông, vâng).",
   r"Ví dụ: “Có lẽ, ngày mai trời sẽ nắng.” (tình thái); “Bác Hồ (1890–1969) là lãnh tụ vĩ đại.” (phụ chú).",
  ], tr("Thành phần biệt lập", [("Tình thái", "có lẽ, chắc"), ("Cảm thán", "ôi, trời ơi"), ("Phụ chú", "( ), – –"), ("Gọi – đáp", "này, vâng")], "Bốn thành phần biệt lập", w=82),
  [(r"Xác định thành phần biệt lập", r"Thử lược bỏ: nếu bỏ đi câu vẫn nguyên nghĩa sự việc ⇒ biệt lập; xác định loại dựa vào chức năng.",
    [(r"Tìm thành phần biệt lập: “Này, hình như mùa thu đã về – mùa của những trái hồng chín đỏ.”", [
      r"“Này”: dùng để gọi, mở đầu giao tiếp ⇒ thành phần gọi – đáp.",
      r"“Hình như”: thể hiện sự phỏng đoán ⇒ thành phần tình thái.",
      r"“mùa của những trái hồng chín đỏ”: giải thích thêm cho “mùa thu”, đặt sau dấu gạch ngang ⇒ thành phần phụ chú.",
      r"Vậy câu có ba thành phần biệt lập: gọi – đáp, tình thái và phụ chú."])]),
  ]),
 U(r"Viết: tập làm thơ tự do và đoạn văn cảm nghĩ về bài thơ tự do", [
   r"Làm thơ tự do: chọn cảm xúc thật, đề tài gần gũi; dùng hình ảnh cụ thể; ngắt dòng có chủ ý để tạo nhịp; có thể dùng điệp ngữ, so sánh, ẩn dụ; đọc lại để chỉnh nhạc điệu.",
   r"<b>Đoạn văn ghi lại cảm nghĩ về một bài thơ tự do</b>: câu mở nêu tên bài, tác giả, cảm nghĩ chung; các câu tiếp nêu ấn tượng về nội dung và nét nghệ thuật đặc sắc (có dẫn chứng); câu kết khẳng định ý nghĩa với bản thân. Dùng ngôi thứ nhất.",
   r"Lưu ý: cảm nghĩ khác phân tích ở chỗ nhấn mạnh rung động riêng của người đọc, nhưng vẫn phải dựa trên văn bản.",
  ], bx([("Ấn tượng", "cảm xúc chung"), ("Lí do", "chi tiết, n.thuật"), ("Ý nghĩa", "với bản thân")], "Mạch ý đoạn văn cảm nghĩ về bài thơ", w=106),
  [(r"Viết đoạn văn cảm nghĩ", r"Chọn một hình ảnh/khổ thơ gây ấn tượng → nêu cảm xúc → lí giải bằng chi tiết, nghệ thuật → liên hệ.",
    [(r"Lập ý cho đoạn văn cảm nghĩ về hình ảnh “đầu súng trăng treo” trong <i>Đồng chí</i>.", [
      r"Mở đoạn: hình ảnh kết bài <i>Đồng chí</i> để lại trong em ấn tượng đẹp và sâu lắng.",
      r"Hình ảnh thực: đêm phục kích, trăng lơ lửng như treo trên đầu mũi súng.",
      r"Ý nghĩa biểu tượng: súng — chiến đấu; trăng — hoà bình, lãng mạn ⇒ người lính chiến đấu vì hoà bình, tâm hồn vẫn bay bổng.",
      r"Liên hệ: em biết ơn thế hệ cha anh đã giữ gìn hoà bình cho hôm nay.",
      r"Vậy đoạn văn cần có cảm xúc chân thành, lí giải bằng chi tiết thơ và liên hệ bản thân."])]),
  ]),
 ]),
CH(r"Bài 8. Nhà văn và trang viết", [
  r"Đọc: <b>văn bản nghị luận văn học</b>; ví dụ <i>Nhà thơ của quê hương làng cảnh Việt Nam</i> (Xuân Diệu, bàn về thơ Nguyễn Khuyến), <i>Đọc văn – cuộc chơi tìm ý nghĩa</i> (Trần Đình Sử).",
  r"Tiếng Việt: <b>câu hỏi, câu khiến, câu cảm, câu kể</b> (kiểu câu theo mục đích nói).",
  r"Viết: <b>bài văn phân tích một tác phẩm văn học</b> (thơ). Nói và nghe: trình bày ý kiến về một tác phẩm văn học.",
 ], [
 U(r"Văn bản nghị luận văn học", [
   r"<b>Nghị luận văn học</b> là văn bản bàn về một vấn đề văn học: tác giả, tác phẩm, nhân vật, hình ảnh, thể loại… Đặc điểm: luận đề rõ; luận điểm sắp xếp hợp lí; <b>lí lẽ</b> là những đánh giá, phân tích; <b>bằng chứng</b> là trích dẫn câu thơ, câu văn, chi tiết trong tác phẩm.",
   r"Cách trích dẫn: đặt câu thơ, câu văn trong ngoặc kép hoặc tách dòng; trích đúng, ngắn, đúng lúc; sau trích dẫn phải có phân tích, bình luận.",
   r"<i>Nhà thơ của quê hương làng cảnh Việt Nam</i>: Xuân Diệu chỉ ra cái hay của ba bài thơ thu Nguyễn Khuyến (Thu điếu, Thu ẩm, Thu vịnh) — cảnh thu điển hình đồng bằng Bắc Bộ, cái “thần” của mùa thu, màu xanh đặc trưng — kết hợp phân tích tinh tế với cảm xúc của một nhà thơ.",
   r"Đánh giá văn bản nghị luận văn học: luận điểm có rõ ràng không? Bằng chứng có tiêu biểu, chính xác không? Phân tích có thuyết phục không? Người viết có thái độ thế nào với tác phẩm?",
  ], bx([("Luận đề", "vấn đề văn học"), ("Luận điểm", "các ý nhận xét"), ("Bằng chứng", "trích dẫn")], "Cấu trúc văn bản nghị luận văn học", w=106),
  [(r"Phân tích cách lập luận trong văn nghị luận văn học", r"Tìm luận đề → các luận điểm → nhận xét cách dùng trích dẫn và lời bình → đánh giá sức thuyết phục.",
    [(r"Một đoạn văn viết: “Màu xanh trong thơ thu Nguyễn Khuyến thật đặc biệt: trời ‘xanh ngắt’, sóng ‘biếc’, ngõ trúc xanh… Các sắc xanh ấy gợi một mùa thu trong trẻo, tĩnh lặng.” Hãy chỉ ra luận điểm, bằng chứng và lí lẽ.", [
      r"Luận điểm: màu xanh trong thơ thu Nguyễn Khuyến thật đặc biệt.",
      r"Bằng chứng: các từ ngữ trích từ thơ “xanh ngắt”, “sóng biếc”, ngõ trúc.",
      r"Lí lẽ: các sắc xanh gợi mùa thu trong trẻo, tĩnh lặng.",
      r"Vậy đoạn văn có đủ luận điểm – bằng chứng – lí lẽ, trích dẫn ngắn gọn và có lời bình."])]),
  ]),
 U(r"Câu hỏi, câu khiến, câu cảm, câu kể", [
   r"Phân loại câu theo <b>mục đích nói</b>: <b>câu kể</b> (kể, tả, thông báo, nhận định; kết thúc bằng dấu chấm); <b>câu hỏi</b> (dùng để hỏi; có từ nghi vấn: ai, gì, sao, à, ư, chưa…; dấu chấm hỏi); <b>câu khiến</b> (ra lệnh, đề nghị, yêu cầu; có hãy, đừng, chớ, đi, nào…; dấu chấm hoặc chấm than); <b>câu cảm</b> (bộc lộ cảm xúc; có ôi, chao ôi, quá, lắm, thay…; dấu chấm than).",
   r"Một kiểu câu có thể được dùng với mục đích khác (dùng gián tiếp): câu hỏi “Bạn đóng giúp mình cửa sổ được không?” thực chất là lời đề nghị (mục đích khiến).",
   r"Dùng đúng kiểu câu giúp giao tiếp lịch sự, hiệu quả; trong văn chương, thay đổi kiểu câu tạo giọng điệu phong phú.",
  ], tb([["Kiểu câu", "Mục đích", "Dấu hiệu"], ["Câu kể", "kể, tả, nhận định", "dấu chấm"], ["Câu hỏi", "hỏi", "ai, gì, sao…; ?"], ["Câu khiến", "yêu cầu, đề nghị", "hãy, đừng, đi…"], ["Câu cảm", "bộc lộ cảm xúc", "ôi, quá…; !"]], [90, 120, 120], "Phân loại câu theo mục đích nói"),
  [(r"Xác định kiểu câu và mục đích", r"Dựa vào dấu hiệu hình thức để gọi tên kiểu câu → đặt vào ngữ cảnh xét mục đích thực sự (trực tiếp hay gián tiếp).",
    [(r"Xác định kiểu câu và mục đích của câu: “Sao con không ra chào bác?” (mẹ nói với con khi có khách).", [
      r"Hình thức: có từ nghi vấn “sao”, dấu chấm hỏi ⇒ câu hỏi.",
      r"Ngữ cảnh: mẹ không cần con giải thích lí do mà muốn con chào khách.",
      r"Mục đích thực: yêu cầu, nhắc nhở ⇒ câu hỏi được dùng gián tiếp với mục đích cầu khiến.",
      r"Vậy đây là câu hỏi nhưng dùng để nhắc con chào khách (mục đích khiến)."])]),
  ]),
 U(r"Viết: phân tích một tác phẩm văn học (thơ)", [
   r"Yêu cầu: giới thiệu tác giả, bài thơ; nêu chủ đề; phân tích những nét đặc sắc về nội dung và nghệ thuật (thể thơ, hình ảnh, ngôn ngữ, vần nhịp, biện pháp tu từ); có trích dẫn; đánh giá giá trị.",
   r"Cách triển khai thân bài: phân tích theo bố cục bài thơ (từng khổ, từng phần) hoặc theo luận điểm (nội dung – nghệ thuật). Mỗi đoạn: luận điểm → trích thơ → phân tích, bình → tiểu kết.",
   r"Nói và nghe: <b>trình bày ý kiến về một tác phẩm văn học</b> — nêu ý kiến rõ ràng, có dẫn chứng, lắng nghe và phản hồi ý kiến khác một cách tôn trọng.",
  ], bx([("Luận điểm", "câu chủ đề"), ("Trích thơ", "dẫn chứng"), ("Phân tích", "bình, kết")], "Cách viết một đoạn trong bài phân tích thơ"),
  [(r"Lập dàn ý bài phân tích bài thơ", r"Đọc kĩ, chia bố cục → xác định cảm xúc chủ đạo → chọn nét nghệ thuật nổi bật → sắp xếp luận điểm.",
    [(r"Lập dàn ý phân tích bài thơ <i>Thu điếu</i> (Nguyễn Khuyến).", [
      r"#Mở bài",
      r"Nguyễn Khuyến — nhà thơ của làng cảnh Việt Nam; <i>Thu điếu</i> là bài thơ thu tiêu biểu.",
      r"#Thân bài",
      r"Luận điểm 1: Cảnh thu làng quê — ao thu lạnh lẽo, nước trong veo, thuyền câu bé nhỏ; sóng biếc, lá vàng; trời xanh ngắt, ngõ trúc vắng ⇒ cảnh trong trẻo, tĩnh lặng, đậm chất Bắc Bộ.",
      r"Luận điểm 2: Tình thu — người câu cá tựa gối ôm cần, cá đâu đớp động ⇒ tâm trạng cô đơn, suy tư, nỗi buồn thời thế của nhà nho ở ẩn.",
      r"Luận điểm 3: Nghệ thuật — thất ngôn bát cú, vần “eo” độc đáo; lấy động tả tĩnh; từ ngữ giản dị, giàu sức gợi.",
      r"#Kết bài",
      r"Khẳng định giá trị: bức tranh thu đẹp và tâm hồn yêu quê hương, nhân cách thanh cao của tác giả.",
      r"Vậy dàn ý đi từ cảnh đến tình rồi đến nghệ thuật, có trích dẫn và đánh giá."])]),
  ]),
 ]),
CH(r"Bài 9. Hôm nay và ngày mai", [
  r"Đọc: <b>văn bản thông tin</b> giải thích một hiện tượng, vấn đề (môi trường, biến đổi khí hậu, thiên nhiên); chú ý cách triển khai thông tin, phương tiện phi ngôn ngữ.",
  r"Tiếng Việt: <b>câu khẳng định và câu phủ định</b>.",
  r"Viết: <b>văn bản thuyết minh giải thích một hiện tượng tự nhiên</b>; <b>văn bản kiến nghị về một vấn đề của đời sống</b>. Nói và nghe: thảo luận về giải pháp khắc phục một vấn đề môi trường.",
 ], [
 U(r"Văn bản thông tin giải thích một hiện tượng, vấn đề", [
   r"Văn bản thông tin giải thích có mục đích làm rõ <b>nguyên nhân, cách thức diễn ra, tác động</b> của một hiện tượng tự nhiên hoặc vấn đề xã hội. Thường có: nhan đề, sa-pô, đề mục, các đoạn triển khai, phương tiện phi ngôn ngữ (hình ảnh, sơ đồ, số liệu).",
   r"<b>Cách triển khai thông tin</b>: theo trật tự thời gian, quan hệ nguyên nhân – kết quả, mức độ quan trọng, đối tượng so sánh. Cần đánh giá độ tin cậy của thông tin (nguồn, số liệu, trích dẫn chuyên gia).",
   r"Đề tài tiêu biểu: lũ ở đồng bằng sông Cửu Long (chuyển từ “sống chung” sang “chào đón” lũ vì lũ đem phù sa, nguồn cá, thau chua rửa mặn); biến đổi khí hậu, mất đa dạng sinh học; thông điệp của thủ lĩnh da đỏ Xi-át-tơn về tình yêu đất đai, thiên nhiên.",
   r"Lưu ý phân biệt <b>thông tin khách quan</b> (sự thật, số liệu) với <b>ý kiến, quan điểm</b> của người viết.",
  ], S(360, 120, R(6, 40, 104, 40, "s f1", 8), T(58, 64, "Nguyên nhân", "t b"), Ar(110, 60, 135, 60),
       R(135, 40, 90, 40, "s f2", 8), T(180, 64, "Diễn biến", "t b"), Ar(225, 60, 260, 60),
       R(260, 40, 90, 40, "s f1", 8), T(305, 64, "Tác động", "t b"), T(180, 104, "+ phương tiện phi ngôn ngữ: ảnh, sơ đồ, số liệu", "t sm"), T(180, 24, "Trình tự nhân quả", "t a"), cap="Cách triển khai văn bản giải thích hiện tượng"),
  [(r"Xác định cách triển khai và đánh giá thông tin", r"Tìm ý chính từng đoạn → nhận ra quan hệ giữa các ý (thời gian/nhân quả/so sánh) → xem nguồn, số liệu để đánh giá độ tin cậy.",
    [(r"Một văn bản viết: “Mùa lũ mang phù sa bồi đắp ruộng đồng, đem theo nguồn cá tôm và rửa phèn, mặn cho đất. Vì vậy, người dân cần chủ động thích ứng, tận dụng lũ thay vì chỉ chống lũ.” Văn bản triển khai theo cách nào?", [
      r"Câu đầu nêu các lợi ích của lũ (nguyên nhân).",
      r"Câu sau, mở đầu bằng “Vì vậy”, nêu cách ứng xử cần có (kết quả, đề xuất).",
      r"Quan hệ giữa hai câu là nguyên nhân – kết quả.",
      r"Vậy đoạn văn triển khai thông tin theo quan hệ nhân quả."])]),
  ]),
 U(r"Câu khẳng định và câu phủ định", [
   r"<b>Câu khẳng định</b> xác nhận sự tồn tại, đúng đắn của sự vật, sự việc (không có từ phủ định). <b>Câu phủ định</b> có từ phủ định (<i>không, chưa, chẳng, chả, không phải (là), đâu có</i>…) dùng để thông báo, xác nhận không có sự việc (<b>phủ định miêu tả</b>) hoặc bác bỏ một ý kiến (<b>phủ định bác bỏ</b>).",
   r"<b>Phủ định của phủ định</b> (hai lần phủ định) tạo nghĩa khẳng định mạnh: “Không ai không yêu quê hương” = mọi người đều yêu quê hương.",
   r"Dùng câu phủ định bác bỏ cần lịch sự, có lí lẽ; trong văn nghị luận, câu phủ định giúp phản bác ý kiến sai.",
  ], tr("Khẳng / phủ định", [("Khẳng định", "xác nhận có"), ("Phủ định m.tả", "thông báo không"), ("Phủ định b.bỏ", "phản bác")], "Câu khẳng định và các loại câu phủ định", w=110),
  [(r"Nhận diện câu phủ định", r"Tìm từ phủ định → xét câu thông báo không có sự việc (miêu tả) hay phản bác ý kiến người khác (bác bỏ).",
    [(r"A nói: “Bài này khó quá, chắc không làm được.” B đáp: “Không phải thế đâu, bài này đâu có khó!” Câu của B thuộc loại nào?", [
      r"Câu của B có từ phủ định “không phải”, “đâu có”.",
      r"B dùng câu để phản bác nhận định “bài khó” của A.",
      r"Vậy câu của B là câu phủ định bác bỏ."])]),
  ]),
 U(r"Viết: thuyết minh giải thích hiện tượng tự nhiên; văn bản kiến nghị", [
   r"<b>Thuyết minh giải thích một hiện tượng tự nhiên</b>: giới thiệu hiện tượng; giải thích nguyên nhân, quá trình diễn ra; nêu tác động, cách ứng phó; dùng thông tin chính xác từ nguồn tin cậy; có thể kèm sơ đồ, hình ảnh.",
   r"<b>Văn bản kiến nghị</b> (văn bản hành chính): đề đạt nguyện vọng, đề xuất giải quyết một vấn đề với cơ quan, cá nhân có thẩm quyền. Bố cục: quốc hiệu – tiêu ngữ; địa điểm, ngày tháng; tên văn bản; nơi nhận (“Kính gửi”); người kiến nghị; nội dung (thực trạng, lí do, đề xuất); lời cam kết/cảm ơn; chữ kí.",
   r"Ngôn ngữ kiến nghị: trang trọng, rõ ràng, ngắn gọn, lịch sự; đề xuất cụ thể, khả thi.",
  ], tb([["Phần", "Nội dung văn bản kiến nghị"], ["Mở đầu", "quốc hiệu, tiêu ngữ, ngày tháng"], ["Tên", "BẢN KIẾN NGHỊ (về việc…)"], ["Kính gửi", "người/cơ quan có thẩm quyền"], ["Nội dung", "thực trạng, lí do, đề xuất"], ["Kết thúc", "cam kết, cảm ơn, kí tên"]], [90, 220], "Cấu trúc văn bản kiến nghị"),
  [(r"Lập dàn ý văn bản giải thích hiện tượng tự nhiên", r"Hiện tượng là gì → nguyên nhân → quá trình → tác động → ứng phó.",
    [(r"Lập dàn ý giải thích hiện tượng mưa đá.", [
      r"Mở bài: mưa đá là hiện tượng mưa có những viên nước đá, thường xảy ra vào giao mùa, kèm dông.",
      r"Nguyên nhân: trong đám mây dông, dòng không khí bốc lên mạnh đưa hơi nước lên cao, nơi nhiệt độ rất thấp; hơi nước ngưng tụ, đóng băng thành hạt đá.",
      r"Quá trình: hạt đá bị cuốn lên xuống nhiều lần, lớn dần; khi đủ nặng, dòng khí không giữ được thì rơi xuống mặt đất.",
      r"Tác động: làm hư hại hoa màu, mái nhà, xe cộ, có thể gây thương tích.",
      r"Ứng phó: theo dõi dự báo, trú ẩn trong nhà vững chắc, gia cố mái che.",
      r"Vậy dàn ý giải thích theo trình tự nguyên nhân – quá trình – tác động – ứng phó."])]),
   (r"Viết văn bản kiến nghị", r"Xác định người nhận có thẩm quyền → nêu thực trạng cụ thể → lí do cần giải quyết → đề xuất → lời cảm ơn.",
    [(r"Nêu các ý chính cho bản kiến nghị gửi Ban giám hiệu về việc lắp thêm thùng rác phân loại trong trường.", [
      r"Kính gửi: Ban giám hiệu nhà trường; người kiến nghị: tập thể lớp 8A.",
      r"Thực trạng: sân trường chỉ có ít thùng rác, chưa phân loại; rác thải nhựa nhiều sau giờ ra chơi.",
      r"Lí do: phân loại rác giúp tái chế, bảo vệ môi trường, giáo dục ý thức học sinh.",
      r"Đề xuất: lắp thêm thùng rác ba ngăn (hữu cơ, tái chế, còn lại) ở các dãy lớp; tổ chức tuyên truyền.",
      r"Cam kết: lớp sẽ tham gia giữ gìn và hướng dẫn các bạn phân loại; lời cảm ơn, chữ kí đại diện.",
      r"Vậy bản kiến nghị cần đúng thể thức, nêu rõ thực trạng, lí do và đề xuất cụ thể, khả thi."])]),
  ]),
 ]),
CH(r"Bài 10. Sách – người bạn đồng hành (ôn tập)", [
  r"Đọc mở rộng: các văn bản bàn về sách và việc đọc; ôn lại thể loại đã học: truyện lịch sử, thơ Đường luật, văn nghị luận, thơ trào phúng, hài kịch – truyện cười, truyện, thơ tự do, nghị luận văn học, văn bản thông tin.",
  r"Viết và nói: <b>giới thiệu một cuốn sách yêu thích</b>; tổng hợp kiến thức tiếng Việt lớp 8.",
 ], [
 U(r"Ôn tập thể loại và giới thiệu một cuốn sách", [
   r"Bảng tổng hợp: <b>truyện lịch sử</b> — bối cảnh, nhân vật lịch sử; <b>thơ Đường luật</b> — luật, vần, đối, đề – thực – luận – kết; <b>nghị luận</b> — luận đề, luận điểm, lí lẽ, bằng chứng; <b>thơ trào phúng, hài kịch</b> — tiếng cười phê phán; <b>truyện</b> — chủ đề, điểm nhìn; <b>thơ tự do</b> — nhịp, cảm xúc; <b>thông tin</b> — cách triển khai.",
   r"Giới thiệu một cuốn sách: tên sách, tác giả, thể loại; tóm tắt nội dung chính; điểm đặc sắc (nhân vật, thông điệp, cách viết); trích một đoạn ngắn tiêu biểu; ý nghĩa với bản thân và lời mời đọc.",
   r"Ôn tập tiếng Việt lớp 8: biệt ngữ xã hội, từ địa phương; từ tượng hình, tượng thanh; đảo ngữ, câu hỏi tu từ; các kiểu đoạn văn; sắc thái nghĩa; nghĩa tường minh – hàm ẩn; trợ từ, thán từ; thành phần biệt lập; kiểu câu theo mục đích nói; câu khẳng định, phủ định.",
  ], tb([["Thể loại", "Yếu tố trọng tâm"], ["Truyện lịch sử", "bối cảnh, nhân vật"], ["Thơ Đường luật", "luật, vần, đối"], ["Nghị luận", "lí lẽ, bằng chứng"], ["Trào phúng, hài", "tiếng cười phê phán"], ["Thơ tự do", "nhịp, cảm xúc"], ["Thông tin", "cách triển khai"]], [130, 170], "Bảng ôn tập thể loại Ngữ văn 8"),
  [(r"Nhận diện thể loại", r"Dựa vào mục đích (kể, bày tỏ cảm xúc, thuyết phục, gây cười, cung cấp thông tin) và đặc điểm hình thức.",
    [(r"Xác định thể loại: a) Bài thơ 4 câu 7 chữ, vần ở câu 1, 2, 4; b) Văn bản kêu gọi tướng sĩ học binh thư đánh giặc; c) Vở kịch chế giễu một ông nhà giàu học đòi làm quý tộc.", [
      r"a) 4 câu, 7 chữ, vần câu 1, 2, 4 ⇒ thơ thất ngôn tứ tuyệt Đường luật.",
      r"b) Kêu gọi, cổ vũ, lập luận thuyết phục ⇒ văn nghị luận trung đại (thể hịch).",
      r"c) Kịch dùng tiếng cười chế giễu thói xấu ⇒ hài kịch.",
      r"Vậy a là thơ tứ tuyệt, b là hịch (nghị luận), c là hài kịch."])]),
   (r"Lập dàn ý bài giới thiệu sách", r"Thông tin cơ bản → nội dung → điểm đặc sắc → lí do giới thiệu.",
    [(r"Lập dàn ý giới thiệu cuốn <i>Hoàng Lê nhất thống chí</i>.", [
      r"Thông tin: tiểu thuyết chương hồi viết bằng chữ Hán của Ngô gia văn phái (nhóm tác giả dòng họ Ngô Thì ở Thanh Oai), gồm 17 hồi.",
      r"Nội dung: tái hiện những biến động lịch sử cuối thế kỉ XVIII — sự sụp đổ của tập đoàn Lê – Trịnh, phong trào Tây Sơn.",
      r"Điểm đặc sắc: hình tượng Quang Trung – Nguyễn Huệ hiện lên lẫm liệt; lối kể chân thực, sinh động.",
      r"Lí do giới thiệu: giúp hiểu lịch sử dân tộc, tự hào về người anh hùng áo vải.",
      r"Vậy dàn ý giới thiệu sách cần đủ thông tin cơ bản, nội dung, nét đặc sắc và lời mời đọc."])]),
  ]),
 ]),
]

G = {"8": G8}
