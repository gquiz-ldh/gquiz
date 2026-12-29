# Sổ tay Tiếng Anh 7 (Global Success – Kết nối tri thức). Giải thích tiếng Việt, ví dụ tiếng Anh. Lời giải: list các bước ("Vậy..." kết luận)
from ku_common import *
from ks_van6 import CH, boxes, tree
SUBJ = "Tiếng Anh"

def two(a, a2, b, b2, a3="", b3=""):
    """hai hộp so sánh; dòng thứ ba tuỳ chọn"""
    out = R(20, 20, 155, 72, "s f1", 8) + T(97, 44, a, "t b") + T(97, 64, a2, "t sm") + R(185, 20, 155, 72, "s f2", 8) + T(262, 44, b, "t b") + T(262, 64, b2, "t sm")
    if a3: out += T(97, 81, a3, "t sm")
    if b3: out += T(262, 81, b3, "t sm")
    return out

def timeline(labels, mark):
    """trục thời gian: quá khứ – hiện tại – tương lai; mark là chỉ số được tô"""
    out = Ar(20, 60, 345, 60, "s")
    for i, (t, sub) in enumerate(labels):
        x = 60 + i * 120
        out += C(x, 60, 7, "s f1" if i == mark else "s") + T(x, 40, t, "t b" if i == mark else "t sm") + T(x, 88, sub, "t sm")
    return out

def scale(words, y=28, w=66, gap=6, x0=10):
    out = ""
    for i, wd in enumerate(words):
        out += R(x0 + i * (w + gap), y, w, 38, "s f1" if i % 2 == 0 else "s f2", 6) + T(x0 + i * (w + gap) + w / 2, y + 24, wd, "t sm")
    return out

