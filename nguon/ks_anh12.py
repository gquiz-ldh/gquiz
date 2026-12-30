# Sổ tay Tiếng Anh 12 (Global Success – Kết nối tri thức). Giải thích tiếng Việt, ví dụ tiếng Anh. Lời giải: list các bước ("Vậy..." kết luận)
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
    n = len(kids); c0 = W / 2; out = R(c0 - 80, y0, 160, 30, "s f1", 8) + T(c0, y0 + 20, root, "t b")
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

def linkfig(words, links, y=24, W=380):
    """hàng ô từ; links là chỉ số i được nối/đồng hoá âm với từ i+1 (vẽ cung bên dưới)"""
    ws = [8 * len(w) + 18 for w in words]; gap = 8; x = (W - sum(ws) - gap * (len(ws) - 1)) / 2; xs = []; out = ""
    for w, bw in zip(words, ws):
        xs.append(x); out += R(x, y, bw, 30, "s thin", 6) + T(x + bw / 2, y + 20, w, "t b"); x += bw + gap
    for i in links:
        a = xs[i] + ws[i] - 6; b = xs[i + 1] + 6
        out += P([(a, y + 34), ((a + b) / 2, y + 50), (b, y + 34)], "s a", False)
    return out

G12 = []
G = {"12": G12}

# ---------------- Unit 1 ----------------
G12.append(CH(r"Unit 1. Life Stories We Admire", [
  r"Chủ đề: câu chuyện cuộc đời của những người đáng ngưỡng mộ – anh hùng, nhà khoa học, nghệ sĩ, tấm gương vượt khó.",
  r"Ngữ pháp: <b>quá khứ đơn</b> và <b>quá khứ tiếp diễn</b> (hành động đang diễn ra bị một hành động khác xen vào).",
  r"Phát âm: nguyên âm đôi <b>/eɪ/</b> và <b>/əʊ/</b>. Từ vựng tiểu sử: biography, achievement, admire, dedicate, inspire…",
 ], [
 U(r"Quá khứ đơn và quá khứ tiếp diễn", [
   r"<b>Quá khứ đơn</b> (S + V2/V-ed; phủ định did not + V; hỏi Did + S + V?): hành động đã xảy ra và kết thúc tại thời điểm xác định trong quá khứ, hoặc chuỗi hành động nối tiếp nhau. Ví dụ: <i>Vo Thi Sau joined the resistance when she was only 14.</i> / <i>He got up, had breakfast and left.</i>",
   r"<b>Quá khứ tiếp diễn</b> (S + was/were + V-ing): hành động <b>đang diễn ra</b> tại một thời điểm cụ thể trong quá khứ (<i>at 9 p.m. yesterday, at this time last year</i>), hoặc hai hành động cùng song song (<i>while</i>). Ví dụ: <i>At 8 o'clock last night, I was reading a biography of Marie Curie.</i>",
   r"Kết hợp hai thì: hành động dài (đang diễn ra) dùng quá khứ tiếp diễn, hành động ngắn xen vào dùng quá khứ đơn. Mẫu: <i>S + was/were + V-ing + when + S + V2</i> hoặc <i>While + S + was/were + V-ing, S + V2</i>. Ví dụ: <i>She was working in the lab when the explosion happened.</i>",
   r"Lưu ý hay nhầm: <b>when</b> thường đi với hành động ngắn (quá khứ đơn), <b>while</b> đi với hành động dài (tiếp diễn). Hai hành động xảy ra nối tiếp (<i>When he heard the news, he cried</i>) thì cả hai dùng quá khứ đơn. Động từ trạng thái (know, love, believe, own) không dùng ở dạng tiếp diễn.",
  ], S(370, 130,
    Ar(20, 72, 350, 72, "s"), T(336, 94, "time", "t sm g"),
    R(50, 64, 200, 16, "s f2", 4), T(150, 50, "was/were + V-ing", "t b"), T(105, 98, "long action (while)", "t sm"),
    L(200, 60, 200, 84, "s a"), C(200, 72, 6, "s a"), T(220, 116, "V2 – short action (when)", "t sm a"),
    T(305, 54, "now", "t sm a"), C(305, 72, 5, "s"),
    cap="Hành động dài (quá khứ tiếp diễn) bị hành động ngắn (quá khứ đơn) xen vào"),
  [(r"Chia động từ quá khứ đơn / quá khứ tiếp diễn", r"Hành động đang diễn ra tại một thời điểm hoặc hành động nền (dài) ⇒ was/were + V-ing; hành động ngắn xen vào, hành động đã hoàn tất hoặc chuỗi nối tiếp ⇒ V2/V-ed. Nhìn từ nối: while (dài), when (thường là ngắn).",
    [(r"Chia động từ: <i>a) My dad (watch) a documentary about war heroes at 9 p.m. on 30th April. b) While the young doctor (treat) patients in the village, the storm (hit). c) Ho Chi Minh (leave) Viet Nam in 1911 to find a way to save the country.</i>", [
      r"Câu a: “at 9 p.m. on 30th April” là thời điểm cụ thể, hành động đang diễn ra ⇒ <i>was watching</i>.",
      r"Câu b: “while” + hành động dài ⇒ <i>was treating</i>; cơn bão ập đến là hành động ngắn xen vào ⇒ <i>hit</i> (V2 của hit là hit).",
      r"Câu c: sự kiện đã kết thúc vào năm xác định (1911) ⇒ <i>left</i>.",
      r"Vậy: a) was watching; b) was treating – hit; c) left."])]),
   (r"Nối hai câu bằng when / while", r"Xác định hành động dài (tiếp diễn) và hành động ngắn (quá khứ đơn); “when” đứng trước mệnh đề hành động ngắn, “while” đứng trước mệnh đề hành động dài.",
    [(r"Nối câu: <i>She was climbing the mountain. She found a rare plant.</i> (dùng <i>when</i> và <i>while</i>)", [
      r"Hành động dài: was climbing the mountain; hành động ngắn: found a rare plant.",
      r"Với when: <i>She was climbing the mountain when she found a rare plant.</i>",
      r"Với while: <i>While she was climbing the mountain, she found a rare plant.</i>",
      r"Vậy hai cách nối trên đều đúng; không viết “when she was finding”."])]),
  ]),
 U(r"Từ vựng tiểu sử và nguyên âm đôi /eɪ/, /əʊ/", [
   r"Từ vựng: <b>biography</b> (tiểu sử), <b>autobiography</b> (tự truyện), <b>achievement</b> (thành tựu), <b>admire</b> (ngưỡng mộ), <b>dedicate one's life to</b> (cống hiến cả đời cho), <b>inspire</b> (truyền cảm hứng), <b>talented</b> (tài năng), <b>generous</b> (hào phóng), <b>hero / heroine</b> (anh hùng nam/nữ), <b>pass away</b> (qua đời), <b>overcome difficulties</b> (vượt qua khó khăn).",
   r"Cách kể một câu chuyện cuộc đời: theo trình tự thời gian – sinh ra (<i>was born in…</i>), tuổi thơ – học tập (<i>grew up, studied</i>), sự nghiệp – thành tựu (<i>became, achieved, won</i>), đóng góp và di sản (<i>is remembered as…</i>). Dùng các từ nối thời gian: <i>at the age of, later, after that, in + năm</i>.",
   r"<b>/eɪ/</b>: miệng mở từ /e/ rồi trượt về /ɪ/; chữ viết hay gặp: a (<i>name, brave, famous</i>), ai (<i>paint, again</i>), ay (<i>day</i>), ei/ey (<i>eight, they</i>), ea (<i>great</i>). <b>/əʊ/</b>: từ /ə/ trượt về /ʊ/, môi tròn dần; chữ viết: o (<i>hero, close, notice</i>), oa (<i>road</i>), ow (<i>know, show</i>), ou (<i>soul</i>).",
   r"Họ từ hay gặp: admire (v) – admiration (n) – admirable (adj); achieve (v) – achievement (n); inspire (v) – inspiration (n) – inspiring (adj); dedicate (v) – dedication (n) – dedicated (adj); talent (n) – talented (adj).",
  ], S(370, 142, table(25, 12, [["/eɪ/", "/əʊ/"], ["brave, famous", "hero, notice"], ["paint, again", "road, close"], ["day, they, great", "know, show, soul"]], [160, 160], rh=26),
    T(185, 134, "two diphthongs in Unit 1", "t sm g"), cap="Chữ viết thường gặp của hai nguyên âm đôi /eɪ/ và /əʊ/"),
  [(r"Điền từ chủ đề tiểu sử", r"Xác định từ loại cần điền và nghĩa trong ngữ cảnh kể chuyện cuộc đời.",
    [(r"Chọn: <i>dedicated / admire / achievements</i>. <i>a) Many young people ___ General Vo Nguyen Giap for his talent. b) Dr Dang Thuy Tram ___ her life to treating wounded soldiers. c) Her scientific ___ have helped millions of people.</i>", [
      r"Câu a: sau chủ ngữ số nhiều cần động từ “ngưỡng mộ” ⇒ <i>admire</i>.",
      r"Câu b: cụm “dedicate one's life to” ở quá khứ ⇒ <i>dedicated</i>.",
      r"Câu c: sau tính từ sở hữu “Her scientific” cần danh từ số nhiều (động từ have) ⇒ <i>achievements</i>.",
      r"Vậy: a) admire; b) dedicated; c) achievements."])]),
   (r"Tìm từ có phần gạch chân phát âm khác (/eɪ/ – /əʊ/)", r"Đọc phiên âm từng từ; chú ý chữ “a”, “o”, “ow” có nhiều cách đọc (cat /æ/, hot /ɒ/, now /aʊ/).",
    [(r"Chọn từ có phần in đậm phát âm khác: <i>A. br<b>a</b>ve B. f<b>a</b>mous C. n<b>a</b>tional D. g<b>a</b>me</i>", [
      r"brave /breɪv/, famous /ˈfeɪməs/, game /ɡeɪm/: chữ a đọc /eɪ/.",
      r"national /ˈnæʃənl/: chữ a đọc /æ/.",
      r"Vậy đáp án C (national)."]),
     (r"Chọn từ có phần in đậm phát âm khác: <i>A. kn<b>ow</b> B. sh<b>ow</b> C. h<b>ow</b> D. gr<b>ow</b></i>", [
      r"know /nəʊ/, show /ʃəʊ/, grow /ɡrəʊ/: “ow” đọc /əʊ/.",
      r"how /haʊ/: “ow” đọc /aʊ/.",
      r"Vậy đáp án C (how)."])]),
  ]),
 ]))

