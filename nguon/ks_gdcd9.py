# Sổ tay Giáo dục công dân 9 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Giáo dục công dân"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

# --- hàm vẽ (chép từ ks_van6 / ks_anh6 / ks_gdcd7, không import chéo) ---
def boxes(items, y=40, w=104, h=46, gap=14, x0=None, cls=("s f1", "s f2"), W=360):
    """Hàng hộp nối bằng mũi tên: items là list (tiêu đề, dòng phụ)."""
    n = len(items); tot = n * w + (n - 1) * gap; x = x0 if x0 is not None else (W - tot) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, y0=14, w=106, W=360, rw=140):
    """Sơ đồ cây 1 gốc – nhiều nhánh."""
    n = len(kids); cx0 = W / 2; out = R(cx0 - rw / 2, y0, rw, 30, "s f1", 8) + T(cx0, y0 + 20, root, "t b")
    step = W / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(cx0, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 44, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "")
    return out

def two(a, a2, b, b2, y=25):
    return R(20, y, 150, 60, "s f1", 8) + T(95, y + 23, a, "t b") + T(95, y + 43, a2, "t sm") + R(190, y, 150, 60, "s f2", 8) + T(265, y + 23, b, "t b") + T(265, y + 43, b2, "t sm")

def scale(left, right, verdict):
    """Cán cân so sánh hai vế."""
    return (L(180, 30, 180, 120, "s") + L(80, 40, 280, 40, "s") + P([(160, 120), (200, 120), (180, 104)], "s f2")
            + L(80, 40, 60, 70, "s thin") + L(80, 40, 100, 70, "s thin") + L(280, 40, 260, 70, "s thin") + L(280, 40, 300, 70, "s thin")
            + R(20, 70, 120, 44, "s f1", 8) + T(80, 88, left[0], "t b") + T(80, 105, left[1], "t sm")
            + R(220, 70, 120, 44, "s f1", 8) + T(280, 88, right[0], "t b") + T(280, 105, right[1], "t sm")
            + T(180, 20, verdict, "t sm a"))

def matrix2(cells, top=("Gấp", "Không gấp"), side=("Quan trọng", "Ít quan trọng")):
    """Ma trận 2×2 (ví dụ ma trận Eisenhower): cells = [(tiêu đề, dòng phụ) × 4] theo hàng."""
    out = T(175, 16, top[0], "t b") + T(315, 16, top[1], "t b")
    out += T(52, 62, side[0], "t b") + T(52, 142, side[1], "t b")
    for i, (a, b) in enumerate(cells):
        r, c = divmod(i, 2)
        x, y = 110 + c * 140, 24 + r * 80
        out += R(x, y, 132, 72, "s f1" if i == 0 else ("s f2" if i in (1, 2) else "s"), 8) + T(x + 66, y + 32, a, "t b") + T(x + 66, y + 52, b, "t sm")
    return out

TH = r"Xử lí tình huống"
TH_M = r"Bước 1: xác định nhân vật và vấn đề đang gặp. Bước 2: đánh giá suy nghĩ, việc làm đúng hay sai, căn cứ vào chuẩn mực đạo đức hoặc quy định pháp luật. Bước 3: đề xuất cách ứng xử phù hợp, cụ thể, an toàn."

