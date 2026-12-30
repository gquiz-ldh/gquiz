# Sổ tay Lịch sử 11 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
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

G11 = [
# ===================== CHỦ ĐỀ 1 =====================
CH(r"Chủ đề 1. Cách mạng tư sản và sự phát triển của chủ nghĩa tư bản", [
  r"Cách mạng tư sản: tiền đề (kinh tế, chính trị, xã hội, tư tưởng), mục tiêu, nhiệm vụ, giai cấp lãnh đạo, động lực, hình thức, kết quả và ý nghĩa.",
  r"Các cuộc cách mạng tư sản tiêu biểu: Hà Lan (thế kỉ XVI), Anh (thế kỉ XVII), Bắc Mỹ (1775 – 1783), Pháp (1789 – 1794) và các cuộc cách mạng thế kỉ XIX.",
  r"Sự xác lập chủ nghĩa tư bản, chuyển sang giai đoạn đế quốc chủ nghĩa (cuối XIX – đầu XX); chủ nghĩa tư bản hiện đại: tiềm năng và hạn chế.",
 ], [
 U(r"Bài 1. Một số vấn đề chung về cách mạng tư sản", [
   r"<b>Tiền đề</b> của cách mạng tư sản: <b>kinh tế</b> – nền sản xuất tư bản chủ nghĩa ra đời và phát triển nhưng bị quan hệ sản xuất phong kiến (hoặc ách thống trị thực dân) kìm hãm; <b>chính trị</b> – chế độ quân chủ chuyên chế bảo thủ, mâu thuẫn gay gắt; <b>xã hội</b> – xuất hiện giai cấp tư sản, quý tộc mới, công nhân, mâu thuẫn giữa nhân dân với chế độ phong kiến ngày càng sâu sắc; <b>tư tưởng</b> – trào lưu Triết học Ánh sáng (Mông-te-xki-ơ, Vôn-te, Rút-xô) phê phán chế độ phong kiến, đề cao tự do, bình đẳng.",
   r"<b>Mục tiêu</b>: lật đổ chế độ phong kiến chuyên chế (hoặc ách thống trị của thực dân), thiết lập nền thống trị của giai cấp tư sản, mở đường cho chủ nghĩa tư bản phát triển. <b>Nhiệm vụ</b>: <b>dân tộc</b> (giành độc lập, thống nhất thị trường – quốc gia) và <b>dân chủ</b> (xóa bỏ đặc quyền phong kiến, đem lại quyền tự do cho nhân dân).",
   r"<b>Giai cấp lãnh đạo</b>: giai cấp tư sản (ở Anh là liên minh tư sản và quý tộc mới). <b>Động lực</b>: quần chúng nhân dân – nông dân, bình dân thành thị, thợ thủ công, công nhân… Nhân dân là lực lượng quyết định thắng lợi, đẩy cách mạng tiến lên (ví dụ chuyên chính Gia-cô-banh ở Pháp 1793 – 1794).",
   r"<b>Hình thức</b> đa dạng: chiến tranh giải phóng dân tộc (Hà Lan, Bắc Mỹ), nội chiến (Anh), cách mạng nhân dân (Pháp), đấu tranh thống nhất đất nước (I-ta-li-a, Đức), cải cách – duy tân (Nhật Bản 1868, Nga 1861). <b>Kết quả, ý nghĩa</b>: lật đổ chế độ phong kiến hoặc thực dân, xác lập chế độ tư bản chủ nghĩa – một bước tiến lớn của lịch sử; <b>hạn chế</b>: chỉ thay chế độ bóc lột phong kiến bằng chế độ bóc lột tư bản, quyền lợi của nhân dân lao động chưa được đáp ứng đầy đủ.",
  ], S(420, 140, tree("Tiền đề cách mạng tư sản", [("Kinh tế", "sản xuất TBCN", "bị kìm hãm"), ("Chính trị", "quân chủ", "chuyên chế"), ("Xã hội", "tư sản, nhân dân", "mâu thuẫn"), ("Tư tưởng", "Triết học", "Ánh sáng")], W=420, rw=200), cap="Bốn tiền đề dẫn đến cách mạng tư sản"),
  [(r"Xác định tiền đề của một cuộc cách mạng tư sản", r"Đọc dữ kiện, xếp vào một trong bốn nhóm: kinh tế – chính trị – xã hội – tư tưởng.",
    [(r"Ở Pháp trước năm 1789: (1) công trường thủ công phát triển nhưng bị thuế khóa, đo lường không thống nhất cản trở; (2) vua Lu-i XVI nắm mọi quyền lực; (3) Đẳng cấp thứ ba chịu mọi thứ thuế, không có quyền chính trị; (4) tác phẩm «Khế ước xã hội» của Rút-xô lan truyền. Xếp các dữ kiện vào tiền đề tương ứng.", [
      r"(1) nói về sản xuất ⇒ tiền đề kinh tế.",
      r"(2) nói về chế độ cai trị ⇒ tiền đề chính trị.",
      r"(3) nói về mâu thuẫn giữa các đẳng cấp ⇒ tiền đề xã hội.",
      r"(4) nói về hệ tư tưởng mới ⇒ tiền đề tư tưởng.",
      r"Vậy (1) kinh tế, (2) chính trị, (3) xã hội, (4) tư tưởng."])]),
   (r"Nhận diện hình thức cách mạng tư sản", r"Xét kẻ thù chính: thế lực ngoại bang/chính quốc ⇒ chiến tranh giải phóng; phong kiến trong nước ⇒ nội chiến/cách mạng; đất nước bị chia cắt ⇒ thống nhất; tự nhà nước tiến hành từ trên xuống ⇒ cải cách.",
    [(r"Cuộc Duy tân Minh Trị (1868) và chiến tranh giành độc lập của 13 thuộc địa Anh ở Bắc Mỹ (1775 – 1783) thuộc hình thức nào?", [
      r"Duy tân Minh Trị do chính quyền Thiên hoàng tiến hành từ trên xuống, xóa bỏ chế độ Mạc phủ, mở đường cho chủ nghĩa tư bản ⇒ hình thức cải cách.",
      r"13 thuộc địa đấu tranh chống chính quốc Anh, lập nên Hợp chúng quốc Mỹ ⇒ chiến tranh giải phóng dân tộc.",
      r"Vậy Duy tân Minh Trị là cách mạng tư sản dưới hình thức cải cách; ở Bắc Mỹ là chiến tranh giành độc lập (giải phóng dân tộc)."])]),
  ]),
 U(r"Bài 1 (tiếp). Các cuộc cách mạng tư sản tiêu biểu", [
   r"<b>Cách mạng Hà Lan</b> (thế kỉ XVI): nhân dân Nê-đéc-lan nổi dậy chống ách thống trị của Tây Ban Nha (từ 1566); năm 1581 các tỉnh miền Bắc tuyên bố độc lập, lập Cộng hòa Hà Lan; năm 1648 Tây Ban Nha phải công nhận. Đây là cuộc cách mạng tư sản <b>đầu tiên</b>, dưới hình thức chiến tranh giải phóng dân tộc.",
   r"<b>Cách mạng tư sản Anh</b> (thế kỉ XVII): nội chiến bùng nổ năm 1642 giữa quân Quốc hội và quân nhà vua; năm 1649 vua Sác-lơ I bị xử tử, Anh thành nước cộng hòa; năm 1688 «Cách mạng Vinh quang» thiết lập chế độ <b>quân chủ lập hiến</b> (vua «trị vì nhưng không cai trị»), Tuyên ngôn Nhân quyền năm 1689 hạn chế quyền vua.",
   r"<b>Chiến tranh giành độc lập của 13 thuộc địa Anh ở Bắc Mỹ</b> (1775 – 1783): ngày 4 – 7 – 1776 thông qua <b>Tuyên ngôn Độc lập</b>; Hòa ước Véc-xai (1783) Anh công nhận độc lập; Hiến pháp 1787 lập nước cộng hòa liên bang với chế độ tổng thống. Đây vừa là chiến tranh giải phóng dân tộc, vừa là cách mạng tư sản.",
   r"<b>Cách mạng tư sản Pháp</b> (1789 – 1794): ngày 14 – 7 – 1789 quần chúng chiếm ngục Ba-xti; tháng 8 – 1789 thông qua <b>Tuyên ngôn Nhân quyền và Dân quyền</b>; tháng 9 – 1792 thành lập nền Cộng hòa thứ nhất; 1793 – 1794 chuyên chính dân chủ Gia-cô-banh đưa cách mạng lên đỉnh cao; ngày 27 – 7 – 1794 cuộc đảo chính Tecmiđo chấm dứt cách mạng. Được coi là cuộc cách mạng tư sản <b>triệt để nhất</b>, tiêu biểu nhất.",
   r"Thế kỉ XIX: cách mạng tư sản tiếp tục lan rộng – thống nhất I-ta-li-a (1859 – 1870), thống nhất Đức (1871), Nội chiến ở Mỹ (1861 – 1865) xóa bỏ chế độ nô lệ, cải cách nông nô ở Nga (1861), Duy tân Minh Trị ở Nhật Bản (1868). Chủ nghĩa tư bản thắng thế trên phạm vi thế giới.",
  ], S(420, 112, tl([("1566", "Hà Lan", "nổi dậy"), ("1642", "nội chiến", "ở Anh"), ("1688", "Cách mạng", "Vinh quang"), ("1776", "Tuyên ngôn", "Độc lập Mỹ"), ("1789", "chiếm ngục", "Ba-xti"), ("1868", "Duy tân", "Minh Trị")], W=420), cap="Trục thời gian các cuộc cách mạng tư sản tiêu biểu"),
  [(r"So sánh các cuộc cách mạng tư sản", r"Lập bảng theo tiêu chí: thời gian – kẻ thù – hình thức – lãnh đạo – kết quả, rồi rút ra điểm giống và khác.",
    [(r"So sánh cách mạng tư sản Anh (thế kỉ XVII) và cách mạng tư sản Pháp (1789 – 1794) về hình thức và kết quả.", [
      r"Hình thức: Anh là nội chiến giữa Quốc hội và nhà vua; Pháp là cách mạng của quần chúng nhân dân với nhiều cao trào.",
      r"Kết quả: Anh dừng ở chế độ quân chủ lập hiến (thỏa hiệp với quý tộc), ruộng đất của nông dân không được giải quyết; Pháp lật đổ hoàn toàn chế độ quân chủ, xóa bỏ đặc quyền phong kiến, chia ruộng đất cho nông dân (thời Gia-cô-banh).",
      r"Giống nhau: đều do tư sản lãnh đạo, nhân dân là động lực, mở đường cho chủ nghĩa tư bản phát triển.",
      r"Vậy cách mạng Anh mang tính bảo thủ, chưa triệt để; cách mạng Pháp triệt để hơn, được coi là cuộc cách mạng tư sản tiêu biểu nhất."])]),
   (r"Tính khoảng thời gian giữa các sự kiện", r"Năm sau trừ năm trước (cùng Công nguyên).",
    [(r"Từ khi nội chiến ở Anh bùng nổ (1642) đến khi quần chúng Pa-ri chiếm ngục Ba-xti (1789) là bao nhiêu năm?", [
      r"$1789 - 1642 = 147$.",
      r"Vậy hai sự kiện cách nhau 147 năm."])]),
  ]),
 U(r"Bài 2. Sự xác lập và phát triển của chủ nghĩa tư bản", [
   r"<b>Sự xác lập</b>: thắng lợi của các cuộc cách mạng tư sản và <b>Cách mạng công nghiệp</b> (khởi đầu ở Anh nửa sau thế kỉ XVIII) giúp chủ nghĩa tư bản được xác lập ở Anh, Pháp, Mỹ…; đến cuối thế kỉ XIX, chủ nghĩa tư bản trở thành hệ thống thế giới. Để có nguyên liệu, nhân công và thị trường, các nước tư bản đẩy mạnh <b>xâm lược thuộc địa</b> ở châu Á, châu Phi, Mỹ La-tinh.",
   r"Cuối thế kỉ XIX – đầu thế kỉ XX, chủ nghĩa tư bản chuyển từ giai đoạn <b>tự do cạnh tranh</b> sang giai đoạn <b>độc quyền</b> (chủ nghĩa đế quốc). Đặc điểm (theo V.I. Lê-nin): (1) tập trung sản xuất, hình thành các tổ chức độc quyền (các-ten, xanh-đi-ca, tơ-rớt); (2) tư bản ngân hàng hợp với tư bản công nghiệp thành <b>tư bản tài chính</b>; (3) <b>xuất khẩu tư bản</b> trở nên quan trọng; (4) các tổ chức độc quyền phân chia thị trường thế giới; (5) các cường quốc phân chia xong lãnh thổ thế giới.",
   r"Đặc điểm riêng: <b>Anh</b> – «chủ nghĩa đế quốc thực dân» (thuộc địa rộng nhất); <b>Pháp</b> – «chủ nghĩa đế quốc cho vay lãi»; <b>Đức</b> – «chủ nghĩa đế quốc quân phiệt, hiếu chiến»; <b>Mỹ</b> – «xứ sở của các ông vua công nghiệp» (các tơ-rớt khổng lồ). Mâu thuẫn về thuộc địa giữa các đế quốc là nguyên nhân sâu xa của Chiến tranh thế giới thứ nhất (1914 – 1918).",
   r"Lưu ý hay nhầm: «xác lập» chủ nghĩa tư bản (thế kỉ XVIII – XIX) khác với «chủ nghĩa đế quốc» (giai đoạn phát triển cao, cuối XIX – đầu XX). Không phải nước nào cũng trải qua cách mạng bằng bạo lực – Nhật Bản, Nga đi lên chủ nghĩa tư bản qua cải cách.",
  ], S(420, 110, boxes([("Cách mạng", "tư sản"), ("Tự do", "cạnh tranh"), ("Độc quyền", "đế quốc"), ("TBCN", "hiện đại")], W=420), cap="Các giai đoạn phát triển của chủ nghĩa tư bản"),
  [(r"Nhận biết đặc điểm của chủ nghĩa đế quốc", r"Đối chiếu dữ kiện với 5 đặc điểm: độc quyền – tư bản tài chính – xuất khẩu tư bản – chia thị trường – chia lãnh thổ.",
    [(r"Đầu thế kỉ XX, các ngân hàng lớn của Pháp cho các nước khác vay với lãi suất cao, đầu tư vốn ra nước ngoài nhiều hơn đầu tư trong nước. Hiện tượng này thể hiện đặc điểm nào? Vì sao chủ nghĩa đế quốc Pháp được gọi là «cho vay lãi»?", [
      r"Đưa vốn ra nước ngoài để thu lợi nhuận ⇒ đặc điểm <b>xuất khẩu tư bản</b>.",
      r"Pháp xuất khẩu tư bản chủ yếu dưới hình thức cho vay để thu lãi, thay vì đầu tư vào sản xuất.",
      r"Vậy đây là đặc điểm xuất khẩu tư bản; Pháp bị gọi là «chủ nghĩa đế quốc cho vay lãi» vì xuất khẩu tư bản chủ yếu bằng cho vay nặng lãi."])]),
   (r"Xác định đặc trưng của từng nước đế quốc", r"Gắn mỗi nước với nét nổi bật: Anh – thuộc địa; Pháp – cho vay; Đức – quân phiệt; Mỹ – tơ-rớt, «vua công nghiệp».",
    [(r"Ghép: (1) Anh, (2) Đức, (3) Mỹ với (a) quân phiệt hiếu chiến, (b) xứ sở của các ông vua công nghiệp, (c) đế quốc thực dân.", [
      r"Anh có hệ thống thuộc địa lớn nhất thế giới ⇒ (c).",
      r"Đức chạy đua vũ trang, đòi chia lại thế giới ⇒ (a).",
      r"Mỹ có các tơ-rớt khổng lồ (dầu mỏ, thép) ⇒ (b).",
      r"Vậy 1 – c, 2 – a, 3 – b."])]),
  ]),
 U(r"Bài 2 (tiếp). Chủ nghĩa tư bản hiện đại", [
   r"<b>Chủ nghĩa tư bản hiện đại</b> là giai đoạn phát triển của chủ nghĩa tư bản từ sau Chiến tranh thế giới thứ hai (1945) đến nay, gắn với cách mạng khoa học – kĩ thuật, toàn cầu hóa, vai trò điều tiết của nhà nước (chủ nghĩa tư bản độc quyền nhà nước) và các công ty xuyên quốc gia.",
   r"<b>Tiềm năng</b>: lực lượng sản xuất phát triển mạnh, đi đầu về khoa học – công nghệ (Cách mạng công nghiệp lần thứ ba, thứ tư); khả năng tự điều chỉnh để thích nghi (phúc lợi xã hội, điều tiết kinh tế); thị trường rộng, các tập đoàn xuyên quốc gia chi phối kinh tế toàn cầu; các trung tâm kinh tế lớn: Mỹ, Tây Âu (EU), Nhật Bản.",
   r"<b>Hạn chế</b>: mâu thuẫn cơ bản giữa tính xã hội hóa của sản xuất với chế độ chiếm hữu tư nhân vẫn tồn tại; khủng hoảng kinh tế chu kì (khủng hoảng năng lượng 1973, khủng hoảng tài chính toàn cầu 2008); phân hóa giàu nghèo, thất nghiệp, bất bình đẳng; ô nhiễm môi trường; chạy đua vũ trang, can thiệp vào công việc nội bộ nước khác.",
   r"Nhận xét: chủ nghĩa tư bản vẫn còn tiềm năng phát triển nhưng không khắc phục được những mâu thuẫn vốn có. Việt Nam hội nhập, học hỏi thành tựu khoa học – kĩ thuật, quản lí của các nước tư bản nhưng giữ định hướng xã hội chủ nghĩa.",
  ], S(400, 110, two("Tiềm năng", "khoa học – công nghệ", "tự điều chỉnh, thích nghi", "Hạn chế", "khủng hoảng chu kì", "phân hóa giàu nghèo", W=400), cap="Hai mặt của chủ nghĩa tư bản hiện đại"),
  [(r"Đánh giá tiềm năng và hạn chế", r"Xếp dữ kiện vào «tiềm năng» (sức sống, khả năng phát triển) hoặc «hạn chế» (mâu thuẫn, hậu quả tiêu cực).",
    [(r"Xếp các ý sau: (1) các tập đoàn công nghệ Mỹ dẫn đầu về trí tuệ nhân tạo; (2) khủng hoảng tài chính năm 2008 bắt đầu từ Mỹ lan ra toàn cầu; (3) các nước Bắc Âu xây dựng hệ thống phúc lợi xã hội cao; (4) khoảng cách giàu – nghèo ngày càng lớn.", [
      r"(1) thể hiện ưu thế khoa học – công nghệ ⇒ tiềm năng.",
      r"(3) thể hiện khả năng tự điều chỉnh để giảm mâu thuẫn ⇒ tiềm năng.",
      r"(2) và (4) là khủng hoảng, bất bình đẳng ⇒ hạn chế.",
      r"Vậy (1), (3) là tiềm năng; (2), (4) là hạn chế của chủ nghĩa tư bản hiện đại."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 2 =====================
CH(r"Chủ đề 2. Chủ nghĩa xã hội từ năm 1917 đến nay", [
  r"Cách mạng tháng Mười Nga (1917) và sự ra đời của Liên bang Cộng hòa xã hội chủ nghĩa Xô viết (30 – 12 – 1922); công cuộc xây dựng chủ nghĩa xã hội ở Liên Xô (1925 – 1941).",
  r"Chủ nghĩa xã hội trở thành hệ thống thế giới sau 1945; sự sụp đổ ở Đông Âu (1989 – 1990) và Liên Xô (1991).",
  r"Chủ nghĩa xã hội từ 1991 đến nay: cải cách ở Trung Quốc, Đổi mới ở Việt Nam, Lào; Cu-ba.",
 ], [
 U(r"Bài 3. Sự hình thành Liên bang Cộng hòa xã hội chủ nghĩa Xô viết", [
   r"<b>Cách mạng tháng Hai 1917</b> lật đổ chế độ Nga hoàng, dẫn tới tình trạng <b>hai chính quyền song song</b>: Chính phủ lâm thời của giai cấp tư sản và các Xô viết đại biểu công nhân, nông dân, binh lính. Tháng 4 – 1917, V.I. Lê-nin đưa ra <b>Luận cương tháng Tư</b>, chủ trương chuyển từ cách mạng dân chủ tư sản sang cách mạng xã hội chủ nghĩa.",
   r"<b>Cách mạng tháng Mười</b>: đêm 24 rạng sáng 25 – 10 – 1917 (theo lịch Nga, tức 6 và 7 – 11 – 1917 theo dương lịch), quân khởi nghĩa ở Pê-tơ-rô-grát chiếm <b>Cung điện Mùa Đông</b>, bắt giữ Chính phủ lâm thời. Đại hội Xô viết toàn Nga lần thứ hai thông qua <b>Sắc lệnh hòa bình</b> và <b>Sắc lệnh ruộng đất</b>, thành lập chính quyền Xô viết do Lê-nin đứng đầu. Ý nghĩa: lần đầu tiên giai cấp công nhân và nhân dân lao động lên nắm chính quyền; mở ra con đường giải phóng cho các dân tộc bị áp bức.",
   r"1918 – 1920: chính quyền Xô viết đánh bại nội chiến và sự can thiệp của 14 nước đế quốc, thực hiện <b>Chính sách cộng sản thời chiến</b>. Tháng 3 – 1921 chuyển sang <b>Chính sách kinh tế mới (NEP)</b>: thay trưng thu lương thực thừa bằng thuế lương thực, cho tự do buôn bán, khuyến khích tư bản nước ngoài đầu tư – kinh tế phục hồi nhanh.",
   r"Ngày <b>30 – 12 – 1922</b>, Đại hội Xô viết toàn Liên bang lần thứ nhất tuyên bố thành lập <b>Liên bang Cộng hòa xã hội chủ nghĩa Xô viết</b> (Liên Xô), ban đầu gồm 4 nước cộng hòa: Nga, U-crai-na, Bê-lô-rút-xi-a và Ngoại Cáp-ca-dơ; về sau có 15 nước cộng hòa. Nguyên tắc: bình đẳng, tự nguyện, quyền tự quyết của các dân tộc.",
   r"Xây dựng chủ nghĩa xã hội (1925 – 1941): <b>công nghiệp hóa</b> xã hội chủ nghĩa (từ 1925), <b>tập thể hóa nông nghiệp</b>; thực hiện kế hoạch 5 năm lần thứ nhất (1928 – 1932) và thứ hai (1933 – 1937). Liên Xô từ nước nông nghiệp lạc hậu trở thành cường quốc công nghiệp đứng đầu châu Âu, thứ hai thế giới (sau Mỹ). Hạn chế: nóng vội, cưỡng ép trong tập thể hóa, vi phạm dân chủ.",
  ], S(420, 112, tl([("2-1917", "Cách mạng", "tháng Hai"), ("10-1917", "Cách mạng", "tháng Mười"), ("1918–1920", "nội chiến,", "can thiệp"), ("3-1921", "Chính sách", "NEP"), ("30-12-1922", "thành lập", "Liên Xô")], W=420), cap="Từ Cách mạng tháng Mười đến thành lập Liên Xô"),
  [(r"Quy đổi ngày theo lịch Nga cũ", r"Lịch Nga cũ (lịch Giu-li-an) chậm hơn dương lịch (lịch Gờ-rê-gô-ri) 13 ngày trong thế kỉ XX: ngày dương lịch = ngày lịch Nga + 13.",
    [(r"Cách mạng tháng Mười thắng lợi ngày 25 – 10 – 1917 theo lịch Nga. Theo dương lịch là ngày nào? Vì sao vẫn gọi là «Cách mạng tháng Mười»?", [
      r"$25 + 13 = 38$; tháng 10 có 31 ngày nên $38 - 31 = 7$ ⇒ ngày 7 tháng 11.",
      r"Tên gọi theo lịch Nga đang dùng lúc đó (nước Nga đổi sang dương lịch từ tháng 2 – 1918).",
      r"Vậy theo dương lịch là ngày 7 – 11 – 1917; gọi là «Cách mạng tháng Mười» theo lịch Nga cũ."])]),
   (r"Giải thích chính sách kinh tế", r"Nêu bối cảnh → nội dung chính → tác dụng.",
    [(r"Vì sao năm 1921 nước Nga Xô viết chuyển từ Chính sách cộng sản thời chiến sang Chính sách kinh tế mới (NEP)?", [
      r"Bối cảnh: sau nội chiến, kinh tế kiệt quệ; trưng thu lương thực thừa khiến nông dân bất mãn, nhiều nơi bạo loạn.",
      r"NEP thay trưng thu bằng thuế lương thực, cho tự do buôn bán, cho tư nhân và tư bản nước ngoài kinh doanh có kiểm soát.",
      r"Kết quả: nông dân phấn khởi sản xuất, kinh tế phục hồi nhanh.",
      r"Vậy chuyển sang NEP là bước điều chỉnh đúng đắn, phù hợp với tình hình thời bình để khôi phục kinh tế."])]),
  ]),
 U(r"Bài 4. Chủ nghĩa xã hội từ sau Chiến tranh thế giới thứ hai đến năm 1991", [
   r"<b>Liên Xô</b> sau 1945: hoàn thành khôi phục kinh tế (kế hoạch 5 năm lần thứ tư, 1946 – 1950, trước thời hạn); năm 1949 chế tạo thành công <b>bom nguyên tử</b>; năm 1957 phóng <b>vệ tinh nhân tạo</b> đầu tiên của loài người; ngày 12 – 4 – 1961 tàu Phương Đông đưa I. Ga-ga-rin bay vòng quanh Trái Đất. Liên Xô trở thành cường quốc thứ hai thế giới, chỗ dựa của phong trào cách mạng.",
   r"Chủ nghĩa xã hội trở thành <b>hệ thống thế giới</b>: ở <b>Đông Âu</b>, các nhà nước dân chủ nhân dân ra đời (1944 – 1946), sau đó đi lên chủ nghĩa xã hội; ở <b>châu Á</b>: Việt Nam Dân chủ Cộng hòa (2 – 9 – 1945), CHDCND Triều Tiên (9 – 1948), CHND Trung Hoa (1 – 10 – 1949), CHDCND Lào (2 – 12 – 1975); ở <b>Mỹ La-tinh</b>: cách mạng Cu-ba thắng lợi (1 – 1 – 1959), năm 1961 tuyên bố đi lên chủ nghĩa xã hội. Các tổ chức liên kết: <b>Hội đồng tương trợ kinh tế (SEV)</b> – 1949, <b>Tổ chức Hiệp ước Vác-sa-va</b> – 1955.",
   r"<b>Khủng hoảng và sụp đổ</b>: từ giữa những năm 70, kinh tế trì trệ; năm 1985 Liên Xô tiến hành <b>cải tổ</b> nhưng mắc sai lầm. Năm 1989 – 1990 chế độ xã hội chủ nghĩa ở Đông Âu sụp đổ (bức tường Béc-lin bị phá bỏ 11 – 1989, nước Đức thống nhất 3 – 10 – 1990); năm 1991 SEV và Vác-sa-va giải thể. Ngày 21 – 12 – 1991, 11 nước cộng hòa lập <b>Cộng đồng các quốc gia độc lập (SNG)</b>; ngày <b>25 – 12 – 1991</b> Liên Xô chấm dứt tồn tại.",
   r"<b>Nguyên nhân sụp đổ</b>: mô hình kế hoạch hóa tập trung, quan liêu, bao cấp chậm sửa đổi; không theo kịp cách mạng khoa học – kĩ thuật; cải tổ sai lầm, rời bỏ nguyên tắc; hoạt động chống phá của các thế lực thù địch; mâu thuẫn dân tộc. Lưu ý: đây là sự sụp đổ của <b>một mô hình</b> chủ nghĩa xã hội chưa khoa học, không phải sự cáo chung của lí tưởng chủ nghĩa xã hội.",
  ], S(420, 112, tl([("1949", "bom", "nguyên tử"), ("1957", "vệ tinh", "nhân tạo"), ("1961", "Ga-ga-rin", "bay vào vũ trụ"), ("1985", "Liên Xô", "cải tổ"), ("1989", "Đông Âu", "khủng hoảng"), ("12-1991", "Liên Xô", "tan rã")], W=420), cap="Liên Xô từ đỉnh cao đến tan rã"),
  [(r"Phân tích nguyên nhân sụp đổ của Liên Xô và Đông Âu", r"Chia nguyên nhân thành: sâu xa (mô hình) – trực tiếp (cải tổ sai lầm) – bên ngoài (chống phá); xác định nguyên nhân cơ bản.",
    [(r"Nguyên nhân cơ bản nhất dẫn đến sự sụp đổ của chế độ xã hội chủ nghĩa ở Liên Xô là gì? Rút ra bài học cho Việt Nam.", [
      r"Nguyên nhân cơ bản: xây dựng mô hình chủ nghĩa xã hội chưa đúng đắn, chưa khoa học (tập trung, quan liêu, bao cấp), chậm sửa chữa khi khủng hoảng.",
      r"Cải tổ lại mắc sai lầm, buông lỏng vai trò lãnh đạo của Đảng, làm khủng hoảng thêm trầm trọng.",
      r"Bài học: đổi mới phải kịp thời, toàn diện, có nguyên tắc; đổi mới kinh tế là trọng tâm; giữ vững vai trò lãnh đạo của Đảng; đề cao cảnh giác.",
      r"Vậy nguyên nhân cơ bản là mô hình chủ nghĩa xã hội sai lầm, chậm sửa chữa; Việt Nam rút ra bài học đổi mới đúng đắn, có nguyên tắc."])]),
  ]),
 U(r"Bài 4 (tiếp). Chủ nghĩa xã hội từ năm 1991 đến nay", [
   r"Sau năm 1991, chủ nghĩa xã hội lâm vào thoái trào; hiện còn 5 nước do Đảng Cộng sản lãnh đạo: <b>Trung Quốc, Việt Nam, Lào, Cu-ba, Triều Tiên</b>. Các nước tiến hành cải cách, đổi mới phù hợp điều kiện của mình, đạt nhiều thành tựu.",
   r"<b>Trung Quốc</b>: từ tháng 12 – 1978 (Hội nghị Trung ương 3, khóa XI) tiến hành <b>cải cách – mở cửa</b>, xây dựng «chủ nghĩa xã hội mang đặc sắc Trung Quốc»; tăng trưởng nhanh, trở thành nền kinh tế lớn thứ hai thế giới (từ năm 2010); năm 2003 đưa người vào vũ trụ (tàu Thần Châu 5).",
   r"<b>Việt Nam</b>: Đại hội VI (12 – 1986) mở đầu công cuộc <b>Đổi mới</b> – chuyển sang kinh tế thị trường định hướng xã hội chủ nghĩa, mở cửa hội nhập; thoát khỏi khủng hoảng, trở thành nước có thu nhập trung bình. <b>Lào</b>: Đại hội IV Đảng Nhân dân cách mạng Lào (11 – 1986) đề ra đường lối đổi mới. <b>Cu-ba</b>: vượt qua cấm vận, từ năm 2011 «cập nhật» mô hình kinh tế, nổi bật về y tế, giáo dục.",
   r"Ý nghĩa: thành tựu của các nước chứng tỏ sức sống của chủ nghĩa xã hội khi được đổi mới đúng đắn; góp phần vào sự phát triển chung của thế giới.",
  ], S(420, 150, table(10, 10, [["Nước", "Mốc cải cách / đổi mới", "Thành tựu nổi bật"], ["Trung Quốc", "12 – 1978", "kinh tế thứ 2 thế giới"], ["Việt Nam", "12 – 1986 (ĐH VI)", "thoát khủng hoảng"], ["Lào", "11 – 1986 (ĐH IV)", "kinh tế tăng trưởng"], ["Cu-ba", "từ 2011", "y tế, giáo dục"]], [90, 140, 170], rh=26), cap="Cải cách, đổi mới ở các nước xã hội chủ nghĩa"),
  [(r"Tính thời gian và so sánh mốc cải cách", r"Xác định năm mở đầu cải cách của mỗi nước, lấy hiệu để so sánh.",
    [(r"Công cuộc cải cách – mở cửa ở Trung Quốc (1978) diễn ra trước Đổi mới ở Việt Nam (1986) bao nhiêu năm? Đến năm 2026, Đổi mới ở Việt Nam đã được bao nhiêu năm?", [
      r"$1986 - 1978 = 8$ năm.",
      r"$2026 - 1986 = 40$ năm.",
      r"Vậy cải cách ở Trung Quốc sớm hơn 8 năm; đến năm 2026, Đổi mới ở Việt Nam tròn 40 năm."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 3 =====================
CH(r"Chủ đề 3. Quá trình giành độc lập dân tộc của các quốc gia Đông Nam Á", [
  r"Quá trình xâm lược của chủ nghĩa thực dân ở Đông Nam Á hải đảo và lục địa (thế kỉ XVI – cuối XIX); Xiêm là nước duy nhất giữ được độc lập.",
  r"Chính sách cai trị của thực dân về chính trị, kinh tế, văn hóa – xã hội và hệ quả.",
  r"Hành trình đi đến độc lập: phong trào cuối XIX – đầu XX, giữa hai cuộc chiến tranh thế giới, năm 1945 và sau 1945 (đến Đông Ti-mo 2002).",
 ], [
 U(r"Bài 5. Quá trình xâm lược và cai trị của chủ nghĩa thực dân ở Đông Nam Á", [
   r"<b>Nguyên nhân</b>: Đông Nam Á có vị trí chiến lược (nằm trên đường biển nối Ấn Độ Dương – Thái Bình Dương), giàu tài nguyên, hương liệu, nhân công rẻ; trong khi chế độ phong kiến ở đây khủng hoảng, suy yếu. Các nước phương Tây cần nguyên liệu, thị trường.",
   r"<b>Đông Nam Á hải đảo</b>: Bồ Đào Nha chiếm Ma-lắc-ca (1511); Tây Ban Nha xâm chiếm Phi-líp-pin (từ 1565, lập Ma-ni-la 1571), đến năm 1898 Mỹ thay thế Tây Ban Nha sau chiến tranh Mỹ – Tây Ban Nha; Hà Lan (Công ty Đông Ấn Hà Lan, 1602) dần chiếm In-đô-nê-xi-a; Anh chiếm Pê-năng (1786), Xin-ga-po (1819), Ma-lắc-ca (1824), mở rộng ra bán đảo Mã Lai.",
   r"<b>Đông Nam Á lục địa</b>: Anh chiếm Miến Điện qua ba cuộc chiến tranh (1824 – 1826, 1852, 1885), năm 1886 sáp nhập Miến Điện vào Ấn Độ thuộc Anh. Pháp nổ súng xâm lược Việt Nam ngày 1 – 9 – 1858 tại Đà Nẵng, đặt bảo hộ Cam-pu-chia (1863), hoàn thành xâm lược Việt Nam (Hiệp ước Pa-tơ-nốt 1884), chiếm Lào (1893); năm 1887 lập <b>Liên bang Đông Dương</b> (Lào nhập vào năm 1899). <b>Xiêm</b> giữ được độc lập nhờ cải cách của vua Ra-ma V (Chu-la-long-con, trị vì 1868 – 1910), chính sách ngoại giao mềm dẻo và vị trí «vùng đệm» giữa thuộc địa Anh và Pháp.",
   r"<b>Chính sách cai trị</b>: chính trị – «chia để trị», trực trị hoặc gián trị (dùng bộ máy phong kiến bản xứ), đàn áp phong trào yêu nước; kinh tế – cướp đất lập đồn điền, khai thác mỏ, độc canh cây công nghiệp, thuế nặng, biến thuộc địa thành nơi cung cấp nguyên liệu, tiêu thụ hàng hóa; văn hóa – xã hội – chính sách ngu dân, truyền bá văn hóa phương Tây, du nhập tôn giáo. Hệ quả: kinh tế lệ thuộc, què quặt; xã hội phân hóa (xuất hiện công nhân, tư sản, tiểu tư sản); đồng thời du nhập phương thức sản xuất tư bản và một số yếu tố tiến bộ.",
  ], S(420, 176, table(5, 10, [["Thực dân", "Thuộc địa chính", "Mốc tiêu biểu"], ["Tây Ban Nha → Mỹ", "Phi-líp-pin", "1565 / 1898"], ["Hà Lan", "In-đô-nê-xi-a", "Công ty Đông Ấn 1602"], ["Anh", "Mã Lai, Xin-ga-po, Miến Điện", "1819; 1885"], ["Pháp", "Việt Nam, Lào, Cam-pu-chia", "1858; Đông Dương 1887"], ["(không)", "Xiêm giữ độc lập", "cải cách Ra-ma V"]], [112, 153, 145], rh=26), cap="Các nước thực dân và thuộc địa ở Đông Nam Á"),
  [(r"Giải thích vì sao Xiêm giữ được độc lập", r"Kết hợp yếu tố bên trong (cải cách, ngoại giao) và bên ngoài (mâu thuẫn Anh – Pháp, vùng đệm).",
    [(r"Vì sao cuối thế kỉ XIX Xiêm là nước duy nhất ở Đông Nam Á không trở thành thuộc địa?", [
      r"Bên trong: vua Ra-ma V cải cách theo hướng hiện đại (hành chính, quân đội, giáo dục, bỏ chế độ nô lệ), tăng thực lực đất nước.",
      r"Ngoại giao «cây tre» mềm dẻo, chấp nhận nhượng một số vùng đất phụ thuộc để giữ phần lõi.",
      r"Bên ngoài: Xiêm nằm giữa Miến Điện, Mã Lai (thuộc Anh) và Đông Dương (thuộc Pháp); hai nước thỏa thuận (1896) giữ Xiêm làm vùng đệm.",
      r"Vậy Xiêm giữ được độc lập nhờ cải cách, ngoại giao khôn khéo và vị trí vùng đệm giữa Anh – Pháp."])]),
   (r"Nhận diện chính sách cai trị", r"Xác định lĩnh vực (chính trị / kinh tế / văn hóa) và mục đích (chia rẽ, vơ vét, nô dịch) của chính sách.",
    [(r"Thực dân Pháp chia Việt Nam thành ba kì với ba chế độ cai trị khác nhau (Bắc Kì, Trung Kì bảo hộ; Nam Kì thuộc địa). Chính sách này thuộc lĩnh vực nào, nhằm mục đích gì?", [
      r"Liên quan tổ chức bộ máy cai trị ⇒ lĩnh vực chính trị.",
      r"Chia nhỏ lãnh thổ, tạo khác biệt giữa các vùng ⇒ gây chia rẽ khối đoàn kết dân tộc, dễ bề cai trị.",
      r"Vậy đó là chính sách chính trị «chia để trị» của thực dân Pháp."])]),
  ]),
 U(r"Bài 6. Hành trình đi đến độc lập dân tộc ở Đông Nam Á", [
   r"<b>Cuối thế kỉ XIX – đầu thế kỉ XX</b>: phong trào do văn thân, sĩ phu, nông dân lãnh đạo – khởi nghĩa Đi-pô-nê-gô-rô ở In-đô-nê-xi-a (1825 – 1830), phong trào Cần vương và khởi nghĩa Yên Thế ở Việt Nam, khởi nghĩa Ong Kẹo và Com-ma-đam ở Lào (1901 – 1937), khởi nghĩa A-cha Xoa, Pu-côm-bô ở Cam-pu-chia. Ở Phi-líp-pin, cách mạng năm 1896 do tổ chức Ca-ti-pu-nan lãnh đạo, năm 1898 tuyên bố độc lập nhưng sau đó bị Mỹ chiếm.",
   r"<b>Giữa hai cuộc chiến tranh thế giới</b> (1918 – 1939): xuất hiện hai khuynh hướng – <b>dân chủ tư sản</b> (Đảng Dân tộc In-đô-nê-xi-a do Xu-các-nô lãnh đạo, 1927) và <b>vô sản</b> (Đảng Cộng sản In-đô-nê-xi-a 1920, Đảng Cộng sản Việt Nam 3 – 2 – 1930). Chiến tranh thế giới thứ hai: Nhật Bản chiếm Đông Nam Á, phong trào chống phát xít Nhật phát triển.",
   r"<b>Năm 1945</b>, nhân cơ hội Nhật đầu hàng Đồng minh, ba nước giành độc lập: <b>In-đô-nê-xi-a</b> (17 – 8 – 1945), <b>Việt Nam</b> (Cách mạng tháng Tám, 2 – 9 – 1945), <b>Lào</b> (12 – 10 – 1945). Sau đó thực dân quay lại xâm lược, các nước tiếp tục kháng chiến.",
   r"<b>Sau năm 1945</b>: Phi-líp-pin (4 – 7 – 1946), Miến Điện (4 – 1 – 1948), Mã Lai (31 – 8 – 1957), Xin-ga-po (tự trị 1959, tách khỏi Ma-lai-xi-a thành nước độc lập 9 – 8 – 1965), Bru-nây (1 – 1 – 1984), Đông Ti-mo (20 – 5 – 2002). Ba nước Đông Dương: Hiệp định Giơ-ne-vơ (1954) công nhận độc lập, chủ quyền; năm 1975 kháng chiến chống Mỹ thắng lợi hoàn toàn ở Cam-pu-chia (17 – 4), Việt Nam (30 – 4) và Lào (2 – 12 – 1975, thành lập CHDCND Lào).",
  ], S(420, 112, tla([("1945", "3 nước"), ("1946", "Phi-líp-pin"), ("1948", "Miến Điện"), ("1957", "Mã Lai"), ("1965", "Xin-ga-po"), ("1984", "Bru-nây"), ("2002", "Đông Ti-mo")], W=420), cap="Các mốc giành độc lập ở Đông Nam Á (1945: In-đô-nê-xi-a, Việt Nam, Lào)"),
  [(r"Sắp xếp các sự kiện theo trình tự thời gian", r"Ghi năm của từng sự kiện rồi xếp từ sớm đến muộn.",
    [(r"Sắp xếp: (a) Bru-nây độc lập; (b) In-đô-nê-xi-a tuyên bố độc lập; (c) Xin-ga-po trở thành quốc gia độc lập; (d) Phi-líp-pin được trao trả độc lập.", [
      r"(a) 1 – 1 – 1984; (b) 17 – 8 – 1945; (c) 9 – 8 – 1965; (d) 4 – 7 – 1946.",
      r"Xếp tăng dần: 1945 → 1946 → 1965 → 1984.",
      r"Vậy thứ tự là (b) → (d) → (c) → (a)."])]),
   (r"Nhận xét đặc điểm của phong trào", r"So sánh lực lượng lãnh đạo, hình thức, kết quả qua các giai đoạn; rút ra điểm chung.",
    [(r"Nêu điểm khác nhau giữa phong trào cuối thế kỉ XIX và phong trào sau Chiến tranh thế giới thứ nhất ở Đông Nam Á.", [
      r"Cuối XIX: do văn thân, sĩ phu, thủ lĩnh nông dân lãnh đạo; hình thức chủ yếu là khởi nghĩa vũ trang tự phát; đều thất bại.",
      r"Sau 1918: xuất hiện giai cấp tư sản, công nhân với các chính đảng (dân tộc tư sản, cộng sản); kết hợp nhiều hình thức đấu tranh; có cương lĩnh rõ ràng.",
      r"Vậy phong trào chuyển từ khuynh hướng phong kiến tự phát sang hai khuynh hướng mới là dân chủ tư sản và vô sản, có tổ chức và mục tiêu rõ ràng hơn."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 4 =====================
CH(r"Chủ đề 4. Chiến tranh bảo vệ Tổ quốc và chiến tranh giải phóng dân tộc trong lịch sử Việt Nam (trước Cách mạng tháng Tám năm 1945)", [
  r"Vị trí địa chiến lược của Việt Nam và vai trò của các cuộc chiến tranh bảo vệ Tổ quốc trong lịch sử dân tộc.",
  r"Các cuộc kháng chiến thắng lợi tiêu biểu (chống Tống, Mông – Nguyên, Xiêm, Thanh) và không thành công (An Dương Vương, nhà Hồ, nhà Nguyễn chống Pháp); nguyên nhân và bài học.",
  r"Các cuộc khởi nghĩa thời Bắc thuộc, khởi nghĩa Lam Sơn (1418 – 1427) và phong trào Tây Sơn (1771 – 1789).",
 ], [
 U(r"Bài 7. Khái quát về chiến tranh bảo vệ Tổ quốc trong lịch sử Việt Nam", [
   r"<b>Vị trí địa chiến lược</b>: Việt Nam nằm ở trung tâm Đông Nam Á, là cầu nối giữa đất liền và hải đảo, có đường bờ biển dài, nằm trên các tuyến giao thông quan trọng; tài nguyên phong phú. Vì vậy, Việt Nam luôn là mục tiêu dòm ngó, xâm lược của các thế lực bên ngoài; <b>dựng nước đi đôi với giữ nước</b> là quy luật tồn tại của dân tộc.",
   r"<b>Các cuộc kháng chiến thắng lợi tiêu biểu</b>: chống Tống lần thứ nhất (981, Lê Hoàn), chống Tống thời Lý (1075 – 1077, Lý Thường Kiệt, phòng tuyến sông Như Nguyệt), ba lần chống Mông – Nguyên thời Trần (1258, 1285, 1287 – 1288; chiến thắng Bạch Đằng 1288), chống quân Xiêm (1785, Rạch Gầm – Xoài Mút) và chống quân Thanh (1789, Ngọc Hồi – Đống Đa) của Tây Sơn.",
   r"<b>Nguyên nhân thắng lợi</b>: truyền thống yêu nước, ý chí độc lập; khối <b>đoàn kết toàn dân</b> («cả nước đánh giặc», «vua tôi đồng lòng, anh em hòa mục»); nghệ thuật quân sự sáng tạo – lấy ít địch nhiều, lấy yếu chống mạnh, «vườn không nhà trống», tiên phát chế nhân, kết hợp tiến công và phòng ngự; tài thao lược của các tướng lĩnh (Lý Thường Kiệt, Trần Quốc Tuấn, Quang Trung – Nguyễn Huệ…).",
   r"<b>Các cuộc kháng chiến không thành công</b>: An Dương Vương chống Triệu Đà (năm 179 TCN), nhà Hồ chống quân Minh (1406 – 1407), triều Nguyễn chống thực dân Pháp (1858 – 1884). Nguyên nhân: mất cảnh giác, nội bộ chia rẽ; không đoàn kết được toàn dân (Hồ Nguyên Trừng: «Thần không sợ đánh, chỉ sợ lòng dân không theo»); đường lối chỉ huy sai lầm, thiên về phòng thủ; tương quan lực lượng bất lợi.",
   r"<b>Bài học lịch sử</b>: lấy dân làm gốc, xây dựng khối đại đoàn kết; chăm lo xây dựng tiềm lực đất nước; kết hợp sức mạnh dân tộc với sức mạnh thời đại; kết hợp đấu tranh quân sự với ngoại giao (Lý Thường Kiệt chủ động giảng hòa năm 1077, Lê Lợi – Nguyễn Trãi cấp thuyền, ngựa cho quân Minh về nước); luôn cảnh giác, «tránh mất nước».",
  ], S(420, 112, tl([("981", "chống Tống", "(Lê Hoàn)"), ("1075–1077", "chống Tống", "(nhà Lý)"), ("1258–1288", "chống Mông", "– Nguyên"), ("1785", "chống", "quân Xiêm"), ("1789", "chống", "quân Thanh")], W=420), cap="Các cuộc kháng chiến thắng lợi tiêu biểu"),
  [(r"Phân tích nguyên nhân thắng lợi / thất bại", r"Xét ba mặt: lòng dân – đoàn kết; đường lối, nghệ thuật quân sự; người lãnh đạo. So sánh thắng lợi với thất bại để thấy nhân tố quyết định.",
    [(r"So sánh kháng chiến chống Mông – Nguyên thời Trần (thắng lợi) với kháng chiến chống Minh thời Hồ (thất bại) để rút ra nhân tố quyết định.", [
      r"Thời Trần: Hội nghị Diên Hồng hỏi ý kiến bô lão, cả nước đồng lòng; thực hiện «vườn không nhà trống», rút lui chiến lược rồi phản công (Chương Dương, Hàm Tử, Bạch Đằng).",
      r"Thời Hồ: cải cách làm mất lòng nhiều tầng lớp, dân không ủng hộ; chủ yếu dựa vào thành lũy (thành Đa Bang) phòng thủ bị động.",
      r"Điểm khác căn bản: có hay không có sự ủng hộ, đoàn kết của toàn dân.",
      r"Vậy nhân tố quyết định là khối đoàn kết toàn dân cùng đường lối quân sự đúng đắn."])]),
   (r"Tính khoảng thời gian giữa các cuộc kháng chiến", r"Năm sau trừ năm trước; với năm trước Công nguyên: khoảng cách = năm TCN + năm CN − 1.",
    [(r"Từ chiến thắng Bạch Đằng lần thứ ba (1288) đến chiến thắng Ngọc Hồi – Đống Đa (1789) là bao nhiêu năm? Từ năm 179 TCN đến năm 938 là bao nhiêu năm?", [
      r"$1789 - 1288 = 501$ năm.",
      r"Không có năm 0 nên từ 179 TCN đến 938: $179 + 938 - 1 = 1116$ năm.",
      r"Vậy hai chiến thắng cách nhau 501 năm; thời kì từ 179 TCN đến 938 kéo dài khoảng 1116 năm."])]),
  ]),
 U(r"Bài 8. Một số cuộc khởi nghĩa thời Bắc thuộc", [
   r"Thời Bắc thuộc (từ năm 179 TCN đến năm 938), các triều đại phong kiến phương Bắc thi hành chính sách cai trị hà khắc, bóc lột nặng nề và đồng hóa. Nhân dân ta liên tiếp khởi nghĩa giành độc lập – đây là các cuộc <b>chiến tranh giải phóng dân tộc</b>.",
   r"<b>Hai Bà Trưng</b> (năm 40, chống nhà Hán): khởi nghĩa ở Mê Linh, đánh chiếm Luy Lâu, Trưng Trắc lên ngôi vua; năm 42 – 43 Mã Viện sang đàn áp, khởi nghĩa thất bại. <b>Bà Triệu</b> (năm 248, chống nhà Ngô) ở núi Nưa (Thanh Hóa). <b>Lý Bí</b> (năm 542, chống nhà Lương), năm 544 lên ngôi Lý Nam Đế, lập nước <b>Vạn Xuân</b>.",
   r"<b>Mai Thúc Loan</b> (năm 713, chống nhà Đường, ở Hoan Châu – Nghệ An, xưng Mai Hắc Đế), <b>Phùng Hưng</b> (khoảng năm 776 – 791, chống nhà Đường, chiếm phủ thành Tống Bình). <b>Khúc Thừa Dụ</b> (905) giành quyền tự chủ; <b>Dương Đình Nghệ</b> (931) đánh bại quân Nam Hán.",
   r"<b>Ngô Quyền</b> đánh tan quân Nam Hán trên sông <b>Bạch Đằng năm 938</b> bằng trận địa cọc ngầm lợi dụng thủy triều, chấm dứt hơn một nghìn năm Bắc thuộc; năm 939 xưng vương, đóng đô ở Cổ Loa, mở ra thời kì độc lập lâu dài. Ý nghĩa chung: thể hiện tinh thần yêu nước, ý chí bất khuất; giữ gìn bản sắc văn hóa; để lại bài học về đoàn kết, nghệ thuật quân sự.",
  ], S(420, 112, tla([("40", "Hai Bà Trưng"), ("248", "Bà Triệu"), ("542", "Lý Bí"), ("713", "Mai Thúc Loan"), ("776", "Phùng Hưng"), ("905", "Khúc Thừa Dụ"), ("938", "Ngô Quyền")], W=420), cap="Các cuộc khởi nghĩa tiêu biểu thời Bắc thuộc"),
  [(r"Ghép cuộc khởi nghĩa với triều đại bị chống lại", r"Nhớ: Hai Bà Trưng – Hán; Bà Triệu – Ngô; Lý Bí – Lương; Mai Thúc Loan, Phùng Hưng – Đường; Dương Đình Nghệ, Ngô Quyền – Nam Hán.",
    [(r"Cuộc khởi nghĩa nào chống nhà Lương? Cuộc nào chống nhà Đường? Cuộc nào lập ra nước Vạn Xuân?", [
      r"Lý Bí khởi nghĩa năm 542 chống nhà Lương, năm 544 lập nước Vạn Xuân.",
      r"Mai Thúc Loan (713) và Phùng Hưng (khoảng 776 – 791) chống nhà Đường.",
      r"Vậy khởi nghĩa Lý Bí chống nhà Lương và lập nước Vạn Xuân; khởi nghĩa Mai Thúc Loan, Phùng Hưng chống nhà Đường."])]),
   (r"Đánh giá ý nghĩa một chiến thắng", r"Nêu kết quả trực tiếp → ý nghĩa với dân tộc → bài học, nghệ thuật quân sự.",
    [(r"Vì sao chiến thắng Bạch Đằng năm 938 có ý nghĩa đặc biệt quan trọng?", [
      r"Đánh tan hoàn toàn quân Nam Hán, đập tan ý đồ xâm lược của phong kiến phương Bắc.",
      r"Chấm dứt hơn một nghìn năm Bắc thuộc, mở ra thời kì độc lập, tự chủ lâu dài.",
      r"Nghệ thuật dùng cọc ngầm, lợi dụng thủy triều để lại kinh nghiệm cho trận Bạch Đằng 1288.",
      r"Vậy Bạch Đằng 938 là chiến thắng mở ra kỉ nguyên độc lập lâu dài của dân tộc."])]),
  ]),
 U(r"Bài 8 (tiếp). Khởi nghĩa Lam Sơn và phong trào Tây Sơn", [
   r"<b>Khởi nghĩa Lam Sơn</b> (1418 – 1427) chống ách đô hộ của nhà Minh: đầu năm 1418 Lê Lợi dựng cờ ở Lam Sơn (Thanh Hóa), tự xưng Bình Định Vương; giai đoạn đầu gặp nhiều khó khăn ở miền núi Thanh Hóa. Năm 1424 theo kế của Nguyễn Chích chuyển vào Nghệ An, giải phóng từ Thanh Hóa đến Thuận Hóa.",
   r"Năm 1426 nghĩa quân tiến ra Bắc, thắng lớn ở <b>Tốt Động – Chúc Động</b>, vây thành Đông Quan. Tháng 10 – 1427 tiêu diệt viện binh ở <b>Chi Lăng – Xương Giang</b> (chém Liễu Thăng). Tháng 12 – 1427 Vương Thông xin hòa, <b>Hội thề Đông Quan</b>; đầu năm 1428 quân Minh rút về nước, Lê Lợi lên ngôi, lập nhà Lê sơ; Nguyễn Trãi viết <b>Bình Ngô đại cáo</b>. Nguyên nhân thắng lợi: lòng yêu nước, đoàn kết toàn dân, chiến lược đúng (từ chiến tranh du kích đến tổng tiến công, «tâm công»).",
   r"<b>Phong trào Tây Sơn</b>: năm 1771 ba anh em Nguyễn Nhạc, Nguyễn Huệ, Nguyễn Lữ khởi nghĩa ở Tây Sơn thượng đạo; năm 1777 lật đổ chính quyền chúa Nguyễn. Tháng 1 – 1785 Nguyễn Huệ đánh tan 5 vạn quân Xiêm ở <b>Rạch Gầm – Xoài Mút</b> (Tiền Giang). Năm 1786 lật đổ chúa Trịnh, bước đầu thống nhất đất nước.",
   r"Cuối năm 1788, 29 vạn quân Thanh kéo vào Thăng Long; ngày 22 – 12 – 1788 Nguyễn Huệ lên ngôi hoàng đế (Quang Trung), tiến quân thần tốc ra Bắc; Tết Kỷ Dậu 1789 đánh tan quân Thanh ở <b>Ngọc Hồi – Đống Đa</b> (mùng 5 Tết vào Thăng Long). Ý nghĩa: lật đổ các chính quyền phong kiến thối nát, bước đầu thống nhất đất nước, bảo vệ độc lập dân tộc.",
  ], S(420, 112, tla([("1418", "Lam Sơn"), ("1426", "Tốt Động"), ("1427", "Chi Lăng"), ("1771", "khởi nghĩa Tây Sơn"), ("1785", "Rạch Gầm"), ("1786", "lật đổ Trịnh"), ("1789", "Đống Đa")], W=420), cap="Khởi nghĩa Lam Sơn và phong trào Tây Sơn"),
  [(r"Trình bày diễn biến chính theo giai đoạn", r"Chia giai đoạn theo mốc chuyển biến (địa bàn, thế trận) → nêu sự kiện tiêu biểu mỗi giai đoạn → kết quả.",
    [(r"Tóm tắt các giai đoạn của khởi nghĩa Lam Sơn.", [
      r"1418 – 1423: hoạt động ở miền núi Thanh Hóa, nhiều khó khăn, có lúc tạm hòa với quân Minh.",
      r"1424 – 1425: chuyển vào Nghệ An, giải phóng vùng đất từ Thanh Hóa đến Thuận Hóa, tạo căn cứ vững chắc.",
      r"1426 – 1427: tiến ra Bắc, thắng Tốt Động – Chúc Động, Chi Lăng – Xương Giang; Hội thề Đông Quan, quân Minh rút về.",
      r"Vậy khởi nghĩa trải qua ba giai đoạn: miền núi Thanh Hóa → giải phóng miền Trung → tổng tiến công giải phóng đất nước."])]),
   (r"Đánh giá vai trò của Quang Trung – Nguyễn Huệ", r"Nêu đóng góp trong thống nhất đất nước và bảo vệ Tổ quốc; nghệ thuật quân sự.",
    [(r"Nêu vai trò của Nguyễn Huệ – Quang Trung trong phong trào Tây Sơn.", [
      r"Chỉ huy đánh tan quân Xiêm (1785) và quân Thanh (1789) – bảo vệ độc lập dân tộc.",
      r"Lật đổ chúa Trịnh (1786), xóa bỏ ranh giới Đàng Trong – Đàng Ngoài, bước đầu thống nhất đất nước.",
      r"Nghệ thuật quân sự: hành quân thần tốc, bất ngờ, đánh nhanh thắng nhanh, mai phục khéo léo.",
      r"Vậy Quang Trung – Nguyễn Huệ là anh hùng dân tộc, nhà quân sự thiên tài, có công lớn trong thống nhất và bảo vệ đất nước."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 5 =====================
CH(r"Chủ đề 5. Một số cuộc cải cách lớn trong lịch sử Việt Nam (trước năm 1858)", [
  r"Cải cách của Hồ Quý Ly và triều Hồ (cuối thế kỉ XIV – đầu thế kỉ XV): bối cảnh, nội dung trên các lĩnh vực, kết quả, ý nghĩa và hạn chế.",
  r"Cải cách của Lê Thánh Tông (thế kỉ XV): hoàn thiện bộ máy nhà nước quân chủ trung ương tập quyền, 13 đạo thừa tuyên, Bộ luật Hồng Đức.",
  r"Cải cách của Minh Mạng (nửa đầu thế kỉ XIX): 30 tỉnh và phủ Thừa Thiên (1831 – 1832), Cơ mật viện, chế độ hồi tị.",
 ], [
 U(r"Bài 9. Cuộc cải cách của Hồ Quý Ly và triều Hồ (cuối thế kỉ XIV – đầu thế kỉ XV)", [
   r"<b>Bối cảnh</b>: cuối thế kỉ XIV nhà Trần suy yếu – vua quan ăn chơi, quý tộc chiếm nhiều ruộng đất và nô tì, nông dân đói khổ, nhiều cuộc khởi nghĩa nổ ra (Ngô Bệ, Nguyễn Thanh, Phạm Sư Ôn); bên ngoài, Chăm-pa nhiều lần tấn công Thăng Long, nhà Minh đòi cống nạp, lăm le xâm lược. <b>Hồ Quý Ly</b> – đại thần nắm quyền lớn – tiến hành cải cách từ cuối thế kỉ XIV; năm 1400 lên ngôi, lập nhà Hồ, đặt quốc hiệu <b>Đại Ngu</b>.",
   r"<b>Chính trị – quân sự</b>: thay các đại thần tôn thất nhà Trần bằng người tài giỏi; năm 1397 dời đô về <b>Tây Đô</b> (Vĩnh Lộc, Thanh Hóa); đổi tên một số đơn vị hành chính (lộ thành trấn), quy định chế độ làm việc của bộ máy; tăng cường quân đội, lập sổ hộ tịch để tăng quân số, xây thành, đóng thuyền chiến, chế tạo súng thần cơ (Hồ Nguyên Trừng).",
   r"<b>Kinh tế – xã hội</b>: năm 1396 phát hành tiền giấy <b>«Thông bảo hội sao»</b>, cấm dùng tiền đồng; năm 1397 ban hành phép <b>hạn điền</b> (hạn chế số ruộng tư của quý tộc, địa chủ); năm 1401 ban hành phép <b>hạn nô</b> (hạn chế số nô tì); thống nhất đơn vị đo lường, định lại thuế; lập kho thóc thường bình để bình ổn giá lúc mất mùa. <b>Văn hóa – giáo dục</b>: đề cao <b>chữ Nôm</b>, dịch sách chữ Hán sang chữ Nôm; sửa đổi chế độ thi cử, mở rộng trường học; hạn chế Phật giáo (bắt tăng ni chưa đến 50 tuổi hoàn tục).",
   r"<b>Kết quả, ý nghĩa</b>: góp phần hạn chế thế lực quý tộc Trần, tăng nguồn thu và tiềm lực cho nhà nước, củng cố chính quyền trung ương; thể hiện tinh thần dân tộc (đề cao chữ Nôm) và tư duy cải cách táo bạo. <b>Hạn chế</b>: nhiều chính sách chưa triệt để, chưa phù hợp thực tế (tiền giấy không được dân tin dùng), động chạm quyền lợi nhiều tầng lớp, <b>không được lòng dân</b>; vì vậy kháng chiến chống quân Minh (1406 – 1407) thất bại, nước ta rơi vào ách đô hộ của nhà Minh.",
  ], S(420, 140, tree("Cải cách Hồ Quý Ly", [("Chính trị", "dời đô Tây Đô", "1397"), ("Kinh tế", "tiền giấy 1396", "hạn điền 1397"), ("Xã hội", "hạn nô 1401", "kho thường bình"), ("Văn hóa", "đề cao chữ Nôm", "sửa thi cử")], W=420, rw=180), cap="Nội dung chính cuộc cải cách của Hồ Quý Ly"),
  [(r"Đánh giá một cuộc cải cách", r"Nêu mặt tích cực (mục tiêu, tác dụng) và hạn chế (tính triệt để, phản ứng của xã hội), rút ra bài học.",
    [(r"Vì sao cải cách của Hồ Quý Ly có nhiều điểm tiến bộ nhưng nhà Hồ vẫn thất bại trong kháng chiến chống quân Minh? Rút ra bài học.", [
      r"Tiến bộ: hạn điền, hạn nô làm suy yếu quý tộc; tiền giấy, đo lường thống nhất; đề cao chữ Nôm; tăng cường quốc phòng.",
      r"Hạn chế: chính sách nóng vội, chưa đáp ứng quyền lợi nông dân, nô tì; tầng lớp quý tộc, nho sĩ, tăng lữ bất bình ⇒ lòng dân không theo.",
      r"Kháng chiến chỉ dựa vào thành lũy, quân đội, không phát động được toàn dân ⇒ thất bại năm 1407.",
      r"Vậy bài học là cải cách phải hợp lòng dân, phù hợp thực tế; đoàn kết toàn dân là sức mạnh quyết định bảo vệ đất nước."])]),
   (r"Nhận biết nội dung cải cách theo lĩnh vực", r"Xác định chính sách tác động đến lĩnh vực nào: chính trị, kinh tế, xã hội, văn hóa – giáo dục, quân sự.",
    [(r"Các chính sách: phát hành tiền giấy, hạn nô, đề cao chữ Nôm, chế tạo súng thần cơ thuộc những lĩnh vực nào?", [
      r"Phát hành tiền giấy ⇒ kinh tế (tài chính, tiền tệ).",
      r"Hạn nô ⇒ xã hội (hạn chế số nô tì của quý tộc).",
      r"Đề cao chữ Nôm ⇒ văn hóa – giáo dục; súng thần cơ ⇒ quân sự.",
      r"Vậy lần lượt là kinh tế, xã hội, văn hóa – giáo dục, quân sự."])]),
  ]),
 U(r"Bài 10. Cuộc cải cách của Lê Thánh Tông (thế kỉ XV)", [
   r"<b>Bối cảnh</b>: sau khởi nghĩa Lam Sơn, nhà Lê sơ được thành lập (1428). Đến giữa thế kỉ XV, bộ máy nhà nước bộc lộ hạn chế: quyền lực tập trung vào một số đại thần, tình trạng lộng quyền, tranh giành quyền lực; hệ thống hành chính địa phương (5 đạo) quá lớn, khó quản lí. Lê Thánh Tông lên ngôi (trị vì 1460 – 1497) tiến hành cải cách, trọng tâm khoảng những năm 1466 – 1471.",
   r"<b>Ở trung ương</b>: bãi bỏ các chức vụ trung gian có quyền lực lớn (tướng quốc, đại tổng quản, đại hành khiển); vua trực tiếp nắm mọi quyền hành, kể cả chỉ huy quân đội. Thành lập đủ <b>6 bộ</b> (Lại, Hộ, Lễ, Binh, Hình, Công) trực tiếp chịu trách nhiệm trước vua; đặt <b>6 khoa</b> giám sát 6 bộ, các tự, Ngự sử đài để can gián, đàn hặc quan lại.",
   r"<b>Ở địa phương</b>: năm 1466 chia cả nước thành 12 đạo thừa tuyên và phủ Trung Đô; năm 1471 lập thêm thừa tuyên Quảng Nam ⇒ <b>13 đạo thừa tuyên</b>. Dưới đạo là phủ, huyện (châu), xã. Mỗi đạo có <b>3 ti</b>: Đô ti (quân sự), Thừa ti (dân sự, hành chính), Hiến ti (thanh tra, giám sát, xét xử) – phân quyền để kiềm chế lẫn nhau. Tuyển chọn quan lại chủ yếu qua <b>khoa cử</b>; có chế độ khảo khóa (đánh giá) định kì.",
   r"<b>Luật pháp và các lĩnh vực khác</b>: ban hành <b>Quốc triều hình luật (Bộ luật Hồng Đức)</b> – bộ luật hoàn chỉnh nhất thời phong kiến Việt Nam, bảo vệ quyền lợi của vua, nhà nước, đồng thời có điều khoản bảo vệ quyền lợi phụ nữ; thực hiện phép <b>quân điền</b>, lộc điền; tổ chức lại quân đội; đề cao Nho giáo, phát triển giáo dục, khoa cử. <b>Ý nghĩa</b>: bộ máy nhà nước quân chủ trung ương tập quyền đạt đến đỉnh cao, chặt chẽ; Đại Việt thế kỉ XV trở thành quốc gia cường thịnh nhất Đông Nam Á.",
  ], S(420, 150, R(150, 8, 120, 28, "s f1", 8) + T(210, 27, "Vua", "t b") + L(210, 36, 210, 50, "s") + L(70, 50, 350, 50, "s") + L(70, 50, 70, 62, "s") + L(210, 50, 210, 62, "s") + L(350, 50, 350, 62, "s")
     + R(10, 62, 120, 40, "s f2", 8) + T(70, 80, "6 bộ", "t b") + T(70, 95, "Lại, Hộ, Lễ, Binh…", "t sm")
     + R(150, 62, 120, 40, "s", 8) + T(210, 80, "6 khoa", "t b") + T(210, 95, "giám sát 6 bộ", "t sm")
     + R(290, 62, 120, 40, "s f2", 8) + T(350, 80, "13 thừa tuyên", "t b") + T(350, 95, "phủ – huyện – xã", "t sm")
     + L(350, 102, 350, 112, "s") + R(260, 112, 150, 30, "s f1", 8) + T(335, 132, "Đô ti – Thừa ti – Hiến ti", "t sm")
     + T(10, 132, "Bỏ tướng quốc, đại hành khiển…", "t it", "start"), cap="Bộ máy nhà nước sau cải cách Lê Thánh Tông"),
  [(r"Giải thích mục đích của biện pháp cải cách", r"Đặt biện pháp trong bối cảnh → chỉ ra nó khắc phục hạn chế nào → tác dụng (tập quyền, chống lạm quyền).",
    [(r"Vì sao Lê Thánh Tông bãi bỏ chức tướng quốc, đại hành khiển và chia mỗi đạo thừa tuyên thành 3 ti?", [
      r"Các chức vụ trung gian nắm quyền lớn dễ dẫn đến lộng quyền, uy hiếp ngôi vua ⇒ bãi bỏ để vua trực tiếp nắm quyền.",
      r"Chia 3 ti (quân sự – hành chính – giám sát) giúp phân tán quyền lực, các ti kiểm soát, kiềm chế lẫn nhau, tránh cát cứ.",
      r"Vậy mục đích là tập trung quyền lực vào tay vua, tăng cường tính thống nhất và hiệu quả của bộ máy nhà nước trung ương tập quyền."])]),
   (r"Tính khoảng thời gian", r"Năm sau trừ năm trước.",
    [(r"Từ khi Lê Lợi lên ngôi (1428) đến khi lập thừa tuyên Quảng Nam (1471) là bao nhiêu năm? Lê Thánh Tông trị vì bao nhiêu năm (1460 – 1497)?", [
      r"$1471 - 1428 = 43$ năm.",
      r"$1497 - 1460 = 37$ năm.",
      r"Vậy cách nhau 43 năm; Lê Thánh Tông trị vì khoảng 37 năm – thời gian dài nhất thời Lê sơ."])]),
  ]),
 U(r"Bài 11. Cuộc cải cách của Minh Mạng (nửa đầu thế kỉ XIX)", [
   r"<b>Bối cảnh</b>: nhà Nguyễn thành lập năm 1802 (Gia Long). Thời Gia Long, cả nước chia ba vùng: Bắc Thành và Gia Định Thành (do tổng trấn cai quản với quyền lực rất lớn), vùng giữa do triều đình trực tiếp quản lí ⇒ quyền lực phân tán, thiếu thống nhất. Minh Mạng lên ngôi năm 1820 (trị vì 1820 – 1841), tiến hành cải cách toàn diện, mạnh mẽ nhất trong những năm 1831 – 1832.",
   r"<b>Ở trung ương</b>: lập Văn thư phòng (1820), năm 1829 đổi thành <b>Nội các</b> (giúp vua xử lí văn thư, khởi thảo chiếu chỉ); năm 1834 lập <b>Cơ mật viện</b> (tư vấn về quân sự, quốc phòng, việc hệ trọng); kiện toàn 6 bộ, Đô sát viện (giám sát quan lại); quy định chặt chẽ chế độ làm việc, kiểm tra, giám sát. Năm 1838 đổi quốc hiệu Việt Nam thành <b>Đại Nam</b>.",
   r"<b>Ở địa phương</b>: năm 1831 – 1832 bãi bỏ Bắc Thành và Gia Định Thành, chia cả nước thành <b>30 tỉnh và 1 phủ Thừa Thiên</b> (kinh đô Huế). Đứng đầu tỉnh là tổng đốc (thường quản 2 – 3 tỉnh) hoặc tuần phủ; bên dưới có bố chính sứ (hành chính, tài chính), án sát sứ (tư pháp), lãnh binh (quân sự). Dưới tỉnh là phủ, huyện (châu), tổng, xã. Áp dụng <b>chế độ hồi tị</b> (quan không được làm việc ở quê hương mình, không làm cùng nơi với người thân) để hạn chế bè phái, tham nhũng.",
   r"<b>Lĩnh vực khác</b>: tổ chức quân đội thống nhất, chính quy; lập lại sổ địa bạ, cải cách chế độ thuế; coi trọng khoa cử, Nho giáo; khẳng định chủ quyền biển đảo (năm 1836 sai Phạm Hữu Nhật ra Hoàng Sa cắm mốc, đo vẽ bản đồ). <b>Ý nghĩa</b>: hoàn thiện bộ máy nhà nước quân chủ trung ương tập quyền, thống nhất hành chính trên cả nước – cơ sở cho đơn vị hành chính cấp tỉnh về sau. <b>Hạn chế</b>: thiên về chính trị – hành chính, chưa giải quyết được những vấn đề kinh tế – xã hội; bảo thủ, chưa đổi mới theo hướng hiện đại.",
  ], S(400, 110, two("Trước cải cách", "Bắc Thành – Gia Định Thành", "tổng trấn quyền lớn", "Sau 1831 – 1832", "30 tỉnh + phủ Thừa Thiên", "do triều đình quản lí", W=400), cap="Thay đổi hành chính địa phương dưới thời Minh Mạng"),
  [(r"So sánh các cuộc cải cách", r"Lập bảng: thời gian – người tiến hành – biện pháp chính – kết quả; tìm điểm giống, khác.",
    [(r"Nêu điểm giống nhau giữa cải cách của Lê Thánh Tông và cải cách của Minh Mạng.", [
      r"Mục tiêu: đều nhằm tập trung quyền lực vào tay vua, xây dựng nhà nước quân chủ trung ương tập quyền vững mạnh.",
      r"Biện pháp: kiện toàn bộ máy trung ương (6 bộ, cơ quan giám sát); chia lại đơn vị hành chính (13 đạo thừa tuyên / 30 tỉnh + phủ Thừa Thiên); phân quyền ở địa phương để kiềm chế lẫn nhau; tuyển quan qua khoa cử.",
      r"Kết quả: bộ máy chặt chẽ, quản lí thống nhất trên cả nước.",
      r"Vậy hai cuộc cải cách giống nhau ở mục tiêu tập quyền, biện pháp kiện toàn bộ máy và chia lại hành chính, đều đạt kết quả lớn."])]),
   (r"Nhận biết chính sách và tác dụng", r"Nêu nội dung chính sách → tác dụng đối với bộ máy nhà nước.",
    [(r"Chế độ hồi tị thời Minh Mạng quy định gì và có tác dụng gì?", [
      r"Quy định: quan lại không được làm quan ở quê mình, ở nơi có họ hàng, người thân; người thân không làm cùng một nơi.",
      r"Tác dụng: hạn chế quan lại kết bè phái, cậy thế họ hàng, nhũng nhiễu dân; tăng tính khách quan khi xử việc.",
      r"Vậy chế độ hồi tị góp phần chống tham nhũng, cục bộ, giữ kỉ cương bộ máy nhà nước."])]),
  ]),
 ]),
# ===================== CHỦ ĐỀ 6 =====================
CH(r"Chủ đề 6. Lịch sử bảo vệ chủ quyền, các quyền và lợi ích hợp pháp của Việt Nam ở Biển Đông", [
  r"Vị trí, tầm quan trọng chiến lược của Biển Đông đối với khu vực, thế giới và Việt Nam; các quần đảo Hoàng Sa, Trường Sa.",
  r"Quá trình xác lập, thực thi chủ quyền của Việt Nam đối với Hoàng Sa, Trường Sa từ thế kỉ XVII đến nay; các sự kiện 1974, 1988.",
  r"Chủ trương giải quyết tranh chấp bằng biện pháp hòa bình trên cơ sở luật pháp quốc tế (UNCLOS 1982, Luật Biển Việt Nam 2012, DOC 2002).",
 ], [
 U(r"Bài 12. Vị trí và tầm quan trọng của Biển Đông", [
   r"<b>Biển Đông</b> là biển nửa kín, diện tích khoảng <b>3,5 triệu km²</b>, là một trong những biển lớn nhất thế giới, nằm ở phía tây Thái Bình Dương, trải dài từ khoảng vĩ độ 3° đến 26° Bắc. Có <b>9 quốc gia</b> ven biển: Việt Nam, Trung Quốc, Phi-líp-pin, Ma-lai-xi-a, Bru-nây, In-đô-nê-xi-a, Thái Lan, Cam-pu-chia, Xin-ga-po và vùng lãnh thổ Đài Loan.",
   r"<b>Tầm quan trọng với khu vực và thế giới</b>: nằm trên tuyến hàng hải huyết mạch nối Thái Bình Dương với Ấn Độ Dương, châu Á với châu Âu, châu Phi, Trung Đông (qua eo biển Ma-lắc-ca); lượng hàng hóa và dầu mỏ vận chuyển qua rất lớn. Biển Đông giàu tài nguyên: dầu mỏ, khí tự nhiên, băng cháy, hải sản phong phú; có vị trí chiến lược về quốc phòng – an ninh, là nơi cạnh tranh ảnh hưởng của các nước lớn.",
   r"<b>Đối với Việt Nam</b>: Biển Đông bao bọc phía đông và nam đất liền, đường bờ biển dài khoảng <b>3 260 km</b>; vùng biển rộng khoảng 1 triệu km², có hàng nghìn đảo lớn nhỏ, trong đó có hai quần đảo xa bờ <b>Hoàng Sa</b> (thuộc thành phố Đà Nẵng) và <b>Trường Sa</b> (thuộc tỉnh Khánh Hòa). Các đảo, quần đảo là «tiền tiêu» bảo vệ đất liền, là căn cứ để xác lập vùng biển, thềm lục địa.",
   r"Biển Đông tạo điều kiện phát triển kinh tế biển: khai thác dầu khí (Bạch Hổ, Đại Hùng…), đánh bắt – nuôi trồng thủy sản, giao thông vận tải biển (cảng Hải Phòng, Đà Nẵng, Cái Mép – Thị Vải…), du lịch biển đảo (Hạ Long, Nha Trang, Phú Quốc…); đồng thời có thiên tai (bão, áp thấp nhiệt đới, nước biển dâng) cần phòng chống.",
  ], S(420, 220,
     P([(60, 20), (110, 30), (130, 60), (115, 100), (140, 130), (165, 165), (150, 200), (120, 205)], "s", False)
     + P([(60, 20), (150, 14), (240, 12), (290, 20)], "s g", False) + T(175, 32, "TRUNG QUỐC", "t sm")
     + E(312, 34, 6, 12, "s g") + T(328, 38, "Đài Loan", "t sm", "start")
     + P([(318, 70), (332, 110), (322, 150), (312, 178)], "s g", False) + T(342, 128, "Phi-líp-pin", "t sm", "start")
     + P([(200, 212), (260, 200), (330, 205)], "s g", False) + T(300, 192, "Ma-lai-xi-a, Bru-nây", "t sm")
     + E(215, 72, 36, 15, "s d") + T(215, 76, "Hoàng Sa", "t sm a") + E(240, 150, 40, 16, "s d") + T(240, 154, "Trường Sa", "t sm a")
     + T(60, 140, "VIỆT NAM", "t b") + T(205, 112, "BIỂN ĐÔNG", "t it") + T(385, 70, "Thái Bình", "t sm") + T(385, 84, "Dương", "t sm") + Ar(340, 76, 355, 76, "s a"),
     cap="Sơ đồ đơn giản: Biển Đông và hai quần đảo Hoàng Sa, Trường Sa (không theo tỉ lệ)"),
  [(r"Trình bày tầm quan trọng chiến lược", r"Nêu theo ba mặt: giao thông – hàng hải; kinh tế – tài nguyên; quốc phòng – an ninh; rồi liên hệ với Việt Nam.",
    [(r"Chứng minh Biển Đông có vị trí quan trọng đối với Việt Nam.", [
      r"Quốc phòng – an ninh: Biển Đông là «cửa ngõ» và tuyến phòng thủ hướng đông của đất nước; các đảo, quần đảo là tiền tiêu.",
      r"Kinh tế: dầu khí, hải sản, giao thông biển, du lịch đóng góp lớn cho nền kinh tế; nhiều tỉnh, thành phố giáp biển.",
      r"Giao lưu, hội nhập: các cảng biển nối Việt Nam với tuyến hàng hải quốc tế.",
      r"Vậy Biển Đông có vai trò chiến lược về quốc phòng – an ninh, kinh tế và hội nhập quốc tế đối với Việt Nam."])]),
   (r"Đổi đơn vị hải lí", r"1 hải lí = 1 852 m = 1,852 km. Đổi: số km = số hải lí × 1,852.",
    [(r"Lãnh hải rộng 12 hải lí, vùng đặc quyền kinh tế rộng 200 hải lí tính từ đường cơ sở. Đổi ra ki-lô-mét.", [
      r"$12 \times 1{,}852 = 22{,}224$ km.",
      r"$200 \times 1{,}852 = 370{,}4$ km.",
      r"Vậy lãnh hải rộng khoảng 22,2 km; vùng đặc quyền kinh tế kéo dài khoảng 370,4 km tính từ đường cơ sở."])]),
  ]),
 U(r"Bài 13. Việt Nam và Biển Đông: quá trình xác lập và thực thi chủ quyền", [
   r"<b>Thời chúa Nguyễn</b> (thế kỉ XVII – XVIII): lập <b>đội Hoàng Sa</b> (người làng An Vĩnh, cù lao Ré – Lý Sơn, Quảng Ngãi) hằng năm ra Hoàng Sa khai thác sản vật, đo đạc, quản lí; sau đó lập thêm <b>đội Bắc Hải</b> hoạt động ở Trường Sa và các đảo phía nam. Các tư liệu: <i>Toản tập Thiên Nam tứ chí lộ đồ thư</i> (Đỗ Bá, thế kỉ XVII) ghi «Bãi Cát Vàng»; <i>Phủ biên tạp lục</i> (Lê Quý Đôn, 1776).",
   r"<b>Thời nhà Nguyễn</b>: năm 1816 vua Gia Long sai thủy quân ra Hoàng Sa cắm cờ, đo đạc thủy trình; thời Minh Mạng (1833 – 1836) cho dựng miếu, lập bia, trồng cây; năm 1836 sai Phạm Hữu Nhật ra cắm cột mốc, vẽ bản đồ. Hoàng Sa, Trường Sa được ghi trong bản đồ <i>Đại Nam nhất thống toàn đồ</i> (khoảng 1838). <b>Thời Pháp thuộc</b>: Pháp nhân danh Việt Nam quản lí – năm 1933 sáp nhập Trường Sa vào tỉnh Bà Rịa, năm 1938 lập đơn vị hành chính Hoàng Sa thuộc tỉnh Thừa Thiên, dựng bia chủ quyền.",
   r"<b>Sau năm 1945</b>: tại Hội nghị San Phran-xi-xcô (9 – 1951), đại diện Việt Nam tuyên bố chủ quyền đối với Hoàng Sa, Trường Sa mà không có nước nào phản đối. Chính quyền Việt Nam Cộng hòa quản lí hai quần đảo đến năm 1974 – 1975. Tháng 1 – 1974, Trung Quốc dùng vũ lực chiếm toàn bộ quần đảo Hoàng Sa (trước đó đã chiếm nhóm đảo phía đông năm 1956). Tháng 4 – 1975, Hải quân nhân dân Việt Nam giải phóng các đảo ở Trường Sa do quân đội Sài Gòn đóng giữ. Ngày <b>14 – 3 – 1988</b>, Trung Quốc tấn công chiếm đảo Gạc Ma, 64 chiến sĩ Hải quân Việt Nam hi sinh.",
   r"Hiện nay Việt Nam tổ chức hai đơn vị hành chính <b>Hoàng Sa</b> (thuộc Đà Nẵng) và <b>Trường Sa</b> (thuộc Khánh Hòa) – trước là huyện đảo, từ năm 2025 là đặc khu. Lưu ý: chủ quyền của Việt Nam được xác lập <b>sớm, liên tục, hòa bình</b>, phù hợp luật pháp quốc tế (nguyên tắc chiếm hữu thật sự).",
  ], S(420, 112, tla([("TK XVII", "đội Hoàng Sa"), ("1816", "Gia Long cắm cờ"), ("1836", "cắm mốc"), ("1938", "Pháp lập ĐV HS"), ("1951", "San Phran-xi-xcô"), ("1974", "TQ chiếm HS"), ("1988", "Gạc Ma")], W=420), cap="Các mốc xác lập, thực thi và bảo vệ chủ quyền Hoàng Sa, Trường Sa"),
  [(r"Chứng minh chủ quyền dựa trên bằng chứng lịch sử", r"Nêu bằng chứng theo trình tự thời gian: tư liệu – hoạt động của nhà nước (đội Hoàng Sa, cắm mốc, lập đơn vị hành chính) – sự thừa nhận quốc tế; chỉ ra tính liên tục, hòa bình.",
    [(r"Dựa vào những bằng chứng nào để khẳng định Việt Nam có chủ quyền đối với quần đảo Hoàng Sa?", [
      r"Từ thế kỉ XVII, các chúa Nguyễn lập đội Hoàng Sa khai thác, quản lí – thể hiện sự chiếm hữu của nhà nước.",
      r"Nhà Nguyễn tiếp tục: Gia Long cắm cờ (1816), Minh Mạng cắm mốc, dựng bia (1836); thời Pháp lập đơn vị hành chính (1938).",
      r"Tuyên bố tại Hội nghị San Phran-xi-xcô (1951) không bị nước nào phản đối.",
      r"Vậy chủ quyền của Việt Nam đối với Hoàng Sa được xác lập sớm, thực thi liên tục, hòa bình, có đầy đủ cơ sở lịch sử và pháp lí."])]),
  ]),
 U(r"Bài 13 (tiếp). Chủ trương, biện pháp bảo vệ chủ quyền ở Biển Đông", [
   r"<b>Chủ trương</b>: Việt Nam kiên quyết, kiên trì bảo vệ chủ quyền, quyền chủ quyền, quyền tài phán và lợi ích hợp pháp ở Biển Đông; giải quyết các tranh chấp <b>bằng biện pháp hòa bình</b>, trên cơ sở luật pháp quốc tế, đặc biệt là <b>Công ước Liên hợp quốc về Luật biển năm 1982 (UNCLOS)</b>; giữ vững môi trường hòa bình, ổn định để phát triển.",
   r"<b>Cơ sở pháp lí</b>: Việt Nam phê chuẩn UNCLOS năm 1994; Quốc hội thông qua <b>Luật Biển Việt Nam</b> ngày 21 – 6 – 2012 (có hiệu lực từ 1 – 1 – 2013). Các vùng biển: <b>nội thủy</b> (phía trong đường cơ sở); <b>lãnh hải</b> rộng 12 hải lí; <b>vùng tiếp giáp lãnh hải</b> rộng 12 hải lí phía ngoài lãnh hải; <b>vùng đặc quyền kinh tế</b> rộng 200 hải lí tính từ đường cơ sở; <b>thềm lục địa</b> (đáy biển và lòng đất dưới đáy biển, tối thiểu 200 hải lí, có thể mở rộng nhưng không quá 350 hải lí).",
   r"<b>Hoạt động ngoại giao, hợp tác</b>: ASEAN và Trung Quốc kí <b>Tuyên bố về ứng xử của các bên ở Biển Đông (DOC)</b> ngày 4 – 11 – 2002, đang đàm phán Bộ quy tắc ứng xử (COC); Việt Nam – Trung Quốc kí Hiệp định phân định Vịnh Bắc Bộ (25 – 12 – 2000); Việt Nam phân định thềm lục địa, vùng đặc quyền kinh tế với Thái Lan (1997), In-đô-nê-xi-a… Đồng thời xây dựng lực lượng Hải quân, Cảnh sát biển, Kiểm ngư; phát triển kinh tế biển, hỗ trợ ngư dân bám biển.",
   r"Trách nhiệm của học sinh: tìm hiểu, tuyên truyền đúng về chủ quyền biển đảo dựa trên tư liệu tin cậy; ủng hộ các hoạt động hướng về biển đảo («Vì Trường Sa thân yêu»…); bảo vệ môi trường biển; tỉnh táo trước thông tin sai lệch.",
  ], S(420, 130, L(20, 20, 20, 110, "s a") + T(22, 124, "đường cơ sở", "t sm a", "start")
     + R(20, 30, 60, 50, "s f1") + T(50, 60, "12 hl", "t sm")
     + R(80, 30, 60, 50, "s f2") + T(110, 60, "12 hl", "t sm")
     + R(140, 30, 270, 50, "s") + L(140, 30, 140, 80, "s d")
     + T(50, 22, "lãnh hải", "t sm") + T(110, 22, "tiếp giáp", "t sm") + T(275, 22, "vùng đặc quyền kinh tế", "t sm")
     + Ar(24, 95, 406, 95, "s") + Ar(406, 95, 24, 95, "s") + T(215, 110, "200 hải lí tính từ đường cơ sở", "t sm b"), cap="Các vùng biển theo UNCLOS 1982 và Luật Biển Việt Nam 2012 (không theo tỉ lệ)"),
  [(r"Xác định vùng biển theo khoảng cách", r"Đo từ đường cơ sở: 0 – 12 hải lí: lãnh hải; 12 – 24 hải lí: vùng tiếp giáp lãnh hải; 24 – 200 hải lí: phần còn lại của vùng đặc quyền kinh tế (vùng đặc quyền kinh tế tính chung từ đường cơ sở đến 200 hải lí, không kể lãnh hải).",
    [(r"Một tàu cá Việt Nam đang hoạt động cách đường cơ sở 150 km. Tàu đang ở vùng biển nào của Việt Nam?", [
      r"Đổi: $150 : 1{,}852 \approx 81$ hải lí.",
      r"$24 < 81 < 200$ ⇒ nằm ngoài vùng tiếp giáp lãnh hải nhưng trong phạm vi 200 hải lí.",
      r"Vậy tàu đang ở trong vùng đặc quyền kinh tế của Việt Nam."])]),
   (r"Giải thích chủ trương hòa bình", r"Nêu chủ trương → cơ sở (luật pháp quốc tế, lợi ích) → ý nghĩa.",
    [(r"Vì sao Việt Nam chủ trương giải quyết tranh chấp ở Biển Đông bằng biện pháp hòa bình?", [
      r"Phù hợp Hiến chương Liên hợp quốc, UNCLOS 1982 và xu thế hòa bình, hợp tác của thế giới.",
      r"Giữ môi trường ổn định để phát triển đất nước, tránh xung đột gây tổn thất; tranh thủ sự ủng hộ của cộng đồng quốc tế.",
      r"Hòa bình nhưng kiên quyết: vẫn tăng cường sức mạnh quốc phòng, thực thi chủ quyền trên thực địa.",
      r"Vậy giải quyết bằng biện pháp hòa bình vừa phù hợp luật pháp quốc tế, vừa bảo vệ lâu dài chủ quyền và lợi ích của Việt Nam."])]),
  ]),
 ]),
]
G = {"11": G11}
