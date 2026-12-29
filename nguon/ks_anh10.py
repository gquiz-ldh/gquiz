# Sổ tay Tiếng Anh 10 (Global Success – Kết nối tri thức). Giải thích tiếng Việt, ví dụ tiếng Anh. Lời giải: list các bước ("Vậy..." kết luận)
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

def timeline(labels, mark):
    """trục thời gian 3 mốc; mark là chỉ số được tô"""
    out = Ar(20, 60, 345, 60, "s")
    for i, (t, sub) in enumerate(labels):
        x = 60 + i * 120
        out += C(x, 60, 7, "s f1" if i == mark else "s") + T(x, 40, t, "t b" if i == mark else "t sm") + T(x, 88, sub, "t sm")
    return out

def stress(words, y=30):
    """mỗi từ: (chuỗi âm tiết cách nhau '-', chỉ số âm tiết nhấn) – vẽ ô âm tiết, ô nhấn tô đậm"""
    out = ""
    for r, (wd, k) in enumerate(words):
        syl = wd.split("-"); x = 20; yy = y + r * 40
        for i, s in enumerate(syl):
            bw = max(40, 9 * len(s) + 14)
            out += R(x, yy, bw, 28, "s f1" if i == k else "s thin", 6) + T(x + bw / 2, yy + 19, s.upper() if i == k else s, "t b" if i == k else "t sm")
            x += bw + 4
    return out

