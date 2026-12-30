# Sổ tay Tiếng Anh 11 (Global Success – Kết nối tri thức). Giải thích tiếng Việt, ví dụ tiếng Anh. Lời giải: list các bước ("Vậy..." kết luận)
from ku_common import *
SUBJ = "Tiếng Anh"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def boxes(items, y=40, w=104, h=46, gap=14, x0=None, cls=("s f1", "s f2"), W=360):
    """Hàng hộp nối bằng mũi tên: items là list (tiêu đề, dòng phụ)."""
    n = len(items); tot = n * w + (n - 1) * gap; x = x0 if x0 is not None else (W - tot) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, y0=14, w=106, W=360):
    """Sơ đồ cây 1 gốc – nhiều nhánh."""
    n = len(kids); c0 = W / 2; out = R(c0 - 70, y0, 140, 30, "s f1", 8) + T(c0, y0 + 20, root, "t b")
    step = W / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(c0, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 44, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "")
    return out

def two(a, a2, b, b2, a3="", b3=""):
    """hai hộp so sánh; dòng thứ ba tuỳ chọn"""
    out = R(10, 20, 165, 72, "s f1", 8) + T(92, 44, a, "t b") + T(92, 64, a2, "t sm") + R(185, 20, 165, 72, "s f2", 8) + T(267, 44, b, "t b") + T(267, 64, b2, "t sm")
    if a3: out += T(92, 81, a3, "t sm")
    if b3: out += T(267, 81, b3, "t sm")
    return out

def stress(words, y=20, x0=20):
    """mỗi từ: (chuỗi âm tiết cách nhau '-', chỉ số âm tiết nhấn) – vẽ ô âm tiết, ô nhấn tô đậm"""
    out = ""
    for r, (wd, k) in enumerate(words):
        syl = wd.split("-"); x = x0; yy = y + r * 36
        for i, s in enumerate(syl):
            bw = max(40, 9 * len(s) + 14)
            out += R(x, yy, bw, 28, "s f1" if i == k else "s thin", 6) + T(x + bw / 2, yy + 19, s.upper() if i == k else s, "t b" if i == k else "t sm")
            x += bw + 4
    return out

def tl2(past_lab, past_sub, now_lab, now_sub):
    """trục thời gian: một mốc quá khứ đã kết thúc và một khoảng kéo dài đến hiện tại"""
    out = Ar(20, 70, 350, 70, "s") + T(338, 92, "time", "t sm g")
    out += C(80, 70, 7, "s f1") + T(80, 50, past_lab, "t b") + T(80, 96, past_sub, "t sm")
    out += R(150, 62, 150, 16, "s f2", 4) + C(300, 70, 6, "s a") + T(225, 50, now_lab, "t b") + T(225, 96, now_sub, "t sm") + T(300, 116, "now", "t sm a")
    return out

def linkfig(words, links, y=24, W=380):
    """hàng ô từ; links là chỉ số i được nối âm với từ i+1 (vẽ cung bên dưới)"""
    ws = [8 * len(w) + 18 for w in words]; gap = 8; x = (W - sum(ws) - gap * (len(ws) - 1)) / 2; xs = []; out = ""
    for w, bw in zip(words, ws):
        xs.append(x); out += R(x, y, bw, 30, "s thin", 6) + T(x + bw / 2, y + 20, w, "t b"); x += bw + gap
    for i in links:
        a = xs[i] + ws[i] - 6; b = xs[i + 1] + 6
        out += P([(a, y + 34), ((a + b) / 2, y + 50), (b, y + 34)], "s a", False)
    return out