# ---------------- Unit 2 ----------------
G12.append(CH(r"Unit 2. A Multicultural World", [
  r"Chủ đề: thế giới đa văn hoá – phong tục, lễ hội, ẩm thực, toàn cầu hoá và hiện tượng giao thoa văn hoá.",
  r"Ngữ pháp: <b>mạo từ</b> a/an, the và không dùng mạo từ (∅) – ôn tập và mở rộng.",
  r"Phát âm: nguyên âm đôi <b>/aɪ/, /aʊ/, /ɔɪ/</b>. Từ vựng: culture shock, custom, tradition, cuisine, diversity, globalisation…",
 ], [
 U(r"Mạo từ a/an, the và ∅", [
   r"<b>a/an</b> (mạo từ không xác định): đi với danh từ đếm được số ít, nhắc đến lần đầu hoặc chỉ một người/vật bất kì; chỉ nghề nghiệp (<i>She is a tour guide</i>). Chọn <b>a</b> hay <b>an</b> theo <b>âm</b> đầu chứ không theo chữ: <i>an hour, an MC, an honest man</i>; <i>a university, a European, a one-way ticket</i>.",
   r"<b>the</b> (mạo từ xác định): vật đã nhắc đến hoặc người nghe đã biết; vật duy nhất (<i>the sun, the Internet</i>); trước so sánh nhất, số thứ tự (<i>the first, the most famous</i>); tên sông, biển, dãy núi, quần đảo, nước có “Republic/Kingdom/States” (<i>the Mekong, the Pacific, the Alps, the UK, the USA</i>); nhạc cụ (<i>play the piano</i>); the + tính từ chỉ nhóm người (<i>the rich, the elderly</i>).",
   r"<b>Không dùng mạo từ (∅)</b>: danh từ số nhiều hoặc không đếm được nói chung (<i>Tourists love Vietnamese food</i>); tên nước, thành phố, châu lục thông thường (<i>Japan, Ha Noi, Asia</i>); ngôn ngữ, môn học, bữa ăn, môn thể thao (<i>English, have lunch, play football</i>); một số cụm cố định: <i>go to school/bed/work, at home, by bus</i>.",
   r"Lưu ý: <i>go to school</i> (đi học, đúng mục đích) khác <i>go to the school</i> (đến trường vì việc khác, ví dụ họp phụ huynh). Danh từ không đếm được (<i>information, advice, news</i>) không bao giờ đi với a/an: nói <i>a piece of advice</i>.",
  ], S(380, 130, tree("Articles", [("a / an", "first mention, jobs"), ("the", "known, unique"), ("∅ (zero)", "general, plural")], w=114, W=380),
    cap="Ba lựa chọn mạo từ và cách dùng chính"),
  [(r"Điền a, an, the hoặc ∅", r"Hỏi lần lượt: danh từ đếm được số ít chưa xác định? (a/an theo âm đầu) – đã xác định/duy nhất? (the) – nói chung, số nhiều, không đếm được, tên riêng thông thường? (∅).",
    [(r"Điền mạo từ: <i>a) She has ___ European friend who works at ___ university in Ha Noi. b) ___ Tet is ___ most important festival in Viet Nam. c) We visited ___ Philippines last summer.</i>", [
      r"Câu a: European bắt đầu bằng âm /j/ (phụ âm) ⇒ <i>a</i>; university bắt đầu bằng âm /j/ ⇒ <i>a</i>.",
      r"Câu b: tên lễ hội thông thường không dùng mạo từ ⇒ <i>∅</i>; trước so sánh nhất ⇒ <i>the</i>.",
      r"Câu c: tên quần đảo/quốc gia số nhiều ⇒ <i>the Philippines</i>.",
      r"Vậy: a) a – a; b) ∅ – the; c) the."])]),
   (r"Tìm và sửa lỗi dùng mạo từ", r"Kiểm tra từng danh từ: đếm được hay không, số ít hay số nhiều, đã xác định chưa, có phải tên riêng hay cụm cố định không.",
    [(r"Tìm lỗi: <i>She gave me an useful advice about living in the Japan.</i>", [
      r"useful bắt đầu bằng âm /j/ nên không dùng “an”; hơn nữa “advice” không đếm được nên không đi với a/an.",
      r"Japan là tên nước thông thường ⇒ không dùng “the”.",
      r"Sửa: <i>She gave me some useful advice / a useful piece of advice about living in Japan.</i>",
      r"Vậy có hai lỗi: “an useful advice” và “the Japan”."])]),
  ]),
 U(r"Từ vựng đa văn hoá và nguyên âm đôi /aɪ/, /aʊ/, /ɔɪ/", [
   r"Từ vựng: <b>multicultural</b> (đa văn hoá), <b>cultural diversity</b> (sự đa dạng văn hoá), <b>custom</b> (phong tục), <b>tradition</b> (truyền thống), <b>cuisine</b> (ẩm thực), <b>culture shock</b> (sốc văn hoá), <b>globalisation</b> (toàn cầu hoá), <b>identity</b> (bản sắc), <b>blend</b> (pha trộn), <b>adapt to</b> (thích nghi với), <b>respect</b> (tôn trọng), <b>stereotype</b> (định kiến).",
   r"Ý chính bài đọc: toàn cầu hoá giúp các nền văn hoá giao lưu (món ăn, âm nhạc, lễ hội lan rộng: phở, bánh mì nổi tiếng thế giới; nhiều nước tổ chức Tết Nguyên đán, Halloween). Tuy vậy cần <i>preserve cultural identity</i> – giữ gìn bản sắc và tôn trọng khác biệt khi giao tiếp.",
   r"<b>/aɪ/</b>: i (<i>like, rice, wide</i>), y (<i>my, style</i>), igh (<i>high, night</i>), ie (<i>tie</i>). <b>/aʊ/</b>: ou (<i>about, house, proud</i>), ow (<i>now, crowd, town</i>). <b>/ɔɪ/</b>: oi (<i>noise, voice, choice</i>), oy (<i>enjoy, boy, loyal</i>).",
   r"Họ từ: culture (n) – cultural (adj) – multicultural (adj); diverse (adj) – diversity (n) – diversify (v); globe (n) – global (adj) – globalisation (n); tradition (n) – traditional (adj) – traditionally (adv).",
  ], S(380, 142, table(20, 12, [["/aɪ/", "/aʊ/", "/ɔɪ/"], ["rice, style", "about, house", "noise, voice"], ["high, night", "now, crowd", "enjoy, boy"], ["identity", "proud, town", "choice, loyal"]], [114, 114, 112], rh=26),
    T(190, 134, "three diphthongs in Unit 2", "t sm g"), cap="Chữ viết thường gặp của ba nguyên âm đôi /aɪ/, /aʊ/, /ɔɪ/"),
  [(r"Chọn từ phù hợp chủ đề văn hoá", r"Dựa vào nghĩa và từ loại; phân biệt custom (phong tục) – costume (trang phục) – cuisine (ẩm thực).",
    [(r"Chọn: <i>culture shock / cuisine / customs</i>. <i>a) When I first moved to London, I experienced ___. b) Vietnamese ___ is famous for fresh herbs. c) Visitors should learn about local ___ before travelling.</i>", [
      r"Câu a: cảm giác bỡ ngỡ khi sống ở nền văn hoá mới ⇒ <i>culture shock</i>.",
      r"Câu b: “nổi tiếng với rau thơm tươi” nói về ẩm thực ⇒ <i>cuisine</i>.",
      r"Câu c: “tìm hiểu ___ địa phương” – phong tục, dạng số nhiều ⇒ <i>customs</i>.",
      r"Vậy: a) culture shock; b) cuisine; c) customs."])]),
   (r"Phân biệt âm /aɪ/, /aʊ/, /ɔɪ/", r"Nhận biết chữ viết: i/y/igh ⇒ /aɪ/; ou/ow (thường) ⇒ /aʊ/; oi/oy ⇒ /ɔɪ/. Cẩn thận “ow” còn đọc /əʊ/ (show), “ou” còn đọc /ʌ/ (country).",
    [(r"Chọn từ có phần in đậm phát âm khác: <i>A. cr<b>ow</b>d B. t<b>ow</b>n C. gr<b>ow</b> D. n<b>ow</b></i>", [
      r"crowd /kraʊd/, town /taʊn/, now /naʊ/: “ow” đọc /aʊ/.",
      r"grow /ɡrəʊ/: “ow” đọc /əʊ/.",
      r"Vậy đáp án C (grow)."])]),
  ]),
 ]))

