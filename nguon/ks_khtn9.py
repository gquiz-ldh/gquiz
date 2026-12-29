# Sổ tay Khoa học tự nhiên 9 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Khoa học tự nhiên"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def box(x, y, w, h, txt, c="s f1", rx=8, tc="t sm"):
    """Hộp bo góc, chữ nhiều dòng ngăn bằng |."""
    lines = txt.split("|"); n = len(lines); out = R(x, y, w, h, c, rx)
    y0 = y + h / 2 - (n - 1) * 7 + 4
    for i, s in enumerate(lines): out += T(x + w / 2, y0 + i * 14, s, tc)
    return out

def flow(x, y, items, w, h, gap=18, c="s f1"):
    """Chuỗi hộp nằm ngang nối bằng mũi tên."""
    out = ""
    for i, s in enumerate(items):
        xi = x + i * (w + gap); out += box(xi, y, w, h, s, c)
        if i: out += Ar(xi - gap, y + h / 2, xi - 1, y + h / 2)
    return out

def mol(x0, y0, atoms, bonds, d=30):
    """Công thức cấu tạo: atoms = {khoá: (cột, hàng, kí hiệu)}, bonds = [(khoá1, khoá2, bậc)]."""
    pos = {k: (x0 + i * d, y0 + j * d) for k, (i, j, s) in atoms.items()}; out = ""
    for a, b, o in bonds:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        dx, dy = x2 - x1, y2 - y1; l = math.hypot(dx, dy); ux, uy = dx / l, dy / l
        sx, sy, ex, ey = x1 + ux * 9, y1 + uy * 9, x2 - ux * 9, y2 - uy * 9
        if o == 1: out += L(sx, sy, ex, ey, "s thin")
        else:
            nx, ny = -uy * 2.5, ux * 2.5
            out += L(sx + nx, sy + ny, ex + nx, ey + ny, "s thin") + L(sx - nx, sy - ny, ex - nx, ey - ny, "s thin")
    for k, (i, j, s) in atoms.items():
        x, y = pos[k]; out += T(x, y + 5, s, "t" + (" b" if s != "H" else ""))
    return out

def chain(n, x0, y0, d=30):
    """Công thức cấu tạo alkane mạch thẳng CnH2n+2."""
    at = {"h0": (0, 1, "H"), "hn": (n + 1, 1, "H")}; bd = [("h0", "c1", 1), ("c%d" % n, "hn", 1)]
    for i in range(1, n + 1):
        at["c%d" % i] = (i, 1, "C"); at["a%d" % i] = (i, 0, "H"); at["b%d" % i] = (i, 2, "H")
        bd += [("c%d" % i, "a%d" % i, 1), ("c%d" % i, "b%d" % i, 1)]
        if i > 1: bd.append(("c%d" % (i - 1), "c%d" % i, 1))
    return mol(x0, y0, at, bd, d)

def hexa(cx, cy, r=13, c="s f1"):
    return P([(cx + r * math.cos(math.radians(30 + 60 * k)), cy + r * math.sin(math.radians(30 + 60 * k))) for k in range(6)], c)

