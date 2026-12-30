# Sổ tay Vật lí 11 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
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

def ground(x1, x2, y, n=None):
    """Mặt sàn có gạch chéo."""
    out = L(x1, y, x2, y, "s"); n = n or int((x2 - x1) / 14)
    for i in range(n): xx = x1 + 6 + i * (x2 - x1 - 6) / n; out += L(xx, y, xx - 7, y + 7, "s thin")
    return out

def wall(x, y1, y2):
    """Tường thẳng đứng, gạch chéo bên trái."""
    out = L(x, y1, x, y2, "s"); n = int((y2 - y1) / 12)
    for i in range(n): yy = y1 + 4 + i * (y2 - y1 - 4) / n; out += L(x, yy + 7, x - 7, yy, "s thin")
    return out

def spring(x1, x2, y, n=10, h=7):
    """Lò xo nằm ngang dạng răng cưa từ x1 đến x2."""
    pts = [(x1, y), (x1 + 6, y)]; d = (x2 - x1 - 12) / n
    for i in range(n): pts.append((x1 + 6 + d * (i + 0.5), y + (h if i % 2 == 0 else -h)))
    pts += [(x2 - 6, y), (x2, y)]
    return P(pts, "s", False)

def charge(x, y, s, r=11):
    """Điện tích điểm: vòng tròn có dấu + hoặc −."""
    return C(x, y, r, "s f1" if s == "+" else "s f2") + T(x, y + 5, s, "t b")

def res(x, y, w=36, h=12, lab=""):
    """Điện trở nằm ngang, tâm (x, y)."""
    return R(x - w / 2, y - h / 2, w, h, "s f1") + (T(x, y - h / 2 - 5, lab, "t sm it") if lab else "")

def cell(x, y, lab=""):
    """Pin (nguồn) đặt trên dây ngang: bản dài là cực dương (bên trái)."""
    return L(x - 3, y - 13, x - 3, y + 13, "s") + L(x + 3, y - 7, x + 3, y + 7, "s") + (T(x, y - 18, lab, "t sm it") if lab else "")

G11 = []