# ---------------- Unit 3 ----------------
G12.append(CH(r"Unit 3. Green Living", [
  r"Chủ đề: lối sống xanh – giảm rác thải, tiết kiệm năng lượng, tái chế, tiêu dùng bền vững.",
  r"Ngữ pháp: <b>động từ + giới từ</b> (depend on, rely on, take part in…) và <b>mệnh đề quan hệ với which</b> thay cho cả mệnh đề phía trước.",
  r"Phát âm: nguyên âm đôi <b>/ɪə/, /eə/, /ʊə/</b>. Từ vựng: eco-friendly, carbon footprint, single-use, compost, sustainable…",
 ], [
 U(r"Động từ đi với giới từ; mệnh đề quan hệ thay cho cả câu", [
   r"Nhiều động từ phải đi kèm một <b>giới từ cố định</b> rồi mới đến tân ngữ: <i>depend on / rely on</i> (phụ thuộc, dựa vào), <i>take part in / participate in</i> (tham gia), <i>believe in</i> (tin vào), <i>focus on</i> (tập trung vào), <i>apply for</i> (nộp đơn xin), <i>approve of</i> (tán thành), <i>contribute to</i> (đóng góp vào), <i>suffer from</i> (chịu đựng), <i>result in</i> (dẫn đến), <i>result from</i> (bắt nguồn từ), <i>protect … from</i> (bảo vệ … khỏi).",
   r"Sau giới từ, động từ phải ở dạng <b>V-ing</b>: <i>We should focus on reducing plastic waste.</i> / <i>She succeeded in persuading her family to recycle.</i> Phân biệt <i>result in</i> (nguyên nhân → kết quả) và <i>result from</i> (kết quả ← nguyên nhân): <i>Deforestation results in floods = Floods result from deforestation.</i>",
   r"<b>Mệnh đề quan hệ với which</b> bổ sung ý cho <b>cả mệnh đề</b> đứng trước, luôn có <b>dấu phẩy</b> trước which và không thay bằng that: <i>My family uses cloth bags, which helps reduce plastic waste.</i> (which = việc gia đình dùng túi vải). Động từ sau which chia ở số ít.",
   r"Lưu ý hay nhầm: không bỏ giới từ (<i>participate the campaign</i> ✗ → <i>participate in the campaign</i> ✓); không dùng “that” sau dấu phẩy; không dùng “what” làm đại từ quan hệ (<i>…, what is good</i> ✗).",
  ], S(370, 120, two("verb + prep", "depend on, take part in", "…, which …", "refers to whole clause", "+ noun / V-ing", "comma, verb singular"),
    T(180, 112, "e.g. He walks to school, which saves energy.", "t sm g"), cap="Động từ + giới từ và mệnh đề which thay cho cả mệnh đề trước"),
  [(r"Điền giới từ đi sau động từ", r"Ghi nhớ cụm cố định: depend/rely/focus on; take part/participate/succeed/believe in; contribute to; suffer/result from; result in; apply for; approve of.",
    [(r"Điền giới từ: <i>a) Our club took part ___ a tree-planting campaign. b) Air pollution can result ___ serious diseases. c) Everyone can contribute ___ protecting the environment.</i>", [
      r"Câu a: take part <b>in</b> (tham gia).",
      r"Câu b: ô nhiễm là nguyên nhân dẫn đến bệnh ⇒ result <b>in</b>.",
      r"Câu c: contribute <b>to</b> + V-ing (to ở đây là giới từ nên sau đó là protecting).",
      r"Vậy: a) in; b) in; c) to."])]),
   (r"Nối câu bằng mệnh đề quan hệ which", r"Câu thứ hai bắt đầu bằng “This/That/It” chỉ cả sự việc ở câu đầu ⇒ thay bằng “, which”, bỏ “This”, giữ động từ số ít.",
    [(r"Nối câu: <i>Many students bring their own water bottles. This reduces single-use plastic.</i>", [
      r"“This” thay cho cả việc học sinh mang chai nước riêng.",
      r"Thay “. This” bằng “, which”; động từ “reduces” giữ số ít.",
      r"Vậy: <i>Many students bring their own water bottles, which reduces single-use plastic.</i>"])]),
  ]),
 U(r"Từ vựng lối sống xanh và nguyên âm đôi /ɪə/, /eə/, /ʊə/", [
   r"Từ vựng: <b>eco-friendly</b> (thân thiện với môi trường), <b>carbon footprint</b> (lượng khí thải carbon), <b>single-use</b> (dùng một lần), <b>reusable</b> (tái sử dụng được), <b>compost</b> (phân trộn hữu cơ), <b>sustainable</b> (bền vững), <b>organic</b> (hữu cơ), <b>energy-efficient</b> (tiết kiệm năng lượng), <b>landfill</b> (bãi chôn lấp rác), <b>litter</b> (xả rác/rác), <b>dispose of</b> (vứt bỏ).",
   r"Nguyên tắc <b>3R</b>: <b>Reduce</b> (giảm – mua ít, tránh đồ dùng một lần), <b>Reuse</b> (dùng lại – túi vải, chai nước cá nhân), <b>Recycle</b> (tái chế – phân loại giấy, nhựa, kim loại). Ngoài ra: tiết kiệm điện nước, đi xe đạp/phương tiện công cộng, ủ rác hữu cơ làm phân.",
   r"<b>/ɪə/</b>: ear (<i>near, clear</i>), eer (<i>volunteer</i>), ere (<i>here</i>), ea (<i>idea</i>). <b>/eə/</b>: air (<i>air, chair</i>), are (<i>care, aware, share</i>), ear (<i>wear, bear</i>), ere (<i>where, there</i>). <b>/ʊə/</b>: our (<i>tour</i>), ure (<i>sure, pure</i>), oor (<i>poor</i> – nhiều người đọc /ɔː/).",
   r"Chú ý chữ “ear” có thể đọc /ɪə/ (<i>near, hear</i>), /eə/ (<i>wear, pear</i>), /ɜː/ (<i>learn, earth</i>) – phải học thuộc từng từ.",
  ], S(370, 110, boxes([("Reduce", "buy less"), ("Reuse", "cloth bags"), ("Recycle", "sort waste")], y=24, w=100, gap=22, W=370),
    T(185, 98, "less waste to landfill → smaller carbon footprint", "t sm g"), cap="Nguyên tắc 3R của lối sống xanh"),
  [(r"Điền từ chủ đề lối sống xanh", r"Xác định từ loại và nghĩa; các tính từ ghép (eco-friendly, single-use, energy-efficient) đứng trước danh từ.",
    [(r"Chọn: <i>single-use / compost / carbon footprint</i>. <i>a) Cycling to school helps reduce your ___. b) Many cafés have stopped using ___ plastic straws. c) We turn fruit peels into ___ for our garden.</i>", [
      r"Câu a: đi xe đạp giảm lượng khí thải carbon cá nhân ⇒ <i>carbon footprint</i>.",
      r"Câu b: tính từ trước “plastic straws” – ống hút dùng một lần ⇒ <i>single-use</i>.",
      r"Câu c: biến vỏ trái cây thành phân hữu cơ ⇒ <i>compost</i>.",
      r"Vậy: a) carbon footprint; b) single-use; c) compost."])]),
   (r"Phân biệt âm /ɪə/, /eə/ và các cách đọc khác", r"Học theo nhóm từ: near/clear/here/idea (/ɪə/); care/share/wear/where (/eə/); chú ý ngoại lệ “ear” = /ɜː/ (learn).",
    [(r"Chọn từ có phần in đậm phát âm khác: <i>A. c<b>are</b> B. sh<b>are</b> C. aw<b>are</b> D. <b>are</b></i>", [
      r"care /keə/, share /ʃeə/, aware /əˈweə/: “are” đọc /eə/.",
      r"are /ɑː/ (dạng mạnh) – không phải /eə/.",
      r"Vậy đáp án D (are)."])]),
  ]),
 ]))

