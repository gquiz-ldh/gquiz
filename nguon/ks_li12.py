# Sổ tay Vật lí 12 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
import math
SUBJ = "Vật lí"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def box(x, y, w, h, lines, c="s f1", tc="t sm"):
    """Hộp bo góc có các dòng chữ căn giữa."""
    out = R(x, y, w, h, c, 8); n = len(lines); y0 = y + h / 2 - (n - 1) * 7 + 4
    for i, s in enumerate(lines): out += T(x + w / 2, y0 + 14 * i, s, tc)
    return out

def mol(x, y, r=6, c="s f1"):
    """Một phân tử (hình tròn nhỏ)."""
    return C(x, y, r, c)

def wavy(x, y1, y2, a=4, n=3):
    """Đường lượn sóng thẳng đứng (hơi nước bốc lên) từ y1 xuống y2."""
    pts = []
    for i in range(25):
        yy = y1 + (y2 - y1) * i / 24; pts.append((x + a * math.sin(i / 24 * n * 2 * math.pi), yy))
    return P(pts, "s thin", False)

def piston(x, y, w, h, hp, lab=""):
    """Xi lanh (mở trên) chứa khí, pít-tông ở độ cao hp tính từ đáy."""
    out = P([(x, y), (x, y + h), (x + w, y + h), (x + w, y)], "s", False)
    yp = y + h - hp
    out += R(x + 2, yp, w - 4, h - hp, "s f1") + R(x + 1, yp - 9, w - 2, 9, "s f2") + L(x + w / 2, yp - 9, x + w / 2, y - 12, "s")
    if lab: out += T(x + w / 2, yp + (h - hp) / 2 + 4, lab, "t sm")
    return out

def cross(x, y, r=4):
    """Kí hiệu vectơ hướng vào trong mặt phẳng hình."""
    return L(x - r, y - r, x + r, y + r, "s thin") + L(x - r, y + r, x + r, y - r, "s thin")

G12 = []

