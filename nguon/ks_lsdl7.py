# Sổ tay Lịch sử và Địa lí 7 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Lịch sử và Địa lí"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def boxes(items, y=30, w=104, h=46, gap=14, W=360, cls=("s f1", "s f2")):
    """Hàng hộp nối bằng mũi tên: items là list (tiêu đề, dòng phụ)."""
    n = len(items); tot = n * w + (n - 1) * gap; x = (W - tot) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, y0=12, w=106, W=360):
    """Sơ đồ cây 1 gốc – nhiều nhánh: kids là list (tiêu đề, dòng phụ)."""
    n = len(kids); rw = max(160, len(root) * 8.6 + 24); out = R(W / 2 - rw / 2, y0, rw, 30, "s f1", 8) + T(W / 2, y0 + 20, root, "t b")
    step = W / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(W / 2, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 44, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "")
    return out

def two(a, a2, b, b2, W=360):
    m = W / 2
    return (R(10, 22, m - 20, 62, "s f1", 8) + T(m / 2, 46, a, "t b") + T(m / 2, 68, a2, "t sm")
            + R(m + 10, 22, m - 20, 62, "s f2", 8) + T(m + m / 2, 46, b, "t b") + T(m + m / 2, 68, b2, "t sm"))

def tl(ev, W=380, x0=50):
    """Trục thời gian: ev là list (năm, sự kiện); sự kiện so le hai hàng."""
    n = len(ev); x1 = W - x0; out = Ar(10, 46, W - 8, 46, "s")
    for i, (y, s) in enumerate(ev):
        x = x0 + (x1 - x0) * i / max(1, n - 1)
        out += C(x, 46, 5, "s f1") + T(x, 32, y, "t b")
        yy = 70 if i % 2 == 0 else 88
        out += L(x, 52, x, yy - 11, "s g") + T(x, yy, s, "t sm")
    return out

def zones(rows, x=20, y=14, w=200, h=20, W=360):
    """Các dải xếp chồng (đới khí hậu, tầng…): rows là list (nhãn trong dải, chú thích bên phải)."""
    out = ""
    for i, (a, b) in enumerate(rows):
        out += R(x, y + i * h, w, h, ("s f1", "s f2", "s thin")[i % 3]) + T(x + w / 2, y + i * h + 14, a, "t sm")
        if b: out += T(x + w + 10, y + i * h + 14, b, "t sm", "start")
    return out