# ---------------- Unit 4 ----------------
G12.append(CH(r"Unit 4. Urbanisation", [
  r"Chủ đề: đô thị hoá – nguyên nhân (di cư từ nông thôn ra thành thị), lợi ích và thách thức (ùn tắc, ô nhiễm, thiếu nhà ở).",
  r"Ngữ pháp: <b>hiện tại hoàn thành</b> (ôn tập) và <b>so sánh kép</b> (the + so sánh hơn…, the + so sánh hơn…; càng ngày càng…).",
  r"Từ vựng: urbanisation, urban sprawl, infrastructure, overcrowded, migrate, slum, high-rise…",
 ], [
 U(r"Hiện tại hoàn thành và so sánh kép", [
   r"<b>Hiện tại hoàn thành</b> (S + have/has + V3): sự việc bắt đầu trong quá khứ và kéo dài đến hiện tại (<i>for, since</i>), vừa mới xảy ra (<i>just, recently</i>), trải nghiệm hoặc thay đổi tính đến nay (<i>ever, never, so far, over the past ten years</i>). Ví dụ: <i>The city has grown rapidly over the last two decades.</i>",
   r"<b>So sánh kép dạng “càng… càng…”</b>: <i>The + so sánh hơn + S + V, the + so sánh hơn + S + V.</i> Ví dụ: <i>The bigger the city grows, the more serious traffic jams become.</i> / <i>The more people move to cities, the higher housing prices are.</i> Có thể dùng với danh từ: <i>the more cars, the more pollution</i>.",
   r"<b>So sánh kép dạng “càng ngày càng…”</b>: tính từ ngắn <i>adj-er and adj-er</i> (<i>bigger and bigger, worse and worse</i>); tính từ dài <i>more and more + adj</i> (<i>more and more crowded</i>); với danh từ <i>more and more / fewer and fewer + N</i>. Ví dụ: <i>Cities are becoming more and more crowded.</i>",
   r"Lưu ý hay nhầm: không viết <i>the more bigger</i> hay <i>more and more big</i>; tính từ bất quy tắc: good → better, bad → worse, far → farther/further, little → less. Trong vế so sánh kép, <b>the</b> là bắt buộc ở cả hai vế.",
  ], S(380, 116,
    R(10, 26, 170, 54, "s f1", 8), T(95, 48, "The + more/-er …", "t b"), T(95, 68, "The more people move …", "t sm"),
    Ar(180, 53, 202, 53),
    R(202, 26, 170, 54, "s f2", 8), T(287, 48, "the + more/-er …", "t b"), T(287, 68, "… the busier roads get.", "t sm"),
    T(190, 104, "more and more crowded / bigger and bigger", "t sm g"), cap="Hai dạng so sánh kép: “càng… càng…” và “càng ngày càng…”"),
  [(r"Hoàn thành câu so sánh kép", r"Đưa tính từ/trạng từ/danh từ ra đầu vế với “The + so sánh hơn”, phần còn lại giữ trật tự S + V; kiểm tra tính từ ngắn (-er) hay dài (more).",
    [(r"Viết lại: <i>As the city becomes more modern, it attracts more investors.</i> → <i>The…</i>", [
      r"Vế 1: modern là tính từ dài ⇒ <i>The more modern the city becomes</i>.",
      r"Vế 2: danh từ investors ⇒ <i>the more investors it attracts</i>.",
      r"Vậy: <i>The more modern the city becomes, the more investors it attracts.</i>"]),
     (r"Chọn đáp án: <i>Life in big cities is getting ___. A. expensive and expensive B. more and more expensive C. the more expensive D. expensiver and expensiver</i>", [
      r"“expensive” là tính từ dài ⇒ dạng càng ngày càng: more and more + adj.",
      r"Vậy đáp án B (more and more expensive)."])]),
   (r"Chia động từ ở hiện tại hoàn thành", r"Dấu hiệu: for/since, over the past/last + khoảng thời gian, so far, recently, just, already, yet ⇒ have/has + V3.",
    [(r"Chia động từ: <i>Since 2010, the number of high-rise buildings in Ha Noi (increase) significantly.</i>", [
      r"“Since 2010” – mốc thời gian, sự việc kéo dài đến nay ⇒ hiện tại hoàn thành.",
      r"Chủ ngữ “the number of …” là số ít ⇒ <i>has increased</i>.",
      r"Vậy: has increased."])]),
  ]),
 U(r"Từ vựng đô thị hoá: nguyên nhân và hệ quả", [
   r"Từ vựng: <b>urbanisation</b> (đô thị hoá), <b>urban / rural</b> (thành thị / nông thôn), <b>migrate</b> (di cư), <b>migrant</b> (người di cư), <b>infrastructure</b> (cơ sở hạ tầng), <b>overcrowded</b> (quá đông đúc), <b>urban sprawl</b> (đô thị lan rộng tự phát), <b>slum</b> (khu ổ chuột), <b>high-rise</b> (nhà cao tầng), <b>industrialisation</b> (công nghiệp hoá), <b>job opportunities</b> (cơ hội việc làm), <b>cost of living</b> (chi phí sinh hoạt).",
   r"Nguyên nhân: người dân từ nông thôn chuyển ra thành phố tìm việc làm, thu nhập cao hơn, điều kiện học tập, y tế, giải trí tốt hơn; công nghiệp hoá tạo ra nhiều khu công nghiệp. Hệ quả tích cực: kinh tế phát triển, dịch vụ hiện đại. Hệ quả tiêu cực: ùn tắc giao thông, ô nhiễm không khí – tiếng ồn, thiếu nhà ở, giá nhà cao, áp lực lên hạ tầng; nông thôn thiếu lao động trẻ.",
   r"Theo các cuộc tổng điều tra dân số, tỉ lệ dân thành thị của Việt Nam tăng từ khoảng 23,5% (1999) lên 29,6% (2009) và 34,4% (2019) – đô thị hoá diễn ra nhanh nhưng vẫn thấp hơn mức trung bình thế giới (trên 50%).",
   r"Họ từ: urban (adj) – urbanise (v) – urbanisation (n); migrate (v) – migration (n) – migrant (n); crowd (n) – crowded / overcrowded (adj); industry (n) – industrial (adj) – industrialisation (n).",
  ], S(330, 174, bars(50, 128, 250, 96, [23.5, 29.6, 34.4], ["1999", "2009", "2019"], vmax=40, gap=40),
    T(175, 168, "urban population of Viet Nam (%)", "t sm g"), cap="Tỉ lệ dân thành thị Việt Nam qua các cuộc tổng điều tra dân số (%)"),
  [(r"Chọn dạng đúng của từ (họ từ đô thị hoá)", r"Sau mạo từ/tính từ: danh từ; trước danh từ: tính từ; sau chủ ngữ: động từ. Chú ý danh từ chỉ người (migrant) và chỉ quá trình (migration).",
    [(r"Cho dạng đúng: <i>a) Rapid (urban) has caused housing shortages. b) Many (migrate) from rural areas work in factories. c) The buses are always (crowd) during rush hour.</i>", [
      r"Câu a: chủ ngữ cần danh từ chỉ quá trình ⇒ <i>urbanisation</i>.",
      r"Câu b: sau “Many” cần danh từ số nhiều chỉ người ⇒ <i>migrants</i>.",
      r"Câu c: sau “are always” cần tính từ ⇒ <i>crowded</i> (hoặc overcrowded).",
      r"Vậy: a) urbanisation; b) migrants; c) crowded."])]),
  ]),
 ]))

# ---------------- Unit 5 ----------------
G12.append(CH(r"Unit 5. The World of Work", [
  r"Chủ đề: thế giới việc làm – các loại công việc, kĩ năng, viết đơn xin việc/CV và phỏng vấn.",
  r"Ngữ pháp: <b>câu đơn, câu ghép, câu phức</b> (ôn tập và mở rộng) cùng các liên từ kết hợp và phụ thuộc.",
  r"Từ vựng: full-time, part-time, apply for, applicant, CV, interview, salary, qualification, experience…",
 ], [
 U(r"Câu đơn, câu ghép và câu phức", [
   r"<b>Câu đơn</b> (simple sentence): chỉ có <b>một mệnh đề độc lập</b> (một cụm S + V), có thể có chủ ngữ hoặc động từ kép. Ví dụ: <i>My sister and I work part-time at a café.</i> / <i>He applied for the job and got it.</i> (một chủ ngữ, hai động từ – vẫn là câu đơn).",
   r"<b>Câu ghép</b> (compound sentence): gồm <b>hai mệnh đề độc lập</b> nối bằng liên từ kết hợp <b>FANBOYS</b> (for, and, nor, but, or, yet, so), thường có dấu phẩy trước liên từ; hoặc nối bằng dấu chấm phẩy và trạng từ liên kết (<i>; however, ; therefore,</i>). Ví dụ: <i>She has a lot of experience, so she got the job.</i>",
   r"<b>Câu phức</b> (complex sentence): gồm <b>một mệnh đề chính</b> và <b>ít nhất một mệnh đề phụ thuộc</b> bắt đầu bằng liên từ phụ thuộc (<i>because, although, when, while, if, unless, before, after, since</i>) hoặc đại từ quan hệ (<i>who, which, that</i>). Mệnh đề phụ đứng đầu câu thì có dấu phẩy: <i>Although he was nervous, he answered all the questions well.</i>",
   r"Lưu ý hay nhầm: không dùng cả <i>although</i> và <i>but</i> trong cùng một câu, không dùng cả <i>because</i> và <i>so</i>. <i>However</i> là trạng từ, không nối trực tiếp hai mệnh đề bằng dấu phẩy (<i>He was tired, however he worked</i> ✗).",
  ], S(380, 132, tree("Sentence types", [("Simple", "1 main clause"), ("Compound", "2 main + FANBOYS"), ("Complex", "main + because…")], w=118, W=380),
    cap="Ba loại câu theo cấu trúc mệnh đề"),
  [(r"Xác định loại câu", r"Đếm số cụm S + V và xem từ nối: không có mệnh đề phụ, chỉ 1 mệnh đề ⇒ đơn; 2 mệnh đề độc lập + FANBOYS/; ⇒ ghép; có liên từ phụ thuộc/đại từ quan hệ ⇒ phức.",
    [(r"Xác định loại câu: <i>a) She sent her CV and waited for a reply. b) I wanted to apply, but the deadline had passed. c) The company will hire anyone who can speak Japanese.</i>", [
      r"Câu a: một chủ ngữ (She) với hai động từ (sent, waited) ⇒ câu đơn.",
      r"Câu b: hai mệnh đề độc lập nối bằng “but” ⇒ câu ghép.",
      r"Câu c: mệnh đề chính + mệnh đề quan hệ “who can speak Japanese” ⇒ câu phức.",
      r"Vậy: a) câu đơn; b) câu ghép; c) câu phức."])]),
   (r"Nối câu thành câu ghép / câu phức", r"Chọn từ nối theo quan hệ nghĩa: bổ sung (and), tương phản (but, although), nguyên nhân (because), kết quả (so), điều kiện (if, unless).",
    [(r"Nối câu theo hai cách (câu ghép và câu phức): <i>He didn't have enough experience. He got the job.</i>", [
      r"Hai ý tương phản: thiếu kinh nghiệm nhưng vẫn được nhận việc.",
      r"Câu ghép: <i>He didn't have enough experience, but he got the job.</i>",
      r"Câu phức: <i>Although he didn't have enough experience, he got the job.</i>",
      r"Vậy hai câu trên đều đúng; không dùng “Although … , but …”."])]),
  ]),
 U(r"Từ vựng việc làm và quy trình xin việc", [
   r"Từ vựng: <b>full-time / part-time job</b> (việc toàn thời gian / bán thời gian), <b>apply for</b> (nộp đơn xin), <b>applicant</b> (người xin việc), <b>employer / employee</b> (người sử dụng lao động / người lao động), <b>CV</b> (sơ yếu lí lịch), <b>cover letter</b> (thư xin việc), <b>qualification</b> (bằng cấp), <b>experience</b> (kinh nghiệm), <b>salary</b> (lương tháng/năm) – <b>wage</b> (lương theo giờ/tuần), <b>vacancy</b> (vị trí còn trống), <b>recruit</b> (tuyển dụng).",
   r"Quy trình xin việc: tìm thông tin tuyển dụng (<i>job advertisement</i>) → chuẩn bị CV và thư xin việc → nộp hồ sơ → phỏng vấn (<i>job interview</i>) → nhận lời mời làm việc (<i>job offer</i>). Thư xin việc nêu vị trí ứng tuyển, nơi thấy quảng cáo, bằng cấp – kinh nghiệm – kĩ năng phù hợp, và mong muốn được phỏng vấn.",
   r"Kĩ năng nơi làm việc: <b>communication skills</b> (giao tiếp), <b>teamwork</b> (làm việc nhóm), <b>problem-solving</b> (giải quyết vấn đề), <b>time management</b> (quản lí thời gian), <b>punctual</b> (đúng giờ), <b>reliable</b> (đáng tin cậy). Khi phỏng vấn: ăn mặc phù hợp, đến đúng giờ, trả lời rõ ràng, nêu ví dụ cụ thể về kĩ năng của mình.",
   r"Họ từ: apply (v) – application (n) – applicant (n); employ (v) – employer / employee (n) – employment / unemployment (n); qualify (v) – qualification (n) – qualified (adj); experience (n) – experienced (adj).",
  ], S(400, 100, boxes([("Job ad", "find a vacancy"), ("CV", "+ cover letter"), ("Interview", "answer well"), ("Job offer", "accept")], y=24, w=88, gap=16, W=400),
    cap="Các bước trong quy trình xin việc"),
  [(r"Chọn từ đúng chủ đề việc làm", r"Phân biệt cặp từ dễ nhầm: employer (chủ) – employee (người làm thuê); salary (lương cố định theo tháng/năm) – wage (theo giờ/tuần); applicant (người) – application (đơn).",
    [(r"Chọn từ đúng: <i>a) There were over 200 (applicants / applications) for the position. b) The (employer / employee) offered me a higher salary. c) She got the job thanks to her excellent (qualifications / qualified).</i>", [
      r"Câu a: “hơn 200 ___ cho vị trí” – có thể hiểu là người nộp đơn ⇒ <i>applicants</i> (nói về số người).",
      r"Câu b: người đưa ra mức lương là người sử dụng lao động ⇒ <i>employer</i>.",
      r"Câu c: sau tính từ “excellent” cần danh từ ⇒ <i>qualifications</i>.",
      r"Vậy: a) applicants; b) employer; c) qualifications."])]),
  ]),
 ]))

