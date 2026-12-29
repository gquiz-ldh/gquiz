from ku_common import *

def oz(x, y, z, ox=0, oy=0):  # Oxyz: trục x hướng về phía người xem
    return (ox + y - 0.42 * x, oy - z + 0.36 * x)

def oxyz(ox, oy, L=95):
    o = (ox, oy); xx = oz(L, 0, 0, ox, oy); yy = oz(0, L * 1.5, 0, ox, oy); zz = oz(0, 0, L, ox, oy)
    return (Ar(*o, *xx, r"s ax") + Ar(*o, *yy, r"s ax") + Ar(*o, *zz, r"s ax") + T(xx[0] - 8, xx[1] + 6, r"x", r"t it") + T(yy[0] + 4, yy[1] + 16, r"y", r"t it") + T(zz[0] - 10, zz[1] + 4, r"z", r"t it") + T(ox - 10, oy + 14, r"O", r"t sm"))

U12 = {}
ax1 = Ax(170, 75, 38, 20, -3, 3.3, -2.9, 2.9)
# ---------- Chương I. Ứng dụng đạo hàm ----------
U12[0] = [
U(r"Tính đơn điệu và cực trị của hàm số", [
  r"$f'(x)>0$ trên $K$ ⇒ $f$ đồng biến trên $K$; $f'(x)<0$ trên $K$ ⇒ nghịch biến (dấu bằng chỉ xảy ra tại hữu hạn điểm).",
  r"Nếu $f'$ đổi dấu từ $+$ sang $-$ khi qua $x_0$ thì $x_0$ là <b>điểm cực đại</b>; từ $-$ sang $+$ là <b>điểm cực tiểu</b>.",
  r"Các bước: tìm tập xác định → tính $f'(x)$, tìm các điểm $f'(x)=0$ hoặc không xác định → lập bảng biến thiên → kết luận.",
 ], S(360, 120, ax1.axes(), ax1.plot(lambda x: x ** 3 - 3 * x, -2.2, 2.2), ax1.pt(-1, 2, r"CĐ", dx=-24, c=r"dot a"), ax1.pt(1, -2, r"CT", dx=6, dy=14, c=r"dot a"), T(300, 30, r"$y=x^3-3x$", r"t sm a"), cap=r"Cực đại, cực tiểu của y = x³ − 3x"),
 [(r"Xét tính đơn điệu", r"Lập bảng xét dấu $y'$.",
   [(r"Tìm khoảng đồng biến, nghịch biến của $y=x^3-3x$.", r"$y'=3x^2-3=0\iff x=\pm1$. Đồng biến trên $(-\infty;-1)$ và $(1;+\infty)$; nghịch biến trên $(-1;1)$.")]),
  (r"Tìm cực trị", r"Đọc từ bảng biến thiên.",
   [(r"Tìm cực trị của $y=x^3-3x$.", r"Cực đại tại $x=-1$, $y_{CĐ}=2$; cực tiểu tại $x=1$, $y_{CT}=-2$.")]),
  (r"Tìm tham số để hàm số có cực trị", r"Điều kiện về nghiệm của $y'$.",
   [(r"Tìm $m$ để $y=x^3-3mx^2+3x$ có hai điểm cực trị.", r"$y'=3x^2-6mx+3$ có hai nghiệm phân biệt $\iff\Delta'=9m^2-9>0\iff|m|>1$.")]),
 ]),
U(r"Giá trị lớn nhất, giá trị nhỏ nhất của hàm số", [
  r"$M=\max\limits_D f$ nếu $f(x)\le M$ với mọi $x\in D$ và có $x_0$ để $f(x_0)=M$; tương tự với min.",
  r"Trên đoạn $[a;b]$ (hàm liên tục): tính $f$ tại $a$, $b$ và các điểm $x_i\in(a;b)$ mà $f'(x_i)=0$ hoặc không xác định; so sánh.",
  r"Trên khoảng: lập bảng biến thiên.",
 ], S(360, 130, ax1.axes(), ax1.plot(lambda x: x ** 3 - 3 * x, -1.6, 2), ax1.pt(2, 2, r"max", c=r"dot a"), ax1.pt(1, -2, r"min", dy=14, c=r"dot a"), L(ax1.X(-1.6), 15, ax1.X(-1.6), 130, r"s d"), L(ax1.X(2), 15, ax1.X(2), 130, r"s d"), cap=r"GTLN, GTNN trên một đoạn"),
 [(r"GTLN, GTNN trên đoạn", r"So sánh giá trị tại đầu mút và điểm tới hạn.",
   [(r"Tìm GTLN, GTNN của $f(x)=x^3-3x$ trên $[0;2]$.", r"$f(0)=0$, $f(1)=-2$, $f(2)=2$ ⇒ max $=2$, min $=-2$.")]),
  (r"Bài toán tối ưu thực tế", r"Lập hàm số một biến, tìm GTLN/GTNN.",
   [(r"Từ tấm tôn hình vuông cạnh 12 cm, cắt bỏ 4 góc là các hình vuông cạnh $x$ rồi gấp thành hộp không nắp. Tìm $x$ để thể tích lớn nhất.", r"$V=x(12-2x)^2$, $0<x<6$. $V'=(12-2x)(12-6x)=0\Rightarrow x=2$. Thể tích lớn nhất $V(2)=128$ cm³.")]),
 ]),
U(r"Đường tiệm cận của đồ thị hàm số", [
  r"<b>Tiệm cận ngang</b> $y=y_0$ nếu $\lim\limits_{x\to+\infty}f(x)=y_0$ hoặc $\lim\limits_{x\to-\infty}f(x)=y_0$.",
  r"<b>Tiệm cận đứng</b> $x=x_0$ nếu một trong các giới hạn một bên tại $x_0$ bằng $\pm\infty$.",
  r"<b>Tiệm cận xiên</b> $y=ax+b$ ($a\ne0$): $\lim\limits_{x\to\pm\infty}[f(x)-(ax+b)]=0$.",
  r"Hàm $y=\dfrac{ax+b}{cx+d}$: TCĐ $x=-\dfrac dc$, TCN $y=\dfrac ac$.",
 ], S(360, 140, (lambda A: A.axes() + A.plot(lambda x: (2 * x + 1) / (x - 1) if abs(x - 1) > 0.05 else None, -3.5, 4.5) + L(A.X(1), A.Y(6.5), A.X(1), A.Y(-2.5), r"s d g") + L(A.X(-3.5), A.Y(2), A.X(4.5), A.Y(2), r"s d g"))(Ax(140, 95, 30, 12, -3.5, 4.5, -2.5, 6.5)), T(300, 30, r"$y=\dfrac{2x+1}{x-1}$", r"t sm a"), T(300, 90, r"$x=1,\ y=2$", r"t sm g"), cap=r"Tiệm cận đứng và tiệm cận ngang"),
 [(r"Tìm tiệm cận hàm phân thức", r"Tính giới hạn tại vô cực và tại nghiệm của mẫu.",
   [(r"Tìm các tiệm cận của $y=\dfrac{2x+1}{x-1}$.", r"TCĐ $x=1$; TCN $y=2$.")]),
  (r"Tiệm cận xiên", r"Chia đa thức.",
   [(r"Tìm tiệm cận xiên của $y=\dfrac{x^2+x+1}{x}$.", r"$y=x+1+\dfrac1x$ ⇒ TCX $y=x+1$.")]),
 ]),
U(r"Khảo sát và vẽ đồ thị hàm số", [
  r"Sơ đồ: tập xác định → sự biến thiên (đạo hàm, cực trị, giới hạn, tiệm cận, bảng biến thiên) → vẽ đồ thị (giao điểm với các trục, tâm đối xứng).",
  r"Bậc ba $y=ax^3+bx^2+cx+d$: đồ thị có tâm đối xứng là điểm uốn. Phân thức $y=\dfrac{ax+b}{cx+d}$: tâm đối xứng là giao hai tiệm cận.",
  r"Ứng dụng: biện luận số nghiệm phương trình $f(x)=m$ bằng số giao điểm với đường thẳng $y=m$.",
 ], S(360, 130, ax1.axes(), ax1.plot(lambda x: x ** 3 - 3 * x, -2.2, 2.2), L(ax1.X(-3), ax1.Y(1), ax1.X(3.3), ax1.Y(1), r"s d g"), T(320, 60, r"$y=m$", r"t sm g"), cap=r"Biện luận số nghiệm bằng đồ thị"),
 [(r"Khảo sát hàm bậc ba", r"Đủ các bước của sơ đồ.",
   [(r"Khảo sát $y=-x^3+3x^2-4$.", r"$y'=-3x^2+6x=0\iff x=0$ hoặc $x=2$. CT $(0;-4)$, CĐ $(2;0)$. Tâm đối xứng $(1;-2)$. Cắt $Ox$ tại $x=-1$ và $x=2$ (kép).")]),
  (r"Biện luận số nghiệm", r"Đếm giao điểm của đồ thị và đường thẳng $y=m$.",
   [(r"Tìm $m$ để $x^3-3x=m$ có ba nghiệm phân biệt.", r"Đường $y=m$ cắt đồ thị $y=x^3-3x$ tại ba điểm $\iff-2<m<2$.")]),
 ]),
]
# ---------- Chương II. Vectơ trong không gian ----------
U12[1] = [
U(r"Vectơ trong không gian", [
  r"Các khái niệm, phép cộng, trừ, nhân với số tương tự trong mặt phẳng.",
  r"<b>Quy tắc hình hộp</b>: $\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AA'}=\overrightarrow{AC'}$.",
  r"Tích vô hướng $\vec a\cdot\vec b=|\vec a||\vec b|\cos(\vec a,\vec b)$; góc giữa hai vectơ.",
 ], S(360, 140, solid([(0, 0, 0), (110, 0, 0), (110, 60, 0), (0, 60, 0), (0, 0, 70), (110, 0, 70), (110, 60, 70), (0, 60, 70)], [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)], hidden={(2, 3), (3, 0), (3, 7)}, ox=40, oy=125, labels={0: (r"A", -8, 12), 1: (r"B", 8, 12), 3: (r"D", -12, 2), 4: (r"A'", -12, 0), 6: (r"C'", 6, -4)})[0] + Ar(40, 125, *iso(110, 60, 70, 40, 125), r"s a w"),
    T(268, 100, r"$\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AA'}=\overrightarrow{AC'}$", r"t sm a"), cap=r"Quy tắc hình hộp"),
 [(r"Chứng minh đẳng thức vectơ", r"Dùng quy tắc ba điểm, hình hộp.",
   [(r"Cho hình hộp $ABCD.A'B'C'D'$. Chứng minh $\overrightarrow{AC}+\overrightarrow{BA'}=\overrightarrow{AD'}$.", r"$\overrightarrow{AC}+\overrightarrow{BA'}=(\overrightarrow{AB}+\overrightarrow{AD})+(\overrightarrow{BA}+\overrightarrow{AA'})=\overrightarrow{AD}+\overrightarrow{AA'}=\overrightarrow{AD'}$.")]),
  (r"Tính góc giữa hai vectơ", r"Dùng tích vô hướng.",
   [(r"Hình lập phương $ABCD.A'B'C'D'$. Tính góc giữa $\overrightarrow{AC}$ và $\overrightarrow{A'D}$.", r"$\overrightarrow{A'D}=\overrightarrow{B'C}$; tam giác $AB'C$ đều nên góc giữa $\overrightarrow{CA}$ và $\overrightarrow{CB'}$ là $60^\circ$; đổi hướng cả hai vectơ thì góc không đổi ⇒ góc giữa $\overrightarrow{AC}$ và $\overrightarrow{A'D}$ là $60^\circ$.")]),
 ]),