G7 = [
# ===================== PHÂN MÔN LỊCH SỬ =====================
CH(r"Lịch sử – Chương 1. Tây Âu từ thế kỉ V đến nửa đầu thế kỉ XVI", [
  r"Chế độ phong kiến Tây Âu hình thành trên cơ sở người Giéc-man xâm chiếm Đế quốc Tây La Mã (năm 476).",
  r"Các cuộc phát kiến địa lí (cuối thế kỉ XV – đầu thế kỉ XVI) thúc đẩy quan hệ sản xuất tư bản chủ nghĩa ra đời.",
  r"Phong trào Văn hoá Phục hưng và Cải cách tôn giáo là cuộc đấu tranh của giai cấp tư sản trên lĩnh vực văn hoá – tư tưởng.",
 ], [
 U(r"Quá trình hình thành và phát triển của chế độ phong kiến ở Tây Âu", [
   r"Năm <b>476</b>, Đế quốc Tây La Mã bị người Giéc-man tiêu diệt. Người Giéc-man lập nhiều vương quốc mới, chiếm ruộng đất của chủ nô cũ, phong tước vị và chia đất cho quý tộc, tướng lĩnh ⇒ xuất hiện tầng lớp <b>lãnh chúa</b>. Nô lệ và nông dân mất đất trở thành <b>nông nô</b>, phụ thuộc lãnh chúa.",
   r"<b>Lãnh địa phong kiến</b> là vùng đất rộng do lãnh chúa làm chủ, có lâu đài, nhà thờ, đất canh tác, đồng cỏ…; nông nô nhận đất cày cấy và nộp tô, thuế. Lãnh địa là đơn vị kinh tế <b>tự cấp, tự túc</b>, đồng thời là đơn vị chính trị độc lập (lãnh chúa có quân đội, tòa án riêng).",
   r"Từ <b>thế kỉ XI</b>, sản xuất phát triển, thợ thủ công tách khỏi lãnh địa, lập xưởng ở nơi giao thông thuận tiện ⇒ <b>thành thị trung đại</b> ra đời; cư dân gồm thợ thủ công và thương nhân (<b>thị dân</b>). Thành thị phá vỡ kinh tế tự nhiên của lãnh địa, góp phần xóa bỏ chế độ phong kiến phân quyền.",
   r"<b>Thiên Chúa giáo</b> giữ vai trò thống trị về tinh thần; Giáo hội có nhiều ruộng đất, là chỗ dựa của chế độ phong kiến. Lưu ý: phong kiến Tây Âu ban đầu <b>phân quyền</b> (vua không có thực quyền) rồi dần chuyển sang tập quyền.",
  ], S(360, 120, tree("Xã hội phong kiến Tây Âu", [("Lãnh chúa", "chủ lãnh địa"), ("Nông nô", "nộp tô, thuế"), ("Thị dân", "thành thị XI")]), cap="Các tầng lớp chính của xã hội phong kiến Tây Âu"),
  [(r"Giải thích sự hình thành xã hội phong kiến", r"Xác định ai trở thành lãnh chúa (quý tộc Giéc-man, tướng lĩnh, quý tộc La Mã cũ) và ai trở thành nông nô (nô lệ được giải phóng, nông dân công xã mất đất); nêu quan hệ bóc lột giữa hai bên.",
    [(r"Các giai cấp cơ bản của xã hội phong kiến Tây Âu hình thành như thế nào? Quan hệ giữa chúng ra sao?", [
      r"Người Giéc-man chiếm đất của Tây La Mã, chia cho quý tộc, tướng lĩnh; họ được phong tước vị, trở thành lãnh chúa.",
      r"Nô lệ được giải phóng và nông dân công xã bị mất ruộng phải nhận đất của lãnh chúa để cày cấy, trở thành nông nô.",
      r"Nông nô nộp tô, thuế và lao dịch cho lãnh chúa; lãnh chúa sống bằng sự bóc lột nông nô.",
      r"Vậy xã hội phong kiến Tây Âu có hai giai cấp cơ bản là lãnh chúa và nông nô, quan hệ giữa họ là quan hệ bóc lột."])]),
   (r"Vai trò của thành thị trung đại", r"Nêu về kinh tế (thúc đẩy sản xuất, buôn bán), chính trị (góp phần thống nhất quốc gia), văn hoá (trường đại học, tầng lớp trí thức).",
    [(r"Thành thị trung đại có vai trò gì đối với xã hội Tây Âu?", [
      r"Kinh tế: thúc đẩy thủ công nghiệp và thương nghiệp, phá vỡ nền kinh tế tự cấp tự túc của lãnh địa.",
      r"Chính trị: thị dân ủng hộ nhà vua chống lãnh chúa cát cứ, góp phần thống nhất đất nước.",
      r"Văn hoá: nhiều trường đại học ra đời (Bô-lô-nha, Pa-ri, Ốc-xphớt), hình thành tầng lớp trí thức mới.",
      r"Vậy thành thị trung đại là nhân tố quan trọng làm chế độ phong kiến phân quyền suy yếu."])]),
  ]),
 U(r"Các cuộc phát kiến địa lí và sự hình thành quan hệ sản xuất tư bản chủ nghĩa ở Tây Âu", [
   r"<b>Nguyên nhân</b>: sản xuất phát triển, nhu cầu vàng bạc, hương liệu, thị trường tăng; con đường buôn bán qua Tây Á bị người A-rập, Thổ Nhĩ Kì kiểm soát. <b>Điều kiện</b>: tiến bộ về khoa học (hiểu biết Trái Đất hình cầu), kĩ thuật hàng hải (la bàn, tàu ca-ra-ven).",
   r"<b>Các cuộc phát kiến tiêu biểu</b>: B. Đi-a-xơ vòng qua cực Nam châu Phi (<b>1487</b>, mũi Hảo Vọng); C. Cô-lôm-bô đến châu Mỹ (<b>1492</b>); Va-xcô đơ Ga-ma đến Ca-li-cút – Ấn Độ (<b>1497 – 1498</b>); Ph. Ma-gien-lan thực hiện chuyến đi vòng quanh thế giới (<b>1519 – 1522</b>).",
   r"<b>Quan hệ sản xuất tư bản chủ nghĩa</b> hình thành nhờ quá trình <b>tích lũy tư bản nguyên thủy</b>: tích lũy vốn (cướp bóc thuộc địa, buôn bán nô lệ) và tạo ra đội ngũ người lao động làm thuê (rào đất cướp ruộng nông dân – phong trào “rào đất cướp ruộng” ở Anh).",
   r"Xuất hiện các hình thức kinh doanh mới: <b>công trường thủ công</b>, <b>công ti thương mại</b>, <b>trang trại</b>. Xã hội hình thành hai giai cấp mới: <b>tư sản</b> (chủ xưởng, chủ đồn điền, thương nhân giàu) và <b>vô sản</b> (người làm thuê, bị bóc lột sức lao động).",
  ], S(380, 110, tl([("1487", "Đi-a-xơ"), ("1492", "Cô-lôm-bô"), ("1498", "Đơ Ga-ma"), ("1519–1522", "Ma-gien-lan")]), cap="Các cuộc phát kiến địa lí tiêu biểu"),
  [(r"Xác định nhà phát kiến – hành trình – thời gian", r"Ghi nhớ theo thứ tự thời gian: Đi-a-xơ (1487) → Cô-lôm-bô (1492) → Va-xcô đơ Ga-ma (1497 – 1498) → Ma-gien-lan (1519 – 1522).",
    [(r"Ai là người đầu tiên tìm ra đường biển từ châu Âu đến Ấn Độ? Ai đã đi vòng quanh thế giới?", [
      r"Va-xcô đơ Ga-ma xuất phát từ Bồ Đào Nha năm 1497, vòng qua mũi Hảo Vọng, đến Ca-li-cút (Ấn Độ) tháng 5 năm 1498.",
      r"Ma-gien-lan dẫn đoàn thuyền Tây Ban Nha đi về phía tây (1519), vượt Đại Tây Dương, qua eo biển phía nam châu Mỹ vào Thái Bình Dương; ông bị giết ở Phi-líp-pin (1521), đoàn còn lại về tới Tây Ban Nha năm 1522.",
      r"Vậy Va-xcô đơ Ga-ma mở đường biển sang Ấn Độ; đoàn thám hiểm của Ma-gien-lan hoàn thành chuyến đi vòng quanh thế giới đầu tiên."])]),
   (r"Giải thích sự ra đời của giai cấp tư sản và vô sản", r"Tư sản: người có vốn, mở công trường, công ti, trang trại. Vô sản: người mất tư liệu sản xuất, phải bán sức lao động.",
    [(r"Giai cấp tư sản và vô sản ở Tây Âu hình thành từ những tầng lớp nào?", [
      r"Tư sản gồm chủ xưởng, chủ đồn điền, thương nhân giàu và một số quý tộc chuyển sang kinh doanh.",
      r"Vô sản gồm nông dân bị cướp ruộng đất, thợ thủ công bị phá sản, phải vào làm thuê trong các xưởng.",
      r"Vậy quan hệ giữa tư sản (bóc lột) và vô sản (làm thuê) chính là quan hệ sản xuất tư bản chủ nghĩa."])]),
  ]),
 U(r"Phong trào Văn hoá Phục hưng và Cải cách tôn giáo", [
   r"<b>Văn hoá Phục hưng</b> (thế kỉ XIV – XVII) bắt đầu ở <b>I-ta-li-a</b> rồi lan ra Tây Âu: “phục hưng” tinh thần văn hoá Hy Lạp – La Mã cổ đại, đề cao giá trị con người (chủ nghĩa nhân văn), phê phán Giáo hội và tư tưởng phong kiến.",
   r"<b>Thành tựu tiêu biểu</b>: Lê-ô-na-đô đa Vin-xi (tranh <i>Nàng Mô-na Li-sa</i>, <i>Bữa ăn tối cuối cùng</i>), Mi-ken-lăng-giơ (tượng <i>Đa-vít</i>), Sếch-xpia (<i>Rô-mê-ô và Giu-li-ét</i>, <i>Hăm-lét</i>), Xéc-van-téc (<i>Đôn Ki-hô-tê</i>); Cô-péc-ních đưa ra <b>thuyết Nhật tâm</b>, Ga-li-lê bảo vệ và phát triển thuyết này.",
   r"<b>Cải cách tôn giáo</b> mở đầu năm <b>1517</b> khi M. Lu-thơ (Đức) công bố <b>95 luận đề</b> phê phán việc bán “thẻ miễn tội” của Giáo hội; sau đó lan sang Thụy Sĩ (Can-vanh), Anh, Pháp… Kết quả: <b>đạo Tin Lành</b> ra đời; Ki-tô giáo phân hoá thành Cựu giáo (Công giáo) và Tân giáo (Tin Lành).",
   r"Ý nghĩa chung: đây là cuộc đấu tranh của giai cấp tư sản trên lĩnh vực văn hoá – tư tưởng, mở đường cho xã hội tư bản phát triển. Lưu ý: Cải cách tôn giáo không xoá bỏ Ki-tô giáo mà đòi đổi mới Giáo hội.",
  ], S(360, 110, two("Văn hoá Phục hưng", "thế kỉ XIV – XVII, I-ta-li-a", "Cải cách tôn giáo", "1517, Lu-thơ – Đức"), cap="Hai phong trào văn hoá – tư tưởng của tư sản"),
  [(r"Nối tác giả với tác phẩm, thành tựu", r"Chia nhóm: hội hoạ – điêu khắc (Lê-ô-na-đô, Mi-ken-lăng-giơ, Ra-pha-en); văn học (Sếch-xpia, Xéc-van-téc); khoa học (Cô-péc-ních, Ga-li-lê).",
    [(r"Nối: (1) Sếch-xpia; (2) Cô-péc-ních; (3) Lê-ô-na-đô đa Vin-xi; (4) Xéc-van-téc với (a) <i>Đôn Ki-hô-tê</i>; (b) <i>Nàng Mô-na Li-sa</i>; (c) <i>Rô-mê-ô và Giu-li-ét</i>; (d) thuyết Nhật tâm.", [
      r"Sếch-xpia là nhà soạn kịch người Anh, tác giả <i>Rô-mê-ô và Giu-li-ét</i> ⇒ (1) – (c).",
      r"Cô-péc-ních (Ba Lan) chứng minh Trái Đất quay quanh Mặt Trời ⇒ (2) – (d).",
      r"Lê-ô-na-đô đa Vin-xi vẽ <i>Nàng Mô-na Li-sa</i> ⇒ (3) – (b); Xéc-van-téc (Tây Ban Nha) viết <i>Đôn Ki-hô-tê</i> ⇒ (4) – (a).",
      r"Vậy: 1 – c, 2 – d, 3 – b, 4 – a."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 2. Trung Quốc và Ấn Độ thời trung đại", [
  r"Trung Quốc từ thế kỉ VII đến giữa thế kỉ XIX: các triều Đường, Tống, Nguyên, Minh, Thanh; thời Đường là thịnh trị.",
  r"Ấn Độ từ thế kỉ IV đến giữa thế kỉ XIX: vương triều Gúp-ta, Vương triều Hồi giáo Đê-li, Đế quốc Mô-gôn.",
 ], [
 U(r"Trung Quốc từ thế kỉ VII đến giữa thế kỉ XIX", [
   r"Các triều đại chính: <b>Đường</b> (618 – 907), Tống (960 – 1279), <b>Nguyên</b> (1271 – 1368, người Mông Cổ), <b>Minh</b> (1368 – 1644), <b>Thanh</b> (1644 – 1911, người Mãn Châu).",
   r"<b>Thời Đường thịnh trị</b>: chính trị – bộ máy nhà nước hoàn chỉnh, tuyển quan lại bằng thi cử (khoa cử); kinh tế – thực hiện <b>chế độ quân điền</b> (chia ruộng công cho nông dân), thủ công nghiệp, thương nghiệp phát triển, “Con đường tơ lụa” mở rộng; đối ngoại – mở rộng lãnh thổ.",
   r"<b>Thành tựu văn hoá</b>: Nho giáo giữ vai trò hệ tư tưởng chính; <b>thơ Đường</b> (Lý Bạch, Đỗ Phủ, Bạch Cư Dị); tiểu thuyết Minh – Thanh: <i>Tam quốc diễn nghĩa</i> (La Quán Trung), <i>Thủy hử</i> (Thi Nại Am), <i>Tây du kí</i> (Ngô Thừa Ân), <i>Hồng lâu mộng</i> (Tào Tuyết Cần); kiến trúc: Tử Cấm Thành (Bắc Kinh).",
   r"<b>Khoa học – kĩ thuật</b>: bốn phát minh lớn – giấy, kĩ thuật in, la bàn, thuốc súng – được hoàn thiện và truyền bá ra thế giới, góp phần quan trọng vào văn minh nhân loại.",
  ], S(380, 110, tl([("618", "Đường"), ("960", "Tống"), ("1271", "Nguyên"), ("1368", "Minh"), ("1644", "Thanh")]), cap="Các triều đại Trung Quốc từ thế kỉ VII"),
  [(r"Chứng minh thời Đường là thời thịnh trị", r"Nêu dẫn chứng theo ba mặt: chính trị (bộ máy, khoa cử), kinh tế (quân điền, thủ công, thương nghiệp), đối ngoại – văn hoá.",
    [(r"Vì sao nói thời Đường là thời kì cường thịnh của chế độ phong kiến Trung Quốc?", [
      r"Chính trị: bộ máy nhà nước từ trung ương đến địa phương được hoàn thiện; mở khoa thi tuyển chọn quan lại.",
      r"Kinh tế: chế độ quân điền giúp nông nghiệp phát triển; thủ công nghiệp, thương nghiệp phồn thịnh, buôn bán với nhiều nước.",
      r"Đối ngoại và văn hoá: lãnh thổ mở rộng; thơ ca đạt đỉnh cao với Lý Bạch, Đỗ Phủ.",
      r"Vậy thời Đường là thời thịnh trị vì đất nước vững mạnh về mọi mặt."])]),
  ]),
 U(r"Ấn Độ từ thế kỉ IV đến giữa thế kỉ XIX", [
   r"<b>Vương triều Gúp-ta</b> (đầu thế kỉ IV – thế kỉ VI): thống nhất miền Bắc Ấn Độ; văn hoá truyền thống Ấn Độ phát triển rực rỡ, chữ Phạn hoàn thiện, Hin-đu giáo hưng thịnh.",
   r"<b>Vương triều Hồi giáo Đê-li</b> (1206 – 1526) do người Thổ theo Hồi giáo lập ra: Hồi giáo được truyền bá, có sự phân biệt tôn giáo. <b>Đế quốc Mô-gôn</b> (1526 – 1858) do người Mông Cổ gốc Thổ lập ra; thời vua <b>A-cơ-ba</b> (1556 – 1605) đất nước ổn định, hoà hợp dân tộc.",
   r"<b>Thành tựu văn hoá</b>: tôn giáo – Phật giáo, <b>Hin-đu giáo</b>, Hồi giáo; chữ viết – chữ Phạn; văn học – sử thi <i>Ma-ha-bha-ra-ta</i>, <i>Ra-ma-y-a-na</i>, kịch <i>Sơ-cun-tơ-la</i> (Ka-li-đa-sa); kiến trúc – chùa hang A-gian-ta, <b>lăng Ta-giơ Ma-han</b> (thế kỉ XVII, thời Mô-gôn).",
   r"Giữa thế kỉ XIX, Ấn Độ trở thành thuộc địa của Anh (năm 1858 Anh chính thức cai trị trực tiếp).",
  ], S(380, 140, table(15, 10, [["Vương triều", "Thời gian", "Điểm nổi bật"], ["Gúp-ta", "thế kỉ IV – VI", "văn hoá truyền thống"], ["Hồi giáo Đê-li", "1206 – 1526", "truyền bá Hồi giáo"], ["Mô-gôn", "1526 – 1858", "lăng Ta-giơ Ma-han"]], [110, 110, 130], rh=28), cap="Ba vương triều tiêu biểu của Ấn Độ"),
  [(r"Sắp xếp các vương triều Ấn Độ theo thời gian", r"Thứ tự: Gúp-ta (thế kỉ IV) → Hồi giáo Đê-li (1206) → Mô-gôn (1526); gắn mỗi vương triều với một thành tựu.",
    [(r"Lăng Ta-giơ Ma-han được xây dựng dưới vương triều nào? Kể một thành tựu của thời Gúp-ta.", [
      r"Lăng Ta-giơ Ma-han được xây ở A-gra vào thế kỉ XVII, khi Ấn Độ thuộc Đế quốc Mô-gôn (1526 – 1858).",
      r"Thời Gúp-ta: chữ Phạn hoàn thiện, nhiều công trình chùa hang, đền thờ Hin-đu được xây dựng.",
      r"Vậy lăng Ta-giơ Ma-han thuộc thời Mô-gôn; thời Gúp-ta nổi bật với văn hoá truyền thống Ấn Độ (chữ Phạn, Hin-đu giáo)."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 3. Đông Nam Á từ nửa sau thế kỉ X đến nửa đầu thế kỉ XVI", [
  r"Đây là thời kì phát triển thịnh vượng của các quốc gia phong kiến Đông Nam Á.",
  r"Vương quốc Lào (Lan Xang) và Vương quốc Cam-pu-chia (thời Ăng-co) đạt nhiều thành tựu rực rỡ.",
 ], [
 U(r"Khái quát lịch sử Đông Nam Á từ nửa sau thế kỉ X đến nửa đầu thế kỉ XVI", [
   r"Các quốc gia phong kiến phát triển mạnh: Đại Việt, Chăm-pa, Cam-pu-chia (Ăng-co), <b>Pa-gan</b> (Mi-an-ma, thống nhất năm 1044), <b>Su-khô-thai</b> (Thái Lan, 1238) rồi A-dút-thay-a, <b>Lan Xang</b> (Lào, 1353), <b>Ma-giắc-pa-hít</b> (In-đô-nê-xi-a, 1293), Ma-lắc-ca (đầu thế kỉ XV).",
   r"<b>Kinh tế</b>: nông nghiệp lúa nước là chủ yếu; thủ công nghiệp và thương mại biển phát triển, nhiều thương cảng sầm uất (Ma-lắc-ca, Vân Đồn, Hội An sau này).",
   r"<b>Văn hoá</b>: tiếp thu Phật giáo, Hin-đu giáo từ Ấn Độ; Hồi giáo truyền vào các nước hải đảo; chữ viết riêng được sáng tạo trên cơ sở chữ Phạn, chữ Hán. Kiến trúc tiêu biểu: Ăng-co Vát (Cam-pu-chia), chùa Shwedagon (Mi-an-ma), Thạt Luổng (Lào).",
   r"Từ nửa sau thế kỉ XVI, các quốc gia phong kiến Đông Nam Á bắt đầu suy yếu.",
  ], S(360, 130, table(25, 10, [["Quốc gia", "Nước ngày nay", "Thành lập"], ["Pa-gan", "Mi-an-ma", "1044"], ["Su-khô-thai", "Thái Lan", "1238"], ["Ma-giắc-pa-hít", "In-đô-nê-xi-a", "1293"], ["Lan Xang", "Lào", "1353"]], [110, 110, 90]), cap="Một số vương quốc phong kiến Đông Nam Á"),
  [(r"Nhận biết thành tựu văn hoá Đông Nam Á", r"Xác định công trình thuộc nước nào và chịu ảnh hưởng tôn giáo nào (Phật giáo, Hin-đu giáo, Hồi giáo).",
    [(r"Kể tên một công trình kiến trúc tiêu biểu của Cam-pu-chia và của Mi-an-ma; chúng cho thấy ảnh hưởng gì?", [
      r"Cam-pu-chia: quần thể Ăng-co Vát (thế kỉ XII), ban đầu là đền Hin-đu giáo.",
      r"Mi-an-ma: chùa Vàng Shwedagon – công trình Phật giáo.",
      r"Hai công trình cho thấy ảnh hưởng văn hoá Ấn Độ nhưng được người bản địa sáng tạo theo phong cách riêng.",
      r"Vậy Ăng-co Vát và chùa Shwedagon là minh chứng cho sự tiếp thu sáng tạo văn hoá Ấn Độ ở Đông Nam Á."])]),
  ]),
 U(r"Vương quốc Lào và Vương quốc Cam-pu-chia", [
   r"<b>Lào</b>: năm <b>1353</b>, Pha Ngừm thống nhất các mường Lào, lập nước <b>Lan Xang</b> (“Triệu Voi”). Thế kỉ XV – XVII là thời thịnh vượng, đặc biệt dưới thời vua Xu-li-nha Vông-xa (1637 – 1694). Cuối thế kỉ XVII, Lan Xang suy yếu, tách thành ba tiểu quốc (Luông Pha-bang, Viêng Chăn, Chăm-pa-xắc).",
   r"Văn hoá Lào: Phật giáo phát triển; có chữ viết riêng (trên cơ sở chữ Khơ-me); kiến trúc tiêu biểu là <b>Thạt Luổng</b> (Viêng Chăn, xây năm 1566); lễ hội té nước (Bun-pi-mai).",
   r"<b>Cam-pu-chia thời Ăng-co</b> (802 – 1432): năm 802, Giay-a-vác-man II thống nhất đất nước; đây là thời kì phát triển nhất, lãnh thổ mở rộng, nông nghiệp có hệ thống thủy lợi lớn. Năm <b>1432</b>, kinh đô dời về Phnôm Pênh, vương quốc dần suy yếu.",
   r"Văn hoá Cam-pu-chia: chữ Khơ-me (từ chữ Phạn); Hin-đu giáo và Phật giáo; kiến trúc đền tháp đồ sộ – <b>Ăng-co Vát</b> (thế kỉ XII), <b>Ăng-co Thom</b> (thế kỉ XII – XIII).",
  ], S(360, 110, two("Lan Xang (Lào)", "1353 – Thạt Luổng", "Ăng-co (Cam-pu-chia)", "802 – 1432 – Ăng-co Vát"), cap="Hai vương quốc láng giềng của Đại Việt"),
  [(r"So sánh thời kì phát triển của Lào và Cam-pu-chia", r"Lập bảng: thời gian thịnh vượng, người sáng lập, tôn giáo, công trình tiêu biểu.",
    [(r"Cho biết thời kì phát triển thịnh đạt nhất của Lào và Cam-pu-chia, kèm một công trình tiêu biểu của mỗi nước.", [
      r"Lào: thời Lan Xang, thịnh vượng nhất thế kỉ XV – XVII; công trình Thạt Luổng.",
      r"Cam-pu-chia: thời Ăng-co (802 – 1432); công trình Ăng-co Vát.",
      r"Vậy Cam-pu-chia phát triển sớm hơn (từ thế kỉ IX), còn Lào thịnh vượng muộn hơn (thế kỉ XV – XVII)."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 4. Đất nước dưới thời các vương triều Ngô – Đinh – Tiền Lê (939 – 1009)", [
  r"Năm 939 Ngô Quyền xưng vương, mở đầu thời kì độc lập lâu dài.",
  r"Đinh Bộ Lĩnh dẹp loạn 12 sứ quân, lập nước Đại Cồ Việt (968); Lê Hoàn đánh tan quân Tống (981).",
 ], [
 U(r"Đất nước buổi đầu độc lập (939 – 967)", [
   r"Sau chiến thắng Bạch Đằng (938), mùa xuân năm <b>939</b> Ngô Quyền xưng vương, đóng đô ở <b>Cổ Loa</b>, bãi bỏ chức Tiết độ sứ, đặt triều nghi, phẩm phục ⇒ khẳng định nền độc lập.",
   r"Năm <b>944</b> Ngô Quyền mất; triều đình lục đục (Dương Tam Kha cướp ngôi). Khi nhà Ngô suy yếu, các thế lực cát cứ nổi dậy ⇒ <b>loạn 12 sứ quân</b>, đất nước bị chia cắt.",
   r"<b>Đinh Bộ Lĩnh</b> (quê Hoa Lư, Ninh Bình) xây dựng lực lượng, liên kết với sứ quân Trần Lãm, được nhân dân ủng hộ, lần lượt đánh dẹp các sứ quân; năm <b>967</b> thống nhất đất nước.",
   r"Lưu ý: Ngô Quyền xưng vương (không xưng đế); mãi đến Đinh Bộ Lĩnh (968) mới xưng hoàng đế.",
  ], S(380, 110, tl([("938", "Bạch Đằng"), ("939", "Ngô Quyền xưng vương"), ("944", "Ngô Quyền mất"), ("967", "dẹp xong loạn")]), cap="Đất nước buổi đầu độc lập"),
  [(r"Ý nghĩa việc làm của Ngô Quyền và Đinh Bộ Lĩnh", r"Gắn việc làm với ý nghĩa: xưng vương, đóng đô Cổ Loa ⇒ khẳng định độc lập; dẹp loạn ⇒ thống nhất đất nước.",
    [(r"Việc Ngô Quyền xưng vương và đóng đô ở Cổ Loa có ý nghĩa gì?", [
      r"Bỏ chức Tiết độ sứ của phong kiến phương Bắc, xưng vương ⇒ chấm dứt hơn một nghìn năm Bắc thuộc.",
      r"Chọn Cổ Loa – kinh đô cũ của An Dương Vương ⇒ thể hiện ý thức nối tiếp truyền thống dựng nước.",
      r"Vậy đây là bước khẳng định nền độc lập, tự chủ và mở ra thời kì phát triển mới của dân tộc."])]),
  ]),
 U(r"Đại Cồ Việt thời Đinh và Tiền Lê (968 – 1009)", [
   r"Năm <b>968</b>, Đinh Bộ Lĩnh lên ngôi hoàng đế (Đinh Tiên Hoàng), đặt quốc hiệu <b>Đại Cồ Việt</b>, đóng đô ở <b>Hoa Lư</b>; năm 970 đặt niên hiệu Thái Bình; sai sứ sang giao hảo với nhà Tống.",
   r"Năm 979 Đinh Tiên Hoàng bị ám hại; nhà Tống lăm le xâm lược. Thái hậu Dương Vân Nga trao áo long cổn cho <b>Lê Hoàn</b>; năm <b>980</b> Lê Hoàn lên ngôi, lập nhà Tiền Lê.",
   r"Năm <b>981</b>, Lê Hoàn chỉ huy đánh tan quân Tống trên sông Bạch Đằng và ở Chi Lăng (Lạng Sơn), bảo vệ vững chắc độc lập.",
   r"<b>Tổ chức nhà nước</b>: quân chủ, vua đứng đầu nắm mọi quyền; dưới có ban văn, ban võ và tăng quan; chia cả nước thành 10 đạo. <b>Kinh tế</b>: Lê Hoàn tổ chức lễ cày tịch điền (987) khuyến khích nông nghiệp; đúc tiền đồng (Thái Bình hưng bảo, Thiên Phúc trấn bảo). <b>Văn hoá</b>: Phật giáo được coi trọng, nhà sư tham gia triều chính.",
  ], S(360, 110, boxes([("968", "Đại Cồ Việt"), ("980", "Lê Hoàn lên ngôi"), ("981", "thắng quân Tống")], w=106), cap="Những sự kiện chính thời Đinh – Tiền Lê"),
  [(r"Xác định sự kiện và nhân vật", r"Ghi nhớ cặp sự kiện – nhân vật: 968 Đinh Bộ Lĩnh (Đại Cồ Việt, Hoa Lư); 980 Lê Hoàn lên ngôi; 981 kháng chiến chống Tống.",
    [(r"Quốc hiệu Đại Cồ Việt và kinh đô Hoa Lư có ý nghĩa gì? Ai lãnh đạo kháng chiến chống Tống năm 981?", [
      r"Đại Cồ Việt nghĩa là nước Việt lớn ⇒ khẳng định ý thức tự chủ, ngang hàng với phương Bắc.",
      r"Hoa Lư có núi non hiểm trở, thuận lợi cho phòng thủ, lại là quê hương của Đinh Bộ Lĩnh.",
      r"Kháng chiến năm 981 do Lê Hoàn (Lê Đại Hành) chỉ huy, thắng lợi ở Bạch Đằng và Chi Lăng.",
      r"Vậy quốc hiệu, kinh đô thể hiện ý chí độc lập; Lê Hoàn là người lãnh đạo đánh thắng quân Tống năm 981."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 5. Đại Việt thời Lý – Trần – Hồ (1009 – 1407)", [
  r"Nhà Lý dời đô về Thăng Long (1010), đổi quốc hiệu Đại Việt (1054), đánh bại quân Tống (1075 – 1077).",
  r"Nhà Trần ba lần đánh thắng quân Mông – Nguyên (1258, 1285, 1287 – 1288).",
  r"Nhà Hồ cải cách đất nước nhưng kháng chiến chống Minh thất bại (1407).",
 ], [
 U(r"Nhà Lý xây dựng và phát triển đất nước (1009 – 1225)", [
   r"Năm <b>1009</b>, Lý Công Uẩn lên ngôi, lập nhà Lý. Năm <b>1010</b>, ban <i>Chiếu dời đô</i>, dời kinh đô từ Hoa Lư về Đại La, đổi tên là <b>Thăng Long</b>. Năm <b>1054</b>, Lý Thánh Tông đổi quốc hiệu là <b>Đại Việt</b>.",
   r"<b>Chính trị – pháp luật</b>: bộ máy nhà nước quân chủ được củng cố; năm <b>1042</b> ban hành bộ luật thành văn đầu tiên – <b>Hình thư</b>; quân đội gồm cấm quân và quân địa phương (chính sách “ngụ binh ư nông”).",
   r"<b>Giáo dục</b>: năm <b>1070</b> lập <b>Văn Miếu</b>; năm <b>1075</b> mở khoa thi đầu tiên; năm <b>1076</b> lập <b>Quốc Tử Giám</b> – trường đại học đầu tiên. <b>Tôn giáo</b>: Phật giáo phát triển mạnh (chùa Một Cột, tháp Báo Thiên).",
   r"<b>Kinh tế</b>: nhà nước quan tâm nông nghiệp (lễ cày tịch điền, đắp đê Cơ Xá, cấm giết trâu bò); thủ công nghiệp (dệt, gốm) và thương nghiệp phát triển, Vân Đồn trở thành trung tâm buôn bán với nước ngoài.",
  ], S(380, 110, tl([("1010", "dời đô Thăng Long"), ("1042", "Hình thư"), ("1054", "quốc hiệu Đại Việt"), ("1070", "Văn Miếu"), ("1076", "Quốc Tử Giám")]), cap="Những mốc quan trọng thời Lý"),
  [(r"Phân tích ý nghĩa việc dời đô về Thăng Long", r"Nêu ưu thế của Đại La (vị trí trung tâm, địa thế rộng, cao ráo, thuận giao thông) và ý nghĩa lâu dài.",
    [(r"Vì sao Lý Công Uẩn quyết định dời đô từ Hoa Lư về Đại La?", [
      r"Hoa Lư chật hẹp, núi non hiểm trở, chỉ hợp phòng thủ, không thuận cho phát triển lâu dài.",
      r"Đại La ở trung tâm đất nước, đất rộng mà bằng, cao mà thoáng, giao thông thủy bộ thuận lợi.",
      r"Dời đô thể hiện ý chí xây dựng đất nước độc lập, phát triển bền vững.",
      r"Vậy việc dời đô năm 1010 mở ra thời kì phát triển mới; Thăng Long trở thành trung tâm chính trị, kinh tế, văn hoá của đất nước."])]),
  ]),
 U(r"Cuộc kháng chiến chống quân xâm lược Tống (1075 – 1077)", [
   r"<b>Giai đoạn 1 (1075 – 1076)</b>: nhà Tống chuẩn bị xâm lược. Lý Thường Kiệt chủ trương “<b>tiên phát chế nhân</b>” (tiến công trước để chặn thế mạnh của giặc): cuối năm 1075 đưa quân đánh vào Khâm Châu, Liêm Châu, Ung Châu; đầu năm 1076 hạ thành Ung Châu rồi rút về.",
   r"<b>Giai đoạn 2 (1076 – 1077)</b>: Lý Thường Kiệt cho xây <b>phòng tuyến sông Như Nguyệt</b> (sông Cầu). Đầu năm 1077, quân Tống do Quách Quỳ, Triệu Tiết chỉ huy tiến vào, nhiều lần vượt sông đều bị đánh lui. Bài thơ <i>Nam quốc sơn hà</i> vang lên khích lệ tinh thần quân sĩ.",
   r"Cuối xuân 1077, quân ta phản công, quân Tống thiệt hại nặng; Lý Thường Kiệt chủ động đề nghị <b>giảng hoà</b>, quân Tống rút về nước.",
   r"<b>Nguyên nhân thắng lợi</b>: tinh thần đoàn kết của quân dân; sự lãnh đạo tài giỏi của Lý Thường Kiệt (chủ động tiến công, phòng tuyến vững chắc, kết thúc chiến tranh mềm dẻo). <b>Ý nghĩa</b>: bảo vệ độc lập, nhà Tống từ bỏ mộng xâm lược Đại Việt.",
  ], S(360, 110, two("1075 – 1076", "“tiên phát chế nhân”", "1076 – 1077", "phòng tuyến Như Nguyệt"), cap="Hai giai đoạn kháng chiến chống Tống"),
  [(r"Đánh giá cách đánh của Lý Thường Kiệt", r"Phân tích từng giai đoạn: chủ động tiến công – phòng thủ vững chắc – phản công – giảng hoà; nêu tác dụng của mỗi bước.",
    [(r"Vì sao Lý Thường Kiệt chủ động giảng hoà khi quân ta đang thắng?", [
      r"Quân Tống đã thiệt hại nặng, ở thế tiến thoái lưỡng nan.",
      r"Giảng hoà giúp kết thúc chiến tranh nhanh, tránh tổn thất xương máu cho cả hai bên.",
      r"Đây là cách giữ hoà hiếu lâu dài với nước lớn, thể hiện truyền thống nhân đạo của dân tộc.",
      r"Vậy chủ động giảng hoà là cách kết thúc chiến tranh khôn khéo, mềm dẻo, có lợi cho Đại Việt."])]),
  ]),
 U(r"Đại Việt thời Trần (1226 – 1400)", [
   r"Cuối thời Lý, triều chính suy yếu; năm <b>1226</b> Lý Chiêu Hoàng nhường ngôi cho chồng là <b>Trần Cảnh</b>, nhà Trần thành lập.",
   r"<b>Chính trị</b>: thực hiện chế độ <b>Thái thượng hoàng</b> (vua cha nhường ngôi sớm, cùng con trông coi việc nước); quý tộc họ Trần nắm giữ chức vụ quan trọng; ban hành bộ <b>Quốc triều hình luật</b>; quân đội theo chủ trương “quân lính cốt tinh nhuệ, không cốt đông”.",
   r"<b>Kinh tế</b>: khai hoang, lập điền trang (quý tộc) và thái ấp; đặt chức <b>Hà đê sứ</b> (1248) trông coi đê điều, đắp đê “quai vạc”. <b>Văn hoá</b>: thiền phái <b>Trúc Lâm Yên Tử</b> (Trần Nhân Tông); chữ Nôm được dùng trong sáng tác; Lê Văn Hưu soạn <i>Đại Việt sử kí</i> (1272); Quốc Tử Viện mở rộng, thi cử đều đặn.",
   r"Danh nhân tiêu biểu: Trần Hưng Đạo (<i>Hịch tướng sĩ</i>, <i>Binh thư yếu lược</i>), Trần Nhân Tông, Chu Văn An, Tuệ Tĩnh (thầy thuốc, “Nam dược trị Nam nhân”).",
  ], S(360, 120, tree("Nhà Trần (1226 – 1400)", [("Chính trị", "Thái thượng hoàng"), ("Kinh tế", "Hà đê sứ"), ("Văn hoá", "Trúc Lâm, Nôm")]), cap="Một số nét nổi bật thời Trần"),
  [(r"Nêu điểm mới trong tổ chức nhà nước thời Trần", r"Chú ý điểm khác thời Lý: chế độ Thái thượng hoàng, quý tộc tôn thất nắm quyền, chức Hà đê sứ.",
    [(r"Chế độ Thái thượng hoàng thời Trần là gì? Tác dụng của nó?", [
      r"Vua cha nhường ngôi sớm cho con nhưng vẫn cùng vua con điều hành đất nước với danh nghĩa Thái thượng hoàng.",
      r"Cách làm này giúp vua trẻ được kèm cặp, tránh tranh giành ngôi báu, giữ vững quyền lực trong họ Trần.",
      r"Vậy chế độ Thái thượng hoàng là nét đặc biệt của nhà Trần, góp phần ổn định triều chính."])]),
  ]),
 U(r"Ba lần kháng chiến chống quân xâm lược Mông – Nguyên", [
   r"<b>Lần 1 (1258)</b>: quân Mông Cổ do Ngột Lương Hợp Thai chỉ huy tiến vào Thăng Long; nhà Trần thực hiện kế “<b>vườn không nhà trống</b>”, rút khỏi kinh thành; ngày 29/1/1258 phản công ở <b>Đông Bộ Đầu</b>, quân Mông thua chạy.",
   r"<b>Lần 2 (1285)</b>: 50 vạn quân Nguyên do Thoát Hoan chỉ huy. Hội nghị Bình Than (1282) bàn kế đánh giặc, <b>Hội nghị Diên Hồng</b> hỏi ý kiến các bô lão – cả nước quyết đánh. Trần Hưng Đạo làm Quốc công tiết chế, viết <i>Hịch tướng sĩ</i>. Quân ta phản công thắng lớn ở Tây Kết, Hàm Tử, Chương Dương, giải phóng Thăng Long.",
   r"<b>Lần 3 (1287 – 1288)</b>: Trần Khánh Dư đánh tan đoàn thuyền lương ở <b>Vân Đồn</b>; tháng 4/1288 quân ta đánh trận quyết định trên <b>sông Bạch Đằng</b> (cắm cọc gỗ, lợi dụng thủy triều), bắt sống Ô Mã Nhi.",
   r"<b>Nguyên nhân thắng lợi</b>: toàn dân đoàn kết (“vua tôi đồng lòng, anh em hoà mục”), sự chuẩn bị chu đáo, nghệ thuật quân sự tài tình (lấy yếu chống mạnh, lấy ít địch nhiều, vườn không nhà trống); vai trò của Trần Thái Tông, Trần Nhân Tông, Trần Hưng Đạo…",
  ], S(380, 110, tl([("1258", "Đông Bộ Đầu"), ("1285", "Chương Dương, Hàm Tử"), ("1287", "Vân Đồn"), ("1288", "Bạch Đằng")]), cap="Ba lần kháng chiến chống Mông – Nguyên"),
  [(r"Xác định trận đánh – lần kháng chiến", r"Gắn địa danh với từng lần: Đông Bộ Đầu (lần 1); Tây Kết, Hàm Tử, Chương Dương (lần 2); Vân Đồn, Bạch Đằng (lần 3).",
    [(r"Trận Bạch Đằng năm 1288 có điểm gì giống trận Bạch Đằng năm 938?", [
      r"Năm 938 Ngô Quyền và năm 1288 Trần Hưng Đạo đều cho cắm cọc gỗ đầu bịt sắt dưới lòng sông.",
      r"Cả hai lần đều lợi dụng thủy triều: nhử địch vào bãi cọc khi nước lên, đánh lúc nước rút để thuyền giặc mắc cọc.",
      r"Vậy hai trận đều dùng trận địa cọc ngầm kết hợp quy luật thủy triều trên sông Bạch Đằng và đều giành thắng lợi quyết định."])]),
   (r"Tính khoảng thời gian giữa các sự kiện", r"Hai năm cùng Công nguyên: lấy năm sau trừ năm trước.",
    [(r"Từ chiến thắng Đông Bộ Đầu (1258) đến chiến thắng Bạch Đằng (1288) là bao nhiêu năm? Năm 1288 thuộc thế kỉ nào?", [
      r"$1288 - 1258 = 30$ (năm).",
      r"$1288 : 100 = 12$ dư 88 ⇒ thế kỉ $12 + 1 = 13$, tức thế kỉ XIII.",
      r"Vậy hai sự kiện cách nhau 30 năm; năm 1288 thuộc thế kỉ XIII."])]),
  ]),
 U(r"Nước Đại Ngu thời Hồ (1400 – 1407)", [
   r"Cuối thế kỉ XIV nhà Trần suy yếu, khởi nghĩa nông dân nổ ra, nhà Minh và Chăm-pa đe doạ. Năm <b>1400</b>, <b>Hồ Quý Ly</b> phế vua Trần, lập nhà Hồ, đổi quốc hiệu là <b>Đại Ngu</b>.",
   r"<b>Cải cách của Hồ Quý Ly</b>: chính trị – thay quý tộc họ Trần bằng người có tài; kinh tế – phát hành <b>tiền giấy</b> (Thông bảo hội sao), ban <b>phép hạn điền</b> (hạn chế ruộng tư), <b>hạn nô</b> (hạn chế số nô tì); văn hoá – đề cao chữ Nôm, sửa đổi thi cử; quân sự – tăng quân, đóng thuyền, xây <b>thành Tây Đô</b> (Thanh Hoá, 1397).",
   r"Ý nghĩa và hạn chế: cải cách góp phần hạn chế thế lực quý tộc, tăng nguồn thu nhà nước; nhưng chưa hợp lòng dân, chưa giải quyết đời sống nhân dân.",
   r"Năm <b>1406</b>, quân Minh xâm lược; nhà Hồ kháng chiến nhưng thất bại năm <b>1407</b> do không đoàn kết được toàn dân (Hồ Nguyên Trừng: “Thần không sợ đánh, chỉ sợ lòng dân không theo”). Đại Ngu rơi vào ách đô hộ của nhà Minh.",
  ], S(360, 120, tree("Cải cách Hồ Quý Ly", [("Kinh tế", "tiền giấy, hạn điền"), ("Xã hội", "hạn nô"), ("Quân sự", "thành Tây Đô")]), cap="Các lĩnh vực cải cách của Hồ Quý Ly"),
  [(r"Giải thích nguyên nhân thất bại của nhà Hồ", r"So sánh với các cuộc kháng chiến thắng lợi trước đó: yếu tố quyết định là lòng dân và khối đoàn kết toàn dân.",
    [(r"Vì sao cuộc kháng chiến chống quân Minh của nhà Hồ thất bại?", [
      r"Nhà Hồ có thành cao, quân đông, vũ khí khá tốt nhưng các cải cách gây bất bình trong nhiều tầng lớp.",
      r"Nhà Hồ chủ yếu dựa vào thành lũy, thiếu sự ủng hộ của nhân dân nên không phát huy được sức mạnh toàn dân.",
      r"Vậy thất bại của nhà Hồ cho thấy lòng dân và khối đoàn kết toàn dân là yếu tố quyết định thắng lợi trong kháng chiến."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 6. Khởi nghĩa Lam Sơn và Đại Việt thời Lê sơ (1418 – 1527)", [
  r"Khởi nghĩa Lam Sơn (1418 – 1427) do Lê Lợi, Nguyễn Trãi lãnh đạo, đánh đuổi quân Minh.",
  r"Thời Lê sơ, đặc biệt dưới thời Lê Thánh Tông, Đại Việt đạt đến đỉnh cao của chế độ quân chủ.",
 ], [
 U(r"Khởi nghĩa Lam Sơn (1418 – 1427)", [
   r"Năm <b>1418</b>, Lê Lợi dựng cờ khởi nghĩa ở Lam Sơn (Thanh Hoá), xưng là <b>Bình Định Vương</b>; Nguyễn Trãi dâng <i>Bình Ngô sách</i>. Những năm đầu nghĩa quân gặp nhiều khó khăn (ba lần rút lên núi Chí Linh; Lê Lai liều mình cứu chủ).",
   r"Năm <b>1424</b>, theo kế của Nguyễn Chích, nghĩa quân chuyển vào <b>Nghệ An</b>, giải phóng Nghệ An, Tân Bình, Thuận Hoá, mở rộng vùng kiểm soát. Năm 1426, nghĩa quân tiến ra Bắc, thắng lớn ở <b>Tốt Động – Chúc Động</b>, vây thành Đông Quan.",
   r"Năm <b>1427</b>, nghĩa quân tiêu diệt viện binh Minh ở <b>Chi Lăng – Xương Giang</b> (Liễu Thăng bị chém). Tháng 12/1427 quân Minh phải chấp nhận <b>Hội thề Đông Quan</b>, rút về nước. Đầu năm 1428, Nguyễn Trãi viết <i>Bình Ngô đại cáo</i>.",
   r"<b>Nguyên nhân thắng lợi</b>: lòng yêu nước, đoàn kết của nhân dân; đường lối đúng đắn, sáng tạo của Lê Lợi, Nguyễn Trãi (dựa vào dân, “mưu phạt tâm công” – đánh vào lòng người). <b>Ý nghĩa</b>: kết thúc 20 năm đô hộ của nhà Minh, mở ra thời Lê sơ.",
  ], S(380, 110, tl([("1418", "dựng cờ ở Lam Sơn"), ("1424", "vào Nghệ An"), ("1426", "Tốt Động"), ("1427", "Chi Lăng – Xương Giang")]), cap="Các mốc chính của khởi nghĩa Lam Sơn"),
  [(r"Trình bày diễn biến theo giai đoạn", r"Chia ba giai đoạn: hoạt động ở miền núi Thanh Hoá (1418 – 1423); giải phóng miền Trung (1424 – 1425); tổng tiến công và thắng lợi (1426 – 1427).",
    [(r"Kế hoạch chuyển quân vào Nghệ An năm 1424 có ý nghĩa gì?", [
      r"Nghệ An đất rộng, người đông, địa hình hiểm yếu, xa trung tâm chỉ huy của giặc.",
      r"Nghĩa quân giải phóng Nghệ An, rồi Tân Bình, Thuận Hoá, tạo được căn cứ vững chắc.",
      r"Vậy việc vào Nghệ An giúp nghĩa quân thoát thế bị bao vây, chuyển từ thế bị động sang chủ động."])]),
  ]),
 U(r"Đại Việt thời Lê sơ (1428 – 1527)", [
   r"Năm <b>1428</b>, Lê Lợi lên ngôi (Lê Thái Tổ), khôi phục quốc hiệu <b>Đại Việt</b>, đóng đô ở Thăng Long. Thời <b>Lê Thánh Tông</b> (1460 – 1497) là thời thịnh trị nhất.",
   r"<b>Chính trị – pháp luật</b>: Lê Thánh Tông cải cách bộ máy theo hướng tập quyền, bỏ chức tể tướng, đặt 6 bộ; năm 1471 chia cả nước thành <b>13 đạo thừa tuyên</b>; ban hành <b>Quốc triều hình luật</b> (luật Hồng Đức) – bảo vệ quyền lợi vua, giai cấp thống trị, có điều khoản bảo vệ phụ nữ.",
   r"<b>Kinh tế</b>: thực hiện <b>phép quân điền</b> (chia ruộng công làng xã); khuyến khích khai hoang, đắp đê (đê Hồng Đức). <b>Giáo dục</b>: Nho giáo độc tôn; thi cử đều đặn; từ năm <b>1484</b> dựng bia tiến sĩ ở Văn Miếu.",
   r"<b>Văn hoá – khoa học</b>: Nguyễn Trãi (<i>Bình Ngô đại cáo</i>, <i>Quốc âm thi tập</i>), Lê Thánh Tông (Hội Tao đàn), Ngô Sĩ Liên (<i>Đại Việt sử kí toàn thư</i>), Lương Thế Vinh (toán học). Năm 1527, Mạc Đăng Dung cướp ngôi, nhà Lê sơ chấm dứt.",
  ], S(360, 120, tree("Thời Lê sơ – Lê Thánh Tông", [("Hành chính", "13 đạo thừa tuyên"), ("Pháp luật", "luật Hồng Đức"), ("Giáo dục", "bia tiến sĩ")]), cap="Thành tựu tiêu biểu thời Lê sơ"),
  [(r"Đánh giá bộ luật Hồng Đức", r"Nêu nội dung chính, điểm tiến bộ (bảo vệ phụ nữ, khuyến khích sản xuất) và hạn chế (bảo vệ giai cấp thống trị).",
    [(r"Nêu những điểm tiến bộ của bộ luật Hồng Đức.", [
      r"Bộ luật bảo vệ quyền lợi của nhà vua và giai cấp thống trị, nhưng cũng chú ý bảo vệ sản xuất nông nghiệp (cấm giết trâu bò, bảo vệ đê điều).",
      r"Có nhiều điều khoản bảo vệ quyền lợi của phụ nữ (quyền thừa kế tài sản, hạn chế việc bỏ vợ).",
      r"Vậy luật Hồng Đức là bộ luật hoàn chỉnh, tiến bộ nhất thời phong kiến Việt Nam."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 7. Vùng đất phía Nam từ đầu thế kỉ X đến đầu thế kỉ XVI", [
  r"Chăm-pa tiếp tục phát triển, kinh đô ở Vi-giay-a (Bình Định).",
  r"Vùng đất Nam Bộ thuộc Chân Lạp, dân cư thưa thớt, phần lớn còn hoang hoá.",
 ], [
 U(r"Vương quốc Chăm-pa và vùng đất Nam Bộ từ đầu thế kỉ X đến đầu thế kỉ XVI", [
   r"<b>Chăm-pa</b>: khoảng đầu thế kỉ XI, kinh đô dời từ In-đra-pu-ra (Quảng Nam) vào <b>Vi-giay-a</b> (Đồ Bàn, Bình Định). Quan hệ với Đại Việt lúc hoà hiếu (Huyền Trân công chúa lấy vua Chế Mân, 1306, Chăm-pa dâng châu Ô, châu Lý), lúc xung đột.",
   r"Kinh tế Chăm-pa: trồng lúa nước, làm ruộng bậc thang; khai thác lâm sản (trầm hương), nghề biển, buôn bán qua các cảng thị. Văn hoá: chữ Chăm cổ (từ chữ Phạn), tôn giáo Hin-đu giáo, Phật giáo; kiến trúc <b>tháp Chăm</b> (tháp Bánh Ít, tháp Dương Long, khu đền tháp Mỹ Sơn).",
   r"<b>Vùng đất Nam Bộ</b>: sau khi Phù Nam suy yếu (thế kỉ VII), vùng đất này thuộc Chân Lạp (gọi là Thủy Chân Lạp). Từ thế kỉ X – XVI dân cư thưa thớt, nhiều đầm lầy, rừng rậm; chỉ một số nơi có người Khơ-me và các tộc người khác sinh sống.",
   r"Lưu ý: Mỹ Sơn (Quảng Nam) được UNESCO công nhận là Di sản văn hoá thế giới năm 1999.",
  ], S(360, 110, two("Chăm-pa", "kinh đô Vi-giay-a – tháp Chăm", "Nam Bộ", "thuộc Chân Lạp, đất hoang"), cap="Vùng đất phía Nam thế kỉ X – XVI"),
  [(r"Nhận biết thành tựu văn hoá Chăm-pa", r"Tháp gạch nung, thờ thần Hin-đu, chữ Chăm cổ ⇒ văn hoá Chăm-pa chịu ảnh hưởng Ấn Độ.",
    [(r"Tháp Chăm chịu ảnh hưởng của văn hoá nào? Kể tên hai công trình tháp Chăm.", [
      r"Tháp Chăm là đền thờ các vị thần Hin-đu giáo, kiến trúc gạch nung ⇒ ảnh hưởng văn hoá Ấn Độ.",
      r"Công trình tiêu biểu: tháp Bánh Ít, tháp Dương Long (Bình Định), khu đền tháp Mỹ Sơn (Quảng Nam).",
      r"Vậy tháp Chăm thể hiện sự tiếp thu văn hoá Ấn Độ một cách sáng tạo của người Chăm."])]),
  ]),
 ]),
CH(r"Chủ đề chung. Các cuộc đại phát kiến địa lí. Đô thị: lịch sử và hiện tại", [
  r"Các cuộc đại phát kiến địa lí mở ra thời kì giao lưu toàn cầu, đồng thời mở đầu quá trình xâm chiếm thuộc địa.",
  r"Đô thị hình thành và phát triển từ cổ đại đến nay; giới thương nhân có vai trò lớn trong sự phát triển đô thị.",
 ], [
 U(r"Các cuộc đại phát kiến địa lí: tác động đối với thế giới", [
   r"Nhờ <b>la bàn</b>, <b>tàu ca-ra-ven</b> (nhiều buồm, đi được ngược gió) và hiểu biết Trái Đất hình cầu, các nhà hàng hải Bồ Đào Nha, Tây Ban Nha đã vượt đại dương từ cuối thế kỉ XV.",
   r"<b>Tác động tích cực</b>: khẳng định Trái Đất hình cầu; tìm ra châu Mỹ và những vùng đất, đại dương mới; mở ra các tuyến đường biển mới nối các châu lục; thúc đẩy thương mại, giao lưu văn hoá toàn cầu và sự ra đời của chủ nghĩa tư bản.",
   r"<b>Tác động tiêu cực</b>: mở đầu quá trình xâm chiếm, cướp bóc thuộc địa; nạn buôn bán nô lệ da đen từ châu Phi sang châu Mỹ; người bản địa châu Mỹ bị tàn sát, mắc bệnh dịch.",
   r"Hành trình Ma-gien-lan (1519 – 1522): xuất phát từ Tây Ban Nha → vượt Đại Tây Dương → eo biển phía nam Nam Mỹ (eo Ma-gien-lan) → Thái Bình Dương → Phi-líp-pin → Ấn Độ Dương → vòng qua châu Phi → về Tây Ban Nha.",
  ], S(360, 110, two("Tích cực", "đường biển mới, giao lưu", "Tiêu cực", "thuộc địa, buôn nô lệ"), cap="Hai mặt tác động của phát kiến địa lí"),
  [(r"Đánh giá tác động của phát kiến địa lí", r"Lập hai cột tích cực – tiêu cực; xét trên các mặt hiểu biết, kinh tế, văn hoá, xã hội.",
    [(r"Vì sao nói các cuộc phát kiến địa lí là “cuộc cách mạng” về giao thông và tri thức?", [
      r"Giao thông: mở ra các tuyến đường biển nối châu Âu với châu Phi, châu Á, châu Mỹ; thế giới lần đầu được nối liền bằng đường biển.",
      r"Tri thức: chứng minh Trái Đất hình cầu, đem lại hiểu biết mới về các đại dương, dân tộc, sản vật.",
      r"Vậy phát kiến địa lí đã thay đổi căn bản hiểu biết của loài người và mở đầu quá trình giao lưu toàn cầu."])]),
  ]),
 U(r"Đô thị: lịch sử và hiện tại", [
   r"<b>Đô thị cổ đại</b>: A-ten (Hy Lạp), Rô-ma (La Mã) – trung tâm chính trị, buôn bán, văn hoá; ở phương Đông có Ba-bi-lon, Trường An…",
   r"<b>Đô thị trung đại châu Âu</b> (từ thế kỉ XI): Vơ-ni-dơ, Phi-ren-xe (I-ta-li-a), Pa-ri, Luân Đôn – giới thương nhân, thợ thủ công làm chủ, góp phần xoá bỏ chế độ phong kiến phân quyền, nuôi dưỡng văn hoá Phục hưng.",
   r"<b>Đô thị Việt Nam</b>: Thăng Long – Kẻ Chợ (“Thứ nhất Kinh Kì, thứ nhì Phố Hiến”), Phố Hiến (Hưng Yên), Hội An (Quảng Nam, thế kỉ XVI – XVIII) – nơi buôn bán của thương nhân Nhật Bản, Trung Quốc, phương Tây.",
   r"<b>Đô thị ngày nay</b>: là trung tâm kinh tế, văn hoá; đô thị hoá nhanh kéo theo các vấn đề ô nhiễm, ùn tắc, thiếu nhà ở ⇒ cần phát triển đô thị bền vững, thông minh.",
  ], S(380, 110, tl([("cổ đại", "A-ten, Rô-ma"), ("thế kỉ XI", "Vơ-ni-dơ, Pa-ri"), ("XVI – XVIII", "Hội An, Phố Hiến"), ("hiện nay", "đô thị thông minh")]), cap="Đô thị qua các thời kì"),
  [(r"Nêu vai trò của thương nhân với đô thị", r"Thương nhân đem hàng hoá, vốn, mở mang buôn bán ⇒ đô thị sầm uất; họ còn tài trợ cho văn hoá, nghệ thuật.",
    [(r"Giới thương nhân có vai trò gì trong sự phát triển của Hội An thế kỉ XVI – XVIII?", [
      r"Thương nhân Nhật Bản, Trung Quốc, Bồ Đào Nha, Hà Lan đến buôn bán, lập phố, lập hội quán.",
      r"Hàng hoá được trao đổi tấp nập (tơ lụa, gốm, hương liệu), đô thị mở rộng, kinh tế hàng hoá phát triển.",
      r"Vậy thương nhân là lực lượng quan trọng làm nên sự phồn thịnh của thương cảng Hội An."])]),
  ]),
 ]),
# ===================== PHÂN MÔN ĐỊA LÍ =====================
CH(r"Địa lí – Chương 1. Châu Âu", [
  r"Châu Âu rộng hơn 10 triệu km², ngăn cách với châu Á bởi dãy U-ran; đồng bằng chiếm khoảng 2/3 diện tích.",
  r"Dân số già, đô thị hoá cao; châu Âu chú trọng khai thác hợp lí và bảo vệ thiên nhiên.",
  r"Liên minh châu Âu (EU) là một trong những trung tâm kinh tế lớn nhất thế giới.",
 ], [
 U(r"Vị trí địa lí, đặc điểm tự nhiên châu Âu", [
   r"<b>Vị trí, phạm vi</b>: thuộc lục địa Á – Âu, phần lớn nằm trong khoảng vĩ độ <b>36°B – 71°B</b>; diện tích hơn <b>10 triệu km²</b>. Phía bắc giáp Bắc Băng Dương, phía tây giáp Đại Tây Dương, phía nam giáp Địa Trung Hải, phía đông ngăn cách với châu Á bởi <b>dãy U-ran</b>. Bờ biển bị cắt xẻ mạnh, nhiều bán đảo, vũng vịnh.",
   r"<b>Địa hình</b>: <b>đồng bằng</b> chiếm khoảng 2/3 diện tích (Đông Âu, Bắc Âu, Pháp…); <b>núi già</b> ở phía bắc và vùng trung tâm (Xcan-đi-na-vi, U-ran); <b>núi trẻ</b> ở phía nam (An-pơ, Các-pát, Ban-căng, Py-rê-nê) – đỉnh Môn Blăng (An-pơ) cao khoảng 4 800 m.",
   r"<b>Khí hậu</b>: đới lạnh (cực và cận cực) ở phía bắc; <b>ôn đới</b> chiếm phần lớn diện tích – ôn đới hải dương ở phía tây (ấm, ẩm, mưa quanh năm, nhờ dòng biển nóng Bắc Đại Tây Dương và gió Tây), ôn đới lục địa ở phía đông (mùa đông lạnh, ít mưa); <b>cận nhiệt địa trung hải</b> ở phía nam (hạ nóng khô, đông ấm mưa nhiều).",
   r"<b>Sông ngòi</b>: mạng lưới dày, lượng nước dồi dào: Von-ga (dài nhất châu Âu), Đa-nuýp, Rai-nơ. <b>Đới thiên nhiên</b>: đới lạnh (đài nguyên), đới ôn hoà (rừng lá kim, rừng lá rộng, thảo nguyên), vùng ven Địa Trung Hải (rừng cây bụi lá cứng).",
  ], S(400, 120, zones([("Đới lạnh – đài nguyên", "Bắc Âu ven Bắc Băng Dương"), ("Ôn đới hải dương | lục địa", "Tây Âu ẩm | Đông Âu lạnh khô"), ("Cận nhiệt địa trung hải", "Nam Âu – hạ khô, đông mưa")], w=180, h=28, y=10), T(110, 112, "Bắc → Nam", "t sm a"), cap="Các kiểu khí hậu châu Âu (từ bắc xuống nam)"),
  [(r"Giải thích sự phân hoá khí hậu châu Âu", r"Dựa vào vĩ độ (bắc – nam), ảnh hưởng của biển, dòng biển nóng và gió Tây ôn đới (tây – đông).",
    [(r"Vì sao phía tây châu Âu có khí hậu ấm và ẩm hơn phía đông?", [
      r"Phía tây giáp Đại Tây Dương, chịu ảnh hưởng của dòng biển nóng Bắc Đại Tây Dương.",
      r"Gió Tây ôn đới thổi từ biển vào mang hơi ấm và ẩm vào đất liền.",
      r"Càng vào sâu phía đông, ảnh hưởng của biển và gió Tây càng yếu ⇒ mùa đông lạnh hơn, mưa ít hơn.",
      r"Vậy khí hậu châu Âu phân hoá từ ôn đới hải dương ở phía tây sang ôn đới lục địa ở phía đông."])]),
  ]),
 U(r"Đặc điểm dân cư, xã hội châu Âu", [
   r"<b>Quy mô</b>: năm 2020 châu Âu có khoảng <b>747 triệu người</b> (tính cả Liên bang Nga), đứng thứ tư thế giới; gia tăng dân số tự nhiên rất thấp, nhiều nước âm.",
   r"<b>Cơ cấu dân số già</b>: tỉ lệ người trên 65 tuổi cao, tỉ lệ trẻ em thấp ⇒ thiếu lao động, tăng chi phí phúc lợi, y tế. Châu Âu có cơ cấu giới tính nữ nhiều hơn nam; trình độ học vấn cao.",
   r"<b>Di cư</b>: châu Âu là điểm đến của nhiều người nhập cư (từ châu Phi, châu Á, Trung Đông); cũng có di cư nội bộ giữa các nước EU.",
   r"<b>Đô thị hoá</b>: tỉ lệ dân thành thị cao (khoảng <b>75%</b> năm 2020); đô thị hoá nông thôn phát triển, xuất hiện các dải đô thị, vùng đô thị xuyên biên giới. Các đô thị lớn: Luân Đôn, Pa-ri, Mát-xcơ-va, Béc-lin…",
  ], S(360, 130, bars(50, 110, 270, 80, [16, 65, 19], ["dưới 15 tuổi", "15 – 64 tuổi", "từ 65 tuổi"], vmax=70, gap=30), T(185, 14, "Cơ cấu dân số theo tuổi châu Âu 2020 (%)", "t sm"), cap="Châu Âu có cơ cấu dân số già"),
  [(r"Nhận xét cơ cấu dân số theo tuổi", r"So sánh tỉ lệ nhóm dưới 15 tuổi và nhóm 65 tuổi trở lên; nhóm già lớn hơn nhóm trẻ ⇒ cơ cấu dân số già.",
    [(r"Năm 2020, châu Âu có khoảng 16% dân số dưới 15 tuổi và 19% từ 65 tuổi trở lên. Nhận xét và nêu hậu quả.", [
      r"Tỉ lệ người từ 65 tuổi trở lên (19%) lớn hơn tỉ lệ trẻ em dưới 15 tuổi (16%).",
      r"⇒ Châu Âu có cơ cấu dân số già.",
      r"Hậu quả: thiếu lao động trong tương lai, chi phí chăm sóc người già lớn, phải tiếp nhận lao động nhập cư.",
      r"Vậy châu Âu có cơ cấu dân số già, đặt ra nhiều thách thức về lao động và phúc lợi xã hội."])]),
  ]),
 U(r"Khai thác, sử dụng và bảo vệ thiên nhiên ở châu Âu", [
   r"<b>Bảo vệ môi trường không khí</b>: kiểm soát khí thải công nghiệp, giao thông; phát triển năng lượng tái tạo (gió, mặt trời); đánh thuế các-bon; khuyến khích giao thông công cộng, xe đạp. Mục tiêu của EU: trung hoà các-bon (phát thải ròng bằng 0) vào năm 2050.",
   r"<b>Bảo vệ môi trường nước</b>: xử lí nước thải trước khi đổ ra sông, biển; hạn chế phân bón, thuốc trừ sâu; hợp tác giữa các nước để làm sạch các sông chảy qua nhiều nước (Rai-nơ, Đa-nuýp).",
   r"<b>Bảo vệ đa dạng sinh học</b>: lập các khu bảo tồn, vườn quốc gia; trồng và bảo vệ rừng; hạn chế đánh bắt hải sản quá mức. Châu Âu là châu lục có tỉ lệ rừng được bảo vệ, phục hồi khá cao.",
  ], S(360, 120, tree("Bảo vệ thiên nhiên châu Âu", [("Không khí", "năng lượng sạch"), ("Nước", "xử lí nước thải"), ("Sinh vật", "khu bảo tồn")]), cap="Ba lĩnh vực bảo vệ môi trường ở châu Âu"),
  [(r"Đề xuất giải pháp bảo vệ môi trường", r"Xác định vấn đề (ô nhiễm không khí, nước, suy giảm sinh vật) → nêu nguyên nhân → nêu biện pháp tương ứng.",
    [(r"Nêu một số biện pháp châu Âu áp dụng để giảm ô nhiễm không khí.", [
      r"Nguyên nhân chính: khí thải từ nhà máy, phương tiện giao thông, đốt nhiên liệu hoá thạch.",
      r"Biện pháp: thay than, dầu bằng năng lượng gió, mặt trời; dùng xe điện, giao thông công cộng, xe đạp; đánh thuế phát thải các-bon; trồng thêm cây xanh đô thị.",
      r"Vậy châu Âu giảm ô nhiễm không khí bằng cách kiểm soát nguồn thải và chuyển sang năng lượng sạch."])]),
  ]),
 U(r"Liên minh châu Âu (EU)", [
   r"<b>Hình thành</b>: năm <b>1957</b> sáu nước (Pháp, Đức, I-ta-li-a, Bỉ, Hà Lan, Lúc-xem-bua) kí Hiệp ước Rô-ma lập Cộng đồng Kinh tế châu Âu; năm <b>1993</b> đổi tên thành <b>Liên minh châu Âu (EU)</b>. Năm 2020, Anh rời EU, EU còn <b>27 thành viên</b>; trụ sở chính ở <b>Brúc-xen</b> (Bỉ).",
   r"<b>Thị trường chung</b>: tự do lưu thông hàng hoá, dịch vụ, con người, tiền vốn giữa các nước thành viên. Năm 1999 đồng tiền chung <b>ơ-rô (euro)</b> được đưa vào sử dụng (tiền mặt từ năm 2002).",
   r"<b>Vị thế</b>: EU là một trong những trung tâm kinh tế lớn nhất thế giới (GDP đứng thứ ba thế giới năm 2020, sau Hoa Kỳ và Trung Quốc), là đối tác thương mại hàng đầu, dẫn đầu thế giới về viện trợ phát triển; Việt Nam và EU kí Hiệp định Thương mại tự do EVFTA (có hiệu lực năm 2020).",
  ], S(380, 110, tl([("1957", "Hiệp ước Rô-ma"), ("1993", "tên gọi EU"), ("1999", "đồng ơ-rô"), ("2020", "Anh rời EU")]), cap="Quá trình phát triển của EU"),
  [(r"Trình bày đặc điểm và vai trò của EU", r"Nêu quá trình hình thành, số thành viên, thị trường chung – đồng tiền chung, vị thế kinh tế thế giới.",
    [(r"Việc lập thị trường chung và sử dụng đồng ơ-rô đem lại lợi ích gì cho các nước EU?", [
      r"Hàng hoá, dịch vụ, vốn, lao động di chuyển tự do ⇒ mở rộng thị trường, tăng sức cạnh tranh.",
      r"Dùng chung đồng ơ-rô ⇒ không mất chi phí đổi tiền, giảm rủi ro tỉ giá, thuận lợi cho đầu tư và du lịch.",
      r"Vậy thị trường chung và đồng tiền chung thúc đẩy liên kết, giúp EU trở thành trung tâm kinh tế lớn của thế giới."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 2. Châu Á", [
  r"Châu Á là châu lục rộng nhất (khoảng 44,4 triệu km²) và đông dân nhất thế giới.",
  r"Địa hình nhiều núi, sơn nguyên cao đồ sộ ở trung tâm; khí hậu đa dạng, phổ biến kiểu gió mùa và lục địa.",
  r"Châu Á chia thành 6 khu vực; có nhiều nền kinh tế lớn và mới nổi.",
 ], [
 U(r"Vị trí địa lí, đặc điểm tự nhiên châu Á", [
   r"<b>Vị trí, phạm vi</b>: là một bộ phận của lục địa Á – Âu, kéo dài từ vùng cực Bắc đến khoảng xích đạo; diện tích đất liền khoảng <b>41,5 triệu km²</b>, tính cả đảo khoảng <b>44,4 triệu km²</b> – lớn nhất thế giới. Giáp Bắc Băng Dương, Thái Bình Dương, Ấn Độ Dương; tiếp giáp châu Âu, châu Phi (qua kênh Xuy-ê), gần châu Đại Dương.",
   r"<b>Địa hình</b>: nhiều hệ thống núi và sơn nguyên cao, đồ sộ tập trung ở trung tâm (Hi-ma-lay-a với đỉnh <b>Ê-vơ-rét cao 8 848,86 m</b> – cao nhất thế giới; sơn nguyên Tây Tạng); nhiều đồng bằng rộng (Tây Xi-bia, Ấn – Hằng, Hoa Bắc, Lưỡng Hà). Khoáng sản phong phú: dầu mỏ, khí đốt (Tây Á), than, sắt…",
   r"<b>Khí hậu</b>: phân hoá đa dạng thành nhiều đới (cực, ôn đới, cận nhiệt, nhiệt đới, xích đạo) và nhiều kiểu. Phổ biến: <b>khí hậu gió mùa</b> (Đông Á, Nam Á, Đông Nam Á – mùa hạ nóng ẩm mưa nhiều, mùa đông khô lạnh) và <b>khí hậu lục địa</b> (Trung Á, Tây Á – khô hạn, biên độ nhiệt lớn).",
   r"<b>Sông, hồ</b>: nhiều sông lớn – Trường Giang (dài nhất châu Á), Hoàng Hà, Mê Công, Ô-bi, I-ê-nít-xây, Lê-na; chế độ nước phức tạp. <b>Đới thiên nhiên</b>: đới lạnh (đài nguyên), đới ôn hoà (rừng lá kim tai-ga, thảo nguyên, hoang mạc), đới nóng (rừng nhiệt đới ẩm, xa-van).",
  ], S(360, 130, bars(40, 110, 290, 85, [44.4, 42, 30.3, 14.1, 10.5, 8.5], ["Á", "Mỹ", "Phi", "N.Cực", "Âu", "Đ.Dương"], vmax=48, gap=12), T(185, 14, "Diện tích các châu lục (triệu km²)", "t sm"), cap="Châu Á rộng nhất thế giới"),
  [(r"Phân biệt khí hậu gió mùa và khí hậu lục địa", r"So sánh theo phân bố, đặc điểm mùa hạ – mùa đông, lượng mưa.",
    [(r"Việt Nam thuộc kiểu khí hậu nào của châu Á? Nêu đặc điểm kiểu khí hậu đó.", [
      r"Việt Nam ở khu vực Đông Nam Á ⇒ thuộc kiểu khí hậu gió mùa (nhiệt đới gió mùa).",
      r"Đặc điểm: một năm có hai mùa rõ rệt – mùa hạ gió từ biển thổi vào, nóng ẩm, mưa nhiều; mùa đông gió từ lục địa thổi ra, khô, lạnh (ở miền Bắc).",
      r"Vậy Việt Nam có khí hậu nhiệt đới gió mùa, khác hẳn kiểu khí hậu lục địa khô hạn ở Trung Á, Tây Á."])]),
  ]),
 U(r"Đặc điểm dân cư, xã hội châu Á", [
   r"<b>Quy mô</b>: năm 2020 châu Á có khoảng <b>4,6 tỉ người</b> (không tính Liên bang Nga), chiếm gần <b>60%</b> dân số thế giới; tỉ lệ gia tăng tự nhiên đã giảm nhờ chính sách dân số. Cơ cấu dân số đang chuyển dần sang già ở nhiều nước (Nhật Bản, Hàn Quốc).",
   r"<b>Thành phần</b>: chủ yếu thuộc chủng tộc <b>Môn-gô-lô-it</b> (Đông Á, Đông Nam Á), <b>Ơ-rô-pê-ô-it</b> (Tây Á, Nam Á); ít Ô-xtra-lô-it. Châu Á là nơi ra đời của nhiều tôn giáo lớn: <b>Ấn Độ giáo, Phật giáo</b> (Ấn Độ), <b>Ki-tô giáo</b> (Pa-le-xtin), <b>Hồi giáo</b> (A-rập Xê-út).",
   r"<b>Phân bố dân cư</b>: không đều; tập trung đông ở đồng bằng, ven biển Đông Á, Nam Á, Đông Nam Á; thưa thớt ở vùng núi cao, hoang mạc (Trung Á, Bắc Á). <b>Đô thị</b>: nhiều siêu đô thị – Tô-ky-ô, Thượng Hải, Niu Đê-li, Mum-bai, Bắc Kinh, Đắc-ca…",
   r"<b>Mật độ dân số</b> = số dân : diện tích (người/km²). Mật độ dân số châu Á cao gấp nhiều lần mức trung bình thế giới.",
  ], S(360, 120, tree("Tôn giáo lớn ra đời ở châu Á", [("Ấn Độ giáo", "Ấn Độ"), ("Phật giáo", "Ấn Độ"), ("Ki-tô giáo", "Pa-le-xtin"), ("Hồi giáo", "A-rập Xê-út")], w=84), cap="Châu Á – cái nôi của các tôn giáo lớn"),
  [(r"Tính mật độ dân số", r"Mật độ dân số = số dân : diện tích; chú ý đổi đơn vị (tỉ người, triệu km²) trước khi chia.",
    [(r"Châu Á (không kể Liên bang Nga) có khoảng 4 640 triệu người, diện tích khoảng 31,9 triệu km² (không kể phần lãnh thổ của Liên bang Nga). Tính mật độ dân số trung bình.", [
      r"Mật độ $= \dfrac{4\,640\,000\,000}{31\,900\,000} \approx 145$ (người/km²).",
      r"So với mật độ trung bình thế giới (khoảng 60 người/km²), con số này cao gấp hơn 2 lần.",
      r"Vậy mật độ dân số trung bình khoảng 145 người/km² – châu Á là nơi dân cư đông đúc."])]),
  ]),
 U(r"Bản đồ chính trị châu Á. Các khu vực và các nền kinh tế lớn", [
   r"Châu Á có 49 quốc gia và vùng lãnh thổ, chia thành <b>6 khu vực</b>: <b>Bắc Á</b> (phần châu Á của Liên bang Nga), <b>Trung Á</b> (Ca-dắc-xtan, U-dơ-bê-ki-xtan…), <b>Tây Á</b> (A-rập Xê-út, I-ran, I-rắc…), <b>Nam Á</b> (Ấn Độ, Pa-ki-xtan, Băng-la-đét…), <b>Đông Á</b> (Trung Quốc, Nhật Bản, Hàn Quốc, Triều Tiên, Mông Cổ) và <b>Đông Nam Á</b> (11 nước, trong đó có Việt Nam).",
   r"Mỗi khu vực có thiên nhiên riêng: Bắc Á lạnh, rừng tai-ga; Trung Á, Tây Á khô hạn, nhiều hoang mạc, Tây Á giàu dầu mỏ; Nam Á, Đông Nam Á nóng ẩm gió mùa; Đông Á phía đông gió mùa ẩm, phía tây khô hạn.",
   r"<b>Nền kinh tế lớn</b>: Trung Quốc (GDP đứng thứ hai thế giới), Nhật Bản (thứ ba). <b>Nền kinh tế mới nổi</b>: Hàn Quốc, Xin-ga-po, Ấn Độ… tăng trưởng nhanh nhờ công nghiệp hoá, xuất khẩu, công nghệ cao.",
   r"Số liệu GDP năm 2020 (nghìn tỉ USD, làm tròn): Trung Quốc ≈ 14,7; Nhật Bản ≈ 5,0; Ấn Độ ≈ 2,7; Hàn Quốc ≈ 1,6.",
  ], S(360, 130, bars(40, 110, 290, 80, [14.7, 5.0, 2.7, 1.6], ["Trung Quốc", "Nhật Bản", "Ấn Độ", "Hàn Quốc"], vmax=16, gap=22), T(185, 14, "GDP năm 2020 (nghìn tỉ USD, làm tròn)", "t sm"), cap="Một số nền kinh tế lớn của châu Á"),
  [(r"Xác định khu vực của một quốc gia", r"Nhớ 6 khu vực và vài nước tiêu biểu mỗi khu vực; dựa vào vị trí trên bản đồ (bắc, trung tâm, tây, nam, đông, đông nam).",
    [(r"Các nước sau thuộc khu vực nào của châu Á: Nhật Bản, I-ran, Ấn Độ, Lào, Ca-dắc-xtan?", [
      r"Nhật Bản ở phía đông ⇒ Đông Á; I-ran ở phía tây nam ⇒ Tây Á.",
      r"Ấn Độ ⇒ Nam Á; Lào ⇒ Đông Nam Á; Ca-dắc-xtan ở trung tâm lục địa ⇒ Trung Á.",
      r"Vậy: Nhật Bản – Đông Á; I-ran – Tây Á; Ấn Độ – Nam Á; Lào – Đông Nam Á; Ca-dắc-xtan – Trung Á."])]),
   (r"So sánh quy mô kinh tế", r"Lấy GDP nước lớn chia cho GDP nước nhỏ để biết gấp bao nhiêu lần.",
    [(r"Dựa vào số liệu năm 2020, GDP của Trung Quốc gấp khoảng bao nhiêu lần Nhật Bản?", [
      r"$14{,}7 : 5{,}0 \approx 2{,}9$.",
      r"Vậy GDP của Trung Quốc gấp khoảng 2,9 lần Nhật Bản."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 3. Châu Phi", [
  r"Châu Phi rộng khoảng 30,3 triệu km², phần lớn nằm giữa hai chí tuyến nên nóng quanh năm.",
  r"Dân số tăng nhanh; còn nhiều vấn đề về nạn đói, bệnh tật, xung đột.",
  r"Con người khai thác thiên nhiên khác nhau ở từng môi trường; Cộng hoà Nam Phi là nước công nghiệp phát triển nhất châu Phi.",
 ], [
 U(r"Vị trí địa lí, đặc điểm tự nhiên châu Phi", [
   r"<b>Vị trí</b>: diện tích khoảng <b>30,3 triệu km²</b>, lớn thứ ba thế giới; đường xích đạo đi qua gần giữa châu lục, phần lớn lãnh thổ nằm giữa hai chí tuyến. Giáp Địa Trung Hải, Đại Tây Dương, Ấn Độ Dương, biển Đỏ; ngăn cách với châu Á bởi <b>kênh Xuy-ê</b>. Bờ biển ít bị cắt xẻ.",
   r"<b>Địa hình</b>: tương đối đơn giản, có thể coi như một khối sơn nguyên lớn, độ cao trung bình khoảng 750 m; phía đông có nhiều hồ, thung lũng sâu; đỉnh <b>Ki-li-man-gia-rô</b> (5 895 m) cao nhất châu Phi. Khoáng sản phong phú: vàng, kim cương, dầu mỏ, phốt phát…",
   r"<b>Khí hậu</b> nóng và khô bậc nhất thế giới; hoang mạc phát triển mạnh, tiêu biểu <b>Xa-ha-ra</b> – hoang mạc nhiệt đới lớn nhất thế giới. <b>Sông Nin</b> dài khoảng 6 650 km – dài nhất thế giới.",
   r"<b>Các môi trường tự nhiên</b> đối xứng qua xích đạo: môi trường <b>xích đạo</b> (rừng rậm, bồn địa Công-gô) → <b>nhiệt đới</b> (xa-van, cây bụi) → <b>hoang mạc</b> (Xa-ha-ra, Ca-la-ha-ri) → <b>cận nhiệt</b> (rừng cây bụi lá cứng ở cực Bắc và cực Nam).",
  ], S(360, 170, zones([("Cận nhiệt địa trung hải", ""), ("Hoang mạc (Xa-ha-ra)", ""), ("Nhiệt đới (xa-van)", ""), ("Xích đạo (rừng rậm)", "← xích đạo"), ("Nhiệt đới (xa-van)", ""), ("Hoang mạc (Ca-la-ha-ri)", ""), ("Cận nhiệt địa trung hải", "")], x=60, w=180, h=21, y=8), T(260, 22, "Bắc Phi", "t sm", "start"), T(260, 154, "Nam Phi", "t sm", "start"), cap="Các môi trường tự nhiên châu Phi đối xứng qua xích đạo"),
  [(r"Giải thích đặc điểm khí hậu châu Phi", r"Dựa vào vị trí (giữa hai chí tuyến), kích thước khối lục địa lớn, bờ biển ít cắt xẻ, ảnh hưởng của biển ít vào sâu.",
    [(r"Vì sao châu Phi có khí hậu nóng và khô, hoang mạc phát triển mạnh?", [
      r"Phần lớn lãnh thổ nằm giữa hai chí tuyến ⇒ nhận nhiều nhiệt từ Mặt Trời, nóng quanh năm.",
      r"Lục địa hình khối lớn, bờ biển ít cắt xẻ ⇒ ảnh hưởng của biển khó vào sâu trong đất liền.",
      r"Vùng chí tuyến có áp cao thống trị, ít mưa; phía bắc tiếp giáp lục địa Á – Âu rộng lớn khô hạn.",
      r"Vậy châu Phi nóng và khô, hình thành hoang mạc lớn như Xa-ha-ra."])]),
  ]),
 U(r"Đặc điểm dân cư, xã hội châu Phi", [
   r"<b>Dân số</b>: năm 2020 khoảng <b>1,3 tỉ người</b> (đứng thứ hai thế giới), tỉ lệ gia tăng tự nhiên cao nhất thế giới (khoảng 2,5%/năm) ⇒ cơ cấu dân số trẻ.",
   r"<b>Vấn đề xã hội</b>: <b>nạn đói</b> (do hạn hán, sản xuất lạc hậu, dân số tăng nhanh); <b>bệnh tật</b> (HIV/AIDS, sốt rét, Ê-bô-la); <b>xung đột quân sự</b>, nội chiến ở nhiều nơi; trình độ học vấn thấp ở nhiều nước.",
   r"<b>Di sản lịch sử</b>: châu Phi là một trong những cái nôi của loài người và của nền <b>văn minh Ai Cập</b> cổ đại (kim tự tháp, chữ tượng hình, giấy cói); các di sản văn hoá được UNESCO công nhận.",
  ], S(360, 120, tree("Vấn đề xã hội châu Phi", [("Nạn đói", "hạn hán, lạc hậu"), ("Bệnh tật", "HIV, sốt rét"), ("Xung đột", "nội chiến")]), cap="Những thách thức lớn của châu Phi"),
  [(r"Giải thích nguyên nhân các vấn đề dân cư – xã hội", r"Liên hệ: dân số tăng nhanh + kinh tế chậm phát triển + thiên tai + xung đột ⇒ đói nghèo, bệnh tật.",
    [(r"Vì sao nhiều nước châu Phi thường xuyên xảy ra nạn đói?", [
      r"Dân số tăng quá nhanh trong khi sản xuất lương thực tăng chậm.",
      r"Hạn hán kéo dài, hoang mạc mở rộng; kĩ thuật canh tác còn lạc hậu.",
      r"Xung đột, nội chiến làm đình trệ sản xuất, người dân phải di tản.",
      r"Vậy nạn đói ở châu Phi do kết hợp của gia tăng dân số nhanh, thiên tai, sản xuất lạc hậu và xung đột."])]),
  ]),
 U(r"Khai thác, sử dụng và bảo vệ thiên nhiên ở châu Phi. Thực hành: Cộng hoà Nam Phi", [
   r"<b>Môi trường xích đạo</b>: trồng cây công nghiệp nhiệt đới (ca cao, cà phê, cọ dầu) trong các đồn điền; khai thác gỗ ⇒ rừng bị thu hẹp. <b>Môi trường nhiệt đới</b>: làm nương rẫy, chăn nuôi; nhiều vườn quốc gia ở xa-van phục vụ du lịch (bảo vệ động vật hoang dã).",
   r"<b>Môi trường hoang mạc</b>: trồng trọt ở ốc đảo (chà là), chăn nuôi du mục; khai thác dầu mỏ, khí đốt; phát triển du lịch. <b>Môi trường cận nhiệt</b>: trồng nho, cam, chanh, ô liu; khai thác khoáng sản và du lịch.",
   r"<b>Cộng hoà Nam Phi</b>: diện tích khoảng 1,2 triệu km², dân số khoảng 60 triệu người (2020); có <b>ba thủ đô</b>: Prê-tô-ri-a (hành chính), Kếp-tao (lập pháp), Bờ-lôm-phôn-tên (tư pháp). Năm 1994 chế độ phân biệt chủng tộc A-pác-thai bị xoá bỏ.",
   r"Kinh tế Nam Phi: nước công nghiệp phát triển nhất châu Phi; giàu khoáng sản – <b>vàng, kim cương</b>, bạch kim, crôm; công nghiệp khai khoáng, luyện kim, chế tạo ô tô; nông nghiệp trồng nho, cam, ngô; du lịch phát triển.",
  ], S(360, 130, table(20, 8, [["Môi trường", "Cách khai thác chính"], ["Xích đạo", "đồn điền ca cao, cà phê"], ["Nhiệt đới", "nương rẫy, vườn quốc gia"], ["Hoang mạc", "ốc đảo, dầu mỏ, du lịch"], ["Cận nhiệt", "nho, cam, ô liu"]], [100, 220]), cap="Khai thác thiên nhiên theo môi trường ở châu Phi"),
  [(r"Liên hệ môi trường – hoạt động kinh tế", r"Xác định đặc điểm tự nhiên của môi trường (nóng ẩm, khô hạn…) rồi suy ra hoạt động phù hợp.",
    [(r"Ở môi trường hoang mạc châu Phi, con người khai thác thiên nhiên như thế nào?", [
      r"Khí hậu khô hạn, chỉ có nước ở các ốc đảo ⇒ trồng chà là, cam, lúa mạch ở ốc đảo.",
      r"Chăn nuôi du mục (lạc đà, dê) và buôn bán qua hoang mạc.",
      r"Dưới lòng đất có dầu mỏ, khí đốt ⇒ khai thác khoáng sản; cảnh quan độc đáo ⇒ du lịch.",
      r"Vậy ở hoang mạc, con người dựa vào ốc đảo, chăn nuôi du mục, khai khoáng và du lịch."])]),
   (r"Tính mật độ dân số một quốc gia", r"Mật độ = số dân : diện tích; đổi về cùng đơn vị người và km².",
    [(r"Cộng hoà Nam Phi có khoảng 60 triệu dân, diện tích khoảng 1,2 triệu km². Tính mật độ dân số.", [
      r"Mật độ $= \dfrac{60\,000\,000}{1\,200\,000} = 50$ (người/km²).",
      r"Vậy mật độ dân số Nam Phi khoảng 50 người/km²."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 4. Châu Mỹ", [
  r"Châu Mỹ rộng khoảng 42 triệu km², nằm hoàn toàn ở bán cầu Tây, gồm Bắc Mỹ, Trung Mỹ và Nam Mỹ; được C. Cô-lôm-bô phát kiến năm 1492.",
  r"Bắc Mỹ: địa hình ba khu vực rõ rệt; khai thác tài nguyên quy mô lớn, hiện đại.",
  r"Trung và Nam Mỹ: thiên nhiên phân hoá đa dạng; rừng A-ma-dôn có vai trò toàn cầu.",
 ], [
 U(r"Vị trí địa lí, phạm vi châu Mỹ. Sự phát kiến ra châu Mỹ", [
   r"<b>Vị trí</b>: châu Mỹ nằm hoàn toàn ở <b>bán cầu Tây</b>, trải dài từ vùng cực Bắc đến vùng cận cực Nam; diện tích khoảng <b>42 triệu km²</b>, lớn thứ hai thế giới. Giáp Thái Bình Dương (tây), Đại Tây Dương (đông), Bắc Băng Dương (bắc).",
   r"Châu Mỹ gồm <b>Bắc Mỹ</b>, <b>Trung Mỹ</b> (eo đất Trung Mỹ và quần đảo Ăng-ti) và <b>Nam Mỹ</b>. <b>Kênh đào Pa-na-ma</b> (khánh thành 1914) cắt qua eo đất Trung Mỹ, nối Thái Bình Dương với Đại Tây Dương.",
   r"<b>Phát kiến</b>: năm <b>1492</b>, C. Cô-lôm-bô (được Tây Ban Nha tài trợ) đi về phía tây tìm đường sang Ấn Độ nhưng đã đến các đảo vùng biển Ca-ri-bê; ông tưởng đó là Ấn Độ nên gọi người bản địa là “người Anh-điêng”. Về sau A-mê-ri-gô Ve-xpu-xi khẳng định đây là “Tân thế giới” – tên châu Mỹ (America) bắt nguồn từ tên ông.",
   r"<b>Hệ quả</b>: châu Mỹ trở thành thuộc địa của Tây Ban Nha, Bồ Đào Nha, Anh, Pháp…; luồng nhập cư lớn từ châu Âu và người nô lệ châu Phi; người bản địa giảm mạnh; hình thành các nền văn hoá pha trộn; cây trồng châu Mỹ (ngô, khoai tây, cà chua) lan ra thế giới.",
  ], S(360, 130, tree("Châu Mỹ (≈ 42 triệu km²)", [("Bắc Mỹ", "Ca-na-đa, Hoa Kỳ"), ("Trung Mỹ", "eo đất, Ăng-ti"), ("Nam Mỹ", "Bra-xin…")]), cap="Các bộ phận của châu Mỹ"),
  [(r"Trình bày hệ quả của phát kiến ra châu Mỹ", r"Nêu hệ quả với châu Mỹ (thuộc địa hoá, người bản địa suy giảm), với châu Âu (của cải, thị trường) và với thế giới (giao lưu cây trồng, văn hoá).",
    [(r"Việc phát kiến ra châu Mỹ đã dẫn tới những luồng di cư nào đến châu lục này?", [
      r"Người châu Âu (Tây Ban Nha, Bồ Đào Nha, Anh, Pháp…) sang khai phá, lập thuộc địa.",
      r"Người châu Phi bị bắt làm nô lệ, đưa sang làm việc trong các đồn điền, hầm mỏ.",
      r"Về sau có thêm người châu Á nhập cư.",
      r"Vậy dân cư châu Mỹ ngày nay có thành phần đa dạng: người bản địa, gốc Âu, gốc Phi, gốc Á và người lai."])]),
  ]),
 U(r"Bắc Mỹ: tự nhiên, dân cư, xã hội và khai thác thiên nhiên", [
   r"<b>Địa hình</b> chia ba khu vực kéo dài theo chiều bắc – nam: phía tây là <b>hệ thống núi Coóc-đi-e</b> cao, đồ sộ, xen cao nguyên, sơn nguyên; ở giữa là <b>miền đồng bằng</b> rộng lớn (cao ở phía bắc và tây bắc, thấp dần về phía nam, đông nam); phía đông là <b>núi già A-pa-lát</b> và sơn nguyên.",
   r"<b>Khí hậu</b> phân hoá theo chiều bắc – nam (cực, cận cực, ôn đới, cận nhiệt, nhiệt đới) và đông – tây. <b>Sông, hồ</b>: hệ thống Mi-xi-xi-pi – Mi-xu-ri, sông Xanh Lô-ren; hệ thống <b>Ngũ Hồ</b> – hồ nước ngọt lớn nhất thế giới.",
   r"<b>Dân cư</b>: người Anh-điêng, E-xki-mô (I-nu-ít) bản địa; người nhập cư gốc Âu, gốc Phi, gốc Á và người lai ⇒ văn hoá đa dạng. Đô thị hoá cao (trên 80%); các đô thị lớn: Niu Oóc, Lốt An-giơ-lét, Si-ca-gô, Tô-rôn-tô, Mê-hi-cô Xi-ti.",
   r"<b>Khai thác thiên nhiên</b>: nền nông nghiệp hiện đại, quy mô lớn, năng suất cao; khai thác rừng, khoáng sản, nguồn nước bằng công nghệ hiện đại. Bảo vệ: lập vườn quốc gia (Y-ê-lô-xtôn, 1872 – vườn quốc gia đầu tiên trên thế giới), xử lí ô nhiễm, trồng rừng; Hiệp định thương mại Hoa Kỳ – Mê-hi-cô – Ca-na-đa (USMCA).",
  ], S(380, 140, P([(20, 120), (40, 60), (55, 85), (75, 35), (95, 75), (115, 50), (135, 100), (150, 110), (250, 112), (275, 85), (300, 70), (325, 92), (355, 120)], "s f2"), L(10, 120, 370, 120, "s"), T(85, 26, "Coóc-đi-e", "t b"), T(200, 102, "Đồng bằng trung tâm", "t sm"), T(310, 62, "A-pa-lát", "t b"), T(20, 135, "Tây", "t sm", "start"), T(360, 135, "Đông", "t sm", "end"), cap="Lát cắt địa hình Bắc Mỹ theo chiều tây – đông (giản lược)"),
  [(r"Mô tả địa hình theo lát cắt", r"Đọc lát cắt từ tây sang đông: xác định dạng địa hình (núi trẻ, đồng bằng, núi già), độ cao tương đối, đặc điểm.",
    [(r"Đi theo vĩ tuyến 40°B từ tây sang đông nước Hoa Kỳ, ta lần lượt gặp những dạng địa hình nào?", [
      r"Phía tây: hệ thống núi trẻ Coóc-đi-e cao đồ sộ, xen các cao nguyên, bồn địa.",
      r"Ở giữa: đồng bằng trung tâm rộng lớn (lưu vực Mi-xi-xi-pi), địa hình thấp, bằng phẳng.",
      r"Phía đông: dãy núi già A-pa-lát thấp, sườn thoải, rồi đến đồng bằng ven Đại Tây Dương.",
      r"Vậy địa hình Bắc Mỹ có dạng “lòng máng”: núi cao phía tây, đồng bằng ở giữa, núi thấp phía đông."])]),
  ]),
 U(r"Trung và Nam Mỹ: tự nhiên, dân cư và rừng A-ma-dôn", [
   r"<b>Thiên nhiên phân hoá</b> theo chiều bắc – nam (xích đạo, nhiệt đới, cận nhiệt, ôn đới), theo chiều đông – tây (eo đất Trung Mỹ và quần đảo Ăng-ti: sườn đông mưa nhiều, rừng rậm; sườn tây khô hơn) và theo độ cao (dãy <b>An-đét</b>: từ chân núi lên đỉnh lần lượt rừng nhiệt đới → rừng lá rộng → rừng lá kim → đồng cỏ → băng tuyết).",
   r"<b>Địa hình Nam Mỹ</b>: phía tây là dãy An-đét cao, đồ sộ nhất châu Mỹ; ở giữa là các đồng bằng (A-ma-dôn – rộng nhất thế giới, Ô-ri-nô-cô, Pam-pa, La Pla-ta); phía đông là sơn nguyên (Bra-xin, Guy-a-na). Sông <b>A-ma-dôn</b> có lưu lượng nước lớn nhất thế giới.",
   r"<b>Dân cư</b>: thành phần đa dạng, nhiều người lai; văn hoá <b>Mỹ La-tinh</b> độc đáo. Tỉ lệ dân thành thị cao (khoảng 80%) nhưng đô thị hoá còn mang tính tự phát ⇒ thất nghiệp, nhà ổ chuột, ô nhiễm. Đô thị lớn: Xao Pao-lô, Ri-ô đê Gia-nê-rô, Bu-ê-nốt Ai-rét.",
   r"<b>Rừng A-ma-dôn</b> (khoảng 5,5 triệu km²) – “lá phổi xanh” của Trái Đất: điều hoà khí hậu, đa dạng sinh học bậc nhất, nguồn gen quý. Đang bị khai thác gỗ, đốt rừng làm nông nghiệp, khai khoáng, làm đường ⇒ diện tích suy giảm. Giải pháp: giám sát bằng vệ tinh, trồng rừng, lập khu bảo tồn, phát triển du lịch sinh thái.",
  ], S(360, 150, P([(80, 140), (170, 18), (260, 140)], "s"), L(102, 110, 238, 110, "s thin"), L(126, 78, 214, 78, "s thin"), L(147, 50, 193, 50, "s thin"), L(161, 31, 179, 31, "s thin"), T(170, 130, "rừng nhiệt đới", "t sm"), T(170, 99, "rừng lá rộng", "t sm"), T(170, 68, "lá kim", "t sm"), T(275, 45, "đồng cỏ núi cao", "t sm", "start"), L(186, 42, 270, 42, "s g"), T(275, 25, "băng tuyết", "t sm", "start"), L(176, 25, 270, 22, "s g"), T(20, 60, "An-đét", "t b", "start"), cap="Thiên nhiên thay đổi theo độ cao trên sườn An-đét"),
  [(r"Giải thích sự phân hoá thiên nhiên theo độ cao", r"Càng lên cao nhiệt độ càng giảm (khoảng 0,6 °C mỗi 100 m) ⇒ thảm thực vật thay đổi thành các vành đai.",
    [(r"Chân núi An-đét ở vùng xích đạo có nhiệt độ 27 °C. Ở độ cao 3 000 m nhiệt độ khoảng bao nhiêu? Vì sao thiên nhiên thay đổi theo độ cao?", [
      r"Nhiệt độ giảm khoảng 0,6 °C mỗi 100 m ⇒ lên 3 000 m giảm $30 \times 0{,}6 = 18$ °C.",
      r"Nhiệt độ ở độ cao 3 000 m khoảng $27 - 18 = 9$ °C.",
      r"Nhiệt độ, độ ẩm thay đổi theo độ cao nên thảm thực vật cũng thay đổi: rừng nhiệt đới → rừng lá rộng → lá kim → đồng cỏ → băng tuyết.",
      r"Vậy ở độ cao 3 000 m nhiệt độ khoảng 9 °C; thiên nhiên An-đét phân hoá theo độ cao do nhiệt độ giảm dần."])]),
   (r"Đề xuất biện pháp bảo vệ rừng A-ma-dôn", r"Nêu vai trò → hiện trạng, nguyên nhân suy giảm → biện pháp.",
    [(r"Vì sao phải bảo vệ rừng A-ma-dôn? Nêu hai biện pháp.", [
      r"Rừng A-ma-dôn hấp thụ nhiều khí CO₂, cung cấp ô xi, điều hoà khí hậu toàn cầu, là kho đa dạng sinh học.",
      r"Rừng đang bị chặt phá, đốt để lấy đất trồng trọt, chăn nuôi, khai khoáng.",
      r"Biện pháp: giám sát nạn phá rừng bằng vệ tinh, xử phạt nghiêm; trồng lại rừng, mở rộng khu bảo tồn.",
      r"Vậy bảo vệ rừng A-ma-dôn là bảo vệ “lá phổi xanh” của cả hành tinh."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 5. Châu Đại Dương và châu Nam Cực", [
  r"Châu Đại Dương nhỏ nhất thế giới, gồm lục địa Ô-xtrây-li-a và các đảo, quần đảo ở Thái Bình Dương.",
  r"Châu Nam Cực là châu lục lạnh nhất, gần như toàn bộ bị băng bao phủ, dành cho nghiên cứu khoa học.",
 ], [
 U(r"Châu Đại Dương", [
   r"<b>Vị trí, phạm vi</b>: diện tích khoảng <b>8,5 triệu km²</b>, nhỏ nhất thế giới; gồm <b>lục địa Ô-xtrây-li-a</b>, các đảo lớn Niu Ghi-nê, Niu Di-lân và các chuỗi đảo <b>Mê-la-nê-di</b>, <b>Mi-crô-nê-di</b>, <b>Pô-li-nê-di</b>.",
   r"<b>Thiên nhiên các đảo</b>: phần lớn có khí hậu nóng ẩm, mưa nhiều, rừng rậm; nhiều đảo núi lửa và đảo san hô. Biến đổi khí hậu, nước biển dâng đe doạ nhiều quốc đảo nhỏ.",
   r"<b>Ô-xtrây-li-a</b>: diện tích khoảng <b>7,7 triệu km²</b>; phần lớn lãnh thổ khô hạn, hoang mạc chiếm diện tích lớn (do đường chí tuyến Nam chạy qua giữa lục địa, phía đông có dãy Trường Sơn Ô-xtrây-li-a chắn gió). Sinh vật độc đáo: <b>căng-gu-ru, gấu cô-a-la, thú mỏ vịt</b>, cây bạch đàn.",
   r"Dân cư Ô-xtrây-li-a khoảng <b>25,7 triệu người</b> (2020), mật độ thấp, tập trung ở vùng duyên hải phía đông, đông nam; đô thị hoá cao (khoảng 86%; Xít-ni, Men-bơn); đa văn hoá, nhiều người nhập cư. Kinh tế phát triển: xuất khẩu lúa mì, len, thịt bò, khoáng sản (sắt, than, vàng); dịch vụ, du lịch, giáo dục.",
  ], S(360, 120, tree("Châu Đại Dương (≈ 8,5 triệu km²)", [("Ô-xtrây-li-a", "≈ 7,7 triệu km²"), ("Đảo lớn", "Niu Ghi-nê…"), ("Chuỗi đảo", "ba nhóm đảo")], w=110), cap="Các bộ phận của châu Đại Dương"),
  [(r"Giải thích khí hậu khô hạn của Ô-xtrây-li-a", r"Dựa vào vị trí so với chí tuyến, hướng gió, ảnh hưởng của địa hình chắn gió.",
    [(r"Vì sao phần lớn lục địa Ô-xtrây-li-a khô hạn?", [
      r"Đường chí tuyến Nam chạy qua giữa lục địa ⇒ chịu ảnh hưởng của áp cao chí tuyến, ít mưa.",
      r"Dãy Trường Sơn Ô-xtrây-li-a ở phía đông chắn gió ẩm từ Thái Bình Dương, mưa chủ yếu ở sườn đông.",
      r"Lục địa rộng, hình khối, ảnh hưởng của biển khó vào sâu bên trong.",
      r"Vậy phần lớn diện tích Ô-xtrây-li-a là hoang mạc và bán hoang mạc."])]),
   (r"Tính mật độ dân số Ô-xtrây-li-a", r"Mật độ = số dân : diện tích.",
    [(r"Ô-xtrây-li-a có khoảng 25,7 triệu người, diện tích khoảng 7,7 triệu km². Tính mật độ dân số.", [
      r"Mật độ $= \dfrac{25{,}7 \text{ triệu}}{7{,}7 \text{ triệu}} \approx 3{,}3$ (người/km²).",
      r"Vậy mật độ dân số Ô-xtrây-li-a chỉ khoảng 3 người/km² – rất thưa thớt."])]),
  ]),
 U(r"Châu Nam Cực", [
   r"<b>Vị trí</b>: nằm gần như hoàn toàn trong vòng cực Nam, bao quanh là các biển của Thái Bình Dương, Đại Tây Dương, Ấn Độ Dương (Nam Đại Dương); diện tích khoảng <b>14,1 triệu km²</b>. Châu Nam Cực được phát hiện năm <b>1820</b>.",
   r"<b>Tự nhiên</b>: gần như toàn bộ bề mặt bị phủ bởi lớp băng dày (trung bình khoảng 2 km), là châu lục <b>lạnh nhất</b>, khô nhất và nhiều gió bão nhất. Nhiệt độ thấp nhất đo được là <b>−89,2 °C</b> tại trạm Vô-xtốc (năm 1983). Sinh vật: chim cánh cụt, hải cẩu, cá voi, chim biển sống ven bờ; thực vật hầu như không có.",
   r"<b>Hiệp ước Nam Cực</b> kí năm <b>1959</b> (có hiệu lực 1961): Nam Cực chỉ dùng cho mục đích hoà bình, nghiên cứu khoa học; cấm thử vũ khí, khai thác khoáng sản; không nước nào được tuyên bố chủ quyền. Nhiều nước đặt trạm nghiên cứu tại đây.",
   r"<b>Biến đổi khí hậu</b>: Trái Đất nóng lên làm băng ở Nam Cực tan, các thềm băng vỡ ⇒ mực nước biển dâng, đe doạ các vùng ven biển thấp trên thế giới (trong đó có đồng bằng sông Cửu Long).",
  ], S(360, 150, C(170, 66, 54, "s f2"), C(170, 66, 30, "s f1"), D(170, 72), T(170, 62, "Cực Nam", "t sm"), C(170, 66, 62, "s d"), T(240, 18, "vòng cực Nam", "t sm a", "start"), L(214, 28, 236, 22, "s g"), T(262, 66, "băng dày", "t sm", "start"), T(262, 82, "≈ 2 km", "t sm", "start"), L(204, 70, 258, 70, "s g"), T(170, 145, "Nhiệt độ thấp nhất: −89,2 °C (Vô-xtốc, 1983)", "t sm"), cap="Châu Nam Cực – lục địa băng giá"),
  [(r"Giải thích đặc điểm khí hậu Nam Cực", r"Dựa vào vĩ độ cao (góc chiếu nhỏ, đêm địa cực), bề mặt băng phản xạ mạnh ánh sáng, độ cao trung bình lớn.",
    [(r"Vì sao châu Nam Cực là châu lục lạnh nhất thế giới?", [
      r"Nằm gần như hoàn toàn trong vòng cực Nam ⇒ góc chiếu của Mặt Trời rất nhỏ, có thời kì đêm địa cực kéo dài.",
      r"Bề mặt băng tuyết phản xạ phần lớn bức xạ Mặt Trời nên mặt đất hấp thụ rất ít nhiệt.",
      r"Lớp băng dày làm độ cao trung bình của lục địa lớn ⇒ nhiệt độ càng thấp.",
      r"Vậy Nam Cực lạnh nhất thế giới, có nơi xuống tới −89,2 °C."])]),
  ]),
 ]),
]

G = {"7": G7}
