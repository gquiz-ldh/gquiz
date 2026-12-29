# Sổ tay Địa lí 10 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Địa lí"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def boxes(items, y=40, w=104, h=46, gap=14, W=360, cls=("s f1", "s f2")):
    """Hàng hộp nối bằng mũi tên: items là list (tiêu đề, dòng phụ)."""
    n = len(items); tot = n * w + (n - 1) * gap; x = (W - tot) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, y0=14, w=106, W=360, rw=160):
    """Sơ đồ cây 1 gốc – nhiều nhánh: kids là list (tiêu đề, dòng phụ)."""
    n = len(kids); out = R(W / 2 - rw / 2, y0, rw, 30, "s f1", 8) + T(W / 2, y0 + 20, root, "t b")
    step = W / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(W / 2, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 44, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "")
    return out

def climchart(temps, rains):
    """Biểu đồ nhiệt độ – lượng mưa: cột mưa (trục trái, mm), đường nhiệt độ (trục phải, °C)."""
    x0, y0, w, h = 56, 190, 312, 150; out = L(x0, y0, x0 + w, y0, "s") + L(x0, y0, x0, y0 - h - 8, "s") + L(x0 + w, y0, x0 + w, y0 - h - 8, "s")
    for v in (0, 100, 200, 300):
        y = y0 - v * h / 350; out += L(x0 - 4, y, x0, y, "s thin") + T(x0 - 7, y + 4, str(v), "t sm", "end")
    for v in (0, 10, 20, 30):
        y = y0 - v * h / 35; out += L(x0 + w, y, x0 + w + 4, y, "s thin") + T(x0 + w + 8, y + 4, str(v), "t sm", "start")
    out += T(x0 - 8, y0 - h - 14, "mm", "t sm", "end") + T(x0 + w + 8, y0 - h - 14, "°C", "t sm", "start")
    cw = w / 12; pts = []
    for i, (t, r) in enumerate(zip(temps, rains)):
        x = x0 + i * cw; out += R(x + 5, y0 - r * h / 350, cw - 10, r * h / 350, "s f2") + T(x + cw / 2, y0 + 15, str(i + 1), "t sm")
        pts.append((x + cw / 2, y0 - t * h / 35))
    out += P(pts, "s a", False) + "".join(D(px, py, "dot a") for px, py in pts)
    return out

def pyr(cx, kind, name, sub):
    """Tháp dân số dạng mở rộng / ổn định / thu hẹp."""
    if kind == 0: pts = [(cx - 56, 170), (cx + 56, 170), (cx + 8, 40), (cx - 8, 40)]
    elif kind == 1: pts = [(cx - 40, 170), (cx + 40, 170), (cx + 38, 110), (cx + 22, 40), (cx - 22, 40), (cx - 38, 110)]
    else: pts = [(cx - 30, 170), (cx + 30, 170), (cx + 44, 105), (cx + 26, 40), (cx - 26, 40), (cx - 44, 105)]
    return P(pts, "s f1") + L(cx, 36, cx, 170, "s") + T(cx - 28, 30, "nam", "t sm") + T(cx + 28, 30, "nữ", "t sm") + T(cx, 190, name, "t b") + T(cx, 207, sub, "t sm")