# ======================= CHƯƠNG I. DAO ĐỘNG =======================
G11.append(CH(r"Chương I. Dao động", [
  r"Dao động điều hoà: li độ biến thiên theo hàm cosin $x=A\cos(\omega t+\varphi)$; $\omega=2\pi f=\dfrac{2\pi}{T}$.",
  r"Vận tốc $v=-\omega A\sin(\omega t+\varphi)$, gia tốc $a=-\omega^2x$; $v_{max}=\omega A$ ở VTCB, $a_{max}=\omega^2A$ ở biên; $A^2=x^2+\dfrac{v^2}{\omega^2}$.",
  r"Con lắc lò xo $\omega=\sqrt{\dfrac km}$; con lắc đơn $\omega=\sqrt{\dfrac gl}$; cơ năng $W=\dfrac12m\omega^2A^2=\dfrac12kA^2$ không đổi khi bỏ qua ma sát.",
  r"Dao động tắt dần (do lực cản), dao động duy trì, dao động cưỡng bức; cộng hưởng khi tần số lực cưỡng bức bằng tần số riêng.",
 ], [
 U(r"Bài 1. Dao động điều hoà", [
   r"<b>Dao động cơ</b> là chuyển động qua lại của vật quanh một vị trí cân bằng (VTCB). Ví dụ: quả lắc đồng hồ, dây đàn đang rung, pít-tông trong xi lanh. Nếu sau những khoảng thời gian bằng nhau vật trở lại vị trí cũ theo hướng cũ thì dao động là <b>tuần hoàn</b>.",
   r"<b>Chu kì</b> $T$ (s) là thời gian vật thực hiện một dao động toàn phần; <b>tần số</b> $f=\dfrac1T$ (Hz) là số dao động toàn phần trong một giây. Nếu trong thời gian $\Delta t$ vật thực hiện $N$ dao động thì $T=\dfrac{\Delta t}{N}$.",
   r"<b>Li độ</b> $x$ là toạ độ của vật tính từ VTCB (có thể âm, dương hoặc bằng 0). <b>Biên độ</b> $A$ là độ lớn cực đại của li độ ($A&gt;0$). Vật dao động trên đoạn thẳng dài $2A$ (gọi là chiều dài quỹ đạo).",
   r"<b>Dao động điều hoà</b> là dao động trong đó li độ của vật là một hàm cosin (hay sin) của thời gian: $x=A\cos(\omega t+\varphi)$. Đồ thị li độ – thời gian là một đường hình sin. Hai mô hình lí tưởng: <b>con lắc lò xo</b> (vật nặng gắn lò xo, bỏ qua ma sát) và <b>con lắc đơn</b> (vật nhỏ treo vào sợi dây không dãn, dao động với góc lệch nhỏ).",
   r"Lưu ý hay nhầm: quãng đường vật đi được trong một chu kì là $4A$ (không phải $2A$); trong nửa chu kì là $2A$.",
  ], S(420, 160, wall(30, 40, 100), ground(30, 400, 100), spring(30, 205, 78), R(205, 62, 30, 38, "s f1", 3),
      L(140, 45, 140, 100, "s d"), L(300, 45, 300, 100, "s d"), L(220, 45, 220, 62, "s d"),
      T(140, 122, "−A", "t sm"), T(220, 122, "O (VTCB)", "t sm"), T(300, 122, "+A", "t sm"),
      Ar(220, 140, 300, 140, "s a"), Ar(220, 140, 140, 140, "s a"), T(355, 144, "quỹ đạo 2A", "t sm a"),
      T(220, 30, "Con lắc lò xo nằm ngang", "t b"), Ar(330, 55, 380, 55, "s"), T(392, 59, "x", "t it"),
      cap="Vật dao động qua lại quanh VTCB O giữa hai biên −A và +A"),
  [(r"Xác định chu kì, tần số, biên độ", r"$T=\dfrac{\Delta t}{N}$, $f=\dfrac1T$; biên độ bằng nửa chiều dài quỹ đạo $A=\dfrac{L}{2}$; quãng đường một chu kì là $4A$.",
    [(r"Một vật dao động điều hoà trên quỹ đạo dài 10 cm, thực hiện 30 dao động toàn phần trong 15 s. Tìm biên độ, chu kì, tần số và quãng đường vật đi được trong 2 s.", [
      r"Biên độ: $A=\dfrac{10}{2}=5\ \mathrm{cm}$.",
      r"Chu kì: $T=\dfrac{15}{30}=0{,}5\ \mathrm{s}$; tần số $f=\dfrac{1}{0{,}5}=2\ \mathrm{Hz}$.",
      r"Trong 2 s vật thực hiện $\dfrac{2}{0{,}5}=4$ dao động, mỗi dao động đi được $4A=20$ cm.",
      r"Vậy $A=5$ cm, $T=0{,}5$ s, $f=2$ Hz và quãng đường đi trong 2 s là $4\cdot20=80$ cm."])]),
   (r"Nhận biết dao động điều hoà", r"Dao động điều hoà khi li độ có dạng $x=A\cos(\omega t+\varphi)$ với $A,\omega$ là hằng số dương; đưa hàm sin về cosin: $\sin\alpha=\cos\left(\alpha-\dfrac{\pi}{2}\right)$.",
    [(r"Trong các phương trình sau, phương trình nào mô tả dao động điều hoà: (a) $x=3\cos(2\pi t)$ cm; (b) $x=4\sin(\pi t)$ cm; (c) $x=2t\cos(\pi t)$ cm?", [
      r"(a) Có dạng $A\cos(\omega t+\varphi)$ với $A=3$ cm, $\omega=2\pi$ rad/s, $\varphi=0$ → điều hoà.",
      r"(b) $x=4\sin(\pi t)=4\cos\left(\pi t-\dfrac{\pi}{2}\right)$ cm → điều hoà với $A=4$ cm.",
      r"(c) Hệ số $2t$ thay đổi theo thời gian nên biên độ không phải hằng số → không điều hoà.",
      r"Vậy (a) và (b) là dao động điều hoà, (c) không phải."])]),
  ]),
 U(r"Bài 2. Mô tả dao động điều hoà", [
   r"Trong phương trình $x=A\cos(\omega t+\varphi)$: $A$ là <b>biên độ</b> (m, cm); $\omega$ là <b>tần số góc</b> (rad/s) với $\omega=2\pi f=\dfrac{2\pi}{T}$; $(\omega t+\varphi)$ là <b>pha dao động</b> ở thời điểm $t$ (rad), cho biết trạng thái (vị trí, chiều chuyển động) của vật; $\varphi$ là <b>pha ban đầu</b> (pha lúc $t=0$).",
   r"Ở $t=0$: $x_0=A\cos\varphi$. Một số trường hợp: $\varphi=0$ – vật ở biên dương; $\varphi=\pi$ – biên âm; $\varphi=-\dfrac{\pi}{2}$ – qua VTCB theo chiều dương; $\varphi=\dfrac{\pi}{2}$ – qua VTCB theo chiều âm.",
   r"<b>Độ lệch pha</b> của hai dao động cùng tần số: $\Delta\varphi=\varphi_2-\varphi_1$. Nếu $\Delta\varphi&gt;0$ thì dao động 2 <b>sớm pha</b> hơn dao động 1. $\Delta\varphi=2k\pi$: cùng pha; $\Delta\varphi=(2k+1)\pi$: ngược pha; $\Delta\varphi=\pm\dfrac{\pi}{2}$: vuông pha.",
   r"Đọc độ lệch pha từ đồ thị: nếu hai đồ thị cùng chu kì lệch nhau một khoảng thời gian $\Delta t$ thì $|\Delta\varphi|=\dfrac{2\pi\Delta t}{T}$. Đồ thị nào đạt cực đại trước thì sớm pha hơn.",
  ], (lambda g: S(420, 175, g.axes("t", "x"), g.plot(lambda t: math.cos(math.pi * t / 2), 0, 8, "s a"), g.plot(lambda t: math.sin(math.pi * t / 2), 0, 8, "s d"),
      T(g.ox - 6, g.Y(1) + 4, "A", "t sm it", "end"), T(g.ox - 6, g.Y(-1) + 4, "−A", "t sm it", "end"),
      L(g.X(0), g.Y(1), g.X(4), g.Y(1), "s g"), Ar(g.X(2), g.Y(1.18), g.X(4), g.Y(1.18), "s"), Ar(g.X(2), g.Y(1.18), g.X(0), g.Y(1.18), "s"), T(g.X(2), g.Y(1.18) - 5, "T", "t it"),
      T(215, 170, "nét liền: x₁ (φ₁ = 0); nét đứt: x₂ trễ pha π/2 so với x₁", "t sm"), cap="Đồ thị li độ – thời gian của hai dao động cùng chu kì, lệch pha π/2"))(Ax(40, 88, 42, 50, 0, 8, -1.2, 1.25)),
  [(r"Đọc các đại lượng từ phương trình", r"So sánh với $x=A\cos(\omega t+\varphi)$; tính $T=\dfrac{2\pi}{\omega}$, $f=\dfrac{\omega}{2\pi}$; thay $t$ vào để tìm li độ và pha.",
    [(r"Một vật dao động theo phương trình $x=6\cos\left(4\pi t+\dfrac{\pi}{3}\right)$ cm. Tìm biên độ, chu kì, tần số, pha ban đầu và li độ tại $t=0$.", [
      r"$A=6$ cm; $\omega=4\pi$ rad/s; $\varphi=\dfrac{\pi}{3}$ rad.",
      r"$T=\dfrac{2\pi}{4\pi}=0{,}5\ \mathrm{s}$; $f=\dfrac1T=2\ \mathrm{Hz}$.",
      r"Tại $t=0$: $x=6\cos\dfrac{\pi}{3}=3\ \mathrm{cm}$.",
      r"Vậy $A=6$ cm, $T=0{,}5$ s, $f=2$ Hz, $\varphi=\dfrac{\pi}{3}$ rad và lúc đầu vật ở li độ 3 cm."])]),
   (r"Tính độ lệch pha", r"$\Delta\varphi=\varphi_2-\varphi_1$ (cùng tần số); từ đồ thị: $|\Delta\varphi|=\dfrac{2\pi\Delta t}{T}$.",
    [(r"Hai dao động cùng chu kì $T=2$ s; đồ thị của dao động 2 đạt cực đại sau đồ thị của dao động 1 một khoảng 0,5 s. Tính độ lệch pha và cho biết dao động nào sớm pha hơn.", [
      r"$|\Delta\varphi|=\dfrac{2\pi\cdot0{,}5}{2}=\dfrac{\pi}{2}$ rad.",
      r"Dao động 1 đạt cực đại trước nên sớm pha hơn.",
      r"Vậy hai dao động vuông pha, dao động 1 sớm pha $\dfrac{\pi}{2}$ so với dao động 2."])]),
  ]),
 U(r"Bài 3. Vận tốc, gia tốc trong dao động điều hoà", [
   r"<b>Vận tốc</b>: $v=x'=-\omega A\sin(\omega t+\varphi)=\omega A\cos\left(\omega t+\varphi+\dfrac{\pi}{2}\right)$. Vận tốc biến thiên điều hoà cùng tần số và <b>sớm pha</b> $\dfrac{\pi}{2}$ so với li độ. Ở VTCB tốc độ cực đại $v_{max}=\omega A$; ở hai biên $v=0$.",
   r"<b>Gia tốc</b>: $a=v'=-\omega^2A\cos(\omega t+\varphi)=-\omega^2x$. Gia tốc luôn hướng về VTCB, tỉ lệ với li độ và <b>ngược pha</b> với li độ. Ở biên $|a|_{max}=\omega^2A$; ở VTCB $a=0$.",
   r"<b>Hệ thức độc lập với thời gian</b>: $A^2=x^2+\dfrac{v^2}{\omega^2}$; $v=\pm\omega\sqrt{A^2-x^2}$. Ngoài ra $a_{max}=\omega v_{max}$.",
   r"Đồ thị $v(t)$, $a(t)$ đều là hình sin. Khi vật đi từ biên về VTCB: chuyển động <b>nhanh dần</b> ($a$ và $v$ cùng chiều); từ VTCB ra biên: <b>chậm dần</b>. Lưu ý: dao động điều hoà không phải chuyển động biến đổi đều vì $a$ thay đổi.",
  ], S(420, 160, L(60, 62, 360, 62, "s"), D(60, 62), D(210, 62, "dot a"), D(360, 62),
      T(60, 82, "−A", "t sm"), T(210, 82, "O", "t sm"), T(360, 82, "+A", "t sm"),
      Ar(320, 42, 260, 42, "s a"), Ar(100, 42, 160, 42, "s a"), T(210, 24, "gia tốc luôn hướng về VTCB", "t sm a"),
      T(60, 106, "v = 0", "t sm"), T(60, 126, r"$|a|=\omega^2A$", "t sm"),
      T(210, 106, r"$|v|=\omega A$", "t sm"), T(210, 126, "a = 0", "t sm"),
      T(360, 106, "v = 0", "t sm"), T(360, 126, r"$|a|=\omega^2A$", "t sm"),
      T(210, 152, "v sớm pha π/2 so với x; a ngược pha với x", "t sm b"), cap="Vận tốc và gia tốc tại VTCB và hai biên"),
  [(r"Tính vận tốc, gia tốc cực đại và tại li độ x", r"$v_{max}=\omega A$, $a_{max}=\omega^2A$; tại li độ $x$: $|v|=\omega\sqrt{A^2-x^2}$, $a=-\omega^2x$.",
    [(r"Một vật dao động điều hoà với biên độ 4 cm, tần số 2,5 Hz. Lấy $\pi^2=10$. Tính tốc độ cực đại, gia tốc cực đại và tốc độ, gia tốc khi vật ở li độ 2 cm.", [
      r"$\omega=2\pi f=5\pi$ rad/s.",
      r"$v_{max}=\omega A=5\pi\cdot4=20\pi\approx62{,}8\ \mathrm{cm/s}$; $a_{max}=\omega^2A=25\pi^2\cdot4=1000\ \mathrm{cm/s^2}=10\ \mathrm{m/s^2}$.",
      r"Tại $x=2$ cm: $|v|=5\pi\sqrt{16-4}=10\sqrt3\pi\approx54{,}4\ \mathrm{cm/s}$; $a=-250\cdot2=-500\ \mathrm{cm/s^2}=-5\ \mathrm{m/s^2}$.",
      r"Vậy $v_{max}\approx62{,}8$ cm/s, $a_{max}=10\ \mathrm{m/s^2}$; ở li độ 2 cm tốc độ ≈ 54,4 cm/s và gia tốc $-5\ \mathrm{m/s^2}$ (hướng về VTCB)."])]),
   (r"Tìm A, ω từ các giá trị v, a", r"Dùng $v_{max}=\omega A$, $a_{max}=\omega^2A$ ⇒ $\omega=\dfrac{a_{max}}{v_{max}}$, $A=\dfrac{v_{max}^2}{a_{max}}$; hoặc hệ thức $A^2=x^2+\dfrac{v^2}{\omega^2}$.",
    [(r"Một vật dao động điều hoà có tốc độ cực đại 0,4 m/s và gia tốc cực đại 1,6 m/s². Tìm tần số góc, biên độ và chu kì.", [
      r"$\omega=\dfrac{a_{max}}{v_{max}}=\dfrac{1{,}6}{0{,}4}=4\ \mathrm{rad/s}$.",
      r"$A=\dfrac{v_{max}}{\omega}=\dfrac{0{,}4}{4}=0{,}1\ \mathrm{m}=10\ \mathrm{cm}$.",
      r"$T=\dfrac{2\pi}{\omega}=\dfrac{\pi}{2}\approx1{,}57\ \mathrm{s}$.",
      r"Vậy $\omega=4$ rad/s, $A=10$ cm, $T\approx1{,}57$ s."])]),
  ]),
 U(r"Bài 4. Bài tập về dao động điều hoà", [
   r"<b>Viết phương trình dao động</b> $x=A\cos(\omega t+\varphi)$: tìm $\omega$ từ $T$, $f$ (hoặc $\omega=\sqrt{\dfrac km}$); tìm $A$ từ chiều dài quỹ đạo, $v_{max}$ hoặc hệ thức độc lập; tìm $\varphi$ từ điều kiện ban đầu: $x_0=A\cos\varphi$ và dấu của $v_0$ ($v_0&gt;0$ thì $\varphi&lt;0$; $v_0&lt;0$ thì $\varphi&gt;0$).",
   r"<b>Liên hệ với chuyển động tròn đều</b>: một điểm M chuyển động tròn đều trên đường tròn bán kính $A$ với tốc độ góc $\omega$ thì hình chiếu của M lên một đường kính dao động điều hoà với biên độ $A$, tần số góc $\omega$. Góc $(\omega t+\varphi)$ là góc giữa bán kính OM và trục Ox.",
   r"<b>Tìm thời gian</b>: thời gian để vật đi từ trạng thái này đến trạng thái kia bằng thời gian M quét góc $\Delta\varphi$: $\Delta t=\dfrac{\Delta\varphi}{\omega}=\dfrac{\Delta\varphi}{2\pi}T$. Các kết quả hay dùng: từ VTCB đến $\dfrac A2$ mất $\dfrac{T}{12}$; từ $\dfrac A2$ đến biên mất $\dfrac T6$; từ VTCB ra biên mất $\dfrac T4$.",
   r"<b>Đọc đồ thị</b> $x(t)$: biên độ là giá trị cực đại; chu kì là khoảng thời gian giữa hai đỉnh liên tiếp; pha ban đầu xác định từ giá trị $x$ tại $t=0$ và xu hướng tăng/giảm của đồ thị ngay sau đó.",
  ], S(420, 190, L(40, 95, 205, 95, "s"), L(120, 20, 120, 170, "s g"), C(120, 95, 60, "s"),
      T(212, 99, "x", "t it", "start"), T(56, 112, "−A", "t sm"), T(184, 112, "A", "t sm"), T(112, 110, "O", "t sm", "end"),
      L(120, 95, 120, 155, "s a"), D(120, 155, "dot a"), T(110, 172, "M₀", "t sm it", "end"),
      L(120, 95, 150, 147, "s a"), D(150, 147, "dot a"), T(158, 165, "M", "t sm it", "start"), L(150, 147, 150, 95, "s d"), D(150, 95),
      arc(120, 95, 22, -90, -60), T(124, 142, "30°", "t sm a", "start"),
      T(228, 40, "M quay đều với tốc độ góc ω", "t sm", "start"), T(228, 62, "Hình chiếu của M lên Ox:", "t sm", "start"),
      T(228, 80, "x = A cos(ωt + φ)", "t sm it", "start"), T(228, 108, "M₀ → M quét 30° (π/6 rad)", "t sm", "start"),
      T(228, 126, "⇒ vật từ O đến A/2 mất T/12", "t sm a", "start"), cap="Dùng đường tròn để tìm thời gian trong dao động điều hoà"),
  [(r"Viết phương trình dao động", r"Tìm $\omega$, $A$; giải $\cos\varphi=\dfrac{x_0}{A}$ rồi chọn nghiệm theo dấu $v_0$.",
    [(r"Một vật dao động điều hoà trên quỹ đạo dài 8 cm, chu kì 2 s. Chọn $t=0$ lúc vật qua VTCB theo chiều dương. Viết phương trình dao động.", [
      r"$A=\dfrac82=4$ cm; $\omega=\dfrac{2\pi}{T}=\pi$ rad/s.",
      r"Lúc $t=0$: $x_0=4\cos\varphi=0$ ⇒ $\varphi=\pm\dfrac{\pi}{2}$; vật đi theo chiều dương ($v_0&gt;0$) nên $\varphi=-\dfrac{\pi}{2}$.",
      r"Vậy $x=4\cos\left(\pi t-\dfrac{\pi}{2}\right)$ cm."])]),
   (r"Tìm thời gian ngắn nhất", r"Vẽ đường tròn, xác định hai vị trí M tương ứng, đo góc quét $\Delta\varphi$; $\Delta t=\dfrac{\Delta\varphi}{2\pi}T$.",
    [(r"Một vật dao động điều hoà với chu kì 1,2 s, biên độ 6 cm. Tìm thời gian ngắn nhất vật đi từ li độ $x=3$ cm đến $x=6$ cm.", [
      r"$x=3$ cm $=\dfrac A2$ ứng với $\cos\alpha=\dfrac12$, $\alpha=\dfrac{\pi}{3}$; $x=6$ cm $=A$ ứng với $\alpha=0$.",
      r"Góc quét ngắn nhất $\Delta\varphi=\dfrac{\pi}{3}$ ⇒ $\Delta t=\dfrac{\pi/3}{2\pi}\cdot1{,}2=0{,}2\ \mathrm{s}$ (đúng bằng $\dfrac T6$).",
      r"Vậy thời gian ngắn nhất là 0,2 s."])]),
  ]),
 U(r"Bài 5. Động năng. Thế năng. Sự chuyển hoá năng lượng trong dao động điều hoà", [
   r"<b>Con lắc lò xo</b> (vật $m$, lò xo độ cứng $k$): $\omega=\sqrt{\dfrac km}$, $T=2\pi\sqrt{\dfrac mk}$. <b>Con lắc đơn</b> (dây dài $l$, góc lệch nhỏ): $\omega=\sqrt{\dfrac gl}$, $T=2\pi\sqrt{\dfrac lg}$ – không phụ thuộc khối lượng vật.",
   r"<b>Động năng</b> $W_đ=\dfrac12mv^2$; <b>thế năng</b> (đàn hồi của con lắc lò xo) $W_t=\dfrac12kx^2=\dfrac12m\omega^2x^2$. Con lắc đơn: $W_t=mgl(1-\cos\alpha)$ (gốc thế năng ở VTCB).",
   r"<b>Cơ năng</b> $W=W_đ+W_t=\dfrac12m\omega^2A^2=\dfrac12kA^2$ – được bảo toàn nếu bỏ qua ma sát, tỉ lệ với bình phương biên độ. Ở VTCB: $W=W_{đ\,max}=\dfrac12mv_{max}^2$; ở biên: $W=W_{t\,max}$.",
   r"Trong quá trình dao động, động năng và thế năng <b>chuyển hoá qua lại</b>: biến thiên tuần hoàn với chu kì $\dfrac T2$ (tần số $2f$). Khi $W_đ=nW_t$ thì $x=\pm\dfrac{A}{\sqrt{n+1}}$; ví dụ $W_đ=W_t$ khi $x=\pm\dfrac{A}{\sqrt2}$.",
  ], (lambda g: S(420, 180, g.axes("x", "E", ticks=False), g.plot(lambda x: x * x, -1, 1, "s a"), g.plot(lambda x: 1 - x * x, -1, 1, "s d"),
      L(g.X(-1), g.Y(1), g.X(1), g.Y(1), "s"), L(g.X(-1), g.Y(1), g.X(-1), g.oy, "s g"), L(g.X(1), g.Y(1), g.X(1), g.oy, "s g"),
      T(g.X(-1), g.oy + 16, "−A", "t sm"), T(g.X(1), g.oy + 16, "A", "t sm"), T(g.X(1) + 8, g.Y(1) + 4, "W", "t it", "start"),
      T(g.X(0.82) + 8, g.Y(0.62), r"$W_t$", "t it a", "start"), T(g.X(-0.55) - 4, g.Y(0.6), r"$W_đ$", "t it", "end"),
      cap="Thế năng (nét liền) và động năng (nét đứt) theo li độ; tổng là cơ năng W không đổi"))(Ax(210, 155, 120, 110, -1.2, 1.2, 0, 1.12)),
  [(r"Tính cơ năng, động năng, thế năng", r"$W=\dfrac12kA^2$; $W_t=\dfrac12kx^2$; $W_đ=W-W_t$; nhớ đổi cm ra m.",
    [(r"Con lắc lò xo có $k=100$ N/m, vật $m=250$ g dao động với biên độ 5 cm. Tính chu kì, cơ năng, động năng khi vật ở li độ 3 cm và tốc độ cực đại.", [
      r"$\omega=\sqrt{\dfrac{100}{0{,}25}}=20$ rad/s ⇒ $T=\dfrac{2\pi}{20}\approx0{,}314\ \mathrm{s}$.",
      r"$W=\dfrac12\cdot100\cdot0{,}05^2=0{,}125\ \mathrm{J}$.",
      r"Tại $x=3$ cm: $W_t=\dfrac12\cdot100\cdot0{,}03^2=0{,}045$ J ⇒ $W_đ=0{,}125-0{,}045=0{,}08\ \mathrm{J}$.",
      r"$v_{max}=\omega A=20\cdot0{,}05=1\ \mathrm{m/s}$ (kiểm tra: $\dfrac12\cdot0{,}25\cdot1^2=0{,}125$ J).",
      r"Vậy $T\approx0{,}314$ s, $W=0{,}125$ J, $W_đ=0{,}08$ J tại li độ 3 cm, $v_{max}=1$ m/s."])]),
   (r"Chu kì con lắc đơn", r"$T=2\pi\sqrt{\dfrac lg}$; $T$ tỉ lệ với $\sqrt l$: chiều dài tăng $n$ lần thì chu kì tăng $\sqrt n$ lần.",
    [(r"Một con lắc đơn dài 1 m dao động nhỏ tại nơi có $g=9{,}8\ \mathrm{m/s^2}$. Tính chu kì. Nếu tăng chiều dài lên 4 m thì chu kì bằng bao nhiêu?", [
      r"$T=2\pi\sqrt{\dfrac{1}{9{,}8}}\approx2{,}007\ \mathrm{s}$.",
      r"Chiều dài tăng 4 lần ⇒ chu kì tăng $\sqrt4=2$ lần: $T'\approx4{,}01$ s.",
      r"Vậy $T\approx2{,}0$ s và $T'\approx4{,}0$ s."])]),
  ]),
 U(r"Bài 6. Dao động tắt dần. Dao động cưỡng bức. Hiện tượng cộng hưởng", [
   r"<b>Dao động riêng</b> (dao động tự do): dao động chỉ dưới tác dụng của nội lực, có tần số riêng $f_0$ chỉ phụ thuộc đặc tính của hệ (ví dụ $f_0=\dfrac{1}{2\pi}\sqrt{\dfrac km}$).",
   r"<b>Dao động tắt dần</b>: biên độ (và cơ năng) giảm dần theo thời gian do lực cản của môi trường (ma sát) sinh công âm, biến cơ năng thành nhiệt. Lực cản càng lớn thì tắt dần càng nhanh. Ứng dụng: bộ giảm xóc ô tô, xe máy; cửa đóng tự động. <b>Dao động duy trì</b>: bù năng lượng đúng bằng phần mất đi sau mỗi chu kì mà không làm thay đổi chu kì riêng (con lắc đồng hồ).",
   r"<b>Dao động cưỡng bức</b>: dao động dưới tác dụng của ngoại lực biến thiên tuần hoàn $F=F_0\cos(2\pi ft)$. Khi ổn định, vật dao động với <b>tần số của lực cưỡng bức</b> $f$; biên độ phụ thuộc $F_0$, lực cản và độ chênh lệch giữa $f$ và $f_0$.",
   r"<b>Cộng hưởng</b>: biên độ dao động cưỡng bức tăng đến cực đại khi $f=f_0$. Lực cản càng nhỏ, cộng hưởng càng rõ (đỉnh nhọn). Có lợi: hộp đàn ghita, lò vi sóng, chiếc nôi. Có hại: cầu, nhà, máy móc có thể bị phá huỷ nếu tần số dao động riêng trùng tần số ngoại lực (đoàn quân đi đều bước qua cầu, động cơ rung).",
  ], (lambda g: S(420, 170, g.axes("t", "x", ticks=False), g.plot(lambda t: math.exp(-0.28 * t) * math.cos(2 * math.pi * t / 1.4), 0, 10, "s a", 400),
      g.plot(lambda t: math.exp(-0.28 * t), 0, 10, "s d"), g.plot(lambda t: -math.exp(-0.28 * t), 0, 10, "s d"),
      T(g.X(6.4), g.Y(0.82), "biên độ giảm dần theo thời gian", "t sm"), T(g.ox - 6, g.Y(1) + 4, "A₀", "t sm it", "end"),
      cap="Đồ thị li độ của dao động tắt dần: đường bao (nét đứt) giảm dần"))(Ax(42, 88, 34, 58, 0, 10, -1.1, 1.15)),
  [(r"Điều kiện cộng hưởng", r"Cộng hưởng xảy ra khi chu kì (tần số) ngoại lực bằng chu kì (tần số) riêng: $T_{ngoại\ lực}=T_0$. Với kích thích lặp lại sau mỗi đoạn đường $s$ khi chuyển động với tốc độ $v$: $T=\dfrac sv$.",
    [(r"Một người xách xô nước đi trên đường, mỗi bước dài 50 cm. Chu kì dao động riêng của nước trong xô là 1 s. Người đó đi với tốc độ bao nhiêu thì nước trong xô sóng sánh mạnh nhất?", [
      r"Mỗi bước tác dụng một kích thích lên xô, chu kì ngoại lực $T=\dfrac{s}{v}$.",
      r"Cộng hưởng khi $T=T_0=1$ s ⇒ $v=\dfrac{s}{T_0}=\dfrac{0{,}5}{1}=0{,}5\ \mathrm{m/s}$.",
      r"Vậy người đó đi với tốc độ 0,5 m/s (1,8 km/h) thì nước sóng sánh mạnh nhất."])]),
   (r"Năng lượng mất đi trong dao động tắt dần", r"Cơ năng tỉ lệ với $A^2$: $\dfrac{W'}{W}=\left(\dfrac{A'}{A}\right)^2$; phần năng lượng mất đi $\dfrac{W-W'}{W}=1-\left(\dfrac{A'}{A}\right)^2$.",
    [(r"Một con lắc dao động tắt dần, sau mỗi chu kì biên độ giảm 3%. Hỏi sau mỗi chu kì cơ năng giảm bao nhiêu phần trăm?", [
      r"$A'=0{,}97A$ ⇒ $\dfrac{W'}{W}=0{,}97^2=0{,}9409$.",
      r"Phần cơ năng mất đi: $1-0{,}9409=0{,}0591$.",
      r"Vậy sau mỗi chu kì cơ năng giảm khoảng 5,9%."])]),
  ]),
 U(r"Bài 7. Bài tập về sự chuyển hoá năng lượng trong dao động điều hoà", [
   r"<b>Con lắc lò xo</b>: $W=\dfrac12kx^2+\dfrac12mv^2=\dfrac12kA^2$ ⇒ tại li độ $x$: $v=\pm\sqrt{\dfrac km(A^2-x^2)}$.",
   r"<b>Con lắc đơn</b> (bỏ qua ma sát, gốc thế năng ở VTCB): $W=mgl(1-\cos\alpha_0)$; tại góc lệch $\alpha$: $v=\sqrt{2gl(\cos\alpha-\cos\alpha_0)}$; tại VTCB $v_{max}=\sqrt{2gl(1-\cos\alpha_0)}$. Với góc nhỏ: $W\approx\dfrac12mgl\alpha_0^2$ ($\alpha_0$ tính bằng rad).",
   r"<b>Tỉ số động năng – thế năng</b>: $\dfrac{W_đ}{W_t}=\dfrac{A^2-x^2}{x^2}$. Thời gian ngắn nhất giữa hai lần liên tiếp $W_đ=W_t$ là $\dfrac T4$.",
   r"Các bước giải: (1) chọn gốc thế năng (VTCB); (2) viết cơ năng tại vị trí đã biết đủ dữ kiện (thường là biên hoặc VTCB); (3) áp dụng bảo toàn cơ năng cho vị trí cần tìm; (4) đổi đơn vị về SI.",
  ], S(420, 170, L(60, 18, 180, 18, "s"), L(120, 18, 120, 140, "s d"), L(120, 18, 168, 121, "s"), C(168, 121, 9, "s f1"),
      L(120, 18, 72, 121, "s g"), C(72, 121, 9, "s g"), arc(120, 18, 32, -90, -65), T(134, 64, r"$\alpha_0$", "t sm it", "start"),
      T(150, 66, "l", "t it", "start"), D(120, 140), T(120, 158, "VTCB", "t sm"), T(58, 146, "biên", "t sm g"), T(184, 146, "biên", "t sm g"),
      T(230, 50, r"$T=2\pi\sqrt{l/g}$", "t", "start"), T(230, 88, r"$W=mgl(1-\cos\alpha_0)$", "t", "start"),
      T(230, 124, r"$v_{max}=\sqrt{2gl(1-\cos\alpha_0)}$", "t sm", "start"), cap="Con lắc đơn: thế năng lớn nhất ở biên, động năng lớn nhất ở VTCB"),
  [(r"Vận tốc con lắc đơn tại một vị trí", r"$v=\sqrt{2gl(\cos\alpha-\cos\alpha_0)}$; tại VTCB thay $\alpha=0$.",
    [(r"Một con lắc đơn dài 1 m, vật nặng 200 g, kéo lệch khỏi phương thẳng đứng góc $10^\circ$ rồi thả nhẹ. Lấy $g=9{,}8\ \mathrm{m/s^2}$, bỏ qua lực cản. Tính cơ năng và tốc độ của vật khi qua VTCB.", [
      r"$W=mgl(1-\cos10^\circ)=0{,}2\cdot9{,}8\cdot1\cdot(1-0{,}9848)\approx0{,}0298\ \mathrm{J}$.",
      r"Tại VTCB: $\dfrac12mv_{max}^2=W$ ⇒ $v_{max}=\sqrt{\dfrac{2\cdot0{,}0298}{0{,}2}}\approx0{,}55\ \mathrm{m/s}$.",
      r"Vậy cơ năng khoảng 0,030 J và tốc độ ở VTCB khoảng 0,55 m/s."])]),
   (r"Vị trí có động năng bằng n lần thế năng", r"$W=W_đ+W_t=(n+1)W_t$ ⇒ $\dfrac12kA^2=(n+1)\dfrac12kx^2$ ⇒ $x=\pm\dfrac{A}{\sqrt{n+1}}$.",
    [(r"Một vật dao động điều hoà với biên độ 6 cm. Tìm li độ tại đó động năng gấp 3 lần thế năng và tốc độ lúc đó, biết $\omega=10$ rad/s.", [
      r"$W_đ=3W_t$ ⇒ $x=\pm\dfrac{6}{\sqrt4}=\pm3$ cm.",
      r"$|v|=\omega\sqrt{A^2-x^2}=10\sqrt{36-9}=30\sqrt3\approx52\ \mathrm{cm/s}$.",
      r"Vậy vật ở li độ $\pm3$ cm, tốc độ khoảng 52 cm/s."])]),
  ]),
 ]))

