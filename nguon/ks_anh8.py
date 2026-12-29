# Sổ tay Tiếng Anh 8 (Global Success – Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
from ks_van6 import boxes
SUBJ = "Tiếng Anh"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def two(a, a2, b, b2):
    return R(20, 25, 150, 60, "s f1", 8) + T(95, 48, a, "t b") + T(95, 68, a2, "t sm") + R(190, 25, 150, 60, "s f2", 8) + T(265, 48, b, "t b") + T(265, 68, b2, "t sm")

def timeline(labels, mark):
    """trục thời gian 3 mốc; mark là chỉ số được tô"""
    out = Ar(20, 60, 345, 60, "s")
    for i, (t, sub) in enumerate(labels):
        x = 60 + i * 120
        out += C(x, 60, 7, "s f1" if i == mark else "s") + T(x, 40, t, "t b" if i == mark else "t sm") + T(x, 88, sub, "t sm")
    return out

G8 = [
CH(r"Unit 1. Leisure Time", [
  r"Chủ đề: hoạt động giải trí lúc rảnh rỗi (hobbies, DIY, hanging out, surfing the net…).",
  r"Ngữ pháp: <b>động từ chỉ sự yêu thích + V-ing / to V</b>.",
  r"Phát âm: /ʊ/ và /uː/.",
 ], [
 U(r"Động từ chỉ sự yêu thích + V-ing / to V", [
   r"Các động từ diễn tả thích – ghét: <b>love, like, enjoy, adore, fancy, prefer, don't mind, hate, detest</b>. Sau chúng là một hành động ở dạng <b>V-ing</b> hoặc <b>to V</b>.",
   r"Chỉ đi với <b>V-ing</b>: <b>enjoy, adore, fancy, detest, don't mind</b>. Ví dụ: <i>She enjoys doing puzzles. I don't mind helping you.</i>",
   r"Đi được với cả <b>V-ing</b> và <b>to V</b> (nghĩa gần như không đổi): <b>like, love, hate, prefer</b>. Ví dụ: <i>He likes playing / to play chess.</i>",
   r"Lưu ý: <b>would like / would love + to V</b> (muốn): <i>I'd like to join the art club.</i> – không dùng V-ing sau <i>would like</i>.",
  ], S(380, 140, table(15, 15, [["Chỉ + V-ing", "+ V-ing / to V"], ["enjoy, adore, fancy", "like, love"], ["detest, don't mind", "hate, prefer"], ["(would like + to V)", "He likes to read."]], [175, 175], rh=27), cap="Động từ chỉ sự yêu thích và dạng động từ theo sau"),
  [(r"Chọn dạng đúng của động từ", r"Nhìn động từ đứng trước: enjoy/adore/fancy/detest/don't mind ⇒ V-ing; like/love/hate/prefer ⇒ V-ing hoặc to V; would like ⇒ to V.",
    [(r"Chia động từ trong ngoặc: <i>a) My sister fancies (make) crafts. b) Do you mind (lend) me your bike? c) I'd like (go) camping this weekend.</i>", [
      r"Câu a: sau <i>fancy</i> chỉ dùng V-ing ⇒ <i>making</i>.",
      r"Câu b: sau <i>mind</i> dùng V-ing ⇒ <i>lending</i>.",
      r"Câu c: <i>would like</i> + to V ⇒ <i>to go</i>.",
      r"Vậy: a) making; b) lending; c) to go."])]),
   (r"Viết câu về sở thích", r"Chủ ngữ + động từ yêu thích (chia theo chủ ngữ) + V-ing / to V + phần còn lại.",
    [(r"Viết câu từ gợi ý: <i>Nam / adore / play / board games / with friends.</i>", [
      r"Chủ ngữ “Nam” ngôi thứ ba số ít, thì hiện tại đơn ⇒ <i>adores</i>.",
      r"Sau <i>adore</i> dùng V-ing ⇒ <i>playing</i>.",
      r"Vậy: <i>Nam adores playing board games with friends.</i>"])]),
  ]),
 U(r"Từ vựng giải trí và phát âm /ʊ/ – /uː/", [
   r"Cụm từ thường gặp: <b>do DIY</b> (tự làm đồ), <b>do puzzles</b>, <b>hang out with friends</b> (đi chơi), <b>surf the net</b>, <b>make crafts</b>, <b>cook</b>, <b>knit</b>, <b>go cycling</b>, <b>message friends</b>.",
   r"Âm <b>/ʊ/</b> là nguyên âm ngắn, môi tròn nhẹ: <i>good, book, look, cook, put, full</i>.",
   r"Âm <b>/uː/</b> là nguyên âm dài, môi tròn và chu ra: <i>food, school, choose, too, blue, true</i>.",
   r"Lưu ý: cùng chữ “oo” nhưng có thể đọc khác nhau: <i>book</i> /bʊk/ nhưng <i>food</i> /fuːd/; cần học thuộc từng từ.",
  ], S(360, 120, R(20, 20, 150, 80, "s f1", 8), T(95, 45, "/ʊ/  ngắn", "t b"), T(95, 68, "good, book", "t sm"), T(95, 86, "cook, put", "t sm"), R(190, 20, 150, 80, "s f2", 8), T(265, 45, "/uː/  dài", "t b"), T(265, 68, "food, school", "t sm"), T(265, 86, "choose, blue", "t sm"), cap="Phân biệt hai âm /ʊ/ và /uː/"),
  [(r"Tìm từ có phần gạch chân phát âm khác", r"Đọc to từng từ, xác định nguyên âm là /ʊ/ (ngắn) hay /uː/ (dài); chọn từ khác ba từ còn lại.",
    [(r"Chọn từ có “oo” phát âm khác: <i>A. cook B. look C. school D. good</i>", [
      r"cook /kʊk/, look /lʊk/, good /ɡʊd/ đều có âm /ʊ/.",
      r"school /skuːl/ có âm dài /uː/.",
      r"Vậy đáp án là C. <i>school</i>."])]),
  ]),
 ]),
CH(r"Unit 2. Life in the Countryside", [
  r"Chủ đề: cuộc sống ở nông thôn – công việc đồng áng, cảnh vật, so sánh với thành phố.",
  r"Ngữ pháp: <b>so sánh hơn của trạng từ</b>.",
  r"Từ vựng: harvest, herd, load, paddy field, cattle, orchard, peaceful, vast…",
 ], [
 U(r"So sánh hơn của trạng từ (Comparative adverbs)", [
   r"Trạng từ ngắn (cùng dạng với tính từ: fast, hard, late, early, high, near): thêm <b>-er + than</b>. Ví dụ: <i>Farmers get up earlier than city people.</i>",
   r"Trạng từ tận cùng <b>-ly</b> (carefully, slowly, easily): dùng <b>more + adv + than</b>. Ví dụ: <i>People in the countryside live more peacefully than people in the city.</i> (riêng <i>early</i> không phải trạng từ đuôi -ly ⇒ <i>earlier</i>).",
   r"Bất quy tắc: <b>well → better</b>, <b>badly → worse</b>, <b>far → farther / further</b>, <b>little → less</b>, <b>much → more</b>.",
   r"Phân biệt: so sánh <b>tính từ</b> bổ nghĩa cho danh từ (<i>a faster car</i>), so sánh <b>trạng từ</b> bổ nghĩa cho động từ (<i>He drives faster.</i>).",
  ], S(380, 140, table(15, 15, [["Loại trạng từ", "Cách so sánh hơn", "Ví dụ"], ["ngắn", "adv-er + than", "harder, earlier"], ["đuôi -ly", "more + adv + than", "more slowly"], ["bất quy tắc", "dạng riêng", "better, worse"]], [100, 130, 120], rh=27), cap="Cách thành lập so sánh hơn của trạng từ"),
  [(r"Viết dạng so sánh hơn của trạng từ", r"Xác định trạng từ ngắn hay đuôi -ly hay bất quy tắc; luôn có “than” khi so sánh hai đối tượng.",
    [(r"Hoàn thành câu: <i>a) My grandfather works (hard) than my father. b) Children in the village play (happily) than before. c) Lan sings (well) than her sister.</i>", [
      r"Câu a: <i>hard</i> là trạng từ ngắn ⇒ <i>harder</i>.",
      r"Câu b: <i>happily</i> đuôi -ly ⇒ <i>more happily</i>.",
      r"Câu c: <i>well</i> bất quy tắc ⇒ <i>better</i>.",
      r"Vậy: a) harder; b) more happily; c) better."])]),
   (r"Chọn tính từ hay trạng từ khi so sánh", r"Sau động từ thường cần trạng từ; sau to be / trước danh từ cần tính từ.",
    [(r"Chọn đáp án: <i>Life in the city moves (faster / more fast) and people walk (more quick / more quickly).</i>", [
      r"“fast” vừa là tính từ vừa là trạng từ ngắn ⇒ so sánh hơn là <i>faster</i>.",
      r"Bổ nghĩa cho động từ “walk” cần trạng từ <i>quickly</i> (đuôi -ly) ⇒ <i>more quickly</i>.",
      r"Vậy: faster; more quickly."])]),
  ]),
 U(r"Từ vựng cuộc sống nông thôn", [
   r"Công việc: <b>harvest</b> (thu hoạch), <b>herd</b> the cattle (chăn gia súc), <b>load</b> the rice (chất lúa lên xe), <b>dry</b> the rice, <b>pick</b> fruit, <b>feed</b> the pigs, <b>ride a horse</b>.",
   r"Cảnh vật: <b>paddy field</b> (ruộng lúa), <b>orchard</b> (vườn cây ăn quả), <b>cattle</b> (gia súc), <b>buffalo</b>, <b>hay</b> (cỏ khô), <b>vast</b> (rộng lớn).",
   r"Tính từ mô tả: nông thôn <b>peaceful, quiet, friendly, slow</b>; thành phố <b>busy, noisy, crowded, convenient, exciting</b>.",
   r"Cụm từ cố định: <i>a slow pace of life</i> (nhịp sống chậm), <i>fresh air</i>, <i>be close to nature</i>.",
  ], S(380, 130, table(20, 15, [["Countryside", "City"], ["peaceful, quiet", "busy, noisy"], ["fresh air, vast fields", "crowded streets"], ["slow pace of life", "convenient, exciting"]], [170, 170], rh=26), cap="So sánh nông thôn và thành phố"),
  [(r"Ghép động từ với danh từ phù hợp", r"Nhớ các cụm động từ – danh từ (collocation) chỉ công việc nhà nông.",
    [(r"Điền từ: <i>herd / harvest / load</i>: <i>a) Farmers ___ the rice in autumn. b) The boys ___ the buffaloes to the field. c) They ___ the rice onto the cart.</i>", [
      r"Câu a nói về thu hoạch lúa ⇒ <i>harvest</i>.",
      r"Câu b nói về chăn, lùa trâu ⇒ <i>herd</i>.",
      r"Câu c nói về chất lúa lên xe ⇒ <i>load</i>.",
      r"Vậy: a) harvest; b) herd; c) load."])]),
  ]),
 ]),
CH(r"Unit 3. Teenagers", [
  r"Chủ đề: đời sống tuổi teen – câu lạc bộ, mạng xã hội, áp lực học tập, bắt nạt.",
  r"Ngữ pháp: <b>câu đơn</b> (simple sentences) và <b>câu ghép</b> (compound sentences).",
  r"Từ vựng: pressure, stressed, bully, forum, check notifications, log on, browse…",
 ], [
 U(r"Câu đơn (Simple sentences)", [
   r"Câu đơn có <b>một mệnh đề độc lập</b>: một chủ ngữ và một động từ chính, diễn đạt một ý trọn vẹn. Ví dụ: <i>Teenagers use social media every day.</i>",
   r"Câu đơn có thể có <b>chủ ngữ ghép</b> (<i>Mai and Lan join the art club.</i>) hoặc <b>động từ ghép</b> (<i>He logs on and checks his messages.</i>) – vẫn chỉ là một mệnh đề.",
   r"Câu đơn có thể dài nhờ các cụm trạng ngữ: <i>After school, my friends and I often play football in the park.</i> – vẫn là câu đơn.",
  ], S(360, 110, boxes([("Subject", "Mai and Lan"), ("Verb", "join"), ("Object", "the art club")], y=25), cap="Câu đơn: một chủ ngữ (có thể ghép) + một động từ"),
  [(r"Nhận biết câu đơn", r"Đếm số mệnh đề (cặp chủ ngữ – động từ chia thì). Chỉ có một mệnh đề ⇒ câu đơn, dù chủ ngữ hay động từ là ghép.",
    [(r"Câu nào là câu đơn? <i>A. Tom and Jim play chess after school. B. I was tired, so I went to bed.</i>", [
      r"Câu A: chủ ngữ ghép “Tom and Jim” và một động từ “play” ⇒ một mệnh đề.",
      r"Câu B: có hai mệnh đề “I was tired” và “I went to bed” nối bằng <i>so</i> ⇒ câu ghép.",
      r"Vậy câu đơn là câu A."])]),
  ]),
 U(r"Câu ghép (Compound sentences)", [
   r"Câu ghép gồm <b>hai (hoặc nhiều) mệnh đề độc lập</b>, mỗi mệnh đề có thể đứng một mình thành câu.",
   r"Cách nối 1: dấu phẩy + <b>liên từ kết hợp</b> (FANBOYS: <b>for, and, nor, but, or, yet, so</b>): <i>I like music, but my brother likes sport.</i>",
   r"Cách nối 2: dấu chấm phẩy + <b>trạng từ liên kết</b> + dấu phẩy: <b>; however,</b> (tuy nhiên) <b>; therefore,</b> (vì vậy) <b>; otherwise,</b> (nếu không thì): <i>She studied hard; therefore, she passed the exam.</i>",
   r"Ý nghĩa: <i>and</i> – thêm ý; <i>but / however</i> – đối lập; <i>so / therefore</i> – kết quả; <i>or / otherwise</i> – lựa chọn, nếu không thì.",
  ], S(400, 130, R(10, 40, 120, 46, "s f1", 8), T(70, 60, "Mệnh đề 1", "t b"), T(70, 77, "I was tired", "t sm"), R(150, 22, 100, 34, "s", 8), T(200, 44, ", and / but / so", "t sm a"), R(150, 70, 100, 34, "s", 8), T(200, 92, "; however,", "t sm a"), R(270, 40, 120, 46, "s f2", 8), T(330, 60, "Mệnh đề 2", "t b"), T(330, 77, "I went to bed", "t sm"), L(130, 63, 150, 39, "s g"), L(130, 63, 150, 87, "s g"), L(250, 39, 270, 63, "s g"), L(250, 87, 270, 63, "s g"), cap="Hai cách nối hai mệnh đề độc lập thành câu ghép"),
  [(r"Nối hai câu đơn thành câu ghép", r"Xét quan hệ ý nghĩa: thêm ý ⇒ and; đối lập ⇒ but/however; kết quả ⇒ so/therefore; điều kiện ngược ⇒ or/otherwise. Chú ý dấu câu.",
    [(r"Nối câu: <i>a) Minh is good at maths. He isn't good at English. (but) b) You should take a break. You will feel stressed. (otherwise)</i>", [
      r"Câu a: hai ý đối lập, dùng dấu phẩy + but: <i>Minh is good at maths, but he isn't good at English.</i>",
      r"Câu b: “nếu không thì” dùng chấm phẩy + otherwise + phẩy: <i>You should take a break; otherwise, you will feel stressed.</i>",
      r"Vậy: a) <i>Minh is good at maths, but he isn't good at English.</i> b) <i>You should take a break; otherwise, you will feel stressed.</i>"])]),
   (r"Chọn từ nối phù hợp", r"Đọc hai vế, xác định quan hệ nguyên nhân – kết quả, đối lập hay lựa chọn.",
    [(r"Chọn: <i>It rained heavily; (however / therefore), we stayed at home.</i>", [
      r"Vế 1 (mưa to) là nguyên nhân, vế 2 (ở nhà) là kết quả.",
      r"Quan hệ kết quả ⇒ dùng <i>therefore</i>.",
      r"Vậy đáp án: <i>therefore</i>."])]),
  ]),
 ]),
CH(r"Unit 4. Ethnic Groups of Viet Nam", [
  r"Chủ đề: 54 dân tộc Việt Nam – nhà sàn, nhà rông, lễ hội, trang phục, chợ phiên.",
  r"Ngữ pháp: <b>câu hỏi Yes/No và câu hỏi Wh-</b>; <b>danh từ đếm được và không đếm được</b>.",
  r"Phát âm: /k/ và /ɡ/.",
 ], [
 U(r"Câu hỏi Yes/No và câu hỏi Wh-", [
   r"<b>Câu hỏi Yes/No</b>: đảo trợ động từ / to be / động từ khuyết thiếu lên trước chủ ngữ: <i>Do the Tay live in the north? – Yes, they do.</i> <i>Is the stilt house made of wood? – Yes, it is.</i>",
   r"<b>Câu hỏi Wh-</b>: <b>Wh-word + trợ động từ + S + V?</b> với <i>What, Where, When, Who, Why, How, Which, How many, How much</i>: <i>Where do the Ede live? – In the Central Highlands.</i>",
   r"Khi từ để hỏi làm <b>chủ ngữ</b> (Who, What) thì không mượn trợ động từ: <i>Who lives in a communal house?</i>",
   r"Câu hỏi Yes/No trả lời bằng Yes/No; câu hỏi Wh- cần thông tin cụ thể.",
  ], S(400, 120, R(15, 20, 180, 80, "s f1", 8), T(105, 42, "Yes/No question", "t b"), T(105, 64, "Do/Does/Is/Can + S…?", "t sm"), T(105, 84, "Yes, they do.", "t sm"), R(205, 20, 180, 80, "s f2", 8), T(295, 42, "Wh- question", "t b"), T(295, 64, "Where + do + S + V…?", "t sm"), T(295, 84, "In the mountains.", "t sm"), cap="Hai loại câu hỏi và cách trả lời"),
  [(r"Đặt câu hỏi cho phần được gạch chân", r"Xác định thông tin được hỏi (nơi chốn ⇒ Where, thời gian ⇒ When, số lượng ⇒ How many…), giữ thì của câu gốc, mượn trợ động từ phù hợp.",
    [(r"Đặt câu hỏi cho phần in đậm: <i>The Hmong live <b>in the mountainous areas</b>.</i>", [
      r"Phần in đậm chỉ nơi chốn ⇒ dùng <i>Where</i>.",
      r"Câu ở hiện tại đơn, chủ ngữ số nhiều “The Hmong” ⇒ mượn <i>do</i>, động từ về nguyên thể <i>live</i>.",
      r"Vậy: <i>Where do the Hmong live?</i>"])]),
  ]),
 U(r"Danh từ đếm được và không đếm được", [
   r"<b>Danh từ đếm được</b> có số ít và số nhiều: <i>a house – two houses, a festival – festivals</i>. Số ít cần a/an.",
   r"<b>Danh từ không đếm được</b> không có số nhiều, không dùng a/an, động từ chia số ít: <i>rice, water, information, furniture, music</i>. Đếm bằng đơn vị: <i>a bowl of rice, a piece of information</i>.",
   r"Từ chỉ lượng: <b>many, a few, few</b> + danh từ đếm được số nhiều; <b>much, a little, little</b> + danh từ không đếm được; <b>some, any, a lot of / lots of</b> dùng cho cả hai.",
   r"Hỏi số lượng: <i>How many villages…?</i> (đếm được) – <i>How much rice…?</i> (không đếm được).",
  ], S(380, 140, table(15, 15, [["", "Đếm được (số nhiều)", "Không đếm được"], ["nhiều", "many", "much"], ["một ít", "a few", "a little"], ["cả hai", "some, any, a lot of", "some, any, a lot of"]], [60, 145, 145], rh=27), cap="Từ chỉ lượng đi với hai loại danh từ"),
  [(r"Chọn từ chỉ lượng", r"Xác định danh từ đếm được hay không; câu khẳng định thường dùng a lot of, câu phủ định/nghi vấn hay dùng many/much.",
    [(r"Chọn đáp án: <i>a) There aren't (many / much) tourists today. b) Would you like (a few / a little) sticky rice?</i>", [
      r"Câu a: <i>tourists</i> là danh từ đếm được số nhiều ⇒ <i>many</i>.",
      r"Câu b: <i>sticky rice</i> không đếm được ⇒ <i>a little</i>.",
      r"Vậy: a) many; b) a little."])]),
  ]),
 ]),
CH(r"Unit 5. Our Customs and Traditions", [
  r"Chủ đề: phong tục, truyền thống – Tết, lễ hội, cách ứng xử trong gia đình và cộng đồng.",
  r"Ngữ pháp: <b>mạo từ</b> a, an, the và không dùng mạo từ (zero article).",
  r"Từ vựng: custom, tradition, worship, ancestor, ritual, pass down, follow a tradition…",
 ], [
 U(r"Mạo từ a/an, the và không mạo từ", [
   r"<b>a/an</b>: danh từ đếm được số ít, nhắc đến lần đầu hoặc không xác định; a trước <b>âm</b> phụ âm, an trước <b>âm</b> nguyên âm (<i>a custom, an old tradition, an hour, a university</i>).",
   r"<b>the</b>: danh từ đã xác định (đã nhắc đến, có mệnh đề/cụm từ bổ nghĩa), vật duy nhất (<i>the sun</i>), số thứ tự, so sánh nhất, tên nhóm dân tộc/gia đình số nhiều (<i>the Kinh, the Nguyens</i>).",
   r"<b>Không dùng mạo từ</b>: danh từ số nhiều hoặc không đếm được nói chung (<i>Customs are important.</i>), bữa ăn (<i>have dinner</i>), môn thể thao, môn học, ngôn ngữ, tên nước, phần lớn tên riêng (<i>Viet Nam, Tet</i>).",
   r"Lưu ý: <i>play <b>the</b> guitar</i> (nhạc cụ) nhưng <i>play football</i> (thể thao).",
  ], S(380, 120, *[R(10 + i * 122, 25, 112, 70, ("s f1", "s f2", "s")[i], 8) + T(66 + i * 122, 48, w, "t b") + T(66 + i * 122, 68, d1, "t sm") + T(66 + i * 122, 85, d2, "t sm") for i, (w, d1, d2) in enumerate([("a / an", "số ít,", "chưa xác định"), ("the", "đã xác định,", "duy nhất"), ("Ø", "số nhiều / không", "đếm được, chung")])], cap="Ba trường hợp dùng mạo từ"),
  [(r"Điền mạo từ thích hợp", r"Danh từ số ít chưa xác định ⇒ a/an (xét âm đầu); đã xác định/duy nhất ⇒ the; nói chung chung với số nhiều/không đếm được ⇒ không mạo từ (Ø).",
    [(r"Điền a/an/the/Ø: <i>On ___ first day of Tet, my mum gives me ___ red envelope. ___ children love Tet because ___ lucky money is a nice gift.</i>", [
      r"Chỗ 1: có số thứ tự “first” ⇒ <i>the</i>.",
      r"Chỗ 2: “red” bắt đầu bằng âm phụ âm /r/, danh từ số ít, nhắc lần đầu ⇒ <i>a</i>.",
      r"Chỗ 3: “children” số nhiều, nói chung về trẻ em ⇒ <i>Ø</i>.",
      r"Chỗ 4: “lucky money” không đếm được, nói chung ⇒ <i>Ø</i>.",
      r"Vậy: the; a; Ø; Ø."])]),
  ]),
 U(r"Phong tục và truyền thống: từ vựng", [
   r"<b>custom</b>: phong tục, thói quen được chấp nhận trong cộng đồng (<i>the custom of shaking hands</i>); <b>tradition</b>: truyền thống, niềm tin hay cách làm được <b>truyền lại</b> qua nhiều thế hệ.",
   r"Cụm từ: <b>follow / keep / break with a tradition</b>; <b>pass down</b> (truyền lại); <b>worship ancestors</b> (thờ cúng tổ tiên); <b>perform a ritual</b>; <b>family reunion</b>.",
   r"Nói về phong tục thường dùng <b>should / shouldn't</b> và <b>have to</b>: <i>You should take off your shoes before entering the house.</i>",
  ], S(360, 120, boxes([("ông bà", "grandparents"), ("cha mẹ", "parents"), ("con cháu", "children")], y=22, w=100, gap=20), T(180, 100, "pass down a tradition – truyền lại qua các thế hệ", "t sm a"), cap="Truyền thống được truyền qua các thế hệ"),
  [(r"Chọn từ đúng nghĩa", r"Dựa vào ngữ cảnh: “custom” – tập quán ứng xử; “tradition” – điều được truyền lại lâu đời; chú ý collocation.",
    [(r"Chọn từ: <i>a) Making banh chung at Tet is a family (tradition / ritual) that is passed (down / up) from generation to generation.</i>", [
      r"Điều được truyền qua nhiều thế hệ trong gia đình ⇒ <i>tradition</i>.",
      r"Cụm động từ “truyền lại” là <i>pass down</i>.",
      r"Vậy: tradition; down."])]),
  ]),
 ]),
CH(r"Unit 6. Lifestyles", [
  r"Chủ đề: lối sống ở các nước, lối sống lành mạnh, thay đổi lối sống trong tương lai.",
  r"Ngữ pháp: <b>ôn thì tương lai đơn</b>; <b>câu điều kiện loại 1</b>.",
  r"Từ vựng: lifestyle, greet, traditional, online learning, eat out, habit…",
 ], [
 U(r"Thì tương lai đơn (Future simple) – ôn tập", [
   r"Cấu trúc: <b>S + will + V</b> (nguyên thể); phủ định <b>won't + V</b>; nghi vấn <b>Will + S + V?</b>",
   r"Cách dùng: <b>dự đoán</b> không có căn cứ chắc chắn (<i>People will work from home more.</i>), <b>quyết định ngay lúc nói</b> (<i>I'll help you.</i>), <b>lời hứa, đề nghị</b> (<i>I won't be late.</i>).",
   r"Dấu hiệu: tomorrow, next week/year, in the future, in 2050, I think / I believe / probably…",
   r"Phân biệt với <b>be going to</b>: dự định đã có kế hoạch hoặc dự đoán có căn cứ: <i>Look at the clouds! It's going to rain.</i>",
  ], S(360, 110, timeline([("now", ""), ("tomorrow", ""), ("in the future", "will + V")], 2), cap="Tương lai đơn: dự đoán, quyết định tức thời"),
  [(r"Chia động từ ở tương lai đơn", r"will/won't + động từ nguyên thể, không chia theo ngôi; nghi vấn đảo will lên trước chủ ngữ.",
    [(r"Chia động từ: <i>a) I think more people (learn) online in the future. b) The phone is ringing. – I (answer) it.</i>", [
      r"Câu a: dự đoán với “I think … in the future” ⇒ <i>will learn</i>.",
      r"Câu b: quyết định ngay lúc nói ⇒ <i>will answer</i> (viết tắt <i>I'll answer</i>).",
      r"Vậy: a) will learn; b) 'll answer."])]),
  ]),
 U(r"Câu điều kiện loại 1 (First conditional)", [
   r"Diễn tả điều <b>có thể xảy ra</b> ở hiện tại/tương lai nếu điều kiện được thoả mãn.",
   r"Cấu trúc: <b>If + S + V (hiện tại đơn), S + will / can / may + V</b>. Ví dụ: <i>If you eat more vegetables, you will be healthier.</i>",
   r"Mệnh đề If đứng đầu có dấu phẩy; đứng sau thì không: <i>You will be healthier if you eat more vegetables.</i>",
   r"<b>Unless = If … not</b>: <i>Unless you exercise, you won't keep fit.</i> = <i>If you don't exercise, …</i>",
  ], S(360, 100, boxes([("If + hiện tại đơn", "điều kiện"), ("will + V", "kết quả")], y=25, w=150, gap=20), cap="Cấu trúc câu điều kiện loại 1"),
  [(r"Chia động từ trong câu điều kiện loại 1", r"Mệnh đề If chia hiện tại đơn (không dùng will); mệnh đề chính dùng will + V.",
    [(r"Chia động từ: <i>If she (not go) to bed early, she (feel) tired tomorrow.</i>", [
      r"Mệnh đề If ở hiện tại đơn, chủ ngữ “she” ⇒ phủ định <i>doesn't go</i>.",
      r"Mệnh đề chính dùng will + V ⇒ <i>will feel</i>.",
      r"Vậy: <i>If she doesn't go to bed early, she will feel tired tomorrow.</i>"])]),
   (r"Viết lại câu với Unless", r"Unless = If … not; mệnh đề sau Unless ở dạng khẳng định.",
    [(r"Viết lại: <i>If you don't follow a healthy lifestyle, you will get ill.</i>", [
      r"Bỏ “If … don't”, thay bằng <i>Unless</i>, động từ trở lại khẳng định: <i>Unless you follow…</i>",
      r"Mệnh đề chính giữ nguyên.",
      r"Vậy: <i>Unless you follow a healthy lifestyle, you will get ill.</i>"])]),
  ]),
 ]),
CH(r"Unit 7. Environmental Protection", [
  r"Chủ đề: ô nhiễm môi trường, các loài có nguy cơ tuyệt chủng, hành động bảo vệ môi trường.",
  r"Ngữ pháp: <b>câu phức với mệnh đề trạng ngữ chỉ thời gian</b>.",
  r"Phát âm: cụm phụ âm /bl/ và /kl/.",
 ], [
 U(r"Câu phức với mệnh đề trạng ngữ chỉ thời gian", [
   r"Câu phức gồm <b>một mệnh đề chính</b> và <b>một mệnh đề phụ</b>. Mệnh đề trạng ngữ chỉ thời gian bắt đầu bằng <b>when, while, before, after, as soon as, until, since</b>.",
   r"Mệnh đề thời gian đứng đầu câu ⇒ có <b>dấu phẩy</b>: <i>When we recycle paper, we save trees.</i> Đứng sau ⇒ không phẩy: <i>We save trees when we recycle paper.</i>",
   r"Nói về tương lai: mệnh đề thời gian dùng <b>hiện tại đơn</b>, KHÔNG dùng will: <i>As soon as the rain stops, we <b>will clean</b> the beach.</i>",
   r"Nghĩa: <i>before</i> – trước khi; <i>after</i> – sau khi; <i>as soon as</i> – ngay khi; <i>until</i> – cho đến khi; <i>while</i> – trong khi.",
  ], S(400, 120, R(15, 30, 175, 56, "s f2", 8), T(102, 52, "Mệnh đề thời gian", "t b"), T(102, 72, "When / After + S + V,", "t sm"), Ar(190, 58, 210, 58), R(210, 30, 175, 56, "s f1", 8), T(297, 52, "Mệnh đề chính", "t b"), T(297, 72, "S + V (will + V)", "t sm"), T(200, 108, "tương lai: mệnh đề thời gian dùng hiện tại đơn", "t sm a"), cap="Câu phức có mệnh đề trạng ngữ chỉ thời gian"),
  [(r"Nối câu bằng liên từ chỉ thời gian", r"Xác định hành động nào xảy ra trước/sau; chọn liên từ; nếu nói về tương lai thì mệnh đề thời gian chia hiện tại đơn.",
    [(r"Nối câu: <i>We will finish cleaning the park. Then we will go home. (after)</i>", [
      r"Hành động dọn công viên xảy ra trước ⇒ đặt sau <i>after</i>.",
      r"Nói về tương lai ⇒ mệnh đề <i>after</i> chia hiện tại đơn: <i>after we finish cleaning the park</i>.",
      r"Mệnh đề thời gian đứng đầu ⇒ thêm dấu phẩy.",
      r"Vậy: <i>After we finish cleaning the park, we will go home.</i>"])]),
   (r"Chia động từ trong mệnh đề thời gian", r"Mệnh đề chính ở tương lai ⇒ mệnh đề when/as soon as/until chia hiện tại đơn.",
    [(r"Chia động từ: <i>I (call) you as soon as I (arrive) at the station.</i>", [
      r"Mệnh đề chính nói về tương lai ⇒ <i>will call</i>.",
      r"Mệnh đề “as soon as” dùng hiện tại đơn ⇒ <i>arrive</i>.",
      r"Vậy: <i>I will call you as soon as I arrive at the station.</i>"])]),
  ]),
 U(r"Từ vựng môi trường và cụm phụ âm /bl/, /kl/", [
   r"Ô nhiễm: <b>air / water / soil pollution</b>, <b>polluted</b>, <b>pollutant</b>, <b>litter</b> (xả rác), <b>carbon footprint</b> (lượng khí thải các-bon), <b>endangered species</b> (loài có nguy cơ tuyệt chủng), <b>habitat</b> (môi trường sống).",
   r"Hành động: <b>reduce, reuse, recycle</b>, <b>save energy</b>, <b>plant trees</b>, <b>protect wildlife</b>, <b>use public transport</b>.",
   r"Cụm phụ âm <b>/bl/</b>: <i>blue, black, blanket, problem</i>; <b>/kl/</b>: <i>clean, climate, clothes, cycle</i>. Đọc liền hai phụ âm, không chèn nguyên âm vào giữa.",
  ], S(360, 120, R(20, 20, 150, 80, "s f1", 8), T(95, 45, "/bl/", "t b"), T(95, 68, "blue, black", "t sm"), T(95, 86, "problem", "t sm"), R(190, 20, 150, 80, "s f2", 8), T(265, 45, "/kl/", "t b"), T(265, 68, "clean, climate", "t sm"), T(265, 86, "clothes, cycle", "t sm"), cap="Hai cụm phụ âm /bl/ và /kl/"),
  [(r"Hoàn thành câu với từ vựng môi trường", r"Đọc ngữ cảnh, xác định loại từ cần điền (danh từ/động từ/tính từ) và nghĩa.",
    [(r"Điền <i>habitat / endangered / litter</i>: <i>a) Tigers are an ___ species. b) Cutting down forests destroys the ___ of many animals. c) Please don't ___ on the beach.</i>", [
      r"Câu a: trước danh từ “species” cần tính từ ⇒ <i>endangered</i> (có nguy cơ tuyệt chủng).",
      r"Câu b: “môi trường sống” của động vật ⇒ <i>habitat</i>.",
      r"Câu c: sau “don't” cần động từ “xả rác” ⇒ <i>litter</i>.",
      r"Vậy: a) endangered; b) habitat; c) litter."])]),
  ]),
 ]),
CH(r"Unit 8. Shopping", [
  r"Chủ đề: các nơi mua sắm (chợ, siêu thị, trung tâm thương mại, mua sắm trực tuyến), thói quen mua sắm.",
  r"Ngữ pháp: <b>trạng từ chỉ tần suất</b> (ôn); <b>hiện tại đơn diễn tả tương lai</b> (lịch trình).",
  r"Từ vựng: bargain, discount, on sale, price tag, convenience store, shopaholic, browse…",
 ], [
 U(r"Trạng từ chỉ tần suất (ôn tập)", [
   r"Mức độ: <b>always</b> (100%) > <b>usually</b> > <b>often</b> > <b>sometimes</b> > <b>rarely / seldom</b> > <b>never</b> (0%).",
   r"Vị trí: <b>trước động từ thường</b>, <b>sau to be</b>, <b>sau trợ động từ</b> đầu tiên: <i>She often shops online. Prices are usually higher here. I have never bargained.</i>",
   r"<i>sometimes, usually, often</i> có thể đứng đầu câu để nhấn mạnh: <i>Sometimes we go to the night market.</i>",
   r"Hỏi tần suất: <i>How often do you go shopping? – Once a week / twice a month.</i>",
  ], S(400, 100, *[R(8 + i * 64, 30, 62, 40, "s f1" if i % 2 == 0 else "s f2", 6) + T(39 + i * 64, 55, w, "t sm") for i, w in enumerate(["always", "usually", "often", "sometimes", "rarely", "never"])], T(39, 88, "100%", "t sm"), T(359, 88, "0%", "t sm"), cap="Mức độ tần suất giảm dần"),
  [(r"Đặt trạng từ tần suất vào câu", r"Động từ thường ⇒ trạng từ đứng trước; to be hoặc trợ động từ ⇒ trạng từ đứng sau.",
    [(r"Viết lại câu: <i>a) My mum goes to the supermarket on Sundays. (usually) b) This shop is crowded. (always)</i>", [
      r"Câu a có động từ thường “goes” ⇒ <i>My mum usually goes to the supermarket on Sundays.</i>",
      r"Câu b có to be “is” ⇒ <i>This shop is always crowded.</i>",
      r"Vậy: a) usually goes; b) is always."])]),
  ]),
 U(r"Hiện tại đơn diễn tả tương lai", [
   r"Thì hiện tại đơn dùng cho sự việc tương lai theo <b>lịch trình, thời gian biểu cố định</b> (giờ mở/đóng cửa, tàu xe, lịch học, chương trình).",
   r"Ví dụ: <i>The mall opens at 9 a.m. tomorrow. The sale starts next Monday. Our train leaves at 7:30 tonight.</i>",
   r"Động từ hay gặp: <b>open, close, start, begin, finish, end, leave, arrive</b>.",
   r"Lưu ý: dự định cá nhân không theo lịch trình thì dùng <i>be going to</i> hoặc hiện tại tiếp diễn, không dùng hiện tại đơn.",
  ], S(380, 130, table(20, 15, [["Event", "Time"], ["The market opens", "6:00 a.m."], ["The sale starts", "next Monday"], ["The shop closes", "10:00 p.m."]], [180, 160], rh=26), cap="Lịch trình cố định dùng thì hiện tại đơn"),
  [(r"Chia động từ chỉ lịch trình", r"Có lịch trình/giờ giấc cố định ⇒ hiện tại đơn, chia theo chủ ngữ (ngôi ba số ít thêm -s/-es).",
    [(r"Chia động từ: <i>Hurry up! The bookshop (close) in 20 minutes, and the discount (end) tomorrow.</i>", [
      r"Giờ đóng cửa của cửa hàng là lịch trình cố định ⇒ hiện tại đơn, chủ ngữ số ít ⇒ <i>closes</i>.",
      r"Đợt giảm giá kết thúc theo lịch ⇒ <i>ends</i>.",
      r"Vậy: closes; ends."])]),
  ]),
 ]),
CH(r"Unit 9. Natural Disasters", [
  r"Chủ đề: thiên tai (storm, flood, earthquake, landslide, volcanic eruption, tornado, drought) và cách ứng phó.",
  r"Ngữ pháp: <b>thì quá khứ tiếp diễn</b>; phối hợp với quá khứ đơn.",
  r"Từ vựng: destroy, damage, injure, rescue worker, emergency kit, shelter, victim…",
 ], [
 U(r"Thì quá khứ tiếp diễn (Past continuous)", [
   r"Cấu trúc: <b>S + was / were + V-ing</b>. Phủ định: wasn't / weren't + V-ing. Nghi vấn: <b>Was / Were + S + V-ing?</b>",
   r"Dùng cho hành động <b>đang diễn ra tại một thời điểm xác định</b> trong quá khứ: <i>At 8 p.m. yesterday, we were watching the news about the storm.</i>",
   r"Hai hành động <b>cùng xảy ra song song</b> trong quá khứ: <i>While my dad was fixing the roof, my mum was cooking.</i>",
   r"I/He/She/It ⇒ <b>was</b>; You/We/They ⇒ <b>were</b>.",
  ], S(360, 110, timeline([("at 8 p.m.", "was / were + V-ing"), ("now", ""), ("tomorrow", "")], 0), cap="Quá khứ tiếp diễn: đang xảy ra tại một thời điểm trong quá khứ"),
  [(r"Chia động từ ở quá khứ tiếp diễn", r"Có thời điểm cụ thể trong quá khứ (at 9 a.m. yesterday, at that time) ⇒ was/were + V-ing.",
    [(r"Chia động từ: <i>At this time last night, the villagers (move) to a safe place.</i>", [
      r"“At this time last night” là thời điểm cụ thể trong quá khứ ⇒ quá khứ tiếp diễn.",
      r"Chủ ngữ “the villagers” số nhiều ⇒ <i>were</i>.",
      r"Vậy: <i>were moving</i>."])]),
  ]),
 U(r"Quá khứ tiếp diễn và quá khứ đơn (when / while)", [
   r"Một hành động <b>đang xảy ra</b> (quá khứ tiếp diễn) thì có hành động khác <b>xen vào</b> (quá khứ đơn).",
   r"<b>When + quá khứ đơn</b>: <i>We were having dinner when the earthquake happened.</i>",
   r"<b>While + quá khứ tiếp diễn</b>: <i>While they were sleeping, the flood came.</i>",
   r"Hai hành động nối tiếp nhau (xong việc này mới đến việc kia) đều dùng quá khứ đơn: <i>When the storm ended, we went outside.</i>",
  ], S(380, 125, R(30, 30, 300, 26, "s f2", 4), T(140, 48, "were having dinner (đang)", "t sm"), L(290, 18, 290, 82, "s a"), D(290, 43), Ar(10, 72, 370, 72, "s g"), T(370, 105, "the earthquake happened (xen vào)", "t sm a", "end"), cap="Hành động đang diễn ra bị một hành động khác xen vào"),
  [(r"Chia động từ với when / while", r"Hành động dài, đang diễn ra ⇒ quá khứ tiếp diễn; hành động ngắn xen vào ⇒ quá khứ đơn. Thường: while + QKTD, when + QKĐ.",
    [(r"Chia động từ: <i>While Nam (ride) his bike home, it (start) to rain heavily.</i>", [
      r"Sau <i>while</i> là hành động đang diễn ra ⇒ <i>was riding</i>.",
      r"Mưa bắt đầu là hành động xen vào ⇒ quá khứ đơn <i>started</i>.",
      r"Vậy: <i>While Nam was riding his bike home, it started to rain heavily.</i>"])]),
  ]),
 ]),
CH(r"Unit 10. Communication in the Future", [
  r"Chủ đề: các cách giao tiếp hiện nay và trong tương lai (video conference, social media, telepathy, holography…).",
  r"Ngữ pháp: <b>giới từ chỉ thời gian và nơi chốn</b>; <b>đại từ sở hữu</b>.",
  r"Phát âm: trọng âm của từ tận cùng <b>-ese</b> và <b>-ee</b>.",
 ], [
 U(r"Giới từ chỉ thời gian và nơi chốn (in, on, at)", [
   r"Thời gian: <b>at</b> + giờ, thời điểm (<i>at 7 o'clock, at night, at the weekend</i>); <b>on</b> + ngày, thứ, ngày tháng (<i>on Monday, on 2nd September</i>); <b>in</b> + tháng, năm, mùa, thế kỉ, buổi (<i>in May, in 2050, in the morning</i>).",
   r"Nơi chốn: <b>at</b> + một điểm cụ thể (<i>at home, at school, at the bus stop</i>); <b>on</b> + bề mặt, tầng, đường (<i>on the screen, on the second floor</i>); <b>in</b> + không gian bao quanh, thành phố, nước (<i>in the room, in Ha Noi</i>).",
   r"Với phương tiện giao tiếp: <i>on the phone, on social media, on the Internet, by email</i>.",
  ], S(400, 120, *[R(20 + i * 125, 20, 110, 80, ("s f1", "s f2", "s")[i], 8) + T(75 + i * 125, 44, w, "t b") + T(75 + i * 125, 66, a, "t sm") + T(75 + i * 125, 86, b, "t sm") for i, (w, a, b) in enumerate([("in", "in 2050", "in Ha Noi"), ("on", "on Monday", "on the screen"), ("at", "at 7 o'clock", "at home")])], cap="in – on – at: phạm vi thu hẹp dần"),
  [(r"Điền giới từ in / on / at", r"Thời gian: năm, tháng ⇒ in; ngày, thứ ⇒ on; giờ ⇒ at. Nơi chốn: bên trong ⇒ in; bề mặt ⇒ on; điểm ⇒ at.",
    [(r"Điền giới từ: <i>We will have a video conference ___ Friday ___ 9 a.m. Our teacher will appear ___ the big screen.</i>", [
      r"“Friday” là thứ ⇒ <i>on</i>.",
      r"“9 a.m.” là giờ ⇒ <i>at</i>.",
      r"“the big screen” là bề mặt ⇒ <i>on</i>.",
      r"Vậy: on; at; on."])]),
  ]),
 U(r"Đại từ sở hữu và trọng âm từ tận cùng -ese, -ee", [
   r"Đại từ sở hữu thay cho <b>tính từ sở hữu + danh từ</b>: my → <b>mine</b>, your → <b>yours</b>, his → <b>his</b>, her → <b>hers</b>, our → <b>ours</b>, their → <b>theirs</b>. Ví dụ: <i>This is my phone, and that is yours (= your phone).</i>",
   r"Đại từ sở hữu đứng một mình, KHÔNG có danh từ theo sau: <i>The laptop is hers.</i> (không nói <i>hers laptop</i>).",
   r"Trọng âm: từ tận cùng <b>-ese</b> và <b>-ee</b> thường nhận trọng âm ở chính đuôi này: <i>Vietna'mese, Japa'nese, Chi'nese, employ'ee, refu'gee, interview'ee</i>. Ngoại lệ: <i>'coffee, com'mittee</i>.",
  ], S(380, 130, table(20, 15, [["Tính từ sở hữu", "Đại từ sở hữu"], ["my / your", "mine / yours"], ["his / her", "his / hers"], ["our / their", "ours / theirs"]], [170, 170], rh=26), cap="Tính từ sở hữu và đại từ sở hữu tương ứng"),
  [(r"Thay cụm từ bằng đại từ sở hữu", r"Xác định người sở hữu ⇒ chọn đại từ sở hữu tương ứng; bỏ danh từ phía sau.",
    [(r"Viết lại phần in nghiêng: <i>Is this smartphone <b>your smartphone</b>? – No, it's <b>my sister's smartphone</b>.</i>", [
      r"“your smartphone” ⇒ <i>yours</i>.",
      r"“my sister's smartphone” – người sở hữu là nữ ngôi ba số ít ⇒ <i>hers</i>.",
      r"Vậy: <i>Is this smartphone yours? – No, it's hers.</i>"])]),
   (r"Xác định trọng âm", r"Từ tận cùng -ese/-ee: trọng âm rơi vào đuôi; nhớ ngoại lệ coffee, committee.",
    [(r"Chọn từ có trọng âm khác: <i>A. Japanese B. employee C. coffee D. Vietnamese</i>", [
      r"Japanese, employee, Vietnamese đều nhấn vào đuôi -ese/-ee (âm tiết cuối).",
      r"coffee là ngoại lệ, nhấn âm tiết đầu /ˈkɒfi/.",
      r"Vậy đáp án là C. <i>coffee</i>."])]),
  ]),
 ]),
CH(r"Unit 11. Science and Technology", [
  r"Chủ đề: phát minh khoa học, công nghệ trong giáo dục và đời sống (AI, robot, thực tế ảo…).",
  r"Ngữ pháp: <b>câu tường thuật</b> (lời nói gián tiếp) với câu kể.",
  r"Phát âm: trọng âm của từ tận cùng <b>-ic</b> và <b>-al</b>.",
 ], [
 U(r"Câu tường thuật – câu kể (Reported statements)", [
   r"Cấu trúc: <b>S + said (that) + S + V (lùi thì)</b> hoặc <b>S + told + O + (that) + S + V</b>. Ví dụ: “I like robots,” Mai said. ⇒ <i>Mai said (that) she liked robots.</i>",
   r"Lùi thì: hiện tại đơn → <b>quá khứ đơn</b>; hiện tại tiếp diễn → <b>quá khứ tiếp diễn</b>; will → <b>would</b>; can → <b>could</b>; quá khứ đơn → quá khứ hoàn thành (had + V3).",
   r"Đổi đại từ theo người nói và người nghe: I → he/she; we → they; my → his/her; our → their.",
   r"Nếu động từ tường thuật ở hiện tại (says) thì không lùi thì: <i>He says he likes science.</i>",
  ], S(400, 120, R(10, 30, 165, 56, "s f1", 8), T(92, 52, "Trực tiếp", "t b"), T(92, 72, "“I am using AI.”", "t sm"), Ar(175, 58, 225, 58), T(200, 48, "lùi thì", "t sm a"), R(225, 30, 165, 56, "s f2", 8), T(307, 52, "Gián tiếp", "t b"), T(307, 72, "He said he was using AI.", "t sm"), cap="Chuyển câu kể sang câu tường thuật"),
  [(r"Chuyển câu kể sang câu tường thuật", r"Bỏ ngoặc kép, thêm said (that), đổi đại từ, lùi thì động từ, đổi trạng từ thời gian/nơi chốn nếu có.",
    [(r"Chuyển sang câu gián tiếp: <i>“I will join the science club,” Nam said.</i>", [
      r"Đổi đại từ: “I” là Nam ⇒ <i>he</i>.",
      r"Lùi thì: <i>will join</i> ⇒ <i>would join</i>.",
      r"Vậy: <i>Nam said (that) he would join the science club.</i>"])]),
  ]),
 U(r"Đổi trạng từ trong câu tường thuật; trọng âm -ic, -al", [
   r"Đổi từ chỉ thời gian, nơi chốn: <b>now → then</b>; <b>today → that day</b>; <b>tonight → that night</b>; <b>tomorrow → the next day / the following day</b>; <b>yesterday → the day before / the previous day</b>; <b>here → there</b>; <b>this → that</b>; <b>these → those</b>.",
   r"Ví dụ: “I am doing an experiment now,” Lan said. ⇒ <i>Lan said she was doing an experiment then.</i>",
   r"Trọng âm: từ tận cùng <b>-ic</b> nhấn vào âm tiết <b>ngay trước -ic</b>: <i>scien'tific, eco'nomic, ro'botic</i>. Thêm <b>-al</b> không làm đổi trọng âm của từ gốc: <i>eco'nomic → eco'nomical</i>, <i>e'lectric → e'lectrical</i>.",
  ], S(380, 140, table(20, 15, [["Trực tiếp", "Gián tiếp"], ["now / today", "then / that day"], ["tomorrow", "the next day"], ["here / this", "there / that"]], [170, 170], rh=28), cap="Đổi trạng từ thời gian, nơi chốn"),
  [(r"Chuyển câu có trạng từ thời gian", r"Lùi thì và đổi trạng từ thời gian/nơi chốn theo bảng.",
    [(r"Chuyển sang câu gián tiếp: <i>“We are testing a new robot here today,” the scientists said.</i>", [
      r"Đổi đại từ “We” ⇒ <i>they</i>; lùi thì <i>are testing</i> ⇒ <i>were testing</i>.",
      r"Đổi trạng từ: <i>here</i> ⇒ <i>there</i>; <i>today</i> ⇒ <i>that day</i>.",
      r"Vậy: <i>The scientists said (that) they were testing a new robot there that day.</i>"])]),
  ]),
 ]),
CH(r"Unit 12. Life on Other Planets", [
  r"Chủ đề: hệ Mặt Trời, sự sống ngoài Trái Đất, UFO, người ngoài hành tinh (alien), cuộc sống trên Sao Hoả.",
  r"Ngữ pháp: <b>câu tường thuật với câu hỏi</b> (Yes/No và Wh-).",
  r"Phát âm: trọng âm của từ tận cùng <b>-ful</b> và <b>-less</b>.",
 ], [
 U(r"Câu tường thuật – câu hỏi Yes/No", [
   r"Cấu trúc: <b>S + asked (+ O) + if / whether + S + V (lùi thì)</b>.",
   r"Câu hỏi gián tiếp có <b>trật tự câu kể</b> (chủ ngữ trước động từ), <b>không</b> dùng trợ động từ do/does/did, <b>không</b> có dấu chấm hỏi.",
   r"Ví dụ: “Do aliens exist?” Tom asked me. ⇒ <i>Tom asked me if aliens existed.</i>",
   r"Đổi đại từ, lùi thì, đổi trạng từ như câu kể: “Can you see Mars tonight?” ⇒ <i>She asked me if I could see Mars that night.</i>",
  ], S(400, 120, R(10, 30, 165, 56, "s f1", 8), T(92, 52, "“Is there water", "t sm"), T(92, 72, "on Mars?”", "t sm"), Ar(175, 58, 225, 58), T(200, 48, "if", "t sm a"), R(225, 30, 165, 56, "s f2", 8), T(307, 52, "He asked if there", "t sm"), T(307, 72, "was water on Mars.", "t sm"), cap="Câu hỏi Yes/No chuyển sang gián tiếp với if"),
  [(r"Tường thuật câu hỏi Yes/No", r"asked + if/whether + chủ ngữ + động từ lùi thì; bỏ trợ động từ do/does/did và dấu hỏi.",
    [(r"Chuyển sang câu gián tiếp: <i>“Will people live on Mars?” Lan asked.</i>", [
      r"Câu hỏi Yes/No ⇒ dùng <i>if</i>.",
      r"Đưa về trật tự câu kể và lùi thì: <i>will live</i> ⇒ <i>people would live</i>.",
      r"Vậy: <i>Lan asked if people would live on Mars.</i>"])]),
  ]),
 U(r"Câu tường thuật – câu hỏi Wh-; trọng âm -ful, -less", [
   r"Cấu trúc: <b>S + asked (+ O) + Wh-word + S + V (lùi thì)</b>. Giữ nguyên từ để hỏi, đưa về trật tự câu kể.",
   r"Ví dụ: “Where does the spaceship land?” he asked. ⇒ <i>He asked where the spaceship landed.</i> “What are you looking at?” ⇒ <i>She asked me what I was looking at.</i>",
   r"Trọng âm: hậu tố <b>-ful</b> và <b>-less</b> <b>không làm thay đổi</b> trọng âm của từ gốc: <i>'power → 'powerful, 'help → 'helpful / 'helpless, 'meaning → 'meaningless</i>.",
  ], S(380, 130, boxes([("asked", "động từ"), ("where", "từ hỏi"), ("S + V lùi thì", "trật tự câu kể")], y=25, w=110, gap=14, x0=11), T(190, 110, "He asked where the spaceship landed.", "t sm a"), cap="Cấu trúc câu hỏi Wh- gián tiếp"),
  [(r"Tường thuật câu hỏi Wh-", r"Giữ từ để hỏi; bỏ trợ động từ, đưa chủ ngữ lên trước động từ; lùi thì; đổi đại từ.",
    [(r"Chuyển sang câu gián tiếp: <i>“How many planets are there in the solar system?” the teacher asked us.</i>", [
      r"Giữ cụm từ để hỏi <i>how many planets</i>.",
      r"Đưa về trật tự câu kể: <i>there are</i>, rồi lùi thì ⇒ <i>there were</i>.",
      r"Bỏ dấu chấm hỏi.",
      r"Vậy: <i>The teacher asked us how many planets there were in the solar system.</i>"])]),
   (r"Xác định trọng âm từ có -ful, -less", r"Tìm trọng âm của từ gốc; hậu tố -ful/-less giữ nguyên trọng âm đó.",
    [(r"Từ nào nhấn âm tiết thứ hai? <i>A. careless B. powerful C. successful D. homeless</i>", [
      r"careless (care), powerful (power), homeless (home) đều nhấn âm tiết đầu như từ gốc.",
      r"successful có gốc suc'cess nhấn âm tiết thứ hai ⇒ suc'cessful.",
      r"Vậy đáp án là C. <i>successful</i>."])]),
  ]),
 ]),
]

G = {"8": G8}
