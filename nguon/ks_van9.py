# Sổ tay Ngữ văn 9 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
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
def bx(items, cap, w=104, gap=14): return S(360, 100, boxes(items, y=28, w=w, gap=gap), cap=cap)
def tb(rows, cw, cap, rh=22):
    return S(sum(cw) + 20, len(rows) * rh + 20, table(10, 10, rows, cw, rh), cap=cap)

def tl(items, cap, h=110):
    """Trục diễn biến: items = [(nhãn trên, nhãn dưới)]."""
    n = len(items); W = 440; step = (W - 20) / n; out = Ar(8, 50, W - 8, 50, "s")
    for i, (a, b) in enumerate(items):
        x = 10 + step * i + step / 2; yb = 72 + (16 if (n >= 4 and i % 2) else 0)
        out += C(x, 50, 5, "s f2") + T(x, 36, a, "t b") + (L(x, 56, x, yb - 11, "s g") if yb > 72 else "") + T(x, yb, b, "t sm")
    return S(W, max(h, 104), out, cap=cap)

def metre(rows, rhymes, labels, cap, marks=None, x0=46, dx=32, y0=24, dy=30):
    """Sơ đồ thể thơ: rows = số tiếng mỗi dòng; rhymes = [((dòng, vị trí), (dòng, vị trí))] (đếm từ 1)."""
    hot = set(p for pr in rhymes for p in pr); out = ""
    for r, n in enumerate(rows):
        y = y0 + r * dy
        out += T(16, y + 4, str(n), "t b")
        for i in range(1, n + 1):
            out += C(x0 + (i - 1) * dx, y, 10, "s f2" if (r + 1, i) in hot else "s thin")
            if marks and (r + 1, i) in marks: out += T(x0 + (i - 1) * dx, y + 4, marks[(r + 1, i)], "t sm")
        out += T(x0 + 7 * dx + 26, y + 4, labels[r], "t sm g", "start")
    for (r1, p1), (r2, p2) in rhymes:
        out += L(x0 + (p1 - 1) * dx, y0 + (r1 - 1) * dy + 10, x0 + (p2 - 1) * dx, y0 + (r2 - 1) * dy - 10, "s a")
    return S(360, y0 + len(rows) * dy + 4, out, cap=cap)