# ======================= CHƯƠNG II. SÓNG =======================
def _wavepts(x1, x2, y, A, lam, ph=0, n=120):
    return [(x1 + (x2 - x1) * i / n, y - A * math.sin(2 * math.pi * ((x2 - x1) * i / n) / lam + ph)) for i in range(n + 1)]

def _longi():
    out = ""
    for i in range(31):
        x0 = 30 + 9 * i; x = x0 - 8 * math.sin(2 * math.pi * (x0 - 30) / 90); out += L(x, 134, x, 172, "s thin")
    return out

def _grid():
    out = R(30, 20, 240, 160, "s f2", 4)
    for i in range(1, 10): out += L(30 + 24 * i, 20, 30 + 24 * i, 180, "s g")
    for j in range(1, 8): out += L(30, 20 + 20 * j, 270, 20 + 20 * j, "s g")
    return out

def _standing():
    out = ""
    for sgn, c in ((1, "s a"), (-1, "s d")):
        out += P([(40 + 340 * i / 150, 80 - sgn * 30 * math.sin(math.pi * (340 * i / 150) / (340 / 3))) for i in range(151)], c, False)
    return out

G11.append(CH(r"Chương II. Sóng", [
  r"Sóng là dao động lan truyền trong không gian; sóng truyền năng lượng chứ không truyền vật chất. $v=\lambda f=\dfrac{\lambda}{T}$.",
  r"Sóng ngang: phương dao động vuông góc phương truyền; sóng dọc: phương dao động trùng phương truyền. Độ lệch pha hai điểm cách nhau $d$ trên phương truyền: $\Delta\varphi=\dfrac{2\pi d}{\lambda}$.",
  r"Sóng điện từ là sóng ngang, truyền được trong chân không với tốc độ $c=3\cdot10^8$ m/s; $\lambda=\dfrac cf$.",
  r"Giao thoa (hai nguồn kết hợp cùng pha): cực đại $d_2-d_1=k\lambda$, cực tiểu $d_2-d_1=\left(k+\dfrac12\right)\lambda$; giao thoa ánh sáng: $i=\dfrac{\lambda D}{a}$.",
  r"Sóng dừng: hai đầu cố định $l=k\dfrac{\lambda}{2}$; một đầu cố định, một đầu tự do $l=(2k+1)\dfrac{\lambda}{4}$.",
 ], [
 U(r"Bài 8. Mô tả sóng", [
   r"<b>Sóng</b> là dao động lan truyền trong không gian theo thời gian. <b>Sóng cơ</b> là dao động cơ lan truyền trong môi trường vật chất (rắn, lỏng, khí); sóng cơ không truyền được trong chân không. Khi sóng truyền, các phần tử môi trường chỉ dao động tại chỗ quanh VTCB, không bị cuốn theo sóng.",
   r"Các đại lượng: <b>biên độ</b> $A$ – biên độ dao động của phần tử môi trường; <b>chu kì</b> $T$, <b>tần số</b> $f=\dfrac1T$ – bằng chu kì, tần số dao động của nguồn; <b>bước sóng</b> $\lambda$ – quãng đường sóng truyền trong một chu kì, cũng là khoảng cách giữa hai điểm gần nhau nhất trên phương truyền dao động cùng pha (ví dụ hai đỉnh sóng liên tiếp).",
   r"<b>Tốc độ truyền sóng</b> $v$ là tốc độ lan truyền dao động: $v=\dfrac{\lambda}{T}=\lambda f$. Tốc độ phụ thuộc bản chất và trạng thái môi trường (âm trong không khí khoảng 340 m/s, trong nước khoảng 1500 m/s, trong thép khoảng 5000–6000 m/s), không phụ thuộc tần số nguồn.",
   r"<b>Cường độ sóng</b> $I$ là năng lượng sóng truyền qua một đơn vị diện tích vuông góc với phương truyền trong một đơn vị thời gian: $I=\dfrac{E}{S\,\Delta t}=\dfrac{P}{S}$ ($\mathrm{W/m^2}$). Với nguồn điểm phát đều ra mọi hướng: $I=\dfrac{P}{4\pi r^2}$.",
   r"Lưu ý: khoảng cách giữa $n$ đỉnh sóng liên tiếp là $(n-1)\lambda$; thời gian giữa $n$ lần nhô lên liên tiếp của một phần tử là $(n-1)T$.",
  ], (lambda g: S(420, 170, g.axes("x", "u", ticks=False), g.plot(lambda x: math.sin(2 * math.pi * x / 4), 0, 8, "s a"),
      L(g.X(1), g.Y(1), g.X(1), g.Y(1.3), "s g"), L(g.X(5), g.Y(1), g.X(5), g.Y(1.3), "s g"),
      Ar(g.X(3), g.Y(1.22), g.X(5), g.Y(1.22), "s"), Ar(g.X(3), g.Y(1.22), g.X(1), g.Y(1.22), "s"), T(g.X(3), g.Y(1.22) - 5, "λ", "t it"),
      Ar(g.X(1), g.oy, g.X(1), g.Y(1) + 2, "s"), T(g.X(1) - 6, g.Y(0.5), "A", "t it", "end"),
      Ar(g.X(6), g.Y(-1.25), g.X(7.6), g.Y(-1.25), "s a"), T(g.X(6) - 4, g.Y(-1.25) + 4, "chiều truyền sóng", "t sm a", "end"),
      cap="Hình dạng của sóng tại một thời điểm: bước sóng λ và biên độ A"))(Ax(40, 85, 44, 42, 0, 8, -1.3, 1.4)),
  [(r"Tính bước sóng, tốc độ, tần số", r"$v=\lambda f=\dfrac{\lambda}{T}$; đếm đỉnh sóng: $n$ đỉnh liên tiếp cách nhau $(n-1)\lambda$; $N$ lần nhô lên liên tiếp mất $(N-1)T$.",
    [(r"Một người quan sát chiếc phao trên mặt biển thấy nó nhô lên 10 lần trong 18 s, khoảng cách giữa 5 đỉnh sóng liên tiếp là 12 m. Tính chu kì, bước sóng và tốc độ truyền sóng.", [
      r"10 lần nhô lên ứng với 9 chu kì: $T=\dfrac{18}{9}=2\ \mathrm{s}$.",
      r"5 đỉnh liên tiếp cách nhau $4\lambda=12$ m ⇒ $\lambda=3$ m.",
      r"$v=\dfrac{\lambda}{T}=\dfrac32=1{,}5\ \mathrm{m/s}$.",
      r"Vậy $T=2$ s, $\lambda=3$ m, $v=1{,}5$ m/s."])]),
   (r"Cường độ sóng", r"$I=\dfrac{P}{S}$; nguồn điểm: $I=\dfrac{P}{4\pi r^2}$, nên $\dfrac{I_1}{I_2}=\left(\dfrac{r_2}{r_1}\right)^2$.",
    [(r"Một loa nhỏ phát âm đều ra mọi hướng với công suất 0,8 W. Tính cường độ âm tại điểm cách loa 2 m. Ở khoảng cách 4 m cường độ âm thay đổi thế nào?", [
      r"$I=\dfrac{0{,}8}{4\pi\cdot2^2}\approx0{,}016\ \mathrm{W/m^2}$.",
      r"Khoảng cách tăng 2 lần ⇒ cường độ giảm $2^2=4$ lần: $I'\approx0{,}004\ \mathrm{W/m^2}$.",
      r"Vậy $I\approx1{,}6\cdot10^{-2}\ \mathrm{W/m^2}$ tại 2 m và giảm 4 lần khi ở 4 m."])]),
  ]),
 U(r"Bài 9. Sóng ngang. Sóng dọc. Sự truyền năng lượng của sóng cơ", [
   r"<b>Sóng ngang</b>: các phần tử môi trường dao động theo phương <b>vuông góc</b> với phương truyền sóng. Sóng ngang cơ học truyền trong chất rắn và trên bề mặt chất lỏng (sóng trên dây, sóng mặt nước). Trên sóng ngang có các đỉnh (gợn lồi) và hõm (gợn lõm).",
   r"<b>Sóng dọc</b>: các phần tử dao động theo phương <b>trùng</b> với phương truyền sóng, tạo ra các vùng nén và dãn xen kẽ. Sóng dọc truyền được trong chất rắn, lỏng và khí. Ví dụ: sóng âm trong không khí, sóng trên lò xo khi đẩy kéo dọc trục.",
   r"<b>Truyền năng lượng</b>: sóng truyền năng lượng từ nguồn ra xa (sóng biển làm quay tua-bin, động đất phá huỷ nhà cửa); năng lượng sóng tỉ lệ với bình phương biên độ. Sóng truyền năng lượng nhưng <b>không truyền vật chất</b>.",
   r"<b>Độ lệch pha</b> giữa hai điểm trên cùng phương truyền cách nhau $d$: $\Delta\varphi=\dfrac{2\pi d}{\lambda}$. Cùng pha khi $d=k\lambda$; ngược pha khi $d=\left(k+\dfrac12\right)\lambda$; vuông pha khi $d=(2k+1)\dfrac{\lambda}{4}$. Điểm ở xa nguồn hơn dao động trễ pha hơn.",
  ], S(420, 205, T(20, 16, "Sóng ngang (trên dây)", "t b", "start"), P(_wavepts(30, 300, 52, 18, 90), "s a", False),
      Ar(345, 52, 345, 32, "s"), Ar(345, 52, 345, 72, "s"), T(345, 90, "dao động", "t sm"),
      Ar(120, 88, 220, 88, "s a"), T(240, 92, "truyền sóng", "t sm a", "start"),
      T(20, 120, "Sóng dọc (lò xo, không khí)", "t b", "start"), _longi(),
      Ar(345, 152, 375, 152, "s"), Ar(345, 152, 315, 152, "s"), T(345, 172, "dao động", "t sm"),
      T(90, 188, "nén", "t sm"), T(135, 188, "dãn", "t sm"), T(180, 188, "nén", "t sm"), T(225, 188, "dãn", "t sm"), T(270, 188, "nén", "t sm"),
      cap="Sóng ngang: dao động vuông góc phương truyền; sóng dọc: dao động dọc phương truyền, tạo vùng nén – dãn"),
  [(r"Phân loại sóng ngang, sóng dọc", r"So sánh phương dao động của phần tử với phương truyền sóng; nhớ sóng ngang cơ học không truyền trong lòng chất khí, chất lỏng.",
    [(r"Cho biết các sóng sau là sóng ngang hay sóng dọc: (a) sóng trên sợi dây đàn; (b) sóng âm trong không khí; (c) sóng trên lò xo khi ta nén đầu lò xo theo trục của nó.", [
      r"(a) Các điểm trên dây dao động vuông góc với dây (phương truyền) → sóng ngang.",
      r"(b) Các lớp không khí bị nén, dãn dọc theo phương truyền → sóng dọc.",
      r"(c) Các vòng lò xo dao động dọc trục, tạo vùng nén – dãn → sóng dọc.",
      r"Vậy (a) là sóng ngang; (b) và (c) là sóng dọc."])]),
   (r"Độ lệch pha giữa hai điểm", r"$\Delta\varphi=\dfrac{2\pi d}{\lambda}$ với $\lambda=\dfrac vf$; xét $\Delta\varphi$ là bội của $2\pi$, $\pi$ hay $\dfrac{\pi}{2}$.",
    [(r"Sóng truyền trên dây với tốc độ 4 m/s, tần số 10 Hz. Hai điểm M, N trên dây cách nhau 60 cm theo phương truyền. Tính độ lệch pha và cho biết M, N dao động thế nào với nhau.", [
      r"$\lambda=\dfrac vf=\dfrac{4}{10}=0{,}4\ \mathrm{m}=40$ cm.",
      r"$\Delta\varphi=\dfrac{2\pi\cdot60}{40}=3\pi$ rad.",
      r"$3\pi$ là bội lẻ của $\pi$ ⇒ hai điểm ngược pha.",
      r"Vậy M, N lệch pha $3\pi$ rad, tức dao động ngược pha nhau."])]),
  ]),
 U(r"Bài 10. Thực hành: Đo tần số của sóng âm", [
   r"<b>Mục đích</b>: dùng micro chuyển dao động âm thành tín hiệu điện, đưa vào <b>dao động kí điện tử</b> để hiển thị đồ thị dao động âm theo thời gian, từ đó đo chu kì và tính tần số.",
   r"<b>Dụng cụ</b>: âm thoa (hoặc loa nối máy phát tần số), búa cao su, micro, dao động kí. Màn hình dao động kí chia ô; núm <b>TIME/DIV</b> cho biết thời gian ứng với một ô theo phương ngang, núm <b>VOLTS/DIV</b> cho biết điện áp ứng với một ô theo phương đứng.",
   r"<b>Cách đo</b>: gõ âm thoa đặt gần micro, chỉnh TIME/DIV để màn hình hiện vài chu kì ổn định. Đếm số ô $n$ ứng với một chu kì (nên đo nhiều chu kì rồi chia để giảm sai số): $T=n\times(\text{TIME/DIV})$, $f=\dfrac1T$. Lặp lại vài lần, tính giá trị trung bình và sai số.",
   r"Âm càng <b>cao</b> thì tần số càng lớn (đồ thị dày hơn); âm càng <b>to</b> thì biên độ trên màn hình càng lớn. Tai người nghe được âm có tần số từ khoảng 16 Hz đến 20 000 Hz.",
  ], S(420, 200, _grid(), L(30, 100, 270, 100, "s"), P(_wavepts(30, 270, 100, 40, 96), "s a", False),
      Ar(102, 14, 150, 14, "s"), Ar(102, 14, 54, 14, "s"), T(160, 18, "T = 4 ô", "t sm it", "start"),
      T(290, 40, "TIME/DIV = 0,5 ms", "t sm", "start"), T(290, 66, "1 chu kì = 4 ô", "t sm", "start"),
      T(290, 92, "T = 4 × 0,5 = 2 ms", "t sm", "start"), T(290, 118, "f = 1/T = 500 Hz", "t sm a", "start"),
      T(150, 196, "Màn hình dao động kí (mỗi ô ngang 0,5 ms)", "t sm"), cap="Đo chu kì sóng âm trên màn hình dao động kí"),
  [(r"Tính tần số từ màn hình dao động kí", r"$T=$ (số ô của một chu kì) × TIME/DIV; nếu $N$ chu kì chiếm $n$ ô thì $T=\dfrac{n}{N}\times$ TIME/DIV; $f=\dfrac1T$.",
    [(r"Trên màn hình dao động kí, 3 chu kì của tín hiệu âm chiếm 7,5 ô; núm TIME/DIV đặt ở 1 ms/ô. Tính tần số của âm.", [
      r"Một chu kì chiếm $\dfrac{7{,}5}{3}=2{,}5$ ô.",
      r"$T=2{,}5\times1\ \mathrm{ms}=2{,}5\cdot10^{-3}\ \mathrm{s}$.",
      r"$f=\dfrac{1}{2{,}5\cdot10^{-3}}=400\ \mathrm{Hz}$.",
      r"Vậy âm có tần số 400 Hz."]),
     (r"Ba lần đo tần số âm thoa được 438 Hz, 442 Hz, 443 Hz. Viết kết quả đo.", [
      r"Giá trị trung bình: $\overline f=\dfrac{438+442+443}{3}=441$ Hz.",
      r"Sai số tuyệt đối từng lần: 3; 1; 2 Hz ⇒ $\Delta f=\dfrac{3+1+2}{3}=2$ Hz.",
      r"Vậy $f=441\pm2$ Hz."])]),
  ]),
 U(r"Bài 11. Sóng điện từ", [
   r"<b>Sóng điện từ</b> là điện từ trường lan truyền trong không gian. Tại mỗi điểm, vectơ cường độ điện trường $\vec E$ và cảm ứng từ $\vec B$ luôn <b>vuông góc</b> với nhau và vuông góc với phương truyền ⇒ sóng điện từ là <b>sóng ngang</b>; $\vec E$ và $\vec B$ dao động cùng pha.",
   r"Sóng điện từ truyền được trong mọi môi trường và cả trong <b>chân không</b> với tốc độ $c=3\cdot10^8$ m/s (tốc độ ánh sáng). Bước sóng $\lambda=\dfrac cf=cT$. Sóng điện từ cũng phản xạ, khúc xạ, giao thoa như sóng cơ và mang năng lượng.",
   r"<b>Thang sóng điện từ</b> (bước sóng giảm dần, tần số tăng dần): sóng vô tuyến (từ cỡ km đến khoảng 1 mm, gồm cả vi sóng) – tia hồng ngoại (1 mm đến 760 nm) – <b>ánh sáng nhìn thấy</b> (760 nm đến 380 nm, từ đỏ đến tím) – tia tử ngoại (380 nm đến cỡ 10 nm) – tia X – tia gamma.",
   r"<b>Ứng dụng</b>: vô tuyến – phát thanh, truyền hình, điện thoại di động, Wi-Fi; vi sóng – lò vi sóng, radar; hồng ngoại – điều khiển từ xa, sưởi, chụp ảnh nhiệt; tử ngoại – tiệt trùng, phát hiện vết nứt; tia X – chiếu chụp y tế, kiểm tra hành lí; tia gamma – xạ trị ung thư. Lưu ý an toàn: tia tử ngoại, X, gamma có hại cho cơ thể khi tiếp xúc nhiều.",
  ], S(420, 150, Ar(30, 34, 392, 34, "s"), T(210, 22, "tần số f tăng, bước sóng λ giảm", "t sm"),
      R(10, 50, 100, 34, "s f1"), T(60, 72, "sóng vô tuyến", "t sm"), R(110, 50, 80, 34, "s f2"), T(150, 72, "hồng ngoại", "t sm"),
      R(190, 50, 50, 34, "s a"), T(215, 72, "AS", "t sm b"), R(240, 50, 70, 34, "s f2"), T(275, 72, "tử ngoại", "t sm"),
      R(310, 50, 50, 34, "s f1"), T(335, 72, "tia X", "t sm"), R(360, 50, 50, 34, "s f2"), T(385, 72, "tia γ", "t sm"),
      T(190, 100, "760 nm", "t sm g"), T(240, 100, "380 nm", "t sm g"),
      T(215, 120, "AS: ánh sáng nhìn thấy (đỏ → tím)", "t sm a"), T(210, 142, "Trong chân không: c = 3·10⁸ m/s, λ = c/f", "t sm"),
      cap="Thang sóng điện từ"),
  [(r"Tính bước sóng, tần số sóng điện từ", r"$\lambda=\dfrac cf$, $c=3\cdot10^8$ m/s; so sánh $\lambda$ với thang sóng để xác định loại bức xạ.",
    [(r"Một đài phát thanh FM phát sóng có tần số 100 MHz; một lò vi sóng dùng sóng tần số 2,45 GHz. Tính bước sóng của mỗi sóng.", [
      r"Sóng FM: $\lambda=\dfrac{3\cdot10^8}{100\cdot10^6}=3\ \mathrm{m}$.",
      r"Vi sóng: $\lambda=\dfrac{3\cdot10^8}{2{,}45\cdot10^9}\approx0{,}122\ \mathrm{m}=12{,}2$ cm.",
      r"Vậy sóng FM có bước sóng 3 m, vi sóng có bước sóng khoảng 12,2 cm (đều thuộc vùng sóng vô tuyến)."]),
     (r"Một bức xạ có tần số $5\cdot10^{14}$ Hz. Nó thuộc vùng nào của thang sóng điện từ?", [
      r"$\lambda=\dfrac{3\cdot10^8}{5\cdot10^{14}}=6\cdot10^{-7}\ \mathrm{m}=600$ nm.",
      r"600 nm nằm trong khoảng 380 nm – 760 nm.",
      r"Vậy đó là ánh sáng nhìn thấy (màu cam – vàng)."])]),
  ]),
 U(r"Bài 12. Giao thoa sóng", [
   r"<b>Giao thoa</b> là hiện tượng hai sóng kết hợp gặp nhau, tạo nên những chỗ dao động được tăng cường (cực đại) và những chỗ bị triệt tiêu hoặc giảm bớt (cực tiểu) xen kẽ, cố định trong không gian. <b>Nguồn kết hợp</b>: dao động cùng phương, cùng tần số và có hiệu số pha không đổi theo thời gian. Giao thoa là đặc trưng của sóng.",
   r"<b>Giao thoa sóng mặt nước</b> (hai nguồn $S_1,S_2$ cùng pha): điểm M cách hai nguồn $d_1,d_2$ là <b>cực đại</b> khi $d_2-d_1=k\lambda$; là <b>cực tiểu</b> khi $d_2-d_1=\left(k+\dfrac12\right)\lambda$ ($k\in\mathbb Z$). Các vân là những đường hypebol nhận $S_1,S_2$ làm tiêu điểm; trên đoạn $S_1S_2$ hai cực đại (hoặc cực tiểu) liên tiếp cách nhau $\dfrac{\lambda}{2}$; đường trung trực là cực đại.",
   r"<b>Giao thoa ánh sáng</b> (thí nghiệm Young): ánh sáng đơn sắc qua hai khe hẹp $S_1,S_2$ cách nhau $a$, màn đặt cách hai khe $D$. Trên màn có vân sáng, vân tối xen kẽ, cách đều. <b>Khoảng vân</b> $i=\dfrac{\lambda D}{a}$. Vân sáng: $x_s=ki$; vân tối: $x_t=\left(k+\dfrac12\right)i$. Thí nghiệm này chứng tỏ ánh sáng có tính chất sóng.",
   r"Lưu ý: trong công thức $i=\dfrac{\lambda D}{a}$ đổi tất cả về mét; $\lambda$ cỡ $10^{-7}$ m, $a$ cỡ mm, $D$ cỡ m. Khoảng cách giữa $n$ vân sáng liên tiếp là $(n-1)i$.",
  ], S(420, 200, C(50, 100, 4, "fa"), T(46, 92, "S", "t it", "end"), L(54, 98, 120, 85, "s thin"), L(54, 102, 120, 115, "s thin"),
      L(120, 20, 120, 82, "s"), L(120, 88, 120, 112, "s"), L(120, 118, 120, 170, "s"),
      T(126, 80, "S₁", "t sm it", "start"), T(126, 132, "S₂", "t sm it", "start"), Ar(108, 100, 108, 86, "s thin"), Ar(108, 100, 108, 114, "s thin"), T(102, 104, "a", "t it", "end"),
      L(360, 20, 360, 170, "s"), L(120, 85, 360, 50, "s a"), L(120, 115, 360, 50, "s a"), T(240, 58, r"$d_1$", "t sm it"), T(250, 96, r"$d_2$", "t sm it"),
      *[L(361, y, 369, y, "s a") for y in (50, 75, 100, 125, 150)], T(374, 104, "O", "t sm it", "start"), T(374, 54, "M", "t sm it", "start"),
      L(122, 100, 358, 100, "s d"), Ar(348, 100, 348, 52, "s thin"), T(342, 80, "x", "t it", "end"),
      Ar(240, 182, 360, 182, "s"), Ar(240, 182, 120, 182, "s"), T(240, 176, "D", "t it"),
      cap="Thí nghiệm Young: vân sáng tại M khi x = ki, khoảng vân i = λD/a"),
  [(r"Cực đại, cực tiểu giao thoa sóng nước", r"Tính $\lambda=\dfrac vf$; xét $\dfrac{d_2-d_1}{\lambda}$: nguyên → cực đại, bán nguyên → cực tiểu. Số cực đại trên $S_1S_2$: số giá trị nguyên $k$ thoả $-S_1S_2&lt;k\lambda&lt;S_1S_2$.",
    [(r"Hai nguồn kết hợp cùng pha $S_1,S_2$ trên mặt nước cách nhau 10 cm, dao động với tần số 20 Hz; tốc độ sóng 60 cm/s. (a) Điểm M cách $S_1$, $S_2$ lần lượt 12 cm và 18 cm dao động thế nào? (b) Có bao nhiêu cực đại trên đoạn $S_1S_2$?", [
      r"$\lambda=\dfrac{60}{20}=3$ cm.",
      r"(a) $d_2-d_1=18-12=6\ \mathrm{cm}=2\lambda$ ⇒ M là cực đại bậc 2.",
      r"(b) $-10&lt;3k&lt;10$ ⇒ $-3{,}33&lt;k&lt;3{,}33$ ⇒ $k=-3,\dots,3$: 7 giá trị.",
      r"Vậy M dao động với biên độ cực đại (bậc 2) và trên $S_1S_2$ có 7 cực đại."])]),
   (r"Giao thoa ánh sáng – khoảng vân", r"$i=\dfrac{\lambda D}{a}$ ⇒ $\lambda=\dfrac{ia}{D}$; $n$ vân sáng liên tiếp cách nhau $(n-1)i$.",
    [(r"Trong thí nghiệm Young, hai khe cách nhau 0,5 mm, màn cách hai khe 2 m. Khoảng cách giữa 6 vân sáng liên tiếp đo được 12 mm. Tính bước sóng ánh sáng và vị trí vân tối thứ 2 (tính từ vân trung tâm).", [
      r"6 vân sáng liên tiếp ⇒ $5i=12$ mm ⇒ $i=2{,}4$ mm.",
      r"$\lambda=\dfrac{ia}{D}=\dfrac{2{,}4\cdot10^{-3}\cdot0{,}5\cdot10^{-3}}{2}=6\cdot10^{-7}\ \mathrm{m}=0{,}6\ \mu\mathrm{m}$.",
      r"Vân tối thứ 2 ứng với $k=1$: $x=1{,}5i=3{,}6$ mm.",
      r"Vậy $\lambda=0{,}6\ \mu$m và vân tối thứ 2 cách vân trung tâm 3,6 mm."])]),
  ]),
 U(r"Bài 13. Sóng dừng", [
   r"<b>Sóng phản xạ</b>: khi sóng gặp vật cản thì bị phản xạ, có cùng tần số và bước sóng với sóng tới. Nếu vật cản cố định, sóng phản xạ <b>ngược pha</b> với sóng tới tại điểm phản xạ; nếu đầu tự do, sóng phản xạ cùng pha với sóng tới.",
   r"<b>Sóng dừng</b> là sóng tạo bởi sự giao thoa của sóng tới và sóng phản xạ trên cùng một phương, trong đó có những điểm luôn đứng yên (<b>nút</b>) và những điểm dao động với biên độ cực đại (<b>bụng</b>) xen kẽ, cố định. Khoảng cách giữa hai nút (hoặc hai bụng) liên tiếp là $\dfrac{\lambda}{2}$; giữa nút và bụng liền kề là $\dfrac{\lambda}{4}$.",
   r"<b>Điều kiện có sóng dừng</b>: dây hai đầu cố định (hai đầu là nút): $l=k\dfrac{\lambda}{2}$ ($k=1,2,3\dots$ là số bụng, số nút là $k+1$). Dây một đầu cố định, một đầu tự do (đầu tự do là bụng): $l=(2k+1)\dfrac{\lambda}{4}$ ($k=0,1,2\dots$).",
   r"Các điểm trong cùng một bó sóng dao động cùng pha; hai bó liền kề dao động ngược pha. Khoảng thời gian giữa hai lần liên tiếp dây duỗi thẳng là $\dfrac T2$. Ứng dụng: đo tốc độ truyền sóng $v=\lambda f$; nhạc cụ dây (đàn) và nhạc cụ hơi (sáo) phát âm nhờ sóng dừng.",
  ], S(420, 165, wall(40, 50, 110), L(380, 50, 380, 110, "s"), *[L(380, y, 387, y - 7, "s thin") for y in (60, 72, 84, 96, 108)],
      L(40, 80, 380, 80, "s g"), _standing(),
      *[D(40 + 340 / 3 * i, 80) for i in range(4)], *[T(40 + 340 / 3 * i + (8 if i == 0 else -8 if i == 3 else 0), 102, "N", "t sm", "start" if i == 0 else "end" if i == 3 else "middle") for i in range(4)],
      *[T(40 + 340 / 6 * (2 * i + 1), 42, "B", "t sm a") for i in range(3)],
      Ar(96.7, 128, 153.3, 128, "s"), Ar(96.7, 128, 40, 128, "s"), T(96.7, 122, "λ/2", "t sm it"),
      T(250, 150, "Dây hai đầu cố định: l = kλ/2 (ở đây k = 3)", "t sm"), cap="Sóng dừng trên dây hai đầu cố định với 3 bụng (B) và 4 nút (N)"),
  [(r"Sóng dừng trên dây hai đầu cố định", r"$l=k\dfrac{\lambda}{2}$ ($k$ = số bụng) ⇒ $\lambda=\dfrac{2l}{k}$, $v=\lambda f$.",
    [(r"Một sợi dây dài 1,2 m hai đầu cố định, có sóng dừng với 4 bụng sóng; tần số 100 Hz. Tính bước sóng và tốc độ truyền sóng trên dây.", [
      r"$l=4\cdot\dfrac{\lambda}{2}=2\lambda$ ⇒ $\lambda=\dfrac{1{,}2}{2}=0{,}6$ m.",
      r"$v=\lambda f=0{,}6\cdot100=60\ \mathrm{m/s}$.",
      r"Vậy $\lambda=0{,}6$ m, $v=60$ m/s (trên dây có 5 nút)."])]),
   (r"Sóng dừng một đầu tự do", r"$l=(2k+1)\dfrac{\lambda}{4}$ ⇒ $f=(2k+1)\dfrac{v}{4l}$; tần số nhỏ nhất ứng với $k=0$.",
    [(r"Một sợi dây dài 0,5 m, đầu trên cố định, đầu dưới tự do. Tốc độ truyền sóng 40 m/s. Tìm tần số nhỏ nhất tạo được sóng dừng trên dây và tần số kế tiếp.", [
      r"$f=(2k+1)\dfrac{v}{4l}=(2k+1)\dfrac{40}{2}=(2k+1)\cdot20$ Hz.",
      r"$k=0$: $f_{min}=20$ Hz; $k=1$: $f=60$ Hz.",
      r"Vậy tần số nhỏ nhất là 20 Hz, tần số kế tiếp là 60 Hz."])]),
  ]),
 U(r"Bài 14. Bài tập về sóng", [
   r"<b>Bước 1</b>: xác định loại bài (mô tả sóng, độ lệch pha, giao thoa, sóng dừng, sóng điện từ). <b>Bước 2</b>: tóm tắt, đổi đơn vị về SI. <b>Bước 3</b>: chọn công thức phù hợp; <b>bước 4</b>: biện luận (giá trị $k$ nguyên, điều kiện vật lí).",
   r"Các công thức cốt lõi: $v=\lambda f=\dfrac{\lambda}{T}$; $\Delta\varphi=\dfrac{2\pi d}{\lambda}$; phương trình sóng tại M cách nguồn $d$ (nguồn $u_O=A\cos\omega t$): $u_M=A\cos\left(\omega t-\dfrac{2\pi d}{\lambda}\right)$.",
   r"Giao thoa: cực đại $d_2-d_1=k\lambda$, cực tiểu $d_2-d_1=\left(k+\dfrac12\right)\lambda$ (nguồn cùng pha); Young $i=\dfrac{\lambda D}{a}$. Sóng dừng: hai đầu cố định $l=k\dfrac{\lambda}{2}$; một đầu tự do $l=(2k+1)\dfrac{\lambda}{4}$.",
   r"Lỗi hay gặp: nhầm số đỉnh sóng với số bước sóng; quên đổi mm, µm, nm sang m; đếm số bụng thành số nút; dùng $c$ cho sóng cơ.",
  ], S(420, 175, table(10, 8, [["Nội dung", "Công thức"], ["Tốc độ truyền sóng", "v = λf = λ/T"], ["Độ lệch pha", "Δφ = 2πd/λ"],
      ["Cực đại / cực tiểu", "d₂ − d₁ = kλ  /  (k + ½)λ"], ["Khoảng vân (Young)", "i = λD/a"], ["Sóng dừng 2 đầu cố định", "l = kλ/2"], ["Sóng dừng 1 đầu tự do", "l = (2k + 1)λ/4"]], [170, 230], 23),
      cap="Bảng tóm tắt công thức chương Sóng"),
  [(r"Phương trình sóng", r"Nguồn $u_O=A\cos\omega t$ ⇒ $u_M=A\cos\left(\omega t-\dfrac{2\pi d}{\lambda}\right)$; đọc $\omega$ và hệ số của $d$ (hay $x$) để tìm $f$, $\lambda$, $v$.",
    [(r"Sóng truyền dọc trục Ox có phương trình $u=5\cos(20\pi t-0{,}5\pi x)$ (u tính bằng cm, x tính bằng m, t tính bằng s). Tìm tần số, bước sóng và tốc độ truyền sóng.", [
      r"$\omega=20\pi$ rad/s ⇒ $f=10$ Hz.",
      r"$\dfrac{2\pi}{\lambda}=0{,}5\pi$ ⇒ $\lambda=4$ m.",
      r"$v=\lambda f=4\cdot10=40\ \mathrm{m/s}$.",
      r"Vậy $f=10$ Hz, $\lambda=4$ m, $v=40$ m/s."])]),
   (r"Bài tổng hợp sóng dừng – tần số", r"Hai tần số liên tiếp tạo sóng dừng trên dây hai đầu cố định chênh nhau $\Delta f=\dfrac{v}{2l}$ (bằng tần số nhỏ nhất).",
    [(r"Một dây đàn dài 0,8 m, hai đầu cố định. Hai tần số liên tiếp tạo sóng dừng là 300 Hz và 375 Hz. Tính tần số nhỏ nhất và tốc độ truyền sóng trên dây.", [
      r"$f_k=k\dfrac{v}{2l}$ ⇒ hai tần số liên tiếp chênh nhau $\dfrac{v}{2l}=375-300=75$ Hz.",
      r"Tần số nhỏ nhất ($k=1$): $f_1=75$ Hz.",
      r"$v=2l\cdot75=2\cdot0{,}8\cdot75=120\ \mathrm{m/s}$.",
      r"Vậy tần số nhỏ nhất 75 Hz, tốc độ truyền sóng 120 m/s."])]),
  ]),
 U(r"Bài 15. Thực hành: Đo tốc độ truyền âm", [
   r"<b>Nguyên tắc</b>: dùng sóng dừng trong cột không khí. Ống có một đầu kín (pít-tông), một đầu hở đặt loa nối máy phát tần số $f$. Khi chiều dài cột khí $l=(2k+1)\dfrac{\lambda}{4}$ thì có sóng dừng: đầu kín là nút, đầu hở là bụng, âm nghe được <b>to nhất</b> (cộng hưởng).",
   r"<b>Cách đo</b>: giữ $f$ không đổi, dịch chuyển pít-tông từ miệng ống vào trong; ghi vị trí $l_1$ nghe âm to nhất lần đầu, $l_2$ lần thứ hai. Hai vị trí cộng hưởng liên tiếp cách nhau $\dfrac{\lambda}{2}$: $l_2-l_1=\dfrac{\lambda}{2}$ ⇒ $v=\lambda f=2f(l_2-l_1)$.",
   r"Cách này loại được sai số do bụng sóng thực tế nằm hơi ra ngoài miệng ống. Đo lặp lại với vài tần số khác nhau, lấy trung bình và tính sai số: $\delta v=\delta f+\delta(l_2-l_1)$.",
   r"Tốc độ âm trong không khí ở 20 °C khoảng 343 m/s; nhiệt độ càng cao thì âm truyền càng nhanh.",
  ], S(420, 160, R(80, 45, 300, 50, "s"), R(80, 46, 300, 48, "s f2"), R(270, 46, 12, 48, "s f1"), L(282, 70, 405, 70, "s"),
      P([(48, 58), (62, 50), (62, 90), (48, 82)], "s f1"), R(38, 60, 10, 20, "s f1"), T(50, 112, "loa", "t sm"),
      P([(80 + 190 * i / 80, 70 - 18 * math.cos(2 * math.pi * (190 * i / 80) / (760 / 3))) for i in range(81)], "s a", False),
      P([(80 + 190 * i / 80, 70 + 18 * math.cos(2 * math.pi * (190 * i / 80) / (760 / 3))) for i in range(81)], "s a", False),
      T(84, 38, "bụng", "t sm", "start"), T(268, 38, "nút", "t sm", "end"), T(330, 112, "pít-tông", "t sm"),
      Ar(175, 112, 270, 112, "s"), Ar(175, 112, 80, 112, "s"), T(175, 126, "l₂ = 3λ/4", "t sm it"),
      T(210, 150, "Hai lần cộng hưởng liên tiếp: l₂ − l₁ = λ/2", "t sm a"), cap="Ống cộng hưởng đo tốc độ truyền âm"),
  [(r"Tính tốc độ truyền âm từ ống cộng hưởng", r"$\lambda=2(l_2-l_1)$, $v=\lambda f$; có thể kiểm tra $l_1\approx\dfrac{\lambda}{4}$.",
    [(r"Với tần số 500 Hz, hai vị trí pít-tông cho âm to nhất liên tiếp là $l_1=16{,}5$ cm và $l_2=50{,}5$ cm. Tính tốc độ truyền âm trong không khí.", [
      r"$l_2-l_1=34$ cm $=\dfrac{\lambda}{2}$ ⇒ $\lambda=68$ cm $=0{,}68$ m.",
      r"$v=\lambda f=0{,}68\cdot500=340\ \mathrm{m/s}$.",
      r"Kiểm tra: $\dfrac{\lambda}{4}=17$ cm, gần với $l_1=16{,}5$ cm.",
      r"Vậy tốc độ truyền âm đo được là 340 m/s."])]),
   (r"Tính sai số tốc độ âm", r"$v=2f\,\Delta l$ ⇒ $\delta v=\delta f+\delta(\Delta l)$; $\Delta v=\overline v\cdot\delta v$.",
    [(r"Đo được $f=500\pm5$ Hz và $l_2-l_1=34{,}0\pm0{,}5$ cm. Viết kết quả đo tốc độ âm.", [
      r"$\overline v=2\cdot500\cdot0{,}340=340$ m/s.",
      r"$\delta v=\dfrac{5}{500}+\dfrac{0{,}5}{34}\approx0{,}010+0{,}015=0{,}025$.",
      r"$\Delta v=340\cdot0{,}025\approx9$ m/s.",
      r"Vậy $v=340\pm9$ m/s."])]),
  ]),
 ]))