G9 = [
CH(r"Giáo dục đạo đức", [
  r"Sống có lí tưởng; khoan dung; tích cực tham gia các hoạt động cộng đồng.",
  r"Khách quan và công bằng; bảo vệ hoà bình.",
 ], [
 U(r"Bài 1. Sống có lí tưởng", [
   r"<b>Lí tưởng sống</b> là mục đích cao đẹp, tốt đẹp mà mỗi người hướng tới, phấn đấu đạt được trong cuộc đời; nó chi phối cách suy nghĩ, hành động và lối sống của con người.",
   r"<b>Sống có lí tưởng</b> là xác định được mục đích sống tốt đẹp, phù hợp với lợi ích của bản thân, gia đình, cộng đồng và đất nước; luôn suy nghĩ, hành động không mệt mỏi để thực hiện mục đích đó.",
   r"<b>Lí tưởng của thanh niên Việt Nam</b> hiện nay: phấn đấu vì mục tiêu xây dựng nước Việt Nam <i>dân giàu, nước mạnh, dân chủ, công bằng, văn minh</i>; học tập, rèn luyện để trở thành người công dân có ích, góp phần xây dựng và bảo vệ Tổ quốc.",
   r"<b>Ý nghĩa</b>: người sống có lí tưởng luôn có định hướng, động lực, biết vượt qua khó khăn, được mọi người tôn trọng; khi lí tưởng cá nhân gắn với lợi ích chung thì vừa phát triển bản thân, vừa đóng góp cho xã hội. Ví dụ tiêu biểu: nhiều thế hệ thanh niên đã \"xếp bút nghiên\" lên đường bảo vệ Tổ quốc; nhiều bạn trẻ ngày nay tình nguyện về vùng khó khăn dạy học, khám chữa bệnh.",
   r"<b>Rèn luyện</b>: xác định mục tiêu học tập, nghề nghiệp phù hợp; lập kế hoạch và kiên trì thực hiện; tham gia hoạt động của Đoàn, Đội và cộng đồng. Lưu ý: lí tưởng không phải ảo tưởng — mục tiêu phải phù hợp năng lực, hoàn cảnh; cần phê phán lối sống thực dụng, ích kỉ, buông thả, \"sống không mục đích\".",
  ], S(360, 110, boxes([("Lí tưởng", "mục đích cao đẹp"), ("Kế hoạch", "học tập, rèn luyện"), ("Hành động", "cống hiến")], y=30), cap="Từ lí tưởng đến hành động"),
  [(r"Nhận biết người sống có lí tưởng", r"Xét xem người đó có mục đích sống tốt đẹp, phù hợp lợi ích chung hay không và có hành động kiên trì để thực hiện mục đích đó hay không.",
    [(r"Ai là người sống có lí tưởng: (1) T. đặt mục tiêu trở thành bác sĩ để về quê chữa bệnh cho người nghèo, hằng ngày chăm chỉ học tập; (2) K. muốn giàu nhanh nên bỏ học đi theo các \"hội nhóm làm giàu\" trên mạng; (3) H. nói muốn làm kĩ sư nhưng không chịu học, suốt ngày chơi trò chơi điện tử?", [
      r"(1) T. có mục đích cao đẹp, gắn với lợi ích cộng đồng và có hành động cụ thể ⇒ sống có lí tưởng.",
      r"(2) K. chạy theo lợi ích vật chất trước mắt, thiếu định hướng đúng đắn ⇒ không phải lí tưởng tốt đẹp.",
      r"(3) H. có mong muốn nhưng không hành động, đó chỉ là ước mơ suông.",
      r"Vậy chỉ có T. là người sống có lí tưởng."])]),
   (TH, TH_M,
    [(r"Bạn P. cho rằng: \"Học sinh lớp 9 còn nhỏ, chưa cần nghĩ đến lí tưởng sống, cứ vui chơi đã\". Em có đồng ý không? Vì sao?", [
      r"Vấn đề: P. xem nhẹ việc xác định lí tưởng sống ở tuổi học sinh.",
      r"Đánh giá: ý kiến chưa đúng; lớp 9 là thời điểm chọn hướng học tiếp hoặc học nghề, rất cần mục tiêu rõ ràng để phấn đấu.",
      r"Cách ứng xử: góp ý để P. hiểu vui chơi hợp lí vẫn cần thiết, nhưng nên tìm hiểu bản thân, đặt mục tiêu học tập và nghề nghiệp, lập kế hoạch thực hiện từ bây giờ.",
      r"Vậy em không đồng ý với P.; học sinh cần sớm xác định lí tưởng sống đúng đắn."])]),
  ]),
 U(r"Bài 2. Khoan dung", [
   r"<b>Khoan dung</b> là rộng lòng tha thứ cho người khác khi họ biết hối hận về lỗi lầm của mình; là biết tôn trọng, chấp nhận sự khác biệt về cá tính, sở thích, thói quen, quan điểm… của người khác trên cơ sở những chuẩn mực xã hội.",
   r"<b>Biểu hiện</b>: biết lắng nghe, thông cảm, chia sẻ; không hẹp hòi, không định kiến, không thù hằn; sẵn sàng tha thứ khi người khác thành thật nhận lỗi; tôn trọng ý kiến, văn hoá, tín ngưỡng khác mình; góp ý chân thành, tế nhị.",
   r"<b>Ý nghĩa</b>: giúp quan hệ giữa người với người trở nên lành mạnh, thân ái; người khoan dung được mọi người yêu quý, tin cậy, tâm hồn thanh thản; khoan dung là truyền thống quý báu của dân tộc Việt Nam (ví dụ: chính sách khoan hồng với tù binh, \"đánh kẻ chạy đi, không ai đánh người chạy lại\").",
   r"<b>Phân biệt</b>: khoan dung <i>không phải</i> là dung túng, bao che cho cái sai, cho hành vi vi phạm pháp luật; người mắc lỗi mà không chịu nhận lỗi, cố tình tái phạm thì cần được phê phán, xử lí đúng mức.",
   r"<b>Rèn luyện</b>: sống cởi mở, chân thành; nhìn nhận người khác bằng thái độ thiện chí; kiềm chế cơn giận, tránh phán xét vội vàng; phê phán thói ích kỉ, hẹp hòi, thù dai, cố chấp.",
  ], S(360, 120, tree("Khoan dung", [("Tha thứ", "khi biết hối lỗi"), ("Tôn trọng", "sự khác biệt"), ("Lắng nghe", "thông cảm")]), cap="Các biểu hiện của khoan dung"),
  [(r"Phân biệt khoan dung và dung túng", r"Khoan dung hướng tới việc giúp người khác sửa sai, gắn với chuẩn mực xã hội; dung túng là bỏ qua, che giấu, để cái sai tiếp diễn.",
    [(r"Trường hợp nào là khoan dung: (1) M. bỏ qua cho bạn lỡ làm hỏng bút của mình sau khi bạn xin lỗi; (2) N. biết bạn thân thường xuyên lấy trộm tiền của lớp nhưng giấu giếm vì \"tình bạn\"; (3) Q. tôn trọng bạn có sở thích khác mình?", [
      r"(1) Tha thứ khi bạn đã nhận lỗi ⇒ khoan dung.",
      r"(2) Che giấu hành vi sai trái, lặp lại nhiều lần ⇒ dung túng, không phải khoan dung.",
      r"(3) Chấp nhận sự khác biệt về sở thích ⇒ khoan dung.",
      r"Vậy trường hợp (1) và (3) thể hiện lòng khoan dung."])]),
   (TH, TH_M,
    [(r"Trong giờ thảo luận, L. luôn gạt đi ý kiến của các bạn khác vì cho rằng chỉ ý kiến của mình là đúng. Em sẽ góp ý thế nào?", [
      r"Vấn đề: L. không tôn trọng quan điểm khác biệt của các bạn.",
      r"Đánh giá: thái độ đó thiếu khoan dung, làm mất đoàn kết và giảm hiệu quả làm việc nhóm.",
      r"Góp ý: L. nên lắng nghe hết ý kiến, cùng phân tích ưu – nhược điểm từng ý, tiếp thu điểm hay của người khác.",
      r"Vậy em cần góp ý chân thành, tế nhị để L. biết tôn trọng sự khác biệt."])]),
  ]),
 U(r"Bài 3. Tích cực tham gia các hoạt động cộng đồng", [
   r"<b>Hoạt động cộng đồng</b> là những hoạt động vì lợi ích chung của cộng đồng (thôn xóm, tổ dân phố, trường học, địa phương, đất nước), nhằm xây dựng cuộc sống tốt đẹp hơn.",
   r"<b>Các loại hoạt động</b>: hoạt động nhân đạo, từ thiện (quyên góp ủng hộ đồng bào bị thiên tai, giúp người khó khăn); hoạt động bảo vệ môi trường (trồng cây, thu gom rác); hoạt động văn hoá, văn nghệ, thể thao; hoạt động chính trị – xã hội (tuyên truyền pháp luật, phòng chống tệ nạn, an toàn giao thông); hoạt động đền ơn đáp nghĩa.",
   r"<b>Ý nghĩa</b>: giúp mỗi người được rèn luyện kĩ năng, mở rộng hiểu biết, gắn bó với cộng đồng; góp phần xây dựng cộng đồng đoàn kết, văn minh, giải quyết những vấn đề chung mà một cá nhân không làm được.",
   r"<b>Biểu hiện tích cực</b>: tự giác, chủ động tham gia; đóng góp ý tưởng, công sức phù hợp khả năng; vận động người khác cùng tham gia. Học sinh cần tham gia phù hợp lứa tuổi, an toàn, không ảnh hưởng đến việc học.",
   r"Cần phê phán thái độ thờ ơ, vô cảm, \"đèn nhà ai nấy rạng\", hoặc tham gia hình thức, chỉ để \"lấy thành tích\", chụp ảnh khoe trên mạng.",
  ], S(360, 125, tree("Hoạt động cộng đồng", [("Nhân đạo", "từ thiện"), ("Môi trường", "trồng cây"), ("Văn hoá", "thể thao"), ("Xã hội", "tuyên truyền")], w=84, rw=180), cap="Một số loại hoạt động cộng đồng"),
  [(r"Lập kế hoạch một hoạt động cộng đồng", r"Xác định vấn đề của cộng đồng → mục tiêu → nội dung, thời gian, địa điểm → phân công nhiệm vụ → dự kiến kinh phí, rủi ro → đánh giá kết quả.",
    [(r"Lớp 9A muốn tổ chức hoạt động \"Chủ nhật xanh\" ở khu dân cư gần trường. Hãy lập kế hoạch ngắn gọn.", [
      r"Mục tiêu: làm sạch tuyến đường và bãi cỏ gần trường, tuyên truyền phân loại rác.",
      r"Nội dung: thu gom rác, phân loại rác tái chế; dán áp phích hướng dẫn phân loại rác.",
      r"Thời gian, địa điểm: sáng Chủ nhật, 7 giờ – 9 giờ, tuyến đường trước cổng trường.",
      r"Phân công: tổ 1 chuẩn bị dụng cụ (găng tay, bao rác); tổ 2 thiết kế áp phích; tổ 3 liên hệ tổ dân phố; lớp trưởng tổng kết, chụp ảnh báo cáo.",
      r"Lưu ý an toàn: đeo găng tay, không nhặt vật sắc nhọn bằng tay, đi theo nhóm.",
      r"Vậy kế hoạch cần rõ mục tiêu, nội dung, thời gian, người phụ trách và biện pháp an toàn."])]),
   (TH, TH_M,
    [(r"Khi trường phát động quyên góp sách vở cho học sinh vùng lũ, V. nói: \"Việc đó là của người lớn, mình chẳng liên quan\". Em nghĩ gì?", [
      r"Vấn đề: V. thờ ơ với hoạt động nhân đạo của cộng đồng.",
      r"Đánh giá: suy nghĩ chưa đúng; mỗi học sinh đều có thể đóng góp phù hợp khả năng (sách cũ, đồ dùng học tập).",
      r"Cách ứng xử: giải thích ý nghĩa của sự chia sẻ, rủ V. cùng chọn sách vở còn tốt để ủng hộ.",
      r"Vậy em nên giúp V. hiểu và tích cực tham gia hoạt động cộng đồng."])]),
  ]),
 U(r"Bài 4. Khách quan và công bằng", [
   r"<b>Khách quan</b> là tôn trọng sự thật, nhìn nhận và đánh giá sự vật, sự việc, con người đúng như nó vốn có, không bị chi phối bởi cảm xúc, định kiến hay lợi ích cá nhân.",
   r"<b>Công bằng</b> là đối xử, đánh giá đúng mức, hợp lí, ngang bằng giữa mọi người, đúng với công sức, thành tích, đóng góp hay lỗi lầm của họ; không thiên vị.",
   r"<b>Biểu hiện</b>: nhận xét, đánh giá dựa trên bằng chứng, sự thật; xử lí công việc theo quy định chung, không thiên vị người thân, bạn bè; chấm điểm, khen thưởng, phân chia quyền lợi đúng công sức. <b>Trái với</b>: thiên vị, phiến diện, cảm tính, định kiến, \"thân sơ\", vụ lợi.",
   r"<b>Ý nghĩa</b>: giúp đánh giá đúng sự việc, giải quyết công việc hiệu quả; tạo niềm tin, đoàn kết trong tập thể; xây dựng xã hội lành mạnh, công bằng, văn minh.",
   r"<b>Rèn luyện</b>: tìm hiểu đầy đủ thông tin trước khi kết luận; lắng nghe các bên; kiểm soát cảm xúc, không để tình cảm riêng chi phối; mạnh dạn phê phán sự thiên vị, bất công.",
  ], S(360, 130, scale(("Bên A", "đúng công sức"), ("Bên B", "đúng công sức"), "Đánh giá dựa trên sự thật, không thiên vị"), cap="Cán cân công bằng"),
  [(r"Nhận biết hành vi khách quan, công bằng", r"Hỏi: việc đánh giá có dựa trên sự thật, tiêu chí chung không? Có bị chi phối bởi tình cảm, lợi ích riêng không? Nếu có ⇒ thiếu khách quan, công bằng.",
    [(r"Lớp trưởng X. chấm điểm thi đua tổ, cho tổ mình thêm điểm vì \"tổ mình cố gắng hơn\", dù tổ mình có hai bạn đi học muộn. Nhận xét việc làm của X.", [
      r"Căn cứ đánh giá thi đua là nội quy, tiêu chí chung của lớp.",
      r"X. cộng điểm cho tổ mình dựa trên cảm tính, bỏ qua lỗi đi muộn ⇒ không khách quan.",
      r"Các tổ khác bị đối xử thiệt thòi ⇒ không công bằng, gây mất đoàn kết.",
      r"Vậy X. cần chấm điểm theo đúng tiêu chí chung, công khai cho cả lớp cùng giám sát."])]),
   (TH, TH_M,
    [(r"Hai bạn trong nhóm cãi nhau, mỗi bạn kể một cách. Là nhóm trưởng, em làm gì để giải quyết khách quan?", [
      r"Bước đầu: giữ bình tĩnh, tách hai bạn ra để tránh xung đột lớn hơn.",
      r"Lắng nghe đầy đủ cả hai bên, hỏi thêm các bạn chứng kiến để có thông tin chính xác.",
      r"Đối chiếu với nội quy, chỉ ra đúng – sai của từng người, không thiên vị bạn thân.",
      r"Vậy em cần dựa trên sự thật và quy định chung để giải quyết, giúp hai bạn làm hoà."])]),
  ]),
 U(r"Bài 5. Bảo vệ hoà bình", [
   r"<b>Hoà bình</b> là tình trạng không có chiến tranh hay xung đột vũ trang; là mối quan hệ hiểu biết, tôn trọng, bình đẳng và hợp tác giữa các quốc gia, dân tộc, giữa con người với con người; là khát vọng của toàn nhân loại.",
   r"<b>Chiến tranh</b> gây ra hậu quả nặng nề: chết chóc, thương tật, mất nhà cửa, đói nghèo, tàn phá môi trường, di chứng lâu dài (bom mìn còn sót lại, chất độc da cam/dioxin ở Việt Nam). Cần phân biệt: <i>chiến tranh chính nghĩa</i> (chống xâm lược, bảo vệ độc lập) và <i>chiến tranh phi nghĩa</i> (xâm lược, áp bức).",
   r"<b>Bảo vệ hoà bình</b> là giữ gìn cuộc sống bình yên; dùng thương lượng, đàm phán để giải quyết mâu thuẫn, xung đột giữa các dân tộc, tôn giáo, quốc gia; không để xảy ra chiến tranh. Việt Nam thực hiện đường lối đối ngoại hoà bình, hữu nghị, là bạn, là đối tác tin cậy của các nước. Ngày Quốc tế Hoà bình: <b>21/9</b>.",
   r"<b>Biểu hiện của lòng yêu hoà bình trong cuộc sống hằng ngày</b>: xây dựng mối quan hệ tôn trọng, bình đẳng, thân thiện; giải quyết mâu thuẫn bằng đối thoại; không bạo lực, không kì thị; tham gia hoạt động bảo vệ hoà bình, giao lưu hữu nghị.",
   r"Cần phê phán: hành vi gây chiến, khủng bố, bạo lực, kích động thù hằn dân tộc, tôn giáo; trong học đường là đánh nhau, bắt nạt, gây gổ.",
  ], S(360, 120, two("Hoà bình", "hợp tác, hữu nghị", "Chiến tranh", "chết chóc, tàn phá", y=20) + T(180, 108, r"Giải quyết mâu thuẫn bằng đối thoại – Ngày Quốc tế Hoà bình 21/9", "t sm a"), cap="Hoà bình và chiến tranh"),
  [(r"Nhận biết hành vi bảo vệ hoà bình", r"Hành vi xây dựng sự tôn trọng, hợp tác, giải quyết mâu thuẫn bằng thương lượng là bảo vệ hoà bình; hành vi bạo lực, kích động thù hằn là đi ngược lại.",
    [(r"Việc nào thể hiện lòng yêu hoà bình: (1) viết thư kết bạn với học sinh nước ngoài; (2) đăng bài kích động thù ghét một dân tộc khác; (3) dùng lời nói hoà nhã khi bị bạn hiểu lầm; (4) cổ vũ các bạn đánh nhau?", [
      r"(1) Giao lưu, hữu nghị ⇒ đúng.",
      r"(2) Kích động thù hằn ⇒ trái với hoà bình.",
      r"(3) Giải quyết mâu thuẫn bằng đối thoại ⇒ đúng.",
      r"(4) Cổ vũ bạo lực ⇒ trái với hoà bình.",
      r"Vậy các việc (1) và (3) thể hiện lòng yêu hoà bình."])]),
   (TH, TH_M,
    [(r"G. bị một bạn lớp khác va phải làm đổ nước, bạn bè rủ G. \"hẹn ra cổng trường xử lí\". G. nên làm gì?", [
      r"Vấn đề: một va chạm nhỏ có nguy cơ thành xô xát.",
      r"Đánh giá: dùng bạo lực là sai, có thể gây thương tích và vi phạm nội quy, pháp luật.",
      r"Cách ứng xử: G. bình tĩnh, nói chuyện với bạn kia để làm rõ; nếu bạn cố ý gây sự thì báo thầy cô; từ chối lời rủ rê đánh nhau.",
      r"Vậy G. cần giải quyết mâu thuẫn bằng đối thoại, góp phần giữ môi trường học đường hoà bình."])]),
  ]),
 ]),
CH(r"Giáo dục kĩ năng sống", [
  r"Quản lí thời gian hiệu quả; thích ứng với thay đổi.",
 ], [
 U(r"Bài 6. Quản lí thời gian hiệu quả", [
   r"<b>Quản lí thời gian hiệu quả</b> là biết sắp xếp, sử dụng thời gian một cách hợp lí để hoàn thành công việc đúng hạn, đạt kết quả cao, đồng thời vẫn cân bằng giữa học tập, làm việc, nghỉ ngơi và giải trí.",
   r"<b>Ý nghĩa</b>: chủ động trong công việc, giảm căng thẳng, tránh bỏ sót việc; nâng cao hiệu quả học tập; có thời gian cho gia đình, sở thích; rèn tính kỉ luật, tự giác.",
   r"<b>Cách quản lí</b>: (1) liệt kê công việc cần làm; (2) xác định mức độ ưu tiên theo <b>ma trận quan trọng – khẩn cấp</b>: việc quan trọng và gấp làm ngay; quan trọng nhưng chưa gấp thì lên lịch; gấp nhưng ít quan trọng thì làm nhanh hoặc nhờ người khác hỗ trợ; không quan trọng, không gấp thì hạn chế hoặc bỏ; (3) lập thời gian biểu, ước lượng thời gian cho từng việc; (4) thực hiện, tránh xao nhãng (điện thoại, mạng xã hội); (5) đánh giá và điều chỉnh.",
   r"<b>Kẻ thù của thời gian</b>: thói trì hoãn (\"để mai làm\"), làm nhiều việc cùng lúc, không biết từ chối, mải mê mạng xã hội, trò chơi điện tử.",
   r"Lưu ý: quản lí thời gian không có nghĩa là lấp kín mọi khoảng trống bằng việc học; cần dành thời gian ngủ đủ (khoảng 8–10 giờ/ngày ở tuổi thiếu niên), nghỉ ngơi, vận động.",
  ], S(400, 180, matrix2([("Làm ngay", "bài kiểm tra mai"), ("Lên lịch", "ôn thi, đọc sách"), ("Làm nhanh", "việc vặt phát sinh"), ("Hạn chế", "lướt mạng lâu")]), cap="Ma trận ưu tiên công việc (quan trọng – khẩn cấp)"),
  [(r"Sắp xếp công việc theo mức độ ưu tiên", r"Đánh giá từng việc theo hai tiêu chí: quan trọng (ảnh hưởng đến mục tiêu) và khẩn cấp (hạn chót gần); xếp vào 4 ô của ma trận rồi thực hiện theo thứ tự.",
    [(r"Tối nay A. có các việc: làm bài tập Toán nộp sáng mai; ôn thi học kì (2 tuần nữa); xem video giải trí; trả lời tin nhắn rủ đi chơi cuối tuần. Hãy sắp xếp giúp A.", [
      r"Bài tập Toán nộp sáng mai: quan trọng và gấp ⇒ làm đầu tiên.",
      r"Ôn thi học kì: quan trọng nhưng chưa gấp ⇒ lên lịch, ôn mỗi tối 45 phút.",
      r"Trả lời tin nhắn: gấp nhưng ít quan trọng ⇒ trả lời ngắn gọn sau khi xong bài.",
      r"Xem video giải trí: ít quan trọng, không gấp ⇒ chỉ xem khi đã xong việc, giới hạn thời gian.",
      r"Vậy thứ tự hợp lí: bài tập Toán → ôn thi → trả lời tin nhắn → giải trí có giới hạn."])]),
   (TH, TH_M,
    [(r"B. thường để dồn bài tập đến tối khuya mới làm vì mải xem điện thoại, sáng hôm sau mệt mỏi. Em khuyên B. thế nào?", [
      r"Vấn đề: B. có thói quen trì hoãn và bị điện thoại làm xao nhãng.",
      r"Đánh giá: cách sử dụng thời gian chưa hợp lí, ảnh hưởng sức khoẻ và kết quả học tập.",
      r"Lời khuyên: lập thời gian biểu cố định; làm bài tập ngay sau bữa tối; để điện thoại xa bàn học; chỉ dùng điện thoại khi đã xong việc; ngủ trước 22 giờ 30.",
      r"Vậy B. cần ưu tiên việc quan trọng và rèn tính kỉ luật để quản lí thời gian hiệu quả."])]),
  ]),
 U(r"Bài 7. Thích ứng với thay đổi", [
   r"<b>Thay đổi</b> là điều tất yếu trong cuộc sống. Có thay đổi ở bản thân (tuổi dậy thì, chuyển cấp, ốm đau), gia đình (chuyển nhà, bố mẹ đi làm xa, có thành viên mới, mất người thân) và xã hội (dịch bệnh, thiên tai, chuyển đổi số, thay đổi phương pháp học).",
   r"<b>Thích ứng với thay đổi</b> là khả năng điều chỉnh suy nghĩ, cảm xúc, hành vi của bản thân để thích nghi với những thay đổi của hoàn cảnh, từ đó tiếp tục học tập, sinh hoạt bình thường và phát triển.",
   r"<b>Cách thích ứng</b>: (1) nhận diện, chấp nhận thay đổi là bình thường; (2) bình tĩnh, kiểm soát cảm xúc tiêu cực; (3) suy nghĩ tích cực, nhìn thấy cơ hội trong thay đổi; (4) tìm hiểu thông tin, tìm giải pháp, lập kế hoạch thích nghi; (5) chia sẻ, nhờ người tin cậy hỗ trợ (cha mẹ, thầy cô, bạn bè, chuyên gia tâm lí).",
   r"<b>Ý nghĩa</b>: giúp giảm căng thẳng, lo âu; vượt qua khó khăn; nắm bắt cơ hội mới; trưởng thành và tự tin hơn. Người không thích ứng được dễ rơi vào buồn chán, mất phương hướng, sa sút học tập.",
   r"Lưu ý: thích ứng không có nghĩa là thụ động chấp nhận mọi thứ; trước những thay đổi tiêu cực (bị bạo lực, bị lôi kéo vào việc xấu) cần lên tiếng và tìm sự trợ giúp.",
  ], S(380, 110, boxes([("Nhận diện", "chấp nhận"), ("Bình tĩnh", "nghĩ tích cực"), ("Tìm cách", "lập kế hoạch"), ("Hành động", "nhờ hỗ trợ")], y=30, w=80, gap=16, W=380), cap="Các bước thích ứng với thay đổi"),
  [(r"Đề xuất cách thích ứng", r"Xác định thay đổi là gì → ảnh hưởng tới bản thân ra sao → điều chỉnh suy nghĩ tích cực → đưa ra việc làm cụ thể → ai có thể hỗ trợ.",
    [(r"C. theo gia đình chuyển đến thành phố mới, vào trường mới không quen ai nên buồn và muốn về quê. Hãy giúp C. thích ứng.", [
      r"Thay đổi: môi trường sống và học tập mới, chưa có bạn.",
      r"Suy nghĩ tích cực: đây là cơ hội làm quen bạn mới, trải nghiệm cuộc sống mới.",
      r"Việc làm: chủ động chào hỏi, tham gia câu lạc bộ, hoạt động của lớp; tìm hiểu đường đi, nơi sinh hoạt gần nhà.",
      r"Hỗ trợ: tâm sự với bố mẹ, nhờ cô chủ nhiệm giới thiệu với các bạn; giữ liên lạc với bạn cũ để đỡ nhớ.",
      r"Vậy C. cần chấp nhận thay đổi, chủ động hoà nhập để sớm quen với môi trường mới."])]),
   (TH, TH_M,
    [(r"Khi trường chuyển sang học trực tuyến một thời gian, D. cho rằng \"học online chẳng hiểu gì\" và bỏ không vào lớp. Em khuyên D. thế nào?", [
      r"Vấn đề: D. chưa thích ứng với hình thức học mới và chọn cách né tránh.",
      r"Đánh giá: bỏ học là không đúng, làm D. hổng kiến thức.",
      r"Lời khuyên: chuẩn bị chỗ học yên tĩnh, thiết bị; ghi chép, hỏi lại thầy cô khi chưa hiểu; lập nhóm học cùng bạn qua mạng.",
      r"Vậy D. cần điều chỉnh cách học để thích ứng thay vì bỏ cuộc."])]),
  ]),
 ]),
CH(r"Giáo dục kinh tế", [
  r"Tiêu dùng thông minh: hiểu biết, có kế hoạch, an toàn và có trách nhiệm.",
 ], [
 U(r"Bài 8. Tiêu dùng thông minh", [
   r"<b>Tiêu dùng thông minh</b> là việc mua sắm, sử dụng hàng hoá, dịch vụ một cách có hiểu biết, có kế hoạch, phù hợp với nhu cầu và khả năng tài chính; lựa chọn được sản phẩm chất lượng, an toàn, giá hợp lí, đồng thời có trách nhiệm với bản thân, xã hội và môi trường.",
   r"<b>Biểu hiện</b>: xác định nhu cầu thật sự (cần hay chỉ muốn), lập kế hoạch chi tiêu; tìm hiểu thông tin sản phẩm (nhãn mác, nguồn gốc, hạn sử dụng, thành phần, bảo hành); so sánh giá ở nhiều nơi; tỉnh táo trước quảng cáo phóng đại và các chiêu trò khuyến mãi (\"giảm giá sốc\", \"mua 1 tặng 1\", \"chỉ còn hôm nay\"); ưu tiên hàng Việt Nam chất lượng, sản phẩm thân thiện môi trường.",
   r"<b>Ý nghĩa</b>: tiết kiệm tiền bạc, thời gian; bảo vệ sức khoẻ, tránh mua phải hàng giả, hàng kém chất lượng; góp phần thúc đẩy sản xuất hàng tốt và bảo vệ môi trường.",
   r"<b>Quyền lợi người tiêu dùng</b> được pháp luật bảo vệ (Luật Bảo vệ quyền lợi người tiêu dùng năm 2023): được cung cấp thông tin chính xác, được bảo đảm an toàn, được khiếu nại, yêu cầu bồi thường khi hàng hoá có khuyết tật. Khi mua hàng cần giữ hoá đơn, phiếu bảo hành; mua trực tuyến nên chọn nơi bán uy tín, kiểm tra hàng trước khi thanh toán.",
   r"Hay nhầm: hàng rẻ nhất chưa chắc là lựa chọn thông minh; tiêu dùng thông minh không phải là keo kiệt, mà là chi tiêu hợp lí theo nhu cầu và giá trị sử dụng lâu dài.",
  ], S(400, 110, boxes([("Nhu cầu", "cần hay muốn?"), ("Thông tin", "nguồn gốc"), ("So sánh", "giá, chất lượng"), ("Đánh giá", "sau khi dùng")], y=30, w=84, gap=16, W=400), cap="Quy trình mua sắm thông minh"),
  [(r"Lựa chọn khi mua sắm", r"Xác định nhu cầu → đặt giới hạn tiền → thu thập thông tin, so sánh các phương án theo chất lượng, giá, độ an toàn, bảo hành → chọn phương án phù hợp nhất (không nhất thiết rẻ nhất).",
    [(r"E. có 500 nghìn đồng, cần mua cặp sách. Cửa hàng 1 bán cặp 350 nghìn đồng, có nhãn mác rõ ràng, bảo hành 12 tháng. Một trang mạng bán cặp \"hàng hiệu\" chỉ 150 nghìn đồng, không rõ nguồn gốc, chỉ nhận chuyển khoản trước. E. nên chọn thế nào?", [
      r"Nhu cầu: cặp bền, dùng nhiều năm; ngân sách 500 nghìn đồng.",
      r"Cửa hàng 1: giá trong ngân sách, nguồn gốc rõ ràng, có bảo hành ⇒ đáng tin cậy.",
      r"Trang mạng: giá rẻ bất thường so với \"hàng hiệu\", không rõ nguồn gốc, yêu cầu chuyển tiền trước ⇒ nguy cơ hàng giả hoặc lừa đảo.",
      r"Vậy E. nên mua cặp ở cửa hàng 1, giữ hoá đơn và còn dư 150 nghìn đồng để tiết kiệm."])]),
   (TH, TH_M,
    [(r"F. thấy quảng cáo một loại nước uống \"giúp tăng chiều cao 10 cm sau một tháng\" và muốn xin tiền mẹ mua. Em khuyên F. thế nào?", [
      r"Vấn đề: F. tin vào quảng cáo phóng đại công dụng sản phẩm.",
      r"Đánh giá: lời quảng cáo thiếu cơ sở khoa học; sản phẩm có thể không rõ nguồn gốc, ảnh hưởng sức khoẻ.",
      r"Lời khuyên: kiểm tra thông tin sản phẩm, hỏi ý kiến bác sĩ; chiều cao phụ thuộc dinh dưỡng cân đối, ngủ đủ, tập thể thao.",
      r"Vậy F. không nên mua; cần tỉnh táo trước quảng cáo để tiêu dùng thông minh."])]),
  ]),
 ]),
CH(r"Giáo dục pháp luật", [
  r"Vi phạm pháp luật và trách nhiệm pháp lí.",
  r"Quyền và nghĩa vụ lao động của công dân.",
 ], [
 U(r"Bài 9. Vi phạm pháp luật và trách nhiệm pháp lí", [
   r"<b>Vi phạm pháp luật</b> là hành vi trái pháp luật, có lỗi (cố ý hoặc vô ý), do người có năng lực trách nhiệm pháp lí thực hiện, xâm phạm các quan hệ xã hội được pháp luật bảo vệ. Ba dấu hiệu: (1) trái pháp luật (làm điều cấm hoặc không làm điều phải làm); (2) có lỗi; (3) chủ thể có năng lực trách nhiệm pháp lí (đủ tuổi, nhận thức và điều khiển được hành vi).",
   r"<b>Các loại vi phạm pháp luật</b>: <i>hình sự</i> (hành vi nguy hiểm cho xã hội, được quy định là tội phạm trong Bộ luật Hình sự); <i>hành chính</i> (xâm phạm quy tắc quản lí nhà nước, mức độ nguy hiểm thấp hơn tội phạm, ví dụ vi phạm luật giao thông); <i>dân sự</i> (xâm phạm quan hệ tài sản, quan hệ nhân thân, ví dụ vi phạm hợp đồng, gây thiệt hại tài sản người khác); <i>kỉ luật</i> (vi phạm nội quy, quy chế của cơ quan, đơn vị, trường học).",
   r"<b>Trách nhiệm pháp lí</b> là nghĩa vụ mà chủ thể vi phạm pháp luật phải gánh chịu hậu quả bất lợi do Nhà nước áp dụng. Tương ứng có trách nhiệm <i>hình sự</i> (hình phạt: cảnh cáo, phạt tiền, cải tạo không giam giữ, tù có thời hạn…), <i>hành chính</i> (cảnh cáo, phạt tiền…), <i>dân sự</i> (bồi thường thiệt hại, xin lỗi, cải chính công khai…), <i>kỉ luật</i> (khiển trách, cảnh cáo, hạ bậc lương, cách chức, buộc thôi việc…).",
   r"<b>Độ tuổi</b>: người từ đủ 16 tuổi phải chịu trách nhiệm hình sự về mọi tội phạm (trừ trường hợp luật có quy định khác); từ đủ 14 đến dưới 16 tuổi chịu trách nhiệm hình sự về tội phạm rất nghiêm trọng, đặc biệt nghiêm trọng đối với một số tội được luật liệt kê. Về hành chính: từ đủ 14 đến dưới 16 tuổi bị xử phạt về vi phạm hành chính do cố ý; từ đủ 16 tuổi bị xử phạt về mọi vi phạm hành chính. Về dân sự: người chưa đủ 15 tuổi gây thiệt hại thì cha mẹ bồi thường; từ đủ 15 đến dưới 18 tuổi tự bồi thường bằng tài sản của mình, nếu không đủ thì cha mẹ bồi thường phần còn thiếu.",
   r"<b>Mục đích</b> của trách nhiệm pháp lí: buộc người vi phạm chấm dứt hành vi, khắc phục hậu quả; giáo dục, răn đe người vi phạm và người khác; phòng ngừa vi phạm. Học sinh cần tìm hiểu, tự giác tuân thủ pháp luật và phê phán, tố giác hành vi vi phạm.",
  ], S(400, 150, table(10, 10, [["Loại vi phạm", "Ví dụ", "Trách nhiệm"], ["Hình sự", "trộm cắp tài sản lớn", "hình phạt (tù…)"], ["Hành chính", "vượt đèn đỏ", "cảnh cáo, phạt tiền"], ["Dân sự", "làm hỏng đồ đi mượn", "bồi thường"], ["Kỉ luật", "gian lận khi thi", "khiển trách, cảnh cáo"]], [100, 140, 140], rh=26), cap="Bốn loại vi phạm pháp luật và trách nhiệm pháp lí tương ứng"),
  [(r"Xác định loại vi phạm và trách nhiệm pháp lí", r"Xét hành vi xâm phạm quan hệ xã hội nào và mức độ nguy hiểm: là tội phạm ⇒ hình sự; vi phạm quy tắc quản lí nhà nước ⇒ hành chính; xâm phạm tài sản, nhân thân, hợp đồng ⇒ dân sự; vi phạm nội quy cơ quan, trường học ⇒ kỉ luật. Sau đó kiểm tra độ tuổi của người vi phạm.",
    [(r"Xác định loại vi phạm: (a) anh G. 20 tuổi điều khiển xe máy không đội mũ bảo hiểm; (b) chị H. thuê nhà nhưng không trả tiền đúng hạn như hợp đồng; (c) công nhân K. nhiều lần tự ý nghỉ việc không lí do; (d) ông M. vận chuyển trái phép chất ma tuý.", [
      r"(a) Vi phạm quy tắc giao thông do Nhà nước quản lí ⇒ vi phạm hành chính, bị phạt tiền.",
      r"(b) Vi phạm hợp đồng thuê nhà ⇒ vi phạm dân sự, phải trả tiền và có thể bồi thường.",
      r"(c) Vi phạm kỉ luật lao động của doanh nghiệp ⇒ vi phạm kỉ luật.",
      r"(d) Vận chuyển trái phép chất ma tuý là tội phạm ⇒ vi phạm hình sự.",
      r"Vậy (a) hành chính, (b) dân sự, (c) kỉ luật, (d) hình sự."])]),
   (TH, TH_M,
    [(r"N. 15 tuổi đá bóng trong ngõ làm vỡ kính cửa sổ nhà hàng xóm rồi bỏ chạy. Nhận xét hành vi của N. và cho biết ai phải bồi thường.", [
      r"Hành vi: N. gây thiệt hại tài sản của người khác (do vô ý) ⇒ vi phạm dân sự; việc bỏ chạy là thiếu trung thực, thiếu trách nhiệm.",
      r"Trách nhiệm: N. đã đủ 15 tuổi nên phải tự bồi thường bằng tài sản của mình; nếu không đủ thì cha mẹ bồi thường phần còn thiếu.",
      r"Cách ứng xử đúng: N. cần quay lại xin lỗi, báo cho bố mẹ và cùng gia đình bồi thường.",
      r"Vậy N. vi phạm dân sự và phải chịu trách nhiệm bồi thường thiệt hại."])]),
  ]),
 U(r"Bài 10. Quyền và nghĩa vụ lao động của công dân", [
   r"<b>Lao động</b> là hoạt động có mục đích của con người nhằm tạo ra của cải vật chất và các giá trị tinh thần cho xã hội. Lao động là hoạt động chủ yếu, quan trọng nhất, là điều kiện quyết định sự tồn tại và phát triển của con người và xã hội.",
   r"<b>Quyền lao động</b> (Hiến pháp 2013, Bộ luật Lao động 2019): công dân có quyền làm việc, tự do lựa chọn việc làm, nghề nghiệp, nơi làm việc; học nghề, nâng cao trình độ; được hưởng lương phù hợp, được bảo đảm an toàn, vệ sinh lao động; được nghỉ theo chế độ, tham gia bảo hiểm xã hội; được thành lập, gia nhập công đoàn. Nghiêm cấm phân biệt đối xử, cưỡng bức lao động, sử dụng nhân công dưới độ tuổi lao động tối thiểu.",
   r"<b>Nghĩa vụ lao động</b>: mọi công dân có nghĩa vụ lao động để nuôi sống bản thân, gia đình, góp phần xây dựng và phát triển đất nước. Người lao động phải thực hiện hợp đồng lao động, chấp hành kỉ luật lao động, nội quy lao động, tuân thủ quy định về an toàn, vệ sinh lao động.",
   r"<b>Hợp đồng lao động</b> là sự thoả thuận giữa người lao động và người sử dụng lao động về việc làm có trả công, tiền lương, điều kiện lao động, quyền và nghĩa vụ mỗi bên. Có hai loại: không xác định thời hạn; xác định thời hạn (không quá 36 tháng).",
   r"<b>Lao động chưa thành niên</b> (dưới 18 tuổi) được pháp luật bảo vệ đặc biệt: người từ đủ 15 tuổi có thể giao kết hợp đồng lao động, làm việc không quá 8 giờ/ngày và 40 giờ/tuần, không làm công việc nặng nhọc, độc hại, nguy hiểm; từ đủ 13 đến dưới 15 tuổi chỉ làm công việc nhẹ theo danh mục do Nhà nước quy định, không quá 4 giờ/ngày và 20 giờ/tuần, phải có sự đồng ý của cha mẹ hoặc người giám hộ. Học sinh thực hiện nghĩa vụ lao động bằng cách học tập tốt, làm việc nhà, tham gia lao động công ích ở trường, địa phương.",
  ], S(400, 150, table(6, 10, [["Độ tuổi", "Được làm", "Thời giờ tối đa"], ["Dưới 13 tuổi", "nghệ thuật, thể thao", "theo luật riêng"], ["Đủ 13 – dưới 15", "công việc nhẹ", "4 giờ/ngày, 20 giờ/tuần"], ["Đủ 15 – dưới 18", "không nặng nhọc, độc hại", "8 giờ/ngày, 40 giờ/tuần"], ["Từ đủ 18", "theo hợp đồng", "8 giờ/ngày, 48 giờ/tuần"]], [96, 150, 140], rh=26), cap="Bộ luật Lao động 2019: bảo vệ lao động chưa thành niên"),
  [(r"Nhận biết quyền và nghĩa vụ lao động", r"Đối chiếu việc làm với quy định của Hiến pháp, Bộ luật Lao động: hành vi tôn trọng quyền làm việc, hợp đồng, an toàn lao động là đúng; cưỡng bức, phân biệt đối xử, bóc lột, sử dụng trẻ em làm việc trái luật là vi phạm.",
    [(r"Cơ sở sản xuất của ông P. thuê em Q. 14 tuổi làm việc ở khu pha trộn hoá chất 10 giờ mỗi ngày, không có hợp đồng, không cho bố mẹ Q. biết. Nhận xét việc làm của ông P.", [
      r"Q. 14 tuổi chỉ được làm công việc nhẹ theo danh mục, tối đa 4 giờ/ngày và phải có sự đồng ý của cha mẹ.",
      r"Ông P. bắt Q. làm việc với hoá chất (độc hại), 10 giờ/ngày, không hợp đồng ⇒ vi phạm nhiều quy định về lao động chưa thành niên.",
      r"Hậu quả: ảnh hưởng sức khoẻ, việc học của Q.; ông P. phải chịu trách nhiệm pháp lí.",
      r"Vậy việc làm của ông P. vi phạm pháp luật lao động; cần báo cho chính quyền địa phương để xử lí và bảo vệ Q."])]),
   (TH, TH_M,
    [(r"Anh R. được nhận vào làm ở một công ty nhưng thường xuyên đi muộn, không đeo thiết bị bảo hộ theo quy định vì \"vướng víu\". Anh R. đã thực hiện đúng nghĩa vụ lao động chưa?", [
      r"Vấn đề: anh R. không chấp hành giờ giấc và quy định an toàn lao động.",
      r"Đánh giá: anh R. vi phạm kỉ luật lao động, nội quy an toàn; có thể bị xử lí kỉ luật và gặp tai nạn.",
      r"Lời khuyên: đi làm đúng giờ, sử dụng đầy đủ thiết bị bảo hộ, tuân thủ hợp đồng và nội quy.",
      r"Vậy anh R. chưa thực hiện đúng nghĩa vụ của người lao động."])]),
  ]),
 ]),
]
G = {"9": G9}