G7 = [
CH(r"Unit 1. Hobbies", [
  r"Chủ đề: sở thích (collecting dolls, gardening, horse riding, making models, building dollhouses…).",
  r"Ngữ pháp: <b>thì hiện tại đơn</b> (ôn tập); <b>động từ chỉ sự yêu/ghét + V-ing</b>.",
  r"Phát âm: /ə/ và /ɜː/.",
 ], [
 U(r"Thì hiện tại đơn (ôn tập)", [
   r"Dùng để diễn tả <b>thói quen, sở thích, hoạt động lặp lại</b>, sự thật chung và lịch trình cố định. Dấu hiệu: every day/week, always, usually, often, sometimes, once a week, twice a month…",
   r"Động từ thường: <b>I/You/We/They + V</b>; <b>He/She/It + V-s/es</b>. Phủ định: <b>don't/doesn't + V</b>. Nghi vấn: <b>Do/Does + S + V?</b> Ví dụ: <i>My sister collects dolls. Does she like gardening?</i>",
   r"Động từ to be: <b>I am; he/she/it is; you/we/they are</b>. Ví dụ: <i>Horse riding is my favourite hobby.</i>",
   r"Lưu ý hay nhầm: sau <b>does/doesn't</b> động từ trở về nguyên thể (<i>She doesn't <b>like</b>…</i>, không viết “doesn't likes”); have → <b>has</b>; go/do → goes/does.",
  ], S(390, 100, table(15, 12, [["Chủ ngữ", "Khẳng định", "Phủ định", "Nghi vấn"], ["I/You/We/They", "V", "don't + V", "Do … + V?"], ["He/She/It", "V-s/es", "doesn't + V", "Does … + V?"]], [100, 75, 85, 100], rh=26), cap="Bảng chia hiện tại đơn với động từ thường"),
  [(r"Chia động từ ở hiện tại đơn", r"Xác định chủ ngữ (ngôi thứ ba số ít hay không), câu khẳng định/phủ định/nghi vấn, rồi chia động từ.",
    [(r"Chia động từ: <i>a) My father (enjoy) gardening. b) Mi and Lan (not like) horse riding. c) (your brother / make) models?</i>", [
      r"Câu a: “My father” là ngôi thứ ba số ít ⇒ enjoy → <i>enjoys</i> (nguyên âm + y chỉ thêm -s).",
      r"Câu b: “Mi and Lan” số nhiều ⇒ phủ định dùng <i>don't like</i>.",
      r"Câu c: “your brother” ngôi thứ ba số ít ⇒ <i>Does your brother make models?</i>",
      r"Vậy: a) enjoys; b) don't like; c) Does your brother make models?"])]),
   (r"Tìm và sửa lỗi sai", r"Kiểm tra sự hoà hợp chủ ngữ – động từ và dạng động từ sau trợ động từ.",
    [(r"Tìm lỗi sai: <i>She doesn't collects stamps, but she love dolls.</i>", [
      r"Sau “doesn't” phải là động từ nguyên thể ⇒ collects → <i>collect</i>.",
      r"Chủ ngữ “she” ngôi thứ ba số ít ⇒ love → <i>loves</i>.",
      r"Vậy câu đúng: <i>She doesn't collect stamps, but she loves dolls.</i>"])]),
  ]),
 U(r"Động từ chỉ sự yêu thích + V-ing; phát âm /ə/ – /ɜː/", [
   r"Các động từ <b>love, like, enjoy, don't mind, dislike, hate</b> thường đi với <b>V-ing</b> (danh động từ): <i>I enjoy making models. He hates getting up early.</i>",
   r"<b>love, like, hate</b> cũng có thể đi với <b>to V</b> (<i>I like to read</i>), nhưng <b>enjoy, don't mind, dislike</b> chỉ đi với V-ing: không nói “enjoy to swim”.",
   r"Hỏi về sở thích: <i>What's your hobby? – My hobby is horse riding. / Do you like gardening? – Yes, I do. I find it relaxing.</i>",
   r"Phát âm: /ə/ là âm ngắn, không nhấn (<i>a</i>bout, coll<i>e</i>ct, teach<i>er</i>); /ɜː/ là âm dài, thường ở âm tiết nhấn (b<i>ir</i>d, l<i>ear</i>n, w<i>or</i>k, s<i>ur</i>f).",
  ], S(370, 100, scale(["love", "like/enjoy", "don't mind", "dislike", "hate"], w=66, gap=6, x0=7), Ar(20, 82, 350, 82, "s g"), T(20, 96, "thích nhất", "t sm", "start"), T(350, 96, "ghét nhất", "t sm", "end"), cap="Mức độ yêu thích giảm dần (+ V-ing)"),
  [(r"Dùng đúng dạng V-ing", r"Sau love/like/enjoy/don't mind/dislike/hate ⇒ dùng V-ing. Quy tắc: bỏ -e (ride → riding), nhân đôi phụ âm (swim → swimming).",
    [(r"Viết dạng đúng: <i>a) My grandma enjoys (garden). b) I don't mind (ride) a horse. c) Tom dislikes (swim) in cold water.</i>", [
      r"Câu a: enjoy + V-ing ⇒ <i>gardening</i>.",
      r"Câu b: don't mind + V-ing; ride tận cùng -e ⇒ bỏ -e: <i>riding</i>.",
      r"Câu c: dislike + V-ing; swim một âm tiết, phụ âm–nguyên âm–phụ âm ⇒ <i>swimming</i>.",
      r"Vậy: a) gardening; b) riding; c) swimming."])]),
   (r"Phân biệt âm /ə/ và /ɜː/", r"Đọc to, chú ý âm tiết nhấn: âm dài /ɜː/ thường gặp ở các tổ hợp er, ir, ur, or, ear khi được nhấn.",
    [(r"Từ nào có phần gạch chân phát âm /ɜː/? <i>a) teach<b>er</b> b) b<b>ir</b>d c) <b>a</b>bout</i>", [
      r"“teacher”: âm tiết cuối không nhấn ⇒ /ə/.",
      r"“about”: chữ a đầu không nhấn ⇒ /ə/.",
      r"“bird”: âm tiết duy nhất, được nhấn ⇒ /ɜː/.",
      r"Vậy đáp án là b) bird."])]),
  ]),
 ]),
CH(r"Unit 2. Healthy Living", [
  r"Chủ đề: thói quen sống lành mạnh, các vấn đề sức khoẻ thường gặp (sunburn, acne, flu, chapped lips).",
  r"Ngữ pháp: <b>câu đơn</b> (simple sentences).",
  r"Phát âm: /f/ và /v/.",
 ], [
 U(r"Lối sống lành mạnh; phát âm /f/ – /v/", [
   r"Thói quen tốt: <i>eat more fruit and vegetables, drink lots of water, do exercise, sleep 8 hours, wash your face, wear a hat</i>. Thói quen xấu: <i>eat junk food, stay up late, sit in front of a screen for hours</i>.",
   r"Vấn đề sức khoẻ và lời khuyên: <i>sunburn</i> (cháy nắng) → wear a hat, use sun cream; <i>acne</i> (mụn) → wash your face, eat less fatty food; <i>chapped lips</i> (nứt môi) → use lip balm, drink water; <i>flu</i> (cúm) → rest, keep warm.",
   r"Cụm động từ hay gặp: <b>do</b> exercise / yoga; <b>eat</b> healthy food; <b>keep</b> fit; <b>stay</b> healthy; <b>have</b> a balanced diet.",
   r"Phát âm: /f/ – môi dưới chạm răng trên, <b>không rung</b> dây thanh (<i>fruit, fit, laugh, phone</i>); /v/ – cùng khẩu hình nhưng <b>rung</b> dây thanh (<i>very, vegetable, have, live</i>).",
  ], S(360, 105, two("/f/", "không rung dây thanh", "/v/", "có rung dây thanh", "fruit, fit, laugh", "very, have, five"), cap="Cặp âm /f/ – /v/"),
  [(r"Ghép vấn đề sức khoẻ với lời khuyên", r"Hiểu nghĩa vấn đề → chọn hành động giúp phòng tránh/khắc phục.",
    [(r"Ghép: <i>1. sunburn 2. chapped lips 3. flu</i> với <i>a. Use lip balm. b. Wear a hat and use sun cream. c. Stay in bed and keep warm.</i>", [
      r"Sunburn (cháy nắng) do nắng ⇒ che nắng: b.",
      r"Chapped lips (nứt môi) do khô ⇒ dưỡng môi: a.",
      r"Flu (cúm) ⇒ nghỉ ngơi, giữ ấm: c.",
      r"Vậy: 1 – b, 2 – a, 3 – c."])]),
  ]),
 U(r"Câu đơn (Simple sentences)", [
   r"Câu đơn là câu chỉ có <b>một mệnh đề độc lập</b>: một chủ ngữ và một động từ chính, diễn đạt trọn vẹn một ý. Ví dụ: <i>I drink a lot of water.</i>",
   r"Cấu trúc thường gặp: <b>S + V</b> (<i>She sleeps.</i>); <b>S + V + O</b> (<i>He eats vegetables.</i>); <b>S + be + adj/N</b> (<i>Tam is fit.</i>); có thể thêm trạng ngữ (<i>every day, at 6 a.m.</i>).",
   r"Câu đơn vẫn có thể có <b>chủ ngữ ghép</b> (<i>Nam and Mai do yoga.</i>) hoặc <b>động từ ghép</b> (<i>My dad gets up early and goes jogging.</i>) – vì chỉ có một cụm chủ ngữ – vị ngữ.",
   r"Phân biệt: <i>I like fruit, and my sister likes vegetables.</i> có hai mệnh đề (hai chủ ngữ – hai động từ) ⇒ <b>không</b> phải câu đơn (là câu ghép).",
  ], S(360, 100, boxes([("S", "chủ ngữ"), ("V", "động từ"), ("O / Adv", "tân ngữ, trạng ngữ")], y=20), T(180, 92, "We  |  eat  |  healthy food every day.", "t it"), cap="Cấu trúc một câu đơn"),
  [(r"Nhận diện câu đơn", r"Đếm số cụm chủ ngữ – vị ngữ (mệnh đề): chỉ một ⇒ câu đơn (kể cả khi chủ ngữ hoặc động từ là ghép).",
    [(r"Câu nào là câu đơn? <i>a) Mi and her brother eat a lot of fruit. b) I stayed up late, so I feel tired.</i>", [
      r"Câu a: chủ ngữ ghép “Mi and her brother”, một động từ “eat” ⇒ một mệnh đề.",
      r"Câu b: hai mệnh đề “I stayed up late” và “I feel tired” nối bằng “so”.",
      r"Vậy câu a là câu đơn, câu b không phải."])]),
   (r"Sắp xếp từ thành câu đơn", r"Tìm chủ ngữ → động từ → tân ngữ → trạng ngữ (nơi chốn trước thời gian).",
    [(r"Sắp xếp: <i>does / every morning / my mother / yoga</i>", [
      r"Chủ ngữ: <i>my mother</i>; động từ: <i>does</i>; tân ngữ: <i>yoga</i>.",
      r"Trạng ngữ thời gian “every morning” đặt cuối câu.",
      r"Vậy: <i>My mother does yoga every morning.</i>"])]),
  ]),
 ]),
CH(r"Unit 3. Community Service", [
  r"Chủ đề: hoạt động tình nguyện, phục vụ cộng đồng (donate, recycle, plant trees, clean up, tutor children).",
  r"Ngữ pháp: <b>thì quá khứ đơn</b> (ôn tập).",
  r"Phát âm: /t/ và /d/ (gồm đuôi -ed).",
 ], [
 U(r"Thì quá khứ đơn (ôn tập)", [
   r"Dùng cho hành động <b>đã xảy ra và kết thúc</b> trong quá khứ. Dấu hiệu: <i>yesterday, last week/month/year, … ago, in 2020, when I was…</i>",
   r"Động từ thường: khẳng định <b>S + V-ed / V2</b> (bất quy tắc: go → went, do → did, give → gave, make → made); phủ định <b>didn't + V</b>; nghi vấn <b>Did + S + V?</b>",
   r"To be: <b>was</b> (I/he/she/it), <b>were</b> (you/we/they). Ví dụ: <i>We were volunteers last summer. Did you donate books? – Yes, we did.</i>",
   r"Lưu ý chính tả -ed: thêm -d nếu tận cùng -e (donate → donated); phụ âm + y → -ied (tidy → tidied); nhân đôi phụ âm (plan → planned).",
  ], S(360, 110, timeline([("last Sunday", "đã xong"), ("now", "hiện tại"), ("next week", "tương lai")], 0), cap="Quá khứ đơn: việc đã xảy ra và kết thúc"),
  [(r"Chia động từ ở quá khứ đơn", r"Tìm dấu hiệu thời gian quá khứ → dùng V-ed/V2 (khẳng định), didn't + V (phủ định), Did … + V? (nghi vấn).",
    [(r"Chia động từ: <i>Last month, our class (collect) old clothes and (give) them to poor children. We (not plant) trees.</i>", [
      r"Dấu hiệu “Last month” ⇒ quá khứ đơn.",
      r"collect là động từ có quy tắc ⇒ <i>collected</i>; give bất quy tắc ⇒ <i>gave</i>.",
      r"Phủ định ⇒ <i>didn't plant</i>.",
      r"Vậy: collected; gave; didn't plant."])]),
  ]),
 U(r"Hoạt động cộng đồng; phát âm /t/ – /d/ và đuôi -ed", [
   r"Từ vựng: <i>community service</i> (phục vụ cộng đồng), <i>volunteer</i> (tình nguyện viên/làm tình nguyện), <i>donate</i> (quyên góp), <i>homeless people</i>, <i>the elderly</i>, <i>clean up</i>, <i>tutor</i> (dạy kèm), <i>recycle</i>.",
   r"/t/ là âm <b>không rung</b> (<i>ten, tidy, plant</i>); /d/ là âm <b>rung</b> (<i>do, donate, old</i>).",
   r"Phát âm đuôi -ed: <b>/ɪd/</b> sau âm /t/, /d/ (donated, needed); <b>/t/</b> sau âm vô thanh /p/, /k/, /f/, /s/, /ʃ/, /tʃ/ (helped, cooked, washed, watched); <b>/d/</b> sau các âm còn lại (cleaned, played, recycled).",
  ], S(360, 104, table(20, 10, [["/ɪd/", "/t/", "/d/"], ["sau /t/, /d/", "sau âm vô thanh", "các âm còn lại"], ["donated", "helped, washed", "cleaned, played"]], [100, 120, 100], rh=28), cap="Ba cách phát âm đuôi -ed"),
  [(r"Chọn từ có đuôi -ed phát âm khác", r"Xét âm cuối của động từ nguyên thể (âm, không phải chữ) rồi xếp vào /ɪd/, /t/ hoặc /d/.",
    [(r"Chọn từ khác: <i>A. planted B. cooked C. donated D. needed</i>", [
      r"planted, donated, needed: động từ tận cùng âm /t/ hoặc /d/ ⇒ /ɪd/.",
      r"cooked: tận cùng âm /k/ vô thanh ⇒ /t/.",
      r"Vậy đáp án là B. cooked."])]),
  ]),
 ]),
CH(r"Unit 4. Music and Arts", [
  r"Chủ đề: âm nhạc, hội hoạ, nghệ thuật truyền thống (múa rối nước – water puppetry).",
  r"Ngữ pháp: <b>so sánh với like, different from, (not) as … as</b>.",
  r"Phát âm: /ʃ/ và /ʒ/.",
 ], [
 U(r"So sánh: like, different from, (not) as … as", [
   r"<b>like</b> (giống như) và <b>different from</b> (khác với): <i>My guitar is like yours. Rock music is different from folk music.</i>",
   r"<b>as + adj + as</b> (bằng): <i>This painting is as beautiful as that one.</i> <b>not as + adj + as</b> (không bằng): <i>The violin is not as popular as the guitar.</i>",
   r"Có thể dùng <b>the same as</b> (giống hệt) đối lập với <b>different from</b>: <i>Her dress is the same as mine.</i>",
   r"Lưu ý: giữa “as … as” là <b>tính từ nguyên mẫu</b> (không dùng dạng -er): viết <i>as tall as</i>, không viết “as taller as”.",
  ], S(360, 105, *[R(10 + i * 118, 22, 106, 56, ("s f1", "s f2", "s")[i], 8) + T(63 + i * 118, 44, a, "t b") + T(63 + i * 118, 64, b, "t sm") for i, (a, b) in enumerate([("like", "giống như"), ("different from", "khác với"), ("(not) as…as", "(không) bằng")])], T(180, 98, "A is (not) as good as B.", "t it"), cap="Ba cách so sánh"),
  [(r"Hoàn thành câu so sánh", r"Giống/khác ⇒ like / different from; so sánh mức độ ⇒ (not) as + tính từ + as.",
    [(r"Điền từ: <i>a) Water puppetry is ___ other puppet shows because it is performed on water. b) Classical music is not ___ exciting ___ pop music to me.</i>", [
      r"Câu a nói về sự khác biệt (“because it is performed on water”) ⇒ <i>different from</i>.",
      r"Câu b có “not … exciting …” ⇒ cấu trúc <i>not as … as</i>.",
      r"Vậy: a) different from; b) as … as."])]),
   (r"Viết lại câu cùng nghĩa", r"“A is more … than B” ⇔ “B is not as … as A”.",
    [(r"Viết lại: <i>Painting is more interesting than singing to Lan.</i> → <i>Singing is not …</i>", [
      r"Chủ ngữ mới là “Singing” – vật kém hơn về mức độ thú vị.",
      r"Dùng not as + interesting + as + Painting.",
      r"Vậy: <i>Singing is not as interesting as painting to Lan.</i>"])]),
  ]),
 U(r"Từ vựng nghệ thuật; phát âm /ʃ/ – /ʒ/", [
   r"Nhạc cụ: <i>piano, guitar, violin, drum, flute</i>; người: <i>musician</i> (nhạc sĩ), <i>composer</i> (nhà soạn nhạc), <i>painter, artist, puppeteer</i>; hoạt động: <i>compose, perform, draw, paint, play the + nhạc cụ</i>.",
   r"Loại hình nghệ thuật: <i>water puppetry</i> (múa rối nước), <i>art gallery, concert, photography, crafts</i>. Ví dụ: <i>Water puppetry is a traditional art form of Viet Nam.</i>",
   r"Âm /ʃ/ (không rung): <i><b>sh</b>ow, musi<b>c</b>ian, ta<b>ti</b>on, <b>s</b>ure</i>. Âm /ʒ/ (rung, hiếm hơn): <i>plea<b>s</b>ure, u<b>s</b>ually, televi<b>s</b>ion, colla<b>g</b>e</i>.",
   r"Mẹo: đuôi <b>-sion</b> sau nguyên âm thường đọc /ʒən/ (television, decision); đuôi <b>-tion, -cian</b> đọc /ʃən/ (collection, musician).",
  ], S(360, 105, two("/ʃ/", "không rung", "/ʒ/", "có rung", "show, musician", "pleasure, usually"), cap="Cặp âm /ʃ/ – /ʒ/"),
  [(r"Phân loại âm /ʃ/ và /ʒ/", r"Đọc từ, xác định âm của chữ gạch chân; chú ý các đuôi -sion, -tion, -cian, -sure.",
    [(r"Xếp các từ vào /ʃ/ hoặc /ʒ/: <i>musician, television, show, pleasure</i>.", [
      r"musician (-cian), show (sh) ⇒ /ʃ/.",
      r"television (-sion sau nguyên âm), pleasure (-sure) ⇒ /ʒ/.",
      r"Vậy /ʃ/: musician, show; /ʒ/: television, pleasure."])]),
  ]),
 ]),
CH(r"Unit 5. Food and Drink", [
  r"Chủ đề: món ăn, đồ uống, nguyên liệu, công thức nấu ăn (pho, spring rolls, eel soup, omelette).",
  r"Ngữ pháp: <b>some, a lot of, lots of</b>; <b>How much / How many</b>.",
  r"Phát âm: /ɒ/ và /ɔː/.",
 ], [
 U(r"Danh từ đếm được/không đếm được; some, a lot of, lots of", [
   r"<b>Danh từ đếm được</b> có số ít/số nhiều: <i>an egg – two eggs, a banana – bananas</i>. <b>Không đếm được</b> không có số nhiều, không dùng a/an: <i>water, milk, rice, bread, butter, flour, sugar</i>.",
   r"<b>some</b> (một vài, một ít) dùng với cả hai loại, thường trong câu khẳng định và lời mời/yêu cầu: <i>some apples, some milk; Would you like some tea?</i> Câu phủ định/nghi vấn thường dùng <b>any</b>.",
   r"<b>a lot of / lots of</b> (nhiều) dùng với cả danh từ số nhiều và không đếm được: <i>a lot of eggs, lots of water</i>.",
   r"Đếm danh từ không đếm được bằng đơn vị: <i>a bottle of water, a glass of milk, a kilo of beef, a loaf of bread, a bowl of rice</i>.",
  ], S(360, 140, tree("Nouns", [("Countable", "eggs, bananas"), ("Uncountable", "water, rice")], y0=10, w=140), T(180, 132, "some / a lot of / lots of: dùng với cả hai", "t sm a"), cap="Danh từ đếm được và không đếm được"),
  [(r"Chọn some, any, a lot of", r"Khẳng định ⇒ some / a lot of; phủ định, câu hỏi ⇒ any (trừ lời mời dùng some).",
    [(r"Điền: <i>a) There is ___ milk in the fridge. b) We don't have ___ eggs. c) She eats ___ vegetables, so she is healthy.</i>", [
      r"Câu a khẳng định, milk không đếm được ⇒ <i>some</i>.",
      r"Câu b phủ định ⇒ <i>any</i>.",
      r"Câu c nói ăn nhiều rau ⇒ <i>a lot of / lots of</i>.",
      r"Vậy: a) some; b) any; c) a lot of (lots of)."])]),
  ]),
 U(r"How much / How many; công thức nấu ăn; phát âm /ɒ/ – /ɔː/", [
   r"<b>How many + danh từ đếm được số nhiều</b>: <i>How many eggs do we need? – Three.</i> <b>How much + danh từ không đếm được</b>: <i>How much butter is there? – A little.</i>",
   r"Hỏi giá dùng <b>How much</b>: <i>How much is a bowl of pho? – It's 40,000 dong.</i>",
   r"Công thức nấu ăn dùng <b>câu mệnh lệnh</b> và từ nối trình tự: <i>First, cut the beef. Next, boil the water. Then, add the noodles. Finally, serve it hot.</i> Động từ: cut, boil, fry, add, mix, pour, serve.",
   r"Phát âm: /ɒ/ là âm ngắn (<i>hot, pot, bottle, lot, shop</i>); /ɔː/ là âm dài (<i>pork, sauce, water, fork, four</i>).",
  ], S(360, 105, table(20, 15, [["Câu hỏi", "Danh từ đi kèm", "Ví dụ"], ["How many", "đếm được, số nhiều", "eggs, bananas"], ["How much", "không đếm được", "milk, sugar"]], [80, 130, 110], rh=26), cap="How many / How much"),
  [(r"Đặt câu hỏi How much / How many", r"Xét danh từ: đếm được số nhiều ⇒ How many; không đếm được ⇒ How much; sau đó dùng are/is tương ứng.",
    [(r"Hoàn thành: <i>a) How ___ flour do you need? b) How ___ bananas are there? c) How ___ is a sandwich?</i>", [
      r"Câu a: flour không đếm được ⇒ <i>much</i>.",
      r"Câu b: bananas đếm được số nhiều ⇒ <i>many</i>.",
      r"Câu c hỏi giá ⇒ <i>much</i>.",
      r"Vậy: a) much; b) many; c) much."])]),
   (r"Sắp xếp các bước công thức", r"Tìm từ nối trình tự First → Next/Then → Finally và logic nấu ăn.",
    [(r"Sắp xếp: <i>(A) Finally, add some salt and serve. (B) First, beat two eggs in a bowl. (C) Then, fry them in a hot pan.</i>", [
      r"Bước đầu có “First” ⇒ B (đánh trứng).",
      r"Tiếp theo có “Then” ⇒ C (rán trứng).",
      r"Cuối cùng có “Finally” ⇒ A.",
      r"Vậy thứ tự là B – C – A."])]),
  ]),
 ]),
CH(r"Unit 6. A Visit to a School", [
  r"Chủ đề: tham quan trường học nổi tiếng, cơ sở vật chất, hoạt động ngoại khoá (gifted students, entrance exam, facilities).",
  r"Ngữ pháp: <b>giới từ chỉ thời gian và nơi chốn: in, on, at</b>.",
  r"Phát âm: /tʃ/ và /dʒ/.",
 ], [
 U(r"Giới từ chỉ thời gian: in, on, at", [
   r"<b>in</b> + tháng, năm, mùa, thế kỉ, buổi trong ngày: <i>in May, in 1076, in summer, in the 21st century, in the morning</i>.",
   r"<b>on</b> + thứ, ngày tháng, ngày cụ thể: <i>on Monday, on 2nd September, on my birthday, on Sunday morning</i>.",
   r"<b>at</b> + giờ, thời điểm: <i>at 7 o'clock, at noon, at night, at the weekend</i> (Anh–Anh), <i>at the moment</i>.",
   r"Ví dụ: Văn Miếu được xây dựng năm 1070 ⇒ <i>The Temple of Literature was built <b>in</b> 1070.</i> Lưu ý: không dùng giới từ trước <i>this, next, last, every</i> (<i>next week</i>, không nói “on next week”).",
  ], S(360, 120, *[R(20 + i * 112, 15, 100, 90, ("s f1", "s f2", "s")[i], 8) + T(70 + i * 112, 38, a, "t b") + T(70 + i * 112, 60, b, "t sm") + T(70 + i * 112, 78, c, "t sm") + T(70 + i * 112, 96, d, "t sm") for i, (a, b, c, d) in enumerate([("in", "tháng, năm", "mùa", "buổi"), ("on", "thứ", "ngày tháng", "ngày đặc biệt"), ("at", "giờ", "at night", "at noon")])], cap="in – on – at chỉ thời gian"),
  [(r"Điền in / on / at chỉ thời gian", r"Xác định mốc: giờ ⇒ at; thứ/ngày ⇒ on; tháng/năm/mùa/buổi ⇒ in.",
    [(r"Điền: <i>Our school trip is ___ Friday. We leave ___ 7 a.m. and come back ___ the afternoon.</i>", [
      r"“Friday” là thứ ⇒ <i>on</i>.",
      r"“7 a.m.” là giờ ⇒ <i>at</i>.",
      r"“the afternoon” là buổi ⇒ <i>in</i>.",
      r"Vậy: on; at; in."])]),
  ]),
 U(r"Giới từ chỉ nơi chốn; trường học; phát âm /tʃ/ – /dʒ/", [
   r"<b>in</b> + không gian kín, thành phố, nước: <i>in the library, in Ha Noi</i>; <b>on</b> + bề mặt, đường phố, tầng: <i>on the wall, on Le Loi Street, on the second floor</i>; <b>at</b> + địa điểm cụ thể, địa chỉ có số nhà: <i>at school, at the gate, at 25 Tran Phu Street</i>.",
   r"Từ vựng: <i>gifted students</i> (học sinh năng khiếu), <i>entrance exam</i> (kì thi đầu vào), <i>facilities</i> (cơ sở vật chất), <i>outdoor activities</i>, <i>midterm test</i>, <i>well-known, historic</i>.",
   r"Âm /tʃ/ (không rung): <i>chair, teacher, lunch, picture</i>. Âm /dʒ/ (rung): <i>job, judge, gym, large, bridge</i>. Lưu ý: “ch” trong <i>chemistry, school</i> đọc là /k/, không phải /tʃ/.",
  ], S(360, 105, two("/tʃ/", "không rung", "/dʒ/", "có rung", "chair, lunch, picture", "gym, job, bridge"), cap="Cặp âm /tʃ/ – /dʒ/"),
  [(r"Điền in / on / at chỉ nơi chốn", r"Địa chỉ có số nhà ⇒ at; tên đường ⇒ on; thành phố/nước, không gian bên trong ⇒ in.",
    [(r"Điền: <i>My school is ___ Nguyen Du Street ___ Hue. The computer room is ___ the third floor.</i>", [
      r"Tên đường không có số nhà ⇒ <i>on</i> Nguyen Du Street.",
      r"Thành phố ⇒ <i>in</i> Hue.",
      r"Tầng nhà ⇒ <i>on</i> the third floor.",
      r"Vậy: on; in; on."])]),
  ]),
 ]),
CH(r"Unit 7. Traffic", [
  r"Chủ đề: phương tiện giao thông, biển báo, luật giao thông, tắc đường.",
  r"Ngữ pháp: <b>It chỉ khoảng cách</b>; <b>should / shouldn't</b>.",
  r"Phát âm: /aɪ/ và /eɪ/.",
 ], [
 U(r"Dùng It để chỉ khoảng cách", [
   r"Dùng chủ ngữ giả <b>It</b> để nói khoảng cách: <b>It is (about) + khoảng cách + from A to B.</b> Ví dụ: <i>It is about 2 kilometres from my house to school.</i>",
   r"Hỏi khoảng cách: <b>How far is it from A to B?</b> – <i>It's about 500 metres.</i>",
   r"Có thể hỏi thời gian đi: <i>How long does it take to get there? – It takes 10 minutes by bike.</i>",
   r"Lưu ý: không viết “It is 2 km far”; chỉ dùng “far” trong câu hỏi/phủ định (<i>It isn't far.</i>).",
  ], S(360, 110, R(25, 40, 70, 40, "s f1", 6), T(60, 65, "house", "t sm"), R(265, 40, 70, 40, "s f2", 6), T(300, 65, "school", "t sm"), Ar(100, 60, 260, 60, "s a"), T(180, 50, "about 2 km", "t sm a"), T(180, 100, "It is about 2 km from my house to school.", "t sm it"), cap="It chỉ khoảng cách"),
  [(r"Hỏi và trả lời về khoảng cách", r"Câu hỏi: How far is it from … to …? Trả lời: It is (about) + số + đơn vị.",
    [(r"Đặt câu hỏi cho phần in nghiêng: <i>It is <b>about 3 km</b> from Lan's house to the market.</i>", [
      r"Phần cần hỏi là khoảng cách ⇒ dùng <i>How far</i>.",
      r"Giữ cấu trúc “is it from … to …”.",
      r"Vậy: <i>How far is it from Lan's house to the market?</i>"])]),
  ]),
 U(r"Should / shouldn't; biển báo; phát âm /aɪ/ – /eɪ/", [
   r"<b>should + V</b> (nên), <b>shouldn't + V</b> (không nên) để khuyên: <i>You should wear a helmet. You shouldn't ride too fast.</i> Câu hỏi: <i>Should I cross the road here?</i>",
   r"Biển báo: hình tròn viền đỏ thường là <b>biển cấm</b> (no parking, no left turn); tam giác là <b>biển cảnh báo</b> (school ahead, traffic lights ahead); hình vuông/chữ nhật xanh là <b>biển chỉ dẫn</b> (hospital ahead, cycle lane).",
   r"Từ vựng: <i>traffic jam, traffic rules, pavement, zebra crossing, seat belt, helmet, obey, road sign, passenger</i>.",
   r"Phát âm: /aɪ/ (<i>bike, ride, drive, sign, light</i>); /eɪ/ (<i>train, plane, safe, lane, station</i>).",
  ], S(360, 120, C(60, 50, 30, "s a"), L(39, 71, 81, 29, "s a"), T(60, 55, "P", "t b"), P([(180, 20), (148, 76), (212, 76)], "s f2"), T(180, 66, "!", "t b"), R(270, 20, 60, 56, "s f1", 4), T(300, 56, "H", "t b"), T(60, 102, "biển cấm", "t sm"), T(180, 102, "cảnh báo", "t sm"), T(300, 102, "chỉ dẫn", "t sm"), cap="Ba nhóm biển báo: cấm – cảnh báo – chỉ dẫn"),
  [(r"Khuyên dùng should / shouldn't", r"Hành động đúng luật, an toàn ⇒ should; nguy hiểm, sai luật ⇒ shouldn't.",
    [(r"Điền should/shouldn't: <i>a) You ___ fasten your seat belt. b) Children ___ play on the street. c) We ___ obey traffic rules.</i>", [
      r"Thắt dây an toàn là việc nên làm ⇒ <i>should</i>.",
      r"Chơi trên đường là nguy hiểm ⇒ <i>shouldn't</i>.",
      r"Tuân thủ luật giao thông ⇒ <i>should</i>.",
      r"Vậy: a) should; b) shouldn't; c) should."])]),
  ]),
 ]),
CH(r"Unit 8. Films", [
  r"Chủ đề: các thể loại phim, nhận xét về phim (gripping, moving, shocking, boring).",
  r"Ngữ pháp: <b>although / though</b> và <b>however</b>.",
  r"Từ vựng: tính từ miêu tả cảm nhận về phim.",
 ], [
 U(r"Although / though và however", [
   r"<b>Although / Though + mệnh đề</b> (mặc dù): nối hai ý <b>trái ngược</b> trong <b>một câu</b>. Ví dụ: <i>Although the film was long, we enjoyed it.</i> Mệnh đề với although có thể đứng đầu (có dấu phẩy) hoặc giữa câu.",
   r"<b>However</b> (tuy nhiên): nối hai <b>câu</b> trái ngược; đứng đầu câu thứ hai, theo sau là dấu phẩy: <i>The film was long. However, we enjoyed it.</i>",
   r"Lỗi hay gặp: không dùng “but” cùng lúc với “although” (<i>Although it was late, but we went out</i> là sai – bỏ “but”). Sau although là <b>mệnh đề</b> (S + V), không phải danh từ.",
  ], S(360, 115, R(15, 15, 330, 38, "s f1", 8), T(180, 39, "Although + S + V, S + V.", "t b"), R(15, 65, 330, 38, "s f2", 8), T(180, 89, "S + V. However, S + V.", "t b"), cap="Hai cách nối ý trái ngược"),
  [(r"Nối câu dùng although / however", r"Xác định hai ý trái ngược; although ghép thành một câu, however giữ hai câu và thêm dấu phẩy.",
    [(r"Nối hai câu: <i>The film was scary. My little brother watched it till the end.</i> (dùng although và however)", [
      r"Hai ý trái ngược: phim đáng sợ – em vẫn xem đến hết.",
      r"Với although: <i>Although the film was scary, my little brother watched it till the end.</i>",
      r"Với however: <i>The film was scary. However, my little brother watched it till the end.</i>",
      r"Vậy có hai câu đúng như trên."])]),
  ]),
 U(r"Thể loại phim và tính từ nhận xét", [
   r"Thể loại: <i>comedy</i> (hài), <i>horror film</i> (kinh dị), <i>science fiction</i> (khoa học viễn tưởng), <i>documentary</i> (tài liệu), <i>animation</i> (hoạt hình), <i>action film</i>, <i>romance</i>.",
   r"Tính từ nhận xét: <i>gripping</i> (hấp dẫn, lôi cuốn), <i>moving</i> (cảm động), <i>shocking</i> (gây sốc), <i>frightening/scary</i> (đáng sợ), <i>hilarious/funny</i> (buồn cười), <i>boring</i> (chán), <i>confusing</i> (khó hiểu).",
   r"Phân biệt <b>-ing</b> (tính chất của sự vật gây ra cảm xúc) và <b>-ed</b> (cảm xúc của người): <i>The film is boring. → I am bored.</i>",
   r"Hỏi – đáp về phim: <i>What kind of film is it? – It's a comedy. Who stars in it? What's it about? What do the critics say about it?</i>",
  ], S(360, 105, two("-ing", "tính chất sự vật", "-ed", "cảm xúc của người", "The film is boring.", "I am bored."), cap="Tính từ đuôi -ing và -ed"),
  [(r"Chọn tính từ -ing hay -ed", r"Chủ ngữ là sự vật gây cảm xúc ⇒ -ing; chủ ngữ là người cảm nhận ⇒ -ed.",
    [(r"Chọn: <i>a) The documentary was very (interesting/interested). b) We were (frightening/frightened) by the horror film.</i>", [
      r"Câu a: chủ ngữ “The documentary” là sự vật ⇒ <i>interesting</i>.",
      r"Câu b: chủ ngữ “We” là người cảm thấy sợ ⇒ <i>frightened</i>.",
      r"Vậy: a) interesting; b) frightened."])]),
  ]),
 ]),
CH(r"Unit 9. Festivals around the World", [
  r"Chủ đề: lễ hội trên thế giới (Diwali, Easter, Thanksgiving, Christmas, La Tomatina, Cannes Film Festival).",
  r"Ngữ pháp: <b>câu hỏi Yes/No</b> (ôn tập với nhiều thì).",
  r"Phát âm: trọng âm từ hai âm tiết.",
 ], [
 U(r"Câu hỏi Yes/No (ôn tập)", [
   r"Câu hỏi Yes/No bắt đầu bằng <b>trợ động từ / động từ to be / động từ khuyết thiếu</b> đặt trước chủ ngữ; câu trả lời ngắn dùng lại trợ động từ đó.",
   r"Theo thì: <i>Is Diwali a festival of lights?</i> (be); <i>Do people eat turkey at Thanksgiving?</i> (hiện tại đơn); <i>Did you go to the festival last year?</i> (quá khứ đơn); <i>Will they hold the festival in May?</i>; <i>Can we watch the parade?</i>",
   r"Trả lời ngắn: <i>Yes, it is. / No, they don't. / Yes, I did. / No, they won't.</i> Chủ ngữ trong câu trả lời đổi thành đại từ.",
  ], S(360, 120, table(15, 10, [["Trợ động từ", "Câu hỏi", "Trả lời ngắn"], ["Is / Are", "Is it fun?", "Yes, it is."], ["Do / Does", "Do they dance?", "No, they don't."], ["Did", "Did you go?", "Yes, I did."]], [90, 120, 120], rh=25), cap="Câu hỏi Yes/No và trả lời ngắn"),
  [(r"Đặt câu hỏi Yes/No", r"Xác định thì/động từ chính → chọn trợ động từ phù hợp → đưa lên trước chủ ngữ, động từ chính về nguyên thể.",
    [(r"Đặt câu hỏi Yes/No: <i>a) People celebrate Easter in spring. b) They went to the Tomato Festival in Spain.</i>", [
      r"Câu a: hiện tại đơn, chủ ngữ số nhiều ⇒ <i>Do people celebrate Easter in spring?</i>",
      r"Câu b: quá khứ đơn (went) ⇒ trợ động từ Did, went → go.",
      r"Vậy: a) <i>Do people celebrate Easter in spring?</i> b) <i>Did they go to the Tomato Festival in Spain?</i>"])]),
  ]),
 U(r"Lễ hội; trọng âm từ hai âm tiết", [
   r"Từ vựng: <i>festival, celebrate, parade, costume, firework, decorate, lantern, feast, candy</i>. Ví dụ: <i>Diwali is a festival of lights in India. People eat turkey at Thanksgiving.</i>",
   r"Hỏi về lễ hội bằng câu hỏi Wh-: <i>When is it held? Where is it? What do people do? Why do they celebrate it?</i>",
   r"Trọng âm từ hai âm tiết: phần lớn <b>danh từ, tính từ</b> nhấn âm tiết thứ nhất (<i>'candy, 'costume, 'lantern, 'happy</i>); phần lớn <b>động từ</b> nhấn âm tiết thứ hai (<i>de'cide, en'joy, pre'pare, at'tend</i>).",
   r"Ngoại lệ hay gặp: danh từ <i>pa'rade, ho'tel</i> nhấn âm 2. Vì vậy cần tra từ điển khi chưa chắc.",
  ], S(360, 105, two("Danh từ / tính từ", "thường nhấn âm 1", "Động từ", "thường nhấn âm 2", "'lantern, 'happy", "en'joy, pre'pare"), cap="Trọng âm từ hai âm tiết"),
  [(r"Chọn từ có trọng âm khác", r"Xác định từ loại và áp dụng quy tắc; nhớ ngoại lệ (parade, hotel).",
    [(r"Chọn từ khác: <i>A. lantern B. costume C. enjoy D. candy</i>", [
      r"lantern, costume, candy là danh từ hai âm tiết ⇒ nhấn âm 1.",
      r"enjoy là động từ ⇒ nhấn âm 2.",
      r"Vậy đáp án là C. enjoy."])]),
  ]),
 ]),
CH(r"Unit 10. Energy Sources", [
  r"Chủ đề: nguồn năng lượng tái tạo và không tái tạo, cách tiết kiệm năng lượng.",
  r"Ngữ pháp: <b>thì hiện tại tiếp diễn</b> (ôn tập).",
  r"Phát âm: trọng âm từ ba âm tiết.",
 ], [
 U(r"Nguồn năng lượng tái tạo và không tái tạo", [
   r"<b>Renewable</b> (tái tạo – không cạn kiệt): <i>solar energy</i> (mặt trời), <i>wind energy</i> (gió), <i>hydro energy</i> (nước). Ưu điểm: sạch, dồi dào; nhược điểm: phụ thuộc thời tiết, chi phí lắp đặt cao.",
   r"<b>Non-renewable</b> (không tái tạo – sẽ cạn kiệt): <i>coal</i> (than đá), <i>oil</i> (dầu), <i>natural gas</i> (khí tự nhiên), <i>nuclear energy</i> (hạt nhân). Nhiên liệu hoá thạch gây <i>pollution</i>.",
   r"Tiết kiệm năng lượng: <i>turn off the lights, use energy-saving bulbs, take shorter showers, walk or cycle instead of using a motorbike</i>.",
   r"Trọng âm từ ba âm tiết: nhiều từ nhấn âm 1 (<i>'energy, 'plentiful, 'dangerous</i>); từ tận cùng <b>-tion, -sive, -tive</b> nhấn âm tiết ngay trước đuôi (<i>pol'lution, ex'pensive, ef'fective</i>).",
  ], S(360, 125, tree("Energy sources", [("Renewable", "solar, wind, hydro"), ("Non-renewable", "coal, oil, gas")], y0=10, w=150), cap="Phân loại nguồn năng lượng"),
  [(r"Phân loại nguồn năng lượng", r"Hỏi: nguồn đó có tự tái tạo trong thời gian ngắn không? Có ⇒ renewable; không ⇒ non-renewable.",
    [(r"Xếp loại: <i>wind, coal, solar, natural gas</i>.", [
      r"Gió và Mặt Trời không cạn kiệt ⇒ renewable.",
      r"Than đá, khí tự nhiên là nhiên liệu hoá thạch, sẽ cạn ⇒ non-renewable.",
      r"Vậy renewable: wind, solar; non-renewable: coal, natural gas."])]),
  ]),
 U(r"Thì hiện tại tiếp diễn (ôn tập)", [
   r"Dùng cho hành động <b>đang xảy ra</b> lúc nói hoặc quanh thời điểm hiện tại (<i>now, at the moment, at present, these days, Look!</i>) và <b>kế hoạch</b> đã sắp xếp cho tương lai gần.",
   r"Cấu trúc: <b>S + am/is/are + V-ing</b>; phủ định <b>am/is/are not + V-ing</b>; nghi vấn <b>Am/Is/Are + S + V-ing?</b> Ví dụ: <i>We are using solar energy at present.</i>",
   r"Động từ chỉ trạng thái (<i>like, know, want, need, believe</i>) thường <b>không</b> dùng tiếp diễn: <i>I need more energy</i> (không nói “I am needing”).",
  ], S(360, 110, timeline([("before", ""), ("NOW", "đang xảy ra"), ("after", "")], 1), cap="Hiện tại tiếp diễn: hành động đang diễn ra"),
  [(r"Hiện tại đơn hay hiện tại tiếp diễn", r"Dấu hiệu now/at the moment/Look! ⇒ tiếp diễn; thói quen, sự thật (every day, always) ⇒ hiện tại đơn.",
    [(r"Chia động từ: <i>a) Look! The workers (install) solar panels. b) The sun (give) us light and heat.</i>", [
      r"Câu a có “Look!” ⇒ đang xảy ra ⇒ <i>are installing</i>.",
      r"Câu b là sự thật hiển nhiên ⇒ hiện tại đơn, chủ ngữ số ít ⇒ <i>gives</i>.",
      r"Vậy: a) are installing; b) gives."])]),
  ]),
 ]),
CH(r"Unit 11. Travelling in the Future", [
  r"Chủ đề: phương tiện giao thông tương lai (flying car, hyperloop, solar-powered ship, driverless car).",
  r"Ngữ pháp: <b>thì tương lai đơn</b>; <b>đại từ sở hữu</b>.",
  r"Phát âm: ngữ điệu lên – xuống trong câu hỏi.",
 ], [
 U(r"Thì tương lai đơn (Future simple)", [
   r"Dùng để <b>dự đoán</b> về tương lai, quyết định tức thời, lời hứa: <i>People will travel by flying cars in 2050.</i> Dấu hiệu: <i>tomorrow, next year, in the future, in 2050, I think, perhaps</i>.",
   r"Cấu trúc: <b>S + will + V</b>; phủ định <b>will not (won't) + V</b>; nghi vấn <b>Will + S + V?</b> – <i>Yes, they will. / No, they won't.</i>",
   r"Phương tiện tương lai: <i>driverless car</i> (xe tự lái), <i>hyperloop</i>, <i>solar-powered ship</i>, <i>bamboo-copter</i>, <i>teleporter</i>; tính từ: <i>eco-friendly, fast, safe, convenient</i>.",
   r"Ngữ điệu: câu hỏi Yes/No thường <b>lên giọng</b> ở cuối (<i>Will it be safe? ↗</i>); câu hỏi Wh- thường <b>xuống giọng</b> (<i>What will we use? ↘</i>).",
  ], S(360, 110, timeline([("now", ""), ("tomorrow", ""), ("in 2050", "will + V")], 2), cap="Tương lai đơn: dự đoán tương lai"),
  [(r"Viết câu dự đoán với will", r"S + will/won't + V nguyên thể; câu hỏi đảo Will lên trước chủ ngữ.",
    [(r"Viết câu: <i>a) people / travel / by hyperloop / in the future. b) driverless cars / not / cause / accidents? (câu hỏi)</i>", [
      r"Câu a: <i>People will travel by hyperloop in the future.</i>",
      r"Câu b là câu hỏi ⇒ đảo Will lên trước: <i>Will driverless cars cause accidents?</i>",
      r"Vậy: a) People will travel by hyperloop in the future. b) Will driverless cars cause accidents?"])]),
  ]),
 U(r"Đại từ sở hữu (Possessive pronouns)", [
   r"Đại từ sở hữu thay cho <b>tính từ sở hữu + danh từ</b> để tránh lặp: <i>This is my bike. That one is yours (= your bike).</i>",
   r"Bảng: my → <b>mine</b>; your → <b>yours</b>; his → <b>his</b>; her → <b>hers</b>; our → <b>ours</b>; their → <b>theirs</b>. (its hầu như không dùng làm đại từ sở hữu.)",
   r"Phân biệt: tính từ sở hữu <b>luôn đi kèm danh từ</b> (<i>her car</i>); đại từ sở hữu <b>đứng một mình</b> (<i>The car is hers.</i>). Không viết “her's”, “your's”.",
  ], S(380, 85, table(10, 10, [["my", "your", "his", "her", "our", "their"], ["mine", "yours", "his", "hers", "ours", "theirs"]], [60, 60, 60, 60, 60, 60], rh=28), cap="Tính từ sở hữu → đại từ sở hữu"),
  [(r"Chọn tính từ sở hữu hay đại từ sở hữu", r"Có danh từ theo sau ⇒ tính từ sở hữu; không có danh từ theo sau ⇒ đại từ sở hữu.",
    [(r"Chọn: <i>a) Is this flying car (your/yours)? b) No, it isn't (my/mine). (Our/Ours) car is red.</i>", [
      r"Câu a: sau chỗ trống không có danh từ ⇒ <i>yours</i>.",
      r"Câu b: “it isn't ___” không có danh từ ⇒ <i>mine</i>; “___ car” có danh từ ⇒ <i>Our</i>.",
      r"Vậy: a) yours; b) mine, Our."])]),
  ]),
 ]),
CH(r"Unit 12. English-speaking Countries", [
  r"Chủ đề: các nước nói tiếng Anh (the UK, the USA, Canada, Australia, New Zealand), thủ đô, quốc tịch, danh lam.",
  r"Ngữ pháp: <b>mạo từ a, an, the</b> (với danh từ chung và tên riêng).",
  r"Phát âm: trọng âm của từ tận cùng -ese và -ee.",
 ], [
 U(r"Mạo từ a, an, the", [
   r"<b>a/an</b> + danh từ đếm được số ít, nhắc lần đầu, chưa xác định (a theo <b>âm</b> phụ âm, an theo <b>âm</b> nguyên âm): <i>a country, an island, an hour, a university</i>.",
   r"<b>the</b> + danh từ đã xác định, duy nhất, nhắc lại lần thứ hai: <i>the capital of Canada, the sun</i>.",
   r"Với tên riêng: dùng <b>the</b> cho tên nước có <i>States, Kingdom, Republic</i> hoặc số nhiều (<i>the USA, the UK, the Philippines</i>), sông, biển, đại dương, dãy núi (<i>the Thames, the Pacific Ocean</i>); <b>không</b> dùng the với hầu hết tên nước, thành phố, châu lục (<i>Canada, Australia, London</i>).",
  ], S(360, 105, two("có the", "the USA, the UK", "không the", "Canada, Australia", "the Thames, the Pacific", "London, Asia"), cap="Mạo từ với tên riêng"),
  [(r"Điền a / an / the hoặc để trống", r"Xét danh từ: số ít chưa xác định ⇒ a/an; xác định/duy nhất/tên riêng đặc biệt ⇒ the; tên nước, thành phố thông thường ⇒ không mạo từ.",
    [(r"Điền: <i>Sydney is ___ big city in ___ Australia. ___ Thames flows through London.</i>", [
      r"“big city” số ít, chưa xác định, “big” bắt đầu bằng phụ âm ⇒ <i>a</i>.",
      r"Australia là tên nước thông thường ⇒ không dùng mạo từ (Ø).",
      r"Tên sông ⇒ <i>The</i> Thames.",
      r"Vậy: a; Ø; The."])]),
  ]),
 U(r"Quốc gia nói tiếng Anh; trọng âm -ese, -ee", [
   r"Quốc gia – quốc tịch – thủ đô: <i>the UK – British – London; the USA – American – Washington, D.C.; Canada – Canadian – Ottawa; Australia – Australian – Canberra; New Zealand – New Zealander – Wellington</i>.",
   r"Danh lam: <i>Big Ben</i> (London), <i>the Statue of Liberty</i> (New York), <i>the Sydney Opera House</i>, <i>Niagara Falls</i> (Canada – Mỹ). Từ vựng: <i>native speaker, official language, symbol, landmark, kangaroo, castle</i>.",
   r"Trọng âm: từ tận cùng <b>-ese</b> và <b>-ee</b> thường nhấn vào <b>chính âm tiết đó</b>: <i>Vietna'mese, Japa'nese, Chi'nese, refu'gee, employ'ee, guaran'tee</i>. Ngoại lệ: <i>'coffee, com'mittee</i>.",
  ], S(400, 160, table(10, 8, [["Country", "Nationality", "Capital"], ["the UK", "British", "London"], ["the USA", "American", "Washington, D.C."], ["Canada", "Canadian", "Ottawa"], ["Australia", "Australian", "Canberra"], ["New Zealand", "New Zealander", "Wellington"]], [110, 120, 150], rh=24), cap="Một số nước nói tiếng Anh"),
  [(r"Chọn từ có trọng âm khác", r"Từ tận cùng -ese, -ee nhấn ở âm tiết cuối; so sánh với các từ khác.",
    [(r"Chọn từ khác: <i>A. Chinese B. Japanese C. Canada D. refugee</i>", [
      r"Chinese, Japanese, refugee tận cùng -ese/-ee ⇒ nhấn âm tiết cuối.",
      r"Canada /'kænədə/ nhấn âm tiết đầu.",
      r"Vậy đáp án là C. Canada."])]),
   (r"Hỏi – đáp về quốc gia", r"Dùng What's the capital of …? What language do they speak in …? Where is …?",
    [(r"Trả lời: <i>What's the capital of Australia? What language do people in New Zealand speak?</i>", [
      r"Thủ đô của Australia là Canberra (không phải Sydney).",
      r"Ngôn ngữ chính ở New Zealand là tiếng Anh (bên cạnh tiếng Maori).",
      r"Vậy: <i>It's Canberra. They speak English (and Maori).</i>"])]),
  ]),
 ]),
]

G = {"7": G7}