# ---------------- Unit 6 ----------------
G12.append(CH(r"Unit 6. Artificial Intelligence", [
  r"Chủ đề: trí tuệ nhân tạo (AI) – ứng dụng (trợ lí ảo, xe tự lái, nhận diện khuôn mặt, dịch máy), lợi ích và rủi ro.",
  r"Ngữ pháp: <b>thể sai khiến chủ động và bị động</b> (have/get somebody do / to do; have/get something done).",
  r"Từ vựng: artificial intelligence, algorithm, machine learning, chatbot, robot, automate, facial recognition, data…",
 ], [
 U(r"Thể sai khiến chủ động và bị động (causatives)", [
   r"<b>Sai khiến chủ động</b> (nhờ/bảo ai làm gì): <i>have + somebody + V (nguyên mẫu)</i> và <i>get + somebody + to V</i>. Ví dụ: <i>I had the technician fix my laptop.</i> = <i>I got the technician to fix my laptop.</i> Cấu trúc này nhấn mạnh <b>người thực hiện</b>.",
   r"<b>Sai khiến bị động</b> (có việc gì được làm bởi người khác): <i>have/get + something + V3/V-ed (+ by somebody)</i>. Ví dụ: <i>I had my laptop fixed (by the technician).</i> / <i>We got our house cleaned by a robot vacuum.</i> Nhấn mạnh <b>sự việc</b>; người làm thường bị lược bỏ.",
   r"Động từ <b>have/get</b> được chia theo thì của câu: <i>She is having her eyes tested</i> (hiện tại tiếp diễn), <i>They will get the software updated</i> (tương lai), <i>He has had his car repaired</i> (hiện tại hoàn thành). Cũng dùng cho việc không mong muốn: <i>She had her phone stolen.</i>",
   r"Lưu ý hay nhầm: <i>have somebody <b>do</b></i> (không có to) nhưng <i>get somebody <b>to do</b></i> (có to); sau tân ngữ chỉ vật luôn là <b>V3</b>: <i>have the robot repaired</i>, không viết <i>have the robot repair</i>.",
  ], S(370, 120, two("Active", "have sb do / get sb to do", "Passive", "have / get sth done", "I had him fix it.", "I had it fixed."),
    T(180, 112, "have/get changes with tense", "t sm g"), cap="Thể sai khiến: chủ động (nhấn người làm) và bị động (nhấn sự việc)"),
  [(r"Viết lại câu sai khiến chủ động ↔ bị động", r"Chủ động → bị động: have/get + tân ngữ chỉ vật + V3 (+ by người làm). Bị động → chủ động: have + người + V / get + người + to V. Giữ nguyên thì của have/get.",
    [(r"Viết lại: <i>a) We had an engineer install the smart home system.</i> (bị động) <i>b) She got her son's essay checked by an AI tool.</i> (chủ động, dùng have)", [
      r"Câu a: tân ngữ chỉ vật “the smart home system”, động từ install → installed ⇒ <i>We had the smart home system installed by an engineer.</i>",
      r"Câu b: người/vật thực hiện là “an AI tool”; với have dùng V nguyên mẫu ⇒ <i>She had an AI tool check her son's essay.</i>",
      r"Vậy: a) We had the smart home system installed (by an engineer). b) She had an AI tool check her son's essay."])]),
   (r"Chọn dạng đúng của động từ sau have/get", r"Sau have + người ⇒ V; get + người ⇒ to V; have/get + vật ⇒ V3.",
    [(r"Chọn đáp án: <i>a) I'll get the robot (clean / to clean / cleaned) the floor. b) They are having their faces (scan / to scan / scanned) at the airport.</i>", [
      r"Câu a: get + the robot (người/vật thực hiện) ⇒ to V ⇒ <i>to clean</i>.",
      r"Câu b: “their faces” được quét, không tự quét ⇒ V3 ⇒ <i>scanned</i>.",
      r"Vậy: a) to clean; b) scanned."])]),
  ]),
 U(r"Từ vựng trí tuệ nhân tạo: ứng dụng và rủi ro", [
   r"Từ vựng: <b>artificial intelligence (AI)</b> (trí tuệ nhân tạo), <b>algorithm</b> (thuật toán), <b>machine learning</b> (học máy), <b>data</b> (dữ liệu), <b>chatbot</b> (chương trình trò chuyện), <b>virtual assistant</b> (trợ lí ảo), <b>facial recognition</b> (nhận diện khuôn mặt), <b>self-driving car</b> (xe tự lái), <b>automate / automation</b> (tự động hoá), <b>humanoid robot</b> (rô-bốt hình người), <b>privacy</b> (quyền riêng tư).",
   r"Ứng dụng: y tế (phân tích ảnh chụp, hỗ trợ chẩn đoán), giáo dục (gia sư ảo, chấm bài tự động), giao thông (xe tự lái, điều khiển đèn tín hiệu), mua sắm (gợi ý sản phẩm), dịch thuật và trợ lí giọng nói. Lợi ích: nhanh, chính xác, làm việc liên tục, thay con người ở công việc nguy hiểm.",
   r"Rủi ro và mối lo: mất việc do tự động hoá (<i>job losses</i>), xâm phạm quyền riêng tư và an ninh dữ liệu, thông tin sai lệch, phụ thuộc quá mức vào máy, thiên kiến trong thuật toán (<i>bias</i>). Cần dùng AI có trách nhiệm (<i>use AI responsibly</i>) và kiểm tra lại thông tin.",
   r"Họ từ: automate (v) – automation (n) – automatic (adj) – automatically (adv); recognise (v) – recognition (n); intelligent (adj) – intelligence (n); rely (v) – reliance (n) – reliable (adj).",
  ], S(380, 130, tree("AI in daily life", [("Health", "diagnose disease"), ("Transport", "self-driving cars"), ("Education", "virtual tutors")], w=116, W=380),
    cap="Một số ứng dụng của trí tuệ nhân tạo trong đời sống"),
  [(r"Điền từ chủ đề AI", r"Dựa vào nghĩa ngữ cảnh và từ loại; chú ý các cụm danh từ cố định (facial recognition, machine learning, virtual assistant).",
    [(r"Chọn: <i>facial recognition / automation / virtual assistant</i>. <i>a) My phone unlocks using ___. b) A ___ can set alarms and answer questions by voice. c) ___ may replace workers in some factories.</i>", [
      r"Câu a: mở khoá bằng khuôn mặt ⇒ <i>facial recognition</i>.",
      r"Câu b: đặt báo thức, trả lời bằng giọng nói ⇒ <i>virtual assistant</i>.",
      r"Câu c: máy móc tự động thay thế công nhân ⇒ <i>Automation</i>.",
      r"Vậy: a) facial recognition; b) virtual assistant; c) Automation."])]),
  ]),
 ]))

