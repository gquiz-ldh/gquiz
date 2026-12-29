# Sổ tay Tiếng Anh 6 (Global Success – Kết nối tri thức). Giải thích tiếng Việt, ví dụ tiếng Anh.
from ku_common import *
from ks_van6 import CH, boxes, tree
SUBJ = "Tiếng Anh"

def two(a, a2, b, b2):
    return R(20, 25, 150, 60, "s f1", 8) + T(95, 48, a, "t b") + T(95, 68, a2, "t sm") + R(190, 25, 150, 60, "s f2", 8) + T(265, 48, b, "t b") + T(265, 68, b2, "t sm")

def timeline(labels, mark):
    """trục thời gian: quá khứ – hiện tại – tương lai; mark là chỉ số được tô"""
    out = Ar(20, 60, 345, 60, "s")
    for i, (t, sub) in enumerate(labels):
        x = 60 + i * 120
        out += C(x, 60, 7, "s f1" if i == mark else "s") + T(x, 40, t, "t b" if i == mark else "t sm") + T(x, 88, sub, "t sm")
    return out

G6 = [
CH(r"Unit 1. My New School", [
  r"Chủ đề: trường mới, đồ dùng học tập, môn học, hoạt động ở trường.",
  r"Ngữ pháp: <b>thì hiện tại đơn</b>; <b>trạng từ chỉ tần suất</b>.",
  r"Phát âm: /ɑː/ và /ʌ/.",
 ], [
 U(r"Thì hiện tại đơn (Present simple)", [
   r"Dùng để nói về <b>thói quen, việc lặp đi lặp lại</b>, sự thật hiển nhiên, lịch trình.",
   r"Khẳng định: <b>I/You/We/They + V</b>; <b>He/She/It + V-s/es</b>. Ví dụ: <i>She goes to school by bike.</i>",
   r"Phủ định: <b>don't / doesn't + V</b> (nguyên thể). Nghi vấn: <b>Do / Does + S + V?</b>",
   r"Thêm <b>-es</b> sau động từ tận cùng -o, -s, -x, -ch, -sh (goes, watches); phụ âm + y → <b>-ies</b> (study → studies). Đặc biệt: have → <b>has</b>.",
  ], S(360, 110, timeline([("yesterday", "đã làm"), ("every day", "thói quen"), ("tomorrow", "sẽ làm")], 1), cap="Hiện tại đơn: việc lặp lại hằng ngày"),
  [(r"Chia động từ ở hiện tại đơn", r"Xác định chủ ngữ: ngôi thứ ba số ít (he, she, it, danh từ số ít) thì thêm -s/-es; các ngôi khác giữ nguyên động từ.",
    [(r"Chia động từ trong ngoặc: <i>My brother (watch) TV every evening. We (not have) English on Monday.</i>", [
      r"Câu 1: chủ ngữ “My brother” là ngôi thứ ba số ít ⇒ động từ thêm -s/-es.",
      r"“watch” tận cùng -ch ⇒ thêm -es: <i>watches</i>.",
      r"Câu 2: chủ ngữ “We” ⇒ phủ định dùng <i>don't</i> + động từ nguyên thể: <i>don't have</i>.",
      r"Vậy: <i>My brother watches TV every evening. We don't have English on Monday.</i>"])]),
   (r"Đặt câu hỏi Yes/No", r"Do/Does + chủ ngữ + V (nguyên thể)? Trả lời: Yes, S + do/does. / No, S + don't/doesn't.",
    [(r"Đặt câu hỏi và trả lời ngắn cho câu: <i>Mai studies maths on Tuesday.</i> (trả lời khẳng định)", [
      r"Chủ ngữ “Mai” là ngôi thứ ba số ít ⇒ dùng trợ động từ <i>Does</i>.",
      r"Đưa động từ về nguyên thể: studies → <i>study</i>.",
      r"Câu hỏi: <i>Does Mai study maths on Tuesday?</i>",
      r"Vậy câu trả lời ngắn là: <i>Yes, she does.</i>"])]),
  ]),
 U(r"Trạng từ chỉ tần suất (Adverbs of frequency)", [
   r"Cho biết mức độ thường xuyên: <b>always</b> (100%) > <b>usually</b> > <b>often</b> > <b>sometimes</b> > <b>rarely</b> > <b>never</b> (0%).",
   r"Vị trí: đứng <b>trước động từ thường</b> (<i>I often walk to school.</i>) và <b>sau động từ to be</b> (<i>He is always on time.</i>).",
  ], S(360, 100, *[R(6 + i * 58, 30, 56, 40, "s f1" if i % 2 == 0 else "s f2", 6) + T(34 + i * 58, 55, w, "t sm") for i, w in enumerate(["always", "usually", "often", "sometimes", "rarely", "never"])], T(34, 88, "100%", "t sm"), T(324, 88, "0%", "t sm"), cap="Mức độ tần suất giảm dần"),
  [(r"Đặt trạng từ tần suất đúng vị trí", r"Tìm động từ trong câu: động từ thường ⇒ trạng từ đứng trước; động từ to be ⇒ trạng từ đứng sau.",
    [(r"Viết lại câu với trạng từ trong ngoặc: <i>a) Nam is late for school. (never) b) They play football after school. (usually)</i>", [
      r"Câu a có động từ to be “is” ⇒ trạng từ đứng sau: <i>Nam is never late for school.</i>",
      r"Câu b có động từ thường “play” ⇒ trạng từ đứng trước: <i>They usually play football after school.</i>",
      r"Vậy: a) <i>Nam is never late for school.</i> b) <i>They usually play football after school.</i>"])]),
  ]),
 ]),
CH(r"Unit 2. My House", [
  r"Chủ đề: các loại nhà, phòng, đồ đạc trong nhà.",
  r"Ngữ pháp: <b>sở hữu cách</b>; <b>giới từ chỉ nơi chốn</b>.",
  r"Phát âm: /s/ và /z/ (đuôi -s).",
 ], [
 U(r"Giới từ chỉ nơi chốn (Prepositions of place)", [
   r"<b>in</b> (trong), <b>on</b> (trên, có tiếp xúc), <b>under</b> (dưới), <b>next to</b> (bên cạnh), <b>behind</b> (đằng sau), <b>in front of</b> (đằng trước), <b>between</b> (ở giữa).",
   r"Hỏi vị trí: <i>Where is the cat? – It's under the table.</i> Số nhiều: <i>Where are the books? – They're on the shelf.</i>",
  ], S(360, 120, R(140, 50, 80, 50, "s f2", 4), T(180, 80, "box", "t sm"), C(180, 38, 9, "s f1"), T(180, 22, "on", "t sm a"), C(115, 82, 9, "s f1"), T(100, 110, "next to", "t sm a"), C(250, 82, 9, "s f1"), T(265, 110, "next to", "t sm a"), cap="on / next to: vị trí so với chiếc hộp"),
  [(r"Mô tả vị trí đồ vật", r"Xác định đồ vật (số ít/số nhiều) → chọn is/are → chọn giới từ phù hợp với vị trí.",
    [(r"Hoàn thành câu: <i>The lamp is ___ the bed and the wardrobe. My shoes are ___ the bed.</i> (đèn ở giữa giường và tủ; giày ở dưới giường)", [
      r"Đèn ở giữa hai đồ vật ⇒ dùng <i>between … and …</i>.",
      r"Giày ở phía dưới giường ⇒ dùng <i>under</i>.",
      r"Vậy: <i>The lamp is between the bed and the wardrobe. My shoes are under the bed.</i>"])]),
  ]),
 U(r"Sở hữu cách (Possessive case)", [
   r"Diễn tả sự sở hữu của người/vật: <b>danh từ + 's</b>. Ví dụ: <i>Lan's room</i> (phòng của Lan).",
   r"Danh từ số nhiều tận cùng -s: chỉ thêm dấu <b>'</b>: <i>my parents' bedroom</i>. Số nhiều bất quy tắc: <i>the children's toys</i>.",
  ], S(360, 100, boxes([("Lan", "người sở hữu"), ("'s", "của"), ("room", "vật sở hữu")], y=28), cap="Cấu trúc sở hữu cách"),
  [(r"Viết cụm từ sở hữu cách", r"Người sở hữu đứng trước + 's (hoặc ' với danh từ số nhiều tận cùng -s) + vật được sở hữu.",
    [(r"Viết lại bằng sở hữu cách: <i>a) the bike of my brother b) the house of my grandparents</i>", [
      r"Câu a: “my brother” số ít ⇒ thêm 's: <i>my brother's bike</i>.",
      r"Câu b: “my grandparents” số nhiều tận cùng -s ⇒ chỉ thêm dấu ': <i>my grandparents' house</i>.",
      r"Vậy: a) <i>my brother's bike</i>; b) <i>my grandparents' house</i>."])]),
  ]),
 ]),
CH(r"Unit 3. My Friends", [
  r"Chủ đề: miêu tả ngoại hình, tính cách bạn bè.",
  r"Ngữ pháp: <b>thì hiện tại tiếp diễn</b> (việc đang xảy ra và kế hoạch tương lai gần).",
  r"Phát âm: /b/ và /p/.",
 ], [
 U(r"Miêu tả ngoại hình và tính cách", [
   r"Ngoại hình dùng <b>be</b> hoặc <b>have/has</b>: <i>She is tall. He has short black hair.</i>",
   r"Tính cách: kind, friendly, clever, creative, funny, confident, hard-working…: <i>My best friend is very kind.</i>",
   r"Thứ tự tính từ miêu tả tóc: <b>độ dài – màu sắc + hair</b>: <i>long black hair</i>.",
  ], S(360, 100, two("be + adj", "She is tall.", "have/has + N", "He has big eyes."), cap="Hai cách miêu tả người"),
  [(r"Viết câu miêu tả bạn", r"Dùng is + tính từ cho tính cách/chiều cao; has + (tính từ) + bộ phận cơ thể cho ngoại hình.",
    [(r"Sắp xếp và viết câu: <i>Minh / short / curly / hair / has</i>.", [
      r"Chủ ngữ “Minh” ngôi thứ ba số ít ⇒ động từ <i>has</i>.",
      r"Tính từ chỉ độ dài (short) đứng trước tính từ chỉ kiểu tóc (curly), sau đó đến danh từ hair.",
      r"Vậy câu đúng: <i>Minh has short curly hair.</i>"])]),
  ]),
 U(r"Thì hiện tại tiếp diễn (Present continuous)", [
   r"Dùng cho hành động <b>đang xảy ra</b> lúc nói (now, at the moment, Look!, Listen!) và <b>kế hoạch đã sắp xếp</b> trong tương lai gần.",
   r"Cấu trúc: <b>S + am/is/are + V-ing</b>. Phủ định: am/is/are + not + V-ing. Nghi vấn: Am/Is/Are + S + V-ing?",
   r"Quy tắc thêm -ing: bỏ -e (write → writing); nhân đôi phụ âm cuối với từ một âm tiết dạng phụ âm–nguyên âm–phụ âm (swim → swimming).",
  ], S(360, 110, timeline([("before", ""), ("NOW", "đang xảy ra"), ("later", "")], 1), cap="Hiện tại tiếp diễn: ngay lúc nói"),
  [(r"Chia động từ hiện tại đơn hay tiếp diễn", r"Có dấu hiệu now/at the moment/Look! ⇒ tiếp diễn; có every day/usually/always ⇒ hiện tại đơn.",
    [(r"Chia động từ: <i>Look! Hoa (dance) on the stage. She usually (practise) every Sunday.</i>", [
      r"Câu 1 có “Look!” ⇒ hành động đang xảy ra ⇒ hiện tại tiếp diễn.",
      r"Chủ ngữ “Hoa” ⇒ dùng <i>is</i>; dance bỏ -e thêm -ing ⇒ <i>is dancing</i>.",
      r"Câu 2 có “usually … every Sunday” ⇒ thói quen ⇒ hiện tại đơn, ngôi thứ ba số ít ⇒ <i>practises</i>.",
      r"Vậy: <i>Look! Hoa is dancing on the stage. She usually practises every Sunday.</i>"])]),
  ]),
 ]),
CH(r"Unit 4. My Neighbourhood", [
  r"Chủ đề: các địa điểm trong khu phố, chỉ đường, ưu nhược điểm nơi sống.",
  r"Ngữ pháp: <b>so sánh hơn của tính từ</b>.",
  r"Phát âm: /ɪ/ và /iː/.",
 ], [
 U(r"So sánh hơn của tính từ (Comparative adjectives)", [
   r"Tính từ ngắn (1 âm tiết, hoặc 2 âm tiết tận cùng -y): <b>adj-er + than</b>: <i>My street is quieter than yours.</i> (happy → happier)",
   r"Tính từ dài (từ 2 âm tiết trở lên): <b>more + adj + than</b>: <i>The city is more exciting than my village.</i>",
   r"Bất quy tắc: good → <b>better</b>, bad → <b>worse</b>, far → <b>farther/further</b>. Tính từ ngắn tận cùng phụ âm–nguyên âm–phụ âm: gấp đôi phụ âm cuối (big → bigger).",
  ], S(360, 120, R(50, 70, 60, 30, "s f2", 4), T(80, 115, "village", "t sm"), R(220, 30, 60, 70, "s f1", 4), T(250, 115, "city", "t sm"), Ar(120, 85, 210, 60), T(165, 55, "bigger than", "t sm a"), cap="The city is bigger than the village."),
  [(r"Viết câu so sánh hơn", r"Đếm âm tiết của tính từ → ngắn thêm -er, dài dùng more; nhớ các trường hợp bất quy tắc; luôn có than.",
    [(r"Viết câu so sánh: <i>a) Hanoi / big / Hue b) Living in the countryside / peaceful / living in the city c) This road / bad / that road</i>", [
      r"Câu a: big là tính từ ngắn, tận cùng g–i–g ⇒ gấp đôi g: <i>Hanoi is bigger than Hue.</i>",
      r"Câu b: peaceful có 2 âm tiết (peace-ful) ⇒ dùng more: <i>Living in the countryside is more peaceful than living in the city.</i>",
      r"Câu c: bad là bất quy tắc ⇒ worse: <i>This road is worse than that road.</i>",
      r"Vậy ba câu so sánh hơn là: bigger than; more peaceful than; worse than."])]),
  ]),
 U(r"Hỏi và chỉ đường (Asking for directions)", [
   r"Hỏi đường: <i>Excuse me, can you tell me the way to the post office?</i> / <i>Where is the museum?</i>",
   r"Chỉ đường: <b>Go straight</b> (đi thẳng), <b>Turn left / right</b> (rẽ trái/phải), <b>Take the first turning</b>, <i>It's on your left / opposite the park.</i>",
  ], S(360, 120, L(40, 100, 320, 100, "s w"), L(200, 100, 200, 20, "s w"), Ar(60, 100, 190, 100), Ar(200, 95, 200, 35), R(215, 20, 70, 30, "s f1", 4), T(250, 40, "museum", "t sm"), T(110, 90, "go straight", "t sm a"), T(240, 75, "turn left", "t sm a"), cap="Đi thẳng rồi rẽ trái"),
  [(r"Viết lời chỉ đường", r"Dùng câu mệnh lệnh: động từ nguyên thể đứng đầu (Go, Turn, Take) + hướng + vị trí điểm đến.",
    [(r"Chỉ đường đến bảo tàng theo hình: đi thẳng, rẽ trái ở ngã tư đầu tiên, bảo tàng bên phải.", [
      r"Bước 1: đi thẳng ⇒ <i>Go straight.</i>",
      r"Bước 2: rẽ trái ở ngã tư đầu tiên ⇒ <i>Turn left at the first crossroads.</i>",
      r"Bước 3: vị trí đích ⇒ <i>The museum is on your right.</i>",
      r"Vậy: <i>Go straight. Turn left at the first crossroads. The museum is on your right.</i>"])]),
  ]),
 ]),
CH(r"Unit 5. Natural Wonders of Viet Nam", [
  r"Chủ đề: kì quan thiên nhiên (Ha Long Bay, Phong Nha Cave…), đồ dùng khi đi du lịch.",
  r"Ngữ pháp: <b>danh từ đếm được và không đếm được</b>; <b>must / mustn't</b>.",
  r"Phát âm: /t/ và /st/.",
 ], [
 U(r"Danh từ đếm được và không đếm được", [
   r"<b>Đếm được</b>: có số ít, số nhiều (a mountain, two caves). <b>Không đếm được</b>: không có số nhiều, không đi với a/an (water, sand, information).",
   r"Với danh từ đếm được số nhiều: <b>many, a few</b>; với không đếm được: <b>much, a little</b>; dùng chung: <b>some, a lot of, lots of</b>.",
  ], S(360, 100, two("Countable", "a cave, two caves", "Uncountable", "water, sand"), cap="Hai loại danh từ"),
  [(r"Phân loại và chọn từ chỉ lượng", r"Kiểm tra xem danh từ có đếm được (thêm -s được) không → chọn many/a few hay much/a little.",
    [(r"Chọn từ đúng: <i>a) There aren't (many / much) islands here. b) We need (a few / a little) water for the trip.</i>", [
      r"Câu a: islands là danh từ đếm được số nhiều ⇒ dùng <i>many</i>.",
      r"Câu b: water là danh từ không đếm được ⇒ dùng <i>a little</i>.",
      r"Vậy: a) <i>many</i>; b) <i>a little</i>."])]),
  ]),
 U(r"Must và mustn't", [
   r"<b>must + V</b>: phải làm (bắt buộc, cần thiết). <b>mustn't + V</b>: không được làm (cấm).",
   r"Ví dụ: <i>You must bring a map. You mustn't litter in the cave.</i> Must dùng chung cho mọi ngôi, sau must là động từ nguyên thể.",
  ], S(360, 100, two("must", "bắt buộc ✔", "mustn't", "cấm ✘"), cap="must / mustn't"),
  [(r"Viết lời khuyên – nội quy với must/mustn't", r"Việc cần làm ⇒ must; việc bị cấm ⇒ mustn't; động từ sau luôn ở dạng nguyên thể.",
    [(r"Viết nội quy khi tham quan hang động: mang đèn pin (cần); chạm vào thạch nhũ (cấm).", [
      r"Mang đèn pin là việc cần làm ⇒ <i>You must bring a torch.</i>",
      r"Chạm vào thạch nhũ là việc bị cấm ⇒ <i>You mustn't touch the stalactites.</i>",
      r"Vậy hai nội quy: <i>You must bring a torch. You mustn't touch the stalactites.</i>"])]),
  ]),
 ]),
CH(r"Unit 6. Our Tet Holiday", [
  r"Chủ đề: phong tục ngày Tết, việc nên và không nên làm.",
  r"Ngữ pháp: <b>should / shouldn't</b>; <b>some / any</b>.",
  r"Phát âm: /ʃ/ và /s/.",
 ], [
 U(r"Should và shouldn't", [
   r"<b>should + V</b>: nên làm (lời khuyên); <b>shouldn't + V</b>: không nên làm.",
   r"Ví dụ: <i>We should clean the house before Tet. Children shouldn't break things at Tet.</i>",
   r"Hỏi ý kiến: <i>Should I…?</i> – <i>Yes, you should. / No, you shouldn't.</i>",
  ], S(360, 100, two("should", "nên làm", "shouldn't", "không nên làm"), cap="Lời khuyên với should"),
  [(r"Cho lời khuyên ngày Tết", r"Việc tốt, mang may mắn ⇒ should; việc kiêng kị ⇒ shouldn't.",
    [(r"Viết lời khuyên: thăm ông bà; cãi nhau trong ngày Tết.", [
      r"Thăm ông bà là việc nên làm ⇒ <i>We should visit our grandparents.</i>",
      r"Cãi nhau là việc không nên làm ⇒ <i>We shouldn't argue at Tet.</i>",
      r"Vậy: <i>We should visit our grandparents. We shouldn't argue at Tet.</i>"])]),
  ]),
 U(r"Some và any", [
   r"<b>some</b>: dùng trong câu <b>khẳng định</b> và lời mời, đề nghị (<i>Would you like some banh chung?</i>).",
   r"<b>any</b>: dùng trong câu <b>phủ định</b> và <b>câu hỏi</b> (<i>We don't have any flowers. Are there any sweets?</i>).",
   r"Cả hai đi với danh từ đếm được số nhiều và danh từ không đếm được.",
  ], S(360, 100, two("some", "khẳng định, lời mời", "any", "phủ định, câu hỏi"), cap="Phân biệt some / any"),
  [(r"Điền some hoặc any", r"Xác định loại câu: khẳng định/lời mời ⇒ some; phủ định/nghi vấn ⇒ any.",
    [(r"Điền some/any: <i>a) There are ___ peach flowers in the vase. b) Is there ___ lucky money left? c) Would you like ___ tea?</i>", [
      r"Câu a là câu khẳng định ⇒ <i>some</i>.",
      r"Câu b là câu hỏi ⇒ <i>any</i>.",
      r"Câu c là lời mời ⇒ dùng <i>some</i> dù là câu hỏi.",
      r"Vậy: a) some; b) any; c) some."])]),
  ]),
 ]),
CH(r"Unit 7. Television", [
  r"Chủ đề: chương trình truyền hình, kênh, nhân vật hoạt hình.",
  r"Ngữ pháp: <b>từ để hỏi (Wh-questions)</b>; <b>liên từ and, but, so, because, although</b>.",
  r"Phát âm: /θ/ và /ð/.",
 ], [
 U(r"Từ để hỏi (Wh-questions)", [
   r"<b>What</b> (cái gì), <b>Who</b> (ai), <b>Where</b> (ở đâu), <b>When</b> (khi nào), <b>Why</b> (tại sao), <b>How</b> (như thế nào), <b>How often</b> (bao lâu một lần), <b>How many</b> (bao nhiêu).",
   r"Cấu trúc: <b>Wh- + trợ động từ + S + V?</b> <i>What time does the programme start?</i>",
  ], S(360, 120, tree("Wh-questions", [("What", "cái gì"), ("When", "khi nào"), ("Why", "tại sao")]), cap="Một số từ để hỏi"),
  [(r"Đặt câu hỏi cho phần gạch chân", r"Xác định thông tin cần hỏi (người, nơi chốn, thời gian, lí do…) → chọn từ để hỏi → thêm trợ động từ phù hợp.",
    [(r"Đặt câu hỏi cho phần in nghiêng: <i>The cartoon starts <u>at 7 p.m.</u></i>", [
      r"Thông tin “at 7 p.m.” là thời gian ⇒ dùng <i>What time</i> (hoặc When).",
      r"Động từ “starts” ở hiện tại đơn, ngôi thứ ba số ít ⇒ trợ động từ <i>does</i>, động từ về nguyên thể start.",
      r"Vậy câu hỏi là: <i>What time does the cartoon start?</i>"])]),
  ]),
 U(r"Liên từ (Conjunctions)", [
   r"<b>and</b>: và (bổ sung); <b>but</b>: nhưng (đối lập); <b>so</b>: vì vậy (kết quả); <b>because</b>: bởi vì (nguyên nhân); <b>although</b>: mặc dù.",
   r"Ví dụ: <i>I like cartoons, but my sister likes game shows. It was late, so I went to bed.</i>",
  ], S(360, 100, two("because", "+ nguyên nhân", "so", "+ kết quả"), cap="because chỉ nguyên nhân, so chỉ kết quả"),
  [(r"Nối câu bằng liên từ thích hợp", r"Xét quan hệ ý nghĩa giữa hai vế: bổ sung, đối lập, nguyên nhân hay kết quả.",
    [(r"Nối câu: <i>The film was boring. I turned off the TV.</i>", [
      r"Vế 1 (phim chán) là nguyên nhân, vế 2 (tắt TV) là kết quả.",
      r"Dùng <i>so</i> trước vế kết quả: <i>The film was boring, so I turned off the TV.</i>",
      r"Hoặc dùng <i>because</i> trước vế nguyên nhân: <i>I turned off the TV because the film was boring.</i>",
      r"Vậy có thể nối bằng so hoặc because tuỳ vị trí vế nguyên nhân."])]),
  ]),
 ]),
CH(r"Unit 8. Sports and Games", [
  r"Chủ đề: các môn thể thao, trò chơi, vận động viên nổi tiếng.",
  r"Ngữ pháp: <b>thì quá khứ đơn</b>; <b>câu mệnh lệnh</b>.",
  r"Phát âm: /e/ và /æ/.",
 ], [
 U(r"Thì quá khứ đơn (Past simple)", [
   r"Diễn tả hành động <b>đã xảy ra và kết thúc trong quá khứ</b> (yesterday, last week, ago, in 2020).",
   r"Động từ to be: <b>was</b> (I/he/she/it), <b>were</b> (you/we/they). Động từ thường: <b>V-ed</b> hoặc cột 2 bất quy tắc (go → went, play → played).",
   r"Phủ định/nghi vấn: <b>didn't + V</b>; <b>Did + S + V?</b>",
  ], S(360, 110, timeline([("last week", "đã xong"), ("now", ""), ("next week", "")], 0), cap="Quá khứ đơn: việc đã kết thúc"),
  [(r"Chia động từ ở quá khứ đơn", r"Có dấu hiệu quá khứ ⇒ động từ thêm -ed hoặc dùng dạng bất quy tắc; phủ định dùng didn't + V nguyên thể.",
    [(r"Chia động từ: <i>Last Sunday, we (go) swimming. Nam (not win) the match yesterday.</i>", [
      r"Câu 1 có “Last Sunday” ⇒ quá khứ đơn; go là bất quy tắc ⇒ <i>went</i>.",
      r"Câu 2 có “yesterday” ⇒ phủ định quá khứ: <i>didn't</i> + động từ nguyên thể ⇒ <i>didn't win</i>.",
      r"Vậy: <i>Last Sunday, we went swimming. Nam didn't win the match yesterday.</i>"])]),
  ]),
 U(r"Câu mệnh lệnh (Imperatives)", [
   r"Dùng để ra lệnh, hướng dẫn, khuyên bảo: <b>V (nguyên thể) + …</b>: <i>Warm up before you swim.</i>",
   r"Phủ định: <b>Don't + V</b>: <i>Don't run near the pool.</i>",
  ], S(360, 100, two("V …", "Warm up!", "Don't + V …", "Don't run!"), cap="Câu mệnh lệnh khẳng định và phủ định"),
  [(r"Viết câu mệnh lệnh", r"Bắt đầu câu bằng động từ nguyên thể (khẳng định) hoặc Don't + động từ (phủ định); không có chủ ngữ.",
    [(r"Viết nội quy phòng tập: mang giày thể thao; ăn uống trong phòng tập (cấm).", [
      r"Yêu cầu nên làm ⇒ câu khẳng định: <i>Wear trainers.</i>",
      r"Việc bị cấm ⇒ câu phủ định: <i>Don't eat or drink in the gym.</i>",
      r"Vậy: <i>Wear trainers. Don't eat or drink in the gym.</i>"])]),
  ]),
 ]),
CH(r"Unit 9. Cities of the World", [
  r"Chủ đề: các thành phố, địa danh nổi tiếng thế giới.",
  r"Ngữ pháp: <b>so sánh nhất của tính từ</b>; <b>tính từ và đại từ sở hữu</b>.",
  r"Phát âm: /əʊ/ và /aʊ/.",
 ], [
 U(r"So sánh nhất của tính từ (Superlative adjectives)", [
   r"Tính từ ngắn: <b>the + adj-est</b>: <i>Tokyo is the biggest city in Japan.</i>",
   r"Tính từ dài: <b>the most + adj</b>: <i>Paris is the most romantic city.</i>",
   r"Bất quy tắc: good → <b>the best</b>, bad → <b>the worst</b>, far → <b>the farthest</b>.",
  ], S(360, 120, *[R(70 + i * 90, 100 - h, 50, h, "s f1" if i == 2 else "s f2", 3) for i, h in enumerate([30, 50, 80])], T(95, 115, "big", "t sm"), T(185, 115, "bigger", "t sm"), T(275, 115, "the biggest", "t sm a"), cap="big – bigger – the biggest"),
  [(r"Viết câu so sánh nhất", r"Tính từ ngắn thêm -est, dài dùng the most; luôn có the; thường kèm in/of + nơi chốn, nhóm.",
    [(r"Viết câu: <i>a) London / old / city / I have visited b) This / interesting / museum / in the city</i>", [
      r"Câu a: old là tính từ ngắn ⇒ <i>the oldest</i>: <i>London is the oldest city I have visited.</i>",
      r"Câu b: interesting là tính từ dài ⇒ <i>the most interesting</i>: <i>This is the most interesting museum in the city.</i>",
      r"Vậy: the oldest; the most interesting."])]),
  ]),
 U(r"Tính từ sở hữu và đại từ sở hữu", [
   r"Tính từ sở hữu đứng <b>trước danh từ</b>: my, your, his, her, its, our, their (<i>This is my city.</i>).",
   r"Đại từ sở hữu <b>thay cho tính từ sở hữu + danh từ</b>: mine, yours, his, hers, ours, theirs (<i>This book is mine.</i>).",
  ], S(360, 130, table(30, 10, [["Chủ ngữ", "Tính từ SH", "Đại từ SH"], ["I", "my", "mine"], ["she", "her", "hers"], ["they", "their", "theirs"]], [90, 100, 110]), cap="Bảng tính từ và đại từ sở hữu"),
  [(r"Chọn tính từ hay đại từ sở hữu", r"Sau chỗ trống có danh từ ⇒ tính từ sở hữu; không có danh từ ⇒ đại từ sở hữu.",
    [(r"Chọn đúng: <i>a) Is this (your / yours) map? b) No, it isn't (my / mine). It's (her / hers).</i>", [
      r"Câu a: sau chỗ trống có danh từ “map” ⇒ tính từ sở hữu <i>your</i>.",
      r"Câu b: sau chỗ trống không có danh từ ⇒ đại từ sở hữu <i>mine</i> và <i>hers</i>.",
      r"Vậy: a) your; b) mine, hers."])]),
  ]),
 ]),
CH(r"Unit 10. Our Houses in the Future", [
  r"Chủ đề: các kiểu nhà tương lai, thiết bị thông minh.",
  r"Ngữ pháp: <b>thì tương lai đơn (will)</b>; <b>might</b> chỉ khả năng.",
  r"Phát âm: trọng âm từ hai âm tiết.",
 ], [
 U(r"Thì tương lai đơn (will) và might", [
   r"<b>will + V</b>: dự đoán chắc chắn về tương lai: <i>Our house will have a robot.</i> Phủ định: <b>won't + V</b>.",
   r"<b>might + V</b>: có thể (khả năng thấp hơn will): <i>We might live on the Moon.</i>",
   r"Dấu hiệu: in the future, tomorrow, next year, in 2050.",
  ], S(360, 110, timeline([("now", ""), ("2030", ""), ("in the future", "will / might")], 2), cap="Dự đoán tương lai"),
  [(r"Dùng will hay might", r"Dự đoán chắc chắn ⇒ will; chỉ là khả năng, không chắc ⇒ might; sau cả hai là động từ nguyên thể.",
    [(r"Viết câu: <i>a) (chắc chắn) houses / have / solar panels b) (không chắc) we / travel / by flying car</i>", [
      r"Câu a là dự đoán chắc chắn ⇒ <i>will</i>: <i>Houses will have solar panels.</i>",
      r"Câu b chỉ là khả năng ⇒ <i>might</i>: <i>We might travel by flying car.</i>",
      r"Vậy: a) will have; b) might travel."])]),
  ]),
 ]),
CH(r"Unit 11. Our Greener World", [
  r"Chủ đề: bảo vệ môi trường, quy tắc 3R (Reduce – Reuse – Recycle).",
  r"Ngữ pháp: <b>mạo từ a, an, the</b>; <b>câu điều kiện loại 1</b>.",
  r"Phát âm: /æ/ và /ɑː/.",
 ], [
 U(r"Câu điều kiện loại 1 (First conditional)", [
   r"Diễn tả điều <b>có thể xảy ra</b> ở hiện tại hoặc tương lai nếu điều kiện được đáp ứng.",
   r"Cấu trúc: <b>If + S + V (hiện tại đơn), S + will + V</b>. Ví dụ: <i>If we recycle paper, we will save trees.</i>",
   r"Mệnh đề If có thể đứng sau; khi đứng đầu câu thì có dấu phẩy.",
  ], S(360, 100, boxes([("If + hiện tại đơn", "điều kiện"), ("will + V", "kết quả")], y=28, w=150, gap=20), cap="Cấu trúc câu điều kiện loại 1"),
  [(r"Chia động từ trong câu điều kiện loại 1", r"Mệnh đề có If chia hiện tại đơn; mệnh đề chính dùng will + V nguyên thể.",
    [(r"Chia động từ: <i>If you (use) reusable bags, there (be) less plastic waste.</i>", [
      r"Mệnh đề If chia hiện tại đơn, chủ ngữ “you” ⇒ <i>use</i>.",
      r"Mệnh đề chính dùng will + nguyên thể ⇒ <i>will be</i>.",
      r"Vậy: <i>If you use reusable bags, there will be less plastic waste.</i>"])]),
  ]),
 U(r"Mạo từ a, an, the", [
   r"<b>a</b>: trước danh từ số ít bắt đầu bằng <b>phụ âm</b> (a bottle, a university). <b>an</b>: trước <b>nguyên âm</b> (an apple, an hour).",
   r"<b>the</b>: khi danh từ đã được nhắc đến, xác định, hoặc là duy nhất (the Earth, the sun).",
   r"Lưu ý: chọn a/an theo <b>âm</b> đầu tiên, không theo chữ cái (an hour, a uniform).",
  ], S(360, 100, *[R(20 + i * 115, 30, 100, 44, ("s f1", "s f2", "s")[i], 8) + T(70 + i * 115, 50, w, "t b") + T(70 + i * 115, 66, d, "t sm") for i, (w, d) in enumerate([("a", "phụ âm"), ("an", "nguyên âm"), ("the", "xác định")])], cap="Ba mạo từ"),
  [(r"Điền mạo từ", r"Danh từ chưa xác định, số ít ⇒ a/an (xét âm đầu); đã xác định hoặc duy nhất ⇒ the.",
    [(r"Điền a/an/the: <i>I have ___ old bottle. I use ___ bottle as a flower vase. We must protect ___ Earth.</i>", [
      r"Chỗ 1: “old” bắt đầu bằng nguyên âm /əʊ/, danh từ lần đầu nhắc đến ⇒ <i>an</i>.",
      r"Chỗ 2: chiếc chai đã được nhắc đến ⇒ <i>the</i>.",
      r"Chỗ 3: Trái Đất là duy nhất ⇒ <i>the</i>.",
      r"Vậy: an; the; the."])]),
  ]),
 ]),
CH(r"Unit 12. Robots", [
  r"Chủ đề: các loại robot và việc robot có thể làm.",
  r"Ngữ pháp: <b>could / couldn't</b> (khả năng trong quá khứ); <b>can / can't</b>.",
  r"Phát âm: /ɔɪ/ và /aʊ/.",
 ], [
 U(r"Can, could chỉ khả năng", [
   r"<b>can / can't + V</b>: có thể / không thể làm ở <b>hiện tại</b>: <i>Robots can clean the house.</i>",
   r"<b>could / couldn't + V</b>: có thể / không thể làm trong <b>quá khứ</b>: <i>Ten years ago, robots couldn't talk.</i>",
   r"Hỏi: <i>Can your robot cook? – Yes, it can. / No, it can't.</i>",
  ], S(360, 100, two("could", "khả năng trong quá khứ", "can", "khả năng hiện tại"), cap="could / can"),
  [(r"Dùng can hay could", r"Có dấu hiệu quá khứ (ago, when I was…, last year) ⇒ could/couldn't; hiện tại ⇒ can/can't.",
    [(r"Điền can/could: <i>a) When I was five, I ___ swim. b) Now my robot ___ water the plants.</i>", [
      r"Câu a có “When I was five” ⇒ quá khứ ⇒ <i>could</i>.",
      r"Câu b có “Now” ⇒ hiện tại ⇒ <i>can</i>.",
      r"Vậy: a) could; b) can."])]),
  ]),
 ]),
]

G = {"6": G6}
