# Sổ tay Khoa học tự nhiên 6 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Khoa học tự nhiên"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

# hình: cốc, nhiệt kế, lò xo...
def thermo(x, y, h, lv, lab):
    return R(x - 6, y, 12, h, "s", 6) + C(x, y + h + 8, 11, "s f1") + R(x - 3, y + h - lv, 6, lv + 6, "s f1") + T(x, y - 8, lab, "t sm a")

G6 = [
CH(r"Mở đầu. Giới thiệu về Khoa học tự nhiên", [
  r"Khoa học tự nhiên nghiên cứu các <b>sự vật, hiện tượng tự nhiên</b>; gồm các lĩnh vực chính: Vật lí, Hoá học, Sinh học, Khoa học Trái Đất, Thiên văn học.",
  r"Làm việc trong phòng thực hành phải tuân thủ <b>quy định an toàn</b> và nhận biết các <b>kí hiệu cảnh báo</b>.",
 ], [
 U(r"Giới thiệu về Khoa học tự nhiên. Vật sống và vật không sống", [
   r"<b>Khoa học tự nhiên</b> là ngành khoa học nghiên cứu về các sự vật, hiện tượng, quy luật tự nhiên và ảnh hưởng của chúng đến đời sống con người, môi trường.",
   r"Các lĩnh vực chính: <b>Vật lí</b> (vật chất, năng lượng, chuyển động), <b>Hoá học</b> (chất và sự biến đổi chất), <b>Sinh học</b> (vật sống), <b>Khoa học Trái Đất</b>, <b>Thiên văn học</b>.",
   r"<b>Vật sống</b> có các biểu hiện sống: trao đổi chất, lớn lên, sinh sản, cảm ứng, vận động. <b>Vật không sống</b> không có các biểu hiện đó.",
   r"Vai trò của KHTN: nâng cao hiểu biết, ứng dụng công nghệ, chăm sóc sức khoẻ, bảo vệ môi trường, phát triển bền vững.",
  ], S(360, 120, R(20, 20, 150, 80, "s f1", 10), T(95, 45, "Vật sống", "t b a"), T(95, 68, "lớn lên · sinh sản", "t sm"), T(95, 86, "trao đổi chất · cảm ứng", "t sm"),
      R(190, 20, 150, 80, "s", 10), T(265, 45, "Vật không sống", "t b"), T(265, 72, "không có biểu hiện sống", "t sm"), cap="Phân biệt vật sống và vật không sống"),
  [(r"Xác định lĩnh vực của KHTN", r"Xác định đối tượng mà hoạt động nghiên cứu: chất (Hoá), vật sống (Sinh), lực – chuyển động – năng lượng (Lí), Trái Đất (KH Trái Đất), các thiên thể (Thiên văn).",
    [(r"Các hoạt động sau thuộc lĩnh vực nào: a) Tìm hiểu vì sao lá cây có màu xanh; b) Nghiên cứu sự đông đặc của nước; c) Quan sát chuyển động của Mặt Trăng?", [
      r"#a) Màu xanh của lá cây",
      r"Đối tượng là lá cây — một bộ phận của vật sống ⇒ lĩnh vực Sinh học.",
      r"#b) Sự đông đặc của nước",
      r"Đối tượng là sự chuyển thể của chất (lỏng → rắn), không tạo chất mới ⇒ lĩnh vực Vật lí (một số tài liệu xếp vào tính chất của chất – Hoá học).",
      r"#c) Chuyển động của Mặt Trăng",
      r"Đối tượng là thiên thể trên bầu trời ⇒ lĩnh vực Thiên văn học.",
      r"Vậy a) Sinh học; b) Vật lí; c) Thiên văn học."])]),
   (r"Phân biệt vật sống, vật không sống", r"Kiểm tra lần lượt các biểu hiện sống: trao đổi chất, lớn lên, sinh sản, cảm ứng. Có đủ ⇒ vật sống.",
    [(r"Trong các vật: con mèo, cây bàng, hòn đá, chiếc xe đạp, vật nào là vật sống? Giải thích.", [
      r"Xét con mèo: ăn uống, thải chất (trao đổi chất), lớn lên, đẻ con, phản ứng khi bị chạm ⇒ vật sống.",
      r"Xét cây bàng: hút nước, quang hợp, lớn lên, ra hoa kết quả ⇒ vật sống.",
      r"Hòn đá, xe đạp: không trao đổi chất, không lớn lên, không sinh sản ⇒ vật không sống (xe đạp chuyển động nhờ người đạp, không tự vận động).",
      r"Vậy con mèo và cây bàng là vật sống; hòn đá và xe đạp là vật không sống."])]),
  ]),
 U(r"An toàn trong phòng thực hành. Sử dụng kính lúp, kính hiển vi", [
   r"Quy định an toàn: mặc trang phục gọn gàng, đeo kính, găng tay khi cần; không ăn uống, đùa nghịch; chỉ làm thí nghiệm khi có giáo viên hướng dẫn; báo ngay khi có sự cố.",
   r"Kí hiệu cảnh báo: <b>hình tam giác viền đen nền vàng</b> — cảnh báo nguy hiểm; <b>hình tròn viền đỏ</b> — cấm; <b>hình tròn nền xanh</b> — bắt buộc thực hiện.",
   r"<b>Kính lúp</b> phóng to ảnh khoảng 3 – 20 lần: đặt kính gần vật, mắt nhìn qua mặt kính, điều chỉnh khoảng cách cho đến khi thấy rõ.",
   r"<b>Kính hiển vi quang học</b> phóng to 40 – 3 000 lần; độ phóng đại = độ phóng đại thị kính × độ phóng đại vật kính.",
  ], S(360, 120, P([(40, 95), (90, 15), (140, 95)], "s f1"), T(90, 80, "!", "t b"), T(90, 112, "cảnh báo", "t sm"),
      C(190, 55, 38, "s"), L(163, 82, 217, 28, "s a"), T(190, 112, "cấm", "t sm a"), C(290, 55, 38, "s f2"), T(290, 60, "bắt buộc", "t sm"), cap="Ba nhóm kí hiệu an toàn"),
  [(r"Tính độ phóng đại của kính hiển vi", r"Độ phóng đại = (số ghi trên thị kính) × (số ghi trên vật kính).",
    [(r"Thị kính ghi 10x, vật kính ghi 40x. Ảnh của tế bào được phóng to bao nhiêu lần?", [
      r"Độ phóng đại của thị kính: 10 lần; của vật kính: 40 lần.",
      r"Độ phóng đại của kính hiển vi bằng tích hai độ phóng đại: $10\cdot40=400$.",
      r"Vậy ảnh được phóng to $400$ lần."])]),
   (r"Xử lí tình huống an toàn", r"Xác định nguy cơ (cháy, hoá chất, vỡ dụng cụ) → làm ngay việc an toàn nhất → báo giáo viên.",
    [(r"Khi làm thí nghiệm, em lỡ làm đổ axit ra tay. Em cần làm gì?", [
      r"Không chà xát, không lau bằng tay khác để tránh lan rộng.",
      r"Rửa ngay vùng da dính axit dưới vòi nước sạch nhiều lần.",
      r"Báo ngay cho giáo viên để được xử lí tiếp (có thể dùng dung dịch $\mathrm{NaHCO_3}$ loãng theo hướng dẫn).",
      r"Vậy cần rửa ngay bằng nhiều nước sạch và báo giáo viên."])]),
  ]),
 ]),
CH(r"Chương I. Các phép đo", [
  r"Đo một đại lượng là so sánh nó với một đại lượng cùng loại được chọn làm <b>đơn vị</b>.",
  r"Đơn vị hợp pháp: chiều dài – mét (m), khối lượng – kilôgam (kg), thời gian – giây (s), nhiệt độ – độ C (°C) hoặc kelvin (K).",
  r"Các bước đo chung: <b>ước lượng</b> → <b>chọn dụng cụ</b> (GHĐ, ĐCNN phù hợp) → <b>đặt dụng cụ đúng</b> → <b>đọc và ghi kết quả</b>.",
 ], [
 U(r"Đo chiều dài", [
   r"Đơn vị chiều dài là mét (m): $1\ \mathrm{km}=1000\ \mathrm m$; $1\ \mathrm m=10\ \mathrm{dm}=100\ \mathrm{cm}=1000\ \mathrm{mm}$.",
   r"<b>Giới hạn đo (GHĐ)</b> là độ dài lớn nhất ghi trên thước; <b>độ chia nhỏ nhất (ĐCNN)</b> là độ dài giữa hai vạch chia liên tiếp.",
   r"Cách đo: đặt thước dọc theo vật, một đầu vật ngang vạch số 0; mắt nhìn vuông góc với thước tại đầu kia của vật; đọc theo vạch gần nhất.",
  ], S(360, 100, R(20, 40, 320, 34, "s f1"), *[L(30 + i * 30, 40, 30 + i * 30, 56 if i % 2 == 0 else 50, "s") for i in range(11)], *[T(30 + i * 60, 90, str(i), "t sm") for i in range(6)],
      R(30, 18, 210, 14, "s f2"), T(135, 14, "vật dài 3,5 cm", "t sm a"), cap="Đặt vật sát vạch số 0 rồi đọc vạch ở đầu kia"),
  [(r"Xác định GHĐ, ĐCNN của thước", r"GHĐ = số lớn nhất ghi trên thước. ĐCNN = (khoảng giữa hai số liền nhau) : (số khoảng chia giữa chúng).",
    [(r"Một thước có số lớn nhất là 30 cm; giữa vạch số 1 và vạch số 2 có 10 khoảng chia. Tìm GHĐ và ĐCNN.", [
      r"GHĐ là số lớn nhất ghi trên thước: $30$ cm.",
      r"Khoảng giữa vạch 1 và vạch 2 là $1$ cm, được chia thành 10 khoảng bằng nhau.",
      r"ĐCNN $=1:10=0{,}1$ cm $=1$ mm.",
      r"Vậy GHĐ $=30$ cm, ĐCNN $=1$ mm."])]),
   (r"Chọn thước phù hợp", r"Chọn thước có GHĐ lớn hơn (gần) độ dài cần đo để đo một lần; ĐCNN càng nhỏ thì kết quả càng chính xác.",
    [(r"Để đo chiều dài lớp học (khoảng 8 m), nên dùng thước nào: thước kẻ 30 cm, thước dây 10 m, thước cuộn 2 m?", [
      r"Ước lượng độ dài cần đo: khoảng 8 m.",
      r"Thước kẻ 30 cm và thước cuộn 2 m có GHĐ nhỏ hơn 8 m ⇒ phải đo nhiều lần, dễ sai số.",
      r"Thước dây 10 m có GHĐ lớn hơn 8 m ⇒ đo một lần là được.",
      r"Vậy nên dùng thước dây 10 m."])]),
  ]),
 U(r"Đo khối lượng và thời gian", [
   r"<b>Khối lượng</b> là số đo lượng chất của vật; đơn vị kg: $1\ \text{tấn}=1000\ \mathrm{kg}$; $1\ \mathrm{kg}=1000\ \mathrm g$; $1\ \mathrm g=1000\ \mathrm{mg}$. Dụng cụ đo: cân.",
   r"Cách dùng cân: ước lượng khối lượng, chọn cân có GHĐ, ĐCNN phù hợp; hiệu chỉnh về số 0; đặt vật lên cân; đọc số chỉ.",
   r"<b>Thời gian</b> đơn vị giây (s): $1\ \mathrm h=60\ \text{phút}=3600\ \mathrm s$. Dụng cụ đo: đồng hồ (kim, điện tử, bấm giây).",
  ], S(360, 110, R(30, 70, 120, 14, "s f1"), L(90, 70, 90, 40, "s"), P([(60, 40), (120, 40), (110, 30), (70, 30)], "s f2"), T(90, 105, "cân đồng hồ", "t sm"),
      C(260, 55, 40, "s f1"), L(260, 55, 260, 25, "s a"), L(260, 55, 285, 62, "s"), D(260, 55), T(260, 105, "đồng hồ bấm giây", "t sm"), cap="Dụng cụ đo khối lượng và thời gian"),
  [(r"Đổi đơn vị khối lượng, thời gian", r"Nhân (chia) theo bậc 1000 với khối lượng; 60 với phút – giây, giờ – phút.",
    [(r"Đổi: a) 2,5 kg ra g; b) 1 giờ 15 phút ra giây.", [
      r"#a) 2,5 kg",
      r"$1$ kg $=1000$ g nên $2{,}5$ kg $=2{,}5\cdot1000=2500$ g.",
      r"#b) 1 giờ 15 phút",
      r"Đổi ra phút: $1$ giờ $=60$ phút ⇒ $60+15=75$ phút.",
      r"Đổi ra giây: $75\cdot60=4500$ s.",
      r"Vậy $2{,}5$ kg $=2500$ g; 1 giờ 15 phút $=4500$ s."])]),
   (r"Đọc kết quả đo của cân", r"Đọc vạch chia mà kim chỉ; với cân đòn, khối lượng vật = tổng khối lượng các quả cân.",
    [(r"Trên cân Robécvan, để cân thăng bằng cần đặt các quả cân 200 g, 100 g, 50 g và 20 g. Khối lượng vật là bao nhiêu?", [
      r"Khi cân thăng bằng, khối lượng vật bằng tổng khối lượng các quả cân ở đĩa bên kia.",
      r"Tính tổng: $200+100+50+20=370$ (g).",
      r"Vậy vật có khối lượng $370$ g."])]),
  ]),
 U(r"Thang nhiệt độ Celsius. Đo nhiệt độ", [
   r"<b>Nhiệt độ</b> là số đo độ “nóng”, “lạnh” của vật. Dụng cụ đo: nhiệt kế (thuỷ ngân, rượu, điện tử, hồng ngoại).",
   r"Thang Celsius: nước đá đang tan là $0^\circ\mathrm C$, nước đang sôi là $100^\circ\mathrm C$. Thang Kelvin: $T(\mathrm K)=t(^\circ\mathrm C)+273$.",
   r"Nhiệt kế hoạt động dựa trên sự <b>nở vì nhiệt</b> của chất lỏng. Nhiệt kế y tế có GHĐ khoảng 35 – 42 °C.",
  ], S(360, 130, thermo(80, 20, 80, 22, "nước đá 0 °C"), thermo(180, 20, 80, 70, "nước sôi 100 °C"), T(290, 55, "T = t + 273", "t b a"), T(290, 80, "0 °C = 273 K", "t sm"), cap="Hai mốc của thang Celsius và đổi sang kelvin"),
  [(r"Đổi giữa °C và K", r"$T(\mathrm K)=t(^\circ\mathrm C)+273$; ngược lại $t=T-273$.",
    [(r"Nhiệt độ cơ thể người bình thường là 37 °C. Đổi sang kelvin. Nhiệt độ 300 K bằng bao nhiêu °C?", [
      r"Áp dụng $T=t+273$: $T=37+273=310$ K.",
      r"Đổi ngược: $t=T-273=300-273=27^\circ$C.",
      r"Vậy 37 °C $=310$ K; 300 K $=27$ °C."])]),
   (r"Chọn nhiệt kế phù hợp", r"GHĐ của nhiệt kế phải bao gồm nhiệt độ cần đo.",
    [(r"Có ba nhiệt kế: y tế (35 – 42 °C), rượu (−30 – 60 °C), thuỷ ngân (−10 – 110 °C). Dùng nhiệt kế nào để đo nhiệt độ nước đang sôi?", [
      r"Nước sôi có nhiệt độ khoảng $100^\circ$C.",
      r"Nhiệt kế y tế (tối đa 42 °C) và nhiệt kế rượu (tối đa 60 °C) không đo được 100 °C, có thể hỏng.",
      r"Nhiệt kế thuỷ ngân có GHĐ 110 °C > 100 °C ⇒ phù hợp.",
      r"Vậy dùng nhiệt kế thuỷ ngân."])]),
  ]),
 ]),
CH(r"Chương II. Chất quanh ta", [
  r"Chất có ở khắp nơi; mỗi chất có <b>tính chất vật lí</b> (thể, màu, mùi, nhiệt độ sôi, nóng chảy…) và <b>tính chất hoá học</b> (khả năng biến đổi thành chất khác).",
  r"Chất tồn tại ở ba thể: <b>rắn, lỏng, khí</b>; có thể chuyển thể khi thay đổi nhiệt độ.",
  r"Không khí gồm khoảng 78% nitrogen, 21% oxygen, 1% các khí khác.",
 ], [
 U(r"Sự đa dạng của chất. Các thể của chất và sự chuyển thể", [
   r"<b>Vật thể</b> tự nhiên (cây, nước biển…) và nhân tạo (bàn, xe…); vật thể được tạo nên từ <b>chất</b>.",
   r"Thể rắn: hình dạng và thể tích xác định, khó nén. Thể lỏng: thể tích xác định, hình dạng theo vật chứa, khó nén. Thể khí: không có hình dạng và thể tích xác định, dễ nén.",
   r"Sự chuyển thể: <b>nóng chảy</b> (rắn → lỏng), <b>đông đặc</b> (lỏng → rắn), <b>bay hơi</b> (lỏng → khí), <b>ngưng tụ</b> (khí → lỏng).",
   r"Nước nóng chảy ở 0 °C, sôi ở 100 °C (áp suất thường). Sự sôi là sự bay hơi xảy ra cả trong lòng chất lỏng.",
  ], S(360, 140, R(20, 50, 80, 40, "s f1", 8), T(60, 75, "RẮN", "t b"), R(140, 50, 80, 40, "s f2", 8), T(180, 75, "LỎNG", "t b"), R(260, 50, 80, 40, "s", 8), T(300, 75, "KHÍ", "t b"),
      Ar(100, 60, 140, 60), T(120, 45, "nóng chảy", "t sm a"), Ar(140, 82, 100, 82), T(120, 108, "đông đặc", "t sm"), Ar(220, 60, 260, 60), T(240, 45, "bay hơi", "t sm a"), Ar(260, 82, 220, 82), T(240, 108, "ngưng tụ", "t sm"), cap="Sơ đồ chuyển thể của chất"),
  [(r"Gọi tên quá trình chuyển thể", r"Xác định thể ban đầu và thể lúc sau rồi đối chiếu sơ đồ chuyển thể.",
    [(r"Gọi tên quá trình: a) Cục nước đá để ngoài trời tan thành nước; b) Hơi nước đọng thành giọt trên nắp nồi; c) Phơi quần áo ướt thì khô.", [
      r"#a) Nước đá tan",
      r"Rắn → lỏng ⇒ sự nóng chảy.",
      r"#b) Giọt nước trên nắp nồi",
      r"Hơi nước (khí) gặp nắp lạnh hơn → lỏng ⇒ sự ngưng tụ.",
      r"#c) Quần áo khô",
      r"Nước (lỏng) trong vải chuyển thành hơi (khí) ⇒ sự bay hơi.",
      r"Vậy a) nóng chảy; b) ngưng tụ; c) bay hơi."])]),
   (r"Phân biệt tính chất vật lí và tính chất hoá học", r"Tính chất hoá học thể hiện khi có <b>chất mới</b> tạo thành; còn lại là tính chất vật lí.",
    [(r"Đường: màu trắng, tan trong nước; khi đun nóng mạnh bị cháy thành than. Đâu là tính chất vật lí, hoá học?", [
      r"Màu trắng, tan trong nước: đường vẫn là đường, không có chất mới ⇒ tính chất vật lí.",
      r"Đun nóng mạnh hoá thành than (chất mới, màu đen) và hơi nước ⇒ tính chất hoá học.",
      r"Vậy màu trắng, tính tan là tính chất vật lí; bị phân huỷ thành than là tính chất hoá học."])]),
  ]),
 U(r"Oxygen. Không khí", [
   r"<b>Oxygen</b> là chất khí không màu, không mùi, ít tan trong nước; <b>duy trì sự cháy</b> và <b>sự sống</b> (hô hấp).",
   r"Thành phần không khí theo thể tích: nitrogen ~78%, oxygen ~21%, còn lại ~1% (carbon dioxide, hơi nước, khí hiếm…).",
   r"Ô nhiễm không khí do khói bụi, khí thải xe, nhà máy, đốt rác… Biện pháp: trồng cây xanh, dùng năng lượng sạch, hạn chế đốt rác.",
  ], S(360, 130, '<path class="s f1" d="M100 65 L100 10 A55 55 0 1 1 53.5 94.4 Z"/>', '<path class="s f2" d="M100 65 L53.5 94.4 A55 55 0 0 1 96.5 10.1 Z"/>', '<path class="s" d="M100 65 L96.5 10.1 A55 55 0 0 1 100 10 Z"/>',
      T(130, 80, "N₂ 78%", "t b"), T(70, 55, "O₂ 21%", "t sm"), T(250, 40, "khác ~1%", "t sm"), T(250, 70, "CO₂, hơi nước,", "t sm"), T(250, 88, "khí hiếm…", "t sm"), cap="Thành phần thể tích của không khí"),
  [(r"Tính thể tích khí trong không khí", r"Thể tích oxygen ≈ 21% (≈ $\tfrac15$) thể tích không khí; nitrogen ≈ 78% (≈ $\tfrac45$).",
    [(r"Một phòng học có thể tích không khí $200\ \mathrm m^3$. Tính thể tích oxygen trong phòng.", [
      r"Oxygen chiếm khoảng 21% thể tích không khí.",
      r"$V_{O_2}=200\cdot21\%=200\cdot0{,}21=42$ (m³).",
      r"Vậy trong phòng có khoảng $42$ m³ oxygen."])]),
   (r"Giải thích hiện tượng liên quan đến oxygen", r"Oxygen duy trì sự cháy: thiếu oxygen thì lửa tắt; nhiều oxygen thì cháy mạnh hơn.",
    [(r"Vì sao úp cốc thuỷ tinh lên ngọn nến đang cháy thì một lúc sau nến tắt?", [
      r"Nến cháy cần oxygen trong không khí.",
      r"Úp cốc lại thì lượng không khí (oxygen) bên trong có hạn, không được bổ sung.",
      r"Khi oxygen trong cốc bị dùng hết, sự cháy không được duy trì.",
      r"Vậy nến tắt vì thiếu oxygen."])]),
  ]),
 ]),
CH(r"Chương III. Một số vật liệu, nhiên liệu, nguyên liệu, lương thực – thực phẩm", [
  r"<b>Vật liệu</b> dùng để chế tạo sản phẩm (kim loại, nhựa, thuỷ tinh, gốm, cao su); <b>nhiên liệu</b> cháy để cung cấp năng lượng; <b>nguyên liệu</b> là chất ban đầu để sản xuất.",
  r"<b>Lương thực – thực phẩm</b> cung cấp chất dinh dưỡng: tinh bột, chất đạm, chất béo, vitamin, chất khoáng.",
 ], [
 U(r"Vật liệu, nhiên liệu và nguyên liệu", [
   r"Một số vật liệu: kim loại (dẫn điện, dẫn nhiệt, dễ bị gỉ), nhựa (nhẹ, bền, khó phân huỷ), thuỷ tinh (trong suốt, dễ vỡ), gốm (cứng, cách điện), cao su (đàn hồi).",
   r"Nhiên liệu ở dạng rắn (than, củi), lỏng (xăng, dầu), khí (gas, biogas). Sử dụng an toàn, tiết kiệm; ưu tiên nhiên liệu sạch.",
   r"Nguyên liệu: quặng, đá vôi, dầu mỏ, mủ cao su… Khai thác hợp lí để phát triển bền vững.",
  ], S(360, 100, R(20, 30, 95, 50, "s f1", 8), T(67, 52, "Vật liệu", "t b"), T(67, 70, "chế tạo", "t sm"), R(132, 30, 95, 50, "s f2", 8), T(180, 52, "Nhiên liệu", "t b"), T(180, 70, "đốt → năng lượng", "t sm"),
      R(244, 30, 95, 50, "s", 8), T(292, 52, "Nguyên liệu", "t b"), T(292, 70, "chất ban đầu", "t sm"), cap="Ba nhóm chất trong sản xuất và đời sống"),
  [(r"Chọn vật liệu theo tính chất", r"Đối chiếu yêu cầu sử dụng (cách điện, chịu nhiệt, nhẹ, bền…) với tính chất của vật liệu.",
    [(r"Vì sao dây điện có lõi bằng đồng nhưng vỏ bằng nhựa?", [
      r"Lõi cần cho dòng điện đi qua: đồng là kim loại dẫn điện tốt.",
      r"Vỏ cần ngăn điện truyền ra ngoài, bảo vệ người dùng: nhựa cách điện, dẻo, bền.",
      r"Vậy lõi đồng để dẫn điện, vỏ nhựa để cách điện an toàn."])]),
   (r"Sử dụng nhiên liệu an toàn, hiệu quả", r"Cung cấp đủ oxygen (không khí) và tăng diện tích tiếp xúc giúp nhiên liệu cháy hoàn toàn.",
    [(r"Vì sao khi nhóm bếp than người ta chẻ nhỏ củi và quạt gió?", [
      r"Chẻ nhỏ củi làm tăng diện tích tiếp xúc giữa nhiên liệu và không khí.",
      r"Quạt gió cung cấp thêm oxygen cho sự cháy.",
      r"Hai việc đó giúp nhiên liệu bắt cháy nhanh và cháy mạnh hơn.",
      r"Vậy chẻ nhỏ và quạt gió để nhiên liệu cháy nhanh, cháy hoàn toàn."])]),
  ]),
 U(r"Lương thực – thực phẩm", [
   r"<b>Lương thực</b>: thực phẩm giàu tinh bột (gạo, ngô, khoai, sắn). <b>Thực phẩm</b>: thức ăn cung cấp chất dinh dưỡng (thịt, cá, rau, quả…).",
   r"Nhóm chất: <b>tinh bột – đường</b> (năng lượng), <b>chất đạm</b> (xây dựng cơ thể), <b>chất béo</b> (dự trữ năng lượng), <b>vitamin, khoáng chất</b> (tăng sức đề kháng).",
   r"Bảo quản thực phẩm: làm lạnh, phơi khô, muối chua, đóng hộp; không dùng thực phẩm ôi thiu, mốc.",
  ], S(360, 120, C(70, 60, 45, "s f1"), T(70, 55, "Tinh bột", "t b"), T(70, 72, "năng lượng", "t sm"), C(180, 60, 45, "s f2"), T(180, 55, "Đạm", "t b"), T(180, 72, "xây dựng", "t sm"),
      C(290, 60, 45, "s"), T(290, 55, "Vitamin", "t b"), T(290, 72, "đề kháng", "t sm"), cap="Một số nhóm chất dinh dưỡng"),
  [(r"Xác định nhóm chất dinh dưỡng", r"Xác định thành phần chủ yếu của thực phẩm rồi xếp vào nhóm.",
    [(r"Bữa ăn gồm cơm, cá kho, rau muống luộc, cam. Mỗi món cung cấp chủ yếu nhóm chất nào?", [
      r"Cơm (gạo) giàu tinh bột ⇒ nhóm tinh bột – năng lượng.",
      r"Cá kho giàu chất đạm (và một ít chất béo) ⇒ nhóm chất đạm.",
      r"Rau muống, cam giàu vitamin, chất khoáng và chất xơ.",
      r"Vậy bữa ăn có đủ tinh bột, đạm, vitamin – khoáng chất; khá cân đối."])]),
  ]),
 ]),
CH(r"Chương IV. Hỗn hợp. Tách chất ra khỏi hỗn hợp", [
  r"<b>Chất tinh khiết</b> chỉ gồm một chất; <b>hỗn hợp</b> gồm hai hay nhiều chất trộn lẫn.",
  r"Hỗn hợp đồng nhất (dung dịch) và không đồng nhất (huyền phù, nhũ tương).",
  r"Tách chất dựa vào sự khác nhau về tính chất vật lí: <b>lọc, cô cạn, chiết</b>.",
 ], [
 U(r"Hỗn hợp, chất tinh khiết, dung dịch", [
   r"<b>Dung dịch</b> là hỗn hợp đồng nhất của dung môi và chất tan (nước muối, nước đường).",
   r"<b>Huyền phù</b>: chất rắn lơ lửng trong chất lỏng (nước phù sa). <b>Nhũ tương</b>: chất lỏng phân tán trong chất lỏng khác (dầu lắc trong nước).",
   r"Các yếu tố làm chất rắn tan nhanh hơn: khuấy, đun nóng, nghiền nhỏ chất rắn.",
  ], S(360, 120, R(30, 30, 70, 70, "s", 6), R(30, 55, 70, 45, "s f2", 0), T(65, 115, "dung dịch", "t sm"), R(145, 30, 70, 70, "s", 6), R(145, 55, 70, 45, "s f1"), *[D(155 + (i * 13) % 55, 62 + (i * 7) % 33) for i in range(9)], T(180, 115, "huyền phù", "t sm"),
      R(260, 30, 70, 70, "s", 6), R(260, 55, 70, 45, "s f2"), *[C(272 + (i * 17) % 50, 66 + (i * 11) % 28, 4, "s f1") for i in range(6)], T(295, 115, "nhũ tương", "t sm"), cap="Dung dịch, huyền phù và nhũ tương"),
  [(r"Phân loại hỗn hợp", r"Quan sát: trong suốt, đồng nhất ⇒ dung dịch; có hạt rắn lơ lửng ⇒ huyền phù; có giọt lỏng phân tán ⇒ nhũ tương.",
    [(r"Phân loại: a) nước muối; b) nước cam vắt có tép; c) sữa (chất béo phân tán trong nước).", [
      r"#a) Nước muối",
      r"Muối tan hết, hỗn hợp đồng nhất, trong suốt ⇒ dung dịch.",
      r"#b) Nước cam có tép",
      r"Có các phần rắn (tép) lơ lửng ⇒ huyền phù.",
      r"#c) Sữa",
      r"Các giọt chất béo (lỏng) phân tán trong nước ⇒ nhũ tương.",
      r"Vậy a) dung dịch; b) huyền phù; c) nhũ tương."])]),
  ]),
 U(r"Tách chất khỏi hỗn hợp", [
   r"<b>Lọc</b>: tách chất rắn không tan ra khỏi chất lỏng (lọc cát khỏi nước).",
   r"<b>Cô cạn</b>: đun cho chất lỏng bay hơi hết để lấy chất rắn tan (lấy muối từ nước muối).",
   r"<b>Chiết</b>: tách hai chất lỏng không tan vào nhau (dầu ăn và nước) bằng phễu chiết.",
  ], S(360, 130, P([(60, 20), (120, 20), (90, 70)], "s f1"), L(90, 70, 90, 90, "s"), R(65, 92, 50, 30, "s f2"), T(90, 12, "lọc", "t sm a"),
      R(160, 55, 60, 22, "s f2", 4), P([(175, 100), (205, 100), (190, 82)], "s a"), T(190, 45, "cô cạn", "t sm a"),
      P([(275, 20), (325, 20), (305, 80), (295, 80)], "s"), P([(280, 30), (320, 30), (314, 50), (286, 50)], "s f1"), P([(286, 50), (314, 50), (305, 78), (295, 78)], "s f2"), T(300, 12, "chiết", "t sm a"), T(300, 110, "dầu trên, nước dưới", "t sm"), cap="Ba cách tách chất"),
  [(r"Chọn phương pháp tách chất", r"Rắn không tan + lỏng ⇒ lọc; chất rắn tan trong lỏng ⇒ cô cạn; hai lỏng không tan vào nhau ⇒ chiết.",
    [(r"Nêu cách tách riêng muối ăn ra khỏi hỗn hợp muối lẫn cát.", [
      r"Hoà hỗn hợp vào nước và khuấy đều: muối tan, cát không tan.",
      r"Lọc hỗn hợp: cát ở lại trên giấy lọc, nước muối chảy xuống cốc.",
      r"Cô cạn nước muối: đun cho nước bay hơi hết, thu được muối.",
      r"Vậy dùng lần lượt: hoà tan → lọc → cô cạn."])]),
  ]),
 ]),
CH(r"Chương V. Tế bào", [
  r"<b>Tế bào</b> là đơn vị cấu trúc và chức năng của cơ thể sống.",
  r"Tế bào gồm 3 thành phần chính: <b>màng tế bào, tế bào chất, nhân</b> (hoặc vùng nhân).",
  r"Tế bào lớn lên và <b>sinh sản</b> (phân chia): từ 1 tế bào tạo thành 2 tế bào con.",
 ], [
 U(r"Tế bào – đơn vị cơ sở của sự sống", [
   r"Hình dạng tế bào đa dạng (cầu, que, sợi…), kích thước thường rất nhỏ, phải quan sát bằng kính hiển vi.",
   r"<b>Tế bào nhân sơ</b> (vi khuẩn): chưa có màng nhân. <b>Tế bào nhân thực</b> (thực vật, động vật, nấm): có nhân hoàn chỉnh.",
   r"Tế bào thực vật có thêm <b>thành tế bào</b> và <b>lục lạp</b> (quang hợp), không có ở tế bào động vật.",
   r"Sự lớn lên và sinh sản: một tế bào phân chia thành 2; sau $n$ lần phân chia tạo ra $2^n$ tế bào.",
  ], S(360, 140, R(20, 20, 140, 100, "s f2", 6), R(28, 28, 124, 84, "s", 4), C(90, 70, 18, "s f1"), *[E(45 + i * 30, 100, 8, 5, "s g") for i in range(3)], T(90, 135, "tế bào thực vật", "t sm"),
      E(270, 70, 70, 50, "s f2"), C(270, 70, 18, "s f1"), T(270, 135, "tế bào động vật", "t sm"), T(90, 74, "nhân", "t sm"), cap="Tế bào thực vật có thành tế bào và lục lạp"),
  [(r"Tính số tế bào sau nhiều lần phân chia", r"Mỗi lần phân chia số tế bào tăng gấp đôi: sau $n$ lần, từ $a$ tế bào tạo ra $a\cdot2^n$ tế bào.",
    [(r"Một tế bào phân chia liên tiếp 4 lần. Hỏi tạo ra bao nhiêu tế bào con?", [
      r"Sau mỗi lần phân chia, số tế bào gấp đôi: $1\to2\to4\to8\to16$.",
      r"Hoặc dùng công thức: $2^4=16$.",
      r"Vậy tạo ra $16$ tế bào con."])]),
   (r"Phân biệt tế bào thực vật – động vật", r"So sánh thành phần: thành tế bào, lục lạp, không bào lớn chỉ có ở tế bào thực vật.",
    [(r"Quan sát một tế bào thấy có thành tế bào và nhiều hạt màu xanh lục. Đó là tế bào gì? Vì sao?", [
      r"Hạt màu xanh lục là lục lạp — bào quan quang hợp, chỉ có ở tế bào thực vật.",
      r"Thành tế bào cũng là đặc điểm của tế bào thực vật.",
      r"Vậy đó là tế bào thực vật."])]),
  ]),
 ]),
CH(r"Chương VI. Từ tế bào đến cơ thể", [
  r"Cơ thể <b>đơn bào</b> chỉ gồm 1 tế bào (vi khuẩn, trùng roi); cơ thể <b>đa bào</b> gồm nhiều tế bào (cây, động vật).",
  r"Các cấp độ tổ chức của cơ thể đa bào: <b>tế bào → mô → cơ quan → hệ cơ quan → cơ thể</b>.",
 ], [
 U(r"Cơ thể đơn bào, đa bào. Các cấp độ tổ chức", [
   r"<b>Mô</b>: tập hợp các tế bào giống nhau cùng thực hiện một chức năng (mô cơ, mô thần kinh, mô biểu bì).",
   r"<b>Cơ quan</b>: gồm nhiều mô cùng thực hiện chức năng (tim, lá). <b>Hệ cơ quan</b>: nhiều cơ quan phối hợp (hệ tiêu hoá, hệ chồi).",
   r"Thực vật có hai hệ cơ quan: <b>hệ chồi</b> (thân, lá, hoa, quả) và <b>hệ rễ</b>.",
  ], S(360, 80, *[R(8 + i * 70, 25, 62, 30, "s f1" if i % 2 == 0 else "s f2", 8) for i in range(5)], *[T(39 + i * 70, 45, n, "t sm") for i, n in enumerate(["tế bào", "mô", "cơ quan", "hệ CQ", "cơ thể"])],
      *[Ar(70 + i * 70, 40, 78 + i * 70, 40) for i in range(4)], cap="Các cấp độ tổ chức của cơ thể đa bào"),
  [(r"Sắp xếp các cấp độ tổ chức", r"Đi từ nhỏ đến lớn: tế bào → mô → cơ quan → hệ cơ quan → cơ thể.",
    [(r"Sắp xếp theo thứ tự từ nhỏ đến lớn: dạ dày, tế bào cơ trơn, hệ tiêu hoá, mô cơ trơn, con người.", [
      r"Nhỏ nhất là đơn vị cấu trúc: tế bào cơ trơn.",
      r"Nhiều tế bào cơ trơn tạo thành mô cơ trơn.",
      r"Mô cơ trơn cùng các mô khác tạo nên cơ quan dạ dày; dạ dày cùng các cơ quan khác tạo hệ tiêu hoá.",
      r"Các hệ cơ quan phối hợp tạo thành cơ thể con người.",
      r"Vậy: tế bào cơ trơn → mô cơ trơn → dạ dày → hệ tiêu hoá → con người."])]),
  ]),
 ]),
CH(r"Chương VII. Đa dạng thế giới sống", [
  r"Sinh vật được phân loại theo các bậc: <b>loài → chi → họ → bộ → lớp → ngành → giới</b>; có 5 giới: Khởi sinh, Nguyên sinh, Nấm, Thực vật, Động vật.",
  r"Tên khoa học của loài gồm tên chi + tên loài (viết nghiêng), ví dụ <i>Homo sapiens</i>.",
  r"Đa dạng sinh học có vai trò quan trọng với tự nhiên và con người; cần bảo vệ.",
 ], [
 U(r"Phân loại thế giới sống. Khoá lưỡng phân", [
   r"Phân loại giúp gọi đúng tên, thấy mối quan hệ giữa các sinh vật, xây dựng cây phát sinh.",
   r"<b>Khoá lưỡng phân</b>: dựa vào cặp đặc điểm đối lập, chia nhóm sinh vật thành hai nhóm nhỏ, tiếp tục đến khi xác định được từng sinh vật.",
   r"Ví dụ cặp đặc điểm: có xương sống / không có xương sống; có cánh / không có cánh.",
  ], S(360, 140, R(140, 10, 80, 26, "s f1", 6), T(180, 28, "4 con vật", "t sm"), L(180, 36, 90, 60, "s"), L(180, 36, 270, 60, "s"), T(110, 52, "có cánh", "t sm a"), T(255, 52, "không cánh", "t sm a"),
      R(50, 62, 80, 24, "s f2", 6), T(90, 79, "gà, chim sẻ", "t sm"), R(230, 62, 80, 24, "s f2", 6), T(270, 79, "chó, cá", "t sm"), L(270, 86, 230, 110, "s"), L(270, 86, 310, 110, "s"),
      T(230, 125, "có chân: chó", "t sm"), T(315, 125, "có vây: cá", "t sm"), cap="Một nhánh của khoá lưỡng phân"),
  [(r"Xây dựng khoá lưỡng phân", r"Chọn một đặc điểm chia nhóm thành 2; lặp lại với mỗi nhóm có hơn 1 sinh vật. $n$ sinh vật cần $n-1$ bước chia.",
    [(r"Xây dựng khoá lưỡng phân cho: gà, chó, cá chép, bướm.", [
      r"Bước chia 1 – “có xương sống?”: có → gà, chó, cá chép; không → bướm (xác định xong).",
      r"Bước chia 2 – “sống dưới nước, có vây?”: có → cá chép; không → gà, chó.",
      r"Bước chia 3 – “có lông vũ, đẻ trứng?”: có → gà; không (có lông mao, đẻ con) → chó.",
      r"Kiểm tra: 4 sinh vật cần $4-1=3$ bước chia ✓.",
      r"Vậy khoá lưỡng phân gồm 3 cặp đặc điểm như trên."])]),
  ]),
 U(r"Virus và vi khuẩn. Nguyên sinh vật. Nấm", [
   r"<b>Virus</b>: chưa có cấu tạo tế bào, gồm vỏ protein và lõi vật chất di truyền; chỉ sống kí sinh trong tế bào. Gây bệnh cúm, sởi, COVID-19…",
   r"<b>Vi khuẩn</b>: đơn bào, nhân sơ; có lợi (làm sữa chua, phân giải chất hữu cơ) và có hại (gây bệnh tả, lao). Phòng bệnh: vệ sinh, ăn chín uống sôi, tiêm vaccine.",
   r"<b>Nguyên sinh vật</b>: phần lớn đơn bào nhân thực (trùng roi, trùng giày, trùng sốt rét). <b>Nấm</b>: nhân thực, dị dưỡng (nấm rơm, nấm men, nấm mốc).",
  ], S(360, 120, C(70, 60, 30, "s f1"), *[L(70 + 30 * math.cos(a), 60 + 30 * math.sin(a), 70 + 40 * math.cos(a), 60 + 40 * math.sin(a), "s a") for a in [i * math.pi / 4 for i in range(8)]], T(70, 115, "virus", "t sm"),
      R(150, 40, 80, 36, "s f2", 18), L(230, 58, 255, 50, "s"), T(190, 115, "vi khuẩn", "t sm"), E(310, 60, 30, 20, "s f1"), C(310, 60, 7, "s"), T(310, 115, "trùng giày", "t sm"), cap="Một số sinh vật kích thước hiển vi"),
  [(r"Biện pháp phòng bệnh do virus, vi khuẩn", r"Xác định con đường lây (hô hấp, tiêu hoá, côn trùng…) rồi chặn con đường đó.",
    [(r"Bệnh tiêu chảy do vi khuẩn lây qua đường ăn uống. Nêu ba biện pháp phòng bệnh.", [
      r"Con đường lây: thức ăn, nước uống nhiễm vi khuẩn đi vào đường tiêu hoá.",
      r"Biện pháp 1: ăn chín, uống sôi; không ăn thức ăn ôi thiu.",
      r"Biện pháp 2: rửa tay bằng xà phòng trước khi ăn và sau khi đi vệ sinh.",
      r"Biện pháp 3: giữ vệ sinh nguồn nước, nhà vệ sinh, che đậy thức ăn tránh ruồi.",
      r"Vậy cần ăn chín uống sôi, rửa tay sạch, giữ vệ sinh môi trường."])]),
  ]),
 U(r"Thực vật. Động vật. Đa dạng sinh học", [
   r"<b>Thực vật</b>: Rêu (chưa có mạch dẫn), Dương xỉ (có mạch, sinh sản bằng bào tử), Hạt trần (hạt nằm lộ trên lá noãn, như thông), Hạt kín (có hoa, quả bao hạt).",
   r"<b>Động vật</b>: không xương sống (ruột khoang, giun, thân mềm, chân khớp) và có xương sống (cá, lưỡng cư, bò sát, chim, thú).",
   r"<b>Đa dạng sinh học</b> là sự phong phú về số loài, môi trường sống; bảo vệ bằng cách không phá rừng, không săn bắt động vật hoang dã, xây dựng khu bảo tồn.",
  ], S(360, 110, *[R(10 + i * 70, 30, 64, 50, "s f1" if i < 2 else "s f2", 6) for i in range(5)], *[T(42 + i * 70, 60, n, "t sm") for i, n in enumerate(["Cá", "Lưỡng cư", "Bò sát", "Chim", "Thú"])],
      T(180, 18, "Động vật có xương sống", "t b a"), cap="Năm lớp động vật có xương sống"),
  [(r"Xếp sinh vật vào nhóm", r"Dựa vào đặc điểm đặc trưng: mạch dẫn, hạt, hoa (thực vật); xương sống, lông, cách sinh sản (động vật).",
    [(r"Xếp vào nhóm: cây thông, cây lúa, ếch, rắn, cá heo.", [
      r"Cây thông: có hạt nhưng không có hoa, hạt nằm trên lá noãn hở ⇒ Hạt trần.",
      r"Cây lúa: có hoa, hạt nằm trong quả ⇒ Hạt kín.",
      r"Ếch: da trần ẩm, sống vừa ở nước vừa ở cạn ⇒ Lưỡng cư.",
      r"Rắn: da có vảy sừng, đẻ trứng có vỏ ⇒ Bò sát.",
      r"Cá heo: sống ở nước nhưng thở bằng phổi, đẻ con và nuôi con bằng sữa ⇒ Thú.",
      r"Vậy: thông – Hạt trần; lúa – Hạt kín; ếch – Lưỡng cư; rắn – Bò sát; cá heo – Thú."])]),
  ]),
 ]),
CH(r"Chương VIII. Lực trong đời sống", [
  r"<b>Lực</b> là sự đẩy hoặc kéo của vật này lên vật khác; đơn vị là newton (N); đo bằng lực kế.",
  r"Lực có thể làm vật thay đổi tốc độ, hướng chuyển động hoặc bị biến dạng.",
  r"<b>Trọng lượng</b> $P=10m$ (N) với $m$ tính bằng kg; lực ma sát cản trở chuyển động.",
 ], [
 U(r"Lực và biểu diễn lực", [
   r"Lực được biểu diễn bằng <b>mũi tên</b>: gốc là điểm đặt, phương và chiều là phương chiều của lực, độ dài tỉ lệ với độ lớn theo tỉ xích.",
   r"Lực tiếp xúc (đá bóng, kéo xe) và lực không tiếp xúc (lực hút của nam châm, lực hấp dẫn).",
   r"Tác dụng của lực: làm vật bắt đầu chuyển động, dừng lại, nhanh lên, chậm đi, đổi hướng hoặc biến dạng.",
  ], S(360, 100, R(40, 40, 60, 40, "s f1", 4), Ar(100, 60, 260, 60, "s a"), *[L(100 + i * 40, 55, 100 + i * 40, 65, "s") for i in range(5)], T(180, 45, "F = 40 N", "t b a"), T(120, 90, "1 cm ứng với 10 N", "t sm"), cap="Biểu diễn lực kéo 40 N theo phương ngang, chiều sang phải"),
  [(r"Biểu diễn lực bằng mũi tên", r"Chọn tỉ xích → tính độ dài mũi tên = độ lớn : tỉ xích → vẽ từ điểm đặt theo đúng phương, chiều.",
    [(r"Biểu diễn lực kéo 30 N tác dụng lên thùng hàng, phương ngang, chiều từ trái sang phải (tỉ xích 1 cm ứng với 10 N).", [
      r"Điểm đặt: tại thùng hàng (điểm giữa cạnh bên phải hoặc tâm thùng).",
      r"Phương ngang, chiều từ trái sang phải.",
      r"Độ dài mũi tên: $30:10=3$ cm.",
      r"Vậy vẽ mũi tên dài 3 cm, nằm ngang, hướng sang phải, gốc tại thùng hàng, ghi $F=30$ N."])]),
   (r"Nhận biết tác dụng của lực", r"So sánh trạng thái trước – sau khi có lực: tốc độ, hướng, hình dạng.",
    [(r"Thủ môn bắt dính quả bóng đang bay tới. Lực của tay thủ môn gây ra tác dụng gì?", [
      r"Trước khi chạm tay: bóng đang chuyển động nhanh.",
      r"Sau khi bắt: bóng dừng lại trong tay thủ môn ⇒ tốc độ giảm đến 0.",
      r"Đồng thời bóng hơi bị méo khi va chạm ⇒ có biến dạng nhỏ.",
      r"Vậy lực làm bóng dừng lại (thay đổi tốc độ) và làm bóng biến dạng."])]),
  ]),
 U(r"Biến dạng của lò xo. Trọng lượng. Lực ma sát", [
   r"Lò xo bị kéo dãn hoặc nén là <b>biến dạng đàn hồi</b>; độ dãn $\Delta l=l-l_0$ tỉ lệ với khối lượng vật treo (trong giới hạn đàn hồi).",
   r"<b>Trọng lượng</b> là độ lớn lực hút của Trái Đất: $P=10\cdot m$ (N, kg). <b>Khối lượng</b> là lượng chất, không đổi khi đổi nơi.",
   r"<b>Lực ma sát</b> xuất hiện ở bề mặt tiếp xúc, cản trở chuyển động; có lợi (đi lại, phanh xe) và có hại (mòn lốp, tốn năng lượng). Tăng ma sát: làm nhám bề mặt; giảm ma sát: bôi trơn, dùng ổ bi.",
  ], S(360, 140, L(60, 10, 160, 10, "s"), *[L(110 + (8 if i % 2 else -8), 15 + i * 7, 110 + (-8 if i % 2 else 8), 22 + i * 7, "s") for i in range(10)], R(95, 92, 30, 24, "s f1"), T(110, 108, "m", "t it"),
      L(180, 15, 180, 92, "s a"), T(200, 55, "l", "t it a"), Ar(110, 120, 110, 138, "s a"), T(150, 135, "P = 10m", "t b a"), cap="Lò xo dãn ra khi treo vật khối lượng m"),
  [(r"Tính độ dãn của lò xo", r"Độ dãn $\Delta l=l-l_0$; trong giới hạn đàn hồi, độ dãn tỉ lệ thuận với khối lượng vật treo.",
    [(r"Lò xo dài tự nhiên 10 cm. Treo vật 50 g thì lò xo dài 12 cm. Treo vật 150 g thì lò xo dài bao nhiêu?", [
      r"Độ dãn khi treo 50 g: $\Delta l_1=12-10=2$ cm.",
      r"Khối lượng tăng $150:50=3$ lần ⇒ độ dãn tăng 3 lần: $\Delta l_2=3\cdot2=6$ cm.",
      r"Chiều dài lò xo: $l_2=l_0+\Delta l_2=10+6=16$ cm.",
      r"Vậy lò xo dài $16$ cm."])]),
   (r"Tính trọng lượng", r"$P=10m$ với $m$ đổi ra kg.",
    [(r"Một bao gạo có khối lượng 25 kg và một gói kẹo 200 g. Tính trọng lượng của mỗi vật.", [
      r"Bao gạo: $P=10\cdot25=250$ N.",
      r"Gói kẹo: đổi $200$ g $=0{,}2$ kg ⇒ $P=10\cdot0{,}2=2$ N.",
      r"Vậy trọng lượng bao gạo là $250$ N, gói kẹo là $2$ N."])]),
  ]),
 ]),
CH(r"Chương IX. Năng lượng", [
  r"Năng lượng đặc trưng cho khả năng tác dụng lực; đơn vị jun (J); có nhiều dạng: động năng, thế năng, nhiệt, điện, hoá, ánh sáng, âm thanh.",
  r"<b>Định luật bảo toàn năng lượng</b>: năng lượng không tự sinh ra hoặc mất đi, chỉ chuyển hoá từ dạng này sang dạng khác.",
  r"Năng lượng tái tạo (Mặt Trời, gió, nước) và không tái tạo (than, dầu, khí đốt) — cần sử dụng tiết kiệm.",
 ], [
 U(r"Các dạng năng lượng. Sự chuyển hoá năng lượng", [
   r"<b>Động năng</b>: năng lượng của vật chuyển động. <b>Thế năng hấp dẫn</b>: vật ở độ cao. <b>Thế năng đàn hồi</b>: vật bị biến dạng (lò xo nén).",
   r"Năng lượng có ích và năng lượng hao phí (thường ở dạng nhiệt): $W_{\text{toàn phần}}=W_{\text{có ích}}+W_{\text{hao phí}}$.",
   r"Ví dụ: bóng đèn chuyển điện năng → quang năng (có ích) + nhiệt năng (hao phí).",
  ], S(360, 110, R(20, 35, 90, 40, "s f1", 8), T(65, 60, "Điện năng", "t b"), Ar(110, 55, 170, 40), Ar(110, 55, 170, 75), R(170, 20, 120, 34, "s f2", 8), T(230, 42, "quang năng (có ích)", "t sm"),
      R(170, 62, 120, 34, "s", 8), T(230, 84, "nhiệt năng (hao phí)", "t sm"), cap="Sự chuyển hoá năng lượng ở bóng đèn"),
  [(r"Tính năng lượng hao phí", r"$W_{\text{hao phí}}=W_{\text{toàn phần}}-W_{\text{có ích}}$; hiệu suất $H=\dfrac{W_{\text{có ích}}}{W_{\text{toàn phần}}}\cdot100\%$.",
    [(r"Một bóng đèn tiêu thụ 100 J điện năng thì phát ra 20 J năng lượng ánh sáng. Tính năng lượng hao phí và hiệu suất của đèn.", [
      r"Năng lượng toàn phần (điện năng): 100 J; năng lượng có ích (ánh sáng): 20 J.",
      r"Năng lượng hao phí (chủ yếu là nhiệt): $100-20=80$ J.",
      r"Hiệu suất: $H=\dfrac{20}{100}\cdot100\%=20\%$.",
      r"Vậy hao phí 80 J, hiệu suất 20%."])]),
   (r"Nhận biết sự chuyển hoá năng lượng", r"Xác định dạng năng lượng đầu vào và các dạng năng lượng đầu ra.",
    [(r"Nêu sự chuyển hoá năng lượng khi thả quả bóng từ trên cao xuống.", [
      r"Ở trên cao, bóng đứng yên: có thế năng hấp dẫn lớn, động năng bằng 0.",
      r"Khi rơi: độ cao giảm (thế năng giảm), tốc độ tăng (động năng tăng) ⇒ thế năng chuyển hoá thành động năng.",
      r"Khi chạm đất: một phần chuyển thành thế năng đàn hồi (bóng méo), nhiệt và âm thanh.",
      r"Vậy thế năng hấp dẫn → động năng → thế năng đàn hồi, nhiệt năng, năng lượng âm."])]),
  ]),
 U(r"Năng lượng hao phí. Năng lượng tái tạo. Tiết kiệm năng lượng", [
   r"<b>Năng lượng tái tạo</b>: lấy từ nguồn liên tục, gần như vô hạn (Mặt Trời, gió, nước, sinh khối, địa nhiệt); ít gây ô nhiễm.",
   r"<b>Năng lượng không tái tạo</b>: than đá, dầu mỏ, khí tự nhiên — cạn kiệt dần, gây ô nhiễm khi đốt.",
   r"Tiết kiệm năng lượng: tắt thiết bị khi không dùng, dùng đèn LED, tận dụng ánh sáng tự nhiên, đi xe đạp, phương tiện công cộng.",
  ], S(360, 128, C(70, 50, 24, "s f1"), *[L(70 + 30 * math.cos(a), 50 + 30 * math.sin(a), 70 + 40 * math.cos(a), 50 + 40 * math.sin(a), "s a") for a in [i * math.pi / 4 for i in range(8)]],
      L(190, 100, 190, 40, "s"), *[L(190, 40, 190 + 30 * math.cos(a), 40 + 30 * math.sin(a), "s") for a in [-math.pi / 2, math.pi / 6, 5 * math.pi / 6]], T(70, 105, "Mặt Trời", "t sm"), T(190, 112, "gió", "t sm"), R(255, 55, 70, 45, "s f2", 4), T(290, 82, "than, dầu", "t sm"), T(290, 112, "không tái tạo", "t sm a"), cap="Năng lượng tái tạo và không tái tạo"),
  [(r"Đề xuất cách tiết kiệm năng lượng", r"Xem thiết bị nào hao phí nhiều/không cần thiết → thay thế, tắt, hoặc dùng nguồn tái tạo.",
    [(r"Đèn sợi đốt 60 W và đèn LED 9 W sáng như nhau. Mỗi ngày bật 5 giờ, dùng đèn LED tiết kiệm bao nhiêu điện năng trong 30 ngày (tính ra kW·h)?", [
      r"Công suất chênh lệch: $60-9=51$ W $=0{,}051$ kW.",
      r"Thời gian dùng trong 30 ngày: $5\cdot30=150$ giờ.",
      r"Điện năng tiết kiệm: $0{,}051\cdot150=7{,}65$ kW·h.",
      r"Vậy dùng đèn LED tiết kiệm khoảng $7{,}65$ kW·h (≈ 7,65 số điện) mỗi tháng."])]),
  ]),
 ]),
CH(r"Chương X. Trái Đất và bầu trời", [
  r"Trái Đất tự quay quanh trục từ Tây sang Đông nên ta thấy Mặt Trời mọc ở đằng Đông, lặn ở đằng Tây; có ngày và đêm.",
  r"Mặt Trăng không tự phát sáng; ta thấy các <b>pha Mặt Trăng</b> thay đổi theo chu kì khoảng 29,5 ngày.",
  r"<b>Hệ Mặt Trời</b> gồm Mặt Trời và 8 hành tinh; hệ Mặt Trời nằm trong <b>Ngân Hà</b>.",
 ], [
 U(r"Chuyển động nhìn thấy của Mặt Trời và Mặt Trăng", [
   r"Trái Đất tự quay quanh trục một vòng hết khoảng 24 giờ; nửa được chiếu sáng là ban ngày, nửa còn lại là ban đêm.",
   r"Mặt Trăng quay quanh Trái Đất; phần được Mặt Trời chiếu sáng mà ta thấy thay đổi tạo các pha: trăng mới (không trăng) → trăng lưỡi liềm → bán nguyệt → trăng tròn → …",
   r"Trăng tròn vào khoảng ngày 15 âm lịch; không trăng vào khoảng ngày 30 (1) âm lịch.",
  ], S(360, 120, C(60, 60, 26, "s f1"), T(60, 105, "Mặt Trời", "t sm"), Ar(90, 60, 130, 60), C(200, 60, 30, "s f2"), '<path class="s" d="M200 30 A30 30 0 0 1 200 90 Z" style="fill:currentColor;opacity:.25"/>', T(200, 105, "Trái Đất", "t sm"),
      T(170, 22, "ngày", "t sm a"), T(232, 22, "đêm", "t sm"), C(310, 60, 12, "s"), T(310, 95, "Mặt Trăng", "t sm"), cap="Nửa Trái Đất hướng về Mặt Trời là ban ngày"),
  [(r"Giải thích hiện tượng ngày – đêm", r"Dựa vào: Trái Đất hình cầu được Mặt Trời chiếu sáng một nửa, và tự quay quanh trục.",
    [(r"Vì sao ở Việt Nam ta thấy Mặt Trời mọc ở đằng Đông và lặn ở đằng Tây?", [
      r"Trái Đất tự quay quanh trục theo chiều từ Tây sang Đông.",
      r"Người đứng trên Trái Đất quay cùng Trái Đất nên thấy Mặt Trời chuyển động ngược lại, từ Đông sang Tây.",
      r"Buổi sáng, nơi ta ở quay dần vào vùng được chiếu sáng, thấy Mặt Trời xuất hiện ở phía Đông; chiều tối quay ra vùng tối, Mặt Trời khuất ở phía Tây.",
      r"Vậy đó là chuyển động nhìn thấy (biểu kiến) do Trái Đất tự quay từ Tây sang Đông."])]),
  ]),
 U(r"Hệ Mặt Trời và Ngân Hà", [
   r"Thứ tự 8 hành tinh tính từ Mặt Trời: <b>Thuỷ – Kim – Trái Đất – Hoả – Mộc – Thổ – Thiên Vương – Hải Vương</b>.",
   r"Các hành tinh chuyển động quanh Mặt Trời theo quỹ đạo gần tròn; hành tinh càng xa Mặt Trời thì chu kì quay quanh Mặt Trời càng lớn.",
   r"<b>Ngân Hà</b> là thiên hà chứa hệ Mặt Trời, gồm hàng trăm tỉ ngôi sao; nhìn từ Trái Đất như một dải sáng vắt ngang bầu trời đêm.",
   r"Khoảng cách trong thiên văn đo bằng <b>đơn vị thiên văn (AU)</b> ≈ 150 triệu km (khoảng cách Trái Đất – Mặt Trời) hoặc <b>năm ánh sáng</b>.",
  ], S(360, 100, C(25, 45, 18, "s f1"), *[C(60 + i * 37, 45, r, "s f2" if i == 2 else "s") for i, r in enumerate([3, 5, 5, 4, 11, 10, 7, 7])],
      *[T(60 + i * 37, 75 + 14 * (i % 2), n, "t sm") for i, n in enumerate(["Thuỷ", "Kim", "T.Đất", "Hoả", "Mộc", "Thổ", "T.Vương", "H.Vương"])], cap="Thứ tự các hành tinh trong hệ Mặt Trời (không theo tỉ lệ)"),
  [(r"Tính thời gian ánh sáng truyền đi", r"Thời gian $t=\dfrac{s}{v}$, tốc độ ánh sáng $v\approx300\,000$ km/s.",
    [(r"Khoảng cách từ Mặt Trời đến Trái Đất khoảng 150 triệu km. Ánh sáng từ Mặt Trời đến Trái Đất mất bao lâu?", [
      r"Quãng đường $s=150\,000\,000$ km; tốc độ ánh sáng $v=300\,000$ km/s.",
      r"Thời gian: $t=\dfrac{s}{v}=\dfrac{150\,000\,000}{300\,000}=500$ s.",
      r"Đổi: $500$ s $=8$ phút $20$ giây.",
      r"Vậy ánh sáng Mặt Trời đến Trái Đất mất khoảng 8 phút 20 giây."])]),
  ]),
 ]),
]

G = {"6": G6}
