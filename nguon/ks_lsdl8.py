# Sổ tay Lịch sử và Địa lí 8 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
from ks_van6 import boxes, tree
from ks_anh6 import two
SUBJ = "Lịch sử và Địa lí"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def tl(items, W=440, y=72, m=56):
    """Trục thời gian: items là list (năm, dòng 1, dòng 2); nhãn xen kẽ trên/dưới trục."""
    n = len(items); step = (W - 2 * m) / (n - 1); out = Ar(8, y, W - 8, y, "s")
    for i, it in enumerate(items):
        x = m + i * step; yr, l1 = it[0], it[1]; l2 = it[2] if len(it) > 2 else ""
        out += C(x, y, 5, "s f1")
        if i % 2 == 0:
            out += T(x, y - 12, yr, "t b") + (T(x, y - 44, l1, "t sm") + T(x, y - 30, l2, "t sm") if l2 else T(x, y - 30, l1, "t sm"))
        else:
            out += T(x, y + 24, yr, "t b") + T(x, y + 40, l1, "t sm") + (T(x, y + 54, l2, "t sm") if l2 else "")
    return out

VN = [(102.15, 22.4), (102.5, 22.75), (103.0, 22.55), (103.5, 22.75), (104.0, 22.75), (104.4, 22.75), (104.8, 23.0), (105.32, 23.39), (105.9, 22.95), (106.5, 22.9), (106.7, 22.4), (107.2, 22.0), (107.6, 21.7), (108.05, 21.5),
      (107.5, 21.2), (107.0, 20.9), (106.7, 20.6), (106.4, 20.2), (106.0, 19.8), (105.8, 19.3), (105.75, 18.8), (106.1, 18.3), (106.5, 17.7), (106.8, 17.3), (107.2, 16.8), (107.8, 16.4), (108.2, 16.1), (108.5, 15.6), (108.85, 15.0), (109.0, 14.3), (109.2, 13.6), (109.3, 12.9), (109.4, 12.65), (109.2, 12.2), (109.2, 11.8), (109.0, 11.4), (108.6, 11.1), (108.1, 10.9), (107.5, 10.6), (107.1, 10.35), (106.8, 10.2), (106.6, 9.8), (106.2, 9.5), (105.8, 9.2), (105.4, 8.9), (104.72, 8.57), (104.8, 9.2), (104.85, 9.8), (104.5, 10.4),
      (105.1, 10.9), (105.8, 10.95), (106.15, 11.3), (106.4, 11.9), (107.0, 12.0), (107.5, 12.3), (107.55, 13.0), (107.5, 13.8), (107.6, 14.6),
      (107.3, 15.3), (107.4, 15.9), (106.9, 16.4), (106.5, 16.9), (106.0, 17.5), (105.6, 18.1), (105.1, 18.7), (104.4, 19.1), (104.0, 19.35), (104.6, 19.7), (104.2, 20.1), (104.2, 20.6), (103.6, 20.7), (103.1, 20.9), (102.9, 21.4), (102.7, 21.75)]

def xy(lon, lat, ox=20, oy=25, k=14): return (ox + (lon - 102) * k, oy + (23.5 - lat) * k)

def vnmap():
    out = P([xy(a, b) for a, b in VN], "s f2")
    for (lon, lat) in [(105.32, 23.39), (102.15, 22.4), (104.72, 8.57), (109.4, 12.65)]:
        x, y = xy(lon, lat); out += D(x, y)
    out += T(73, 20, "Cực Bắc 23°23'B", "t sm", "start")
    out += L(22, 42, 18, 84, "s thin") + T(4, 96, "Cực Tây", "t sm", "start") + T(4, 109, "102°09'Đ", "t sm", "start")
    out += T(4, 249, "Cực Nam 8°34'B", "t sm", "start")
    out += T(132, 181, "Cực Đông 109°24'Đ", "t sm", "start")
    hx, hy = xy(112, 16.5); sx, sy = xy(114, 10)
    for dx, dy in [(-4, -3), (3, 2), (6, -4), (-2, 4)]: out += C(hx + dx, hy + dy, 1.6, "s thin")
    for dx, dy in [(-6, -5), (0, 0), (5, 4), (-3, 6), (7, -3)]: out += C(sx + dx, sy + dy, 1.6, "s thin")
    out += T(hx, hy - 12, "QĐ Hoàng Sa", "t sm a") + T(sx, sy + 20, "QĐ Trường Sa", "t sm a")
    out += T(195, 155, "Biển Đông", "t it") + T(45, 140, "Lào", "t sm g") + T(70, 185, "Cam-pu-chia", "t sm g", "end")
    return out

def climate():
    t = [16.4, 17.0, 20.2, 23.7, 27.3, 28.8, 28.9, 28.2, 27.2, 24.6, 21.4, 18.2]
    r = [18.6, 26.2, 43.8, 90.1, 188.5, 239.9, 288.2, 318.0, 265.4, 130.7, 43.4, 23.4]
    x0, y0, w, h = 50, 200, 300, 160; bw = w / 12; out = L(x0, y0, x0 + w, y0, "s") + L(x0, y0, x0, y0 - h - 6, "s") + L(x0 + w, y0, x0 + w, y0 - h - 6, "s")
    for v in (100, 200, 300):
        yy = y0 - h * v / 350; out += L(x0 - 4, yy, x0, yy, "s thin") + T(x0 - 7, yy + 4, str(v), "t sm", "end")
    for v in (10, 20, 30):
        yy = y0 - h * v / 35; out += L(x0 + w, yy, x0 + w + 4, yy, "s thin") + T(x0 + w + 7, yy + 4, str(v), "t sm", "start")
    pts = []
    for i in range(12):
        x = x0 + i * bw; bh = h * r[i] / 350; out += R(x + 4, y0 - bh, bw - 8, bh, "s thin f2") + T(x + bw / 2, y0 + 15, str(i + 1), "t sm")
        pts.append((x + bw / 2, y0 - h * t[i] / 35))
    out += P(pts, "s a", False) + "".join(D(px, py) for px, py in pts)
    out += T(x0, 22, "mm", "t sm", "end") + T(x0 + w + 4, 22, "°C", "t sm", "start") + T(200, 18, "Hà Nội: cột – lượng mưa; đường – nhiệt độ", "t sm")
    return out

def seazones():
    out = R(8, 40, 46, 90, "s f2") + T(31, 89, "Đất", "t sm") + T(31, 102, "liền", "t sm")
    out += L(62, 30, 62, 140, "s a") + T(62, 22, "đường cơ sở", "t sm a", "start")
    xs = [54, 62, 122, 192, 412]
    out += R(54, 60, 8, 50, "s f1") + R(62, 60, 60, 50, "s f1") + R(122, 60, 70, 50, "s thin") + R(192, 60, 220, 50, "s thin")
    out += T(92, 82, "Lãnh hải", "t sm") + T(157, 82, "Tiếp giáp", "t sm") + T(157, 96, "lãnh hải", "t sm") + T(302, 82, "Vùng đặc quyền kinh tế", "t sm")
    out += T(30, 160, "Nội thủy", "t sm") + L(40, 150, 57, 112, "s thin")
    for xa, xb, yy, lb in [(62, 122, 124, "12 hải lí"), (62, 192, 142, "24 hải lí"), (62, 412, 160, "200 hải lí")]:
        out += L(xa, yy, xb, yy, "s thin") + L(xb, yy - 4, xb, yy + 4, "s thin") + T((xa + xb) / 2, yy - 4, lb, "t sm a")
    return out