U(r"Hệ trục toạ độ Oxyz. Biểu thức toạ độ", [
  r"$\vec u=(x;y;z)\iff\vec u=x\vec i+y\vec j+z\vec k$. $\overrightarrow{AB}=(x_B-x_A;y_B-y_A;z_B-z_A)$.",
  r"$|\vec u|=\sqrt{x^2+y^2+z^2}$; $\vec u\cdot\vec v=xx'+yy'+zz'$; $\cos(\vec u,\vec v)=\dfrac{\vec u\cdot\vec v}{|\vec u||\vec v|}$.",
  r"Trung điểm, trọng tâm: trung bình cộng các toạ độ.",
 ], S(360, 150, oxyz(110, 110), D(*oz(50, 60, 55, 110, 110), r"dot a"), L(*oz(50, 60, 55, 110, 110), *oz(50, 60, 0, 110, 110), r"s d"), L(*oz(50, 60, 0, 110, 110), *oz(50, 0, 0, 110, 110), r"s d"), L(*oz(50, 60, 0, 110, 110), *oz(0, 60, 0, 110, 110), r"s d"), T(oz(50, 60, 55, 110, 110)[0] + 8, oz(50, 60, 55, 110, 110)[1] - 4, r"M(x; y; z)", r"t sm a", r"start"), T(285, 35, r"$|\vec u|=\sqrt{x^2+y^2+z^2}$", r"t sm"), cap=r"Toạ độ điểm trong không gian"),
 [(r"Tính toạ độ, độ dài", r"Áp dụng công thức.",
   [(r"Cho $A(1;2;-1)$, $B(3;0;1)$. Tính $\overrightarrow{AB}$, $AB$ và trung điểm $I$.", r"$\overrightarrow{AB}=(2;-2;2)$; $AB=2\sqrt3$; $I(2;1;0)$.")]),
  (r"Tích vô hướng, góc", r"$\cos=\dfrac{\vec u\cdot\vec v}{|\vec u||\vec v|}$.",
   [(r"Tính góc giữa $\vec u=(1;1;0)$ và $\vec v=(0;1;1)$.", r"$\cos=\dfrac{1}{\sqrt2\sqrt2}=\dfrac12$ ⇒ $60^\circ$.")]),
  (r"Ứng dụng thực tế", r"Mô hình hoá vị trí bằng toạ độ.",
   [(r"Một drone bay từ $A(0;0;10)$ đến $B(30;40;10)$ (đơn vị m). Tính quãng đường bay thẳng.", r"$AB=\sqrt{900+1600+0}=50$ m.")]),
 ]),
]
# ---------- Chương III. Phân tán ghép nhóm ----------
U12[2] = [
U(r"Khoảng biến thiên, khoảng tứ phân vị", [
  r"Mẫu ghép nhóm: khoảng biến thiên $R=a_{k+1}-a_1$ (đầu mút phải nhóm cuối trừ đầu mút trái nhóm đầu).",
  r"Khoảng tứ phân vị $\Delta_Q=Q_3-Q_1$ (tính $Q_1$, $Q_3$ theo công thức ghép nhóm). $\Delta_Q$ đo độ phân tán của nửa giữa mẫu.",
 ], S(360, 120, L(30, 100, 330, 100), *[R(40 + 60 * i, 100 - 6 * v, 60, 6 * v, r"s f1") for i, v in enumerate([3, 8, 12, 9, 4])], L(130, 20, 130, 105, r"s d a"), L(250, 20, 250, 105, r"s d a"), T(130, 15, r"$Q_1$", r"t sm a"), T(250, 15, r"$Q_3$", r"t sm a"), T(190, 118, r"$\Delta_Q=Q_3-Q_1$", r"t sm a"), cap=r"Khoảng tứ phân vị"),
 [(r"Tính khoảng biến thiên, khoảng tứ phân vị", r"Xác định nhóm chứa $Q_1$, $Q_3$.",
   [(r"Thời gian (phút): $[0;10)$: 3, $[10;20)$: 8, $[20;30)$: 12, $[30;40)$: 9, $[40;50)$: 4. Tính $R$ và $Q_1$.", r"$R=50-0=50$. $n=36$, $\dfrac n4=9$ ⇒ nhóm $[10;20)$: $Q_1=10+\dfrac{9-3}8\cdot10=17{,}5$.")]),
 ]),
U(r"Phương sai và độ lệch chuẩn", [
  r"$s^2=\dfrac1n\left(n_1c_1^2+\dots+n_kc_k^2\right)-\bar x^2$ ($c_i$ là giá trị đại diện); $s=\sqrt{s^2}$.",
  r"Độ lệch chuẩn càng lớn thì số liệu càng phân tán; dùng để so sánh độ ổn định.",
 ], S(360, 110, bars(30, 95, 140, 70, [1, 3, 6, 3, 1], [r"", r"", r"", r"", r""], show=False), bars(200, 95, 140, 70, [3, 3, 2, 3, 3], [r"", r"", r"", r"", r""], vmax=6, show=False), T(100, 108, r"s nhỏ: tập trung", r"t sm"), T(270, 108, r"s lớn: phân tán", r"t sm a"), cap=r"So sánh độ phân tán"),
 [(r"Tính phương sai mẫu ghép nhóm", r"Lập bảng $c_i$, $n_ic_i$, $n_ic_i^2$.",
   [(r"Nhóm $[0;2)$: 2, $[2;4)$: 6, $[4;6)$: 2. Tính $\bar x$, $s^2$.", r"$c=1;3;5$. $\bar x=\dfrac{2+18+10}{10}=3$. $s^2=\dfrac{2+54+50}{10}-9=1{,}6$.")]),
  (r"So sánh độ ổn định", r"Độ lệch chuẩn nhỏ hơn thì ổn định hơn.",
   [(r"Hai vận động viên có cùng điểm trung bình, $s_A=1{,}2$, $s_B=0{,}8$. Ai thi đấu ổn định hơn?", r"Vận động viên B.")]),
 ]),
]
# ---------- Chương IV. Nguyên hàm, tích phân ----------
axi = Ax(60, 115, 50, 30, -0.5, 5.6, -0.4, 3.3)
U12[3] = [
U(r"Nguyên hàm", [
  r"$F$ là nguyên hàm của $f$ trên $K$ nếu $F'(x)=f(x)$. $\int f(x)\,dx=F(x)+C$.",
  r"$\int x^\alpha dx=\dfrac{x^{\alpha+1}}{\alpha+1}+C$ ($\alpha\ne-1$); $\int\dfrac1x dx=\ln|x|+C$; $\int e^xdx=e^x+C$; $\int a^xdx=\dfrac{a^x}{\ln a}+C$.",
  r"$\int\sin x\,dx=-\cos x+C$; $\int\cos x\,dx=\sin x+C$; $\int\dfrac{dx}{\cos^2x}=\tan x+C$.",
  r"$\int[f\pm g]dx=\int f\,dx\pm\int g\,dx$; $\int kf\,dx=k\int f\,dx$.",
 ], S(360, 90, T(180, 30, r"$F'(x)=f(x)\iff\displaystyle\int f(x)\,dx=F(x)+C$", r"t b a"), T(180, 70, r"$\displaystyle\int x^2dx=\frac{x^3}3+C$", r"t"), cap=r"Nguyên hàm"),
 [(r"Tìm nguyên hàm bằng bảng", r"Tách thành tổng các hàm cơ bản.",
   [(r"Tìm $\int\left(3x^2-\dfrac2x+e^x\right)dx$.", r"$x^3-2\ln|x|+e^x+C$.")]),
  (r"Nguyên hàm thoả điều kiện", r"Tìm $C$ từ giá trị cho trước.",
   [(r"Tìm $F(x)$ là nguyên hàm của $f(x)=2x+1$ với $F(1)=5$.", r"$F=x^2+x+C$; $F(1)=2+C=5\Rightarrow C=3$.")]),
 ]),
U(r"Tích phân", [
  r"$\displaystyle\int_a^bf(x)\,dx=F(b)-F(a)$ (công thức Newton – Leibniz).",
  r"$\int_a^a f=0$; $\int_a^b f=-\int_b^a f$; $\int_a^b f=\int_a^c f+\int_c^b f$; tuyến tính.",
  r"Ý nghĩa: $f\ge0$ thì $\int_a^bf\,dx$ là diện tích hình thang cong; quãng đường $s=\int_a^bv(t)\,dt$.",
 ], S(360, 140, axi.axes(), P([(axi.X(1), axi.Y(0))] + [(axi.X(1 + 3 * i / 30), axi.Y(0.1 * (1 + 3 * i / 30) ** 2 + 0.5)) for i in range(31)] + [(axi.X(4), axi.Y(0))], r"s f1"), axi.plot(lambda x: 0.1 * x * x + 0.5, 0, 5.2), T(axi.X(1), axi.oy + 15, r"a", r"t it"), T(axi.X(4), axi.oy + 15, r"b", r"t it"), T(150, 28, r"$S=\displaystyle\int_a^bf(x)\,dx$", r"t sm a"), cap=r"Tích phân là diện tích hình thang cong"),
 [(r"Tính tích phân cơ bản", r"Tìm nguyên hàm rồi thay cận.",
   [(r"Tính $\displaystyle\int_0^2(3x^2-2x)\,dx$.", r"$=\left[x^3-x^2\right]_0^2=8-4=4$.")]),
  (r"Tích phân hàm chứa dấu giá trị tuyệt đối", r"Chia đoạn theo dấu.",
   [(r"Tính $\displaystyle\int_0^2|x-1|\,dx$.", r"$=\int_0^1(1-x)dx+\int_1^2(x-1)dx=\dfrac12+\dfrac12=1$.")]),
  (r"Bài toán chuyển động", r"$s=\int v\,dt$.",
   [(r"Ô tô đang chạy với $v(t)=10-2t$ (m/s) thì phanh. Tính quãng đường từ lúc phanh đến khi dừng.", r"Dừng khi $t=5$. $s=\int_0^5(10-2t)dt=25$ m.")]),
 ]),
U(r"Ứng dụng hình học của tích phân", [
  r"Diện tích hình phẳng giới hạn bởi $y=f(x)$, $y=g(x)$, $x=a$, $x=b$: $S=\displaystyle\int_a^b|f(x)-g(x)|\,dx$.",
  r"Thể tích vật thể có thiết diện $S(x)$: $V=\int_a^bS(x)\,dx$.",
  r"<b>Khối tròn xoay</b> khi quay $y=f(x)$, $a\le x\le b$ quanh $Ox$: $V=\pi\displaystyle\int_a^bf^2(x)\,dx$.",
 ], S(360, 140, axi.axes(), P([(axi.X(t / 10), axi.Y(math.sqrt(t / 10))) for t in range(0, 41)] + [(axi.X(t / 10), axi.Y(-math.sqrt(t / 10) * 0)) for t in range(40, -1, -1)], r"s f2"), axi.plot(lambda x: math.sqrt(x) if x >= 0 else None, 0, 5), E(axi.X(4), axi.oy - 30, 8, 30, r"s d"), T(170, 22, r"$V=\pi\displaystyle\int_a^bf^2(x)\,dx$", r"t sm a"), cap=r"Khối tròn xoay quanh trục Ox"),
 [(r"Diện tích hình phẳng", r"Tìm giao điểm, xét hiệu.",
   [(r"Tính diện tích hình phẳng giới hạn bởi $y=x^2$ và $y=x$.", r"Giao tại $x=0$, $x=1$. $S=\int_0^1(x-x^2)dx=\dfrac12-\dfrac13=\dfrac16$.")]),
  (r"Thể tích khối tròn xoay", r"Áp dụng công thức.",
   [(r"Quay hình phẳng giới hạn bởi $y=\sqrt x$, $y=0$, $x=4$ quanh $Ox$. Tính thể tích.", r"$V=\pi\int_0^4x\,dx=8\pi$.")]),
 ]),
]
# ---------- Chương V. PP toạ độ trong không gian ----------
U12[4] = [
U(r"Phương trình mặt phẳng", [
  r"Mặt phẳng qua $M(x_0;y_0;z_0)$ có vectơ pháp tuyến $\vec n=(A;B;C)$: $A(x-x_0)+B(y-y_0)+C(z-z_0)=0$.",
  r"Cặp vectơ chỉ phương $\vec a,\vec b$ ⇒ $\vec n=[\vec a,\vec b]$ (tích có hướng). Mặt phẳng đoạn chắn: $\dfrac xa+\dfrac yb+\dfrac zc=1$.",
  r"Khoảng cách từ $M$ đến $(P)$: $d=\dfrac{|Ax_0+By_0+Cz_0+D|}{\sqrt{A^2+B^2+C^2}}$. Song song: $\vec n$ cùng phương; vuông góc: $\vec n_1\cdot\vec n_2=0$.",
 ], S(360, 150, oxyz(110, 115), P([oz(70, 0, 0, 110, 115), oz(0, 110, 0, 110, 115), oz(0, 0, 75, 110, 115)], r"s f1"), T(290, 50, r"$\dfrac xa+\dfrac yb+\dfrac zc=1$", r"t sm a"), cap=r"Mặt phẳng theo đoạn chắn"),
 [(r"Viết phương trình mặt phẳng", r"Tìm điểm và vectơ pháp tuyến.",
   [(r"Viết phương trình mặt phẳng qua $A(1;0;0)$, $B(0;2;0)$, $C(0;0;3)$.", r"$\dfrac x1+\dfrac y2+\dfrac z3=1\iff6x+3y+2z-6=0$.")]),
  (r"Khoảng cách từ điểm đến mặt phẳng", r"Áp dụng công thức.",
   [(r"Tính khoảng cách từ $M(1;2;3)$ đến $(P): 2x-y+2z-3=0$.", r"$d=\dfrac{|2-2+6-3|}{3}=1$.")]),
 ]),
U(r"Phương trình đường thẳng", [
  r"Đường thẳng qua $M(x_0;y_0;z_0)$, vectơ chỉ phương $\vec u=(a;b;c)$: tham số $\begin{cases}x=x_0+at\\y=y_0+bt\\z=z_0+ct\end{cases}$; chính tắc $\dfrac{x-x_0}a=\dfrac{y-y_0}b=\dfrac{z-z_0}c$.",
  r"Vị trí tương đối hai đường thẳng: song song, trùng, cắt nhau, chéo nhau (xét $\vec u_1,\vec u_2$ và $\overrightarrow{M_1M_2}$).",
  r"Góc giữa hai đường thẳng: $\cos\varphi=\dfrac{|\vec u_1\cdot\vec u_2|}{|\vec u_1||\vec u_2|}$. Góc giữa $d$ và $(P)$: $\sin\varphi=\dfrac{|\vec u\cdot\vec n|}{|\vec u||\vec n|}$.",
 ], S(360, 150, oxyz(110, 115), L(*oz(80, -20, 10, 110, 115), *oz(-30, 140, 90, 110, 115), r"s a w"), D(*oz(20, 40, 35, 110, 115), r"dot a"), Ar(*oz(20, 40, 35, 110, 115), *oz(5, 80, 55, 110, 115), r"s g w"), T(oz(5, 80, 55, 110, 115)[0] + 6, oz(5, 80, 55, 110, 115)[1] - 6, r"$\vec u$", r"t g", r"start"), cap=r"Đường thẳng và vectơ chỉ phương"),
 [(r"Viết phương trình đường thẳng", r"Điểm + vectơ chỉ phương.",
   [(r"Viết phương trình đường thẳng qua $A(1;2;3)$ và vuông góc với $(P): 2x-y+z=0$.", r"$\vec u=\vec n_P=(2;-1;1)$: $\dfrac{x-1}2=\dfrac{y-2}{-1}=\dfrac{z-3}1$.")]),
  (r"Tính góc", r"Dùng công thức côsin, sin.",
   [(r"Tính góc giữa $d:\begin{cases}x=1+t\\y=2\\z=3+t\end{cases}$ và mặt phẳng $(Oxy)$.", r"$\vec u=(1;0;1)$, $\vec n=(0;0;1)$: $\sin\varphi=\dfrac{1}{\sqrt2}$ ⇒ $\varphi=45^\circ$.")]),
 ]),
U(r"Phương trình mặt cầu", [
  r"Mặt cầu tâm $I(a;b;c)$, bán kính $R$: $(x-a)^2+(y-b)^2+(z-c)^2=R^2$.",
  r"$x^2+y^2+z^2-2ax-2by-2cz+d=0$ là mặt cầu khi $a^2+b^2+c^2-d>0$, $R=\sqrt{a^2+b^2+c^2-d}$.",
  r"Vị trí mặt cầu – mặt phẳng: so sánh $d(I,(P))$ với $R$; mặt phẳng tiếp xúc khi $d=R$.",
 ], S(360, 150, oxyz(110, 120), C(*oz(20, 60, 50, 110, 120), 38, r"s f1"), E(*oz(20, 60, 50, 110, 120), 38, 11, r"s d"), D(*oz(20, 60, 50, 110, 120), r"dot a"), T(oz(20, 60, 50, 110, 120)[0] + 6, oz(20, 60, 50, 110, 120)[1] + 14, r"I", r"t it a", r"start"), T(262, 18, r"$(x-a)^2+(y-b)^2+(z-c)^2=R^2$", r"t sm a"), cap=r"Mặt cầu tâm I"),
 [(r"Xác định tâm, bán kính", r"Đưa về dạng chính tắc.",
   [(r"Tìm tâm, bán kính của $x^2+y^2+z^2-2x+4y-6z-2=0$.", r"$I(1;-2;3)$, $R=\sqrt{1+4+9+2}=4$.")]),
  (r"Viết phương trình mặt cầu", r"Tìm tâm và bán kính.",
   [(r"Viết phương trình mặt cầu tâm $I(1;2;-1)$ tiếp xúc với $(P): 2x+2y-z+3=0$.", r"$R=d(I,(P))=\dfrac{|2+4+1+3|}3=\dfrac{10}3$: $(x-1)^2+(y-2)^2+(z+1)^2=\dfrac{100}9$.")]),
 ]),
]
# ---------- Chương VI. Xác suất có điều kiện ----------
U12[5] = [
U(r"Xác suất có điều kiện", [
  r"Xác suất của $A$ khi biết $B$ đã xảy ra: $P(A\mid B)=\dfrac{P(AB)}{P(B)}$ ($P(B)>0$).",
  r"<b>Công thức nhân</b>: $P(AB)=P(B)\cdot P(A\mid B)$.",
  r"$A$, $B$ độc lập $\iff P(A\mid B)=P(A)$.",
 ], S(360, 120, R(20, 15, 200, 95, r"s thin", 10), C(95, 62, 40, r"s"), C(145, 62, 40, r"s f2"), P([(120, 31), (120, 93)], r"s", False), T(70, 66, r"A", r"t b"), T(170, 66, r"B", r"t b"), T(290, 55, r"$P(A\mid B)=\dfrac{P(AB)}{P(B)}$", r"t sm a"), cap=r"Thu hẹp không gian mẫu về B"),
 [(r"Tính xác suất có điều kiện", r"Dùng định nghĩa hoặc đếm trong không gian mẫu thu hẹp.",
   [(r"Gieo hai xúc xắc. Biết tổng số chấm bằng 8, tính xác suất có một mặt 6 chấm.", r"$B$: tổng 8 gồm $(2,6),(3,5),(4,4),(5,3),(6,2)$. Có 2 kết quả có mặt 6 ⇒ $P=\dfrac25$.")]),
  (r"Công thức nhân xác suất", r"$P(AB)=P(B)P(A\mid B)$.",
   [(r"Hộp có 4 bi đỏ, 6 bi xanh. Lấy lần lượt 2 bi không hoàn lại. Tính xác suất cả hai bi đều đỏ.", r"$P=\dfrac4{10}\cdot\dfrac39=\dfrac2{15}$.")]),
 ]),
U(r"Công thức xác suất toàn phần và công thức Bayes", [
  r"<b>Xác suất toàn phần</b>: $P(A)=P(B)P(A\mid B)+P(\overline B)P(A\mid\overline B)$.",
  r"<b>Công thức Bayes</b>: $P(B\mid A)=\dfrac{P(B)P(A\mid B)}{P(A)}$.",
  r"Dùng sơ đồ cây để tổ chức dữ liệu.",
 ], S(360, 130, D(30, 65), L(30, 65, 110, 30), L(30, 65, 110, 100), T(70, 38, r"P(B)", r"t sm"), T(70, 98, r"$P(\overline B)$", r"t sm"), T(120, 34, r"B", r"t b", r"start"), T(120, 104, r"$\overline B$", r"t b", r"start"), L(140, 30, 210, 15), L(140, 30, 210, 45), L(140, 100, 210, 85), L(140, 100, 210, 115), T(220, 19, r"A", r"t sm a", r"start"), T(220, 89, r"A", r"t sm a", r"start"), T(300, 60, r"$P(A)=\sum$", r"t sm a"), cap=r"Sơ đồ cây cho xác suất toàn phần"),
 [(r"Xác suất toàn phần", r"Chia theo các trường hợp của $B$.",
   [(r"Máy I sản xuất 60%, máy II 40% sản phẩm; tỉ lệ phế phẩm lần lượt 2% và 3%. Lấy ngẫu nhiên 1 sản phẩm, tính xác suất là phế phẩm.", r"$P=0{,}6\cdot0{,}02+0{,}4\cdot0{,}03=0{,}024$.")]),
  (r"Công thức Bayes", r"Tính ngược điều kiện.",
   [(r"Tiếp ví dụ trên, biết sản phẩm là phế phẩm, tính xác suất nó do máy I sản xuất.", r"$P=\dfrac{0{,}6\cdot0{,}02}{0{,}024}=0{,}5$.")]),
 ]),
]