# ======================= CHƯƠNG III. ĐIỆN TRƯỜNG =======================
def _radial(cx, cy, out=True):
    s = ""
    for i in range(8):
        a = math.radians(45 * i + 22.5); c, d = math.cos(a), math.sin(a)
        s += Ar(cx + 15 * c, cy + 15 * d, cx + 58 * c, cy + 58 * d, "s a") if out else Ar(cx + 58 * c, cy + 58 * d, cx + 15 * c, cy + 15 * d, "s a")
    return s

def capv(x, y, h=12):
    """Kí hiệu tụ điện trên dây ngang tại (x, y)."""
    return L(x - 4, y - h, x - 4, y + h, "s") + L(x + 4, y - h, x + 4, y + h, "s")

G11.append(CH(r"Chương III. Điện trường", [
  r"Định luật Coulomb: $F=k\dfrac{|q_1q_2|}{\varepsilon r^2}$, $k=9\cdot10^9\ \mathrm{N\,m^2/C^2}$; cùng dấu đẩy, trái dấu hút.",
  r"Cường độ điện trường $\vec E=\dfrac{\vec F}{q}$; điện tích điểm: $E=k\dfrac{|Q|}{\varepsilon r^2}$; nguyên lí chồng chất $\vec E=\vec E_1+\vec E_2+\dots$",
  r"Điện trường đều giữa hai bản phẳng: $E=\dfrac Ud$; công lực điện $A_{MN}=qEd=qU_{MN}$, không phụ thuộc hình dạng đường đi.",
  r"Điện thế $V_M=\dfrac{A_{M\infty}}{q}$; hiệu điện thế $U_{MN}=V_M-V_N$. Tụ điện: $C=\dfrac QU$, năng lượng $W=\dfrac12CU^2$.",
 ], [
 U(r"Bài 16. Lực tương tác giữa hai điện tích", [
   r"Có hai loại điện tích: <b>dương</b> và <b>âm</b>. Các điện tích cùng dấu thì đẩy nhau, trái dấu thì hút nhau. Điện tích của mọi vật là bội số nguyên của <b>điện tích nguyên tố</b> $e=1{,}6\cdot10^{-19}$ C: $q=\pm ne$. Trong hệ cô lập về điện, tổng đại số các điện tích không đổi (bảo toàn điện tích).",
   r"<b>Định luật Coulomb</b>: lực tương tác giữa hai điện tích điểm đứng yên trong chân không có phương trùng với đường thẳng nối hai điện tích, độ lớn tỉ lệ thuận với tích độ lớn hai điện tích và tỉ lệ nghịch với bình phương khoảng cách: $F=k\dfrac{|q_1q_2|}{r^2}$, $k=9\cdot10^9\ \mathrm{N\,m^2/C^2}$.",
   r"Trong điện môi đồng chất có hằng số điện môi $\varepsilon$: $F=k\dfrac{|q_1q_2|}{\varepsilon r^2}$ (lực giảm $\varepsilon$ lần). Chân không $\varepsilon=1$; không khí $\varepsilon\approx1$; dầu hoả $\varepsilon\approx2$; nước $\varepsilon\approx81$.",
   r"Hai lực mà hai điện tích tác dụng lên nhau là cặp lực – phản lực (cùng độ lớn, ngược chiều). Khi nhiều điện tích cùng tác dụng lên $q_0$: lực tổng hợp $\vec F=\vec F_1+\vec F_2+\dots$ (cộng vectơ). Đổi đơn vị: $1\ \mu\mathrm C=10^{-6}$ C, $1$ nC $=10^{-9}$ C.",
  ], S(420, 200, charge(130, 45, "+"), charge(290, 45, "−"), Ar(142, 45, 192, 45), Ar(278, 45, 228, 45), T(167, 34, r"$\vec F_{21}$", "t sm it"), T(253, 34, r"$\vec F_{12}$", "t sm it"), T(360, 49, "hút nhau", "t sm a", "start"),
      charge(130, 110, "+"), charge(290, 110, "+"), Ar(118, 110, 68, 110), Ar(302, 110, 352, 110), T(93, 99, r"$\vec F_{21}$", "t sm it"), T(327, 99, r"$\vec F_{12}$", "t sm it"), T(366, 114, "đẩy nhau", "t sm a", "start"),
      L(130, 128, 130, 152, "s g"), L(290, 128, 290, 152, "s g"), Ar(210, 145, 290, 145, "s"), Ar(210, 145, 130, 145, "s"), T(210, 139, "r", "t it"),
      T(210, 182, r"$F=k\dfrac{|q_1q_2|}{\varepsilon r^2}$", "t"), cap="Lực Coulomb: trái dấu hút, cùng dấu đẩy"),
  [(r"Tính lực Coulomb", r"Đổi điện tích ra C, khoảng cách ra m; $F=k\dfrac{|q_1q_2|}{\varepsilon r^2}$; xác định hút hay đẩy theo dấu.",
    [(r"Hai điện tích $q_1=2\ \mu$C và $q_2=-3\ \mu$C đặt cách nhau 30 cm trong chân không. Tính lực tương tác. Nếu đặt chúng trong dầu hoả ($\varepsilon=2$) với cùng khoảng cách thì lực bằng bao nhiêu?", [
      r"$F=9\cdot10^9\cdot\dfrac{2\cdot10^{-6}\cdot3\cdot10^{-6}}{0{,}3^2}=\dfrac{0{,}054}{0{,}09}=0{,}6\ \mathrm N$.",
      r"Hai điện tích trái dấu nên lực là lực hút.",
      r"Trong dầu hoả: $F'=\dfrac{F}{\varepsilon}=0{,}3$ N.",
      r"Vậy lực hút 0,6 N trong chân không và 0,3 N trong dầu hoả."])]),
   (r"Tổng hợp lực điện", r"Vẽ từng lực tác dụng lên $q_0$; cùng chiều thì cộng, ngược chiều thì trừ; vuông góc thì $F=\sqrt{F_1^2+F_2^2}$.",
    [(r"Đặt $q_1=+2\cdot10^{-8}$ C tại A và $q_2=-2\cdot10^{-8}$ C tại B, AB = 6 cm trong không khí. Tính lực điện tổng hợp tác dụng lên $q_0=+10^{-8}$ C đặt tại trung điểm O của AB.", [
      r"OA = OB = 3 cm = 0,03 m. $F_1=F_2=9\cdot10^9\cdot\dfrac{2\cdot10^{-8}\cdot10^{-8}}{0{,}03^2}=2\cdot10^{-3}$ N.",
      r"$q_1$ đẩy $q_0$ theo hướng từ A sang B; $q_2$ hút $q_0$ cũng theo hướng về B ⇒ hai lực cùng chiều.",
      r"$F=F_1+F_2=4\cdot10^{-3}$ N.",
      r"Vậy lực tổng hợp có độ lớn $4\cdot10^{-3}$ N, hướng từ O về B."])]),
  ]),
 U(r"Bài 17. Khái niệm điện trường", [
   r"<b>Điện trường</b> là một dạng vật chất bao quanh điện tích, gắn liền với điện tích và tác dụng lực điện lên các điện tích khác đặt trong nó. Hai điện tích tương tác với nhau thông qua điện trường.",
   r"<b>Cường độ điện trường</b> tại một điểm đặc trưng cho tác dụng lực của điện trường tại điểm đó: $\vec E=\dfrac{\vec F}{q}$, đơn vị V/m (hay N/C). Lực tác dụng lên điện tích $q$: $\vec F=q\vec E$ – cùng chiều $\vec E$ nếu $q&gt;0$, ngược chiều nếu $q&lt;0$.",
   r"<b>Điện trường của điện tích điểm</b> $Q$ tại điểm cách nó $r$: $E=k\dfrac{|Q|}{\varepsilon r^2}$; $\vec E$ hướng ra xa $Q$ nếu $Q&gt;0$, hướng về phía $Q$ nếu $Q&lt;0$. <b>Nguyên lí chồng chất</b>: $\vec E=\vec E_1+\vec E_2+\dots$",
   r"<b>Đường sức điện</b>: đường mà tiếp tuyến tại mỗi điểm trùng với giá của $\vec E$ tại điểm đó. Tính chất: qua mỗi điểm chỉ có một đường sức (các đường không cắt nhau); đường sức xuất phát từ điện tích dương, kết thúc ở điện tích âm (hoặc ở vô cực); nơi điện trường mạnh thì đường sức mau.",
  ], S(420, 195, charge(110, 95, "+", 13), _radial(110, 95, True), charge(310, 95, "−", 13), _radial(310, 95, False),
      T(110, 180, "Q &gt; 0: đường sức hướng ra", "t sm"), T(310, 180, "Q &lt; 0: đường sức hướng vào", "t sm"), cap="Đường sức điện của điện tích điểm dương và âm"),
  [(r"Cường độ điện trường của điện tích điểm", r"$E=k\dfrac{|Q|}{\varepsilon r^2}$; lực lên $q$: $F=|q|E$, chiều theo dấu của $q$.",
    [(r"Điện tích $Q=4\cdot10^{-8}$ C đặt trong không khí. Tính cường độ điện trường tại M cách Q 20 cm. Đặt tại M điện tích $q=-2\cdot10^{-9}$ C thì lực điện tác dụng lên q bằng bao nhiêu, hướng thế nào?", [
      r"$E=9\cdot10^9\cdot\dfrac{4\cdot10^{-8}}{0{,}2^2}=9000\ \mathrm{V/m}$, hướng ra xa Q (vì $Q&gt;0$).",
      r"$F=|q|E=2\cdot10^{-9}\cdot9000=1{,}8\cdot10^{-5}$ N.",
      r"$q&lt;0$ nên $\vec F$ ngược chiều $\vec E$, tức hướng về phía Q.",
      r"Vậy $E=9000$ V/m và lực tác dụng lên q là $1{,}8\cdot10^{-5}$ N, hướng về Q."])]),
   (r"Chồng chất điện trường", r"Tính $E_1$, $E_2$; xác định chiều từng vectơ; cộng vectơ.",
    [(r"Hai điện tích $q_1=+4\cdot10^{-9}$ C tại A và $q_2=-4\cdot10^{-9}$ C tại B, AB = 10 cm trong không khí. Tính cường độ điện trường tại trung điểm M của AB.", [
      r"MA = MB = 0,05 m: $E_1=E_2=9\cdot10^9\cdot\dfrac{4\cdot10^{-9}}{0{,}05^2}=14400$ V/m.",
      r"$\vec E_1$ hướng ra xa A (về phía B); $\vec E_2$ hướng về $q_2$ (về phía B) ⇒ cùng chiều.",
      r"$E=E_1+E_2=28800$ V/m.",
      r"Vậy $E=2{,}88\cdot10^4$ V/m, hướng từ M về B."])]),
  ]),
 U(r"Bài 18. Điện trường đều", [
   r"<b>Điện trường đều</b> là điện trường mà vectơ cường độ điện trường tại mọi điểm có cùng phương, chiều và độ lớn; đường sức là những đường thẳng song song, cách đều. Điện trường giữa hai bản kim loại phẳng, song song, đủ rộng, tích điện trái dấu và bằng nhau là điện trường đều (trừ vùng gần mép).",
   r"Liên hệ giữa cường độ điện trường và hiệu điện thế giữa hai bản cách nhau $d$: $E=\dfrac Ud$ (V/m). Đường sức hướng từ bản dương sang bản âm.",
   r"<b>Chuyển động của điện tích trong điện trường đều</b>: lực $\vec F=q\vec E$ không đổi ⇒ gia tốc $a=\dfrac{|q|E}{m}$ không đổi. Nếu $\vec v_0$ song song với đường sức: chuyển động thẳng biến đổi đều. Nếu $\vec v_0$ vuông góc với đường sức: quỹ đạo là một phần parabol, giống chuyển động ném ngang: $x=v_0t$, $y=\dfrac12at^2=\dfrac{|q|E}{2mv_0^2}x^2$.",
   r"Với electron: $|q|=e=1{,}6\cdot10^{-19}$ C, $m_e=9{,}1\cdot10^{-31}$ kg; trọng lực rất nhỏ so với lực điện nên bỏ qua. Ứng dụng: ống phóng điện tử, máy lọc bụi tĩnh điện, sơn tĩnh điện, máy in phun.",
  ], S(420, 180, L(60, 30, 300, 30, "s"), L(60, 150, 300, 150, "s"), *[T(60 + 30 * i, 22, "+", "t sm b") for i in range(9)], *[T(60 + 30 * i, 168, "−", "t sm b") for i in range(9)],
      *[Ar(90 + 38 * i, 34, 90 + 38 * i, 146, "s thin") for i in range(6)],
      P([(30, 95), (60, 95)] + [(60 + 240 * j / 40, 95 - 55 * (j / 40) ** 2) for j in range(1, 41)], "s a", False), D(30, 95, "dot a"), T(30, 86, "e", "t it a"), Ar(30, 110, 60, 110, "s"), T(68, 114, r"$\vec v_0$", "t sm it", "start"),
      T(261, 128, r"$\vec E$", "t it"), Ar(330, 90, 330, 32, "s thin"), Ar(330, 90, 330, 148, "s thin"), T(340, 94, "d", "t it", "start"),
      T(384, 70, "E = U/d", "t sm a"), T(384, 120, "a = |q|E/m", "t sm"), cap="Điện trường đều giữa hai bản phẳng; electron bay vào bị lệch về phía bản dương theo quỹ đạo parabol"),
  [(r"Cường độ điện trường đều, lực và gia tốc", r"$E=\dfrac Ud$; $F=|q|E$; $a=\dfrac Fm$.",
    [(r"Hai bản kim loại phẳng song song cách nhau 2 cm, hiệu điện thế 200 V. Tính cường độ điện trường giữa hai bản, lực điện và gia tốc của một electron trong đó.", [
      r"$E=\dfrac{200}{0{,}02}=10^4\ \mathrm{V/m}$.",
      r"$F=eE=1{,}6\cdot10^{-19}\cdot10^4=1{,}6\cdot10^{-15}$ N.",
      r"$a=\dfrac{F}{m_e}=\dfrac{1{,}6\cdot10^{-15}}{9{,}1\cdot10^{-31}}\approx1{,}76\cdot10^{15}\ \mathrm{m/s^2}$.",
      r"Vậy $E=10^4$ V/m, $F=1{,}6\cdot10^{-15}$ N, $a\approx1{,}76\cdot10^{15}\ \mathrm{m/s^2}$ (hướng về bản dương)."])]),
   (r"Độ lệch của electron bay vuông góc đường sức", r"Thời gian bay giữa hai bản $t=\dfrac{l}{v_0}$; độ lệch $y=\dfrac12at^2$.",
    [(r"Một electron bay vào điện trường đều $E=10^4$ V/m với vận tốc $v_0=2\cdot10^7$ m/s vuông góc với đường sức. Chiều dài hai bản là 5 cm. Tính độ lệch của electron khi ra khỏi hai bản.", [
      r"$t=\dfrac{0{,}05}{2\cdot10^7}=2{,}5\cdot10^{-9}$ s; $a\approx1{,}76\cdot10^{15}\ \mathrm{m/s^2}$.",
      r"$y=\dfrac12at^2=\dfrac12\cdot1{,}76\cdot10^{15}\cdot(2{,}5\cdot10^{-9})^2\approx5{,}5\cdot10^{-3}$ m.",
      r"Vậy electron lệch khoảng 5,5 mm về phía bản dương."])]),
  ]),
 U(r"Bài 19. Thế năng điện", [
   r"<b>Công của lực điện</b> khi điện tích $q$ dịch chuyển từ M đến N trong điện trường đều: $A_{MN}=qEd$, trong đó $d$ là hình chiếu của đoạn MN lên phương đường sức ($d&gt;0$ nếu hình chiếu cùng chiều đường sức, $d&lt;0$ nếu ngược chiều). Nếu MN hợp với đường sức góc $\alpha$: $d=MN\cos\alpha$.",
   r"Công của lực điện <b>không phụ thuộc hình dạng đường đi</b>, chỉ phụ thuộc vị trí điểm đầu và điểm cuối ⇒ lực điện là lực thế; trên đường cong kín, công bằng 0.",
   r"<b>Thế năng điện</b> của $q$ tại M đặc trưng cho khả năng sinh công của điện trường khi đặt $q$ tại M, bằng công của lực điện khi dịch chuyển $q$ từ M đến điểm mốc (thường chọn ở vô cực hoặc bản âm): $W_M=A_{M\infty}$. Trong điện trường đều, mốc ở bản âm: $W_M=qEd_M$ ($d_M$ là khoảng cách từ M đến bản âm). Thế năng tỉ lệ với $q$.",
   r"Liên hệ: $A_{MN}=W_M-W_N$ – lực điện sinh công dương thì thế năng điện giảm. Kết hợp định lí động năng: $A_{MN}=W_{đN}-W_{đM}$.",
  ], S(420, 190, *[Ar(40, y, 340, y, "s thin") for y in (25, 65, 105, 145)], T(352, 69, r"$\vec E$", "t it", "start"),
      D(80, 125, "dot a"), D(290, 45, "dot a"), T(72, 129, "M", "t it", "end"), T(298, 40, "N", "t it", "start"),
      P([(80, 125), (110, 95), (160, 110), (210, 70), (250, 80), (290, 45)], "s a", False), L(80, 125, 290, 45, "s d"),
      L(290, 45, 290, 168, "s d"), L(80, 125, 80, 168, "s d"), D(290, 125), T(298, 138, "H", "t sm it", "start"),
      Ar(185, 168, 290, 168, "s"), Ar(185, 168, 80, 168, "s"), T(185, 184, "d = MH (hình chiếu lên đường sức)", "t sm"),
      T(385, 120, "A = qEd", "t sm a"), cap="Công lực điện chỉ phụ thuộc hình chiếu d của MN lên đường sức"),
  [(r"Tính công của lực điện", r"Xác định $d$ (có dấu) rồi $A=qEd$; nhớ dấu của $q$.",
    [(r"Điện tích $q=4\cdot10^{-8}$ C dịch chuyển trong điện trường đều $E=2000$ V/m từ M đến N, MN = 10 cm và hợp với chiều đường sức góc $60^\circ$. Tính công của lực điện.", [
      r"$d=MN\cos60^\circ=0{,}1\cdot0{,}5=0{,}05$ m.",
      r"$A_{MN}=qEd=4\cdot10^{-8}\cdot2000\cdot0{,}05=4\cdot10^{-6}$ J.",
      r"Vậy lực điện sinh công $4\cdot10^{-6}$ J (công dương, thế năng của q giảm $4\cdot10^{-6}$ J)."])]),
   (r"Biến thiên thế năng điện", r"$A_{MN}=W_M-W_N$ ⇒ $\Delta W=W_N-W_M=-A_{MN}$.",
    [(r"Một electron dịch chuyển 1 cm cùng chiều đường sức trong điện trường đều $E=1000$ V/m. Tính công của lực điện và độ biến thiên thế năng điện của electron.", [
      r"$A=qEd=(-1{,}6\cdot10^{-19})\cdot1000\cdot0{,}01=-1{,}6\cdot10^{-18}$ J.",
      r"$\Delta W=-A=+1{,}6\cdot10^{-18}$ J.",
      r"Vậy lực điện sinh công âm $-1{,}6\cdot10^{-18}$ J và thế năng điện của electron tăng $1{,}6\cdot10^{-18}$ J."])]),
  ]),
 U(r"Bài 20. Điện thế", [
   r"<b>Điện thế</b> tại điểm M đặc trưng cho điện trường về khả năng tạo thế năng khi đặt điện tích $q$ tại đó: $V_M=\dfrac{W_M}{q}=\dfrac{A_{M\infty}}{q}$, đơn vị vôn (V). Điện thế không phụ thuộc $q$; thường chọn điện thế ở vô cực hoặc của mặt đất bằng 0.",
   r"<b>Hiệu điện thế</b> giữa M và N: $U_{MN}=V_M-V_N=\dfrac{A_{MN}}{q}$. Hiệu điện thế đặc trưng cho khả năng sinh công của điện trường khi điện tích dịch chuyển từ M đến N. $1\ \mathrm V=1\ \mathrm{J/C}$. Đo bằng vôn kế.",
   r"Trong điện trường đều: $U=Ed$ ($d$ là hình chiếu của MN lên đường sức) ⇒ $E=\dfrac Ud$. Theo chiều đường sức, điện thế <b>giảm</b>. Các điểm trên cùng mặt vuông góc với đường sức có cùng điện thế (mặt đẳng thế).",
   r"Điện tích $q$ được tăng tốc qua hiệu điện thế $U$ nhận động năng $W_đ=|q|U$. Đơn vị năng lượng electron-vôn: $1\ \mathrm{eV}=1{,}6\cdot10^{-19}$ J. Ứng dụng: súng điện tử, máy gia tốc, ống phát tia X; giải thích sét (hiệu điện thế giữa đám mây và mặt đất rất lớn).",
  ], S(420, 180, *[Ar(40, y, 385, y, "s thin") for y in (40, 80, 120)], T(395, 84, r"$\vec E$", "t it", "start"),
      *[L(80 + 90 * i, 22, 80 + 90 * i, 138, "s d") for i in range(4)], *[T(80 + 90 * i, 156, "V = %d V" % (30 - 10 * i), "t sm a") for i in range(4)],
      D(80, 100, "dot a"), T(74, 96, "M", "t sm it", "end"), D(260, 60, "dot a"), T(266, 56, "N", "t sm it", "start"),
      T(210, 176, "Điện thế giảm theo chiều đường sức; U = Ed", "t sm"), cap="Các mặt đẳng thế (nét đứt) vuông góc với đường sức; U_MN = 30 − 10 = 20 V"),
  [(r"Hiệu điện thế và công", r"$U_{MN}=\dfrac{A_{MN}}{q}$, $V_M=U_{MN}+V_N$; $A_{MN}=qU_{MN}$.",
    [(r"Điện tích $q=2\cdot10^{-9}$ C dịch chuyển từ M đến N, lực điện sinh công $6\cdot10^{-7}$ J. Tính $U_{MN}$. Biết điện thế tại N là 100 V, tính điện thế tại M.", [
      r"$U_{MN}=\dfrac{6\cdot10^{-7}}{2\cdot10^{-9}}=300$ V.",
      r"$V_M=U_{MN}+V_N=300+100=400$ V.",
      r"Vậy $U_{MN}=300$ V và $V_M=400$ V."])]),
   (r"Tăng tốc electron bằng hiệu điện thế", r"$W_đ=eU$ (electron xuất phát từ nghỉ) ⇒ $v=\sqrt{\dfrac{2eU}{m_e}}$.",
    [(r"Một electron được tăng tốc từ trạng thái nghỉ qua hiệu điện thế 100 V. Tính động năng (theo J và eV) và tốc độ cuối của electron.", [
      r"$W_đ=eU=1{,}6\cdot10^{-19}\cdot100=1{,}6\cdot10^{-17}$ J = 100 eV.",
      r"$v=\sqrt{\dfrac{2\cdot1{,}6\cdot10^{-17}}{9{,}1\cdot10^{-31}}}\approx5{,}93\cdot10^6$ m/s.",
      r"Vậy động năng là 100 eV ($1{,}6\cdot10^{-17}$ J), tốc độ khoảng $5{,}9\cdot10^6$ m/s."])]),
  ]),
 U(r"Bài 21. Tụ điện", [
   r"<b>Tụ điện</b> là hệ hai vật dẫn đặt gần nhau và ngăn cách bằng lớp cách điện (điện môi); dùng để tích và phóng điện. Tụ điện phẳng gồm hai bản kim loại phẳng song song. Khi nối hai bản với nguồn, hai bản tích điện bằng nhau, trái dấu; điện tích của tụ là điện tích $Q$ trên bản dương.",
   r"<b>Điện dung</b> đặc trưng cho khả năng tích điện của tụ ở một hiệu điện thế: $C=\dfrac QU$, đơn vị fara (F); thường dùng $1\ \mu\mathrm F=10^{-6}$ F, $1$ nF $=10^{-9}$ F, $1$ pF $=10^{-12}$ F. Trên vỏ tụ ghi điện dung và hiệu điện thế giới hạn; vượt quá giới hạn thì điện môi bị đánh thủng.",
   r"<b>Ghép tụ</b>: <i>song song</i> – hiệu điện thế như nhau, $Q=Q_1+Q_2$, $C=C_1+C_2$; <i>nối tiếp</i> – điện tích như nhau, $U=U_1+U_2$, $\dfrac1C=\dfrac1{C_1}+\dfrac1{C_2}$ (điện dung bộ nhỏ hơn từng tụ).",
   r"<b>Năng lượng của tụ</b> (năng lượng điện trường): $W=\dfrac12QU=\dfrac12CU^2=\dfrac{Q^2}{2C}$. Ứng dụng: đèn flash máy ảnh, máy khử rung tim, bộ lọc nguồn điện, màn hình cảm ứng điện dung, mạch tạo dao động.",
  ], S(420, 175, L(20, 50, 66, 50, "s"), capv(70, 50), L(74, 50, 136, 50, "s"), capv(140, 50), L(144, 50, 190, 50, "s"),
      T(70, 30, "C₁", "t sm it"), T(140, 30, "C₂", "t sm it"), T(105, 86, "nối tiếp: 1/C = 1/C₁ + 1/C₂", "t sm"),
      L(230, 55, 250, 55, "s"), L(250, 35, 250, 75, "s"), L(380, 35, 380, 75, "s"), L(380, 55, 400, 55, "s"),
      L(250, 35, 311, 35, "s"), capv(315, 35, 9), L(319, 35, 380, 35, "s"), L(250, 75, 311, 75, "s"), capv(315, 75, 9), L(319, 75, 380, 75, "s"),
      T(345, 26, "C₁", "t sm it", "start"), T(345, 94, "C₂", "t sm it", "start"), T(315, 116, "song song: C = C₁ + C₂", "t sm"),
      T(210, 150, r"$C=\dfrac{Q}{U}$", "t a", "end"), T(240, 150, r"$W=\dfrac12CU^2$", "t a", "start"), cap="Ghép tụ nối tiếp và song song"),
  [(r"Ghép tụ điện", r"Tính điện dung bộ; nối tiếp: $Q$ chung, $U_i=\dfrac{Q}{C_i}$; song song: $U$ chung, $Q_i=C_iU$.",
    [(r"Hai tụ $C_1=2\ \mu$F và $C_2=3\ \mu$F mắc nối tiếp vào hiệu điện thế 10 V. Tính điện dung bộ, điện tích và hiệu điện thế mỗi tụ.", [
      r"$C=\dfrac{C_1C_2}{C_1+C_2}=\dfrac{2\cdot3}{5}=1{,}2\ \mu$F.",
      r"$Q=CU=1{,}2\cdot10=12\ \mu$C $=Q_1=Q_2$.",
      r"$U_1=\dfrac{12}{2}=6$ V; $U_2=\dfrac{12}{3}=4$ V (tổng 10 V).",
      r"Vậy $C=1{,}2\ \mu$F, mỗi tụ có điện tích $12\ \mu$C, $U_1=6$ V, $U_2=4$ V."])]),
   (r"Năng lượng của tụ", r"$W=\dfrac12CU^2$; công suất trung bình khi phóng điện trong thời gian $t$: $P=\dfrac Wt$.",
    [(r"Tụ điện của đèn flash có điện dung $100\ \mu$F được nạp đến 300 V. Tính năng lượng tụ tích được. Nếu tụ phóng hết điện trong 1 ms thì công suất trung bình là bao nhiêu?", [
      r"$W=\dfrac12\cdot10^{-4}\cdot300^2=4{,}5$ J.",
      r"$P=\dfrac{4{,}5}{10^{-3}}=4500$ W.",
      r"Vậy tụ tích 4,5 J và công suất phóng trung bình 4500 W."])]),
  ]),
 ]))