G11 = [
CH(r"Unit 1. A Long and Healthy Life", [
  r"Chủ đề: sống khoẻ và sống lâu – chế độ ăn, luyện tập, giấc ngủ, tuổi thọ (life expectancy).",
  r"Ngữ pháp: <b>quá khứ đơn</b> và <b>hiện tại hoàn thành</b> (phân biệt).",
  r"Từ vựng sức khoẻ: nutrient, immune system, work out, balanced diet, life expectancy…",
 ], [
 U(r"Quá khứ đơn và hiện tại hoàn thành", [
   r"<b>Quá khứ đơn</b> (S + V2/V-ed): hành động đã xảy ra và <b>kết thúc</b> tại một thời điểm xác định trong quá khứ. Dấu hiệu: yesterday, last week/year, ago, in 2010, when I was a child. Ví dụ: <i>My grandfather gave up smoking ten years ago.</i>",
   r"<b>Hiện tại hoàn thành</b> (S + have/has + V3/V-ed): hành động xảy ra trong quá khứ <b>không rõ thời điểm</b>, hoặc bắt đầu trong quá khứ và <b>kéo dài đến hiện tại</b>, hoặc có kết quả liên quan đến hiện tại. Dấu hiệu: for, since, already, yet, just, ever, never, so far, recently, up to now. Ví dụ: <i>She has exercised every morning since last year.</i>",
   r"<b>for</b> + khoảng thời gian (for three years, for a long time); <b>since</b> + mốc thời gian (since 2020, since I was ten). Câu “It is/has been + khoảng thời gian + since + S + V2” tương đương “S + have/has + (not) V3 + for…”.",
   r"Lưu ý hay nhầm: đã có mốc quá khứ xác định (yesterday, ago, last…) thì <b>không</b> dùng hiện tại hoàn thành: nói <i>I saw the doctor yesterday</i>, không nói <i>I have seen the doctor yesterday</i>. Câu hỏi <i>When…?</i> luôn đi với quá khứ đơn.",
  ], S(370, 126, tl2("V2/V-ed", "ended: yesterday, ago", "have/has + V3", "for / since → now"), cap="Quá khứ đơn: điểm đã kết thúc; hiện tại hoàn thành: kéo dài tới bây giờ"),
  [(r"Chia động từ quá khứ đơn hay hiện tại hoàn thành", r"Tìm dấu hiệu: mốc quá khứ xác định (ago, last, in + năm đã qua, When…?) ⇒ quá khứ đơn; for/since, already, yet, ever, never, so far ⇒ hiện tại hoàn thành.",
    [(r"Chia động từ: <i>a) I (not eat) fast food since last month. b) My uncle (run) a marathon two years ago. c) (you / ever / try) yoga?</i>", [
      r"Câu a: “since last month” – kéo dài đến hiện tại ⇒ <i>haven't eaten</i>.",
      r"Câu b: “two years ago” – mốc đã kết thúc ⇒ <i>ran</i>.",
      r"Câu c: “ever” hỏi về trải nghiệm tới nay ⇒ <i>Have you ever tried</i>.",
      r"Vậy: a) haven't eaten; b) ran; c) Have you ever tried yoga?"])]),
   (r"Viết lại câu với for/since", r"Chuyển “S + last + V2 + … ago/in…” ⇒ “S + haven't/hasn't + V3 + for/since…”; hoặc “It is + khoảng + since + S + last + V2”.",
    [(r"Viết lại: <i>The last time I went to the gym was three weeks ago.</i> → <i>I haven't…</i>", [
      r"“The last time … was three weeks ago” nghĩa là từ ba tuần trước đến nay không còn đi.",
      r"Dùng hiện tại hoàn thành phủ định với “for” + khoảng thời gian: <i>haven't been to the gym for three weeks</i>.",
      r"Vậy: <i>I haven't been to the gym for three weeks.</i>"])]),
  ]),
 U(r"Từ vựng sức khoẻ và tuổi thọ", [
   r"Danh từ: <b>life expectancy</b> (tuổi thọ trung bình), <b>nutrient</b> (chất dinh dưỡng), <b>immune system</b> (hệ miễn dịch), <b>balanced diet</b> (chế độ ăn cân bằng), <b>longevity</b> (sự sống lâu), <b>ingredient</b> (thành phần).",
   r"Động từ / cụm động từ: <b>work out</b> (tập luyện), <b>boost</b> (tăng cường), <b>cut down on</b> (cắt giảm), <b>give up</b> (từ bỏ), <b>stay in shape</b> (giữ dáng). Tính từ: <b>fit</b>, <b>active</b>, <b>processed</b> (đã chế biến sẵn), <b>nutritious</b> (bổ dưỡng).",
   r"Bí quyết sống khoẻ thường gặp trong bài đọc: ăn nhiều rau quả, giảm đường và đồ ăn chế biến sẵn (<i>cut down on sugar and processed food</i>), tập thể dục đều đặn, ngủ đủ 7–9 tiếng, giữ tinh thần lạc quan và các mối quan hệ xã hội.",
   r"Họ từ hay gặp: health (n) – healthy (adj) – healthily (adv); nutrition (n) – nutritious (adj); expect (v) – expectancy (n); active (adj) – activity (n).",
  ], S(370, 140, tree("A healthy life", [("Diet", "fruit, vegetables"), ("Exercise", "work out daily"), ("Sleep &amp; mind", "7–9 hours, relax")], w=112, W=370), cap="Ba trụ cột của lối sống khoẻ mạnh"),
  [(r"Điền từ / cụm từ chủ đề sức khoẻ", r"Xác định từ loại cần điền (danh từ, động từ, tính từ), rồi chọn từ có nghĩa phù hợp với chủ đề.",
    [(r"Chọn: <i>boost / cut down on / life expectancy</i>. <i>a) You should ___ sugary drinks. b) Vitamin C can ___ your immune system. c) The ___ in Japan is among the highest in the world.</i>", [
      r"Câu a: sau “should” cần động từ; nghĩa “giảm bớt đồ uống có đường” ⇒ <i>cut down on</i>.",
      r"Câu b: “tăng cường hệ miễn dịch” ⇒ <i>boost</i>.",
      r"Câu c: sau “The” cần danh từ chỉ tuổi thọ của một nước ⇒ <i>life expectancy</i>.",
      r"Vậy: a) cut down on; b) boost; c) life expectancy."])]),
   (r"Chọn dạng đúng của từ", r"Trước danh từ dùng tính từ; sau động từ thường (bổ nghĩa động từ) dùng trạng từ; sau mạo từ/tính từ dùng danh từ.",
    [(r"Cho dạng đúng: <i>a) Green vegetables are very (nutrition). b) He eats (health) and goes jogging every day.</i>", [
      r"Câu a: sau “very” cần tính từ ⇒ <i>nutritious</i>.",
      r"Câu b: bổ nghĩa cho động từ “eats” cần trạng từ ⇒ <i>healthily</i>.",
      r"Vậy: a) nutritious; b) healthily."])]),
  ]),
 ]),
CH(r"Unit 2. The Generation Gap", [
  r"Chủ đề: khoảng cách thế hệ, gia đình đa thế hệ, khác biệt về quan điểm và cách giải quyết xung đột.",
  r"Ngữ pháp: động từ khuyết thiếu <b>must, have to, should</b> (bắt buộc, cấm, lời khuyên).",
  r"Phát âm: <b>dạng rút gọn</b> (contracted forms) như I'm, don't, mustn't, shouldn't.",
 ], [
 U(r"Động từ khuyết thiếu must, have to, should", [
   r"<b>must + V</b>: sự bắt buộc xuất phát từ <b>người nói</b> (ý kiến, cảm nhận cá nhân) hoặc quy định trên biển báo, nội quy. Ví dụ: <i>I must call my grandmother tonight.</i> <b>have to + V</b>: bắt buộc do <b>hoàn cảnh bên ngoài</b> (luật lệ, người khác yêu cầu). Ví dụ: <i>We have to wear uniforms at school.</i>",
   r"Phủ định khác nghĩa hoàn toàn: <b>mustn't</b> = cấm, không được phép (<i>You mustn't use your phone in the exam.</i>); <b>don't/doesn't have to</b> = không cần thiết (<i>You don't have to cook tonight – we're eating out.</i>).",
   r"<b>should / shouldn't + V</b>: lời khuyên, điều nên/không nên làm. Ví dụ: <i>Teenagers should respect their parents' opinions.</i> Mức độ mạnh: must &gt; have to &gt; should.",
   r"<i>must</i> chỉ có dạng hiện tại; nói về quá khứ hoặc tương lai dùng <b>had to / will have to</b>. Câu hỏi với have to cần trợ động từ: <i>Do you have to…?</i>",
  ], S(380, 128, table(10, 10, [["Cấu trúc", "Nghĩa", "Ví dụ"], ["must", "bắt buộc (người nói)", "I must study harder."], ["have to", "bắt buộc (bên ngoài)", "We have to obey rules."], ["mustn't", "cấm", "You mustn't smoke here."], ["don't have to", "không cần", "You don't have to pay."]], [90, 125, 145], rh=22), cap="Nghĩa của must, have to và dạng phủ định"),
  [(r"Chọn must / mustn't / have to / don't have to / should", r"Xác định nghĩa: bắt buộc (từ ai?), cấm, không cần thiết hay lời khuyên; chú ý chủ ngữ ngôi ba số ít (has to / doesn't have to).",
    [(r"Điền: <i>a) It's a free concert, so you ___ buy a ticket. b) Students ___ cheat in exams. c) You look tired. You ___ go to bed early. d) In many families, children ___ help with the housework.</i>", [
      r"Câu a: buổi hoà nhạc miễn phí – không cần mua vé ⇒ <i>don't have to</i>.",
      r"Câu b: gian lận là điều bị cấm ⇒ <i>mustn't</i>.",
      r"Câu c: lời khuyên khi thấy ai đó mệt ⇒ <i>should</i>.",
      r"Câu d: nghĩa vụ do gia đình (bên ngoài) đặt ra ⇒ <i>have to</i>.",
      r"Vậy: a) don't have to; b) mustn't; c) should; d) have to."])]),
   (r"Viết lại câu giữ nguyên nghĩa", r"“It is necessary for sb to V” = sb has to/must V; “It isn't necessary…” = don't have to; “It's a good idea to…” = should; “You are not allowed to…” = mustn't.",
    [(r"Viết lại: <i>It isn't necessary for my brother to get up early on Sundays.</i>", [
      r"“It isn't necessary” mang nghĩa không cần thiết ⇒ dùng <i>don't/doesn't have to</i>.",
      r"Chủ ngữ “my brother” ngôi ba số ít ⇒ <i>doesn't have to</i>.",
      r"Vậy: <i>My brother doesn't have to get up early on Sundays.</i>"])]),
  ]),
 U(r"Từ vựng khoảng cách thế hệ và dạng rút gọn", [
   r"Từ vựng: <b>generation gap</b> (khoảng cách thế hệ), <b>nuclear family</b> (gia đình hạt nhân: bố mẹ và con), <b>extended family</b> (gia đình nhiều thế hệ), <b>conflict</b> (xung đột), <b>values</b> (giá trị, quan niệm), <b>traditional / modern</b>, <b>open-minded</b> (cởi mở), <b>conservative</b> (bảo thủ), <b>attitude</b> (thái độ).",
   r"Các thế hệ thường nhắc tới: <b>Baby Boomers</b> (khoảng 1946–1964), <b>Generation X</b> (khoảng 1965–1980), <b>Millennials / Generation Y</b> (khoảng 1981–1996), <b>Generation Z</b> (khoảng 1997–2012); mốc năm chỉ mang tính tương đối.",
   r"Giải quyết bất đồng: <b>listen to each other</b>, <b>respect differences</b>, <b>share opinions</b>, <b>compromise</b> (thoả hiệp), <b>spend quality time together</b>.",
   r"<b>Dạng rút gọn</b>: khi nói, trợ động từ/động từ khuyết thiếu thường được rút gọn và đọc nhẹ: I am → <b>I'm</b>, do not → <b>don't</b> /dəʊnt/, must not → <b>mustn't</b> /ˈmʌsnt/ (không đọc âm /t/ đầu), should not → <b>shouldn't</b>, they have → <b>they've</b>.",
  ], S(380, 110, table(10, 10, [["Dạng đầy đủ", "Rút gọn", "Dạng đầy đủ", "Rút gọn"], ["I am", "I'm", "must not", "mustn't"], ["do not", "don't", "should not", "shouldn't"], ["they have", "they've", "will not", "won't"]], [95, 80, 105, 80], rh=22), cap="Một số dạng rút gọn thường gặp"),
  [(r"Chọn từ đúng chủ đề gia đình", r"Dựa vào định nghĩa: gia đình 2 thế hệ ⇒ nuclear; nhiều thế hệ ⇒ extended; cởi mở ⇒ open-minded; giữ quan niệm cũ ⇒ conservative.",
    [(r"Chọn: <i>extended / open-minded / generation gap</i>. <i>a) My grandparents, parents and I live together in an ___ family. b) The ___ causes some arguments about fashion. c) My dad is ___; he always listens to new ideas.</i>", [
      r"Câu a: ba thế hệ sống chung ⇒ <i>extended</i>.",
      r"Câu b: tranh cãi do khác biệt giữa các thế hệ ⇒ <i>generation gap</i>.",
      r"Câu c: luôn lắng nghe ý tưởng mới ⇒ <i>open-minded</i>.",
      r"Vậy: a) extended; b) generation gap; c) open-minded."])]),
  ]),
 ]),
CH(r"Unit 3. Cities of the Future", [
  r"Chủ đề: thành phố thông minh, bền vững trong tương lai (smart city, sustainable, infrastructure).",
  r"Ngữ pháp: <b>động từ trạng thái dùng ở thể tiếp diễn</b> (think, have, see, taste, look…).",
  r"Phát âm: <b>nối âm</b> phụ âm – nguyên âm (linking).",
 ], [
 U(r"Động từ trạng thái ở thể tiếp diễn", [
   r"<b>Động từ trạng thái</b> (stative verbs) chỉ suy nghĩ, cảm xúc, sở hữu, giác quan: know, believe, like, want, own, belong, see, hear, smell, taste… thường <b>không</b> chia tiếp diễn: <i>I believe cities will be greener.</i>",
   r"Một số động từ có <b>hai nghĩa</b>: nghĩa trạng thái ⇒ thì đơn; nghĩa hành động ⇒ được dùng tiếp diễn. <b>think</b>: <i>I think it's a good idea</i> (cho rằng) / <i>I'm thinking about the project</i> (đang suy nghĩ). <b>have</b>: <i>She has a flat</i> (sở hữu) / <i>We're having lunch</i> (đang ăn).",
   r"<b>see</b>: <i>I see what you mean</i> (hiểu) / <i>I'm seeing the dentist tomorrow</i> (gặp, có hẹn). <b>taste, smell</b>: <i>The soup tastes salty</i> (có vị) / <i>She is tasting the soup</i> (đang nếm). <b>look</b>: <i>You look tired</i> (trông có vẻ) / <i>I'm looking at the map</i> (đang nhìn).",
   r"Mẹo: nếu động từ diễn tả một <b>hành động có chủ ý</b>, có thể bắt đầu và kết thúc, thì dùng được thể tiếp diễn; nếu chỉ trạng thái, ý kiến, cảm nhận thì dùng thì đơn.",
  ], S(390, 128, table(10, 10, [["Động từ", "Trạng thái (thì đơn)", "Hành động (tiếp diễn)"], ["think", "cho rằng", "đang suy nghĩ về"], ["have", "có, sở hữu", "đang ăn/uống/có tiệc"], ["see", "hiểu, thấy", "gặp, hẹn gặp"], ["taste", "có vị", "đang nếm"]], [80, 135, 155], rh=22), cap="Động từ hai nghĩa: trạng thái và hành động"),
  [(r"Chia động từ ở thì đơn hay tiếp diễn", r"Xác định nghĩa của động từ trong câu: trạng thái/ý kiến ⇒ thì đơn; hành động đang diễn ra ⇒ tiếp diễn.",
    [(r"Chia động từ: <i>a) I (think) smart cities are safer. b) Be quiet! Dad (think) about our travel plan. c) They (have) a meeting about the new metro line at the moment.</i>", [
      r"Câu a: “think” = cho rằng (ý kiến) ⇒ <i>think</i>.",
      r"Câu b: “Be quiet!” và “think about” = đang suy nghĩ (hành động) ⇒ <i>is thinking</i>.",
      r"Câu c: “have a meeting” = đang họp (hành động), có “at the moment” ⇒ <i>are having</i>.",
      r"Vậy: a) think; b) is thinking; c) are having."])]),
   (r"Tìm lỗi sai", r"Kiểm tra từng động từ trạng thái bị chia tiếp diễn sai nghĩa (believe, know, own, belong…).",
    [(r"Tìm lỗi: <i>Look! The city is looking amazing at night, and I am knowing why tourists love it.</i>", [
      r"“is looking amazing” mang nghĩa trông có vẻ (trạng thái) ⇒ sửa thành <i>looks</i>.",
      r"“am knowing” sai vì know là động từ trạng thái ⇒ sửa thành <i>know</i>.",
      r"Vậy câu đúng: <i>Look! The city looks amazing at night, and I know why tourists love it.</i>"])]),
  ]),
 U(r"Từ vựng thành phố tương lai và nối âm", [
   r"Từ vựng: <b>smart city</b>, <b>sustainable</b> (bền vững), <b>infrastructure</b> (cơ sở hạ tầng), <b>urban</b> (đô thị) / <b>urbanisation</b> (đô thị hoá), <b>overcrowded</b> (quá đông), <b>green space</b> (không gian xanh), <b>public transport</b>, <b>carbon emissions</b> (khí thải carbon), <b>renewable energy</b> (năng lượng tái tạo), <b>high-rise building</b> (nhà cao tầng).",
   r"Đặc điểm thành phố tương lai: giao thông thông minh (cảm biến điều khiển đèn giao thông), nhà dùng năng lượng mặt trời, vườn trên mái (<i>rooftop gardens</i>), xe điện, dữ liệu giúp quản lí rác thải và năng lượng.",
   r"<b>Nối âm</b> (linking): khi một từ kết thúc bằng <b>phụ âm</b> và từ sau bắt đầu bằng <b>nguyên âm</b>, ta đọc nối phụ âm sang từ sau: <i>smart_energy</i>, <i>live_in_a city</i>, <i>green_area</i>, <i>turn_off</i>.",
   r"Nối âm giúp nói tự nhiên, trôi chảy; trong bài thi thường hỏi xác định chỗ nối âm trong câu.",
  ], S(380, 120, linkfig(["We", "live", "in", "a", "smart", "eco", "city"], [1, 2, 4]) + T(190, 104, "phụ âm cuối + nguyên âm đầu ⇒ đọc nối (‿)", "t sm"), cap="Nối âm phụ âm – nguyên âm"),
  [(r"Xác định chỗ nối âm", r"Tìm từ kết thúc bằng âm phụ âm (chú ý âm, không phải chữ) đứng trước từ bắt đầu bằng âm nguyên âm.",
    [(r"Đánh dấu nối âm: <i>Cities of the future will use clean energy.</i>", [
      r"“Cities” kết thúc bằng /z/, “of” bắt đầu bằng /ə/ ⇒ nối <i>Cities_of</i>.",
      r"“clean” kết thúc bằng /n/, “energy” bắt đầu bằng /e/ ⇒ nối <i>clean_energy</i>.",
      r"Vậy: <i>Cities_of the future will use clean_energy.</i>"])]),
   (r"Chọn từ chủ đề đô thị", r"Đọc ngữ cảnh, chọn danh từ/tính từ phù hợp nghĩa.",
    [(r"Chọn: <i>infrastructure / overcrowded / sustainable</i>. <i>a) The city is ___, with too many people and cars. b) A ___ city uses resources without harming future generations. c) Roads and bridges are part of the city's ___.</i>", [
      r"Câu a: quá nhiều người và xe ⇒ <i>overcrowded</i>.",
      r"Câu b: dùng tài nguyên mà không gây hại cho thế hệ sau ⇒ <i>sustainable</i>.",
      r"Câu c: đường, cầu thuộc cơ sở hạ tầng ⇒ <i>infrastructure</i>.",
      r"Vậy: a) overcrowded; b) sustainable; c) infrastructure."])]),
  ]),
 ]),
CH(r"Unit 4. ASEAN and Viet Nam", [
  r"Chủ đề: Hiệp hội các quốc gia Đông Nam Á (ASEAN), vai trò của Việt Nam, các chương trình giao lưu thanh niên.",
  r"Ngữ pháp: <b>danh động từ</b> (gerund – V-ing) làm chủ ngữ và tân ngữ.",
  r"Phát âm: <b>trọng âm câu</b> (từ nội dung được nhấn, từ chức năng đọc lướt).",
 ], [
 U(r"Danh động từ làm chủ ngữ và tân ngữ", [
   r"<b>Danh động từ</b> (gerund) là dạng V-ing dùng như một danh từ. Làm <b>chủ ngữ</b>: động từ theo sau chia số ít: <i>Joining youth programmes helps students develop leadership skills.</i>",
   r"Làm <b>tân ngữ</b> sau một số động từ: enjoy, avoid, mind, suggest, consider, practise, finish, keep, miss, deny, admit, imagine, risk… Ví dụ: <i>She suggested organising a cultural exchange.</i>",
   r"Sau <b>giới từ</b> luôn dùng V-ing: interested in, good at, look forward to, be used to, instead of, without, by… Ví dụ: <i>We are looking forward to meeting ASEAN delegates.</i> (to ở đây là giới từ).",
   r"Phủ định: <b>not + V-ing</b> (<i>I regret not taking part in the contest.</i>). Một số động từ đi được cả V-ing và to V với nghĩa gần như nhau: like, love, hate, begin, start, continue.",
  ], S(380, 140, tree("Gerund (V-ing)", [("Subject", "Swimming is fun."), ("After verbs", "enjoy reading"), ("After prep.", "good at drawing")], w=118, W=380), cap="Ba vị trí thường gặp của danh động từ"),
  [(r"Chia động từ V-ing hay to V", r"Nhận diện vị trí: đầu câu làm chủ ngữ, sau enjoy/avoid/suggest…, sau giới từ ⇒ V-ing; sau want/decide/hope/plan/agree ⇒ to V.",
    [(r"Chia động từ: <i>a) (Learn) about other cultures is interesting. b) They decided (send) volunteers to Laos. c) He is good at (speak) in public. d) I don't mind (help) you.</i>", [
      r"Câu a: đứng đầu câu làm chủ ngữ ⇒ <i>Learning</i>.",
      r"Câu b: sau “decide” dùng to V ⇒ <i>to send</i>.",
      r"Câu c: sau giới từ “at” ⇒ <i>speaking</i>.",
      r"Câu d: sau “mind” ⇒ <i>helping</i>.",
      r"Vậy: a) Learning; b) to send; c) speaking; d) helping."])]),
   (r"Viết lại câu dùng danh động từ làm chủ ngữ", r"Câu “It is + adj + to V…” có thể chuyển thành “V-ing… is + adj”.",
    [(r"Viết lại: <i>It is useful to take part in ASEAN youth programmes.</i>", [
      r"Đưa cụm “take part in ASEAN youth programmes” lên đầu câu dưới dạng V-ing.",
      r"Danh động từ làm chủ ngữ ⇒ động từ chia số ít <i>is</i>.",
      r"Vậy: <i>Taking part in ASEAN youth programmes is useful.</i>"])]),
  ]),
 U(r"ASEAN và trọng âm câu", [
   r"ASEAN (Association of Southeast Asian Nations) được thành lập ngày <b>8/8/1967</b> tại Bangkok (Thái Lan) với 5 thành viên sáng lập: Indonesia, Malaysia, Philippines, Singapore, Thái Lan. Việt Nam gia nhập ngày <b>28/7/1995</b>. Sách giáo khoa nói tới 10 nước thành viên; tháng 10/2025 Timor-Leste trở thành thành viên thứ 11.",
   r"Từ vựng: <b>member state</b> (nước thành viên), <b>charter</b> (hiến chương), <b>motto</b> (khẩu hiệu: <i>One Vision, One Identity, One Community</i>), <b>promote</b> (thúc đẩy), <b>cooperation</b> (hợp tác), <b>region / regional</b>, <b>cultural exchange</b>, <b>delegate</b> (đại biểu), <b>leadership</b>.",
   r"<b>Trọng âm câu</b>: nhấn vào <b>từ nội dung</b> (danh từ, động từ chính, tính từ, trạng từ, từ để hỏi, từ phủ định) và đọc lướt <b>từ chức năng</b> (mạo từ, giới từ, đại từ, trợ động từ, liên từ). Ví dụ: <i>VIET NAM JOINED ASEAN in NINETEEN NINETY-FIVE.</i>",
  ], S(400, 110, boxes([("1967", "ASEAN founded"), ("1995", "Viet Nam joins"), ("2015", "Community"), ("2025", "11th member")], y=26, w=90, gap=10, W=400) + T(200, 98, "ASEAN Community được thành lập 31/12/2015", "t sm g"), cap="Một số mốc của ASEAN"),
  [(r"Xác định từ được nhấn trong câu", r"Gạch dưới các từ nội dung (danh, động, tính, trạng từ, từ phủ định, từ để hỏi); từ chức năng thường không nhấn.",
    [(r"Từ nào được nhấn: <i>The students are planning a trip to Thailand.</i>", [
      r"Từ chức năng: the, are, a, to ⇒ đọc lướt.",
      r"Từ nội dung: students (danh từ), planning (động từ chính), trip (danh từ), Thailand (danh từ riêng).",
      r"Vậy các từ được nhấn: <i>STUDENTS, PLANNING, TRIP, THAILAND</i>."])]),
   (r"Điền từ về ASEAN", r"Dựa vào kiến thức về ASEAN và nghĩa của từ để chọn.",
    [(r"Điền: <i>1995 / promote / member states</i>. <i>a) Viet Nam joined ASEAN in ___. b) ASEAN aims to ___ peace and economic growth. c) The ___ cooperate in many fields.</i>", [
      r"Câu a: Việt Nam gia nhập ASEAN năm <i>1995</i>.",
      r"Câu b: sau “aims to” cần động từ nghĩa “thúc đẩy” ⇒ <i>promote</i>.",
      r"Câu c: danh từ số nhiều làm chủ ngữ “các nước thành viên” ⇒ <i>member states</i>.",
      r"Vậy: a) 1995; b) promote; c) member states."])]),
  ]),
 ]),
CH(r"Unit 5. Global Warming", [
  r"Chủ đề: hiện tượng nóng lên toàn cầu – nguyên nhân (khí nhà kính, phá rừng), hậu quả và giải pháp.",
  r"Ngữ pháp: <b>danh động từ và phân từ hiện tại</b>; <b>mệnh đề phân từ</b> (V-ing / V3) rút gọn.",
  r"Từ vựng: greenhouse gas, fossil fuel, deforestation, carbon dioxide, sea level, extreme weather…",
 ], [
 U(r"Hiện tượng nóng lên toàn cầu: từ vựng và nguyên nhân – hậu quả", [
   r"<b>Hiệu ứng nhà kính</b> (greenhouse effect): khí nhà kính như <b>carbon dioxide</b> ($\mathrm{CO_2}$), <b>methane</b> ($\mathrm{CH_4}$) giữ nhiệt trong khí quyển. Khi lượng khí này tăng do <b>burning fossil fuels</b> (đốt nhiên liệu hoá thạch: than, dầu, khí đốt) và <b>deforestation</b> (phá rừng), Trái Đất nóng lên.",
   r"Hậu quả (effects): <b>melting ice caps / glaciers</b> (băng tan), <b>rising sea levels</b> (nước biển dâng), <b>extreme weather</b> (thời tiết cực đoan: heatwaves, droughts, floods), <b>loss of biodiversity</b>, thiếu nước và lương thực.",
   r"Giải pháp: <b>switch to renewable energy</b> (chuyển sang năng lượng tái tạo), <b>plant trees</b>, <b>reduce carbon footprint</b>, dùng phương tiện công cộng, tiết kiệm điện. Từ chỉ quan hệ nhân – quả: <i>cause, lead to, result in</i> (gây ra) / <i>result from, be caused by</i> (do… gây ra).",
   r"Lưu ý: <i>A leads to / results in B</i> (A là nguyên nhân); <i>B results from A</i> (B là kết quả). Hay nhầm hai cụm này khi viết lại câu.",
  ], S(400, 120, boxes([("Causes", "fossil fuels"), ("More CO₂", "heat trapped"), ("Warming", "+ temperature"), ("Effects", "rising seas")], y=30, w=90, gap=10, W=400) + T(200, 104, "deforestation cũng làm tăng lượng CO₂", "t sm g"), cap="Chuỗi nguyên nhân – hậu quả của hiện tượng nóng lên toàn cầu"),
  [(r"Dùng cụm từ chỉ nguyên nhân – kết quả", r"Xác định đâu là nguyên nhân (A), đâu là kết quả (B): A leads to/results in/causes B; B results from/is caused by A.",
    [(r"Viết lại: <i>Burning fossil fuels causes global warming.</i> → <i>Global warming results ___</i>", [
      r"Nguyên nhân: burning fossil fuels; kết quả: global warming.",
      r"Kết quả đứng làm chủ ngữ ⇒ dùng <i>results from</i> + nguyên nhân.",
      r"Vậy: <i>Global warming results from burning fossil fuels.</i>"])]),
   (r"Điền từ chủ đề khí hậu", r"Đọc ngữ cảnh nguyên nhân/hậu quả và chọn danh từ/động từ phù hợp.",
    [(r"Chọn: <i>deforestation / sea levels / renewable</i>. <i>a) Cutting down forests, or ___, adds to global warming. b) Rising ___ threaten coastal cities. c) We should use ___ energy such as solar and wind power.</i>", [
      r"Câu a: chặt phá rừng ⇒ <i>deforestation</i>.",
      r"Câu b: “rising … threaten coastal cities” ⇒ <i>sea levels</i>.",
      r"Câu c: năng lượng mặt trời, gió là năng lượng tái tạo ⇒ <i>renewable</i>.",
      r"Vậy: a) deforestation; b) sea levels; c) renewable."])]),
  ]),
 U(r"Danh động từ, phân từ hiện tại và mệnh đề phân từ", [
   r"Cùng dạng V-ing nhưng khác chức năng: <b>danh động từ</b> đóng vai trò danh từ (<i>Planting trees is important.</i>); <b>phân từ hiện tại</b> đóng vai trò tính từ hoặc tạo mệnh đề phân từ (<i>the melting ice</i> – băng đang tan; <i>The man planting trees is my uncle.</i>).",
   r"<b>Mệnh đề phân từ chủ động (V-ing)</b>: rút gọn mệnh đề quan hệ hoặc mệnh đề trạng ngữ khi hai vế <b>cùng chủ ngữ</b> và mang nghĩa chủ động. <i>People who live near the coast…</i> → <i>People living near the coast…</i>; <i>Because he felt tired, he went home.</i> → <i>Feeling tired, he went home.</i>",
   r"<b>Mệnh đề phân từ bị động (V3/V-ed)</b>: khi mang nghĩa bị động. <i>Gases which are produced by factories…</i> → <i>Gases produced by factories…</i>",
   r"Lưu ý: chủ ngữ của mệnh đề chính phải là chủ thể của phân từ; nếu không sẽ thành lỗi “phân từ treo” (<i>Walking along the beach, the plastic bottles…</i> là sai).",
  ], S(400, 116, table(10, 10, [["Dạng", "Nghĩa", "Ví dụ"], ["V-ing (danh động từ)", "danh từ", "Recycling saves energy."], ["V-ing (phân từ)", "chủ động", "people living there"], ["V3 (phân từ)", "bị động", "gases produced by cars"]], [130, 75, 175], rh=24), cap="Danh động từ và hai loại phân từ"),
  [(r"Rút gọn mệnh đề bằng phân từ", r"Bỏ đại từ quan hệ/liên từ và chủ ngữ trùng; nghĩa chủ động ⇒ V-ing; bị động ⇒ V3/V-ed (bỏ cả be).",
    [(r"Rút gọn: <i>a) Scientists who study climate change warn about rising temperatures. b) Forests which are destroyed every year release a lot of CO₂.</i>", [
      r"Câu a: “who study” – các nhà khoa học tự nghiên cứu (chủ động) ⇒ <i>studying</i>.",
      r"Câu a rút gọn: <i>Scientists studying climate change warn about rising temperatures.</i>",
      r"Câu b: “which are destroyed” – rừng bị phá (bị động) ⇒ <i>destroyed</i>.",
      r"Vậy: a) Scientists studying climate change warn…; b) Forests destroyed every year release a lot of CO₂."])]),
   (r"Phân biệt danh động từ và phân từ hiện tại", r"Hỏi: V-ing đóng vai danh từ (chủ ngữ, tân ngữ, sau giới từ) ⇒ danh động từ; bổ nghĩa cho danh từ hoặc rút gọn mệnh đề ⇒ phân từ.",
    [(r"V-ing nào là danh động từ, nào là phân từ: <i>a) Reducing waste is everyone's job. b) The rising temperature worries scientists.</i>", [
      r"Câu a: “Reducing waste” làm chủ ngữ của “is” ⇒ danh động từ.",
      r"Câu b: “rising” bổ nghĩa cho danh từ “temperature” (nhiệt độ đang tăng) ⇒ phân từ hiện tại.",
      r"Vậy: a) danh động từ; b) phân từ hiện tại."])]),
  ]),
 ]),
CH(r"Unit 6. Preserving Our Heritage", [
  r"Chủ đề: bảo tồn di sản văn hoá và thiên nhiên; các di sản thế giới của Việt Nam được UNESCO công nhận.",
  r"Ngữ pháp: <b>mệnh đề to V</b> (to-infinitive clauses) sau the first, the last, the only, so sánh nhất.",
  r"Từ vựng: heritage site, preserve, restore, tangible/intangible, promote, raise awareness…",
 ], [
 U(r"Mệnh đề to V (to-infinitive clauses)", [
   r"Mệnh đề quan hệ có thể được rút gọn thành <b>to V</b> khi danh từ đứng trước được bổ nghĩa bởi <b>the first, the second, the last, the only, the next</b> hoặc <b>so sánh nhất</b>. Ví dụ: <i>Ha Long Bay was the first site in Viet Nam that was recognised as a natural heritage.</i> → <i>…the first site in Viet Nam <b>to be recognised</b> as a natural heritage.</i>",
   r"Nghĩa <b>chủ động</b> ⇒ <b>to V</b>: <i>She was the only student who won the prize.</i> → <i>She was the only student to win the prize.</i> Nghĩa <b>bị động</b> ⇒ <b>to be V3</b>.",
   r"To V còn dùng để chỉ <b>mục đích</b> hoặc bổ nghĩa danh từ (việc cần làm): <i>There are many old houses to visit in Hoi An.</i> <i>We need to raise money to restore the temple.</i>",
   r"Lưu ý: chỉ rút gọn thành to V khi danh từ có các từ hạn định trên (the first/last/only…, so sánh nhất) hoặc chỉ mục đích; mệnh đề thông thường rút gọn bằng V-ing/V3.",
  ], S(390, 120, two("the first/last/only", "+ N + to V", "the first/last/only", "+ N + to be V3", "(chủ động)", "(bị động)") + T(180, 112, "the first city to host… / the first site to be listed…", "t sm g"), cap="Mệnh đề to V chủ động và bị động"),
  [(r"Rút gọn mệnh đề quan hệ bằng to V", r"Tìm danh từ có the first/last/only/so sánh nhất; bỏ đại từ quan hệ; chủ động ⇒ to V, bị động ⇒ to be V3.",
    [(r"Rút gọn: <i>a) Hue was the first city in Viet Nam that was listed as a World Heritage Site. b) He was the last person who left the museum.</i>", [
      r"Câu a: “the first city” + “that was listed” (bị động) ⇒ <i>to be listed</i>.",
      r"Câu a rút gọn: <i>Hue was the first city in Viet Nam to be listed as a World Heritage Site.</i>",
      r"Câu b: “the last person” + “who left” (chủ động) ⇒ <i>to leave</i>.",
      r"Vậy: a) …the first city in Viet Nam to be listed…; b) He was the last person to leave the museum."])]),
  ]),
 U(r"Di sản Việt Nam và từ vựng bảo tồn", [
   r"Từ vựng: <b>heritage</b> (di sản), <b>World Heritage Site</b>, <b>preserve / preservation</b> (bảo tồn), <b>restore / restoration</b> (trùng tu), <b>tangible</b> (vật thể) – <b>intangible</b> (phi vật thể), <b>ancient</b> (cổ), <b>citadel</b> (thành cổ), <b>complex of monuments</b> (quần thể di tích), <b>folk song</b> (dân ca), <b>raise awareness</b>, <b>tourist attraction</b>.",
   r"Di sản thế giới của Việt Nam (năm UNESCO công nhận): Quần thể di tích Cố đô Huế (1993), Vịnh Hạ Long (1994), Phố cổ Hội An (1999), Thánh địa Mỹ Sơn (1999), Phong Nha – Kẻ Bàng (2003), Hoàng thành Thăng Long (2010), Thành nhà Hồ (2011), Quần thể danh thắng Tràng An (2014).",
   r"Di sản văn hoá phi vật thể tiêu biểu: Nhã nhạc cung đình Huế (2003), Không gian văn hoá Cồng chiêng Tây Nguyên (2005), Quan họ Bắc Ninh (2009), Ca trù (2009), Đờn ca tài tử Nam Bộ (2013), Dân ca Ví, Giặm Nghệ Tĩnh (2014).",
   r"Cách bảo tồn di sản: <b>raise money</b> (gây quỹ), <b>organise clean-up activities</b>, <b>educate young people</b>, <b>use social media to promote</b> di sản, hạn chế xả rác và xâm hại di tích.",
  ], S(400, 168, table(10, 8, [["Di sản (tiếng Anh)", "Loại", "Năm"], ["Complex of Hue Monuments", "văn hoá", "1993"], ["Ha Long Bay", "thiên nhiên", "1994"], ["Hoi An Ancient Town", "văn hoá", "1999"], ["My Son Sanctuary", "văn hoá", "1999"], ["Phong Nha – Ke Bang", "thiên nhiên", "2003"], ["Trang An Landscape Complex", "hỗn hợp", "2014"]], [200, 110, 70], rh=22), cap="Một số di sản thế giới của Việt Nam"),
  [(r"Chọn dạng đúng của từ (họ từ preserve, restore)", r"Sau mạo từ/tính từ ⇒ danh từ (preservation, restoration); sau động từ khuyết thiếu ⇒ động từ; trước danh từ ⇒ tính từ.",
    [(r"Cho dạng đúng: <i>a) The (preserve) of heritage sites needs everyone's help. b) The temple was (restore) last year. c) Ca tru is an (tangible) cultural heritage.</i>", [
      r"Câu a: sau “The” và trước “of” cần danh từ ⇒ <i>preservation</i>.",
      r"Câu b: bị động quá khứ “was + V3” ⇒ <i>restored</i>.",
      r"Câu c: ca trù là di sản phi vật thể; “an” đứng trước nguyên âm ⇒ <i>intangible</i>.",
      r"Vậy: a) preservation; b) restored; c) intangible."])]),
  ]),
 ]),
CH(r"Unit 7. Education Options for School-leavers", [
  r"Chủ đề: lựa chọn sau khi tốt nghiệp THPT – đại học, cao đẳng, trường nghề, học việc, đi làm, gap year.",
  r"Ngữ pháp: <b>danh động từ hoàn thành</b> (having V3) và <b>phân từ hoàn thành</b>.",
  r"Từ vựng: academic, vocational, apprenticeship, degree, qualification, tuition fee…",
 ], [
 U(r"Danh động từ hoàn thành và phân từ hoàn thành", [
   r"<b>Danh động từ hoàn thành</b> (perfect gerund): <b>having + V3</b>, dùng như danh từ để nhấn mạnh hành động đã xảy ra <b>trước</b> hành động của động từ chính. Thường gặp sau: deny, admit, regret, remember, forget, be proud of, thank sb for, apologise for… Ví dụ: <i>He regrets having dropped out of school.</i>",
   r"<b>Phân từ hoàn thành</b> (perfect participle): <b>Having + V3, S + V…</b> – rút gọn mệnh đề khi hai hành động <b>cùng chủ ngữ</b>, hành động thứ nhất hoàn tất rồi mới đến hành động thứ hai. Ví dụ: <i>After she had finished school, she applied for an apprenticeship.</i> → <i>Having finished school, she applied for an apprenticeship.</i>",
   r"Dạng bị động: <b>having been + V3</b>. Ví dụ: <i>Having been accepted to university, he moved to Ha Noi.</i> Phủ định: <b>not having + V3</b>.",
   r"Phân biệt: danh động từ hoàn thành có <b>vai trò danh từ</b> (tân ngữ, sau giới từ); phân từ hoàn thành đứng <b>đầu câu</b>, ngăn cách bằng dấu phẩy, đóng vai trạng ngữ chỉ thời gian/nguyên nhân.",
  ], S(380, 128, Ar(20, 70, 360, 70, "s") + C(110, 70, 7, "s f1") + C(260, 70, 7, "s f2") + T(110, 48, "Having finished school,", "t b") + T(110, 98, "hành động 1 (xong trước)", "t sm") + T(270, 48, "she found a job.", "t b") + T(260, 98, "hành động 2", "t sm") + T(190, 120, "cùng chủ ngữ ⇒ Having + V3, S + V", "t sm a"), cap="Phân từ hoàn thành: hành động thứ nhất hoàn tất trước"),
  [(r"Nối câu bằng phân từ hoàn thành", r"Kiểm tra hai câu cùng chủ ngữ và hành động nào xảy ra trước; câu xảy ra trước ⇒ Having + V3 (bị động: Having been + V3), câu sau giữ nguyên.",
    [(r"Nối câu: <i>a) Lan completed her degree. Then she worked as a nurse. b) Minh was offered a scholarship. He decided to study abroad.</i>", [
      r"Câu a: cùng chủ ngữ Lan; “completed her degree” xảy ra trước, chủ động ⇒ <i>Having completed her degree</i>.",
      r"Câu a nối: <i>Having completed her degree, Lan worked as a nurse.</i>",
      r"Câu b: Minh được trao học bổng (bị động), xảy ra trước ⇒ <i>Having been offered a scholarship</i>.",
      r"Vậy: a) Having completed her degree, Lan worked as a nurse. b) Having been offered a scholarship, Minh decided to study abroad."])]),
   (r"Viết lại câu dùng danh động từ hoàn thành", r"Sau deny/admit/regret/thank… for/apologise for, hành động đã xảy ra trước ⇒ having + V3.",
    [(r"Viết lại: <i>He said that he hadn't copied his friend's answers.</i> → <i>He denied…</i>", [
      r"“deny” + V-ing; việc chép bài xảy ra trước lời chối ⇒ dùng danh động từ hoàn thành.",
      r"Ý “không chép” đã nằm trong nghĩa của deny ⇒ không thêm not.",
      r"Vậy: <i>He denied having copied his friend's answers.</i>"])]),
  ]),
 U(r"Từ vựng lựa chọn giáo dục sau THPT", [
   r"Hai hướng chính: <b>academic</b> (học thuật – đại học, lấy bằng cử nhân <i>bachelor's degree</i>) và <b>vocational</b> (hướng nghề – <i>vocational school</i>, học kĩ năng thực hành để đi làm sớm).",
   r"Từ vựng: <b>school-leaver</b> (học sinh vừa tốt nghiệp), <b>higher education</b> (giáo dục đại học), <b>apprenticeship</b> (học việc có trả lương tại nơi làm việc), <b>qualification</b> (bằng cấp, chứng chỉ), <b>tuition fee</b> (học phí), <b>gap year</b> (năm nghỉ giữa phổ thông và đại học), <b>entrance exam</b>, <b>scholarship</b>, <b>career path</b>.",
   r"Họ từ: educate (v) – education (n) – educational (adj); qualify (v) – qualification (n) – qualified (adj); apply (v) – application (n) – applicant (n).",
   r"Khi chọn hướng đi cần xét: sở thích và năng lực (interests and abilities), chi phí, nhu cầu thị trường lao động, cơ hội việc làm (job prospects).",
  ], S(380, 150, tree("School-leavers", [("University", "academic degree"), ("Vocational", "practical skills"), ("Work / Gap", "apprenticeship")], w=112, W=380), cap="Các lựa chọn sau khi tốt nghiệp THPT"),
  [(r"Điền từ chủ đề giáo dục", r"Dựa vào định nghĩa từ và ngữ cảnh (học thuật hay thực hành, có trả lương hay không…).",
    [(r"Chọn: <i>apprenticeship / vocational / tuition fees</i>. <i>a) He chose a ___ school to become a mechanic. b) An ___ lets you learn and earn money at the same time. c) University ___ can be very expensive.</i>", [
      r"Câu a: trường đào tạo nghề thợ máy ⇒ <i>vocational</i>.",
      r"Câu b: vừa học vừa được trả lương; “An” đứng trước nguyên âm ⇒ <i>apprenticeship</i>.",
      r"Câu c: chi phí học đại học ⇒ <i>tuition fees</i>.",
      r"Vậy: a) vocational; b) apprenticeship; c) tuition fees."])]),
   (r"Chọn dạng đúng của từ", r"Xác định vị trí: sau mạo từ/tính từ sở hữu ⇒ danh từ; trước danh từ ⇒ tính từ.",
    [(r"Cho dạng đúng: <i>a) She sent her (apply) to three universities. b) We need more (qualify) teachers.</i>", [
      r"Câu a: sau “her” cần danh từ chỉ đơn xin học ⇒ <i>application</i>.",
      r"Câu b: trước danh từ “teachers” cần tính từ “có trình độ” ⇒ <i>qualified</i>.",
      r"Vậy: a) application; b) qualified."])]),
  ]),
 ]),
CH(r"Unit 8. Becoming Independent", [
  r"Chủ đề: trở nên tự lập – kĩ năng sống, quản lí thời gian, tự ra quyết định, tự chăm sóc bản thân.",
  r"Ngữ pháp: <b>câu chẻ</b> (cleft sentences) It is/was … that/who.",
  r"Từ vựng: independent, self-reliant, time management, decision-making, life skills…",
 ], [
 U(r"Câu chẻ It is/was … that/who", [
   r"<b>Câu chẻ</b> dùng để <b>nhấn mạnh</b> một thành phần của câu. Cấu trúc: <b>It is/was + thành phần được nhấn + that/who + phần còn lại</b>. Dùng <i>is</i> nếu câu gốc ở hiện tại, <i>was</i> nếu ở quá khứ.",
   r"Nhấn mạnh <b>chủ ngữ</b>: <i>My mother taught me to cook.</i> → <i>It was my mother <b>who/that</b> taught me to cook.</i> (chủ ngữ chỉ người dùng who hoặc that; động từ sau đó hoà hợp với chủ ngữ được nhấn).",
   r"Nhấn mạnh <b>tân ngữ</b>: <i>It was time management that I found most difficult.</i> Nhấn mạnh <b>trạng ngữ</b> (thời gian, nơi chốn, cách thức): <i>It was at the age of 16 that I started to do my own laundry.</i>",
   r"Lưu ý: dùng <b>that</b> cho vật, trạng ngữ; dùng <b>who/that</b> cho người. Không lặp lại thành phần đã được nhấn ở mệnh đề sau.",
  ], S(400, 110, boxes([("It is / was", ""), ("phần nhấn", "S/O/trạng ngữ"), ("that / who", ""), ("phần còn lại", "")], y=30, w=90, gap=10, W=400), cap="Cấu trúc câu chẻ"),
  [(r"Viết câu chẻ nhấn mạnh thành phần gạch chân", r"Xác định thì của câu gốc (is/was), thành phần cần nhấn (người ⇒ who/that; vật, trạng ngữ ⇒ that), rồi chép phần còn lại.",
    [(r"Nhấn mạnh phần in đậm: <i>a) <b>My elder sister</b> helped me make a weekly budget. b) I learned to use public transport <b>last summer</b>.</i>", [
      r"Câu a: câu gốc quá khứ; nhấn chủ ngữ chỉ người ⇒ <i>It was my elder sister who helped me make a weekly budget.</i>",
      r"Câu b: nhấn trạng ngữ thời gian ⇒ dùng that, bỏ “last summer” ở cuối câu.",
      r"Câu b: <i>It was last summer that I learned to use public transport.</i>",
      r"Vậy: a) It was my elder sister who helped me make a weekly budget. b) It was last summer that I learned to use public transport."])]),
   (r"Tìm lỗi trong câu chẻ", r"Kiểm tra is/was hợp thì, who/that hợp loại thành phần, không lặp thành phần đã nhấn.",
    [(r"Tìm lỗi: <i>It is in 2023 that my brother moved out of our house.</i>", [
      r"Câu nói về năm 2023 (quá khứ), động từ “moved” ở quá khứ ⇒ phải dùng <i>was</i>.",
      r"Trạng ngữ thời gian dùng “that” là đúng.",
      r"Vậy câu đúng: <i>It was in 2023 that my brother moved out of our house.</i>"])]),
  ]),
 U(r"Từ vựng kĩ năng tự lập", [
   r"Tính từ: <b>independent</b> (tự lập), <b>self-reliant</b> (tự lực), <b>responsible</b>, <b>confident</b>, <b>mature</b> (chín chắn). Danh từ: <b>independence</b>, <b>life skills</b>, <b>time management</b>, <b>decision-making</b>, <b>budget</b> (ngân sách), <b>routine</b>.",
   r"Cụm từ: <b>rely on / depend on</b> (phụ thuộc vào), <b>take responsibility for</b>, <b>manage your time</b>, <b>make decisions</b>, <b>do the laundry</b>, <b>cook your own meals</b>, <b>stick to a budget</b>, <b>get around</b> (đi lại).",
   r"Họ từ: depend (v) – dependent (adj) / independent (adj) – independence (n); decide (v) – decision (n) – decisive (adj); manage (v) – management (n).",
   r"Lưu ý giới từ: <i>independent <b>of</b></i> (không phụ thuộc vào), <i>dependent <b>on</b></i>, <i>responsible <b>for</b></i>.",
  ], S(390, 130, table(10, 10, [["Kĩ năng", "Ví dụ hành động"], ["time management", "make a to-do list"], ["money management", "stick to a budget"], ["self-care", "cook meals, do the laundry"], ["decision-making", "weigh pros and cons"]], [150, 220], rh=22), cap="Một số kĩ năng sống giúp tự lập"),
  [(r"Chọn giới từ và dạng từ đúng", r"Ghi nhớ cụm: independent of, depend/rely on, responsible for; xác định từ loại cần điền.",
    [(r"Điền: <i>a) Teenagers should become less dependent ___ their parents. b) Learning to cook is a step towards (independent). c) She is very ___ for her own studies.</i>", [
      r"Câu a: <i>dependent on</i> ⇒ điền <i>on</i>.",
      r"Câu b: sau giới từ “towards” cần danh từ ⇒ <i>independence</i>.",
      r"Câu c: cụm “be responsible for” ⇒ <i>responsible</i>.",
      r"Vậy: a) on; b) independence; c) responsible."])]),
  ]),
 ]),
CH(r"Unit 9. Social Issues", [
  r"Chủ đề: các vấn đề xã hội – bắt nạt (bullying), áp lực đồng trang lứa (peer pressure), nghèo đói, tội phạm, nghiện mạng xã hội.",
  r"Ngữ pháp: <b>từ và cụm từ nối</b> (linking words): although, despite, however, therefore, because of, as a result…",
  r"Kĩ năng: nêu nguyên nhân – hậu quả – giải pháp cho một vấn đề xã hội.",
 ], [
 U(r"Từ nối chỉ tương phản, nguyên nhân, kết quả", [
   r"<b>Tương phản</b>: <b>although / though / even though + mệnh đề</b>; <b>despite / in spite of + danh từ / V-ing</b>; <b>however</b> (đầu câu, sau dấu chấm hoặc chấm phẩy, theo sau là dấu phẩy). Ví dụ: <i>Although he was bullied, he didn't tell anyone. / Despite being bullied, he…</i>",
   r"<b>Nguyên nhân</b>: <b>because / since / as + mệnh đề</b>; <b>because of / due to + danh từ / V-ing</b>. Ví dụ: <i>Many students feel stressed because of peer pressure.</i>",
   r"<b>Kết quả</b>: <b>so</b> (nối hai mệnh đề, trước so có dấu phẩy); <b>therefore / as a result / consequently</b> (đầu câu mới, có dấu phẩy). Ví dụ: <i>She spent hours online. As a result, her grades fell.</i>",
   r"<b>Bổ sung</b>: in addition, moreover, furthermore, besides. Lỗi hay gặp: dùng <i>although</i> + danh từ, hoặc <i>despite</i> + mệnh đề; dùng cả <i>although</i> và <i>but</i> trong một câu.",
  ], S(390, 128, table(10, 10, [["Quan hệ", "+ mệnh đề", "+ danh từ / V-ing"], ["Tương phản", "although, though", "despite, in spite of"], ["Nguyên nhân", "because, since, as", "because of, due to"], ["Kết quả", "so; therefore, …", "—"], ["Bổ sung", "moreover, in addition", "besides"]], [90, 140, 140], rh=22), cap="Từ nối theo quan hệ ý nghĩa"),
  [(r"Chọn từ nối phù hợp", r"Xác định quan hệ giữa hai ý (tương phản/nguyên nhân/kết quả) và loại thành phần theo sau (mệnh đề hay danh từ).",
    [(r"Chọn: <i>a) (Although / Despite) the campaign, bullying still happens. b) He felt lonely (because / because of) he had no friends. c) Poverty is a serious problem. (However / Therefore), many organisations are trying to help.</i>", [
      r"Câu a: sau chỗ trống là danh từ “the campaign”, quan hệ tương phản ⇒ <i>Despite</i>.",
      r"Câu b: sau là mệnh đề “he had no friends” ⇒ <i>because</i>.",
      r"Câu c: vấn đề nghiêm trọng nên nhiều tổ chức giúp đỡ – quan hệ kết quả ⇒ <i>Therefore</i>.",
      r"Vậy: a) Despite; b) because; c) Therefore."])]),
   (r"Viết lại câu với despite / because of", r"Đổi mệnh đề thành danh từ hoặc V-ing (cùng chủ ngữ ⇒ V-ing; khác chủ ngữ ⇒ cụm danh từ: the + adj + N, sở hữu + N).",
    [(r"Viết lại: <i>Although she was under a lot of pressure, she stayed calm.</i> → <i>Despite…</i>", [
      r"Hai vế cùng chủ ngữ “she” ⇒ đổi mệnh đề thành V-ing: <i>being under a lot of pressure</i>.",
      r"Despite + V-ing, giữ nguyên mệnh đề chính.",
      r"Vậy: <i>Despite being under a lot of pressure, she stayed calm.</i>"])]),
  ]),
 U(r"Từ vựng các vấn đề xã hội", [
   r"Từ vựng: <b>social issue</b>, <b>bullying</b> / <b>cyberbullying</b> (bắt nạt / bắt nạt qua mạng), <b>peer pressure</b> (áp lực từ bạn bè), <b>poverty</b> (nghèo đói), <b>crime</b> (tội phạm), <b>unemployment</b> (thất nghiệp), <b>addiction</b> (nghiện), <b>victim</b> (nạn nhân), <b>bully</b> (kẻ bắt nạt), <b>homeless</b> (vô gia cư).",
   r"Cụm từ: <b>raise awareness of</b>, <b>take action</b>, <b>report sth to</b> (báo cáo với), <b>seek help</b> (tìm sự giúp đỡ), <b>body shaming</b> (chê bai ngoại hình), <b>self-esteem</b> (lòng tự trọng).",
   r"Viết về một vấn đề xã hội theo bố cục: (1) nêu vấn đề; (2) nguyên nhân (causes); (3) hậu quả (effects); (4) giải pháp (solutions) – dùng từ nối để liên kết các ý.",
  ], S(400, 116, boxes([("Problem", "cyberbullying"), ("Causes", "anonymity"), ("Effects", "stress, fear"), ("Solutions", "report, help")], y=30, w=90, gap=10, W=400), cap="Bố cục bài viết về một vấn đề xã hội"),
  [(r"Điền từ chủ đề vấn đề xã hội", r"Đọc ngữ cảnh, chọn danh từ chỉ vấn đề/người liên quan phù hợp.",
    [(r"Chọn: <i>peer pressure / victims / poverty</i>. <i>a) Many teenagers start smoking because of ___. b) ___ of bullying should tell a teacher. c) Lack of education can lead to ___.</i>", [
      r"Câu a: hút thuốc vì bị bạn bè rủ rê, gây áp lực ⇒ <i>peer pressure</i>.",
      r"Câu b: người bị bắt nạt ⇒ <i>Victims</i>.",
      r"Câu c: thiếu giáo dục có thể dẫn tới nghèo đói ⇒ <i>poverty</i>.",
      r"Vậy: a) peer pressure; b) Victims; c) poverty."])]),
  ]),
 ]),
CH(r"Unit 10. The Ecosystem", [
  r"Chủ đề: hệ sinh thái, đa dạng sinh học, chuỗi thức ăn, các vườn quốc gia của Việt Nam và cách bảo vệ.",
  r"Ngữ pháp: <b>danh từ ghép</b> (compound nouns).",
  r"Phát âm: <b>trọng âm của danh từ ghép</b> (thường rơi vào phần thứ nhất).",
 ], [
 U(r"Danh từ ghép (Compound nouns)", [
   r"<b>Danh từ ghép</b> được tạo từ hai (hoặc nhiều) từ, mang một nghĩa chung. Các kiểu cấu tạo thường gặp: <b>N + N</b> (rainforest, food chain, wildlife), <b>Adj + N</b> (greenhouse, blackboard), <b>V-ing + N</b> (swimming pool, drinking water), <b>N + V-ing</b> (birdwatching, sightseeing).",
   r"Cách viết: liền (<i>rainforest, wildlife</i>), có gạch nối (<i>check-in</i>) hoặc tách rời (<i>food chain, national park</i>) – cần tra từ điển.",
   r"Danh từ đứng trước có chức năng như tính từ, thường ở <b>số ít</b>: <i>a ten-year plan</i>, <i>tooth</i>brush (không nói teethbrush). Số nhiều thêm -s vào danh từ chính (thường là từ cuối): <i>food chains, national parks</i>.",
   r"<b>Trọng âm</b>: danh từ ghép thường nhấn vào <b>phần thứ nhất</b>: <i>RAINforest, GREENhouse, FOOD chain, BIRDwatching</i>.",
  ], S(380, 140, stress([("rain-for-est", 0), ("green-house", 0), ("bird-watch-ing", 0)], y=16, x0=40) + T(300, 70, "nhấn phần đầu", "t sm a"), cap="Trọng âm danh từ ghép thường rơi vào phần thứ nhất"),
  [(r"Ghép từ tạo danh từ ghép", r"Ghép từ cột A với cột B sao cho có nghĩa; nhớ dạng viết (liền hay tách).",
    [(r"Ghép: A: <i>food, rain, wild, national</i> – B: <i>life, chain, park, forest</i>.", [
      r"food + chain ⇒ <i>food chain</i> (chuỗi thức ăn).",
      r"rain + forest ⇒ <i>rainforest</i> (rừng mưa); wild + life ⇒ <i>wildlife</i> (động vật hoang dã).",
      r"national + park ⇒ <i>national park</i> (vườn quốc gia).",
      r"Vậy: food chain, rainforest, wildlife, national park."])]),
   (r"Xác định trọng âm danh từ ghép", r"Với danh từ ghép, nhấn âm tiết mang trọng âm của từ thứ nhất.",
    [(r"Chọn từ có trọng âm khác: <i>A. greenhouse B. wildlife C. bus stop D. protect</i>", [
      r"greenhouse, wildlife, bus stop là danh từ ghép ⇒ nhấn phần thứ nhất (âm tiết 1).",
      r"protect là động từ hai âm tiết, nhấn âm tiết thứ hai: pro-TECT.",
      r"Vậy đáp án D (protect)."])]),
  ]),
 U(r"Hệ sinh thái và đa dạng sinh học", [
   r"<b>Ecosystem</b> (hệ sinh thái): cộng đồng sinh vật (động vật, thực vật, vi sinh vật) và môi trường sống tương tác với nhau. Ví dụ: rừng, đồng cỏ, rạn san hô (<i>coral reef</i>), đất ngập nước (<i>wetland</i>).",
   r"Từ vựng: <b>biodiversity</b> (đa dạng sinh học), <b>habitat</b> (môi trường sống), <b>species</b> (loài – số ít và số nhiều giống nhau), <b>endangered</b> (có nguy cơ tuyệt chủng), <b>extinct</b> (tuyệt chủng), <b>food chain</b> (chuỗi thức ăn), <b>producer / consumer</b>, <b>conservation</b> (bảo tồn), <b>flora and fauna</b> (hệ thực vật và động vật).",
   r"Chuỗi thức ăn: <b>producer</b> (sinh vật sản xuất, ví dụ cỏ) → <b>primary consumer</b> (động vật ăn cỏ) → <b>secondary consumer</b> (động vật ăn thịt) → <b>decomposer</b> (vi sinh vật phân huỷ). Mất một mắt xích có thể làm mất cân bằng cả hệ.",
   r"Vườn quốc gia của Việt Nam: Cúc Phương (Ninh Bình – vườn quốc gia đầu tiên, 1962), Cát Tiên, Ba Bể, Phong Nha – Kẻ Bàng, Côn Đảo… Vườn quốc gia Tràm Chim, Xuân Thủy là khu Ramsar (đất ngập nước quan trọng).",
  ], S(400, 100, boxes([("Grass", "producer"), ("Rabbit", "1st consumer"), ("Fox", "2nd consumer"), ("Bacteria", "decomposer")], y=26, w=90, gap=10, W=400), cap="Một chuỗi thức ăn đơn giản trong hệ sinh thái"),
  [(r"Điền từ chủ đề hệ sinh thái", r"Phân biệt nghĩa: habitat (nơi sống), species (loài), endangered (sắp tuyệt chủng), extinct (đã tuyệt chủng), biodiversity (sự đa dạng).",
    [(r"Chọn: <i>habitat / endangered / biodiversity</i>. <i>a) The Saola is an ___ species found in the Truong Son mountains. b) Cutting down forests destroys the ___ of many animals. c) Coral reefs have very high ___.</i>", [
      r"Câu a: sao la đang có nguy cơ tuyệt chủng; trước “species” cần tính từ ⇒ <i>endangered</i>.",
      r"Câu b: phá rừng phá huỷ nơi sống của động vật ⇒ <i>habitat</i>.",
      r"Câu c: rạn san hô có mức đa dạng sinh học rất cao ⇒ <i>biodiversity</i>.",
      r"Vậy: a) endangered; b) habitat; c) biodiversity."])]),
   (r"Chọn dạng đúng của từ", r"Họ từ: conserve – conservation – conservationist; diverse – diversity; extinct – extinction.",
    [(r"Cho dạng đúng: <i>a) Many animals are in danger of (extinct). b) A (conserve) works to protect wildlife.</i>", [
      r"Câu a: sau giới từ “of” cần danh từ ⇒ <i>extinction</i>.",
      r"Câu b: sau “A” cần danh từ chỉ người ⇒ <i>conservationist</i>.",
      r"Vậy: a) extinction; b) conservationist."])]),
  ]),
 ]),
]

G = {"11": G11}
