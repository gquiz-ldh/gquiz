# Sổ tay Tiếng Anh 9 (Global Success – Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
from ks_van6 import boxes, tree
SUBJ = "Tiếng Anh"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def two(a, a2, b, b2, w=160):
    """hai khung so sánh cạnh nhau"""
    x1 = 180 - w - 10; x2 = 190
    return (R(x1, 25, w, 60, "s f1", 8) + T(x1 + w / 2, 48, a, "t b") + T(x1 + w / 2, 70, a2, "t sm")
            + R(x2, 25, w, 60, "s f2", 8) + T(x2 + w / 2, 48, b, "t b") + T(x2 + w / 2, 70, b2, "t sm"))

def timeline(labels, mark):
    """trục thời gian 3 mốc; mark là chỉ số được tô"""
    out = Ar(20, 60, 345, 60, "s")
    for i, (t, sub) in enumerate(labels):
        x = 60 + i * 120
        out += C(x, 60, 7, "s f1" if i == mark else "s") + T(x, 40, t, "t b" if i == mark else "t sm") + T(x, 88, sub, "t sm")
    return out

G9 = [
# ---------------------------------------------------------------- Unit 1
CH(r"Unit 1. Local Community", [
  r"Chủ đề: cộng đồng địa phương – người làm dịch vụ (firefighter, delivery person…), làng nghề, đặc sản, cơ sở vật chất công cộng.",
  r"Ngữ pháp: <b>từ để hỏi + to V</b> (what to do, how to get there); <b>cụm động từ</b> (phrasal verbs).",
  r"Kĩ năng: giới thiệu một nghề thủ công/ địa điểm ở địa phương; viết đoạn văn về vấn đề của cộng đồng.",
 ], [
 U(r"Từ để hỏi + động từ nguyên thể có to (Question words + to-infinitive)", [
   r"Cấu trúc <b>what / where / when / how / who / which + to V</b> dùng thay cho một mệnh đề có <i>should / can</i>, giúp câu ngắn gọn. Ví dụ: <i>I don't know where to buy this pottery.</i> = <i>I don't know where I can buy this pottery.</i>",
   r"Thường đứng sau các động từ: <b>know, ask, wonder, decide, tell (sb), show (sb), explain, learn, remember, forget</b>. Ví dụ: <i>Can you tell me how to get to the craft village?</i>",
   r"Có thể dùng <b>what / which + danh từ + to V</b>: <i>We couldn't decide which bus to take.</i>",
   r"Lưu ý: <b>why</b> thường <b>không</b> dùng với to V (không nói <i>*why to go</i>). Chỉ dùng cấu trúc này khi chủ ngữ của hành động trùng với chủ ngữ câu (hoặc là người được nói tới).",
  ], S(360, 110, boxes([("know", "động từ"), ("how", "từ để hỏi"), ("to get there", "to V")], y=24, w=106, gap=16), T(180, 96, "I don't know how to get there.", "t it"), cap="Động từ + từ để hỏi + to V"),
  [(r"Viết lại câu dùng từ để hỏi + to V", r"Tìm mệnh đề “từ để hỏi + S + should/can + V” ⇒ bỏ chủ ngữ và should/can, thay bằng <b>to V</b>.",
    [(r"Viết lại: <i>a) She didn't know what she should say. b) Please show me how I can make a paper fan.</i>", [
      r"Câu a: “what she should say” ⇒ bỏ <i>she should</i>, còn <i>what to say</i>.",
      r"Câu b: “how I can make” ⇒ <i>how to make</i>.",
      r"Vậy: a) <i>She didn't know what to say.</i> b) <i>Please show me how to make a paper fan.</i>"])]),
   (r"Chọn từ để hỏi phù hợp", r"Dựa vào nghĩa: nơi chốn ⇒ where; thời gian ⇒ when; cách thức ⇒ how; vật/ việc ⇒ what; lựa chọn trong số đã biết ⇒ which; người ⇒ who.",
    [(r"Điền từ: <i>I'm not sure ___ to visit first: the museum or the market. – Ask the guide ___ to meet tomorrow (8 a.m.?).</i>", [
      r"Câu 1: lựa chọn giữa hai địa điểm đã nêu ⇒ <i>which</i>.",
      r"Câu 2: hỏi về thời gian gặp ⇒ <i>when</i>.",
      r"Vậy: <i>which to visit</i>; <i>when to meet</i>."])]),
  ]),
 U(r"Cụm động từ và từ vựng cộng đồng (Phrasal verbs)", [
   r"Cụm động từ = <b>động từ + tiểu từ</b> (giới từ/ trạng từ), nghĩa thường khác nghĩa động từ gốc. Ví dụ: <i>look after</i> (chăm sóc), <i>set up</i> (thành lập), <i>pass down</i> (truyền lại), <i>close down</i> (đóng cửa hẳn), <i>find out</i> (tìm ra), <i>take care of</i> (chăm sóc), <i>come back</i> (quay lại).",
   r"Một số cụm động từ <b>tách được</b>: tân ngữ là danh từ đứng sau hoặc giữa (<i>set up a club / set a club up</i>); tân ngữ là <b>đại từ</b> bắt buộc đứng giữa: <i>set it up</i> (không nói <i>*set up it</i>).",
   r"Từ vựng chủ đề: <i>artisan</i> (thợ thủ công), <i>craft village</i> (làng nghề), <i>handicraft</i> (đồ thủ công), <i>local speciality</i> (đặc sản), <i>community helper</i> (người phục vụ cộng đồng), <i>facility</i> (cơ sở vật chất), <i>garbage collector, firefighter, police officer</i>.",
   r"Ví dụ: <i>The skills of making conical hats are passed down from generation to generation.</i>",
  ], S(330, 172, table(15, 12, [["Phrasal verb", "Nghĩa"], ["set up", "thành lập"], ["pass down", "truyền lại (đời sau)"], ["look after", "chăm sóc"], ["close down", "đóng cửa (hẳn)"], ["find out", "tìm ra, phát hiện"]], [130, 170], rh=25), cap="Một số cụm động từ trong Unit 1"),
  [(r"Chọn cụm động từ phù hợp", r"Đọc câu, xác định nghĩa cần diễn đạt rồi chọn cụm động từ; chia động từ theo thì và chủ ngữ; đặt đại từ tân ngữ vào giữa nếu có.",
    [(r"Điền dạng đúng của <i>pass down, close down, set up</i>: <i>a) The old cinema ___ last year. b) My grandfather ___ this skill to my father. c) They want to ___ a reading club, so they need help to ___ it ___.</i>", [
      r"Câu a: rạp chiếu phim ngừng hoạt động, “last year” ⇒ quá khứ: <i>closed down</i>.",
      r"Câu b: truyền lại kĩ năng (quá khứ) ⇒ <i>passed down</i>.",
      r"Câu c: thành lập câu lạc bộ ⇒ <i>set up</i>; tân ngữ đại từ “it” đứng giữa ⇒ <i>set it up</i>.",
      r"Vậy: a) closed down; b) passed down; c) set up – set it up."])]),
  ]),
 ]),
# ---------------------------------------------------------------- Unit 2
CH(r"Unit 2. City Life", [
  r"Chủ đề: cuộc sống đô thị – ưu điểm (tiện nghi, giải trí) và vấn đề (tắc đường, ô nhiễm, đông đúc).",
  r"Ngữ pháp: <b>so sánh kép</b> (double comparatives); ôn so sánh hơn của tính từ/ trạng từ; cụm động từ (tiếp).",
 ], [
 U(r"So sánh kép (Double comparatives)", [
   r"<b>Càng … càng …</b>: <b>The + so sánh hơn + S + V, the + so sánh hơn + S + V</b>. Ví dụ: <i>The bigger the city is, the more crowded it becomes.</i> <i>The more you practise, the better you speak.</i>",
   r"<b>Ngày càng …</b>: <b>so sánh hơn + and + so sánh hơn</b>. Tính từ ngắn: <i>hotter and hotter</i>; tính từ dài: <b>more and more + adj</b>: <i>The city is getting more and more crowded.</i>",
   r"Nhắc lại so sánh hơn: tính từ/ trạng từ ngắn thêm <b>-er</b> (fast → faster, big → bigger, busy → busier); dài dùng <b>more</b> (more modern, more slowly). Bất quy tắc: good/well → <b>better</b>, bad/badly → <b>worse</b>, much/many → <b>more</b>, little → <b>less</b>.",
   r"Lưu ý hay nhầm: ở vế “the more”, nếu đi kèm danh từ thì giữ danh từ ngay sau: <i>The more <b>cars</b> there are, the worse the air becomes.</i>",
  ], S(380, 125, R(10, 20, 170, 56, "s f1", 8), T(95, 42, "The + so sánh hơn ...,", "t b"), T(95, 64, "The bigger the city,", "t sm"),
       R(200, 20, 170, 56, "s f2", 8), T(285, 42, "the + so sánh hơn ...", "t b"), T(285, 64, "the busier the life.", "t sm"),
       Ar(180, 48, 200, 48), T(190, 106, "hotter and hotter / more and more crowded = ngày càng ...", "t sm a"), cap="Hai dạng so sánh kép"),
  [(r"Viết câu “càng … càng …”", r"Chuyển mỗi vế về dạng so sánh hơn, đưa lên đầu sau “the”, giữ nguyên trật tự S + V còn lại; hai vế ngăn bởi dấu phẩy.",
    [(r"Kết hợp: <i>The streets are crowded. Traffic jams are serious.</i> (càng đông thì tắc càng nghiêm trọng)", [
      r"Vế 1: crowded (dài) ⇒ <i>the more crowded the streets are</i>.",
      r"Vế 2: serious (dài) ⇒ <i>the more serious traffic jams are</i>.",
      r"Vậy: <i>The more crowded the streets are, the more serious traffic jams are.</i>"])]),
   (r"Diễn tả “ngày càng …”", r"Tính từ ngắn: adj-er and adj-er; tính từ dài: more and more + adj; thường dùng với get/become ở thì tiếp diễn.",
    [(r"Hoàn thành: <i>a) Life in cities is getting (expensive). b) Buildings in Ha Noi are becoming (tall).</i>", [
      r"Câu a: expensive là tính từ dài ⇒ <i>more and more expensive</i>.",
      r"Câu b: tall là tính từ ngắn ⇒ <i>taller and taller</i>.",
      r"Vậy: a) more and more expensive; b) taller and taller."])]),
  ]),
 U(r"Từ vựng cuộc sống đô thị và cụm động từ (tiếp)", [
   r"Ưu điểm: <i>convenient</i> (tiện lợi), <i>entertainment</i> (giải trí), <i>public transport / metro / sky train</i>, <i>skyscraper</i> (nhà chọc trời), <i>shopping mall</i>, <i>job opportunities</i>.",
   r"Vấn đề: <i>traffic jam / congestion</i> (tắc đường), <i>pollution</i>, <i>noise</i>, <i>crowded / packed</i> (đông nghẹt), <i>cost of living</i> (chi phí sinh hoạt), <i>rush hour</i> (giờ cao điểm).",
   r"Cụm động từ: <i>get around</i> (đi lại), <i>put up with</i> (chịu đựng), <i>cut down on</i> (cắt giảm), <i>turn down</i> (từ chối/ vặn nhỏ), <i>go on</i> (tiếp tục), <i>hang out</i> (đi chơi). Ví dụ: <i>I can't put up with the noise in the city centre.</i>",
   r"Cụm động từ ba thành phần (put up with, cut down on) <b>không tách</b>: <i>put up with it</i>.",
  ], S(360, 120, tree("City life", [("Pros", "convenient, mall"), ("Cons", "traffic jam, noise"), ("Get around", "metro, bus")], w=110), cap="Sơ đồ từ vựng: ưu – nhược – đi lại"),
  [(r"Chọn từ đúng theo ngữ cảnh", r"Đọc cả câu để biết sắc thái tích cực/ tiêu cực, rồi chọn từ/ cụm từ hợp nghĩa và đúng loại từ.",
    [(r"Chọn: <i>a) It takes an hour to drive home during (rush hour / skyscraper). b) We should (cut down on / get around) using private cars.</i>", [
      r"Câu a: thời điểm lái xe lâu ⇒ <i>rush hour</i> (giờ cao điểm).",
      r"Câu b: nên giảm sử dụng xe riêng ⇒ <i>cut down on</i>.",
      r"Vậy: a) rush hour; b) cut down on."])]),
  ]),
 ]),
# ---------------------------------------------------------------- Unit 3
CH(r"Unit 3. Healthy Living for Teens", [
  r"Chủ đề: lối sống lành mạnh cho tuổi teen – quản lí thời gian, giảm căng thẳng, ngủ đủ, ăn uống cân bằng.",
  r"Ngữ pháp: <b>động từ khuyết thiếu trong câu điều kiện loại 1</b> (can, may, might, must, should thay cho will).",
 ], [
 U(r"Câu điều kiện loại 1 với động từ khuyết thiếu", [
   r"Câu điều kiện loại 1 diễn tả điều <b>có thể xảy ra</b> ở hiện tại/ tương lai: <b>If + S + V (hiện tại đơn), S + will + V</b>. Ví dụ: <i>If you sleep late, you will feel tired.</i>",
   r"Có thể thay <b>will</b> bằng động từ khuyết thiếu: <b>can</b> (khả năng/ cho phép), <b>may / might</b> (có lẽ, khả năng thấp hơn), <b>must</b> (bắt buộc), <b>should</b> (lời khuyên). Ví dụ: <i>If you feel stressed, you should talk to someone. If you finish early, you can play games.</i>",
   r"Sau động từ khuyết thiếu luôn là <b>động từ nguyên thể không to</b>; động từ khuyết thiếu không chia theo ngôi (<i>he can</i>, không <i>*he cans</i>).",
   r"Mệnh đề <i>If</i> đứng đầu thì có dấu phẩy; đứng sau thì không: <i>You might get sick if you don't eat well.</i>",
  ], S(360, 120, boxes([("If + S + V(s/es)", "hiện tại đơn"), ("S + can/should + V", "will / modal")], y=22, w=160, gap=20), T(180, 100, "If you eat well, you can stay healthy.", "t it"), cap="Câu điều kiện loại 1 – vế chính dùng will hoặc modal"),
  [(r"Chọn động từ khuyết thiếu phù hợp", r"Xác định ý của vế chính: lời khuyên ⇒ should; bắt buộc ⇒ must; khả năng/ được phép ⇒ can; có lẽ ⇒ may/might.",
    [(r"Chọn: <i>a) If you want to lose weight, you (should / can't) eat less fast food. b) If it rains, we (might / must) cancel the picnic.</i>", [
      r"Câu a: lời khuyên để giảm cân ⇒ <i>should</i>.",
      r"Câu b: việc huỷ dã ngoại chỉ là khả năng, chưa chắc ⇒ <i>might</i>.",
      r"Vậy: a) should; b) might."])]),
   (r"Chia động từ trong câu điều kiện loại 1", r"Vế If: hiện tại đơn (chủ ngữ số ít thêm -s/es); vế chính: will/modal + V nguyên thể.",
    [(r"Chia động từ: <i>If Nam (not go) to bed early, he (may/feel) sleepy in class.</i>", [
      r"Vế If: chủ ngữ “Nam” số ít, phủ định hiện tại đơn ⇒ <i>doesn't go</i>.",
      r"Vế chính: may + V nguyên thể ⇒ <i>may feel</i>.",
      r"Vậy: <i>If Nam doesn't go to bed early, he may feel sleepy in class.</i>"])]),
  ]),
 U(r"Từ vựng sống khoẻ và lời khuyên", [
   r"Từ vựng: <i>balanced diet</i> (chế độ ăn cân bằng), <i>stress / stressed</i>, <i>pressure</i> (áp lực), <i>deadline</i>, <i>time management</i>, <i>prioritise</i> (ưu tiên), <i>well-balanced</i>, <i>mental health</i>, <i>physical activity</i>, <i>counsellor</i> (người tư vấn).",
   r"Cách đưa lời khuyên: <b>should / shouldn't + V</b>; <b>It's a good idea to + V</b>; <b>Why don't you + V?</b>; <b>Try + V-ing</b>. Ví dụ: <i>You shouldn't use your phone before bedtime.</i>",
   r"Tuổi teen nên ngủ khoảng 8–10 giờ mỗi đêm, vận động ít nhất 60 phút mỗi ngày, hạn chế thời gian dùng màn hình để giải trí.",
  ], S(360, 150, bars(40, 120, 290, 90, [9, 7, 2, 1, 2], ["sleep", "school", "homework", "exercise", "screen"], vmax=10), T(20, 22, "hours", "t sm", "start"), cap="Một ngày cân bằng của học sinh (số giờ, minh hoạ)"),
  [(r"Viết lời khuyên cho vấn đề sức khoẻ", r"Đọc vấn đề ⇒ nêu nguyên nhân ⇒ dùng should/shouldn't hoặc câu điều kiện loại 1 để khuyên.",
    [(r"Bạn em nói: <i>“I always feel tired in the morning because I play games until midnight.”</i> Hãy viết hai lời khuyên.", [
      r"Nguyên nhân: thức khuya chơi game ⇒ thiếu ngủ.",
      r"Lời khuyên 1 (should): <i>You should go to bed before 10 p.m.</i>",
      r"Lời khuyên 2 (điều kiện loại 1): <i>If you stop playing games late, you can feel more energetic.</i>",
      r"Vậy hai lời khuyên: <i>You should go to bed before 10 p.m.</i> và <i>If you stop playing games late, you can feel more energetic.</i>"])]),
  ]),
 ]),
# ---------------------------------------------------------------- Unit 4
CH(r"Unit 4. Remembering the Past", [
  r"Chủ đề: kí ức xưa, di sản, phong tục và nếp sống ngày trước (thời ông bà).",
  r"Ngữ pháp: <b>thì quá khứ tiếp diễn</b>; câu ước <b>wish + quá khứ đơn</b> (ước cho hiện tại).",
 ], [
 U(r"Thì quá khứ tiếp diễn (Past continuous)", [
   r"Cấu trúc: <b>S + was/were + V-ing</b>. Phủ định: <b>wasn't/weren't + V-ing</b>. Nghi vấn: <b>Was/Were + S + V-ing?</b> (I/he/she/it → was; you/we/they → were).",
   r"Cách dùng 1: hành động <b>đang diễn ra tại một thời điểm</b> xác định trong quá khứ: <i>At 8 p.m. yesterday, my grandma was telling us old stories.</i>",
   r"Cách dùng 2: hành động đang diễn ra thì <b>hành động khác xen vào</b> (quá khứ đơn), thường với <b>when / while</b>: <i>We were having dinner when the power went out.</i> Cách dùng 3: hai hành động <b>song song</b>: <i>While I was reading, my brother was playing.</i>",
   r"Hay nhầm: hành động ngắn, xen vào dùng quá khứ đơn; hành động dài, nền dùng quá khứ tiếp diễn. Sau <i>while</i> thường là quá khứ tiếp diễn.",
  ], S(380, 120, Ar(15, 70, 365, 70, "s"), R(60, 58, 220, 24, "s f1", 6), T(170, 75, "was having dinner (dài)", "t sm"), L(200, 30, 200, 58, "s a"), D(200, 30, "dot"), T(200, 22, "the power went out", "t sm a"), T(60, 100, "past", "t sm"), T(340, 100, "now", "t sm"), cap="Hành động đang diễn ra bị một hành động khác xen vào"),
  [(r"Chia động từ: quá khứ đơn hay quá khứ tiếp diễn", r"Tìm hành động dài (nền) ⇒ was/were + V-ing; hành động ngắn xen vào ⇒ V-ed/ cột 2. Sau while ⇒ thường V-ing; sau when ⇒ thường quá khứ đơn.",
    [(r"Chia động từ: <i>a) While my father (repair) the radio, my mother (cook). b) I (walk) in the old market when I (meet) my teacher.</i>", [
      r"Câu a: hai hành động song song ⇒ cả hai quá khứ tiếp diễn: <i>was repairing … was cooking</i>.",
      r"Câu b: “walk” là hành động nền ⇒ <i>was walking</i>; “meet” xen vào ⇒ <i>met</i>.",
      r"Vậy: a) was repairing – was cooking; b) was walking – met."])]),
  ]),
 U(r"Câu ước cho hiện tại (wish + past simple)", [
   r"Dùng để ước một điều <b>trái với thực tế ở hiện tại</b>: <b>S + wish(es) + S + V (quá khứ đơn)</b>. Ví dụ: <i>I wish I lived in the countryside.</i> (thực tế: tôi không sống ở nông thôn).",
   r"Với động từ to be, dùng <b>were</b> cho mọi chủ ngữ (trang trọng): <i>I wish I were taller.</i> Có thể dùng <b>could + V</b>: <i>I wish I could play the đàn bầu.</i>",
   r"Cách lùi thì: thực tế khẳng định ⇒ ước phủ định và ngược lại: <i>I don't have time.</i> ⇒ <i>I wish I had time.</i>; <i>He is busy.</i> ⇒ <i>I wish he weren't busy.</i>",
  ], S(360, 110, two("Thực tế (hiện tại)", "I don't know the story.", "Ước (lùi một thì)", "I wish I knew the story."), Ar(170, 55, 190, 55), cap="wish + quá khứ đơn: ước điều trái hiện tại"),
  [(r"Viết câu ước từ tình huống thực tế", r"Giữ chủ ngữ, lùi động từ một thì (hiện tại → quá khứ, can → could, am/is/are → were) và đảo khẳng định ↔ phủ định.",
    [(r"Viết câu ước: <i>a) I can't visit my grandparents often. b) Our town doesn't have a museum.</i>", [
      r"Câu a: can't ⇒ ước <i>could</i>: <i>I wish I could visit my grandparents often.</i>",
      r"Câu b: doesn't have ⇒ ước <i>had</i>: <i>I wish our town had a museum.</i>",
      r"Vậy: a) <i>I wish I could visit my grandparents often.</i> b) <i>I wish our town had a museum.</i>"])]),
  ]),
 ]),
# ---------------------------------------------------------------- Unit 5
CH(r"Unit 5. Our Experiences", [
  r"Chủ đề: những trải nghiệm đáng nhớ (lần đầu làm việc gì, chuyến đi, hoạt động mới).",
  r"Ngữ pháp: <b>thì hiện tại hoàn thành</b> để nói về trải nghiệm; phân biệt với quá khứ đơn.",
 ], [
 U(r"Thì hiện tại hoàn thành (Present perfect) – nói về trải nghiệm", [
   r"Cấu trúc: <b>S + have/has + V3 (V-ed)</b>. Phủ định: <b>haven't/hasn't + V3</b>. Nghi vấn: <b>Have/Has + S + V3?</b>",
   r"Dùng để nói về <b>trải nghiệm</b> đến nay, không nêu thời điểm: <i>Have you ever tried paragliding? – No, I've never tried it.</i>; hành động vừa xảy ra (<b>just</b>), đã/chưa (<b>already, yet</b>), kéo dài đến hiện tại (<b>for, since</b>).",
   r"<b>for</b> + khoảng thời gian (for three years); <b>since</b> + mốc thời gian (since 2020). <b>ever</b> dùng trong câu hỏi; <b>never</b> mang nghĩa phủ định. <i>It's the first time I have seen snow.</i>",
   r"Động từ bất quy tắc cần thuộc: go – went – <b>gone</b>, see – saw – <b>seen</b>, do – did – <b>done</b>, take – took – <b>taken</b>, eat – ate – <b>eaten</b>, be – was/were – <b>been</b>.",
  ], S(380, 115, Ar(15, 60, 365, 60, "s"), R(40, 50, 260, 20, "s f1", 4), C(300, 60, 7, "s a"), T(300, 40, "now", "t b"), T(70, 40, "past (?)", "t sm"), T(170, 90, "I have visited Hue twice.", "t it"), T(325, 90, "kết quả", "t sm"), cap="Hiện tại hoàn thành: trải nghiệm từ quá khứ đến nay"),
  [(r"Hỏi – đáp về trải nghiệm", r"Have/Has + S + ever + V3? Trả lời: Yes, S have/has. (+ chi tiết ở quá khứ đơn) / No, S have/has never + V3.",
    [(r"Đặt câu hỏi với <i>ever</i> và trả lời: <i>Lan / ride / an elephant</i> (Lan đã cưỡi voi năm ngoái).", [
      r"Chủ ngữ Lan số ít ⇒ <i>Has</i>; ride → <i>ridden</i>.",
      r"Câu hỏi: <i>Has Lan ever ridden an elephant?</i>",
      r"Trả lời có kèm thời điểm cụ thể ⇒ chi tiết dùng quá khứ đơn: <i>Yes, she has. She rode one last year.</i>",
      r"Vậy: <i>Has Lan ever ridden an elephant? – Yes, she has. She rode one last year.</i>"])]),
   (r"Hiện tại hoàn thành hay quá khứ đơn", r"Có thời điểm xác định trong quá khứ (yesterday, ago, in 2019, last…) ⇒ quá khứ đơn; trải nghiệm, ever/never, just, already, yet, for/since ⇒ hiện tại hoàn thành.",
    [(r"Chia động từ: <i>a) I (go) to Da Lat three times. b) We (go) there in 2022. c) She (live) here since 2018.</i>", [
      r"Câu a: số lần trải nghiệm đến nay ⇒ <i>have been/gone</i>; nói “đã từng đến” dùng <i>have been</i>.",
      r"Câu b: có “in 2022” ⇒ quá khứ đơn: <i>went</i>.",
      r"Câu c: “since 2018” ⇒ <i>has lived</i>.",
      r"Vậy: a) have been; b) went; c) has lived."])]),
  ]),
 U(r"Từ vựng trải nghiệm và kể lại trải nghiệm", [
   r"Từ vựng: <i>experience</i> (trải nghiệm), <i>memorable / unforgettable</i> (đáng nhớ), <i>embarrassing</i> (ngượng), <i>thrilling / exciting</i>, <i>challenging</i>, <i>volunteer</i>, <i>take part in</i>, <i>overcome</i> (vượt qua), <i>first-hand</i> (trực tiếp).",
   r"Phân biệt tính từ <b>-ed</b> (cảm xúc của người: <i>I was excited.</i>) và <b>-ing</b> (tính chất sự việc: <i>The trip was exciting.</i>).",
   r"Bố cục kể trải nghiệm: <b>Mở</b> (khi nào, ở đâu, với ai) → <b>Diễn biến</b> (dùng quá khứ đơn, first/then/after that) → <b>Kết</b> (cảm xúc, bài học).",
  ], S(360, 100, boxes([("When/Where", "mở đầu"), ("What happened", "diễn biến"), ("Feelings", "cảm nghĩ")], y=24, w=106, gap=16), cap="Ba phần của đoạn kể trải nghiệm"),
  [(r"Tính từ đuôi -ed hay -ing", r"Chủ ngữ là người cảm thấy ⇒ -ed; chủ ngữ là sự vật/ sự việc gây ra cảm xúc ⇒ -ing.",
    [(r"Chọn: <i>a) The first time I gave a speech, I was really (embarrassed / embarrassing). b) Climbing Fansipan was a (thrilled / thrilling) experience.</i>", [
      r"Câu a: chủ ngữ “I” cảm thấy ngượng ⇒ <i>embarrassed</i>.",
      r"Câu b: “experience” là sự việc gây cảm giác ⇒ <i>thrilling</i>.",
      r"Vậy: a) embarrassed; b) thrilling."])]),
  ]),
 ]),
# ---------------------------------------------------------------- Unit 6
CH(r"Unit 6. Vietnamese Lifestyle: Then and Now", [
  r"Chủ đề: lối sống Việt Nam xưa và nay – gia đình nhiều thế hệ, phương tiện, giải trí, ăn uống.",
  r"Ngữ pháp: <b>động từ + to V / V-ing</b>; ôn <b>used to + V</b> để nói thói quen xưa.",
 ], [
 U(r"Động từ + to V và động từ + V-ing", [
   r"Theo sau bởi <b>to V</b>: <b>decide, hope, plan, want, agree, refuse, promise, manage, learn, offer, expect, afford</b>. Ví dụ: <i>My parents decided to move to the city.</i>",
   r"Theo sau bởi <b>V-ing</b>: <b>enjoy, avoid, mind, finish, practise, suggest, keep, miss, consider, imagine, give up</b>. Ví dụ: <i>People avoid using plastic bags now.</i>",
   r"Theo sau bởi cả hai, nghĩa gần như không đổi: <b>like, love, hate, begin, start, continue, prefer</b>. Ví dụ: <i>It started raining / to rain.</i>",
   r"Sau <b>giới từ</b> luôn dùng V-ing: <i>She is interested in learning about the past.</i>",
  ], S(380, 140, table(15, 10, [["+ to V", "+ V-ing", "+ cả hai"], ["decide, hope", "enjoy, avoid", "like, love"], ["want, plan", "mind, finish", "begin, start"], ["agree, refuse", "keep, miss", "hate, prefer"], ["manage, afford", "practise, suggest", "continue"]], [115, 120, 115], rh=24), cap="Phân loại động từ theo dạng động từ đi sau"),
  [(r"Chia dạng đúng của động từ", r"Nhìn động từ chính đứng trước để biết nó đi với to V hay V-ing; nhớ: sau giới từ dùng V-ing.",
    [(r"Chia động từ: <i>a) Many families can afford (buy) a car now. b) My grandpa misses (live) in the village. c) Young people are fond of (eat) out.</i>", [
      r"Câu a: afford + to V ⇒ <i>to buy</i>.",
      r"Câu b: miss + V-ing ⇒ <i>living</i>.",
      r"Câu c: sau giới từ “of” ⇒ <i>eating</i>.",
      r"Vậy: a) to buy; b) living; c) eating."])]),
  ]),
 U(r"Xưa và nay: used to + V", [
   r"<b>used to + V</b>: thói quen/ trạng thái <b>trong quá khứ, nay không còn</b>. Ví dụ: <i>People used to travel by bicycle. Now they use motorbikes.</i>",
   r"Phủ định: <b>didn't use to + V</b>; nghi vấn: <b>Did + S + use to + V?</b> (không có -d sau did).",
   r"Từ vựng: <i>extended family</i> (gia đình nhiều thế hệ), <i>nuclear family</i> (gia đình hạt nhân), <i>tram</i> (xe điện), <i>rationing</i> (thời bao cấp), <i>street vendor</i>, <i>traditional / modern</i>, <i>generation gap</i>.",
   r"Không nhầm với <b>be/get used to + V-ing</b> (quen với): <i>I'm used to getting up early.</i>",
  ], S(360, 110, timeline([("then", "used to + V"), ("now", "present simple"), ("future", "")], 0), cap="Used to: thói quen xưa, nay đã khác"),
  [(r"So sánh xưa và nay", r"Việc trong quá khứ (nay không còn) ⇒ used to + V; việc hiện nay ⇒ hiện tại đơn; phủ định quá khứ ⇒ didn't use to.",
    [(r"Viết hai câu từ gợi ý: <i>then – people / cook / with straw; now – most families / use / gas or electric cookers.</i>", [
      r"Thói quen xưa ⇒ <i>People used to cook with straw.</i>",
      r"Thực tế nay ⇒ hiện tại đơn, chủ ngữ số nhiều: <i>Most families use gas or electric cookers now.</i>",
      r"Vậy: <i>People used to cook with straw. Now most families use gas or electric cookers.</i>"])]),
  ]),
 ]),
# ---------------------------------------------------------------- Unit 7
CH(r"Unit 7. Natural Wonders of the World", [
  r"Chủ đề: kì quan thiên nhiên (Ha Long Bay, Phong Nha – Ke Bang, Grand Canyon, Amazon rainforest…), bảo vệ kì quan.",
  r"Ngữ pháp: <b>câu tường thuật</b> – câu trần thuật và <b>câu hỏi Yes/No</b>.",
 ], [
 U(r"Câu hỏi Yes/No trong lời nói gián tiếp", [
   r"Cấu trúc: <b>S + asked (+ O) / wanted to know / wondered + if / whether + S + V (lùi thì)</b>. Ví dụ: <i>“Is Ha Long Bay a natural wonder?” she asked me.</i> ⇒ <i>She asked me if Ha Long Bay was a natural wonder.</i>",
   r"Trong câu tường thuật, câu hỏi chuyển thành <b>trật tự câu khẳng định</b> (chủ ngữ trước động từ), bỏ trợ động từ do/does/did và dấu hỏi.",
   r"Các bước: (1) thêm if/whether; (2) đổi đại từ theo người nói; (3) lùi thì; (4) đổi trạng từ thời gian/ nơi chốn.",
  ], S(380, 110, boxes([("“Do you like caves?”", "lời nói trực tiếp"), ("asked if I liked caves", "gián tiếp")], y=22, w=165, gap=20, x0=15), T(190, 96, "do/does ⇒ bỏ; like ⇒ liked; you ⇒ I", "t sm a"), cap="Chuyển câu hỏi Yes/No sang gián tiếp"),
  [(r"Chuyển câu hỏi Yes/No sang gián tiếp", r"asked + (O) + if/whether + S + V lùi thì; đảo về trật tự khẳng định; đổi đại từ, thời gian.",
    [(r"Chuyển: <i>“Have you visited Phong Nha Cave?” Mai asked Tom.</i>", [
      r"Thêm <i>if</i>: Mai asked Tom if …",
      r"Đổi đại từ: you ⇒ <i>he</i> (Tom).",
      r"Lùi thì: hiện tại hoàn thành ⇒ quá khứ hoàn thành: <i>he had visited</i>.",
      r"Vậy: <i>Mai asked Tom if he had visited Phong Nha Cave.</i>"])]),
  ]),
 U(r"Quy tắc lùi thì và đổi trạng từ", [
   r"Lùi thì khi động từ tường thuật ở quá khứ (said, asked, told): hiện tại đơn → <b>quá khứ đơn</b>; hiện tại tiếp diễn → <b>quá khứ tiếp diễn</b>; hiện tại hoàn thành/ quá khứ đơn → <b>quá khứ hoàn thành</b>; will → <b>would</b>; can → <b>could</b>; may → <b>might</b>; must → <b>had to</b>.",
   r"Đổi trạng từ: now → <b>then</b>; today → <b>that day</b>; tomorrow → <b>the next day</b>; yesterday → <b>the day before</b>; here → <b>there</b>; this → <b>that</b>; ago → <b>before</b>.",
   r"Câu trần thuật: <b>S + said (that) + S + V lùi thì</b> hoặc <b>told + O + (that) …</b>: <i>“We will visit Ba Be Lake tomorrow,” they said.</i> ⇒ <i>They said they would visit Ba Be Lake the next day.</i>",
  ], S(360, 170, table(30, 10, [["Trực tiếp", "Gián tiếp"], ["am / is / are", "was / were"], ["will / can", "would / could"], ["have done / did", "had done"], ["tomorrow", "the next day"], ["here / now", "there / then"]], [150, 150], rh=25), cap="Bảng lùi thì và đổi trạng từ thường gặp"),
  [(r"Chuyển câu trần thuật sang gián tiếp", r"said (that) + đổi đại từ + lùi thì + đổi trạng từ.",
    [(r"Chuyển: <i>“I can see the Grand Canyon from here,” Peter said.</i>", [
      r"Đổi đại từ: I ⇒ <i>he</i>.",
      r"Lùi thì: can ⇒ <i>could</i>.",
      r"Đổi nơi chốn: here ⇒ <i>there</i>.",
      r"Vậy: <i>Peter said (that) he could see the Grand Canyon from there.</i>"])]),
  ]),
 ]),
# ---------------------------------------------------------------- Unit 8
CH(r"Unit 8. Tourism", [
  r"Chủ đề: du lịch – loại hình du lịch (ecotourism, package tour, self-guided tour), lập kế hoạch, ảnh hưởng của du lịch.",
  r"Ngữ pháp: <b>mạo từ a / an / the / không mạo từ</b> (các cách dùng khác); từ ghép chủ đề du lịch.",
 ], [
 U(r"Mạo từ a, an, the và không dùng mạo từ", [
   r"<b>a / an</b>: danh từ đếm được số ít, nhắc lần đầu hoặc chỉ nghề nghiệp: <i>She is a tour guide.</i> <b>an</b> trước <b>âm</b> nguyên âm: <i>an hour, an island</i>, nhưng <i>a university</i> (/juː/).",
   r"<b>the</b>: vật đã xác định/ nhắc lại; vật duy nhất (<i>the sun, the world</i>); tên <b>sông, biển, đại dương, dãy núi, sa mạc, quần đảo</b> (<i>the Mekong River, the Pacific, the Alps, the Sahara</i>); nước có từ Republic/ Kingdom/ States hoặc số nhiều (<i>the UK, the USA, the Philippines</i>); so sánh nhất.",
   r"<b>Không dùng mạo từ</b>: tên đa số quốc gia, thành phố, châu lục, ngọn núi đơn, hồ (<i>Viet Nam, Paris, Asia, Mount Everest, Hoan Kiem Lake</i>); danh từ số nhiều/ không đếm được nói chung (<i>Tourists love beaches.</i>); <i>go to school, by bus, at night</i>.",
  ], S(360, 125, tree("Articles", [("a / an", "lần đầu, số ít"), ("the", "xác định, sông, biển"), ("Ø", "nước, thành phố")], w=112), cap="Ba trường hợp dùng mạo từ"),
  [(r"Điền mạo từ", r"Xét danh từ: đếm được số ít chưa xác định ⇒ a/an (theo âm đầu); đã xác định/ duy nhất/ tên sông biển ⇒ the; tên nước, thành phố, châu lục ⇒ không mạo từ.",
    [(r"Điền a/an/the/Ø: <i>We took ___ boat trip on ___ Red River, then flew to ___ Bangkok. It was ___ amazing trip.</i>", [
      r"“boat trip” số ít, nhắc lần đầu, âm /b/ ⇒ <i>a</i>.",
      r"Tên sông ⇒ <i>the</i> Red River.",
      r"Tên thành phố ⇒ không mạo từ (Ø).",
      r"“amazing” bắt đầu bằng âm nguyên âm /ə/ ⇒ <i>an</i>.",
      r"Vậy: a – the – Ø – an."])]),
  ]),
 U(r"Từ vựng du lịch và danh từ ghép", [
   r"Loại hình: <i>ecotourism</i> (du lịch sinh thái), <i>package tour</i> (tour trọn gói), <i>self-guided tour</i> (tự túc), <i>sightseeing</i>, <i>backpacking</i>; <i>destination</i> (điểm đến), <i>itinerary</i> (lịch trình), <i>accommodation</i> (chỗ ở), <i>souvenir</i> (quà lưu niệm).",
   r"Danh từ ghép: <b>N + N</b> (<i>travel agency, tour guide, boarding pass</i>), <b>V-ing + N</b> (<i>sightseeing tour, check-in counter</i>). Trọng âm của danh từ ghép thường rơi vào <b>từ thứ nhất</b>: <i>TOUR guide</i>.",
   r"Tác động của du lịch: tích cực (<i>create jobs, boost the economy</i>); tiêu cực (<i>overcrowding, pollution, damage local culture</i>).",
  ], S(360, 120, table(30, 12, [["Từ ghép", "Nghĩa"], ["travel agency", "công ty du lịch"], ["package tour", "tour trọn gói"], ["tour guide", "hướng dẫn viên"]], [150, 150], rh=26), cap="Danh từ ghép chủ đề du lịch"),
  [(r"Chọn từ đúng nghĩa", r"Đọc gợi ý nghĩa trong câu, loại từ sai về nghĩa/ kết hợp.",
    [(r"Chọn: <i>a) We booked a (package tour / souvenir) that included flights, hotel and meals. b) Ecotourism helps (protect / damage) the environment.</i>", [
      r"Câu a: bao gồm vé máy bay, khách sạn, ăn uống ⇒ <i>package tour</i>.",
      r"Câu b: du lịch sinh thái hướng tới bảo vệ môi trường ⇒ <i>protect</i>.",
      r"Vậy: a) package tour; b) protect."])]),
  ]),
 ]),
# ---------------------------------------------------------------- Unit 9
CH(r"Unit 9. World Englishes", [
  r"Chủ đề: tiếng Anh trên thế giới – ngôn ngữ mẹ đẻ, ngôn ngữ chính thức, ngoại ngữ; các biến thể (British, American, Australian English…); cách học từ vựng.",
  r"Ngữ pháp: <b>mệnh đề quan hệ xác định</b> (who, whom, which, that, whose).",
 ], [
 U(r"Mệnh đề quan hệ xác định (Defining relative clauses)", [
   r"Mệnh đề quan hệ bổ nghĩa cho danh từ đứng trước; loại <b>xác định</b> cho thông tin <b>cần thiết</b> để biết đang nói về ai/ cái gì, <b>không có dấu phẩy</b>.",
   r"<b>who</b>: thay cho người (làm chủ ngữ/ tân ngữ); <b>whom</b>: người, làm tân ngữ; <b>which</b>: vật; <b>that</b>: người hoặc vật (trong mệnh đề xác định); <b>whose + N</b>: sở hữu.",
   r"Ví dụ: <i>A bilingual is a person <b>who</b> speaks two languages fluently. English is the language <b>which/that</b> is spoken in many countries. The girl <b>whose</b> father is Australian speaks English well.</i>",
   r"Khi đại từ quan hệ làm <b>tân ngữ</b> có thể lược bỏ: <i>The dictionary (that) I bought is useful.</i>",
  ], S(380, 150, table(20, 10, [["Đại từ", "Thay cho", "Ví dụ"], ["who", "người", "the man who lives..."], ["whom", "người (tân ngữ)", "the man whom I met"], ["which", "vật", "the book which..."], ["that", "người / vật", "the word that..."], ["whose", "sở hữu + N", "the girl whose dad..."]], [70, 110, 160], rh=22), cap="Đại từ quan hệ trong mệnh đề xác định"),
  [(r"Nối hai câu bằng đại từ quan hệ", r"Tìm từ lặp lại ở câu 2 → chọn đại từ quan hệ (người/ vật/ sở hữu) → đặt mệnh đề ngay sau danh từ được bổ nghĩa.",
    [(r"Nối: <i>a) I have a friend. She can speak three languages. b) This is the app. I use it to learn new words.</i>", [
      r"Câu a: “She” thay cho “a friend” (người, chủ ngữ) ⇒ <i>who</i>: <i>I have a friend who can speak three languages.</i>",
      r"Câu b: “it” thay cho “the app” (vật, tân ngữ) ⇒ <i>which/that</i> (có thể lược): <i>This is the app (which) I use to learn new words.</i>",
      r"Vậy: a) <i>I have a friend who can speak three languages.</i> b) <i>This is the app (which/that) I use to learn new words.</i>"])]),
  ]),
 U(r"Tiếng Anh trên thế giới – từ vựng", [
   r"<i>mother tongue / first language</i> (tiếng mẹ đẻ), <i>official language</i> (ngôn ngữ chính thức), <i>second language</i>, <i>foreign language</i>, <i>bilingual</i> (song ngữ), <i>accent</i> (giọng), <i>dialect</i> (phương ngữ), <i>fluent</i> (lưu loát), <i>native speaker</i>, <i>variety</i> (biến thể).",
   r"Ví dụ nhóm: tiếng mẹ đẻ của đa số người dân ở <i>the UK, the USA, Australia</i>; ngôn ngữ chính thức ở <i>India, Singapore, the Philippines</i>; ngoại ngữ ở <i>Viet Nam, Japan</i>.",
   r"Khác biệt Anh – Mỹ: <i>lift / elevator, flat / apartment, colour / color, centre / center</i>.",
  ], S(360, 125, tree("English", [("first language", "UK, USA"), ("official", "India, Singapore"), ("foreign", "Viet Nam, Japan")], w=114), cap="Vai trò của tiếng Anh ở các quốc gia"),
  [(r"Phân biệt Anh – Anh và Anh – Mỹ", r"Nhận ra cặp từ cùng nghĩa: từ dùng trong British English và American English.",
    [(r"Tìm từ Anh – Mỹ tương ứng: <i>a) flat b) lift c) holiday</i>.", [
      r"flat (căn hộ) ⇒ <i>apartment</i>.",
      r"lift (thang máy) ⇒ <i>elevator</i>.",
      r"holiday (kì nghỉ) ⇒ <i>vacation</i>.",
      r"Vậy: a) apartment; b) elevator; c) vacation."])]),
  ]),
 ]),
# ---------------------------------------------------------------- Unit 10
CH(r"Unit 10. Planet Earth", [
  r"Chủ đề: Trái Đất – hệ sinh thái, các loài, đe doạ môi trường (phá rừng, biến đổi khí hậu) và bảo vệ hành tinh.",
  r"Ngữ pháp: <b>mệnh đề quan hệ không xác định</b> (non-defining relative clauses).",
 ], [
 U(r"Mệnh đề quan hệ không xác định (Non-defining relative clauses)", [
   r"Bổ sung thông tin <b>phụ</b>, bỏ đi câu vẫn rõ nghĩa; danh từ đứng trước đã xác định (tên riêng, this/that/my…). Mệnh đề được ngăn bằng <b>dấu phẩy</b>.",
   r"Dùng <b>who / whom / which / whose</b>; <b>không dùng that</b> và <b>không lược bỏ</b> đại từ quan hệ. Ví dụ: <i>The Amazon, which is the largest rainforest, is home to millions of species.</i>",
   r"<b>which</b> có thể thay cho cả mệnh đề phía trước: <i>Forests are being cut down, which causes floods.</i>",
   r"So sánh: <i>My sister who lives in Hue is a scientist.</i> (tôi có nhiều chị) – <i>My sister, who lives in Hue, is a scientist.</i> (tôi có một chị).",
  ], S(380, 115, R(10, 25, 360, 40, "s f2", 8), T(190, 50, "Mount Everest, which is in Nepal, is very high.", "t"), T(190, 88, "“which is in Nepal” = thông tin phụ, giữa hai dấu phẩy", "t sm a"), cap="Mệnh đề không xác định: có dấu phẩy, không dùng that"),
  [(r"Nối câu bằng mệnh đề quan hệ không xác định", r"Danh từ là tên riêng/ đã xác định ⇒ dùng who/which/whose, đặt mệnh đề ngay sau danh từ, ngăn bằng dấu phẩy.",
    [(r"Nối: <i>Ha Long Bay attracts many tourists. It has nearly 2,000 islands.</i>", [
      r"“It” thay cho Ha Long Bay (tên riêng, vật) ⇒ <i>which</i>, không dùng that.",
      r"Đặt mệnh đề sau “Ha Long Bay”, ngăn bằng hai dấu phẩy.",
      r"Vậy: <i>Ha Long Bay, which has nearly 2,000 islands, attracts many tourists.</i>"])]),
   (r"Xác định câu đúng/ sai", r"Kiểm tra: có dấu phẩy thì không dùng that, không lược đại từ.",
    [(r"Câu nào sai? <i>(A) Mr Nam, who teaches biology, loves nature. (B) The Mekong, that flows through six countries, is long.</i>", [
      r"Câu A: tên riêng, dấu phẩy, dùng who ⇒ đúng.",
      r"Câu B: mệnh đề không xác định lại dùng <i>that</i> ⇒ sai, phải sửa thành <i>which</i>.",
      r"Vậy câu sai là (B): <i>The Mekong, which flows through six countries, is long.</i>"])]),
  ]),
 U(r"Từ vựng Trái Đất và môi trường", [
   r"<i>planet, ecosystem</i> (hệ sinh thái), <i>species</i> (loài), <i>habitat</i> (môi trường sống), <i>biodiversity</i> (đa dạng sinh học), <i>endangered</i> (có nguy cơ tuyệt chủng), <i>extinct</i> (tuyệt chủng), <i>deforestation</i> (phá rừng), <i>climate change, global warming</i>, <i>fossil fuels</i>, <i>renewable energy</i>.",
   r"Chuỗi nguyên nhân – kết quả: phá rừng → mất môi trường sống → loài suy giảm/ tuyệt chủng. Cụm diễn đạt: <i>lead to, result in, cause</i> (dẫn tới); <i>because of, due to</i> (do).",
   r"Hành động: <i>plant trees, reduce waste, save energy, recycle, use public transport</i>.",
  ], S(380, 100, boxes([("deforestation", "phá rừng"), ("habitat loss", "mất nơi sống"), ("extinction", "tuyệt chủng")], y=24, w=106, gap=18, x0=13), cap="Chuỗi nguyên nhân – kết quả"),
  [(r"Viết câu nguyên nhân – kết quả", r"Nguyên nhân + lead to / result in / cause + kết quả; hoặc Kết quả + because of / due to + nguyên nhân (danh từ).",
    [(r"Viết lại dùng <i>due to</i>: <i>Many animals lose their homes because people cut down forests.</i>", [
      r"“due to” + cụm danh từ ⇒ đổi “people cut down forests” thành <i>deforestation</i>.",
      r"Giữ phần kết quả ở đầu câu.",
      r"Vậy: <i>Many animals lose their homes due to deforestation.</i>"])]),
  ]),
 ]),
# ---------------------------------------------------------------- Unit 11
CH(r"Unit 11. Electronic Devices", [
  r"Chủ đề: thiết bị điện tử (smartphone, laptop, tablet, e-reader, smartwatch…), lợi ích và tác hại, dùng thiết bị có trách nhiệm.",
  r"Ngữ pháp: <b>tường thuật lời đề nghị, khuyên</b> với <b>suggest / advise / recommend</b>.",
 ], [
 U(r"Tường thuật lời đề nghị và lời khuyên", [
   r"<b>suggest + V-ing</b> (người nói cũng tham gia): <i>“Let's buy a new laptop,” he said.</i> ⇒ <i>He suggested buying a new laptop.</i>",
   r"<b>suggest (that) + S + (should) + V nguyên thể</b>: <i>He suggested (that) I (should) turn off the laptop before bed.</i> Không nói <i>*suggest me to do</i>.",
   r"<b>advise + O + (not) to V</b>: <i>“You should back up your files,” she said.</i> ⇒ <i>She advised me to back up my files.</i> <b>recommend + V-ing</b> hoặc <b>recommend (that) S (should) V</b>.",
   r"Dấu hiệu nhận biết lời đề nghị: <i>Let's…, Why don't we…?, How about / What about + V-ing?</i>; lời khuyên: <i>You should…, If I were you, I'd…</i>",
  ], S(380, 150, table(15, 10, [["Động từ", "Cấu trúc"], ["suggest", "+ V-ing"], ["suggest", "(that) S (should) V"], ["advise", "+ O + (not) to V"], ["recommend", "+ V-ing / (that) S (should) V"]], [100, 250], rh=26), cap="Cấu trúc tường thuật đề nghị, khuyên"),
  [(r"Chuyển sang câu tường thuật với suggest / advise", r"Let's / Why don't we / How about ⇒ suggest + V-ing; You should / If I were you ⇒ advise + O + to V.",
    [(r"Chuyển: <i>a) “How about using an e-reader?” Lan said. b) “You shouldn't use your phone for too long,” the doctor told Minh.</i>", [
      r"Câu a: lời đề nghị ⇒ <i>Lan suggested using an e-reader.</i>",
      r"Câu b: lời khuyên phủ định ⇒ advise + O + not to V: <i>The doctor advised Minh not to use his phone for too long.</i>",
      r"Vậy: a) <i>Lan suggested using an e-reader.</i> b) <i>The doctor advised Minh not to use his phone for too long.</i>"])]),
  ]),
 U(r"Từ vựng thiết bị điện tử", [
   r"Thiết bị: <i>smartphone, laptop, tablet, e-reader</i> (máy đọc sách), <i>smartwatch, digital camera, wireless headphones, charger</i> (bộ sạc), <i>portable</i> (xách tay được).",
   r"Tính năng/ thao tác: <i>touch screen</i> (màn hình cảm ứng), <i>battery life</i>, <i>storage</i> (bộ nhớ), <i>charge</i> (sạc), <i>download, install, update, back up</i>, <i>log in</i>.",
   r"Lợi – hại: <i>convenient, keep in touch, access information</i>; <i>addicted to</i> (nghiện), <i>eye strain</i> (mỏi mắt), <i>lack of sleep</i>, <i>cyberbullying</i>.",
  ], S(360, 125, tree("Devices", [("smartphone", "call, apps"), ("e-reader", "read e-books"), ("smartwatch", "track health")], w=110), cap="Thiết bị và chức năng"),
  [(r"Ghép thiết bị với chức năng", r"Đọc mô tả chức năng, chọn thiết bị phù hợp nhất; chú ý danh từ đếm được số ít cần a/an.",
    [(r"Điền: <i>a) I use ___ to read hundreds of e-books. b) My dad wears ___ to count his steps.</i> (e-reader, smartwatch)", [
      r"Đọc sách điện tử ⇒ <i>an e-reader</i> (âm nguyên âm ⇒ an).",
      r"Đếm bước chân, đeo trên tay ⇒ <i>a smartwatch</i>.",
      r"Vậy: a) an e-reader; b) a smartwatch."])]),
  ]),
 ]),
# ---------------------------------------------------------------- Unit 12
CH(r"Unit 12. Career Choices", [
  r"Chủ đề: lựa chọn nghề nghiệp – các nghề, kĩ năng và phẩm chất cần có, học nghề (vocational school) hay học đại học.",
  r"Ngữ pháp: <b>mệnh đề trạng ngữ chỉ sự nhượng bộ</b> (although, though, even though) và cụm despite / in spite of.",
 ], [
 U(r"Mệnh đề nhượng bộ: although, though, even though", [
   r"Diễn tả hai ý <b>trái ngược</b> (“mặc dù … nhưng …”): <b>Although / Though / Even though + S + V, S + V</b>. Ví dụ: <i>Although the job is tiring, she loves it.</i>",
   r"Tiếng Anh <b>không</b> dùng đồng thời <i>although</i> và <i>but</i> trong một câu (lỗi hay gặp do dịch từ tiếng Việt).",
   r"<b>Despite / In spite of + danh từ / V-ing</b>: <i>Despite the low salary, he chose to be a teacher.</i> <i>In spite of being tired, she kept working.</i>",
   r"Chuyển đổi: <i>Although it rained</i> ⇒ <i>Despite the rain</i>; <i>Although he is young</i> ⇒ <i>In spite of being young / his youth</i>.",
  ], S(380, 120, boxes([("Although + S + V,", "mệnh đề nhượng bộ"), ("S + V (ý trái ngược)", "mệnh đề chính")], y=20, w=165, gap=20, x0=15), T(190, 100, "Despite / In spite of + N / V-ing (không có S + V)", "t sm a"), cap="Câu nhượng bộ: although – despite"),
  [(r"Nối câu bằng although / despite", r"although + mệnh đề (S + V); despite/in spite of + danh từ hoặc V-ing (cùng chủ ngữ). Không dùng thêm but.",
    [(r"Nối hai câu: <i>The job is well paid. Nobody wants to do it.</i> (a) although (b) despite", [
      r"(a) although + mệnh đề: <i>Although the job is well paid, nobody wants to do it.</i>",
      r"(b) despite + cụm danh từ: “the job is well paid” ⇒ <i>the good pay of the job</i>.",
      r"Vậy: (a) <i>Although the job is well paid, nobody wants to do it.</i> (b) <i>Despite the good pay, nobody wants to do the job.</i>"])]),
  ]),
 U(r"Từ vựng nghề nghiệp và định hướng", [
   r"Nghề: <i>mechanic</i> (thợ máy), <i>pilot, architect</i> (kiến trúc sư), <i>surgeon</i> (bác sĩ phẫu thuật), <i>accountant</i> (kế toán), <i>software engineer, tailor</i> (thợ may), <i>chef, journalist</i>.",
   r"Học và kĩ năng: <i>vocational school</i> (trường nghề), <i>university / academic</i>, <i>apprentice</i> (người học việc), <i>qualification</i> (bằng cấp), <i>skill</i>, <i>career path</i>; phẩm chất: <i>hard-working, creative, patient, responsible, good at teamwork</i>.",
   r"Cụm hữu ích: <i>be interested in, be good at, earn a living</i> (kiếm sống), <i>work shifts</i> (làm theo ca), <i>well-paid / low-paid</i>.",
  ], S(370, 155, table(20, 10, [["Nghề", "Phẩm chất / kĩ năng"], ["surgeon", "careful, calm"], ["architect", "creative, good at drawing"], ["mechanic", "practical, skilful"], ["journalist", "curious, good at writing"]], [110, 220], rh=27), cap="Nghề nghiệp và phẩm chất phù hợp"),
  [(r"Nói về nghề mơ ước", r"Nêu nghề → lí do (sở thích, khả năng) → phẩm chất cần có → cách chuẩn bị; dùng be interested in / be good at + V-ing.",
    [(r"Viết 3 câu về nghề <i>architect</i>.", [
      r"Nêu nghề: <i>I would like to become an architect.</i> (âm nguyên âm ⇒ an).",
      r"Lí do: <i>I'm good at drawing and interested in designing houses.</i>",
      r"Chuẩn bị: <i>Although it takes years of study, I will work hard to get into a university of architecture.</i>",
      r"Vậy đoạn văn gồm 3 câu trên, có dùng be good at / interested in + V-ing và mệnh đề although."])]),
  ]),
 ]),
]
G = {"9": G9}