# ======================= CHƯƠNG I. VẬT LÍ NHIỆT =======================
G12.append(CH(r"Chương I. Vật lí nhiệt", [
  r"Mô hình động học phân tử: vật chất gồm các phân tử chuyển động không ngừng; nhiệt độ càng cao chuyển động càng nhanh; giữa các phân tử có lực hút và lực đẩy.",
  r"Nội năng $U$ = tổng động năng và thế năng tương tác của các phân tử; định luật I: $\Delta U=A+Q$ (nhận vào: dương, truyền ra: âm).",
  r"Thang Kelvin: $T\,(\mathrm K)=t\,(^\circ\mathrm C)+273$; độ chênh lệch $\Delta T=\Delta t$; 0 K là nhiệt độ không tuyệt đối.",
  r"Nhiệt lượng: $Q=mc\Delta t$ (đổi nhiệt độ), $Q=\lambda m$ (nóng chảy), $Q=Lm$ (hoá hơi); cân bằng nhiệt: $Q_{toả}=Q_{thu}$.",
 ], [
 U(r"Bài 1. Cấu trúc của chất. Sự chuyển thể", [
   r"<b>Mô hình động học phân tử</b>: (1) vật chất được cấu tạo từ các hạt rất nhỏ gọi là phân tử (hoặc nguyên tử); (2) các phân tử <b>chuyển động hỗn loạn không ngừng</b>, nhiệt độ càng cao thì chuyển động càng nhanh; (3) giữa các phân tử có <b>lực hút và lực đẩy</b> (gọi chung là lực liên kết phân tử). Chuyển động Brown của hạt phấn hoa trong nước và hiện tượng khuếch tán là bằng chứng cho chuyển động hỗn loạn của phân tử.",
   r"<b>Chất rắn</b>: các phân tử ở rất gần nhau, lực liên kết mạnh, mỗi phân tử chỉ dao động quanh một vị trí cân bằng cố định ⇒ có hình dạng và thể tích riêng. Chất rắn kết tinh (muối ăn, kim loại) có cấu trúc tinh thể và nhiệt độ nóng chảy xác định; chất rắn vô định hình (thuỷ tinh, nhựa đường) không có nhiệt độ nóng chảy xác định.",
   r"<b>Chất lỏng</b>: các phân tử gần nhau nhưng xa hơn chất rắn, dao động quanh vị trí cân bằng không cố định mà luôn dịch chuyển ⇒ có thể tích riêng nhưng không có hình dạng riêng (lấy hình dạng bình chứa). <b>Chất khí</b>: các phân tử ở rất xa nhau (so với kích thước của chúng), lực liên kết rất yếu, chuyển động hỗn loạn về mọi phía ⇒ không có hình dạng và thể tích riêng, dễ nén.",
   r"<b>Sự chuyển thể</b>: nóng chảy (rắn → lỏng), đông đặc (lỏng → rắn), hoá hơi (lỏng → khí, gồm <b>bay hơi</b> xảy ra ở mặt thoáng tại mọi nhiệt độ và <b>sôi</b> xảy ra cả trong lòng chất lỏng ở nhiệt độ sôi xác định), ngưng tụ (khí → lỏng), thăng hoa (rắn → khí, ví dụ băng phiến, đá khô) và ngưng kết (khí → rắn).",
   r"Lưu ý hay nhầm: trong khi nóng chảy (với chất rắn kết tinh) hoặc sôi, nhiệt độ của chất <b>không đổi</b> dù vẫn nhận nhiệt; nhiệt lượng nhận vào dùng để phá vỡ liên kết giữa các phân tử. Tốc độ bay hơi tăng khi nhiệt độ cao, diện tích mặt thoáng lớn, có gió.",
  ], S(420, 200, T(80, 20, "Rắn", "t b"), T(210, 20, "Lỏng", "t b"), T(340, 20, "Khí", "t b"),
      R(25, 30, 110, 100, "s", 6), R(155, 30, 110, 100, "s", 6), R(285, 30, 110, 100, "s", 6),
      *[mol(40 + 20 * i, 48 + 22 * j) for i in range(5) for j in range(4)],
      *[mol(172 + 19 * i + (3 if (i + j) % 2 else -3), 76 + 18 * j + (2 if i % 3 == 0 else -2)) for i in range(5) for j in range(3)],
      L(157, 62, 263, 62, "s d"),
      *[mol(x, y) + Ar(x, y, x + dx, y + dy, "s thin") for (x, y, dx, dy) in [(305, 50, 13, 6), (360, 46, -12, 8), (330, 82, 10, -10), (378, 104, -4, 14), (305, 112, 14, -2), (345, 118, -12, -6), (375, 66, 8, 10)]],
      T(80, 150, "xếp trật tự, rất gần", "t sm"), T(80, 166, "dao động tại chỗ", "t sm"),
      T(210, 150, "gần nhau, trật tự gần", "t sm"), T(210, 166, "dao động và dịch chuyển", "t sm"),
      T(340, 150, "rất xa nhau", "t sm"), T(340, 166, "hỗn loạn, tự do", "t sm"),
      T(210, 192, "Khoảng cách phân tử tăng, lực liên kết giảm dần →", "t sm a"),
      cap="Sắp xếp và chuyển động của phân tử ở ba thể rắn, lỏng, khí"),
  [(r"Giải thích tính chất các thể bằng mô hình phân tử", r"Dựa vào khoảng cách, lực liên kết và kiểu chuyển động của phân tử ở mỗi thể: liên kết mạnh → giữ hình dạng; khoảng cách lớn → dễ nén.",
    [(r"Vì sao chất khí dễ nén còn chất lỏng và chất rắn rất khó nén? Vì sao chất khí luôn chiếm đầy bình chứa?", [
      r"Ở thể khí, khoảng cách giữa các phân tử rất lớn so với kích thước phân tử, nên khi nén chỉ làm giảm khoảng trống giữa chúng.",
      r"Ở thể lỏng và rắn, các phân tử đã ở rất gần nhau; nén thêm thì lực đẩy giữa các phân tử tăng rất mạnh, cản lại.",
      r"Lực liên kết giữa các phân tử khí rất yếu, chúng chuyển động hỗn loạn về mọi phía cho tới khi va chạm thành bình.",
      r"Vậy chất khí dễ nén và chiếm đầy bình chứa do phân tử khí ở xa nhau, liên kết yếu và chuyển động tự do; chất lỏng, rắn khó nén vì phân tử đã rất gần nhau."])]),
   (r"Nhận biết các quá trình chuyển thể", r"Xác định thể ban đầu và thể lúc sau; phân biệt bay hơi (ở mặt thoáng, mọi nhiệt độ) với sôi (cả trong lòng chất lỏng, nhiệt độ xác định).",
    [(r"Gọi tên quá trình chuyển thể: (a) sương đọng trên lá cây buổi sáng; (b) viên băng phiến nhỏ dần trong tủ quần áo; (c) nước trong ao cạn dần vào mùa hè; (d) nến chảy thành giọt rồi cứng lại.", [
      r"(a) Hơi nước trong không khí → giọt nước: ngưng tụ.",
      r"(b) Băng phiến rắn → hơi, không qua thể lỏng: thăng hoa.",
      r"(c) Nước ở mặt thoáng → hơi ở nhiệt độ thường: bay hơi.",
      r"(d) Nến rắn → lỏng (nóng chảy), rồi lỏng → rắn (đông đặc).",
      r"Vậy (a) ngưng tụ, (b) thăng hoa, (c) bay hơi, (d) nóng chảy rồi đông đặc."])]),
  ]),
 U(r"Bài 2. Nội năng. Định luật I của nhiệt động lực học", [
   r"<b>Nội năng</b> $U$ của một vật là tổng động năng (do chuyển động nhiệt) và thế năng (do tương tác) của các phân tử cấu tạo nên vật. Động năng phân tử phụ thuộc nhiệt độ, thế năng tương tác phụ thuộc khoảng cách giữa các phân tử, tức phụ thuộc thể tích ⇒ $U$ phụ thuộc nhiệt độ và thể tích. Đơn vị: jun (J).",
   r"<b>Hai cách làm thay đổi nội năng</b>: <b>thực hiện công</b> (cọ xát, nén khí – có sự chuyển hoá cơ năng thành nội năng) và <b>truyền nhiệt</b> (cho tiếp xúc với vật nóng hơn – nội năng truyền trực tiếp, không có thực hiện công). Phần nội năng vật nhận thêm hay mất bớt trong quá trình truyền nhiệt gọi là <b>nhiệt lượng</b> $Q$.",
   r"<b>Định luật I của nhiệt động lực học</b>: độ biến thiên nội năng của hệ bằng tổng công và nhiệt lượng mà hệ nhận được: $\Delta U=A+Q$. Quy ước dấu: $Q&gt;0$ hệ nhận nhiệt, $Q&lt;0$ hệ toả nhiệt; $A&gt;0$ hệ nhận công (bị nén), $A&lt;0$ hệ thực hiện công (khí dãn nở).",
   r"Đây là sự vận dụng định luật bảo toàn năng lượng cho các hiện tượng nhiệt. Ví dụ động cơ nhiệt: khí nhận nhiệt $Q&gt;0$ và sinh công $A&lt;0$. Lưu ý hay nhầm: nhiều sách viết $Q=\Delta U+A'$ với $A'$ là công hệ <b>sinh ra</b>, khi đó $A'=-A$.",
  ], S(420, 190, T(210, 30, r"$\Delta U = A + Q$", "t b"),
      box(160, 60, 100, 70, ["Hệ (khối khí)", "nội năng U"]),
      Ar(40, 80, 158, 80, "s a"), T(97, 72, "Nhận nhiệt: Q &gt; 0", "t sm a"),
      Ar(158, 112, 40, 112, "s"), T(97, 128, "Toả nhiệt: Q &lt; 0", "t sm"),
      Ar(380, 80, 262, 80, "s a"), T(322, 72, "Nhận công: A &gt; 0", "t sm a"),
      Ar(262, 112, 380, 112, "s"), T(322, 128, "Sinh công: A &lt; 0", "t sm"),
      T(210, 170, "Năng lượng hệ nhận vào mang dấu dương, truyền ra ngoài mang dấu âm", "t sm"),
      cap="Quy ước dấu của công A và nhiệt lượng Q trong định luật I"),
  [(r"Vận dụng định luật I", r"Xác định dấu của $A$ và $Q$ theo quy ước (nhận: dương; cho: âm) rồi thay vào $\Delta U=A+Q$.",
    [(r"Người ta truyền cho khí trong xi lanh nhiệt lượng 100 J. Khí nở ra, thực hiện công 70 J đẩy pít-tông lên. Tính độ biến thiên nội năng của khí.", [
      r"Khí nhận nhiệt: $Q=+100$ J; khí thực hiện công: $A=-70$ J.",
      r"$\Delta U=A+Q=-70+100=30$ J.",
      r"Vậy nội năng của khí tăng 30 J."]),
     (r"Nén khí trong xi lanh bằng công 250 J, đồng thời khí truyền ra môi trường nhiệt lượng 80 J. Nội năng của khí thay đổi bao nhiêu?", [
      r"Khí nhận công: $A=+250$ J; khí toả nhiệt: $Q=-80$ J.",
      r"$\Delta U=250+(-80)=170$ J.",
      r"Vậy nội năng của khí tăng 170 J."])]),
   (r"Nhận biết cách làm thay đổi nội năng", r"Có lực thực hiện công (cọ xát, nén, va đập) → thực hiện công; tiếp xúc vật nóng/lạnh hơn, bức xạ → truyền nhiệt.",
    [(r"Nội năng thay đổi bằng cách nào: (a) xoa hai bàn tay vào nhau thấy ấm; (b) thả thìa kim loại vào cốc nước nóng; (c) bơm xe đạp, thân bơm nóng lên?", [
      r"(a) Lực ma sát thực hiện công làm tay nóng lên: thực hiện công.",
      r"(b) Nước nóng truyền nội năng sang thìa: truyền nhiệt.",
      r"(c) Không khí bị nén (nhận công) nóng lên rồi làm nóng thân bơm: chủ yếu do thực hiện công.",
      r"Vậy (a), (c) là thực hiện công; (b) là truyền nhiệt."])]),
  ]),
 U(r"Bài 3. Nhiệt độ. Thang nhiệt độ – Nhiệt kế", [
   r"<b>Nhiệt độ</b> là đại lượng đặc trưng cho mức độ nóng, lạnh của vật; theo mô hình phân tử, nhiệt độ càng cao thì động năng trung bình của chuyển động hỗn loạn của phân tử càng lớn. Khi hai vật tiếp xúc, nhiệt năng tự truyền từ vật có nhiệt độ cao hơn sang vật có nhiệt độ thấp hơn cho tới khi nhiệt độ bằng nhau (<b>cân bằng nhiệt</b>).",
   r"<b>Thang Celsius</b> (°C): lấy nhiệt độ nước đá đang tan ở áp suất 1 atm là 0 °C và nhiệt độ nước sôi là 100 °C, chia khoảng giữa thành 100 phần. <b>Thang Kelvin</b> (K, nhiệt độ tuyệt đối, đơn vị SI): 0 K là <b>nhiệt độ không tuyệt đối</b> – ở đó động năng chuyển động nhiệt của phân tử nhỏ nhất (coi bằng 0); độ chia 1 K bằng 1 °C.",
   r"Liên hệ: $T\,(\mathrm K)=t\,(^\circ\mathrm C)+273{,}15\approx t+273$; độ chênh nhiệt độ $\Delta T\,(\mathrm K)=\Delta t\,(^\circ\mathrm C)$. Thang Fahrenheit (°F, dùng ở Mỹ): $t_F=1{,}8\,t_C+32$; nước đá tan ở 32 °F, nước sôi ở 212 °F.",
   r"<b>Nhiệt kế</b> hoạt động dựa trên sự thay đổi theo nhiệt độ của một đại lượng vật lí: sự nở vì nhiệt của chất lỏng (nhiệt kế thuỷ ngân, rượu), điện trở hoặc suất điện động của cặp nhiệt điện (nhiệt kế điện tử), bức xạ hồng ngoại (nhiệt kế đo trán). Nhiệt kế y tế có giới hạn đo khoảng 35 °C – 42 °C.",
  ], S(420, 225, T(120, 20, "Celsius", "t b"), T(300, 20, "Kelvin", "t b"),
      L(120, 32, 120, 185, "s"), L(300, 32, 300, 185, "s"),
      *[L(114, y, 126, y, "s") + L(294, y, 306, y, "s") + L(130, y, 290, y, "s d") for y in (45, 110, 180)],
      T(108, 49, "100 °C", "t sm", "end"), T(108, 114, "0 °C", "t sm", "end"), T(108, 184, "−273 °C", "t sm", "end"),
      T(312, 49, "373 K", "t sm", "start"), T(312, 114, "273 K", "t sm", "start"), T(312, 184, "0 K", "t sm", "start"),
      T(210, 40, "nước sôi (1 atm)", "t sm a"), T(210, 105, "nước đá đang tan", "t sm a"), T(210, 175, "không độ tuyệt đối", "t sm a"),
      P([(116, 140), (124, 145), (116, 150), (124, 155)], "s thin", False), P([(296, 140), (304, 145), (296, 150), (304, 155)], "s thin", False),
      T(210, 214, r"$T\,(\mathrm K) = t\,(^\circ\mathrm C) + 273$", "t"),
      cap="So sánh thang nhiệt độ Celsius và Kelvin (đoạn gấp khúc: trục bị rút ngắn)"),
  [(r"Đổi giữa các thang nhiệt độ", r"$T=t+273$ (K); $t_F=1{,}8t_C+32$ (°F); độ chênh lệch nhiệt độ theo K và °C bằng nhau.",
    [(r"Nhiệt độ cơ thể người khoẻ mạnh là 37 °C. Đổi sang kelvin và độ Fahrenheit. Nếu cơ thể sốt tăng thêm 2 °C thì độ tăng nhiệt độ theo thang Kelvin là bao nhiêu?", [
      r"$T=37+273=310$ K.",
      r"$t_F=1{,}8\cdot37+32=98{,}6$ °F.",
      r"Độ chia của hai thang Celsius, Kelvin bằng nhau nên $\Delta T=\Delta t=2$ K.",
      r"Vậy 37 °C ứng với 310 K và 98,6 °F; tăng 2 °C cũng là tăng 2 K."])]),
   (r"Chiều truyền nhiệt và cân bằng nhiệt", r"So sánh nhiệt độ (đổi cùng một thang): nhiệt truyền từ vật nóng hơn sang vật lạnh hơn đến khi nhiệt độ bằng nhau.",
    [(r"Một miếng sắt ở 300 K được thả vào cốc nước ở 50 °C. Nhiệt truyền theo chiều nào? Khi cân bằng, nhiệt độ chung nằm trong khoảng nào?", [
      r"Đổi: 300 K ứng với $t=300-273=27$ °C.",
      r"Nước (50 °C) nóng hơn sắt (27 °C) nên nhiệt truyền từ nước sang sắt.",
      r"Nhiệt độ cân bằng phải nằm giữa hai nhiệt độ ban đầu.",
      r"Vậy nhiệt truyền từ nước sang miếng sắt và nhiệt độ cân bằng nằm trong khoảng 27 °C đến 50 °C."])]),
  ]),
 U(r"Bài 4. Nhiệt dung riêng", [
   r"<b>Nhiệt dung riêng</b> $c$ của một chất là nhiệt lượng cần truyền cho 1 kg chất đó để nhiệt độ tăng thêm 1 K (hay 1 °C). Đơn vị: J/(kg·K). Nước có nhiệt dung riêng rất lớn (khoảng 4 200 J/(kg·K)) nên được dùng làm chất làm mát và giúp khí hậu vùng ven biển điều hoà hơn.",
   r"<b>Công thức nhiệt lượng</b> trao đổi khi vật thay đổi nhiệt độ (không chuyển thể): $Q=mc\Delta T=mc(t_2-t_1)$. $Q&gt;0$: vật thu nhiệt (nóng lên); $Q&lt;0$: vật toả nhiệt (nguội đi). Nhiệt lượng tỉ lệ với khối lượng, nhiệt dung riêng và độ tăng nhiệt độ.",
   r"<b>Đo nhiệt dung riêng</b> của nước: dùng nhiệt lượng kế có dây điện trở, oát kế hoặc joule kế đo năng lượng điện cung cấp $Q=P\,\tau$, nhiệt kế đo nhiệt độ, cân đo khối lượng. Khi bỏ qua hao phí: $c=\dfrac{P\tau}{m\Delta T}$. Cần khuấy đều và hạn chế toả nhiệt ra môi trường.",
   r"<b>Phương trình cân bằng nhiệt</b> (hệ cô lập): $Q_{toả}=Q_{thu}$. Khi trộn hai lượng cùng một chất lỏng không chuyển thể: $t=\dfrac{m_1t_1+m_2t_2}{m_1+m_2}$. Lưu ý: luôn đổi khối lượng ra kg; $\Delta t$ là độ lớn chênh lệch nhiệt độ.",
  ], S(420, 200, table(20, 20, [["Chất", "c (J/kg·K)"], ["Nước", "4 200"], ["Nước đá", "2 100"], ["Nhôm", "880"], ["Sắt, thép", "460"], ["Đồng", "380"], ["Chì", "130"]], [110, 110], rh=22),
      T(330, 50, r"$Q = mc\Delta t$", "t b"),
      T(260, 82, "Q: nhiệt lượng (J)", "t sm", "start"), T(260, 102, "m: khối lượng (kg)", "t sm", "start"),
      T(260, 122, "c: nhiệt dung riêng", "t sm", "start"), T(260, 142, "Δt: độ tăng nhiệt độ", "t sm", "start"),
      T(120, 192, "(giá trị gần đúng)", "t sm g"),
      cap="Nhiệt dung riêng của một số chất và công thức tính nhiệt lượng"),
  [(r"Tính nhiệt lượng thu vào hoặc toả ra", r"$Q=mc\Delta t$; đổi khối lượng sang kg; vật gồm nhiều phần (ấm + nước) thì cộng nhiệt lượng từng phần.",
    [(r"Một ấm nhôm khối lượng 0,5 kg chứa 2 kg nước ở 20 °C. Tính nhiệt lượng cần để đun sôi nước (100 °C). Biết $c_{nước}=4\,200$ J/(kg·K), $c_{nhôm}=880$ J/(kg·K).", [
      r"Độ tăng nhiệt độ: $\Delta t=100-20=80$ °C.",
      r"Nước: $Q_1=2\cdot4200\cdot80=672\,000$ J.",
      r"Ấm: $Q_2=0{,}5\cdot880\cdot80=35\,200$ J.",
      r"Vậy cần $Q=Q_1+Q_2=707\,200$ J $\approx7{,}07\cdot10^5$ J."])]),
   (r"Đo nhiệt dung riêng – cân bằng nhiệt", r"Năng lượng điện $Q=P\tau$ (hoặc số chỉ joule kế); $c=\dfrac{Q}{m\Delta t}$. Trộn chất: lập $Q_{toả}=Q_{thu}$ rồi giải tìm nhiệt độ cân bằng.",
    [(r"Đun 0,4 kg nước bằng dây điện trở, joule kế chỉ năng lượng đã cung cấp là 33 600 J thì nhiệt độ nước tăng từ 20 °C lên 40 °C. Tính nhiệt dung riêng của nước (bỏ qua hao phí).", [
      r"$\Delta t=40-20=20$ °C.",
      r"$c=\dfrac{Q}{m\Delta t}=\dfrac{33\,600}{0{,}4\cdot20}=4\,200$ J/(kg·K).",
      r"Vậy nhiệt dung riêng đo được của nước là 4 200 J/(kg·K)."]),
     (r"Trộn 0,2 kg nước ở 80 °C với 0,3 kg nước ở 20 °C. Bỏ qua trao đổi nhiệt với bình và môi trường. Tìm nhiệt độ cân bằng.", [
      r"Nước nóng toả: $Q_1=0{,}2c(80-t)$; nước lạnh thu: $Q_2=0{,}3c(t-20)$.",
      r"$0{,}2(80-t)=0{,}3(t-20)\Rightarrow16-0{,}2t=0{,}3t-6\Rightarrow t=44$ °C.",
      r"Vậy nhiệt độ cân bằng là 44 °C."])]),
  ]),
 U(r"Bài 5. Nhiệt nóng chảy riêng", [
   r"Chất rắn kết tinh nóng chảy ở một nhiệt độ xác định gọi là <b>nhiệt độ nóng chảy</b> (nước đá: 0 °C ở 1 atm; chì: 327 °C; sắt: khoảng 1 538 °C). Trong suốt quá trình nóng chảy nhiệt độ không đổi; nhiệt nhận vào dùng để phá vỡ cấu trúc mạng tinh thể, làm tăng thế năng tương tác phân tử.",
   r"<b>Nhiệt nóng chảy riêng</b> $\lambda$ của một chất là nhiệt lượng cần cung cấp để làm nóng chảy hoàn toàn 1 kg chất đó ở nhiệt độ nóng chảy. Đơn vị J/kg. Nhiệt lượng cần cho khối lượng $m$ nóng chảy: $Q=\lambda m$. Nước đá: $\lambda\approx3{,}34\cdot10^5$ J/kg; nhôm $\approx3{,}97\cdot10^5$ J/kg; chì $\approx0{,}25\cdot10^5$ J/kg.",
   r"Khi <b>đông đặc</b> ở cùng nhiệt độ, 1 kg chất toả ra đúng nhiệt lượng $\lambda$. Chất rắn vô định hình (thuỷ tinh, nhựa) mềm dần khi đun, không có nhiệt độ nóng chảy và nhiệt nóng chảy riêng xác định.",
   r"<b>Đo $\lambda$ của nước đá</b>: cho nước đá đang tan vào bình nhiệt lượng kế có dây điện trở, dùng joule kế đo năng lượng $Q$ cung cấp, cân khối lượng $m$ nước đá đã tan: $\lambda=\dfrac{Q}{m}$. Bài toán từ nước đá dưới 0 °C thành nước trên 0 °C phải cộng 3 giai đoạn: nóng lên tới 0 °C, nóng chảy, rồi nước nóng lên.",
  ], S(420, 205, Ar(50, 178, 405, 178, "s ax"), Ar(50, 178, 50, 14, "s ax"), T(400, 196, "thời gian", "t sm", "end"), T(58, 22, "t (°C)", "t it", "start"),
      P([(50, 164.5), (83, 143.5), (149, 143.5), (231.5, 38.5), (347, 38.5), (380, 22.75)], "s a w", False),
      L(50, 143.5, 83, 143.5, "s d"), L(50, 38.5, 231.5, 38.5, "s d"),
      T(44, 147.5, "0", "t sm", "end"), T(44, 42.5, "100", "t sm", "end"), T(44, 168.5, "−20", "t sm", "end"),
      T(66, 174, "rắn", "t sm", "start"), T(116, 135, "rắn + lỏng", "t sm"), T(198, 100, "lỏng", "t sm", "start"),
      T(289, 30, "lỏng + hơi", "t sm"), T(370, 52, "hơi", "t sm", "start"),
      T(125, 158, "nóng chảy", "t sm g"), T(289, 55, "sôi", "t sm g"),
      cap="Đồ thị nhiệt độ theo thời gian khi đun nước đá từ −20 °C: hai đoạn nằm ngang là nóng chảy và sôi"),
  [(r"Nhiệt lượng nóng chảy, đông đặc", r"Ở đúng nhiệt độ nóng chảy: $Q=\lambda m$. Nếu chưa ở nhiệt độ nóng chảy thì thêm $Q=mc\Delta t$ cho từng giai đoạn.",
    [(r"Tính nhiệt lượng cần cung cấp để 0,5 kg nước đá ở −10 °C biến thành nước ở 20 °C. Biết $c_{đá}=2\,100$ J/(kg·K), $c_{nước}=4\,200$ J/(kg·K), $\lambda=3{,}34\cdot10^5$ J/kg.", [
      r"Nước đá từ −10 °C lên 0 °C: $Q_1=0{,}5\cdot2100\cdot10=10\,500$ J.",
      r"Nóng chảy ở 0 °C: $Q_2=\lambda m=3{,}34\cdot10^5\cdot0{,}5=167\,000$ J.",
      r"Nước từ 0 °C lên 20 °C: $Q_3=0{,}5\cdot4200\cdot20=42\,000$ J.",
      r"Vậy $Q=Q_1+Q_2+Q_3=219\,500$ J $\approx2{,}2\cdot10^5$ J."])]),
   (r"Xác định nhiệt nóng chảy riêng từ thí nghiệm", r"$\lambda=\dfrac{Q}{m}$ với $Q$ là năng lượng cung cấp (joule kế, $P\tau$) trong lúc nước đá tan, $m$ là khối lượng đã tan.",
    [(r"Dùng dây điện trở công suất 100 W nhúng vào nước đá đang tan. Sau 5 phút, khối lượng nước đá tan thêm là 90 g (bỏ qua hao phí). Tính nhiệt nóng chảy riêng của nước đá.", [
      r"Năng lượng cung cấp: $Q=P\tau=100\cdot300=30\,000$ J.",
      r"$\lambda=\dfrac{Q}{m}=\dfrac{30\,000}{0{,}09}\approx3{,}33\cdot10^5$ J/kg.",
      r"Vậy nhiệt nóng chảy riêng đo được của nước đá khoảng $3{,}33\cdot10^5$ J/kg."])]),
  ]),
 U(r"Bài 6. Nhiệt hoá hơi riêng", [
   r"<b>Sự sôi</b>: khi đun, ở một nhiệt độ xác định (nhiệt độ sôi) chất lỏng hoá hơi cả ở mặt thoáng và trong lòng chất lỏng (tạo bọt hơi). Nhiệt độ sôi phụ thuộc áp suất trên mặt chất lỏng: áp suất càng cao thì nhiệt độ sôi càng cao (nồi áp suất), lên núi cao nước sôi dưới 100 °C. Trong khi sôi, nhiệt độ chất lỏng không đổi.",
   r"<b>Nhiệt hoá hơi riêng</b> $L$ của một chất lỏng là nhiệt lượng cần để làm 1 kg chất lỏng đó hoá hơi hoàn toàn ở nhiệt độ xác định (thường là nhiệt độ sôi). Đơn vị J/kg. Nhiệt lượng cần cho khối lượng $m$ hoá hơi: $Q=Lm$. Nước ở 100 °C: $L\approx2{,}26\cdot10^6$ J/kg; rượu: $\approx0{,}9\cdot10^6$ J/kg.",
   r"Khi <b>ngưng tụ</b>, chất toả ra nhiệt lượng $Q=Lm$. Vì $L$ của nước rất lớn nên bỏng hơi nước 100 °C nguy hiểm hơn bỏng nước sôi 100 °C. Bay hơi lấy nhiệt từ chất lỏng và môi trường nên gây lạnh (mồ hôi bay hơi làm mát cơ thể).",
   r"<b>Đo $L$ của nước</b>: đặt ấm đun (hoặc bình có dây điện trở) trên cân điện tử, nối với joule kế. Khi nước đã sôi đều, ghi số chỉ joule kế và khối lượng tại hai thời điểm: $L=\dfrac{Q_2-Q_1}{m_1-m_2}$. Sai số do một phần nhiệt toả ra môi trường.",
  ], S(420, 175, box(15, 70, 80, 40, ["Nguồn điện"]), Ar(95, 90, 125, 90, "s"), box(127, 70, 80, 40, ["Joule kế"]), Ar(207, 90, 237, 90, "s"),
      P([(242, 70), (242, 118), (322, 118), (322, 70)], "s", False), R(244, 86, 76, 30, "s f1"), L(250, 108, 314, 108, "s a"),
      wavy(262, 62, 28), wavy(282, 62, 22), wavy(302, 62, 28), T(282, 16, "hơi nước", "t sm"),
      R(232, 120, 100, 20, "s f2", 4), T(282, 134, "cân điện tử", "t sm"), T(282, 158, "nước sôi trong ấm", "t sm"),
      T(380, 84, r"$L = \dfrac{Q}{m}$", "t b"), T(380, 112, "J/kg", "t sm"),
      cap="Bố trí đo nhiệt hoá hơi riêng của nước: joule kế đo Q, cân đo khối lượng nước đã hoá hơi"),
  [(r"Nhiệt lượng hoá hơi, ngưng tụ", r"Ở nhiệt độ sôi: $Q=Lm$; nếu phải đun từ nhiệt độ thấp hơn thì cộng thêm $mc\Delta t$.",
    [(r"Tính nhiệt lượng cần để 0,2 kg nước ở 25 °C sôi và hoá hơi hoàn toàn. Biết $c=4\,200$ J/(kg·K), $L=2{,}26\cdot10^6$ J/kg.", [
      r"Đun nước từ 25 °C lên 100 °C: $Q_1=0{,}2\cdot4200\cdot75=63\,000$ J.",
      r"Hoá hơi ở 100 °C: $Q_2=2{,}26\cdot10^6\cdot0{,}2=452\,000$ J.",
      r"Vậy $Q=Q_1+Q_2=515\,000$ J $=5{,}15\cdot10^5$ J."])]),
   (r"Xác định L từ số liệu thí nghiệm", r"$L=\dfrac{\Delta Q}{\Delta m}$: lấy độ tăng số chỉ joule kế chia cho khối lượng nước giảm đi trong cùng khoảng thời gian (khi nước đang sôi).",
    [(r"Khi nước trong ấm đang sôi, trong 1 phút số chỉ joule kế tăng 11 300 J và số chỉ của cân giảm 5 g. Tính nhiệt hoá hơi riêng của nước.", [
      r"$\Delta Q=11\,300$ J; $\Delta m=5\ \mathrm g=0{,}005$ kg.",
      r"$L=\dfrac{11\,300}{0{,}005}=2{,}26\cdot10^6$ J/kg.",
      r"Vậy nhiệt hoá hơi riêng của nước đo được là $2{,}26\cdot10^6$ J/kg."])]),
  ]),
 U(r"Bài 7. Bài tập về vật lí nhiệt", [
   r"<b>Các bước giải bài toán trao đổi nhiệt</b>: (1) xác định vật toả nhiệt, vật thu nhiệt và các giai đoạn (đổi nhiệt độ, chuyển thể); (2) viết nhiệt lượng cho từng giai đoạn; (3) lập phương trình $Q_{toả}=Q_{thu}$ (hệ cô lập) hoặc tính hiệu suất $H=\dfrac{Q_{có\ ích}}{Q_{toàn\ phần}}$; (4) giải và kiểm tra kết quả có hợp lí không.",
   r"Khi có nước đá và nước, cần <b>kiểm tra trạng thái cuối</b>: so sánh nhiệt lượng nước toả ra khi nguội tới 0 °C với nhiệt lượng cần để nước đá nóng chảy hết. Nếu không đủ thì nhiệt độ cuối là 0 °C và còn một phần nước đá.",
   r"Năng lượng điện chuyển thành nhiệt: $Q=P\tau=UI\tau$; nhiên liệu cháy toả $Q=qm$ ($q$: năng suất toả nhiệt). Định luật I: $\Delta U=A+Q$ áp dụng cho khí, động cơ nhiệt.",
  ], S(420, 185, table(25, 15, [["Quá trình", "Nhiệt lượng"], ["Tăng / giảm nhiệt độ", r"$Q = mc\Delta t$"], ["Nóng chảy / đông đặc", r"$Q = \lambda m$"], ["Hoá hơi / ngưng tụ", r"$Q = Lm$"], ["Cân bằng nhiệt", r"$Q_{toả} = Q_{thu}$"], ["Điện năng → nhiệt", r"$Q = P\tau$"]], [180, 190], rh=24),
      T(210, 178, "Đổi khối lượng ra kg, nhiệt lượng ra J", "t sm g"),
      cap="Tóm tắt công thức tính nhiệt lượng trong các quá trình"),
  [(r"Bài toán nước đá – nước", r"Tính $Q$ nước toả khi nguội về 0 °C và $Q$ nước đá cần để tan hết; so sánh để biết trạng thái cuối rồi lập phương trình cân bằng nhiệt.",
    [(r"Thả 50 g nước đá ở 0 °C vào 200 g nước ở 30 °C đựng trong bình cách nhiệt (bỏ qua nhiệt dung của bình). Tìm nhiệt độ cuối. Biết $\lambda=3{,}34\cdot10^5$ J/kg, $c=4\,200$ J/(kg·K).", [
      r"Nhiệt cần để đá tan hết: $\lambda m_1=3{,}34\cdot10^5\cdot0{,}05=16\,700$ J.",
      r"Nước nguội tới 0 °C toả tối đa: $0{,}2\cdot4200\cdot30=25\,200$ J &gt; 16 700 J ⇒ đá tan hết, nhiệt độ cuối $t&gt;0$.",
      r"Cân bằng: $0{,}2\cdot4200(30-t)=16\,700+0{,}05\cdot4200\,t\Rightarrow25\,200-840t=16\,700+210t$.",
      r"$1050t=8\,500\Rightarrow t\approx8{,}1$ °C.",
      r"Vậy đá tan hết và nhiệt độ cuối khoảng 8,1 °C."])]),
   (r"Hiệu suất thiết bị nhiệt", r"$H=\dfrac{Q_{có\ ích}}{Q_{toàn\ phần}}$, với $Q_{toàn\ phần}=P\tau$ (điện) hoặc $qm$ (nhiên liệu).",
    [(r"Một ấm điện 1 000 W đun 1,5 kg nước từ 20 °C đến sôi hết 10 phút. Tính hiệu suất của ấm. Biết $c=4\,200$ J/(kg·K).", [
      r"Nhiệt có ích: $Q_1=1{,}5\cdot4200\cdot80=504\,000$ J.",
      r"Điện năng tiêu thụ: $Q=P\tau=1000\cdot600=600\,000$ J.",
      r"$H=\dfrac{504\,000}{600\,000}=0{,}84$.",
      r"Vậy hiệu suất của ấm là 84%."])]),
  ]),
 ]))