G10 = [
# ======================================================================
CH(r"Mở đầu và Chương 1. Sử dụng bản đồ", [
  r"Địa lí là môn học vừa thuộc khoa học tự nhiên vừa thuộc khoa học xã hội, gắn với nhiều ngành nghề.",
  r"Các phương pháp biểu hiện đối tượng địa lí trên bản đồ: kí hiệu, đường chuyển động, chấm điểm, khoanh vùng, bản đồ – biểu đồ.",
  r"Cách đọc, sử dụng bản đồ trong học tập, đời sống; ứng dụng của GPS và bản đồ số.",
 ], [
 U(r"Môn Địa lí với định hướng nghề nghiệp. Các phương pháp biểu hiện trên bản đồ", [
   r"Môn Địa lí nghiên cứu <b>Trái Đất – môi trường sống của con người</b> và các hoạt động kinh tế – xã hội trên đó. Môn học có tính tổng hợp, gồm <b>địa lí tự nhiên</b> và <b>địa lí kinh tế – xã hội</b>, rèn kĩ năng bản đồ, số liệu, biểu đồ. Nhiều nghề cần kiến thức Địa lí: khí tượng – thủy văn, quy hoạch đô thị, quản lí đất đai, du lịch, môi trường, bản đồ – GIS…",
   r"<b>Phương pháp kí hiệu</b>: biểu hiện đối tượng phân bố theo <b>điểm</b> cụ thể (mỏ khoáng sản, nhà máy, thành phố). Có kí hiệu hình học, kí hiệu chữ, kí hiệu tượng hình; kích thước, màu sắc kí hiệu cho biết quy mô, chất lượng của đối tượng.",
   r"<b>Phương pháp đường chuyển động</b>: dùng mũi tên thể hiện sự di chuyển (gió, dòng biển, luồng di dân, luồng hàng hoá); màu sắc mũi tên cho biết tính chất (dòng nóng, dòng lạnh), độ dày cho biết khối lượng.",
   r"<b>Phương pháp chấm điểm</b>: mỗi chấm ứng với một giá trị nhất định, dùng cho đối tượng phân bố phân tán, lẻ tẻ (dân cư nông thôn, đàn gia súc). <b>Phương pháp khoanh vùng</b> (vùng phân bố): khoanh vùng phân bố đối tượng không đều khắp (vùng trồng cây, vùng phân bố dân tộc). <b>Bản đồ – biểu đồ</b>: đặt biểu đồ vào từng đơn vị lãnh thổ để thể hiện giá trị tổng cộng của đối tượng ở đơn vị đó.",
   r"Lưu ý hay nhầm: chấm điểm cho biết <b>số lượng và sự phân bố</b>, còn khoanh vùng chỉ cho biết <b>nơi có</b> đối tượng.",
  ], S(420, 132,
     R(8, 10, 96, 84, "s", 6), C(36, 40, 9, "s f1"), P([(70, 30), (82, 52), (58, 52)], "s f2"), R(42, 62, 16, 16, "s a"), T(56, 110, "Kí hiệu", "t b"), T(56, 126, "mỏ, nhà máy", "t sm"),
     R(111, 10, 96, 84, "s", 6), Ar(122, 80, 168, 46), Ar(150, 84, 196, 36, "s"), T(159, 110, "Chuyển động", "t b"), T(159, 126, "gió, dòng biển", "t sm"),
     R(214, 10, 96, 84, "s", 6), D(232, 30), D(246, 40), D(238, 58), D(262, 28), D(258, 72), D(280, 50), D(292, 36), D(286, 76), D(226, 80), D(270, 60), T(262, 110, "Chấm điểm", "t b"), T(262, 126, "dân cư", "t sm"),
     R(317, 10, 96, 84, "s", 6), P([(332, 30), (372, 20), (398, 46), (380, 80), (340, 72)], "s f2"), T(365, 110, "Khoanh vùng", "t b"), T(365, 126, "vùng trồng cây", "t sm"),
     cap="Bốn phương pháp biểu hiện thường gặp trên bản đồ"),
  [(r"Nhận biết phương pháp biểu hiện", r"Xét đối tượng phân bố thế nào: theo điểm cụ thể ⇒ kí hiệu; di chuyển ⇒ đường chuyển động; phân tán lẻ tẻ ⇒ chấm điểm; theo vùng ⇒ khoanh vùng; giá trị tổng theo đơn vị hành chính ⇒ bản đồ – biểu đồ.",
    [(r"Nên dùng phương pháp nào để thể hiện: (1) các nhà máy thủy điện; (2) hướng gió mùa mùa đông; (3) sự phân bố dân cư nông thôn; (4) sản lượng lúa của từng tỉnh?", [
      r"(1) Nhà máy thủy điện có vị trí cụ thể ⇒ phương pháp kí hiệu.",
      r"(2) Gió là đối tượng di chuyển ⇒ phương pháp đường chuyển động.",
      r"(3) Dân cư nông thôn phân tán ⇒ phương pháp chấm điểm.",
      r"(4) Giá trị tổng cộng theo đơn vị hành chính ⇒ phương pháp bản đồ – biểu đồ.",
      r"Vậy: (1) kí hiệu, (2) đường chuyển động, (3) chấm điểm, (4) bản đồ – biểu đồ."])]),
  ]),
 U(r"Sử dụng bản đồ trong học tập và đời sống. GPS và bản đồ số", [
   r"Muốn sử dụng bản đồ cần: <b>chọn bản đồ phù hợp</b> với mục đích; đọc <b>tên bản đồ, chú giải, tỉ lệ, phương hướng</b>; tìm mối liên hệ giữa các đối tượng (ví dụ: địa hình – sông ngòi – khí hậu).",
   r"<b>Tỉ lệ bản đồ</b> $1 : M$ cho biết 1 đơn vị trên bản đồ ứng với $M$ đơn vị ngoài thực tế: khoảng cách thực $=$ khoảng cách trên bản đồ $\times M$. Tỉ lệ càng lớn ($M$ càng nhỏ) bản đồ càng chi tiết. Đổi đơn vị: $1\ \mathrm{km} = 100\,000\ \mathrm{cm}$.",
   r"Phương hướng: nếu bản đồ có lưới kinh – vĩ tuyến thì dựa vào lưới (kinh tuyến chỉ hướng bắc – nam, vĩ tuyến chỉ hướng đông – tây); nếu không có thì dựa vào mũi tên chỉ hướng bắc.",
   r"<b>GPS</b> (hệ thống định vị toàn cầu) do Hoa Kì xây dựng, gồm các vệ tinh quay quanh Trái Đất, trạm điều khiển mặt đất và thiết bị thu. Máy thu nhận tín hiệu từ ít nhất 4 vệ tinh để xác định vị trí (kinh độ, vĩ độ, độ cao) và thời gian. Ứng dụng: dẫn đường, theo dõi phương tiện, cứu hộ, đo đạc, nông nghiệp chính xác.",
   r"<b>Bản đồ số</b> là bản đồ lưu dưới dạng số, hiển thị trên máy tính, điện thoại; dễ cập nhật, phóng to – thu nhỏ, kết hợp GPS để tìm đường, tra cứu địa điểm, theo dõi giao thông theo thời gian thực.",
  ], S(400, 130, R(40, 40, 80, 12, "s f1"), R(120, 40, 80, 12, "s"), R(200, 40, 80, 12, "s f1"), R(280, 40, 80, 12, "s"),
     T(40, 72, "0", "t sm"), T(120, 72, "1", "t sm"), T(200, 72, "2", "t sm"), T(280, 72, "3", "t sm"), T(360, 72, "4 km", "t sm"),
     T(200, 24, "Thước tỉ lệ: 1 cm trên bản đồ ứng với 1 km", "t sm"), T(200, 100, "Tỉ lệ số 1 : 100 000", "t b"), T(200, 120, "khoảng cách thực = khoảng cách bản đồ × 100 000", "t sm a"),
     cap="Tỉ lệ thước và tỉ lệ số"),
  [(r"Tính khoảng cách thực tế từ tỉ lệ bản đồ", r"Khoảng cách thực $=$ khoảng cách trên bản đồ $\times M$, sau đó đổi cm ra km (chia $100\,000$).",
    [(r"Trên bản đồ tỉ lệ $1 : 6\,000\,000$, khoảng cách giữa hai thành phố đo được 3 cm. Tính khoảng cách thực.", [
      r"Khoảng cách thực $= 3 \times 6\,000\,000 = 18\,000\,000$ cm.",
      r"Đổi ra km: $18\,000\,000 : 100\,000 = 180$ km.",
      r"Vậy hai thành phố cách nhau khoảng 180 km."]),
     (r"Hai địa điểm cách nhau 25 km ngoài thực tế, trên bản đồ đo được 5 cm. Tìm tỉ lệ bản đồ.", [
      r"Đổi 25 km $= 2\,500\,000$ cm.",
      r"$M = 2\,500\,000 : 5 = 500\,000$.",
      r"Vậy bản đồ có tỉ lệ $1 : 500\,000$."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 2. Trái Đất", [
  r"Trái Đất hình thành cách đây khoảng 4,6 tỉ năm; vỏ Trái Đất gồm vỏ lục địa và vỏ đại dương, cấu tạo từ khoáng vật và đá.",
  r"Hệ quả chuyển động tự quay: ngày đêm luân phiên, giờ trên Trái Đất, lệch hướng chuyển động.",
  r"Hệ quả chuyển động quanh Mặt Trời: chuyển động biểu kiến của Mặt Trời, mùa, ngày đêm dài ngắn theo mùa và vĩ độ.",
 ], [
 U(r"Sự hình thành Trái Đất, vỏ Trái Đất và vật liệu cấu tạo", [
   r"Theo các giả thuyết phổ biến, Hệ Mặt Trời hình thành từ một <b>đám mây bụi và khí</b> khổng lồ quay quanh tâm; vật chất tập trung ở tâm tạo Mặt Trời, phần còn lại kết tụ thành các hành tinh, trong đó có Trái Đất (khoảng <b>4,6 tỉ năm</b> trước). Bán kính trung bình Trái Đất khoảng 6 371 km.",
   r"Cấu trúc Trái Đất: <b>vỏ</b> (mỏng nhất), <b>lớp man-ti</b> (đến độ sâu khoảng 2 900 km), <b>nhân</b> (nhân ngoài lỏng, nhân trong rắn, đến tâm khoảng 6 371 km).",
   r"<b>Vỏ Trái Đất</b> gồm <b>vỏ lục địa</b> (dày trung bình 35 – 40 km, ở miền núi cao tới 70 – 80 km; gồm tầng trầm tích, tầng granit, tầng badan) và <b>vỏ đại dương</b> (dày khoảng 5 – 10 km; không có tầng granit).",
   r"Vật liệu cấu tạo vỏ: <b>khoáng vật</b> (nguyên tố hoặc hợp chất tự nhiên như thạch anh, mi-ca, fen-pát) và <b>đá</b>. Theo nguồn gốc có 3 nhóm đá: <b>mắc-ma</b> (granit, badan – do mắc-ma nguội đông), <b>trầm tích</b> (đá vôi, sa thạch – do vật liệu lắng đọng, nén chặt), <b>biến chất</b> (đá hoa, gơ-nai – do đá cũ bị biến đổi dưới nhiệt độ, áp suất cao).",
  ], S(400, 150, C(110, 75, 66, "s"), C(110, 75, 60, "s f2"), C(110, 75, 34, "s f1"), C(110, 75, 16, "s a"),
     L(152, 22, 214, 22, "s thin"), T(220, 26, "Vỏ: 5 – 70 km", "t sm", "start"),
     L(160, 50, 214, 50, "s thin"), T(220, 54, "Man-ti: đến ~2 900 km", "t sm", "start"),
     L(138, 86, 214, 86, "s thin"), T(220, 90, "Nhân ngoài (lỏng): đến ~5 100 km", "t sm", "start"),
     L(110, 75, 110, 75, "s"), L(120, 118, 214, 118, "s thin"), L(118, 118, 112, 88, "s thin"), T(220, 122, "Nhân trong (rắn): đến tâm", "t sm", "start"),
     cap="Cấu trúc bên trong Trái Đất (không theo tỉ lệ)"),
  [(r"Xác định nguồn gốc các loại đá", r"Hình thành do mắc-ma nguội ⇒ đá mắc-ma; do lắng đọng, nén chặt vật liệu ⇒ trầm tích; do đá có sẵn biến đổi bởi nhiệt độ, áp suất ⇒ biến chất.",
    [(r"Cho các đá: granit, đá vôi, đá hoa (cẩm thạch), badan, sa thạch. Xếp vào 3 nhóm đá.", [
      r"Granit, badan do mắc-ma nguội đông ⇒ đá mắc-ma.",
      r"Đá vôi, sa thạch do vật liệu lắng đọng thành lớp ⇒ đá trầm tích.",
      r"Đá hoa hình thành khi đá vôi bị biến đổi ở nhiệt độ, áp suất cao ⇒ đá biến chất.",
      r"Vậy mắc-ma: granit, badan; trầm tích: đá vôi, sa thạch; biến chất: đá hoa."])]),
  ]),
 U(r"Hệ quả địa lí các chuyển động chính của Trái Đất", [
   r"<b>Tự quay quanh trục</b> theo hướng tây → đông, một vòng hết 24 giờ (chính xác 23 giờ 56 phút 4 giây). Hệ quả: <b>ngày đêm luân phiên</b>; <b>giờ trên Trái Đất</b> (mỗi kinh tuyến có một giờ địa phương: lệch $1^\circ$ kinh độ thì lệch 4 phút); <b>lệch hướng chuyển động</b> của các vật (bán cầu Bắc lệch phải, bán cầu Nam lệch trái theo hướng chuyển động).",
   r"<b>Giờ múi</b>: Trái Đất chia 24 múi, mỗi múi rộng $15^\circ$ kinh tuyến; múi số 0 có kinh tuyến gốc đi qua Grin-uých (giờ GMT). Việt Nam thuộc <b>múi giờ số 7</b> (UTC+7). Lấy kinh tuyến $180^\circ$ làm <b>đường chuyển ngày quốc tế</b>: đi từ tây sang đông qua đường này thì lùi lại 1 ngày, đi từ đông sang tây thì tăng thêm 1 ngày.",
   r"<b>Chuyển động quanh Mặt Trời</b> theo quỹ đạo hình elip, hướng tây → đông, một vòng hết 365 ngày 6 giờ; trục nghiêng $66^\circ 33'$ so với mặt phẳng quỹ đạo và không đổi phương. Hệ quả: <b>chuyển động biểu kiến hằng năm của Mặt Trời</b> giữa hai chí tuyến ($23^\circ 27'$B và $23^\circ 27'$N).",
   r"<b>Mùa</b>: theo dương lịch ở bán cầu Bắc, xuân từ 21/3 (xuân phân), hạ từ 22/6 (hạ chí), thu từ 23/9 (thu phân), đông từ 22/12 (đông chí); bán cầu Nam ngược lại. <b>Ngày đêm dài ngắn</b> theo mùa và vĩ độ: mùa hạ ngày dài hơn đêm; ngày 21/3 và 23/9 mọi nơi ngày bằng đêm; từ vòng cực ($66^\circ 33'$) về cực có ngày hoặc đêm dài 24 giờ; ở cực có 6 tháng ngày, 6 tháng đêm.",
   r"Góc nhập xạ (độ cao Mặt Trời) lúc 12 giờ trưa: $h = 90^\circ - |\varphi - \alpha|$, với $\varphi$ là vĩ độ nơi xét, $\alpha$ là vĩ độ nơi Mặt Trời lên thiên đỉnh hôm đó (bắc dương, nam âm).",
  ], S(420, 200, E(210, 100, 150, 66, "s thin"), C(210, 100, 22, "s f1"), T(210, 104, "Mặt Trời", "t sm"),
     C(60, 100, 12, "s f2"), T(60, 130, "21/3", "t b"), T(60, 146, "xuân phân", "t sm"),
     C(210, 34, 12, "s f2"), T(210, 16, "22/6 – hạ chí", "t b"),
     C(360, 100, 12, "s f2"), T(360, 130, "23/9", "t b"), T(360, 146, "thu phân", "t sm"),
     C(210, 166, 12, "s f2"), T(210, 194, "22/12 – đông chí", "t b"),
     Ar(118, 50, 98, 60), Ar(302, 150, 322, 140), T(305, 50, "Tây → Đông", "t sm a"),
     cap="Vị trí Trái Đất trên quỹ đạo vào ngày bắt đầu các mùa (bán cầu Bắc)"),
  [(r"Tính giờ địa phương và giờ múi", r"Giờ địa phương: chênh $1^\circ$ kinh độ ⇒ chênh 4 phút, phía đông sớm hơn. Giờ múi: chênh mỗi múi 1 giờ; nơi ở múi lớn hơn (phía đông) có giờ sớm hơn; vượt 24 giờ thì sang ngày hôm sau, dưới 0 giờ thì lùi về hôm trước.",
    [(r"Khi ở Hà Nội (múi 7) là 8 giờ ngày 1/1/2025 thì ở Luân Đôn (múi 0) và Niu Oóc (múi −5) là mấy giờ, ngày nào?", [
      r"Luân Đôn kém Hà Nội $7 - 0 = 7$ giờ ⇒ $8 - 7 = 1$ giờ ngày 1/1/2025.",
      r"Niu Oóc kém Hà Nội $7 - (-5) = 12$ giờ ⇒ $8 - 12 = -4$, tức $24 - 4 = 20$ giờ của ngày hôm trước.",
      r"Vậy Luân Đôn là 1 giờ ngày 1/1/2025, Niu Oóc là 20 giờ ngày 31/12/2024."]),
     (r"Khi giờ địa phương ở kinh tuyến gốc là 12 giờ thì giờ địa phương ở kinh tuyến $105^\circ$Đ là mấy giờ?", [
      r"Chênh kinh độ $105^\circ$, mỗi độ 4 phút ⇒ chênh $105 \times 4 = 420$ phút $= 7$ giờ.",
      r"Kinh tuyến $105^\circ$Đ ở phía đông nên giờ sớm hơn: $12 + 7 = 19$ giờ.",
      r"Vậy giờ địa phương ở kinh tuyến $105^\circ$Đ là 19 giờ."])]),
   (r"Tính góc nhập xạ lúc giữa trưa", r"Xác định $\alpha$ của ngày đó (21/3 và 23/9: $0^\circ$; 22/6: $23^\circ 27'$B; 22/12: $23^\circ 27'$N), rồi tính $h = 90^\circ - |\varphi - \alpha|$.",
    [(r"Tính góc nhập xạ lúc 12 giờ trưa ở Hà Nội ($\varphi = 21^\circ 02'$B) vào ngày 22/6 và 22/12.", [
      r"Ngày 22/6: $\alpha = 23^\circ 27'$ ⇒ $h = 90^\circ - (23^\circ 27' - 21^\circ 02') = 90^\circ - 2^\circ 25' = 87^\circ 35'$.",
      r"Ngày 22/12: $\alpha = -23^\circ 27'$ ⇒ $h = 90^\circ - (21^\circ 02' + 23^\circ 27') = 90^\circ - 44^\circ 29' = 45^\circ 31'$.",
      r"Vậy góc nhập xạ ở Hà Nội là $87^\circ 35'$ ngày 22/6 và $45^\circ 31'$ ngày 22/12 – lí do mùa hạ nóng, mùa đông lạnh."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 3. Thạch quyển", [
  r"Thạch quyển gồm vỏ Trái Đất và phần trên của lớp man-ti, dày khoảng 100 km.",
  r"Thuyết kiến tạo mảng giải thích sự hình thành núi, vực biển, động đất, núi lửa.",
  r"Nội lực và ngoại lực cùng tác động, tạo nên địa hình bề mặt Trái Đất.",
 ], [
 U(r"Thạch quyển. Thuyết kiến tạo mảng", [
   r"<b>Thạch quyển</b> là lớp vỏ cứng ngoài cùng của Trái Đất, gồm <b>vỏ Trái Đất và phần trên của lớp man-ti</b>, dày khoảng 100 km. Thạch quyển nằm trên lớp quánh dẻo (quyển mềm) của man-ti. Lưu ý: thạch quyển <b>không</b> đồng nghĩa với vỏ Trái Đất.",
   r"<b>Thuyết kiến tạo mảng</b>: thạch quyển bị các đứt gãy chia thành các <b>mảng kiến tạo</b>; 7 mảng lớn: Thái Bình Dương, Âu – Á, Ấn Độ – Ô-xtrây-li-a, Phi, Bắc Mỹ, Nam Mỹ, Nam Cực. Các mảng trôi trên lớp quánh dẻo nhờ các dòng đối lưu vật chất trong man-ti, tốc độ vài cm mỗi năm.",
   r"<b>Tiếp xúc tách dãn</b>: hai mảng tách xa nhau, mắc-ma trào lên tạo <b>sống núi ngầm</b> giữa đại dương, đáy biển mở rộng (ví dụ: sống núi giữa Đại Tây Dương). <b>Tiếp xúc dồn ép (hội tụ)</b>: hai mảng xô vào nhau; mảng đại dương nặng hơn chìm xuống dưới tạo <b>vực biển sâu</b>, núi lửa (ví dụ vực Ma-ri-a-na sâu khoảng 11 000 m); hai mảng lục địa xô húc tạo <b>núi cao</b> (Hi-ma-lay-a, đỉnh Ê-vơ-rét 8 848,86 m – số đo năm 2020).",
   r"Ranh giới các mảng là nơi vỏ Trái Đất không ổn định: tập trung <b>động đất, núi lửa</b> (vành đai lửa Thái Bình Dương, vành đai Địa Trung Hải – Hi-ma-lay-a).",
  ], S(420, 150, T(105, 18, "Tách dãn", "t b"), R(12, 70, 86, 26, "s f2"), R(112, 70, 86, 26, "s f2"), Ar(90, 58, 40, 58), Ar(120, 58, 170, 58), Ar(105, 130, 105, 74), T(105, 146, "mắc-ma trào lên", "t sm"), T(105, 112, "sống núi ngầm", "t sm a"),
     L(210, 10, 210, 140, "s d"),
     T(315, 18, "Dồn ép (hội tụ)", "t b"), R(225, 64, 80, 26, "s f2"), P([(310, 64), (408, 64), (408, 90), (330, 90), (300, 124), (294, 112)], "s f1"), P([(300, 64), (310, 40), (322, 64)], "s"), Ar(240, 52, 280, 52), Ar(400, 52, 336, 52), T(370, 112, "vực biển, núi", "t sm a"),
     cap="Hai kiểu tiếp xúc chính của các mảng kiến tạo"),
  [(r"Giải thích địa hình bằng thuyết kiến tạo mảng", r"Xác định vị trí đối tượng: ở ranh giới hai mảng nào, kiểu tiếp xúc gì (tách dãn hay dồn ép); từ đó suy ra địa hình được tạo thành.",
    [(r"Vì sao dãy Hi-ma-lay-a cao nhất thế giới và vẫn đang tiếp tục được nâng lên?", [
      r"Hi-ma-lay-a nằm ở ranh giới mảng Ấn Độ – Ô-xtrây-li-a và mảng Âu – Á.",
      r"Hai mảng lục địa xô húc vào nhau (tiếp xúc dồn ép); vỏ lục địa nhẹ, khó chìm nên bị nén ép, uốn nếp và nâng cao.",
      r"Mảng Ấn Độ – Ô-xtrây-li-a vẫn tiếp tục chuyển dịch lên phía bắc nên quá trình nâng lên chưa dừng.",
      r"Vậy Hi-ma-lay-a là kết quả của sự dồn ép giữa hai mảng lục địa và vẫn đang được nâng cao."])]),
  ]),
 U(r"Nội lực", [
   r"<b>Nội lực</b> là lực sinh ra ở bên trong Trái Đất; nguồn năng lượng chủ yếu từ sự phân huỷ các chất phóng xạ, sự dịch chuyển vật chất theo trọng lực, năng lượng từ phản ứng hoá học trong lòng đất.",
   r"<b>Vận động theo phương thẳng đứng</b>: nâng lên và hạ xuống của vỏ Trái Đất, xảy ra chậm, trên diện tích lớn; gây hiện tượng <b>biển tiến, biển thoái</b> (ví dụ: bờ biển Hà Lan đang bị hạ thấp, bán đảo Xcan-đi-na-vi đang được nâng lên).",
   r"<b>Vận động theo phương nằm ngang</b>: làm vỏ Trái Đất bị nén ép hoặc tách dãn. <b>Uốn nếp</b> xảy ra ở vùng đá có độ dẻo cao, tạo nếp uốn, dãy núi uốn nếp. <b>Đứt gãy</b> ở vùng đá cứng, tạo <b>địa hào</b> (khối đất sụt xuống, ví dụ thung lũng sông Hồng) và <b>địa luỹ</b> (khối đất trồi lên, ví dụ dãy Con Voi).",
   r"Nội lực có xu hướng làm <b>tăng tính gồ ghề</b> của bề mặt Trái Đất; kèm theo động đất, núi lửa.",
  ], S(420, 150, P([(15, 50), (115, 50), (115, 100), (205, 100), (205, 50), (305, 50), (305, 20), (405, 20)], "s", False),
     L(115, 40, 115, 130, "s d"), L(205, 40, 205, 130, "s d"), L(305, 10, 305, 130, "s d"),
     L(15, 130, 405, 130, "s thin"), Ar(130, 108, 130, 124, "s"), Ar(190, 108, 190, 124, "s"),
     T(160, 92, "Địa hào", "t b"), T(160, 146, "khối sụt xuống", "t sm"), T(355, 14, "", "t sm"), T(355, 42, "Địa luỹ", "t b"), T(355, 146, "khối trồi lên", "t sm"), Ar(355, 74, 355, 56, "s"),
     T(60, 74, "đường đứt gãy", "t sm a"), cap="Đứt gãy tạo địa hào và địa luỹ"),
  [(r"Phân biệt các vận động nội lực", r"Diễn ra chậm, trên diện rộng, làm đất nâng lên – hạ xuống ⇒ phương thẳng đứng. Làm đá uốn cong ⇒ uốn nếp; làm đá gãy, dịch chuyển ⇒ đứt gãy.",
    [(r"Hiện tượng nào do vận động thẳng đứng, uốn nếp, đứt gãy: (1) Bờ biển Hà Lan bị hạ thấp, phải đắp đê; (2) Thung lũng sông Hồng; (3) Các dãy núi uốn cong như An-pơ?", [
      r"(1) Vỏ Trái Đất hạ xuống chậm trên diện rộng ⇒ vận động theo phương thẳng đứng.",
      r"(2) Khối đất sụt xuống giữa hai đứt gãy ⇒ đứt gãy (địa hào).",
      r"(3) Các lớp đá dẻo bị nén ép uốn cong ⇒ uốn nếp.",
      r"Vậy (1) vận động thẳng đứng, (2) đứt gãy, (3) uốn nếp."])]),
  ]),
 U(r"Ngoại lực", [
   r"<b>Ngoại lực</b> là lực sinh ra ở bên ngoài, trên bề mặt Trái Đất; nguồn năng lượng chủ yếu là <b>bức xạ Mặt Trời</b>; tác nhân: nhiệt độ, gió, nước chảy, sóng biển, băng hà, sinh vật, con người.",
   r"<b>Phong hoá</b>: phá huỷ, làm biến đổi đá. <b>Lí học</b>: đá vỡ vụn do thay đổi nhiệt độ, nước đóng băng (mạnh ở hoang mạc, vùng lạnh). <b>Hoá học</b>: biến đổi thành phần hoá học do nước, khí hoà tan (mạnh ở miền nhiệt đới ẩm; ví dụ địa hình các-xtơ ở vùng đá vôi). <b>Sinh học</b>: do sinh vật (rễ cây, vi khuẩn).",
   r"<b>Bóc mòn</b>: chuyển dời sản phẩm phong hoá khỏi vị trí ban đầu: <b>xâm thực</b> (nước chảy tạo khe rãnh, thung lũng), <b>thổi mòn</b> (gió, tạo nấm đá), <b>mài mòn</b> (sóng biển tạo hàm ếch, vách biển). <b>Vận chuyển</b>: di chuyển vật liệu đi xa. <b>Bồi tụ</b>: tích tụ vật liệu, tạo đồng bằng châu thổ, cồn cát, bãi biển.",
   r"Ngoại lực có xu hướng <b>san bằng</b> địa hình; nội lực và ngoại lực luôn tác động đồng thời, đối nghịch nhau.",
  ], S(420, 110, boxes([("Phong hoá", "phá huỷ đá"), ("Bóc mòn", "dời vật liệu"), ("Vận chuyển", "đưa đi xa"), ("Bồi tụ", "tích tụ")], y=20, w=88, gap=12, W=420), T(210, 98, "Ngoại lực: năng lượng Mặt Trời → san bằng địa hình", "t sm a"), cap="Các quá trình ngoại lực nối tiếp nhau"),
  [(r"Xác định quá trình ngoại lực tạo địa hình", r"Tìm tác nhân (nhiệt, nước chảy, gió, sóng, băng) và hành động (phá huỷ tại chỗ / mang đi / tích tụ) để gọi đúng tên quá trình.",
    [(r"Các địa hình sau do quá trình ngoại lực nào tạo nên: (1) hang động ở vịnh Hạ Long; (2) nấm đá ở hoang mạc; (3) hàm ếch sóng vỗ ở chân vách biển; (4) đồng bằng châu thổ sông Hồng?", [
      r"(1) Nước hoà tan đá vôi ⇒ phong hoá hoá học (các-xtơ).",
      r"(2) Gió mang cát bào mòn chân đá ⇒ bóc mòn (thổi mòn).",
      r"(3) Sóng biển đập vào chân vách ⇒ bóc mòn (mài mòn).",
      r"(4) Phù sa sông lắng đọng ở vùng cửa sông ⇒ bồi tụ.",
      r"Vậy: (1) phong hoá hoá học, (2) thổi mòn, (3) mài mòn, (4) bồi tụ."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 4. Khí quyển", [
  r"Khí quyển gồm các tầng; các khối khí và frông; nhiệt độ không khí thay đổi theo vĩ độ, lục địa – đại dương, địa hình.",
  r"Các đai khí áp và gió chính trên Trái Đất; gió mùa, gió địa phương.",
  r"Các nhân tố ảnh hưởng đến mưa và sự phân bố mưa; các đới, kiểu khí hậu; biểu đồ nhiệt độ – lượng mưa.",
 ], [
 U(r"Khí quyển. Sự phân bố nhiệt độ không khí trên Trái Đất", [
   r"<b>Khí quyển</b> là lớp không khí bao quanh Trái Đất. Thành phần: khí ni-tơ khoảng 78%, ô-xi khoảng 21%, còn lại (khoảng 1%) là a-gon, các-bô-níc, hơi nước…",
   r"Các tầng: <b>đối lưu</b> (đến khoảng 8 km ở cực, 16 – 18 km ở Xích đạo; tập trung khoảng 80% khối lượng không khí và hầu hết hơi nước; sinh ra mây, mưa; nhiệt độ giảm trung bình $0{,}6^\circ C$ khi lên cao 100 m), <b>bình lưu</b> (đến khoảng 50 km, có lớp ô-dôn tập trung ở độ cao 22 – 25 km hấp thụ tia tử ngoại), <b>tầng giữa</b>, <b>tầng nhiệt</b> (tầng ion), <b>tầng ngoài</b>.",
   r"<b>Khối khí</b>: mỗi bán cầu có khối khí cực (A), ôn đới (P), chí tuyến (T), xích đạo (E); mỗi khối chia kiểu hải dương (m) và lục địa (c) – riêng xích đạo chỉ có kiểu hải dương (Em). <b>Frông</b> là mặt ngăn cách hai khối khí khác biệt: frông địa cực (FA), frông ôn đới (FP); ở xích đạo có dải hội tụ nhiệt đới.",
   r"Nguồn nhiệt chủ yếu cung cấp cho không khí tầng đối lưu là <b>nhiệt của bề mặt Trái Đất</b> được Mặt Trời đốt nóng (không phải trực tiếp từ bức xạ). Nhiệt độ phân bố: <b>theo vĩ độ</b> – nhiệt độ trung bình năm giảm, biên độ nhiệt năm tăng từ vĩ độ thấp lên vĩ độ cao; <b>theo lục địa – đại dương</b> – lục địa có biên độ nhiệt lớn hơn; <b>theo địa hình</b> – lên cao nhiệt độ giảm, sườn đón nắng nóng hơn sườn khuất nắng.",
   r"Số liệu bán cầu Bắc (theo SGK cũ): nhiệt độ trung bình năm ở $0^\circ$ là $24{,}5^\circ C$, ở $20^\circ$ là $25{,}0^\circ C$, ở $40^\circ$ là $14{,}0^\circ C$, ở $70^\circ$ là $-10{,}4^\circ C$; biên độ nhiệt năm tương ứng $1{,}8$; $7{,}4$; $17{,}7$; $32{,}2^\circ C$. Lưu ý: nhiệt độ trung bình năm ở vùng chí tuyến có thể cao hơn ở Xích đạo vì ít mây, mưa.",
  ], S(420, 212, R(40, 172, 150, 30, "s f1"), T(115, 191, "Đối lưu", "t b"), R(40, 128, 150, 44, "s f2"), T(115, 154, "Bình lưu", "t b"),
     R(40, 94, 150, 34, "s"), T(115, 115, "Tầng giữa", "t b"), R(40, 52, 150, 42, "s f2"), T(115, 77, "Tầng nhiệt (ion)", "t b"), R(40, 12, 150, 40, "s"), T(115, 36, "Tầng ngoài", "t b"),
     T(198, 176, "8 – 18 km", "t sm", "start"), T(198, 132, "~50 km", "t sm", "start"), T(198, 98, "~80 km", "t sm", "start"), T(198, 56, "~800 km", "t sm", "start"),
     T(272, 191, "mây, mưa, gió", "t sm a", "start"), T(272, 154, "lớp ô-dôn 22 – 25 km", "t sm a", "start"), T(272, 115, "rất lạnh, loãng", "t sm", "start"), T(272, 77, "chứa nhiều ion", "t sm", "start"),
     cap="Các tầng khí quyển (không theo tỉ lệ)"),
  [(r"Tính nhiệt độ thay đổi theo độ cao", r"Trong tầng đối lưu, lên cao 100 m nhiệt độ giảm trung bình $0{,}6^\circ C$: $t_{cao} = t_{thấp} - 0{,}6 \times \dfrac{\Delta h}{100}$.",
    [(r"Chân núi ở độ cao 200 m có nhiệt độ $26^\circ C$. Tính nhiệt độ ở đỉnh núi cao 2 200 m.", [
      r"Chênh lệch độ cao: $2\,200 - 200 = 2\,000$ m.",
      r"Nhiệt độ giảm: $0{,}6 \times \dfrac{2\,000}{100} = 12^\circ C$.",
      r"Nhiệt độ ở đỉnh: $26 - 12 = 14^\circ C$.",
      r"Vậy nhiệt độ ở đỉnh núi khoảng $14^\circ C$."])]),
   (r"Nhận xét sự phân bố nhiệt độ theo vĩ độ", r"Nhận xét xu hướng chung (tăng/giảm) kèm số liệu dẫn chứng, chỉ ra ngoại lệ; giải thích bằng góc nhập xạ và thời gian chiếu sáng.",
    [(r"Dựa vào số liệu bán cầu Bắc ở phần lí thuyết, nhận xét và giải thích sự thay đổi nhiệt độ trung bình năm và biên độ nhiệt năm theo vĩ độ.", [
      r"Nhiệt độ trung bình năm nhìn chung giảm từ vĩ độ thấp lên cao ($24{,}5^\circ C$ ở $0^\circ$ còn $-10{,}4^\circ C$ ở $70^\circ$), riêng vùng $20^\circ$ cao hơn Xích đạo do ít mây, mưa.",
      r"Biên độ nhiệt năm tăng mạnh từ $1{,}8^\circ C$ lên $32{,}2^\circ C$.",
      r"Nguyên nhân: càng lên vĩ độ cao, góc nhập xạ càng nhỏ, lượng nhiệt nhận được ít; chênh lệch góc nhập xạ và độ dài ngày giữa mùa hạ – mùa đông càng lớn.",
      r"Vậy nhiệt độ trung bình năm giảm còn biên độ nhiệt năm tăng dần từ Xích đạo về cực."])]),
  ]),
 U(r"Khí áp và gió", [
   r"<b>Khí áp</b> là sức nén của không khí xuống bề mặt Trái Đất. Khí áp thay đổi theo độ cao (càng lên cao càng giảm), theo nhiệt độ (nhiệt độ tăng → không khí nở ra → khí áp giảm), theo độ ẩm (không khí nhiều hơi nước → khí áp giảm).",
   r"Các đai khí áp xen kẽ, đối xứng qua <b>áp thấp xích đạo</b>: áp cao cận chí tuyến (khoảng $30^\circ$), áp thấp ôn đới (khoảng $60^\circ$), áp cao cực. Thực tế các đai bị chia cắt thành từng khu khí áp riêng do sự phân bố xen kẽ lục địa – đại dương.",
   r"Gió chính: <b>gió Mậu dịch (Tín phong)</b> thổi từ áp cao cận chí tuyến về áp thấp xích đạo (hướng đông bắc ở bán cầu Bắc, đông nam ở bán cầu Nam), khá đều quanh năm, tương đối khô. <b>Gió Tây ôn đới</b> thổi từ áp cao cận chí tuyến về áp thấp ôn đới (hướng tây là chủ yếu), thường mang mưa. <b>Gió Đông cực</b> thổi từ áp cao cực về áp thấp ôn đới.",
   r"<b>Gió mùa</b>: gió thổi theo mùa, hướng hai mùa ngược nhau, do chênh lệch nhiệt và khí áp giữa lục địa và đại dương (điển hình ở Nam Á, Đông Nam Á). <b>Gió địa phương</b>: <b>gió biển – gió đất</b> (ngày gió từ biển vào, đêm gió từ đất ra) và <b>gió fơn</b> (gió khô nóng ở sườn khuất gió: sườn đón gió không khí ẩm lên cao giảm khoảng $0{,}6^\circ C$/100 m và gây mưa; sang sườn bên kia không khí khô xuống thấp tăng khoảng $1^\circ C$/100 m). Ví dụ: gió phơn Tây Nam (gió Lào) ở Bắc Trung Bộ.",
  ], S(420, 248, *[L(70, y, 230, y, "s thin") + T(40, y + 4, lat, "t sm") + R(240, y - 10, 160, 20, "s f1" if "thấp" in nm else "s f2", 5) + T(320, y + 4, nm, "t sm") for y, lat, nm in [(20, "90°B", "Áp cao cực"), (56, "60°B", "Áp thấp ôn đới"), (92, "30°B", "Áp cao chí tuyến"), (128, "0°", "Áp thấp xích đạo"), (164, "30°N", "Áp cao chí tuyến"), (200, "60°N", "Áp thấp ôn đới"), (236, "90°N", "Áp cao cực")]],
     T(130, 42, "Gió Đông cực", "t sm"), Ar(205, 28, 205, 50), T(130, 78, "Gió Tây ôn đới", "t sm"), Ar(205, 85, 205, 63), T(130, 114, "Tín phong", "t sm a"), Ar(205, 99, 205, 121),
     T(130, 150, "Tín phong", "t sm a"), Ar(205, 157, 205, 135), T(130, 186, "Gió Tây ôn đới", "t sm"), Ar(205, 171, 205, 193), T(130, 222, "Gió Đông cực", "t sm"), Ar(205, 229, 205, 207),
     cap="Các đai khí áp và gió chính (mũi tên: hướng gió theo kinh tuyến)"),
  [(r"Tính nhiệt độ trong hiệu ứng gió fơn", r"Sườn đón gió (ẩm): giảm $0{,}6^\circ C$/100 m khi lên. Sườn khuất gió (khô): tăng $1^\circ C$/100 m khi xuống. Tính lần lượt từ chân sườn đón gió → đỉnh → chân sườn khuất gió.",
    [(r"Khối khí ẩm ở chân sườn đón gió (0 m) có nhiệt độ $25^\circ C$, vượt qua núi cao 2 000 m rồi xuống chân sườn bên kia (0 m). Tính nhiệt độ ở đỉnh và ở chân sườn khuất gió.", [
      r"Lên sườn đón gió: giảm $0{,}6 \times \dfrac{2\,000}{100} = 12^\circ C$ ⇒ đỉnh núi: $25 - 12 = 13^\circ C$.",
      r"Xuống sườn khuất gió (khô): tăng $1 \times \dfrac{2\,000}{100} = 20^\circ C$ ⇒ chân núi: $13 + 20 = 33^\circ C$.",
      r"Vậy ở đỉnh núi khoảng $13^\circ C$, ở chân sườn khuất gió khoảng $33^\circ C$ – khô và nóng hơn hẳn sườn đón gió (gió fơn)."])]),
   (r"Xác định hướng và tính chất gió chính", r"Xác định nơi xuất phát (áp cao) và nơi đến (áp thấp), áp dụng lệch hướng (bắc lệch phải, nam lệch trái).",
    [(r"Vì sao gió Tây ôn đới thường mang mưa còn gió Mậu dịch tương đối khô?", [
      r"Gió Tây ôn đới thổi từ áp cao cận chí tuyến lên vùng áp thấp ôn đới, phần lớn đi qua đại dương nên chứa nhiều hơi ẩm; ở áp thấp không khí bốc lên gây mưa.",
      r"Gió Mậu dịch thổi từ vùng áp cao cận chí tuyến (không khí đi xuống, khô) về xích đạo, nhiệt độ tăng dần nên khó ngưng tụ.",
      r"Vậy gió Tây ôn đới ẩm, hay gây mưa; gió Mậu dịch khô, ít gây mưa (trừ khi gặp địa hình chắn)."])]),
  ]),
 U(r"Mưa", [
   r"Mưa hình thành khi không khí bốc lên cao, lạnh đi, hơi nước ngưng tụ thành hạt nước đủ lớn và rơi xuống.",
   r"Nhân tố ảnh hưởng đến lượng mưa: <b>khí áp</b> (áp thấp hút gió, đẩy khí lên cao ⇒ mưa nhiều; áp cao ⇒ mưa ít), <b>frông</b> (dọc frông và dải hội tụ mưa nhiều), <b>gió</b> (gió từ biển, gió Tây ôn đới, gió mùa mang mưa; gió Mậu dịch ít mưa), <b>dòng biển</b> (ven bờ có dòng biển nóng mưa nhiều; dòng biển lạnh mưa ít, hình thành hoang mạc như A-ta-ca-ma, Na-mip), <b>địa hình</b> (sườn đón gió mưa nhiều, sườn khuất gió mưa ít; mưa tăng theo độ cao đến một giới hạn).",
   r"Phân bố mưa theo vĩ độ: <b>nhiều nhất ở xích đạo</b>; <b>tương đối ít ở hai chí tuyến</b>; <b>nhiều ở hai vùng ôn đới</b>; <b>ít nhất ở hai cực</b>.",
   r"Phân bố mưa theo lục địa – đại dương: ở cùng vĩ độ, càng vào sâu trong lục địa mưa càng ít; ở vùng chí tuyến, bờ đông lục địa mưa nhiều (gió từ biển, dòng biển nóng) còn bờ tây mưa ít.",
  ], S(420, 180, L(40, 150, 400, 150, "s"), L(40, 150, 40, 20, "s"), T(46, 18, "lượng mưa", "t sm", "start"),
     *[L(40 + i * 60, 150, 40 + i * 60, 155, "s thin") + T(40 + i * 60, 170, lab, "t sm") for i, lab in enumerate(["90°B", "60°B", "30°B", "0°", "30°N", "60°N", "90°N"])],
     P([(40, 142), (70, 120), (100, 80), (130, 110), (160, 115), (190, 60), (220, 30), (250, 60), (280, 112), (310, 108), (340, 78), (370, 118), (400, 143)], "s a", False),
     T(220, 24, "nhiều nhất", "t sm a"), T(145, 128, "ít", "t sm"), T(295, 126, "ít", "t sm"), T(100, 72, "nhiều", "t sm"), T(340, 70, "nhiều", "t sm"),
     cap="Phân bố lượng mưa theo vĩ độ (sơ đồ khái quát)"),
  [(r"Giải thích sự phân bố mưa theo vĩ độ", r"Gắn mỗi khu vực với đai khí áp và gió: áp thấp + gió ẩm ⇒ mưa nhiều; áp cao ⇒ mưa ít; thêm yếu tố nhiệt độ (bốc hơi) và đại dương.",
    [(r"Vì sao vùng xích đạo mưa nhiều nhất, vùng chí tuyến mưa ít?", [
      r"Xích đạo: khí áp thấp, nhiệt độ cao, diện tích đại dương và rừng lớn ⇒ bốc hơi mạnh, không khí bốc lên ngưng tụ gây mưa.",
      r"Chí tuyến: áp cao, không khí đi xuống khó ngưng tụ; diện tích lục địa lớn, nhiều hoang mạc.",
      r"Vậy xích đạo mưa nhiều nhất còn vùng chí tuyến mưa tương đối ít."])]),
  ]),
 U(r"Thực hành: Các đới, kiểu khí hậu. Biểu đồ nhiệt độ – lượng mưa", [
   r"Mỗi bán cầu có <b>7 đới khí hậu</b>: cực, cận cực, ôn đới, cận nhiệt, nhiệt đới, cận xích đạo, xích đạo. Trong một đới có thể có nhiều <b>kiểu khí hậu</b> do vị trí gần hay xa biển, địa hình (ví dụ đới ôn đới: kiểu ôn đới hải dương, ôn đới lục địa; đới cận nhiệt: cận nhiệt gió mùa, cận nhiệt địa trung hải, cận nhiệt lục địa).",
   r"Đọc <b>biểu đồ nhiệt độ – lượng mưa</b>: nhiệt độ (đường, trục phải) – tìm tháng cao nhất, thấp nhất, biên độ nhiệt năm $=$ $t_{max} - t_{min}$, nhiệt độ trung bình năm $=$ tổng 12 tháng : 12; lượng mưa (cột, trục trái) – tổng lượng mưa năm, các tháng mưa nhiều (tháng mưa $\ge 100$ mm thường coi là mùa mưa).",
   r"Nhận dạng nhanh: nóng quanh năm, mưa nhiều quanh năm ⇒ xích đạo; nóng, có mùa mưa – mùa khô ⇒ nhiệt đới gió mùa; mùa hạ khô nóng, mùa đông mưa ⇒ địa trung hải; mùa đông lạnh dưới $0^\circ C$, mưa ít ⇒ ôn đới lục địa; mưa đều, biên độ nhiệt nhỏ ⇒ ôn đới hải dương.",
   r"Số liệu trung bình nhiều năm (làm tròn) của Hà Nội: nhiệt độ tháng 1 khoảng $16^\circ C$, tháng 6 – 7 khoảng $29^\circ C$; lượng mưa năm khoảng 1 700 mm, mùa mưa tháng 5 – 10 ⇒ kiểu khí hậu <b>nhiệt đới gió mùa</b> có mùa đông lạnh.",
  ], S(420, 212, climchart([16, 17, 20, 24, 27, 29, 29, 28, 27, 25, 21, 18], [19, 26, 44, 90, 189, 240, 288, 318, 265, 131, 43, 23]), T(212, 208, "tháng", "t sm"), cap="Biểu đồ nhiệt độ (đường) và lượng mưa (cột) của Hà Nội – trung bình nhiều năm, làm tròn"),
  [(r"Phân tích biểu đồ nhiệt độ – lượng mưa", r"Tính nhiệt độ trung bình năm, biên độ nhiệt năm, tổng lượng mưa, xác định mùa mưa; đối chiếu đặc điểm để kết luận kiểu khí hậu.",
    [(r"Nhiệt độ ($^\circ C$) 12 tháng của Hà Nội: 16, 17, 20, 24, 27, 29, 29, 28, 27, 25, 21, 18; lượng mưa (mm): 19, 26, 44, 90, 189, 240, 288, 318, 265, 131, 43, 23. Phân tích và xác định kiểu khí hậu.", [
      r"Nhiệt độ trung bình năm: $\dfrac{281}{12} \approx 23{,}4^\circ C$; biên độ nhiệt năm: $29 - 16 = 13^\circ C$; có 3 tháng dưới $20^\circ C$ (12, 1, 2).",
      r"Tổng lượng mưa: $1\,676$ mm; các tháng 5 – 10 đều trên 100 mm ⇒ mùa mưa tháng 5 – 10, mưa nhiều nhất tháng 8 (318 mm).",
      r"Nóng, mưa nhiều theo mùa, có mùa đông lạnh ⇒ nhiệt đới gió mùa.",
      r"Vậy Hà Nội có khí hậu nhiệt đới gió mùa, mùa hạ nóng mưa nhiều, mùa đông lạnh ít mưa."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 5. Thuỷ quyển", [
  r"Thuỷ quyển là lớp nước trên Trái Đất: nước biển, đại dương, nước trên lục địa và hơi nước trong khí quyển.",
  r"Chế độ nước sông chịu ảnh hưởng của nhiều nhân tố; hồ, băng hà, nước ngầm có vai trò quan trọng.",
  r"Nhiệt độ, độ muối của nước biển; sóng, thuỷ triều, dòng biển; vai trò của biển và đại dương.",
 ], [
 U(r"Thuỷ quyển, nước trên lục địa", [
   r"<b>Thuỷ quyển</b> là lớp nước trên Trái Đất, gồm nước trong biển, đại dương; nước trên lục địa (sông, hồ, băng, nước ngầm) và hơi nước trong khí quyển. Khoảng <b>97,5% là nước mặn</b>, chỉ khoảng <b>2,5% là nước ngọt</b>; trong nước ngọt, băng và tuyết chiếm khoảng 68,7%, nước ngầm khoảng 30,1%, nước mặt và các dạng khác chỉ khoảng 1,2%.",
   r"<b>Chế độ nước sông</b> (sự thay đổi lưu lượng trong năm) phụ thuộc: <b>nguồn cung cấp nước</b> – miền khí hậu nóng nước sông do mưa nên lũ vào mùa mưa; miền ôn đới lạnh, núi cao nước do băng tuyết tan nên lũ vào mùa xuân, đầu hạ; vùng đá vôi, đá thấm nước có nước ngầm điều hoà; <b>địa hình</b> (miền núi dốc, nước chảy nhanh, lũ lên nhanh); <b>thực vật</b> (rừng điều hoà dòng chảy, giảm lũ); <b>hồ, đầm</b> (điều hoà nước sông).",
   r"<b>Hồ</b> phân theo nguồn gốc: hồ kiến tạo (Bai-can, sâu nhất thế giới), hồ băng hà (Ngũ Hồ ở Bắc Mỹ), hồ móng ngựa (khúc uốn sông cũ), hồ miệng núi lửa (Tơ Nưng – Gia Lai), hồ nhân tạo (hồ thuỷ điện Hoà Bình). <b>Băng hà</b> tập trung ở Nam Cực, Grin-len và núi cao. <b>Nước ngầm</b> tồn tại trong các tầng đất đá thấm nước, là nguồn nước sinh hoạt quan trọng.",
   r"Giải pháp bảo vệ nước ngọt: sử dụng tiết kiệm, tránh khai thác nước ngầm quá mức (gây sụt lún, nhiễm mặn), xử lí nước thải, bảo vệ rừng đầu nguồn.",
  ], S(420, 150, T(30, 34, "Nước trên Trái Đất", "t b", "start"), R(30, 42, 351, 24, "s f2"), R(381, 42, 9, 24, "s a"), T(205, 59, "Nước mặn 97,5%", "t sm"), T(390, 82, "ngọt 2,5%", "t sm a", "end"),
     T(30, 106, "Nước ngọt", "t b", "start"), R(30, 114, 248, 24, "s f1"), R(278, 114, 108, 24, "s"), R(386, 114, 4, 24, "s a"), T(154, 131, "Băng, tuyết 68,7%", "t sm"), T(332, 131, "Nước ngầm 30,1%", "t sm"), T(390, 106, "nước mặt… 1,2%", "t sm", "end"),
     cap="Cơ cấu nước trên Trái Đất (số liệu thường dùng, làm tròn)"),
  [(r"Giải thích chế độ nước sông", r"Xác định nguồn cung cấp nước chính (mưa, băng tuyết, nước ngầm) và thời gian mùa mưa/tuyết tan ⇒ mùa lũ; xét thêm địa hình, rừng, hồ.",
    [(r"Vì sao sông Hồng có lũ vào mùa hạ, còn các sông ở Xi-bia (Nga) có lũ lớn vào cuối xuân – đầu hạ?", [
      r"Sông Hồng ở miền nhiệt đới gió mùa, nguồn nước chính là nước mưa; mưa tập trung vào mùa hạ (tháng 5 – 10) ⇒ lũ vào mùa hạ.",
      r"Sông ở Xi-bia thuộc miền ôn đới lạnh, mùa đông nước đóng băng; cuối xuân – đầu hạ băng tuyết tan nhanh (thượng nguồn ở phía nam tan trước, hạ lưu phía bắc còn băng chặn) ⇒ lũ lớn.",
      r"Vậy mùa lũ do nguồn cung cấp nước quyết định: sông Hồng lũ theo mùa mưa, sông Xi-bia lũ theo mùa tuyết tan."])]),
  ]),
 U(r"Nước biển và đại dương", [
   r"<b>Nhiệt độ</b> nước biển trung bình bề mặt khoảng $17^\circ C$; giảm từ xích đạo về hai cực và giảm theo độ sâu. <b>Độ muối</b> trung bình khoảng <b>35‰</b> (35 g muối trong 1 lít nước); cao nhất ở vùng chí tuyến (ít mưa, bốc hơi mạnh), thấp hơn ở xích đạo (mưa nhiều) và vùng cực (băng tan); biển Đỏ độ muối rất cao (khoảng 41‰).",
   r"<b>Sóng biển</b>: dao động của nước biển theo chiều thẳng đứng, chủ yếu do gió; <b>sóng thần</b> do động đất, núi lửa dưới đáy biển, cao tới hàng chục mét, rất nguy hiểm.",
   r"<b>Thuỷ triều</b>: dao động mực nước biển do sức hút của Mặt Trăng và Mặt Trời. Khi Mặt Trời, Mặt Trăng, Trái Đất <b>thẳng hàng</b> (ngày trăng tròn, không trăng) ⇒ <b>triều cường</b>; khi ba thiên thể ở vị trí <b>vuông góc</b> (trăng thượng huyền, hạ huyền) ⇒ <b>triều kém</b>.",
   r"<b>Dòng biển</b>: dòng nóng thường xuất phát từ vùng gần xích đạo chảy lên vĩ độ cao; dòng lạnh từ vĩ độ cao chảy về xích đạo; dòng biển ở hai bán cầu đối xứng qua xích đạo; ở vùng gió mùa đổi chiều theo mùa. <b>Vai trò của biển</b>: điều hoà khí hậu, cung cấp hải sản, khoáng sản (dầu khí), muối, giao thông vận tải, du lịch.",
  ], S(420, 140, C(40, 60, 16, "s f1"), T(40, 96, "Mặt Trời", "t sm"), L(56, 60, 155, 60, "s d"), C(110, 60, 11, "s f2"), T(110, 90, "Trái Đất", "t sm"), C(150, 60, 5, "s a"), T(150, 46, "Mặt Trăng", "t sm"), T(105, 116, "Triều cường", "t b"), T(105, 132, "trăng tròn / không trăng", "t sm"),
     L(212, 10, 212, 130, "s d"),
     C(250, 60, 16, "s f1"), T(250, 96, "Mặt Trời", "t sm"), L(266, 60, 325, 60, "s d"), L(325, 30, 325, 60, "s d"), C(325, 60, 11, "s f2"), T(325, 90, "Trái Đất", "t sm"), C(325, 26, 5, "s a"), T(335, 30, "Mặt Trăng", "t sm", "start"), T(315, 116, "Triều kém", "t b"), T(315, 132, "trăng thượng / hạ huyền", "t sm"),
     cap="Vị trí Mặt Trời, Mặt Trăng, Trái Đất khi triều cường và triều kém"),
  [(r"Tính độ muối nước biển", r"Độ muối (‰) $=$ số gam muối có trong 1 000 g (khoảng 1 lít) nước biển.",
    [(r"Cô cạn 5 lít nước biển thu được 175 g muối. Tính độ muối và so sánh với độ muối trung bình của đại dương.", [
      r"Lượng muối trong 1 lít: $175 : 5 = 35$ g.",
      r"35 g trong khoảng 1 000 g nước ⇒ độ muối 35‰.",
      r"Vậy độ muối của mẫu nước là 35‰, bằng độ muối trung bình của đại dương thế giới."])]),
   (r"Xác định thời điểm triều cường, triều kém", r"Thẳng hàng (mùng 1 và ngày rằm âm lịch) ⇒ triều cường; vuông góc (khoảng mùng 7 – 8 và 22 – 23 âm lịch) ⇒ triều kém.",
    [(r"Ngư dân ven biển nên chú ý gì vào các ngày mùng 1 và 15 âm lịch?", [
      r"Ngày mùng 1 (không trăng) và 15 (trăng tròn), Mặt Trời – Mặt Trăng – Trái Đất thẳng hàng, lực hút cộng lại.",
      r"Dao động thuỷ triều lớn nhất: nước lên rất cao, xuống rất thấp.",
      r"Vậy đó là thời kì triều cường – cần đề phòng ngập vùng ven biển, đồng thời tận dụng để đưa thuyền ra vào, lấy nước làm muối, nuôi trồng thuỷ sản."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 6. Thổ nhưỡng quyển và sinh quyển", [
  r"Đất gồm khoáng, hữu cơ, nước, không khí; độ phì là đặc trưng của đất; đất hình thành do nhiều nhân tố.",
  r"Sinh quyển là quyển của sự sống; sự phát triển, phân bố sinh vật chịu tác động của khí hậu, đất, địa hình, sinh vật, con người.",
  r"Sự phân bố các nhóm đất và kiểu thảm thực vật chính trên Trái Đất.",
 ], [
 U(r"Đất trên Trái Đất", [
   r"<b>Đất (thổ nhưỡng)</b> là lớp vật chất tơi xốp ở bề mặt lục địa, được đặc trưng bởi <b>độ phì</b> – khả năng cung cấp nước, nhiệt, khí và chất dinh dưỡng cho thực vật. <b>Thổ nhưỡng quyển</b> là lớp phủ thổ nhưỡng trên bề mặt các lục địa.",
   r"Thành phần: <b>chất khoáng</b> (chiếm phần lớn, khoảng 45% thể tích ở đất tốt), <b>chất hữu cơ</b> (khoảng 5%, tạo mùn), <b>nước</b> và <b>không khí</b> (mỗi loại khoảng 20 – 30%). Phẫu diện đất thường có: tầng chứa mùn (hữu cơ), tầng rửa trôi, tầng tích tụ, tầng đá mẹ (vỏ phong hoá) và đá gốc.",
   r"<b>Nhân tố hình thành đất</b>: <b>đá mẹ</b> (cung cấp chất khoáng, quyết định thành phần cơ giới, khoáng vật), <b>khí hậu</b> (nhiệt, ẩm quyết định tốc độ phong hoá), <b>sinh vật</b> (cung cấp chất hữu cơ – vai trò chủ đạo), <b>địa hình</b> (độ cao, độ dốc, hướng sườn), <b>thời gian</b> (tuổi của đất), <b>con người</b> (tác động tích cực: bón phân, cải tạo; tiêu cực: phá rừng gây xói mòn, thoái hoá).",
   r"Ở vùng nhiệt đới ẩm, phong hoá hoá học mạnh, hình thành <b>đất feralit</b> đỏ vàng (giàu ô-xít sắt, nhôm) – như phần lớn đất đồi núi Việt Nam.",
  ], S(420, 170, R(40, 12, 170, 22, "s f1"), R(40, 34, 170, 30, "s"), R(40, 64, 170, 32, "s f2"), R(40, 96, 170, 36, "s"), R(40, 132, 170, 26, "s f1"),
     *[L(212, y, 240, y, "s thin") + T(246, y + 4, t, "t sm", "start") for y, t in [(23, "Tầng chứa mùn (hữu cơ)"), (49, "Tầng rửa trôi"), (80, "Tầng tích tụ"), (114, "Tầng đá mẹ (vỏ phong hoá)"), (145, "Đá gốc")]],
     *[D(60 + 22 * i, 120 + (i % 2) * 6, "dot") for i in range(7)],
     cap="Phẫu diện đất (sơ đồ)"),
  [(r"Phân tích vai trò các nhân tố hình thành đất", r"Gắn mỗi nhân tố với vai trò riêng (đá mẹ → khoáng; khí hậu → phong hoá; sinh vật → hữu cơ; địa hình → tích tụ/xói mòn; thời gian → tuổi đất), rồi áp dụng vào trường hợp cụ thể.",
    [(r"Vì sao đất ở sườn núi dốc thường mỏng, còn đất ở thung lũng, chân núi thường dày?", [
      r"Ở sườn dốc, nước chảy mạnh làm xói mòn, cuốn trôi vật liệu ⇒ tầng đất mỏng, nghèo dinh dưỡng.",
      r"Ở thung lũng, chân núi, vật liệu từ trên sườn được bồi tụ ⇒ tầng đất dày, màu mỡ hơn.",
      r"Vậy địa hình (độ dốc) ảnh hưởng gián tiếp tới độ dày và độ phì của đất thông qua quá trình xói mòn – bồi tụ."])]),
  ]),
 U(r"Sinh quyển. Thực hành: phân bố đất và sinh vật", [
   r"<b>Sinh quyển</b> là quyển của Trái Đất có toàn bộ sinh vật sinh sống. Giới hạn: phía trên tới nơi tiếp giáp lớp ô-dôn (khoảng 25 km), phía dưới tới đáy đại dương sâu nhất (hơn 11 km) và đáy lớp vỏ phong hoá ở lục địa. Sinh vật tập trung chủ yếu trong lớp dày vài chục mét ở mặt đất và lớp nước nông của đại dương.",
   r"Nhân tố ảnh hưởng: <b>khí hậu</b> (nhiệt độ, nước, độ ẩm, ánh sáng – quyết định nhất), <b>đất</b> (đặc tính lí, hoá, độ phì), <b>địa hình</b> (độ cao, hướng sườn), <b>sinh vật</b> (thức ăn, quan hệ giữa các loài), <b>con người</b> (trồng rừng, di cư giống cây; nhưng cũng phá rừng, săn bắt làm thu hẹp nơi sống, tuyệt chủng loài).",
   r"Các nhóm đất và kiểu thảm thực vật phân bố tương ứng theo các đới khí hậu: đài nguyên – đất đài nguyên (cận cực); rừng lá kim – đất pốt-dôn (ôn đới lạnh); rừng lá rộng, rừng hỗn hợp – đất nâu, xám (ôn đới hải dương); thảo nguyên – đất đen (ôn đới lục địa); hoang mạc – đất xám hoang mạc; xa-van – đất đỏ, nâu đỏ; rừng nhiệt đới, xích đạo – đất đỏ vàng (feralit).",
   r"Thực hành: đọc lược đồ, đối chiếu cùng vĩ độ để thấy sự phân bố theo vĩ độ; so sánh bờ đông – bờ tây lục địa, sâu trong nội địa để thấy ảnh hưởng của độ ẩm.",
  ], S(420, 170, table(15, 10, [["Khí hậu", "Thảm thực vật", "Nhóm đất"], ["Cận cực", "Đài nguyên", "Đài nguyên"], ["Ôn đới lạnh", "Rừng lá kim", "Pốt-dôn"], ["Ôn đới lục địa", "Thảo nguyên", "Đất đen"], ["Nhiệt đới, xích đạo", "Rừng nhiệt đới ẩm", "Đỏ vàng (feralit)"]], [134, 128, 128], rh=30), cap="Một số kiểu thảm thực vật và nhóm đất tương ứng"),
  [(r"Xác định kiểu thảm thực vật – nhóm đất theo khí hậu", r"Xác định đới, kiểu khí hậu của khu vực (nhiệt, ẩm) rồi đối chiếu cặp thảm thực vật – đất tương ứng; giải thích bằng nhân tố khí hậu và sinh vật.",
    [(r"Vì sao ở vùng ôn đới lục địa (nửa khô hạn) phát triển thảo nguyên và đất đen, rất thuận lợi trồng lúa mì?", [
      r"Khí hậu ôn đới lục địa nửa khô hạn: lượng mưa ít, không đủ cho rừng ⇒ thực vật chủ yếu là cỏ (thảo nguyên).",
      r"Cỏ chết hằng năm để lại lượng hữu cơ lớn; mùa đông lạnh, khô làm phân giải chậm ⇒ tích luỹ nhiều mùn ⇒ đất đen giàu dinh dưỡng.",
      r"Vậy thảo nguyên – đất đen là cặp tương ứng của khí hậu ôn đới lục địa, tạo nên các vựa lúa mì lớn (U-crai-na, Nga, Hoa Kì, Ca-na-đa)."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 7. Một số quy luật của vỏ địa lí", [
  r"Vỏ địa lí là lớp vỏ của Trái Đất, nơi các quyển xâm nhập và tác động lẫn nhau.",
  r"Quy luật thống nhất và hoàn chỉnh: thay đổi một thành phần sẽ kéo theo thay đổi các thành phần khác.",
  r"Quy luật địa đới (theo vĩ độ) và phi địa đới (đai cao, địa ô).",
 ], [
 U(r"Vỏ địa lí. Quy luật thống nhất và hoàn chỉnh", [
   r"<b>Vỏ địa lí (vỏ cảnh quan)</b> là lớp vỏ của Trái Đất, ở đó các lớp vỏ bộ phận (khí quyển, thạch quyển, thuỷ quyển, thổ nhưỡng quyển, sinh quyển) <b>xâm nhập và tác động lẫn nhau</b>. Chiều dày khoảng 30 – 35 km (từ giới hạn dưới lớp ô-dôn đến đáy vực thẳm đại dương; ở lục địa xuống tới đáy lớp vỏ phong hoá).",
   r"Phân biệt: vỏ Trái Đất chỉ là lớp vỏ cứng (dày 5 – 70 km), còn vỏ địa lí bao gồm cả khí quyển tầng thấp, thuỷ quyển, sinh vật…",
   r"<b>Quy luật thống nhất và hoàn chỉnh</b>: mọi thành phần của vỏ địa lí luôn tác động lẫn nhau, phụ thuộc lẫn nhau; nếu một thành phần thay đổi sẽ dẫn đến sự thay đổi của các thành phần còn lại và của toàn bộ lãnh thổ. Nguyên nhân: các thành phần cùng chịu tác động của nội lực, ngoại lực và luôn trao đổi vật chất, năng lượng.",
   r"Ý nghĩa thực tiễn: phải <b>nghiên cứu kĩ, toàn diện</b> điều kiện tự nhiên trước khi khai thác, sử dụng; dự báo trước những thay đổi dây chuyền khi con người tác động vào một thành phần.",
  ], S(420, 192, *[L(*a, *b, "s thin") for i, a in enumerate([(210, 30), (281, 82), (254, 166), (166, 166), (139, 82)]) for b in [(210, 30), (281, 82), (254, 166), (166, 166), (139, 82)][i + 1:]],
     *[R(x - 40, y - 13, 80, 26, "s f1", 8) + T(x, y + 5, t, "t b") for (x, y), t in zip([(210, 30), (281, 82), (254, 166), (166, 166), (139, 82)], ["Địa hình", "Khí hậu", "Nước", "Đất", "Sinh vật"])],
     cap="Các thành phần tự nhiên tác động qua lại lẫn nhau"),
  [(r"Phân tích chuỗi thay đổi theo quy luật thống nhất và hoàn chỉnh", r"Bắt đầu từ thành phần bị tác động, lần lượt suy ra ảnh hưởng tới từng thành phần khác (khí hậu, đất, nước, sinh vật, địa hình) và hậu quả cho con người.",
    [(r"Phân tích hậu quả khi rừng đầu nguồn bị chặt phá.", [
      r"Mất lớp phủ thực vật ⇒ đất không được che chắn, mưa xói mòn mạnh, đất bạc màu (thổ nhưỡng thay đổi).",
      r"Nước mưa chảy tràn nhanh ⇒ lũ lụt mùa mưa, cạn kiệt mùa khô; sông bị bồi lắng (thuỷ văn thay đổi).",
      r"Vi khí hậu khô, nóng hơn; động vật mất nơi sống, đa dạng sinh học giảm; sườn núi dễ sạt lở (địa hình thay đổi).",
      r"Vậy phá một thành phần (rừng) kéo theo thay đổi dây chuyền của cả đất, nước, khí hậu, sinh vật, địa hình – thể hiện quy luật thống nhất và hoàn chỉnh."])]),
  ]),
 U(r"Quy luật địa đới và quy luật phi địa đới", [
   r"<b>Quy luật địa đới</b>: sự thay đổi có quy luật của các thành phần địa lí và cảnh quan theo <b>vĩ độ</b> (từ xích đạo về cực). Nguyên nhân: Trái Đất hình cầu và bức xạ Mặt Trời ⇒ góc nhập xạ, lượng nhiệt nhận được giảm dần từ xích đạo về hai cực.",
   r"Biểu hiện: <b>các vòng đai nhiệt</b> (một vòng đai nóng, hai ôn hoà, hai lạnh, hai băng giá vĩnh cửu); <b>các đai khí áp và đới gió</b>; <b>các đới khí hậu</b> (7 đới mỗi bán cầu); <b>các nhóm đất và kiểu thảm thực vật</b>.",
   r"<b>Quy luật phi địa đới</b>: sự thay đổi không phụ thuộc vào vĩ độ. Nguyên nhân: nguồn năng lượng bên trong Trái Đất (nội lực) tạo ra sự phân chia lục địa – đại dương và địa hình núi cao. Biểu hiện: <b>quy luật đai cao</b> – thay đổi các thành phần và cảnh quan theo độ cao (do nhiệt giảm, độ ẩm thay đổi khi lên cao); <b>quy luật địa ô</b> – thay đổi theo kinh độ (từ đông sang tây) do càng vào sâu lục địa càng khô, và do núi chạy theo hướng kinh tuyến.",
   r"Hai quy luật tác động <b>đồng thời, đan xen</b>; tuỳ nơi, quy luật này chiếm ưu thế hơn quy luật kia.",
  ], S(420, 228, P([(210, 12), (400, 210), (20, 210)], "s f2"),
     *[L(210 - (y - 12) * 190 / 198, y, 210 + (y - 12) * 190 / 198, y, "s thin") for y in (50, 90, 130, 170)],
     T(210, 194, "Rừng nhiệt đới", "t sm b"), T(210, 154, "Rừng cận nhiệt", "t sm"), T(210, 114, "Rừng lá kim", "t sm"), T(210, 74, "Đồng cỏ núi", "t sm"),
     L(224, 32, 250, 32, "s thin"), T(254, 36, "Băng tuyết", "t sm", "start"), Ar(390, 200, 390, 60, "s"), T(384, 56, "lên cao", "t sm a", "end"), T(400, 74, "nhiệt giảm", "t sm a", "end"),
     cap="Quy luật đai cao: thảm thực vật thay đổi theo độ cao (sơ đồ)"),
  [(r"Phân biệt biểu hiện của quy luật địa đới và phi địa đới", r"Thay đổi theo vĩ độ (bắc – nam) ⇒ địa đới. Thay đổi theo độ cao ⇒ đai cao; theo kinh độ (từ ven biển vào nội địa) ⇒ địa ô – cả hai đều là phi địa đới.",
    [(r"Các hiện tượng sau thể hiện quy luật nào: (1) từ xích đạo về cực lần lượt có rừng nhiệt đới, thảo nguyên, rừng lá kim, đài nguyên; (2) trên núi An-đét, từ chân lên đỉnh thực vật thay đổi từ rừng nhiệt đới đến băng tuyết; (3) ở Hoa Kì, ven bờ đông là rừng, vào sâu nội địa là thảo nguyên rồi bán hoang mạc?", [
      r"(1) Thay đổi theo vĩ độ ⇒ quy luật địa đới.",
      r"(2) Thay đổi theo độ cao ⇒ quy luật đai cao (phi địa đới).",
      r"(3) Thay đổi theo kinh độ do khoảng cách tới biển ⇒ quy luật địa ô (phi địa đới).",
      r"Vậy (1) địa đới; (2) đai cao; (3) địa ô."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 8. Địa lí dân cư", [
  r"Quy mô dân số thế giới đạt 8 tỉ người (11/2022); gia tăng dân số gồm gia tăng tự nhiên và gia tăng cơ học.",
  r"Cơ cấu sinh học (tuổi, giới) và cơ cấu xã hội (lao động, trình độ văn hoá) của dân số.",
  r"Phân bố dân cư không đều; đô thị hoá diễn ra mạnh, tỉ lệ dân thành thị thế giới vượt 50%.",
 ], [
 U(r"Quy mô dân số, gia tăng dân số", [
   r"Dân số thế giới đạt <b>8 tỉ người vào ngày 15/11/2022</b> (theo Liên hợp quốc). Các mốc: 1 tỉ (khoảng 1804), 2 tỉ (1927), 3 tỉ (1960), 4 tỉ (1974), 5 tỉ (1987), 6 tỉ (1999), 7 tỉ (2011) – thời gian tăng thêm 1 tỉ người rút ngắn rất nhanh trong thế kỉ XX. Năm 2023 Ấn Độ vượt Trung Quốc, trở thành nước đông dân nhất thế giới. Dân số Việt Nam đạt 100 triệu người năm 2023.",
   r"<b>Gia tăng tự nhiên</b>: $T_g = S - T$ với $S$ là tỉ suất sinh thô, $T$ là tỉ suất tử thô (đơn vị ‰); đổi ra %: chia cho 10. Gia tăng tự nhiên là động lực chính của gia tăng dân số thế giới. <b>Gia tăng cơ học</b> $=$ tỉ suất nhập cư $-$ tỉ suất xuất cư; trên phạm vi toàn thế giới bằng 0, nhưng có ý nghĩa với từng vùng, quốc gia.",
   r"<b>Gia tăng dân số</b> $=$ gia tăng tự nhiên $+$ gia tăng cơ học. Nhân tố ảnh hưởng tới sinh: trình độ phát triển kinh tế – xã hội, phong tục tập quán, tâm lí xã hội, chính sách dân số; tới tử: mức sống, y tế, thiên tai, chiến tranh, dịch bệnh.",
   r"Nếu tỉ lệ gia tăng $r$ (% /năm) không đổi thì dân số năm sau $=$ dân số năm trước $\times (1 + r)$; thời gian dân số tăng gấp đôi xấp xỉ $\dfrac{70}{r}$ năm. Dân số tăng nhanh gây sức ép lên kinh tế, xã hội, môi trường; dân số giảm, già hoá gây thiếu lao động.",
  ], S(420, 190, bars(30, 160, 370, 130, [1, 2, 3, 4, 5, 6, 7, 8], ["1804", "1927", "1960", "1974", "1987", "1999", "2011", "2022"], vmax=8, gap=12), T(215, 186, "Năm dân số thế giới đạt mỗi mốc (tỉ người)", "t sm"), cap="Các mốc dân số thế giới (Liên hợp quốc)"),
  [(r"Tính tỉ lệ gia tăng dân số", r"$T_g$ (%) $= \dfrac{S - T}{10}$ khi $S, T$ tính bằng ‰. Gia tăng dân số $=$ gia tăng tự nhiên $+$ gia tăng cơ học.",
    [(r"Một quốc gia (số liệu giả định) có tỉ suất sinh thô 18‰, tỉ suất tử thô 6‰, tỉ suất nhập cư 2‰, xuất cư 5‰. Tính tỉ lệ gia tăng tự nhiên, gia tăng cơ học và gia tăng dân số.", [
      r"Gia tăng tự nhiên: $18 - 6 = 12$‰ $= 1{,}2$%.",
      r"Gia tăng cơ học: $2 - 5 = -3$‰ $= -0{,}3$%.",
      r"Gia tăng dân số: $1{,}2 + (-0{,}3) = 0{,}9$%.",
      r"Vậy tỉ lệ gia tăng tự nhiên 1,2%, gia tăng cơ học −0,3%, gia tăng dân số 0,9%."])]),
   (r"Tính dân số các năm khi biết tỉ lệ gia tăng", r"Dân số năm sau $=$ dân số năm trước $\times (1 + r)$; sau $n$ năm: $D_n = D_0 (1 + r)^n$.",
    [(r"Một tỉnh có 2 000 000 người vào năm 2023, tỉ lệ gia tăng dân số 1%/năm không đổi. Tính dân số năm 2025.", [
      r"Năm 2024: $2\,000\,000 \times 1{,}01 = 2\,020\,000$ người.",
      r"Năm 2025: $2\,020\,000 \times 1{,}01 = 2\,040\,200$ người.",
      r"Vậy dân số tỉnh năm 2025 khoảng 2 040 200 người."])]),
  ]),
 U(r"Cơ cấu dân số", [
   r"<b>Cơ cấu theo giới</b>: tương quan giữa nam và nữ. <b>Tỉ số giới tính</b> $=$ $\dfrac{\text{số nam}}{\text{số nữ}} \times 100$ (số nam trên 100 nữ). Cơ cấu giới ảnh hưởng tới phân bố sản xuất, tổ chức đời sống, hoạch định chiến lược phát triển.",
   r"<b>Cơ cấu theo tuổi</b>: chia 3 nhóm: dưới tuổi lao động (0 – 14), trong tuổi lao động (15 – 64), trên tuổi lao động (65 trở lên). <b>Dân số trẻ</b>: nhóm 0 – 14 trên 35%, nhóm 65+ dưới 7%; <b>dân số già</b>: nhóm 0 – 14 dưới 25%, nhóm 65+ trên 10%. <b>Tháp dân số</b> có 3 kiểu: <b>mở rộng</b> (đáy rộng, đỉnh nhọn – dân số tăng nhanh), <b>ổn định</b>, <b>thu hẹp</b> (đáy hẹp – dân số già, tăng chậm).",
   r"<b>Cơ cấu dân số vàng</b>: khi tỉ số phụ thuộc chung nhỏ hơn 50% (cứ 2 người trong tuổi lao động trở lên mới có 1 người phụ thuộc) – cơ hội để tăng trưởng kinh tế; Việt Nam bước vào thời kì này từ khoảng năm 2007.",
   r"<b>Cơ cấu xã hội</b>: <b>cơ cấu theo lao động</b> – nguồn lao động gồm dân số hoạt động kinh tế và không hoạt động kinh tế; lao động phân theo khu vực kinh tế (I: nông – lâm – thuỷ sản; II: công nghiệp – xây dựng; III: dịch vụ). <b>Cơ cấu theo trình độ văn hoá</b>: tỉ lệ người biết chữ (từ 15 tuổi), số năm đi học trung bình.",
  ], S(420, 214, pyr(75, 0, "Mở rộng", "dân số trẻ"), pyr(210, 1, "Ổn định", "sinh, tử thấp"), pyr(345, 2, "Thu hẹp", "dân số già"), cap="Ba kiểu tháp dân số cơ bản"),
  [(r"Tính tỉ số giới tính, tỉ lệ các nhóm tuổi", r"Tỉ số giới tính $= \dfrac{\text{nam}}{\text{nữ}} \times 100$. Tỉ lệ nhóm tuổi $=$ số người nhóm đó : tổng số dân $\times 100$%. So với ngưỡng để kết luận dân số trẻ/già.",
    [(r"Một quốc gia (số liệu giả định) có 50 triệu dân, trong đó nam 24,5 triệu; nhóm 0 – 14 tuổi 10 triệu, nhóm 65+ 6 triệu. Tính tỉ số giới tính, tỉ lệ các nhóm tuổi và nhận xét.", [
      r"Nữ: $50 - 24{,}5 = 25{,}5$ triệu ⇒ tỉ số giới tính $= \dfrac{24{,}5}{25{,}5} \times 100 \approx 96$ nam/100 nữ.",
      r"Nhóm 0 – 14: $\dfrac{10}{50} \times 100 = 20$%; nhóm 65+: $\dfrac{6}{50} \times 100 = 12$%; nhóm 15 – 64: $100 - 20 - 12 = 68$%.",
      r"0 – 14 dưới 25% và 65+ trên 10% ⇒ dân số già.",
      r"Vậy tỉ số giới tính khoảng 96 nam/100 nữ; quốc gia có cơ cấu dân số già."])]),
  ]),
 U(r"Phân bố dân cư và đô thị hoá trên thế giới", [
   r"<b>Phân bố dân cư</b> là sự sắp xếp dân số một cách tự phát hoặc tự giác trên lãnh thổ. Tiêu chí: <b>mật độ dân số</b> $=$ $\dfrac{\text{số dân}}{\text{diện tích}}$ (người/km²). Ví dụ Việt Nam năm 2023: khoảng 100,3 triệu người trên 331 345 km² ⇒ khoảng 303 người/km².",
   r"Dân cư thế giới phân bố <b>không đều</b>: đông ở Đông Á, Nam Á, Đông Nam Á, Tây Âu; thưa ở hoang mạc, vùng cực, rừng rậm xích đạo. Nhân tố: <b>tự nhiên</b> (khí hậu, nước, địa hình, đất) và <b>kinh tế – xã hội</b> (trình độ phát triển lực lượng sản xuất, tính chất nền kinh tế, lịch sử khai thác lãnh thổ, chuyển cư) – nhân tố kinh tế – xã hội có ý nghĩa quyết định.",
   r"<b>Đô thị hoá</b> là quá trình tăng quy mô dân số, số lượng đô thị và sự phổ biến lối sống đô thị. Đặc điểm: tỉ lệ dân thành thị tăng (thế giới khoảng 30% năm 1950, 55% năm 2018, dự báo 68% năm 2050 – Liên hợp quốc); dân cư tập trung vào các thành phố lớn, siêu đô thị (từ 10 triệu dân trở lên); lối sống thành thị phổ biến rộng rãi.",
   r"Ảnh hưởng: <b>tích cực</b> – thúc đẩy tăng trưởng kinh tế, chuyển dịch cơ cấu kinh tế và lao động, thay đổi phân bố dân cư; <b>tiêu cực</b> khi đô thị hoá tự phát, không gắn với công nghiệp hoá (nhiều nước đang phát triển) – thiếu việc làm, nhà ở, ùn tắc giao thông, ô nhiễm môi trường. Tỉ lệ dân thành thị Việt Nam năm 2023 khoảng 38,1%.",
  ], S(400, 180, bars(40, 140, 320, 110, [30, 43, 55, 68], ["1950", "1990", "2018", "2050 (dự báo)"], vmax=70, gap=30), T(200, 174, "Tỉ lệ dân thành thị thế giới (%) – Liên hợp quốc", "t sm"), cap="Tỉ lệ dân thành thị thế giới tăng nhanh"),
  [(r"Tính mật độ dân số, tỉ lệ dân thành thị", r"Mật độ $=$ số dân : diện tích (người/km²). Tỉ lệ dân thành thị $=$ số dân thành thị : tổng số dân $\times 100$%.",
    [(r"Một tỉnh (số liệu giả định) có diện tích 5 000 km², số dân 1 750 000 người, trong đó 420 000 người sống ở thành thị. Tính mật độ dân số và tỉ lệ dân thành thị; so sánh với cả nước năm 2023 (303 người/km²; 38,1%).", [
      r"Mật độ dân số: $1\,750\,000 : 5\,000 = 350$ người/km².",
      r"Tỉ lệ dân thành thị: $\dfrac{420\,000}{1\,750\,000} \times 100 = 24$%.",
      r"So sánh: mật độ cao hơn trung bình cả nước, tỉ lệ dân thành thị thấp hơn cả nước (24% so với 38,1%).",
      r"Vậy mật độ dân số tỉnh là 350 người/km², tỉ lệ dân thành thị 24% – tỉnh đông dân nhưng đô thị hoá còn thấp."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 9. Các nguồn lực, một số tiêu chí đánh giá sự phát triển kinh tế", [
  r"Nguồn lực phát triển kinh tế: vị trí địa lí, tự nhiên, kinh tế – xã hội; trong nước và ngoài nước.",
  r"Cơ cấu kinh tế theo ngành, theo thành phần, theo lãnh thổ.",
  r"Tổng sản phẩm trong nước (GDP), tổng thu nhập quốc gia (GNI), GDP và GNI bình quân đầu người.",
 ], [
 U(r"Các nguồn lực phát triển kinh tế", [
   r"<b>Nguồn lực</b> là tổng thể vị trí địa lí, các nguồn tài nguyên thiên nhiên, hệ thống tài sản quốc gia, nguồn nhân lực, đường lối chính sách, vốn và thị trường… ở trong nước và ngoài nước có thể được khai thác để phát triển kinh tế.",
   r"Phân loại theo <b>nguồn gốc</b>: <b>vị trí địa lí</b> (tự nhiên, kinh tế, chính trị, giao thông – tạo thuận lợi hay khó khăn trong giao lưu, hội nhập); <b>tự nhiên</b> (đất, khí hậu, nước, biển, sinh vật, khoáng sản – là cơ sở tự nhiên của sản xuất); <b>kinh tế – xã hội</b> (dân số và nguồn lao động, vốn, thị trường, khoa học – kĩ thuật và công nghệ, chính sách – có vai trò <b>quyết định</b>).",
   r"Phân loại theo <b>phạm vi lãnh thổ</b>: <b>nguồn lực trong nước (nội lực)</b> – có vai trò quyết định; <b>nguồn lực ngoài nước (ngoại lực)</b> – vốn đầu tư, khoa học công nghệ, kinh nghiệm quản lí, thị trường – có vai trò quan trọng, bổ sung.",
   r"Ví dụ: Nhật Bản nghèo tài nguyên khoáng sản nhưng phát triển nhờ nguồn lao động có trình độ, khoa học – công nghệ, chính sách phù hợp ⇒ nguồn lực kinh tế – xã hội giữ vai trò quyết định.",
  ], S(420, 130, tree("Nguồn lực", [("Vị trí địa lí", "giao lưu, hội nhập"), ("Tự nhiên", "đất, nước, khoáng sản"), ("Kinh tế – xã hội", "lao động, vốn, KHCN")], w=132, W=420, rw=120), cap="Phân loại nguồn lực theo nguồn gốc"),
  [(r"Phân loại và đánh giá vai trò nguồn lực", r"Xếp từng yếu tố vào nhóm vị trí địa lí / tự nhiên / kinh tế – xã hội và trong nước / ngoài nước; nhấn mạnh vai trò quyết định của nguồn lực kinh tế – xã hội, nội lực.",
    [(r"Xếp các yếu tố sau vào nhóm nguồn lực: (1) vốn đầu tư trực tiếp nước ngoài (FDI); (2) mỏ dầu khí ở thềm lục địa; (3) Việt Nam nằm trên tuyến hàng hải quốc tế; (4) nguồn lao động dồi dào, trẻ.", [
      r"(1) Vốn từ nước ngoài ⇒ nguồn lực kinh tế – xã hội, ngoài nước.",
      r"(2) Khoáng sản ⇒ nguồn lực tự nhiên, trong nước.",
      r"(3) Vị trí trên tuyến giao thông quốc tế ⇒ nguồn lực vị trí địa lí.",
      r"(4) Dân cư, lao động ⇒ nguồn lực kinh tế – xã hội, trong nước.",
      r"Vậy (1) KT – XH ngoài nước; (2) tự nhiên; (3) vị trí địa lí; (4) KT – XH trong nước."])]),
  ]),
 U(r"Cơ cấu nền kinh tế, tổng sản phẩm trong nước và tổng thu nhập quốc gia", [
   r"<b>Cơ cấu kinh tế</b> là tổng thể các ngành, lĩnh vực, bộ phận kinh tế có quan hệ hữu cơ, tương đối ổn định. Gồm: <b>cơ cấu ngành</b> (nông – lâm – thuỷ sản; công nghiệp – xây dựng; dịch vụ) – bộ phận quan trọng nhất; <b>cơ cấu thành phần kinh tế</b> (nhà nước, ngoài nhà nước, có vốn đầu tư nước ngoài); <b>cơ cấu lãnh thổ</b> (vùng, khu kinh tế…).",
   r"Xu hướng chuyển dịch cơ cấu ngành: giảm tỉ trọng nông – lâm – thuỷ sản, tăng công nghiệp – xây dựng và dịch vụ. Nước phát triển: dịch vụ thường chiếm trên 70% GDP. Việt Nam năm 2023 (Tổng cục Thống kê): nông – lâm – thuỷ sản 11,96%, công nghiệp – xây dựng 37,12%, dịch vụ 42,54%, thuế sản phẩm trừ trợ cấp sản phẩm 8,38%.",
   r"<b>GDP</b> (tổng sản phẩm trong nước): tổng giá trị sản phẩm và dịch vụ cuối cùng được tạo ra <b>trong phạm vi lãnh thổ</b> một nước trong một thời kì (thường 1 năm). <b>GNI</b> (tổng thu nhập quốc gia): tổng thu nhập do <b>công dân một nước</b> tạo ra: $GNI = GDP +$ thu nhập từ nước ngoài $-$ thu nhập trả cho nước ngoài.",
   r"<b>GDP/người</b>, <b>GNI/người</b> $=$ GDP (GNI) : số dân – phản ánh mức sống, trình độ phát triển. Việt Nam năm 2023: GDP khoảng 430 tỉ USD, GDP bình quân đầu người khoảng 4 284 USD. Nước nhận nhiều đầu tư nước ngoài thường có GNI nhỏ hơn GDP; nước đầu tư nhiều ra nước ngoài thường có GNI lớn hơn GDP.",
  ], S(420, 180, bars(30, 140, 360, 110, [11.96, 37.12, 42.54, 8.38], ["Nông–lâm–thuỷ sản", "CN – xây dựng", "Dịch vụ", "Thuế SP"], vmax=45, gap=24), T(210, 174, "Cơ cấu GDP Việt Nam năm 2023 (%) – Tổng cục Thống kê", "t sm"), cap="Cơ cấu GDP theo ngành của Việt Nam năm 2023"),
  [(r"Tính GDP/người, GNI và cơ cấu kinh tế", r"GDP/người $=$ GDP : số dân. GNI $=$ GDP $+$ thu nhập nhận từ nước ngoài $-$ thu nhập chuyển ra nước ngoài. Tỉ trọng ngành $=$ giá trị ngành : tổng $\times 100$%.",
    [(r"Năm 2023 Việt Nam có GDP khoảng 430 tỉ USD, dân số khoảng 100,3 triệu người. Tính GDP bình quân đầu người.", [
      r"Đổi đơn vị: 430 tỉ USD $= 430\,000$ triệu USD.",
      r"GDP/người $= 430\,000 : 100{,}3 \approx 4\,287$ USD.",
      r"Vậy GDP bình quân đầu người khoảng 4 300 USD (Tổng cục Thống kê công bố 4 284 USD do dùng số liệu chính xác hơn)."]),
     (r"Một quốc gia (số liệu giả định) có GDP 300 tỉ USD, thu nhập công dân nhận từ nước ngoài 10 tỉ USD, thu nhập phải trả cho nhà đầu tư nước ngoài 25 tỉ USD. Tính GNI và nhận xét.", [
      r"$GNI = 300 + 10 - 25 = 285$ tỉ USD.",
      r"GNI nhỏ hơn GDP vì phần thu nhập chuyển ra nước ngoài lớn hơn phần nhận về.",
      r"Vậy GNI là 285 tỉ USD; đây là đặc điểm thường gặp ở nước thu hút nhiều vốn đầu tư nước ngoài."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 10. Địa lí nông nghiệp, lâm nghiệp, thuỷ sản", [
  r"Nông nghiệp có vai trò cung cấp lương thực, thực phẩm, nguyên liệu; đất là tư liệu sản xuất chủ yếu, đối tượng là cây trồng, vật nuôi.",
  r"Địa lí các ngành trồng trọt, chăn nuôi, lâm nghiệp, thuỷ sản trên thế giới.",
  r"Các hình thức tổ chức lãnh thổ nông nghiệp; nông nghiệp hiện đại và định hướng phát triển.",
 ], [
 U(r"Vai trò, đặc điểm, các nhân tố ảnh hưởng đến nông nghiệp, lâm nghiệp, thuỷ sản", [
   r"<b>Vai trò</b>: cung cấp lương thực, thực phẩm cho con người; nguyên liệu cho công nghiệp chế biến; mặt hàng xuất khẩu thu ngoại tệ; giải quyết việc làm, ổn định xã hội; rừng còn bảo vệ môi trường, điều hoà khí hậu, nguồn nước.",
   r"<b>Đặc điểm nông nghiệp</b>: <b>đất trồng là tư liệu sản xuất chủ yếu</b>, không thể thay thế; <b>đối tượng</b> là cây trồng, vật nuôi (cơ thể sống, phát triển theo quy luật sinh học); có <b>tính mùa vụ</b>; <b>phụ thuộc nhiều vào điều kiện tự nhiên</b>; ngày càng gắn với công nghiệp chế biến, dịch vụ và trở thành sản xuất hàng hoá. Lâm nghiệp: chu kì sinh trưởng dài, phân bố ở miền núi. Thuỷ sản: phụ thuộc nguồn nước, khí hậu.",
   r"<b>Nhân tố ảnh hưởng</b>: <b>vị trí địa lí</b>; <b>tự nhiên</b> – đất (quy mô, cơ cấu, năng suất cây trồng), khí hậu (cơ cấu mùa vụ, khả năng xen canh, tăng vụ), nước, sinh vật; <b>kinh tế – xã hội</b> – dân cư và lao động, sở hữu ruộng đất, tiến bộ khoa học – kĩ thuật (giống, cơ giới hoá, công nghệ sinh học), thị trường tiêu thụ (điều tiết sản xuất, chuyên môn hoá), vốn, chính sách.",
   r"Lưu ý: nhân tố tự nhiên quyết định khả năng sản xuất; nhân tố kinh tế – xã hội quyết định hiệu quả và hướng chuyên môn hoá.",
  ], S(420, 140, R(15, 15, 185, 112, "s f1", 10), T(107, 38, "Tự nhiên", "t b"), T(107, 62, "đất, khí hậu", "t sm"), T(107, 82, "nguồn nước, sinh vật", "t sm"), T(107, 108, "⇒ khả năng sản xuất", "t sm a"),
     R(220, 15, 185, 112, "s f2", 10), T(312, 38, "Kinh tế – xã hội", "t b"), T(312, 62, "lao động, thị trường", "t sm"), T(312, 82, "KHKT, vốn, chính sách", "t sm"), T(312, 108, "⇒ hiệu quả, hướng SX", "t sm a"),
     cap="Hai nhóm nhân tố chính ảnh hưởng đến nông nghiệp"),
  [(r"Giải thích đặc điểm nông nghiệp", r"Nêu đặc điểm → biểu hiện → hệ quả/giải pháp trong sản xuất.",
    [(r"Vì sao sản xuất nông nghiệp có tính mùa vụ? Cần làm gì để khắc phục?", [
      r"Đối tượng là cây trồng, vật nuôi sinh trưởng theo quy luật sinh học, phụ thuộc nhiệt, ẩm, ánh sáng thay đổi theo mùa.",
      r"Thời gian lao động và thời gian sản xuất không trùng nhau ⇒ có lúc căng thẳng, có lúc nhàn rỗi.",
      r"Khắc phục: xây dựng cơ cấu cây trồng, vật nuôi hợp lí, đa dạng hoá sản xuất, phát triển ngành nghề dịch vụ ở nông thôn, phát triển công nghiệp chế biến, bảo quản.",
      r"Vậy tính mùa vụ bắt nguồn từ đặc điểm sinh học của đối tượng sản xuất và cần được khắc phục bằng đa dạng hoá, chế biến, dịch vụ."])]),
  ]),
 U(r"Địa lí một số ngành nông nghiệp, lâm nghiệp, thuỷ sản", [
   r"<b>Cây lương thực</b>: <b>lúa gạo</b> ưa khí hậu nóng ẩm, đất phù sa, cần nhiều lao động – tập trung ở châu Á gió mùa (Trung Quốc, Ấn Độ, Băng-la-đét, In-đô-nê-xi-a, Việt Nam); <b>lúa mì</b> ưa khí hậu ấm, khô, đầu kì sinh trưởng cần nhiệt độ thấp, đất màu mỡ – trồng nhiều ở miền ôn đới và cận nhiệt (Trung Quốc, Ấn Độ, Nga, Hoa Kì); <b>ngô</b> ưa khí hậu nóng, đất ẩm, nhiều mùn, dễ thích nghi – nhiều ở Hoa Kì, Trung Quốc, Bra-xin. <b>Cây công nghiệp</b>: mía, củ cải đường, cà phê, chè, cao su, bông, đậu tương…",
   r"<b>Chăn nuôi</b>: bò (thịt, sữa) – Bra-xin, Ấn Độ, Hoa Kì, Trung Quốc; lợn – Trung Quốc chiếm gần một nửa đàn lợn thế giới; cừu, dê – vùng khô hạn; gia cầm – phổ biến khắp nơi. Xu hướng: chăn nuôi công nghiệp, trang trại; cơ sở thức ăn quyết định sự phát triển và phân bố.",
   r"<b>Lâm nghiệp</b> gồm trồng rừng, khai thác, chế biến gỗ và lâm sản. Rừng thế giới khoảng 4,06 tỉ ha, chiếm khoảng 31% diện tích đất liền (FAO, 2020); diện tích rừng đang giảm, nhất là rừng nhiệt đới. <b>Thuỷ sản</b>: khai thác và nuôi trồng; nuôi trồng tăng nhanh, đã vượt khai thác về sản lượng; các nước dẫn đầu: Trung Quốc, In-đô-nê-xi-a, Ấn Độ, Việt Nam.",
   r"Chỉ tiêu: <b>năng suất</b> $=$ $\dfrac{\text{sản lượng}}{\text{diện tích}}$ (tạ/ha hoặc tấn/ha); <b>bình quân lương thực đầu người</b> $=$ $\dfrac{\text{sản lượng lương thực}}{\text{số dân}}$ (kg/người).",
  ], S(420, 150, table(15, 12, [["Cây", "Điều kiện sinh thái", "Nước trồng nhiều"], ["Lúa gạo", "nóng ẩm, đất phù sa", "Trung Quốc, Ấn Độ"], ["Lúa mì", "ôn đới, cận nhiệt", "Trung Quốc, Ấn Độ, Nga"], ["Ngô", "nóng, dễ thích nghi", "Hoa Kì, Trung Quốc, Bra-xin"]], [70, 140, 180], rh=30), cap="Ba cây lương thực chính của thế giới"),
  [(r"Tính năng suất và bình quân lương thực theo đầu người", r"Đổi cùng đơn vị (1 tấn $=$ 10 tạ $=$ 1 000 kg); năng suất $=$ sản lượng : diện tích; bình quân $=$ sản lượng : số dân.",
    [(r"Một vùng (số liệu giả định) gieo trồng 1,2 triệu ha lúa, sản lượng 7,2 triệu tấn, số dân 18 triệu người. Tính năng suất lúa (tạ/ha) và bình quân lúa theo đầu người (kg/người).", [
      r"Năng suất: $7{,}2 : 1{,}2 = 6$ tấn/ha $= 60$ tạ/ha.",
      r"Bình quân: $7\,200\,000\,000$ kg $: 18\,000\,000 = 400$ kg/người.",
      r"Vậy năng suất lúa đạt 60 tạ/ha và bình quân 400 kg lúa/người."])]),
  ]),
 U(r"Tổ chức lãnh thổ nông nghiệp. Phát triển nông nghiệp hiện đại", [
   r"<b>Trang trại</b>: hình thức sản xuất cơ sở, mục đích chủ yếu là sản xuất hàng hoá, quy mô đất đai, vốn tương đối lớn, có thuê lao động, áp dụng kĩ thuật tiên tiến, chuyên môn hoá. <b>Hợp tác xã nông nghiệp</b>: tổ chức kinh tế tập thể do các thành viên tự nguyện lập ra, hỗ trợ đầu vào – đầu ra (giống, vật tư, tiêu thụ, dịch vụ).",
   r"<b>Vùng nông nghiệp</b>: hình thức cao nhất, là lãnh thổ có sự tương đồng về điều kiện tự nhiên, kinh tế – xã hội, hình thành các vùng chuyên môn hoá sản xuất nông sản hàng hoá (ví dụ Đồng bằng sông Cửu Long – lúa gạo, thuỷ sản, cây ăn quả).",
   r"<b>Nông nghiệp hiện đại</b>: ứng dụng công nghệ cao (giống mới, tưới tiết kiệm, nhà kính, cảm biến, tự động hoá, nông nghiệp chính xác), sản xuất quy mô lớn, gắn với chuỗi giá trị. Định hướng: phát triển <b>nông nghiệp xanh, hữu cơ, tuần hoàn</b>, thích ứng với biến đổi khí hậu, bảo đảm an ninh lương thực, nâng cao giá trị gia tăng.",
   r"Thực hành: vẽ và nhận xét biểu đồ sản lượng lương thực, cơ cấu sản lượng cây trồng của thế giới hoặc một số nước (dùng biểu đồ cột cho quy mô, tròn hoặc miền cho cơ cấu).",
  ], S(420, 120, boxes([("Trang trại", "cơ sở sản xuất"), ("Hợp tác xã", "liên kết hộ"), ("Vùng NN", "chuyên môn hoá")], y=20, w=120, gap=20, W=420), Ar(40, 98, 380, 98, "s"), T(210, 92, "quy mô và mức độ tổ chức tăng dần", "t sm a"), cap="Các hình thức tổ chức lãnh thổ nông nghiệp"),
  [(r"Chọn dạng biểu đồ phù hợp", r"Quy mô, so sánh giá trị ⇒ cột; tốc độ tăng trưởng qua nhiều năm ⇒ đường; cơ cấu 1 – 2 năm ⇒ tròn; cơ cấu nhiều năm ⇒ miền.",
    [(r"Cho bảng sản lượng lương thực thế giới qua 5 năm (triệu tấn) và cơ cấu sản lượng lúa gạo, lúa mì, ngô của năm cuối. Nên dùng biểu đồ gì cho từng yêu cầu?", [
      r"Thể hiện sản lượng lương thực qua 5 năm (quy mô, sự thay đổi) ⇒ biểu đồ cột (hoặc đường nếu nhấn mạnh xu hướng).",
      r"Thể hiện cơ cấu 3 loại cây trong một năm ⇒ biểu đồ tròn.",
      r"Vậy dùng biểu đồ cột cho sản lượng qua các năm và biểu đồ tròn cho cơ cấu một năm."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 11. Địa lí công nghiệp", [
  r"Công nghiệp có vai trò chủ đạo trong nền kinh tế; sản xuất gồm hai giai đoạn, có tính tập trung cao độ.",
  r"Địa lí các ngành: khai thác than, dầu khí, điện lực; khai thác quặng kim loại; điện tử – tin học; hàng tiêu dùng; thực phẩm.",
  r"Tổ chức lãnh thổ công nghiệp; tác động của công nghiệp đến môi trường và định hướng phát triển.",
 ], [
 U(r"Vai trò, đặc điểm, các nhân tố ảnh hưởng đến phát triển và phân bố công nghiệp", [
   r"<b>Vai trò</b>: đóng vai trò <b>chủ đạo</b> trong nền kinh tế, cung cấp tư liệu sản xuất, xây dựng cơ sở vật chất – kĩ thuật cho mọi ngành; thúc đẩy các ngành khác phát triển; tạo sản phẩm tiêu dùng, xuất khẩu; tạo việc làm, tăng thu nhập; thúc đẩy đô thị hoá, khai thác hiệu quả tài nguyên.",
   r"<b>Đặc điểm</b>: sản xuất gồm <b>hai giai đoạn</b> (tác động vào đối tượng lao động để tạo nguyên liệu → chế biến nguyên liệu thành tư liệu sản xuất, vật phẩm tiêu dùng); có <b>tính tập trung cao độ</b> (nhiều xí nghiệp, công nhân trên diện tích nhỏ); gồm nhiều ngành phức tạp, <b>phân công tỉ mỉ, phối hợp chặt chẽ</b>; ít phụ thuộc vào tự nhiên hơn nông nghiệp; sử dụng nhiều nguyên liệu, năng lượng, ảnh hưởng tới môi trường.",
   r"<b>Nhân tố ảnh hưởng</b>: vị trí địa lí (lựa chọn địa điểm, cơ cấu ngành); tự nhiên – khoáng sản (quy mô, cơ cấu ngành khai thác), nước, khí hậu, đất; kinh tế – xã hội – dân cư và lao động, vốn, thị trường, khoa học – công nghệ, chính sách, cơ sở hạ tầng.",
   r"Ví dụ phân bố: ngành dệt may, da giày, thực phẩm thường gần nguồn lao động và thị trường; ngành khai thác gắn với mỏ; thuỷ điện gắn với sông dốc, nhiều nước.",
  ], S(420, 120, boxes([("Khai thác", "tạo nguyên liệu"), ("Chế biến", "tạo sản phẩm"), ("Sản phẩm", "TLSX, tiêu dùng")], y=20, w=118, gap=22, W=420), T(115, 96, "giai đoạn 1", "t sm a"), T(255, 96, "giai đoạn 2", "t sm a"), cap="Hai giai đoạn của sản xuất công nghiệp"),
  [(r"Giải thích sự phân bố ngành công nghiệp", r"Xác định nhân tố nổi bật của ngành: nguyên liệu (khai thác, chế biến nông sản), lao động (dệt may, lắp ráp), thị trường (thực phẩm tươi sống), năng lượng – nước (luyện kim, hoá chất), khoa học – công nghệ (điện tử – tin học).",
    [(r"Vì sao ngành dệt may, da giày phân bố rộng rãi, phát triển mạnh ở nhiều nước đang phát triển như Việt Nam, Băng-la-đét?", [
      r"Ngành cần nhiều lao động, không đòi hỏi trình độ quá cao ⇒ phù hợp nước đông dân, giá nhân công thấp.",
      r"Vốn đầu tư ít, quay vòng nhanh, quy trình đơn giản; thị trường tiêu thụ rộng lớn (trong nước và xuất khẩu).",
      r"Vậy nhân tố lao động và thị trường quyết định sự phân bố ngành dệt may, da giày ở các nước đang phát triển."])]),
  ]),
 U(r"Địa lí một số ngành công nghiệp", [
   r"<b>Khai thác than</b>: than là nhiên liệu cho nhiệt điện, luyện kim (than cốc), nguyên liệu hoá chất; Trung Quốc khai thác nhiều nhất (hơn một nửa sản lượng thế giới), sau đó là Ấn Độ, In-đô-nê-xi-a, Hoa Kì, Ô-xtrây-li-a. <b>Khai thác dầu khí</b>: dầu mỏ – \"vàng đen\", nhiên liệu và nguyên liệu hoá dầu; tập trung ở Trung Đông, Hoa Kì, Nga…",
   r"<b>Điện lực</b>: nguồn điện từ nhiệt điện (than, khí, dầu), thuỷ điện, điện hạt nhân, điện gió, điện mặt trời, địa nhiệt… Năm 2023, cơ cấu sản lượng điện thế giới khoảng: than 35,5%, khí 22,5%, thuỷ điện 14,3%, hạt nhân 9,1%, gió 7,8%, mặt trời 5,5% (Ember) – tỉ trọng năng lượng tái tạo đang tăng nhanh. Sản lượng điện bình quân đầu người là thước đo trình độ phát triển.",
   r"<b>Khai thác quặng kim loại</b> (sắt, đồng, vàng, bô-xít…) – nguyên liệu cho luyện kim, cơ khí. <b>Điện tử – tin học</b>: ngành trẻ, phát triển nhanh, cần lao động trình độ cao, ít gây ô nhiễm, ít tốn nguyên liệu – mạnh ở Hoa Kì, Nhật Bản, Hàn Quốc, Trung Quốc; Việt Nam là nơi sản xuất điện thoại, linh kiện điện tử quan trọng.",
   r"<b>Sản xuất hàng tiêu dùng</b> (dệt may, da giày, nhựa, sành sứ…) cần nhiều lao động, vốn ít, thị trường rộng. <b>Công nghiệp thực phẩm</b> (chế biến sản phẩm trồng trọt, chăn nuôi, thuỷ sản) gắn với vùng nguyên liệu và thị trường, phân bố rộng khắp.",
  ], S(420, 190, bars(30, 150, 370, 120, [35.5, 22.5, 14.3, 9.1, 7.8, 5.5], ["Than", "Khí", "Thuỷ điện", "Hạt nhân", "Gió", "Mặt trời"], vmax=40, gap=14), T(215, 184, "Cơ cấu sản lượng điện thế giới năm 2023 (%) – Ember, làm tròn", "t sm"), cap="Nguồn sản xuất điện của thế giới năm 2023"),
  [(r"Tính tỉ trọng, so sánh các nguồn điện", r"Tỉ trọng nhóm $=$ tổng tỉ trọng các nguồn trong nhóm; so sánh nguồn hoá thạch (than, khí, dầu) với nguồn sạch (tái tạo, hạt nhân).",
    [(r"Dựa vào cơ cấu sản lượng điện thế giới năm 2023 (than 35,5%, khí 22,5%, thuỷ điện 14,3%, hạt nhân 9,1%, gió 7,8%, mặt trời 5,5%), tính tỉ trọng của than + khí và của thuỷ điện + gió + mặt trời. Nhận xét.", [
      r"Than + khí: $35{,}5 + 22{,}5 = 58{,}0$%.",
      r"Thuỷ điện + gió + mặt trời: $14{,}3 + 7{,}8 + 5{,}5 = 27{,}6$%.",
      r"Nhiệt điện than, khí vẫn chiếm phần lớn (gây phát thải khí nhà kính), nhưng ba nguồn tái tạo đã chiếm hơn một phần tư.",
      r"Vậy than và khí chiếm 58%, thuỷ điện – gió – mặt trời chiếm 27,6%; thế giới cần đẩy mạnh chuyển dịch sang năng lượng sạch."])]),
  ]),
 U(r"Tổ chức lãnh thổ công nghiệp. Công nghiệp và môi trường", [
   r"<b>Điểm công nghiệp</b>: một vài xí nghiệp đơn lẻ, thường gần nguồn nguyên liệu, ít liên hệ với nhau. <b>Khu công nghiệp</b>: khu vực có ranh giới xác định, tập trung nhiều xí nghiệp, có kết cấu hạ tầng chung, hưởng chính sách ưu đãi (bao gồm khu chế xuất – chuyên sản xuất hàng xuất khẩu).",
   r"<b>Trung tâm công nghiệp</b>: gắn với đô thị vừa và lớn, gồm nhiều điểm, khu công nghiệp, có ngành chuyên môn hoá, các xí nghiệp có mối liên hệ chặt chẽ. <b>Vùng công nghiệp</b>: lãnh thổ rộng lớn, gồm nhiều trung tâm công nghiệp có các mối liên hệ sản xuất, có ngành chủ đạo.",
   r"<b>Tác động đến môi trường</b>: công nghiệp là nguồn phát thải lớn – ô nhiễm không khí (khói bụi, khí nhà kính), nước (nước thải chưa xử lí), đất (chất thải rắn, chất thải nguy hại); làm cạn kiệt tài nguyên.",
   r"<b>Định hướng phát triển</b>: công nghiệp xanh, sử dụng năng lượng tái tạo, công nghệ sạch, tiết kiệm năng lượng – nguyên liệu, kinh tế tuần hoàn (tái chế, tái sử dụng), phát triển công nghiệp công nghệ cao, gắn với cách mạng công nghiệp lần thứ tư.",
  ], S(420, 196, R(12, 10, 396, 176, "s f2", 12), T(210, 30, "Vùng công nghiệp", "t b"), R(36, 42, 348, 132, "s", 10), T(210, 62, "Trung tâm công nghiệp (gắn đô thị)", "t b"),
     R(60, 78, 170, 82, "s f1", 8), T(145, 112, "Khu công nghiệp", "t b"), T(145, 132, "ranh giới rõ, ưu đãi", "t sm"),
     C(270, 104, 8, "s a"), C(300, 132, 8, "s a"), C(330, 100, 8, "s a"), T(306, 158, "điểm công nghiệp", "t sm"),
     cap="Các hình thức tổ chức lãnh thổ công nghiệp từ nhỏ đến lớn"),
  [(r"Nhận biết hình thức tổ chức lãnh thổ công nghiệp", r"Dựa vào quy mô, ranh giới, mối liên hệ: đơn lẻ ⇒ điểm; có ranh giới, hạ tầng chung ⇒ khu; gắn đô thị, nhiều khu – điểm ⇒ trung tâm; nhiều trung tâm ⇒ vùng.",
    [(r"Xác định hình thức tổ chức lãnh thổ: (1) một nhà máy chế biến chè ở xã miền núi; (2) Khu công nghiệp Việt Nam – Singapore (Bình Dương); (3) Thành phố Hồ Chí Minh với nhiều khu công nghiệp, khu chế xuất Tân Thuận.", [
      r"(1) Xí nghiệp đơn lẻ gần vùng nguyên liệu ⇒ điểm công nghiệp.",
      r"(2) Có ranh giới, hạ tầng chung, nhiều xí nghiệp ⇒ khu công nghiệp.",
      r"(3) Đô thị lớn gồm nhiều khu, điểm công nghiệp liên hệ chặt chẽ ⇒ trung tâm công nghiệp.",
      r"Vậy (1) điểm, (2) khu, (3) trung tâm công nghiệp."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 12. Địa lí dịch vụ", [
  r"Dịch vụ gồm dịch vụ kinh doanh, dịch vụ tiêu dùng, dịch vụ công; ngày càng chiếm tỉ trọng lớn trong GDP.",
  r"Giao thông vận tải và bưu chính viễn thông: vai trò, đặc điểm, các tiêu chí đánh giá.",
  r"Thương mại, tài chính – ngân hàng, du lịch.",
 ], [
 U(r"Vai trò, đặc điểm, cơ cấu và các nhân tố ảnh hưởng đến ngành dịch vụ", [
   r"<b>Cơ cấu</b>: <b>dịch vụ kinh doanh</b> (giao thông vận tải, bưu chính viễn thông, tài chính – ngân hàng, bảo hiểm, kinh doanh bất động sản…); <b>dịch vụ tiêu dùng</b> (thương mại bán lẻ, du lịch, dịch vụ cá nhân…); <b>dịch vụ công</b> (hành chính công, giáo dục, y tế công…).",
   r"<b>Vai trò</b>: thúc đẩy sản xuất vật chất, sử dụng tốt hơn nguồn lao động, tạo việc làm; khai thác tốt tài nguyên, di sản văn hoá – lịch sử; nâng cao chất lượng cuộc sống; giúp hội nhập kinh tế quốc tế. <b>Đặc điểm</b>: sản phẩm phần lớn <b>vô hình</b>, quá trình sản xuất và tiêu dùng thường <b>diễn ra đồng thời</b>, khó cất giữ; phát triển nhanh, đa dạng.",
   r"<b>Nhân tố ảnh hưởng</b>: trình độ phát triển kinh tế và năng suất lao động (quyết định đầu tư, bổ sung lao động dịch vụ); quy mô, cơ cấu dân số (nhịp độ, cơ cấu dịch vụ); phân bố dân cư, mạng lưới quần cư (mạng lưới dịch vụ); truyền thống văn hoá, phong tục; mức sống, thu nhập (sức mua, nhu cầu); tài nguyên thiên nhiên, di sản văn hoá – lịch sử (dịch vụ du lịch); khoa học – công nghệ, vốn, chính sách.",
  ], S(420, 130, tree("Dịch vụ", [("DV kinh doanh", "vận tải, ngân hàng"), ("DV tiêu dùng", "bán lẻ, du lịch"), ("DV công", "hành chính, y tế")], w=128, W=420, rw=120), cap="Cơ cấu ngành dịch vụ"),
  [(r"Phân loại dịch vụ và giải thích nhân tố", r"Xét đối tượng phục vụ: phục vụ sản xuất – kinh doanh ⇒ DV kinh doanh; phục vụ đời sống cá nhân ⇒ DV tiêu dùng; do nhà nước cung cấp phục vụ chung ⇒ DV công.",
    [(r"Phân loại: (1) ngân hàng cho doanh nghiệp vay vốn; (2) quán ăn, siêu thị; (3) cấp căn cước công dân; (4) công ty vận tải container.", [
      r"(1) và (4) phục vụ sản xuất, kinh doanh ⇒ dịch vụ kinh doanh.",
      r"(2) phục vụ nhu cầu cá nhân ⇒ dịch vụ tiêu dùng.",
      r"(3) do cơ quan nhà nước thực hiện ⇒ dịch vụ công.",
      r"Vậy (1), (4) kinh doanh; (2) tiêu dùng; (3) công."])]),
  ]),
 U(r"Địa lí ngành giao thông vận tải và bưu chính viễn thông", [
   r"<b>Giao thông vận tải</b>: đảm bảo sự lưu thông hàng hoá, đi lại của người dân; tăng cường liên kết vùng, hội nhập quốc tế; củng cố an ninh quốc phòng. Sản phẩm là <b>sự chuyên chở người và hàng hoá</b>. Tiêu chí: <b>khối lượng vận chuyển</b> (tấn, người), <b>khối lượng luân chuyển</b> (tấn.km, người.km), <b>cự li vận chuyển trung bình</b> (km) $=$ $\dfrac{\text{khối lượng luân chuyển}}{\text{khối lượng vận chuyển}}$.",
   r"Các loại hình: <b>đường ô tô</b> – cơ động, linh hoạt, phối hợp tốt với loại hình khác, nhưng tốn nhiên liệu, ô nhiễm, ùn tắc; <b>đường sắt</b> – chở hàng nặng, đi xa, ổn định, giá rẻ nhưng kém cơ động; <b>đường biển</b> – đảm nhiệm phần lớn vận tải hàng hoá quốc tế, khối lượng luân chuyển lớn nhất, giá rẻ; <b>đường hàng không</b> – nhanh nhất, cước đắt, trọng tải nhỏ; <b>đường ống</b> – vận chuyển dầu, khí; <b>đường sông</b> – rẻ, phụ thuộc điều kiện sông.",
   r"<b>Bưu chính</b>: vận chuyển thư, bưu phẩm, chuyển tiền, phát hành báo chí. <b>Viễn thông</b>: truyền tin nhanh qua điện thoại, internet, truyền hình, vệ tinh; phát triển rất nhanh, là nền tảng của chuyển đổi số, thương mại điện tử.",
   r"Nhân tố ảnh hưởng tới GTVT: vị trí địa lí, tự nhiên (địa hình, khí hậu, sông ngòi quyết định loại hình, thiết kế công trình) và quan trọng nhất là sự phát triển, phân bố các ngành kinh tế (khách hàng của GTVT), dân cư, khoa học – công nghệ, vốn.",
  ], S(420, 196, table(10, 10, [["Loại hình", "Ưu điểm nổi bật", "Hạn chế chính"], ["Ô tô", "cơ động, linh hoạt", "ô nhiễm, ùn tắc"], ["Đường sắt", "chở nặng, giá rẻ", "kém cơ động"], ["Đường biển", "chở xa, khối lượng lớn", "chậm, cần cảng"], ["Hàng không", "nhanh nhất", "cước đắt"], ["Đường ống", "chở dầu, khí ổn định", "chỉ chở chất lỏng, khí"]], [96, 150, 154], rh=29), cap="So sánh các loại hình giao thông vận tải"),
  [(r"Tính cự li vận chuyển trung bình", r"Cự li trung bình (km) $=$ khối lượng luân chuyển (tấn.km) : khối lượng vận chuyển (tấn). Chú ý đổi đơn vị (triệu, tỉ).",
    [(r"Một năm (số liệu giả định), ngành đường biển vận chuyển 80 triệu tấn hàng, khối lượng luân chuyển 120 tỉ tấn.km; đường ô tô vận chuyển 1 500 triệu tấn, luân chuyển 90 tỉ tấn.km. Tính và so sánh cự li vận chuyển trung bình.", [
      r"Đường biển: $120\,000 : 80 = 1\,500$ km (đổi 120 tỉ $= 120\,000$ triệu).",
      r"Đường ô tô: $90\,000 : 1\,500 = 60$ km.",
      r"Đường biển chở ít tấn hơn nhưng đi rất xa (vận tải quốc tế); ô tô chở nhiều nhưng quãng ngắn.",
      r"Vậy cự li trung bình đường biển là 1 500 km, đường ô tô 60 km – gấp 25 lần."])]),
  ]),
 U(r"Địa lí ngành thương mại, tài chính – ngân hàng và du lịch", [
   r"<b>Thương mại</b>: <b>nội thương</b> (trao đổi trong nước) và <b>ngoại thương</b> (xuất khẩu, nhập khẩu). Vai trò: điều tiết sản xuất, tiêu dùng, thúc đẩy chuyên môn hoá, hội nhập. <b>Cán cân xuất nhập khẩu</b> $=$ giá trị xuất khẩu $-$ giá trị nhập khẩu (dương: <b>xuất siêu</b>; âm: <b>nhập siêu</b>); <b>tổng kim ngạch</b> $=$ xuất khẩu $+$ nhập khẩu. Việt Nam năm 2023: xuất khẩu khoảng 355,5 tỉ USD, nhập khẩu khoảng 327,5 tỉ USD, xuất siêu khoảng 28 tỉ USD (Tổng cục Thống kê).",
   r"Các tổ chức thương mại lớn: <b>WTO</b> (Tổ chức Thương mại Thế giới, thành lập 1995; Việt Nam gia nhập năm 2007), EU, ASEAN, APEC… Thương mại điện tử phát triển rất nhanh.",
   r"<b>Tài chính – ngân hàng</b>: huy động, phân phối vốn, thanh toán, bảo hiểm, chứng khoán; là \"mạch máu\" của nền kinh tế. Trung tâm tài chính lớn: Niu Oóc, Luân Đôn, Tô-ky-ô, Hồng Công, Xin-ga-po.",
   r"<b>Du lịch</b>: ngành kinh tế tổng hợp, dựa trên tài nguyên du lịch tự nhiên (bãi biển, hang động, cảnh quan) và văn hoá (di tích, lễ hội, ẩm thực). Tiêu chí: số lượt khách, doanh thu, ngày lưu trú. Việt Nam đón khoảng 18 triệu lượt khách quốc tế năm 2019, 12,6 triệu lượt năm 2023 (Tổng cục Thống kê). Phát triển du lịch bền vững: bảo tồn tài nguyên, tôn trọng văn hoá địa phương.",
  ], S(400, 180, bars(70, 140, 260, 110, [355.5, 327.5, 28.0], ["Xuất khẩu", "Nhập khẩu", "Xuất siêu"], vmax=360, gap=40), T(200, 174, "Ngoại thương Việt Nam năm 2023 (tỉ USD) – Tổng cục Thống kê", "t sm"), cap="Xuất khẩu, nhập khẩu và cán cân thương mại Việt Nam năm 2023"),
  [(r"Tính cán cân thương mại, tổng kim ngạch, tỉ trọng", r"Cán cân $=$ XK $-$ NK; tổng kim ngạch $=$ XK $+$ NK; tỉ trọng XK $=$ XK : tổng kim ngạch $\times 100$%.",
    [(r"Năm 2023 Việt Nam xuất khẩu 355,5 tỉ USD, nhập khẩu 327,5 tỉ USD. Tính tổng kim ngạch, cán cân thương mại và tỉ trọng xuất khẩu.", [
      r"Tổng kim ngạch: $355{,}5 + 327{,}5 = 683{,}0$ tỉ USD.",
      r"Cán cân: $355{,}5 - 327{,}5 = 28{,}0$ tỉ USD > 0 ⇒ xuất siêu.",
      r"Tỉ trọng xuất khẩu: $\dfrac{355{,}5}{683} \times 100 \approx 52{,}0$%.",
      r"Vậy tổng kim ngạch khoảng 683 tỉ USD, Việt Nam xuất siêu 28 tỉ USD, xuất khẩu chiếm khoảng 52% tổng kim ngạch."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 13. Phát triển bền vững và tăng trưởng xanh", [
  r"Môi trường có các chức năng: không gian sống, nguồn cung cấp tài nguyên, nơi chứa đựng chất thải.",
  r"Tài nguyên thiên nhiên được phân loại theo nhiều tiêu chí; cần sử dụng hợp lí, tiết kiệm.",
  r"Phát triển bền vững gắn ba trụ cột kinh tế – xã hội – môi trường; tăng trưởng xanh là con đường hướng tới phát triển bền vững.",
 ], [
 U(r"Môi trường và tài nguyên thiên nhiên", [
   r"<b>Môi trường</b> bao gồm các yếu tố vật chất tự nhiên và nhân tạo bao quanh con người, có ảnh hưởng tới đời sống, sản xuất và sự tồn tại, phát triển của con người và sinh vật. Gồm <b>môi trường tự nhiên</b> (đất, nước, không khí, sinh vật…), <b>môi trường xã hội</b> (quan hệ giữa người với người) và <b>môi trường nhân tạo</b> (nhà cửa, đường sá, nhà máy…).",
   r"<b>Chức năng</b>: là <b>không gian sống</b> của con người; là <b>nguồn cung cấp tài nguyên</b>; là <b>nơi chứa đựng chất thải</b> do con người tạo ra (khả năng tự làm sạch có giới hạn). Môi trường có vai trò rất quan trọng nhưng <b>không quyết định</b> sự phát triển của xã hội loài người – phương thức sản xuất mới quyết định.",
   r"<b>Tài nguyên thiên nhiên</b>: các thành phần của tự nhiên mà con người có thể sử dụng. Phân loại theo <b>nguồn gốc</b> (đất, nước, khí hậu, sinh vật, khoáng sản), theo <b>công dụng kinh tế</b> (nông nghiệp, công nghiệp, du lịch), theo <b>khả năng bị hao kiệt</b>: <b>không bị hao kiệt</b> (năng lượng Mặt Trời, gió, sóng…); <b>bị hao kiệt</b> gồm <b>không khôi phục được</b> (khoáng sản) và <b>khôi phục được</b> (đất, sinh vật, nước).",
   r"Hiện trạng: nhiều tài nguyên bị khai thác quá mức (rừng giảm, khoáng sản cạn kiệt, suy giảm đa dạng sinh học, ô nhiễm nguồn nước). Giải pháp: khai thác hợp lí, tiết kiệm, sử dụng năng lượng tái tạo, tái chế, trồng và bảo vệ rừng.",
  ], S(420, 148, tree("Tài nguyên (khả năng hao kiệt)", [("Không hao kiệt", "nắng, gió, sóng"), ("Không khôi phục", "khoáng sản"), ("Khôi phục được", "đất, sinh vật, nước")], w=128, W=420, rw=230), cap="Phân loại tài nguyên thiên nhiên theo khả năng bị hao kiệt"),
  [(r"Phân loại tài nguyên theo khả năng hao kiệt", r"Hỏi: có bị cạn khi dùng không? Không ⇒ không hao kiệt. Có: nếu tự tái tạo được trong thời gian ngắn (nhờ quá trình tự nhiên, con người hỗ trợ) ⇒ khôi phục được; nếu hình thành qua hàng triệu năm ⇒ không khôi phục được.",
    [(r"Phân loại: (1) than đá; (2) rừng ngập mặn; (3) gió; (4) đất nông nghiệp; (5) quặng bô-xít.", [
      r"(1) và (5) là khoáng sản, hình thành qua thời gian địa chất rất dài ⇒ bị hao kiệt, không khôi phục được.",
      r"(2) và (4) có thể phục hồi nếu khai thác hợp lí, trồng lại, cải tạo ⇒ bị hao kiệt nhưng khôi phục được.",
      r"(3) gió không cạn kiệt khi sử dụng ⇒ không bị hao kiệt.",
      r"Vậy không khôi phục: (1), (5); khôi phục được: (2), (4); không hao kiệt: (3)."])]),
  ]),
 U(r"Phát triển bền vững và tăng trưởng xanh", [
   r"<b>Phát triển bền vững</b> là sự phát triển <b>đáp ứng nhu cầu của thế hệ hiện tại mà không làm tổn hại đến khả năng đáp ứng nhu cầu của các thế hệ tương lai</b> (Báo cáo Brundtland, 1987). Phát triển bền vững dựa trên sự kết hợp chặt chẽ, hài hoà <b>ba trụ cột</b>: tăng trưởng kinh tế, bảo đảm tiến bộ – công bằng xã hội, bảo vệ môi trường.",
   r"Năm 2015, Liên hợp quốc thông qua <b>Chương trình nghị sự 2030</b> với <b>17 mục tiêu phát triển bền vững (SDGs)</b>: xoá nghèo, xoá đói, sức khoẻ, giáo dục chất lượng, bình đẳng giới, nước sạch, năng lượng sạch, hành động vì khí hậu…",
   r"<b>Tăng trưởng xanh</b> là tăng trưởng kinh tế dựa trên sử dụng hiệu quả tài nguyên, giảm phát thải khí nhà kính, giảm ô nhiễm, gắn với bảo vệ môi trường – là con đường để đạt phát triển bền vững. Biểu hiện: năng lượng tái tạo, nông nghiệp xanh, công nghiệp sạch, giao thông xanh (xe điện), đô thị xanh, tiêu dùng xanh, kinh tế tuần hoàn.",
   r"Việt Nam: Chiến lược quốc gia về tăng trưởng xanh giai đoạn 2021 – 2030, tầm nhìn 2050 (Quyết định 1658/QĐ-TTg năm 2021); cam kết đưa phát thải ròng về \"0\" (net zero) vào năm 2050 tại Hội nghị COP26 (năm 2021). Học sinh có thể góp phần: tiết kiệm điện, nước; phân loại rác; hạn chế đồ nhựa dùng một lần; trồng cây; đi xe đạp, phương tiện công cộng.",
  ], S(420, 212, C(170, 80, 58, "s f1"), C(250, 80, 58, "s f2"), C(210, 145, 58, "s"),
     T(140, 62, "Kinh tế", "t b"), T(280, 62, "Xã hội", "t b"), T(210, 182, "Môi trường", "t b"), T(210, 106, "Phát triển", "t sm a"), T(210, 121, "bền vững", "t sm a"),
     cap="Ba trụ cột của phát triển bền vững"),
  [(r"Đánh giá một hoạt động theo tiêu chí phát triển bền vững", r"Xét lần lượt ba trụ cột: kinh tế (lợi ích, hiệu quả), xã hội (việc làm, công bằng, sức khoẻ), môi trường (phát thải, tài nguyên); bền vững khi hài hoà cả ba.",
    [(r"Một địa phương thay nhà máy nhiệt điện than cũ bằng các trang trại điện mặt trời trên mái nhà và điện gió ven biển. Đánh giá theo phát triển bền vững.", [
      r"Kinh tế: tận dụng nguồn năng lượng tại chỗ, giảm nhập khẩu nhiên liệu, tạo ngành nghề mới.",
      r"Xã hội: tạo việc làm mới, giảm bệnh hô hấp do khói bụi; người dân có thể bán điện dư từ mái nhà.",
      r"Môi trường: giảm phát thải khí nhà kính, bụi; cần chú ý quy hoạch để không ảnh hưởng hệ sinh thái ven biển và xử lí pin, tấm pin hết hạn.",
      r"Vậy đây là hướng đi phù hợp với tăng trưởng xanh và phát triển bền vững nếu được quy hoạch, quản lí tốt."])]),
  ]),
 ]),
]
G = {"10": G10}