# ======================= CHƯƠNG IV. DÒNG ĐIỆN, MẠCH ĐIỆN =======================
G11.append(CH(r"Chương IV. Dòng điện, mạch điện", [
  r"Cường độ dòng điện $I=\dfrac{\Delta q}{\Delta t}$; liên hệ với hạt mang điện $I=Snev$. Chiều quy ước: chiều dịch chuyển của điện tích dương.",
  r"Định luật Ôm cho đoạn mạch $I=\dfrac UR$; điện trở dây dẫn $R=\rho\dfrac lS$; nối tiếp $R=R_1+R_2$, song song $\dfrac1R=\dfrac1{R_1}+\dfrac1{R_2}$.",
  r"Nguồn điện: suất điện động $\mathcal E=\dfrac Aq$, điện trở trong $r$; $U=\mathcal E-Ir$; định luật Ôm toàn mạch $I=\dfrac{\mathcal E}{R+r}$.",
  r"Năng lượng điện $A=UIt$, công suất $P=UI=I^2R=\dfrac{U^2}{R}$; nhiệt lượng $Q=I^2Rt$; hiệu suất nguồn $H=\dfrac{U}{\mathcal E}$.",
 ], [
 U(r"Bài 22. Cường độ dòng điện", [
   r"<b>Dòng điện</b> là dòng chuyển dời có hướng của các hạt mang điện: electron tự do trong kim loại; ion dương và ion âm trong dung dịch điện phân; ion và electron trong chất khí. <b>Chiều quy ước</b> của dòng điện là chiều dịch chuyển của điện tích dương, ngược chiều dịch chuyển của electron.",
   r"<b>Cường độ dòng điện</b> đặc trưng cho tác dụng mạnh hay yếu của dòng điện, được đo bằng điện lượng dịch chuyển qua tiết diện thẳng của vật dẫn trong một đơn vị thời gian: $I=\dfrac{\Delta q}{\Delta t}$, đơn vị ampe (A), $1\ \mathrm A=1\ \mathrm{C/s}$. Dòng điện không đổi: $I=\dfrac qt$. Đo bằng ampe kế mắc nối tiếp; số electron qua tiết diện: $N=\dfrac{q}{e}$.",
   r"<b>Liên hệ với chuyển động của hạt mang điện</b>: vật dẫn tiết diện $S$, mật độ hạt mang điện $n$ (hạt/m³), mỗi hạt có điện tích $e$, tốc độ trôi (dịch chuyển có hướng) $v$: $I=Snev$.",
   r"Tốc độ trôi của electron trong dây kim loại rất nhỏ (cỡ $10^{-4}$ m/s), nhưng khi đóng công tắc đèn sáng gần như tức thì vì điện trường lan truyền trong dây với tốc độ gần bằng tốc độ ánh sáng, làm mọi electron trong mạch dịch chuyển gần như đồng thời.",
  ], S(420, 170, R(40, 62, 290, 50, "s f2", 4), E(330, 87, 10, 25, "s f1"), T(352, 92, "S", "t it", "start"),
      *[T(70 + 44 * i, 90, "−", "t b") for i in range(6)], *[Ar(84 + 44 * i, 102, 62 + 44 * i, 102, "s thin") for i in range(0, 6, 2)],
      Ar(140, 44, 240, 44, "s a"), T(190, 36, "I", "t it a"),
      T(190, 136, "electron dịch chuyển ngược chiều dòng điện", "t sm"), T(190, 160, "I = Δq/Δt = Snev", "t sm a"),
      cap="Dòng điện trong dây kim loại: electron trôi ngược chiều quy ước của dòng điện"),
  [(r"Điện lượng và số electron", r"$q=It$; $N=\dfrac{q}{e}$ với $e=1{,}6\cdot10^{-19}$ C.",
    [(r"Dòng điện không đổi 0,5 A chạy qua dây dẫn trong 1 phút. Tính điện lượng và số electron dịch chuyển qua tiết diện dây.", [
      r"$q=It=0{,}5\cdot60=30$ C.",
      r"$N=\dfrac{30}{1{,}6\cdot10^{-19}}=1{,}875\cdot10^{20}$ electron.",
      r"Vậy điện lượng 30 C, ứng với khoảng $1{,}88\cdot10^{20}$ electron."])]),
   (r"Tốc độ trôi của electron", r"$v=\dfrac{I}{Sne}$; đổi tiết diện ra m² ($1\ \mathrm{mm^2}=10^{-6}\ \mathrm{m^2}$).",
    [(r"Dây đồng tiết diện 1 mm² có dòng điện 1 A. Mật độ electron tự do của đồng $n=8{,}5\cdot10^{28}\ \mathrm{m^{-3}}$. Tính tốc độ trôi của electron.", [
      r"$v=\dfrac{1}{10^{-6}\cdot8{,}5\cdot10^{28}\cdot1{,}6\cdot10^{-19}}$.",
      r"$v=\dfrac{1}{1{,}36\cdot10^{4}}\approx7{,}4\cdot10^{-5}$ m/s.",
      r"Vậy electron trôi với tốc độ chỉ khoảng 0,074 mm/s."])]),
  ]),
 U(r"Bài 23. Điện trở. Định luật Ôm", [
   r"<b>Điện trở</b> đặc trưng cho mức độ cản trở dòng điện của vật dẫn: $R=\dfrac UI$, đơn vị ôm ($\Omega$). Nguyên nhân: các electron tự do khi chuyển động va chạm với các ion ở nút mạng tinh thể (dao động nhiệt) và chỗ mất trật tự của mạng.",
   r"<b>Định luật Ôm</b>: cường độ dòng điện qua đoạn mạch chỉ có điện trở tỉ lệ thuận với hiệu điện thế hai đầu và tỉ lệ nghịch với điện trở: $I=\dfrac UR$. <b>Đường đặc trưng vôn – ampe</b> của vật dẫn kim loại ở nhiệt độ không đổi là đường thẳng qua gốc; của đèn sợi đốt là đường cong (điện trở tăng khi dây tóc nóng lên).",
   r"<b>Điện trở của dây dẫn</b> đồng chất: $R=\rho\dfrac lS$, $\rho$ là điện trở suất ($\Omega\cdot$m), ví dụ đồng $1{,}7\cdot10^{-8}\ \Omega\cdot$m, nhôm $2{,}8\cdot10^{-8}\ \Omega\cdot$m. Điện trở suất kim loại tăng theo nhiệt độ: $\rho=\rho_0[1+\alpha(t-t_0)]$. Điện trở nhiệt: <b>NTC</b> (R giảm khi nhiệt độ tăng), <b>PTC</b> (R tăng khi nhiệt độ tăng) – dùng trong cảm biến nhiệt.",
   r"<b>Ghép điện trở</b>: nối tiếp – $I$ chung, $U=U_1+U_2$, $R=R_1+R_2$; song song – $U$ chung, $I=I_1+I_2$, $\dfrac1R=\dfrac1{R_1}+\dfrac1{R_2}$ (hai điện trở: $R=\dfrac{R_1R_2}{R_1+R_2}$).",
  ], (lambda g: S(420, 180, g.axes("U (V)", "I (A)"), L(g.ox, g.oy, g.X(6), g.Y(3.6), "s a"), L(g.ox, g.oy, g.X(6), g.Y(1.8), "s"),
      g.plot(lambda u: 1.5 * math.sqrt(u), 0, 6, "s d"), T(g.X(6) + 6, g.Y(3.6) + 4, "R₁", "t sm it", "start"), T(g.X(6) + 6, g.Y(1.8) + 4, "R₂", "t sm it", "start"),
      T(g.X(3) + 4, g.Y(3.2), "đèn sợi đốt", "t sm", "end"), T(395, 70, "R₁ &lt; R₂", "t sm a"),
      cap="Đường đặc trưng vôn – ampe: điện trở kim loại (đường thẳng) và đèn sợi đốt (đường cong)"))(Ax(50, 150, 48, 30, 0, 6.3, 0, 4)),
  [(r"Điện trở của dây dẫn", r"$R=\rho\dfrac lS$; đổi $S$ ra m²; nếu biết đường kính $d$: $S=\dfrac{\pi d^2}{4}$.",
    [(r"Tính điện trở của 100 m dây đồng tiết diện 1 mm², điện trở suất $1{,}7\cdot10^{-8}\ \Omega\cdot$m. Khi đặt vào hai đầu dây hiệu điện thế 3,4 V thì dòng điện bằng bao nhiêu?", [
      r"$R=1{,}7\cdot10^{-8}\cdot\dfrac{100}{10^{-6}}=1{,}7\ \Omega$.",
      r"$I=\dfrac UR=\dfrac{3{,}4}{1{,}7}=2$ A.",
      r"Vậy dây có điện trở 1,7 Ω và dòng điện qua dây là 2 A."])]),
   (r"Mạch điện hỗn hợp", r"Rút gọn từng cụm song song/nối tiếp → điện trở tương đương; tính $I$ mạch chính rồi phân dòng, phân áp.",
    [(r"Mạch gồm $R_1=4\ \Omega$ mắc nối tiếp với cụm ($R_2=6\ \Omega$ song song $R_3=12\ \Omega$), hiệu điện thế hai đầu mạch 16 V. Tính điện trở tương đương và cường độ dòng điện qua mỗi điện trở.", [
      r"$R_{23}=\dfrac{6\cdot12}{6+12}=4\ \Omega$; $R=R_1+R_{23}=8\ \Omega$.",
      r"$I=I_1=\dfrac{16}{8}=2$ A; $U_{23}=2\cdot4=8$ V.",
      r"$I_2=\dfrac86\approx1{,}33$ A; $I_3=\dfrac{8}{12}\approx0{,}67$ A (tổng 2 A).",
      r"Vậy $R=8\ \Omega$, $I_1=2$ A, $I_2\approx1{,}33$ A, $I_3\approx0{,}67$ A."])]),
  ]),
 U(r"Bài 24. Nguồn điện", [
   r"<b>Nguồn điện</b> là thiết bị duy trì hiệu điện thế giữa hai cực để duy trì dòng điện trong mạch: pin, acquy, pin mặt trời, máy phát điện. Bên trong nguồn, <b>lực lạ</b> (không phải lực điện, ví dụ lực hoá học) làm dịch chuyển các điện tích dương từ cực âm sang cực dương, ngược chiều lực điện.",
   r"<b>Suất điện động</b> $\mathcal E$ đặc trưng cho khả năng sinh công của nguồn, bằng thương số giữa công của lực lạ khi dịch chuyển điện tích dương $q$ bên trong nguồn và độ lớn điện tích đó: $\mathcal E=\dfrac Aq$ (V). Nguồn còn có <b>điện trở trong</b> $r$.",
   r"Khi mạch kín với điện trở ngoài $R$: <b>định luật Ôm toàn mạch</b> $I=\dfrac{\mathcal E}{R+r}$; hiệu điện thế mạch ngoài (giữa hai cực nguồn) $U=IR=\mathcal E-Ir$ – nhỏ hơn suất điện động. Mạch hở ($I=0$): $U=\mathcal E$ – vôn kế có điện trở rất lớn mắc vào hai cực đo gần đúng $\mathcal E$.",
   r"<b>Đoản mạch</b> ($R\approx0$): $I=\dfrac{\mathcal E}{r}$ rất lớn, gây nóng, cháy nổ – cần cầu chì, aptomat. Ghép nối tiếp các nguồn: $\mathcal E_b=\mathcal E_1+\mathcal E_2+\dots$, $r_b=r_1+r_2+\dots$",
  ], S(420, 185, L(80, 40, 207, 40, "s"), cell(210, 40), L(213, 40, 340, 40, "s"), T(198, 24, "+", "t sm b"), T(224, 24, "−", "t sm b"), T(210, 66, "E, r", "t it"),
      L(80, 40, 80, 140, "s"), L(340, 40, 340, 140, "s"), L(80, 140, 192, 140, "s"), res(210, 140), L(228, 140, 340, 140, "s"), T(210, 124, "R", "t it"),
      Ar(80, 75, 80, 105, "s a"), T(68, 94, "I", "t it a", "end"), Ar(340, 105, 340, 75, "s a"),
      T(210, 172, "I = E/(R + r) ;  U = E − Ir", "t sm a"), cap="Mạch điện kín gồm nguồn (E, r) và điện trở ngoài R"),
  [(r"Định luật Ôm toàn mạch", r"$I=\dfrac{\mathcal E}{R+r}$; $U=\mathcal E-Ir$; đoản mạch $I=\dfrac{\mathcal E}{r}$.",
    [(r"Nguồn điện có suất điện động 12 V, điện trở trong 1 Ω nối với điện trở 5 Ω. Tính cường độ dòng điện, hiệu điện thế hai cực nguồn và dòng điện khi bị đoản mạch.", [
      r"$I=\dfrac{12}{5+1}=2$ A.",
      r"$U=\mathcal E-Ir=12-2\cdot1=10$ V (hoặc $U=IR=10$ V).",
      r"Đoản mạch: $I=\dfrac{12}{1}=12$ A.",
      r"Vậy $I=2$ A, $U=10$ V; khi đoản mạch dòng điện lên tới 12 A."])]),
   (r"Tìm suất điện động và điện trở trong", r"Viết $\mathcal E=U_1+I_1r$ và $\mathcal E=U_2+I_2r$ cho hai trường hợp, giải hệ.",
    [(r"Khi mắc điện trở 4 Ω vào nguồn thì hiệu điện thế hai cực là 4 V; mắc điện trở 9 Ω thì hiệu điện thế là 4,5 V. Tìm suất điện động và điện trở trong của nguồn.", [
      r"$I_1=\dfrac44=1$ A; $I_2=\dfrac{4{,}5}{9}=0{,}5$ A.",
      r"$\mathcal E=4+1\cdot r$ và $\mathcal E=4{,}5+0{,}5r$ ⇒ $0{,}5r=0{,}5$ ⇒ $r=1\ \Omega$.",
      r"$\mathcal E=4+1=5$ V.",
      r"Vậy $\mathcal E=5$ V, $r=1\ \Omega$."])]),
  ]),
 U(r"Bài 25. Năng lượng và công suất điện", [
   r"<b>Năng lượng điện tiêu thụ</b> của đoạn mạch bằng công của lực điện làm dịch chuyển điện tích: $A=Uq=UIt$ (J). <b>Công suất điện</b> $P=\dfrac At=UI$ (W). Với đoạn mạch chỉ có điện trở: $P=I^2R=\dfrac{U^2}{R}$. Đơn vị thực tế của điện năng: $1\ \mathrm{kWh}=3{,}6\cdot10^6$ J (số chỉ công tơ điện).",
   r"<b>Định luật Joule – Lenz</b>: nhiệt lượng toả ra trên vật dẫn $Q=I^2Rt$. Ứng dụng: bàn là, ấm điện, máy sấy; tác hại: hao phí trên đường dây tải điện, thiết bị nóng.",
   r"<b>Công và công suất của nguồn</b>: $A_{ng}=\mathcal EIt$, $P_{ng}=\mathcal EI$. Năng lượng nguồn cung cấp = năng lượng tiêu thụ ở mạch ngoài + hao phí trong nguồn: $\mathcal EI=UI+I^2r$. <b>Hiệu suất</b> $H=\dfrac{U}{\mathcal E}=\dfrac{R}{R+r}$.",
   r"Công suất mạch ngoài $P=I^2R=\dfrac{\mathcal E^2R}{(R+r)^2}$ đạt cực đại khi $R=r$: $P_{max}=\dfrac{\mathcal E^2}{4r}$ (lúc đó $H=50\%$). Tiết kiệm điện: dùng thiết bị hiệu suất cao (đèn LED), tắt khi không dùng.",
  ], S(420, 180, T(210, 18, "Công suất định mức của một số thiết bị (W)", "t sm b"),
      bars(60, 145, 330, 105, [9, 50, 100, 700, 1000], ["đèn LED", "quạt", "tivi", "nồi cơm", "bàn là"]),
      cap="Công suất của một số thiết bị điện trong gia đình (giá trị tham khảo)"),
  [(r"Điện năng tiêu thụ, tiền điện", r"$P=UI$, $R=\dfrac{U^2}{P}$; $A=Pt$ (đổi ra kWh khi tính tiền điện).",
    [(r"Một bóng đèn ghi 220 V – 100 W được dùng đúng định mức 5 giờ mỗi ngày. Tính cường độ dòng điện, điện trở của đèn và điện năng tiêu thụ trong 30 ngày. Nếu giá điện là 2000 đồng/kWh thì tiền điện bao nhiêu?", [
      r"$I=\dfrac PU=\dfrac{100}{220}\approx0{,}45$ A; $R=\dfrac{U^2}{P}=\dfrac{220^2}{100}=484\ \Omega$.",
      r"$A=Pt=0{,}1\ \mathrm{kW}\cdot5\cdot30\ \mathrm h=15$ kWh $=5{,}4\cdot10^7$ J.",
      r"Tiền điện: $15\cdot2000=30\,000$ đồng.",
      r"Vậy $I\approx0{,}45$ A, $R=484\ \Omega$, điện năng 15 kWh, tiền điện 30 000 đồng."])]),
   (r"Công suất, hiệu suất của nguồn", r"$I=\dfrac{\mathcal E}{R+r}$; $P_{ng}=\mathcal EI$; $P_R=I^2R$; $H=\dfrac{R}{R+r}$; $P_{max}=\dfrac{\mathcal E^2}{4r}$ khi $R=r$.",
    [(r"Nguồn có $\mathcal E=12$ V, $r=2\ \Omega$ nối với $R=4\ \Omega$. Tính công suất của nguồn, công suất toả nhiệt trên R, hiệu suất. Với R bằng bao nhiêu thì công suất trên R lớn nhất?", [
      r"$I=\dfrac{12}{4+2}=2$ A; $P_{ng}=12\cdot2=24$ W; $P_R=2^2\cdot4=16$ W.",
      r"$H=\dfrac{4}{6}\approx66{,}7\%$ (hao phí trong nguồn $I^2r=8$ W).",
      r"$P_R$ lớn nhất khi $R=r=2\ \Omega$: $P_{max}=\dfrac{12^2}{4\cdot2}=18$ W.",
      r"Vậy $P_{ng}=24$ W, $P_R=16$ W, $H\approx66{,}7\%$; công suất trên R cực đại 18 W khi $R=2\ \Omega$."])]),
  ]),
 U(r"Bài 26. Thực hành: Đo suất điện động và điện trở trong của pin điện hoá", [
   r"<b>Cơ sở lí thuyết</b>: với nguồn $(\mathcal E,r)$ và mạch ngoài thay đổi được, $U=\mathcal E-Ir$. Đồ thị $U$ theo $I$ là đường thẳng: cắt trục $U$ (ứng với $I=0$) tại $U=\mathcal E$; độ dốc có độ lớn bằng $r$: $r=\left|\dfrac{\Delta U}{\Delta I}\right|$; cắt trục $I$ tại dòng đoản mạch $I_0=\dfrac{\mathcal E}{r}$.",
   r"<b>Dụng cụ và mạch</b>: pin cần đo, biến trở, điện trở bảo vệ $R_0$, ampe kế (mắc nối tiếp), vôn kế (mắc song song hai cực pin), công tắc, dây nối. $R_0$ hạn chế dòng điện quá lớn làm hỏng pin.",
   r"<b>Tiến hành</b>: đặt biến trở ở giá trị lớn, đóng công tắc, đọc $I$ và $U$; giảm dần biến trở, ghi 5–6 cặp giá trị. Mỗi lần đọc xong nên ngắt công tắc để pin không nóng (điện trở trong thay đổi). Vẽ đồ thị $U(I)$, kẻ đường thẳng đi gần các điểm nhất, suy ra $\mathcal E$ và $r$.",
   r"Lưu ý: nếu vôn kế đo hiệu điện thế giữa hai đầu đoạn gồm pin và $R_0$ thì độ dốc bằng $r+R_0$, phải trừ $R_0$. Kết quả ghi dạng $\mathcal E=\overline{\mathcal E}\pm\Delta\mathcal E$, $r=\overline r\pm\Delta r$.",
  ], (lambda g: S(420, 200, g.axes("I (A)", "U (V)", ticks=False), L(g.ox, g.Y(1.5), g.X(0.6), g.Y(0.9), "s a"),
      *[D(g.X(i / 10), g.Y(1.5 - i / 10 + (0.012 if i % 2 else -0.01))) for i in range(1, 6)],
      *[L(g.X(i / 10), g.oy - 3, g.X(i / 10), g.oy + 3, "s thin") + T(g.X(i / 10), g.oy + 16, "0,%d" % i, "t sm") for i in range(1, 6)],
      *[L(g.ox - 3, g.Y(v), g.ox + 3, g.Y(v), "s thin") + T(g.ox - 6, g.Y(v) + 4, ("%.1f" % v).replace(".", ","), "t sm", "end") for v in (0.5, 1.0)],
      T(g.ox - 6, g.Y(1.5) + 4, "E = 1,5", "t sm a", "end"), T(g.X(0.42), g.Y(1.32), "độ dốc: r = |ΔU/ΔI|", "t sm", "start"),
      cap="Đồ thị U theo I: cắt trục U tại E, độ dốc bằng r (ở đây r = 1 Ω)"))(Ax(80, 168, 480, 80, 0, 0.62, 0, 1.6)),
  [(r"Xác định E, r từ số liệu", r"Chọn hai điểm trên đường thẳng: $r=\dfrac{U_1-U_2}{I_2-I_1}$; $\mathcal E=U_1+I_1r$.",
    [(r"Đo được hai cặp giá trị: $I_1=0{,}1$ A, $U_1=1{,}4$ V và $I_2=0{,}3$ A, $U_2=1{,}2$ V. Tìm suất điện động và điện trở trong của pin.", [
      r"$r=\dfrac{1{,}4-1{,}2}{0{,}3-0{,}1}=1\ \Omega$.",
      r"$\mathcal E=U_1+I_1r=1{,}4+0{,}1\cdot1=1{,}5$ V.",
      r"Vậy pin có $\mathcal E=1{,}5$ V, $r=1\ \Omega$."])]),
   (r"Đọc đồ thị U – I", r"Giao điểm với trục $U$ là $\mathcal E$; giao điểm với trục $I$ là $I_0=\dfrac{\mathcal E}{r}$ ⇒ $r=\dfrac{\mathcal E}{I_0}$.",
    [(r"Đường thẳng U – I (kéo dài) của một pin cắt trục U tại 1,6 V và cắt trục I tại 0,8 A. Xác định suất điện động, điện trở trong và hiệu điện thế hai cực pin khi dòng điện là 0,25 A.", [
      r"$\mathcal E=1{,}6$ V; $r=\dfrac{1{,}6}{0{,}8}=2\ \Omega$.",
      r"$U=\mathcal E-Ir=1{,}6-0{,}25\cdot2=1{,}1$ V.",
      r"Vậy $\mathcal E=1{,}6$ V, $r=2\ \Omega$, $U=1{,}1$ V khi $I=0{,}25$ A."])]),
  ]),
 ]))

G = {"11": G11}