# ======================= CHƯƠNG II. KHÍ LÍ TƯỞNG =======================
_brown = [(250, 120), (275, 95), (262, 70), (300, 82), (318, 52), (342, 78), (330, 108), (365, 115), (378, 85), (352, 60), (385, 45)]
G12.append(CH(r"Chương II. Khí lí tưởng", [
  r"Khí lí tưởng: phân tử coi là chất điểm, chỉ tương tác khi va chạm; áp suất khí do phân tử va chạm vào thành bình.",
  r"Boyle (T không đổi): $pV=$ hằng số; Charles (p không đổi): $\dfrac VT=$ hằng số; (V không đổi): $\dfrac pT=$ hằng số; nhiệt độ luôn dùng kelvin.",
  r"Phương trình trạng thái: $\dfrac{pV}{T}=$ hằng số; Clapeyron: $pV=nRT$ với $R=8{,}31$ J/(mol·K), $n=\dfrac mM=\dfrac N{N_A}$.",
  r"Áp suất theo mô hình động học: $p=\dfrac13\mu m\overline{v^2}$; động năng tịnh tiến trung bình $\overline{W_đ}=\dfrac32kT$, $k=1{,}38\cdot10^{-23}$ J/K.",
 ], [
 U(r"Bài 8. Mô hình động học phân tử chất khí", [
   r"<b>Lượng chất</b>: 1 mol là lượng chất chứa $N_A=6{,}02\cdot10^{23}$ hạt (số Avogadro). Số mol: $n=\dfrac{m}{M}=\dfrac{N}{N_A}$, với $M$ là khối lượng mol (g/mol, ví dụ $\mathrm{O_2}$: 32 g/mol, $\mathrm{H_2}$: 2 g/mol, $\mathrm{N_2}$: 28 g/mol). Ở điều kiện tiêu chuẩn (0 °C, 1 atm), 1 mol khí bất kì chiếm thể tích khoảng 22,4 lít.",
   r"<b>Mô hình động học phân tử chất khí</b>: (1) chất khí gồm rất nhiều phân tử có kích thước rất nhỏ so với khoảng cách giữa chúng; (2) các phân tử chuyển động hỗn loạn không ngừng, nhiệt độ càng cao chuyển động càng nhanh; (3) khi chuyển động, các phân tử va chạm với nhau và với thành bình, gây ra <b>áp suất</b> của chất khí lên thành bình.",
   r"<b>Khí lí tưởng</b> là mô hình trong đó các phân tử được coi là chất điểm, chỉ tương tác khi va chạm (bỏ qua lực tương tác khi chưa va chạm), va chạm là đàn hồi. Ở áp suất thấp và nhiệt độ không quá thấp, khí thực (không khí, $\mathrm{O_2}$, $\mathrm{N_2}$…) xử sự gần như khí lí tưởng.",
   r"<b>Chuyển động Brown</b>: các hạt nhỏ (phấn hoa, hạt khói) lơ lửng trong chất lỏng hoặc khí chuyển động hỗn loạn theo đường gấp khúc do bị các phân tử chất lưu va chạm không đều từ mọi phía – bằng chứng gián tiếp cho chuyển động hỗn loạn của phân tử. Lưu ý: hạt Brown không phải là phân tử.",
  ], S(420, 190, R(20, 30, 180, 120, "s", 4),
      *[mol(x, y, 5) + Ar(x, y, x + dx, y + dy, "s thin") for (x, y, dx, dy) in [(45, 55, 16, 8), (90, 48, -14, 10), (140, 60, 16, -8), (175, 100, 14, 6), (60, 100, -12, 12), (110, 95, 10, 14), (150, 130, -16, -4), (75, 132, 14, -10), (125, 125, 6, -16)]],
      T(110, 168, "phân tử khí chuyển động hỗn loạn", "t sm"), T(110, 182, "va chạm thành bình gây áp suất", "t sm"),
      R(230, 30, 175, 120, "s", 4), P(_brown, "s a", False), C(385, 45, 7, "s f2"), D(250, 120, "dot a"),
      T(318, 168, "đường đi của hạt Brown", "t sm"), T(318, 182, "(gấp khúc, hỗn loạn)", "t sm"),
      cap="Mô hình phân tử chất khí và quỹ đạo chuyển động Brown"),
  [(r"Tính số mol, số phân tử", r"$n=\dfrac{m}{M}$; $N=nN_A$; khối lượng một phân tử $m_0=\dfrac{M}{N_A}$ (đổi $M$ ra kg/mol).",
    [(r"Tính số mol và số phân tử có trong 8 g khí oxygen $\mathrm{O_2}$. Tính khối lượng của một phân tử $\mathrm{O_2}$.", [
      r"$n=\dfrac{m}{M}=\dfrac{8}{32}=0{,}25$ mol.",
      r"$N=nN_A=0{,}25\cdot6{,}02\cdot10^{23}\approx1{,}5\cdot10^{23}$ phân tử.",
      r"$m_0=\dfrac{M}{N_A}=\dfrac{0{,}032}{6{,}02\cdot10^{23}}\approx5{,}3\cdot10^{-26}$ kg.",
      r"Vậy có 0,25 mol, khoảng $1{,}5\cdot10^{23}$ phân tử; mỗi phân tử nặng khoảng $5{,}3\cdot10^{-26}$ kg."])]),
   (r"Giải thích hiện tượng bằng mô hình động học", r"Dùng các ý: phân tử chuyển động hỗn loạn không ngừng, tốc độ tăng theo nhiệt độ, va chạm thành bình gây áp suất.",
    [(r"Vì sao một quả bóng bay để ngoài nắng thì căng hơn, còn để trong tủ lạnh thì xẹp bớt?", [
      r"Ngoài nắng nhiệt độ tăng, các phân tử khí trong bóng chuyển động nhanh hơn, va chạm vào vỏ bóng mạnh hơn và thường xuyên hơn.",
      r"Áp suất khí trong bóng tăng nên vỏ bóng bị đẩy căng ra; trong tủ lạnh thì ngược lại.",
      r"Vậy độ căng của bóng thay đổi do tốc độ chuyển động nhiệt của phân tử khí (và áp suất) phụ thuộc vào nhiệt độ."])]),
  ]),
 U(r"Bài 9. Định luật Boyle", [
   r"<b>Trạng thái</b> của một lượng khí được xác định bởi ba <b>thông số trạng thái</b>: áp suất $p$ (Pa; 1 atm $\approx1{,}013\cdot10^5$ Pa; 1 mmHg $\approx133$ Pa), thể tích $V$ ($\mathrm{m^3}$; 1 L = 1 $\mathrm{dm^3}$ = $10^{-3}\ \mathrm{m^3}$) và nhiệt độ tuyệt đối $T$ (K). Quá trình biến đổi trạng thái khi nhiệt độ giữ không đổi gọi là <b>quá trình đẳng nhiệt</b>.",
   r"<b>Định luật Boyle</b>: trong quá trình đẳng nhiệt của một khối lượng khí xác định, áp suất tỉ lệ nghịch với thể tích: $pV=$ hằng số, hay $p_1V_1=p_2V_2$. Nén khí (V giảm) thì áp suất tăng.",
   r"<b>Đường đẳng nhiệt</b>: trong hệ toạ độ $(V,p)$ là một nhánh hyperbol; ứng với nhiệt độ cao hơn thì đường đẳng nhiệt nằm cao hơn ($T_2&gt;T_1$). Trong hệ $(T,p)$ hay $(T,V)$ là đường thẳng vuông góc với trục $T$.",
   r"<b>Thí nghiệm kiểm chứng</b>: xi lanh kín có pít-tông nối áp kế; dịch chuyển pít-tông thật chậm để nhiệt độ khí không đổi, ghi các cặp $(V,p)$ và tính tích $pV$ thấy gần như không đổi. Ứng dụng: bơm xe, ống tiêm, giải thích vì sao bọt khí nổi lên to dần.",
  ], (lambda g: S(420, 200, g.axes("V", "p", ticks=False), g.plot(lambda v: 4 / v, 0.7, 6, "s a w"), g.plot(lambda v: 7 / v, 1.2, 6, "s w"),
      g.dash(2, 2), g.dash(4, 1), g.pt(2, 2, "A"), g.pt(4, 1, "B"),
      T(g.X(2), g.oy + 16, "V₁", "t sm it"), T(g.X(4), g.oy + 16, "V₂", "t sm it"), T(g.ox - 6, g.Y(2) + 4, "p₁", "t sm it", "end"), T(g.ox - 6, g.Y(1) + 4, "p₂", "t sm it", "end"),
      T(g.X(6) + 4, g.Y(4 / 6) + 4, "T₁", "t sm it a", "start"), T(g.X(6) + 4, g.Y(7 / 6) - 2, "T₂", "t sm it", "start"),
      T(290, 50, "pV = hằng số", "t b"), T(290, 72, "T₂ &gt; T₁", "t sm"),
      cap="Các đường đẳng nhiệt trong hệ toạ độ (V, p) là những nhánh hyperbol"))(Ax(50, 170, 55, 24, 0, 6.2, 0, 6)),
  [(r"Áp dụng định luật Boyle", r"Xác định quá trình đẳng nhiệt; liệt kê $(p_1,V_1)$, $(p_2,V_2)$; dùng $p_1V_1=p_2V_2$ (hai vế cùng đơn vị, không cần đổi sang SI).",
    [(r"Một lượng khí có thể tích 10 L ở áp suất 1 atm. Nén đẳng nhiệt đến thể tích 4 L. Tính áp suất của khí lúc sau.", [
      r"Trạng thái 1: $p_1=1$ atm, $V_1=10$ L; trạng thái 2: $V_2=4$ L.",
      r"$p_2=\dfrac{p_1V_1}{V_2}=\dfrac{1\cdot10}{4}=2{,}5$ atm.",
      r"Vậy áp suất lúc sau là 2,5 atm."]),
     (r"Nén đẳng nhiệt một khối khí từ 6 L xuống còn 4 L thì áp suất tăng thêm 0,5 atm. Tìm áp suất ban đầu.", [
      r"$p_1\cdot6=(p_1+0{,}5)\cdot4\Rightarrow6p_1=4p_1+2$.",
      r"$p_1=1$ atm.",
      r"Vậy áp suất ban đầu của khí là 1 atm."])]),
   (r"Bọt khí trong nước", r"Áp suất ở độ sâu $h$: $p=p_0+\rho gh$; coi nhiệt độ không đổi rồi áp dụng $p_1V_1=p_2V_2$.",
    [(r"Một bọt khí ở đáy hồ sâu 10 m nổi lên mặt nước. Biết áp suất khí quyển $p_0=10^5$ Pa, $\rho=1\,000$ kg/m³, $g=10$ m/s², nhiệt độ không đổi. Thể tích bọt khí tăng bao nhiêu lần?", [
      r"Ở đáy: $p_1=p_0+\rho gh=10^5+1000\cdot10\cdot10=2\cdot10^5$ Pa; ở mặt nước: $p_2=10^5$ Pa.",
      r"$\dfrac{V_2}{V_1}=\dfrac{p_1}{p_2}=2$.",
      r"Vậy thể tích bọt khí tăng 2 lần khi nổi lên mặt nước."])]),
  ]),
 U(r"Bài 10. Định luật Charles", [
   r"<b>Quá trình đẳng áp</b> là quá trình biến đổi trạng thái của một lượng khí khi áp suất được giữ không đổi (ví dụ khí trong xi lanh có pít-tông chuyển động tự do, không ma sát).",
   r"<b>Định luật Charles</b>: trong quá trình đẳng áp của một khối lượng khí xác định, thể tích tỉ lệ thuận với nhiệt độ tuyệt đối: $\dfrac{V}{T}=$ hằng số, hay $\dfrac{V_1}{T_1}=\dfrac{V_2}{T_2}$. Nhiệt độ <b>bắt buộc</b> phải đổi ra kelvin.",
   r"<b>Đường đẳng áp</b> trong hệ toạ độ $(T,V)$ là đường thẳng có đường kéo dài đi qua gốc toạ độ (0 K). Ứng với áp suất lớn hơn thì đường đẳng áp có độ dốc nhỏ hơn ($p_2&gt;p_1$). Ngoại suy đường đẳng áp về $V=0$ cho thấy nhiệt độ thấp nhất có thể là 0 K ($-273$ °C).",
   r"Ứng dụng: khinh khí cầu (đốt nóng khí làm khí nở ra, khối lượng riêng giảm), quả bóng bàn bị móp ngâm nước nóng thì phồng lại. Lưu ý hay nhầm: $V$ tỉ lệ với $T$ (K) chứ không tỉ lệ với $t$ (°C).",
  ], (lambda g: S(420, 200, g.axes("T (K)", "V", ticks=False),
      L(g.X(0), g.Y(0), g.X(200), g.Y(2.5), "s d"), L(g.X(200), g.Y(2.5), g.X(390), g.Y(4.875), "s a w"),
      L(g.X(0), g.Y(0), g.X(200), g.Y(1.6), "s d"), L(g.X(200), g.Y(1.6), g.X(390), g.Y(3.12), "s w"),
      T(g.X(355), g.Y(4.44) - 8, "p₁", "t sm it a", "end"), T(g.X(365), g.Y(2.92) + 16, "p₂", "t sm it", "start"),
      L(g.X(273), g.oy - 3, g.X(273), g.oy + 3, "s thin"), T(g.X(273), g.oy + 16, "273", "t sm"),
      T(100, 120, "kéo dài tới 0 K", "t sm g", "start"), T(150, 40, "V/T = hằng số", "t b"), T(150, 60, "p₂ &gt; p₁", "t sm"),
      cap="Đường đẳng áp trong hệ (T, V): đường thẳng kéo dài qua gốc 0 K"))(Ax(70, 170, 0.8, 28, 0, 400, 0, 5)),
  [(r"Áp dụng định luật Charles", r"Đổi nhiệt độ ra kelvin $T=t+273$; dùng $\dfrac{V_1}{T_1}=\dfrac{V_2}{T_2}$.",
    [(r"Một lượng khí có thể tích 3 L ở 27 °C. Nung nóng đẳng áp đến 127 °C. Tính thể tích khí lúc sau.", [
      r"$T_1=27+273=300$ K; $T_2=127+273=400$ K.",
      r"$V_2=V_1\dfrac{T_2}{T_1}=3\cdot\dfrac{400}{300}=4$ L.",
      r"Vậy thể tích khí lúc sau là 4 L."]),
     (r"Đun nóng đẳng áp một khối khí thì thể tích tăng thêm 10% so với ban đầu, nhiệt độ ban đầu là 27 °C. Tính nhiệt độ lúc sau.", [
      r"$V_2=1{,}1V_1$; $T_1=300$ K.",
      r"$T_2=T_1\dfrac{V_2}{V_1}=300\cdot1{,}1=330$ K.",
      r"Vậy nhiệt độ lúc sau là 330 K, tức 57 °C."])]),
   (r"Đọc đồ thị đẳng áp", r"Đường thẳng qua gốc trong hệ $(T,V)$ là đẳng áp; so sánh áp suất: cùng $T$, đường nào có $V$ lớn hơn thì áp suất nhỏ hơn ($pV=nRT$).",
    [(r"Hai đường đẳng áp của cùng một lượng khí trong hệ toạ độ (T, V) có độ dốc lần lượt là $k_1$ và $k_2=2k_1$. So sánh áp suất $p_1$ và $p_2$.", [
      r"Với đường đẳng áp: $V=\dfrac{nR}{p}T$ nên độ dốc $k=\dfrac{nR}{p}$ tỉ lệ nghịch với $p$.",
      r"$k_2=2k_1\Rightarrow p_2=\dfrac{p_1}{2}$.",
      r"Vậy đường có độ dốc gấp đôi ứng với áp suất bằng một nửa: $p_1=2p_2$."])]),
  ]),
 U(r"Bài 11. Phương trình trạng thái của khí lí tưởng", [
   r"Kết hợp định luật Boyle và Charles (cho khí qua quá trình đẳng nhiệt rồi đẳng áp) ta được <b>phương trình trạng thái của khí lí tưởng</b>: với một khối lượng khí xác định $\dfrac{pV}{T}=$ hằng số, hay $\dfrac{p_1V_1}{T_1}=\dfrac{p_2V_2}{T_2}$.",
   r"Các trường hợp riêng: $T$ không đổi ⇒ $pV=$ hằng số (Boyle); $p$ không đổi ⇒ $\dfrac VT=$ hằng số (Charles); $V$ không đổi (<b>quá trình đẳng tích</b>) ⇒ $\dfrac pT=$ hằng số: áp suất tỉ lệ thuận với nhiệt độ tuyệt đối (định luật Gay-Lussac về áp suất), đường đẳng tích trong hệ $(T,p)$ là đường thẳng kéo dài qua gốc.",
   r"<b>Phương trình Clapeyron</b>: $pV=nRT=\dfrac{m}{M}RT$, với $R=8{,}31$ J/(mol·K) là hằng số khí. Dùng đơn vị SI: $p$ (Pa), $V$ ($\mathrm{m^3}$), $T$ (K). Từ đó khối lượng riêng khí $\rho=\dfrac{m}{V}=\dfrac{pM}{RT}$.",
   r"Lưu ý hay nhầm: phương trình $\dfrac{p_1V_1}{T_1}=\dfrac{p_2V_2}{T_2}$ chỉ đúng khi lượng khí không đổi (không bơm thêm, không rò rỉ); khi lượng khí thay đổi dùng $pV=nRT$ cho từng trạng thái.",
  ], S(420, 195, box(15, 50, 110, 56, ["Trạng thái 1", "p₁, V₁, T₁"]), box(155, 50, 110, 56, ["Trạng thái 1'", "p₂, V', T₁"]), box(295, 50, 110, 56, ["Trạng thái 2", "p₂, V₂, T₂"]),
      Ar(125, 78, 153, 78, "s a"), Ar(265, 78, 293, 78, "s a"), T(140, 38, "đẳng nhiệt", "t sm a"), T(280, 38, "đẳng áp", "t sm a"),
      T(210, 140, r"$\dfrac{p_1V_1}{T_1} = \dfrac{p_2V_2}{T_2}$", "t b"),
      T(150, 180, r"$pV = nRT$", "t"), T(200, 180, "với R = 8,31 J/(mol·K)", "t sm", "start"),
      cap="Thiết lập phương trình trạng thái qua một quá trình đẳng nhiệt và một quá trình đẳng áp"),
  [(r"Phương trình trạng thái", r"Liệt kê đủ $(p,V,T)$ hai trạng thái, đổi $T$ ra K; $p$, $V$ ở hai vế cùng đơn vị là được.",
    [(r"Một khối khí ở 27 °C có áp suất $10^5$ Pa và thể tích 6 L. Nén khí tới thể tích 4 L thì áp suất là $2\cdot10^5$ Pa. Tính nhiệt độ khí lúc sau.", [
      r"$T_1=300$ K; $p_1=10^5$ Pa, $V_1=6$ L; $p_2=2\cdot10^5$ Pa, $V_2=4$ L.",
      r"$T_2=T_1\dfrac{p_2V_2}{p_1V_1}=300\cdot\dfrac{2\cdot4}{1\cdot6}=400$ K.",
      r"Vậy nhiệt độ khí lúc sau là 400 K (127 °C)."])]),
   (r"Phương trình Clapeyron", r"$pV=nRT$ với đơn vị SI; $n=\dfrac mM$ ($m$, $M$ cùng đơn vị g hoặc kg).",
    [(r"Một bình dung tích 50 L chứa 2 mol khí ở 27 °C. Tính áp suất khí trong bình.", [
      r"$V=50\ \mathrm L=0{,}05\ \mathrm{m^3}$; $T=300$ K.",
      r"$p=\dfrac{nRT}{V}=\dfrac{2\cdot8{,}31\cdot300}{0{,}05}=99\,720$ Pa.",
      r"Vậy áp suất trong bình khoảng $9{,}97\cdot10^4$ Pa (xấp xỉ 1 atm)."]),
     (r"Lốp xe chứa khí ở 27 °C có áp suất 2 atm. Để xe ngoài nắng, nhiệt độ khí trong lốp lên tới 42 °C. Coi thể tích lốp không đổi, tính áp suất khí trong lốp.", [
      r"Quá trình đẳng tích: $\dfrac{p_1}{T_1}=\dfrac{p_2}{T_2}$ với $T_1=300$ K, $T_2=315$ K.",
      r"$p_2=2\cdot\dfrac{315}{300}=2{,}1$ atm.",
      r"Vậy áp suất trong lốp tăng lên 2,1 atm."])]),
  ]),
 U(r"Bài 12. Áp suất khí theo mô hình động học phân tử. Quan hệ giữa động năng phân tử và nhiệt độ", [
   r"Khi một phân tử khối lượng $m$ va chạm đàn hồi vuông góc vào thành bình với tốc độ $v$, động lượng của nó đổi từ $mv$ thành $-mv$, độ biến thiên động lượng có độ lớn $2mv$. Thành bình chịu tổng hợp rất nhiều va chạm như vậy, tạo thành lực đẩy đều lên thành bình, tức là <b>áp suất</b>.",
   r"<b>Công thức áp suất</b>: $p=\dfrac13\mu m\overline{v^2}$, trong đó $\mu=\dfrac NV$ là mật độ phân tử (số phân tử trong một đơn vị thể tích), $\overline{v^2}$ là trung bình bình phương tốc độ. Vì $\mu m=\rho$ nên $p=\dfrac13\rho\overline{v^2}$; tốc độ căn quân phương $v_{rms}=\sqrt{\overline{v^2}}$.",
   r"<b>Động năng và nhiệt độ</b>: so sánh với $pV=nRT$ ta được động năng tịnh tiến trung bình của một phân tử $\overline{W_đ}=\dfrac12m\overline{v^2}=\dfrac32kT$, với $k=\dfrac{R}{N_A}=1{,}38\cdot10^{-23}$ J/K là <b>hằng số Boltzmann</b>. Nhiệt độ tuyệt đối tỉ lệ với động năng trung bình của phân tử.",
   r"Hệ quả: $p=\mu kT$; $v_{rms}=\sqrt{\dfrac{3kT}{m}}=\sqrt{\dfrac{3RT}{M}}$ ($M$ tính bằng kg/mol). Ở cùng nhiệt độ, mọi khí có cùng động năng trung bình, khí nhẹ hơn (như $\mathrm{H_2}$) có tốc độ lớn hơn.",
  ], S(420, 195, P([(40, 50), (160, 50), (160, 170), (40, 170)], "s"), P([(40, 50), (70, 20), (190, 20), (190, 140), (160, 170)], "s", False), L(160, 50, 190, 20, "s"),
      L(70, 20, 70, 140, "s d"), L(70, 140, 40, 170, "s d"), L(70, 140, 190, 140, "s d"),
      mol(88, 100, 6), Ar(95, 100, 150, 100, "s a"), T(122, 92, "v", "t it a"),
      Ar(150, 118, 95, 118, "s"), T(122, 134, "−v", "t it"),
      T(100, 186, "cạnh L", "t sm"),
      T(305, 55, r"$\Delta p = 2mv$", "t"), T(305, 100, r"$p = \dfrac{1}{3}\mu m\overline{v^2}$", "t"), T(305, 150, r"$\overline{W_đ} = \dfrac{3}{2}kT$", "t"),
      cap="Phân tử va chạm đàn hồi vào thành bình: động lượng đổi chiều, gây áp suất lên thành"),
  [(r"Động năng trung bình và tốc độ phân tử", r"$\overline{W_đ}=\dfrac32kT$; $v_{rms}=\sqrt{\dfrac{3RT}{M}}$ với $M$ đổi ra kg/mol, $T$ ra K.",
    [(r"Tính động năng tịnh tiến trung bình của phân tử khí và tốc độ căn quân phương của phân tử oxygen ở 27 °C.", [
      r"$T=300$ K; $\overline{W_đ}=\dfrac32\cdot1{,}38\cdot10^{-23}\cdot300\approx6{,}21\cdot10^{-21}$ J.",
      r"$v_{rms}=\sqrt{\dfrac{3\cdot8{,}31\cdot300}{0{,}032}}\approx483$ m/s.",
      r"Vậy động năng trung bình khoảng $6{,}2\cdot10^{-21}$ J, tốc độ căn quân phương của $\mathrm{O_2}$ khoảng 483 m/s."])]),
   (r"Liên hệ áp suất với mật độ và tốc độ phân tử", r"$p=\dfrac13\rho\overline{v^2}$ hoặc $p=\mu kT$ ⇒ $\mu=\dfrac{p}{kT}$.",
    [(r"Không khí ở 27 °C có áp suất $10^5$ Pa. Tính mật độ phân tử khí. Biết khối lượng riêng của không khí lúc đó là 1,16 kg/m³, tính tốc độ căn quân phương trung bình của phân tử không khí.", [
      r"$\mu=\dfrac{p}{kT}=\dfrac{10^5}{1{,}38\cdot10^{-23}\cdot300}\approx2{,}42\cdot10^{25}\ \mathrm{m^{-3}}$.",
      r"$v_{rms}=\sqrt{\dfrac{3p}{\rho}}=\sqrt{\dfrac{3\cdot10^5}{1{,}16}}\approx509$ m/s.",
      r"Vậy mỗi mét khối có khoảng $2{,}4\cdot10^{25}$ phân tử, tốc độ căn quân phương khoảng 509 m/s."])]),
  ]),
 U(r"Bài 13. Bài tập về khí lí tưởng", [
   r"<b>Các bước</b>: (1) xác định lượng khí xét và các trạng thái; (2) lập bảng thông số $(p,V,T)$ cho từng trạng thái, đổi nhiệt độ ra K; (3) nhận ra quá trình (đẳng nhiệt, đẳng áp, đẳng tích hay tổng quát) để chọn định luật; (4) giải và đổi kết quả về đơn vị yêu cầu.",
   r"<b>Đồ thị</b>: trong hệ $(V,p)$ đoạn thẳng đứng là đẳng tích, nằm ngang là đẳng áp, hyperbol là đẳng nhiệt. Trong hệ $(T,V)$ hay $(T,p)$ đường thẳng qua gốc là đẳng áp hay đẳng tích tương ứng. Khi chuyển đồ thị sang hệ khác cần giữ đúng thứ tự trạng thái.",
   r"Bài toán bơm khí hoặc rò khí (khối lượng thay đổi) dùng $pV=nRT$ hoặc coi tổng lượng khí các lần bơm là một khối khí ban đầu. Công khí thực hiện trong quá trình đẳng áp: $A'=p\Delta V$ (bằng diện tích dưới đồ thị trong hệ $(V,p)$).",
  ], (lambda g: S(420, 195, g.axes("V", "p", ticks=False), P([(g.X(1), g.Y(1)), (g.X(1), g.Y(3)), (g.X(4), g.Y(3)), (g.X(4), g.Y(1))], "s a w"),
      Ar(g.X(1), g.Y(1.6), g.X(1), g.Y(2.2), "s a"), Ar(g.X(2.2), g.Y(3), g.X(2.8), g.Y(3), "s a"), Ar(g.X(4), g.Y(2.4), g.X(4), g.Y(1.8), "s a"), Ar(g.X(2.8), g.Y(1), g.X(2.2), g.Y(1), "s a"),
      g.pt(1, 1, "1", -14, 14), g.pt(1, 3, "2", -14, -6), g.pt(4, 3, "3", 6, -6), g.pt(4, 1, "4", 6, 14),
      T(318, 60, "1→2: đẳng tích", "t sm", "start"), T(318, 80, "2→3: đẳng áp", "t sm", "start"), T(318, 100, "3→4: đẳng tích", "t sm", "start"), T(318, 120, "4→1: đẳng áp", "t sm", "start"),
      cap="Chu trình gồm hai quá trình đẳng tích và hai quá trình đẳng áp trong hệ toạ độ (V, p)"))(Ax(60, 165, 60, 40, 0, 4.6, 0, 3.6)),
  [(r"Chuỗi quá trình biến đổi", r"Xét lần lượt từng quá trình; trạng thái cuối của quá trình trước là trạng thái đầu của quá trình sau.",
    [(r"Một lượng khí ở trạng thái 1 (1 atm, 2 L, 300 K) được đun nóng đẳng tích tới áp suất 2 atm (trạng thái 2), sau đó dãn nở đẳng áp tới thể tích 4 L (trạng thái 3). Tính $T_2$, $T_3$.", [
      r"1→2 đẳng tích: $T_2=T_1\dfrac{p_2}{p_1}=300\cdot2=600$ K.",
      r"2→3 đẳng áp: $T_3=T_2\dfrac{V_3}{V_2}=600\cdot\dfrac42=1\,200$ K.",
      r"Vậy $T_2=600$ K, $T_3=1\,200$ K."])]),
   (r"Bơm khí", r"Khí bơm vào (n lần, mỗi lần $V_0$ ở $p_0$) cộng với khí sẵn có; nếu nhiệt độ không đổi: $p_0(V+nV_0)=pV$.",
    [(r"Bơm không khí ở áp suất 1 atm vào quả bóng có dung tích 2,5 L (ban đầu chứa không khí ở 1 atm). Mỗi lần bơm đưa vào 0,125 L không khí. Coi nhiệt độ không đổi, sau 20 lần bơm áp suất trong bóng là bao nhiêu?", [
      r"Tổng thể tích khí ở 1 atm: $V_1=2{,}5+20\cdot0{,}125=5$ L.",
      r"Nén vào bóng $V_2=2{,}5$ L: $p_2=\dfrac{p_1V_1}{V_2}=\dfrac{1\cdot5}{2{,}5}=2$ atm.",
      r"Vậy sau 20 lần bơm áp suất trong bóng là 2 atm."])]),
  ]),
 ]))