G10 = [
CH(r"Unit 1. Family Life", [
  r"Chủ đề: cuộc sống gia đình, chia sẻ việc nhà (household chores), vai trò các thành viên (breadwinner, homemaker).",
  r"Ngữ pháp: <b>thì hiện tại đơn</b> và <b>thì hiện tại tiếp diễn</b> (phân biệt).",
  r"Phát âm: cụm phụ âm <b>/br/, /kr/, /tr/</b>.",
 ], [
 U(r"Hiện tại đơn và hiện tại tiếp diễn", [
   r"<b>Hiện tại đơn</b> (S + V/V-s/es): diễn tả thói quen, việc lặp lại, sự thật chung, lịch trình. Dấu hiệu: always, usually, often, every day, once a week… Ví dụ: <i>My father usually does the heavy lifting.</i>",
   r"<b>Hiện tại tiếp diễn</b> (S + am/is/are + V-ing): hành động đang diễn ra lúc nói (now, at the moment, Look!, Listen!), tình huống tạm thời (this week, these days), kế hoạch đã sắp xếp trong tương lai gần. Ví dụ: <i>Mum is cooking dinner now.</i>",
   r"<b>Động từ trạng thái</b> (know, like, love, want, need, believe, understand, belong, seem…) thường <b>không</b> dùng ở thể tiếp diễn: nói <i>I know the answer</i>, không nói <i>I am knowing</i>.",
   r"Lưu ý: <i>always</i> + hiện tại tiếp diễn có thể diễn tả sự phàn nàn về thói quen gây khó chịu: <i>He is always leaving his clothes on the floor!</i>",
  ], S(380, 112, table(10, 10, [["", "Hiện tại đơn", "Hiện tại tiếp diễn"], ["Cấu trúc", "S + V(s/es)", "S + am/is/are + V-ing"], ["Cách dùng", "thói quen, sự thật", "đang xảy ra, tạm thời"], ["Dấu hiệu", "usually, every day", "now, at the moment"]], [80, 130, 150], rh=23), cap="So sánh hiện tại đơn và hiện tại tiếp diễn"),
  [(r"Chia động từ hiện tại đơn hay tiếp diễn", r"Tìm dấu hiệu thời gian: thói quen/tần suất ⇒ hiện tại đơn; now, at the moment, Look!, this week ⇒ tiếp diễn; động từ trạng thái ⇒ hiện tại đơn.",
    [(r"Chia động từ: <i>a) My sister (do) the laundry every Sunday. b) Be quiet! The baby (sleep). c) I (not understand) why he is upset.</i>", [
      r"Câu a: “every Sunday” chỉ thói quen; chủ ngữ ngôi thứ ba số ít ⇒ <i>does</i>.",
      r"Câu b: “Be quiet!” cho thấy việc đang diễn ra ⇒ <i>is sleeping</i>.",
      r"Câu c: “understand” là động từ trạng thái ⇒ dùng hiện tại đơn: <i>don't understand</i>.",
      r"Vậy: a) does; b) is sleeping; c) don't understand."])]),
   (r"Tìm và sửa lỗi sai", r"Kiểm tra sự phù hợp giữa dấu hiệu thời gian, loại động từ (hành động/trạng thái) và thì được dùng.",
    [(r"Tìm lỗi và sửa: <i>This week my brother cooks dinner because Mum is away, but he is usually washing the dishes.</i>", [
      r"“This week … because Mum is away” là tình huống tạm thời ⇒ dùng tiếp diễn: <i>cooks</i> → <i>is cooking</i>.",
      r"“usually” chỉ thói quen ⇒ dùng hiện tại đơn: <i>is usually washing</i> → <i>usually washes</i>.",
      r"Vậy câu đúng: <i>This week my brother is cooking dinner because Mum is away, but he usually washes the dishes.</i>"])]),
  ]),
 U(r"Từ vựng việc nhà và cụm phụ âm /br/, /kr/, /tr/", [
   r"Cụm từ việc nhà: <b>do the laundry</b> (giặt giũ), <b>do the washing-up</b> (rửa bát), <b>do the heavy lifting</b> (làm việc nặng), <b>put out the rubbish</b> (đổ rác), <b>do the shopping</b> (đi chợ), <b>clean the house</b>. Lưu ý dùng đúng động từ: <i>do</i> the laundry, không nói <i>make</i> the laundry.",
   r"Vai trò trong gia đình: <b>breadwinner</b> (người trụ cột kiếm tiền), <b>homemaker</b> (người nội trợ). Chia sẻ việc nhà giúp <b>strengthen family bonds</b> (gắn kết gia đình), rèn <b>responsibility</b> và kĩ năng sống; <b>gratitude</b> (lòng biết ơn).",
   r"Cụm phụ âm: hai phụ âm đứng liền nhau phát âm liền, không chèn nguyên âm ở giữa: <b>/br/</b> bread, breadwinner, bring; <b>/kr/</b> crowded, create, crash; <b>/tr/</b> tradition, try, trash.",
  ], S(360, 112, table(30, 10, [["Cụm phụ âm", "Ví dụ"], ["/br/", "bread, breadwinner, bring"], ["/kr/", "crowded, create, crash"], ["/tr/", "tradition, try, trash"]], [90, 210], rh=24), cap="Cụm phụ âm đầu /br/, /kr/, /tr/"),
  [(r"Chọn động từ đúng cho cụm từ việc nhà", r"Ghi nhớ các cụm cố định: do the laundry/washing-up/shopping/heavy lifting; put out the rubbish; make the bed.",
    [(r"Điền <i>do / put out / make</i>: <i>a) Can you ___ the rubbish, please? b) I always ___ my bed after I get up. c) Who ___ the washing-up in your family?</i>", [
      r"Câu a: cụm cố định <i>put out the rubbish</i>.",
      r"Câu b: cụm cố định <i>make the bed</i>.",
      r"Câu c: <i>do the washing-up</i>; chủ ngữ “Who” coi như số ít ⇒ <i>does</i>.",
      r"Vậy: a) put out; b) make; c) does."])]),
   (r"Nhận biết cụm phụ âm", r"Đọc to từng từ, xác định hai phụ âm đầu đứng liền nhau và so với /br/, /kr/, /tr/.",
    [(r"Xếp các từ vào nhóm /br/, /kr/, /tr/: <i>breakfast, cream, train, brother, crowd, trip</i>.", [
      r"Bắt đầu bằng /br/: breakfast, brother.",
      r"Bắt đầu bằng /kr/: cream, crowd.",
      r"Bắt đầu bằng /tr/: train, trip.",
      r"Vậy /br/: breakfast, brother; /kr/: cream, crowd; /tr/: train, trip."])]),
  ]),
 ]),
CH(r"Unit 2. Humans and the Environment", [
  r"Chủ đề: con người và môi trường, lối sống xanh (green lifestyle), dấu chân carbon (carbon footprint).",
  r"Ngữ pháp: <b>will</b> và <b>be going to</b>; <b>câu bị động</b>.",
  r"Phát âm: cụm phụ âm <b>/kl/, /pl/, /gr/, /pr/</b>.",
 ], [
 U(r"Thì tương lai: will và be going to", [
   r"<b>will + V</b>: quyết định ngay lúc nói (<i>It's hot. I'll open the window.</i>), dự đoán dựa trên ý kiến cá nhân (thường đi với think, believe, probably), lời hứa, lời đề nghị.",
   r"<b>be going to + V</b>: kế hoạch, dự định đã có từ trước (<i>We are going to plant trees this weekend.</i>), dự đoán có căn cứ, dấu hiệu ở hiện tại (<i>Look at those clouds! It's going to rain.</i>).",
   r"Phủ định: <b>won't + V</b>; <b>am/is/are not going to + V</b>. Nghi vấn: <b>Will + S + V?</b>; <b>Am/Is/Are + S + going to + V?</b>",
  ], S(360, 112, two("will + V", "quyết định tức thì", "be going to + V", "kế hoạch có trước", "dự đoán theo ý kiến", "dự đoán có dấu hiệu"), cap="Phân biệt will và be going to"),
  [(r"Chọn will hay be going to", r"Hỏi: quyết định/dự đoán có từ trước hay có bằng chứng không? Có ⇒ be going to; quyết định ngay lúc nói hoặc ý kiến chủ quan ⇒ will.",
    [(r"Chia động từ: <i>a) A: The bin is full. – B: I (take) it out. b) We have bought tickets. We (visit) Cuc Phuong National Park next week.</i>", [
      r"Câu a: B quyết định ngay lúc nghe A nói ⇒ <i>will take</i> (I'll take).",
      r"Câu b: đã mua vé – kế hoạch có từ trước ⇒ <i>are going to visit</i>.",
      r"Vậy: a) I'll take; b) are going to visit."])]),
 ]),
 U(r"Câu bị động (Passive voice)", [
   r"Câu bị động dùng khi muốn nhấn mạnh <b>đối tượng chịu tác động</b> hoặc không biết/không cần nói ai làm. Cấu trúc chung: <b>S + be + V3/V-ed (+ by O)</b>.",
   r"Động từ <i>be</i> chia theo thì của câu chủ động: hiện tại đơn <b>am/is/are + V3</b>; quá khứ đơn <b>was/were + V3</b>; tương lai đơn <b>will be + V3</b>; hiện tại hoàn thành <b>has/have been + V3</b>.",
   r"Các bước chuyển: tân ngữ câu chủ động → chủ ngữ câu bị động; chia <i>be</i> theo thì và chủ ngữ mới; động từ chính → V3; chủ ngữ cũ → <i>by + O</i> (bỏ nếu là people, someone, they…).",
   r"Ví dụ: <i>People recycle plastic bottles.</i> → <i>Plastic bottles are recycled.</i>",
  ], S(380, 120, table(15, 10, [["Thì", "Chủ động", "Bị động"], ["Hiện tại đơn", "V / V-s", "am/is/are + V3"], ["Quá khứ đơn", "V2/V-ed", "was/were + V3"], ["Tương lai đơn", "will + V", "will be + V3"]], [110, 110, 130], rh=25), cap="Câu bị động ở một số thì"),
  [(r"Chuyển câu chủ động sang bị động", r"Xác định thì và tân ngữ → đưa tân ngữ lên đầu → chia be theo thì → V3 → by + tác nhân (nếu cần).",
    [(r"Chuyển sang bị động: <i>a) They will build a new solar farm next year. b) The students collected a lot of litter on the beach.</i>", [
      r"Câu a: tương lai đơn, tân ngữ “a new solar farm” ⇒ <i>A new solar farm will be built next year.</i> (bỏ “by them”).",
      r"Câu b: quá khứ đơn, tân ngữ “a lot of litter” (không đếm được ⇒ số ít) ⇒ <i>was collected</i>.",
      r"Câu b bị động: <i>A lot of litter was collected on the beach by the students.</i>",
      r"Vậy: a) A new solar farm will be built next year. b) A lot of litter was collected on the beach by the students."])]),
  ]),
 U(r"Lối sống xanh và cụm phụ âm /kl/, /pl/, /gr/, /pr/", [
   r"Từ vựng: <b>carbon footprint</b> (lượng khí CO₂ thải ra do hoạt động của một người), <b>eco-friendly</b> (thân thiện với môi trường), <b>energy-saving</b> (tiết kiệm năng lượng), <b>organic</b> (hữu cơ), <b>litter</b> (rác vứt bừa), <b>adopt</b> (áp dụng), <b>raise awareness</b> (nâng cao nhận thức).",
   r"Nguyên tắc <b>3R</b>: <b>Reduce</b> (giảm thiểu), <b>Reuse</b> (tái sử dụng), <b>Recycle</b> (tái chế). Ví dụ lối sống xanh: dùng túi vải, đi xe đạp, tắt thiết bị điện khi không dùng.",
   r"Cụm phụ âm: <b>/kl/</b> clean, climate; <b>/pl/</b> plastic, plant; <b>/gr/</b> green, grow; <b>/pr/</b> protect, product.",
  ], S(360, 125, tree("Green living", [("Reduce", "giảm rác, điện"), ("Reuse", "túi vải, chai"), ("Recycle", "giấy, nhựa")]), cap="Nguyên tắc 3R của lối sống xanh"),
  [(r"Chọn từ phù hợp ngữ cảnh", r"Đọc cả câu, xác định từ loại cần điền và nghĩa của cụm từ chủ đề môi trường.",
    [(r"Chọn từ: <i>eco-friendly / carbon footprint / energy-saving</i>. <i>a) Cycling to school can reduce your ___. b) Use ___ light bulbs. c) Cloth bags are more ___ than plastic ones.</i>", [
      r"Câu a: cái được giảm khi đạp xe là lượng khí thải ⇒ <i>carbon footprint</i>.",
      r"Câu b: tính từ bổ nghĩa cho bóng đèn tiết kiệm điện ⇒ <i>energy-saving</i>.",
      r"Câu c: sau “more” cần tính từ nghĩa thân thiện môi trường ⇒ <i>eco-friendly</i>.",
      r"Vậy: a) carbon footprint; b) energy-saving; c) eco-friendly."])]),
  ]),
 ]),
CH(r"Unit 3. Music", [
  r"Chủ đề: âm nhạc, chương trình tìm kiếm tài năng (talent show), ca sĩ, nhạc cụ, buổi hoà nhạc.",
  r"Ngữ pháp: <b>câu ghép</b> (compound sentences); <b>động từ nguyên mẫu có to và không to</b>.",
  r"Phát âm: <b>trọng âm từ hai âm tiết</b>.",
 ], [
 U(r"Câu ghép (Compound sentences)", [
   r"<b>Câu ghép</b> gồm hai (hoặc nhiều) mệnh đề độc lập, nối với nhau bằng <b>liên từ kết hợp</b> (thường có dấu phẩy trước liên từ) hoặc dấu chấm phẩy.",
   r"Liên từ thường gặp: <b>and</b> (và – bổ sung), <b>but</b> (nhưng – tương phản), <b>or</b> (hoặc – lựa chọn), <b>so</b> (vì vậy – kết quả). Ghi nhớ thêm: for, nor, yet (nhóm FANBOYS).",
   r"Ví dụ: <i>She can sing well, <b>but</b> she can't play the guitar.</i> / <i>The concert was cancelled, <b>so</b> we stayed at home.</i>",
   r"Phân biệt <b>so</b> (dẫn kết quả) với <b>because</b> (dẫn nguyên nhân – tạo câu phức, không phải câu ghép).",
  ], S(380, 122, table(10, 10, [["Liên từ", "Ý nghĩa", "Ví dụ"], ["and", "bổ sung", "He sings, and she dances."], ["but", "tương phản", "It's old, but it's good."], ["or", "lựa chọn", "Hurry, or we'll be late."], ["so", "kết quả", "It rained, so we left."]], [70, 90, 200], rh=21), cap="Các liên từ kết hợp thường dùng"),
  [(r"Nối hai câu đơn thành câu ghép", r"Xác định quan hệ ý nghĩa giữa hai câu: bổ sung ⇒ and; trái ngược ⇒ but; lựa chọn ⇒ or; nguyên nhân – kết quả ⇒ so. Đặt dấu phẩy trước liên từ.",
    [(r"Nối câu: <i>a) My brother loves rock music. He plays the drums in a band. b) The tickets were expensive. We didn't go to the concert.</i>", [
      r"Câu a: câu sau bổ sung thông tin cho câu trước ⇒ <i>and</i>.",
      r"Câu b: giá vé đắt là nguyên nhân, không đi là kết quả ⇒ <i>so</i>.",
      r"Vậy: a) <i>My brother loves rock music, and he plays the drums in a band.</i> b) <i>The tickets were expensive, so we didn't go to the concert.</i>"])]),
  ]),
 U(r"Động từ nguyên mẫu có to và không to", [
   r"<b>to-infinitive</b> (to + V) đứng sau các động từ: <b>want, decide, hope, plan, agree, learn, need, expect, refuse, manage, would like</b>… Ví dụ: <i>She decided to enter the singing contest.</i>",
   r"<b>bare infinitive</b> (V nguyên mẫu không to) đứng sau <b>động từ khuyết thiếu</b> (can, could, will, should, must, may…), sau <b>make / let + O</b>, sau <b>had better, would rather</b>. Ví dụ: <i>The judges let him sing again.</i>",
   r"Cấu trúc với tân ngữ: <b>want / ask / tell / advise / encourage + O + to V</b> (<i>My teacher encouraged me to join the band.</i>) – khác với <b>make / let + O + V</b>.",
  ], S(360, 112, two("to + V", "want, decide, hope", "V (không to)", "can, must, should", "ask/tell + O + to V", "make/let + O + V"), cap="To-infinitive và bare infinitive"),
  [(r"Chọn to V hay V nguyên mẫu", r"Nhìn từ đứng trước: động từ khuyết thiếu, make/let ⇒ V; các động từ want, decide, hope, ask + O… ⇒ to V.",
    [(r"Chia động từ: <i>a) My parents let me (practise) the piano late at night. b) He hopes (become) a famous singer. c) You should (listen) to this album.</i>", [
      r"Câu a: <i>let + O + V</i> nguyên mẫu ⇒ <i>practise</i>.",
      r"Câu b: <i>hope + to V</i> ⇒ <i>to become</i>.",
      r"Câu c: sau động từ khuyết thiếu <i>should</i> ⇒ <i>listen</i>.",
      r"Vậy: a) practise; b) to become; c) listen."])]),
  ]),
 U(r"Trọng âm từ hai âm tiết", [
   r"Phần lớn <b>danh từ và tính từ</b> hai âm tiết có trọng âm rơi vào <b>âm tiết thứ nhất</b>: <i>MU-sic, SING-er, CON-cert, TA-lent, HAP-py</i>.",
   r"Phần lớn <b>động từ</b> hai âm tiết có trọng âm rơi vào <b>âm tiết thứ hai</b>: <i>per-FORM, en-JOY, at-TEND, re-LAX, de-CIDE</i>.",
   r"Một số ngoại lệ cần ghi nhớ: <i>ho-TEL, gui-TAR</i> (danh từ nhấn âm 2); <i>HAP-pen, LIS-ten, VI-sit</i> (động từ nhấn âm 1).",
  ], S(360, 100, stress([("mu-sic", 0), ("per-form", 1)]), T(250, 50, "danh từ: âm 1", "t sm a"), T(250, 90, "động từ: âm 2", "t sm a"), cap="Ô tô đậm là âm tiết nhận trọng âm"),
  [(r"Chọn từ có trọng âm khác", r"Xác định từ loại của từng từ, áp dụng quy tắc danh/tính từ – âm 1, động từ – âm 2, rồi kiểm tra ngoại lệ.",
    [(r"Chọn từ có trọng âm khác: <i>A. concert B. singer C. perform D. talent</i>", [
      r"concert, singer, talent là danh từ hai âm tiết ⇒ nhấn âm 1.",
      r"perform là động từ hai âm tiết ⇒ nhấn âm 2: per-FORM.",
      r"Vậy đáp án là C. perform."])]),
  ]),
 ]),
CH(r"Unit 4. For a Better Community", [
  r"Chủ đề: hoạt động tình nguyện (volunteer work), giúp đỡ cộng đồng, quyên góp (donate).",
  r"Ngữ pháp: <b>quá khứ đơn và quá khứ tiếp diễn</b> với <b>when</b> và <b>while</b>.",
  r"Phát âm: <b>trọng âm từ ba âm tiết</b>; cấu tạo từ với hậu tố <b>-ful / -less</b>.",
 ], [
 U(r"Quá khứ đơn và quá khứ tiếp diễn với when, while", [
   r"<b>Quá khứ đơn</b> (S + V2/V-ed): hành động đã xảy ra và kết thúc trong quá khứ. <b>Quá khứ tiếp diễn</b> (S + was/were + V-ing): hành động đang diễn ra tại một thời điểm trong quá khứ.",
   r"Hành động đang diễn ra (QKTD) thì <b>bị một hành động khác xen vào</b> (QKĐ): <i>I was cleaning the park <b>when</b> it started to rain.</i> / <i><b>While</b> we were packing gifts, the reporter arrived.</i>",
   r"Hai hành động <b>cùng diễn ra song song</b> trong quá khứ: <b>While</b> + QKTD, QKTD: <i>While some volunteers were painting the walls, others were planting trees.</i>",
   r"Mẹo: <b>while</b> thường đi với hành động kéo dài (V-ing); <b>when</b> thường đi với hành động ngắn, xen vào (V2/V-ed).",
  ], S(380, 112, Ar(20, 60, 365, 60, "s"), R(70, 48, 220, 24, "s f2", 6), T(140, 65, "was cleaning (QKTD)", "t sm"), Ar(240, 22, 240, 46, "s a"), T(240, 15, "it started to rain (QKĐ)", "t sm a"), T(180, 106, "when / while", "t b"), cap="Hành động ngắn (QKĐ) xen vào hành động đang diễn ra (QKTD)"),
  [(r"Chia động từ với when / while", r"Hành động kéo dài, làm nền ⇒ quá khứ tiếp diễn; hành động ngắn xen vào ⇒ quá khứ đơn; hai hành động song song sau while ⇒ đều tiếp diễn.",
    [(r"Chia động từ: <i>a) When we (arrive), the children (wait) for us. b) While I (teach) the kids, my friend (cook) lunch.</i>", [
      r"Câu a: “arrive” là hành động ngắn xen vào ⇒ <i>arrived</i>; “wait” đang diễn ra ⇒ <i>were waiting</i>.",
      r"Câu b: hai hành động diễn ra song song ⇒ cả hai dùng quá khứ tiếp diễn: <i>was teaching</i>, <i>was cooking</i>.",
      r"Vậy: a) arrived, were waiting; b) was teaching, was cooking."])]),
   (r"Nối câu bằng when / while", r"Đặt while trước mệnh đề có hành động kéo dài; when trước mệnh đề có hành động ngắn.",
    [(r"Nối câu: <i>She was walking home. She saw an old man fall down.</i>", [
      r"“was walking home” là hành động kéo dài ⇒ đi với while.",
      r"“saw an old man fall down” là hành động ngắn xen vào ⇒ đi với when.",
      r"Vậy có thể viết: <i>While she was walking home, she saw an old man fall down.</i> hoặc <i>She was walking home when she saw an old man fall down.</i>"])]),
  ]),
 U(r"Từ vựng tình nguyện, hậu tố -ful/-less và trọng âm ba âm tiết", [
   r"Từ vựng: <b>volunteer</b> (tình nguyện viên; làm tình nguyện), <b>donate</b> (quyên góp) → <b>donation</b>, <b>community</b> (cộng đồng), <b>disadvantaged</b> (thiệt thòi), <b>remote area</b> (vùng sâu, vùng xa), <b>benefit</b> (lợi ích), <b>make a difference</b> (tạo ra sự thay đổi).",
   r"Hậu tố <b>-ful</b> mang nghĩa “có, đầy” và <b>-less</b> mang nghĩa “không có”: <i>help → helpful / helpless, care → careful / careless, use → useful / useless, hope → hopeful / hopeless</i>.",
   r"Trọng âm từ ba âm tiết: danh từ, tính từ thường nhấn <b>âm 1</b> (<i>BEN-e-fit, CA-re-ful</i>); khi từ có hậu tố <b>-ful, -less</b> thì trọng âm giữ nguyên như từ gốc (<i>HELP → HELP-ful</i>). Một số từ nhấn âm 3: <i>vol-un-TEER, en-gi-NEER</i>.",
  ], S(360, 120, stress([("ben-e-fit", 0), ("vol-un-teer", 2)], y=15), T(270, 34, "danh từ: âm 1", "t sm a"), T(270, 74, "-eer: âm cuối", "t sm a"), T(180, 112, "help → helpful / helpless", "t sm"), cap="Trọng âm và hậu tố -ful / -less"),
  [(r"Cấu tạo từ với -ful / -less", r"Xác định nghĩa câu là tích cực (có) hay phủ định (không có) để chọn -ful hoặc -less; kiểm tra vị trí cần tính từ.",
    [(r"Dùng dạng đúng của từ trong ngoặc: <i>a) The volunteers were very (help). b) Without a home, the flood victims felt (hope).</i>", [
      r"Câu a: sau “very” cần tính từ, nghĩa tích cực (hay giúp đỡ) ⇒ <i>helpful</i>.",
      r"Câu b: mất nhà, nghĩa tiêu cực “tuyệt vọng” ⇒ <i>hopeless</i>.",
      r"Vậy: a) helpful; b) hopeless."])]),
  ]),
 ]),
CH(r"Unit 5. Inventions", [
  r"Chủ đề: phát minh (inventions), thiết bị công nghệ, lợi ích và tác hại của phát minh.",
  r"Ngữ pháp: <b>thì hiện tại hoàn thành</b>; <b>danh động từ và động từ nguyên mẫu</b> để nói về mục đích, công dụng.",
  r"Phát âm: <b>trọng âm từ có trên ba âm tiết</b>.",
 ], [
 U(r"Thì hiện tại hoàn thành (Present perfect)", [
   r"Cấu trúc: <b>S + have/has + V3/V-ed</b>. Phủ định: haven't/hasn't + V3. Nghi vấn: Have/Has + S + V3?",
   r"Cách dùng: hành động bắt đầu trong quá khứ, <b>kéo dài đến hiện tại</b> (với <b>for</b> + khoảng thời gian, <b>since</b> + mốc thời gian); trải nghiệm (<b>ever, never</b>); hành động vừa xảy ra (<b>just, already, yet, recently</b>), kết quả còn ở hiện tại.",
   r"Phân biệt với quá khứ đơn: quá khứ đơn có thời điểm xác định đã kết thúc (yesterday, in 2010, ago); hiện tại hoàn thành không nêu thời điểm cụ thể. Ví dụ: <i>I have used this app for two years.</i> / <i>I bought this laptop in 2023.</i>",
  ], S(380, 110, Ar(20, 60, 365, 60, "s"), C(70, 60, 6, "s f1"), C(300, 60, 6, "s f1"), L(70, 60, 300, 60, "s a"), T(70, 40, "since 2020", "t sm"), T(300, 40, "now", "t b"), T(185, 52, "for 6 years", "t sm a"), T(185, 90, "I have used it since 2020.", "t sm"), cap="Hiện tại hoàn thành: từ quá khứ kéo dài đến hiện tại"),
  [(r"Chia động từ hiện tại hoàn thành hay quá khứ đơn", r"Có thời điểm quá khứ xác định (ago, last, in + năm đã qua) ⇒ quá khứ đơn; có for/since, ever/never, just/already/yet ⇒ hiện tại hoàn thành.",
    [(r"Chia động từ: <i>a) Smartphones (change) our lives since they appeared. b) Alexander Graham Bell (invent) the telephone in 1876. c) (you / ever / use) a 3D printer?</i>", [
      r"Câu a: có “since” ⇒ hiện tại hoàn thành, chủ ngữ số nhiều ⇒ <i>have changed</i>.",
      r"Câu b: có mốc “in 1876” đã kết thúc ⇒ quá khứ đơn: <i>invented</i>.",
      r"Câu c: hỏi về trải nghiệm với “ever” ⇒ <i>Have you ever used</i>.",
      r"Vậy: a) have changed; b) invented; c) Have you ever used."])]),
   (r"Dùng for và since", r"for + khoảng thời gian (two days, ten years); since + mốc thời gian (2015, last Monday, I was a child).",
    [(r"Điền for/since: <i>a) We have had this robot vacuum ___ six months. b) She has worked as an engineer ___ 2019.</i>", [
      r"Câu a: “six months” là khoảng thời gian ⇒ <i>for</i>.",
      r"Câu b: “2019” là mốc thời gian ⇒ <i>since</i>.",
      r"Vậy: a) for; b) since."])]),
  ]),
 U(r"Nói về công dụng: used for + V-ing, used to + V", [
   r"Diễn tả công dụng, mục đích của một phát minh/thiết bị: <b>be used for + V-ing</b> hoặc <b>be used to + V</b>. Ví dụ: <i>A laptop is used for storing information.</i> = <i>A laptop is used to store information.</i>",
   r"Có thể dùng <b>to V</b> hoặc <b>in order to / so as to + V</b> để chỉ mục đích: <i>We use robots to do dangerous jobs.</i>",
   r"Phân biệt: <b>be used to + V-ing</b> nghĩa là “quen với” (<i>I'm used to studying online.</i>); <b>used to + V</b> (không có be) là “đã từng” (<i>People used to write letters by hand.</i>).",
  ], S(360, 112, two("be used for", "+ V-ing", "be used to", "+ V (nguyên mẫu)", "for storing data", "to store data"), cap="Hai cách nói về công dụng của thiết bị"),
  [(r"Viết câu về công dụng của phát minh", r"Chủ ngữ là đồ vật + is/are used for + V-ing / is/are used to + V + phần còn lại.",
    [(r"Viết hai cách: <i>a solar charger / charge phones using sunlight</i>.", [
      r"Cách 1 dùng <i>used for + V-ing</i>: charge → charging.",
      r"Cách 2 dùng <i>used to + V</i>: giữ nguyên “charge”.",
      r"Vậy: <i>A solar charger is used for charging phones using sunlight.</i> = <i>A solar charger is used to charge phones using sunlight.</i>"])]),
  ]),
 U(r"Từ vựng phát minh và trọng âm từ nhiều âm tiết", [
   r"Từ vựng: <b>invent</b> → <b>invention</b> → <b>inventor</b>; <b>device</b> (thiết bị), <b>patent</b> (bằng sáng chế), <b>economical</b> (tiết kiệm), <b>portable</b> (xách tay), <b>artificial intelligence (AI)</b>, <b>3D printer</b>, <b>laptop</b>, <b>robot</b>.",
   r"Trọng âm: các từ tận cùng bằng <b>-tion, -sion, -ic, -ical, -ity</b> thường nhấn <b>âm tiết ngay trước</b> hậu tố: <i>in-VEN-tion, e-co-NOM-ic, e-co-NOM-i-cal, tech-no-LOG-i-cal, a-BIL-i-ty</i>.",
   r"Từ tận cùng <b>-ee, -eer, -ese</b> thường nhấn ngay hậu tố: <i>en-gi-NEER, Vi-et-nam-ESE</i>.",
  ], S(380, 112, stress([("in-ven-tion", 1), ("e-co-nom-i-cal", 2)], y=15), T(320, 34, "trước -tion", "t sm a"), T(320, 74, "trước -ical", "t sm a"), cap="Nhấn âm tiết ngay trước -tion, -ical"),
  [(r"Xác định trọng âm theo hậu tố", r"Tìm hậu tố của từ, áp dụng quy tắc nhấn ngay trước -tion/-ic/-ical/-ity hoặc nhấn vào -ee/-eer/-ese.",
    [(r"Chọn từ có trọng âm khác: <i>A. invention B. technology C. electric D. engineer</i>", [
      r"in-VEN-tion (âm 2, trước -tion); tech-NOL-o-gy (âm 2); e-LEC-tric (âm 2, trước -ic).",
      r"en-gi-NEER nhấn âm 3 (hậu tố -eer).",
      r"Vậy đáp án là D. engineer."])]),
  ]),
 ]),
CH(r"Unit 6. Gender Equality", [
  r"Chủ đề: bình đẳng giới (gender equality), cơ hội ngang nhau trong học tập, việc làm; định kiến giới.",
  r"Ngữ pháp: <b>câu bị động với động từ khuyết thiếu</b>.",
  r"Phát âm: <b>trọng âm từ hai âm tiết có cùng cách viết</b> (danh từ/động từ).",
 ], [
 U(r"Câu bị động với động từ khuyết thiếu", [
   r"Cấu trúc: <b>S + modal verb + be + V3/V-ed (+ by O)</b>, trong đó modal là can, could, should, must, may, might, will, have to…",
   r"Ví dụ: <i>Women should be given equal opportunities.</i> (Phụ nữ nên được trao cơ hội ngang bằng.) / <i>Girls can't be prevented from going to school.</i>",
   r"Phủ định: <b>modal + not + be + V3</b> (<i>Women must not be treated unfairly.</i>). Nghi vấn: <b>Modal + S + be + V3?</b> (<i>Can this job be done by women?</i>).",
   r"Với <b>have to</b>: <i>have/has to be + V3</i>: <i>Housework has to be shared.</i>",
  ], S(380, 110, boxes([("Modal", "can / should"), ("be", "luôn giữ nguyên"), ("V3/V-ed", "given, done")], y=20, w=110, gap=18, W=380), T(190, 96, "Women should be given equal pay.", "t sm a"), cap="Câu bị động với động từ khuyết thiếu"),
  [(r"Chuyển câu chủ động có modal sang bị động", r"Giữ nguyên động từ khuyết thiếu, thêm be (nguyên mẫu) + V3; đưa tân ngữ lên làm chủ ngữ; bỏ by people/they/we nếu không cần.",
    [(r"Chuyển sang bị động: <i>a) We should encourage girls to study science. b) Companies must pay men and women equally.</i>", [
      r"Câu a: tân ngữ “girls” ⇒ <i>Girls should be encouraged to study science.</i> (bỏ by us).",
      r"Câu b: tân ngữ “men and women” ⇒ <i>Men and women must be paid equally (by companies).</i>",
      r"Vậy: a) Girls should be encouraged to study science. b) Men and women must be paid equally."])]),
  ]),
 U(r"Từ vựng bình đẳng giới và trọng âm danh từ – động từ", [
   r"Từ vựng: <b>gender equality</b> (bình đẳng giới), <b>discrimination</b> (sự phân biệt đối xử), <b>equal pay / equal opportunities</b>, <b>stereotype</b> (định kiến), <b>housework / domestic chores</b>, <b>leadership</b>, <b>physical strength</b>, <b>surgeon, pilot, firefighter</b> (nghề trước đây bị coi là “của nam”).",
   r"Nhiều từ hai âm tiết <b>viết giống nhau</b>: là <b>danh từ</b> thì nhấn <b>âm 1</b>, là <b>động từ</b> thì nhấn <b>âm 2</b>: <i>REcord (n) – reCORD (v), PREsent (n) – preSENT (v), INcrease (n) – inCREASE (v), EXport – exPORT, OBject – obJECT</i>.",
   r"Ví dụ: <i>There has been an INcrease in women leaders.</i> / <i>We must inCREASE women's participation.</i>",
  ], S(360, 100, stress([("re-cord", 0), ("re-cord", 1)], y=15), T(200, 34, "danh từ (n): âm 1", "t sm a"), T(200, 74, "động từ (v): âm 2", "t sm a"), cap="Cùng chữ viết, khác trọng âm theo từ loại"),
  [(r"Xác định trọng âm theo từ loại", r"Xác định từ đang là danh từ hay động từ trong câu (sau mạo từ/tính từ ⇒ danh từ; sau chủ ngữ, to, modal ⇒ động từ) rồi áp dụng quy tắc.",
    [(r"Từ in đậm nhấn âm nào? <i>a) They will <b>present</b> their report tomorrow. b) She bought me a <b>present</b>.</i>", [
      r"Câu a: “present” đứng sau “will” ⇒ động từ ⇒ nhấn âm 2: pre-SENT.",
      r"Câu b: “present” đứng sau mạo từ “a” ⇒ danh từ ⇒ nhấn âm 1: PRE-sent.",
      r"Vậy: a) pre-SENT (động từ); b) PRE-sent (danh từ)."])]),
  ]),
 ]),
CH(r"Unit 7. Viet Nam and International Organisations", [
  r"Chủ đề: Việt Nam và các tổ chức quốc tế: UN (Liên hợp quốc), ASEAN, WTO, UNICEF, WHO, UNDP.",
  r"Ngữ pháp: <b>so sánh hơn và so sánh nhất</b> của tính từ; <b>mạo từ</b> a/an/the.",
  r"Phát âm: <b>trọng âm từ ba âm tiết</b> (ôn tập).",
 ], [
 U(r"So sánh hơn và so sánh nhất", [
   r"<b>So sánh hơn</b>: tính từ ngắn <b>adj-er + than</b>; tính từ dài <b>more + adj + than</b>. Ví dụ: <i>The UN is bigger than ASEAN.</i> / <i>This programme is more effective than that one.</i>",
   r"<b>So sánh nhất</b>: tính từ ngắn <b>the + adj-est</b>; tính từ dài <b>the most + adj</b>. Ví dụ: <i>The UN is the largest international organisation.</i>",
   r"Bất quy tắc: <b>good – better – the best</b>; <b>bad – worse – the worst</b>; <b>far – farther/further – the farthest/furthest</b>; <b>many/much – more – the most</b>; <b>little – less – the least</b>.",
   r"Tăng mức độ so sánh hơn bằng <b>much, far, a lot</b>: <i>much more developed</i>.",
  ], S(380, 112, table(15, 10, [["Tính từ", "So sánh hơn", "So sánh nhất"], ["big", "bigger", "the biggest"], ["important", "more important", "the most important"], ["good", "better", "the best"]], [100, 120, 130], rh=24), cap="Các dạng so sánh của tính từ"),
  [(r"Viết dạng so sánh đúng", r"Đếm âm tiết, xác định ngắn/dài/bất quy tắc; có than ⇒ so sánh hơn; có the … in/of ⇒ so sánh nhất.",
    [(r"Chia tính từ: <i>a) Viet Nam's economy is (strong) than it was 20 years ago. b) UNICEF is one of (famous) organisations for children. c) This is (good) result we have ever had.</i>", [
      r"Câu a: có “than”, strong là tính từ ngắn ⇒ <i>stronger</i>.",
      r"Câu b: “one of …” + so sánh nhất, famous là tính từ dài ⇒ <i>the most famous</i>.",
      r"Câu c: so sánh nhất của good ⇒ <i>the best</i>.",
      r"Vậy: a) stronger; b) the most famous; c) the best."])]),
  ]),
 U(r"Mạo từ a/an/the và các tổ chức quốc tế", [
   r"<b>a / an</b> (mạo từ không xác định) dùng với danh từ đếm được số ít, nhắc đến lần đầu: <b>a</b> trước phụ âm (<i>a member, a university</i>), <b>an</b> trước nguyên âm (<i>an organisation, an hour</i>) – xét theo <b>âm</b>, không theo chữ cái.",
   r"<b>the</b> (mạo từ xác định): vật đã được nhắc tới, vật duy nhất (<i>the sun, the world</i>), so sánh nhất, tên tổ chức có “of” hoặc dạng viết tắt đọc từng chữ (<i>the United Nations, the WTO</i>). Không dùng mạo từ với từ viết tắt đọc như một từ: <i>ASEAN, UNICEF</i>.",
   r"Mốc gắn với Việt Nam: gia nhập <b>Liên hợp quốc</b> năm <b>1977</b>, <b>ASEAN</b> năm <b>1995</b>, <b>WTO</b> năm <b>2007</b>. UNICEF hỗ trợ trẻ em; WHO chăm lo sức khoẻ; UNDP hỗ trợ phát triển.",
  ], S(400, 110, Ar(15, 55, 390, 55, "s"), *[C(x, 55, 6, "s f1") + T(x, 38, y, "t b") + T(x, 80, n, "t sm") for x, y, n in [(70, "1977", "Liên hợp quốc"), (200, "1995", "ASEAN"), (330, "2007", "WTO")]], cap="Việt Nam gia nhập các tổ chức quốc tế"),
  [(r"Điền mạo từ thích hợp", r"Xét danh từ đếm được số ít/lần đầu nhắc ⇒ a/an (theo âm đầu); đã xác định, duy nhất, tên tổ chức có “of”/viết tắt đọc từng chữ ⇒ the; ASEAN, UNICEF ⇒ không mạo từ.",
    [(r"Điền a/an/the hoặc Ø: <i>Viet Nam joined ___ United Nations in 1977. It became ___ member of ___ ASEAN in 1995. UNICEF is ___ organisation that helps children.</i>", [
      r"“United Nations” là tên tổ chức dạng số nhiều ⇒ <i>the</i>.",
      r"“member” danh từ số ít, nhắc lần đầu, âm đầu /m/ ⇒ <i>a</i>.",
      r"“ASEAN” đọc như một từ ⇒ không dùng mạo từ (Ø).",
      r"“organisation” bắt đầu bằng nguyên âm /ɔː/ ⇒ <i>an</i>.",
      r"Vậy: the – a – Ø – an."])]),
  ]),
 ]),
CH(r"Unit 8. New Ways to Learn", [
  r"Chủ đề: cách học mới: học trực tuyến (online learning), học kết hợp (blended learning), dùng thiết bị điện tử khi học.",
  r"Ngữ pháp: <b>mệnh đề quan hệ</b> xác định và không xác định (who, which, that, whose).",
  r"Phát âm: <b>trọng âm từ có tận cùng -tion, -sion, -ic</b>.",
 ], [
 U(r"Mệnh đề quan hệ xác định (Defining relative clauses)", [
   r"Mệnh đề quan hệ bổ nghĩa cho danh từ đứng trước. <b>Mệnh đề xác định</b> cần thiết để biết người/vật nào được nói tới; <b>không có dấu phẩy</b>.",
   r"Đại từ quan hệ: <b>who</b> (người, làm chủ ngữ/tân ngữ), <b>which</b> (vật), <b>that</b> (người hoặc vật, thay who/which trong mệnh đề xác định), <b>whose + N</b> (sở hữu: của người/vật đó).",
   r"Khi đại từ quan hệ làm <b>tân ngữ</b> trong mệnh đề xác định, có thể lược bỏ: <i>The app (that) I use is free.</i>",
   r"Ví dụ: <i>A teacher who gives online lessons must have good IT skills.</i> / <i>The student whose laptop broke borrowed mine.</i>",
  ], S(380, 122, table(15, 10, [["Đại từ", "Thay cho", "Ví dụ"], ["who", "người", "the boy who sits here"], ["which", "vật", "the app which I use"], ["that", "người / vật", "the book that I read"], ["whose", "sở hữu", "the girl whose bag is red"]], [70, 90, 190], rh=21), cap="Các đại từ quan hệ thường dùng"),
  [(r"Nối câu bằng đại từ quan hệ", r"Tìm danh từ lặp lại ở hai câu → thay danh từ/đại từ ở câu sau bằng who/which/that/whose → đặt mệnh đề ngay sau danh từ được bổ nghĩa.",
    [(r"Nối câu: <i>a) The girl is my classmate. She won the online quiz. b) This is the website. I learn English on it. c) I know a boy. His father is a programmer.</i>", [
      r"Câu a: “She” chỉ người, làm chủ ngữ ⇒ <i>who</i>: <i>The girl who won the online quiz is my classmate.</i>",
      r"Câu b: “it” chỉ vật ⇒ <i>which</i>: <i>This is the website which I learn English on.</i>",
      r"Câu c: “His father” chỉ sở hữu ⇒ <i>whose father</i>: <i>I know a boy whose father is a programmer.</i>",
      r"Vậy ba câu dùng lần lượt who, which, whose."])]),
  ]),
 U(r"Mệnh đề quan hệ không xác định (Non-defining relative clauses)", [
   r"<b>Mệnh đề không xác định</b> chỉ bổ sung thông tin cho danh từ <b>đã xác định rõ</b> (tên riêng, có this/that/my…); được tách bằng <b>dấu phẩy</b>; bỏ đi câu vẫn đủ nghĩa.",
   r"Trong mệnh đề không xác định <b>không dùng that</b> và <b>không được lược bỏ</b> đại từ quan hệ. Ví dụ: <i>Mr Nam, who teaches us IT, is very patient.</i>",
   r"Ví dụ với vật: <i>Blended learning, which combines online and face-to-face lessons, is becoming popular.</i>",
  ], S(380, 105, two("Xác định", "không dấu phẩy", "Không xác định", "có dấu phẩy", "dùng được that", "không dùng that"), cap="Phân biệt hai loại mệnh đề quan hệ"),
  [(r"Thêm dấu phẩy và chọn đại từ quan hệ", r"Danh từ đã xác định (tên riêng, my, this…) ⇒ mệnh đề không xác định: dùng dấu phẩy, who/which, không that.",
    [(r"Nối câu: <i>My laptop is very light. My parents bought it last year.</i>", [
      r"“My laptop” đã xác định (có my) ⇒ mệnh đề không xác định, có dấu phẩy.",
      r"“it” chỉ vật, làm tân ngữ ⇒ dùng <i>which</i> (không dùng that, không lược bỏ).",
      r"Vậy: <i>My laptop, which my parents bought last year, is very light.</i>"])]),
  ]),
 U(r"Từ vựng học tập kiểu mới", [
   r"Từ vựng: <b>online learning</b> (học trực tuyến), <b>face-to-face learning</b> (học trực tiếp), <b>blended learning</b> (học kết hợp), <b>platform</b> (nền tảng), <b>access</b> (truy cập), <b>digital device</b>, <b>self-study</b>, <b>interact</b> → <b>interaction</b>, <b>flexible</b> (linh hoạt), <b>distraction</b> (sự xao nhãng).",
   r"Ưu điểm học trực tuyến: <b>flexible</b> về thời gian, địa điểm; học theo tốc độ riêng; nhiều tài liệu. Nhược điểm: thiếu tương tác trực tiếp, dễ xao nhãng, phụ thuộc vào kết nối Internet.",
   r"Trọng âm: từ tận cùng <b>-tion, -sion, -ic</b> nhấn âm tiết ngay trước: <i>in-ter-AC-tion, dis-TRAC-tion, e-lec-TRON-ic, dis-CUS-sion</i>.",
  ], S(360, 125, tree("Blended learning", [("Online", "linh hoạt"), ("Face-to-face", "tương tác"), ("Self-study", "tự học")], w=112), cap="Học kết hợp: trực tuyến + trực tiếp + tự học"),
  [(r"Hoàn thành câu với từ vựng chủ đề", r"Xác định từ loại cần điền, dựa vào nghĩa cả câu để chọn từ.",
    [(r"Chọn từ: <i>flexible / distractions / blended</i>. <i>a) ___ learning mixes online and classroom lessons. b) Online courses are ___, so you can study at any time. c) Turn off notifications to avoid ___.</i>", [
      r"Câu a: kiểu học kết hợp ⇒ <i>Blended</i>.",
      r"Câu b: sau “are” cần tính từ, nghĩa học bất cứ lúc nào ⇒ <i>flexible</i>.",
      r"Câu c: sau “avoid” cần danh từ, nghĩa sự xao nhãng ⇒ <i>distractions</i>.",
      r"Vậy: a) Blended; b) flexible; c) distractions."])]),
  ]),
 ]),
CH(r"Unit 9. Protecting the Environment", [
  r"Chủ đề: bảo vệ môi trường: phá rừng (deforestation), biến đổi khí hậu, động vật có nguy cơ tuyệt chủng, đa dạng sinh học.",
  r"Ngữ pháp: <b>câu tường thuật</b> (reported speech) dạng câu kể.",
  r"Phát âm: <b>trọng âm câu</b> – nhấn vào từ mang nội dung.",
 ], [
 U(r"Câu tường thuật dạng câu kể (Reported statements)", [
   r"Dùng động từ tường thuật <b>said (that)</b> hoặc <b>told + O + (that)</b>: <i>He said (that)…</i> / <i>He told me (that)…</i>",
   r"Khi động từ tường thuật ở quá khứ, <b>lùi thì</b>: hiện tại đơn → quá khứ đơn; hiện tại tiếp diễn → quá khứ tiếp diễn; hiện tại hoàn thành / quá khứ đơn → quá khứ hoàn thành; will → would; can → could; must → had to.",
   r"Đổi <b>đại từ</b> theo người nói/nghe và đổi <b>trạng từ</b>: now → then; today → that day; tomorrow → the next day / the following day; yesterday → the day before; here → there; this → that; ago → before.",
   r"Ví dụ: <i>“We are planting trees now,” she said.</i> → <i>She said (that) they were planting trees then.</i>",
  ], S(380, 128, table(15, 8, [["Lời nói trực tiếp", "Câu tường thuật"], ["present simple", "past simple"], ["present continuous", "past continuous"], ["will / can", "would / could"], ["today / tomorrow", "that day / the next day"]], [160, 190], rh=23), cap="Quy tắc lùi thì và đổi trạng từ"),
  [(r"Chuyển câu trực tiếp sang câu tường thuật", r"Chọn said/told → bỏ ngoặc kép, thêm that → đổi đại từ → lùi thì → đổi trạng từ thời gian, nơi chốn.",
    [(r"Chuyển: <i>a) “Deforestation is destroying animals' habitats,” the scientist said. b) “I will join the clean-up campaign tomorrow,” Lan told me.</i>", [
      r"Câu a: hiện tại tiếp diễn “is destroying” → quá khứ tiếp diễn <i>was destroying</i>.",
      r"Câu a: <i>The scientist said (that) deforestation was destroying animals' habitats.</i>",
      r"Câu b: “I” → <i>she</i>; “will” → <i>would</i>; “tomorrow” → <i>the next day</i>.",
      r"Vậy: a) The scientist said that deforestation was destroying animals' habitats. b) Lan told me that she would join the clean-up campaign the next day."])]),
  ]),
 U(r"Từ vựng bảo vệ môi trường và trọng âm câu", [
   r"Từ vựng: <b>deforestation</b> (phá rừng), <b>habitat</b> (môi trường sống), <b>endangered species</b> (loài có nguy cơ tuyệt chủng), <b>biodiversity</b> (đa dạng sinh học), <b>climate change</b>, <b>global warming</b>, <b>greenhouse gas</b>, <b>pollution</b>, <b>ecosystem</b>, <b>wildlife</b>.",
   r"Hậu quả – giải pháp: deforestation → loss of habitats → species become endangered; giải pháp: <b>plant trees</b>, <b>protect wildlife</b>, <b>use renewable energy</b>, <b>reduce plastic waste</b>.",
   r"<b>Trọng âm câu</b>: thường nhấn vào <b>từ nội dung</b> (danh từ, động từ chính, tính từ, trạng từ, từ để hỏi) và đọc lướt <b>từ chức năng</b> (mạo từ, giới từ, đại từ, trợ động từ): <i>We MUST PROtect the RAINforest.</i>",
  ], S(380, 112, boxes([("Deforestation", "phá rừng"), ("Habitat loss", "mất nơi sống"), ("Endangered", "nguy cơ")], y=20, w=112, gap=16, W=380), T(190, 100, "Giải pháp: plant trees, protect wildlife", "t sm a"), cap="Chuỗi nguyên nhân – hậu quả"),
  [(r"Hoàn thành đoạn văn với từ vựng chủ đề", r"Đọc ý chính đoạn văn, xác định từ loại và mối quan hệ nguyên nhân – hậu quả để điền từ.",
    [(r"Điền <i>habitats / endangered / deforestation</i>: <i>___ is a serious problem. When forests are cut down, many animals lose their ___, and some species become ___.</i>", [
      r"Chỗ 1: chủ ngữ là một vấn đề liên quan đến chặt rừng ⇒ <i>Deforestation</i>.",
      r"Chỗ 2: sau “their” cần danh từ, thứ động vật mất đi ⇒ <i>habitats</i>.",
      r"Chỗ 3: sau “become” cần tính từ ⇒ <i>endangered</i>.",
      r"Vậy: Deforestation – habitats – endangered."])]),
  ]),
 ]),
CH(r"Unit 10. Ecotourism", [
  r"Chủ đề: du lịch sinh thái (ecotourism), du lịch bền vững, tác động của du lịch đến môi trường và cộng đồng địa phương.",
  r"Ngữ pháp: <b>câu điều kiện loại 1 và loại 2</b>.",
  r"Phát âm: <b>ngữ điệu</b> trong câu hỏi (lên giọng/xuống giọng).",
 ], [
 U(r"Câu điều kiện loại 1", [
   r"Diễn tả điều kiện <b>có thể xảy ra</b> ở hiện tại hoặc tương lai và kết quả của nó.",
   r"Cấu trúc: <b>If + S + V (hiện tại đơn), S + will/can/may + V</b>. Ví dụ: <i>If tourists leave litter, the beach will become polluted.</i>",
   r"Mệnh đề if có thể đứng sau (không cần dấu phẩy): <i>The forest will be safe if we protect it.</i> <b>Unless = If … not</b>: <i>Unless we act now, many species will disappear.</i>",
   r"Lưu ý: không dùng <i>will</i> trong mệnh đề if.",
  ], S(380, 100, boxes([("If + hiện tại đơn", "điều kiện có thật"), ("will + V", "kết quả có thể")], y=20, w=150, gap=30, W=380), T(190, 92, "If it rains, we will stay at the eco-lodge.", "t sm a"), cap="Câu điều kiện loại 1"),
  [(r"Chia động từ câu điều kiện loại 1", r"Mệnh đề if dùng hiện tại đơn; mệnh đề chính dùng will/can/may + V nguyên mẫu.",
    [(r"Chia động từ: <i>a) If we (stay) with a local family, we (learn) about their culture. b) Unless visitors (follow) the rules, they (damage) the coral reefs.</i>", [
      r"Câu a: mệnh đề if hiện tại đơn ⇒ <i>stay</i>; mệnh đề chính ⇒ <i>will learn</i>.",
      r"Câu b: unless + hiện tại đơn (khẳng định) ⇒ <i>follow</i>; mệnh đề chính ⇒ <i>will damage</i>.",
      r"Vậy: a) stay, will learn; b) follow, will damage."])]),
  ]),
 U(r"Câu điều kiện loại 2", [
   r"Diễn tả điều kiện <b>không có thật ở hiện tại</b> hoặc khó xảy ra ở tương lai, và kết quả giả định.",
   r"Cấu trúc: <b>If + S + V2/V-ed (quá khứ đơn), S + would/could/might + V</b>. Ví dụ: <i>If I had more money, I would go on an eco-tour to Phu Quoc.</i>",
   r"Với động từ <i>be</i>, dùng <b>were</b> cho mọi ngôi: <i>If I were you, I would choose an eco-friendly hotel.</i> (lời khuyên).",
   r"So sánh: loại 1 – có thể xảy ra (<i>If I have time, I will go.</i>); loại 2 – trái thực tế (<i>If I had time, I would go.</i> = thực tế tôi không có thời gian).",
  ], S(380, 112, table(15, 10, [["Loại", "Mệnh đề If", "Mệnh đề chính", "Ý nghĩa"], ["1", "hiện tại đơn", "will + V", "có thể xảy ra"], ["2", "quá khứ đơn", "would + V", "trái hiện tại"]], [45, 100, 100, 105], rh=28), cap="So sánh câu điều kiện loại 1 và loại 2"),
  [(r"Viết câu điều kiện loại 2 từ tình huống thực tế", r"Đảo nghĩa thực tế: khẳng định ↔ phủ định; hiện tại → quá khứ đơn trong mệnh đề if; will/can → would/could trong mệnh đề chính.",
    [(r"Viết lại: <i>I don't live near the national park, so I can't visit it often.</i>", [
      r"Thực tế: không sống gần ⇒ giả định ngược lại: <i>If I lived near the national park</i>.",
      r"Thực tế: không thể thăm ⇒ giả định: <i>I could visit it often</i>.",
      r"Vậy: <i>If I lived near the national park, I could visit it often.</i>"])]),
   (r"Chọn loại câu điều kiện", r"Điều kiện có thể xảy ra ⇒ loại 1; điều kiện trái thực tế hiện tại, lời khuyên “If I were you” ⇒ loại 2.",
    [(r"Chia động từ: <i>If I (be) you, I (not feed) the wild animals.</i>", [
      r"“If I … you” là tình huống không thể có thật, dùng để khuyên ⇒ loại 2.",
      r"Mệnh đề if dùng <i>were</i>; mệnh đề chính <i>wouldn't feed</i>.",
      r"Vậy: <i>If I were you, I wouldn't feed the wild animals.</i>"])]),
  ]),
 U(r"Du lịch sinh thái và ngữ điệu câu hỏi", [
   r"<b>Ecotourism</b> (du lịch sinh thái): du lịch có trách nhiệm đến các khu thiên nhiên, giúp <b>bảo tồn môi trường</b> và <b>mang lại lợi ích cho người dân địa phương</b>. Từ vựng: <b>eco-tour, local community, sustainable</b> (bền vững), <b>preserve / conserve</b> (bảo tồn), <b>souvenir</b>, <b>tour guide</b>, <b>impact</b> (tác động), <b>mass tourism</b> (du lịch đại trà).",
   r"Hành vi của du khách có trách nhiệm: không xả rác, không làm phiền động vật hoang dã, tôn trọng văn hoá địa phương, mua sản phẩm của người dân địa phương.",
   r"<b>Ngữ điệu</b>: câu hỏi Yes/No thường <b>lên giọng</b> ở cuối (<i>Have you ever been on an eco-tour? ↗</i>); câu hỏi có từ để hỏi (Wh-) thường <b>xuống giọng</b> (<i>Where did you go? ↘</i>).",
  ], S(380, 124, tree("Ecotourism", [("Nature", "bảo tồn"), ("Local people", "có thu nhập"), ("Tourists", "học hỏi")], w=112, W=380), cap="Ba lợi ích của du lịch sinh thái"),
  [(r"Xác định ngữ điệu câu hỏi", r"Câu hỏi bắt đầu bằng trợ động từ/động từ to be (Yes/No) ⇒ lên giọng; bắt đầu bằng What, Where, Why, How… ⇒ xuống giọng.",
    [(r"Xác định ngữ điệu: <i>a) Do you like ecotourism? b) What should tourists do to protect nature?</i>", [
      r"Câu a: bắt đầu bằng “Do” ⇒ câu hỏi Yes/No ⇒ lên giọng ↗ ở cuối.",
      r"Câu b: bắt đầu bằng “What” ⇒ câu hỏi Wh- ⇒ xuống giọng ↘ ở cuối.",
      r"Vậy: a) lên giọng; b) xuống giọng."])]),
  ]),
 ]),
]

G = {"10": G10}