# ---------------- Unit 7 ----------------
G12.append(CH(r"Unit 7. The World of Mass Media", [
  r"Chủ đề: thế giới truyền thông đại chúng – báo in, phát thanh, truyền hình, Internet, mạng xã hội; tin giả và kĩ năng đọc tin.",
  r"Ngữ pháp: <b>mệnh đề trạng ngữ chỉ cách thức</b> (as, as if, as though) và <b>chỉ kết quả</b> (so… that, such… that).",
  r"Từ vựng: mass media, print media, broadcast, social media, fake news, headline, journalist, reliable source…",
 ], [
 U(r"Mệnh đề trạng ngữ chỉ cách thức và kết quả", [
   r"<b>Mệnh đề chỉ cách thức</b> trả lời câu hỏi “như thế nào?”: <i>as</i> (như, theo cách), <i>as if / as though</i> (như thể là). Ví dụ: <i>Write the report as your teacher told you.</i> / <i>He talks about the news as if he were a journalist.</i>",
   r"Với <i>as if / as though</i>: nếu điều được nói <b>có thể đúng</b> thì giữ thì bình thường (<i>It looks as if it is going to rain</i>); nếu <b>trái với thực tế ở hiện tại</b> thì lùi thì về quá khứ, động từ to be thường dùng <b>were</b> cho mọi ngôi (<i>She acts as if she knew everything</i> – thực ra không biết); trái với thực tế ở quá khứ dùng quá khứ hoàn thành (<i>He looked as if he had seen a ghost</i>).",
   r"<b>Mệnh đề chỉ kết quả</b>: <i>S + V + so + adj/adv + that + mệnh đề</i> (<i>The article was so interesting that it went viral</i>); <i>so many/much/few/little + N + that</i>; <i>S + V + such + (a/an) + adj + N + that</i> (<i>It was such a shocking headline that everyone shared it</i>). Đảo ngữ trang trọng: <i>So popular was the show that…</i>",
   r"Lưu ý hay nhầm: <b>so</b> đi với tính từ/trạng từ đứng một mình, <b>such</b> đi với cụm danh từ (<i>such a good show</i>, <i>such terrible news</i> – news không đếm được nên không có a). Không viết <i>so a good show</i>.",
  ], S(380, 120, two("Manner", "as / as if / as though", "Result", "so adj that / such N that", "as if + past (unreal)", "such a/an + adj + N"),
    T(185, 112, "He acts as if he were an expert.", "t sm g"), cap="Mệnh đề trạng ngữ chỉ cách thức và chỉ kết quả"),
  [(r"Chọn so / such; viết lại câu chỉ kết quả", r"Xem từ ngay sau chỗ trống: tính từ/trạng từ đứng một mình hoặc many/much ⇒ so; (a/an +) tính từ + danh từ ⇒ such.",
    [(r"Viết lại: <i>The news was very shocking. Many people didn't believe it.</i> (dùng <i>so… that</i> và <i>such… that</i>)", [
      r"Với so: tính từ “shocking” đứng một mình ⇒ <i>The news was so shocking that many people didn't believe it.</i>",
      r"Với such: cần cụm danh từ; news không đếm được nên không có a ⇒ <i>It was such shocking news that many people didn't believe it.</i>",
      r"Vậy hai câu trên đều đúng; không viết “such a shocking news”."])]),
   (r"Chia động từ sau as if / as though", r"Xác định điều nói đến có thật/có thể đúng (giữ thì) hay trái thực tế hiện tại (lùi về quá khứ, were) hoặc trái thực tế quá khứ (had + V3).",
    [(r"Chia động từ: <i>a) He talks about the film as if he (be) the director. (thực ra không phải) b) She looked as though she (not sleep) for days.</i>", [
      r"Câu a: trái thực tế ở hiện tại ⇒ lùi thì, to be dùng “were” ⇒ <i>were</i>.",
      r"Câu b: “looked” ở quá khứ, việc không ngủ xảy ra trước đó ⇒ quá khứ hoàn thành ⇒ <i>hadn't slept</i>.",
      r"Vậy: a) were; b) hadn't slept."])]),
  ]),
 U(r"Từ vựng truyền thông đại chúng và tin giả", [
   r"Từ vựng: <b>mass media</b> (truyền thông đại chúng), <b>print media</b> (báo in: newspapers, magazines), <b>broadcast media</b> (phát thanh, truyền hình), <b>social media</b> (mạng xã hội), <b>journalist / reporter</b> (nhà báo / phóng viên), <b>headline</b> (tiêu đề), <b>article</b> (bài báo), <b>audience</b> (khán giả), <b>subscribe</b> (đăng kí theo dõi), <b>go viral</b> (lan truyền chóng mặt), <b>fake news</b> (tin giả), <b>reliable source</b> (nguồn tin cậy).",
   r"Ưu điểm của mạng xã hội: cập nhật tin nhanh, kết nối mọi người, chia sẻ thông tin dễ dàng. Nhược điểm: tin giả, thông tin chưa kiểm chứng, nghiện mạng, lộ thông tin cá nhân, bắt nạt trên mạng (<i>cyberbullying</i>).",
   r"Cách nhận biết tin giả: kiểm tra <b>nguồn</b> (trang chính thống?), tác giả và <b>ngày đăng</b>, đọc cả bài chứ không chỉ tiêu đề giật gân (<i>clickbait</i>), đối chiếu với các nguồn tin cậy khác, cẩn thận với ảnh/video bị chỉnh sửa; không chia sẻ khi chưa chắc chắn.",
   r"Họ từ: inform (v) – information (n) – informative (adj); communicate (v) – communication (n); broadcast (v/n) – broadcaster (n); rely (v) – reliable (adj) – reliability (n); accurate (adj) – accuracy (n).",
  ], S(400, 100, boxes([("Source", "official site?"), ("Date", "old or new?"), ("Content", "read it all"), ("Compare", "other sources")], y=24, w=92, gap=10, W=400),
    cap="Bốn bước kiểm tra một tin tức trên mạng"),
  [(r"Điền từ chủ đề truyền thông", r"Xác định nghĩa: print (báo in) – broadcast (phát sóng) – social media (mạng xã hội); headline (tiêu đề) – article (bài báo).",
    [(r"Chọn: <i>went viral / headline / reliable</i>. <i>a) The video of the rescue ___ and got 5 million views in a day. b) Don't judge a story only by its ___. c) Always get news from ___ sources.</i>", [
      r"Câu a: nhận 5 triệu lượt xem trong một ngày – lan truyền mạnh ⇒ <i>went viral</i>.",
      r"Câu b: đừng chỉ đánh giá câu chuyện qua tiêu đề ⇒ <i>headline</i>.",
      r"Câu c: trước “sources” cần tính từ “đáng tin cậy” ⇒ <i>reliable</i>.",
      r"Vậy: a) went viral; b) headline; c) reliable."])]),
  ]),
 ]))