# ======================= CHƯƠNG III. TỪ TRƯỜNG =======================
def _fieldline(h, sgn):
    """Đường sức nam châm thẳng: từ đầu N (trái) vòng ra ngoài về đầu S (phải)."""
    pts = []
    for i in range(41):
        th = math.pi * i / 40
        pts.append((210 - math.cos(th) * (50 + 0.45 * h * math.sin(th)), 105 + sgn * (4 + h * math.sin(th))))
    return P(pts, "s thin", False)

def _emwave():
    E_, B_ = [], []
    for i in range(121):
        x = 40 + 330 * i / 120; sn = math.sin(2 * math.pi * i / 60)
        E_.append((x, 110 - 60 * sn)); B_.append((x - 22 * sn, 110 + 34 * sn))
    out = P(B_, "s", False) + P(E_, "s a w", False)
    for i in (15, 45, 75, 105):
        x = 40 + 330 * i / 120; sn = math.sin(2 * math.pi * i / 60)
        out += Ar(x, 110, x, 110 - 56 * sn, "s thin a") + Ar(x, 110, x - 20 * sn, 110 + 31 * sn, "s thin")
    return out

G12.append(CH(r"Chương III. Từ trường", [
  r"Từ trường tồn tại quanh nam châm, dòng điện; tác dụng lực từ lên nam châm, dòng điện đặt trong nó. Đường sức từ là đường cong khép kín, ra ở cực Bắc (N), vào ở cực Nam (S).",
  r"Lực từ lên đoạn dây dẫn: $F=BIl\sin\theta$ (chiều theo quy tắc bàn tay trái); cảm ứng từ $B$ đo bằng tesla (T).",
  r"Từ thông $\Phi=BS\cos\alpha$ (Wb); định luật Faraday $e_c=-N\dfrac{\Delta\Phi}{\Delta t}$; định luật Lenz: dòng cảm ứng chống lại sự biến thiên từ thông.",
  r"Máy phát điện xoay chiều: $e=E_0\sin(\omega t)$, $E_0=NBS\omega$; giá trị hiệu dụng $U=\dfrac{U_0}{\sqrt2}$; máy biến áp $\dfrac{U_2}{U_1}=\dfrac{N_2}{N_1}$.",
  r"Điện trường biến thiên sinh ra từ trường và ngược lại (điện từ trường); sóng điện từ là sóng ngang, $\vec E\perp\vec B\perp\vec v$, truyền trong chân không với $c=3\cdot10^8$ m/s.",
 ], [
 U(r"Bài 14. Từ trường", [
   r"<b>Từ trường</b> là dạng vật chất tồn tại xung quanh nam châm, dòng điện (điện tích chuyển động); biểu hiện là tác dụng <b>lực từ</b> lên nam châm hay dòng điện khác đặt trong nó. Người ta dùng kim nam châm nhỏ để nhận biết từ trường: tại mỗi điểm, hướng của từ trường là hướng Nam → Bắc của kim nam châm nằm cân bằng tại đó.",
   r"<b>Đường sức từ</b> là những đường vẽ trong không gian sao cho tiếp tuyến tại mỗi điểm trùng với hướng của từ trường tại điểm đó. Tính chất: qua mỗi điểm chỉ vẽ được một đường sức; các đường sức là những <b>đường cong khép kín</b> (hoặc vô hạn hai đầu), không cắt nhau; bên ngoài nam châm đường sức đi ra từ cực Bắc, đi vào cực Nam; chỗ từ trường mạnh thì đường sức mau (dày) hơn.",
   r"<b>Từ trường của dòng điện</b>: dây dẫn thẳng dài – đường sức là các đường tròn đồng tâm nằm trong mặt phẳng vuông góc với dây; chiều xác định bằng <b>quy tắc nắm tay phải</b> (ngón cái choãi ra chỉ chiều dòng điện, bốn ngón khum lại chỉ chiều đường sức). Ống dây dài – bên trong ống đường sức là những đường thẳng song song cách đều (từ trường đều); khum bốn ngón tay phải theo chiều dòng điện trong các vòng dây thì ngón cái chỉ chiều đường sức trong lòng ống (đầu ra là cực Bắc).",
   r"<b>Từ trường đều</b> là từ trường có đường sức song song, cùng chiều, cách đều nhau (ví dụ giữa hai cực của nam châm chữ U, trong lòng ống dây). Trái Đất có từ trường: cực Bắc địa từ nằm gần cực Nam địa lí và ngược lại, nhờ đó la bàn chỉ hướng Bắc – Nam.",
  ], S(420, 210, *[_fieldline(h, sg) for h in (22, 48, 80) for sg in (-1, 1)],
      L(30, 105, 160, 105, "s thin"), L(260, 105, 395, 105, "s thin"), Ar(80, 105, 70, 105, "s a"), Ar(330, 105, 320, 105, "s a"),
      *[Ar(205, 105 - 4 - h, 216, 105 - 4 - h, "s a") + Ar(216, 105 + 4 + h, 205, 105 + 4 + h, "s a") for h in (22, 48, 80)],
      R(160, 92, 50, 26, "s f1"), R(210, 92, 50, 26, "s f2"), T(185, 110, "N", "t b"), T(235, 110, "S", "t b"),
      cap="Đường sức từ của nam châm thẳng: bên ngoài đi ra từ cực N, đi vào cực S, khép kín qua lòng nam châm"),
  [(r"Xác định chiều đường sức từ của dòng điện", r"Dây thẳng: nắm tay phải, ngón cái theo chiều $I$, bốn ngón chỉ chiều đường sức. Ống dây: bốn ngón theo chiều dòng điện trong vòng dây, ngón cái chỉ cực Bắc.",
    [(r"Một dây dẫn thẳng đứng có dòng điện chạy từ dưới lên. Nhìn từ trên xuống, đường sức từ quanh dây có chiều nào? Một kim nam châm nhỏ đặt ở phía Đông của dây sẽ có cực Bắc chỉ hướng nào (bỏ qua từ trường Trái Đất)?", [
      r"Nắm tay phải với ngón cái hướng lên theo dòng điện: bốn ngón khum theo chiều ngược chiều kim đồng hồ khi nhìn từ trên xuống.",
      r"Ở điểm phía Đông của dây, tiếp tuyến của đường tròn theo chiều ngược kim đồng hồ hướng về phía Bắc.",
      r"Kim nam châm nằm dọc theo đường sức, cực Bắc chỉ theo chiều đường sức.",
      r"Vậy đường sức có chiều ngược chiều kim đồng hồ (nhìn từ trên) và cực Bắc của kim chỉ hướng Bắc."])]),
   (r"Nhận biết cực và đường sức của nam châm", r"Đường sức bên ngoài nam châm đi ra từ N, vào S; kim nam châm đặt tại một điểm có cực Bắc chỉ theo chiều đường sức.",
    [(r"Đặt kim nam châm nhỏ ở bên phải, gần đầu B của một thanh nam châm thì cực Nam của kim bị hút về phía đầu B. Đầu B là cực gì? Đường sức ở gần đầu B có chiều như thế nào?", [
      r"Hai cực khác tên thì hút nhau: cực Nam của kim bị hút ⇒ đầu B là cực Bắc (N).",
      r"Bên ngoài nam châm đường sức đi ra từ cực Bắc.",
      r"Vậy đầu B là cực Bắc và đường sức gần B hướng ra xa thanh nam châm."])]),
  ]),
 U(r"Bài 15. Lực từ tác dụng lên dây dẫn mang dòng điện. Cảm ứng từ", [
   r"Đoạn dây dẫn mang dòng điện đặt trong từ trường (không song song với đường sức) chịu tác dụng của <b>lực từ</b>. <b>Quy tắc bàn tay trái</b>: đặt bàn tay trái sao cho các đường sức từ hướng vào lòng bàn tay, chiều từ cổ tay đến ngón giữa là chiều dòng điện, thì ngón cái choãi ra 90° chỉ chiều lực từ. Lực từ vuông góc với cả dây dẫn và đường sức từ.",
   r"<b>Cảm ứng từ</b> $\vec B$ đặc trưng cho từ trường về phương diện tác dụng lực: tại một điểm, $\vec B$ có hướng của từ trường, độ lớn $B=\dfrac{F}{Il}$ với $F$ là lực từ lên đoạn dây dài $l$ mang dòng $I$ đặt vuông góc với đường sức. Đơn vị: <b>tesla</b> (T), 1 T = 1 N/(A·m). Từ trường Trái Đất cỡ $5\cdot10^{-5}$ T; nam châm điện mạnh cỡ vài tesla.",
   r"<b>Độ lớn lực từ</b>: $F=BIl\sin\theta$, $\theta$ là góc giữa dây dẫn (chiều dòng điện) và $\vec B$. $\theta=90^\circ$: lực cực đại $F=BIl$; $\theta=0$ hoặc $180^\circ$ (dây song song đường sức): $F=0$.",
   r"<b>Đo cảm ứng từ bằng cân dòng điện</b>: khung dây có cạnh đáy dài $l$ đặt vuông góc với từ trường của nam châm, treo vào cân (lực kế). Đo lực từ $F$ khi có dòng $I$ (hiệu số chỉ của cân khi có và không có dòng điện), suy ra $B=\dfrac{F}{NIl}$ ($N$: số vòng dây). Ứng dụng lực từ: động cơ điện, loa điện động.",
  ], S(420, 195, *[cross(x, y) for x in range(45, 200, 26) for y in range(38, 175, 26) if not (abs(x - 115) <= 8 or (x < 112 and 80 < y < 120))],
      L(115, 18, 115, 185, "s w"), Ar(115, 140, 115, 60, "s a"), T(126, 64, "I", "t it a", "start"),
      Ar(115, 100, 52, 100, "s a w"), T(70, 92, r"$\vec F$", "t it a"), T(200, 14, "B hướng vào trong hình", "t sm", "end"),
      T(320, 40, r"$F = BIl\sin\theta$", "t b"),
      T(218, 80, "Quy tắc bàn tay trái:", "t sm b", "start"), T(218, 100, "B hướng vào lòng bàn tay", "t sm", "start"),
      T(218, 120, "cổ tay → ngón giữa: chiều I", "t sm", "start"), T(218, 140, "ngón cái choãi 90°: chiều F", "t sm", "start"),
      cap="Dây dẫn mang dòng điện hướng lên trong từ trường hướng vào trong hình chịu lực từ hướng sang trái"),
  [(r"Tính lực từ, cảm ứng từ", r"$F=BIl\sin\theta$; đổi chiều dài ra mét; chiều lực theo quy tắc bàn tay trái.",
    [(r"Một đoạn dây dài 20 cm mang dòng điện 4 A đặt trong từ trường đều $B=0{,}5$ T, dây hợp với đường sức góc 30°. Tính lực từ tác dụng lên đoạn dây. Nếu đặt dây vuông góc với đường sức thì lực từ là bao nhiêu?", [
      r"$F=BIl\sin\theta=0{,}5\cdot4\cdot0{,}2\cdot\sin30^\circ=0{,}2$ N.",
      r"Khi $\theta=90^\circ$: $F=BIl=0{,}5\cdot4\cdot0{,}2=0{,}4$ N.",
      r"Vậy lực từ là 0,2 N, và đạt 0,4 N khi dây vuông góc với đường sức."])]),
   (r"Đo cảm ứng từ bằng cân dòng điện", r"$F$ = độ chênh số chỉ lực kế khi có và không có dòng điện; $B=\dfrac{F}{NIl}$.",
    [(r"Khung dây có 1 vòng, cạnh đáy dài 5 cm nằm vuông góc với từ trường. Khi chưa có dòng điện lực kế chỉ 0,200 N; khi cho dòng 2 A chạy qua thì lực kế chỉ 0,215 N. Tính cảm ứng từ.", [
      r"Lực từ: $F=0{,}215-0{,}200=0{,}015$ N (hướng xuống).",
      r"$B=\dfrac{F}{Il}=\dfrac{0{,}015}{2\cdot0{,}05}=0{,}15$ T.",
      r"Vậy cảm ứng từ của nam châm là 0,15 T."])]),
  ]),
 U(r"Bài 16. Từ thông. Hiện tượng cảm ứng điện từ", [
   r"<b>Từ thông</b> qua một diện tích phẳng $S$ đặt trong từ trường đều: $\Phi=BS\cos\alpha$, với $\alpha$ là góc giữa $\vec B$ và pháp tuyến $\vec n$ của mặt. Đơn vị: <b>vêbe</b> (Wb), 1 Wb = 1 T·m². $\Phi$ lớn nhất khi $\vec B$ vuông góc với mặt ($\alpha=0$), bằng 0 khi $\vec B$ song song với mặt. Với cuộn dây $N$ vòng: $\Phi=NBS\cos\alpha$.",
   r"<b>Hiện tượng cảm ứng điện từ</b>: khi từ thông qua mạch kín biến thiên (do $B$, $S$ hoặc $\alpha$ thay đổi – ví dụ đưa nam châm lại gần hay ra xa cuộn dây, quay khung dây) thì trong mạch xuất hiện <b>dòng điện cảm ứng</b>. Hiện tượng chỉ tồn tại trong thời gian từ thông biến thiên.",
   r"<b>Định luật Lenz</b>: dòng điện cảm ứng có chiều sao cho từ trường do nó sinh ra chống lại sự biến thiên của từ thông qua mạch (từ thông tăng thì $\vec B_c$ ngược chiều $\vec B$; từ thông giảm thì $\vec B_c$ cùng chiều $\vec B$). Đây là hệ quả của định luật bảo toàn năng lượng.",
   r"<b>Định luật Faraday</b>: suất điện động cảm ứng $e_c=-\dfrac{\Delta\Phi}{\Delta t}$ (dấu trừ thể hiện định luật Lenz); độ lớn $|e_c|=N\left|\dfrac{\Delta\Phi}{\Delta t}\right|$ với cuộn $N$ vòng. Cường độ dòng cảm ứng $i=\dfrac{|e_c|}{R}$. Từ thông biến thiên càng nhanh, suất điện động càng lớn.",
  ], S(420, 200, E(150, 130, 85, 26, "s f1"), T(70, 168, "mặt S", "t sm"),
      Ar(150, 130, 150, 38, "s"), T(160, 42, r"$\vec n$", "t it", "start"),
      *[Ar(150 - 0.574 * 55 + dx, 130 + 0.819 * 55, 150 + 0.574 * 85 + dx, 130 - 0.819 * 85, "s a") for dx in (-60, 0, 60)],
      arc(150, 130, 32, 55, 90, "s"), T(162, 88, "α", "t it"), T(233, 50, r"$\vec B$", "t it a", "start"),
      T(340, 70, r"$\Phi = BS\cos\alpha$", "t b"), T(340, 95, "đơn vị: Wb = T·m²", "t sm"),
      T(340, 140, r"$e_c = -\dfrac{\Delta\Phi}{\Delta t}$", "t b"),
      cap="Từ thông qua mặt S phụ thuộc B, S và góc α giữa B với pháp tuyến n"),
  [(r"Tính từ thông và suất điện động cảm ứng", r"$\Phi=NBS\cos\alpha$ ($\alpha$ là góc giữa $\vec B$ và pháp tuyến); $|e_c|=\left|\dfrac{\Delta\Phi}{\Delta t}\right|$; $i=\dfrac{|e_c|}{R}$.",
    [(r"Khung dây hình vuông cạnh 10 cm đặt trong từ trường đều $B=0{,}2$ T, đường sức hợp với pháp tuyến góc 60°. Tính từ thông qua khung.", [
      r"$S=0{,}1^2=0{,}01\ \mathrm{m^2}$.",
      r"$\Phi=BS\cos\alpha=0{,}2\cdot0{,}01\cdot\cos60^\circ=10^{-3}$ Wb.",
      r"Vậy từ thông qua khung là $10^{-3}$ Wb."]),
     (r"Cuộn dây 100 vòng, diện tích mỗi vòng 50 cm², đặt vuông góc với từ trường. Trong 0,1 s cảm ứng từ tăng đều từ 0 đến 0,4 T. Tính độ lớn suất điện động cảm ứng; cuộn dây có điện trở 4 Ω nối kín thì dòng cảm ứng bằng bao nhiêu?", [
      r"$\Delta\Phi=NS\Delta B=100\cdot5\cdot10^{-3}\cdot0{,}4=0{,}2$ Wb.",
      r"$|e_c|=\dfrac{0{,}2}{0{,}1}=2$ V; $i=\dfrac{2}{4}=0{,}5$ A.",
      r"Vậy suất điện động cảm ứng là 2 V, dòng cảm ứng 0,5 A."])]),
   (r"Xác định chiều dòng điện cảm ứng (Lenz)", r"Xác định chiều $\vec B$ và từ thông tăng hay giảm ⇒ chiều $\vec B_c$ ⇒ chiều dòng cảm ứng bằng quy tắc nắm tay phải.",
    [(r"Đưa cực Bắc của nam châm thẳng lại gần một đầu ống dây kín. Mặt ống dây đối diện nam châm trở thành cực gì? Nam châm bị hút hay đẩy?", [
      r"Từ thông qua ống dây tăng ⇒ dòng cảm ứng sinh $\vec B_c$ ngược chiều $\vec B$ của nam châm, chống lại sự tăng đó.",
      r"Mặt ống dây đối diện phải đẩy cực Bắc lại ⇒ mặt đó là cực Bắc.",
      r"Vậy mặt ống dây gần nam châm là cực Bắc và nam châm bị đẩy (cần tốn công để đưa nam châm lại gần)."])]),
  ]),
 U(r"Bài 17. Máy phát điện xoay chiều", [
   r"<b>Nguyên tắc</b>: máy phát điện xoay chiều hoạt động dựa trên hiện tượng cảm ứng điện từ. Khi khung dây $N$ vòng, diện tích $S$ quay đều với tốc độ góc $\omega$ trong từ trường đều $\vec B$ (trục quay vuông góc với $\vec B$), từ thông qua khung biến thiên $\Phi=NBS\cos(\omega t)$, làm xuất hiện suất điện động cảm ứng $e=E_0\sin(\omega t)$ với $E_0=NBS\omega$.",
   r"<b>Cấu tạo</b>: <b>phần cảm</b> (nam châm vĩnh cửu hoặc nam châm điện) tạo ra từ trường; <b>phần ứng</b> (các cuộn dây) nơi xuất hiện suất điện động cảm ứng. Bộ phận đứng yên gọi là stato, bộ phận quay gọi là rôto. Máy có rôto là nam châm gồm $p$ cặp cực quay $n$ vòng/giây phát ra dòng điện tần số $f=pn$.",
   r"<b>Dòng điện xoay chiều</b> có cường độ biến thiên điều hoà theo thời gian: $i=I_0\cos(\omega t+\varphi)$. <b>Giá trị hiệu dụng</b>: $I=\dfrac{I_0}{\sqrt2}$, $U=\dfrac{U_0}{\sqrt2}$, $E=\dfrac{E_0}{\sqrt2}$ – bằng giá trị của dòng điện không đổi gây ra cùng nhiệt lượng trên cùng điện trở trong cùng thời gian. Các dụng cụ đo xoay chiều chỉ giá trị hiệu dụng; lưới điện Việt Nam có $U=220$ V, $f=50$ Hz.",
   r"Công suất toả nhiệt trên điện trở $R$: $P=I^2R=\dfrac{U^2}{R}$ (dùng giá trị hiệu dụng). Lưu ý an toàn: điện áp cực đại của lưới điện 220 V là $220\sqrt2\approx311$ V.",
  ], (lambda g: S(420, 195, g.axes("t", "e", ticks=False), g.plot(lambda t: math.sin(math.pi * t / 2), 0, 8, "s a w"),
      L(g.ox - 3, g.Y(1), g.X(1), g.Y(1), "s d"), L(g.ox - 3, g.Y(-1), g.X(3), g.Y(-1), "s d"),
      T(g.ox - 6, g.Y(1) + 4, "E₀", "t sm it", "end"), T(g.ox - 6, g.Y(-1) + 4, "−E₀", "t sm it", "end"),
      L(g.X(4), g.oy - 4, g.X(4), g.oy + 4, "s"), L(g.X(4), g.Y(1.2), g.X(4), g.oy - 5, "s g"), Ar(g.X(2), g.Y(1.2), g.X(4), g.Y(1.2), "s"), Ar(g.X(2), g.Y(1.2), g.X(0), g.Y(1.2), "s"), T(g.X(2), g.Y(1.2) - 5, "T", "t it"),
      T(150, 185, r"$e = E_0\sin\omega t$", "t"), T(290, 185, r"$E_0 = NBS\omega$", "t"),
      cap="Suất điện động xoay chiều do máy phát tạo ra biến thiên điều hoà theo thời gian"))(Ax(45, 95, 41, 58, 0, 8.4, -1.2, 1.3)),
  [(r"Suất điện động của máy phát", r"$E_0=NBS\omega$, $\omega=2\pi n$ ($n$: số vòng/giây); $E=\dfrac{E_0}{\sqrt2}$; $f=pn$.",
    [(r"Khung dây 200 vòng, diện tích mỗi vòng 100 cm², quay đều 50 vòng/giây quanh trục vuông góc với từ trường đều $B=0{,}2$ T. Tính suất điện động cực đại và hiệu dụng.", [
      r"$\omega=2\pi\cdot50=100\pi$ rad/s; $S=0{,}01\ \mathrm{m^2}$.",
      r"$E_0=NBS\omega=200\cdot0{,}2\cdot0{,}01\cdot100\pi=40\pi\approx125{,}7$ V.",
      r"$E=\dfrac{E_0}{\sqrt2}\approx88{,}9$ V.",
      r"Vậy $E_0\approx125{,}7$ V và $E\approx88{,}9$ V."]),
     (r"Rôto của một máy phát có 2 cặp cực, quay với tốc độ 1 500 vòng/phút. Tính tần số dòng điện máy phát ra.", [
      r"$n=\dfrac{1500}{60}=25$ vòng/s.",
      r"$f=pn=2\cdot25=50$ Hz.",
      r"Vậy dòng điện có tần số 50 Hz."])]),
   (r"Giá trị hiệu dụng của dòng xoay chiều", r"Từ biểu thức $u=U_0\cos(\omega t+\varphi)$ đọc $U_0$, $\omega$; $U=\dfrac{U_0}{\sqrt2}$, $f=\dfrac{\omega}{2\pi}$; $P=\dfrac{U^2}{R}$.",
    [(r"Đặt điện áp $u=220\sqrt2\cos(100\pi t)$ V vào hai đầu điện trở 110 Ω. Tìm điện áp hiệu dụng, tần số, cường độ dòng điện hiệu dụng và công suất toả nhiệt.", [
      r"$U=\dfrac{220\sqrt2}{\sqrt2}=220$ V; $f=\dfrac{100\pi}{2\pi}=50$ Hz.",
      r"$I=\dfrac UR=\dfrac{220}{110}=2$ A; $P=UI=440$ W.",
      r"Vậy $U=220$ V, $f=50$ Hz, $I=2$ A, $P=440$ W."])]),
  ]),
 U(r"Bài 18. Ứng dụng hiện tượng cảm ứng điện từ", [
   r"<b>Máy biến áp</b> gồm lõi thép kĩ thuật điện (ghép từ các lá mỏng cách điện) và hai cuộn dây: cuộn sơ cấp $N_1$ vòng nối nguồn xoay chiều, cuộn thứ cấp $N_2$ vòng nối tải. Dòng xoay chiều trong cuộn sơ cấp tạo từ thông biến thiên trong lõi, gây suất điện động cảm ứng ở cuộn thứ cấp. Với máy lí tưởng: $\dfrac{U_2}{U_1}=\dfrac{N_2}{N_1}=\dfrac{I_1}{I_2}$. $N_2&gt;N_1$: máy tăng áp; $N_2&lt;N_1$: máy hạ áp. Máy biến áp không hoạt động với dòng điện không đổi.",
   r"<b>Truyền tải điện năng</b> đi xa: công suất hao phí trên đường dây điện trở $R$ là $\Delta P=I^2R=\dfrac{P^2R}{U^2}$ (coi hệ số công suất bằng 1). Tăng điện áp truyền tải lên $k$ lần thì hao phí giảm $k^2$ lần ⇒ đặt máy tăng áp ở nhà máy, máy hạ áp ở nơi tiêu thụ (đường dây 500 kV Bắc – Nam).",
   r"<b>Dòng điện Foucault</b> (dòng điện xoáy) là dòng cảm ứng xuất hiện trong khối kim loại đặt trong từ trường biến thiên. Có lợi: <b>bếp từ</b> (đáy nồi kim loại nóng lên do dòng xoáy), lò nung cảm ứng, phanh điện từ ở tàu xe. Có hại: làm nóng lõi máy biến áp, động cơ ⇒ khắc phục bằng lõi ghép các lá thép mỏng cách điện.",
   r"Ứng dụng khác: sạc không dây (hai cuộn dây ghép cảm ứng), đầu thu của đàn ghi-ta điện, micro điện động, cổng từ an ninh, thẻ từ. An toàn: dòng điện lưới nguy hiểm; dùng aptomat (cầu dao tự động), nối đất vỏ thiết bị kim loại.",
  ], S(420, 200, R(60, 40, 200, 35, "s f2"), R(60, 135, 200, 35, "s f2"), R(60, 75, 35, 60, "s f2"), R(225, 75, 35, 60, "s f2"),
      *[L(52, y, 103, y + 5, "s a") for y in range(66, 140, 10)], *[L(217, y, 268, y + 4, "s a") for y in range(56, 150, 6)],
      L(52, 66, 25, 66, "s"), L(52, 136, 25, 136, "s"), L(268, 56, 300, 56, "s"), L(268, 152, 300, 152, "s"),
      T(20, 105, "U₁", "t it", "start"), T(305, 108, "U₂", "t it", "start"),
      T(78, 188, "sơ cấp N₁", "t sm"), T(243, 188, "thứ cấp N₂", "t sm"), T(160, 32, "lõi thép ghép lá mỏng", "t sm"),
      T(360, 30, r"$\dfrac{U_2}{U_1} = \dfrac{N_2}{N_1}$", "t b"),
      cap="Máy biến áp: hai cuộn dây quấn trên cùng một lõi thép (ở đây N₂ &gt; N₁ – máy tăng áp)"),
  [(r"Máy biến áp", r"$\dfrac{U_2}{U_1}=\dfrac{N_2}{N_1}=\dfrac{I_1}{I_2}$ (máy lí tưởng); xác định máy tăng áp hay hạ áp.",
    [(r"Một máy biến áp lí tưởng có cuộn sơ cấp 1 100 vòng nối với điện áp 220 V. Muốn lấy ra điện áp 12 V thì cuộn thứ cấp cần bao nhiêu vòng? Khi tải tiêu thụ dòng 2 A thì dòng điện trong cuộn sơ cấp bằng bao nhiêu?", [
      r"$N_2=N_1\dfrac{U_2}{U_1}=1100\cdot\dfrac{12}{220}=60$ vòng.",
      r"$I_1=I_2\dfrac{U_2}{U_1}=2\cdot\dfrac{12}{220}\approx0{,}11$ A.",
      r"Vậy cuộn thứ cấp có 60 vòng (máy hạ áp), dòng sơ cấp khoảng 0,11 A."])]),
   (r"Hao phí khi truyền tải điện", r"$I=\dfrac PU$; $\Delta P=I^2R=\dfrac{P^2R}{U^2}$; hiệu suất $H=1-\dfrac{\Delta P}{P}$.",
    [(r"Một nhà máy truyền đi công suất 200 kW với điện áp 10 kV trên đường dây có điện trở tổng 10 Ω. Tính công suất hao phí và hiệu suất truyền tải. Nếu tăng điện áp lên 20 kV thì hao phí là bao nhiêu?", [
      r"$I=\dfrac{200\,000}{10\,000}=20$ A; $\Delta P=20^2\cdot10=4\,000$ W.",
      r"$H=1-\dfrac{4\,000}{200\,000}=98\%$.",
      r"Điện áp tăng 2 lần ⇒ hao phí giảm 4 lần: $\Delta P'=1\,000$ W.",
      r"Vậy hao phí 4 kW (H = 98%); với 20 kV hao phí chỉ còn 1 kW."])]),
  ]),
 U(r"Bài 19. Điện từ trường. Mô hình sóng điện từ", [
   r"<b>Giả thuyết của Maxwell</b>: (1) từ trường biến thiên theo thời gian sinh ra một <b>điện trường xoáy</b> – điện trường có đường sức là những đường cong khép kín (khác điện trường tĩnh có đường sức hở, đi ra từ điện tích dương, kết thúc ở điện tích âm); (2) điện trường biến thiên theo thời gian sinh ra từ trường. Dòng điện cảm ứng trong mạch kín chính là do điện trường xoáy làm các electron chuyển động.",
   r"<b>Điện từ trường</b>: điện trường biến thiên và từ trường biến thiên luôn liên quan mật thiết, chuyển hoá lẫn nhau, là hai thành phần của một trường thống nhất gọi là điện từ trường.",
   r"<b>Sóng điện từ</b> là điện từ trường lan truyền trong không gian. Đặc điểm: là <b>sóng ngang</b>, tại mỗi điểm $\vec E$ và $\vec B$ dao động cùng pha, vuông góc với nhau và vuông góc với phương truyền ($\vec E$, $\vec B$, $\vec v$ theo thứ tự tạo thành tam diện thuận); truyền được trong chân không với tốc độ $c=3\cdot10^8$ m/s; mang năng lượng; có thể phản xạ, khúc xạ, giao thoa.",
   r"<b>Thang sóng điện từ</b> (bước sóng giảm dần): sóng vô tuyến, vi sóng, tia hồng ngoại, ánh sáng nhìn thấy (380 – 760 nm), tia tử ngoại, tia X, tia gamma. Bước sóng trong chân không: $\lambda=\dfrac cf=cT$.",
  ], S(420, 200, Ar(25, 110, 400, 110, "s"), T(395, 128, "phương truyền", "t sm", "end"), _emwave(),
      T(78, 40, r"$\vec E$", "t it a"), T(55, 160, r"$\vec B$", "t it"), Ar(300, 180, 360, 180, "s a"), T(292, 184, "tốc độ c", "t sm a", "end"),
      cap="Sóng điện từ: E và B dao động cùng pha, vuông góc với nhau và với phương truyền"),
  [(r"Bước sóng, tần số sóng điện từ", r"$\lambda=\dfrac cf$, $c=3\cdot10^8$ m/s; đổi MHz = $10^6$ Hz, GHz = $10^9$ Hz.",
    [(r"Một đài phát thanh FM phát sóng tần số 100 MHz; sóng wifi có tần số 2,4 GHz. Tính bước sóng của mỗi sóng trong không khí (coi như chân không).", [
      r"FM: $\lambda=\dfrac{3\cdot10^8}{100\cdot10^6}=3$ m.",
      r"Wifi: $\lambda=\dfrac{3\cdot10^8}{2{,}4\cdot10^9}=0{,}125$ m = 12,5 cm.",
      r"Vậy bước sóng FM là 3 m, của wifi là 12,5 cm."])]),
   (r"Phân biệt điện trường tĩnh và điện trường xoáy", r"Điện trường tĩnh do điện tích đứng yên gây ra, đường sức hở; điện trường xoáy do từ trường biến thiên sinh ra, đường sức khép kín.",
    [(r"Trường hợp nào xuất hiện điện trường xoáy: (a) xung quanh một quả cầu tích điện đứng yên; (b) xung quanh một nam châm đang quay; (c) trong lõi máy biến áp đang hoạt động?", [
      r"(a) Điện tích đứng yên chỉ tạo điện trường tĩnh, không có từ trường biến thiên.",
      r"(b) Nam châm quay làm từ trường tại các điểm xung quanh biến thiên ⇒ có điện trường xoáy.",
      r"(c) Dòng xoay chiều tạo từ trường biến thiên trong lõi ⇒ có điện trường xoáy (gây dòng Foucault).",
      r"Vậy điện trường xoáy xuất hiện ở (b) và (c)."])]),
  ]),
 U(r"Bài 20. Bài tập về từ trường", [
   r"<b>Thanh dẫn chuyển động trong từ trường</b>: thanh dài $l$ chuyển động với vận tốc $\vec v$ vuông góc với $\vec B$ và với thanh thì giữa hai đầu thanh có suất điện động cảm ứng $e=Blv$ (vì diện tích mạch quét được trong thời gian $\Delta t$ là $lv\Delta t$). Nếu nối kín qua điện trở $R$: $I=\dfrac{e}{R+r}$.",
   r"Khi có dòng điện, thanh chịu lực từ $F=BIl$ có chiều <b>ngược</b> chiều chuyển động (định luật Lenz) – muốn thanh chuyển động đều phải có ngoại lực bằng $F$; công suất ngoại lực $Fv$ bằng công suất điện $eI$ (bảo toàn năng lượng).",
   r"<b>Tóm tắt quy tắc</b>: chiều đường sức – nắm tay phải; chiều lực từ – bàn tay trái; chiều dòng cảm ứng – định luật Lenz (hoặc quy tắc bàn tay phải cho thanh chuyển động: lòng bàn tay hứng đường sức, ngón cái chỉ chiều $\vec v$, bốn ngón chỉ chiều dòng điện cảm ứng).",
  ], S(420, 200, *[cross(x, y) for x in range(70, 300, 28) for y in range(68, 145, 25)],
      L(40, 50, 300, 50, "s w"), L(40, 160, 300, 160, "s w"), L(40, 50, 40, 85, "s"), L(40, 125, 40, 160, "s"), R(33, 85, 14, 40, "s f1"), T(25, 110, "R", "t it", "end"),
      L(200, 42, 200, 168, "s a w"), Ar(200, 140, 200, 75, "s a"), T(208, 112, "I", "t it a", "start"),
      Ar(205, 30, 260, 30, "s"), T(270, 34, r"$\vec v$", "t it", "start"), Ar(195, 186, 145, 186, "s"), T(135, 190, r"$\vec F$", "t it", "end"),
      T(212, 178, "l", "t it", "start"),
      T(365, 70, r"$e = Blv$", "t b"), T(365, 105, r"$I = \dfrac{e}{R}$", "t"), T(365, 145, r"$F = BIl$", "t"), T(410, 14, "B hướng vào trong hình", "t sm", "end"),
      cap="Thanh dẫn trượt trên hai ray trong từ trường: xuất hiện dòng cảm ứng và lực từ cản chuyển động"),
  [(r"Thanh dẫn chuyển động cắt đường sức", r"$e=Blv$; $I=\dfrac{e}{R}$; lực từ cản $F=BIl$; ngoại lực giữ thanh chuyển động đều bằng $F$.",
    [(r"Thanh kim loại dài 40 cm trượt đều với tốc độ 5 m/s trên hai ray song song nối với điện trở 2 Ω, trong từ trường đều $B=0{,}5$ T vuông góc với mặt phẳng ray. Bỏ qua điện trở thanh, ray và ma sát. Tính suất điện động, cường độ dòng điện và lực cần tác dụng để thanh chuyển động đều.", [
      r"$e=Blv=0{,}5\cdot0{,}4\cdot5=1$ V.",
      r"$I=\dfrac eR=\dfrac12=0{,}5$ A.",
      r"Lực từ cản: $F=BIl=0{,}5\cdot0{,}5\cdot0{,}4=0{,}1$ N ⇒ ngoại lực bằng 0,1 N.",
      r"Vậy $e=1$ V, $I=0{,}5$ A, cần lực kéo 0,1 N (công suất 0,5 W bằng công suất điện $eI$)."])]),
   (r"Bài toán tổng hợp cảm ứng điện từ", r"Tính $\Delta\Phi$ trong từng khoảng thời gian, suy ra $e_c$ và $i$; chiều dòng điện theo Lenz.",
    [(r"Một vòng dây diện tích 0,02 m², điện trở 0,5 Ω, đặt vuông góc với từ trường. Cảm ứng từ giảm đều từ 0,6 T về 0 trong 0,3 s. Tính dòng cảm ứng và điện lượng chạy qua vòng dây.", [
      r"$|\Delta\Phi|=S|\Delta B|=0{,}02\cdot0{,}6=0{,}012$ Wb; $|e_c|=\dfrac{0{,}012}{0{,}3}=0{,}04$ V.",
      r"$i=\dfrac{0{,}04}{0{,}5}=0{,}08$ A; điện lượng $q=i\Delta t=0{,}08\cdot0{,}3=0{,}024$ C.",
      r"Vậy dòng cảm ứng 0,08 A, điện lượng qua vòng dây 0,024 C (dòng có chiều sao cho từ trường của nó cùng chiều từ trường ban đầu)."])]),
  ]),
 ]))