G8 = [
# ===================== PHÂN MÔN LỊCH SỬ =====================
CH(r"Lịch sử – Chương 1. Châu Âu và Bắc Mỹ từ nửa sau thế kỉ XVI đến thế kỉ XVIII", [
  r"Các cuộc cách mạng tư sản tiêu biểu: Anh (thế kỉ XVII), Chiến tranh giành độc lập của 13 thuộc địa Anh ở Bắc Mỹ, Cách mạng tư sản Pháp (cuối thế kỉ XVIII).",
  r"Cách mạng công nghiệp bắt đầu ở Anh (nửa sau thế kỉ XVIII), chuyển nền sản xuất thủ công sang sản xuất bằng máy móc.",
 ], [
 U(r"Các cuộc cách mạng tư sản ở châu Âu và Bắc Mỹ", [
   r"<b>Nguyên nhân chung</b>: kinh tế tư bản chủ nghĩa phát triển nhưng bị chế độ phong kiến (hoặc ách cai trị thực dân) kìm hãm; mâu thuẫn giữa tư sản, quý tộc mới, nông dân, bình dân với chế độ cũ ngày càng gay gắt; tư tưởng Khai sáng (Mông-te-xki-ơ, Vôn-te, Rút-xô…) dọn đường cho cách mạng.",
   r"<b>Cách mạng tư sản Anh</b> (1642 – 1688): nội chiến giữa quốc hội và nhà vua; năm 1649 vua Sác-lơ I bị xử tử, nước Anh thành cộng hòa; năm 1688 cuộc “Cách mạng vinh quang” lập nên chế độ <b>quân chủ lập hiến</b> (vua trị vì nhưng không cai trị).",
   r"<b>Chiến tranh giành độc lập của 13 thuộc địa Anh ở Bắc Mỹ</b> (1775 – 1783): ngày 4/7/1776 thông qua <b>Tuyên ngôn Độc lập</b>; năm 1783 Anh công nhận nền độc lập; <b>Hợp chúng quốc Mỹ</b> ra đời, Hiến pháp 1787, G. Oa-sinh-tơn là tổng thống đầu tiên. Đây vừa là chiến tranh giải phóng dân tộc, vừa là cách mạng tư sản.",
   r"<b>Cách mạng tư sản Pháp</b> (1789 – 1794): mở đầu bằng cuộc tấn công ngục Ba-xti ngày <b>14/7/1789</b>; tháng 8/1789 thông qua <b>Tuyên ngôn Nhân quyền và Dân quyền</b>; năm 1792 nền cộng hòa được thành lập; chuyên chính Gia-cô-banh (1793 – 1794) là đỉnh cao. Cách mạng lật đổ chế độ phong kiến, được coi là cuộc cách mạng tư sản triệt để nhất.",
   r"<b>Ý nghĩa</b>: mở đường cho chủ nghĩa tư bản phát triển; tuy vậy các cuộc cách mạng tư sản đều chưa đem lại quyền lợi đầy đủ cho nhân dân lao động. Lưu ý: đừng nhầm năm 1776 (Tuyên ngôn Độc lập Mỹ) với năm 1789 (Cách mạng Pháp bùng nổ).",
  ], S(400, 112, table(10, 8, [["Cuộc cách mạng", "Thời gian", "Kết quả chính"], ["Cách mạng Anh", "1642 – 1688", "Quân chủ lập hiến"], ["13 thuộc địa Bắc Mỹ", "1775 – 1783", "Hợp chúng quốc Mỹ ra đời"], ["Cách mạng Pháp", "1789 – 1794", "Lật đổ chế độ phong kiến"]], [130, 90, 160]), cap="Ba cuộc cách mạng tư sản tiêu biểu"),
  [(r"So sánh các cuộc cách mạng tư sản", r"Lập bảng theo các tiêu chí: thời gian, hình thức, lãnh đạo, kết quả, tính chất; từ đó nêu điểm giống và khác.",
    [(r"Nêu điểm giống và khác nhau về kết quả giữa Cách mạng tư sản Anh và Cách mạng tư sản Pháp.", [
      r"Giống: cả hai đều do giai cấp tư sản (ở Anh liên minh với quý tộc mới) lãnh đạo, mở đường cho chủ nghĩa tư bản phát triển.",
      r"Anh: kết thúc bằng thỏa hiệp, lập chế độ quân chủ lập hiến, còn duy trì nhà vua.",
      r"Pháp: lật đổ hoàn toàn chế độ quân chủ phong kiến, lập nền cộng hòa, giải quyết ruộng đất cho nông dân.",
      r"Vậy hai cuộc cách mạng giống nhau về mục tiêu tư sản nhưng Cách mạng Pháp triệt để hơn Cách mạng Anh."])]),
   (r"Xác định tính chất của Chiến tranh giành độc lập ở Bắc Mỹ", r"Xét nhiệm vụ: chống ách thực dân (giải phóng dân tộc) và mở đường cho tư bản phát triển (cách mạng tư sản).",
    [(r"Vì sao Chiến tranh giành độc lập của 13 thuộc địa Anh được coi là một cuộc cách mạng tư sản?", [
      r"Chiến tranh lật đổ ách cai trị của thực dân Anh, giành độc lập cho 13 thuộc địa ⇒ là chiến tranh giải phóng dân tộc.",
      r"Kết quả lập ra nhà nước cộng hòa tư sản (Hợp chúng quốc Mỹ), tạo điều kiện cho kinh tế tư bản chủ nghĩa phát triển.",
      r"Vậy đây là cuộc chiến tranh giải phóng dân tộc mang tính chất một cuộc cách mạng tư sản."])]),
  ]),
 U(r"Cách mạng công nghiệp", [
   r"Cách mạng công nghiệp diễn ra đầu tiên ở <b>Anh</b> từ những năm 60 của thế kỉ XVIII, sau đó lan sang Pháp, Đức, Mỹ (thế kỉ XIX). Anh có điều kiện: vốn tích lũy lớn, nhân công dồi dào, thị trường rộng, chế độ chính trị tư sản ổn định.",
   r"Các phát minh tiêu biểu: <b>1764</b> Giêm Ha-gri-vơ chế tạo máy kéo sợi Gien-ni; <b>1769</b> Ác-crai-tơ chế tạo máy kéo sợi chạy bằng sức nước; <b>1784</b> Giêm Oát hoàn thiện máy hơi nước; <b>1785</b> Ét-mơn Các-rai chế tạo máy dệt; <b>1814</b> Xti-phen-xơn chế tạo đầu máy xe lửa chạy trên đường sắt.",
   r"<b>Hệ quả kinh tế</b>: năng suất lao động tăng vọt, sản xuất bằng máy thay thế lao động thủ công; nhiều trung tâm công nghiệp, thành phố mới ra đời; giao thông vận tải (đường sắt, tàu thủy) phát triển.",
   r"<b>Hệ quả xã hội</b>: hình thành hai giai cấp cơ bản của xã hội tư bản là <b>tư sản công nghiệp</b> và <b>vô sản công nghiệp</b>; mâu thuẫn giữa hai giai cấp dẫn tới phong trào đấu tranh của công nhân.",
  ], S(440, 132, tl([("1764", "Máy Gien-ni"), ("1769", "Kéo sợi", "bằng sức nước"), ("1784", "Máy hơi nước"), ("1785", "Máy dệt"), ("1814", "Đầu máy xe lửa")]), cap="Một số phát minh của cách mạng công nghiệp ở Anh"),
  [(r"Sắp xếp phát minh theo thời gian", r"Ghi nhớ năm của từng phát minh, sắp xếp tăng dần; chú ý ngành dệt đi trước, rồi động lực (máy hơi nước), giao thông.",
    [(r"Sắp xếp theo thứ tự thời gian: đầu máy xe lửa, máy kéo sợi Gien-ni, máy hơi nước của Giêm Oát, máy dệt của Các-rai.", [
      r"Máy kéo sợi Gien-ni: 1764.",
      r"Máy hơi nước: 1784; máy dệt: 1785.",
      r"Đầu máy xe lửa: 1814.",
      r"Vậy thứ tự là: Gien-ni (1764) → máy hơi nước (1784) → máy dệt (1785) → đầu máy xe lửa (1814)."])]),
   (r"Đánh giá tác động của cách mạng công nghiệp", r"Trình bày hai mặt: kinh tế (năng suất, đô thị, giao thông) và xã hội (giai cấp mới, đời sống công nhân).",
    [(r"Vì sao máy hơi nước được coi là phát minh quan trọng nhất của cách mạng công nghiệp?", [
      r"Máy hơi nước cung cấp động lực mới, không phụ thuộc sức người, sức nước hay địa điểm đặt nhà máy.",
      r"Nó được dùng cho máy dệt, khai mỏ, đầu máy xe lửa, tàu thủy ⇒ thúc đẩy mọi ngành sản xuất và giao thông.",
      r"Vậy máy hơi nước mở ra thời kì cơ khí hóa, là phát minh then chốt của cách mạng công nghiệp."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 2. Đông Nam Á từ nửa sau thế kỉ XVI đến thế kỉ XIX", [
  r"Quá trình xâm nhập và xâm lược Đông Nam Á của thực dân phương Tây.",
  r"Chính sách cai trị của thực dân và cuộc đấu tranh của nhân dân Đông Nam Á.",
 ], [
 U(r"Đông Nam Á từ nửa sau thế kỉ XVI đến thế kỉ XIX", [
   r"Từ thế kỉ XVI, thương nhân và giáo sĩ phương Tây (Bồ Đào Nha, Tây Ban Nha, Hà Lan, Anh, Pháp) đến Đông Nam Á buôn bán, truyền đạo; đến thế kỉ XIX, lợi dụng chế độ phong kiến suy yếu, họ tiến hành xâm lược và đặt ách cai trị.",
   r"<b>Kết quả xâm lược</b>: Tây Ban Nha rồi Mỹ (từ 1898) chiếm Phi-líp-pin; Hà Lan chiếm In-đô-nê-xi-a; Anh chiếm Mi-an-ma, Mã Lai, Xin-ga-po; Pháp chiếm Việt Nam, Lào, Cam-pu-chia. Chỉ có <b>Xiêm</b> (Thái Lan) giữ được độc lập nhờ cải cách và chính sách ngoại giao mềm dẻo.",
   r"<b>Chính sách cai trị</b>: về chính trị “chia để trị”, dựa vào tầng lớp phong kiến bản xứ; về kinh tế vơ vét tài nguyên, lập đồn điền, bóc lột nhân công; về văn hóa – xã hội thi hành chính sách ngu dân, hạn chế giáo dục.",
   r"<b>Đấu tranh</b>: phong trào chống thực dân diễn ra mạnh mẽ, ví dụ khởi nghĩa Đi-pô-nê-gô-rô ở Gia-va (In-đô-nê-xi-a, 1825 – 1830), các cuộc khởi nghĩa ở Phi-líp-pin, Mi-an-ma; tuy anh dũng nhưng đều thất bại do thiếu đường lối đúng và lực lượng chênh lệch.",
  ], S(400, 132, table(10, 6, [["Thực dân", "Thuộc địa ở Đông Nam Á"], ["Anh", "Mi-an-ma, Mã Lai, Xin-ga-po"], ["Pháp", "Việt Nam, Lào, Cam-pu-chia"], ["Hà Lan", "In-đô-nê-xi-a"], ["Tây Ban Nha → Mỹ", "Phi-líp-pin"]], [130, 250]), cap="Các nước thực dân và thuộc địa ở Đông Nam Á"),
  [(r"Xác định thuộc địa của các nước thực dân", r"Ghi nhớ cặp “thực dân – thuộc địa”; lưu ý Xiêm là nước duy nhất giữ được độc lập.",
    [(r"Nước nào ở Đông Nam Á không trở thành thuộc địa? Vì sao?", [
      r"Các nước Đông Nam Á lần lượt bị Anh, Pháp, Hà Lan, Tây Ban Nha (rồi Mỹ) chiếm đóng.",
      r"Xiêm nằm giữa vùng ảnh hưởng của Anh (Mi-an-ma, Mã Lai) và Pháp (Đông Dương), được hai nước dùng làm “vùng đệm”.",
      r"Nhà vua Xiêm tiến hành cải cách theo hướng phương Tây và ngoại giao mềm dẻo, cắt nhượng một số vùng đất để giữ chủ quyền.",
      r"Vậy Xiêm (Thái Lan) là nước duy nhất giữ được độc lập nhờ cải cách và chính sách ngoại giao khôn khéo."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 3. Việt Nam từ đầu thế kỉ XVI đến thế kỉ XVIII", [
  r"Xung đột Nam – Bắc triều và Trịnh – Nguyễn; đất nước bị chia cắt.",
  r"Công cuộc khai phá vùng đất phía Nam và xác lập chủ quyền ở Hoàng Sa, Trường Sa.",
  r"Kinh tế, văn hóa, tôn giáo; khởi nghĩa nông dân Đàng Ngoài; phong trào Tây Sơn.",
 ], [
 U(r"Xung đột Nam – Bắc triều và Trịnh – Nguyễn", [
   r"Đầu thế kỉ XVI nhà Lê sơ suy yếu, các phe phái tranh giành quyền lực. Năm <b>1527</b> Mạc Đăng Dung phế vua Lê, lập ra <b>nhà Mạc</b> (Bắc triều).",
   r"Năm <b>1533</b> Nguyễn Kim lập một người dòng dõi nhà Lê lên ngôi ở Thanh Hóa, gọi là <b>Nam triều</b>. Chiến tranh Nam – Bắc triều kéo dài đến năm <b>1592</b> khi Nam triều chiếm được Thăng Long; nhà Mạc rút lên Cao Bằng.",
   r"Sau khi Nguyễn Kim mất, quyền hành rơi vào tay con rể là Trịnh Kiểm; con trai Nguyễn Kim là <b>Nguyễn Hoàng</b> xin vào trấn thủ Thuận Hóa (1558), dần xây dựng thế lực riêng.",
   r"Từ <b>1627 đến 1672</b>, hai họ Trịnh – Nguyễn đánh nhau 7 lần lớn, không phân thắng bại; cuối cùng lấy <b>sông Gianh</b> (Quảng Bình) làm ranh giới: phía bắc là <b>Đàng Ngoài</b> (vua Lê – chúa Trịnh), phía nam là <b>Đàng Trong</b> (chúa Nguyễn).",
   r"<b>Hậu quả</b>: đất nước bị chia cắt hơn 200 năm; nhân dân chịu nhiều đau thương, kinh tế bị tàn phá, tình cảm dân tộc bị chia rẽ.",
  ], S(440, 132, tl([("1527", "Nhà Mạc", "thành lập"), ("1533", "Nam triều", "ở Thanh Hóa"), ("1592", "Nam triều", "lấy Thăng Long"), ("1627", "Trịnh – Nguyễn", "bắt đầu giao tranh"), ("1672", "Ngừng chiến,", "ranh giới sông Gianh")]), cap="Các mốc chiến tranh Nam – Bắc triều và Trịnh – Nguyễn"),
  [(r"Tính thời gian, xác định giai đoạn", r"Lấy năm kết thúc trừ năm bắt đầu; xác định sự kiện thuộc cuộc xung đột nào dựa vào các mốc 1527, 1533 – 1592, 1627 – 1672.",
    [(r"Chiến tranh Trịnh – Nguyễn kéo dài bao nhiêu năm? Ranh giới chia cắt đất nước là ở đâu?", [
      r"Chiến tranh diễn ra từ năm 1627 đến năm 1672.",
      r"Thời gian: $1672 - 1627 = 45$ năm, gồm 7 lần giao chiến lớn.",
      r"Hai bên lấy sông Gianh (Quảng Bình) làm ranh giới.",
      r"Vậy chiến tranh kéo dài 45 năm, đất nước bị chia cắt tại sông Gianh thành Đàng Ngoài và Đàng Trong."])]),
  ]),
 U(r"Công cuộc khai phá vùng đất phía Nam từ thế kỉ XVI đến thế kỉ XVIII", [
   r"Năm <b>1558</b> Nguyễn Hoàng vào trấn thủ Thuận Hóa, sau kiêm trấn thủ Quảng Nam (1570). Các chúa Nguyễn khuyến khích nhân dân khai hoang, mở rộng đất đai về phía nam.",
   r"Các mốc chính: năm <b>1611</b> lập phủ Phú Yên; năm <b>1653</b> lập dinh Thái Khang (Khánh Hòa); năm <b>1698</b> Nguyễn Hữu Cảnh vào kinh lược, lập <b>phủ Gia Định</b>; đến giữa thế kỉ XVIII, việc thực thi chủ quyền trên vùng đất Nam Bộ về cơ bản hoàn thành.",
   r"Người Việt cùng các dân tộc Chăm, Khơ-me, Hoa… cùng khai phá, lập làng, đào kênh, làm ruộng; vùng đất phía Nam trở thành vựa lúa trù phú.",
   r"<b>Chủ quyền biển đảo</b>: từ thế kỉ XVII, chúa Nguyễn lập <b>đội Hoàng Sa</b>, sau thêm <b>đội Bắc Hải</b>, hằng năm ra Hoàng Sa, Trường Sa khai thác sản vật, đo đạc, cắm mốc – thể hiện sự thực thi chủ quyền liên tục, hòa bình của Nhà nước.",
  ], S(440, 132, tl([("1558", "Nguyễn Hoàng", "vào Thuận Hóa"), ("1611", "Lập phủ", "Phú Yên"), ("1653", "Dinh Thái Khang", "(Khánh Hòa)"), ("1698", "Lập phủ", "Gia Định"), ("giữa XVIII", "Cơ bản hoàn thành", "ở Nam Bộ")]), cap="Quá trình mở rộng lãnh thổ về phía Nam"),
  [(r"Trình bày quá trình khai phá theo các mốc", r"Nêu lần lượt: thời gian – người thực hiện – vùng đất được tổ chức quản lí; kết luận về ý nghĩa.",
    [(r"Nêu vai trò của Nguyễn Hữu Cảnh trong công cuộc khai phá vùng đất phía Nam.", [
      r"Năm 1698, Nguyễn Hữu Cảnh được chúa Nguyễn cử vào kinh lược vùng đất phía Nam.",
      r"Ông lập phủ Gia Định, đặt dinh Trấn Biên, Phiên Trấn, chia đặt xã thôn, lập sổ hộ tịch, chiêu mộ dân khai hoang.",
      r"Việc này xác lập bộ máy quản lí của chính quyền chúa Nguyễn trên vùng đất Đồng Nai – Gia Định.",
      r"Vậy Nguyễn Hữu Cảnh có công lớn trong việc tổ chức hành chính và khẳng định chủ quyền ở vùng đất Nam Bộ."])]),
   (r"Chứng minh chủ quyền với Hoàng Sa, Trường Sa", r"Nêu tổ chức được lập (đội Hoàng Sa, Bắc Hải), hoạt động (khai thác, đo đạc, cắm mốc), tính chất (do Nhà nước tổ chức, liên tục, hòa bình).",
    [(r"Hoạt động của đội Hoàng Sa chứng tỏ điều gì?", [
      r"Đội Hoàng Sa do chính quyền chúa Nguyễn thành lập, hoạt động theo lệnh của Nhà nước.",
      r"Hằng năm đội ra đảo khai thác sản vật, đo đạc thủy trình, sau thời nhà Nguyễn còn cắm mốc, dựng bia.",
      r"Vậy hoạt động của đội Hoàng Sa chứng tỏ Việt Nam đã thực thi chủ quyền đối với Hoàng Sa, Trường Sa một cách liên tục và hòa bình từ rất sớm."])]),
  ]),
 U(r"Kinh tế, văn hóa và tôn giáo ở Đại Việt thế kỉ XVI – XVIII", [
   r"<b>Nông nghiệp</b>: Đàng Ngoài chiến tranh làm ruộng đất bỏ hoang, đời sống nông dân khó khăn; Đàng Trong ruộng đất mở rộng nhanh, nhất là vùng Gia Định – vựa lúa lớn.",
   r"<b>Thủ công nghiệp và thương nghiệp</b> phát triển: nhiều làng nghề (gốm Bát Tràng, dệt La Khê…); buôn bán với thương nhân Nhật Bản, Trung Quốc, Hà Lan, Bồ Đào Nha. Đô thị hưng khởi: <b>Thăng Long (Kẻ Chợ)</b>, <b>Phố Hiến</b> (Hưng Yên), <b>Hội An</b> (Quảng Nam) – “Thứ nhất Kinh Kì, thứ nhì Phố Hiến”.",
   r"<b>Tôn giáo, tín ngưỡng</b>: Nho giáo vẫn được đề cao trong học tập, thi cử; Phật giáo, Đạo giáo phục hồi; <b>Thiên Chúa giáo</b> được truyền vào từ thế kỉ XVI. Tín ngưỡng thờ cúng tổ tiên, thờ Thành hoàng làng được duy trì.",
   r"<b>Chữ Quốc ngữ</b> ra đời vào thế kỉ XVII, do các giáo sĩ phương Tây (tiêu biểu là A-lếch-xăng đơ Rốt) dùng chữ cái La-tinh ghi âm tiếng Việt để truyền đạo. Văn học chữ Nôm, văn học dân gian, nghệ thuật chèo, tuồng, tranh dân gian Đông Hồ phát triển.",
  ], S(360, 120, tree("Đô thị TK XVII", [("Thăng Long", "Kẻ Chợ"), ("Phố Hiến", "Hưng Yên"), ("Hội An", "Quảng Nam")]), cap="Các đô thị tiêu biểu thế kỉ XVII"),
  [(r"Giải thích sự hưng khởi của đô thị", r"Chỉ ra điều kiện: sản xuất hàng hóa phát triển, chính quyền mở cửa buôn bán, vị trí giao thông thuận lợi, thương nhân nước ngoài đến đông.",
    [(r"Vì sao Hội An trở thành thương cảng sầm uất ở Đàng Trong thế kỉ XVII?", [
      r"Hội An nằm bên sông Thu Bồn, gần cửa biển, thuận lợi cho tàu thuyền ra vào.",
      r"Chúa Nguyễn mở cửa buôn bán với nước ngoài để có tiền và vũ khí chống chúa Trịnh.",
      r"Thương nhân Nhật Bản, Trung Quốc lập phố buôn bán; hàng hóa từ vùng sản xuất phía Nam đổ về.",
      r"Vậy nhờ vị trí thuận lợi, chính sách mở cửa và kinh tế hàng hóa phát triển, Hội An trở thành thương cảng lớn nhất Đàng Trong."])]),
  ]),
 U(r"Khởi nghĩa nông dân ở Đàng Ngoài thế kỉ XVIII", [
   r"<b>Nguyên nhân</b>: chính quyền vua Lê – chúa Trịnh mục nát; quan lại tham nhũng; ruộng đất bị cường hào chiếm đoạt; thuế khóa, lao dịch nặng nề; mất mùa, đói kém liên miên.",
   r"Các cuộc khởi nghĩa tiêu biểu: <b>Lê Duy Mật</b> (1738 – 1770, Thanh Hóa, Nghệ An), <b>Hoàng Công Chất</b> (1739 – 1769, Sơn Nam rồi Tây Bắc), <b>Nguyễn Danh Phương</b> (1740 – 1751, Tam Đảo – Sơn Tây), <b>Nguyễn Hữu Cầu</b> (1741 – 1751, Hải Dương, Đồ Sơn).",
   r"Kết quả: các cuộc khởi nghĩa đều bị đàn áp, nhưng đã làm lung lay tận gốc chính quyền Lê – Trịnh, thể hiện tinh thần đấu tranh của nông dân.",
   r"Nguyên nhân thất bại: phân tán, thiếu liên kết, thiếu đường lối đúng đắn; chính quyền còn đủ sức đàn áp.",
  ], S(400, 132, table(10, 6, [["Lãnh đạo", "Thời gian", "Địa bàn chính"], ["Lê Duy Mật", "1738 – 1770", "Thanh Hóa, Nghệ An"], ["Hoàng Công Chất", "1739 – 1769", "Sơn Nam, Tây Bắc"], ["Nguyễn Danh Phương", "1740 – 1751", "Tam Đảo, Sơn Tây"], ["Nguyễn Hữu Cầu", "1741 – 1751", "Hải Dương, Đồ Sơn"]], [130, 100, 150]), cap="Các cuộc khởi nghĩa nông dân tiêu biểu"),
  [(r"Tính thời gian, so sánh các cuộc khởi nghĩa", r"Lấy năm kết thúc trừ năm bắt đầu; so sánh độ dài, địa bàn để rút ra nhận xét.",
    [(r"Cuộc khởi nghĩa nào kéo dài nhất trong bảng? Kéo dài bao nhiêu năm?", [
      r"Lê Duy Mật: $1770 - 1738 = 32$ năm; Hoàng Công Chất: $1769 - 1739 = 30$ năm.",
      r"Nguyễn Danh Phương: $1751 - 1740 = 11$ năm; Nguyễn Hữu Cầu: $1751 - 1741 = 10$ năm.",
      r"Vậy khởi nghĩa Lê Duy Mật kéo dài nhất, khoảng 32 năm."])]),
  ]),
 U(r"Phong trào Tây Sơn", [
   r"Năm <b>1771</b>, ba anh em <b>Nguyễn Nhạc, Nguyễn Huệ, Nguyễn Lữ</b> dựng cờ khởi nghĩa ở Tây Sơn thượng đạo (Gia Lai), chống chính quyền chúa Nguyễn mục nát, được nhân dân ủng hộ.",
   r"Năm <b>1777</b> lật đổ chính quyền chúa Nguyễn ở Đàng Trong. Đêm 19 rạng sáng 20/1/<b>1785</b>, Nguyễn Huệ đánh tan 5 vạn quân Xiêm trong trận <b>Rạch Gầm – Xoài Mút</b> (Tiền Giang).",
   r"Năm <b>1786</b> với khẩu hiệu “phù Lê diệt Trịnh”, Tây Sơn tiến ra Bắc lật đổ chính quyền chúa Trịnh, xóa bỏ ranh giới sông Gianh. Năm 1788 Nguyễn Huệ lên ngôi hoàng đế, hiệu <b>Quang Trung</b>, tiến quân ra Bắc; Tết Kỷ Dậu <b>1789</b> đại phá 29 vạn quân Thanh ở <b>Ngọc Hồi – Đống Đa</b>.",
   r"<b>Ý nghĩa</b>: lật đổ các chính quyền phong kiến Nguyễn, Trịnh, Lê, đặt nền tảng thống nhất đất nước; đánh tan quân xâm lược Xiêm, Thanh, bảo vệ độc lập. Nguyên nhân thắng lợi: lòng yêu nước của nhân dân và tài chỉ huy quân sự của <b>Quang Trung – Nguyễn Huệ</b>.",
  ], S(440, 132, tl([("1771", "Khởi nghĩa", "ở Tây Sơn"), ("1777", "Lật đổ", "chúa Nguyễn"), ("1785", "Rạch Gầm –", "Xoài Mút"), ("1786", "Lật đổ", "chúa Trịnh"), ("1789", "Ngọc Hồi –", "Đống Đa")]), cap="Các mốc chính của phong trào Tây Sơn"),
  [(r"Trình bày diễn biến theo mốc thời gian", r"Lập trục thời gian; mỗi mốc gồm năm – sự kiện – kết quả; chia thành hai nhiệm vụ: lật đổ các tập đoàn phong kiến và chống ngoại xâm.",
    [(r"Kể tên các kẻ thù mà phong trào Tây Sơn đã đánh bại và năm tương ứng.", [
      r"#Đối nội: lật đổ chúa Nguyễn (1777), chúa Trịnh (1786), sau đó chấm dứt vai trò của vua Lê (1788 – 1789).",
      r"#Đối ngoại: đánh tan quân Xiêm (1785), quân Thanh (1789).",
      r"Vậy phong trào Tây Sơn đã đánh bại ba tập đoàn phong kiến Nguyễn, Trịnh, Lê và hai đạo quân xâm lược Xiêm, Thanh."])]),
   (r"Tính khoảng cách thời gian giữa hai sự kiện", r"Cùng là năm Công nguyên: lấy năm sau trừ năm trước.",
    [(r"Từ khi khởi nghĩa bùng nổ đến chiến thắng Ngọc Hồi – Đống Đa là bao nhiêu năm?", [
      r"Khởi nghĩa bùng nổ năm 1771; chiến thắng Ngọc Hồi – Đống Đa năm 1789.",
      r"Khoảng thời gian: $1789 - 1771 = 18$ năm.",
      r"Vậy sau 18 năm, phong trào Tây Sơn đã hoàn thành những nhiệm vụ lớn: lật đổ phong kiến chia cắt và đánh tan ngoại xâm."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 4. Châu Âu và nước Mỹ từ cuối thế kỉ XVIII đến đầu thế kỉ XX", [
  r"Các nước Anh, Pháp, Đức, Mỹ chuyển sang giai đoạn đế quốc chủ nghĩa.",
  r"Phong trào công nhân; sự ra đời của chủ nghĩa xã hội khoa học; Công xã Pa-ri.",
 ], [
 U(r"Các nước Âu – Mỹ từ cuối thế kỉ XVIII đến đầu thế kỉ XX", [
   r"Thế kỉ XIX, chủ nghĩa tư bản được xác lập trên phạm vi thế giới: thống nhất I-ta-li-a (1870), thống nhất Đức (1871); Nội chiến Mỹ (1861 – 1865) dưới thời tổng thống A. Lin-côn xóa bỏ chế độ nô lệ.",
   r"Cuối thế kỉ XIX – đầu thế kỉ XX, các nước tư bản chuyển sang giai đoạn <b>đế quốc chủ nghĩa</b>: xuất hiện các tổ chức <b>độc quyền</b> (các-ten, xanh-đi-ca, tơ-rớt) chi phối kinh tế, xuất khẩu tư bản, tranh giành thuộc địa.",
   r"<b>Đặc điểm</b>: Anh – “chủ nghĩa đế quốc thực dân” (hệ thống thuộc địa lớn nhất); Pháp – “chủ nghĩa đế quốc cho vay lãi”; Đức – “chủ nghĩa đế quốc quân phiệt, hiếu chiến”; Mỹ – đứng đầu thế giới về công nghiệp, gắn với các “ông vua công nghiệp”.",
   r"Mâu thuẫn giữa các nước đế quốc về thị trường và thuộc địa ngày càng gay gắt, là nguyên nhân sâu xa dẫn tới Chiến tranh thế giới thứ nhất (1914 – 1918).",
  ], S(400, 132, table(10, 6, [["Nước", "Đặc điểm chủ nghĩa đế quốc"], ["Anh", "Đế quốc thực dân"], ["Pháp", "Đế quốc cho vay lãi"], ["Đức", "Đế quốc quân phiệt, hiếu chiến"], ["Mỹ", "Các tơ-rớt khổng lồ"]], [90, 290]), cap="Đặc điểm các nước đế quốc"),
  [(r"Nhận biết đặc điểm của từng nước đế quốc", r"Gắn mỗi nước với nét nổi bật về kinh tế – chính trị; giải thích bằng một dẫn chứng.",
    [(r"Vì sao chủ nghĩa đế quốc Pháp được gọi là “chủ nghĩa đế quốc cho vay lãi”?", [
      r"Cuối thế kỉ XIX, công nghiệp Pháp phát triển chậm hơn Mỹ, Đức.",
      r"Tư bản Pháp tập trung trong ngân hàng, phần lớn được đem cho các nước khác vay để thu lãi cao.",
      r"Vậy do chủ yếu xuất khẩu tư bản dưới hình thức cho vay lấy lãi nên Pháp được gọi là đế quốc cho vay lãi."])]),
  ]),
 U(r"Phong trào công nhân và sự ra đời của chủ nghĩa xã hội khoa học", [
   r"Đầu thế kỉ XIX công nhân đấu tranh tự phát (đập phá máy móc, đốt công xưởng). Những năm 30 – 40, phong trào phát triển: khởi nghĩa của công nhân Li-ông (Pháp, 1831, 1834), Sơ-lê-din (Đức, 1844), phong trào Hiến chương (Anh, 1836 – 1848).",
   r"<b>C. Mác</b> và <b>Ph. Ăng-ghen</b> soạn thảo <b>Tuyên ngôn của Đảng Cộng sản</b> (tháng 2/1848) – văn kiện đánh dấu sự ra đời của <b>chủ nghĩa xã hội khoa học</b>, kết thúc bằng lời kêu gọi “Vô sản tất cả các nước, đoàn kết lại!”.",
   r"<b>Quốc tế thứ nhất</b> thành lập năm 1864 ở Luân Đôn; <b>Công xã Pa-ri</b> (18/3 – 28/5/1871) là nhà nước kiểu mới đầu tiên của giai cấp vô sản, tồn tại 72 ngày; <b>Quốc tế thứ hai</b> thành lập năm 1889.",
   r"Ý nghĩa: giai cấp công nhân có lí luận cách mạng soi đường, phong trào chuyển từ tự phát sang tự giác.",
  ], S(440, 132, tl([("1848", "Tuyên ngôn", "Đảng Cộng sản"), ("1864", "Quốc tế", "thứ nhất"), ("1871", "Công xã Pa-ri"), ("1889", "Quốc tế", "thứ hai")]), cap="Các mốc của phong trào công nhân quốc tế"),
  [(r"Đánh giá sự kiện lịch sử", r"Nêu sự kiện → nội dung chính → ý nghĩa (đánh dấu bước ngoặt gì).",
    [(r"Vì sao Công xã Pa-ri được coi là nhà nước kiểu mới?", [
      r"Công xã do nhân dân bầu ra, các ủy viên chịu trách nhiệm trước nhân dân và có thể bị bãi miễn.",
      r"Công xã ban hành nhiều chính sách vì quyền lợi của người lao động (giảm giờ làm, cấm cúp phạt lương…).",
      r"Vậy Công xã Pa-ri là nhà nước của giai cấp vô sản, khác hẳn nhà nước tư sản, nên được coi là nhà nước kiểu mới."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 5. Sự phát triển của khoa học, kĩ thuật, văn học, nghệ thuật trong các thế kỉ XVIII – XIX", [
  r"Những thành tựu khoa học tự nhiên, xã hội và kĩ thuật thế kỉ XVIII – XIX.",
  r"Văn học, nghệ thuật phản ánh hiện thực xã hội; tác động của các thành tựu tới đời sống.",
 ], [
 U(r"Khoa học, kĩ thuật, văn học, nghệ thuật trong các thế kỉ XVIII – XIX", [
   r"<b>Khoa học tự nhiên</b>: Lô-mô-nô-xốp nêu định luật bảo toàn vật chất và năng lượng; Đác-uyn công bố học thuyết tiến hóa (1859); Men-đê-lê-ép lập bảng tuần hoàn các nguyên tố hóa học (1869); Pa-xtơ chế tạo vắc-xin phòng bệnh dại (1885).",
   r"<b>Khoa học xã hội</b>: triết học Hê-ghen, chủ nghĩa duy vật biện chứng và duy vật lịch sử của Mác – Ăng-ghen; kinh tế chính trị học tư sản (A. Xmít, Ri-các-đô); chủ nghĩa xã hội không tưởng (Xanh Xi-mông, Phu-ri-ê, Ô-oen).",
   r"<b>Kĩ thuật</b>: máy hơi nước, đường sắt, tàu thủy; máy điện tín (Moóc-xơ); điện thoại (Grê-hêm Beo, 1876); bóng đèn điện (Ê-đi-xơn, 1879); ô tô dùng động cơ đốt trong; máy bay (anh em Rai-tơ, 1903).",
   r"<b>Văn học, nghệ thuật</b>: V. Huy-gô (<i>Những người khốn khổ</i>), L. Tôn-xtôi (<i>Chiến tranh và hòa bình</i>), Mác Tu-ên; âm nhạc Mô-da, Bét-tô-ven, Sô-panh; hội họa Van Gốc… phản ánh hiện thực, lên án bất công, đề cao con người.",
  ], S(400, 132, table(10, 6, [["Nhà khoa học", "Thành tựu", "Năm"], ["Đác-uyn", "Học thuyết tiến hóa", "1859"], ["Men-đê-lê-ép", "Bảng tuần hoàn", "1869"], ["Grê-hêm Beo", "Điện thoại", "1876"], ["Ê-đi-xơn", "Bóng đèn điện", "1879"]], [130, 170, 80]), cap="Một số thành tựu khoa học – kĩ thuật thế kỉ XIX"),
  [(r"Ghép nhà khoa học với thành tựu", r"Ghi nhớ theo lĩnh vực: sinh học (Đác-uyn, Pa-xtơ), hóa học (Men-đê-lê-ép, Lô-mô-nô-xốp), kĩ thuật (Oát, Ê-đi-xơn…).",
    [(r"Ghép đúng: (1) Đác-uyn, (2) Men-đê-lê-ép, (3) Pa-xtơ với (a) vắc-xin phòng bệnh dại, (b) học thuyết tiến hóa, (c) bảng tuần hoàn.", [
      r"Đác-uyn là nhà sinh học, nghiên cứu nguồn gốc các loài ⇒ (b).",
      r"Men-đê-lê-ép là nhà hóa học Nga ⇒ (c).",
      r"Pa-xtơ là nhà vi sinh vật học Pháp ⇒ (a).",
      r"Vậy (1) – (b), (2) – (c), (3) – (a)."])]),
   (r"Nêu tác động của thành tựu đối với đời sống", r"Chỉ ra thành tựu → ứng dụng → lợi ích (và mặt trái nếu có).",
    [(r"Phát minh bóng đèn điện có ý nghĩa gì đối với đời sống con người?", [
      r"Bóng đèn điện thắp sáng an toàn, bền, tiện lợi hơn đèn dầu, nến.",
      r"Con người có thể làm việc, học tập, sinh hoạt cả ban đêm; nhà máy hoạt động nhiều ca.",
      r"Vậy bóng đèn điện làm thay đổi nếp sống, nâng cao năng suất và chất lượng cuộc sống."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 6. Châu Á từ nửa sau thế kỉ XIX đến đầu thế kỉ XX", [
  r"Trung Quốc bị xâu xé; Cách mạng Tân Hợi (1911).",
  r"Cuộc Duy tân Minh Trị ở Nhật Bản (1868).",
  r"Ấn Độ và Đông Nam Á dưới ách cai trị của thực dân; phong trào giải phóng dân tộc.",
 ], [
 U(r"Trung Quốc và Nhật Bản từ nửa sau thế kỉ XIX đến đầu thế kỉ XX", [
   r"<b>Trung Quốc</b>: sau Chiến tranh thuốc phiện (1840 – 1842) bị các nước đế quốc xâu xé, dần trở thành nước nửa thuộc địa, nửa phong kiến. Các phong trào: Thái Bình Thiên quốc (1851 – 1864), Duy tân Mậu Tuất (1898, Khang Hữu Vi, Lương Khải Siêu), Nghĩa Hòa đoàn (1899 – 1901).",
   r"<b>Tôn Trung Sơn</b> thành lập Trung Quốc Đồng minh hội (1905) với chủ nghĩa Tam dân: “Dân tộc độc lập, dân quyền tự do, dân sinh hạnh phúc”. <b>Cách mạng Tân Hợi</b> bùng nổ ngày 10/10/1911 ở Vũ Xương, lật đổ triều Mãn Thanh, lập Trung Hoa Dân quốc – là cuộc cách mạng dân chủ tư sản (chưa triệt để).",
   r"<b>Nhật Bản</b>: năm <b>1868</b> Thiên hoàng Minh Trị tiến hành cải cách toàn diện (chính trị, kinh tế, quân sự, giáo dục) – gọi là <b>Duy tân Minh Trị</b>. Nhật thoát khỏi nguy cơ bị xâm lược, phát triển thành nước tư bản công nghiệp rồi chuyển sang chủ nghĩa đế quốc (thắng Trung Quốc 1894 – 1895, thắng Nga 1904 – 1905).",
   r"Lưu ý so sánh: Nhật Bản cải cách thành công nên giữ được độc lập; cải cách ở Trung Quốc (Mậu Tuất) chỉ tồn tại khoảng 100 ngày rồi thất bại.",
  ], S(440, 132, tl([("1840", "Chiến tranh", "thuốc phiện"), ("1851", "Thái Bình", "Thiên quốc"), ("1868", "Duy tân", "Minh Trị (Nhật)"), ("1898", "Duy tân", "Mậu Tuất"), ("1911", "Cách mạng", "Tân Hợi")]), cap="Trung Quốc và Nhật Bản nửa sau thế kỉ XIX – đầu thế kỉ XX"),
  [(r"So sánh kết quả cải cách", r"Lập bảng: người tiến hành, nội dung, kết quả; giải thích nguyên nhân thành công hay thất bại.",
    [(r"Vì sao cuộc Duy tân Minh Trị thành công còn cuộc Duy tân Mậu Tuất thất bại?", [
      r"Duy tân Minh Trị do Thiên hoàng – người có thực quyền – đứng đầu, được tầng lớp tư sản hóa ủng hộ, cải cách toàn diện.",
      r"Duy tân Mậu Tuất do vua Quang Tự và một số sĩ phu thực hiện, bị phái thủ cựu do Từ Hi Thái hậu cầm đầu đàn áp, không dựa vào quần chúng.",
      r"Vậy cải cách thành công hay thất bại phụ thuộc vào thực quyền của người cải cách, lực lượng ủng hộ và tính toàn diện của cải cách."])]),
  ]),
 U(r"Ấn Độ và Đông Nam Á từ nửa sau thế kỉ XIX đến đầu thế kỉ XX", [
   r"<b>Ấn Độ</b>: giữa thế kỉ XIX Anh hoàn thành xâm lược, biến Ấn Độ thành thuộc địa quan trọng nhất. Khởi nghĩa Xi-pay (1857 – 1859) là cuộc khởi nghĩa lớn của binh lính. Năm <b>1885</b> <b>Đảng Quốc đại</b> thành lập; phong trào chống chia cắt Ben-gan (1905), tổng bãi công ở Bom-bay (1908) do Ti-lắc lãnh đạo.",
   r"<b>Đông Nam Á</b>: cuối thế kỉ XIX, hầu hết các nước trở thành thuộc địa (trừ Xiêm). Thực dân đẩy mạnh khai thác, làm xuất hiện các giai cấp, tầng lớp mới.",
   r"Phong trào tiêu biểu: In-đô-nê-xi-a (thành lập các tổ chức yêu nước, Hội Liên hiệp Hồi giáo 1912); Phi-líp-pin (cách mạng 1896 – 1898, thành lập nước Cộng hòa); Cam-pu-chia (khởi nghĩa A-cha Xoa, Pu-côm-bô); Lào (khởi nghĩa Pha-ca-đuốc, Ong Kẹo và Com-ma-đam).",
   r"<b>Xiêm</b>: vua Ra-ma V (Chu-la-long-con) cải cách theo khuôn mẫu phương Tây, kết hợp ngoại giao mềm dẻo, giữ được độc lập (dù phải nhượng một số vùng đất).",
  ], S(360, 120, tree("Phong trào châu Á", [("Ấn Độ", "Đảng Quốc đại"), ("Phi-líp-pin", "CM 1896"), ("Lào – CPC", "khởi nghĩa")]), cap="Phong trào giải phóng dân tộc ở châu Á"),
  [(r"Nhận xét về phong trào giải phóng dân tộc", r"Nêu lực lượng tham gia, hình thức đấu tranh, kết quả; rút ra đặc điểm chung.",
    [(r"Nêu nhận xét chung về phong trào đấu tranh ở Đông Nam Á cuối thế kỉ XIX – đầu thế kỉ XX.", [
      r"Phong trào diễn ra ở hầu hết các nước, lôi cuốn đông đảo nhân dân tham gia.",
      r"Hình thức đa dạng: khởi nghĩa vũ trang, lập tổ chức chính trị, đấu tranh đòi cải cách.",
      r"Do thiếu đường lối đúng đắn và tổ chức thống nhất nên phần lớn đều thất bại.",
      r"Vậy phong trào rộng lớn, quyết liệt nhưng chưa thành công, tạo tiền đề cho các phong trào sau này."])]),
  ]),
 ]),
CH(r"Lịch sử – Chương 7. Việt Nam từ thế kỉ XIX đến đầu thế kỉ XX", [
  r"Việt Nam nửa đầu thế kỉ XIX dưới triều Nguyễn.",
  r"Cuộc kháng chiến chống thực dân Pháp xâm lược (1858 – 1884); phong trào Cần vương, khởi nghĩa Yên Thế.",
  r"Trào lưu cải cách nửa sau thế kỉ XIX; phong trào yêu nước đầu thế kỉ XX.",
 ], [
 U(r"Việt Nam nửa đầu thế kỉ XIX", [
   r"Năm <b>1802</b> Nguyễn Ánh lên ngôi, lấy niên hiệu <b>Gia Long</b>, đóng đô ở Phú Xuân (Huế), lập ra <b>nhà Nguyễn</b>. Năm <b>1804</b> đặt quốc hiệu <b>Việt Nam</b>; năm <b>1838</b> vua Minh Mạng đổi quốc hiệu thành <b>Đại Nam</b>.",
   r"<b>Chính trị</b>: chế độ quân chủ chuyên chế; vua Minh Mạng cải cách hành chính (1831 – 1832), chia cả nước thành 30 tỉnh và phủ Thừa Thiên. Ban hành <i>Hoàng Việt luật lệ</i> (Luật Gia Long). Đối ngoại: thần phục nhà Thanh, “đóng cửa” với phương Tây.",
   r"<b>Kinh tế – xã hội</b>: chú trọng khai hoang, nhưng nông nghiệp vẫn lạc hậu; thủ công nghiệp, thương nghiệp bị hạn chế. Đời sống nhân dân khổ cực, nổ ra nhiều cuộc khởi nghĩa: Phan Bá Vành, Nông Văn Vân, Lê Văn Khôi, Cao Bá Quát.",
   r"<b>Văn hóa</b>: quần thể kinh thành Huế; văn học chữ Nôm phát triển rực rỡ (<i>Truyện Kiều</i> của Nguyễn Du, thơ Hồ Xuân Hương); các bộ sử, địa chí như <i>Đại Nam thực lục</i>, <i>Đại Nam nhất thống chí</i>.",
   r"<b>Chủ quyền biển đảo</b>: vua Gia Long, Minh Mạng tiếp tục cử thủy quân ra Hoàng Sa, Trường Sa đo đạc, cắm mốc, dựng bia, vẽ bản đồ.",
  ], S(360, 100, boxes([("1802", "Gia Long"), ("1804", "Việt Nam"), ("1838", "Đại Nam")], y=26), cap="Thành lập nhà Nguyễn và quốc hiệu"),
  [(r"Nhận biết chính sách của nhà Nguyễn", r"Xếp chính sách vào từng lĩnh vực (chính trị, kinh tế, đối ngoại, văn hóa) rồi đánh giá tích cực – hạn chế.",
    [(r"Nêu một điểm tích cực và một điểm hạn chế trong chính sách của nhà Nguyễn nửa đầu thế kỉ XIX.", [
      r"Tích cực: thống nhất đất nước về mặt hành chính (cải cách của Minh Mạng), khẳng định chủ quyền ở Hoàng Sa, Trường Sa.",
      r"Hạn chế: chính sách “bế quan tỏa cảng”, cấm đạo, kinh tế trì trệ, đời sống nhân dân cực khổ.",
      r"Vậy nhà Nguyễn có đóng góp trong thống nhất và quản lí đất nước nhưng chính sách bảo thủ làm đất nước suy yếu."])]),
  ]),
 U(r"Cuộc kháng chiến chống thực dân Pháp (1858 – 1884)", [
   r"Ngày <b>1/9/1858</b> liên quân Pháp – Tây Ban Nha nổ súng tấn công <b>Đà Nẵng</b>, mở đầu cuộc xâm lược Việt Nam. Quân dân ta dưới sự chỉ huy của Nguyễn Tri Phương chặn đứng kế hoạch “đánh nhanh thắng nhanh”.",
   r"Năm 1859 Pháp đánh Gia Định; năm 1861 chiếm Đại đồn Chí Hòa. Ngày 5/6/<b>1862</b> triều Nguyễn kí <b>Hiệp ước Nhâm Tuất</b>, nhượng ba tỉnh miền Đông Nam Kì (Gia Định, Định Tường, Biên Hòa) và đảo Côn Lôn. Năm <b>1867</b> Pháp chiếm nốt ba tỉnh miền Tây (Vĩnh Long, An Giang, Hà Tiên). Nhân dân vẫn kháng chiến: Trương Định, Nguyễn Trung Trực…",
   r"Pháp đánh Bắc Kì lần thứ nhất (<b>1873</b>, Gác-ni-ê bị giết ở Cầu Giấy); triều đình kí <b>Hiệp ước Giáp Tuất</b> (1874). Lần thứ hai (<b>1882</b>, Hoàng Diệu tuẫn tiết; 1883 Ri-vi-e bị giết ở Cầu Giấy).",
   r"Hiệp ước <b>Hác-măng</b> (1883) và <b>Pa-tơ-nốt</b> (<b>6/6/1884</b>) chính thức công nhận quyền bảo hộ của Pháp, Việt Nam trở thành nước thuộc địa nửa phong kiến. Trách nhiệm để mất nước thuộc về triều Nguyễn do thiếu quyết tâm, đường lối sai lầm.",
  ], S(440, 132, tl([("1858", "Pháp đánh", "Đà Nẵng"), ("1862", "Hiệp ước", "Nhâm Tuất"), ("1867", "Mất 3 tỉnh", "miền Tây"), ("1873", "Cầu Giấy", "lần thứ nhất"), ("1883", "Hiệp ước", "Hác-măng"), ("1884", "Hiệp ước", "Pa-tơ-nốt")]), cap="Các mốc chính cuộc kháng chiến chống Pháp (1858 – 1884)"),
  [(r"Xác định nội dung các hiệp ước", r"Ghi nhớ hiệp ước – năm – nội dung chính (mất đất nào, thừa nhận gì) theo trình tự Nam Kì → Bắc Kì → cả nước.",
    [(r"Sắp xếp các hiệp ước theo thời gian và nêu hệ quả của hiệp ước cuối cùng: Hác-măng, Nhâm Tuất, Pa-tơ-nốt, Giáp Tuất.", [
      r"Nhâm Tuất (1862) → Giáp Tuất (1874) → Hác-măng (1883) → Pa-tơ-nốt (1884).",
      r"Hiệp ước Pa-tơ-nốt xác nhận Việt Nam chịu sự “bảo hộ” của Pháp trên toàn lãnh thổ.",
      r"Vậy với Hiệp ước Pa-tơ-nốt (1884), Việt Nam chính thức trở thành nước thuộc địa nửa phong kiến."])]),
  ]),
 U(r"Phong trào Cần vương và khởi nghĩa Yên Thế", [
   r"Đêm 4 rạng sáng 5/7/<b>1885</b>, phái chủ chiến do <b>Tôn Thất Thuyết</b> đứng đầu tấn công quân Pháp ở kinh thành Huế nhưng thất bại; ông đưa vua <b>Hàm Nghi</b> ra Tân Sở (Quảng Trị) và ngày 13/7/1885 nhân danh nhà vua ra <b>chiếu Cần vương</b> kêu gọi nhân dân giúp vua cứu nước.",
   r"Phong trào Cần vương (1885 – 1896) do văn thân, sĩ phu lãnh đạo, chia hai giai đoạn: 1885 – 1888 và 1888 – 1896. Các khởi nghĩa tiêu biểu: <b>Ba Đình</b> (1886 – 1887, Thanh Hóa, Phạm Bành, Đinh Công Tráng); <b>Bãi Sậy</b> (1883 – 1892, Hưng Yên, Nguyễn Thiện Thuật); <b>Hương Khê</b> (1885 – 1896, Hà Tĩnh, Phan Đình Phùng, Cao Thắng) – lớn nhất, kéo dài nhất.",
   r"<b>Khởi nghĩa Yên Thế</b> (1884 – 1913, Bắc Giang) do <b>Hoàng Hoa Thám</b> (Đề Thám) lãnh đạo, là cuộc khởi nghĩa nông dân tự phát, kéo dài gần 30 năm, không thuộc phong trào Cần vương.",
   r"Các phong trào thất bại do thiếu đường lối đúng đắn, lực lượng chênh lệch, nhưng thể hiện truyền thống yêu nước, ý chí kiên cường của nhân dân.",
  ], S(400, 112, table(10, 6, [["Khởi nghĩa", "Thời gian", "Lãnh đạo"], ["Ba Đình", "1886 – 1887", "Phạm Bành, Đinh Công Tráng"], ["Bãi Sậy", "1883 – 1892", "Nguyễn Thiện Thuật"], ["Hương Khê", "1885 – 1896", "Phan Đình Phùng"]], [100, 100, 180]), cap="Các khởi nghĩa tiêu biểu trong phong trào Cần vương"),
  [(r"Phân biệt khởi nghĩa Cần vương và khởi nghĩa nông dân", r"Xét mục tiêu (giúp vua cứu nước hay bảo vệ quê hương, cuộc sống), lực lượng lãnh đạo (sĩ phu hay nông dân), thời gian.",
    [(r"Vì sao khởi nghĩa Yên Thế không thuộc phong trào Cần vương?", [
      r"Khởi nghĩa Yên Thế bùng nổ năm 1884, trước khi có chiếu Cần vương (1885).",
      r"Lãnh đạo là nông dân (Đề Thám), mục tiêu bảo vệ cuộc sống, quê hương, không nhằm giúp vua khôi phục chế độ phong kiến.",
      r"Vậy Yên Thế là cuộc khởi nghĩa nông dân độc lập, không mang tư tưởng Cần vương."])]),
   (r"Tính thời gian tồn tại của khởi nghĩa", r"Lấy năm kết thúc trừ năm bắt đầu; so sánh độ dài.",
    [(r"Khởi nghĩa Hương Khê và khởi nghĩa Yên Thế mỗi cuộc kéo dài bao nhiêu năm?", [
      r"Hương Khê: $1896 - 1885 = 11$ năm.",
      r"Yên Thế: $1913 - 1884 = 29$ năm.",
      r"Vậy Hương Khê kéo dài 11 năm, Yên Thế kéo dài 29 năm (gần 30 năm)."])]),
  ]),
 U(r"Phong trào đề nghị cải cách ở Việt Nam nửa sau thế kỉ XIX", [
   r"<b>Bối cảnh</b>: đất nước khủng hoảng, Pháp đang xâm lược; một số quan lại, sĩ phu thức thời từng đi ra nước ngoài thấy cần học hỏi phương Tây để tự cường.",
   r"Tiêu biểu: <b>Nguyễn Trường Tộ</b> gửi lên triều đình nhiều bản điều trần (từ năm 1863) đề nghị chấn chỉnh bộ máy, mở rộng ngoại giao, phát triển công thương, cải cách giáo dục; <b>Nguyễn Lộ Trạch</b> dâng <i>Thời vụ sách</i>; Phạm Phú Thứ, Trần Đình Túc, Nguyễn Huy Tế, Đinh Văn Điền… đề nghị mở cửa biển, khai mỏ, khẩn hoang.",
   r"<b>Kết cục</b>: triều đình Nguyễn bảo thủ, cự tuyệt phần lớn các đề nghị, nên cải cách không được thực hiện.",
   r"<b>Ý nghĩa</b>: thể hiện lòng yêu nước, tư duy đổi mới, tấn công vào tư tưởng bảo thủ; là tiền đề cho phong trào duy tân đầu thế kỉ XX.",
  ], S(360, 120, tree("Đề nghị cải cách", [("Trường Tộ", "điều trần"), ("Lộ Trạch", "Thời vụ sách"), ("Phạm Phú Thứ", "mở cửa biển")]), cap="Một số nhà cải cách nửa sau thế kỉ XIX"),
  [(r"Đánh giá các đề nghị cải cách", r"Nêu nội dung → nhận xét tính tiến bộ → giải thích vì sao không thực hiện được.",
    [(r"Vì sao các đề nghị cải cách nửa sau thế kỉ XIX không được thực hiện?", [
      r"Các đề nghị còn lẻ tẻ, rời rạc, chưa xuất phát từ cơ sở bên trong của xã hội.",
      r"Triều đình Nguyễn bảo thủ, bất lực, sợ cải cách làm lung lay quyền lực.",
      r"Hoàn cảnh đất nước bị xâm lược, triều đình đang lo đối phó.",
      r"Vậy do hạn chế của chính các đề nghị và nhất là sự bảo thủ của triều Nguyễn nên cải cách không thành."])]),
  ]),
 U(r"Việt Nam đầu thế kỉ XX", [
   r"Pháp tiến hành <b>cuộc khai thác thuộc địa lần thứ nhất</b> (1897 – 1914) do Toàn quyền Pôn Đu-me khởi xướng: cướp đoạt ruộng đất, khai mỏ, xây đường sắt, thu thuế nặng. Xã hội xuất hiện giai cấp công nhân, tầng lớp tư sản, tiểu tư sản.",
   r"<b>Phan Bội Châu</b> chủ trương bạo động, dựa vào Nhật để đánh Pháp: lập <b>Duy tân hội</b> (1904), tổ chức <b>phong trào Đông du</b> (1905 – 1908) đưa thanh niên sang Nhật học; năm 1912 lập Việt Nam Quang phục hội.",
   r"<b>Phan Châu Trinh</b> chủ trương cải cách, nâng cao dân trí, dân quyền, dựa vào Pháp để chống phong kiến: cuộc <b>vận động Duy tân</b> ở Trung Kì (1906 – 1908), phong trào chống thuế (1908). <b>Đông Kinh nghĩa thục</b> (Hà Nội, 1907) mở trường dạy học, cổ vũ văn hóa mới.",
   r"Ngày <b>5/6/1911</b>, <b>Nguyễn Tất Thành</b> (sau là Hồ Chí Minh) rời bến cảng Nhà Rồng ra đi tìm đường cứu nước theo hướng mới.",
  ], S(360, 110, two("Phan Bội Châu", "bạo động, Đông du", "Phan Châu Trinh", "cải cách, Duy tân"), cap="Hai xu hướng cứu nước đầu thế kỉ XX"),
  [(r"So sánh hai xu hướng cứu nước", r"So sánh theo các tiêu chí: mục tiêu, phương pháp, chỗ dựa; nêu điểm giống và khác.",
    [(r"So sánh chủ trương cứu nước của Phan Bội Châu và Phan Châu Trinh.", [
      r"Giống: đều yêu nước, muốn giành độc lập và đưa đất nước phát triển theo con đường tư sản.",
      r"Phan Bội Châu: dùng bạo động vũ trang, dựa vào Nhật để đánh Pháp.",
      r"Phan Châu Trinh: cải cách, khai dân trí, chấn dân khí, hậu dân sinh, dựa vào Pháp để chống phong kiến.",
      r"Vậy cùng mục tiêu cứu nước nhưng hai ông khác nhau về phương pháp: bạo động (Phan Bội Châu) và cải cách (Phan Châu Trinh)."])]),
   (r"Giải thích hướng đi mới của Nguyễn Tất Thành", r"Xuất phát từ thất bại của các phong trào trước → hướng đi khác → ý nghĩa.",
    [(r"Vì sao Nguyễn Tất Thành quyết định sang phương Tây tìm đường cứu nước?", [
      r"Các phong trào theo hệ tư tưởng phong kiến và xu hướng dân chủ tư sản đầu thế kỉ XX đều thất bại.",
      r"Người muốn sang Pháp và các nước phương Tây xem họ làm thế nào, rồi trở về giúp đồng bào.",
      r"Vậy Nguyễn Tất Thành chọn hướng sang phương Tây để tìm hiểu tận gốc kẻ thù và tìm con đường cứu nước đúng đắn."])]),
  ]),
 ]),
# ===================== PHÂN MÔN ĐỊA LÍ =====================
CH(r"Địa lí – Chương 1. Vị trí địa lí, phạm vi lãnh thổ, địa hình và khoáng sản Việt Nam", [
  r"Vị trí địa lí, phạm vi lãnh thổ và ảnh hưởng tới tự nhiên Việt Nam.",
  r"Địa hình đồi núi chiếm phần lớn; các khu vực địa hình.",
  r"Khoáng sản Việt Nam phong phú, đa dạng; khai thác hợp lí.",
 ], [
 U(r"Vị trí địa lí và phạm vi lãnh thổ Việt Nam", [
   r"Việt Nam nằm ở rìa phía đông bán đảo Đông Dương, gần trung tâm Đông Nam Á; trong vùng <b>nội chí tuyến bán cầu Bắc</b>, khu vực <b>gió mùa châu Á</b>; vừa gắn với lục địa Á – Âu vừa tiếp giáp Biển Đông, thông ra Thái Bình Dương.",
   r"Hệ tọa độ phần đất liền: cực Bắc <b>23°23'B</b> (Lũng Cú), cực Nam <b>8°34'B</b> (Đất Mũi), cực Tây <b>102°09'Đ</b> (Sín Thầu), cực Đông <b>109°24'Đ</b> (Vạn Thạnh). Tên địa danh theo SGK; từ năm 2025 nhiều tỉnh đã được sắp xếp, sáp nhập.",
   r"<b>Phạm vi lãnh thổ</b> gồm vùng đất (diện tích hơn 331 nghìn $km^2$, biên giới đất liền dài khoảng 4 600 km với Trung Quốc, Lào, Cam-pu-chia), vùng biển (khoảng 1 triệu $km^2$, đường bờ biển dài khoảng 3 260 km) và vùng trời.",
   r"Lãnh thổ phần đất liền kéo dài theo chiều bắc – nam khoảng 15 vĩ độ (khoảng 1 650 km), nơi hẹp nhất theo chiều đông – tây (Quảng Bình) chưa đến 50 km.",
   r"<b>Ảnh hưởng</b>: khí hậu nhiệt đới ẩm gió mùa, thiên nhiên phân hóa đa dạng; sinh vật, khoáng sản phong phú; nhưng nhiều thiên tai (bão, lũ, hạn hán).",
  ], S(300, 255, vnmap(), cap="Lược đồ giản lược lãnh thổ Việt Nam và các điểm cực"),
  [(r"Tính số vĩ độ, kinh độ lãnh thổ trải dài", r"Lấy tọa độ cực Bắc trừ cực Nam (hoặc cực Đông trừ cực Tây); nhớ 1° = 60'.",
    [(r"Phần đất liền Việt Nam trải dài qua bao nhiêu vĩ độ và bao nhiêu kinh độ?", [
      r"Vĩ độ: $23^\circ 23' - 8^\circ 34' = 22^\circ 83' - 8^\circ 34' = 14^\circ 49'$, xấp xỉ 15 vĩ độ.",
      r"Kinh độ: $109^\circ 24' - 102^\circ 09' = 7^\circ 15'$, xấp xỉ 7 kinh độ.",
      r"Vậy phần đất liền trải dài gần 15 vĩ độ và hơn 7 kinh độ, lãnh thổ hẹp ngang, kéo dài theo chiều bắc – nam."])]),
   (r"Giải thích ảnh hưởng của vị trí địa lí", r"Gắn từng đặc điểm vị trí (vĩ độ, gió mùa, giáp biển) với một đặc điểm tự nhiên.",
    [(r"Vì sao khí hậu Việt Nam mang tính nhiệt đới ẩm gió mùa?", [
      r"Nằm trong vùng nội chí tuyến ⇒ nhận lượng nhiệt Mặt Trời lớn, nhiệt độ cao (tính nhiệt đới).",
      r"Giáp Biển Đông rộng lớn ⇒ nhận nhiều hơi ẩm, lượng mưa và độ ẩm lớn (tính ẩm).",
      r"Nằm trong khu vực gió mùa châu Á ⇒ chịu tác động của gió mùa mùa đông và gió mùa mùa hạ.",
      r"Vậy do vị trí nội chí tuyến, giáp biển và trong khu vực gió mùa nên khí hậu Việt Nam là nhiệt đới ẩm gió mùa."])]),
  ]),
 U(r"Địa hình Việt Nam", [
   r"<b>Đồi núi chiếm 3/4 diện tích</b> lãnh thổ phần đất liền, nhưng chủ yếu là <b>đồi núi thấp</b>: địa hình dưới 1 000 m chiếm khoảng 85%, núi cao trên 2 000 m chỉ khoảng 1%. Đỉnh Phan-xi-păng (dãy Hoàng Liên Sơn) cao 3 143 m, cao nhất Việt Nam.",
   r"Địa hình có hai hướng chính: <b>tây bắc – đông nam</b> (Tây Bắc, Trường Sơn Bắc) và <b>vòng cung</b> (Đông Bắc, Trường Sơn Nam). Địa hình thấp dần từ tây bắc xuống đông nam; mang tính nhiệt đới ẩm gió mùa (xâm thực mạnh ở đồi núi, bồi tụ nhanh ở đồng bằng) và chịu tác động mạnh của con người.",
   r"Các khu vực đồi núi: <b>Đông Bắc</b> (các cánh cung Sông Gâm, Ngân Sơn, Bắc Sơn, Đông Triều), <b>Tây Bắc</b> (cao nhất, từ sông Hồng đến sông Cả), <b>Trường Sơn Bắc</b> (từ sông Cả đến dãy Bạch Mã), <b>Trường Sơn Nam</b> (các cao nguyên badan xếp tầng: Kon Tum, Pleiku, Đắk Lắk, Lâm Viên, Di Linh…).",
   r"Đồng bằng: <b>đồng bằng sông Hồng</b> (khoảng 15 nghìn $km^2$, có hệ thống đê) và <b>đồng bằng sông Cửu Long</b> (khoảng 40 nghìn $km^2$, có mạng lưới kênh rạch chằng chịt); đồng bằng ven biển miền Trung hẹp ngang, bị chia cắt.",
  ], S(360, 150, bars(40, 120, 300, 90, [85, 14, 1], ["Dưới 1000 m", "1000 – 2000 m", "Trên 2000 m"], vmax=90, gap=24), T(180, 16, "Tỉ lệ diện tích theo độ cao (%)", "t sm"), cap="Đồi núi thấp chiếm ưu thế"),
  [(r"Xác định hướng địa hình và khu vực", r"Hướng tây bắc – đông nam: Tây Bắc, Trường Sơn Bắc; hướng vòng cung: Đông Bắc, Trường Sơn Nam.",
    [(r"Cho các dãy núi: Hoàng Liên Sơn, Ngân Sơn, Trường Sơn Bắc, Bắc Sơn. Xếp chúng theo hướng địa hình.", [
      r"Hoàng Liên Sơn (Tây Bắc) và Trường Sơn Bắc có hướng tây bắc – đông nam.",
      r"Ngân Sơn, Bắc Sơn là các cánh cung ở vùng Đông Bắc ⇒ hướng vòng cung.",
      r"Vậy hướng tây bắc – đông nam: Hoàng Liên Sơn, Trường Sơn Bắc; hướng vòng cung: Ngân Sơn, Bắc Sơn."])]),
   (r"So sánh hai đồng bằng lớn", r"So sánh diện tích, nguồn gốc, đặc điểm bề mặt (đê, kênh rạch, ô trũng), hướng khai thác.",
    [(r"Nêu điểm khác nhau giữa đồng bằng sông Hồng và đồng bằng sông Cửu Long.", [
      r"Diện tích: sông Hồng khoảng 15 nghìn $km^2$; sông Cửu Long khoảng 40 nghìn $km^2$, lớn gấp hơn 2,5 lần.",
      r"Đồng bằng sông Hồng có hệ thống đê ven sông, nhiều ô trũng không được bồi đắp hằng năm.",
      r"Đồng bằng sông Cửu Long không có đê lớn, mạng lưới kênh rạch chằng chịt, được bồi đắp thường xuyên, có vùng trũng Đồng Tháp Mười.",
      r"Vậy đồng bằng sông Cửu Long rộng hơn, thấp và có kênh rạch, còn đồng bằng sông Hồng có đê bao bọc."])]),
  ]),
 U(r"Khoáng sản Việt Nam", [
   r"Việt Nam có nguồn khoáng sản <b>phong phú, đa dạng</b>: đã phát hiện hơn 5 000 điểm quặng và tụ khoáng của hơn 60 loại khoáng sản; phần lớn có trữ lượng vừa và nhỏ, một số có trữ lượng lớn (than, dầu khí, bô-xít, đất hiếm, đá vôi).",
   r"Phân bố: <b>than</b> chủ yếu ở Quảng Ninh; <b>dầu mỏ, khí tự nhiên</b> ở thềm lục địa phía nam (bể Cửu Long, Nam Côn Sơn); <b>bô-xít</b> ở Tây Nguyên; <b>a-pa-tit</b> ở Lào Cai; <b>sắt</b> ở Thái Nguyên, Hà Tĩnh; <b>đá vôi</b> ở vùng núi phía bắc; <b>ti-tan</b> ven biển miền Trung.",
   r"Nguyên nhân đa dạng: lịch sử địa chất lâu dài, phức tạp; vị trí nơi giao nhau của hai vành đai sinh khoáng lớn (Thái Bình Dương và Địa Trung Hải).",
   r"Khoáng sản là tài nguyên <b>không tái tạo</b>; việc khai thác còn lãng phí, gây ô nhiễm ⇒ cần khai thác hợp lí, tiết kiệm, áp dụng công nghệ hiện đại, bảo vệ môi trường.",
  ], S(380, 136, table(10, 6, [["Khoáng sản", "Nơi phân bố chủ yếu"], ["Than", "Quảng Ninh"], ["Dầu mỏ, khí tự nhiên", "Thềm lục địa phía nam"], ["Bô-xít", "Tây Nguyên"], ["A-pa-tit", "Lào Cai"]], [150, 210]), cap="Một số khoáng sản chính và nơi phân bố"),
  [(r"Đề xuất biện pháp sử dụng hợp lí khoáng sản", r"Nêu thực trạng (khai thác bừa bãi, ô nhiễm) → biện pháp (pháp luật, công nghệ, tiết kiệm, hoàn nguyên môi trường).",
    [(r"Vì sao phải khai thác hợp lí và sử dụng tiết kiệm khoáng sản?", [
      r"Khoáng sản phải trải qua hàng triệu năm mới hình thành, là tài nguyên không thể tái tạo.",
      r"Nhiều mỏ có trữ lượng nhỏ, đang khai thác với công nghệ lạc hậu, gây lãng phí và ô nhiễm môi trường.",
      r"Vậy cần khai thác hợp lí, tiết kiệm để khoáng sản phục vụ lâu dài và bảo vệ môi trường."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 2. Đặc điểm khí hậu và thủy văn Việt Nam", [
  r"Khí hậu nhiệt đới ẩm gió mùa, phân hóa đa dạng.",
  r"Vẽ và phân tích biểu đồ khí hậu.",
  r"Sông ngòi, hồ đầm, nước ngầm; vai trò của tài nguyên khí hậu và nước; biến đổi khí hậu.",
 ], [
 U(r"Khí hậu Việt Nam", [
   r"<b>Tính nhiệt đới</b>: nhiệt độ trung bình năm trên $20^\circ C$ (trừ vùng núi cao); số giờ nắng 1 400 – 3 000 giờ/năm. <b>Tính ẩm</b>: lượng mưa trung bình năm 1 500 – 2 000 mm (sườn đón gió có thể 3 000 – 4 000 mm), độ ẩm không khí trên 80%.",
   r"<b>Gió mùa mùa đông</b> (tháng 11 – 4): gió hướng đông bắc, miền Bắc có mùa đông lạnh, đầu mùa khô, cuối mùa ẩm có mưa phùn; miền Nam chịu Tín phong, nóng và khô. <b>Gió mùa mùa hạ</b> (tháng 5 – 10): gió hướng tây nam, nóng ẩm, mưa nhiều; Bắc Trung Bộ có gió tây khô nóng (gió Lào).",
   r"<b>Phân hóa bắc – nam</b> lấy dãy <b>Bạch Mã</b> làm ranh giới: phía bắc khí hậu nhiệt đới có mùa đông lạnh; phía nam khí hậu cận xích đạo, nóng quanh năm, có mùa mưa và mùa khô rõ rệt.",
   r"<b>Phân hóa theo độ cao</b>: nhiệt đới gió mùa ở chân núi; cận nhiệt đới gió mùa trên núi; ôn đới gió mùa trên núi ở độ cao từ khoảng 2 600 m trở lên (chỉ có ở Hoàng Liên Sơn). Khí hậu còn phân hóa đông – tây do tác động của địa hình.",
  ], S(400, 112, table(10, 6, [["Gió mùa", "Thời gian", "Hướng", "Đặc điểm"], ["Mùa đông", "Tháng 11 – 4", "Đông bắc", "Lạnh, khô (miền Bắc)"], ["Mùa hạ", "Tháng 5 – 10", "Tây nam", "Nóng, ẩm, mưa nhiều"]], [80, 100, 70, 130]), cap="Hai mùa gió ở Việt Nam"),
  [(r"Giải thích sự phân hóa khí hậu", r"Xác định nhân tố (vĩ độ, gió mùa, địa hình, độ cao) gây ra sự khác biệt giữa hai khu vực.",
    [(r"Vì sao miền Bắc có mùa đông lạnh còn miền Nam nóng quanh năm?", [
      r"Miền Bắc ở vĩ độ cao hơn, lại chịu tác động trực tiếp của gió mùa đông bắc lạnh từ phương bắc tràn xuống.",
      r"Gió mùa đông bắc bị dãy Bạch Mã chặn lại, suy yếu khi xuống phía nam.",
      r"Miền Nam gần Xích đạo, nhận nhiều nhiệt, chủ yếu chịu Tín phong.",
      r"Vậy do vĩ độ và tác động của gió mùa đông bắc (bị dãy Bạch Mã chắn) nên miền Bắc có mùa đông lạnh, miền Nam nóng quanh năm."])]),
   (r"Tính nhiệt độ theo độ cao", r"Lên cao 100 m nhiệt độ giảm khoảng $0{,}6^\circ C$: lấy chênh lệch độ cao chia 100 rồi nhân 0,6.",
    [(r"Nhiệt độ trung bình năm ở chân núi (100 m) là $22^\circ C$. Tính nhiệt độ trung bình năm trên đỉnh Phan-xi-păng (3 143 m).", [
      r"Chênh lệch độ cao: $3\,143 - 100 = 3\,043$ m.",
      r"Nhiệt độ giảm: $3\,043 : 100 \times 0{,}6 \approx 18{,}3^\circ C$.",
      r"Nhiệt độ trên đỉnh: $22 - 18{,}3 = 3{,}7^\circ C$.",
      r"Vậy nhiệt độ trung bình năm trên đỉnh khoảng $3{,}7^\circ C$ (đây là ước tính theo quy luật giảm nhiệt)."])]),
  ]),
 U(r"Thực hành: Vẽ và phân tích biểu đồ khí hậu", [
   r"<b>Biểu đồ khí hậu</b> thể hiện nhiệt độ (đường, trục phải, °C) và lượng mưa (cột, trục trái, mm) của 12 tháng trong năm tại một trạm khí tượng.",
   r"<b>Cách vẽ</b>: kẻ hai trục tung và trục hoành chia 12 tháng; vẽ cột lượng mưa trước, sau đó chấm các điểm nhiệt độ ở giữa mỗi tháng và nối thành đường; ghi tên biểu đồ, chú giải.",
   r"<b>Cách phân tích</b>: nhiệt độ trung bình năm = tổng nhiệt độ 12 tháng : 12; biên độ nhiệt năm = nhiệt độ tháng cao nhất − tháng thấp nhất; tổng lượng mưa năm = tổng 12 tháng; <b>mùa mưa</b> gồm các tháng liên tục có lượng mưa trên 100 mm.",
   r"Hà Nội: tháng nóng nhất (tháng 7) khoảng $28{,}9^\circ C$, lạnh nhất (tháng 1) khoảng $16{,}4^\circ C$; mưa nhiều nhất tháng 8 (khoảng 318 mm), mùa mưa từ tháng 5 đến tháng 10.",
  ], S(400, 225, climate(), cap="Biểu đồ nhiệt độ và lượng mưa của Hà Nội"),
  [(r"Tính các chỉ số khí hậu", r"Biên độ nhiệt = cao nhất − thấp nhất; mùa mưa: các tháng liên tục có lượng mưa trên 100 mm.",
    [(r"Ở Hà Nội, nhiệt độ tháng 1 là $16{,}4^\circ C$, tháng 7 là $28{,}9^\circ C$; lượng mưa các tháng 5 đến 10 lần lượt là 188,5; 239,9; 288,2; 318,0; 265,4; 130,7 mm, các tháng còn lại đều dưới 100 mm. Tính biên độ nhiệt năm và xác định mùa mưa.", [
      r"Biên độ nhiệt năm: $28{,}9 - 16{,}4 = 12{,}5^\circ C$.",
      r"Các tháng 5 – 10 đều có lượng mưa trên 100 mm, các tháng khác dưới 100 mm.",
      r"Lượng mưa mùa mưa: $188{,}5 + 239{,}9 + 288{,}2 + 318{,}0 + 265{,}4 + 130{,}7 = 1\,430{,}7$ mm.",
      r"Vậy biên độ nhiệt năm của Hà Nội là $12{,}5^\circ C$; mùa mưa từ tháng 5 đến tháng 10, lượng mưa khoảng 1 430,7 mm."])]),
  ]),
 U(r"Thủy văn Việt Nam", [
   r"Mạng lưới sông ngòi <b>dày đặc</b>: có 2 360 con sông dài trên 10 km, trong đó 93% là sông nhỏ và ngắn. Các hệ thống sông lớn: sông Hồng, Thái Bình, Mã, Cả, Thu Bồn, Đà Rằng, Đồng Nai, Mê Công (Cửu Long)…",
   r"Sông chảy theo hai hướng chính: <b>tây bắc – đông nam</b> (sông Hồng, sông Đà…) và <b>vòng cung</b> (sông Gâm, sông Lô, sông Cầu…). Sông nhiều nước, giàu phù sa (tổng lượng nước khoảng 839 tỉ $m^3$/năm; phần lớn từ ngoài lãnh thổ chảy vào).",
   r"Chế độ nước theo mùa: <b>mùa lũ</b> và <b>mùa cạn</b> rõ rệt, phù hợp mùa mưa – khô. Sông ở Bắc Bộ lũ khoảng tháng 6 – 10; sông Trung Bộ lũ muộn (tháng 9 – 12) lên nhanh, xuống nhanh; sông Cửu Long lũ tháng 7 – 11, điều hòa nhờ Biển Hồ (Cam-pu-chia).",
   r"<b>Hồ, đầm</b>: hồ tự nhiên (Hồ Tây, Ba Bể), hồ nhân tạo (Hòa Bình, Trị An, Thác Bà), đầm phá (Tam Giang – Cầu Hai). <b>Nước ngầm</b> khá phong phú nhưng đang bị khai thác quá mức và ô nhiễm ở một số nơi.",
  ], S(400, 112, table(10, 6, [["Khu vực sông", "Mùa lũ", "Đặc điểm"], ["Bắc Bộ", "Tháng 6 – 10", "Lũ lớn, thất thường"], ["Trung Bộ", "Tháng 9 – 12", "Lên nhanh, xuống nhanh"], ["Nam Bộ (Cửu Long)", "Tháng 7 – 11", "Lũ điều hòa hơn"]], [130, 100, 150]), cap="Mùa lũ của sông ngòi các khu vực"),
  [(r"Giải thích đặc điểm sông ngòi", r"Gắn đặc điểm sông với nhân tố: địa hình (hướng, độ dốc), khí hậu (mưa nhiều, theo mùa), hình dạng lãnh thổ.",
    [(r"Vì sao sông ngòi nước ta phần lớn nhỏ, ngắn và dốc?", [
      r"Lãnh thổ hẹp ngang, kéo dài, nhất là ở miền Trung ⇒ sông không có đủ chiều dài.",
      r"Đồi núi lan sát biển, địa hình dốc ⇒ sông chảy xiết.",
      r"Vậy do lãnh thổ hẹp ngang và địa hình đồi núi sát biển nên phần lớn sông ngòi nước ta nhỏ, ngắn, dốc."])]),
  ]),
 U(r"Vai trò của tài nguyên khí hậu, nước và biến đổi khí hậu", [
   r"<b>Vai trò của khí hậu</b>: nguồn nhiệt ẩm dồi dào giúp cây trồng phát triển quanh năm, thâm canh, xen canh nhiều vụ; khí hậu phân hóa cho phép trồng cả cây nhiệt đới, cận nhiệt và ôn đới; thuận lợi cho du lịch (Sa Pa, Đà Lạt, biển).",
   r"<b>Vai trò của sông, hồ</b>: cung cấp nước cho sản xuất, sinh hoạt; thủy điện; giao thông đường thủy; nuôi trồng, đánh bắt thủy sản; du lịch. Sông bồi đắp phù sa cho đồng bằng.",
   r"<b>Biến đổi khí hậu ở Việt Nam</b>: nhiệt độ trung bình năm có xu hướng tăng; lượng mưa thay đổi thất thường; thiên tai (bão mạnh, lũ quét, hạn hán, xâm nhập mặn) gia tăng về cường độ; nước biển dâng đe dọa đồng bằng sông Cửu Long, sông Hồng.",
   r"<b>Giải pháp</b>: giảm nhẹ (tiết kiệm năng lượng, dùng năng lượng tái tạo, trồng rừng) và thích ứng (chuyển đổi cơ cấu cây trồng, xây công trình phòng chống thiên tai, sử dụng nước tiết kiệm).",
  ], S(360, 100, boxes([("Khí nhà kính", "tăng"), ("Nóng lên", "toàn cầu"), ("Thiên tai", "nước biển dâng")], y=26, w=108), cap="Chuỗi nguyên nhân – hậu quả của biến đổi khí hậu"),
  [(r"Nêu tác động của biến đổi khí hậu và biện pháp ứng phó", r"Trình bày tác động tới khí hậu, thủy văn → hậu quả cho sản xuất, đời sống → biện pháp giảm nhẹ và thích ứng.",
    [(r"Biến đổi khí hậu tác động như thế nào tới đồng bằng sông Cửu Long? Nêu biện pháp thích ứng.", [
      r"Nước biển dâng làm ngập vùng thấp ven biển, xâm nhập mặn vào sâu nội đồng trong mùa khô.",
      r"Hạn hán, thiếu nước ngọt làm giảm năng suất lúa, ảnh hưởng nuôi trồng thủy sản và sinh hoạt.",
      r"Biện pháp: chuyển đổi sang giống lúa chịu mặn, mô hình lúa – tôm; xây cống ngăn mặn, trữ nước ngọt; trồng rừng ngập mặn ven biển.",
      r"Vậy biến đổi khí hậu gây ngập, mặn, hạn cho đồng bằng sông Cửu Long; cần thích ứng bằng thay đổi sản xuất và xây dựng công trình."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 3. Đặc điểm thổ nhưỡng và sinh vật Việt Nam", [
  r"Ba nhóm đất chính: feralit, phù sa, mùn núi cao; vấn đề thoái hóa đất.",
  r"Sự đa dạng của sinh vật Việt Nam và bảo tồn đa dạng sinh học.",
 ], [
 U(r"Thổ nhưỡng Việt Nam", [
   r"Đất Việt Nam đa dạng, gồm ba nhóm chính: <b>nhóm đất feralit</b> (khoảng 65% diện tích đất tự nhiên), <b>nhóm đất phù sa</b> (khoảng 24%), <b>nhóm đất mùn núi cao</b> (khoảng 11%).",
   r"<b>Đất feralit</b> hình thành ở vùng đồi núi thấp, có màu đỏ vàng do tích tụ ô-xít sắt, nhôm; chua, nghèo mùn, nhiều sét. Feralit trên đá badan (Tây Nguyên, Đông Nam Bộ) tơi xốp, giàu dinh dưỡng, thích hợp trồng cây công nghiệp lâu năm (cà phê, cao su, hồ tiêu).",
   r"<b>Đất phù sa</b> tập trung ở các đồng bằng, tơi xốp, ít chua, giàu dinh dưỡng, thích hợp trồng lúa, hoa màu, cây ăn quả; ở ven biển có đất mặn, đất phèn. <b>Đất mùn núi cao</b> ở độ cao trên khoảng 1 600 – 1 700 m, chủ yếu dưới rừng, cần được bảo vệ.",
   r"<b>Thoái hóa đất</b>: xói mòn, rửa trôi ở đồi núi; nhiễm mặn, nhiễm phèn ở đồng bằng ven biển; ô nhiễm do hóa chất. Biện pháp: trồng rừng, làm ruộng bậc thang, canh tác hợp lí, bón phân hữu cơ.",
  ], S(360, 150, bars(50, 120, 260, 90, [65, 24, 11], ["Feralit", "Phù sa", "Mùn núi cao"], vmax=70, gap=30), T(180, 16, "Tỉ lệ diện tích các nhóm đất (%)", "t sm"), cap="Cơ cấu các nhóm đất chính"),
  [(r"Tính diện tích theo tỉ lệ", r"Diện tích nhóm đất $=$ tổng diện tích $\times$ tỉ lệ phần trăm : 100.",
    [(r"Diện tích đất tự nhiên của Việt Nam khoảng 331 nghìn $km^2$. Tính gần đúng diện tích nhóm đất feralit (chiếm 65%).", [
      r"Diện tích đất feralit $= 331 \times 65 : 100 \approx 215{,}2$ nghìn $km^2$.",
      r"Làm tròn: khoảng 215 nghìn $km^2$.",
      r"Vậy nhóm đất feralit có diện tích khoảng 215 nghìn $km^2$, lớn nhất trong ba nhóm đất."])]),
   (r"Liên hệ loại đất với cây trồng", r"Xác định tính chất đất (chua, tơi xốp, giàu dinh dưỡng) và nơi phân bố → cây trồng phù hợp.",
    [(r"Vì sao Tây Nguyên trở thành vùng trồng cà phê lớn nhất nước ta?", [
      r"Tây Nguyên có diện tích lớn đất feralit trên đá badan, tầng đất dày, tơi xốp, giàu dinh dưỡng.",
      r"Khí hậu cận xích đạo, có mùa khô thuận lợi cho phơi sấy, bảo quản.",
      r"Vậy nhờ đất badan màu mỡ và khí hậu thích hợp, Tây Nguyên là vùng trồng cà phê lớn nhất nước ta."])]),
  ]),
 U(r"Sinh vật Việt Nam", [
   r"Sinh vật Việt Nam rất <b>đa dạng</b>: đa dạng về <b>thành phần loài</b> (hàng chục nghìn loài thực vật và động vật, nhiều loài đặc hữu như sao la, mang lớn), đa dạng về <b>nguồn gen</b> và đa dạng về <b>hệ sinh thái</b>.",
   r"Các hệ sinh thái: trên cạn (rừng nhiệt đới thường xanh, rừng thưa, rừng lá kim, rừng trên núi đá vôi…); dưới nước (rừng ngập mặn, rạn san hô, đầm phá, sông hồ); hệ sinh thái nông nghiệp do con người tạo ra.",
   r"<b>Suy giảm đa dạng sinh học</b>: do phá rừng, khai thác quá mức, săn bắt động vật hoang dã, ô nhiễm môi trường, biến đổi khí hậu. Nhiều loài có nguy cơ tuyệt chủng được ghi vào Sách đỏ Việt Nam.",
   r"<b>Bảo tồn</b>: xây dựng hệ thống vườn quốc gia (Cúc Phương – vườn quốc gia đầu tiên, Cát Tiên, Phong Nha – Kẻ Bàng, Bạch Mã…), khu bảo tồn thiên nhiên; trồng rừng; ban hành Luật Đa dạng sinh học; nâng cao ý thức người dân.",
  ], S(360, 120, tree("Đa dạng sinh học", [("Loài", "sao la, mang lớn"), ("Nguồn gen", "giống bản địa"), ("Hệ sinh thái", "rừng, san hô")]), cap="Ba biểu hiện của đa dạng sinh học"),
  [(r"Đề xuất biện pháp bảo vệ đa dạng sinh học", r"Nêu nguyên nhân suy giảm → biện pháp tương ứng (của Nhà nước, cộng đồng, học sinh).",
    [(r"Nêu nguyên nhân làm suy giảm đa dạng sinh học ở nước ta và ba việc học sinh có thể làm để góp phần bảo vệ.", [
      r"Nguyên nhân: phá rừng, săn bắt và buôn bán động vật hoang dã, ô nhiễm môi trường, biến đổi khí hậu.",
      r"Học sinh: không mua bán, sử dụng sản phẩm từ động vật hoang dã; tham gia trồng và bảo vệ cây xanh.",
      r"Tuyên truyền cho người thân về bảo vệ rừng, giữ vệ sinh môi trường, không xả rác ra sông, biển.",
      r"Vậy suy giảm đa dạng sinh học chủ yếu do con người, mỗi học sinh có thể góp phần bảo vệ bằng những việc làm cụ thể."])]),
  ]),
 ]),
CH(r"Địa lí – Chương 4. Biển đảo Việt Nam", [
  r"Biển Đông, các vùng biển của Việt Nam theo Luật Biển Việt Nam (2012) và Công ước Liên hợp quốc về Luật Biển (1982).",
  r"Môi trường và tài nguyên biển đảo; bảo vệ chủ quyền biển đảo.",
 ], [
 U(r"Vùng biển và chủ quyền biển đảo Việt Nam", [
   r"<b>Biển Đông</b> có diện tích khoảng 3,44 triệu $km^2$, là biển tương đối kín, nằm trong vùng nhiệt đới gió mùa. Vùng biển Việt Nam rộng khoảng 1 triệu $km^2$, có hàng nghìn đảo lớn nhỏ, trong đó có quần đảo <b>Hoàng Sa</b> (thành phố Đà Nẵng) và quần đảo <b>Trường Sa</b> (tỉnh Khánh Hòa).",
   r"Theo Luật Biển Việt Nam (2012), vùng biển gồm: <b>nội thủy</b> (phía trong đường cơ sở); <b>lãnh hải</b> rộng 12 hải lí tính từ đường cơ sở; <b>vùng tiếp giáp lãnh hải</b> rộng 12 hải lí phía ngoài lãnh hải; <b>vùng đặc quyền kinh tế</b> rộng 200 hải lí tính từ đường cơ sở; <b>thềm lục địa</b> là đáy biển và lòng đất dưới đáy biển kéo dài tự nhiên của lục địa.",
   r"1 hải lí $= 1\,852$ m. Nội thủy và lãnh hải thuộc chủ quyền đầy đủ như trên đất liền; ở vùng đặc quyền kinh tế và thềm lục địa, Việt Nam có quyền chủ quyền về thăm dò, khai thác tài nguyên.",
   r"<b>Bảo vệ chủ quyền</b>: Việt Nam có đầy đủ bằng chứng lịch sử và pháp lí về chủ quyền đối với Hoàng Sa, Trường Sa; chủ trương giải quyết tranh chấp bằng biện pháp hòa bình, trên cơ sở luật pháp quốc tế.",
  ], S(420, 170, seazones(), cap="Sơ đồ các vùng biển (không theo tỉ lệ)"),
  [(r"Đổi hải lí sang ki-lô-mét", r"Nhân số hải lí với 1 852 m rồi đổi ra km (chia 1 000).",
    [(r"Tính chiều rộng của lãnh hải và vùng đặc quyền kinh tế (tính từ đường cơ sở) ra km.", [
      r"Lãnh hải: $12 \times 1\,852 = 22\,224$ m $\approx 22{,}2$ km.",
      r"Vùng đặc quyền kinh tế: $200 \times 1\,852 = 370\,400$ m $\approx 370{,}4$ km.",
      r"Vậy lãnh hải rộng khoảng 22,2 km, vùng đặc quyền kinh tế rộng khoảng 370,4 km tính từ đường cơ sở."])]),
   (r"Xác định vùng biển chứa một địa điểm", r"So sánh khoảng cách từ đường cơ sở với các mốc 12, 24, 200 hải lí.",
    [(r"Một tàu cá ở cách đường cơ sở 18 hải lí. Tàu đang ở vùng biển nào?", [
      r"Lãnh hải từ 0 đến 12 hải lí; vùng tiếp giáp lãnh hải từ 12 đến 24 hải lí.",
      r"18 hải lí lớn hơn 12 nhưng nhỏ hơn 24.",
      r"Vậy tàu đang ở vùng tiếp giáp lãnh hải (cũng thuộc vùng đặc quyền kinh tế) của Việt Nam."])]),
  ]),
 U(r"Môi trường và tài nguyên biển đảo", [
   r"<b>Tài nguyên sinh vật</b>: khoảng 2 000 loài cá, nhiều loài tôm, mực, rong biển; có rạn san hô, rừng ngập mặn, yến sào. <b>Khoáng sản</b>: dầu mỏ, khí tự nhiên ở thềm lục địa; cát trắng, ti-tan; muối (Sa Huỳnh, Cà Ná…).",
   r"<b>Tài nguyên du lịch</b>: nhiều bãi biển đẹp (Hạ Long, Nha Trang, Phú Quốc…), vịnh, đảo. <b>Giao thông</b>: Biển Đông nằm trên tuyến hàng hải quốc tế quan trọng, có nhiều vũng vịnh xây cảng nước sâu.",
   r"<b>Môi trường</b>: nhìn chung còn khá tốt, nhưng một số nơi bị ô nhiễm do rác thải nhựa, chất thải công nghiệp, sinh hoạt, sự cố tràn dầu; nguồn lợi hải sản ven bờ suy giảm do khai thác quá mức, dùng chất nổ, lưới mắt nhỏ.",
   r"<b>Bảo vệ</b>: khai thác hợp lí, bảo vệ rừng ngập mặn và rạn san hô, xử lí chất thải, xây dựng khu bảo tồn biển; phát triển tổng hợp kinh tế biển gắn với bảo vệ chủ quyền.",
  ], S(360, 120, tree("Tài nguyên biển", [("Sinh vật", "cá, tôm, san hô"), ("Khoáng sản", "dầu khí, muối"), ("Du lịch", "bãi biển, vịnh")]), cap="Các nhóm tài nguyên biển đảo"),
  [(r"Liên hệ tài nguyên với ngành kinh tế biển", r"Ứng với mỗi tài nguyên nêu ngành khai thác, rồi chỉ ra vấn đề môi trường cần lưu ý.",
    [(r"Kể tên các ngành kinh tế biển phát triển dựa vào tài nguyên biển đảo nước ta.", [
      r"Tài nguyên sinh vật ⇒ khai thác, nuôi trồng và chế biến hải sản.",
      r"Dầu khí, muối, cát ⇒ khai thác khoáng sản biển.",
      r"Bãi biển, đảo ⇒ du lịch biển đảo; vũng vịnh, vị trí trên tuyến hàng hải ⇒ giao thông vận tải biển.",
      r"Vậy nước ta có thể phát triển tổng hợp bốn ngành: thủy sản, khoáng sản biển, du lịch biển đảo và giao thông vận tải biển."])]),
  ]),
 ]),
CH(r"Chủ đề chung. Văn minh châu thổ sông Hồng và sông Cửu Long", [
  r"Quá trình hình thành, phát triển của nền văn minh ở hai châu thổ lớn.",
  r"Mối quan hệ giữa con người với sông nước: trị thủy, khai hoang, đào kênh.",
 ], [
 U(r"Văn minh châu thổ sông Hồng và sông Cửu Long", [
   r"<b>Châu thổ sông Hồng</b> là cái nôi của nền văn minh Văn Lang – Âu Lạc (văn hóa Đông Sơn), gắn với nghề trồng lúa nước. Để chống lũ, người Việt sớm đắp đê; năm 1108 nhà Lý đắp đê Cơ Xá; nhà Trần đặt chức Hà đê sứ (1248) chuyên trông coi đê điều.",
   r"<b>Châu thổ sông Cửu Long</b> từng là nơi phát triển văn hóa Óc Eo (vương quốc Phù Nam, thế kỉ I – VII). Từ thế kỉ XVII, người Việt cùng người Khơ-me, Hoa, Chăm khai phá, lập làng; nhà Nguyễn cho đào kênh Thoại Hà (1818), kênh Vĩnh Tế (1819 – 1824).",
   r"<b>Đặc điểm cư trú</b>: ở sông Hồng làng xóm tập trung trên đất cao, có lũy tre, đình làng; ở Cửu Long nhà cửa trải dài theo bờ sông, kênh rạch, giao thông chủ yếu bằng ghe, xuồng; chợ nổi, miệt vườn.",
   r"<b>Ý nghĩa</b>: hai châu thổ là vựa lúa lớn nhất cả nước, nơi hình thành và lưu giữ nhiều giá trị văn hóa đặc sắc; hiện nay đứng trước thách thức của biến đổi khí hậu, sụt lún, xâm nhập mặn.",
  ], S(360, 110, two("Sông Hồng", "đê điều, xóm làng", "Sông Cửu Long", "kênh rạch, chợ nổi"), cap="Hai nền văn minh châu thổ"),
  [(r"So sánh cách con người thích ứng với sông nước", r"So sánh theo tiêu chí: biện pháp trị thủy, kiểu cư trú, phương tiện đi lại, hoạt động kinh tế.",
    [(r"Vì sao người dân châu thổ sông Hồng đắp đê, còn người dân châu thổ sông Cửu Long chủ yếu đào kênh, “sống chung với lũ”?", [
      r"Sông Hồng có lũ lên nhanh, lớn và thất thường ⇒ phải đắp đê để bảo vệ làng xóm, mùa màng.",
      r"Sông Cửu Long có lũ điều hòa nhờ Biển Hồ, mang phù sa và thủy sản ⇒ người dân đào kênh dẫn nước, thoát phèn, đi lại, tận dụng mùa nước nổi.",
      r"Vậy do chế độ nước khác nhau mà cư dân hai châu thổ có cách thích ứng khác nhau: đắp đê ở sông Hồng, đào kênh và sống chung với lũ ở Cửu Long."])]),
  ]),
 ]),
]

G = {"8": G8}