# ---------------- Unit 8 ----------------
G12.append(CH(r"Unit 8. Wildlife Conservation", [
  r"Chủ đề: bảo tồn động vật hoang dã – loài nguy cấp, nguyên nhân (mất môi trường sống, săn bắt trái phép, buôn bán động vật) và giải pháp.",
  r"Ngữ pháp: <b>mệnh đề trạng ngữ chỉ điều kiện</b> (if, unless, as long as, provided that, in case) và <b>chỉ sự so sánh</b> (as… as, than + mệnh đề).",
  r"Phát âm: <b>hiện tượng đồng hoá âm</b> (assimilation). Từ vựng: endangered, extinct, habitat, poaching, illegal trade, reserve…",
 ], [
 U(r"Mệnh đề trạng ngữ chỉ điều kiện và so sánh", [
   r"<b>Mệnh đề chỉ điều kiện</b> nêu điều kiện để mệnh đề chính xảy ra: <i>if</i> (nếu), <i>unless</i> = if… not (trừ khi), <i>as long as / so long as / provided (that) / providing (that)</i> (miễn là, với điều kiện là), <i>in case</i> (phòng khi). Ví dụ: <i>Unless we stop poaching, rhinos will become extinct.</i> = <i>If we don't stop poaching, …</i>",
   r"Thì trong mệnh đề điều kiện có thật ở tương lai: mệnh đề điều kiện dùng <b>hiện tại đơn</b>, mệnh đề chính dùng <b>will/can + V</b> (<i>As long as people protect the forests, wildlife will survive.</i>). Điều kiện không có thật ở hiện tại: if + quá khứ đơn, would + V. <i>In case</i> chỉ sự phòng ngừa, không mang nghĩa “nếu”: <i>Take a map in case you get lost.</i>",
   r"<b>Mệnh đề chỉ so sánh</b> dùng <i>as + adj/adv + as</i> hoặc <i>so sánh hơn + than</i> theo sau là một mệnh đề: <i>The forest is not as large as it was 50 years ago.</i> / <i>There are fewer elephants in Viet Nam than there used to be.</i> / <i>The problem is more serious than we expected.</i>",
   r"Lưu ý hay nhầm: sau <i>unless</i> dùng thể khẳng định (<i>unless we act</i>, không viết <i>unless we don't act</i>); không dùng <i>will</i> trong mệnh đề điều kiện (<i>if it will rain</i> ✗); vế sau <i>than/as</i> thường lặp trợ động từ thay cho động từ: <i>Tigers run faster than humans do.</i>",
  ], S(380, 120, two("Condition", "if / unless / as long as", "Comparison", "as … as / -er than + clause", "provided that, in case", "… than it used to be"),
    T(185, 112, "Unless we act now, the species will die out.", "t sm g"), cap="Mệnh đề trạng ngữ chỉ điều kiện và chỉ sự so sánh"),
  [(r"Nối câu bằng liên từ chỉ điều kiện", r"Xác định quan hệ điều kiện – kết quả; unless = if… not; as long as/provided that = chỉ khi; mệnh đề điều kiện dùng hiện tại đơn khi nói về tương lai.",
    [(r"Nối câu: <i>a) We must protect their habitat. Otherwise, the turtles will disappear.</i> (unless) <i>b) Visitors don't feed the animals. They can enter the reserve.</i> (as long as)", [
      r"Câu a: “Nếu không bảo vệ môi trường sống thì rùa sẽ biến mất” ⇒ <i>Unless we protect their habitat, the turtles will disappear.</i>",
      r"Câu b: điều kiện để được vào là không cho thú ăn ⇒ <i>Visitors can enter the reserve as long as they don't feed the animals.</i>",
      r"Vậy: a) Unless we protect their habitat, the turtles will disappear. b) Visitors can enter the reserve as long as they don't feed the animals."])]),
   (r"Hoàn thành câu so sánh có mệnh đề", r"Dùng as… as (bằng, not as… as: không bằng) hoặc so sánh hơn + than; sau than/as là mệnh đề với chủ ngữ và trợ động từ hoặc used to be/was.",
    [(r"Viết lại: <i>Fifty years ago, there were more tigers in Asia than now.</i> → <i>There are fewer…</i>", [
      r"Đảo hướng so sánh: hiện nay ít hổ hơn ⇒ “fewer tigers”.",
      r"Mệnh đề sau than chỉ quá khứ: “than there were fifty years ago” (hoặc “than there used to be”).",
      r"Vậy: <i>There are fewer tigers in Asia now than there were fifty years ago.</i>"])]),
  ]),
 U(r"Từ vựng bảo tồn thiên nhiên và đồng hoá âm", [
   r"Từ vựng: <b>wildlife</b> (động vật hoang dã), <b>endangered species</b> (loài nguy cấp), <b>extinct / extinction</b> (tuyệt chủng / sự tuyệt chủng), <b>habitat</b> (môi trường sống), <b>poaching / poacher</b> (săn trộm / kẻ săn trộm), <b>illegal wildlife trade</b> (buôn bán động vật hoang dã trái phép), <b>nature reserve</b> (khu bảo tồn), <b>conservation</b> (bảo tồn), <b>biodiversity</b> (đa dạng sinh học), <b>release into the wild</b> (thả về tự nhiên).",
   r"Ở Việt Nam, nhiều loài quý hiếm cần bảo vệ: sao la, voọc mông trắng, voọc chà vá chân xám, rùa biển, tê tê… Tê giác Java ở Việt Nam đã được xác nhận tuyệt chủng (năm 2011). Giải pháp: lập vườn quốc gia, khu bảo tồn; xử lí nghiêm săn bắt – buôn bán; không mua sản phẩm từ động vật hoang dã; nâng cao nhận thức cộng đồng.",
   r"<b>Đồng hoá âm</b> (assimilation): khi nói nhanh, âm cuối của từ trước biến đổi cho giống âm đầu của từ sau. Thường gặp: /n/ trước /b, p, m/ → /m/ (<i>ten boys</i> /tem bɔɪz/); /t/, /d/ trước /b, p, m/ → /p/, /b/ (<i>good boy</i> /ɡʊb bɔɪ/); /n/ trước /k, ɡ/ → /ŋ/ (<i>green car</i>).",
   r"Đồng hoá với /j/: /t/ + /j/ → /tʃ/ (<i>don't you</i> /dəʊntʃu/), /d/ + /j/ → /dʒ/ (<i>would you</i> /wʊdʒu/), /s/ + /j/ → /ʃ/ (<i>this year</i> /ðɪʃ jɪə/), /z/ + /j/ → /ʒ/ (<i>as you</i>).",
  ], S(380, 142, table(25, 12, [["phrase", "change", "sounds like"], ["ten boys", "/n/ → /m/", "/tem bɔɪz/"], ["would you", "/d/+/j/ → /dʒ/", "/wʊdʒu/"], ["this year", "/s/+/j/ → /ʃ/", "/ðɪʃ jɪə/"]], [100, 120, 110], rh=26),
    T(190, 134, "assimilation in fast speech", "t sm g"), cap="Một số trường hợp đồng hoá âm thường gặp"),
  [(r"Điền từ chủ đề bảo tồn", r"Phân biệt endangered (đang có nguy cơ) – extinct (đã tuyệt chủng); habitat (nơi sống) – reserve (khu bảo tồn); poaching (săn trộm).",
    [(r"Chọn: <i>poaching / extinct / habitat</i>. <i>a) Dinosaurs became ___ millions of years ago. b) Elephants are killed for their ivory because of ___. c) Building roads through forests destroys the animals' ___.</i>", [
      r"Câu a: khủng long đã tuyệt chủng ⇒ <i>extinct</i>.",
      r"Câu b: bị giết lấy ngà – săn trộm ⇒ <i>poaching</i>.",
      r"Câu c: phá huỷ nơi sống của động vật ⇒ <i>habitat</i>.",
      r"Vậy: a) extinct; b) poaching; c) habitat."])]),
   (r"Nhận biết đồng hoá âm", r"Nhìn âm cuối từ trước và âm đầu từ sau: /n, t, d/ + âm môi /b, p, m/; /t, d, s, z/ + /j/.",
    [(r"Cụm nào xảy ra đồng hoá /d/ + /j/ → /dʒ/? <i>A. this year B. did you C. green park D. ten men</i>", [
      r"this year: /s/ + /j/ → /ʃ/; green park và ten men: /n/ → /m/.",
      r"did you: /d/ + /j/ → /dʒ/, đọc gần như /dɪdʒu/.",
      r"Vậy đáp án B (did you)."])]),
  ]),
 ]))

# ---------------- Unit 9 ----------------
G12.append(CH(r"Unit 9. Career Paths", [
  r"Chủ đề: con đường sự nghiệp – lựa chọn nghề nghiệp, học đại học hay học nghề, phù hợp sở thích và năng lực.",
  r"Ngữ pháp: <b>cụm động từ ba từ</b> (three-word phrasal verbs): động từ + tiểu từ + giới từ, luôn có tân ngữ theo sau.",
  r"Từ vựng: career path, vocational school, apprentice, job satisfaction, promotion, well-paid, demanding…",
 ], [
 U(r"Cụm động từ ba từ (three-word phrasal verbs)", [
   r"Cụm động từ ba từ = <b>động từ + tiểu từ (trạng từ) + giới từ</b>, nghĩa thường khác nghĩa từng từ. Chúng <b>luôn cần tân ngữ</b> ngay sau giới từ cuối và <b>không tách rời</b>: <i>I'm looking forward to the interview</i> (không viết <i>looking forward the interview to</i>).",
   r"Cụm thường gặp: <b>look forward to</b> (mong chờ), <b>come up with</b> (nghĩ ra), <b>catch up with</b> (đuổi kịp), <b>keep up with</b> (theo kịp), <b>get on with</b> (hoà thuận với), <b>put up with</b> (chịu đựng), <b>run out of</b> (hết, cạn), <b>drop out of</b> (bỏ học), <b>look up to</b> (kính trọng), <b>look down on</b> (coi thường), <b>cut down on</b> (cắt giảm), <b>go in for</b> (theo đuổi, tham gia), <b>face up to</b> (đối mặt).",
   r"Giới từ cuối là giới từ thật nên động từ theo sau ở dạng <b>V-ing</b>: <i>She is looking forward to <b>starting</b> her new job.</i> / <i>He came up with an idea of <b>opening</b> a café.</i> Đặc biệt <i>look forward to</i>: to là giới từ, không theo sau bởi V nguyên mẫu.",
   r"Lưu ý hay nhầm: đại từ tân ngữ cũng đứng sau cả cụm: <i>I can't put up with it</i> (không viết <i>put it up with</i>). Phân biệt <i>look up to</i> (kính trọng) – <i>look down on</i> (coi thường); <i>catch up with</i> (bắt kịp người đi trước) – <i>keep up with</i> (giữ tốc độ theo kịp).",
  ], S(380, 112,
    R(20, 24, 100, 46, "s f1", 8), T(70, 44, "verb", "t b"), T(70, 61, "come / look", "t sm"),
    R(140, 24, 100, 46, "s f2", 8), T(190, 44, "particle", "t b"), T(190, 61, "up / forward", "t sm"),
    R(260, 24, 100, 46, "s f1", 8), T(310, 44, "preposition", "t b"), T(310, 61, "with / to", "t sm"),
    T(130, 52, "+", "t b"), T(250, 52, "+", "t b"),
    T(190, 96, "+ object (noun / pronoun / V-ing)", "t sm a"), cap="Cấu tạo cụm động từ ba từ: động từ + tiểu từ + giới từ + tân ngữ"),
  [(r"Chọn cụm động từ ba từ phù hợp", r"Dịch nghĩa câu, chọn cụm có nghĩa phù hợp, chia động từ theo thì; sau giới từ dùng danh từ/đại từ/V-ing.",
    [(r"Chọn và chia: <i>come up with / drop out of / look up to</i>. <i>a) He ___ university to start his own business last year. b) Many students ___ their teachers as role models. c) Our team has ___ a new design for the app.</i>", [
      r"Câu a: bỏ học đại học, sự việc năm ngoái ⇒ <i>dropped out of</i>.",
      r"Câu b: kính trọng thầy cô như tấm gương, thì hiện tại đơn ⇒ <i>look up to</i>.",
      r"Câu c: nghĩ ra thiết kế mới, sau “has” dùng V3 ⇒ <i>come up with</i>.",
      r"Vậy: a) dropped out of; b) look up to; c) come up with."])]),
   (r"Viết lại câu dùng cụm động từ ba từ", r"Tìm cụm có nghĩa tương đương: tolerate = put up with; have no more = run out of; reduce = cut down on; be excited about future = look forward to.",
    [(r"Viết lại: <i>a) I can't tolerate his rudeness any more. b) We have no more time to finish the project.</i>", [
      r"Câu a: tolerate = put up with ⇒ <i>I can't put up with his rudeness any more.</i>",
      r"Câu b: không còn thời gian = run out of ⇒ <i>We have run out of time to finish the project.</i>",
      r"Vậy: a) I can't put up with his rudeness any more. b) We have run out of time to finish the project."])]),
  ]),
 U(r"Từ vựng con đường sự nghiệp", [
   r"Từ vựng: <b>career path</b> (con đường sự nghiệp), <b>vocational school / training</b> (trường / đào tạo nghề), <b>apprentice / apprenticeship</b> (người học việc / thời gian học việc), <b>university degree</b> (bằng đại học), <b>job satisfaction</b> (sự hài lòng với công việc), <b>promotion</b> (thăng chức), <b>well-paid / low-paid</b> (lương cao / thấp), <b>demanding</b> (đòi hỏi cao), <b>rewarding</b> (đáng làm, mang lại sự hài lòng), <b>flexible working hours</b> (giờ làm linh hoạt).",
   r"Hai hướng sau THPT: <b>học đại học</b> (kiến thức chuyên sâu, bằng cấp, cơ hội nghề chuyên môn cao) hoặc <b>học nghề</b> (thời gian ngắn, chi phí thấp, kĩ năng thực hành, đi làm sớm). Ngoài ra có thể vừa học vừa làm hoặc tạm nghỉ một năm (<i>gap year</i>) để trải nghiệm.",
   r"Khi chọn nghề cần cân nhắc: <b>sở thích</b> (interests), <b>năng lực và tính cách</b> (abilities, personality), <b>nhu cầu thị trường lao động</b> (job market), thu nhập và cơ hội phát triển. Có thể làm bài trắc nghiệm hướng nghiệp, hỏi ý kiến thầy cô, gia đình, đi thực tế (<i>work shadowing</i>).",
   r"Họ từ: satisfy (v) – satisfaction (n) – satisfied / satisfying (adj); promote (v) – promotion (n); demand (v/n) – demanding (adj); reward (n/v) – rewarding (adj); vocation (n) – vocational (adj).",
  ], S(380, 120, two("University", "degree, 4 years or more", "Vocational school", "practical skills, shorter", "deep knowledge", "start work early"),
    T(180, 112, "choose by interests, abilities and job market", "t sm g"), cap="Hai con đường phổ biến sau khi tốt nghiệp THPT"),
  [(r"Chọn từ đúng chủ đề nghề nghiệp", r"Phân biệt tính từ -ing (tính chất của công việc: rewarding, demanding, satisfying) và -ed (cảm xúc của người: satisfied).",
    [(r"Chọn đáp án đúng: <i>a) Nursing is a (demanding / demanded) but rewarding job. b) She is (satisfying / satisfied) with her new position. c) He got a (promote / promotion) after two years.</i>", [
      r"Câu a: nói tính chất công việc – đòi hỏi cao ⇒ <i>demanding</i>.",
      r"Câu b: cảm xúc của người – hài lòng ⇒ <i>satisfied</i>.",
      r"Câu c: sau mạo từ “a” cần danh từ ⇒ <i>promotion</i>.",
      r"Vậy: a) demanding; b) satisfied; c) promotion."])]),
  ]),
 ]))

