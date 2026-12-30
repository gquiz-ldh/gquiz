# Sổ tay Lịch sử 12 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Lịch sử"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def boxes(items, W=400, y=30, h=46, gap=14, cls=("s f1", "s f2")):
    """Hàng hộp nối bằng mũi tên, tự chia đều theo bề rộng W: items là list (tiêu đề, dòng phụ)."""
    n = len(items); w = (W - 20 - gap * (n - 1)) / n; x = 10; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, W=400, y0=10, rw=170):
    """Sơ đồ cây 1 gốc – nhiều nhánh, mỗi nhánh (tiêu đề, dòng phụ 1, dòng phụ 2)."""
    n = len(kids); cx0 = W / 2; out = R(cx0 - rw / 2, y0, rw, 30, "s f1", 8) + T(cx0, y0 + 20, root, "t b")
    step = (W - 10) / n; w = step - 8
    for i, kid in enumerate(kids):
        a, b = kid[0], kid[1]; c = kid[2] if len(kid) > 2 else ""
        cx = 5 + step * i + step / 2; hh = 62 if c else 46
        out += L(cx0, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, hh, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "") + (T(cx, y0 + 109, c, "t sm") if c else "")
    return out

def tl(ev, W=420, y=56):
    """Trục thời gian: ev là list (năm, dòng 1, dòng 2)."""
    n = len(ev); step = (W - 30) / n; out = Ar(8, y, W - 8, y, "s")
    for i, e in enumerate(ev):
        x = 12 + step * (i + 0.5)
        out += C(x, y, 5, "s f1") + T(x, y - 14, e[0], "t b") + T(x, y + 24, e[1], "t sm") + (T(x, y + 40, e[2], "t sm") if len(e) > 2 else "")
    return out

def tla(ev, W=420, y=50):
    """Trục thời gian nhiều mốc: nhãn so le hai hàng để không đè nhau; ev là list (năm, nhãn)."""
    n = len(ev); step = (W - 30) / n; out = Ar(8, y, W - 8, y, "s")
    for i, (a, b) in enumerate(ev):
        x = 12 + step * (i + 0.5); yy = y + 24 if i % 2 == 0 else y + 44
        out += C(x, y, 5, "s f1") + T(x, y - 14, a, "t b") + L(x, y + 6, x, yy - 11, "s g") + T(x, yy, b, "t sm")
    return out

def two(a, a2, a3, b, b2, b3, W=400):
    w = W / 2 - 25
    return (R(10, 14, w, 78, "s f1", 8) + T(10 + w / 2, 38, a, "t b") + T(10 + w / 2, 60, a2, "t sm") + T(10 + w / 2, 78, a3, "t sm")
            + R(W - 10 - w, 14, w, 78, "s f2", 8) + T(W - 10 - w / 2, 38, b, "t b") + T(W - 10 - w / 2, 60, b2, "t sm") + T(W - 10 - w / 2, 78, b3, "t sm")
            + Ar(10 + w + 4, 53, W - 14 - w, 53, "s a"))