G9 = [
CH(r"Mở đầu. Giới thiệu dụng cụ và cách thực hiện bài học thực hành", [
  r"Các dụng cụ thường dùng ở lớp 9: <b>biến áp nguồn</b>, <b>đồng hồ đo điện đa năng</b>, <b>joulemeter</b>, bộ thí nghiệm quang học (đèn laser, bản bán trụ, lăng kính, thấu kính), hoá chất và dụng cụ hoá học, kính hiển vi.",
  r"Bài thực hành gồm: chuẩn bị → tiến hành → ghi kết quả → xử lí số liệu, rút ra kết luận → viết báo cáo; luôn tuân thủ nội quy an toàn.",
 ], [
 U(r"Giới thiệu một số dụng cụ và cách thực hiện bài học thực hành", [
   r"<b>Biến áp nguồn</b> chuyển điện áp xoay chiều 220 V của lưới điện thành điện áp nhỏ (khoảng 3 V – 12 V) <b>xoay chiều hoặc một chiều</b> để làm thí nghiệm an toàn. Bật công tắc nguồn sau khi đã mắc xong mạch, chọn đúng điện áp cần dùng.",
   r"<b>Đồng hồ đo điện đa năng</b> đo được hiệu điện thế (thang DCV, ACV), cường độ dòng điện (DCA) và điện trở (Ω). Nguyên tắc: chọn đúng đại lượng, chọn <b>thang đo lớn hơn giá trị cần đo</b> (chưa biết thì chọn thang lớn nhất rồi giảm dần); không đổi thang khi đang có dòng điện chạy qua.",
   r"<b>Joulemeter</b> đo năng lượng điện (J) mà mạch tiêu thụ, đồng thời hiển thị điện áp, cường độ dòng điện, công suất và thời gian. Các <b>cảm biến</b> (nhiệt độ, pH, ánh sáng…) nối với bộ ghi dữ liệu giúp đo và lưu số liệu tự động.",
   r"Dụng cụ quang học: <b>đèn laser</b> hoặc đèn chiếu tạo chùm sáng hẹp, <b>bảng chia độ</b> đo góc, <b>bản bán trụ</b> thuỷ tinh, <b>lăng kính</b>, <b>thấu kính</b>, màn chắn. Không chiếu tia laser vào mắt.",
   r"<b>Báo cáo thực hành</b> gồm: mục đích, chuẩn bị (dụng cụ, hoá chất), các bước tiến hành, bảng kết quả, xử lí số liệu (tính giá trị trung bình, sai số), kết luận và trả lời câu hỏi.",
  ], S(400, 145, table(15, 12, [["Dụng cụ", "Công dụng chính"], ["Biến áp nguồn", "đổi 220 V thành 3 V – 12 V (AC/DC)"], ["Đồng hồ đa năng", "đo hiệu điện thế, cường độ, điện trở"], ["Joulemeter", "đo năng lượng điện tiêu thụ"], ["Cảm biến", "đo và ghi số liệu tự động"]], [120, 250], 24),
      cap="Một số dụng cụ điện dùng trong thực hành KHTN 9"),
  [(r"Chọn thang đo của đồng hồ đa năng", r"Xác định đại lượng cần đo (U một chiều/xoay chiều, I, R) → chọn chế độ; chọn thang đo <b>gần nhất và lớn hơn</b> giá trị dự kiến.",
    [(r"Cần đo hiệu điện thế giữa hai cực của một viên pin khoảng 1,5 V. Đồng hồ có các thang DCV: 200 mV, 2 V, 20 V, 200 V. Chọn chế độ và thang đo nào?", [
      r"Pin tạo hiệu điện thế <b>một chiều</b> nên chọn chế độ DCV.",
      r"Thang 200 mV = 0,2 V nhỏ hơn 1,5 V nên không dùng được.",
      r"Thang 2 V lớn hơn và gần 1,5 V nhất nên cho kết quả chính xác nhất.",
      r"Vậy chọn chế độ DCV, thang đo 2 V; que đỏ nối cực dương, que đen nối cực âm."])]),
   (r"Xử lí số liệu thực hành", r"Lặp lại phép đo nhiều lần; giá trị trung bình $\bar{a} = \dfrac{a_1 + a_2 + \dots + a_n}{n}$.",
    [(r"Ba lần đo cường độ dòng điện được 0,32 A; 0,30 A; 0,31 A. Tính giá trị trung bình.", [
      r"$\bar{I} = \dfrac{0,32 + 0,30 + 0,31}{3} = \dfrac{0,93}{3} = 0,31$ A.",
      r"Vậy cường độ dòng điện trung bình là 0,31 A."])]),
  ]),
 ]),
CH(r"Chương I. Năng lượng cơ học", [
  r"Động năng $W_{\text{đ}} = \dfrac{1}{2}mv^2$; thế năng trọng trường $W_t = Ph = 10mh$; cơ năng $W = W_{\text{đ}} + W_t$ được bảo toàn khi bỏ qua ma sát, lực cản.",
  r"Công cơ học $A = F\cdot s$ (J); công suất $\mathscr{P} = \dfrac{A}{t}$ (W).",
 ], [
 U(r"Động năng. Thế năng. Cơ năng", [
   r"<b>Động năng</b> là năng lượng vật có được do <b>chuyển động</b>: $W_{\text{đ}} = \dfrac{1}{2}mv^2$ ($m$: kg, $v$: m/s, $W_{\text{đ}}$: J). Vật đứng yên có động năng bằng 0; vận tốc tăng gấp đôi thì động năng tăng gấp bốn.",
   r"<b>Thế năng trọng trường</b> là năng lượng vật có được do ở <b>độ cao</b> so với mốc: $W_t = P\cdot h = 10m\cdot h$ (lấy $P \approx 10m$). Mốc thế năng thường chọn tại mặt đất; vật ở mốc có $W_t = 0$.",
   r"<b>Cơ năng</b> là tổng động năng và thế năng: $W = W_{\text{đ}} + W_t$. Khi vật chuyển động chỉ chịu tác dụng của trọng lực (bỏ qua ma sát, lực cản) thì <b>cơ năng được bảo toàn</b>: động năng và thế năng chuyển hoá qua lại cho nhau.",
   r"Ví dụ: quả bóng rơi tự do — càng xuống thấp thế năng càng giảm, động năng càng tăng; con lắc dao động — ở vị trí cao nhất động năng bằng 0, ở vị trí thấp nhất động năng lớn nhất.",
   r"Lưu ý: khi có ma sát, một phần cơ năng chuyển hoá thành nhiệt năng nên cơ năng giảm dần (con lắc dao động một lúc rồi dừng).",
  ], S(400, 200, L(20, 185, 230, 185, "s"), L(60, 30, 60, 185, "s d"),
      C(60, 30, 10, "s f1"), C(60, 108, 10, "s f1"), C(60, 175, 10, "s f1"), Ar(85, 40, 85, 160),
      T(100, 34, "cao nhất: Wt lớn nhất, Wđ = 0", "t sm", "start"), T(100, 112, "Wt giảm, Wđ tăng", "t sm", "start"),
      T(100, 172, "mặt đất: Wt = 0, Wđ lớn nhất", "t sm", "start"), T(320, 60, "W = Wđ + Wt", "t b a"), T(320, 80, "không đổi", "t sm a"),
      T(40, 110, "h", "t it"), cap="Vật rơi: thế năng chuyển hoá thành động năng, cơ năng bảo toàn"),
  [(r"Tính động năng, thế năng", r"Đổi đơn vị chuẩn (kg, m, m/s; 1 km/h = $\frac{1}{3,6}$ m/s), rồi áp dụng $W_{\text{đ}} = \frac12 mv^2$, $W_t = 10mh$.",
    [(r"Một ô tô khối lượng 1 tấn chạy với tốc độ 72 km/h. Tính động năng của ô tô.", [
      r"$m = 1000$ kg; $v = 72 : 3,6 = 20$ m/s.",
      r"$W_{\text{đ}} = \dfrac{1}{2}\cdot 1000 \cdot 20^2 = 200\,000$ J.",
      r"Vậy động năng của ô tô là 200 000 J = 200 kJ."])]),
   (r"Vận dụng bảo toàn cơ năng", r"Chọn mốc thế năng; viết cơ năng tại hai vị trí và cho bằng nhau: $W_{\text{đ}1} + W_{t1} = W_{\text{đ}2} + W_{t2}$.",
    [(r"Thả rơi một vật khối lượng 2 kg từ độ cao 5 m (bỏ qua sức cản). Tính cơ năng và tốc độ của vật ngay trước khi chạm đất.", [
      r"Chọn mốc thế năng tại mặt đất. Tại độ cao 5 m: $v = 0$ nên $W = W_t = 10\cdot 2\cdot 5 = 100$ J.",
      r"Ngay trước khi chạm đất: $W_t = 0$ nên $W_{\text{đ}} = W = 100$ J.",
      r"$\dfrac{1}{2}\cdot 2\cdot v^2 = 100 \Rightarrow v^2 = 100 \Rightarrow v = 10$ m/s.",
      r"Vậy cơ năng của vật là 100 J, tốc độ chạm đất là 10 m/s."])]),
  ]),
 U(r"Công và công suất", [
   r"<b>Công cơ học</b> được thực hiện khi có lực tác dụng làm vật dịch chuyển. Khi lực $F$ cùng hướng với chuyển động: $A = F\cdot s$ ($F$: N, $s$: m, $A$: J; 1 J = 1 N·m). Lực vuông góc với hướng chuyển động thì không sinh công.",
   r"Công nâng vật lên đều độ cao $h$: $A = P\cdot h = 10m\cdot h$ — đúng bằng độ tăng thế năng của vật.",
   r"<b>Công suất</b> là công thực hiện được trong một đơn vị thời gian, cho biết <b>tốc độ thực hiện công</b>: $\mathscr{P} = \dfrac{A}{t}$, đơn vị oát (W); 1 W = 1 J/s; 1 kW = 1000 W; 1 MW = $10^6$ W. Ngoài ra 1 HP (mã lực) ≈ 746 W.",
   r"Máy có công suất lớn hơn thực hiện cùng một công trong thời gian ngắn hơn. Từ $\mathscr{P} = \dfrac{A}{t}$ suy ra $A = \mathscr{P}\cdot t$; ở chuyển động đều $\mathscr{P} = F\cdot v$.",
  ], S(400, 130, L(20, 95, 380, 95, "s"), R(50, 55, 60, 40, "s f1", 4), T(80, 80, "vật", "t sm"), Ar(110, 75, 190, 75), T(150, 66, "F", "t b a"),
      R(250, 55, 60, 40, "s f2", 4), T(280, 80, "vật", "t sm"), L(80, 108, 280, 108, "s a"), L(80, 102, 80, 114, "s a"), L(280, 102, 280, 114, "s a"),
      T(180, 124, "quãng đường s", "t sm a"), T(345, 40, "A = F·s", "t b"), cap="Lực F cùng hướng chuyển động sinh công A = F·s"),
  [(r"Tính công và công suất", r"Tính công $A = F\cdot s$ (hoặc $A = 10m\cdot h$), đổi thời gian ra giây, rồi $\mathscr{P} = \dfrac{A}{t}$.",
    [(r"Một cần cẩu nâng thùng hàng 500 kg lên cao 12 m trong 20 s. Tính công và công suất của cần cẩu.", [
      r"Trọng lượng thùng hàng: $P = 10\cdot 500 = 5000$ N.",
      r"Công: $A = P\cdot h = 5000\cdot 12 = 60\,000$ J.",
      r"Công suất: $\mathscr{P} = \dfrac{60\,000}{20} = 3000$ W = 3 kW.",
      r"Vậy cần cẩu thực hiện công 60 000 J với công suất 3 kW."]),
     (r"Một con ngựa kéo xe với lực 200 N, đi được 9 km trong 1 giờ. Tính công suất của ngựa.", [
      r"$A = F\cdot s = 200\cdot 9000 = 1\,800\,000$ J; $t = 3600$ s.",
      r"$\mathscr{P} = \dfrac{1\,800\,000}{3600} = 500$ W.",
      r"Vậy công suất của ngựa là 500 W."])]),
  ]),
 ]),
CH(r"Chương II. Ánh sáng", [
  r"Khúc xạ ánh sáng: tia sáng bị gãy khúc tại mặt phân cách hai môi trường; chiết suất $n = \dfrac{c}{v}$; $n_1\sin i = n_2 \sin r$. Phản xạ toàn phần khi $n_1 > n_2$ và $i \ge i_{th}$.",
  r"Lăng kính tán sắc ánh sáng trắng thành dải màu đỏ → tím. Thấu kính hội tụ cho ảnh thật hoặc ảo; thấu kính phân kì luôn cho ảnh ảo nhỏ hơn vật. Kính lúp: $G = \dfrac{25}{f}$ ($f$ tính bằng cm).",
 ], [
 U(r"Khúc xạ ánh sáng", [
   r"<b>Hiện tượng khúc xạ ánh sáng</b>: tia sáng truyền xiên góc từ môi trường trong suốt này sang môi trường trong suốt khác thì bị <b>gãy khúc</b> tại mặt phân cách. Ví dụ: chiếc đũa nhúng xiên vào cốc nước trông như bị gãy.",
   r"Kí hiệu: $SI$ tia tới, $IR$ tia khúc xạ, $NN'$ pháp tuyến tại điểm tới $I$; góc tới $i$, góc khúc xạ $r$ (đo với pháp tuyến). Tia khúc xạ nằm trong mặt phẳng tới; tia tới vuông góc với mặt phân cách thì truyền thẳng.",
   r"<b>Chiết suất</b> (tuyệt đối) của môi trường: $n = \dfrac{c}{v}$ với $c = 3\cdot 10^8$ m/s là tốc độ ánh sáng trong chân không, $v$ là tốc độ ánh sáng trong môi trường. Không khí $n \approx 1$, nước $n \approx 1,33$, thuỷ tinh $n \approx 1,5$.",
   r"<b>Định luật khúc xạ</b>: $n_1 \sin i = n_2 \sin r$. Truyền từ môi trường chiết quang kém sang chiết quang hơn ($n_1 < n_2$, như không khí → nước) thì $r < i$: tia khúc xạ <b>lệch gần pháp tuyến</b> hơn; ngược lại thì $r > i$.",
  ], S(400, 200, R(20, 100, 360, 90, "s f2"), L(20, 100, 380, 100, "s"), L(200, 15, 200, 190, "s d"),
      Ar(110, 25, 199, 99), L(200, 100, 252, 185, "s a"), arc(200, 100, 32, 90, 140, "s thin"), arc(200, 100, 34, 270, 302, "s thin"),
      T(180, 62, "i", "t it a"), T(214, 148, "r", "t it a"), T(98, 22, "S", "t it"), T(262, 186, "R", "t it"), T(210, 112, "I", "t it"),
      T(212, 22, "N", "t it"), T(300, 85, "không khí", "t sm"), T(320, 130, "nước", "t sm"), T(60, 130, "r &lt; i", "t sm a"),
      cap="Tia sáng khúc xạ từ không khí vào nước lệch gần pháp tuyến"),
  [(r"Tính chiết suất, tốc độ ánh sáng", r"Dùng $n = \dfrac{c}{v} \Rightarrow v = \dfrac{c}{n}$.",
    [(r"Thuỷ tinh có chiết suất 1,5. Tính tốc độ ánh sáng trong thuỷ tinh.", [
      r"$v = \dfrac{c}{n} = \dfrac{3\cdot 10^8}{1,5} = 2\cdot 10^8$ m/s.",
      r"Vậy ánh sáng truyền trong thuỷ tinh với tốc độ $2\cdot 10^8$ m/s."])]),
   (r"Tính góc khúc xạ", r"Áp dụng $n_1\sin i = n_2 \sin r$, tính $\sin r$ rồi tra góc (máy tính: $\sin^{-1}$).",
    [(r"Chiếu tia sáng từ không khí vào nước ($n = 1,33$) với góc tới $45^\circ$. Tính góc khúc xạ.", [
      r"$1\cdot\sin 45^\circ = 1,33\cdot \sin r \Rightarrow \sin r = \dfrac{0,707}{1,33} \approx 0,532$.",
      r"$r \approx 32^\circ$, nhỏ hơn góc tới — đúng với ánh sáng đi vào môi trường chiết quang hơn.",
      r"Vậy góc khúc xạ khoảng $32^\circ$."])]),
  ]),
 U(r"Phản xạ toàn phần", [
   r"<b>Phản xạ toàn phần</b> là hiện tượng toàn bộ ánh sáng bị <b>phản xạ trở lại</b> môi trường cũ tại mặt phân cách, không còn tia khúc xạ.",
   r"<b>Điều kiện</b>: (1) ánh sáng truyền từ môi trường chiết quang hơn sang môi trường chiết quang kém ($n_1 > n_2$, ví dụ thuỷ tinh → không khí); (2) góc tới lớn hơn hoặc bằng <b>góc tới hạn</b>: $i \ge i_{th}$ với $\sin i_{th} = \dfrac{n_2}{n_1}$.",
   r"Khi $i$ tăng dần (với $n_1 > n_2$), góc khúc xạ tăng nhanh hơn; khi $r = 90^\circ$ thì $i = i_{th}$; vượt quá thì tia khúc xạ biến mất.",
   r"<b>Ứng dụng</b>: <b>sợi quang (cáp quang)</b> gồm lõi chiết suất lớn, vỏ chiết suất nhỏ — ánh sáng phản xạ toàn phần liên tiếp nên truyền đi xa, ít hao hụt; dùng trong truyền thông tin (internet), nội soi y học. Hiện tượng ảo ảnh trên đường nhựa nóng, kim cương lấp lánh cũng liên quan phản xạ toàn phần.",
  ], S(400, 150, R(20, 45, 360, 60, "s f2", 30), R(20, 35, 360, 80, "s", 40),
      P([(40, 75), (100, 50), (160, 100), (220, 50), (280, 100), (340, 50), (372, 63)], "s a", False),
      T(200, 25, "vỏ (chiết suất nhỏ)", "t sm"), T(200, 135, "lõi (chiết suất lớn) – ánh sáng phản xạ toàn phần liên tiếp", "t sm"),
      cap="Ánh sáng truyền trong sợi quang nhờ phản xạ toàn phần"),
  [(r"Xét điều kiện, tính góc tới hạn", r"Kiểm tra $n_1 > n_2$; tính $\sin i_{th} = \dfrac{n_2}{n_1}$; so sánh $i$ với $i_{th}$.",
    [(r"Tia sáng đi từ thuỷ tinh ($n = 1,5$) ra không khí. Tính góc tới hạn. Với góc tới $50^\circ$ có xảy ra phản xạ toàn phần không?", [
      r"$n_1 = 1,5 > n_2 = 1$ nên thoả điều kiện thứ nhất.",
      r"$\sin i_{th} = \dfrac{1}{1,5} \approx 0,667 \Rightarrow i_{th} \approx 41,8^\circ$.",
      r"$i = 50^\circ > 41,8^\circ$ nên thoả điều kiện thứ hai.",
      r"Vậy góc tới hạn khoảng $41,8^\circ$ và với góc tới $50^\circ$ xảy ra phản xạ toàn phần."]),
     (r"Chiếu tia sáng từ không khí vào nước với góc tới $80^\circ$. Có phản xạ toàn phần không?", [
      r"Ánh sáng đi từ không khí ($n = 1$) sang nước ($n = 1,33$): $n_1 < n_2$.",
      r"Không thoả điều kiện $n_1 > n_2$ nên luôn có tia khúc xạ, dù góc tới lớn.",
      r"Vậy không xảy ra phản xạ toàn phần."])]),
  ]),
 U(r"Lăng kính. Màu sắc ánh sáng", [
   r"<b>Lăng kính</b> là khối trong suốt (thường là thuỷ tinh) hình lăng trụ tam giác. Hai mặt bên mà ánh sáng đi qua; mặt còn lại là mặt đáy; góc giữa hai mặt bên là góc chiết quang $A$.",
   r"Tia sáng đơn sắc qua lăng kính bị khúc xạ hai lần (khi vào và khi ra) và tia ló <b>bị lệch về phía đáy</b> lăng kính so với tia tới.",
   r"<b>Tán sắc ánh sáng</b>: chùm ánh sáng trắng qua lăng kính bị phân tách thành dải màu liên tục <b>đỏ, cam, vàng, lục, lam, chàm, tím</b>; tia tím lệch nhiều nhất, tia đỏ lệch ít nhất (chiết suất của thuỷ tinh với ánh sáng tím lớn nhất). Ánh sáng trắng là hỗn hợp của nhiều ánh sáng màu. Cầu vồng là hiện tượng tán sắc ánh sáng Mặt Trời qua các giọt nước.",
   r"<b>Màu sắc của vật</b>: ta thấy vật có màu nào là do ánh sáng màu đó từ vật truyền vào mắt. Vật màu nào thì <b>phản xạ (tán xạ) tốt ánh sáng màu đó</b>, hấp thụ các màu khác; vật màu trắng tán xạ tốt mọi màu; vật màu đen hầu như không tán xạ ánh sáng.",
  ], S(400, 170, P([(150, 20), (90, 140), (210, 140)], "s f2"), Ar(20, 95, 118, 85), T(45, 80, "ánh sáng trắng", "t sm"),
      L(118, 85, 186, 92, "s thin"), L(186, 92, 330, 70, "s a"), L(186, 92, 330, 130, "s"), L(186, 92, 330, 100, "s thin"),
      L(340, 55, 340, 145, "s"), T(368, 74, "đỏ", "t sm a"), T(368, 134, "tím", "t sm"), T(150, 160, "lăng kính", "t sm"),
      cap="Ánh sáng trắng bị tán sắc qua lăng kính; tia tím lệch nhiều nhất"),
  [(r"Giải thích màu sắc vật", r"Xác định ánh sáng chiếu tới gồm những màu nào; vật tán xạ được màu nào thì thấy màu đó, không tán xạ được màu nào thì thấy tối (đen).",
    [(r"Chiếu ánh sáng đỏ vào một tờ giấy trắng có dòng chữ màu xanh lục. Ta thấy tờ giấy và dòng chữ màu gì?", [
      r"Giấy trắng tán xạ tốt mọi ánh sáng màu, nên dưới ánh sáng đỏ giấy có màu đỏ.",
      r"Chữ màu xanh lục chỉ tán xạ tốt ánh sáng lục, hấp thụ ánh sáng đỏ nên gần như không có ánh sáng từ chữ đến mắt.",
      r"Vậy ta thấy nền giấy màu đỏ, dòng chữ màu đen (tối)."])]),
  ]),
 U(r"Thấu kính", [
   r"<b>Thấu kính</b> là khối trong suốt giới hạn bởi hai mặt cong (hoặc một mặt cong, một mặt phẳng). <b>Thấu kính hội tụ</b> (rìa mỏng hơn phần giữa) làm chùm tia song song hội tụ; <b>thấu kính phân kì</b> (rìa dày hơn phần giữa) làm chùm tia song song loe rộng ra.",
   r"Các yếu tố: <b>quang tâm</b> $O$; <b>trục chính</b> $\Delta$ đi qua $O$, vuông góc với thấu kính; hai <b>tiêu điểm</b> $F$, $F'$ đối xứng qua $O$; <b>tiêu cự</b> $f = OF = OF'$.",
   r"<b>Ba tia đặc biệt</b> (thấu kính hội tụ): tia qua quang tâm truyền thẳng; tia song song trục chính cho tia ló qua tiêu điểm $F'$; tia qua tiêu điểm $F$ cho tia ló song song trục chính. Với thấu kính phân kì: tia song song trục chính cho tia ló có <b>đường kéo dài</b> qua $F'$ (nằm cùng phía tia tới).",
   r"<b>Ảnh qua thấu kính hội tụ</b>: vật ngoài tiêu cự ($d > f$) cho <b>ảnh thật, ngược chiều</b> (vật tại $2f$ cho ảnh bằng vật); vật trong tiêu cự ($d < f$) cho <b>ảnh ảo, cùng chiều, lớn hơn vật</b>. <b>Thấu kính phân kì</b> luôn cho ảnh ảo, cùng chiều, nhỏ hơn vật.",
   r"Dựng ảnh $A'B'$ của vật $AB$ (vuông góc trục chính, $A$ trên trục): vẽ hai tia đặc biệt từ $B$, giao điểm (hoặc giao đường kéo dài) là $B'$; hạ vuông góc xuống trục chính được $A'$. Độ lớn tính bằng <b>tam giác đồng dạng</b> (kết quả tương đương công thức $\dfrac{1}{f} = \dfrac{1}{d} \pm \dfrac{1}{d'}$).",
  ], S(400, 200, L(15, 110, 385, 110, "s thin"), L(200, 25, 200, 195, "s"), Ar(200, 110, 200, 25, "s"), Ar(200, 110, 200, 195, "s"),
      Ar(80, 110, 80, 70, "s"), Ar(320, 110, 320, 150, "s a"), D(140, 110), D(260, 110), T(140, 128, "F", "t it"), T(260, 102, "F'", "t it"),
      T(196, 128, "O", "t it", "end"), T(70, 66, "B", "t it"), T(80, 126, "A", "t it"), T(332, 160, "B'", "t it a"), T(330, 102, "A'", "t it a"),
      L(80, 70, 200, 70, "s a"), L(200, 70, 320, 150, "s a"), L(80, 70, 320, 150, "s thin"),
      T(300, 40, "d = 2f → ảnh thật,", "t sm"), T(300, 56, "ngược chiều, bằng vật", "t sm"),
      cap="Dựng ảnh qua thấu kính hội tụ bằng hai tia đặc biệt"),
  [(r"Nhận dạng thấu kính, tính chất ảnh", r"So sánh độ dày rìa và giữa; so sánh $d$ với $f$, $2f$ để nêu tính chất ảnh.",
    [(r"Đặt vật trước thấu kính hội tụ tiêu cự 10 cm, cách thấu kính 6 cm. Nêu tính chất ảnh.", [
      r"$d = 6$ cm $< f = 10$ cm: vật nằm trong khoảng tiêu cự.",
      r"Hai tia ló phân kì, đường kéo dài của chúng cắt nhau trước thấu kính nên ảnh là ảnh ảo.",
      r"Vậy ảnh là ảnh ảo, cùng chiều và lớn hơn vật."])]),
   (r"Tính khoảng cách ảnh, chiều cao ảnh", r"Dựng ảnh, chọn hai cặp tam giác đồng dạng: $\triangle OAB \sim \triangle OA'B'$ và $\triangle F'OI \sim \triangle F'A'B'$ (với $OI = AB$); đặt $k = \dfrac{A'B'}{AB}$ rồi lập phương trình.",
    [(r"Vật $AB$ cao 2 cm đặt vuông góc trục chính, cách thấu kính hội tụ 30 cm; tiêu cự 10 cm. Tìm vị trí và chiều cao ảnh.", [
      r"Ảnh thật vì $d = 30 > f = 10$. Đặt $k = \dfrac{A'B'}{AB}$.",
      r"$\triangle OAB \sim \triangle OA'B'$: $\dfrac{OA'}{OA} = k \Rightarrow OA' = 30k$.",
      r"$\triangle F'OI \sim \triangle F'A'B'$: $\dfrac{F'A'}{OF'} = \dfrac{A'B'}{OI} = k \Rightarrow OA' - 10 = 10k$.",
      r"$30k - 10 = 10k \Rightarrow k = 0,5$; $OA' = 15$ cm; $A'B' = 0,5\cdot 2 = 1$ cm.",
      r"Vậy ảnh thật, ngược chiều, cách thấu kính 15 cm và cao 1 cm."]),
     (r"Vật đặt tại tiêu điểm của thấu kính phân kì tiêu cự 12 cm. Ảnh cách thấu kính bao nhiêu và bằng mấy lần vật?", [
      r"Thấu kính phân kì: $\dfrac{1}{f} = \dfrac{1}{d'} - \dfrac{1}{d}$ (độ lớn) $\Rightarrow \dfrac{1}{d'} = \dfrac{1}{12} + \dfrac{1}{12} = \dfrac{1}{6}$.",
      r"$d' = 6$ cm; $k = \dfrac{d'}{d} = \dfrac{6}{12} = 0,5$.",
      r"Vậy ảnh ảo, cùng chiều, cách thấu kính 6 cm và cao bằng nửa vật."])]),
  ]),
 U(r"Đo tiêu cự thấu kính hội tụ. Kính lúp", [
   r"<b>Đo tiêu cự</b> (thực hành): đặt vật sáng, thấu kính hội tụ và màn trên giá quang học; dịch chuyển vật và màn sao cho thu được ảnh rõ nét, <b>cao bằng vật</b>. Khi đó $d = d' = 2f$, khoảng cách vật – màn $L = 4f$ nên $f = \dfrac{L}{4} = \dfrac{d + d'}{4}$.",
   r"<b>Kính lúp</b> là thấu kính hội tụ có tiêu cự ngắn, dùng quan sát vật nhỏ. Đặt vật <b>trong khoảng tiêu cự</b> để thu được ảnh ảo, cùng chiều, lớn hơn vật.",
   r"<b>Số bội giác</b> $G = \dfrac{25}{f}$ ($f$ tính bằng cm), ghi trên vành kính: 2x, 3x, 5x… Kính có $G$ càng lớn thì tiêu cự càng ngắn, ảnh quan sát được càng to.",
   r"Cách dùng: đặt kính gần vật, mắt sau kính, dịch chuyển kính từ gần ra xa vật đến khi nhìn rõ ảnh.",
  ], S(400, 180, L(15, 130, 385, 130, "s thin"), L(220, 40, 220, 175, "s"), Ar(220, 130, 220, 40, "s"), Ar(220, 130, 220, 175, "s"),
      Ar(180, 130, 180, 100, "s"), Ar(140, 130, 140, 70, "s d"), D(300, 130), T(300, 148, "F'", "t it"), D(140, 130), T(140, 148, "F", "t it"),
      L(180, 100, 220, 100, "s a"), L(220, 100, 340, 145, "s a"), L(180, 100, 260, 160, "s thin"), L(140, 70, 220, 100, "s d"), L(140, 70, 180, 100, "s d"),
      T(174, 96, "B", "t it", "end"), T(134, 66, "B'", "t it", "end"), T(75, 35, "ảnh ảo, lớn hơn vật", "t sm a"), T(330, 70, "mắt đặt sau kính", "t sm"),
      cap="Vật trong khoảng tiêu cự của kính lúp cho ảnh ảo lớn hơn vật"),
  [(r"Tính tiêu cự, số bội giác", r"Ảnh bằng vật: $f = \dfrac{L}{4}$. Kính lúp: $G = \dfrac{25}{f}$ hoặc $f = \dfrac{25}{G}$ (cm).",
    [(r"Khi đo tiêu cự, thu được ảnh rõ nét cao bằng vật lúc khoảng cách vật – màn là 60 cm. Tính tiêu cự thấu kính.", [
      r"Ảnh cao bằng vật nên $d = d' = 2f$, $L = d + d' = 4f$.",
      r"$f = \dfrac{60}{4} = 15$ cm.",
      r"Vậy tiêu cự thấu kính là 15 cm."]),
     (r"Một kính lúp ghi 2,5x. Tính tiêu cự. Muốn quan sát rõ, đặt vật cách kính trong khoảng nào?", [
      r"$f = \dfrac{25}{G} = \dfrac{25}{2,5} = 10$ cm.",
      r"Cần đặt vật trong khoảng tiêu cự để có ảnh ảo lớn hơn vật.",
      r"Vậy tiêu cự 10 cm, đặt vật cách kính dưới 10 cm."])]),
  ]),
 ]),
CH(r"Chương III. Điện", [
  r"Định luật Ohm $I = \dfrac{U}{R}$; điện trở dây dẫn $R = \rho\dfrac{l}{S}$.",
  r"Nối tiếp: $I$ như nhau, $U = U_1 + U_2$, $R_{td} = R_1 + R_2$. Song song: $U$ như nhau, $I = I_1 + I_2$, $\dfrac{1}{R_{td}} = \dfrac{1}{R_1} + \dfrac{1}{R_2}$. Năng lượng điện $W = UIt$, công suất $\mathscr{P} = UI$.",
 ], [
 U(r"Điện trở. Định luật Ohm", [
   r"<b>Điện trở</b> $R$ đặc trưng cho mức độ <b>cản trở dòng điện</b> của vật dẫn: $R = \dfrac{U}{I}$, đơn vị ohm (Ω); 1 kΩ = 1000 Ω, 1 MΩ = $10^6$ Ω.",
   r"<b>Định luật Ohm</b>: cường độ dòng điện qua dây dẫn tỉ lệ thuận với hiệu điện thế đặt vào hai đầu dây và tỉ lệ nghịch với điện trở của dây: $I = \dfrac{U}{R}$. Đồ thị $I$ theo $U$ là đường thẳng đi qua gốc toạ độ.",
   r"Điện trở của dây dẫn <b>tỉ lệ thuận với chiều dài</b> $l$, <b>tỉ lệ nghịch với tiết diện</b> $S$ và phụ thuộc vật liệu: $R = \rho\dfrac{l}{S}$; $\rho$ (Ω·m) là điện trở suất. Bạc, đồng có $\rho$ nhỏ (dẫn điện tốt, làm dây dẫn); nichrome có $\rho$ lớn (làm dây đốt nóng).",
   r"Lưu ý đổi đơn vị: 1 mm² = $10^{-6}$ m². Tiết diện dây tròn đường kính $d$: $S = \dfrac{\pi d^2}{4}$.",
  ], S(400, 180, L(50, 160, 360, 160, "s"), L(50, 160, 50, 15, "s"), Ar(350, 160, 370, 160, "s"), Ar(50, 25, 50, 10, "s"),
      L(50, 160, 330, 40, "s a"), L(190, 160, 190, 100, "s d"), L(50, 100, 190, 100, "s d"), D(190, 100),
      T(375, 176, "U (V)", "t sm", "end"), T(60, 14, "I (A)", "t sm", "start"), T(190, 175, "6", "t sm"), T(38, 104, "0,5", "t sm", "end"),
      T(270, 110, "I = U/R", "t b a"), T(290, 128, "R = 6 : 0,5 = 12 Ω", "t sm"), cap="Đồ thị I theo U là đường thẳng qua gốc toạ độ"),
  [(r"Vận dụng định luật Ohm", r"$I = \dfrac{U}{R}$; $U = IR$; $R = \dfrac{U}{I}$. Với cùng điện trở, $U$ tăng bao nhiêu lần thì $I$ tăng bấy nhiêu lần.",
    [(r"Đặt hiệu điện thế 12 V vào hai đầu điện trở thì dòng điện qua nó là 0,5 A. Tính điện trở. Nếu tăng hiệu điện thế lên 18 V thì cường độ dòng điện bằng bao nhiêu?", [
      r"$R = \dfrac{U}{I} = \dfrac{12}{0,5} = 24$ Ω.",
      r"$I' = \dfrac{U'}{R} = \dfrac{18}{24} = 0,75$ A.",
      r"Vậy điện trở là 24 Ω; khi $U = 18$ V thì $I = 0,75$ A."])]),
   (r"Tính điện trở dây dẫn", r"Đổi $l$ ra m, $S$ ra m², rồi $R = \rho\dfrac{l}{S}$.",
    [(r"Dây nichrome dài 2 m, tiết diện 0,5 mm², điện trở suất $1,1\cdot 10^{-6}$ Ω·m. Tính điện trở dây.", [
      r"$S = 0,5$ mm² $= 0,5\cdot 10^{-6}$ m².",
      r"$R = 1,1\cdot 10^{-6}\cdot \dfrac{2}{0,5\cdot 10^{-6}} = 4,4$ Ω.",
      r"Vậy điện trở của dây là 4,4 Ω."])]),
  ]),
 U(r"Đoạn mạch nối tiếp. Đoạn mạch song song", [
   r"<b>Đoạn mạch nối tiếp</b> ($R_1$ nt $R_2$): cường độ dòng điện như nhau tại mọi điểm $I = I_1 = I_2$; hiệu điện thế $U = U_1 + U_2$; điện trở tương đương $R_{td} = R_1 + R_2$ (lớn hơn mỗi điện trở thành phần). Hiệu điện thế tỉ lệ thuận với điện trở: $\dfrac{U_1}{U_2} = \dfrac{R_1}{R_2}$.",
   r"<b>Đoạn mạch song song</b> ($R_1 \parallel R_2$): hiệu điện thế như nhau $U = U_1 = U_2$; cường độ mạch chính $I = I_1 + I_2$; $\dfrac{1}{R_{td}} = \dfrac{1}{R_1} + \dfrac{1}{R_2}$, hay $R_{td} = \dfrac{R_1R_2}{R_1 + R_2}$ (nhỏ hơn mỗi điện trở thành phần). Dòng điện tỉ lệ nghịch với điện trở: $\dfrac{I_1}{I_2} = \dfrac{R_2}{R_1}$.",
   r"Trong mạng điện gia đình, các dụng cụ được mắc <b>song song</b> để cùng hoạt động ở hiệu điện thế định mức 220 V và bật/tắt độc lập; cầu chì, aptomat được mắc <b>nối tiếp</b> với mạch cần bảo vệ.",
  ], S(400, 155, T(95, 18, "nối tiếp", "t b"), L(15, 60, 40, 60, "s"), R(40, 50, 50, 20, "s f1"), L(90, 60, 110, 60, "s"), R(110, 50, 50, 20, "s f1"), L(160, 60, 180, 60, "s"),
      T(65, 44, "R₁", "t sm"), T(135, 44, "R₂", "t sm"), T(95, 95, "I = I₁ = I₂", "t sm"), T(95, 112, "U = U₁ + U₂", "t sm"), T(95, 129, "R = R₁ + R₂", "t sm a"),
      T(305, 18, "song song", "t b"), L(220, 65, 245, 65, "s"), L(245, 40, 245, 90, "s"), L(365, 40, 365, 90, "s"), L(365, 65, 390, 65, "s"),
      L(245, 40, 280, 40, "s"), R(280, 33, 50, 14, "s f2"), L(330, 40, 365, 40, "s"), L(245, 90, 280, 90, "s"), R(280, 83, 50, 14, "s f2"), L(330, 90, 365, 90, "s"),
      T(305, 58, "R₁", "t sm"), T(305, 108, "R₂", "t sm"), D(245, 65), D(365, 65),
      T(305, 128, "U = U₁ = U₂;  I = I₁ + I₂", "t sm"), T(305, 145, "1/R = 1/R₁ + 1/R₂", "t sm a"), cap="Hai cách mắc điện trở và các hệ thức"),
  [(r"Tính toán đoạn mạch nối tiếp", r"Tính $R_{td} = R_1 + R_2$ → $I = \dfrac{U}{R_{td}}$ → $U_1 = IR_1$, $U_2 = IR_2$.",
    [(r"Cho $R_1 = 10$ Ω nối tiếp $R_2 = 20$ Ω, hiệu điện thế hai đầu đoạn mạch 12 V. Tính cường độ dòng điện và hiệu điện thế trên mỗi điện trở.", [
      r"$R_{td} = 10 + 20 = 30$ Ω; $I = \dfrac{12}{30} = 0,4$ A.",
      r"$U_1 = 0,4\cdot 10 = 4$ V; $U_2 = 0,4\cdot 20 = 8$ V (kiểm tra: $4 + 8 = 12$ V).",
      r"Vậy $I = 0,4$ A, $U_1 = 4$ V, $U_2 = 8$ V."])]),
   (r"Tính toán đoạn mạch song song", r"$U_1 = U_2 = U$ → $I_1 = \dfrac{U}{R_1}$, $I_2 = \dfrac{U}{R_2}$ → $I = I_1 + I_2$; kiểm tra bằng $R_{td}$.",
    [(r"Cho $R_1 = 6$ Ω song song $R_2 = 3$ Ω, mắc vào hiệu điện thế 6 V. Tính điện trở tương đương và cường độ dòng điện mạch chính, mỗi nhánh.", [
      r"$R_{td} = \dfrac{6\cdot 3}{6 + 3} = 2$ Ω.",
      r"$I_1 = \dfrac{6}{6} = 1$ A; $I_2 = \dfrac{6}{3} = 2$ A; $I = 1 + 2 = 3$ A (đúng bằng $\dfrac{6}{2}$).",
      r"Vậy $R_{td} = 2$ Ω, $I = 3$ A, $I_1 = 1$ A, $I_2 = 2$ A."])]),
  ]),
 U(r"Năng lượng của dòng điện và công suất điện", [
   r"Dòng điện mang năng lượng (<b>năng lượng điện</b>) vì nó có khả năng thực hiện công, làm nóng vật, phát sáng… Năng lượng điện chuyển hoá thành các dạng khác: nhiệt (bàn là, ấm điện), quang (đèn), cơ (quạt, máy bơm).",
   r"Năng lượng điện tiêu thụ của đoạn mạch: $W = U\cdot I\cdot t$ (J). Đơn vị thực tế: <b>kilowatt giờ</b> (kWh), 1 kWh = 3 600 000 J; công tơ điện đếm số kWh, mỗi “số điện” là 1 kWh.",
   r"<b>Công suất điện</b>: $\mathscr{P} = \dfrac{W}{t} = U\cdot I$ (W). Với điện trở: $\mathscr{P} = I^2R = \dfrac{U^2}{R}$. Số ghi trên dụng cụ (220 V – 1000 W) là hiệu điện thế định mức và công suất định mức: dùng đúng 220 V thì dụng cụ tiêu thụ đúng 1000 W.",
   r"Tiết kiệm điện: dùng thiết bị hiệu suất cao (đèn LED), tắt khi không dùng, không để chế độ chờ, tận dụng ánh sáng và gió tự nhiên.",
  ], S(400, 185, bars(40, 140, 340, 110, [10, 60, 100, 700, 1000], ["đèn LED", "quạt", "tivi", "nồi cơm", "bàn là"], gap=20),
      T(210, 178, "công suất định mức (W) – minh hoạ", "t sm"), cap="Công suất một số dụng cụ điện thường gặp"),
  [(r"Tính năng lượng điện, tiền điện", r"$W = \mathscr{P}\cdot t$; muốn ra kWh thì dùng $\mathscr{P}$ (kW) × $t$ (h). Tiền điện = số kWh × đơn giá.",
    [(r"Một bóng đèn 220 V – 100 W dùng đúng định mức 5 giờ mỗi ngày. Tính điện năng tiêu thụ trong 30 ngày và tiền điện với giá 2000 đồng/kWh.", [
      r"$\mathscr{P} = 100$ W $= 0,1$ kW; $t = 5\cdot 30 = 150$ h.",
      r"$W = 0,1\cdot 150 = 15$ kWh.",
      r"Tiền điện: $15\cdot 2000 = 30\,000$ đồng.",
      r"Vậy đèn tiêu thụ 15 kWh, tiền điện 30 000 đồng."])]),
   (r"Tính cường độ định mức, điện trở", r"$I = \dfrac{\mathscr{P}}{U}$; $R = \dfrac{U^2}{\mathscr{P}}$.",
    [(r"Ấm điện ghi 220 V – 1000 W. Tính cường độ dòng điện định mức, điện trở và năng lượng tiêu thụ trong 15 phút.", [
      r"$I = \dfrac{1000}{220} \approx 4,55$ A; $R = \dfrac{220^2}{1000} = 48,4$ Ω.",
      r"$W = 1000\cdot 900 = 900\,000$ J $= 0,25$ kWh.",
      r"Vậy $I \approx 4,55$ A, $R = 48,4$ Ω, $W = 0,25$ kWh."])]),
  ]),
 ]),
CH(r"Chương IV. Điện từ", [
  r"Khi số đường sức từ xuyên qua tiết diện cuộn dây dẫn kín biến thiên thì trong cuộn dây xuất hiện dòng điện cảm ứng.",
  r"Dòng điện xoay chiều luân phiên đổi chiều; có tác dụng nhiệt, phát sáng, từ, sinh lí; tần số lưới điện Việt Nam là 50 Hz.",
 ], [
 U(r"Cảm ứng điện từ. Nguyên tắc tạo ra dòng điện xoay chiều", [
   r"<b>Hiện tượng cảm ứng điện từ</b>: đưa nam châm lại gần hoặc ra xa cuộn dây kín, hay quay nam châm/cuộn dây… thì trong cuộn dây xuất hiện <b>dòng điện cảm ứng</b>. Dòng điện chỉ tồn tại trong thời gian có sự biến đổi.",
   r"<b>Điều kiện</b>: số <b>đường sức từ xuyên qua tiết diện</b> $S$ của cuộn dây dẫn kín <b>biến thiên</b> (tăng hoặc giảm). Nam châm đứng yên trong cuộn dây thì không có dòng cảm ứng.",
   r"Khi số đường sức từ <b>tăng</b> rồi <b>giảm</b> luân phiên thì dòng cảm ứng đổi chiều luân phiên: đó là <b>dòng điện xoay chiều</b>. Đồ thị cường độ theo thời gian có dạng hình sin.",
   r"<b>Máy phát điện xoay chiều</b> gồm hai bộ phận chính: <b>nam châm</b> và <b>cuộn dây</b>; một bộ phận đứng yên (stator), bộ phận kia quay (rotor). Máy phát công suất lớn thường có nam châm điện quay, cuộn dây đứng yên.",
  ], S(420, 160, R(30, 60, 80, 36, "s f1"), L(70, 60, 70, 96, "s"), T(50, 83, "N", "t b"), T(90, 83, "S", "t b"), Ar(30, 110, 100, 110), T(65, 128, "di chuyển", "t sm a"),
      R(125, 55, 90, 46, "s"), L(135, 55, 145, 101, "s thin"), L(150, 55, 160, 101, "s thin"), L(165, 55, 175, 101, "s thin"), L(180, 55, 190, 101, "s thin"), L(195, 55, 205, 101, "s thin"),
      L(140, 101, 140, 140, "s"), L(200, 101, 200, 140, "s"), L(140, 140, 155, 140, "s"), L(185, 140, 200, 140, "s"), C(170, 140, 14, "s f2"), T(170, 145, "G", "t b"),
      T(170, 40, "cuộn dây", "t sm"), L(250, 80, 410, 80, "s thin"), L(250, 30, 250, 135, "s thin"),
      P([(250 + k * 2, 80 - 40 * math.sin(k * math.pi / 40)) for k in range(0, 79)], "s a", False), T(405, 96, "t", "t it"), T(262, 30, "i", "t it", "start"),
      T(330, 150, "dòng điện xoay chiều", "t sm"), cap="Nam châm chuyển động tạo dòng cảm ứng; dòng xoay chiều đổi chiều tuần hoàn"),
  [(r"Xác định có xuất hiện dòng điện cảm ứng không", r"Hỏi: cuộn dây có kín không? Số đường sức từ qua tiết diện cuộn dây có thay đổi không?",
    [(r"Trường hợp nào có dòng cảm ứng trong cuộn dây kín: (a) nam châm đứng yên trong lòng cuộn dây; (b) quay nam châm trước cuộn dây; (c) đưa cuộn dây ra xa nam châm?", [
      r"(a) Số đường sức từ qua cuộn dây không đổi ⇒ không có dòng cảm ứng.",
      r"(b) Khi quay, số đường sức từ qua cuộn dây thay đổi liên tục ⇒ có dòng cảm ứng (xoay chiều).",
      r"(c) Ra xa nam châm, số đường sức từ giảm ⇒ có dòng cảm ứng.",
      r"Vậy trường hợp (b) và (c) có dòng điện cảm ứng."])]),
  ]),
 U(r"Tác dụng của dòng điện xoay chiều", [
   r"<b>Tác dụng nhiệt</b>: dòng điện xoay chiều làm nóng dây dẫn (bàn là, bếp điện, ấm điện). <b>Tác dụng phát sáng</b>: đèn sợi đốt, đèn LED, đèn huỳnh quang.",
   r"<b>Tác dụng từ</b>: nam châm điện dùng dòng xoay chiều hút đinh sắt; khi dòng điện đổi chiều thì lực từ tác dụng lên nam châm vĩnh cửu cũng đổi chiều (kim nam châm dao động). Động cơ điện, loa điện hoạt động nhờ tác dụng từ.",
   r"<b>Tác dụng sinh lí</b>: dòng điện qua cơ thể gây co giật cơ, có thể nguy hiểm đến tính mạng; ứng dụng trong y học (máy điện châm) với dòng rất nhỏ. Cần tuyệt đối an toàn với điện lưới 220 V.",
   r"<b>Đo</b> cường độ và hiệu điện thế xoay chiều bằng ampe kế, vôn kế xoay chiều (kí hiệu AC hoặc ~); giá trị đo được là <b>giá trị hiệu dụng</b>, mắc không cần phân biệt cực. Lưới điện Việt Nam: 220 V – 50 Hz (dòng đổi chiều 100 lần mỗi giây).",
  ], S(400, 130, box(15, 15, 85, 44, "Nhiệt|bàn là, bếp", "s f1"), box(110, 15, 85, 44, "Phát sáng|đèn", "s f1"),
      box(205, 15, 85, 44, "Từ|động cơ, loa", "s f2"), box(300, 15, 85, 44, "Sinh lí|điện giật", "s f2"),
      T(200, 90, "Dòng điện xoay chiều 220 V – 50 Hz", "t b a"), T(200, 112, "đo bằng ampe kế, vôn kế xoay chiều (AC ~)", "t sm"),
      cap="Bốn tác dụng của dòng điện xoay chiều"),
  [(r"Nhận biết tác dụng của dòng điện xoay chiều", r"Xét dạng năng lượng mà điện năng chuyển hoá thành trong thiết bị: nhiệt, quang, cơ (do tác dụng từ), hay tác động lên cơ thể.",
    [(r"Khi quạt điện hoạt động, dòng điện xoay chiều gây những tác dụng nào? Tác dụng nào có ích?", [
      r"Động cơ quạt quay được nhờ tác dụng từ của dòng điện ⇒ tác dụng từ (có ích).",
      r"Động cơ và dây dẫn nóng lên ⇒ tác dụng nhiệt (hao phí).",
      r"Vậy quạt điện có tác dụng từ (có ích) và tác dụng nhiệt (không mong muốn)."])]),
  ]),
 ]),
CH(r"Chương V. Năng lượng với cuộc sống", [
  r"Hầu hết năng lượng trên Trái Đất bắt nguồn từ Mặt Trời. Nhiên liệu hoá thạch (than, dầu mỏ, khí tự nhiên) là năng lượng không tái tạo, đốt cháy thải $\mathrm{CO_2}$ gây hiệu ứng nhà kính.",
  r"Năng lượng tái tạo: Mặt Trời, gió, nước, sinh khối, địa nhiệt, sóng biển – thuỷ triều; ít gây ô nhiễm, cần được ưu tiên phát triển.",
 ], [
 U(r"Vòng năng lượng trên Trái Đất. Năng lượng hoá thạch", [
   r"<b>Vòng năng lượng trên Trái Đất</b>: năng lượng Mặt Trời làm nước bốc hơi, tạo mây, mưa (năng lượng của nước); làm nóng không khí không đều tạo gió; được thực vật hấp thụ qua quang hợp rồi truyền qua chuỗi thức ăn; xác sinh vật bị vùi lấp hàng triệu năm tạo thành than, dầu mỏ, khí tự nhiên.",
   r"<b>Năng lượng hoá thạch</b> từ than đá, dầu mỏ, khí tự nhiên: dễ khai thác, vận chuyển, cho nhiều năng lượng; nhưng <b>không tái tạo</b> (cạn kiệt dần) và khi đốt sinh ra $\mathrm{CO_2}$, $\mathrm{SO_2}$, $\mathrm{NO_x}$, bụi… gây ô nhiễm, mưa acid, <b>hiệu ứng nhà kính</b> và biến đổi khí hậu.",
   r"Sử dụng tiết kiệm, hiệu quả: tắt thiết bị khi không dùng, dùng phương tiện công cộng, cải tiến động cơ, thay dần bằng năng lượng tái tạo.",
  ], S(400, 170, C(55, 85, 30, "s f1"), T(55, 90, "Mặt Trời", "t sm b"),
      box(150, 8, 110, 30, "nước: mưa, sông", "s f2"), box(150, 48, 110, 30, "gió", "s f2"), box(150, 88, 110, 30, "thực vật (quang hợp)", "s f2"),
      box(150, 128, 110, 34, "ánh sáng, nhiệt", "s f2"), Ar(85, 75, 148, 23), Ar(87, 80, 148, 63), Ar(87, 90, 148, 103), Ar(85, 98, 148, 143),
      Ar(262, 103, 288, 103), box(290, 80, 100, 46, "than, dầu, khí|(hàng triệu năm)", "s f1"), cap="Năng lượng Mặt Trời là nguồn gốc của hầu hết các nguồn năng lượng"),
  [(r"Phân tích ưu, nhược điểm nguồn năng lượng", r"Xét: có tái tạo không, ảnh hưởng môi trường, giá thành, độ ổn định.",
    [(r"Vì sao cần hạn chế dùng năng lượng hoá thạch?", [
      r"Trữ lượng có hạn, hình thành qua hàng triệu năm nên sẽ cạn kiệt.",
      r"Đốt cháy thải nhiều $\mathrm{CO_2}$ làm tăng hiệu ứng nhà kính; thải $\mathrm{SO_2}$, $\mathrm{NO_x}$ gây mưa acid, bụi gây bệnh hô hấp.",
      r"Vậy cần sử dụng tiết kiệm và thay thế dần bằng năng lượng tái tạo."])]),
  ]),
 U(r"Một số dạng năng lượng tái tạo", [
   r"<b>Năng lượng tái tạo</b> là năng lượng từ nguồn liên tục được bổ sung trong tự nhiên: Mặt Trời, gió, nước (thuỷ điện), sinh khối (gỗ, phụ phẩm nông nghiệp, biogas), địa nhiệt, sóng biển, thuỷ triều.",
   r"<b>Năng lượng Mặt Trời</b>: pin quang điện biến quang năng thành điện năng; máy nước nóng năng lượng Mặt Trời. <b>Gió</b>: tua bin gió quay máy phát điện. <b>Thuỷ điện</b>: thế năng của nước trên hồ chứa → động năng → quay tua bin.",
   r"Ưu điểm: gần như vô tận, ít phát thải khí nhà kính. Hạn chế: phụ thuộc thời tiết, địa lí; chi phí đầu tư ban đầu lớn; thuỷ điện có thể ảnh hưởng hệ sinh thái, di dân.",
   r"Hiệu suất chuyển hoá: $H = \dfrac{\text{năng lượng có ích}}{\text{năng lượng toàn phần}}\cdot 100\%$; pin Mặt Trời thông dụng có hiệu suất khoảng 15 – 22%.",
  ], S(400, 150, R(20, 60, 90, 50, "s f1"), L(50, 60, 50, 110, "s thin"), L(80, 60, 80, 110, "s thin"), L(20, 85, 110, 85, "s thin"), L(65, 110, 65, 135, "s"), T(65, 50, "pin Mặt Trời", "t sm"),
      L(200, 135, 200, 60, "s"), C(200, 55, 5, "s f2"), L(200, 55, 200, 15, "s"), L(200, 55, 235, 75, "s"), L(200, 55, 165, 75, "s"), T(200, 148, "tua bin gió", "t sm"),
      P([(290, 135), (290, 50), (330, 50), (350, 135)], "s f2"), R(350, 110, 40, 25, "s f1"), Ar(330, 100, 370, 118), T(340, 40, "đập thuỷ điện", "t sm"),
      cap="Một số cách khai thác năng lượng tái tạo"),
  [(r"Tính năng lượng từ pin Mặt Trời", r"Công suất ánh sáng chiếu tới = cường độ bức xạ (W/m²) × diện tích; công suất điện = $H$ × công suất chiếu tới; $W = \mathscr{P}\cdot t$.",
    [(r"Tấm pin Mặt Trời diện tích 1,5 m², nhận bức xạ 1000 W/m², hiệu suất 20%. Tính công suất điện và điện năng tạo ra trong 5 giờ.", [
      r"Công suất bức xạ chiếu tới: $1000\cdot 1,5 = 1500$ W.",
      r"Công suất điện: $1500\cdot 20\% = 300$ W $= 0,3$ kW.",
      r"Điện năng trong 5 giờ: $0,3\cdot 5 = 1,5$ kWh.",
      r"Vậy tấm pin cho công suất 300 W và tạo ra 1,5 kWh trong 5 giờ."])]),
  ]),
 ]),
CH(r"Chương VI. Kim loại. Sự khác nhau cơ bản giữa phi kim và kim loại", [
  r"Kim loại có tính dẻo, dẫn điện, dẫn nhiệt, ánh kim; tác dụng với oxygen, phi kim, acid, dung dịch muối; kim loại mạnh (Na, K, Ca) tác dụng với nước.",
  r"Dãy hoạt động hoá học: K, Na, Ca, Mg, Al, Zn, Fe, Pb, H, Cu, Ag, Au. Tách kim loại bằng điện phân nóng chảy, nhiệt luyện, thuỷ luyện; hợp kim (gang, thép, inox, duralumin) có nhiều tính chất ưu việt.",
 ], [
 U(r"Tính chất chung của kim loại", [
   r"<b>Tính chất vật lí</b>: kim loại có <b>tính dẻo</b> (dát mỏng, kéo sợi), <b>dẫn điện</b> (tốt nhất là Ag, rồi Cu, Au, Al, Fe), <b>dẫn nhiệt</b>, có <b>ánh kim</b>. Ở điều kiện thường các kim loại là chất rắn, trừ thuỷ ngân (Hg) ở thể lỏng. Khối lượng riêng, nhiệt độ nóng chảy khác nhau nhiều (Li rất nhẹ, W nóng chảy ở khoảng 3400 °C).",
   r"<b>Tác dụng với oxygen</b> tạo oxide: $\mathrm{3Fe + 2O_2 \xrightarrow{t^\circ} Fe_3O_4}$; $\mathrm{4Al + 3O_2 \xrightarrow{t^\circ} 2Al_2O_3}$. <b>Tác dụng với phi kim khác</b> tạo muối: $\mathrm{2Fe + 3Cl_2 \xrightarrow{t^\circ} 2FeCl_3}$; $\mathrm{Fe + S \xrightarrow{t^\circ} FeS}$.",
   r"<b>Tác dụng với dung dịch acid</b> (HCl, $\mathrm{H_2SO_4}$ loãng) tạo muối và khí hydrogen (với kim loại đứng trước H): $\mathrm{Fe + 2HCl \rightarrow FeCl_2 + H_2}$; $\mathrm{Zn + H_2SO_4 \rightarrow ZnSO_4 + H_2}$. Lưu ý: Fe tác dụng với HCl tạo muối sắt(II).",
   r"<b>Tác dụng với dung dịch muối</b>: kim loại mạnh hơn đẩy kim loại yếu hơn ra khỏi muối: $\mathrm{Fe + CuSO_4 \rightarrow FeSO_4 + Cu}$ (đinh sắt phủ lớp đồng đỏ). <b>Tác dụng với nước</b>: Na, K, Ca… phản ứng ở nhiệt độ thường: $\mathrm{2Na + 2H_2O \rightarrow 2NaOH + H_2}$.",
  ], S(400, 170, box(150, 70, 100, 34, "KIM LOẠI", "s f1", tc="t b"),
      box(10, 10, 150, 34, "+ O₂ → oxide", "s f2"), box(240, 10, 150, 34, "+ phi kim → muối", "s f2"),
      box(10, 128, 150, 34, "+ acid → muối + H₂", "s f2"), box(240, 128, 150, 34, "+ muối → muối mới + KL", "s f2"),
      Ar(170, 70, 130, 46), Ar(230, 70, 270, 46), Ar(170, 104, 130, 126), Ar(230, 104, 270, 126), cap="Tính chất hoá học chung của kim loại"),
  [(r"Viết phương trình hoá học của kim loại", r"Xác định sản phẩm theo loại phản ứng; ghi hoá trị đúng (Fe + Cl₂ → $\mathrm{FeCl_3}$, Fe + HCl → $\mathrm{FeCl_2}$); cân bằng số nguyên tử mỗi nguyên tố.",
    [(r"Viết PTHH khi cho aluminium lần lượt tác dụng với oxygen, chlorine và dung dịch hydrochloric acid.", [
      r"$\mathrm{4Al + 3O_2 \xrightarrow{t^\circ} 2Al_2O_3}$.",
      r"$\mathrm{2Al + 3Cl_2 \xrightarrow{t^\circ} 2AlCl_3}$.",
      r"$\mathrm{2Al + 6HCl \rightarrow 2AlCl_3 + 3H_2}$.",
      r"Vậy Al (hoá trị III) tạo $\mathrm{Al_2O_3}$, $\mathrm{AlCl_3}$ và giải phóng $\mathrm{H_2}$ với acid."])]),
   (r"Tính theo phương trình phản ứng kim loại – acid", r"$n = \dfrac{m}{M}$; dựa vào tỉ lệ mol trong PTHH; thể tích khí ở điều kiện chuẩn (25 °C, 1 bar): $V = n\cdot 24,79$ L.",
    [(r"Cho 5,6 g Fe tác dụng hết với dung dịch HCl dư. Tính thể tích khí $\mathrm{H_2}$ (đkc) và khối lượng muối tạo thành.", [
      r"$n_{Fe} = \dfrac{5,6}{56} = 0,1$ mol. PTHH: $\mathrm{Fe + 2HCl \rightarrow FeCl_2 + H_2}$.",
      r"$n_{H_2} = n_{FeCl_2} = 0,1$ mol.",
      r"$V_{H_2} = 0,1\cdot 24,79 = 2,479$ L; $m_{FeCl_2} = 0,1\cdot 127 = 12,7$ g.",
      r"Vậy thu được 2,479 L khí $\mathrm{H_2}$ và 12,7 g $\mathrm{FeCl_2}$."])]),
  ]),
 U(r"Dãy hoạt động hoá học", [
   r"<b>Dãy hoạt động hoá học</b> của một số kim loại xếp theo chiều <b>giảm dần mức độ hoạt động</b>: K, Na, Ca, Mg, Al, Zn, Fe, Pb, (H), Cu, Ag, Au. Mẹo nhớ: “Khi Nào Cần May Áo Záp Sắt Phải Hỏi Cửa Hàng Á Âu”.",
   r"Ý nghĩa 1: kim loại <b>đứng đầu dãy</b> (K, Na, Ca, Ba) phản ứng với nước ở nhiệt độ thường tạo dung dịch base và giải phóng $\mathrm{H_2}$.",
   r"Ý nghĩa 2: kim loại <b>đứng trước H</b> phản ứng với dung dịch HCl, $\mathrm{H_2SO_4}$ loãng giải phóng $\mathrm{H_2}$; Cu, Ag, Au không phản ứng.",
   r"Ý nghĩa 3: kim loại đứng trước (<b>trừ</b> K, Na, Ca, Ba) đẩy được kim loại đứng sau ra khỏi dung dịch muối: $\mathrm{Cu + 2AgNO_3 \rightarrow Cu(NO_3)_2 + 2Ag}$. Còn Na cho vào dung dịch $\mathrm{CuSO_4}$ thì phản ứng với nước trước, tạo NaOH rồi kết tủa $\mathrm{Cu(OH)_2}$.",
  ], S(400, 110, *[box(12 + i * 31.3, 25, 29, 32, s, "s f2" if s == "H" else "s f1", rx=4, tc="t sm b") for i, s in enumerate(["K", "Na", "Ca", "Mg", "Al", "Zn", "Fe", "Pb", "H", "Cu", "Ag", "Au"])],
      Ar(20, 75, 380, 75), T(200, 95, "mức độ hoạt động hoá học giảm dần", "t sm a"), T(200, 15, "dãy hoạt động hoá học", "t sm b"),
      cap="Dãy hoạt động hoá học của kim loại"),
  [(r"Dự đoán phản ứng theo dãy hoạt động", r"So sánh vị trí kim loại với H (phản ứng với acid) hoặc với kim loại trong muối (phản ứng thế); nhớ ngoại lệ K, Na, Ca, Ba.",
    [(r"Những cặp chất nào phản ứng được: (a) Cu + HCl; (b) Zn + $\mathrm{CuSO_4}$; (c) Ag + $\mathrm{CuSO_4}$; (d) Mg + $\mathrm{H_2SO_4}$ loãng? Viết PTHH.", [
      r"(a) Cu đứng sau H ⇒ không phản ứng.",
      r"(b) Zn đứng trước Cu ⇒ $\mathrm{Zn + CuSO_4 \rightarrow ZnSO_4 + Cu}$.",
      r"(c) Ag đứng sau Cu ⇒ không phản ứng.",
      r"(d) Mg đứng trước H ⇒ $\mathrm{Mg + H_2SO_4 \rightarrow MgSO_4 + H_2}$.",
      r"Vậy chỉ có (b) và (d) xảy ra phản ứng."])]),
  ]),
 U(r"Tách kim loại và việc sử dụng hợp kim", [
   r"Trong tự nhiên, hầu hết kim loại tồn tại ở dạng hợp chất (quặng); chỉ một số kim loại kém hoạt động như Au, Pt (đôi khi Ag, Cu) có ở dạng đơn chất. <b>Tách kim loại</b> là khử ion kim loại trong hợp chất thành nguyên tử.",
   r"<b>Điện phân nóng chảy</b> cho kim loại mạnh (K → Al): $\mathrm{2Al_2O_3 \xrightarrow{đpnc,\ cryolite} 4Al + 3O_2}$; $\mathrm{2NaCl \xrightarrow{đpnc} 2Na + Cl_2}$. <b>Nhiệt luyện</b> cho kim loại trung bình (Zn → Cu), dùng chất khử C, CO, $\mathrm{H_2}$: $\mathrm{Fe_2O_3 + 3CO \xrightarrow{t^\circ} 2Fe + 3CO_2}$; $\mathrm{CuO + H_2 \xrightarrow{t^\circ} Cu + H_2O}$. <b>Thuỷ luyện</b>: dùng kim loại mạnh đẩy kim loại yếu ra khỏi dung dịch muối.",
   r"<b>Hợp kim</b> là vật liệu kim loại có chứa thêm một số nguyên tố khác (kim loại hoặc phi kim). Hợp kim thường cứng, bền, chống ăn mòn tốt hơn kim loại nguyên chất.",
   r"<b>Gang</b>: hợp kim Fe – C (2 – 5% C), cứng, giòn. <b>Thép</b>: Fe chứa dưới 2% C, cứng, đàn hồi; <b>thép không gỉ (inox)</b> có thêm Cr, Ni. <b>Duralumin</b>: Al với Cu, Mg, Mn — nhẹ, bền, dùng chế tạo máy bay, vỏ tàu.",
  ], S(400, 130, *[box(12 + i * 31.3, 20, 29, 28, s, "s f1", rx=4, tc="t sm b") for i, s in enumerate(["K", "Na", "Ca", "Mg", "Al", "Zn", "Fe", "Pb", "H", "Cu", "Ag", "Au"])],
      L(14, 58, 166, 58, "s a"), L(170, 58, 320, 58, "s"), L(326, 58, 386, 58, "s g"),
      T(90, 78, "điện phân", "t sm a"), T(90, 94, "nóng chảy", "t sm a"), T(245, 78, "nhiệt luyện (C, CO, H₂),", "t sm"), T(245, 94, "thuỷ luyện", "t sm"),
      T(356, 78, "dạng", "t sm"), T(356, 94, "tự do", "t sm"), T(200, 120, "chọn phương pháp tách theo độ hoạt động của kim loại", "t sm it"),
      cap="Phương pháp tách kim loại theo vị trí trong dãy hoạt động"),
  [(r"Chọn phương pháp tách, tính lượng kim loại thu được", r"Dựa vào dãy hoạt động chọn phương pháp; tính khối lượng kim loại theo tỉ lệ khối lượng trong công thức hoặc PTHH, nhân hiệu suất nếu có.",
    [(r"Từ 1 tấn quặng hematite chứa 80% $\mathrm{Fe_2O_3}$, có thể luyện được tối đa bao nhiêu tấn Fe? Viết PTHH khi dùng CO.", [
      r"$\mathrm{Fe_2O_3 + 3CO \xrightarrow{t^\circ} 2Fe + 3CO_2}$ (nhiệt luyện).",
      r"Khối lượng $\mathrm{Fe_2O_3}$: $1\cdot 80\% = 0,8$ tấn. Cứ 160 tấn $\mathrm{Fe_2O_3}$ cho $2\cdot 56 = 112$ tấn Fe.",
      r"$m_{Fe} = 0,8\cdot \dfrac{112}{160} = 0,56$ tấn.",
      r"Vậy luyện được tối đa 0,56 tấn sắt."])]),
  ]),
 U(r"Sự khác nhau cơ bản giữa phi kim và kim loại", [
   r"<b>Tính chất vật lí</b>: kim loại có ánh kim, dẫn điện, dẫn nhiệt tốt, dẻo; phi kim thường <b>không dẫn điện</b> (trừ graphite), dẫn nhiệt kém, không có ánh kim, ở cả ba thể (rắn: C, S, P; lỏng: $\mathrm{Br_2}$; khí: $\mathrm{O_2}$, $\mathrm{N_2}$, $\mathrm{Cl_2}$).",
   r"<b>Khả năng tạo ion</b>: nguyên tử kim loại dễ <b>nhường electron</b> tạo ion dương ($\mathrm{Na \rightarrow Na^+ + e}$); nguyên tử phi kim dễ <b>nhận electron</b> tạo ion âm ($\mathrm{Cl + e \rightarrow Cl^-}$). Kim loại + phi kim → hợp chất ion: $\mathrm{2Na + Cl_2 \xrightarrow{t^\circ} 2NaCl}$.",
   r"<b>Oxide</b>: kim loại thường tạo <b>oxide base</b> ($\mathrm{Na_2O}$, CaO, CuO); phi kim tạo <b>oxide acid</b>: $\mathrm{S + O_2 \xrightarrow{t^\circ} SO_2}$; $\mathrm{C + O_2 \xrightarrow{t^\circ} CO_2}$; $\mathrm{4P + 5O_2 \xrightarrow{t^\circ} 2P_2O_5}$.",
   r"<b>Với hydrogen</b>: phi kim tạo hợp chất khí: $\mathrm{H_2 + Cl_2 \xrightarrow{ánh\ sáng} 2HCl}$; $\mathrm{2H_2 + O_2 \xrightarrow{t^\circ} 2H_2O}$. Kim loại thường không phản ứng với hydrogen.",
  ], S(400, 150, table(15, 12, [["Tiêu chí", "Kim loại", "Phi kim"], ["Dẫn điện", "tốt", "kém (trừ graphite)"], ["Tạo ion", "ion dương", "ion âm"], ["Oxide", "oxide base", "oxide acid"], ["Với H₂", "thường không", "hợp chất khí"]], [100, 120, 150], 25),
      cap="So sánh kim loại và phi kim"),
  [(r"Phân biệt kim loại và phi kim", r"Dựa vào tính dẫn điện, ánh kim; hoặc cho đốt trong oxygen rồi thử oxide với nước và quỳ tím (oxide acid → quỳ đỏ, oxide base tan → quỳ xanh).",
    [(r"Đốt sulfur và sodium trong oxygen rồi hoà sản phẩm vào nước, nhỏ quỳ tím. Dự đoán hiện tượng và viết PTHH.", [
      r"$\mathrm{S + O_2 \xrightarrow{t^\circ} SO_2}$; $\mathrm{SO_2 + H_2O \rightleftharpoons H_2SO_3}$ ⇒ dung dịch acid làm quỳ hoá đỏ.",
      r"$\mathrm{4Na + O_2 \xrightarrow{t^\circ} 2Na_2O}$; $\mathrm{Na_2O + H_2O \rightarrow 2NaOH}$ ⇒ dung dịch base làm quỳ hoá xanh.",
      r"Vậy oxide của phi kim S cho dung dịch acid (quỳ đỏ), oxide của kim loại Na cho dung dịch base (quỳ xanh)."])]),
  ]),
 ]),
CH(r"Chương VII. Giới thiệu về chất hữu cơ. Hydrocarbon và nguồn nhiên liệu", [
  r"Hợp chất hữu cơ là hợp chất của carbon (trừ CO, $\mathrm{CO_2}$, $\mathrm{H_2CO_3}$, muối carbonate, carbide…); trong phân tử C luôn có hoá trị IV.",
  r"Alkane $\mathrm{C_nH_{2n+2}}$ chỉ có liên kết đơn, cháy toả nhiều nhiệt; alkene $\mathrm{C_nH_{2n}}$ có một liên kết đôi, làm mất màu nước bromine và trùng hợp. Nhiên liệu: dầu mỏ, khí thiên nhiên, than.",
 ], [
 U(r"Giới thiệu về hợp chất hữu cơ", [
   r"<b>Hợp chất hữu cơ</b> là hợp chất của carbon (trừ CO, $\mathrm{CO_2}$, $\mathrm{H_2CO_3}$, muối carbonate, muối cyanide, carbide kim loại…). Ví dụ: $\mathrm{CH_4}$, $\mathrm{C_2H_5OH}$, $\mathrm{C_6H_{12}O_6}$. Hoá học hữu cơ là ngành nghiên cứu các hợp chất hữu cơ.",
   r"Đặc điểm: thành phần nhất thiết có C, thường có H, O, N…; liên kết chủ yếu là <b>liên kết cộng hoá trị</b>; thường dễ cháy, kém bền với nhiệt, nhiều chất không tan trong nước, phản ứng thường chậm.",
   r"<b>Phân loại</b>: <b>hydrocarbon</b> (chỉ gồm C và H: $\mathrm{CH_4}$, $\mathrm{C_2H_4}$) và <b>dẫn xuất hydrocarbon</b> (ngoài C, H còn có O, N, Cl…: $\mathrm{C_2H_5OH}$, $\mathrm{CH_3COOH}$, $\mathrm{CH_3Cl}$).",
   r"<b>Công thức cấu tạo</b> cho biết thành phần và trật tự liên kết giữa các nguyên tử: C hoá trị IV, H hoá trị I, O hoá trị II; các nguyên tử C liên kết với nhau tạo mạch thẳng, nhánh hoặc vòng. Cùng công thức phân tử có thể có nhiều chất khác nhau, ví dụ $\mathrm{C_2H_6O}$: ethylic alcohol $\mathrm{CH_3{-}CH_2{-}OH}$ và dimethyl ether $\mathrm{CH_3{-}O{-}CH_3}$.",
  ], S(400, 150, mol(15, 20, {"h0": (0, 1, "H"), "c1": (1, 1, "C"), "c2": (2, 1, "C"), "o": (3, 1, "O"), "h": (4, 1, "H"), "a1": (1, 0, "H"), "b1": (1, 2, "H"), "a2": (2, 0, "H"), "b2": (2, 2, "H")},
      [("h0", "c1", 1), ("c1", "c2", 1), ("c2", "o", 1), ("o", "h", 1), ("c1", "a1", 1), ("c1", "b1", 1), ("c2", "a2", 1), ("c2", "b2", 1)]),
      mol(215, 20, {"h0": (0, 1, "H"), "c1": (1, 1, "C"), "o": (2, 1, "O"), "c2": (3, 1, "C"), "h": (4, 1, "H"), "a1": (1, 0, "H"), "b1": (1, 2, "H"), "a2": (3, 0, "H"), "b2": (3, 2, "H")},
      [("h0", "c1", 1), ("c1", "o", 1), ("o", "c2", 1), ("c2", "h", 1), ("c1", "a1", 1), ("c1", "b1", 1), ("c2", "a2", 1), ("c2", "b2", 1)]),
      T(75, 115, "ethylic alcohol", "t sm"), T(275, 115, "dimethyl ether", "t sm"), T(200, 140, "cùng công thức phân tử C₂H₆O", "t sm a"),
      cap="Hai chất khác nhau có cùng công thức phân tử C2H6O"),
  [(r"Phân loại chất hữu cơ, vô cơ", r"Có C không? Thuộc nhóm ngoại lệ (CO, CO₂, carbonate…) không? Hợp chất hữu cơ chỉ có C, H → hydrocarbon; có thêm nguyên tố khác → dẫn xuất.",
    [(r"Phân loại các chất: $\mathrm{CH_4}$, $\mathrm{CaCO_3}$, $\mathrm{C_2H_5OH}$, $\mathrm{C_2H_4}$, CO, $\mathrm{CH_3Cl}$.", [
      r"$\mathrm{CaCO_3}$ và CO tuy chứa C nhưng là hợp chất vô cơ.",
      r"$\mathrm{CH_4}$, $\mathrm{C_2H_4}$ chỉ gồm C và H ⇒ hydrocarbon.",
      r"$\mathrm{C_2H_5OH}$ (có O), $\mathrm{CH_3Cl}$ (có Cl) ⇒ dẫn xuất hydrocarbon.",
      r"Vậy hydrocarbon: $\mathrm{CH_4}$, $\mathrm{C_2H_4}$; dẫn xuất: $\mathrm{C_2H_5OH}$, $\mathrm{CH_3Cl}$; vô cơ: $\mathrm{CaCO_3}$, CO."])]),
   (r"Tính phần trăm khối lượng nguyên tố", r"$\%C = \dfrac{12\cdot x}{M}\cdot 100\%$ với $x$ là số nguyên tử C trong phân tử.",
    [(r"Tính phần trăm khối lượng carbon trong methane $\mathrm{CH_4}$ và ethylene $\mathrm{C_2H_4}$.", [
      r"$M_{CH_4} = 16$: $\%C = \dfrac{12}{16}\cdot 100\% = 75\%$.",
      r"$M_{C_2H_4} = 28$: $\%C = \dfrac{24}{28}\cdot 100\% \approx 85,7\%$.",
      r"Vậy %C trong $\mathrm{CH_4}$ là 75%, trong $\mathrm{C_2H_4}$ khoảng 85,7%."])]),
  ]),
 U(r"Alkane", [
   r"<b>Alkane</b> là hydrocarbon mạch hở, <b>chỉ có liên kết đơn</b> trong phân tử; công thức chung $\mathrm{C_nH_{2n+2}}$ ($n \ge 1$). Dãy đầu: methane $\mathrm{CH_4}$, ethane $\mathrm{C_2H_6}$, propane $\mathrm{C_3H_8}$, butane $\mathrm{C_4H_{10}}$, pentane $\mathrm{C_5H_{12}}$, hexane $\mathrm{C_6H_{14}}$.",
   r"<b>Tên gọi</b> (mạch thẳng): phần nền chỉ số C (meth-1, eth-2, prop-3, but-4, pent-5, hex-6, hept-7, oct-8, non-9, dec-10) + đuôi <b>-ane</b>.",
   r"<b>Methane</b>: chất khí không màu, không mùi, nhẹ hơn không khí, ít tan trong nước; là thành phần chính của khí thiên nhiên, khí biogas, khí mỏ than. Hỗn hợp methane với oxygen (không khí) khi bắt lửa có thể gây nổ.",
   r"<b>Phản ứng cháy</b> toả nhiều nhiệt: $\mathrm{CH_4 + 2O_2 \xrightarrow{t^\circ} CO_2 + 2H_2O}$; $\mathrm{C_3H_8 + 5O_2 \xrightarrow{t^\circ} 3CO_2 + 4H_2O}$; $\mathrm{2C_4H_{10} + 13O_2 \xrightarrow{t^\circ} 8CO_2 + 10H_2O}$. Vì vậy alkane được dùng làm nhiên liệu (gas: propane, butane). Thiếu oxygen sinh ra CO rất độc.",
  ], S(400, 130, chain(1, 10, 15, 28), chain(3, 120, 15, 28), T(38, 110, "methane CH₄", "t sm"), T(190, 110, "propane C₃H₈", "t sm"),
      T(340, 50, "CₙH₂ₙ₊₂", "t b a"), T(340, 72, "chỉ liên kết đơn", "t sm"), cap="Công thức cấu tạo của methane và propane"),
  [(r"Viết công thức, gọi tên, cân bằng phản ứng cháy", r"Alkane $\mathrm{C_nH_{2n+2}}$: $\mathrm{C_nH_{2n+2} + \dfrac{3n+1}{2}O_2 \rightarrow nCO_2 + (n+1)H_2O}$; nhân 2 nếu hệ số lẻ.",
    [(r"Viết công thức phân tử và PTHH phản ứng cháy của pentane.", [
      r"Pentane có $n = 5$ ⇒ $\mathrm{C_5H_{12}}$.",
      r"Hệ số $\mathrm{O_2}$: $\dfrac{3\cdot 5 + 1}{2} = 8$.",
      r"Vậy $\mathrm{C_5H_{12} + 8O_2 \xrightarrow{t^\circ} 5CO_2 + 6H_2O}$."])]),
   (r"Tính theo phản ứng cháy", r"Tính số mol chất đã biết ($n = \dfrac{V}{24,79}$ hoặc $\dfrac{m}{M}$), dùng tỉ lệ mol trong PTHH.",
    [(r"Đốt cháy hoàn toàn 2,479 L methane (đkc). Tính khối lượng $\mathrm{CO_2}$ và nước tạo thành.", [
      r"$n_{CH_4} = \dfrac{2,479}{24,79} = 0,1$ mol; $\mathrm{CH_4 + 2O_2 \rightarrow CO_2 + 2H_2O}$.",
      r"$n_{CO_2} = 0,1$ mol ⇒ $m = 4,4$ g; $n_{H_2O} = 0,2$ mol ⇒ $m = 3,6$ g.",
      r"Vậy thu được 4,4 g $\mathrm{CO_2}$ và 3,6 g $\mathrm{H_2O}$."])]),
  ]),
 U(r"Alkene", [
   r"<b>Alkene</b> là hydrocarbon mạch hở có <b>một liên kết đôi C=C</b>; công thức chung $\mathrm{C_nH_{2n}}$ ($n \ge 2$). Tên: thay đuôi -ane bằng <b>-ene</b>: ethylene (ethene) $\mathrm{C_2H_4}$, propylene (propene) $\mathrm{C_3H_6}$, butene $\mathrm{C_4H_8}$.",
   r"<b>Ethylene</b> $\mathrm{CH_2{=}CH_2}$: chất khí không màu, không mùi, ít tan trong nước, hơi nhẹ hơn không khí. Trong liên kết đôi có một liên kết kém bền, dễ bị đứt trong phản ứng cộng.",
   r"<b>Phản ứng cháy</b>: $\mathrm{C_2H_4 + 3O_2 \xrightarrow{t^\circ} 2CO_2 + 2H_2O}$. <b>Phản ứng cộng</b> với bromine (làm <b>mất màu</b> nước bromine, dùng nhận biết alkene): $\mathrm{CH_2{=}CH_2 + Br_2 \rightarrow CH_2Br{-}CH_2Br}$. Cộng nước (xúc tác acid, $t^\circ$): $\mathrm{CH_2{=}CH_2 + H_2O \rightarrow CH_3CH_2OH}$.",
   r"<b>Phản ứng trùng hợp</b>: nhiều phân tử ethylene kết hợp thành polyethylene (PE): $\mathrm{nCH_2{=}CH_2 \xrightarrow{t^\circ,\ p,\ xt} (-CH_2{-}CH_2-)_n}$. Ứng dụng: sản xuất PE, ethylic alcohol; ethylene kích thích quả mau chín.",
  ], S(400, 130, mol(15, 20, {"c1": (1, 1, "C"), "c2": (2, 1, "C"), "h1": (0, 0, "H"), "h2": (0, 2, "H"), "h3": (3, 0, "H"), "h4": (3, 2, "H")},
      [("c1", "c2", 2), ("c1", "h1", 1), ("c1", "h2", 1), ("c2", "h3", 1), ("c2", "h4", 1)]), T(75, 115, "ethylene C₂H₄", "t sm"),
      R(170, 40, 50, 60, "s"), R(170, 70, 50, 30, "s f1"), T(195, 30, "nước Br₂", "t sm"), Ar(230, 70, 280, 70), T(255, 60, "+ C₂H₄", "t sm a"),
      R(290, 40, 50, 60, "s"), R(290, 70, 50, 30, "s"), T(315, 30, "mất màu", "t sm a"), T(255, 120, "dùng nhận biết alkene", "t sm"),
      cap="Ethylene có liên kết đôi, làm mất màu nước bromine"),
  [(r"Nhận biết alkane và alkene", r"Dẫn khí qua nước bromine: alkene làm mất màu, alkane không làm mất màu (ở điều kiện thường).",
    [(r"Trình bày cách phân biệt hai bình khí methane và ethylene. Nếu dẫn 2,479 L ethylene (đkc) qua nước bromine dư thì khối lượng bromine phản ứng là bao nhiêu?", [
      r"Dẫn từng khí qua nước bromine: khí làm nước bromine nhạt màu là ethylene; khí không làm đổi màu là methane.",
      r"$n_{C_2H_4} = 0,1$ mol; $\mathrm{C_2H_4 + Br_2 \rightarrow C_2H_4Br_2}$ ⇒ $n_{Br_2} = 0,1$ mol.",
      r"$m_{Br_2} = 0,1\cdot 160 = 16$ g.",
      r"Vậy dùng nước bromine để phân biệt; lượng bromine phản ứng là 16 g."])]),
  ]),
 U(r"Nguồn nhiên liệu", [
   r"<b>Nhiên liệu</b> là chất cháy được, khi cháy toả nhiệt và phát sáng. Phân loại theo thể: rắn (than, củi), lỏng (xăng, dầu), khí (khí thiên nhiên, khí mỏ dầu, gas, biogas).",
   r"<b>Dầu mỏ</b> là hỗn hợp phức tạp của nhiều hydrocarbon, lỏng sánh, màu nâu đen, không tan trong nước, nhẹ hơn nước. Bằng <b>chưng cất phân đoạn</b> thu được: khí đốt, xăng, dầu hoả, dầu diesel, dầu mazut (dầu nặng), nhựa đường. <b>Khí thiên nhiên</b> và khí mỏ dầu có thành phần chính là methane; <b>khí dầu mỏ hoá lỏng (LPG)</b> chứa chủ yếu propane, butane.",
   r"<b>Sử dụng nhiên liệu hiệu quả</b>: cung cấp đủ không khí (oxygen); tăng diện tích tiếp xúc giữa nhiên liệu và không khí (than tổ ong có lỗ, củi chẻ nhỏ); điều chỉnh lượng nhiên liệu phù hợp nhu cầu. Đốt thiếu oxygen sinh khí CO độc, lãng phí nhiên liệu.",
   r"Xu hướng: dùng nhiên liệu sạch, ít phát thải (khí thiên nhiên, xăng sinh học E5, E10 pha ethanol, hydrogen).",
  ], S(400, 200, R(150, 20, 70, 170, "s f2", 10), Ar(60, 175, 148, 175), T(60, 165, "dầu thô nóng", "t sm"),
      *[L(150, 20 + 28 * k, 220, 20 + 28 * k, "s thin") + Ar(220, 6 + 28 * k, 250, 6 + 28 * k, "s") + T(258, 10 + 28 * k, s, "t sm", "start") for k, s in enumerate(["khí đốt (C1 – C4)", "xăng", "dầu hoả", "dầu diesel", "dầu mazut", "nhựa đường"], 1)],
      T(185, 14, "nhiệt độ thấp", "t sm"), T(110, 120, "nhiệt độ", "t sm a"), T(110, 136, "tăng dần", "t sm a"), Ar(110, 60, 110, 100, "s a"),
      cap="Chưng cất phân đoạn dầu mỏ thu được nhiều sản phẩm"),
  [(r"Tính nhiệt lượng toả ra khi đốt nhiên liệu", r"Nhiệt lượng $Q = n\cdot Q_{1\,mol}$ hoặc $Q = m\cdot q$ ($q$: năng suất toả nhiệt).",
    [(r"Đốt cháy 1 mol methane toả ra khoảng 890 kJ. Tính nhiệt lượng toả ra khi đốt 12,395 L methane (đkc).", [
      r"$n_{CH_4} = \dfrac{12,395}{24,79} = 0,5$ mol.",
      r"$Q = 0,5\cdot 890 = 445$ kJ.",
      r"Vậy nhiệt lượng toả ra khoảng 445 kJ."])]),
   (r"Giải thích cách sử dụng nhiên liệu", r"Liên hệ với các điều kiện cháy hiệu quả: đủ oxygen, diện tích tiếp xúc lớn, điều chỉnh lượng nhiên liệu.",
    [(r"Vì sao viên than tổ ong được làm nhiều lỗ? Vì sao không nên đun than trong phòng kín?", [
      r"Các lỗ làm tăng diện tích tiếp xúc giữa than và không khí, than cháy mạnh, triệt để hơn.",
      r"Trong phòng kín thiếu oxygen, than cháy không hoàn toàn sinh khí CO rất độc, gây ngạt.",
      r"Vậy làm lỗ để than cháy tốt và không đun than trong phòng kín để tránh ngộ độc CO."])]),
  ]),
 ]),
CH(r"Chương VIII. Ethylic alcohol và acetic acid", [
  r"Ethylic alcohol $\mathrm{C_2H_5OH}$ có nhóm –OH; cháy, tác dụng với Na; điều chế bằng lên men tinh bột, đường hoặc cộng nước vào ethylene. Độ cồn = số mL ethanol trong 100 mL hỗn hợp.",
  r"Acetic acid $\mathrm{CH_3COOH}$ có nhóm –COOH, có tính acid; phản ứng với alcohol tạo ester. Giấm ăn là dung dịch acetic acid 2 – 5%.",
 ], [
 U(r"Ethylic alcohol", [
   r"<b>Ethylic alcohol (ethanol)</b> $\mathrm{C_2H_6O}$, công thức cấu tạo $\mathrm{CH_3{-}CH_2{-}OH}$, viết gọn $\mathrm{C_2H_5OH}$. Nhóm <b>–OH</b> gây nên tính chất đặc trưng.",
   r"<b>Tính chất vật lí</b>: chất lỏng, không màu, mùi đặc trưng, nhẹ hơn nước ($D \approx 0,8$ g/mL), sôi ở 78,3 °C, <b>tan vô hạn</b> trong nước, hoà tan được nhiều chất (iodine, benzene…). <b>Độ cồn</b>: số mL ethanol nguyên chất có trong 100 mL hỗn hợp ethanol với nước: $\text{Đ}_r = \dfrac{V_{ethanol}}{V_{hh}}\cdot 100$.",
   r"<b>Tính chất hoá học</b>: cháy với ngọn lửa xanh nhạt, toả nhiều nhiệt: $\mathrm{C_2H_5OH + 3O_2 \xrightarrow{t^\circ} 2CO_2 + 3H_2O}$; tác dụng với kim loại mạnh như Na: $\mathrm{2C_2H_5OH + 2Na \rightarrow 2C_2H_5ONa + H_2}$.",
   r"<b>Điều chế</b>: lên men tinh bột hoặc đường: $\mathrm{C_6H_{12}O_6 \xrightarrow{enzyme,\ 30 - 35^\circ C} 2C_2H_5OH + 2CO_2}$; trong công nghiệp cộng nước vào ethylene. <b>Ứng dụng</b>: nhiên liệu (xăng E5), dung môi, sát trùng (cồn 70°), nguyên liệu sản xuất acetic acid. Lạm dụng đồ uống có cồn gây hại cho gan, thần kinh; uống rượu bia không lái xe.",
  ], S(400, 130, mol(10, 20, {"h0": (0, 1, "H"), "c1": (1, 1, "C"), "c2": (2, 1, "C"), "o": (3, 1, "O"), "h": (4, 1, "H"), "a1": (1, 0, "H"), "b1": (1, 2, "H"), "a2": (2, 0, "H"), "b2": (2, 2, "H")},
      [("h0", "c1", 1), ("c1", "c2", 1), ("c2", "o", 1), ("o", "h", 1), ("c1", "a1", 1), ("c1", "b1", 1), ("c2", "a2", 1), ("c2", "b2", 1)]),
      R(92, 35, 50, 30, "s a", 8), T(117, 80, "nhóm –OH", "t sm a"), T(70, 120, "C₂H₅OH", "t b"),
      R(220, 25, 60, 90, "s"), R(220, 61, 60, 54, "s f2"), T(250, 92, "40 mL", "t sm"), T(250, 18, "100 mL rượu 40°", "t sm"),
      T(330, 60, "ethanol", "t sm"), T(330, 76, "nguyên chất", "t sm"), T(330, 92, "40 mL", "t sm a"), cap="Công thức cấu tạo ethanol và ý nghĩa độ cồn"),
  [(r"Tính theo độ cồn", r"$V_{ethanol} = \dfrac{\text{Đ}_r\cdot V_{hh}}{100}$; $m = D\cdot V$ ($D = 0,8$ g/mL).",
    [(r"Tính thể tích và khối lượng ethanol nguyên chất có trong 500 mL rượu 40°.", [
      r"$V_{ethanol} = \dfrac{40\cdot 500}{100} = 200$ mL.",
      r"$m = 0,8\cdot 200 = 160$ g.",
      r"Vậy có 200 mL (160 g) ethanol nguyên chất."])]),
   (r"Tính theo phản ứng lên men", r"Viết PTHH lên men; tính số mol glucose; nhân hiệu suất $H$ nếu có.",
    [(r"Lên men 90 g glucose với hiệu suất 100%. Tính khối lượng ethanol và thể tích $\mathrm{CO_2}$ (đkc) thu được.", [
      r"$n_{glucose} = \dfrac{90}{180} = 0,5$ mol; $\mathrm{C_6H_{12}O_6 \rightarrow 2C_2H_5OH + 2CO_2}$.",
      r"$n_{C_2H_5OH} = n_{CO_2} = 1$ mol ⇒ $m_{C_2H_5OH} = 46$ g; $V_{CO_2} = 24,79$ L.",
      r"Vậy thu được 46 g ethanol và 24,79 L khí $\mathrm{CO_2}$."])]),
  ]),
 U(r"Acetic acid", [
   r"<b>Acetic acid</b> $\mathrm{C_2H_4O_2}$, công thức cấu tạo $\mathrm{CH_3{-}COOH}$; nhóm <b>–COOH</b> (carboxyl) gây nên tính acid. Chất lỏng, không màu, vị chua, tan vô hạn trong nước. <b>Giấm ăn</b> là dung dịch acetic acid 2 – 5%.",
   r"<b>Tính acid</b> (acid yếu): làm quỳ tím hoá đỏ; tác dụng với kim loại trước H: $\mathrm{2CH_3COOH + Zn \rightarrow (CH_3COO)_2Zn + H_2}$; với base: $\mathrm{CH_3COOH + NaOH \rightarrow CH_3COONa + H_2O}$; với oxide base: $\mathrm{2CH_3COOH + CuO \rightarrow (CH_3COO)_2Cu + H_2O}$; với muối carbonate: $\mathrm{2CH_3COOH + CaCO_3 \rightarrow (CH_3COO)_2Ca + CO_2 + H_2O}$.",
   r"<b>Phản ứng ester hoá</b> với ethylic alcohol (xúc tác $\mathrm{H_2SO_4}$ đặc, đun nóng), là phản ứng thuận nghịch: $\mathrm{CH_3COOH + C_2H_5OH \rightleftharpoons CH_3COOC_2H_5 + H_2O}$; sản phẩm ethyl acetate có mùi thơm, dùng làm dung môi.",
   r"<b>Điều chế</b>: lên men giấm dung dịch ethanol loãng: $\mathrm{C_2H_5OH + O_2 \xrightarrow{men\ giấm} CH_3COOH + H_2O}$. <b>Ứng dụng</b>: giấm ăn, sản xuất tơ, chất dẻo, dược phẩm, thuốc diệt cỏ.",
  ], S(400, 130, mol(15, 20, {"h0": (0, 1, "H"), "c1": (1, 1, "C"), "a1": (1, 0, "H"), "b1": (1, 2, "H"), "c2": (2, 1, "C"), "o1": (2, 0, "O"), "o2": (3, 1, "O"), "h": (4, 1, "H")},
      [("h0", "c1", 1), ("c1", "a1", 1), ("c1", "b1", 1), ("c1", "c2", 1), ("c2", "o1", 2), ("c2", "o2", 1), ("o2", "h", 1)]),
      R(65, 6, 96, 64, "s a", 8), T(113, 88, "nhóm –COOH", "t sm a"), T(80, 120, "CH₃COOH", "t b"),
      box(220, 15, 165, 30, "quỳ tím → đỏ", "s f2"), box(220, 52, 165, 30, "+ KL, base, oxide, CaCO₃", "s f2"), box(220, 89, 165, 30, "+ C₂H₅OH ⇌ ester", "s f1"),
      cap="Công thức cấu tạo và tính chất của acetic acid"),
  [(r"Tính theo phản ứng trung hoà", r"Tính số mol acid từ $m_{ct} = \dfrac{C\%\cdot m_{dd}}{100}$, dùng tỉ lệ 1 : 1 với NaOH.",
    [(r"Tính khối lượng NaOH cần để trung hoà vừa đủ 100 g giấm ăn chứa 6% acetic acid.", [
      r"$m_{CH_3COOH} = \dfrac{6\cdot 100}{100} = 6$ g ⇒ $n = \dfrac{6}{60} = 0,1$ mol.",
      r"$\mathrm{CH_3COOH + NaOH \rightarrow CH_3COONa + H_2O}$ ⇒ $n_{NaOH} = 0,1$ mol.",
      r"$m_{NaOH} = 0,1\cdot 40 = 4$ g.",
      r"Vậy cần 4 g NaOH."])]),
   (r"Tính theo phản ứng ester hoá có hiệu suất", r"Tính lượng ester theo chất phản ứng hết (theo lí thuyết), rồi nhân $H$.",
    [(r"Đun 6 g acetic acid với ethanol dư (xúc tác $\mathrm{H_2SO_4}$ đặc). Hiệu suất 62,5%. Tính khối lượng ethyl acetate thu được.", [
      r"$n_{CH_3COOH} = 0,1$ mol ⇒ theo lí thuyết $n_{ester} = 0,1$ mol, $m = 0,1\cdot 88 = 8,8$ g.",
      r"Thực tế: $m = 8,8\cdot 62,5\% = 5,5$ g.",
      r"Vậy thu được 5,5 g ethyl acetate."])]),
  ]),
 ]),
CH(r"Chương IX. Lipid. Carbohydrate. Protein. Polymer", [
  r"Chất béo là triester của glycerol và acid béo, bị thuỷ phân trong môi trường acid hoặc kiềm (xà phòng hoá). Glucose $\mathrm{C_6H_{12}O_6}$, saccharose $\mathrm{C_{12}H_{22}O_{11}}$, tinh bột và cellulose $\mathrm{(C_6H_{10}O_5)_n}$ là carbohydrate.",
  r"Protein được tạo từ các amino acid, bị thuỷ phân và đông tụ. Polymer gồm nhiều mắt xích liên kết với nhau; chất dẻo, tơ, cao su là vật liệu polymer.",
 ], [
 U(r"Lipid và chất béo", [
   r"<b>Lipid</b> là những hợp chất hữu cơ có trong tế bào sống, <b>không tan trong nước</b>, tan trong dung môi hữu cơ không phân cực (xăng, benzene…). Lipid gồm chất béo, sáp, steroid, phospholipid…",
   r"<b>Chất béo</b> là <b>triester của glycerol $\mathrm{C_3H_5(OH)_3}$ với acid béo</b>, công thức chung $\mathrm{(RCOO)_3C_3H_5}$. Acid béo thường gặp: stearic $\mathrm{C_{17}H_{35}COOH}$, palmitic $\mathrm{C_{15}H_{31}COOH}$, oleic $\mathrm{C_{17}H_{33}COOH}$. Chất béo động vật (mỡ) thường ở thể rắn, chất béo thực vật (dầu) thường ở thể lỏng.",
   r"<b>Thuỷ phân trong môi trường acid</b> (thuận nghịch): $\mathrm{(RCOO)_3C_3H_5 + 3H_2O \overset{H^+,\ t^\circ}{\rightleftharpoons} 3RCOOH + C_3H_5(OH)_3}$. <b>Thuỷ phân trong môi trường kiềm (xà phòng hoá)</b>: $\mathrm{(RCOO)_3C_3H_5 + 3NaOH \xrightarrow{t^\circ} 3RCOONa + C_3H_5(OH)_3}$; muối RCOONa là thành phần chính của xà phòng.",
   r"<b>Vai trò</b>: chất béo là nguồn dự trữ và cung cấp năng lượng lớn cho cơ thể (khoảng 38 kJ/g, gấp đôi carbohydrate), hoà tan vitamin A, D, E, K; dùng sản xuất xà phòng, glycerol. Không nên dùng dầu mỡ chiên đi chiên lại nhiều lần.",
  ], S(400, 140, R(30, 20, 40, 100, "s f1", 6), T(50, 135, "glycerol", "t sm"),
      *[L(70, 35 + 35 * k, 92, 35 + 35 * k, "s") + T(110, 39 + 35 * k, "–OCO–", "t sm") +
        P([(130 + 14 * j, 35 + 35 * k + (6 if j % 2 else -6)) for j in range(16)], "s a", False) for k in range(3)],
      T(250, 135, "3 gốc acid béo (mạch carbon dài)", "t sm a"), cap="Phân tử chất béo: glycerol liên kết với ba gốc acid béo"),
  [(r"Tính theo phản ứng xà phòng hoá", r"Tỉ lệ mol: chất béo : NaOH : muối : glycerol = 1 : 3 : 3 : 1; dùng bảo toàn khối lượng $m_{béo} + m_{NaOH} = m_{muối} + m_{glycerol}$.",
    [(r"Xà phòng hoá hoàn toàn 8,9 kg tristearin $\mathrm{(C_{17}H_{35}COO)_3C_3H_5}$ bằng NaOH. Tính khối lượng glycerol và muối sodium stearate thu được.", [
      r"$M_{tristearin} = 890$ ⇒ $n = \dfrac{8,9}{890} = 0,01$ kmol.",
      r"$\mathrm{(C_{17}H_{35}COO)_3C_3H_5 + 3NaOH \rightarrow 3C_{17}H_{35}COONa + C_3H_5(OH)_3}$.",
      r"$m_{glycerol} = 0,01\cdot 92 = 0,92$ kg; $m_{muối} = 0,03\cdot 306 = 9,18$ kg (kiểm tra: $8,9 + 0,03\cdot 40 = 0,92 + 9,18$).",
      r"Vậy thu được 0,92 kg glycerol và 9,18 kg sodium stearate."])]),
  ]),
 U(r"Carbohydrate. Glucose và saccharose", [
   r"<b>Carbohydrate</b> là hợp chất hữu cơ tạp chức, thường có công thức chung $\mathrm{C_n(H_2O)_m}$. Gồm: glucose, fructose $\mathrm{C_6H_{12}O_6}$; saccharose $\mathrm{C_{12}H_{22}O_{11}}$; tinh bột, cellulose $\mathrm{(C_6H_{10}O_5)_n}$.",
   r"<b>Glucose</b>: chất rắn kết tinh, không màu, vị ngọt, dễ tan trong nước; có nhiều trong quả chín (nho), mật ong; trong máu người nồng độ khoảng 0,1%. <b>Phản ứng tráng bạc</b> (dung dịch $\mathrm{AgNO_3}$ trong $\mathrm{NH_3}$, viết gọn): $\mathrm{C_6H_{12}O_6 + Ag_2O \xrightarrow{NH_3,\ t^\circ} C_6H_{12}O_7 + 2Ag}$. <b>Lên men rượu</b>: $\mathrm{C_6H_{12}O_6 \xrightarrow{enzyme} 2C_2H_5OH + 2CO_2}$.",
   r"<b>Saccharose</b> (đường mía, đường kính): chất rắn kết tinh, vị ngọt, tan tốt trong nước; có trong mía, củ cải đường, thốt nốt. Không có phản ứng tráng bạc. <b>Thuỷ phân</b> (acid hoặc enzyme): $\mathrm{C_{12}H_{22}O_{11} + H_2O \xrightarrow{H^+,\ t^\circ} \underset{glucose}{C_6H_{12}O_6} + \underset{fructose}{C_6H_{12}O_6}}$.",
   r"<b>Vai trò</b>: glucose cung cấp năng lượng trực tiếp cho tế bào, làm thuốc tăng lực, tráng gương, tráng ruột phích; saccharose là thực phẩm, nguyên liệu pha chế thuốc, sản xuất bánh kẹo.",
  ], S(400, 130, box(10, 45, 110, 40, "saccharose|C₁₂H₂₂O₁₁", "s f1"), Ar(122, 65, 168, 65), T(145, 55, "+ H₂O", "t sm a"),
      box(170, 15, 100, 40, "glucose|C₆H₁₂O₆", "s f2"), box(170, 75, 100, 40, "fructose|C₆H₁₂O₆", "s f2"),
      Ar(272, 35, 300, 35), box(302, 15, 90, 40, "ethanol|+ CO₂", "s f1"), T(345, 75, "lên men", "t sm a"), T(345, 92, "(enzyme)", "t sm"),
      cap="Thuỷ phân saccharose và lên men glucose"),
  [(r"Tính theo phản ứng tráng bạc", r"Tỉ lệ $n_{Ag} = 2n_{glucose}$; với saccharose thì thuỷ phân trước rồi mới tráng bạc.",
    [(r"Cho 18 g glucose phản ứng hoàn toàn với dung dịch $\mathrm{AgNO_3}$ trong $\mathrm{NH_3}$ dư. Tính khối lượng bạc thu được.", [
      r"$n_{glucose} = \dfrac{18}{180} = 0,1$ mol.",
      r"$n_{Ag} = 2\cdot 0,1 = 0,2$ mol ⇒ $m_{Ag} = 0,2\cdot 108 = 21,6$ g.",
      r"Vậy thu được 21,6 g bạc."])]),
   (r"Nhận biết glucose, saccharose", r"Glucose có phản ứng tráng bạc; saccharose không, nhưng sau khi đun với acid (thuỷ phân) thì sản phẩm tráng bạc được.",
    [(r"Trình bày cách phân biệt dung dịch glucose và dung dịch saccharose.", [
      r"Lấy mẫu thử mỗi dung dịch, cho tác dụng với dung dịch $\mathrm{AgNO_3}$ trong $\mathrm{NH_3}$, đun nhẹ.",
      r"Mẫu tạo lớp bạc sáng bám trên thành ống nghiệm là glucose; mẫu không hiện tượng là saccharose.",
      r"Vậy dùng phản ứng tráng bạc để phân biệt hai dung dịch."])]),
  ]),
 U(r"Tinh bột và cellulose", [
   r"<b>Tinh bột</b> và <b>cellulose</b> đều có công thức chung $\mathrm{(C_6H_{10}O_5)_n}$, là polymer thiên nhiên được tạo bởi nhiều mắt xích glucose; số mắt xích của cellulose lớn hơn nhiều so với tinh bột.",
   r"<b>Tinh bột</b>: chất rắn màu trắng, không tan trong nước lạnh, tan trong nước nóng tạo hồ tinh bột; có nhiều trong hạt (gạo, ngô, lúa mì), củ (khoai, sắn), quả. Tinh bột tạo với <b>iodine</b> màu <b>xanh tím</b> (dùng nhận biết). <b>Cellulose</b>: chất rắn màu trắng, dạng sợi, không tan trong nước kể cả khi đun nóng; là thành phần chính của thành tế bào thực vật, gỗ, bông (bông gần như cellulose nguyên chất).",
   r"<b>Thuỷ phân</b> (acid, đun nóng hoặc enzyme): $\mathrm{(C_6H_{10}O_5)_n + nH_2O \xrightarrow{H^+,\ t^\circ} nC_6H_{12}O_6}$. Trong cơ thể người, tinh bột bị enzyme amylase thuỷ phân dần thành glucose; người không tiêu hoá được cellulose nhưng chất xơ giúp nhu động ruột.",
   r"<b>Sự tạo thành trong cây xanh</b> (quang hợp): $\mathrm{6nCO_2 + 5nH_2O \xrightarrow{ánh\ sáng,\ chlorophyll} (C_6H_{10}O_5)_n + 6nO_2}$. Ứng dụng: tinh bột làm lương thực, sản xuất glucose, ethanol; cellulose làm giấy, vải sợi, gỗ xây dựng.",
  ], S(400, 120, *[hexa(35 + 42 * k, 45) + (L(48 + 42 * k, 45, 64 + 42 * k, 45, "s") if k < 7 else "") for k in range(8)],
      T(200, 85, "mắt xích C₆H₁₀O₅ (gốc glucose) nối tiếp nhau", "t sm"), T(200, 108, "tinh bột + iodine → màu xanh tím", "t sm a"),
      cap="Tinh bột, cellulose là chuỗi dài các mắt xích glucose"),
  [(r"Tính theo phản ứng thuỷ phân có hiệu suất", r"Theo tỉ lệ khối lượng: 162 g (mỗi mắt xích) tạo 180 g glucose; nhân hiệu suất.",
    [(r"Thuỷ phân 1 tấn tinh bột với hiệu suất 80%. Tính khối lượng glucose thu được.", [
      r"$\mathrm{(C_6H_{10}O_5)_n + nH_2O \rightarrow nC_6H_{12}O_6}$: 162n tấn tinh bột cho 180n tấn glucose.",
      r"Theo lí thuyết: $m = 1\cdot \dfrac{180}{162} \approx 1,111$ tấn.",
      r"Thực tế: $1,111\cdot 80\% \approx 0,889$ tấn.",
      r"Vậy thu được khoảng 0,889 tấn glucose."])]),
  ]),
 U(r"Protein", [
   r"<b>Protein</b> là hợp chất hữu cơ có phân tử khối rất lớn, được tạo thành từ nhiều đơn phân là <b>amino acid</b>. Thành phần nguyên tố chính: C, H, O, <b>N</b>, có thể có S, P… Có khoảng 20 loại amino acid tạo nên protein; trình tự, số lượng, thành phần amino acid khác nhau tạo nên vô số protein.",
   r"Protein có trong cơ thể người và động vật (thịt, trứng, sữa, tóc, móng, sừng, lông), thực vật (hạt đậu, đỗ).",
   r"<b>Phản ứng thuỷ phân</b>: đun nóng protein trong acid, base hoặc nhờ enzyme ⇒ hỗn hợp các amino acid. <b>Sự đông tụ</b>: khi đun nóng hoặc thêm acid, base, rượu, muối kim loại nặng, nhiều protein bị đông tụ (lòng trắng trứng đông lại khi luộc, riêu cua nổi lên khi nấu). <b>Bị phân huỷ bởi nhiệt</b>: đốt protein (tóc, lông, len) tạo mùi khét.",
   r"<b>Vai trò</b>: cấu tạo tế bào, cơ thể; enzyme xúc tác, hormone điều hoà, kháng thể bảo vệ, vận chuyển ($\mathrm{O_2}$ nhờ hemoglobin); là chất dinh dưỡng thiết yếu trong thức ăn.",
  ], S(400, 130, *[C(25 + 30 * k, 40, 12, "s f1" if k % 2 else "s f2") + (L(37 + 30 * k, 40, 43 + 30 * k, 40, "s") if k < 11 else "") for k in range(12)],
      T(200, 70, "chuỗi các amino acid (protein)", "t sm"), Ar(200, 78, 200, 100), T(260, 92, "thuỷ phân", "t sm a"),
      *[C(70 + 52 * k, 115, 10, "s f1" if k % 2 else "s f2") for k in range(6)], cap="Protein thuỷ phân thành các amino acid"),
  [(r"Nhận biết protein", r"Dùng tính chất đặc trưng: đốt có mùi khét (tóc, len, tơ tằm); đun nóng bị đông tụ.",
    [(r"Làm thế nào phân biệt vải lụa tơ tằm với vải sợi bông?", [
      r"Tơ tằm có thành phần chính là protein; sợi bông có thành phần chính là cellulose.",
      r"Đốt một mẩu nhỏ mỗi loại: protein bị phân huỷ cho mùi khét như tóc cháy; cellulose cháy cho mùi giấy cháy, không khét.",
      r"Vậy mẫu khi đốt có mùi khét là lụa tơ tằm, mẫu còn lại là vải bông."])]),
  ]),
 U(r"Polymer", [
   r"<b>Polymer</b> là những chất có phân tử khối rất lớn, do nhiều đơn vị nhỏ gọi là <b>mắt xích</b> liên kết với nhau. Số mắt xích $n$ là <b>hệ số polymer hoá</b>. Ví dụ: polyethylene (PE) $\mathrm{(-CH_2{-}CH_2-)_n}$, mắt xích $\mathrm{-CH_2{-}CH_2-}$.",
   r"<b>Phân loại</b> theo nguồn gốc: polymer <b>thiên nhiên</b> (tinh bột, cellulose, protein, cao su thiên nhiên) và polymer <b>tổng hợp</b> (PE, PVC, PP, nylon). Polymer thường là chất rắn, không bay hơi, không tan trong nước.",
   r"<b>Điều chế</b> bằng phản ứng trùng hợp: $\mathrm{nCH_2{=}CH_2 \xrightarrow{t^\circ,\ p,\ xt} (-CH_2{-}CH_2-)_n}$; $\mathrm{nCH_2{=}CHCl \xrightarrow{t^\circ,\ p,\ xt} (-CH_2{-}CHCl-)_n}$ (PVC).",
   r"<b>Ứng dụng</b>: <b>chất dẻo</b> (PE làm túi, màng bọc; PVC làm ống nước, vỏ dây điện); <b>tơ</b> (tơ tằm, tơ nylon); <b>cao su</b> (lốp xe, găng tay). Rác thải nhựa khó phân huỷ gây ô nhiễm: cần giảm dùng đồ nhựa một lần, tái chế, phân loại rác.",
  ], S(400, 130, mol(10, 20, {"c1": (1, 1, "C"), "c2": (2, 1, "C"), "h1": (0, 0, "H"), "h2": (0, 2, "H"), "h3": (3, 0, "H"), "h4": (3, 2, "H")},
      [("c1", "c2", 2), ("c1", "h1", 1), ("c1", "h2", 1), ("c2", "h3", 1), ("c2", "h4", 1)]), T(55, 115, "n CH₂=CH₂", "t sm b"),
      Ar(115, 50, 165, 50), T(140, 40, "trùng hợp", "t sm a"),
      *[R(175 + 36 * k, 38, 28, 24, "s f1", 4) + T(189 + 36 * k, 54, "C₂H₄", "t sm") + (L(203 + 36 * k, 50, 211 + 36 * k, 50, "s") if k < 5 else "") for k in range(6)],
      T(282, 90, "polyethylene (–CH₂–CH₂–)ₙ", "t sm b"), T(282, 108, "mỗi ô là một mắt xích", "t sm"),
      cap="Trùng hợp ethylene tạo polyethylene"),
  [(r"Tính hệ số polymer hoá", r"$n = \dfrac{M_{polymer}}{M_{mắt\ xích}}$; PE: $M = 28$; PVC: $M = 62,5$.",
    [(r"Một mẫu PE có phân tử khối trung bình 28 000 amu, một mẫu PVC có phân tử khối 125 000 amu. Tính hệ số polymer hoá mỗi loại.", [
      r"PE: $n = \dfrac{28\,000}{28} = 1000$.",
      r"PVC: mắt xích $\mathrm{-CH_2{-}CHCl-}$ có $M = 24 + 3 + 35,5 = 62,5$ ⇒ $n = \dfrac{125\,000}{62,5} = 2000$.",
      r"Vậy hệ số polymer hoá của PE là 1000, của PVC là 2000."])]),
  ]),
 ]),
CH(r"Chương X. Khai thác tài nguyên từ vỏ Trái Đất", [
  r"Vỏ Trái Đất giàu oxygen, silicon, aluminium, iron; chứa khoáng sản, đá, nhiên liệu hoá thạch – cần khai thác hợp lí, tiết kiệm, bảo vệ môi trường.",
  r"Đá vôi ($\mathrm{CaCO_3}$) dùng sản xuất vôi, xi măng; công nghiệp silicate sản xuất gốm sứ, thuỷ tinh, xi măng. Chu trình carbon; tăng $\mathrm{CO_2}$ gây ấm lên toàn cầu.",
 ], [
 U(r"Hoá học vỏ Trái Đất. Khai thác đá vôi và công nghiệp silicate", [
   r"<b>Vỏ Trái Đất</b> là lớp ngoài cùng, cấu tạo bởi các loại đá, khoáng vật. Các nguyên tố phổ biến nhất theo khối lượng: oxygen (~46%), silicon (~28%), aluminium (~8%), iron (~5%), tiếp theo là calcium, sodium, potassium, magnesium. Tài nguyên: khoáng sản kim loại, phi kim (đá vôi, cát, đất sét), nhiên liệu hoá thạch.",
   r"Khai thác tài nguyên cần <b>hợp lí, tiết kiệm</b>: tài nguyên khoáng sản không tái tạo; khai thác bừa bãi gây sạt lở, ô nhiễm nước, không khí, đất. Cần tái chế kim loại, dùng vật liệu thay thế, hoàn nguyên môi trường sau khai thác.",
   r"<b>Đá vôi</b> (thành phần chính $\mathrm{CaCO_3}$): nung tạo vôi sống $\mathrm{CaCO_3 \xrightarrow{t^\circ} CaO + CO_2}$; tôi vôi $\mathrm{CaO + H_2O \rightarrow Ca(OH)_2}$; vữa vôi đông cứng do $\mathrm{Ca(OH)_2 + CO_2 \rightarrow CaCO_3 + H_2O}$. Đá vôi còn làm vật liệu xây dựng, sản xuất xi măng, thuỷ tinh.",
   r"<b>Công nghiệp silicate</b> sản xuất: <b>gốm sứ</b> (từ đất sét, cao lanh, nung ở nhiệt độ cao); <b>xi măng</b> (đá vôi, đất sét nung ở khoảng 1400 – 1500 °C tạo clinker, nghiền với thạch cao); <b>thuỷ tinh</b> (cát $\mathrm{SiO_2}$, soda $\mathrm{Na_2CO_3}$, đá vôi nấu chảy): $\mathrm{Na_2CO_3 + SiO_2 \xrightarrow{t^\circ} Na_2SiO_3 + CO_2}$; $\mathrm{CaCO_3 + SiO_2 \xrightarrow{t^\circ} CaSiO_3 + CO_2}$.",
  ], S(400, 170, bars(40, 140, 340, 110, [46, 28, 8, 5, 13], ["O", "Si", "Al", "Fe", "khác"]),
      T(210, 165, "% khối lượng nguyên tố trong vỏ Trái Đất (gần đúng)", "t sm"), cap="Các nguyên tố phổ biến nhất trong vỏ Trái Đất"),
  [(r"Tính theo phản ứng nung đá vôi", r"Tính khối lượng $\mathrm{CaCO_3}$ nguyên chất; 100 tấn $\mathrm{CaCO_3}$ → 56 tấn CaO + 44 tấn $\mathrm{CO_2}$; nhân hiệu suất nếu có.",
    [(r"Nung 1 tấn đá vôi chứa 90% $\mathrm{CaCO_3}$ (hiệu suất 100%). Tính khối lượng vôi sống thu được.", [
      r"$m_{CaCO_3} = 1\cdot 90\% = 0,9$ tấn.",
      r"$\mathrm{CaCO_3 \xrightarrow{t^\circ} CaO + CO_2}$: 100 tấn $\mathrm{CaCO_3}$ cho 56 tấn CaO.",
      r"$m_{CaO} = 0,9\cdot \dfrac{56}{100} = 0,504$ tấn.",
      r"Vậy thu được 0,504 tấn vôi sống."])]),
   (r"Giải thích ứng dụng của đá vôi, silicate", r"Viết PTHH của quá trình liên quan (nung, tôi vôi, vữa đông cứng, nấu thuỷ tinh).",
    [(r"Vì sao tường mới quét vôi một thời gian thì cứng lại và trắng sáng?", [
      r"Nước vôi chứa $\mathrm{Ca(OH)_2}$ tác dụng với $\mathrm{CO_2}$ trong không khí.",
      r"$\mathrm{Ca(OH)_2 + CO_2 \rightarrow CaCO_3 + H_2O}$, tạo lớp $\mathrm{CaCO_3}$ rắn, màu trắng.",
      r"Vậy tường cứng và trắng là do tạo thành calcium carbonate."])]),
  ]),
 U(r"Khai thác nhiên liệu hoá thạch. Nguồn carbon. Chu trình carbon và sự ấm lên toàn cầu", [
   r"<b>Nhiên liệu hoá thạch</b> (than, dầu mỏ, khí thiên nhiên) được khai thác từ mỏ trên đất liền hoặc ngoài khơi (Việt Nam có mỏ than Quảng Ninh, các mỏ dầu khí ở thềm lục địa phía Nam). Khai thác có thể gây sụt lún, ô nhiễm, sự cố tràn dầu.",
   r"<b>Nguồn carbon</b>: carbon có trong khí quyển ($\mathrm{CO_2}$), đại dương (ion carbonate), sinh vật (chất hữu cơ), đá vôi, nhiên liệu hoá thạch. <b>Chu trình carbon</b>: thực vật hấp thụ $\mathrm{CO_2}$ qua quang hợp tạo chất hữu cơ → truyền qua chuỗi thức ăn → hô hấp, phân giải xác sinh vật, đốt nhiên liệu trả $\mathrm{CO_2}$ về khí quyển.",
   r"<b>Hiệu ứng nhà kính</b>: các khí $\mathrm{CO_2}$, $\mathrm{CH_4}$, hơi nước… giữ lại nhiệt bức xạ từ mặt đất. Đốt nhiên liệu hoá thạch, phá rừng làm lượng $\mathrm{CO_2}$ tăng nhanh ⇒ <b>ấm lên toàn cầu</b>: băng tan, nước biển dâng, thời tiết cực đoan, ảnh hưởng nông nghiệp, sức khoẻ.",
   r"<b>Giảm thiểu</b>: tiết kiệm năng lượng, dùng năng lượng tái tạo, trồng và bảo vệ rừng, dùng phương tiện công cộng, xe điện, giảm rác thải.",
  ], S(400, 180, box(140, 8, 120, 32, "CO₂ khí quyển", "s f1", tc="t sm b"),
      box(10, 75, 100, 32, "thực vật", "s f2"), box(150, 140, 100, 32, "động vật", "s f2"), box(290, 75, 100, 32, "than, dầu, khí", "s f2"),
      Ar(140, 30, 70, 73), T(70, 50, "quang hợp", "t sm a"), Ar(110, 107, 148, 145), T(108, 140, "thức ăn", "t sm", "end"),
      Ar(200, 138, 200, 42), T(236, 100, "hô hấp", "t sm a"), Ar(330, 73, 260, 30), T(340, 50, "đốt cháy", "t sm a"),
      cap="Sơ đồ chu trình carbon trong tự nhiên"),
  [(r"Tính lượng CO₂ thải ra khi đốt nhiên liệu", r"$\mathrm{C + O_2 \rightarrow CO_2}$: 12 g C tạo 44 g $\mathrm{CO_2}$; tính khối lượng C có trong nhiên liệu.",
    [(r"Đốt cháy hoàn toàn 1 kg than chứa 90% carbon. Tính khối lượng $\mathrm{CO_2}$ thải ra.", [
      r"$m_C = 1\cdot 90\% = 0,9$ kg.",
      r"$m_{CO_2} = 0,9\cdot \dfrac{44}{12} = 3,3$ kg.",
      r"Vậy đốt 1 kg than thải ra khoảng 3,3 kg $\mathrm{CO_2}$."])]),
   (r"Đề xuất biện pháp giảm phát thải", r"Nhắm vào nguồn thải $\mathrm{CO_2}$ (đốt nhiên liệu) và tăng nơi hấp thụ $\mathrm{CO_2}$ (cây xanh, đại dương).",
    [(r"Nêu ba việc học sinh có thể làm để góp phần giảm sự ấm lên toàn cầu.", [
      r"Tiết kiệm điện (tắt đèn, quạt khi ra khỏi phòng) để giảm nhiên liệu đốt ở nhà máy nhiệt điện.",
      r"Đi bộ, đi xe đạp hoặc xe buýt thay cho xe máy; tham gia trồng và chăm sóc cây xanh.",
      r"Vậy tiết kiệm năng lượng, đi lại xanh và trồng cây là những việc thiết thực."])]),
  ]),
 ]),
CH(r"Chương XI. Di truyền học Mendel. Cơ sở phân tử của hiện tượng di truyền", [
  r"Mendel dùng phương pháp phân tích các thế hệ lai: lai một cặp tính trạng (F₂ tỉ lệ 3 trội : 1 lặn – quy luật phân li), lai hai cặp tính trạng (F₂ 9 : 3 : 3 : 1 – quy luật phân li độc lập).",
  r"DNA gồm hai mạch xoắn kép, đơn phân A, T, G, C, liên kết theo nguyên tắc bổ sung A – T, G – C; gene → mRNA → protein → tính trạng; đột biến gene là biến đổi trong cấu trúc gene.",
 ], [
 U(r"Khái quát về di truyền học", [
   r"<b>Di truyền</b> là hiện tượng truyền đạt các tính trạng của bố mẹ, tổ tiên cho các thế hệ con cháu. <b>Biến dị</b> là hiện tượng con sinh ra khác bố mẹ và khác nhau ở nhiều chi tiết. <b>Di truyền học</b> nghiên cứu cơ sở vật chất, cơ chế, quy luật của di truyền và biến dị.",
   r"Thuật ngữ: <b>tính trạng</b> (đặc điểm hình thái, sinh lí: màu hạt, chiều cao); <b>cặp tính trạng tương phản</b> (hạt vàng – hạt xanh); <b>nhân tố di truyền (gene)</b> quy định tính trạng; <b>giống thuần chủng</b> có đặc tính di truyền đồng nhất, đời sau giống đời trước.",
   r"<b>Allele</b> là các trạng thái khác nhau của cùng một gene (A và a). <b>Kiểu gene</b> là tổ hợp các gene trong tế bào (AA, Aa, aa); <b>kiểu hình</b> là tổ hợp các tính trạng biểu hiện ra bên ngoài. <b>Đồng hợp</b>: hai allele giống nhau (AA, aa); <b>dị hợp</b>: hai allele khác nhau (Aa).",
   r"Kí hiệu trong sơ đồ lai: P (thế hệ bố mẹ), F₁, F₂ (thế hệ con), G (giao tử), × (phép lai), ♂ (đực), ♀ (cái).",
  ], S(400, 160, table(15, 10, [["Thuật ngữ", "Ví dụ (đậu Hà Lan)"], ["Cặp tính trạng tương phản", "hạt vàng – hạt xanh"], ["Allele", "A (vàng), a (xanh)"], ["Kiểu gene đồng hợp", "AA, aa"], ["Kiểu gene dị hợp", "Aa"], ["Kiểu hình", "hạt vàng, hạt xanh"]], [180, 190], 24),
      cap="Một số thuật ngữ di truyền học"),
  [(r"Xác định kiểu gene đồng hợp, dị hợp và giao tử", r"Kiểu gene có hai allele giống nhau là đồng hợp, khác nhau là dị hợp. Mỗi giao tử chỉ mang một allele của mỗi gene.",
    [(r"Cho các kiểu gene: AA, Aa, aa, BB, Bb. Kiểu gene nào đồng hợp, dị hợp? Cá thể Aa cho những loại giao tử nào?", [
      r"Đồng hợp: AA, aa, BB (hai allele giống nhau).",
      r"Dị hợp: Aa, Bb (hai allele khác nhau).",
      r"Cá thể Aa cho hai loại giao tử A và a với tỉ lệ bằng nhau.",
      r"Vậy AA, aa, BB đồng hợp; Aa, Bb dị hợp; Aa cho giao tử 1A : 1a."])]),
  ]),
 U(r"Các quy luật di truyền của Mendel", [
   r"<b>Phương pháp phân tích các thế hệ lai</b>: lai các cặp bố mẹ thuần chủng khác nhau về một hoặc vài cặp tính trạng tương phản, theo dõi sự di truyền riêng rẽ từng cặp qua các thế hệ, dùng thống kê để phân tích. Đối tượng: đậu Hà Lan (tự thụ phấn nghiêm ngặt, nhiều tính trạng tương phản rõ).",
   r"<b>Lai một cặp tính trạng</b>: P thuần chủng hạt vàng (AA) × hạt xanh (aa) → F₁ 100% hạt vàng (Aa). F₁ tự thụ: F₂ có kiểu gene 1AA : 2Aa : 1aa, kiểu hình <b>3 vàng : 1 xanh</b>. <b>Quy luật phân li</b>: mỗi tính trạng do một cặp nhân tố di truyền quy định; khi giảm phân, các nhân tố di truyền trong cặp phân li đồng đều về các giao tử.",
   r"<b>Lai phân tích</b>: lai cá thể mang tính trạng trội cần xác định kiểu gene với cá thể mang tính trạng lặn. Con đồng loạt trội ⇒ đem lai đồng hợp (AA); con phân li 1 trội : 1 lặn ⇒ dị hợp (Aa).",
   r"<b>Lai hai cặp tính trạng</b>: P vàng, trơn (AABB) × xanh, nhăn (aabb) → F₁ AaBb (vàng, trơn) → F₂ <b>9 vàng, trơn : 3 vàng, nhăn : 3 xanh, trơn : 1 xanh, nhăn</b>. <b>Quy luật phân li độc lập</b>: các cặp nhân tố di truyền phân li độc lập trong quá trình phát sinh giao tử; giải thích sự xuất hiện <b>biến dị tổ hợp</b>.",
  ], S(400, 170, T(70, 30, "F₁: Aa × Aa", "t b"), table(150, 20, [["", "A", "a"], ["A", "AA", "Aa"], ["a", "Aa", "aa"]], [50, 70, 70], 34),
      T(70, 70, "giao tử:", "t sm"), T(70, 86, "1A : 1a", "t sm"), T(255, 145, "F₂: 1AA : 2Aa : 1aa", "t sm b"), T(255, 162, "kiểu hình 3 vàng : 1 xanh", "t sm a"),
      cap="Khung Punnett phép lai Aa × Aa"),
  [(r"Viết sơ đồ lai một cặp tính trạng", r"Quy ước gene → xác định kiểu gene P → viết giao tử → tổ hợp (khung Punnett) → tỉ lệ kiểu gene, kiểu hình.",
    [(r"Ở đậu Hà Lan, hạt vàng (A) trội hoàn toàn so với hạt xanh (a). Cho cây hạt vàng dị hợp lai với cây hạt xanh. Xác định tỉ lệ kiểu hình ở đời con.", [
      r"P: Aa (vàng) × aa (xanh).",
      r"G: Aa cho A, a; aa cho a.",
      r"F: 1Aa : 1aa ⇒ 1 hạt vàng : 1 hạt xanh (đây là phép lai phân tích).",
      r"Vậy đời con có tỉ lệ 1 hạt vàng : 1 hạt xanh."])]),
   (r"Bài toán lai hai cặp tính trạng", r"Xét riêng từng cặp tính trạng rồi nhân tỉ lệ (phân li độc lập): $(3:1)\times(3:1) = 9:3:3:1$.",
    [(r"Ở đậu Hà Lan, A – vàng, a – xanh, B – trơn, b – nhăn (phân li độc lập). Cho P: AaBb × AaBb. Tính tỉ lệ cây hạt xanh, trơn ở đời con.", [
      r"Aa × Aa ⇒ $\dfrac{3}{4}$ vàng : $\dfrac{1}{4}$ xanh; Bb × Bb ⇒ $\dfrac{3}{4}$ trơn : $\dfrac{1}{4}$ nhăn.",
      r"Tỉ lệ xanh, trơn $= \dfrac{1}{4}\cdot\dfrac{3}{4} = \dfrac{3}{16}$.",
      r"Vậy cây hạt xanh, trơn chiếm $\dfrac{3}{16}$."])]),
  ]),
 U(r"Nucleic acid và gene", [
   r"<b>Nucleic acid</b> gồm DNA và RNA, là đại phân tử cấu tạo theo nguyên tắc đa phân, đơn phân là <b>nucleotide</b>. Mỗi nucleotide gồm: đường 5 carbon, nhóm phosphate và một base nitrogen.",
   r"<b>DNA</b> (deoxyribonucleic acid): gồm <b>hai mạch polynucleotide xoắn kép</b> song song, ngược chiều; 4 loại nucleotide A, T, G, C. Các nucleotide giữa hai mạch liên kết theo <b>nguyên tắc bổ sung</b>: A với T (2 liên kết hydrogen), G với C (3 liên kết hydrogen). Mỗi chu kì xoắn có 10 cặp nucleotide, dài 3,4 nm (34 Å); mỗi cặp nucleotide dài 0,34 nm (3,4 Å).",
   r"Hệ quả: A = T, G = C; tổng số nucleotide $N = 2A + 2G$; chiều dài $L = \dfrac{N}{2}\cdot 3,4$ Å; số liên kết hydrogen $H = 2A + 3G$. DNA mang, bảo quản và truyền đạt thông tin di truyền; trình tự nucleotide đặc thù cho mỗi người (ứng dụng xét nghiệm DNA).",
   r"<b>RNA</b>: một mạch, đơn phân A, <b>U</b>, G, C; gồm mRNA (truyền thông tin), tRNA (vận chuyển amino acid), rRNA (cấu tạo ribosome). <b>Gene</b> là một đoạn DNA mang thông tin mã hoá cho một sản phẩm nhất định (RNA hoặc chuỗi polypeptide).",
  ], S(400, 170, L(120, 15, 120, 155, "s"), L(280, 15, 280, 155, "s"),
      *[box(122, 16 + 23 * k, 66, 20, a, "s f1", 4) + box(212, 16 + 23 * k, 66, 20, b, "s f2", 4) + L(188, 26 + 23 * k, 212, 26 + 23 * k, "s d")
        for k, (a, b) in enumerate([("A", "T"), ("G", "C"), ("T", "A"), ("C", "G"), ("A", "T"), ("G", "C")])],
      T(70, 70, "mạch 1", "t sm"), T(330, 70, "mạch 2", "t sm"), T(60, 120, "A – T: 2 LK H", "t sm a"), T(340, 120, "G – C: 3 LK H", "t sm a"),
      cap="Nguyên tắc bổ sung giữa hai mạch DNA"),
  [(r"Tính các thông số của gene", r"$A = T$, $G = C$, $N = 2A + 2G$; $L = \dfrac{N}{2}\cdot 3,4$ Å; $H = 2A + 3G$; số chu kì xoắn $= \dfrac{N}{20}$.",
    [(r"Một gene có 3000 nucleotide, trong đó A = 600. Tính số nucleotide mỗi loại, chiều dài và số liên kết hydrogen của gene.", [
      r"T = A = 600; G = C = $\dfrac{3000 - 2\cdot 600}{2} = 900$.",
      r"$L = \dfrac{3000}{2}\cdot 3,4 = 5100$ Å.",
      r"$H = 2\cdot 600 + 3\cdot 900 = 3900$.",
      r"Vậy A = T = 600, G = C = 900; gene dài 5100 Å và có 3900 liên kết hydrogen."])]),
   (r"Viết trình tự mạch bổ sung", r"Thay mỗi nucleotide theo nguyên tắc bổ sung A ↔ T, G ↔ C.",
    [(r"Một mạch DNA có trình tự: –A–T–G–C–T–A–G–. Viết trình tự mạch bổ sung.", [
      r"Ghép đôi lần lượt: A–T, T–A, G–C, C–G, T–A, A–T, G–C.",
      r"Vậy mạch bổ sung là –T–A–C–G–A–T–C–."])]),
  ]),
 U(r"Tái bản DNA, phiên mã và dịch mã", [
   r"<b>Tái bản DNA</b> (nhân đôi) diễn ra trong nhân tế bào trước khi phân bào: hai mạch tách nhau, mỗi mạch làm khuôn tổng hợp mạch mới theo <b>nguyên tắc bổ sung</b> và <b>nguyên tắc bán bảo toàn</b> (mỗi DNA con có một mạch cũ, một mạch mới). Kết quả: từ 1 DNA tạo 2 DNA con giống hệt nhau; nhân đôi $k$ lần tạo $2^k$ DNA.",
   r"<b>Phiên mã</b>: thông tin trên một mạch của gene (mạch khuôn) được sao thành phân tử mRNA theo nguyên tắc bổ sung: A (gene) – U (RNA), T – A, G – C, C – G.",
   r"<b>Mã di truyền</b> là mã bộ ba: cứ 3 nucleotide liên tiếp trên mRNA (codon) mã hoá một amino acid; có 64 bộ ba, trong đó AUG là bộ ba mở đầu (mã hoá Met), UAA, UAG, UGA là bộ ba kết thúc.",
   r"<b>Dịch mã</b> diễn ra ở ribosome trong tế bào chất: tRNA mang amino acid, có bộ ba đối mã (anticodon) khớp bổ sung với codon trên mRNA; các amino acid nối với nhau tạo chuỗi polypeptide. Mối quan hệ: <b>gene (DNA) → mRNA → protein → tính trạng</b>.",
  ], S(400, 130, box(10, 45, 80, 40, "DNA (gene)", "s f1"), box(150, 45, 80, 40, "mRNA", "s f2"), box(290, 45, 100, 40, "protein|→ tính trạng", "s f1"),
      Ar(92, 65, 148, 65), Ar(232, 65, 288, 65), T(120, 38, "phiên mã", "t sm a"), T(260, 38, "dịch mã", "t sm a"),
      arc(50, 40, 18, 20, 160, "s a"), T(50, 14, "tái bản", "t sm a"), T(120, 110, "nhân tế bào", "t sm"), T(290, 110, "ribosome (tế bào chất)", "t sm"),
      cap="Từ gene đến tính trạng"),
  [(r"Xác định trình tự mRNA và amino acid", r"Phiên mã theo bổ sung (A → U, T → A, G → C, C → G); chia mRNA thành từng bộ ba; tra bảng mã di truyền.",
    [(r"Mạch khuôn của một đoạn gene có trình tự: TAC – GCA – AAT. Viết trình tự mRNA và chuỗi amino acid (AUG: Met, CGU: Arg, UUA: Leu).", [
      r"Phiên mã: T → A, A → U, C → G; G → C: mRNA là AUG – CGU – UUA.",
      r"Dịch mã: AUG → Met, CGU → Arg, UUA → Leu.",
      r"Vậy mRNA: AUG – CGU – UUA, chuỗi amino acid: Met – Arg – Leu."])]),
   (r"Bài toán tái bản DNA", r"Số DNA con sau $k$ lần nhân đôi: $2^k$; số nucleotide môi trường cung cấp: $N(2^k - 1)$.",
    [(r"Một gene có 3000 nucleotide nhân đôi 3 lần. Tính số gene con và số nucleotide môi trường cung cấp.", [
      r"Số gene con: $2^3 = 8$.",
      r"Nucleotide cung cấp: $3000\cdot(2^3 - 1) = 21\,000$.",
      r"Vậy tạo 8 gene con, môi trường cung cấp 21 000 nucleotide."])]),
  ]),
 U(r"Đột biến gene", [
   r"<b>Đột biến gene</b> là những biến đổi trong cấu trúc của gene, thường liên quan đến <b>một hoặc một số cặp nucleotide</b>. Các dạng: <b>mất</b>, <b>thêm</b>, <b>thay thế</b> một cặp nucleotide.",
   r"<b>Nguyên nhân</b>: tác nhân vật lí (tia UV, tia X, phóng xạ), hoá học (một số hoá chất, thuốc trừ sâu), sinh học (một số virus) hoặc sai sót ngẫu nhiên khi DNA tái bản.",
   r"<b>Hậu quả</b>: đột biến làm biến đổi mRNA và protein tương ứng, có thể dẫn đến biến đổi tính trạng. Phần lớn đột biến gene <b>có hại</b> (bệnh hồng cầu hình liềm, bạch tạng), một số trung tính hoặc <b>có lợi</b>. Mất hoặc thêm một cặp nucleotide thường gây hậu quả lớn vì làm dịch khung đọc mã.",
   r"<b>Vai trò</b>: tạo allele mới, là <b>nguồn nguyên liệu</b> cho tiến hoá và chọn giống (gây đột biến tạo giống lúa, vi sinh vật mới). Cần hạn chế tiếp xúc với tác nhân gây đột biến, bảo vệ môi trường.",
  ], S(400, 160, *[T(80, 28 + 34 * r, nm, "t sm", "end") + "".join(box(92 + 30 * k, 12 + 34 * r, 26, 24, s, "s f2" if (r, k) in hl else "s f1", 4, "t sm b") for k, s in enumerate(seq))
        for r, (nm, seq) in enumerate([("bình thường", "ATGCATG"), ("mất 1 cặp", "ATCATG"), ("thêm 1 cặp", "ATGGCATG"), ("thay thế", "ATGTATG")])
        for hl in [{(2, 3), (3, 3)}]],
      T(360, 62, "mất G", "t sm a"), T(360, 96, "thêm G", "t sm a"), T(360, 130, "C → T", "t sm a"),
      cap="Các dạng đột biến điểm (biểu diễn trên một mạch)"),
  [(r"Xác định dạng đột biến gene", r"So sánh số nucleotide, chiều dài, số liên kết hydrogen trước và sau đột biến: mất 1 cặp A–T giảm 2 liên kết H; thay A–T bằng G–C tăng 1 liên kết H, chiều dài không đổi.",
    [(r"Một gene sau đột biến có chiều dài không đổi nhưng tăng thêm 1 liên kết hydrogen. Xác định dạng đột biến.", [
      r"Chiều dài không đổi ⇒ số nucleotide không đổi ⇒ không phải mất hoặc thêm cặp nucleotide, mà là thay thế.",
      r"Cặp A–T có 2 liên kết H, cặp G–C có 3 liên kết H; tăng 1 liên kết H ⇒ thay 1 cặp A–T bằng 1 cặp G–C.",
      r"Vậy đây là đột biến thay thế một cặp A–T bằng một cặp G–C."])]),
  ]),
 ]),
CH(r"Chương XII. Di truyền nhiễm sắc thể", [
  r"Mỗi loài có bộ nhiễm sắc thể đặc trưng (người 2n = 46). Nguyên phân tạo 2 tế bào con 2n; giảm phân tạo 4 tế bào con n.",
  r"Ở người, nữ XX, nam XY, tỉ lệ nam : nữ ≈ 1 : 1. Các gene trên cùng một NST di truyền cùng nhau (di truyền liên kết). Đột biến NST gồm đột biến cấu trúc và đột biến số lượng.",
 ], [
 U(r"Nhiễm sắc thể và bộ nhiễm sắc thể", [
   r"<b>Nhiễm sắc thể (NST)</b> là cấu trúc mang gene nằm trong nhân tế bào, gồm DNA và protein histone. NST quan sát rõ nhất ở <b>kì giữa</b> của phân bào, khi co xoắn cực đại: mỗi NST kép gồm <b>hai chromatid</b> (nhiễm sắc tử chị em) dính nhau ở <b>tâm động</b>.",
   r"Trong tế bào sinh dưỡng, NST tồn tại thành từng <b>cặp tương đồng</b> (giống nhau về hình thái, kích thước, một có nguồn gốc từ bố, một từ mẹ) — <b>bộ NST lưỡng bội 2n</b>. Giao tử chỉ chứa một NST của mỗi cặp — <b>bộ đơn bội n</b>.",
   r"Mỗi loài có bộ NST <b>đặc trưng</b> về số lượng, hình dạng, cấu trúc: người 2n = 46, tinh tinh 2n = 48, ruồi giấm 2n = 8, đậu Hà Lan 2n = 14, ngô 2n = 20, lúa 2n = 24. Số lượng NST không phản ánh mức độ tiến hoá.",
   r"Có hai loại NST: <b>NST thường</b> và <b>NST giới tính</b>. Chức năng của NST: mang, bảo quản và truyền đạt thông tin di truyền qua các thế hệ tế bào và cơ thể.",
  ], S(400, 150, R(60, 20, 20, 110, "s f1", 10), R(84, 20, 20, 110, "s f1", 10), C(82, 72, 7, "s f2"),
      L(38, 20, 60, 38, "s thin"), T(38, 14, "chromatid", "t sm"), L(90, 72, 140, 72, "s thin"), T(145, 76, "tâm động", "t sm", "start"),
      T(82, 145, "NST kép ở kì giữa", "t sm"),
      table(230, 20, [["Loài", "2n"], ["Người", "46"], ["Ruồi giấm", "8"], ["Đậu Hà Lan", "14"], ["Lúa", "24"]], [90, 60], 23),
      cap="Cấu trúc NST kép và số NST của một số loài"),
  [(r"Tính số NST, số chromatid", r"Tế bào sinh dưỡng có 2n NST; giao tử có n NST; NST ở trạng thái kép thì số chromatid = 2 × số NST.",
    [(r"Ruồi giấm có 2n = 8. Tính số NST trong giao tử, và số chromatid của một tế bào sinh dưỡng ở kì giữa nguyên phân.", [
      r"Giao tử: n = 8 : 2 = 4 NST.",
      r"Kì giữa nguyên phân: 8 NST kép ⇒ số chromatid $= 8\cdot 2 = 16$.",
      r"Vậy giao tử có 4 NST; tế bào ở kì giữa có 16 chromatid."])]),
  ]),
 U(r"Nguyên phân và giảm phân", [
   r"<b>Nguyên phân</b> xảy ra ở tế bào sinh dưỡng và tế bào sinh dục sơ khai. Trước khi phân chia, NST nhân đôi thành NST kép. Gồm các kì: <b>kì đầu</b> (NST co xoắn, thoi phân bào hình thành), <b>kì giữa</b> (NST kép xếp thành <b>một hàng</b> trên mặt phẳng xích đạo), <b>kì sau</b> (hai chromatid tách nhau về hai cực), <b>kì cuối</b> (tạo hai nhân, phân chia tế bào chất).",
   r"Kết quả nguyên phân: 1 tế bào mẹ (2n) → <b>2 tế bào con giống hệt nhau, đều 2n</b>. Ý nghĩa: giúp cơ thể lớn lên, thay thế tế bào già, tái sinh; là cơ sở của sinh sản vô tính, nuôi cấy mô. Tế bào nguyên phân $k$ lần tạo $2^k$ tế bào.",
   r"<b>Giảm phân</b> xảy ra ở tế bào sinh dục chín, gồm <b>hai lần phân bào liên tiếp</b> nhưng NST chỉ nhân đôi một lần. Giảm phân I: các cặp NST tương đồng tiếp hợp, xếp thành <b>hai hàng</b> ở kì giữa, rồi phân li về hai cực ⇒ 2 tế bào n (kép). Giảm phân II diễn ra như nguyên phân ⇒ <b>4 tế bào con, mỗi tế bào n</b>.",
   r"Ở động vật: 1 tế bào sinh tinh → 4 tinh trùng; 1 tế bào sinh trứng → 1 trứng + 3 thể cực. <b>Thụ tinh</b> (n + n = 2n) kết hợp với giảm phân và nguyên phân giúp <b>duy trì ổn định bộ NST</b> của loài qua các thế hệ và tạo biến dị tổ hợp.",
  ], S(400, 170, T(80, 16, "Nguyên phân", "t b"), C(80, 50, 20, "s f1"), T(80, 55, "2n", "t sm"), Ar(68, 70, 50, 100), Ar(92, 70, 110, 100),
      C(45, 120, 18, "s f1"), T(45, 125, "2n", "t sm"), C(115, 120, 18, "s f1"), T(115, 125, "2n", "t sm"), T(80, 160, "2 tế bào 2n", "t sm a"),
      T(285, 16, "Giảm phân", "t b"), C(285, 45, 18, "s f2"), T(285, 50, "2n", "t sm"), Ar(272, 60, 250, 76), Ar(298, 60, 320, 76),
      C(240, 92, 17, "s f2"), T(240, 96, "n kép", "t sm"), C(330, 92, 17, "s f2"), T(330, 96, "n kép", "t sm"),
      *[Ar(cx + dx / 3, 109, cx + dx, 124) for cx in (240, 330) for dx in (-15, 15)],
      *[C(x, 136, 11, "s f2") + T(x, 140, "n", "t sm") for x in (220, 260, 310, 350)], T(285, 165, "4 tế bào n", "t sm a"),
      cap="Kết quả của nguyên phân và giảm phân"),
  [(r"Tính số tế bào con và số NST", r"Nguyên phân $k$ lần: $a$ tế bào → $a\cdot 2^k$ tế bào 2n. Giảm phân: 1 tế bào → 4 tế bào n.",
    [(r"Có 5 tế bào người (2n = 46) cùng nguyên phân 3 lần. Tính số tế bào con và tổng số NST trong các tế bào con.", [
      r"Số tế bào con: $5\cdot 2^3 = 40$.",
      r"Mỗi tế bào con có 46 NST ⇒ tổng số NST: $40\cdot 46 = 1840$.",
      r"Vậy tạo 40 tế bào con với tổng cộng 1840 NST."]),
     (r"Có 10 tế bào sinh tinh và 10 tế bào sinh trứng giảm phân bình thường. Tính số tinh trùng và số trứng tạo thành.", [
      r"Mỗi tế bào sinh tinh tạo 4 tinh trùng ⇒ $10\cdot 4 = 40$ tinh trùng.",
      r"Mỗi tế bào sinh trứng tạo 1 trứng (và 3 thể cực) ⇒ 10 trứng.",
      r"Vậy có 40 tinh trùng và 10 trứng."])]),
  ]),
 U(r"Nhiễm sắc thể giới tính và di truyền liên kết", [
   r"<b>NST giới tính</b> mang gene quy định giới tính (và một số tính trạng thường). Ở người, thú, ruồi giấm: <b>con cái XX</b>, <b>con đực XY</b>; ở chim, bướm, một số cá: con đực XX (ZZ), con cái XY (ZW).",
   r"<b>Cơ chế xác định giới tính ở người</b>: mẹ (XX) cho một loại trứng X; bố (XY) cho hai loại tinh trùng X và Y với tỉ lệ bằng nhau. Trứng X + tinh trùng X → XX (con gái); trứng X + tinh trùng Y → XY (con trai). Vì vậy tỉ lệ nam : nữ xấp xỉ 1 : 1; sinh con trai hay gái do tinh trùng của bố quyết định. Hormone, nhiệt độ… có thể ảnh hưởng đến sự phân hoá giới tính ở một số loài.",
   r"<b>Di truyền liên kết</b> (Morgan, ruồi giấm): các gene nằm trên <b>cùng một NST</b> cùng phân li về giao tử và di truyền cùng nhau. Ví dụ: P thân xám, cánh dài (BV/BV) × thân đen, cánh cụt (bv/bv) → F₁ 100% xám, dài (BV/bv). Lai phân tích ruồi đực F₁ → <b>1 xám, dài : 1 đen, cụt</b> (không phải 1 : 1 : 1 : 1).",
   r"Ý nghĩa: di truyền liên kết <b>hạn chế biến dị tổ hợp</b>, đảm bảo sự di truyền bền vững từng nhóm tính trạng; trong chọn giống giúp chọn được những nhóm tính trạng tốt đi kèm nhau.",
  ], S(400, 150, T(200, 18, "P:   mẹ XX   ×   bố XY", "t b"), T(200, 48, "G:   X          X ; Y", "t sm"),
      table(110, 62, [["", "X", "Y"], ["X", "XX (gái)", "XY (trai)"]], [50, 85, 85], 28), T(200, 140, "tỉ lệ con trai : con gái ≈ 1 : 1", "t sm a"),
      cap="Cơ chế xác định giới tính ở người"),
  [(r"Giải thích tỉ lệ giới tính", r"Viết sơ đồ: P → G → F; giới tạo hai loại giao tử với tỉ lệ ngang nhau quyết định tỉ lệ 1 : 1.",
    [(r"Quan niệm “người mẹ quyết định sinh con trai hay con gái” có đúng không? Giải thích.", [
      r"Mẹ (XX) chỉ cho một loại trứng mang X.",
      r"Bố (XY) cho hai loại tinh trùng X và Y; tinh trùng Y thụ tinh tạo con trai (XY), tinh trùng X tạo con gái (XX).",
      r"Vậy quan niệm đó không đúng: giới tính của con phụ thuộc vào loại tinh trùng của bố kết hợp với trứng."])]),
   (r"Bài toán di truyền liên kết", r"Gene cùng NST di truyền cùng nhau: cá thể BV/bv (liên kết hoàn toàn) cho 2 loại giao tử BV và bv.",
    [(r"Ở ruồi giấm, B – thân xám, b – thân đen, V – cánh dài, v – cánh cụt, hai gene cùng nằm trên một NST, liên kết hoàn toàn. Cho ruồi đực BV/bv lai với ruồi cái bv/bv. Xác định tỉ lệ kiểu hình đời con.", [
      r"Đực BV/bv cho 2 loại giao tử: BV và bv; cái bv/bv cho 1 loại giao tử bv.",
      r"Đời con: 1 BV/bv (xám, dài) : 1 bv/bv (đen, cụt).",
      r"Vậy đời con có tỉ lệ 1 thân xám, cánh dài : 1 thân đen, cánh cụt."])]),
  ]),
 U(r"Đột biến nhiễm sắc thể", [
   r"<b>Đột biến NST</b> là những biến đổi về cấu trúc hoặc số lượng NST. Nguyên nhân: tác nhân vật lí, hoá học, rối loạn quá trình phân bào.",
   r"<b>Đột biến cấu trúc NST</b>: <b>mất đoạn</b> (thường gây chết hoặc giảm sức sống, ví dụ mất đoạn NST số 5 ở người gây hội chứng tiếng mèo kêu), <b>lặp đoạn</b>, <b>đảo đoạn</b>, <b>chuyển đoạn</b>. Đột biến cấu trúc làm thay đổi số lượng, trình tự gene trên NST.",
   r"<b>Đột biến số lượng NST</b>: <b>thể lệch bội</b> — thay đổi số lượng ở một hay một số cặp NST: thể ba (2n + 1), thể một (2n − 1). Ở người: hội chứng Down (3 NST số 21), hội chứng Turner (XO – nữ chỉ có một NST X), hội chứng Klinefelter (XXY). <b>Thể đa bội</b> — bộ NST là bội số của n lớn hơn 2n (3n, 4n…).",
   r"Thể đa bội ở thực vật thường có tế bào to, cơ quan sinh dưỡng lớn, sinh trưởng mạnh, chống chịu tốt (dưa hấu, nho không hạt tam bội); được ứng dụng trong chọn giống cây trồng.",
  ], S(400, 160, *[T(80, 30 + 34 * r, nm, "t sm", "end") + "".join(box(92 + 28 * k, 14 + 34 * r, 24, 24, s, "s f2" if s in mk else "s f1", 4, "t sm b") for k, s in enumerate(seq))
        for r, (nm, seq, mk) in enumerate([("bình thường", "ABCDEFG", ""), ("mất đoạn", "ABEFG", ""), ("lặp đoạn", "ABCDCDEFG", "CD"), ("đảo đoạn", "ABEDCFG", "EDC")])],
      T(270, 64, "mất C, D", "t sm a"), cap="Một số dạng đột biến cấu trúc NST"),
  [(r"Tính số NST trong thể đột biến số lượng", r"Thể ba: 2n + 1; thể một: 2n − 1; tam bội: 3n; tứ bội: 4n.",
    [(r"Lúa có 2n = 24. Tính số NST trong tế bào sinh dưỡng của thể ba, thể một, thể tam bội và thể tứ bội.", [
      r"n = 12. Thể ba: 24 + 1 = 25; thể một: 24 − 1 = 23.",
      r"Tam bội: 3 · 12 = 36; tứ bội: 4 · 12 = 48.",
      r"Vậy lần lượt có 25, 23, 36 và 48 NST."])]),
  ]),
 ]),
CH(r"Chương XIII. Di truyền học với con người và đời sống", [
  r"Nhiều bệnh, tật di truyền do đột biến gene hoặc đột biến NST (bạch tạng, máu khó đông, Down, Turner); tư vấn di truyền và không kết hôn gần giúp giảm nguy cơ.",
  r"Công nghệ di truyền (kĩ thuật chuyển gene) tạo sinh vật biến đổi gene ứng dụng trong y học, nông nghiệp, môi trường, pháp y; cần quan tâm đến an toàn sinh học và đạo đức.",
 ], [
 U(r"Di truyền học với con người", [
   r"<b>Bệnh di truyền</b> do đột biến gene: bạch tạng (gene lặn trên NST thường – da, tóc trắng), máu khó đông (gene lặn trên NST X, thường gặp ở nam), thiếu máu hồng cầu hình liềm, phenylketon niệu. Do đột biến NST: Down (3 NST 21), Turner (XO), Klinefelter (XXY). <b>Tật di truyền</b>: hở khe môi – hàm, bàn tay, bàn chân mất ngón hoặc dính ngón…",
   r"<b>Phả hệ</b> là sơ đồ theo dõi sự di truyền một tính trạng qua nhiều thế hệ trong gia đình (□ nam, ○ nữ, tô đậm là người mang tính trạng nghiên cứu); giúp xác định tính trạng trội hay lặn, do gene trên NST thường hay NST giới tính.",
   r"<b>Hạn chế bệnh, tật di truyền</b>: bảo vệ môi trường, hạn chế tác nhân gây đột biến; <b>tư vấn di truyền</b>, sàng lọc trước sinh; Luật Hôn nhân và gia đình cấm kết hôn giữa những người có họ trong phạm vi ba đời vì làm tăng khả năng gene lặn có hại biểu hiện (đồng hợp lặn). Nên sinh con ở độ tuổi phù hợp (tuổi mẹ cao làm tăng nguy cơ sinh con mắc Down).",
  ], S(400, 170, R(110, 15, 22, 22, "s"), C(260, 26, 11, "s"), L(132, 26, 249, 26, "s"), L(195, 26, 195, 60, "s"), L(100, 60, 300, 60, "s"),
      L(100, 60, 100, 80, "s"), L(195, 60, 195, 80, "s"), L(300, 60, 300, 80, "s"),
      R(89, 80, 22, 22, "s"), C(195, 91, 11, "s"), R(289, 80, 22, 22, "s f1"),
      T(30, 30, "I", "t b"), T(30, 95, "II", "t b"), T(121, 52, "Aa", "t sm"), T(260, 52, "Aa", "t sm"), T(300, 122, "aa (bạch tạng)", "t sm a"),
      T(100, 122, "bình thường", "t sm"), T(200, 150, "□ nam  ○ nữ  ■ mắc bệnh", "t sm"), cap="Phả hệ: bố mẹ bình thường sinh con bị bạch tạng"),
  [(r"Phân tích phả hệ, tính xác suất", r"Bố mẹ bình thường sinh con bệnh ⇒ bệnh do gene lặn, bố mẹ dị hợp Aa; Aa × Aa cho con bệnh (aa) với xác suất $\dfrac14$.",
    [(r"Một cặp vợ chồng đều bình thường sinh đứa con đầu bị bạch tạng (gene lặn a trên NST thường). Tính xác suất đứa con thứ hai bị bạch tạng.", [
      r"Con bị bạch tạng có kiểu gene aa, nhận một a từ bố và một a từ mẹ; bố mẹ bình thường ⇒ đều là Aa.",
      r"Aa × Aa ⇒ 1AA : 2Aa : 1aa; xác suất con aa là $\dfrac{1}{4}$ (mỗi lần sinh độc lập).",
      r"Vậy xác suất đứa con thứ hai bị bạch tạng là $\dfrac{1}{4} = 25\%$."]),
     (r"Mẹ mang gene gây bệnh máu khó đông ($\mathrm{X^AX^a}$), bố bình thường ($\mathrm{X^AY}$). Tính xác suất sinh con trai bị bệnh trong số các con trai.", [
      r"Con trai nhận Y từ bố và một X từ mẹ: $\mathrm{X^A}$ hoặc $\mathrm{X^a}$ với xác suất như nhau.",
      r"Con trai $\mathrm{X^aY}$ bị bệnh chiếm $\dfrac{1}{2}$ số con trai.",
      r"Vậy trong số con trai, xác suất bị máu khó đông là 50%."])]),
  ]),
 U(r"Ứng dụng công nghệ di truyền vào đời sống", [
   r"<b>Công nghệ di truyền</b> là ngành kĩ thuật về quy trình ứng dụng kĩ thuật di truyền (thao tác trên vật liệu di truyền) để tạo ra sản phẩm phục vụ con người. <b>Kĩ thuật chuyển gene</b>: tách gene cần chuyển → gắn vào thể truyền (plasmid, virus) tạo DNA tái tổ hợp → đưa vào tế bào nhận → chọn lọc tế bào mang gene và cho biểu hiện.",
   r"<b>Sinh vật biến đổi gene (GMO)</b> là sinh vật được làm biến đổi hệ gene cho phù hợp với lợi ích con người. Ứng dụng: <b>y học</b> — vi khuẩn E. coli mang gene người sản xuất insulin chữa tiểu đường, sản xuất vaccine, liệu pháp gene; <b>nông nghiệp</b> — cây trồng kháng sâu, kháng thuốc diệt cỏ, lúa “gạo vàng” giàu β-carotene; <b>môi trường</b> — vi sinh vật phân huỷ dầu, chất thải.",
   r"<b>Pháp y</b>: phân tích DNA (giám định ADN) để xác định danh tính, quan hệ huyết thống. <b>An toàn sinh học và đạo đức</b>: cần đánh giá nguy cơ của GMO với sức khoẻ, môi trường (phát tán gene, ảnh hưởng đa dạng sinh học); ghi nhãn sản phẩm; không lạm dụng công nghệ trên người trái đạo đức, pháp luật.",
  ], S(400, 130, box(5, 40, 80, 46, "tách gene|insulin người", "s f1"), Ar(87, 63, 103, 63),
      C(140, 63, 26, "s f2"), R(156, 56, 16, 14, "s f1"), T(140, 104, "plasmid tái tổ hợp", "t sm"), Ar(170, 63, 196, 63),
      box(198, 40, 85, 46, "chuyển vào|vi khuẩn", "s f1"), Ar(285, 63, 301, 63), box(303, 40, 92, 46, "nuôi, thu|insulin", "s f2"),
      cap="Các bước chuyển gene sản xuất insulin nhờ vi khuẩn"),
  [(r"Nêu các bước và lợi ích của kĩ thuật chuyển gene", r"Nhớ 3 khâu: tạo DNA tái tổ hợp → chuyển vào tế bào nhận → chọn lọc, nhân dòng; lợi ích theo từng lĩnh vực.",
    [(r"Vì sao dùng vi khuẩn E. coli để sản xuất insulin cho người?", [
      r"E. coli dễ nuôi cấy, sinh sản rất nhanh (khoảng 20 – 30 phút một thế hệ) nên nhân nhanh gene đã chuyển.",
      r"Gene insulin người gắn vào plasmid được vi khuẩn biểu hiện, tổng hợp insulin với số lượng lớn, giá thành thấp.",
      r"Vậy dùng E. coli giúp sản xuất nhanh, rẻ và nhiều insulin chữa bệnh tiểu đường."])]),
  ]),
 ]),
CH(r"Chương XIV. Tiến hoá", [
  r"Tiến hoá là sự thay đổi đặc tính di truyền của quần thể qua các thế hệ; chọn lọc nhân tạo tạo giống vật nuôi, cây trồng; chọn lọc tự nhiên hình thành đặc điểm thích nghi.",
  r"Sự sống phát sinh qua tiến hoá hoá học, tiền sinh học, sinh học; sinh giới phát triển qua các đại địa chất, loài người xuất hiện ở đại Tân sinh.",
 ], [
 U(r"Khái niệm tiến hoá. Các hình thức chọn lọc và cơ chế tiến hoá", [
   r"<b>Tiến hoá</b> là sự thay đổi các đặc tính di truyền của quần thể sinh vật qua các thế hệ, dẫn đến hình thành các loài mới; sinh giới ngày càng đa dạng, tổ chức ngày càng cao, thích nghi ngày càng hợp lí.",
   r"<b>Chọn lọc nhân tạo</b> (Darwin): con người giữ lại những biến dị có lợi cho mình, đào thải biến dị không mong muốn ⇒ tạo ra nhiều giống vật nuôi, cây trồng từ một dạng hoang dại (các giống cải từ cải dại, các giống chó). <b>Chọn lọc tự nhiên</b>: trong tự nhiên, những cá thể mang biến dị có lợi trong cuộc đấu tranh sinh tồn sống sót và sinh sản nhiều hơn ⇒ tích luỹ biến dị có lợi, hình thành loài mới thích nghi với môi trường.",
   r"<b>Quan điểm hiện đại</b>: tiến hoá diễn ra ở cấp độ quần thể; các nhân tố tiến hoá: <b>đột biến</b> (nguồn nguyên liệu sơ cấp), <b>giao phối</b> (tạo biến dị tổ hợp), <b>chọn lọc tự nhiên</b> (quy định chiều hướng), <b>di – nhập gene</b>, <b>các yếu tố ngẫu nhiên</b>.",
   r"Ví dụ: ở vùng công nghiệp có thân cây bị ám khói đen, bướm sâu đo màu đen ít bị chim phát hiện nên sống sót nhiều hơn ⇒ tỉ lệ bướm đen tăng dần qua các thế hệ. Vi khuẩn kháng thuốc kháng sinh hình thành tương tự: dùng kháng sinh tràn lan làm chọn lọc các dòng kháng thuốc.",
  ], S(420, 110, flow(10, 30, ["biến dị|di truyền", "chọn lọc|tự nhiên", "cá thể thích|nghi sống sót", "loài mới|thích nghi"], 86, 50, 22),
      T(210, 100, "các đặc điểm có lợi được tích luỹ qua nhiều thế hệ", "t sm a"), cap="Chọn lọc tự nhiên tích luỹ biến dị có lợi"),
  [(r"Giải thích sự hình thành đặc điểm thích nghi", r"Nêu: quần thể có sẵn biến dị (do đột biến, giao phối) → điều kiện môi trường chọn lọc → cá thể mang đặc điểm có lợi sống sót, sinh sản nhiều → tỉ lệ tăng dần.",
    [(r"Giải thích vì sao ngày càng có nhiều chủng vi khuẩn kháng thuốc kháng sinh.", [
      r"Trong quần thể vi khuẩn có sẵn một số cá thể mang đột biến kháng thuốc.",
      r"Khi dùng kháng sinh (nhất là dùng sai liều, tràn lan), các vi khuẩn không kháng thuốc bị tiêu diệt, vi khuẩn kháng thuốc sống sót.",
      r"Các vi khuẩn kháng thuốc sinh sản rất nhanh, tỉ lệ kháng thuốc trong quần thể tăng dần.",
      r"Vậy đó là kết quả của chọn lọc tự nhiên trên nguồn biến dị có sẵn; cần dùng kháng sinh đúng chỉ định."])]),
   (r"Phân biệt chọn lọc nhân tạo và chọn lọc tự nhiên", r"So sánh theo: tác nhân chọn lọc, đối tượng hưởng lợi, kết quả.",
    [(r"Nêu điểm khác nhau cơ bản giữa chọn lọc nhân tạo và chọn lọc tự nhiên.", [
      r"Chọn lọc nhân tạo do con người tiến hành, giữ lại biến dị có lợi cho con người ⇒ tạo giống vật nuôi, cây trồng.",
      r"Chọn lọc tự nhiên do điều kiện môi trường tác động, giữ lại biến dị có lợi cho chính sinh vật ⇒ hình thành loài thích nghi.",
      r"Vậy hai hình thức khác nhau ở tác nhân chọn lọc, đối tượng hưởng lợi và kết quả."])]),
  ]),
 U(r"Sự phát sinh và phát triển sự sống trên Trái Đất", [
   r"Sự sống phát sinh qua ba giai đoạn: <b>tiến hoá hoá học</b> (từ chất vô cơ hình thành các chất hữu cơ đơn giản rồi phức tạp như protein, nucleic acid nhờ năng lượng tự nhiên), <b>tiến hoá tiền sinh học</b> (hình thành tế bào nguyên thuỷ có màng, có khả năng trao đổi chất, sinh sản), <b>tiến hoá sinh học</b> (từ tế bào nguyên thuỷ tiến hoá thành sinh giới ngày nay).",
   r"Lịch sử phát triển sinh giới chia thành các <b>đại địa chất</b>: Thái cổ, Nguyên sinh (sự sống từ dạng đơn bào nhân sơ đến nhân thực, đa bào), <b>Cổ sinh</b> (sinh vật lên cạn, cá, lưỡng cư, bò sát phát triển; thực vật có mạch), <b>Trung sinh</b> (bò sát khổng lồ – khủng long ngự trị, cây hạt trần; xuất hiện chim, thú), <b>Tân sinh</b> (thú, chim, cây hạt kín phát triển; <b>loài người xuất hiện</b>).",
   r"<b>Sự hình thành loài người</b>: loài người có chung nguồn gốc với vượn người; qua các dạng người tối cổ (Homo habilis, Homo erectus) đến người hiện đại <b>Homo sapiens</b>. Bằng chứng: hoá thạch, đặc điểm giải phẫu, sinh học phân tử giống nhau giữa người và vượn người.",
  ], S(420, 130, *[box(8 + 82 * k, 30, 78, 40, s, "s f2" if k == 4 else "s f1", 6) for k, s in enumerate(["Thái cổ", "Nguyên sinh", "Cổ sinh", "Trung sinh", "Tân sinh"])],
      Ar(8, 85, 412, 85), T(210, 102, "thời gian (từ khoảng 4,6 tỉ năm trước → nay)", "t sm"),
      T(170, 20, "sinh vật lên cạn", "t sm"), T(252, 20, "khủng long", "t sm"), T(336, 20, "loài người", "t sm a"), T(90, 20, "đa bào", "t sm"),
      cap="Các đại địa chất trong lịch sử sự sống"),
  [(r"Sắp xếp các sự kiện tiến hoá", r"Nhớ thứ tự các đại: Thái cổ → Nguyên sinh → Cổ sinh → Trung sinh → Tân sinh và sự kiện nổi bật của mỗi đại.",
    [(r"Sắp xếp theo thứ tự thời gian: (a) khủng long phát triển mạnh; (b) loài người xuất hiện; (c) thực vật và động vật lên cạn; (d) xuất hiện tế bào nhân thực.", [
      r"(d) xuất hiện ở đại Nguyên sinh (hoặc sớm hơn) – sớm nhất trong bốn sự kiện.",
      r"(c) ở đại Cổ sinh; (a) ở đại Trung sinh; (b) ở đại Tân sinh.",
      r"Vậy thứ tự là (d) → (c) → (a) → (b)."])]),
  ]),
 ]),
]

G = {"9": G9}