G9 = [
CH(r"Bài 1. Thế giới kì ảo", [
  r"Đọc: <b>truyện truyền kì</b> — <i>Chuyện người con gái Nam Xương</i> (Nguyễn Dữ), <i>Dế chọi</i> (Bồ Tùng Linh); thực hành đọc một truyện truyền kì khác.",
  r"Tiếng Việt: <b>điển tích, điển cố</b>; <b>một số yếu tố Hán Việt dễ nhầm lẫn</b>.",
  r"Viết: <b>truyện kể sáng tạo có yếu tố kì ảo</b>. Nói và nghe: <b>kể lại một truyện truyền kì</b>.",
 ], [
 U(r"Truyện truyền kì: đặc điểm thể loại", [
   r"<b>Truyện truyền kì</b> là thể loại tự sự thời trung đại, viết bằng chữ Hán, phát triển từ truyện dân gian; “truyền kì” nghĩa là ghi chép lại những chuyện lạ. Nhân vật và sự việc vừa có nét hiện thực vừa có nhiều <b>yếu tố kì ảo</b> (thần tiên, ma quỷ, cõi âm, thuỷ cung, sự biến hoá).",
   r"Đặc điểm: <b>cốt truyện</b> thường có sự đan xen giữa thế giới trần gian và thế giới kì ảo; <b>nhân vật</b> gồm người trần và các nhân vật siêu nhiên; <b>không gian, thời gian</b> có thể là cõi thực (làng quê, triều đại cụ thể) và cõi kì ảo (thuỷ cung, âm phủ).",
   r"Ý nghĩa của yếu tố kì ảo: tạo sức hấp dẫn, li kì; thể hiện ước mơ về lẽ công bằng (người tốt được đền đáp); đồng thời gián tiếp phê phán hiện thực xã hội. Lời văn trau chuốt, dùng nhiều <b>điển tích, điển cố</b>, câu văn biền ngẫu, có xen thơ.",
   r"Tác phẩm tiêu biểu: <i>Truyền kì mạn lục</i> (Nguyễn Dữ, thế kỉ XVI, gồm 20 truyện), được khen là “thiên cổ kì bút”; <i>Liêu trai chí dị</i> (Bồ Tùng Linh, Trung Quốc, thế kỉ XVII).",
  ], tr("Truyện truyền kì", [("Cốt truyện", "thực + kì ảo"), ("Nhân vật", "người, thần, ma"), ("Không gian", "trần gian, cõi lạ")], "Các yếu tố của truyện truyền kì"),
  [(r"Nhận diện và phân tích yếu tố kì ảo", r"Liệt kê chi tiết không thể có trong đời thực → xếp vào nhân vật / sự việc / không gian kì ảo → nêu tác dụng: hoàn thiện tính cách nhân vật, tạo kết thúc có hậu, thể hiện ước mơ và thái độ của tác giả.",
    [(r"Chỉ ra yếu tố kì ảo trong phần cuối <i>Chuyện người con gái Nam Xương</i> và nêu tác dụng.", [
      r"Chi tiết kì ảo: Phan Lang chết đuối được Linh Phi cứu, gặp lại Vũ Nương ở thuỷ cung; Vũ Nương hiện về giữa dòng sông trên kiệu hoa khi Trương Sinh lập đàn giải oan rồi biến mất.",
      r"Tác dụng 1: hoàn chỉnh vẻ đẹp của Vũ Nương — dù chết oan vẫn nặng tình với chồng con, khao khát được rửa oan.",
      r"Tác dụng 2: tạo kết thúc có hậu theo mơ ước của nhân dân: người tốt được minh oan.",
      r"Tác dụng 3: Vũ Nương không thể trở về trần gian ⇒ cái kết vẫn bi kịch, tố cáo xã hội phong kiến không có chỗ cho hạnh phúc của người phụ nữ.",
      r"Vậy yếu tố kì ảo vừa thể hiện ước mơ công bằng vừa tăng giá trị hiện thực, nhân đạo của truyện."])]),
  ]),
 U(r"Chuyện người con gái Nam Xương (Nguyễn Dữ)", [
   r"Tác phẩm là truyện thứ 16 trong <i>Truyền kì mạn lục</i>, có nguồn gốc từ truyện cổ tích “Vợ chàng Trương”. Nhân vật chính: Vũ Nương (Vũ Thị Thiết) — người phụ nữ thuỳ mị, nết na, tư dung tốt đẹp; Trương Sinh — con nhà khá giả nhưng ít học, có tính đa nghi.",
   r"Tóm tắt diễn biến: Trương Sinh đi lính; Vũ Nương ở nhà nuôi con, chăm mẹ chồng, lo ma chay chu đáo. Đêm đêm nàng chỉ bóng mình trên vách bảo con là cha. Chồng về, nghe lời con nhỏ nói về “người cha đêm nào cũng đến”, sinh nghi, mắng nhiếc, đuổi vợ; nàng gieo mình xuống sông Hoàng Giang. Sau này Trương Sinh mới hiểu ra từ “cái bóng”. Phần kì ảo: Vũ Nương sống ở thuỷ cung, nhờ Phan Lang nhắn lời; hiện về lúc lập đàn giải oan rồi biến mất.",
   r"<b>Giá trị hiện thực</b>: phản ánh số phận oan nghiệt của người phụ nữ dưới chế độ nam quyền, chiến tranh phong kiến gây li tán. <b>Giá trị nhân đạo</b>: ca ngợi vẻ đẹp phẩm chất (hiếu thảo, thuỷ chung, bao dung), cảm thông với bi kịch của nàng.",
   r"Nghệ thuật: cốt truyện có thắt nút – mở nút bất ngờ nhờ chi tiết <b>cái bóng</b> (vừa thể hiện tình thương con, nỗi nhớ chồng vừa là nguyên nhân dẫn tới bi kịch); kết hợp tự sự với các lời thoại, lời tự bạch giàu cảm xúc; yếu tố kì ảo đặt ở cuối truyện.",
  ], tl([("Đi lính", "vợ ở nhà"), ("Cái bóng", "chồng ngờ vực"), ("Tự vẫn", "sông Hoàng Giang"), ("Thuỷ cung", "gặp Phan Lang"), ("Giải oan", "hiện rồi biến")], "Diễn biến chính của Chuyện người con gái Nam Xương"),
  [(r"Phân tích một chi tiết nghệ thuật đặc sắc", r"Nêu chi tiết → vị trí, vai trò trong cốt truyện (thắt nút/mở nút) → ý nghĩa với nhân vật → ý nghĩa với chủ đề.",
    [(r"Phân tích ý nghĩa chi tiết “cái bóng” trong <i>Chuyện người con gái Nam Xương</i>.", [
      r"Với Vũ Nương: trò đùa chỉ bóng cho con thể hiện tình thương con, nỗi nhớ chồng và mong con không thiếu vắng hình ảnh người cha.",
      r"Với cốt truyện: là chi tiết thắt nút (khiến Trương Sinh nghi ngờ, đẩy nàng đến cái chết) và mở nút (khi bé Đản chỉ bóng của cha trên vách, Trương Sinh hiểu ra nỗi oan).",
      r"Với chủ đề: hạnh phúc gia đình mong manh như cái bóng, bị phá vỡ chỉ bởi lời trẻ con và sự đa nghi; tố cáo xã hội nam quyền.",
      r"Vậy “cái bóng” là chi tiết đặc sắc, vừa thể hiện vẻ đẹp nhân vật vừa tạo kịch tính và làm sâu sắc chủ đề tác phẩm."])]),
   (r"Đánh giá nhân vật", r"Nhận xét phẩm chất qua hành động, lời nói ở từng hoàn cảnh (tiễn chồng, xa chồng, bị nghi oan, ở thuỷ cung) → khái quát → liên hệ thân phận phụ nữ xưa.",
    [(r"Nêu những phẩm chất của Vũ Nương qua các hoàn cảnh trong truyện.", [
      r"Khi tiễn chồng: không mong vinh hiển, chỉ mong chồng bình an trở về ⇒ thương chồng, không ham danh lợi.",
      r"Khi xa chồng: một mình nuôi con, chăm sóc mẹ chồng ốm, lo ma chay như với cha mẹ đẻ ⇒ hiếu thảo, đảm đang.",
      r"Khi bị nghi oan: phân trần, giữ gìn danh tiết, chọn cái chết để chứng minh sự trong sạch ⇒ trọng danh dự.",
      r"Ở thuỷ cung: vẫn nhớ chồng con, mong được giải oan ⇒ giàu tình nghĩa, bao dung.",
      r"Vậy Vũ Nương là người phụ nữ hội tụ vẻ đẹp truyền thống nhưng chịu số phận oan khuất, gợi niềm thương cảm sâu sắc."])]),
  ]),
 U(r"Dế chọi (Bồ Tùng Linh) và thực hành đọc truyện truyền kì", [
   r"<i>Dế chọi</i> trích từ <i>Liêu trai chí dị</i> của Bồ Tùng Linh (1640–1715). Truyện lấy bối cảnh triều Minh, khi vua chuộng trò chọi dế, quan lại bắt dân nộp dế hằng năm. Thành Danh, một người hiền lành, bị bắt làm lí chính, khốn đốn vì không tìm được dế tốt.",
   r"Diễn biến chính: nhờ chỉ dẫn của bà đồng, Thành bắt được con dế quý; đứa con trai tò mò làm chết dế, sợ hãi nhảy xuống giếng, thoi thóp. Sau đó xuất hiện một con dế nhỏ nhưng chọi giỏi phi thường, được tiến vua, nhà Thành được ban thưởng giàu có; về sau mới biết hồn đứa con đã hoá thành con dế. Yếu tố kì ảo: <b>hồn người hoá dế</b>.",
   r"Ý nghĩa: phê phán thói ăn chơi của vua chúa và sự nhũng nhiễu của quan lại khiến dân khổ sở; cảm thông với người dân nhỏ bé. Cái kết “giàu sang” mang tính châm biếm: hạnh phúc của dân phải đổi bằng nỗi đau tột cùng.",
   r"Khi đọc một truyện truyền kì bất kì: (1) tóm tắt cốt truyện; (2) xác định nhân vật thực – kì ảo; (3) chỉ ra không gian, thời gian; (4) phân tích chi tiết kì ảo; (5) rút ra chủ đề, thông điệp.",
  ], bx([("Lệnh nộp dế", "dân khốn khổ"), ("Con hoá dế", "yếu tố kì ảo"), ("Kết “có hậu”", "giọng mỉa mai")], "Mạch truyện Dế chọi", w=106),
  [(r"So sánh hai truyện truyền kì", r"Lập bảng so sánh theo tiêu chí: nhân vật, yếu tố kì ảo, cách kết thúc, nội dung phản ánh → chỉ ra điểm giống, khác → lí giải.",
    [(r"So sánh yếu tố kì ảo trong <i>Chuyện người con gái Nam Xương</i> và <i>Dế chọi</i>.", [
      r"Giống: đều đặt câu chuyện trong bối cảnh lịch sử cụ thể; yếu tố kì ảo xuất hiện để giải quyết xung đột và thể hiện thái độ với hiện thực bất công.",
      r"Khác 1: ở truyện Nguyễn Dữ, kì ảo là cõi thuỷ cung, giúp nhân vật được giải oan; ở <i>Dế chọi</i>, kì ảo là hồn người hoá dế, cứu gia đình khỏi tai hoạ.",
      r"Khác 2: Vũ Nương không trở về được (kết bi kịch); nhà Thành được giàu sang nhưng mang ý châm biếm sâu cay.",
      r"Vậy hai truyện đều dùng yếu tố kì ảo để phản ánh hiện thực, nhưng mỗi tác giả tạo một kiểu kết thúc và sắc thái phê phán riêng."])]),
  ]),
 U(r"Tiếng Việt: điển tích, điển cố; yếu tố Hán Việt dễ nhầm lẫn", [
   r"<b>Điển tích</b> là câu chuyện trong sách đời trước được dẫn lại ngắn gọn; <b>điển cố</b> là sự việc, câu chữ trong sách xưa được dùng lại trong tác phẩm. Ví dụ: “nàng Bân” (người vợ may áo rét cho chồng muộn), “nước Nhược non Bồng” (cõi tiên xa xôi), “Ngưu Lang – Chức Nữ” (vợ chồng xa cách).",
   r"Tác dụng: diễn đạt hàm súc, uyên bác, giàu sức gợi; tạo sự trang trọng. Cách hiểu: đọc chú thích, tìm câu chuyện gốc, rồi đặt vào ngữ cảnh để hiểu ý nghĩa.",
   r"<b>Yếu tố Hán Việt đồng âm</b> dễ nhầm: “thiên” (trời: thiên văn; nghìn: thiên niên kỉ; dời: thiên đô; lệch: thiên vị); “đồng” (cùng: đồng hương; trẻ: đồng dao; kim loại: đồng hồ). Cặp từ hay dùng sai: <i>yếu điểm</i> (điểm quan trọng) ≠ <i>điểm yếu</i>; <i>bàng quan</i> (thờ ơ) ≠ <i>bàng quang</i>; <i>tham quan</i> ≠ <i>thăm quan</i> (cách dùng chuẩn là “tham quan”).",
  ], tb([["Yếu tố", "Nghĩa 1", "Nghĩa 2", "Nghĩa 3"], ["thiên", "trời: thiên tai", "nghìn: thiên lí", "lệch: thiên vị"], ["đồng", "cùng: đồng chí", "trẻ: nhi đồng", "kim loại: đồng"], ["minh", "sáng: minh bạch", "thề: đồng minh", ""]], [70, 100, 100, 100], "Yếu tố Hán Việt đồng âm khác nghĩa"),
  [(r"Hiểu điển tích, điển cố", r"Xác định từ ngữ là điển → kể ngắn câu chuyện gốc → nêu nghĩa trong câu → tác dụng diễn đạt.",
    [(r"Giải thích điển trong lời Vũ Nương: “…chỉ e ngày tháng thoi đưa, mà mẹ chồng già yếu… mà nói đến chuyện nàng Bân may áo cho chồng…” (ý của lời tiễn chồng).", [
      r"Điển “nàng Bân may áo”: theo truyện dân gian, nàng Bân khéo léo nhưng may áo rét cho chồng chậm, đến khi xong thì trời đã ấm.",
      r"Trong lời Vũ Nương, điển cố diễn tả nỗi lo người vợ không kịp chăm sóc chồng nơi xa, thời gian xa cách kéo dài.",
      r"Tác dụng: lời văn hàm súc, trang nhã, bộc lộ tình thương chồng sâu sắc.",
      r"Vậy điển nàng Bân thể hiện nỗi lo âu, nhớ thương của người vợ khi chồng ra trận."])]),
   (r"Phân biệt yếu tố Hán Việt", r"Tách từ thành yếu tố → nêu nghĩa từng yếu tố → so sánh các từ có cùng âm → chọn từ đúng với ngữ cảnh.",
    [(r"Giải thích nghĩa yếu tố “thiên” trong: thiên thạch, thiên niên kỉ, thiên di, thiên kiến.", [
      r"“thiên thạch”: thiên = trời (đá từ vũ trụ rơi xuống).",
      r"“thiên niên kỉ”: thiên = nghìn (khoảng thời gian một nghìn năm).",
      r"“thiên di”: thiên = dời, chuyển (di chuyển chỗ ở).",
      r"“thiên kiến”: thiên = lệch (cách nhìn lệch lạc, không khách quan).",
      r"Vậy “thiên” trong bốn từ lần lượt mang nghĩa trời, nghìn, dời, lệch."])]),
  ]),
 U(r"Viết truyện kể sáng tạo. Nói và nghe: kể lại truyện truyền kì", [
   r"<b>Truyện kể sáng tạo</b> có thể là truyện tưởng tượng mới hoặc viết lại một truyện đã đọc theo cách khác (đổi ngôi kể, thêm kết thúc, thêm yếu tố kì ảo). Yêu cầu: cốt truyện hợp lí, nhân vật rõ tính cách, có chi tiết kì ảo phục vụ chủ đề, kết hợp miêu tả và biểu cảm.",
   r"Bố cục: <b>Mở bài</b> giới thiệu nhân vật, hoàn cảnh; <b>Thân bài</b> các sự việc chính theo trình tự (khởi đầu – phát triển – cao trào – giải quyết), đan xen yếu tố kì ảo; <b>Kết bài</b> kết thúc câu chuyện, gợi suy ngẫm.",
   r"Khi <b>kể lại truyện truyền kì</b>: chọn ngôi kể; giữ đúng các sự việc chính; nhấn vào chi tiết kì ảo; giọng kể truyền cảm, kết hợp ánh mắt, cử chỉ; kết thúc bằng cảm nghĩ về ý nghĩa truyện. Người nghe ghi chép, nhận xét về nội dung và cách kể.",
  ], bx([("Mở bài", "nhân vật, bối cảnh"), ("Thân bài", "sự việc + kì ảo"), ("Kết bài", "thông điệp")], "Bố cục truyện kể sáng tạo", w=106),
  [(r"Lập dàn ý truyện kể sáng tạo", r"Xác định ý tưởng (thông điệp) → nhân vật → chuỗi sự việc → chi tiết kì ảo đặt ở đâu, có tác dụng gì → kết thúc.",
    [(r"Lập dàn ý cho truyện: “Viết tiếp <i>Chuyện người con gái Nam Xương</i> theo hướng Vũ Nương gặp lại con trong mơ”.", [
      r"#Mở bài",
      r"Nhiều năm sau, bé Đản đã lớn, thường ra bến Hoàng Giang ngồi nhớ mẹ.",
      r"#Thân bài",
      r"Một đêm trăng, Đản mơ thấy mẹ hiện lên từ làn nước, áo xiêm lộng lẫy như ở thuỷ cung.",
      r"Hai mẹ con trò chuyện: mẹ dặn con sống hiếu thảo, thật thà; Đản xin lỗi vì lời nói ngây thơ năm xưa.",
      r"Mẹ an ủi rằng lỗi không ở con, mà ở sự ngờ vực và lòng người hẹp hòi.",
      r"#Kết bài",
      r"Đản tỉnh dậy, thấy bên mình một bông sen trắng; từ đó Đản sống tốt, luôn tin vào sự thật.",
      r"Vậy dàn ý có cốt truyện hợp lí, yếu tố kì ảo (giấc mơ, bông sen) góp phần thể hiện thông điệp về lòng tin và sự thấu hiểu."])]),
  ]),
 ]),
CH(r"Bài 2. Những cung bậc tâm trạng", [
  r"Đọc: <b>thơ song thất lục bát</b> — <i>Nỗi niềm chinh phụ</i> (trích <i>Chinh phụ ngâm</i>), <i>Nỗi sầu oán của người cung nữ</i> (trích <i>Cung oán ngâm khúc</i>).",
  r"Tiếng Việt: <b>biện pháp tu từ chơi chữ, điệp thanh, điệp vần</b>.",
  r"Viết: <b>bài văn nghị luận phân tích một tác phẩm thơ</b>. Nói và nghe: <b>thảo luận về một vấn đề đáng quan tâm trong đời sống</b>.",
 ], [
 U(r"Thể thơ song thất lục bát", [
   r"<b>Song thất lục bát</b> là thể thơ dân tộc, mỗi khổ gồm <b>4 dòng</b>: hai dòng bảy chữ (song thất) nối với một cặp lục bát (6 chữ + 8 chữ). Thể thơ thích hợp diễn tả tâm trạng buồn thương, triền miên, nên được dùng nhiều cho các khúc ngâm.",
   r"<b>Vần</b>: chữ cuối dòng 7 thứ nhất vần với chữ thứ 5 dòng 7 thứ hai (vần trắc); chữ cuối dòng 7 thứ hai vần với chữ cuối dòng 6 (vần bằng); chữ cuối dòng 6 vần với chữ thứ 6 dòng 8 (vần lưng); chữ cuối dòng 8 lại vần với chữ cuối dòng 7 đầu khổ sau (hoặc chữ thứ 3, 5).",
   r"<b>Nhịp</b>: dòng bảy chữ thường ngắt 3/4 (hoặc 3/2/2); cặp lục bát chủ yếu ngắt nhịp chẵn 2/2/2, 2/2/2/2. Sự luân phiên giữa nhịp lẻ và nhịp chẵn tạo nhạc điệu trầm bổng, réo rắt.",
   r"Ví dụ (<i>Chinh phụ ngâm</i>): “Chàng thì đi cõi xa mưa gió / Thiếp thì về buồng cũ gối chăn / Đoái trông theo đã cách ngăn / Tuôn màu mây biếc trải ngàn núi xanh.” — vần “chăn – ngăn – ngàn”.",
  ], metre([7, 7, 6, 8], [((1, 7), (2, 5)), ((2, 7), (3, 6)), ((3, 6), (4, 6))], ["nhịp 3/4", "nhịp 3/4", "nhịp 2/2/2", "nhịp chẵn"], "Sơ đồ vần một khổ song thất lục bát (ô tô màu: tiếng gieo vần)"),
  [(r"Nhận diện thể thơ và cách gieo vần", r"Đếm số chữ từng dòng (7-7-6-8) → đánh dấu các vị trí gieo vần → xác định nhịp → nêu tác dụng.",
    [(r"Chỉ ra đặc điểm thể thơ trong khổ: “Chàng thì đi cõi xa mưa gió / Thiếp thì về buồng cũ gối chăn / Đoái trông theo đã cách ngăn / Tuôn màu mây biếc trải ngàn núi xanh.”", [
      r"Số chữ: 7 – 7 – 6 – 8 ⇒ thể song thất lục bát.",
      r"Vần: “chăn” (cuối dòng 2) vần với “ngăn” (cuối dòng 3); “ngăn” vần với “ngàn” (chữ thứ 6 dòng 4).",
      r"Nhịp: hai dòng bảy chữ ngắt 3/4 (Chàng thì đi / cõi xa mưa gió); cặp lục bát nhịp chẵn.",
      r"Tác dụng: phép đối “chàng – thiếp”, “đi – về”, “cõi xa mưa gió – buồng cũ gối chăn” nhấn mạnh sự chia cắt, nhạc điệu da diết gợi nỗi buồn chia li.",
      r"Vậy khổ thơ viết theo thể song thất lục bát, vần và nhịp góp phần diễn tả tâm trạng sầu muộn của người chinh phụ."])]),
  ]),
 U(r"Nỗi niềm chinh phụ và Nỗi sầu oán của người cung nữ", [
   r"<i>Chinh phụ ngâm</i>: nguyên tác chữ Hán của <b>Đặng Trần Côn</b> (thế kỉ XVIII), bản diễn Nôm theo thể song thất lục bát tương truyền của <b>Đoàn Thị Điểm</b> (có ý kiến cho là của Phan Huy Ích). Tác phẩm thể hiện nỗi cô đơn, nhớ thương, khát khao hạnh phúc lứa đôi của người vợ có chồng ra trận, qua đó gián tiếp lên án chiến tranh phi nghĩa.",
   r"Đoạn trích <i>Nỗi niềm chinh phụ</i>: tâm trạng cô đơn, sầu muộn được khắc hoạ qua hành động lặp lại (dạo hiên vắng, rủ rèm), qua các hình ảnh ngọn đèn, bóng mình, tiếng gà, cây hoè, và qua những gắng gượng (gượng đốt hương, gượng soi gương, gượng gảy đàn) mà không thoát được nỗi sầu. Nghệ thuật <b>tả cảnh ngụ tình</b>, độc thoại nội tâm.",
   r"<i>Cung oán ngâm khúc</i> của <b>Nguyễn Gia Thiều</b> (1741–1798): lời người cung nữ tài sắc bị vua ruồng bỏ, sầu oán trước cảnh lạnh lẽo nơi cung cấm. Đoạn trích thể hiện nỗi cô đơn, buồn tủi, oán hận số phận và sự bạc bẽo; ngôn từ trau chuốt, nhiều hình ảnh ước lệ, phép đối, điệp từ.",
   r"Điểm chung: hai khúc ngâm đều là tiếng nói của người phụ nữ khát khao hạnh phúc trong xã hội phong kiến, mang giá trị nhân đạo sâu sắc.",
  ], tb([["Tiêu chí", "Chinh phụ ngâm", "Cung oán ngâm khúc"], ["Nhân vật", "người vợ lính", "người cung nữ"], ["Nỗi niềm", "cô đơn, nhớ chồng", "oán hận, tủi phận"], ["Nguyên nhân", "chiến tranh", "bị vua ruồng bỏ"], ["Nghệ thuật", "tả cảnh ngụ tình", "ngôn từ trau chuốt"]], [90, 130, 130], "So sánh hai khúc ngâm song thất lục bát"),
  [(r"Phân tích tâm trạng nhân vật trữ tình", r"Tìm từ ngữ, hình ảnh, hành động thể hiện tâm trạng → phân tích biện pháp nghệ thuật (đối, điệp, câu hỏi tu từ, tả cảnh ngụ tình) → khái quát tâm trạng → đánh giá.",
    [(r"Phân tích tâm trạng người chinh phụ qua chuỗi hành động “gượng” (gượng đốt hương, gượng soi gương, gượng gảy đàn) trong đoạn trích.", [
      r"Người chinh phụ tìm đến những việc quen thuộc của người phụ nữ khuê các để khuây khoả nỗi buồn.",
      r"Điệp từ “gượng” cho thấy mọi việc đều miễn cưỡng, không xuất phát từ niềm vui thật.",
      r"Kết quả: hương thì “mê mải”, gương thì “lệ châu chan”, dây đàn sợ đứt — mỗi hành động lại khơi sâu thêm nỗi sầu, nỗi lo về điềm chẳng lành.",
      r"Vậy chuỗi hành động “gượng” khắc hoạ nỗi cô đơn, sầu muộn không thể giải toả của người chinh phụ và niềm khát khao hạnh phúc lứa đôi."])]),
  ]),
 U(r"Tiếng Việt: chơi chữ, điệp thanh, điệp vần", [
   r"<b>Chơi chữ</b> là lợi dụng đặc sắc về âm, về nghĩa của từ để tạo sắc thái dí dỏm, hài hước hoặc hàm ý. Các lối chơi chữ: dùng từ đồng âm, từ gần âm, nói lái, điệp âm, dùng từ trái nghĩa / đồng nghĩa. Ví dụ: “Bà già đi chợ Cầu Đông / Bói xem một quẻ lấy chồng lợi chăng? / Thầy bói xem quẻ nói rằng: / Lợi thì có lợi nhưng răng không còn” (“lợi” đồng âm).",
   r"<b>Điệp thanh</b> là lặp lại các thanh cùng loại (bằng hoặc trắc) trong câu thơ để tạo hiệu quả âm thanh, gợi cảm xúc. Ví dụ dòng toàn thanh bằng gợi sự êm đềm, nhẹ nhàng, hoặc mênh mang, cô quạnh; nhiều thanh trắc gợi sự trúc trắc, khó khăn, dằn vặt.",
   r"<b>Điệp vần</b> là lặp lại những âm tiết có phần vần giống nhau để tạo nhạc điệu, nhấn mạnh hình ảnh, cảm xúc. Ví dụ: “Lơ thơ tơ liễu buông mành” (vần “ơ” lặp lại gợi sự mảnh mai, thưa thớt).",
  ], tr("Tu từ về âm", [("Chơi chữ", "đồng âm, nói lái"), ("Điệp thanh", "lặp bằng / trắc"), ("Điệp vần", "lặp phần vần")], "Ba biện pháp tu từ ngữ âm"),
  [(r"Chỉ ra và nêu tác dụng của chơi chữ, điệp thanh, điệp vần", r"Gọi tên biện pháp → chỉ rõ âm, thanh, vần được lặp hoặc từ được dùng đa nghĩa → tác dụng: tạo nhạc điệu / hài hước / nhấn mạnh tâm trạng.",
    [(r"Xác định biện pháp tu từ trong câu “Lơ thơ tơ liễu buông mành” (Nguyễn Gia Thiều) và nêu tác dụng.", [
      r"Các tiếng “lơ”, “thơ”, “tơ” cùng có vần “ơ” ⇒ biện pháp điệp vần.",
      r"Các tiếng phần lớn mang thanh bằng (lơ, thơ, tơ, buông, mành) ⇒ có thêm điệp thanh bằng.",
      r"Tác dụng: gợi hình ảnh những sợi liễu mảnh mai, thưa thớt, rủ xuống như tấm mành, tạo âm hưởng nhẹ, buồn, phù hợp tâm trạng hiu quạnh.",
      r"Vậy câu thơ dùng điệp vần, điệp thanh, tạo nhạc điệu và gợi tâm trạng cô đơn của nhân vật trữ tình."])]),
  ]),
 U(r"Viết: nghị luận phân tích một tác phẩm thơ. Nói và nghe: thảo luận", [
   r"Bài văn phân tích một tác phẩm thơ cần: giới thiệu tác giả, tác phẩm, nêu <b>ý kiến chung</b> về bài thơ; phân tích <b>nội dung</b> (chủ đề, cảm xúc, hình tượng nhân vật trữ tình) và <b>nghệ thuật</b> (thể thơ, vần, nhịp, hình ảnh, biện pháp tu từ) bằng <b>lí lẽ</b> và <b>bằng chứng</b> trích từ bài thơ; khẳng định giá trị tác phẩm.",
   r"Bố cục: <b>Mở bài</b> giới thiệu và nêu nhận định khái quát; <b>Thân bài</b> phân tích theo từng phương diện hoặc theo mạch bài thơ (mỗi luận điểm một đoạn); <b>Kết bài</b> khẳng định giá trị, nêu tác động đến người đọc.",
   r"<b>Thảo luận về một vấn đề đáng quan tâm</b>: xác định vấn đề (ví dụ: áp lực học tập, nghiện mạng xã hội), chuẩn bị ý kiến có lí lẽ, bằng chứng; trong khi thảo luận lắng nghe, tôn trọng ý kiến khác, phản hồi lịch sự; cuối cùng tổng hợp ý kiến, thống nhất giải pháp.",
  ], bx([("Mở bài", "nhận định chung"), ("Thân bài", "nội dung + NT"), ("Kết bài", "giá trị")], "Bố cục bài phân tích tác phẩm thơ", w=106),
  [(r"Lập dàn ý bài phân tích thơ", r"Đọc kĩ, xác định cảm xúc chủ đạo → chia mạch bài thơ → mỗi phần một luận điểm, có trích dẫn và phân tích nghệ thuật → đánh giá chung.",
    [(r"Lập dàn ý phân tích đoạn trích <i>Nỗi niềm chinh phụ</i>.", [
      r"#Mở bài",
      r"Giới thiệu <i>Chinh phụ ngâm</i> (Đặng Trần Côn, bản diễn Nôm tương truyền của Đoàn Thị Điểm) và đoạn trích: bức tranh tâm trạng cô đơn, sầu muộn của người chinh phụ.",
      r"#Thân bài",
      r"Luận điểm 1: nỗi cô đơn qua hành động lặp lại, bồn chồn (dạo hiên vắng, rủ rèm, ngóng tin) và hình ảnh ngọn đèn, cái bóng.",
      r"Luận điểm 2: nỗi sầu dằng dặc qua cảm nhận thời gian (khắc giờ đằng đẵng như niên, mối sầu dằng dặc tựa miền biển xa).",
      r"Luận điểm 3: những cố gắng “gượng” để thoát nỗi sầu nhưng bất lực.",
      r"Luận điểm 4: nghệ thuật — thể song thất lục bát, tả cảnh ngụ tình, điệp từ, so sánh, câu hỏi tu từ.",
      r"#Kết bài",
      r"Khẳng định giá trị nhân đạo: cảm thông với khát vọng hạnh phúc, gián tiếp tố cáo chiến tranh phong kiến.",
      r"Vậy dàn ý gồm các luận điểm theo mạch tâm trạng và một luận điểm về nghệ thuật, có trích dẫn làm bằng chứng."])]),
  ]),
 ]),
CH(r"Bài 3. Hồn nước nằm trong tiếng mẹ cha", [
  r"Đọc: <b>truyện thơ Nôm</b> — các đoạn trích <i>Truyện Kiều</i> (Nguyễn Du), <i>Lục Vân Tiên</i> (Nguyễn Đình Chiểu); thực hành đọc <i>Kiều ở lầu Ngưng Bích</i>.",
  r"Tiếng Việt: <b>chữ Nôm và chữ quốc ngữ</b>.",
  r"Viết: <b>bài văn nghị luận về một vấn đề cần giải quyết</b> (ví dụ: giữ gìn sự trong sáng của tiếng Việt).",
 ], [
 U(r"Truyện thơ Nôm và thể thơ lục bát", [
   r"<b>Truyện thơ Nôm</b> là tác phẩm tự sự bằng thơ (chủ yếu thể <b>lục bát</b>), viết bằng chữ Nôm, phát triển mạnh thế kỉ XVIII–XIX. Có truyện thơ Nôm bình dân (khuyết danh, như <i>Thạch Sanh</i>, <i>Tống Trân – Cúc Hoa</i>) và truyện thơ Nôm bác học (của trí thức, như <i>Truyện Kiều</i>, <i>Lục Vân Tiên</i>).",
   r"Đặc điểm: cốt truyện thường theo mô hình <b>gặp gỡ – chia li – đoàn tụ</b>; nhân vật phân tuyến thiện – ác; kết hợp kể chuyện với miêu tả, bộc lộ nội tâm; ngôn ngữ vừa ước lệ, điển cố vừa giàu chất dân gian.",
   r"<b>Luật lục bát</b>: một cặp gồm dòng 6 và dòng 8. Thanh: các chữ 2, 4, 6 lần lượt bằng – trắc – bằng (dòng 8: chữ 6, 8 cùng thanh bằng nhưng khác dấu, một ngang một huyền). Vần: chữ 6 dòng lục vần với chữ 6 dòng bát; chữ 8 dòng bát vần với chữ 6 dòng lục tiếp theo. Nhịp chẵn 2/2/2 là chủ yếu.",
  ], metre([6, 8, 6], [((1, 6), (2, 6)), ((2, 8), (3, 6))], ["dòng lục", "dòng bát", "dòng lục sau"], "Luật lục bát: B – T – B ở các chữ 2, 4, 6; nét màu nối tiếng gieo vần", marks={(1, 2): "B", (1, 4): "T", (1, 6): "B", (2, 2): "B", (2, 4): "T", (2, 6): "B", (2, 8): "B", (3, 2): "B", (3, 4): "T", (3, 6): "B"}),
  [(r"Nhận diện luật thơ lục bát", r"Đếm chữ → đánh dấu thanh các chữ 2, 4, 6 (8) → tìm cặp vần → chỉ ra nhịp.",
    [(r"Phân tích vần, luật trong hai dòng: “Trăm năm trong cõi người ta / Chữ tài chữ mệnh khéo là ghét nhau.” (Truyện Kiều)", [
      r"Dòng 6: chữ 2 “năm” (bằng), chữ 4 “cõi” (trắc), chữ 6 “ta” (bằng) ⇒ đúng luật B – T – B.",
      r"Dòng 8: chữ 2 “tài” (B), 4 “mệnh” (T), 6 “là” (B, thanh huyền), 8 “nhau” (B, thanh ngang) ⇒ chữ 6 và 8 khác dấu, đúng luật.",
      r"Vần: “ta” (chữ 6 dòng lục) vần với “là” (chữ 6 dòng bát) — vần lưng.",
      r"Vậy hai dòng thơ đúng luật lục bát, nhịp 2/2/2 và 2/2/2/2 tạo âm hưởng trầm lắng, suy tư."])]),
  ]),
 U(r"Truyện Kiều (Nguyễn Du) – các đoạn trích", [
   r"<b>Nguyễn Du</b> (1765–1820), hiệu Tố Như, quê Tiên Điền (Hà Tĩnh), là đại thi hào dân tộc. <i>Truyện Kiều</i> (tên chữ <i>Đoạn trường tân thanh</i>) gồm 3254 câu lục bát, dựa trên cốt truyện <i>Kim Vân Kiều truyện</i> (Thanh Tâm Tài Nhân, Trung Quốc) nhưng sáng tạo lớn về nghệ thuật và tư tưởng.",
   r"Cốt truyện ba phần: <b>gặp gỡ và đính ước</b> (Kiều – Kim Trọng); <b>gia biến và lưu lạc</b> (bán mình chuộc cha, mười lăm năm đoạn trường); <b>đoàn tụ</b>. Giá trị hiện thực: bức tranh xã hội bất công, đồng tiền chi phối; giá trị nhân đạo: cảm thông với số phận con người, ngợi ca tài sắc, khát vọng tình yêu, tự do, công lí.",
   r"Nghệ thuật: ngôn ngữ thơ trau chuốt, bút pháp <b>ước lệ tượng trưng</b> khi tả nhân vật chính diện, bút pháp tả thực khi tả nhân vật phản diện; nghệ thuật <b>tả cảnh ngụ tình</b>; miêu tả nội tâm tinh tế qua độc thoại.",
   r"<i>Kiều ở lầu Ngưng Bích</i> (câu 1033–1054): Kiều bị giam lỏng ở lầu Ngưng Bích; cảnh vật mênh mông, hoang vắng; Kiều nhớ Kim Trọng trước, nhớ cha mẹ sau; tám câu cuối dùng điệp ngữ “Buồn trông” với chuỗi hình ảnh từ xa đến gần, từ nhạt đến đậm, diễn tả nỗi buồn tăng dần, dự cảm bão tố cuộc đời.",
  ], tl([("Gặp gỡ", "đính ước Kim Trọng"), ("Gia biến", "bán mình chuộc cha"), ("Lưu lạc", "15 năm đoạn trường"), ("Đoàn tụ", "gặp lại gia đình")], "Ba phần cốt truyện Truyện Kiều"),
  [(r"Phân tích nghệ thuật tả cảnh ngụ tình", r"Liệt kê các hình ảnh cảnh vật → nhận xét màu sắc, âm thanh, chuyển động, trình tự → chỉ ra tâm trạng tương ứng → nêu tác dụng.",
    [(r"Phân tích tám câu thơ cuối đoạn <i>Kiều ở lầu Ngưng Bích</i> (bắt đầu bằng “Buồn trông cửa bể chiều hôm…”).", [
      r"Điệp ngữ “Buồn trông” mở đầu bốn cặp câu, như những đợt sóng lòng, nhấn mạnh nỗi buồn triền miên.",
      r"Hình ảnh: cánh buồm thấp thoáng xa xa (nỗi nhớ nhà, quê hương), cánh hoa trôi man mác (thân phận trôi nổi), nội cỏ rầu rầu (tương lai mờ mịt), gió cuốn mặt duềnh, tiếng sóng ầm ầm (nỗi lo sợ, dự cảm tai hoạ).",
      r"Trình tự: cảnh từ xa đến gần, màu sắc từ nhạt đến đậm, âm thanh từ tĩnh đến động ⇒ tâm trạng tăng dần từ buồn nhớ đến lo âu, hoảng sợ.",
      r"Câu hỏi tu từ (“Thuyền ai…”, “Hoa trôi… biết là về đâu?”) thể hiện sự bế tắc, cô đơn.",
      r"Vậy đoạn thơ là bức tranh tả cảnh ngụ tình đặc sắc: mỗi cảnh vật đều nhuốm tâm trạng buồn lo, tuyệt vọng của Thuý Kiều."])]),
  ]),
 U(r"Lục Vân Tiên (Nguyễn Đình Chiểu)", [
   r"<b>Nguyễn Đình Chiểu</b> (1822–1888), quê Gia Định, bị mù nhưng vẫn dạy học, bốc thuốc, sáng tác văn thơ yêu nước chống Pháp. <i>Truyện Lục Vân Tiên</i> là truyện thơ Nôm (khoảng hơn 2000 câu lục bát), mang tính chất truyện để <b>truyền dạy đạo lí</b>.",
   r"Nội dung: ca ngợi những con người trọng nghĩa khinh tài, giàu lòng nhân hậu, dám xả thân vì nghĩa (Lục Vân Tiên, Kiều Nguyệt Nga, ông Ngư, Hớn Minh…); phê phán kẻ bất nhân, bất nghĩa (Trịnh Hâm, Bùi Kiệm, Võ Công). Cốt truyện theo mô hình truyện truyền thống: người tốt gặp nạn – được giúp đỡ – kết cục có hậu.",
   r"Đoạn <i>Lục Vân Tiên đánh cướp cứu Kiều Nguyệt Nga</i>: Vân Tiên trên đường đi thi gặp bọn cướp Phong Lai, một mình xông vào đánh tan; từ chối lời mời đền ơn của Nguyệt Nga. Nhân vật hiện lên là người anh hùng hào hiệp, “nhớ câu kiến nghĩa bất vi / làm người thế ấy cũng phi anh hùng”. Ngôn ngữ mộc mạc, giàu màu sắc Nam Bộ; nhân vật bộc lộ qua hành động, lời nói.",
  ], tb([["Tiêu chí", "Truyện Kiều", "Lục Vân Tiên"], ["Tác giả", "Nguyễn Du", "Nguyễn Đình Chiểu"], ["Cách kể", "nặng miêu tả nội tâm", "nặng hành động"], ["Ngôn ngữ", "trau chuốt, bác học", "mộc mạc, Nam Bộ"], ["Tư tưởng", "nhân đạo", "đạo lí, nghĩa hiệp"]], [80, 135, 135], "So sánh hai truyện thơ Nôm bác học"),
  [(r"Phân tích nhân vật trong truyện thơ", r"Chỉ ra hành động, lời nói, cử chỉ trong đoạn trích → phẩm chất tương ứng → nghệ thuật xây dựng nhân vật → lí tưởng tác giả gửi gắm.",
    [(r"Qua đoạn trích đánh cướp, hãy nêu những phẩm chất của Lục Vân Tiên.", [
      r"Hành động: một mình “bẻ cây làm gậy” xông vào giữa bọn cướp đông người ⇒ dũng cảm, tài năng, vì nghĩa quên thân.",
      r"Lời nói với Nguyệt Nga: ân cần hỏi han, khước từ lễ vật đền ơn, cho rằng làm việc nghĩa là bổn phận ⇒ trọng nghĩa khinh tài, khiêm nhường.",
      r"Cử chỉ giữ lễ: không để hai cô gái ra khỏi xe để giữ đúng lễ nghĩa ⇒ người quân tử chính trực.",
      r"Vậy Lục Vân Tiên là hình mẫu người anh hùng nghĩa hiệp, thể hiện lí tưởng đạo đức của Nguyễn Đình Chiểu."])]),
  ]),
 U(r"Tiếng Việt: chữ Nôm và chữ quốc ngữ", [
   r"<b>Chữ Nôm</b> là hệ thống chữ viết do người Việt sáng tạo trên cơ sở chữ Hán để ghi âm tiếng Việt, hình thành khoảng thế kỉ X–XIII. Nhiều chữ Nôm được ghép từ một bộ phận chỉ âm và một bộ phận chỉ nghĩa. Chữ Nôm giúp ghi lại những kiệt tác như <i>Truyện Kiều</i>, thơ Hồ Xuân Hương, <i>Quốc âm thi tập</i> (Nguyễn Trãi).",
   r"<b>Chữ quốc ngữ</b> là chữ viết dùng chữ cái Latinh để ghi âm tiếng Việt, được các giáo sĩ phương Tây cùng người Việt xây dựng từ thế kỉ XVII; cuốn <i>Từ điển Việt – Bồ – La</i> (1651) của A-lếch-xăng đơ Rốt là cột mốc quan trọng. Đầu thế kỉ XX, chữ quốc ngữ được phổ biến rộng rãi và trở thành chữ viết chính thức.",
   r"Ưu điểm của chữ quốc ngữ: ghi âm, dễ học, dễ viết, góp phần phổ cập giáo dục. Ý nghĩa: chữ Nôm thể hiện ý thức tự chủ văn hoá; chữ quốc ngữ giúp tiếng Việt phát triển mạnh mẽ. Giữ gìn sự trong sáng của tiếng Việt là trách nhiệm của mỗi người.",
  ], tl([("TK X–XIII", "chữ Nôm hình thành"), ("TK XV–XIX", "văn học chữ Nôm"), ("1651", "từ điển Việt–Bồ–La"), ("Đầu TK XX", "quốc ngữ phổ biến")], "Lược sử chữ viết tiếng Việt"),
  [(r"Trình bày hiểu biết về chữ viết", r"Nêu khái niệm → thời gian hình thành → đặc điểm cấu tạo → vai trò, ý nghĩa.",
    [(r"Vì sao nói chữ Nôm thể hiện ý thức độc lập, tự chủ của dân tộc?", [
      r"Chữ Nôm do người Việt tự sáng tạo để ghi lại chính tiếng nói của mình, không phụ thuộc hoàn toàn vào chữ Hán.",
      r"Nhờ chữ Nôm, văn học viết bằng tiếng Việt phát triển rực rỡ (Nguyễn Trãi, Nguyễn Du, Hồ Xuân Hương…).",
      r"Việc dùng chữ Nôm trong văn chương, có lúc trong hành chính (thời Tây Sơn) khẳng định giá trị tiếng Việt.",
      r"Vậy chữ Nôm là minh chứng cho ý thức tự chủ văn hoá và tinh thần dân tộc của người Việt."])]),
  ]),
 U(r"Viết: nghị luận về một vấn đề cần giải quyết", [
   r"Đây là kiểu bài nghị luận xã hội nêu một <b>vấn đề</b> đang tồn tại trong đời sống (của học sinh, gia đình, cộng đồng), phân tích <b>thực trạng</b>, <b>nguyên nhân</b>, <b>hậu quả</b> và đề xuất <b>giải pháp</b> khả thi.",
   r"Yêu cầu: vấn đề rõ ràng, có thật; lí lẽ chặt chẽ, bằng chứng tiêu biểu, đáng tin cậy; giải pháp cụ thể, phù hợp với đối tượng thực hiện; có thể nêu và bác bỏ ý kiến trái chiều.",
   r"Bố cục: <b>Mở bài</b> nêu vấn đề và ý kiến chung; <b>Thân bài</b> thực trạng → nguyên nhân (chủ quan, khách quan) → tác hại → giải pháp (từ phía cá nhân, gia đình, nhà trường, xã hội); <b>Kết bài</b> khẳng định ý nghĩa của việc giải quyết vấn đề, lời kêu gọi.",
  ], bx([("Thực trạng", "biểu hiện"), ("Nguyên nhân", "vì sao"), ("Giải pháp", "làm gì")], "Trục lập luận bài nghị luận về vấn đề cần giải quyết", w=106),
  [(r"Lập dàn ý", r"Đặt câu hỏi: Vấn đề là gì? Biểu hiện ra sao? Do đâu? Tác hại? Giải quyết bằng cách nào? Ai làm?",
    [(r"Lập dàn ý bài nghị luận: “Hiện tượng dùng tiếng Việt pha tạp, viết tắt tuỳ tiện của giới trẻ trên mạng xã hội”.", [
      r"#Mở bài",
      r"Tiếng Việt là tài sản quý; hiện nay nhiều bạn trẻ dùng tiếng Việt pha tạp, viết tắt tuỳ tiện trên mạng — vấn đề cần được giải quyết.",
      r"#Thân bài",
      r"Thực trạng: chêm tiếng nước ngoài không cần thiết, viết sai chính tả có chủ ý, dùng kí hiệu khó hiểu, thói quen này lan sang bài viết ở trường.",
      r"Nguyên nhân: muốn thể hiện cá tính, chạy theo trào lưu; thiếu ý thức giữ gìn tiếng Việt; thiếu sự định hướng.",
      r"Tác hại: làm mất sự trong sáng của tiếng Việt, gây khó hiểu, ảnh hưởng kĩ năng viết chuẩn.",
      r"Giải pháp: mỗi bạn trẻ tự rèn cách dùng từ chuẩn; nhà trường tổ chức hoạt động tôn vinh tiếng Việt; gia đình, truyền thông định hướng.",
      r"#Kết bài",
      r"Giữ gìn sự trong sáng của tiếng Việt là giữ gìn bản sắc dân tộc; kêu gọi hành động từ hôm nay.",
      r"Vậy dàn ý đi theo trình tự thực trạng – nguyên nhân – tác hại – giải pháp, có bằng chứng cụ thể."])]),
  ]),
 ]),
CH(r"Bài 4. Khám phá vẻ đẹp văn chương", [
  r"Đọc: <b>văn bản nghị luận văn học</b> — luận đề, luận điểm, lí lẽ, bằng chứng; cách tác giả phân tích một tác phẩm.",
  r"Tiếng Việt: <b>một số lưu ý về cách tham khảo, trích dẫn tài liệu</b>.",
  r"Viết: <b>bài văn nghị luận phân tích một tác phẩm truyện</b>. Nói và nghe: <b>trình bày ý kiến về một tác phẩm văn học</b>.",
 ], [
 U(r"Văn bản nghị luận văn học", [
   r"<b>Văn bản nghị luận văn học</b> bàn về một tác phẩm, một tác giả, một hiện tượng văn học. Hệ thống: <b>luận đề</b> (vấn đề chính) → <b>luận điểm</b> (các ý triển khai) → <b>lí lẽ</b> (lời giải thích, phân tích) và <b>bằng chứng</b> (dẫn chứng từ tác phẩm: chi tiết, câu thơ, câu văn).",
   r"Đặc điểm: vừa có tính lập luận chặt chẽ, vừa giàu cảm xúc và khả năng cảm thụ; người viết thường kết hợp phân tích với so sánh, đánh giá. Cách mở đầu có thể đi từ trải nghiệm đọc, từ nhận định của người khác hoặc từ đặc điểm của thời đại.",
   r"Khi đọc văn bản nghị luận văn học cần: xác định luận đề qua nhan đề, phần mở đầu; tìm luận điểm của từng đoạn; nhận xét cách sắp xếp luận điểm; đánh giá tính thuyết phục của lí lẽ, bằng chứng; chỉ ra thái độ, tình cảm của người viết.",
  ], S(360, 130, R(120, 10, 120, 28, "s f1", 8), T(180, 29, "Luận đề", "t b"), *[L(180, 38, x, 56, "s") for x in (70, 180, 290)],
       *[R(x - 50, 56, 100, 26, "s f2", 8) + T(x, 74, "Luận điểm " + str(i + 1), "t sm b") + L(x, 82, x, 96, "s") + R(x - 56, 96, 112, 26, "s", 8) + T(x, 113, "lí lẽ + bằng chứng", "t sm") for i, x in enumerate((70, 180, 290))], cap="Hệ thống luận đề – luận điểm – lí lẽ, bằng chứng"),
  [(r"Xác định luận đề, luận điểm, lí lẽ, bằng chứng", r"Đọc nhan đề, đoạn mở → luận đề; tìm câu chủ đề mỗi đoạn → luận điểm; phân biệt lời giải thích (lí lẽ) và câu trích từ tác phẩm (bằng chứng).",
    [(r"Đoạn văn: “Cảnh ở lầu Ngưng Bích không chỉ là cảnh thực mà còn là cảnh tâm trạng. Câu thơ ‘Buồn trông ngọn nước mới sa / Hoa trôi man mác biết là về đâu?’ gợi thân phận trôi nổi của Kiều; cánh hoa lìa cành, trôi theo dòng nước cũng như nàng bị cuốn khỏi gia đình.” Hãy chỉ ra luận điểm, lí lẽ, bằng chứng.", [
      r"Luận điểm: cảnh ở lầu Ngưng Bích vừa là cảnh thực vừa là cảnh tâm trạng.",
      r"Bằng chứng: hai câu thơ “Buồn trông ngọn nước mới sa / Hoa trôi man mác biết là về đâu?”.",
      r"Lí lẽ: hình ảnh hoa trôi gợi thân phận trôi nổi, Kiều bị cuốn khỏi gia đình như cánh hoa lìa cành.",
      r"Vậy đoạn văn có đủ luận điểm (câu đầu), bằng chứng (câu thơ trích) và lí lẽ (phần giải thích ý nghĩa hình ảnh)."])]),
  ]),
 U(r"Tiếng Việt: tham khảo, trích dẫn tài liệu", [
   r"<b>Trích dẫn trực tiếp</b>: dẫn nguyên văn lời, ý của người khác, đặt trong dấu ngoặc kép, ghi rõ nguồn (tác giả, tên tài liệu, năm xuất bản, trang). <b>Trích dẫn gián tiếp</b>: diễn đạt lại ý bằng lời của mình, không dùng ngoặc kép nhưng vẫn ghi nguồn.",
   r"Khi tham khảo tài liệu: chọn nguồn đáng tin cậy (sách, tạp chí chuyên ngành, trang web chính thống); ghi lại thông tin tài liệu; lập danh mục <b>tài liệu tham khảo</b> cuối bài theo thứ tự thống nhất (tên tác giả – năm – tên tài liệu – nhà xuất bản – nơi xuất bản).",
   r"Lưu ý: sử dụng ý tưởng, câu chữ của người khác mà không ghi nguồn là <b>đạo văn</b>, vi phạm đạo đức và bản quyền. Không lạm dụng trích dẫn quá dài; trích dẫn phải chính xác, phục vụ cho luận điểm.",
  ], tb([["Cách dẫn", "Dấu hiệu", "Ghi nguồn"], ["Trực tiếp", "nguyên văn, ngoặc kép", "bắt buộc"], ["Gián tiếp", "diễn đạt lại ý", "bắt buộc"], ["Không ghi nguồn", "đạo văn", "vi phạm"]], [100, 150, 90], "Trích dẫn tài liệu"),
  [(r"Trích dẫn đúng quy cách", r"Xác định dẫn nguyên văn hay diễn ý → dùng dấu câu phù hợp → ghi nguồn đầy đủ → kiểm tra trích dẫn có phục vụ luận điểm.",
    [(r"Chuyển ý sau thành câu trích dẫn trực tiếp và gián tiếp: Hoài Thanh viết trong <i>Ý nghĩa văn chương</i> rằng nguồn gốc cốt yếu của văn chương là lòng thương người và rộng ra thương muôn vật, muôn loài.", [
      r"Trực tiếp: Hoài Thanh khẳng định: “Nguồn gốc cốt yếu của văn chương là lòng thương người và rộng ra thương cả muôn vật, muôn loài.” (<i>Ý nghĩa văn chương</i>).",
      r"Gián tiếp: Theo Hoài Thanh, trong <i>Ý nghĩa văn chương</i>, văn chương bắt nguồn chủ yếu từ tình yêu thương con người và muôn loài.",
      r"Cả hai cách đều ghi rõ tác giả và tên văn bản.",
      r"Vậy dẫn trực tiếp giữ nguyên văn trong ngoặc kép, dẫn gián tiếp diễn đạt lại ý; cả hai đều phải ghi nguồn."])]),
  ]),
 U(r"Viết: phân tích một tác phẩm truyện. Nói và nghe: trình bày ý kiến về tác phẩm", [
   r"Bài văn phân tích tác phẩm truyện cần: giới thiệu tác giả, tác phẩm; nêu <b>chủ đề</b>; phân tích những nét đặc sắc về <b>nội dung</b> (nhân vật, sự việc, thông điệp) và <b>nghệ thuật</b> (cốt truyện, tình huống, ngôi kể, điểm nhìn, chi tiết, ngôn ngữ); đánh giá ý nghĩa tác phẩm.",
   r"Luận điểm nên đi theo khía cạnh: tình huống truyện → nhân vật chính → chi tiết đặc sắc → nghệ thuật trần thuật → giá trị. Mỗi luận điểm cần trích dẫn bằng chứng và phân tích tác dụng, tránh kể lại truyện dài dòng.",
   r"Khi <b>trình bày ý kiến về một tác phẩm</b>: nêu rõ ý kiến (đồng tình/không đồng tình với một nhận định), đưa lí lẽ và bằng chứng từ tác phẩm; dùng phương tiện hỗ trợ (sơ đồ, hình ảnh); giọng nói rõ ràng, tương tác với người nghe.",
  ], bx([("Tình huống", "nút thắt"), ("Nhân vật", "tính cách"), ("Nghệ thuật", "ngôi kể, chi tiết")], "Các khía cạnh phân tích tác phẩm truyện", w=106),
  [(r"Lập dàn ý phân tích tác phẩm truyện", r"Tóm tắt nhanh → xác định chủ đề → chọn 3–4 khía cạnh nổi bật làm luận điểm → tìm bằng chứng cho mỗi luận điểm → kết luận.",
    [(r"Lập dàn ý phân tích truyện <i>Dế chọi</i> (Bồ Tùng Linh).", [
      r"#Mở bài",
      r"Giới thiệu Bồ Tùng Linh, <i>Liêu trai chí dị</i>; <i>Dế chọi</i> là câu chuyện kì ảo phê phán thói xa hoa của vua quan.",
      r"#Thân bài",
      r"Luận điểm 1: bối cảnh và tình huống truyện — lệnh nộp dế khiến gia đình Thành lâm vào cảnh khốn cùng.",
      r"Luận điểm 2: nhân vật Thành Danh — hiền lành, nhẫn nhục, bất lực trước quyền lực.",
      r"Luận điểm 3: chi tiết kì ảo hồn con hoá dế — đỉnh điểm bi kịch và sự cứu rỗi đầy cay đắng.",
      r"Luận điểm 4: nghệ thuật — kết hợp thực và ảo, kết thúc “có hậu” mang ý mỉa mai.",
      r"#Kết bài",
      r"Khẳng định giá trị phê phán và nhân đạo của truyện.",
      r"Vậy dàn ý có bốn luận điểm từ tình huống, nhân vật, chi tiết kì ảo đến nghệ thuật."])]),
  ]),
 ]),
CH(r"Bài 5. Đối diện nỗi đau", [
  r"Đọc: <b>bi kịch</b> — <i>Lơ Xít</i> (trích, Pi-e Coóc-nây); xung đột, hành động, lời thoại, nhân vật bi kịch.",
  r"Tiếng Việt: <b>câu rút gọn và câu đặc biệt</b>.",
  r"Viết: <b>bài văn nghị luận về một vấn đề trong đời sống</b>. Nói và nghe: <b>thảo luận về danh dự và bổn phận</b>.",
 ], [
 U(r"Bi kịch: đặc điểm thể loại", [
   r"<b>Bi kịch</b> là thể loại kịch phản ánh những <b>xung đột gay gắt, không thể điều hoà</b> giữa khát vọng cao đẹp của nhân vật với hiện thực hoặc giữa các giá trị trong chính nhân vật, thường dẫn đến kết cục đau thương (thất bại, cái chết) nhưng gợi lên sự cảm phục, xót thương.",
   r"Các yếu tố: <b>xung đột</b> (ngoại tâm và nội tâm); <b>hành động</b> kịch dồn dập; <b>nhân vật bi kịch</b> có phẩm chất cao đẹp nhưng mắc vào tình thế không lối thoát; <b>lời thoại</b> (đối thoại, độc thoại, bàng thoại) trang trọng; <b>chỉ dẫn sân khấu</b> (lời chú thích về hành động, bối cảnh).",
   r"Bi kịch cổ điển Pháp thế kỉ XVII tuân thủ <b>quy tắc tam duy nhất</b>: duy nhất về thời gian (trong một ngày), địa điểm (một nơi), hành động (một cốt truyện chính). Ý nghĩa: giúp người xem “thanh lọc” cảm xúc, suy ngẫm về giá trị con người.",
  ], tr("Bi kịch", [("Xung đột", "không điều hoà"), ("Nhân vật", "cao đẹp, bế tắc"), ("Lời thoại", "đối, độc thoại")], "Đặc điểm của bi kịch"),
  [(r"Xác định xung đột và nhân vật bi kịch", r"Tìm hai lực lượng / hai giá trị đối lập → xác định nhân vật chịu xung đột → chỉ ra lựa chọn của nhân vật và hệ quả → ý nghĩa.",
    [(r"Xác định xung đột chính trong vở <i>Lơ Xít</i>.", [
      r"Rô-đri-gơ yêu Si-men, nhưng cha của Si-men (bá tước Gooc-mát) xúc phạm cha của Rô-đri-gơ (Đông Đi-e-gơ).",
      r"Danh dự gia đình buộc Rô-đri-gơ phải đấu kiếm với cha người yêu; còn Si-men, sau cái chết của cha, phải đòi trừng phạt người mình yêu.",
      r"Xung đột: giữa <b>tình yêu</b> và <b>danh dự, bổn phận</b> — diễn ra trong nội tâm cả hai nhân vật.",
      r"Vậy xung đột chính của <i>Lơ Xít</i> là xung đột nội tâm giữa tình yêu cá nhân và danh dự, bổn phận gia đình."])]),
  ]),
 U(r"Lơ Xít (Pi-e Coóc-nây)", [
   r"<b>Pi-e Coóc-nây</b> (Pierre Corneille, 1606–1684) là nhà viết kịch cổ điển Pháp, được coi là “cha đẻ của bi kịch cổ điển Pháp”. <i>Lơ Xít</i> (<i>Le Cid</i>, 1637) dựa trên truyền thuyết Tây Ban Nha về người anh hùng Rô-đri-gơ, sau được tôn là “Xít” (vị chúa tể).",
   r"Đoạn trích tiêu biểu cho cuộc đối thoại giữa Rô-đri-gơ và Si-men sau khi Rô-đri-gơ giết bá tước để bảo vệ danh dự cha. Hai người vẫn yêu nhau tha thiết nhưng mỗi người đều chọn làm tròn bổn phận: Rô-đri-gơ sẵn sàng chết dưới tay Si-men; Si-men không thể giết người mình yêu nhưng vẫn phải đòi công lí cho cha.",
   r"Ý nghĩa: ca ngợi những con người đặt danh dự, bổn phận lên trên tình cảm cá nhân, có ý chí mạnh mẽ; cho thấy nỗi đau của con người khi phải lựa chọn. Nghệ thuật: lời thoại giàu chất trữ tình và lập luận, đối đáp sắc sảo, xung đột nội tâm được đẩy lên cao trào.",
  ], S(360, 130, R(20, 20, 120, 44, "s f1", 8), T(80, 40, "Tình yêu", "t b"), T(80, 56, "Rô-đri-gơ ↔ Si-men", "t sm"),
       R(220, 20, 120, 44, "s f2", 8), T(280, 40, "Danh dự", "t b"), T(280, 56, "bổn phận với cha", "t sm"),
       Ar(140, 42, 218, 42, "s a"), Ar(220, 42, 142, 42, "s a"), T(180, 34, "xung đột", "t sm a"),
       R(100, 86, 160, 34, "s", 8), T(180, 108, "lựa chọn đau đớn", "t b"), L(180, 64, 180, 86, "s d"), cap="Xung đột bi kịch trong Lơ Xít"),
  [(r"Phân tích lời thoại nhân vật", r"Xác định ai nói, nói với ai, trong hoàn cảnh nào → nội dung lời thoại → tâm trạng, tính cách bộc lộ → tác dụng với xung đột.",
    [(r"Vì sao Si-men vừa đòi trừng phạt Rô-đri-gơ vừa không muốn chàng chết?", [
      r"Si-men là con gái của bá tước — bổn phận buộc nàng phải đòi công lí cho cha.",
      r"Đồng thời nàng vẫn yêu Rô-đri-gơ và thấu hiểu chàng hành động vì danh dự gia đình.",
      r"Lời thoại của nàng vì thế đầy giằng xé: lí trí đòi trả thù, trái tim mong người yêu được sống.",
      r"Vậy thái độ mâu thuẫn của Si-men chính là biểu hiện của xung đột bi kịch giữa tình yêu và bổn phận."])]),
  ]),
 U(r"Tiếng Việt: câu rút gọn và câu đặc biệt", [
   r"<b>Câu rút gọn</b> là câu bị lược bỏ một số thành phần (chủ ngữ, vị ngữ hoặc cả hai) nhưng vẫn hiểu được nhờ ngữ cảnh. Tác dụng: câu gọn hơn, tránh lặp, thông tin nhanh; hoặc ngụ ý hành động chung cho mọi người (“Học, học nữa, học mãi.”).",
   r"<b>Câu đặc biệt</b> là câu không cấu tạo theo mô hình chủ ngữ – vị ngữ. Tác dụng: nêu thời gian, nơi chốn (“Đêm. Trăng sáng.”); liệt kê, thông báo sự tồn tại của sự vật (“Tiếng sóng. Tiếng gió.”); bộc lộ cảm xúc (“Trời ơi!”); gọi đáp (“Lan ơi!”).",
   r"Phân biệt: câu rút gọn có thể khôi phục thành phần bị lược; câu đặc biệt vốn không có cấu trúc chủ – vị nên không khôi phục được. Lưu ý: không lạm dụng câu rút gọn làm câu khó hiểu hoặc thiếu lễ độ (khi nói với người trên).",
  ], tb([["Loại câu", "Đặc điểm", "Ví dụ"], ["Câu rút gọn", "lược bỏ CN / VN", "– Đi đâu đấy? – Đi học."], ["Câu đặc biệt", "không có CN – VN", "Mùa xuân. Hoa đào nở."]], [100, 130, 160], "Phân biệt câu rút gọn và câu đặc biệt", rh=24),
  [(r"Nhận diện và nêu tác dụng", r"Thử tìm chủ ngữ, vị ngữ: khôi phục được thành phần bị lược → câu rút gọn; không có cấu trúc C–V → câu đặc biệt; nêu tác dụng theo ngữ cảnh.",
    [(r"Xác định câu rút gọn, câu đặc biệt và tác dụng: “Một đêm mùa đông. Gió bấc rít từng cơn. Chàng trai vẫn ngồi bên bếp lửa. Chờ đợi. Hi vọng.”", [
      r"“Một đêm mùa đông.” — câu đặc biệt, xác định thời gian.",
      r"“Gió bấc rít từng cơn.”, “Chàng trai vẫn ngồi bên bếp lửa.” — câu bình thường có đủ C–V.",
      r"“Chờ đợi.”, “Hi vọng.” — câu rút gọn (lược chủ ngữ “chàng trai”), nhấn mạnh trạng thái tâm lí, tạo nhịp chậm, ngắt quãng.",
      r"Vậy đoạn văn có một câu đặc biệt nêu thời gian và hai câu rút gọn nhấn mạnh tâm trạng nhân vật."])]),
  ]),
 U(r"Viết: nghị luận về một vấn đề trong đời sống. Nói và nghe: danh dự và bổn phận", [
   r"Bài nghị luận về một vấn đề trong đời sống (tư tưởng, đạo lí hoặc hiện tượng xã hội) cần: <b>giải thích</b> vấn đề; <b>bàn luận</b> các mặt (biểu hiện, ý nghĩa / tác hại, nguyên nhân); <b>phản đề</b> (bác bỏ quan niệm sai); <b>bài học nhận thức và hành động</b>.",
   r"Bằng chứng cần lấy từ đời sống thực tế, sách báo, tấm gương tiêu biểu; có thể liên hệ tác phẩm văn học (như <i>Lơ Xít</i>) để soi chiếu vấn đề.",
   r"<b>Thảo luận về danh dự và bổn phận</b>: mỗi nhóm chuẩn bị ý kiến về câu hỏi “Danh dự và bổn phận có ý nghĩa thế nào với mỗi người hôm nay?”; trình bày ngắn gọn, lắng nghe, chất vấn lịch sự, ghi biên bản, tổng hợp kết luận.",
  ], bx([("Giải thích", "là gì"), ("Bàn luận", "vì sao, ra sao"), ("Bài học", "hành động")], "Các bước nghị luận về vấn đề đời sống", w=106),
  [(r"Lập dàn ý nghị luận tư tưởng, đạo lí", r"Giải thích từ khoá → khẳng định đúng/sai → phân tích biểu hiện, ý nghĩa → phản đề → bài học.",
    [(r"Lập dàn ý: “Suy nghĩ về ý thức giữ gìn danh dự của người trẻ hôm nay”.", [
      r"#Mở bài",
      r"Danh dự là giá trị tinh thần quý giá; giữ gìn danh dự là điều mỗi người trẻ cần ý thức.",
      r"#Thân bài",
      r"Giải thích: danh dự là sự tôn trọng, đánh giá tốt của xã hội dành cho một người nhờ phẩm chất, việc làm đúng đắn.",
      r"Biểu hiện: trung thực trong học tập, giữ lời hứa, dám nhận lỗi, không làm điều sai trái.",
      r"Ý nghĩa: được mọi người tin yêu, tôn trọng; tạo động lực sống tốt; xây dựng xã hội lành mạnh.",
      r"Phản đề: phê phán lối sống bất chấp danh dự vì lợi ích, “sĩ diện” sai cách (che giấu lỗi lầm).",
      r"#Kết bài",
      r"Bài học: mỗi học sinh rèn sự trung thực, có trách nhiệm để giữ gìn danh dự bản thân và gia đình.",
      r"Vậy dàn ý gồm giải thích, biểu hiện, ý nghĩa, phản đề và bài học hành động."])]),
  ]),
 ]),
CH(r"Ôn tập học kì I", [
  r"Hệ thống thể loại học kì I: truyện truyền kì, thơ song thất lục bát, truyện thơ Nôm, văn bản nghị luận văn học, bi kịch.",
  r"Kiến thức tiếng Việt: điển tích – điển cố, yếu tố Hán Việt, chơi chữ – điệp thanh – điệp vần, chữ Nôm – chữ quốc ngữ, trích dẫn tài liệu, câu rút gọn – câu đặc biệt.",
 ], [
 U(r"Ôn tập học kì I: hệ thống thể loại và tiếng Việt", [
   r"<b>Đọc</b>: truyện truyền kì (yếu tố kì ảo, nhân vật, chủ đề); thơ song thất lục bát (vần, nhịp, tâm trạng); truyện thơ Nôm (cốt truyện, nhân vật, lục bát, tả cảnh ngụ tình); nghị luận văn học (luận đề, luận điểm, lí lẽ, bằng chứng); bi kịch (xung đột, lời thoại).",
   r"<b>Viết</b>: truyện kể sáng tạo; phân tích tác phẩm thơ; nghị luận về vấn đề cần giải quyết; phân tích tác phẩm truyện; nghị luận về vấn đề đời sống.",
   r"Cách làm bài đọc hiểu với văn bản mới: xác định thể loại → nhận diện đặc điểm thể loại trong văn bản → trả lời câu hỏi về nội dung, nghệ thuật → liên hệ thông điệp. Câu hỏi tiếng Việt thường yêu cầu: nhận diện hiện tượng + nêu tác dụng trong ngữ cảnh.",
  ], tb([["Thể loại", "Tác phẩm tiêu biểu", "Trọng tâm"], ["Truyền kì", "Người con gái Nam Xương", "yếu tố kì ảo"], ["Song thất lục bát", "Chinh phụ ngâm", "vần, nhịp, tâm trạng"], ["Truyện thơ Nôm", "Truyện Kiều", "tả cảnh ngụ tình"], ["Bi kịch", "Lơ Xít", "xung đột"]], [100, 150, 120], "Bảng ôn tập thể loại học kì I"),
  [(r"Nhận diện thể loại văn bản lạ", r"Dựa vào hình thức (văn xuôi/thơ/kịch, số chữ mỗi dòng) và yếu tố nội dung (kì ảo, xung đột, lập luận) để gọi tên thể loại.",
    [(r"Xác định thể loại: a) Văn bản chữ Hán thời trung đại kể chuyện người học trò lạc vào cõi tiên rồi trở về trần thế; b) Khúc ngâm mỗi khổ 4 dòng 7-7-6-8 chữ; c) Văn bản có các nhân vật đối thoại, lời chỉ dẫn sân khấu, nhân vật phải chọn giữa tình yêu và bổn phận.", [
      r"a) Có yếu tố kì ảo (cõi tiên), viết thời trung đại bằng chữ Hán ⇒ truyện truyền kì.",
      r"b) Khổ 7-7-6-8 ⇒ thơ song thất lục bát.",
      r"c) Có đối thoại, chỉ dẫn sân khấu, xung đột không thể điều hoà ⇒ bi kịch.",
      r"Vậy a là truyện truyền kì, b là thơ song thất lục bát, c là bi kịch."])]),
  ]),
 ]),
CH(r"Bài 6. Giải mã những bí mật", [
  r"Đọc: <b>truyện trinh thám</b> — <i>Ba chàng sinh viên</i> (A. Cô-nan Đoi), <i>Bài hát đồng sáu xu</i> (A. Crít-xti); đọc kết nối <i>Phạm Xuân Ẩn – tên người như cuộc đời</i>.",
  r"Tiếng Việt: <b>câu ghép và các kiểu quan hệ giữa các vế câu ghép</b>.",
  r"Viết: <b>truyện kể sáng tạo mô phỏng truyện trinh thám</b>. Nói và nghe: <b>giới thiệu một cuốn sách / truyện trinh thám</b>.",
 ], [
 U(r"Truyện trinh thám: đặc điểm thể loại", [
   r"<b>Truyện trinh thám</b> là loại truyện kể về quá trình điều tra, khám phá một vụ án hay một bí ẩn (thường là trộm cắp, giết người) và tìm ra thủ phạm, sự thật. Thể loại phát triển mạnh từ thế kỉ XIX với E. A. Pô, A. Cô-nan Đoi, A. Crít-xti.",
   r"Đặc điểm: <b>cốt truyện</b> xoay quanh vụ án — có bí ẩn, manh mối, giả thuyết, suy luận và lời giải bất ngờ; <b>nhân vật</b> gồm thám tử (thông minh, quan sát tinh tường, suy luận logic), người trợ giúp (thường là người kể chuyện, như bác sĩ Oát-xơn), nghi phạm, nạn nhân, thủ phạm; <b>chi tiết</b> manh mối được cài cắm kín đáo.",
   r"<b>Ngôi kể và điểm nhìn</b>: thường kể ở ngôi thứ nhất qua lời người trợ giúp, giúp giữ bí mật suy nghĩ của thám tử đến cuối truyện, tạo sự hồi hộp. Trình tự thường gặp: vụ án xảy ra → điều tra, thu thập manh mối → loại trừ nghi phạm → công bố lời giải, giải thích quá trình suy luận.",
  ], tl([("Vụ án", "bí ẩn xảy ra"), ("Manh mối", "quan sát, thu thập"), ("Suy luận", "loại trừ nghi phạm"), ("Lời giải", "bất ngờ, hợp lí")], "Mạch cốt truyện trinh thám"),
  [(r"Nhận diện các yếu tố trinh thám", r"Tìm: vụ án là gì → ai điều tra → các manh mối → các nghi phạm → lời giải; nhận xét ngôi kể và tác dụng.",
    [(r"Vì sao truyện về Sơ-lốc Hôm thường được kể bằng lời bác sĩ Oát-xơn?", [
      r"Oát-xơn là người đồng hành, chứng kiến quá trình điều tra nên kể lại được chân thực.",
      r"Oát-xơn không biết suy nghĩ của Hôm ⇒ người đọc cũng chỉ thấy manh mối như Oát-xơn, bí mật được giữ đến cuối.",
      r"Sự ngạc nhiên, thán phục của Oát-xơn làm nổi bật tài năng của thám tử.",
      r"Vậy ngôi kể thứ nhất qua lời Oát-xơn vừa tạo độ tin cậy vừa duy trì sự hồi hộp, tôn vinh tài suy luận của Hôm."])]),
  ]),
 U(r"Ba chàng sinh viên và các văn bản cùng chủ đề", [
   r"<i>Ba chàng sinh viên</i> là một truyện về thám tử Sơ-lốc Hôm của <b>A-thơ Cô-nan Đoi</b> (1859–1930, nhà văn Anh). Vụ việc: ở một trường đại học, bản in thử đề thi tiếng Hy Lạp của một giáo sư bị ai đó lẻn vào phòng xem trộm trước ngày thi; nghi phạm là ba sinh viên ở cùng toà nhà và người hầu phòng.",
   r"Hôm quan sát tỉ mỉ dấu vết trong phòng (vết rạch trên mặt bàn, những mẩu đất sét nhỏ, vị trí cửa sổ), kết hợp với hiểu biết về thói quen, chiều cao của từng sinh viên, từ đó loại trừ dần và tìm ra thủ phạm là một sinh viên chơi thể thao; người này cuối cùng nhận lỗi và chọn con đường làm lại. Truyện đề cao <b>sự quan sát, suy luận logic</b> và ý nghĩa của trung thực.",
   r"<i>Bài hát đồng sáu xu</i> của <b>A-ga-tha Crít-xti</b> (1890–1976, “nữ hoàng trinh thám” người Anh) cũng xoay quanh việc giải mã một vụ án bằng những manh mối nhỏ. Văn bản kết nối <i>Phạm Xuân Ẩn – tên người như cuộc đời</i> viết về nhà tình báo huyền thoại Phạm Xuân Ẩn (1927–2006), Anh hùng Lực lượng vũ trang nhân dân — một “bí mật” có thật của lịch sử.",
  ], S(360, 130, C(180, 66, 34, "s f1"), T(180, 63, "Thủ phạm", "t b"), T(180, 79, "?", "t b a"),
       *[R(x - 52, y, 104, 30, "s", 8) + T(x, y + 20, t, "t sm") for x, y, t in ((62, 12, "vết rạch trên bàn"), (298, 12, "mẩu đất sét"), (62, 92, "vị trí cửa sổ"), (298, 92, "thói quen, chiều cao"))],
       Ar(114, 30, 150, 50), Ar(246, 30, 210, 50), Ar(114, 104, 150, 84), Ar(246, 104, 210, 84), cap="Manh mối dẫn tới lời giải trong Ba chàng sinh viên"),
  [(r"Phân tích quá trình suy luận của thám tử", r"Liệt kê manh mối theo thứ tự phát hiện → mỗi manh mối giúp rút ra điều gì → cách loại trừ nghi phạm → nhận xét về phương pháp điều tra.",
    [(r"Từ truyện <i>Ba chàng sinh viên</i>, hãy rút ra những phẩm chất cần có của một thám tử.", [
      r"Quan sát tinh tường: không bỏ qua dấu vết nhỏ như vết rạch, mẩu đất sét.",
      r"Suy luận logic: liên kết các dấu vết với đặc điểm của từng nghi phạm để loại trừ.",
      r"Hiểu tâm lí con người: biết đặt câu hỏi, quan sát phản ứng của nghi phạm, cho người phạm lỗi cơ hội nhận sai.",
      r"Vậy thám tử cần có óc quan sát, tư duy logic và hiểu biết con người — điều Sơ-lốc Hôm thể hiện xuất sắc."])]),
  ]),
 U(r"Tiếng Việt: câu ghép và quan hệ giữa các vế", [
   r"<b>Câu đơn</b> có một cụm chủ – vị nòng cốt. <b>Câu ghép</b> có từ hai cụm chủ – vị trở lên, mỗi cụm là một <b>vế câu</b>, không cụm nào bao chứa cụm nào. Ví dụ: “Trời mưa to / nên đường ngập nước.”",
   r"Cách nối các vế: dùng <b>quan hệ từ</b> (và, nhưng, vì, nên, nếu, thì, tuy, mặc dù…); dùng <b>cặp quan hệ từ</b> (vì… nên…, nếu… thì…, tuy… nhưng…); dùng <b>cặp phó từ, đại từ hô ứng</b> (vừa… đã…, càng… càng…, ai… nấy…); hoặc <b>không dùng từ nối</b>, chỉ dùng dấu phẩy, chấm phẩy, hai chấm.",
   r"Quan hệ giữa các vế: nguyên nhân – kết quả, điều kiện – kết quả, tương phản, tăng tiến, lựa chọn, bổ sung, đồng thời, nối tiếp, giải thích. <b>Lựa chọn câu đơn hay câu ghép</b>: câu ghép giúp thể hiện mối quan hệ logic chặt chẽ giữa các sự việc; câu đơn ngắn gọn, tạo nhịp nhanh, nhấn mạnh.",
  ], tb([["Quan hệ", "Từ nối", "Ví dụ"], ["Nguyên nhân", "vì… nên…", "Vì chăm học nên Nam giỏi."], ["Điều kiện", "nếu… thì…", "Nếu mưa thì em nghỉ."], ["Tương phản", "tuy… nhưng…", "Tuy nghèo nhưng họ vui."], ["Tăng tiến", "càng… càng…", "Mưa càng to, gió càng mạnh."]], [80, 100, 180], "Một số kiểu quan hệ giữa các vế câu ghép"),
  [(r"Phân tích câu ghép", r"Gạch chân các cụm C–V → xác định số vế → tìm phương tiện nối → gọi tên quan hệ ý nghĩa.",
    [(r"Phân tích câu: “Tuy manh mối rất nhỏ, nhưng thám tử vẫn tìm ra thủ phạm.”", [
      r"Vế 1: “manh mối (C) / rất nhỏ (V)”.",
      r"Vế 2: “thám tử (C) / vẫn tìm ra thủ phạm (V)”.",
      r"Phương tiện nối: cặp quan hệ từ “tuy… nhưng…”.",
      r"Vậy đây là câu ghép hai vế, quan hệ tương phản, nối bằng cặp quan hệ từ “tuy… nhưng…”."])]),
  ]),
 U(r"Viết truyện mô phỏng trinh thám. Nói và nghe: giới thiệu cuốn sách", [
   r"Khi viết truyện kể sáng tạo mô phỏng truyện trinh thám: xây dựng <b>một bí ẩn</b> vừa sức (đồ vật bị mất ở lớp, lá thư lạ…); tạo <b>nhân vật thám tử</b> có cá tính; cài <b>manh mối</b> rõ ràng nhưng kín đáo, có thể có manh mối gây nhiễu; lời giải phải hợp lí, dựa trên những manh mối đã nêu (không “từ trên trời rơi xuống”).",
   r"Bố cục: giới thiệu bối cảnh, nhân vật → bí ẩn xuất hiện → điều tra (thu thập manh mối, nghi vấn) → cao trào → lời giải và giải thích suy luận → kết thúc gợi bài học (trung thực, tinh thần trách nhiệm…).",
   r"<b>Giới thiệu một cuốn sách</b>: nêu tên sách, tác giả, thể loại; tóm tắt hấp dẫn nhưng không “tiết lộ” lời giải; nêu điểm đặc sắc (nhân vật thám tử, cách cài manh mối); nêu lí do nên đọc; có thể kèm hình ảnh bìa sách.",
  ], bx([("Bí ẩn", "điều lạ xảy ra"), ("Điều tra", "manh mối"), ("Lời giải", "hợp lí")], "Khung truyện trinh thám tự viết", w=106),
  [(r"Lập dàn ý truyện trinh thám ngắn", r"Chọn bí ẩn → thám tử → 3 manh mối (1 gây nhiễu) → nghi phạm → lời giải dựa trên manh mối → bài học.",
    [(r"Lập dàn ý truyện: “Chiếc cúp bóng đá biến mất khỏi tủ kính lớp 9A”.", [
      r"#Mở đầu",
      r"Sáng thứ Hai, chiếc cúp vô địch của lớp 9A biến mất; cả lớp hoang mang. Minh — cậu học sinh thích đọc truyện trinh thám — nhận điều tra.",
      r"#Diễn biến",
      r"Manh mối 1: cửa tủ kính không bị phá, chìa khoá chỉ lớp trưởng và cô giáo giữ.",
      r"Manh mối 2 (gây nhiễu): một chiếc mũ lạ rơi gần cửa lớp.",
      r"Manh mối 3: trên kệ có vết keo dán mới và mẩu giấy gói quà.",
      r"#Lời giải",
      r"Minh suy luận: lớp trưởng đã mang cúp đi gắn lại phần đế bị lỏng để làm bất ngờ cả lớp; chiếc mũ là của bác bảo vệ.",
      r"#Kết thúc",
      r"Cả lớp vỡ lẽ, rút ra bài học: cần quan sát kĩ, không vội nghi ngờ người khác.",
      r"Vậy dàn ý có bí ẩn, manh mối (cả manh mối gây nhiễu), suy luận hợp lí và thông điệp rõ ràng."])]),
  ]),
 ]),
CH(r"Bài 7. Hồn thơ muôn điệu", [
  r"Đọc: <b>thơ</b> với nhiều thể thức (thơ bảy chữ, tám chữ, thơ tự do) — <i>Mưa xuân</i> (Nguyễn Bính) và các bài thơ hiện đại khác; cảm hứng, hình ảnh, nhạc điệu.",
  r"Tiếng Việt: <b>biện pháp tu từ và từ láy, từ tượng hình, tượng thanh trong thơ</b> (thực hành).",
  r"Viết: <b>tập làm một bài thơ tám chữ</b>; viết đoạn văn ghi lại cảm nghĩ về một bài thơ. Nói và nghe: <b>giới thiệu, đánh giá một bài thơ</b>.",
 ], [
 U(r"Đọc hiểu thơ hiện đại: thể thơ, nhạc điệu, hình ảnh", [
   r"Thơ hiện đại Việt Nam (từ phong trào Thơ mới 1932–1945 trở đi) đa dạng về thể thức: thơ <b>bảy chữ</b>, <b>tám chữ</b>, <b>lục bát</b> cách tân, <b>thơ tự do</b> (số chữ mỗi dòng không cố định). Cái tôi cá nhân được bộc lộ trực tiếp, cảm xúc tự nhiên, ngôn ngữ gần lời nói hằng ngày.",
   r"<b>Thơ tám chữ</b>: mỗi dòng 8 chữ; ngắt nhịp linh hoạt 3/5, 5/3, 3/2/3, 4/4…; vần chân (liên tiếp, gián cách hoặc ôm) là chủ yếu; thường chia khổ 4 dòng. Thể thơ phù hợp với giọng kể, giọng tâm tình, mạch cảm xúc dàn trải.",
   r"Khi đọc một bài thơ: xác định <b>thể thơ, vần, nhịp</b>; tìm <b>nhân vật trữ tình</b> và mạch cảm xúc; phân tích <b>hình ảnh, biện pháp tu từ, từ ngữ</b> đặc sắc; rút ra <b>chủ đề</b>, thông điệp; nêu tác động của bài thơ với bản thân.",
  ], metre([8, 8, 8, 8], [((1, 8), (2, 8)), ((3, 8), (4, 8))], ["vần liền", "", "vần liền", ""], "Khổ thơ tám chữ gieo vần liền (AABB) ở cuối dòng"),
  [(r"Xác định thể thơ, vần, nhịp", r"Đếm chữ từng dòng → xác định kiểu vần (liền, cách, ôm) → ngắt nhịp theo nghĩa → nhận xét tác dụng.",
    [(r"Một khổ thơ có 4 dòng, mỗi dòng 8 chữ; chữ cuối dòng 1 vần với dòng 4, dòng 2 vần với dòng 3. Hãy gọi tên thể thơ và kiểu vần.", [
      r"Mỗi dòng 8 chữ ⇒ thể thơ tám chữ.",
      r"Dòng 1 – 4 vần với nhau bao bên ngoài, dòng 2 – 3 vần với nhau ở giữa ⇒ vần ôm (ABBA).",
      r"Vần ôm tạo cảm giác khép kín, âm hưởng vòng tròn, phù hợp mạch cảm xúc suy tư.",
      r"Vậy đây là khổ thơ tám chữ, gieo vần chân theo kiểu vần ôm."])]),
  ]),
 U(r"Mưa xuân (Nguyễn Bính)", [
   r"<b>Nguyễn Bính</b> (1918–1966), quê Nam Định, là nhà thơ của “chân quê”, nổi tiếng trong phong trào Thơ mới với giọng thơ mộc mạc, đằm thắm, đậm chất ca dao. <i>Mưa xuân</i> (1936) in trong tập <i>Lỡ bước sang ngang</i> (1940), viết bằng thể thơ <b>bảy chữ</b>.",
   r"Nội dung: bài thơ là lời tâm tình của một cô gái quê dệt cửi bên mẹ. Trong khung cảnh mưa xuân lất phất, làng có hội chèo, cô náo nức đi xem, thầm mong gặp người mình thương; nhưng người ấy không đến, cô trở về trong nỗi buồn vương vấn. Mưa xuân trở thành biểu tượng của tình yêu tuổi trẻ, của sự rung động trong trẻo, e ấp.",
   r"Nghệ thuật: không gian làng quê Bắc Bộ với những hình ảnh quen thuộc (khung cửi, hoa xoan, hội chèo, mưa bụi); ngôn ngữ giản dị, giàu chất dân gian; mạch kể chuyện kết hợp bộc lộ tâm trạng; sự tương ứng giữa cảnh và tình — mưa xuân khi náo nức, khi vương buồn theo tâm trạng cô gái.",
  ], tl([("Mưa xuân", "cô gái dệt cửi"), ("Hội chèo", "náo nức đi xem"), ("Mong chờ", "người thương"), ("Trở về", "buồn vương vấn")], "Mạch tâm trạng trong bài thơ Mưa xuân"),
  [(r"Phân tích mối quan hệ giữa cảnh và tình", r"Liệt kê hình ảnh thiên nhiên ở từng đoạn → nhận xét sắc thái → đối chiếu tâm trạng nhân vật → kết luận về nghệ thuật tả cảnh ngụ tình.",
    [(r"Nêu mối liên hệ giữa không gian mùa xuân và tâm trạng cô gái trong bài <i>Mưa xuân</i>.", [
      r"Khi bắt đầu: mưa xuân lất phất, hoa xoan rắc tím, làng mở hội ⇒ không gian tươi tắn, rạo rực, tương ứng niềm háo hức của cô gái.",
      r"Khi xem hội: lòng cô mong ngóng người thương, cảnh hội đông vui càng làm nỗi chờ đợi thêm khắc khoải.",
      r"Khi về: mưa vẫn rơi nhưng trở nên buồn, lạnh, vì người thương không đến ⇒ cảnh nhuốm tâm trạng.",
      r"Vậy không gian mùa xuân và tâm trạng cô gái gắn bó mật thiết: cảnh vừa là bối cảnh vừa là tấm gương phản chiếu những rung động của tình yêu."])]),
  ]),
 U(r"Tiếng Việt: biện pháp tu từ và từ ngữ gợi tả trong thơ", [
   r"<b>Từ láy</b> (lất phất, rì rào, xôn xao) tạo nhạc điệu và sức gợi; <b>từ tượng hình</b> gợi dáng vẻ (lom khom, thướt tha), <b>từ tượng thanh</b> mô phỏng âm thanh (ríu rít, ầm ầm).",
   r"Các biện pháp tu từ thường gặp trong thơ: <b>so sánh, ẩn dụ, hoán dụ, nhân hoá, điệp ngữ, liệt kê, đảo ngữ, câu hỏi tu từ, nói quá, nói giảm nói tránh</b>. Ví dụ đảo ngữ: “Lom khom dưới núi tiều vài chú” (đưa từ tượng hình lên đầu câu để nhấn mạnh dáng vẻ).",
   r"Cách trình bày tác dụng: (1) gọi tên biện pháp, chỉ ra từ ngữ; (2) tác dụng về <b>hình ảnh</b> (gợi hình, gợi cảm); (3) tác dụng về <b>nội dung</b> (nhấn mạnh điều gì); (4) thể hiện <b>tình cảm</b> của tác giả; có thể thêm tác dụng về nhịp điệu.",
  ], tr("Tu từ trong thơ", [("Từ láy", "nhạc điệu"), ("Đảo ngữ", "nhấn mạnh"), ("Ẩn dụ", "hàm súc"), ("Điệp ngữ", "tăng cảm xúc")], "Phương tiện tạo sức gợi trong thơ", w=84),
  [(r"Nêu tác dụng của biện pháp tu từ", r"Gọi tên – chỉ ra – tác dụng hình ảnh – tác dụng nội dung – tình cảm.",
    [(r"Chỉ ra và nêu tác dụng biện pháp tu từ trong câu: “Lom khom dưới núi tiều vài chú / Lác đác bên sông chợ mấy nhà” (Bà Huyện Thanh Quan).", [
      r"Biện pháp đảo ngữ: đưa từ láy tượng hình “lom khom”, “lác đác” lên đầu câu (trật tự thông thường: “vài chú tiều lom khom dưới núi”).",
      r"Tác dụng hình ảnh: gợi dáng người tiều phu nhỏ bé, vất vả và cảnh chợ thưa thớt.",
      r"Tác dụng nội dung: nhấn mạnh sự vắng vẻ, hoang sơ của cảnh Đèo Ngang lúc chiều tà.",
      r"Vậy đảo ngữ kết hợp từ láy làm nổi bật cảnh vật hiu hắt, qua đó gợi nỗi buồn cô đơn của nhân vật trữ tình."])]),
  ]),
 U(r"Viết: tập làm thơ tám chữ. Nói và nghe: giới thiệu một bài thơ", [
   r"Các bước làm thơ tám chữ: (1) chọn đề tài, cảm xúc chủ đạo (quê hương, mái trường, mẹ…); (2) tìm hình ảnh, chi tiết gợi cảm; (3) viết mỗi dòng 8 chữ, ngắt nhịp linh hoạt; (4) gieo vần chân (vần liền AABB hoặc vần ôm, vần cách); (5) đọc lại, chỉnh sửa từ ngữ cho có nhạc điệu.",
   r"Viết <b>đoạn văn ghi lại cảm nghĩ về bài thơ</b>: câu mở nêu tên bài, tác giả, ấn tượng chung; thân đoạn chọn 2–3 hình ảnh, chi tiết, biện pháp nghệ thuật ấn tượng nhất và nêu cảm nhận; câu kết khái quát giá trị, tác động với bản thân.",
   r"<b>Giới thiệu, đánh giá một bài thơ</b> khi nói: giới thiệu tác giả, hoàn cảnh sáng tác; đọc diễn cảm một vài câu; nêu nét đặc sắc nội dung và nghệ thuật; đánh giá; mời người nghe trao đổi.",
  ], bx([("Đề tài", "cảm xúc"), ("Hình ảnh", "chi tiết gợi"), ("Vần, nhịp", "8 chữ / dòng")], "Các bước làm thơ tám chữ", w=106),
  [(r"Kiểm tra một khổ thơ tám chữ tự làm", r"Đếm chữ mỗi dòng (đủ 8) → kiểm tra vần chân → kiểm tra nhịp → nhận xét hình ảnh, cảm xúc.",
    [(r"Kiểm tra khổ thơ: “Sân trường cũ hàng phượng già đứng đó / Mỗi mùa hè lại đỏ rực như xưa / Tiếng ve ngân gọi về những trưa / Chúng mình chơi dưới bóng cây đầy gió.”", [
      r"Đếm chữ: dòng 1 có 8 chữ, dòng 2 có 8 chữ, dòng 3 chỉ có 7 chữ (Tiếng/ve/ngân/gọi/về/những/trưa), dòng 4 có 8 chữ.",
      r"Vần: “đó – gió” (dòng 1 và 4), “xưa – trưa” (dòng 2 và 3) ⇒ vần ôm, đúng.",
      r"Sửa dòng 3 cho đủ 8 chữ: “Tiếng ve ngân gọi về những buổi trưa”.",
      r"Vậy khổ thơ cần sửa dòng 3 thành 8 chữ; sau khi sửa, khổ thơ đúng thể tám chữ với vần ôm và hình ảnh gợi kỉ niệm tuổi học trò."])]),
  ]),
 ]),
CH(r"Bài 8. Tiếng nói của lương tri", [
  r"Đọc: <b>văn bản nghị luận xã hội</b> — <i>Đấu tranh cho một thế giới hoà bình</i> (G. G. Mác-két) và các văn bản bàn về những vấn đề đạo đức, nhân loại.",
  r"Tiếng Việt: <b>lựa chọn câu đơn hoặc câu ghép</b>; <b>liên kết câu, liên kết đoạn</b> trong văn nghị luận.",
  r"Viết: <b>bài văn nghị luận về một vấn đề xã hội</b> (đề xuất giải pháp); <b>văn bản kiến nghị</b>. Nói và nghe: <b>trình bày ý kiến về một vấn đề xã hội</b>.",
 ], [
 U(r"Văn bản nghị luận xã hội", [
   r"<b>Nghị luận xã hội</b> bàn về một vấn đề của đời sống: tư tưởng, đạo lí (lòng biết ơn, sự trung thực…) hoặc hiện tượng, sự việc (chiến tranh, ô nhiễm môi trường, bạo lực học đường…). Mục đích: thuyết phục người đọc đồng tình với quan điểm và hành động.",
   r"Yếu tố: <b>luận đề</b> – <b>luận điểm</b> – <b>lí lẽ</b> – <b>bằng chứng</b> (số liệu, sự kiện, ví dụ thực tế). Các thao tác lập luận: giải thích, chứng minh, phân tích, so sánh, bác bỏ, bình luận. Văn bản thuyết phục khi lí lẽ chặt chẽ, bằng chứng xác thực, tiêu biểu.",
   r"Khi đọc: tìm luận đề (thường ở nhan đề, mở bài); chia bố cục và tóm tắt luận điểm; chỉ ra cách triển khai (từ thực trạng đến giải pháp, từ khái quát đến cụ thể…); đánh giá sức thuyết phục; nhận ra thái độ, tình cảm của người viết (phẫn nộ, cảm thông, kêu gọi).",
  ], bx([("Luận đề", "vấn đề"), ("Luận điểm", "các ý lớn"), ("Lí lẽ", "bằng chứng")], "Cấu trúc lập luận của văn bản nghị luận xã hội", w=112, gap=10),
  [(r"Đánh giá tính thuyết phục của bằng chứng", r"Kiểm tra bằng chứng: có xác thực (nguồn, số liệu) không, có tiêu biểu không, có phù hợp với luận điểm không → kết luận.",
    [(r"Trong một bài nghị luận về tác hại của rác thải nhựa, người viết đưa bằng chứng: “Theo một báo cáo của Liên hợp quốc, mỗi năm có hàng triệu tấn nhựa đổ ra đại dương.” Nhận xét bằng chứng này.", [
      r"Bằng chứng có nguồn từ tổ chức uy tín ⇒ đáng tin cậy.",
      r"Là số liệu khái quát ở quy mô toàn cầu ⇒ tiêu biểu, gây ấn tượng mạnh.",
      r"Phù hợp với luận điểm “rác thải nhựa là vấn đề nghiêm trọng”.",
      r"Vậy đây là bằng chứng xác thực, tiêu biểu và phù hợp, góp phần tăng sức thuyết phục cho bài viết."])]),
  ]),
 U(r"Đấu tranh cho một thế giới hoà bình (G. G. Mác-két)", [
   r"<b>Ga-bri-en Gác-xi-a Mác-két</b> (1927–2014), nhà văn Cô-lôm-bi-a, giải Nô-ben Văn học năm 1982. Văn bản trích từ tham luận ông đọc tại cuộc gặp của nguyên thủ sáu nước bàn về chống chiến tranh hạt nhân (tháng 8 năm 1986, tại Mê-hi-cô).",
   r"Luận đề: <b>nguy cơ chiến tranh hạt nhân đe doạ toàn bộ sự sống trên Trái Đất; đấu tranh ngăn chặn nguy cơ ấy là nhiệm vụ cấp bách của toàn nhân loại</b>. Luận điểm: (1) kho vũ khí hạt nhân đủ sức huỷ diệt Trái Đất nhiều lần; (2) chạy đua vũ trang làm mất đi khả năng cải thiện đời sống cho hàng tỉ người (so sánh chi phí vũ khí với chi phí cho y tế, giáo dục, lương thực); (3) chiến tranh hạt nhân đi ngược lí trí và quy luật tự nhiên; (4) lời kêu gọi đấu tranh vì hoà bình.",
   r"Nghệ thuật: lập luận chặt chẽ; bằng chứng phong phú (số liệu cụ thể, so sánh đối lập giữa chi phí quân sự và nhu cầu thiết yếu); kết hợp lí lẽ với cảm xúc mãnh liệt, giọng văn đanh thép, giàu hình ảnh (so sánh nguy cơ với “thanh gươm Đa-mô-clét”). Ý nghĩa: tiếng nói của lương tri, khẳng định trách nhiệm bảo vệ hoà bình của mỗi người.",
  ], S(360, 140, R(110, 8, 140, 30, "s f1", 8), T(180, 28, "Luận đề: vì hoà bình", "t b"),
       *[L(180, 38, x, 58, "s") + R(x - 40, 58, 80, 72, "s f2" if i % 2 else "s", 8) + T(x, 78, a, "t sm b") + T(x, 96, b, "t sm") + T(x, 112, c, "t sm") for i, (x, a, b, c) in enumerate(((46, "Luận điểm 1", "nguy cơ", "huỷ diệt"), (136, "Luận điểm 2", "chạy đua", "vũ trang"), (226, "Luận điểm 3", "đi ngược", "lí trí"), (314, "Luận điểm 4", "lời kêu gọi", "hành động")))], cap="Hệ thống luận điểm văn bản Đấu tranh cho một thế giới hoà bình"),
  [(r"Phân tích nghệ thuật lập luận", r"Chỉ ra luận điểm → bằng chứng đi kèm (số liệu, so sánh) → tác dụng với người đọc.",
    [(r"Vì sao việc so sánh chi phí chạy đua vũ trang với chi phí cho y tế, giáo dục, lương thực có sức thuyết phục lớn?", [
      r"Phép so sánh đặt cạnh nhau hai lĩnh vực đối lập: một bên là huỷ diệt, một bên là duy trì và nâng cao sự sống.",
      r"Con số cụ thể cho thấy chỉ một phần nhỏ chi phí quân sự cũng đủ giải quyết những vấn đề cấp thiết của hàng triệu người.",
      r"Người đọc tự nhận ra sự vô lí, phi nhân đạo của cuộc chạy đua vũ trang.",
      r"Vậy phép so sánh bằng số liệu cụ thể làm lập luận vừa khách quan vừa gây ấn tượng mạnh, tăng sức thuyết phục cho lời kêu gọi vì hoà bình."])]),
  ]),
 U(r"Tiếng Việt: lựa chọn câu đơn, câu ghép; liên kết trong văn bản", [
   r"<b>Lựa chọn câu đơn hoặc câu ghép</b> tuỳ mục đích: câu ghép (nhất là câu ghép có cặp quan hệ từ) thể hiện rõ quan hệ nguyên nhân, điều kiện, tương phản… nên hợp với lập luận; câu đơn ngắn tạo nhịp nhanh, dứt khoát, nhấn mạnh. Có thể tách câu ghép thành các câu đơn để nhấn mạnh từng ý, hoặc gộp câu đơn thành câu ghép để thể hiện mối liên hệ chặt chẽ.",
   r"<b>Liên kết câu, liên kết đoạn</b>: về nội dung, các câu, đoạn cùng hướng tới chủ đề và sắp xếp logic (mạch lạc); về hình thức, dùng các <b>phép liên kết</b>: phép lặp (lặp từ ngữ), phép thế (dùng đại từ, từ đồng nghĩa), phép nối (vì vậy, tuy nhiên, ngoài ra…), phép liên tưởng (dùng từ cùng trường nghĩa).",
   r"Trong văn nghị luận, các từ nối chuyển đoạn như “Trước hết”, “Bên cạnh đó”, “Tuy nhiên”, “Tóm lại” giúp lập luận rõ ràng, người đọc dễ theo dõi.",
  ], tb([["Phép liên kết", "Cách làm", "Ví dụ"], ["Lặp", "lặp lại từ ngữ", "hoà bình… hoà bình"], ["Thế", "đại từ, đồng nghĩa", "Mác-két… ông"], ["Nối", "quan hệ từ, từ nối", "Tuy nhiên, …"], ["Liên tưởng", "cùng trường nghĩa", "chiến tranh – vũ khí"]], [90, 120, 140], "Các phép liên kết câu, liên kết đoạn"),
  [(r"Chỉ ra phép liên kết và chọn kiểu câu", r"Tìm từ ngữ nối hai câu → xác định phép liên kết; xét mục đích diễn đạt để chọn câu đơn hay câu ghép.",
    [(r"Chỉ ra phép liên kết: “Chiến tranh hạt nhân có thể xoá sổ mọi sự sống. Vì vậy, đấu tranh cho hoà bình là trách nhiệm của mọi người. Trách nhiệm ấy bắt đầu từ những việc nhỏ nhất.”", [
      r"Câu 1 – câu 2: từ nối “Vì vậy” ⇒ phép nối (quan hệ nguyên nhân – kết quả).",
      r"Câu 2 – câu 3: lặp từ “trách nhiệm” ⇒ phép lặp; “ấy” thay cho cả cụm “trách nhiệm của mọi người” ⇒ có thêm phép thế.",
      r"Các câu đều hướng về chủ đề trách nhiệm bảo vệ hoà bình ⇒ đoạn văn mạch lạc.",
      r"Vậy đoạn văn dùng phép nối, phép lặp và phép thế để liên kết chặt chẽ."])]),
  ]),
 U(r"Viết: nghị luận về vấn đề xã hội; văn bản kiến nghị", [
   r"Bài nghị luận về một vấn đề xã hội cần giải quyết: nêu vấn đề → phân tích thực trạng, nguyên nhân, hệ quả bằng lí lẽ và bằng chứng xác thực → <b>đề xuất giải pháp</b> khả thi (ai làm, làm gì, làm thế nào) → phản bác ý kiến trái chiều (nếu có) → khẳng định, kêu gọi.",
   r"<b>Văn bản kiến nghị</b> là văn bản hành chính dùng để đề đạt nguyện vọng, đề xuất giải quyết một vấn đề với cơ quan, người có thẩm quyền. Bố cục: quốc hiệu, tiêu ngữ; địa điểm, ngày tháng; tên văn bản (ĐƠN KIẾN NGHỊ / BẢN KIẾN NGHỊ); kính gửi; thông tin người (tập thể) kiến nghị; nội dung: thực trạng, lí do, đề xuất cụ thể; lời cam kết, cảm ơn; chữ kí.",
   r"Yêu cầu chung: ngôn ngữ chuẩn mực, khách quan, lịch sự; thông tin chính xác; đề xuất rõ ràng, có cơ sở.",
  ], S(360, 150, R(90, 6, 180, 138, "s", 4), T(180, 22, "CỘNG HOÀ XHCN VIỆT NAM", "t sm b"), T(180, 36, "Độc lập – Tự do – Hạnh phúc", "t sm"),
       T(262, 52, "…, ngày … tháng …", "t sm g", "end"), T(180, 70, "BẢN KIẾN NGHỊ", "t b a"), T(100, 88, "Kính gửi: …", "t sm", "start"),
       T(100, 104, "Người kiến nghị: …", "t sm", "start"), T(100, 120, "Nội dung, đề xuất: …", "t sm", "start"), T(260, 136, "Kí tên", "t sm it", "end"), cap="Khung văn bản kiến nghị"),
  [(r"Lập dàn ý bài nghị luận có đề xuất giải pháp", r"Vấn đề → thực trạng (số liệu, ví dụ) → nguyên nhân → hệ quả → giải pháp theo từng chủ thể → kết luận.",
    [(r"Lập dàn ý: “Bạo lực học đường — nguyên nhân và giải pháp”.", [
      r"#Mở bài",
      r"Trường học phải là nơi an toàn, nhưng bạo lực học đường vẫn xảy ra, cần được ngăn chặn.",
      r"#Thân bài",
      r"Thực trạng: xô xát, bắt nạt, lăng mạ, cô lập bạn bè; quay clip đưa lên mạng xã hội.",
      r"Nguyên nhân: thiếu kĩ năng kiểm soát cảm xúc; ảnh hưởng của phim ảnh, trò chơi bạo lực; thiếu sự quan tâm của gia đình; tâm lí “đám đông”.",
      r"Hệ quả: tổn thương thể chất, tâm lí của nạn nhân; người gây bạo lực bị kỉ luật, lệch lạc nhân cách; môi trường học đường mất an toàn.",
      r"Giải pháp: học sinh rèn kĩ năng giải quyết mâu thuẫn, lên tiếng khi chứng kiến; nhà trường có kênh tư vấn tâm lí, quy định rõ ràng; gia đình lắng nghe, đồng hành.",
      r"#Kết bài",
      r"Mỗi người hãy nói “không” với bạo lực, chung tay xây dựng trường học hạnh phúc.",
      r"Vậy dàn ý đi từ thực trạng, nguyên nhân, hệ quả đến giải pháp cụ thể cho từng chủ thể."])]),
  ]),
 ]),
CH(r"Bài 9. Đi và suy ngẫm", [
  r"Đọc: <b>văn bản thông tin</b> giới thiệu danh lam thắng cảnh, nét văn hoá — <i>Yên Tử, núi thiêng</i>, <i>Văn hoá hoa – cây cảnh</i> (Trần Quốc Vượng); đọc kết nối bài thơ <i>Tình sông núi</i> (Trần Mai Ninh).",
  r"Tiếng Việt: <b>thuật ngữ</b> và <b>phương tiện phi ngôn ngữ</b> trong văn bản thông tin.",
  r"Viết: <b>bài văn kể lại một chuyến đi</b> (tham quan di tích, danh thắng) kết hợp miêu tả, thuyết minh. Nói và nghe: <b>giới thiệu về một danh lam thắng cảnh / di tích</b>.",
 ], [
 U(r"Văn bản thông tin giới thiệu danh lam, nét văn hoá", [
   r"Văn bản thông tin giới thiệu một danh lam thắng cảnh, di tích lịch sử hay một nét văn hoá nhằm cung cấp tri thức khách quan, chính xác: vị trí, lịch sử hình thành, đặc điểm nổi bật (cảnh quan, kiến trúc, phong tục), giá trị và ý nghĩa.",
   r"<b>Cách triển khai thông tin</b>: theo trật tự không gian (từ chân núi lên đỉnh, từ ngoài vào trong), trật tự thời gian (lịch sử hình thành), theo quan hệ nguyên nhân – kết quả, theo mức độ quan trọng, hoặc phân loại đối tượng. Văn bản thường có nhan đề, sa-pô, đề mục, hình ảnh, bản đồ; có thể kết hợp yếu tố miêu tả, biểu cảm, nghị luận.",
   r"<i>Yên Tử, núi thiêng</i> giới thiệu khu di tích và danh thắng Yên Tử (Quảng Ninh) — nơi vua <b>Trần Nhân Tông</b> tu hành và lập nên <b>Thiền phái Trúc Lâm</b>; vừa có cảnh núi non hùng vĩ vừa có giá trị tâm linh, lịch sử. <i>Văn hoá hoa – cây cảnh</i> của nhà sử học Trần Quốc Vượng (1934–2005) lí giải thú chơi hoa, cây cảnh như một nét văn hoá thể hiện tâm hồn, lối sống gắn bó với thiên nhiên của người Việt.",
  ], tr("Giới thiệu danh lam", [("Vị trí", "ở đâu"), ("Lịch sử", "hình thành"), ("Đặc điểm", "cảnh, kiến trúc"), ("Giá trị", "tâm linh")], "Nội dung thường gặp khi giới thiệu danh lam", w=84),
  [(r"Xác định cách triển khai thông tin", r"Xem các đề mục / đoạn văn được sắp xếp theo tiêu chí nào (không gian, thời gian, nguyên nhân – kết quả, phân loại) → chỉ ra dấu hiệu → nêu tác dụng.",
    [(r"Một văn bản giới thiệu Yên Tử lần lượt nói về: chân núi và chùa Giải Oan → đường tùng cổ thụ → chùa Hoa Yên → chùa Đồng trên đỉnh núi. Văn bản triển khai thông tin theo cách nào?", [
      r"Các địa điểm được giới thiệu theo lộ trình từ thấp lên cao, từ chân núi đến đỉnh núi.",
      r"Đây là trật tự <b>không gian</b>, theo bước chân người hành hương.",
      r"Tác dụng: người đọc hình dung rõ hành trình, cảm nhận được sự hùng vĩ và thiêng liêng tăng dần.",
      r"Vậy văn bản triển khai thông tin theo trật tự không gian, phù hợp với việc giới thiệu một quần thể danh thắng."])]),
  ]),
 U(r"Tình sông núi (Trần Mai Ninh) và cảm hứng đất nước", [
   r"<b>Trần Mai Ninh</b> (1917–1947) là nhà thơ, nhà báo cách mạng, hi sinh trong kháng chiến chống Pháp. <i>Tình sông núi</i> (1946) viết theo thể thơ tự do, thể hiện tình yêu tha thiết với quê hương, đất nước trong những ngày đầu kháng chiến.",
   r"Nội dung: tác giả đi qua nhiều miền quê, từ đó gợi nhắc những vùng đất, những dòng sông, những con người Việt Nam bằng tình cảm gắn bó máu thịt; xen vào đó là nỗi đau trước cảnh đất nước bị xâm lăng và niềm tin, ý chí quyết tâm bảo vệ Tổ quốc.",
   r"Nghệ thuật: thể thơ tự do, câu thơ dài ngắn linh hoạt theo mạch cảm xúc; liệt kê địa danh tạo cảm giác trải dài đất nước; điệp ngữ, câu cảm thán bộc lộ trực tiếp tình yêu. Bài thơ minh hoạ cho chủ đề “Đi và suy ngẫm”: mỗi chuyến đi là dịp hiểu và yêu thêm đất nước.",
  ], bx([("Đi qua", "nhiều miền quê"), ("Yêu thương", "sông núi, con người"), ("Quyết tâm", "bảo vệ Tổ quốc")], "Mạch cảm xúc của Tình sông núi", w=110, gap=10),
  [(r"Phân tích tác dụng của phép liệt kê, điệp ngữ trong thơ", r"Chỉ ra các từ ngữ được liệt kê / lặp lại → nhận xét về hình ảnh, nhịp điệu → cảm xúc của nhà thơ.",
    [(r"Vì sao các bài thơ về đất nước thường liệt kê nhiều địa danh?", [
      r"Liệt kê địa danh gợi ra không gian rộng lớn, trải dài của Tổ quốc.",
      r"Mỗi địa danh gắn với kỉ niệm, lịch sử, con người ⇒ đất nước hiện lên cụ thể, gần gũi.",
      r"Nhịp thơ dồn dập theo chuỗi liệt kê thể hiện cảm xúc trào dâng, niềm tự hào.",
      r"Vậy phép liệt kê địa danh vừa mở rộng không gian vừa thể hiện tình yêu, niềm tự hào sâu sắc về đất nước."])]),
  ]),
 U(r"Tiếng Việt: thuật ngữ và phương tiện phi ngôn ngữ", [
   r"<b>Thuật ngữ</b> là từ ngữ biểu thị khái niệm khoa học, công nghệ, thường dùng trong văn bản khoa học, thông tin. Đặc điểm: mỗi thuật ngữ chỉ biểu thị một khái niệm (đơn nghĩa) và ngược lại; không có tính biểu cảm. Ví dụ: “di sản văn hoá phi vật thể”, “thiền phái”, “quang hợp”.",
   r"<b>Phương tiện phi ngôn ngữ</b>: hình ảnh, bản đồ, sơ đồ, bảng biểu, biểu đồ, số liệu… giúp thông tin trực quan, dễ hiểu, tăng độ tin cậy. Khi đọc cần đối chiếu phương tiện phi ngôn ngữ với phần chữ để hiểu đầy đủ.",
   r"Lưu ý: không lạm dụng thuật ngữ khi viết cho người đọc phổ thông; khi dùng cần giải thích ngắn gọn. Hình ảnh, sơ đồ phải có chú thích, ghi nguồn.",
  ], tb([["Phương tiện", "Tác dụng"], ["Thuật ngữ", "gọi chính xác khái niệm"], ["Hình ảnh", "trực quan, sinh động"], ["Bản đồ, sơ đồ", "chỉ vị trí, quan hệ"], ["Bảng, số liệu", "so sánh, tin cậy"]], [120, 200], "Phương tiện trong văn bản thông tin"),
  [(r"Nhận biết thuật ngữ", r"Xét từ có biểu thị khái niệm chuyên môn, đơn nghĩa, không biểu cảm hay không → kết luận; giải thích nghĩa theo lĩnh vực.",
    [(r"Trong các từ: “di tích lịch sử”, “thơ mộng”, “thiền phái”, “hùng vĩ”, từ nào là thuật ngữ?", [
      r"“di tích lịch sử”: khái niệm thuộc lĩnh vực văn hoá – lịch sử, nghĩa xác định ⇒ thuật ngữ.",
      r"“thiền phái”: khái niệm thuộc lĩnh vực tôn giáo (một dòng phái của Thiền tông) ⇒ thuật ngữ.",
      r"“thơ mộng”, “hùng vĩ”: từ ngữ miêu tả, mang sắc thái biểu cảm ⇒ không phải thuật ngữ.",
      r"Vậy thuật ngữ là “di tích lịch sử” và “thiền phái”."])]),
  ]),
 U(r"Viết: kể lại một chuyến đi. Nói và nghe: giới thiệu danh lam", [
   r"Bài văn kể lại một chuyến đi (tham quan di tích, danh thắng) cần: kể theo ngôi thứ nhất; thuật lại hành trình theo trình tự thời gian và không gian; kết hợp <b>miêu tả</b> cảnh vật, <b>thuyết minh</b> thông tin về địa điểm (lịch sử, đặc điểm), <b>biểu cảm</b> và suy ngẫm của bản thân.",
   r"Bố cục: <b>Mở bài</b> giới thiệu chuyến đi (đi đâu, khi nào, với ai, ấn tượng chung); <b>Thân bài</b> kể hành trình: lúc khởi hành → các điểm đến chính (miêu tả, thông tin) → hoạt động, trải nghiệm đáng nhớ; <b>Kết bài</b> cảm nghĩ, bài học, mong muốn.",
   r"<b>Giới thiệu về danh lam / di tích</b> khi nói: chuẩn bị thông tin chính xác, hình ảnh, bản đồ; trình bày theo trình tự rõ ràng; nhấn vào giá trị nổi bật; giọng nói truyền cảm; trả lời câu hỏi của người nghe.",
  ], tl([("Khởi hành", "đi đâu, với ai"), ("Điểm đến 1", "tả + thông tin"), ("Điểm đến 2", "trải nghiệm"), ("Trở về", "suy ngẫm")], "Trình tự bài văn kể lại một chuyến đi"),
  [(r"Lập dàn ý bài kể lại chuyến đi", r"Xác định thời gian, địa điểm, người đi cùng → chọn 2–3 điểm đến tiêu biểu → mỗi điểm: miêu tả + thông tin + cảm xúc → suy ngẫm.",
    [(r"Lập dàn ý bài văn kể lại chuyến tham quan Văn Miếu – Quốc Tử Giám.", [
      r"#Mở bài",
      r"Cuối học kì, lớp em tham quan Văn Miếu – Quốc Tử Giám (Hà Nội) — chuyến đi để lại nhiều ấn tượng.",
      r"#Thân bài",
      r"Khởi hành: cả lớp háo hức, cô giáo giới thiệu Văn Miếu được xây năm 1070 thời Lý Thánh Tông; năm 1076 lập Quốc Tử Giám — trường đại học đầu tiên của nước ta.",
      r"Điểm đến: cổng Văn Miếu, Khuê Văn Các (biểu tượng của Hà Nội), giếng Thiên Quang, khu bia Tiến sĩ (82 tấm bia đặt trên lưng rùa đá, được UNESCO ghi danh là Di sản tư liệu thế giới).",
      r"Trải nghiệm: nghe hướng dẫn viên kể về truyền thống hiếu học, ngắm cây cổ thụ, chụp ảnh lưu niệm.",
      r"#Kết bài",
      r"Em tự hào về truyền thống hiếu học của dân tộc và tự nhủ phải chăm chỉ học tập.",
      r"Vậy dàn ý kể theo trình tự hành trình, kết hợp miêu tả, thông tin chính xác và suy ngẫm của bản thân."])]),
  ]),
 ]),
CH(r"Bài 10. Văn học – lịch sử tâm hồn", [
  r"Đọc: <b>văn bản nghị luận</b> bàn về vai trò, ý nghĩa của văn học đối với đời sống tâm hồn con người; văn hoá đọc trong thời đại số.",
  r"Viết: <b>bài văn nghị luận so sánh, đánh giá hai tác phẩm văn học</b>. Nói và nghe: <b>thảo luận về vai trò của văn học</b>.",
  r"Ôn tập: tổng hợp kiến thức đọc, viết, tiếng Việt cả năm.",
 ], [
 U(r"Văn học và đời sống tâm hồn", [
   r"Văn học được ví là “lịch sử tâm hồn” của một dân tộc: qua tác phẩm, các thế hệ lưu giữ tình cảm, khát vọng, cách nhìn thế giới của con người ở mỗi thời kì. Ví dụ: ca dao lưu giữ tâm hồn người lao động; <i>Truyện Kiều</i> lưu giữ tiếng nói thương người; thơ kháng chiến lưu giữ tình yêu Tổ quốc.",
   r"Chức năng của văn học: <b>nhận thức</b> (hiểu cuộc sống, con người), <b>giáo dục</b> (bồi dưỡng tình cảm, nhân cách), <b>thẩm mĩ</b> (đem lại cái đẹp), <b>giải trí</b>, <b>kết nối</b> (giữa các thế hệ, các nền văn hoá). Văn học Việt Nam đang được dịch, giới thiệu ra thế giới, và văn học thế giới cũng làm giàu tâm hồn người Việt.",
   r"<b>Văn hoá đọc trong thời đại số</b>: bên cạnh sách in có sách điện tử, sách nói; mạng xã hội có thể làm giảm thói quen đọc sâu nhưng cũng mở ra cơ hội tiếp cận tác phẩm, giao lưu giữa nhà văn và độc giả. Người đọc cần chọn lọc nguồn, giữ thói quen đọc chậm, suy ngẫm.",
  ], tr("Chức năng văn học", [("Nhận thức", "hiểu đời"), ("Giáo dục", "nhân cách"), ("Thẩm mĩ", "cái đẹp"), ("Kết nối", "thế hệ")], "Vai trò của văn học với con người", w=84),
  [(r"Nghị luận về vai trò của văn học", r"Giải thích nhận định → chứng minh bằng tác phẩm cụ thể đã học → mở rộng (văn học trong thời đại số) → bài học.",
    [(r"Giải thích và chứng minh ngắn gọn ý kiến: “Văn học là lịch sử tâm hồn của dân tộc.”", [
      r"Giải thích: lịch sử ghi lại sự kiện; văn học ghi lại đời sống tình cảm, khát vọng của con người qua các thời kì.",
      r"Chứng minh 1: <i>Chuyện người con gái Nam Xương</i> lưu giữ nỗi đau và vẻ đẹp của người phụ nữ thời phong kiến.",
      r"Chứng minh 2: <i>Truyện Kiều</i> lưu giữ tiếng nói nhân đạo, khát vọng tự do, công lí của người Việt thế kỉ XVIII–XIX.",
      r"Chứng minh 3: thơ ca kháng chiến (như <i>Tình sông núi</i>) lưu giữ tình yêu nước, ý chí bảo vệ Tổ quốc.",
      r"Vậy văn học là “lịch sử tâm hồn” vì nó giữ lại thế giới tình cảm của con người qua mỗi thời kì, giúp hậu thế thấu hiểu cha ông."])]),
  ]),
 U(r"Viết: so sánh, đánh giá hai tác phẩm văn học", [
   r"Bài văn so sánh hai tác phẩm (hoặc hai đoạn trích, hai nhân vật) cần: xác định <b>cơ sở so sánh</b> (cùng đề tài, chủ đề, thể loại hoặc cùng kiểu nhân vật); chọn <b>tiêu chí so sánh</b> (nội dung, nghệ thuật); chỉ ra <b>điểm giống</b> và <b>điểm khác</b>; <b>lí giải</b> nguyên nhân khác biệt (hoàn cảnh lịch sử, phong cách tác giả); đánh giá đóng góp riêng của mỗi tác phẩm.",
   r"Hai cách tổ chức thân bài: (1) phân tích lần lượt từng tác phẩm rồi so sánh; (2) so sánh song song theo từng tiêu chí (thường hiệu quả hơn). Tránh chỉ liệt kê mà thiếu lí giải.",
   r"Ví dụ cặp so sánh: người chinh phụ (<i>Chinh phụ ngâm</i>) và Thuý Kiều ở lầu Ngưng Bích — đều cô đơn, nhớ thương, đều được thể hiện bằng tả cảnh ngụ tình; khác về hoàn cảnh, thể thơ (song thất lục bát / lục bát) và sắc thái tâm trạng.",
  ], S(360, 130, E(120, 66, 96, 52, "s f1"), E(240, 66, 96, 52, "s"), T(78, 62, "Tác phẩm A", "t b"), T(78, 80, "nét riêng", "t sm"),
       T(282, 62, "Tác phẩm B", "t b"), T(282, 80, "nét riêng", "t sm"), T(180, 62, "Điểm", "t sm b"), T(180, 78, "chung", "t sm b"), cap="So sánh: điểm chung ở phần giao, nét riêng ở hai bên"),
  [(r"Lập dàn ý bài so sánh", r"Nêu cơ sở so sánh → điểm giống (nội dung, nghệ thuật) → điểm khác → lí giải → đánh giá.",
    [(r"Lập dàn ý so sánh tâm trạng người chinh phụ (<i>Nỗi niềm chinh phụ</i>) và Thuý Kiều (<i>Kiều ở lầu Ngưng Bích</i>).", [
      r"#Mở bài",
      r"Giới thiệu hai đoạn trích cùng viết về tâm trạng cô đơn của người phụ nữ trong văn học trung đại.",
      r"#Thân bài",
      r"Giống: đều rơi vào cảnh cô đơn, xa cách người thân yêu; đều được khắc hoạ bằng nghệ thuật tả cảnh ngụ tình, độc thoại nội tâm; thể hiện cảm hứng nhân đạo.",
      r"Khác 1 — hoàn cảnh: chinh phụ xa chồng vì chiến tranh; Kiều bị giam lỏng sau khi bán mình, lưu lạc.",
      r"Khác 2 — tâm trạng: chinh phụ nhớ chồng, khát khao hạnh phúc lứa đôi; Kiều nhớ người yêu, thương cha mẹ, lo sợ cho tương lai.",
      r"Khác 3 — thể thơ: song thất lục bát (nhạc điệu ai oán) và lục bát (uyển chuyển, sâu lắng).",
      r"Lí giải: khác biệt do cảnh ngộ nhân vật và phong cách, thể loại tác phẩm.",
      r"#Kết bài",
      r"Hai đoạn trích đều là tiếng nói thương cảm với người phụ nữ, mỗi tác phẩm có đóng góp riêng.",
      r"Vậy dàn ý so sánh theo từng tiêu chí, có điểm giống, điểm khác và phần lí giải."])]),
  ]),
 U(r"Ôn tập cuối năm: hệ thống kiến thức Ngữ văn 9", [
   r"<b>Thể loại đã học</b>: truyện truyền kì; thơ song thất lục bát; truyện thơ Nôm; nghị luận văn học; bi kịch; truyện trinh thám; thơ hiện đại (bảy chữ, tám chữ, tự do); nghị luận xã hội; văn bản thông tin.",
   r"<b>Tiếng Việt</b>: điển tích, điển cố; yếu tố Hán Việt; chơi chữ, điệp thanh, điệp vần; chữ Nôm, chữ quốc ngữ; trích dẫn tài liệu; câu rút gọn, câu đặc biệt; câu ghép; liên kết câu, đoạn; thuật ngữ và phương tiện phi ngôn ngữ.",
   r"<b>Viết</b>: truyện kể sáng tạo; phân tích tác phẩm thơ, truyện; nghị luận về vấn đề cần giải quyết; nghị luận xã hội; văn bản kiến nghị; làm thơ tám chữ; kể lại chuyến đi; so sánh hai tác phẩm.",
  ], tb([["Học kì II", "Thể loại", "Tác phẩm tiêu biểu"], ["Bài 6", "truyện trinh thám", "Ba chàng sinh viên"], ["Bài 7", "thơ hiện đại", "Mưa xuân"], ["Bài 8", "nghị luận xã hội", "Đấu tranh cho… hoà bình"], ["Bài 9", "văn bản thông tin", "Yên Tử, núi thiêng"], ["Bài 10", "nghị luận văn học", "về vai trò văn học"]], [70, 130, 160], "Bảng ôn tập học kì II"),
  [(r"Đối chiếu đặc trưng thể loại", r"Lập bảng: thể loại – yếu tố đặc trưng – câu hỏi thường gặp → luyện nhận diện nhanh.",
    [(r"Nêu yếu tố đặc trưng cần chú ý khi đọc: a) truyện trinh thám; b) bi kịch; c) văn bản thông tin.", [
      r"a) Truyện trinh thám: vụ án, manh mối, thám tử, quá trình suy luận, lời giải.",
      r"b) Bi kịch: xung đột không thể điều hoà, nhân vật bi kịch, lời thoại, chỉ dẫn sân khấu.",
      r"c) Văn bản thông tin: cách triển khai thông tin, đề mục, sa-pô, phương tiện phi ngôn ngữ, thuật ngữ.",
      r"Vậy mỗi thể loại có những yếu tố đặc trưng riêng, cần dựa vào đó để đọc hiểu và trả lời câu hỏi."])]),
  ]),
 ]),
CH(r"Ôn thi vào lớp 10", [
  r"Đề thi vào lớp 10 môn Ngữ văn (theo chương trình 2018) thường gồm hai phần: <b>Đọc hiểu</b> (văn bản ngoài sách giáo khoa) và <b>Viết</b> (đoạn văn nghị luận văn học và bài văn nghị luận xã hội, hoặc ngược lại).",
  r"Cấu trúc, số câu, số chữ cụ thể do từng tỉnh, thành phố quy định — cần xem đề minh hoạ của địa phương.",
 ], [
 U(r"Phần đọc hiểu văn bản ngoài sách giáo khoa", [
   r"Câu hỏi đọc hiểu được chia theo mức độ: <b>nhận biết</b> (thể loại, phương thức biểu đạt, ngôi kể, thể thơ, chi tiết, từ ngữ); <b>thông hiểu</b> (nội dung một đoạn, tác dụng biện pháp tu từ, ý nghĩa chi tiết, tâm trạng nhân vật, chủ đề); <b>vận dụng</b> (rút ra bài học, bày tỏ đồng tình/không đồng tình, liên hệ bản thân).",
   r"Kĩ năng: đọc kĩ văn bản 2 lần, gạch chân từ khoá trong câu hỏi (“chỉ ra”, “nêu tác dụng”, “vì sao”, “em có đồng tình…”); trả lời đúng trọng tâm, đủ ý; với câu tác dụng tu từ dùng công thức gọi tên – chỉ ra – tác dụng hình ảnh – nội dung – tình cảm; với câu vận dụng nêu rõ quan điểm và 2–3 lí lẽ.",
   r"Lỗi thường gặp: trả lời lan man, chép lại văn bản; nhầm phương thức biểu đạt với thể loại; nêu tác dụng chung chung (“làm câu văn hay hơn”) mà không gắn với nội dung cụ thể.",
  ], tl([("Nhận biết", "thể loại, chi tiết"), ("Thông hiểu", "tác dụng, ý nghĩa"), ("Vận dụng", "bài học, quan điểm")], "Ba mức độ câu hỏi đọc hiểu", h=100),
  [(r"Trả lời câu hỏi đọc hiểu theo mức độ", r"Xác định mức độ câu hỏi → trả lời ngắn (nhận biết) hoặc theo công thức (thông hiểu) hoặc theo cấu trúc quan điểm – lí lẽ – liên hệ (vận dụng).",
    [(r"Cho câu thơ: “Mặt trời của bắp thì nằm trên đồi / Mặt trời của mẹ, em nằm trên lưng” (Nguyễn Khoa Điềm). a) Chỉ ra biện pháp tu từ ở câu thứ hai. b) Nêu tác dụng.", [
      r"a) “Mặt trời của mẹ” chỉ đứa con ⇒ biện pháp ẩn dụ (dựa trên nét tương đồng: con quan trọng, ấm áp, là nguồn sống với mẹ như mặt trời với muôn vật).",
      r"b) Tác dụng hình ảnh: tạo hình ảnh đẹp, độc đáo, đặt cạnh “mặt trời của bắp” ở câu trên tạo phép đối.",
      r"Tác dụng nội dung: khẳng định đứa con là niềm hạnh phúc, niềm tin, nguồn sức mạnh của người mẹ.",
      r"Vậy câu thơ dùng ẩn dụ “mặt trời của mẹ” để ngợi ca tình mẫu tử thiêng liêng, ấm áp."])]),
  ]),
 U(r"Viết đoạn văn nghị luận văn học (khoảng 200 chữ)", [
   r"Đoạn văn nghị luận văn học thường yêu cầu phân tích / cảm nhận một đoạn thơ, một chi tiết, một nhân vật hoặc nét đặc sắc nghệ thuật. Hình thức đoạn: viết liền mạch, không xuống dòng; có câu mở đoạn (nêu vấn đề), các câu phát triển (phân tích có trích dẫn), câu kết (đánh giá).",
   r"Mô hình đoạn văn thường dùng: <b>diễn dịch</b> (câu chủ đề ở đầu), <b>quy nạp</b> (câu chủ đề ở cuối), <b>tổng – phân – hợp</b>. Mỗi ý cần có bằng chứng (câu thơ, chi tiết) và lí lẽ phân tích nghệ thuật (từ ngữ, hình ảnh, biện pháp tu từ, vần nhịp).",
   r"Lưu ý về dung lượng: bám sát yêu cầu số chữ (sai lệch không quá nhiều); phân bố thời gian hợp lí; chú ý chính tả, diễn đạt, dùng từ chính xác.",
  ], bx([("Câu mở", "vấn đề"), ("Phân tích", "dẫn chứng + lí lẽ"), ("Câu kết", "đánh giá")], "Cấu trúc đoạn văn nghị luận văn học", w=106),
  [(r"Lập ý đoạn văn nghị luận văn học", r"Đọc đề → xác định đối tượng và yêu cầu → chọn 3 ý phân tích (nội dung + nghệ thuật) → câu mở và câu kết.",
    [(r"Lập ý cho đoạn văn (khoảng 200 chữ) phân tích hai câu: “Buồn trông cửa bể chiều hôm / Thuyền ai thấp thoáng cánh buồm xa xa?” (Truyện Kiều).", [
      r"Câu mở: Hai câu thơ mở đầu chuỗi “Buồn trông” thể hiện nỗi nhớ nhà, khát khao trở về của Thuý Kiều.",
      r"Ý 1: không gian “cửa bể chiều hôm” — rộng lớn, thời điểm chiều tà gợi nỗi buồn, nhớ nhà.",
      r"Ý 2: hình ảnh “cánh buồm xa xa”, từ láy “thấp thoáng” — cánh buồm nhỏ bé, mờ mịt gợi thân phận lẻ loi, ước mơ đoàn tụ xa vời.",
      r"Ý 3: câu hỏi tu từ “Thuyền ai…?” — sự bơ vơ, vô định; điệp ngữ “Buồn trông” mở đầu nhịp buồn triền miên.",
      r"Câu kết: bằng bút pháp tả cảnh ngụ tình, Nguyễn Du đã khắc hoạ tinh tế nỗi buồn nhớ của Kiều, thể hiện niềm cảm thương sâu sắc.",
      r"Vậy đoạn văn gồm câu mở, ba ý phân tích (không gian, hình ảnh, câu hỏi tu từ) và câu kết đánh giá."])]),
  ]),
 U(r"Viết bài văn nghị luận xã hội", [
   r"Đề nghị luận xã hội trong đề thi vào 10 thường bàn về một <b>vấn đề gần gũi với học sinh</b>: lòng biết ơn, ý chí, sự tự lập, trách nhiệm, ứng xử trên mạng xã hội, bảo vệ môi trường, áp lực học tập… Có thể là vấn đề tư tưởng, đạo lí hoặc hiện tượng đời sống, đôi khi yêu cầu đề xuất giải pháp.",
   r"Dàn ý chung: <b>Mở bài</b> dẫn dắt, nêu vấn đề; <b>Thân bài</b> giải thích → bàn luận (biểu hiện, vai trò/ý nghĩa hoặc thực trạng, nguyên nhân, hậu quả) → dẫn chứng tiêu biểu → phản đề (mở rộng) → giải pháp / bài học; <b>Kết bài</b> khẳng định, liên hệ bản thân.",
   r"Bí quyết đạt điểm cao: luận điểm rõ, mỗi luận điểm một đoạn; dẫn chứng xác thực, tiêu biểu (người thật việc thật nổi tiếng, nhân vật lịch sử, số liệu có nguồn); lập luận chặt chẽ; có góc nhìn riêng, sáng tạo; liên hệ chân thành; trình bày sạch đẹp.",
  ], tl([("Giải thích", "là gì"), ("Bàn luận", "vì sao, thế nào"), ("Phản đề", "mặt trái"), ("Bài học", "hành động")], "Các bước triển khai bài nghị luận xã hội", h=100),
  [(r"Lập dàn ý bài nghị luận xã hội", r"Giải thích từ khoá → bàn luận các khía cạnh với dẫn chứng → phản đề → bài học nhận thức và hành động.",
    [(r"Lập dàn ý bài văn: “Suy nghĩ của em về tinh thần tự học”.", [
      r"#Mở bài",
      r"Trong thời đại tri thức thay đổi nhanh, tự học là năng lực quyết định sự thành công của mỗi người.",
      r"#Thân bài",
      r"Giải thích: tự học là chủ động tìm tòi, lĩnh hội kiến thức, kĩ năng bằng nỗ lực của bản thân, không phụ thuộc hoàn toàn vào người dạy.",
      r"Vai trò: giúp hiểu sâu, nhớ lâu; rèn tính chủ động, kiên trì; giúp học suốt đời và thích ứng với sự thay đổi.",
      r"Dẫn chứng: Chủ tịch Hồ Chí Minh tự học nhiều ngoại ngữ trong những năm bôn ba; nhà toán học Lương Thế Vinh, nhiều tấm gương học sinh vượt khó.",
      r"Phản đề: phê phán lối học thụ động, học vẹt, lệ thuộc vào lời giải có sẵn hoặc công cụ trên mạng.",
      r"Bài học: lập kế hoạch tự học, biết khai thác sách và Internet có chọn lọc, kiên trì mỗi ngày.",
      r"#Kết bài",
      r"Tự học là chìa khoá mở cánh cửa tri thức; em sẽ rèn thói quen tự học để chuẩn bị cho chặng đường mới.",
      r"Vậy dàn ý gồm giải thích, vai trò, dẫn chứng, phản đề và bài học, đáp ứng yêu cầu bài nghị luận xã hội."])]),
  ]),
 ]),
]

G = {"9": G9}