# ---------------- Unit 10 ----------------
G12.append(CH(r"Unit 10. Lifelong Learning", [
  r"Chủ đề: học tập suốt đời – học ở mọi lứa tuổi, tự học, học trực tuyến, phát triển kĩ năng mới cho công việc và cuộc sống.",
  r"Ngữ pháp: <b>câu tường thuật với động từ tường thuật</b> + to V / V-ing (advise, ask, offer, promise, suggest, admit, deny…).",
  r"Từ vựng: lifelong learning, self-directed, online course, upskill, motivation, flexible, knowledge, adult education…",
 ], [
 U(r"Câu tường thuật với động từ + to V / V-ing", [
   r"Ôn câu tường thuật cơ bản: đổi ngôi, <b>lùi thì</b> khi động từ tường thuật ở quá khứ (hiện tại đơn → quá khứ đơn, will → would, can → could…), đổi trạng từ (now → then, today → that day, tomorrow → the next day). Câu hỏi Yes/No: <i>asked + if/whether + S + V</i>; câu hỏi Wh-: <i>asked + Wh- + S + V</i> (không đảo ngữ).",
   r"Tường thuật <b>mệnh lệnh, yêu cầu, lời khuyên</b> bằng <i>V + O + to V</i>: <b>tell, ask, advise, remind, encourage, warn, invite, order</b>. Ví dụ: “You should take an online course,” my teacher said. ⇒ <i>My teacher advised me to take an online course.</i> Phủ định: <i>V + O + not to V</i> (<i>She warned us not to give up.</i>). Tường thuật <b>lời đề nghị, hứa, đồng ý, từ chối</b> bằng <i>V + to V</i>: <b>offer, promise, agree, refuse, threaten</b>.",
   r"Tường thuật bằng <b>V-ing</b>: <b>suggest, admit, deny, recommend</b> + V-ing; và <i>V + giới từ + V-ing</i>: <b>apologise for, insist on, accuse sb of, thank sb for, congratulate sb on, blame sb for</b>. Ví dụ: “Let's join an evening class,” she said. ⇒ <i>She suggested joining an evening class.</i>",
   r"Lưu ý hay nhầm: <i>suggest</i> không đi với to V (<i>suggested to join</i> ✗); có thể dùng <i>suggest (that) + S + (should) + V</i>. <i>Promise</i> và <i>offer</i> không có tân ngữ chỉ người trước to V: <i>He promised to help me</i>, không viết <i>promised me to help</i>.",
  ], S(380, 132, tree("Reporting verbs", [("V + O + to V", "advise, tell, ask"), ("V + to V", "offer, promise"), ("V + V-ing", "suggest, deny")], w=118, W=380),
    cap="Ba nhóm động từ tường thuật theo cấu trúc theo sau"),
  [(r"Chuyển câu trực tiếp sang câu tường thuật dùng động từ tường thuật", r"Xác định chức năng câu nói (khuyên, nhắc, đề nghị, hứa, gợi ý, thừa nhận, xin lỗi…) ⇒ chọn động từ tường thuật ⇒ dùng đúng cấu trúc to V / O + to V / V-ing / giới từ + V-ing.",
    [(r"Tường thuật: <i>a) “You should learn a new skill every year,” Mr Nam said to us. b) “I'll help you with the online course,” my brother said. c) “I didn't cheat in the test,” Lan said.</i>", [
      r"Câu a: lời khuyên ⇒ advise + O + to V ⇒ <i>Mr Nam advised us to learn a new skill every year.</i>",
      r"Câu b: lời hứa ⇒ promise + to V ⇒ <i>My brother promised to help me with the online course.</i>",
      r"Câu c: phủ nhận ⇒ deny + V-ing ⇒ <i>Lan denied cheating in the test.</i>",
      r"Vậy: a) advised us to learn…; b) promised to help me…; c) denied cheating…"])]),
   (r"Chọn dạng đúng sau động từ tường thuật", r"Ghi nhớ nhóm: suggest/admit/deny/recommend + V-ing; offer/promise/agree/refuse + to V; tell/ask/advise/remind/encourage + O + to V.",
    [(r"Chọn: <i>a) She suggested (to take / taking) a course in coding. b) The manager encouraged us (to attend / attending) the workshop. c) He apologised for (being / to be) late.</i>", [
      r"Câu a: suggest + V-ing ⇒ <i>taking</i>.",
      r"Câu b: encourage + O + to V ⇒ <i>to attend</i>.",
      r"Câu c: sau giới từ “for” dùng V-ing ⇒ <i>being</i>.",
      r"Vậy: a) taking; b) to attend; c) being."])]),
  ]),
 U(r"Từ vựng học tập suốt đời", [
   r"Từ vựng: <b>lifelong learning</b> (học tập suốt đời), <b>self-directed / self-study</b> (tự định hướng / tự học), <b>online course</b> (khoá học trực tuyến), <b>e-learning</b> (học trực tuyến), <b>upskill / reskill</b> (nâng cao / học lại kĩ năng mới), <b>adult education</b> (giáo dục người lớn), <b>motivation</b> (động lực), <b>flexible</b> (linh hoạt), <b>acquire knowledge</b> (tiếp thu kiến thức), <b>personal development</b> (phát triển bản thân), <b>keep the brain active</b> (giữ trí óc minh mẫn).",
   r"Lợi ích: cập nhật kiến thức trong thế giới thay đổi nhanh, nâng cao cơ hội việc làm và thăng tiến, phát triển bản thân, mở rộng quan hệ, giữ trí não khoẻ khi về già. Hình thức: khoá học trực tuyến, lớp buổi tối, đọc sách, podcast, câu lạc bộ, học từ đồng nghiệp.",
   r"Khó khăn và cách vượt qua: thiếu thời gian (lập kế hoạch, học từng phần nhỏ), thiếu động lực (đặt mục tiêu rõ ràng, học cùng bạn), chi phí (dùng tài nguyên miễn phí, thư viện). Câu nói nổi tiếng: <i>“Live as if you were to die tomorrow. Learn as if you were to live forever.”</i> (Mahatma Gandhi).",
   r"Họ từ: motivate (v) – motivation (n) – motivated (adj); know (v) – knowledge (n) – knowledgeable (adj); flexible (adj) – flexibility (n); educate (v) – education (n) – educational (adj).",
  ], S(400, 100, boxes([("Set a goal", "clear target"), ("Find a way", "online, books"), ("Practise", "a little daily"), ("Reflect", "check progress")], y=24, w=88, gap=16, W=400),
    cap="Các bước của một kế hoạch tự học"),
  [(r"Chọn dạng đúng của từ chủ đề học tập suốt đời", r"Xác định vị trí: sau tính từ sở hữu/mạo từ ⇒ danh từ; sau to be/trước danh từ ⇒ tính từ.",
    [(r"Cho dạng đúng: <i>a) Lack of (motivate) is a common problem for online learners. b) My grandfather is very (knowledge) about history. c) E-learning offers great (flexible).</i>", [
      r"Câu a: sau “Lack of” cần danh từ ⇒ <i>motivation</i>.",
      r"Câu b: sau “is very” cần tính từ ⇒ <i>knowledgeable</i>.",
      r"Câu c: sau tính từ “great” cần danh từ ⇒ <i>flexibility</i>.",
      r"Vậy: a) motivation; b) knowledgeable; c) flexibility."])]),
  ]),
 ]))