# ======================= CHƯƠNG IV. VẬT LÍ HẠT NHÂN =======================
_nuc = [(0, 0), (12, 0), (-12, 0), (6, 10), (-6, 10), (6, -10), (-6, -10), (18, 10), (-18, -10), (0, 20), (0, -20), (18, -10), (-18, 10)]
_bind = [(2, 1.11), (3, 2.57), (4, 7.07), (6, 5.33), (9, 6.46), (12, 7.68), (16, 7.98), (20, 8.03), (40, 8.55), (56, 8.79), (90, 8.71), (120, 8.5), (150, 8.3), (200, 7.92), (238, 7.57)]
G12.append(CH(r"Chương IV. Vật lí hạt nhân và phóng xạ", [
  r"Hạt nhân $^A_ZX$ gồm $Z$ proton và $N=A-Z$ neutron (nucleon); bán kính $R\approx1{,}2\cdot10^{-15}A^{1/3}$ m; đồng vị: cùng $Z$, khác $A$.",
  r"Độ hụt khối $\Delta m=Zm_p+(A-Z)m_n-m_X$; năng lượng liên kết $W_{lk}=\Delta m\,c^2$ ($1\ \mathrm u=931{,}5\ \mathrm{MeV}/c^2$); năng lượng liên kết riêng $\dfrac{W_{lk}}{A}$ càng lớn hạt nhân càng bền.",
  r"Phản ứng hạt nhân bảo toàn số nucleon, điện tích, năng lượng toàn phần và động lượng; phân hạch và nhiệt hạch toả năng lượng.",
  r"Phóng xạ: $\alpha$, $\beta^-$, $\beta^+$, $\gamma$; định luật $N=N_0\cdot2^{-t/T}=N_0e^{-\lambda t}$, $\lambda=\dfrac{\ln2}{T}$; độ phóng xạ $H=\lambda N$ (Bq).",
 ], [
 U(r"Bài 21. Cấu trúc hạt nhân", [
   r"<b>Thí nghiệm tán xạ hạt alpha</b> (Rutherford, 1911): bắn chùm hạt $\alpha$ vào lá vàng rất mỏng, hầu hết hạt đi thẳng, một số ít bị lệch góc lớn, rất ít bị bật ngược lại ⇒ nguyên tử có cấu tạo rỗng, điện tích dương và gần như toàn bộ khối lượng tập trung trong <b>hạt nhân</b> rất nhỏ (cỡ $10^{-15}$ – $10^{-14}$ m, nhỏ hơn nguyên tử khoảng $10^4$ – $10^5$ lần).",
   r"<b>Cấu tạo hạt nhân</b>: gồm các <b>nucleon</b>: proton (p, điện tích $+e=+1{,}6\cdot10^{-19}$ C, $m_p\approx1{,}00728$ u) và neutron (n, không mang điện, $m_n\approx1{,}00866$ u). Kí hiệu $^A_ZX$: $Z$ – số proton (nguyên tử số, số thứ tự trong bảng tuần hoàn), $A$ – số khối (tổng số nucleon), số neutron $N=A-Z$. Ví dụ $^{235}_{92}\mathrm U$ có 92 proton và 143 neutron.",
   r"<b>Đồng vị</b> là các hạt nhân có cùng $Z$ nhưng khác $A$ (khác số neutron), ví dụ hydrogen có $^1_1\mathrm H$, $^2_1\mathrm H$ (deuterium), $^3_1\mathrm H$ (tritium); carbon có $^{12}_6\mathrm C$, $^{14}_6\mathrm C$. Các đồng vị có cùng tính chất hoá học.",
   r"<b>Kích thước, khối lượng</b>: bán kính hạt nhân $R\approx1{,}2\cdot10^{-15}A^{1/3}$ m; đơn vị khối lượng nguyên tử $1\ \mathrm u=\dfrac{1}{12}$ khối lượng nguyên tử $^{12}_6\mathrm C\approx1{,}66\cdot10^{-27}$ kg. Khối lượng riêng của hạt nhân rất lớn, cỡ $2{,}3\cdot10^{17}$ kg/m³. Các nucleon liên kết với nhau bằng <b>lực hạt nhân</b>: lực hút rất mạnh, tầm tác dụng rất ngắn (cỡ $10^{-15}$ m), không phụ thuộc điện tích.",
  ], S(420, 200, C(110, 100, 80, "s d"), *[C(110 + dx, 100 + dy, 7, "s f1" if i % 2 == 0 else "s f2") for i, (dx, dy) in enumerate(_nuc)],
      D(110 + 80 * math.cos(0.6), 100 - 80 * math.sin(0.6), "dot a"), D(110 - 80 * math.cos(0.3), 100 + 80 * math.sin(0.3), "dot a"),
      T(196, 52, "electron", "t sm a", "start"), C(26, 192, 5, "s f1"), T(35, 196, "proton", "t sm", "start"), C(92, 192, 5, "s f2"), T(101, 196, "neutron", "t sm", "start"),
      T(310, 60, r"$^{A}_{Z}X$", "t b"),
      T(232, 100, "Z: số proton", "t sm", "start"), T(232, 120, "A: số khối (số nucleon)", "t sm", "start"), T(232, 140, "N = A − Z: số neutron", "t sm", "start"),
      T(232, 165, "R ≈ 1,2·10⁻¹⁵·A^(1/3) m", "t sm g", "start"),
      cap="Mô hình nguyên tử: hạt nhân gồm proton và neutron (hình không theo tỉ lệ – hạt nhân nhỏ hơn rất nhiều)"),
  [(r"Xác định thành phần hạt nhân", r"Từ $^A_ZX$: số proton $Z$, số neutron $N=A-Z$, số electron của nguyên tử trung hoà bằng $Z$.",
    [(r"Xác định số proton, neutron của hạt nhân $^{235}_{92}\mathrm U$ và $^{238}_{92}\mathrm U$. Hai hạt nhân này có quan hệ gì?", [
      r"$^{235}_{92}\mathrm U$: 92 proton, $235-92=143$ neutron.",
      r"$^{238}_{92}\mathrm U$: 92 proton, $238-92=146$ neutron.",
      r"Cùng số proton, khác số neutron.",
      r"Vậy chúng là hai đồng vị của uranium."])]),
   (r"Kích thước và khối lượng riêng hạt nhân", r"$R=1{,}2\cdot10^{-15}A^{1/3}$ m; $m\approx A$ u; $\rho=\dfrac{m}{\frac43\pi R^3}$.",
    [(r"Tính bán kính hạt nhân $^{235}_{92}\mathrm U$ và khối lượng riêng gần đúng của chất hạt nhân (lấy $1\ \mathrm u=1{,}66\cdot10^{-27}$ kg).", [
      r"$R=1{,}2\cdot10^{-15}\cdot235^{1/3}\approx1{,}2\cdot10^{-15}\cdot6{,}17\approx7{,}4\cdot10^{-15}$ m.",
      r"$\rho=\dfrac{A\cdot1{,}66\cdot10^{-27}}{\frac43\pi(1{,}2\cdot10^{-15})^3A}=\dfrac{1{,}66\cdot10^{-27}}{7{,}24\cdot10^{-45}}\approx2{,}3\cdot10^{17}$ kg/m³ (không phụ thuộc $A$).",
      r"Vậy $R\approx7{,}4\cdot10^{-15}$ m và khối lượng riêng hạt nhân khoảng $2{,}3\cdot10^{17}$ kg/m³."])]),
  ]),
 U(r"Bài 22. Phản ứng hạt nhân và năng lượng liên kết", [
   r"<b>Hệ thức Einstein</b>: một vật có khối lượng $m$ thì có năng lượng $E=mc^2$. Trong vật lí hạt nhân: $1\ \mathrm{u}\cdot c^2=931{,}5$ MeV; $1\ \mathrm{MeV}=1{,}6\cdot10^{-13}$ J.",
   r"<b>Độ hụt khối</b>: khối lượng hạt nhân nhỏ hơn tổng khối lượng các nucleon tạo thành nó: $\Delta m=Zm_p+(A-Z)m_n-m_X$. <b>Năng lượng liên kết</b> $W_{lk}=\Delta m\,c^2$ là năng lượng toả ra khi các nucleon riêng lẻ liên kết thành hạt nhân (cũng là năng lượng tối thiểu để tách hạt nhân thành các nucleon). <b>Năng lượng liên kết riêng</b> $\dfrac{W_{lk}}{A}$ đặc trưng cho độ bền vững: càng lớn càng bền; lớn nhất (khoảng 8,8 MeV/nucleon) với các hạt nhân có $A$ từ 50 đến 80 (như $^{56}\mathrm{Fe}$).",
   r"<b>Phản ứng hạt nhân</b> là quá trình các hạt nhân tương tác và biến đổi thành hạt nhân khác: $A+B\to C+D$. Các định luật bảo toàn: <b>số nucleon</b> ($A$), <b>điện tích</b> ($Z$), <b>năng lượng toàn phần</b> và <b>động lượng</b>. Không bảo toàn khối lượng nghỉ, số proton hay số neutron riêng rẽ. Năng lượng phản ứng $\Delta E=(m_{trước}-m_{sau})c^2$: $\Delta E&gt;0$ toả năng lượng, $\Delta E&lt;0$ thu năng lượng.",
   r"<b>Phân hạch</b>: hạt nhân rất nặng (như $^{235}\mathrm U$) hấp thụ một neutron chậm, vỡ thành hai hạt nhân trung bình và 2–3 neutron, toả khoảng 200 MeV, ví dụ $^1_0n+^{235}_{92}\mathrm U\to^{95}_{39}\mathrm Y+^{138}_{53}\mathrm I+3^1_0n$. <b>Nhiệt hạch</b> (tổng hợp hạt nhân): hai hạt nhân rất nhẹ kết hợp thành hạt nhân nặng hơn ở nhiệt độ hàng chục triệu độ, ví dụ $^2_1\mathrm H+^3_1\mathrm H\to^4_2\mathrm{He}+^1_0n+17{,}6$ MeV – nguồn năng lượng của Mặt Trời.",
  ], (lambda g: S(420, 200, g.axes("A", "", ticks=False), P([(g.X(a), g.Y(w)) for a, w in _bind], "s a w", False),
      T(g.ox + 10, 14, "Wlk/A (MeV)", "t sm it", "start"), L(g.ox - 3, g.Y(8.79), g.ox + 3, g.Y(8.79), "s"), L(g.ox, g.Y(8.79), g.X(56), g.Y(8.79), "s d"), T(g.ox - 6, g.Y(8.79) + 4, "8,8", "t sm", "end"),
      g.pt(56, 8.79, "Fe-56", -8, 18), g.pt(4, 7.07, "He-4", 10, 6), g.pt(238, 7.57, "U-238", -24, -10),
      Ar(g.X(30), g.Y(3.2), g.X(80), g.Y(3.2), "s g"), T(g.X(32), g.Y(3.2) + 16, "nhiệt hạch", "t sm g", "start"),
      Ar(g.X(225), g.Y(3.2), g.X(175), g.Y(3.2), "s g"), T(g.X(225), g.Y(3.2) + 16, "phân hạch", "t sm g", "end"),
      cap="Năng lượng liên kết riêng theo số khối: hạt nhân trung bình bền nhất; nhiệt hạch và phân hạch đều toả năng lượng"))(Ax(50, 170, 1.35, 16, 0, 245, 0, 9.3)),
  [(r"Tính năng lượng liên kết", r"$\Delta m=Zm_p+(A-Z)m_n-m_X$ (u); $W_{lk}=\Delta m\cdot931{,}5$ MeV; $W_{lkr}=\dfrac{W_{lk}}{A}$.",
    [(r"Tính năng lượng liên kết và năng lượng liên kết riêng của hạt nhân $^4_2\mathrm{He}$. Biết $m_{He}=4{,}0015$ u, $m_p=1{,}0073$ u, $m_n=1{,}0087$ u, $1\ \mathrm u=931{,}5\ \mathrm{MeV}/c^2$.", [
      r"$\Delta m=2\cdot1{,}0073+2\cdot1{,}0087-4{,}0015=0{,}0305$ u.",
      r"$W_{lk}=0{,}0305\cdot931{,}5\approx28{,}4$ MeV.",
      r"$W_{lkr}=\dfrac{28{,}4}{4}\approx7{,}1$ MeV/nucleon.",
      r"Vậy năng lượng liên kết của $^4_2\mathrm{He}$ khoảng 28,4 MeV, năng lượng liên kết riêng khoảng 7,1 MeV/nucleon."])]),
   (r"Viết phương trình và tính năng lượng phản ứng", r"Bảo toàn số khối và điện tích để tìm hạt chưa biết; $\Delta E=(\sum m_{trước}-\sum m_{sau})\cdot931{,}5$ MeV.",
    [(r"Cho phản ứng $^2_1\mathrm H+^3_1\mathrm H\to^4_2\mathrm{He}+X$. Xác định X và tính năng lượng toả ra. Biết $m_D=2{,}0136$ u, $m_T=3{,}0155$ u, $m_{He}=4{,}0015$ u, $m_n=1{,}0087$ u.", [
      r"Bảo toàn số khối: $2+3=4+A\Rightarrow A=1$; bảo toàn điện tích: $1+1=2+Z\Rightarrow Z=0$ ⇒ X là neutron $^1_0n$.",
      r"$m_{trước}=5{,}0291$ u; $m_{sau}=5{,}0102$ u; $\Delta m=0{,}0189$ u.",
      r"$\Delta E=0{,}0189\cdot931{,}5\approx17{,}6$ MeV.",
      r"Vậy X là neutron và phản ứng toả khoảng 17,6 MeV."])]),
  ]),
 U(r"Bài 23. Hiện tượng phóng xạ", [
   r"<b>Phóng xạ</b> là quá trình hạt nhân không bền tự phát biến đổi thành hạt nhân khác, kèm theo phát ra các tia phóng xạ. Quá trình có tính <b>tự phát</b>, <b>ngẫu nhiên</b> và không chịu tác động của các yếu tố bên ngoài (nhiệt độ, áp suất…). Hạt nhân ban đầu gọi là hạt nhân mẹ, hạt nhân tạo thành gọi là hạt nhân con.",
   r"<b>Các loại tia phóng xạ</b>: tia $\alpha$ là dòng hạt nhân $^4_2\mathrm{He}$ (hạt nhân con lùi 2 ô, $A$ giảm 4); tia $\beta^-$ là dòng electron $^{\ 0}_{-1}e$ (kèm phản neutrino, hạt nhân con tiến 1 ô); tia $\beta^+$ là dòng positron $^0_{+1}e$ (kèm neutrino, lùi 1 ô); tia $\gamma$ là sóng điện từ bước sóng rất ngắn (photon năng lượng cao), thường đi kèm phóng xạ $\alpha$, $\beta$. Tia $\alpha$ bị lệch trong điện trường, đâm xuyên yếu; tia $\gamma$ không lệch, đâm xuyên rất mạnh.",
   r"<b>Định luật phóng xạ</b>: số hạt nhân chưa phân rã giảm theo hàm mũ: $N=N_0\cdot2^{-\frac tT}=N_0e^{-\lambda t}$; khối lượng $m=m_0\cdot2^{-\frac tT}$. <b>Chu kì bán rã</b> $T$ là thời gian để một nửa số hạt nhân bị phân rã; <b>hằng số phóng xạ</b> $\lambda=\dfrac{\ln2}{T}$. Số hạt đã phân rã: $\Delta N=N_0\left(1-2^{-\frac tT}\right)$.",
   r"<b>Độ phóng xạ</b> $H$ là số phân rã trong một giây: $H=\lambda N=H_0\cdot2^{-\frac tT}$. Đơn vị: becquerel (Bq) = 1 phân rã/giây; curie: $1\ \mathrm{Ci}=3{,}7\cdot10^{10}$ Bq. Khi tính $H$ phải đổi $T$ ra giây. Số hạt nhân trong khối lượng $m$: $N=\dfrac{m}{A}N_A$.",
  ], (lambda g: S(420, 200, g.axes("t", "N", ticks=False), g.plot(lambda t: 2 ** (-t), 0, 4.3, "s a w"),
      g.dash(1, 0.5), g.dash(2, 0.25), g.dash(3, 0.125), g.pt(0, 1), g.pt(1, 0.5), g.pt(2, 0.25), g.pt(3, 0.125),
      T(g.ox - 6, g.Y(1) + 4, "N₀", "t sm it", "end"), T(g.ox - 6, g.Y(0.5) + 4, "N₀/2", "t sm it", "end"), T(g.ox - 6, g.Y(0.25) + 4, "N₀/4", "t sm it", "end"),
      T(g.X(1), g.oy + 16, "T", "t sm it"), T(g.X(2), g.oy + 16, "2T", "t sm it"), T(g.X(3), g.oy + 16, "3T", "t sm it"),
      T(300, 50, r"$N = N_0\cdot 2^{-t/T}$", "t b"), T(300, 78, r"$\lambda = \dfrac{\ln 2}{T}$", "t"),
      cap="Số hạt nhân chưa phân rã giảm một nửa sau mỗi chu kì bán rã T"))(Ax(70, 170, 70, 135, 0, 4.4, 0, 1.08)),
  [(r"Định luật phóng xạ", r"$m=m_0\cdot2^{-t/T}$, $N=N_0\cdot2^{-t/T}$; khi $t$ là bội của $T$ chia đôi liên tiếp; lượng đã phân rã bằng lượng ban đầu trừ lượng còn lại.",
    [(r"Iodine $^{131}_{53}\mathrm I$ có chu kì bán rã 8 ngày. Ban đầu có 20 g. Sau 24 ngày còn lại bao nhiêu gam chưa phân rã? Bao nhiêu gam đã phân rã?", [
      r"$\dfrac tT=\dfrac{24}{8}=3$.",
      r"$m=20\cdot2^{-3}=2{,}5$ g; đã phân rã $20-2{,}5=17{,}5$ g.",
      r"Vậy còn 2,5 g iodine chưa phân rã, đã phân rã 17,5 g."])]),
   (r"Độ phóng xạ", r"$N=\dfrac{m}{A}N_A$; $\lambda=\dfrac{\ln2}{T}$ với $T$ đổi ra giây; $H=\lambda N$ (Bq).",
    [(r"Tính độ phóng xạ của 1 mg radon $^{222}_{86}\mathrm{Rn}$, biết chu kì bán rã 3,8 ngày, $N_A=6{,}02\cdot10^{23}$ mol⁻¹.", [
      r"$N=\dfrac{10^{-3}}{222}\cdot6{,}02\cdot10^{23}\approx2{,}71\cdot10^{18}$ hạt nhân.",
      r"$\lambda=\dfrac{0{,}693}{3{,}8\cdot86\,400}\approx2{,}11\cdot10^{-6}\ \mathrm{s^{-1}}$.",
      r"$H=\lambda N\approx2{,}11\cdot10^{-6}\cdot2{,}71\cdot10^{18}\approx5{,}7\cdot10^{12}$ Bq.",
      r"Vậy độ phóng xạ khoảng $5{,}7\cdot10^{12}$ Bq (khoảng 155 Ci)."]),
     (r"Viết phương trình phóng xạ $\alpha$ của $^{226}_{88}\mathrm{Ra}$ và phóng xạ $\beta^-$ của $^{14}_6\mathrm C$.", [
      r"Phóng xạ $\alpha$: $^{226}_{88}\mathrm{Ra}\to^4_2\mathrm{He}+^{222}_{86}\mathrm{Rn}$ (số khối giảm 4, $Z$ giảm 2).",
      r"Phóng xạ $\beta^-$: $^{14}_6\mathrm C\to^{\ 0}_{-1}e+^{14}_7\mathrm N$ (kèm phản neutrino; $A$ giữ nguyên, $Z$ tăng 1).",
      r"Vậy hạt nhân con lần lượt là radon $^{222}_{86}\mathrm{Rn}$ và nitrogen $^{14}_7\mathrm N$."])]),
  ]),
 U(r"Bài 24. Công nghiệp hạt nhân", [
   r"<b>Nhà máy điện hạt nhân</b>: trong lò phản ứng xảy ra phản ứng phân hạch dây chuyền <b>có điều khiển</b> của $^{235}\mathrm U$ (hệ số nhân neutron $k=1$). Các bộ phận: thanh nhiên liệu, chất làm chậm neutron (nước, than chì), thanh điều khiển (chứa cadmium, boron hấp thụ neutron), chất tải nhiệt, lớp vỏ bảo vệ. Nhiệt toả ra làm nước hoá hơi, hơi quay tua-bin, tua-bin quay máy phát điện.",
   r"Ưu điểm: nhiên liệu nhỏ gọn cho năng lượng rất lớn (phân hạch 1 kg $^{235}\mathrm U$ cho khoảng $8\cdot10^{13}$ J, bằng đốt hàng nghìn tấn than), không phát thải khí nhà kính khi vận hành. Hạn chế: chất thải phóng xạ lâu dài, nguy cơ sự cố (Chernobyl 1986, Fukushima 2011), vốn đầu tư lớn.",
   r"<b>Ứng dụng phóng xạ</b>: y học – xạ trị ung thư (tia $\gamma$ của $^{60}\mathrm{Co}$), chẩn đoán bằng đồng vị đánh dấu ($^{131}\mathrm I$ cho tuyến giáp, $^{99m}\mathrm{Tc}$), tiệt trùng dụng cụ; công nghiệp – kiểm tra khuyết tật vật liệu, đo độ dày; nông nghiệp – chiếu xạ bảo quản thực phẩm, tạo giống đột biến; khảo cổ – xác định tuổi cổ vật bằng $^{14}\mathrm C$ ($T=5\,730$ năm).",
   r"<b>An toàn phóng xạ</b>: tia phóng xạ có thể gây tổn thương tế bào, đột biến gen, ung thư. Nguyên tắc bảo vệ: giảm <b>thời gian</b> tiếp xúc, tăng <b>khoảng cách</b> tới nguồn, dùng <b>che chắn</b> (giấy chặn $\alpha$, nhôm chặn $\beta$, chì hoặc bê tông dày chặn $\gamma$); nhận biết biển cảnh báo phóng xạ, tuân thủ quy định về lưu giữ và xử lí chất thải phóng xạ.",
  ], S(420, 200, box(8, 30, 90, 44, ["Lò phản ứng", "(phân hạch U)"]), Ar(98, 52, 116, 52, "s a"), box(118, 30, 88, 44, ["Bộ sinh hơi", "(nước → hơi)"]), Ar(206, 52, 224, 52, "s a"),
      box(226, 30, 80, 44, ["Tua-bin"]), Ar(306, 52, 324, 52, "s a"), box(326, 30, 86, 44, ["Máy phát", "điện"]),
      D(30, 145, "dot a"), Ar(34, 145, 78, 145, "s a"), T(30, 132, "n", "t sm it a"), C(95, 145, 15, "s f1"), T(95, 149, "U", "t sm b"),
      Ar(110, 140, 150, 118, "s"), Ar(110, 150, 150, 172, "s"), C(160, 115, 10, "s f2"), C(160, 175, 11, "s f2"),
      *[D(200, y, "dot a") + Ar(112, 145, 194, y, "s thin a") for y in (130, 145, 160)],
      T(208, 148, "2–3 neutron mới", "t sm a", "start"), T(208, 166, "→ phản ứng dây chuyền", "t sm", "start"),
      T(160, 197, "hai mảnh hạt nhân", "t sm"), T(330, 110, "~200 MeV/phân hạch", "t sm g"),
      cap="Sơ đồ nhà máy điện hạt nhân và phản ứng phân hạch dây chuyền của U-235"),
  [(r"Năng lượng và nhiên liệu nhà máy điện hạt nhân", r"Năng lượng cần $E=P\tau$; số phân hạch $N=\dfrac{E}{\Delta E}$ (đổi MeV sang J); khối lượng $m=\dfrac{N}{N_A}A$.",
    [(r"Một lò phản ứng có công suất nhiệt 3 000 MW, mỗi phân hạch $^{235}\mathrm U$ toả 200 MeV. Tính khối lượng $^{235}\mathrm U$ bị phân hạch trong một ngày.", [
      r"Năng lượng một ngày: $E=3\cdot10^9\cdot86\,400\approx2{,}59\cdot10^{14}$ J.",
      r"Một phân hạch: $200\cdot1{,}6\cdot10^{-13}=3{,}2\cdot10^{-11}$ J ⇒ số phân hạch $N=\dfrac{2{,}59\cdot10^{14}}{3{,}2\cdot10^{-11}}\approx8{,}1\cdot10^{24}$.",
      r"$m=\dfrac{8{,}1\cdot10^{24}}{6{,}02\cdot10^{23}}\cdot235\approx3\,160$ g.",
      r"Vậy mỗi ngày lò tiêu thụ khoảng 3,2 kg $^{235}\mathrm U$."])]),
   (r"Xác định tuổi bằng carbon-14", r"$\dfrac{H}{H_0}=2^{-t/T}$ ⇒ $t=T\log_2\dfrac{H_0}{H}$; với $T=5\,730$ năm.",
    [(r"Độ phóng xạ $^{14}\mathrm C$ trong một mẫu gỗ cổ chỉ bằng 25% độ phóng xạ của mẫu gỗ cùng loại vừa chặt. Tính tuổi mẫu gỗ.", [
      r"$\dfrac{H}{H_0}=0{,}25=2^{-2}$ ⇒ $\dfrac tT=2$.",
      r"$t=2\cdot5\,730=11\,460$ năm.",
      r"Vậy mẫu gỗ có tuổi khoảng 11 460 năm."])]),
  ]),
 U(r"Bài 25. Bài tập về vật lí hạt nhân", [
   r"<b>Ôn tập</b>: viết phương trình phản ứng hay phóng xạ dựa trên bảo toàn số khối $A$ và điện tích $Z$; tính năng lượng phản ứng qua độ hụt khối $\Delta E=\Delta m\cdot931{,}5$ MeV hoặc qua năng lượng liên kết: $\Delta E=\sum W_{lk,sau}-\sum W_{lk,trước}$.",
   r"Bài toán phóng xạ: chú ý đơn vị thời gian (cùng đơn vị với $T$; khi tính $H$ đổi ra giây). Tỉ số hạt nhân con và mẹ sau thời gian $t$: $\dfrac{N_{con}}{N_{mẹ}}=2^{t/T}-1$. Số hạt $\alpha$, $\beta$ trong chuỗi phóng xạ: số $\alpha=\dfrac{\Delta A}{4}$, rồi dùng bảo toàn điện tích tìm số $\beta^-$.",
   r"Bảng so sánh các tia phóng xạ (dưới đây) giúp giải các câu hỏi về độ lệch trong điện trường, từ trường và khả năng đâm xuyên, che chắn.",
  ], S(420, 190, table(20, 15, [["Tia", "Bản chất", "Điện tích", "Đâm xuyên"], ["α", "hạt nhân He-4", "+2e", "yếu (giấy chặn được)"], ["β⁻", "electron", "−e", "trung bình (nhôm)"], ["β⁺", "positron", "+e", "trung bình (nhôm)"], ["γ", "sóng điện từ", "0", "rất mạnh (chì dày)"]], [45, 110, 70, 155], rh=26),
      T(210, 172, "N = N₀·2^(−t/T);   H = λN;   λ = ln2 / T", "t sm g"),
      cap="So sánh các loại tia phóng xạ và công thức định luật phóng xạ"),
  [(r"Chuỗi phóng xạ", r"Gọi số phân rã $\alpha$ là $x$, $\beta^-$ là $y$: bảo toàn số khối $A_1=A_2+4x$; bảo toàn điện tích $Z_1=Z_2+2x-y$.",
    [(r"Hạt nhân $^{238}_{92}\mathrm U$ sau một chuỗi phóng xạ $\alpha$ và $\beta^-$ biến thành hạt nhân bền $^{206}_{82}\mathrm{Pb}$. Tính số lần phóng xạ $\alpha$ và $\beta^-$.", [
      r"Số khối: $238=206+4x\Rightarrow x=8$.",
      r"Điện tích: $92=82+2\cdot8-y\Rightarrow y=6$.",
      r"Vậy chuỗi gồm 8 lần phóng xạ $\alpha$ và 6 lần phóng xạ $\beta^-$."])]),
   (r"Tỉ số hạt nhân con và mẹ", r"$N_{mẹ}=N_0\cdot2^{-t/T}$, $N_{con}=N_0-N_{mẹ}$ ⇒ $\dfrac{N_{con}}{N_{mẹ}}=2^{t/T}-1$.",
    [(r"Chất phóng xạ $^{210}_{84}\mathrm{Po}$ có chu kì bán rã 138 ngày, phóng xạ $\alpha$ tạo thành chì bền. Ban đầu mẫu là Po nguyên chất. Sau bao lâu tỉ số hạt nhân chì và polonium trong mẫu bằng 7?", [
      r"$\dfrac{N_{Pb}}{N_{Po}}=2^{t/T}-1=7\Rightarrow2^{t/T}=8\Rightarrow\dfrac tT=3$.",
      r"$t=3\cdot138=414$ ngày.",
      r"Vậy sau 414 ngày tỉ số hạt nhân chì và polonium bằng 7."])]),
  ]),
 ]))

G = {"12": G12}