G12 = [
# ===================== CHỦ ĐỀ 1 =====================
CH(r"Chủ đề 1. Thế giới trong và sau Chiến tranh lạnh", [
  r"Liên hợp quốc (thành lập 24 – 10 – 1945): mục tiêu, nguyên tắc hoạt động, cơ cấu tổ chức, vai trò; quan hệ giữa Việt Nam và Liên hợp quốc (thành viên từ 20 – 9 – 1977).",
  r"Trật tự thế giới hai cực Ianta: sự hình thành (Hội nghị Ianta 2 – 1945), Chiến tranh lạnh (1947 – 1989), sự sụp đổ (1989 – 1991) và nguyên nhân.",
  r"Trật tự thế giới sau Chiến tranh lạnh: xu thế đa cực, các trung tâm quyền lực, xu thế hòa bình – hợp tác – phát triển, toàn cầu hóa.",
 ], [
 U(r"Bài 1. Liên hợp quốc", [
   r"<b>Sự thành lập</b>: Hội nghị Ianta (4 – 11/2/1945) giữa ba nguyên thủ Liên Xô, Mỹ, Anh quyết định thành lập một tổ chức quốc tế để duy trì hòa bình sau chiến tranh. Hội nghị San Phran-xi-xcô (Mỹ, 25/4 – 26/6/1945) với đại biểu 50 nước thông qua <b>Hiến chương Liên hợp quốc</b>; ngày <b>24/10/1945</b> Hiến chương có hiệu lực – được lấy làm ngày Liên hợp quốc. Trụ sở chính đặt tại Niu Oóc (Mỹ).",
   r"<b>Mục tiêu</b>: duy trì hòa bình và an ninh quốc tế; phát triển quan hệ hữu nghị giữa các dân tộc trên cơ sở tôn trọng quyền bình đẳng và quyền tự quyết; thúc đẩy hợp tác quốc tế về kinh tế, xã hội, văn hóa, nhân đạo, quyền con người. <b>Nguyên tắc</b>: bình đẳng chủ quyền giữa các quốc gia; tôn trọng toàn vẹn lãnh thổ và độc lập chính trị; không can thiệp vào công việc nội bộ; giải quyết tranh chấp bằng biện pháp hòa bình; không đe dọa hoặc sử dụng vũ lực; các thành viên thực hiện nghĩa vụ theo Hiến chương.",
   r"<b>Cơ cấu</b>: 6 cơ quan chính – Đại hội đồng (mọi thành viên, mỗi nước một phiếu), <b>Hội đồng Bảo an</b> (15 thành viên: 5 thường trực Mỹ, Anh, Pháp, Liên Xô/Nga, Trung Quốc có quyền phủ quyết; 10 không thường trực nhiệm kì 2 năm), Hội đồng Kinh tế – Xã hội, Hội đồng Quản thác (ngừng hoạt động từ 1994), Tòa án Quốc tế (La Hay), Ban Thư kí (đứng đầu là Tổng Thư kí). Ngoài ra có nhiều tổ chức chuyên môn: UNESCO, WHO, UNICEF, FAO, ILO…",
   r"<b>Vai trò</b>: diễn đàn quốc tế lớn nhất (193 thành viên); góp phần ngăn chặn chiến tranh thế giới mới, giải quyết xung đột qua gìn giữ hòa bình; thúc đẩy phi thực dân hóa, giải trừ quân bị; hỗ trợ phát triển, nhân đạo, y tế, giáo dục, môi trường (Mục tiêu Phát triển bền vững 2030). <b>Việt Nam</b> gia nhập ngày <b>20/9/1977</b> (thành viên thứ 149); hai lần là Ủy viên không thường trực Hội đồng Bảo an (2008 – 2009, 2020 – 2021); cử lực lượng tham gia gìn giữ hòa bình từ năm 2014; nhận nhiều hỗ trợ của Liên hợp quốc về y tế, giáo dục, xóa đói giảm nghèo.",
  ], S(420, 200, R(150, 8, 120, 30, "s f1", 8) + T(210, 28, "Liên hợp quốc", "t b")
     + L(210, 38, 210, 52, "s") + L(40, 52, 380, 52, "s")
     + "".join(L(x, 52, x, 64, "s") + R(x - 33, 64, 66, 50, "s f2" if i % 2 else "s", 6) + T(x, 84, a, "t sm b") + T(x, 100, b, "t sm") for i, (x, a, b) in enumerate([(40, "Đại hội", "đồng"), (108, "Hội đồng", "Bảo an"), (176, "HĐ Kinh tế", "– Xã hội"), (244, "HĐ Quản", "thác"), (312, "Tòa án", "Quốc tế"), (380, "Ban Thư", "kí")]))
     + T(210, 140, "Hội đồng Bảo an: 5 thường trực (Mỹ, Anh, Pháp, Nga, Trung Quốc)", "t sm")
     + T(210, 158, "có quyền phủ quyết + 10 không thường trực (nhiệm kì 2 năm)", "t sm")
     + T(210, 184, "Việt Nam: thành viên từ 20/9/1977", "t a"), cap="Sáu cơ quan chính của Liên hợp quốc"),
  [(r"Nhận diện mục tiêu – nguyên tắc của Liên hợp quốc", r"Mục tiêu là cái tổ chức <i>hướng tới</i> (hòa bình, hữu nghị, hợp tác); nguyên tắc là <i>quy tắc ứng xử</i> các thành viên phải tuân theo (bình đẳng, không can thiệp, không dùng vũ lực…).",
    [(r"Trong các nội dung sau, nội dung nào là nguyên tắc hoạt động của Liên hợp quốc: (A) duy trì hòa bình và an ninh quốc tế; (B) giải quyết tranh chấp quốc tế bằng biện pháp hòa bình; (C) thúc đẩy hợp tác văn hóa, nhân đạo?", [
      r"(A) và (C) là đích hướng tới của tổ chức ⇒ thuộc mục tiêu.",
      r"(B) là cách ứng xử bắt buộc giữa các quốc gia thành viên ⇒ thuộc nguyên tắc.",
      r"Vậy đáp án là (B)."])]),
   (r"Đánh giá vai trò của Liên hợp quốc đối với Việt Nam", r"Nêu lĩnh vực (chính trị – an ninh, kinh tế, văn hóa – xã hội) → dẫn chứng cụ thể → chiều ngược lại: đóng góp của Việt Nam.",
    [(r"Nêu một số đóng góp của Việt Nam đối với Liên hợp quốc.", [
      r"Chính trị – an ninh: Ủy viên không thường trực Hội đồng Bảo an hai nhiệm kì 2008 – 2009 và 2020 – 2021; thành viên Hội đồng Nhân quyền.",
      r"Gìn giữ hòa bình: từ năm 2014 cử sĩ quan, bệnh viện dã chiến, đội công binh đến Nam Xu-đăng, Cộng hòa Trung Phi, khu vực A-bi-ê…",
      r"Phát triển: hoàn thành sớm nhiều Mục tiêu Thiên niên kỉ (nhất là giảm nghèo), là điển hình về thực hiện sáng kiến «Thống nhất hành động».",
      r"Vậy Việt Nam là thành viên tích cực, có trách nhiệm, đóng góp vào hòa bình và phát triển chung."])]),
  ]),
 U(r"Bài 2. Trật tự thế giới trong Chiến tranh lạnh", [
   r"<b>Hội nghị Ianta</b> (Liên Xô, 4 – 11/2/1945) gồm nguyên thủ ba cường quốc Liên Xô (Xta-lin), Mỹ (Ru-dơ-ven), Anh (Sớc-sin). Quyết định: tiêu diệt tận gốc chủ nghĩa phát xít Đức và quân phiệt Nhật; Liên Xô tham chiến chống Nhật ở châu Á sau khi đánh bại Đức; thành lập Liên hợp quốc; <b>phân chia phạm vi ảnh hưởng</b> giữa Liên Xô và Mỹ ở châu Âu, châu Á. Những quyết định đó trở thành khuôn khổ của trật tự thế giới mới – <b>trật tự hai cực Ianta</b> do Liên Xô và Mỹ đứng đầu mỗi cực.",
   r"<b>Chiến tranh lạnh</b>: cuộc đối đầu căng thẳng, toàn diện giữa hai phe tư bản chủ nghĩa (Mỹ đứng đầu) và xã hội chủ nghĩa (Liên Xô đứng đầu) nhưng không trực tiếp dùng quân đội đánh nhau giữa hai siêu cường. Khởi đầu bằng <b>học thuyết Tru-man</b> (12/3/1947); tiếp theo là kế hoạch Mác-san (1947), Tổ chức Hiệp ước Bắc Đại Tây Dương – NATO (4/1949); phía Liên Xô lập Hội đồng Tương trợ kinh tế – SEV (1/1949) và Tổ chức Hiệp ước Vác-sa-va (5/1955). Biểu hiện: chạy đua vũ trang (vũ khí hạt nhân), chiến tranh cục bộ (Triều Tiên 1950 – 1953, Việt Nam), khủng hoảng (Béc-lin, Ca-ri-bê 1962).",
   r"<b>Kết thúc</b>: đầu những năm 70 xu thế hòa hoãn Đông – Tây (Định ước Hen-xin-ki 1975…). Tháng <b>12/1989</b>, tại cuộc gặp không chính thức trên đảo Man-ta, Mỹ (G. Bu-sơ) và Liên Xô (M. Goóc-ba-chốp) tuyên bố <b>chấm dứt Chiến tranh lạnh</b>. Chế độ xã hội chủ nghĩa ở Đông Âu sụp đổ (1989 – 1990); Liên Xô tan rã (<b>25/12/1991</b>) ⇒ trật tự hai cực Ianta sụp đổ hoàn toàn.",
   r"<b>Nguyên nhân sụp đổ</b>: cuộc chạy đua vũ trang kéo dài làm hai siêu cường suy yếu, trong khi Tây Âu, Nhật Bản vươn lên cạnh tranh; xu thế toàn cầu hóa và cách mạng khoa học – kĩ thuật đòi hỏi hợp tác; khủng hoảng toàn diện và sụp đổ của chế độ xã hội chủ nghĩa ở Liên Xô, Đông Âu (nguyên nhân trực tiếp); phong trào giải phóng dân tộc làm thu hẹp phạm vi ảnh hưởng của hai cực. <b>Lưu ý</b>: Chiến tranh lạnh kết thúc (1989) trước khi trật tự hai cực sụp đổ hoàn toàn (1991).",
  ], S(420, 130, tla([("2/1945", "Hội nghị Ianta"), ("3/1947", "Học thuyết Tru-man"), ("4/1949", "NATO ra đời"), ("5/1955", "Khối Vác-sa-va"), ("12/1989", "Gặp gỡ Man-ta"), ("12/1991", "Liên Xô tan rã")], W=420, y=40)
     + T(210, 122, "Chiến tranh lạnh: 1947 – 1989; trật tự hai cực: 1945 – 1991", "t sm a"), cap="Các mốc chính của trật tự hai cực Ianta và Chiến tranh lạnh"),
  [(r"Sắp xếp các sự kiện theo trình tự thời gian", r"Gắn mỗi sự kiện với năm (tháng), so sánh từ sớm đến muộn; nhớ cặp đối xứng NATO (1949) – Vác-sa-va (1955), Mác-san (1947) – SEV (1949).",
    [(r"Sắp xếp: (1) Tổ chức Hiệp ước Vác-sa-va ra đời; (2) Học thuyết Tru-man; (3) Gặp gỡ Man-ta; (4) NATO thành lập.", [
      r"(2) tháng 3/1947; (4) tháng 4/1949; (1) tháng 5/1955; (3) tháng 12/1989.",
      r"Vậy thứ tự đúng là (2) → (4) → (1) → (3)."])]),
   (r"Phân tích tính chất «lạnh» của cuộc chiến", r"Chỉ ra: hai siêu cường không trực tiếp giao chiến; đối đầu qua chạy đua vũ trang, liên minh quân sự, cấm vận, tuyên truyền, chiến tranh ủy nhiệm ở các khu vực khác.",
    [(r"Vì sao gọi là Chiến tranh «lạnh» dù thế giới vẫn có chiến tranh ở Triều Tiên, Việt Nam?", [
      r"Liên Xô và Mỹ không trực tiếp dùng quân đội đánh nhau (vì nguy cơ chiến tranh hạt nhân hủy diệt cả hai).",
      r"Đối đầu được thực hiện qua chạy đua vũ trang, các khối quân sự, bao vây kinh tế, chiến tranh tâm lí.",
      r"Các cuộc chiến tranh nóng diễn ra cục bộ ở các nước khác, nơi hai siêu cường ủng hộ các bên đối lập.",
      r"Vậy «lạnh» chỉ tình trạng đối đầu căng thẳng không có chiến tranh trực tiếp giữa hai siêu cường."])]),
  ]),
 U(r"Bài 3. Trật tự thế giới sau Chiến tranh lạnh", [
   r"<b>Xu thế đa cực</b>: sau năm 1991, Mỹ là siêu cường duy nhất và tìm cách xác lập trật tự «đơn cực» do Mỹ lãnh đạo; nhưng thế giới vận động theo hướng <b>đa cực, nhiều trung tâm</b>: Mỹ, Liên minh châu Âu (EU), Trung Quốc, Nhật Bản, Liên bang Nga, Ấn Độ… Sức mạnh quốc gia được đánh giá tổng hợp (kinh tế, khoa học – công nghệ, quân sự, văn hóa), trong đó kinh tế giữ vai trò trọng tâm.",
   r"<b>Xu thế chủ đạo</b>: hòa bình, hợp tác và phát triển. Các nước điều chỉnh chiến lược phát triển, <b>lấy kinh tế làm trọng điểm</b>; mở rộng quan hệ quốc tế theo hướng đa phương hóa, đa dạng hóa; hình thành nhiều tổ chức liên kết khu vực (EU, ASEAN, APEC…). <b>Toàn cầu hóa</b> diễn ra mạnh: thương mại, đầu tư, công ty xuyên quốc gia, các tổ chức WTO, IMF, WB.",
   r"<b>Thách thức</b>: xung đột sắc tộc, tôn giáo, tranh chấp lãnh thổ ở nhiều khu vực (Ban-căng, Trung Đông, châu Phi…); chủ nghĩa khủng bố (sự kiện 11/9/2001 ở Mỹ); vấn đề toàn cầu: biến đổi khí hậu, dịch bệnh (COVID-19), an ninh mạng, cạnh tranh chiến lược giữa các nước lớn. Các quốc gia vừa hợp tác vừa đấu tranh để bảo vệ lợi ích.",
   r"<b>Ý nghĩa đối với Việt Nam</b>: thời cơ – hội nhập, thu hút vốn, công nghệ, mở rộng thị trường; thách thức – tụt hậu, cạnh tranh, giữ vững độc lập chủ quyền. Việt Nam chủ trương đối ngoại độc lập, tự chủ, đa phương hóa, đa dạng hóa, là bạn, là đối tác tin cậy và thành viên có trách nhiệm của cộng đồng quốc tế.",
  ], S(420, 180, C(210, 90, 34, "s f1") + T(210, 86, "Thế giới", "t b") + T(210, 102, "đa cực", "t sm")
     + "".join(L(210 + 40 * math.cos(a), 90 + 40 * math.sin(a), 210 + 112 * math.cos(a), 90 + 62 * math.sin(a), "s g") + R(210 + 140 * math.cos(a) - 38, 90 + 72 * math.sin(a) - 13, 76, 26, "s f2", 8) + T(210 + 140 * math.cos(a), 90 + 72 * math.sin(a) + 5, n, "t sm b") for a, n in [(math.radians(d), n) for d, n in [(-90, "Mỹ"), (-30, "EU"), (30, "Trung Quốc"), (90, "Ấn Độ"), (150, "Nga"), (210, "Nhật Bản")]]),
     cap="Các trung tâm quyền lực trong thế giới đa cực (minh họa)"),
  [(r"Nhận diện xu thế phát triển của thế giới sau Chiến tranh lạnh", r"Gắn hiện tượng với xu thế: đa cực; hòa bình – hợp tác – phát triển; lấy kinh tế làm trọng điểm; toàn cầu hóa; hay thách thức (xung đột, khủng bố…).",
    [(r"Việc nhiều nước thành lập các khu vực mậu dịch tự do và kí hiệp định thương mại song phương, đa phương thể hiện xu thế nào?", [
      r"Đây là hoạt động hợp tác kinh tế, mở cửa thị trường giữa các quốc gia.",
      r"Nó phản ánh việc các nước lấy kinh tế làm trọng điểm và tham gia toàn cầu hóa.",
      r"Vậy hiện tượng trên thể hiện xu thế hòa bình, hợp tác, phát triển và toàn cầu hóa kinh tế."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 2 =====================
CH(r"Chủ đề 2. ASEAN: những chặng đường lịch sử", [
  r"ASEAN thành lập ngày 8 – 8 – 1967 tại Băng Cốc với 5 nước sáng lập; mở rộng thành ASEAN 10 (1999); Hiến chương ASEAN (2007).",
  r"Các giai đoạn phát triển: 1967 – 1976, 1976 – 1999, 1999 – nay; mục tiêu, nguyên tắc hoạt động.",
  r"Cộng đồng ASEAN (thành lập 31 – 12 – 2015) với ba trụ cột: Chính trị – An ninh, Kinh tế, Văn hóa – Xã hội; Tầm nhìn sau 2025.",
 ], [
 U(r"Bài 4. Sự ra đời và phát triển của Hiệp hội các quốc gia Đông Nam Á (ASEAN)", [
   r"<b>Bối cảnh ra đời</b>: sau khi giành độc lập, các nước Đông Nam Á cần hợp tác để phát triển kinh tế; muốn hạn chế ảnh hưởng của các nước lớn trong bối cảnh Chiến tranh lạnh, cuộc chiến tranh ở Đông Dương; xu thế liên kết khu vực trên thế giới (Cộng đồng châu Âu…). Ngày <b>8/8/1967</b>, ngoại trưởng 5 nước <b>In-đô-nê-xi-a, Ma-lai-xi-a, Phi-líp-pin, Xin-ga-po, Thái Lan</b> kí <b>Tuyên bố Băng Cốc</b>, thành lập ASEAN.",
   r"<b>Mục tiêu</b>: thúc đẩy tăng trưởng kinh tế, tiến bộ xã hội, phát triển văn hóa; tăng cường hòa bình, ổn định khu vực trên cơ sở tôn trọng công lí, pháp quyền và Hiến chương Liên hợp quốc. <b>Nguyên tắc</b> (Hiệp ước Thân thiện và Hợp tác – Hiệp ước Ba-li, 2/1976): tôn trọng độc lập, chủ quyền, toàn vẹn lãnh thổ; không can thiệp nội bộ; giải quyết tranh chấp bằng hòa bình; không đe dọa hay dùng vũ lực; hợp tác hiệu quả. Cách ra quyết định: <b>tham vấn và đồng thuận</b>.",
   r"<b>Các giai đoạn</b>: (1) <b>1967 – 1976</b>: tổ chức non yếu, hợp tác lỏng lẻo, chủ yếu về chính trị – an ninh; (2) <b>1976 – 1999</b>: khởi sắc sau Hiệp ước Ba-li; mở rộng thành viên – Bru-nây (1/1984), <b>Việt Nam (28/7/1995)</b>, Lào và Mi-an-ma (7/1997), Cam-pu-chia (<b>30/4/1999</b>) ⇒ ASEAN 10; quyết định lập Khu vực mậu dịch tự do AFTA (1992), Diễn đàn khu vực ARF (1994); (3) <b>1999 đến nay</b>: đẩy mạnh liên kết, thông qua <b>Hiến chương ASEAN</b> (11/2007, có hiệu lực 12/2008), xây dựng Cộng đồng ASEAN.",
   r"<b>Thành tựu</b>: trở thành tổ chức khu vực có vị thế, giữ «vai trò trung tâm» trong các cơ chế khu vực (ASEAN+3, Cấp cao Đông Á, ARF, ADMM+); thị trường hơn 600 triệu dân; Đông Nam Á từ khu vực chiến tranh, đối đầu thành khu vực hòa bình, hợp tác. Đông Ti-mo được kết nạp tháng 10/2025, trở thành thành viên thứ 11. <b>Thách thức</b>: chênh lệch trình độ phát triển, tranh chấp ở Biển Đông, cạnh tranh nước lớn, bất ổn chính trị ở một số nước.",
  ], S(420, 140, tla([("8/1967", "5 nước lập ASEAN"), ("2/1976", "Hiệp ước Ba-li"), ("1/1984", "Bru-nây"), ("7/1995", "Việt Nam"), ("7/1997", "Lào, Mi-an-ma"), ("4/1999", "Cam-pu-chia")], W=420, y=40)
     + T(210, 130, "Từ 5 thành viên (1967) đến ASEAN 10 (1999)", "t sm a"), cap="Quá trình mở rộng thành viên ASEAN"),
  [(r"Xác định giai đoạn phát triển của ASEAN", r"Đối chiếu năm của sự kiện với ba giai đoạn: 1967 – 1976 (khởi đầu), 1976 – 1999 (mở rộng), 1999 – nay (liên kết sâu, Cộng đồng).",
    [(r"Sự kiện Việt Nam gia nhập ASEAN và việc thông qua Hiến chương ASEAN lần lượt thuộc giai đoạn nào?", [
      r"Việt Nam gia nhập ngày 28/7/1995 ⇒ trong khoảng 1976 – 1999 (giai đoạn mở rộng thành viên).",
      r"Hiến chương ASEAN được thông qua tháng 11/2007 ⇒ sau năm 1999 (giai đoạn xây dựng Cộng đồng).",
      r"Vậy lần lượt thuộc giai đoạn 1976 – 1999 và giai đoạn 1999 đến nay."])]),
   (r"Giải thích bước ngoặt của ASEAN", r"Nêu sự kiện → nội dung chính → tác động đến tổ chức.",
    [(r"Vì sao Hiệp ước Ba-li (1976) đánh dấu bước phát triển mới của ASEAN?", [
      r"Hiệp ước xác định các nguyên tắc cơ bản trong quan hệ giữa các nước (tôn trọng chủ quyền, không can thiệp nội bộ, giải quyết tranh chấp hòa bình…).",
      r"Từ đây ASEAN có cơ sở pháp lí cho hợp tác, quan hệ với các nước Đông Dương dần cải thiện, mở đường cho việc kết nạp thêm thành viên.",
      r"Vậy Hiệp ước Ba-li mở ra thời kì khởi sắc, tạo nền tảng cho sự mở rộng và hợp tác sâu của ASEAN."])]),
  ]),
 U(r"Bài 5. Cộng đồng ASEAN: từ ý tưởng đến hiện thực", [
   r"<b>Ý tưởng</b>: tháng 12/1997, ASEAN thông qua <b>Tầm nhìn ASEAN 2020</b> – xây dựng ASEAN thành một cộng đồng hòa bình, ổn định, thịnh vượng, đùm bọc nhau. Tháng 10/2003, <b>Tuyên bố Hòa hợp ASEAN II</b> (Ba-li II) xác định Cộng đồng ASEAN gồm <b>ba trụ cột</b>. Năm 2007 các nước quyết định đẩy nhanh, hoàn thành xây dựng Cộng đồng vào năm 2015; Hiến chương ASEAN tạo khuôn khổ pháp lí.",
   r"<b>Ba trụ cột</b>: (1) <b>Cộng đồng Chính trị – An ninh</b> (APSC): khu vực hòa bình, giải quyết bất đồng bằng biện pháp hòa bình, Tuyên bố về ứng xử của các bên ở Biển Đông (DOC, 2002); (2) <b>Cộng đồng Kinh tế</b> (AEC): thị trường và cơ sở sản xuất thống nhất, tự do lưu chuyển hàng hóa, dịch vụ, đầu tư, lao động có tay nghề; (3) <b>Cộng đồng Văn hóa – Xã hội</b> (ASCC): lấy con người làm trung tâm, nâng cao chất lượng sống, bản sắc ASEAN.",
   r"<b>Hiện thực</b>: ngày 22/11/2015, lãnh đạo các nước kí Tuyên bố Cu-a-la Lăm-pơ về thành lập Cộng đồng ASEAN; <b>31/12/2015</b> Cộng đồng ASEAN chính thức được thành lập. Đồng thời thông qua <b>Tầm nhìn Cộng đồng ASEAN 2025</b>; năm 2025 tiếp tục thông qua Tầm nhìn đến năm 2045. Lưu ý: Cộng đồng ASEAN <b>không phải</b> là một nhà nước siêu quốc gia; các nước vẫn giữ chủ quyền.",
   r"<b>Việt Nam với ASEAN</b>: thành viên tích cực, chủ động – đăng cai Hội nghị cấp cao lần thứ 6 (1998, Chương trình hành động Hà Nội), Chủ tịch ASEAN năm 2010 và năm 2020 (chủ đề «Gắn kết và chủ động thích ứng» giữa đại dịch COVID-19); thúc đẩy kết nạp Lào, Mi-an-ma, Cam-pu-chia; đề xuất nhiều sáng kiến, đóng góp xây dựng DOC, thúc đẩy đàm phán COC.",
  ], S(420, 180, R(60, 10, 300, 32, "s f1", 6) + T(210, 31, "CỘNG ĐỒNG ASEAN (31/12/2015)", "t b")
     + R(60, 42, 300, 8, "s")
     + "".join(R(x, 54, 84, 82, "s f2", 4) + T(x + 42, 76, a, "t sm b") + T(x + 42, 94, b, "t sm b") + T(x + 42, 118, c, "t sm") for x, a, b, c in [(70, "Chính trị –", "An ninh", "(APSC)"), (168, "Kinh tế", "", "(AEC)"), (266, "Văn hóa –", "Xã hội", "(ASCC)")])
     + R(50, 140, 320, 14, "s f1") + T(210, 172, "Nền móng: Hiến chương ASEAN (2007), Tuyên bố Ba-li II (2003)", "t sm"), cap="Ba trụ cột của Cộng đồng ASEAN"),
  [(r"Xếp hoạt động vào trụ cột của Cộng đồng ASEAN", r"An ninh, quốc phòng, giải quyết tranh chấp ⇒ Chính trị – An ninh; thương mại, đầu tư, thuế quan, lao động ⇒ Kinh tế; giáo dục, y tế, môi trường, văn hóa, thể thao ⇒ Văn hóa – Xã hội.",
    [(r"Xếp các hoạt động sau vào trụ cột phù hợp: (1) Đại hội Thể thao Đông Nam Á (SEA Games); (2) Hiệp định Thương mại hàng hóa ASEAN (ATIGA); (3) Hội nghị Bộ trưởng Quốc phòng ASEAN (ADMM).", [
      r"(1) thuộc lĩnh vực thể thao, giao lưu nhân dân ⇒ Văn hóa – Xã hội.",
      r"(2) giảm thuế quan, lưu thông hàng hóa ⇒ Kinh tế.",
      r"(3) hợp tác quốc phòng ⇒ Chính trị – An ninh.",
      r"Vậy (1) ASCC, (2) AEC, (3) APSC."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 3 =====================
CH(r"Chủ đề 3. Cách mạng tháng Tám năm 1945, chiến tranh giải phóng dân tộc và chiến tranh bảo vệ Tổ quốc (từ tháng 8 năm 1945 đến nay)", [
  r"Cách mạng tháng Tám năm 1945: bối cảnh, diễn biến (14 – 28/8/1945), Tuyên ngôn Độc lập (2/9/1945), nguyên nhân thắng lợi, ý nghĩa, bài học.",
  r"Kháng chiến chống thực dân Pháp (1945 – 1954): Việt Bắc 1947, Biên giới 1950, Điện Biên Phủ 1954, Hiệp định Giơ-ne-vơ 21/7/1954.",
  r"Kháng chiến chống Mỹ, cứu nước (1954 – 1975): Đồng khởi, các chiến lược chiến tranh của Mỹ, Hiệp định Pa-ri 1973, Tổng tiến công và nổi dậy Xuân 1975.",
  r"Đấu tranh bảo vệ Tổ quốc từ sau 1975: biên giới Tây Nam, biên giới phía Bắc, bảo vệ chủ quyền Biển Đông; bài học lịch sử.",
 ], [
 U(r"Bài 6. Cách mạng tháng Tám năm 1945", [
   r"<b>Bối cảnh</b>: ngày 9/3/1945 Nhật đảo chính Pháp; ngày 12/3 Ban Thường vụ Trung ương Đảng ra chỉ thị «Nhật – Pháp bắn nhau và hành động của chúng ta», xác định kẻ thù chính là phát xít Nhật, phát động <b>cao trào kháng Nhật cứu nước</b> (phá kho thóc giải quyết nạn đói…). Ngày 4/6/1945 Khu giải phóng Việt Bắc thành lập. Giữa tháng 8/1945, Nhật đầu hàng Đồng minh không điều kiện (15/8) – quân Nhật ở Đông Dương hoang mang, chính phủ Trần Trọng Kim rệu rã ⇒ <b>thời cơ ngàn năm có một</b> (trước khi quân Đồng minh vào giải giáp quân Nhật).",
   r"<b>Chủ trương</b>: Hội nghị toàn quốc của Đảng (Tân Trào, 14 – 15/8/1945) quyết định phát động <b>Tổng khởi nghĩa</b> giành chính quyền trước khi quân Đồng minh vào; Ủy ban Khởi nghĩa toàn quốc ra Quân lệnh số 1 (đêm 13/8). Quốc dân Đại hội Tân Trào (16/8) tán thành, cử Ủy ban Dân tộc giải phóng Việt Nam do Hồ Chí Minh làm Chủ tịch. Hồ Chí Minh gửi thư kêu gọi: «Giờ quyết định cho vận mệnh dân tộc ta đã đến».",
   r"<b>Diễn biến</b>: 18/8 bốn tỉnh giành chính quyền sớm nhất ở tỉnh lị: Bắc Giang, Hải Dương, Hà Tĩnh, Quảng Nam; <b>19/8 Hà Nội</b>, <b>23/8 Huế</b>, <b>25/8 Sài Gòn</b>; đến 28/8 cả nước giành chính quyền (Đồng Văn, Hà Tiên là nơi cuối cùng). Ngày 30/8 vua Bảo Đại thoái vị. Ngày <b>2/9/1945</b>, tại Quảng trường Ba Đình, Chủ tịch Hồ Chí Minh đọc <b>Tuyên ngôn Độc lập</b>, khai sinh nước Việt Nam Dân chủ Cộng hòa. Cuộc tổng khởi nghĩa diễn ra nhanh (khoảng 15 ngày), ít đổ máu.",
   r"<b>Nguyên nhân thắng lợi</b>: truyền thống yêu nước; sự lãnh đạo đúng đắn, linh hoạt của Đảng do Hồ Chí Minh đứng đầu; khối đoàn kết toàn dân trong Mặt trận Việt Minh; quá trình chuẩn bị 15 năm (qua các cao trào 1930 – 1931, 1936 – 1939, 1939 – 1945); thời cơ thuận lợi do Liên Xô và Đồng minh đánh bại phát xít. <b>Ý nghĩa</b>: đập tan ách thống trị của thực dân hơn 80 năm và phát xít Nhật, lật đổ chế độ phong kiến; mở ra kỉ nguyên độc lập, tự do; cổ vũ phong trào giải phóng dân tộc. <b>Bài học</b>: giương cao ngọn cờ độc lập dân tộc gắn với chủ nghĩa xã hội; xây dựng khối đoàn kết toàn dân; kết hợp đấu tranh chính trị với vũ trang; chọn đúng thời cơ.",
  ], S(420, 130, tla([("14–15/8", "Hội nghị Tân Trào"), ("16/8", "Quốc dân Đại hội"), ("19/8", "Hà Nội"), ("23/8", "Huế"), ("25/8", "Sài Gòn"), ("2/9/1945", "Tuyên ngôn Độc lập")], W=420, y=40)
     + T(210, 124, "Tổng khởi nghĩa giành chính quyền trong cả nước (14 – 28/8/1945)", "t sm a"), cap="Diễn biến chính của Cách mạng tháng Tám năm 1945"),
  [(r"Phân tích thời cơ của Tổng khởi nghĩa", r"Thời cơ = kẻ thù suy yếu cực độ + lực lượng cách mạng sẵn sàng + quần chúng sẵn sàng; xác định điểm đầu (Nhật đầu hàng) và điểm cuối (Đồng minh vào Đông Dương).",
    [(r"Vì sao nói thời cơ Cách mạng tháng Tám là «ngàn năm có một» và chỉ tồn tại trong thời gian ngắn?", [
      r"Nhật đầu hàng Đồng minh (15/8/1945): quân Nhật ở Đông Dương mất tinh thần, chính quyền tay sai tê liệt ⇒ kẻ thù cũ suy yếu cực độ.",
      r"Lực lượng cách mạng đã được chuẩn bị sẵn sàng; quần chúng khao khát độc lập.",
      r"Nhưng theo thỏa thuận của Đồng minh, quân Anh (phía nam vĩ tuyến 16) và quân Trung Hoa Dân quốc (phía bắc) sẽ vào giải giáp quân Nhật, Pháp cũng lăm le quay lại.",
      r"Vậy thời cơ chỉ có trong khoảng sau khi Nhật đầu hàng và trước khi quân Đồng minh vào, nên phải chớp lấy kịp thời."])]),
   (r"Sắp xếp diễn biến giành chính quyền", r"Nhớ mốc theo thứ tự Bắc – Trung – Nam: Hà Nội 19/8 → Huế 23/8 → Sài Gòn 25/8; bốn tỉnh sớm nhất 18/8.",
    [(r"Sắp xếp: (1) khởi nghĩa thắng lợi ở Sài Gòn; (2) Bảo Đại thoái vị; (3) khởi nghĩa thắng lợi ở Hà Nội; (4) khởi nghĩa thắng lợi ở Huế.", [
      r"(3) 19/8; (4) 23/8; (1) 25/8; (2) 30/8/1945.",
      r"Vậy thứ tự là (3) → (4) → (1) → (2)."])]),
  ]),
 U(r"Bài 7. Kháng chiến chống thực dân Pháp (1945 – 1950)", [
   r"<b>Bảo vệ chính quyền non trẻ (1945 – 1946)</b>: đất nước gặp muôn vàn khó khăn («giặc đói, giặc dốt, giặc ngoại xâm»). Ngày 6/1/1946 Tổng tuyển cử bầu Quốc hội; ngày 9/11/1946 thông qua Hiến pháp đầu tiên. Thực dân Pháp nổ súng xâm lược Nam Bộ (23/9/1945). Đối với quân Trung Hoa Dân quốc ở miền Bắc, ta hòa hoãn; sau đó kí <b>Hiệp định Sơ bộ</b> (6/3/1946) và <b>Tạm ước</b> (14/9/1946) với Pháp để có thêm thời gian chuẩn bị.",
   r"<b>Toàn quốc kháng chiến</b>: Pháp liên tiếp bội ước (Hải Phòng, Lạng Sơn, gửi tối hậu thư đòi tước vũ khí tự vệ Hà Nội). Đêm <b>19/12/1946</b> kháng chiến toàn quốc bùng nổ; Chủ tịch Hồ Chí Minh ra <b>Lời kêu gọi toàn quốc kháng chiến</b>. Đường lối kháng chiến: <b>toàn dân, toàn diện, trường kì, tự lực cánh sinh</b> và tranh thủ sự ủng hộ quốc tế. Cuộc chiến đấu ở Hà Nội kéo dài 60 ngày đêm (đến 17/2/1947), giam chân địch để cơ quan đầu não lên Việt Bắc.",
   r"<b>Chiến dịch Việt Bắc thu – đông 1947</b> (7/10 – 19/12/1947): Pháp tấn công lên Việt Bắc nhằm tiêu diệt cơ quan đầu não kháng chiến; ta bẻ gãy các gọng kìm (đèo Bông Lau, sông Lô…). Kết quả: đánh bại chiến lược «đánh nhanh, thắng nhanh» của Pháp, buộc Pháp chuyển sang đánh lâu dài.",
   r"<b>Chiến dịch Biên giới thu – đông 1950</b> (16/9 – 22/10/1950): chiến dịch tiến công lớn đầu tiên do ta chủ động mở, Chủ tịch Hồ Chí Minh trực tiếp ra mặt trận; mở màn bằng trận Đông Khê (18/9). Kết quả: khai thông biên giới Việt – Trung, nối liền Việt Nam với các nước xã hội chủ nghĩa, phá thế bao vây; ta giành quyền <b>chủ động chiến lược</b> trên chiến trường chính Bắc Bộ. Đầu năm 1950 Trung Quốc, Liên Xô và các nước xã hội chủ nghĩa công nhận, đặt quan hệ ngoại giao với Việt Nam Dân chủ Cộng hòa.",
  ], S(420, 150, tla([("23/9/1945", "Pháp đánh Nam Bộ"), ("6/3/1946", "Hiệp định Sơ bộ"), ("14/9/1946", "Tạm ước"), ("19/12/1946", "Toàn quốc kháng chiến"), ("thu–đông 1947", "Việt Bắc"), ("thu–đông 1950", "Biên giới")], W=420, y=40)
     + T(210, 140, "Từ hòa hoãn, giữ chính quyền đến chủ động trên chiến trường", "t sm a"), cap="Các mốc chính 1945 – 1950"),
  [(r"So sánh hai chiến dịch Việt Bắc 1947 và Biên giới 1950", r"Lập bảng theo tiêu chí: thế trận (ai chủ động), loại hình (phản công/tiến công), kết quả, ý nghĩa.",
    [(r"Điểm khác nhau cơ bản giữa chiến dịch Việt Bắc 1947 và chiến dịch Biên giới 1950 là gì?", [
      r"Việt Bắc 1947: Pháp tấn công, ta phản công – là chiến dịch phản công, bảo vệ căn cứ địa.",
      r"Biên giới 1950: ta chủ động mở chiến dịch tiến công lớn, chọn địa bàn, thời điểm.",
      r"Kết quả: 1947 làm phá sản «đánh nhanh, thắng nhanh»; 1950 khai thông biên giới, giành quyền chủ động chiến lược ở Bắc Bộ.",
      r"Vậy khác nhau cơ bản ở thế trận: 1947 ta phản công, 1950 ta chủ động tiến công."])]),
   (r"Giải thích chủ trương hòa hoãn năm 1946", r"Xác định kẻ thù và tương quan lực lượng; nêu mục đích của việc nhân nhượng; chỉ ra giới hạn (không nhân nhượng về độc lập).",
    [(r"Vì sao ta kí Hiệp định Sơ bộ 6/3/1946 với Pháp?", [
      r"Pháp và Trung Hoa Dân quốc kí Hiệp ước Hoa – Pháp (28/2/1946) cho Pháp đưa quân ra Bắc thay quân Trung Hoa Dân quốc.",
      r"Ta không thể cùng lúc chống nhiều kẻ thù; cần tránh xung đột để đuổi quân Trung Hoa Dân quốc về nước và tranh thủ thời gian chuẩn bị lực lượng.",
      r"Pháp công nhận Việt Nam là quốc gia tự do có chính phủ, nghị viện, quân đội, tài chính riêng; ta đồng ý cho 15 000 quân Pháp ra Bắc.",
      r"Vậy kí Hiệp định Sơ bộ là sách lược hòa để tiến, lợi dụng mâu thuẫn kẻ thù, tranh thủ thời gian chuẩn bị kháng chiến lâu dài."])]),
  ]),
 U(r"Bài 7 (tiếp). Kháng chiến chống thực dân Pháp (1951 – 1954)", [
   r"<b>Đại hội đại biểu toàn quốc lần thứ II</b> của Đảng (2/1951, Chiêm Hóa, Tuyên Quang): đưa Đảng ra hoạt động công khai với tên Đảng Lao động Việt Nam; thông qua Chính cương. Hậu phương được xây dựng toàn diện: cải cách ruộng đất, giảm tô; phát triển sản xuất, giáo dục. Mỹ can thiệp ngày càng sâu vào cuộc chiến tranh Đông Dương (viện trợ cho Pháp).",
   r"<b>Kế hoạch Na-va</b> (5/1953): Pháp – Mỹ dự định trong 18 tháng giành thắng lợi quyết định để «kết thúc chiến tranh trong danh dự»; tập trung lực lượng cơ động lớn ở đồng bằng Bắc Bộ. Ta mở <b>cuộc tiến công chiến lược Đông – Xuân 1953 – 1954</b> (Lai Châu, Trung Lào, Hạ Lào, Bắc Tây Nguyên, Thượng Lào) buộc Pháp phải phân tán lực lượng; Pháp xây dựng <b>Điện Biên Phủ</b> thành tập đoàn cứ điểm mạnh nhất Đông Dương (49 cứ điểm, 3 phân khu).",
   r"<b>Chiến dịch Điện Biên Phủ</b> (<b>13/3 – 7/5/1954</b>, 56 ngày đêm), Đại tướng Võ Nguyên Giáp làm Chỉ huy trưởng, phương châm «đánh chắc, tiến chắc». Ba đợt: đợt 1 (13 – 17/3) tiêu diệt Him Lam, Độc Lập, bức hàng Bản Kéo – phân khu Bắc; đợt 2 (30/3 – 30/4) đánh các cao điểm phía đông phân khu Trung tâm (A1, C1…); đợt 3 (1 – 7/5) tổng công kích, chiều 7/5 bắt sống tướng Đờ Ca-xtơ-ri. Ta loại khỏi vòng chiến đấu 16 200 quân địch.",
   r"<b>Hiệp định Giơ-ne-vơ</b> (kí <b>21/7/1954</b>): các nước cam kết tôn trọng độc lập, chủ quyền, thống nhất, toàn vẹn lãnh thổ của Việt Nam, Lào, Cam-pu-chia; ngừng bắn; lấy <b>vĩ tuyến 17</b> (sông Bến Hải) làm giới tuyến quân sự tạm thời; tổng tuyển cử thống nhất đất nước vào tháng 7/1956. <b>Ý nghĩa</b> của cuộc kháng chiến: chấm dứt chiến tranh xâm lược và ách thống trị của Pháp; miền Bắc hoàn toàn giải phóng; cổ vũ phong trào giải phóng dân tộc, góp phần làm tan rã hệ thống thuộc địa của chủ nghĩa thực dân cũ.",
  ], S(420, 150, R(10, 10, 400, 22, "s f1", 4) + T(210, 26, "Chiến dịch Điện Biên Phủ (13/3 – 7/5/1954)", "t b")
     + table(10, 42, [["Đợt", "Thời gian", "Nội dung chính"], ["1", "13 – 17/3", "Him Lam, Độc Lập, Bản Kéo"], ["2", "30/3 – 30/4", "các cao điểm phía đông (A1, C1…)"], ["3", "1 – 7/5", "tổng công kích, bắt Đờ Ca-xtơ-ri"]], [50, 100, 250], rh=24)
     + T(210, 144, "Kết thúc: Hiệp định Giơ-ne-vơ 21/7/1954", "t sm a"), cap="Ba đợt tiến công ở Điện Biên Phủ"),
  [(r"Phân tích ý nghĩa của chiến thắng Điện Biên Phủ", r"Ý nghĩa quân sự (đập tan kế hoạch Na-va) → ý nghĩa chính trị, ngoại giao (tạo cơ sở cho Hiệp định Giơ-ne-vơ) → ý nghĩa quốc tế.",
    [(r"Vì sao chiến thắng Điện Biên Phủ có ý nghĩa quyết định kết thúc cuộc kháng chiến chống Pháp?", [
      r"Tiêu diệt tập đoàn cứ điểm mạnh nhất, đập tan hoàn toàn kế hoạch Na-va – cố gắng cao nhất của Pháp, có Mỹ giúp sức.",
      r"Làm xoay chuyển cục diện chiến tranh, buộc Pháp phải nhượng bộ trên bàn đàm phán ở Giơ-ne-vơ.",
      r"Hiệp định Giơ-ne-vơ được kí kết, Pháp phải rút quân khỏi Đông Dương.",
      r"Vậy Điện Biên Phủ là thắng lợi quân sự quyết định, tạo cơ sở để kết thúc chiến tranh bằng Hiệp định Giơ-ne-vơ."])]),
  ]),
 U(r"Bài 8. Kháng chiến chống Mỹ, cứu nước (1954 – 1965)", [
   r"<b>Bối cảnh sau 1954</b>: đất nước tạm thời chia cắt; Mỹ thay Pháp, dựng chính quyền Ngô Đình Diệm ở miền Nam, âm mưu biến miền Nam thành thuộc địa kiểu mới và căn cứ quân sự. Nhiệm vụ chiến lược: miền Bắc tiến hành cách mạng xã hội chủ nghĩa, là <b>hậu phương lớn</b>; miền Nam tiếp tục cách mạng dân tộc dân chủ nhân dân, là <b>tiền tuyến lớn</b>.",
   r"<b>Phong trào Đồng khởi (1959 – 1960)</b>: chính quyền Diệm thi hành chính sách «tố cộng, diệt cộng», ra Luật 10/59 lê máy chém khắp miền Nam. Hội nghị Trung ương 15 (1/1959) xác định con đường dùng bạo lực cách mạng của quần chúng, kết hợp lực lượng chính trị với vũ trang. Đồng khởi bùng nổ mạnh ở Bến Tre (17/1/1960), lan khắp Nam Bộ, Tây Nguyên. Kết quả: ngày <b>20/12/1960</b> Mặt trận Dân tộc Giải phóng miền Nam Việt Nam ra đời; cách mạng miền Nam chuyển từ thế giữ gìn lực lượng sang <b>thế tiến công</b>. Tháng 9/1960 Đại hội III của Đảng đề ra đường lối cách mạng cả nước.",
   r"<b>Chiến lược «Chiến tranh đặc biệt» (1961 – 1965)</b>: dùng quân đội Sài Gòn là chủ yếu, dưới sự chỉ huy của cố vấn Mỹ, dựa vào vũ khí, phương tiện Mỹ; âm mưu «dùng người Việt đánh người Việt»; xương sống là <b>«ấp chiến lược»</b>, kế hoạch Xta-lây – Tay-lo. Ta đánh bại bằng: chiến thắng <b>Ấp Bắc</b> (Mĩ Tho, 2/1/1963) – chứng tỏ có thể đánh bại chiến thuật «trực thăng vận», «thiết xa vận»; phong trào phá ấp chiến lược; đấu tranh chính trị ở đô thị; chiến thắng <b>Bình Giã</b> (12/1964 – 1/1965), An Lão, Ba Gia, Đồng Xoài ⇒ «Chiến tranh đặc biệt» phá sản.",
   r"<b>Miền Bắc (1954 – 1965)</b>: hoàn thành cải cách ruộng đất, khôi phục kinh tế (1954 – 1957), cải tạo xã hội chủ nghĩa (1958 – 1960), thực hiện kế hoạch 5 năm lần thứ nhất (1961 – 1965); chi viện miền Nam qua đường Trường Sơn (đoàn 559, mở 5/1959) và đường Hồ Chí Minh trên biển (đoàn 759).",
  ], S(420, 150, two("Miền Bắc", "cách mạng XHCN", "hậu phương lớn", "Miền Nam", "cách mạng DTDCND", "tiền tuyến lớn", W=420)
     + T(210, 116, "Chi viện qua đường Trường Sơn (1959) và đường biển", "t sm")
     + T(210, 138, "Mục tiêu chung: giải phóng miền Nam, thống nhất Tổ quốc", "t sm a"), cap="Nhiệm vụ chiến lược của hai miền sau 1954"),
  [(r"Nhận diện chiến lược chiến tranh của Mỹ", r"Dựa vào lực lượng chủ yếu: quân Sài Gòn + cố vấn Mỹ ⇒ «Chiến tranh đặc biệt»; quân Mỹ, đồng minh là chủ yếu ⇒ «Chiến tranh cục bộ»; quân Sài Gòn + hỏa lực, không quân Mỹ, rút dần quân Mỹ ⇒ «Việt Nam hóa chiến tranh».",
    [(r"Chiến lược nào của Mỹ lấy «ấp chiến lược» làm xương sống và lực lượng chiến đấu chủ yếu là quân đội Sài Gòn dưới sự chỉ huy của cố vấn Mỹ?", [
      r"Lực lượng chủ yếu là quân đội Sài Gòn, Mỹ chỉ đưa cố vấn ⇒ không phải «Chiến tranh cục bộ».",
      r"Thời gian đi kèm «ấp chiến lược» là 1961 – 1965.",
      r"Vậy đó là chiến lược «Chiến tranh đặc biệt»."])]),
   (r"Đánh giá ý nghĩa phong trào Đồng khởi", r"Kết quả trực tiếp → thay đổi về thế cách mạng → tác động lâu dài.",
    [(r"Vì sao phong trào Đồng khởi đánh dấu bước phát triển nhảy vọt của cách mạng miền Nam?", [
      r"Giáng đòn nặng nề vào chính sách thực dân mới của Mỹ, làm lung lay chính quyền Ngô Đình Diệm.",
      r"Dẫn đến sự ra đời của Mặt trận Dân tộc Giải phóng miền Nam Việt Nam (20/12/1960).",
      r"Cách mạng chuyển từ thế giữ gìn lực lượng sang thế tiến công.",
      r"Vậy Đồng khởi là bước nhảy vọt, mở ra thời kì tiến công của cách mạng miền Nam."])]),
  ]),
 U(r"Bài 8 (tiếp). Kháng chiến chống Mỹ, cứu nước (1965 – 1975)", [
   r"<b>«Chiến tranh cục bộ» (1965 – 1968)</b>: lực lượng chủ yếu là quân Mỹ, quân đồng minh và quân Sài Gòn, với «tìm diệt» và «bình định». Thắng lợi: <b>Vạn Tường</b> (Quảng Ngãi, 18/8/1965) – mở đầu cao trào «tìm Mỹ mà đánh, lùng ngụy mà diệt»; đánh bại hai cuộc phản công mùa khô 1965 – 1966, 1966 – 1967; <b>Tổng tiến công và nổi dậy Tết Mậu Thân 1968</b> (đêm 30 rạng 31/1/1968) làm lung lay ý chí xâm lược của Mỹ, buộc Mỹ tuyên bố «phi Mỹ hóa» chiến tranh, ngừng ném bom miền Bắc và chấp nhận đàm phán ở Pa-ri. Miền Bắc đánh bại chiến tranh phá hoại lần thứ nhất bằng không quân, hải quân (2/1965 – 11/1968).",
   r"<b>«Việt Nam hóa chiến tranh» (1969 – 1973)</b>: lực lượng chủ yếu là quân Sài Gòn, có hỏa lực, không quân Mỹ hỗ trợ, cố vấn Mỹ chỉ huy; quân Mỹ rút dần; mở rộng chiến tranh ra toàn Đông Dương. Ta thắng lớn: Chính phủ Cách mạng lâm thời Cộng hòa miền Nam Việt Nam ra đời (6/1969); Hội nghị cấp cao ba nước Đông Dương (4/1970); chiến thắng <b>Đường 9 – Nam Lào</b> (1971); cuộc <b>Tiến công chiến lược 1972</b> (từ 30/3/1972, trọng tâm Quảng Trị). Miền Bắc đánh bại chiến tranh phá hoại lần thứ hai, đỉnh cao là trận <b>«Điện Biên Phủ trên không»</b> (18 – 29/12/1972, 12 ngày đêm) đánh bại cuộc tập kích bằng B-52 vào Hà Nội, Hải Phòng.",
   r"<b>Hiệp định Pa-ri</b> về chấm dứt chiến tranh, lập lại hòa bình ở Việt Nam (kí <b>27/1/1973</b>): Mỹ cam kết tôn trọng độc lập, chủ quyền, thống nhất, toàn vẹn lãnh thổ của Việt Nam; rút hết quân Mỹ và quân đồng minh trong 60 ngày; nhân dân miền Nam tự quyết định tương lai chính trị. Ý nghĩa: Mỹ phải rút quân – tạo thời cơ thuận lợi để giải phóng hoàn toàn miền Nam («đánh cho Mỹ cút»).",
   r"<b>Tổng tiến công và nổi dậy Xuân 1975</b>: sau chiến thắng Phước Long (6/1/1975), ta thực hiện ba chiến dịch: <b>Tây Nguyên</b> (4/3 – 24/3, mở màn đánh Buôn Ma Thuột 10/3); <b>Huế – Đà Nẵng</b> (21/3 – 29/3; Huế giải phóng 26/3, Đà Nẵng 29/3); <b>Hồ Chí Minh</b> (26/4 – 30/4): 11 giờ 30 phút ngày <b>30/4/1975</b> cờ cách mạng tung bay trên Dinh Độc Lập; 2/5/1975 Châu Đốc – tỉnh cuối cùng của Nam Bộ – được giải phóng. <b>Ý nghĩa</b>: kết thúc 21 năm kháng chiến chống Mỹ, 30 năm chiến tranh giải phóng; hoàn thành cách mạng dân tộc dân chủ nhân dân, thống nhất đất nước; cả nước đi lên chủ nghĩa xã hội.",
  ], S(420, 150, R(10, 8, 400, 22, "s f1", 4) + T(210, 24, "Các chiến lược chiến tranh của Mỹ ở miền Nam", "t b")
     + table(10, 38, [["Chiến lược", "Thời gian", "Lực lượng chủ yếu"], ["Chiến tranh đặc biệt", "1961 – 1965", "quân Sài Gòn + cố vấn Mỹ"], ["Chiến tranh cục bộ", "1965 – 1968", "quân Mỹ, đồng minh"], ["Việt Nam hóa chiến tranh", "1969 – 1973", "quân Sài Gòn + hỏa lực Mỹ"]], [160, 80, 160], rh=24)
     + T(210, 144, "Thắng lợi cuối cùng: 30/4/1975", "t sm a"), cap="So sánh các chiến lược chiến tranh của Mỹ"),
  [(r"Sắp xếp ba chiến dịch trong Tổng tiến công và nổi dậy Xuân 1975", r"Nhớ trình tự: Tây Nguyên (tháng 3, mở đầu) → Huế – Đà Nẵng (cuối tháng 3) → Hồ Chí Minh (cuối tháng 4, quyết chiến chiến lược).",
    [(r"Sắp xếp: (1) giải phóng Đà Nẵng; (2) chiến thắng Buôn Ma Thuột; (3) giải phóng Sài Gòn; (4) giải phóng Huế.", [
      r"(2) 10/3/1975; (4) 26/3/1975; (1) 29/3/1975; (3) 30/4/1975.",
      r"Vậy thứ tự là (2) → (4) → (1) → (3)."])]),
   (r"So sánh Hiệp định Giơ-ne-vơ (1954) và Hiệp định Pa-ri (1973)", r"Đặt hai hiệp định cạnh nhau theo: đối tượng kí, nội dung về quyền dân tộc, việc rút quân, vấn đề lãnh thổ – chính trị.",
    [(r"Nêu điểm giống và khác cơ bản giữa Hiệp định Giơ-ne-vơ và Hiệp định Pa-ri.", [
      r"Giống: đều công nhận các quyền dân tộc cơ bản (độc lập, chủ quyền, thống nhất, toàn vẹn lãnh thổ); quân xâm lược phải rút; là kết quả của thắng lợi quân sự trên chiến trường.",
      r"Khác: Giơ-ne-vơ có tập kết, chuyển quân và chia hai miền tạm thời theo vĩ tuyến 17; Pa-ri chỉ quân Mỹ, đồng minh rút, quân đội cách mạng vẫn ở lại miền Nam, không có vùng tập kết.",
      r"Pa-ri do Việt Nam trực tiếp đàm phán với Mỹ, ít chịu chi phối của nước lớn hơn Giơ-ne-vơ.",
      r"Vậy Hiệp định Pa-ri tạo thế có lợi hơn, tạo điều kiện để ta tiến lên giải phóng hoàn toàn miền Nam."])]),
  ]),
 U(r"Bài 9. Đấu tranh bảo vệ Tổ quốc từ sau tháng 4 năm 1975 đến nay", [
   r"<b>Chiến tranh bảo vệ Tổ quốc ở biên giới Tây Nam</b>: ngay sau năm 1975, tập đoàn Pôn Pốt (Khơ-me Đỏ) nhiều lần xâm phạm lãnh thổ (Phú Quốc, Thổ Chu từ 5/1975), tàn sát dân thường ở An Giang (Ba Chúc, 4/1978)… Ngày <b>22/12/1978</b> Pôn Pốt huy động 19 sư đoàn tấn công Tây Ninh. Quân dân ta phản công, truy kích; theo đề nghị của Mặt trận Đoàn kết dân tộc cứu nước Cam-pu-chia, quân tình nguyện Việt Nam giúp nhân dân Cam-pu-chia giải phóng Phnôm Pênh (<b>7/1/1979</b>), cứu nhân dân nước bạn khỏi họa diệt chủng.",
   r"<b>Chiến tranh bảo vệ Tổ quốc ở biên giới phía Bắc</b>: ngày <b>17/2/1979</b> quân Trung Quốc tấn công dọc tuyến biên giới 6 tỉnh từ Phong Thổ (Lai Châu) đến Móng Cái (Quảng Ninh). Quân dân ta chiến đấu anh dũng; ngày 5/3/1979 Trung Quốc tuyên bố rút quân (hoàn tất 18/3/1979). Xung đột còn kéo dài nhiều năm ở biên giới, ác liệt nhất ở Vị Xuyên (Hà Giang, 1984 – 1989). Năm 1991 hai nước bình thường hóa quan hệ; năm 1999 kí Hiệp ước biên giới trên đất liền.",
   r"<b>Bảo vệ chủ quyền ở Biển Đông</b>: tháng 1/1974 Trung Quốc dùng vũ lực đánh chiếm quần đảo Hoàng Sa (khi đó do Việt Nam Cộng hòa quản lí); ngày <b>14/3/1988</b> Trung Quốc đánh chiếm đảo Gạc Ma (quần đảo Trường Sa), 64 chiến sĩ hải quân Việt Nam hi sinh. Việt Nam kiên trì đấu tranh bằng biện pháp hòa bình trên cơ sở luật pháp quốc tế (UNCLOS 1982), đồng thời xây dựng lực lượng, bảo vệ chủ quyền trên thực địa.",
   r"<b>Bài học lịch sử</b> từ các cuộc chiến tranh giải phóng và bảo vệ Tổ quốc: (1) Đảng lãnh đạo với đường lối đúng đắn, sáng tạo; (2) phát huy sức mạnh <b>khối đại đoàn kết toàn dân tộc</b>, chiến tranh nhân dân; (3) kết hợp sức mạnh dân tộc với sức mạnh thời đại, tranh thủ ủng hộ quốc tế; (4) kết hợp đấu tranh quân sự, chính trị, ngoại giao; (5) xây dựng nền quốc phòng toàn dân, giữ vững độc lập, chủ quyền ngay từ thời bình.",
  ], S(420, 150, table(10, 10, [["Hướng", "Thời gian", "Sự kiện chính"], ["Tây Nam", "22/12/1978", "Pôn Pốt tấn công Tây Ninh"], ["", "7/1/1979", "giải phóng Phnôm Pênh"], ["Phía Bắc", "17/2/1979", "Trung Quốc tấn công 6 tỉnh"], ["Biển Đông", "14/3/1988", "sự kiện Gạc Ma (Trường Sa)"]], [90, 100, 210], rh=24)
     + T(210, 144, "Bảo vệ vững chắc độc lập, chủ quyền, toàn vẹn lãnh thổ", "t sm a"), cap="Các cuộc đấu tranh bảo vệ Tổ quốc sau 1975"),
  [(r"Vận dụng bài học lịch sử vào hiện nay", r"Nêu bài học → liên hệ với nhiệm vụ bảo vệ Tổ quốc hiện nay → trách nhiệm của công dân, học sinh.",
    [(r"Bài học «kết hợp sức mạnh dân tộc với sức mạnh thời đại» được vận dụng thế nào trong bảo vệ chủ quyền biển đảo hiện nay?", [
      r"Sức mạnh dân tộc: đoàn kết toàn dân, phát triển kinh tế biển, xây dựng lực lượng hải quân, cảnh sát biển, dân quân biển.",
      r"Sức mạnh thời đại: dựa vào luật pháp quốc tế (UNCLOS 1982), tranh thủ sự ủng hộ của các nước, ASEAN, Liên hợp quốc.",
      r"Kết hợp kiên quyết bảo vệ chủ quyền với giải quyết tranh chấp bằng biện pháp hòa bình.",
      r"Vậy bài học được vận dụng bằng cách phát huy nội lực, đồng thời dựa vào luật pháp và dư luận quốc tế để bảo vệ chủ quyền."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 4 =====================
CH(r"Chủ đề 4. Công cuộc Đổi mới ở Việt Nam từ năm 1986 đến nay", [
  r"Bối cảnh: khủng hoảng kinh tế – xã hội cuối những năm 70 – đầu 80; Đại hội VI (12/1986) đề ra đường lối Đổi mới toàn diện, lấy đổi mới kinh tế làm trọng tâm.",
  r"Các giai đoạn: 1986 – 1995, 1996 – 2006, 2006 đến nay; nội dung đổi mới về kinh tế, chính trị, văn hóa – xã hội, đối ngoại.",
  r"Thành tựu cơ bản và bài học kinh nghiệm của công cuộc Đổi mới.",
 ], [
 U(r"Bài 10. Khái quát về công cuộc Đổi mới từ năm 1986 đến nay", [
   r"<b>Bối cảnh</b>: sau năm 1975, việc duy trì quá lâu cơ chế kế hoạch hóa tập trung, quan liêu, bao cấp cùng với hậu quả chiến tranh, bao vây cấm vận ⇒ đất nước lâm vào <b>khủng hoảng kinh tế – xã hội</b> (lạm phát năm 1986 lên tới 774,7%, thiếu lương thực). Những bước thử nghiệm: Chỉ thị 100 (1/1981) về khoán sản phẩm đến nhóm và người lao động; cải cách giá – lương – tiền (1985) không thành công. Thế giới: cách mạng khoa học – công nghệ, xu thế hòa dịu; Liên Xô, Trung Quốc cải tổ, cải cách.",
   r"<b>Đại hội đại biểu toàn quốc lần thứ VI</b> của Đảng (<b>12/1986</b>) đề ra đường lối Đổi mới <b>toàn diện</b>, lấy <b>đổi mới kinh tế làm trọng tâm</b>: xóa bỏ cơ chế tập trung, bao cấp, chuyển sang hạch toán kinh doanh; phát triển kinh tế hàng hóa nhiều thành phần; thực hiện ba chương trình kinh tế lớn: lương thực – thực phẩm, hàng tiêu dùng, hàng xuất khẩu. Đổi mới không phải thay đổi mục tiêu chủ nghĩa xã hội mà làm cho mục tiêu ấy được thực hiện có hiệu quả hơn.",
   r"<b>Các giai đoạn</b>: (1) <b>1986 – 1995</b>: khởi đầu, hình thành đường lối; Nghị quyết 10 của Bộ Chính trị (4/1988 – «khoán 10») giao ruộng đất lâu dài cho hộ nông dân; Đại hội VII (6/1991) thông qua <b>Cương lĩnh xây dựng đất nước trong thời kì quá độ lên chủ nghĩa xã hội</b>; Hiến pháp 1992. (2) <b>1996 – 2006</b>: đẩy mạnh công nghiệp hóa, hiện đại hóa (Đại hội VIII năm 1996); xác định mô hình <b>kinh tế thị trường định hướng xã hội chủ nghĩa</b> (Đại hội IX năm 2001). (3) <b>2006 đến nay</b>: hội nhập quốc tế sâu rộng (gia nhập WTO 11/1/2007); Cương lĩnh (bổ sung, phát triển năm 2011); Hiến pháp 2013; phát triển kinh tế tri thức, chuyển đổi số.",
   r"<b>Nội dung đổi mới</b>: kinh tế – kinh tế nhiều thành phần, cơ chế thị trường có sự quản lí của Nhà nước, mở cửa; chính trị – xây dựng Nhà nước pháp quyền xã hội chủ nghĩa của nhân dân, do nhân dân, vì nhân dân, phát huy dân chủ; văn hóa – xã hội – xây dựng nền văn hóa tiên tiến, đậm đà bản sắc dân tộc, gắn tăng trưởng với tiến bộ, công bằng xã hội; đối ngoại – độc lập, tự chủ, đa phương hóa, đa dạng hóa.",
  ], S(420, 130, boxes([("1986 – 1995", "khởi đầu Đổi mới"), ("1996 – 2006", "đẩy mạnh CNH, HĐH"), ("2006 – nay", "hội nhập sâu rộng")], W=420, y=24, h=52)
     + T(210, 104, "Mốc mở đầu: Đại hội VI (12/1986) – đổi mới toàn diện,", "t sm")
     + T(210, 120, "lấy đổi mới kinh tế làm trọng tâm", "t sm a"), cap="Ba giai đoạn của công cuộc Đổi mới"),
  [(r"Xác định nội dung đường lối Đổi mới", r"Phân biệt nội dung thuộc thời kì bao cấp (kế hoạch hóa tập trung, hai thành phần kinh tế, bao cấp giá) với nội dung đổi mới (nhiều thành phần, thị trường, hạch toán, mở cửa).",
    [(r"Nội dung nào thể hiện đường lối Đổi mới về kinh tế do Đại hội VI đề ra: (A) chỉ phát triển kinh tế quốc doanh và tập thể; (B) phát triển kinh tế hàng hóa nhiều thành phần; (C) Nhà nước định giá mọi hàng hóa?", [
      r"(A) và (C) là đặc trưng của cơ chế kế hoạch hóa tập trung, bao cấp mà Đổi mới xóa bỏ.",
      r"(B) phù hợp chủ trương phát triển nhiều thành phần kinh tế, vận hành theo cơ chế thị trường.",
      r"Vậy đáp án là (B)."])]),
   (r"Giải thích vì sao phải đổi mới", r"Nêu nguyên nhân bên trong (khủng hoảng, sai lầm cơ chế) và bên ngoài (xu thế thế giới, cải tổ ở Liên Xô, cải cách ở Trung Quốc).",
    [(r"Vì sao năm 1986 Việt Nam phải tiến hành đổi mới đất nước?", [
      r"Trong nước: khủng hoảng kinh tế – xã hội trầm trọng, lạm phát phi mã, đời sống khó khăn; nguyên nhân chủ yếu là sai lầm trong cơ chế quản lí tập trung, bao cấp và nóng vội.",
      r"Quốc tế: cách mạng khoa học – công nghệ, xu thế hòa dịu, hợp tác; các nước xã hội chủ nghĩa cải tổ, cải cách.",
      r"Những thử nghiệm (khoán 100, đổi mới ở cơ sở) cho thấy hướng đi mới có hiệu quả.",
      r"Vậy đổi mới là yêu cầu tất yếu, có ý nghĩa sống còn để đưa đất nước thoát khỏi khủng hoảng."])]),
  ]),
 U(r"Bài 11. Thành tựu cơ bản và bài học của công cuộc Đổi mới", [
   r"<b>Kinh tế</b>: ra khỏi khủng hoảng kinh tế – xã hội (khẳng định ở Đại hội VIII, 1996); lạm phát giảm từ 774,7% (1986) xuống 67,1% (1990) và 12,7% (1995); từ nước thiếu lương thực trở thành nước xuất khẩu gạo (từ 1989), nay luôn trong nhóm xuất khẩu gạo hàng đầu thế giới. Tăng trưởng nhanh nhiều năm liền; năm 2008 thoát khỏi nhóm nước thu nhập thấp, trở thành nước đang phát triển có thu nhập trung bình. Cơ cấu chuyển dịch theo hướng công nghiệp hóa; hội nhập sâu (thành viên WTO, nhiều hiệp định thương mại tự do thế hệ mới như CPTPP, EVFTA, RCEP).",
   r"<b>Chính trị</b>: giữ vững ổn định; hệ thống chính trị được đổi mới; Nhà nước pháp quyền xã hội chủ nghĩa từng bước hoàn thiện (Hiến pháp 2013); quốc phòng, an ninh được tăng cường; đấu tranh phòng, chống tham nhũng được đẩy mạnh. <b>Văn hóa – xã hội</b>: tỉ lệ hộ nghèo giảm mạnh (Việt Nam được Liên hợp quốc ghi nhận là điểm sáng về giảm nghèo); phổ cập giáo dục; tuổi thọ trung bình tăng; Chỉ số phát triển con người (HDI) cải thiện. <b>Đối ngoại</b>: phá thế bao vây cấm vận, có quan hệ ngoại giao với hầu hết các nước.",
   r"<b>Hạn chế</b>: kinh tế phát triển chưa bền vững, năng suất lao động, sức cạnh tranh còn thấp; ô nhiễm môi trường; chênh lệch giàu nghèo, vùng miền; tham nhũng, lãng phí, suy thoái tư tưởng của một bộ phận cán bộ.",
   r"<b>Bài học kinh nghiệm</b>: (1) kiên định mục tiêu độc lập dân tộc và chủ nghĩa xã hội trên nền tảng chủ nghĩa Mác – Lê-nin, tư tưởng Hồ Chí Minh; (2) đổi mới toàn diện, đồng bộ, có bước đi, hình thức, cách làm phù hợp; (3) <b>dân là gốc</b> – đổi mới vì lợi ích của nhân dân, dựa vào nhân dân; (4) phát huy sức mạnh dân tộc kết hợp với sức mạnh thời đại; (5) nâng cao năng lực lãnh đạo, sức chiến đấu của Đảng.",
  ], S(420, 180, T(210, 16, "Lạm phát ở Việt Nam (%) – giảm mạnh sau Đổi mới", "t sm b")
     + bars(50, 150, 340, 110, [774.7, 67.1, 12.7], ["1986", "1990", "1995"], vmax=774.7, gap=50)
     + T(210, 172, "Đổi mới bắt đầu từ cuối năm 1986", "t sm g"), cap="Kiểm soát lạm phát – một thành tựu lớn thời kì đầu Đổi mới"),
  [(r"Phân tích thành tựu Đổi mới qua số liệu", r"Đọc số liệu → so sánh trước – sau → rút ra nhận xét → giải thích nguyên nhân.",
    [(r"Lạm phát ở Việt Nam năm 1986 là 774,7%, năm 1995 là 12,7%. Nhận xét và giải thích.", [
      r"Lạm phát giảm khoảng $774{,}7 : 12{,}7 \approx 61$ lần trong 9 năm.",
      r"Nguyên nhân: xóa bỏ bao cấp giá, chuyển sang cơ chế thị trường; phát triển sản xuất nhiều thành phần; chính sách tiền tệ chặt chẽ (lãi suất thực dương, từ 1989).",
      r"Vậy chính sách Đổi mới đã đẩy lùi lạm phát phi mã, góp phần đưa đất nước ra khỏi khủng hoảng."])]),
   (r"Nhận diện bài học kinh nghiệm", r"Đối chiếu tình huống với 5 bài học: kiên định mục tiêu; đổi mới đồng bộ, phù hợp; dân là gốc; kết hợp sức mạnh dân tộc – thời đại; xây dựng Đảng.",
    [(r"Việc nhiều chính sách (như khoán 10) xuất phát từ sáng kiến của nông dân và thực tiễn cơ sở thể hiện bài học nào?", [
      r"Sáng kiến đến từ quần chúng, Đảng tổng kết thực tiễn rồi nâng lên thành chủ trương.",
      r"Chính sách hướng tới lợi ích thiết thực của người nông dân nên được ủng hộ, phát huy hiệu quả.",
      r"Vậy đó là bài học «lấy dân làm gốc»."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 5 =====================
CH(r"Chủ đề 5. Lịch sử đối ngoại của Việt Nam thời cận – hiện đại", [
  r"Đối ngoại trong đấu tranh giành độc lập (đầu thế kỉ XX – 1945): Phan Bội Châu, Phan Châu Trinh, Nguyễn Ái Quốc, Đảng Cộng sản Đông Dương.",
  r"Đối ngoại trong kháng chiến chống Pháp và chống Mỹ (1945 – 1975): Hiệp định Sơ bộ 1946, Hội nghị Giơ-ne-vơ 1954, Hội nghị Pa-ri 1968 – 1973.",
  r"Đối ngoại từ 1975 đến nay: gia nhập Liên hợp quốc (1977), bình thường hóa với Trung Quốc (1991), Mỹ (1995), gia nhập ASEAN (1995), APEC (1998), WTO (2007).",
 ], [
 U(r"Bài 12. Hoạt động đối ngoại của Việt Nam trong đấu tranh giành độc lập dân tộc (đầu thế kỉ XX đến năm 1945)", [
   r"<b>Phan Bội Châu</b>: chủ trương dựa vào Nhật Bản để đánh Pháp; lập Hội Duy tân (1904), tổ chức <b>phong trào Đông du</b> (1905 – 1908) đưa thanh niên sang Nhật học; khi Nhật cấu kết với Pháp trục xuất du học sinh, ông sang Trung Quốc, chịu ảnh hưởng Cách mạng Tân Hợi, lập <b>Việt Nam Quang phục hội</b> (1912). Ông còn liên hệ với các nhà cách mạng Trung Quốc, Nhật Bản, Triều Tiên, Ấn Độ. <b>Phan Châu Trinh</b>: sang Pháp (1911), dựa vào Pháp để cải cách, viết thư, kiến nghị gửi chính phủ Pháp, tố cáo chế độ thuộc địa.",
   r"<b>Nguyễn Ái Quốc (1911 – 1930)</b>: ra đi tìm đường cứu nước (5/6/1911), qua nhiều nước; năm 1919 thay mặt những người Việt Nam yêu nước gửi <b>Bản yêu sách của nhân dân An Nam</b> (8 điểm) tới Hội nghị Véc-xai (18/6/1919); đọc Sơ thảo lần thứ nhất những luận cương về vấn đề dân tộc và thuộc địa của Lê-nin (7/1920); tại Đại hội Tua (12/1920) bỏ phiếu tán thành gia nhập Quốc tế Cộng sản, tham gia sáng lập Đảng Cộng sản Pháp; lập Hội Liên hiệp thuộc địa (1921), ra báo «Người cùng khổ» (1922); sang Liên Xô (1923) dự Hội nghị Quốc tế Nông dân, Đại hội V Quốc tế Cộng sản (1924); về Quảng Châu (11/1924) lập Hội Việt Nam Cách mạng Thanh niên (6/1925), tham gia lập Hội Liên hiệp các dân tộc bị áp bức ở Á Đông (1925).",
   r"<b>Đảng Cộng sản Đông Dương (1930 – 1945)</b>: Đảng là bộ phận của phong trào cộng sản quốc tế; năm 1931 được Quốc tế Cộng sản công nhận là chi bộ độc lập; đoàn đại biểu do Lê Hồng Phong dẫn đầu dự Đại hội VII Quốc tế Cộng sản (1935); phối hợp với Đảng Cộng sản Pháp, Mặt trận Nhân dân Pháp (1936 – 1939). Thời kì 1939 – 1945: Mặt trận Việt Minh chủ trương đứng về phe Đồng minh chống phát xít; Nguyễn Ái Quốc sang Trung Quốc tìm sự ủng hộ (8/1942, bị chính quyền Tưởng bắt giam); năm 1945 Việt Minh hợp tác với cơ quan tình báo chiến lược Mỹ (OSS) chống Nhật.",
   r"<b>Ý nghĩa</b>: đưa cách mạng Việt Nam gắn với phong trào cách mạng thế giới; tranh thủ sự ủng hộ quốc tế; truyền bá chủ nghĩa Mác – Lê-nin vào Việt Nam; chuẩn bị về tư tưởng, tổ chức cho thành lập Đảng và cho thắng lợi của Cách mạng tháng Tám. <b>Lưu ý</b>: hướng đối ngoại của Phan Bội Châu (dựa vào Nhật) và Phan Châu Trinh (dựa vào Pháp) đều không thành công vì trông chờ vào chính các nước đế quốc.",
  ], S(420, 130, tla([("1905", "Đông du"), ("1912", "VN Quang phục hội"), ("6/1919", "Yêu sách 8 điểm"), ("12/1920", "Đại hội Tua"), ("6/1925", "Thanh niên"), ("1935", "Đại hội VII QTCS")], W=420, y=40)
     + T(210, 124, "Từ dựa vào nước ngoài đến gắn với phong trào cách mạng thế giới", "t sm a"), cap="Một số hoạt động đối ngoại tiêu biểu (1905 – 1945)"),
  [(r"So sánh khuynh hướng đối ngoại của các nhà yêu nước", r"Xét: dựa vào lực lượng nào, phương pháp, kết quả; giải thích vì sao thành công hay thất bại.",
    [(r"Điểm khác nhau cơ bản giữa hoạt động đối ngoại của Nguyễn Ái Quốc với Phan Bội Châu là gì?", [
      r"Phan Bội Châu cầu viện Nhật Bản – một nước đế quốc – với hi vọng «đồng văn, đồng chủng», nên bị Nhật trục xuất khi Nhật – Pháp cấu kết.",
      r"Nguyễn Ái Quốc gắn cách mạng Việt Nam với phong trào cộng sản và công nhân quốc tế, với các dân tộc bị áp bức, tìm ra con đường cách mạng vô sản.",
      r"Vậy khác nhau ở chỗ: Phan Bội Châu dựa vào đế quốc để đánh đế quốc, còn Nguyễn Ái Quốc dựa vào lực lượng cách mạng thế giới."])]),
  ]),
 U(r"Bài 13. Hoạt động đối ngoại của Việt Nam trong kháng chiến chống Pháp và chống Mỹ (1945 – 1975)", [
   r"<b>1945 – 1946</b>: thực hiện sách lược mềm dẻo – hòa hoãn với quân Trung Hoa Dân quốc ở miền Bắc (nhượng một số quyền lợi kinh tế, 70 ghế Quốc hội không qua bầu cử cho Việt Quốc, Việt Cách); sau đó hòa hoãn với Pháp: <b>Hiệp định Sơ bộ</b> (6/3/1946), Hội nghị Phông-ten-nơ-blô (7 – 9/1946), <b>Tạm ước</b> (14/9/1946). Chủ tịch Hồ Chí Minh thăm nước Pháp (1946) để tranh thủ dư luận.",
   r"<b>1946 – 1954</b>: năm 1950 Trung Quốc (18/1), Liên Xô (30/1) và các nước dân chủ nhân dân công nhận, đặt quan hệ ngoại giao với Việt Nam Dân chủ Cộng hòa ⇒ phá thế bao vây. Thành lập liên minh nhân dân Việt – Miên – Lào (3/1951). Tại <b>Hội nghị Giơ-ne-vơ</b> (8/5 – 21/7/1954), đoàn Việt Nam do Phạm Văn Đồng dẫn đầu đấu tranh để các nước công nhận các quyền dân tộc cơ bản của ba nước Đông Dương. Hạn chế: chịu tác động của các nước lớn nên phải chấp nhận giới tuyến tạm thời ở vĩ tuyến 17.",
   r"<b>1954 – 1975</b>: tranh thủ sự giúp đỡ to lớn của Liên Xô, Trung Quốc và các nước xã hội chủ nghĩa; đoàn kết với Lào, Cam-pu-chia; phong trào nhân dân thế giới, kể cả nhân dân Mỹ, phản đối chiến tranh. Từ 1967 ngoại giao trở thành một mặt trận: «vừa đánh vừa đàm». <b>Hội nghị Pa-ri</b>: bắt đầu 13/5/1968 (Việt Nam Dân chủ Cộng hòa – Mỹ), từ 25/1/1969 là hội nghị bốn bên; Lê Đức Thọ, Xuân Thủy, Nguyễn Thị Bình là những gương mặt tiêu biểu; ngày 27/1/1973 Hiệp định được kí kết.",
   r"<b>Ý nghĩa và đặc điểm</b>: ngoại giao phục vụ kháng chiến – tranh thủ sự ủng hộ quốc tế, lợi dụng mâu thuẫn trong hàng ngũ kẻ thù, kết hợp với thắng lợi quân sự trên chiến trường («đánh là chủ yếu, đàm là hỗ trợ», kết quả trên bàn đàm phán phụ thuộc kết quả trên chiến trường). Hình thành <b>mặt trận nhân dân thế giới</b> ủng hộ Việt Nam – một trong những nhân tố góp phần quan trọng vào thắng lợi.",
  ], S(420, 130, two("Hội nghị Giơ-ne-vơ", "8/5 – 21/7/1954", "chín bên tham dự", "Hội nghị Pa-ri", "13/5/1968 – 27/1/1973", "VN trực tiếp đàm phán với Mỹ", W=420)
     + T(210, 116, "Ngoại giao gắn với thắng lợi quân sự trên chiến trường", "t sm a"), cap="Hai hội nghị ngoại giao lớn trong kháng chiến"),
  [(r"Phân tích mối quan hệ quân sự – ngoại giao", r"Gắn mỗi bước ngoại giao với thắng lợi quân sự trước đó: Điện Biên Phủ → Giơ-ne-vơ; Mậu Thân 1968 → mở đàm phán Pa-ri; Điện Biên Phủ trên không 1972 → kí Hiệp định Pa-ri.",
    [(r"Vì sao Mỹ phải kí Hiệp định Pa-ri tháng 1/1973?", [
      r"Thắng lợi của cuộc Tiến công chiến lược 1972 ở miền Nam làm «Việt Nam hóa chiến tranh» bị giáng đòn nặng.",
      r"Cuộc tập kích bằng B-52 vào Hà Nội, Hải Phòng (12/1972) bị đánh bại trong trận «Điện Biên Phủ trên không».",
      r"Dư luận Mỹ và thế giới phản đối chiến tranh mạnh mẽ.",
      r"Vậy thắng lợi quân sự kết hợp với đấu tranh ngoại giao, sức ép dư luận đã buộc Mỹ phải kí Hiệp định Pa-ri."])]),
   (r"Đánh giá sách lược hòa hoãn 1945 – 1946", r"Nêu đối tượng hòa hoãn → mục đích → kết quả.",
    [(r"Nêu kết quả của chủ trương hòa với Pháp để đuổi quân Trung Hoa Dân quốc (1946).", [
      r"Quân Trung Hoa Dân quốc cùng tay sai phải rút khỏi miền Bắc.",
      r"Tránh được cuộc chiến đấu bất lợi cùng lúc với nhiều kẻ thù; có thêm thời gian củng cố chính quyền, chuẩn bị kháng chiến.",
      r"Vậy sách lược hòa hoãn đã giúp bảo vệ chính quyền cách mạng non trẻ trong tình thế «ngàn cân treo sợi tóc»."])]),
  ]),
 U(r"Bài 14. Hoạt động đối ngoại của Việt Nam từ năm 1975 đến nay", [
   r"<b>1975 – 1985</b>: thiết lập quan hệ ngoại giao với nhiều nước; gia nhập <b>Liên hợp quốc</b> (20/9/1977); tham gia Hội đồng Tương trợ kinh tế – SEV (6/1978); kí Hiệp ước Hữu nghị và Hợp tác với Liên Xô (11/1978). Do vấn đề Cam-pu-chia, Việt Nam bị một số nước bao vây, cấm vận; quan hệ với Trung Quốc và một số nước ASEAN căng thẳng.",
   r"<b>1986 – 1995</b>: đối ngoại theo đường lối Đổi mới – «Việt Nam muốn là bạn với tất cả các nước trong cộng đồng thế giới» (Đại hội VII). Rút quân tình nguyện khỏi Cam-pu-chia (1989), tham gia giải quyết vấn đề Cam-pu-chia (Hiệp định Pa-ri về Cam-pu-chia, 10/1991); <b>bình thường hóa quan hệ với Trung Quốc</b> (11/1991); bình thường hóa với <b>Mỹ</b> (11/7/1995); gia nhập <b>ASEAN</b> (28/7/1995) ⇒ phá thế bị bao vây, cấm vận.",
   r"<b>1996 đến nay</b>: hội nhập quốc tế sâu rộng – thành viên sáng lập ASEM (1996), gia nhập <b>APEC</b> (11/1998), <b>WTO</b> (11/1/2007); Ủy viên không thường trực Hội đồng Bảo an Liên hợp quốc (2008 – 2009, 2020 – 2021); đăng cai Hội nghị cấp cao APEC (2006, 2017), Chủ tịch ASEAN (2010, 2020). Thiết lập quan hệ đối tác chiến lược, đối tác chiến lược toàn diện với nhiều nước (Trung Quốc 2008, Nga 2012, Ấn Độ 2016, Hàn Quốc 2022, Mỹ và Nhật Bản 2023…); có quan hệ ngoại giao với khoảng 190 quốc gia.",
   r"<b>Đường lối đối ngoại hiện nay</b>: độc lập, tự chủ, hòa bình, hữu nghị, hợp tác và phát triển; đa phương hóa, đa dạng hóa quan hệ; chủ động, tích cực hội nhập quốc tế toàn diện; bảo đảm cao nhất lợi ích quốc gia – dân tộc trên cơ sở luật pháp quốc tế. Chính sách quốc phòng «bốn không»: không tham gia liên minh quân sự; không liên kết với nước này để chống nước kia; không cho nước ngoài đặt căn cứ quân sự hoặc sử dụng lãnh thổ để chống lại nước khác; không sử dụng vũ lực hoặc đe dọa sử dụng vũ lực trong quan hệ quốc tế.",
  ], S(420, 130, tla([("9/1977", "Liên hợp quốc"), ("11/1991", "BTH với TQ"), ("7/1995", "BTH với Mỹ"), ("7/1995", "vào ASEAN"), ("11/1998", "vào APEC"), ("1/2007", "vào WTO")], W=420, y=40)
     + T(210, 124, "BTH: bình thường hóa quan hệ ngoại giao", "t sm g"), cap="Các mốc hội nhập quốc tế của Việt Nam"),
  [(r"Sắp xếp các mốc hội nhập", r"Nhớ theo cặp: 1977 Liên hợp quốc; 1991 Trung Quốc; 1995 Mỹ và ASEAN; 1998 APEC; 2007 WTO.",
    [(r"Sắp xếp: (1) Việt Nam gia nhập WTO; (2) gia nhập ASEAN; (3) gia nhập Liên hợp quốc; (4) gia nhập APEC.", [
      r"(3) 1977; (2) 1995; (4) 1998; (1) 2007.",
      r"Vậy thứ tự là (3) → (2) → (4) → (1)."])]),
   (r"Đánh giá ý nghĩa sự kiện đối ngoại", r"Xét tác động: chính trị – an ninh (vị thế, môi trường hòa bình), kinh tế (thị trường, vốn), hội nhập.",
    [(r"Vì sao năm 1995 được xem là mốc quan trọng trong lịch sử đối ngoại của Việt Nam?", [
      r"Tháng 7/1995, Việt Nam và Mỹ bình thường hóa quan hệ ngoại giao – chấm dứt tình trạng thù địch, mở ra hợp tác.",
      r"Cùng tháng, Việt Nam gia nhập ASEAN – hòa nhập vào khu vực, tạo môi trường hòa bình, ổn định.",
      r"Hai sự kiện đánh dấu Việt Nam phá thế bị bao vây, cấm vận, mở ra thời kì hội nhập sâu rộng.",
      r"Vậy năm 1995 là bước ngoặt đưa Việt Nam chủ động hội nhập khu vực và thế giới."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 6 =====================
CH(r"Chủ đề 6. Hồ Chí Minh trong lịch sử Việt Nam", [
  r"Cuộc đời và sự nghiệp của Hồ Chí Minh (19/5/1890 – 2/9/1969): các giai đoạn hoạt động; UNESCO tôn vinh là Anh hùng giải phóng dân tộc, Nhà văn hóa kiệt xuất (1987).",
  r"Hồ Chí Minh – Anh hùng giải phóng dân tộc: tìm ra con đường cứu nước, sáng lập Đảng, lãnh đạo Cách mạng tháng Tám, kháng chiến chống Pháp, chống Mỹ.",
  r"Dấu ấn Hồ Chí Minh trong lòng nhân dân thế giới và Việt Nam; học tập và làm theo tư tưởng, đạo đức, phong cách Hồ Chí Minh.",
 ], [
 U(r"Bài 15. Khái quát về cuộc đời và sự nghiệp của Hồ Chí Minh", [
   r"<b>Thời niên thiếu (1890 – 1911)</b>: Hồ Chí Minh sinh ngày <b>19/5/1890</b> tại làng Kim Liên (Nam Đàn, Nghệ An), tên khi nhỏ là Nguyễn Sinh Cung, khi đi học là Nguyễn Tất Thành; cha là cụ Phó bảng Nguyễn Sinh Sắc, mẹ là bà Hoàng Thị Loan. Người lớn lên trong gia đình nhà nho yêu nước, trên quê hương giàu truyền thống đấu tranh; học ở Trường Quốc học Huế, dạy học ở Trường Dục Thanh (Phan Thiết). Chứng kiến thất bại của các phong trào yêu nước, Người quyết định sang phương Tây tìm đường cứu nước.",
   r"<b>1911 – 1930</b>: ngày <b>5/6/1911</b> rời bến Nhà Rồng (Sài Gòn); qua nhiều nước châu Âu, châu Phi, châu Mỹ; năm 1919 lấy tên <b>Nguyễn Ái Quốc</b>, gửi Bản yêu sách tới Hội nghị Véc-xai; năm 1920 đọc Luận cương của Lê-nin, tìm thấy con đường cứu nước – <b>con đường cách mạng vô sản</b>; chuẩn bị về tư tưởng, chính trị, tổ chức; chủ trì Hội nghị hợp nhất các tổ chức cộng sản (đầu năm 1930, Hương Cảng) thành lập <b>Đảng Cộng sản Việt Nam</b> (ngày 3/2/1930 được lấy làm ngày thành lập Đảng).",
   r"<b>1930 – 1945</b>: hoạt động trong phong trào cộng sản quốc tế; bị chính quyền Anh bắt ở Hồng Kông (6/1931); học tập, nghiên cứu ở Liên Xô. Ngày <b>28/1/1941</b> về nước (Pác Bó, Cao Bằng); chủ trì Hội nghị Trung ương 8 (5/1941), thành lập Mặt trận Việt Minh; năm 1942 lấy tên <b>Hồ Chí Minh</b>; lãnh đạo Tổng khởi nghĩa tháng Tám, đọc Tuyên ngôn Độc lập (2/9/1945). <b>1945 – 1969</b>: Chủ tịch nước Việt Nam Dân chủ Cộng hòa, Chủ tịch Đảng (từ 1951); lãnh đạo kháng chiến chống Pháp, chống Mỹ và xây dựng chủ nghĩa xã hội ở miền Bắc. Người qua đời ngày <b>2/9/1969</b>, để lại bản <b>Di chúc</b> thiêng liêng.",
   r"<b>Tôn vinh</b>: năm <b>1987</b>, khóa họp lần thứ 24 Đại hội đồng UNESCO thông qua nghị quyết tôn vinh Chủ tịch Hồ Chí Minh là «<b>Anh hùng giải phóng dân tộc và Nhà văn hóa kiệt xuất</b> của Việt Nam», khuyến nghị các nước kỉ niệm 100 năm ngày sinh của Người (1990). Tác phẩm tiêu biểu: «Bản án chế độ thực dân Pháp» (1925), «Đường Kách mệnh» (1927), «Nhật kí trong tù» (1942 – 1943), Tuyên ngôn Độc lập (1945).",
  ], S(420, 130, tla([("19/5/1890", "sinh ở Kim Liên"), ("5/6/1911", "ra đi tìm đường"), ("7/1920", "Luận cương Lê-nin"), ("đầu 1930", "lập Đảng"), ("28/1/1941", "về nước"), ("2/9/1969", "qua đời")], W=420, y=40)
     + T(210, 124, "1987: UNESCO tôn vinh Anh hùng giải phóng dân tộc, Nhà văn hóa kiệt xuất", "t sm a"), cap="Các mốc chính trong cuộc đời Hồ Chí Minh"),
  [(r"Xác định giai đoạn hoạt động của Hồ Chí Minh", r"Chia các giai đoạn: 1890 – 1911 (niên thiếu); 1911 – 1920 (tìm đường cứu nước); 1920 – 1930 (chuẩn bị thành lập Đảng); 1930 – 1945 (lãnh đạo đấu tranh giành độc lập); 1945 – 1969 (lãnh đạo kháng chiến, kiến quốc).",
    [(r"Sự kiện Nguyễn Ái Quốc đọc Sơ thảo luận cương của Lê-nin (7/1920) có ý nghĩa gì với giai đoạn hoạt động của Người?", [
      r"Sự kiện kết thúc quá trình tìm tòi (1911 – 1920): Người tìm thấy con đường cứu nước đúng đắn – con đường cách mạng vô sản.",
      r"Từ đó Người chuyển sang giai đoạn truyền bá chủ nghĩa Mác – Lê-nin, chuẩn bị cho việc thành lập Đảng (1920 – 1930).",
      r"Vậy đây là mốc chuyển giai đoạn, đánh dấu bước ngoặt từ chủ nghĩa yêu nước đến chủ nghĩa Mác – Lê-nin."])]),
  ]),
 U(r"Bài 16. Hồ Chí Minh – Anh hùng giải phóng dân tộc", [
   r"<b>Tìm ra con đường cứu nước</b>: khác các bậc tiền bối sang phương Đông, Người sang phương Tây – nơi có tư tưởng tự do, dân chủ – để tìm hiểu kẻ thù; kết hợp lao động, học tập, hoạt động. Người khẳng định: «Muốn cứu nước và giải phóng dân tộc không có con đường nào khác con đường cách mạng vô sản» – gắn độc lập dân tộc với chủ nghĩa xã hội, gắn cách mạng Việt Nam với cách mạng thế giới. Đây là cống hiến đầu tiên, giải quyết cuộc khủng hoảng về đường lối cứu nước.",
   r"<b>Sáng lập Đảng</b>: truyền bá chủ nghĩa Mác – Lê-nin qua báo «Thanh niên», tác phẩm «Đường Kách mệnh»; lập Hội Việt Nam Cách mạng Thanh niên (1925), mở lớp huấn luyện cán bộ. Chủ trì Hội nghị hợp nhất, thông qua <b>Cương lĩnh chính trị đầu tiên</b> (Chánh cương vắn tắt, Sách lược vắn tắt…) xác định đường lối cách mạng dân tộc dân chủ đi tới xã hội cộng sản.",
   r"<b>Lãnh đạo giành và giữ độc lập</b>: chủ trì Hội nghị Trung ương 8 (5/1941) đặt nhiệm vụ giải phóng dân tộc lên hàng đầu, lập Mặt trận Việt Minh; chỉ thị thành lập Đội Việt Nam Tuyên truyền Giải phóng quân (22/12/1944); chớp thời cơ lãnh đạo Tổng khởi nghĩa tháng Tám thành công; đề ra đường lối kháng chiến chống Pháp «toàn dân, toàn diện, trường kì, tự lực cánh sinh»; lãnh đạo kháng chiến chống Mỹ với chân lí «<b>Không có gì quý hơn độc lập, tự do</b>» (7/1966).",
   r"<b>Ý nghĩa</b>: Hồ Chí Minh là người đặt nền móng và lãnh đạo cuộc đấu tranh giải phóng dân tộc của Việt Nam đến những thắng lợi to lớn; tư tưởng về giải phóng dân tộc của Người còn cổ vũ các dân tộc thuộc địa ở châu Á, châu Phi, Mỹ La-tinh đứng lên đấu tranh. <b>Lưu ý</b>: «Anh hùng giải phóng dân tộc» gắn với sự nghiệp đấu tranh giành, giữ độc lập; «Nhà văn hóa kiệt xuất» gắn với tư tưởng, đạo đức, tác phẩm, phong cách văn hóa.",
  ], S(420, 150, tree("Cống hiến của Hồ Chí Minh", [("Con đường", "cách mạng", "vô sản"), ("Sáng lập", "Đảng Cộng sản", "Việt Nam"), ("Cách mạng", "tháng Tám", "1945"), ("Lãnh đạo", "kháng chiến", "1945 – 1969")], W=420, rw=220), cap="Những cống hiến tiêu biểu với sự nghiệp giải phóng dân tộc"),
  [(r"Phân tích cống hiến của Hồ Chí Minh", r"Nêu cống hiến → hoàn cảnh lịch sử (vấn đề đặt ra) → tác động, ý nghĩa.",
    [(r"Vì sao việc tìm ra con đường cứu nước là cống hiến quan trọng đầu tiên của Hồ Chí Minh?", [
      r"Đầu thế kỉ XX, các phong trào yêu nước theo khuynh hướng phong kiến và dân chủ tư sản đều thất bại ⇒ cách mạng Việt Nam khủng hoảng về đường lối.",
      r"Nguyễn Ái Quốc tìm ra con đường cách mạng vô sản, gắn độc lập dân tộc với chủ nghĩa xã hội.",
      r"Con đường đó là cơ sở để Người chuẩn bị, thành lập Đảng và dẫn đến các thắng lợi về sau.",
      r"Vậy đây là cống hiến đầu tiên, có ý nghĩa quyết định, chấm dứt khủng hoảng đường lối cứu nước."])]),
  ]),
 U(r"Bài 17. Dấu ấn Hồ Chí Minh trong lòng nhân dân thế giới và Việt Nam", [
   r"<b>Trong lòng nhân dân thế giới</b>: Hồ Chí Minh là biểu tượng của khát vọng độc lập, tự do, hòa bình. Ở nhiều nước có tượng đài, phù điêu, đài tưởng niệm, quảng trường, đường phố, công viên mang tên Người (Liên bang Nga, Cu-ba, Pháp, Ấn Độ, Mê-hi-cô, Mô-dăm-bích…); nhiều nhà lưu niệm (ở Pa-ri, Luân Đôn, U-đôn Tha-ni – Thái Lan…). Năm 1990, nhiều nước tổ chức kỉ niệm 100 năm ngày sinh Người theo khuyến nghị của UNESCO.",
   r"<b>Trong lòng nhân dân Việt Nam</b>: Lăng Chủ tịch Hồ Chí Minh ở Quảng trường Ba Đình (khánh thành 29/8/1975); Bảo tàng Hồ Chí Minh (Hà Nội, khánh thành 19/5/1990), Khu di tích Kim Liên, Pác Bó, Tân Trào, Nhà Rồng…; thành phố Sài Gòn – Gia Định mang tên <b>Thành phố Hồ Chí Minh</b> từ năm 1976. Tên Người gắn với Đường Trường Sơn – Đường Hồ Chí Minh, chiến dịch Hồ Chí Minh, Đội Thiếu niên Tiền phong Hồ Chí Minh, Đoàn Thanh niên Cộng sản Hồ Chí Minh.",
   r"<b>Giá trị trường tồn</b>: tư tưởng Hồ Chí Minh là nền tảng tư tưởng, kim chỉ nam cho hành động của Đảng và cách mạng Việt Nam; Đảng phát động học tập và làm theo tư tưởng, đạo đức, phong cách Hồ Chí Minh (Chỉ thị 05 – CT/TW năm 2016). <b>Học sinh</b> làm theo Năm điều Bác Hồ dạy thiếu niên, nhi đồng: yêu Tổ quốc, yêu đồng bào; học tập tốt, lao động tốt; đoàn kết tốt, kỉ luật tốt; giữ gìn vệ sinh thật tốt; khiêm tốn, thật thà, dũng cảm.",
  ], S(420, 140, two("Thế giới", "tượng đài, đường phố,", "nhà lưu niệm mang tên Người", "Việt Nam", "Lăng (1975), Bảo tàng (1990),", "TP. Hồ Chí Minh (1976)", W=420)
     + T(210, 116, "Học tập và làm theo tư tưởng, đạo đức, phong cách Hồ Chí Minh", "t sm a"), cap="Dấu ấn Hồ Chí Minh trong và ngoài nước"),
  [(r"Liên hệ việc học tập tấm gương Hồ Chí Minh", r"Chọn một phẩm chất (cần, kiệm, liêm, chính; yêu nước; tự học…) → dẫn chứng từ cuộc đời Người → việc làm cụ thể của bản thân.",
    [(r"Học sinh có thể học tập tinh thần tự học của Hồ Chí Minh như thế nào?", [
      r"Dẫn chứng: trên hành trình bôn ba, Người vừa lao động kiếm sống vừa tự học, thông thạo nhiều ngoại ngữ (Pháp, Anh, Trung, Nga…).",
      r"Việc làm: lập kế hoạch tự học hằng ngày, chủ động tìm tài liệu, học ngoại ngữ, đọc sách, không ngại khó.",
      r"Vậy học sinh học tập Bác bằng cách rèn thói quen tự học, kiên trì và có mục tiêu rõ ràng."])]),
   (r"Giải thích sự tôn vinh của thế giới", r"Nêu biểu hiện tôn vinh → lí do (cống hiến cho giải phóng dân tộc, văn hóa, hòa bình).",
    [(r"Vì sao nhân dân thế giới dành cho Hồ Chí Minh sự kính trọng đặc biệt?", [
      r"Người là lãnh tụ của dân tộc Việt Nam đánh thắng hai đế quốc lớn, cổ vũ phong trào giải phóng dân tộc toàn thế giới.",
      r"Người kết hợp tinh hoa văn hóa phương Đông và phương Tây, có lối sống giản dị, đức độ, trọn đời vì nước, vì dân.",
      r"Người tích cực vì hòa bình, hữu nghị giữa các dân tộc.",
      r"Vậy Hồ Chí Minh được kính trọng vì là anh hùng giải phóng dân tộc, nhà văn hóa kiệt xuất và chiến sĩ vì hòa bình."])]),
  ]),
 ]),
]
G = {"12": G12}
