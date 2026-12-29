from kt_svg import *
import math

def oz(x, y, z, ox=0, oy=0):
    return (ox + y - 0.42 * x, oy - z + 0.36 * x)

def box3(ox, oy, a, b, c, labs=None, k=1):
    V = [(0, 0, 0), (a, 0, 0), (a, b, 0), (0, b, 0), (0, 0, c), (a, 0, c), (a, b, c), (0, b, c)]
    return solid(V, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)], hidden=[(3, 0), (2, 3), (3, 7)], ox=ox, oy=oy, k=k, labels=labs)

G10 = []
G10.append(("Chương I. Mệnh đề và tập hợp", [
  r"<b>Mệnh đề</b> là câu khẳng định đúng hoặc sai. Phủ định $\overline P$; kéo theo $P\Rightarrow Q$; tương đương $P\Leftrightarrow Q$.",
  r"Kí hiệu $\forall$ (với mọi), $\exists$ (tồn tại); phủ định của $\forall x, P(x)$ là $\exists x, \overline{P(x)}$.",
  r"<b>Tập hợp</b>: $A\subset B$, $A=B$; $\mathbb N\subset\mathbb Z\subset\mathbb Q\subset\mathbb R$. Các khoảng, đoạn, nửa khoảng.",
  r"<b>Phép toán</b>: $A\cap B$ (giao), $A\cup B$ (hợp), $A\setminus B$ (hiệu), $C_EA=E\setminus A$ (phần bù).",
 ], S(360, 130, R(20, 10, 320, 110, "s thin", 10), C(140, 65, 48, "s f1"), C(210, 65, 48, "s f2"), T(110, 70, "A", "t it"), T(240, 70, "B", "t it"), T(175, 70, "A∩B", "t sm a"), T(320, 28, "E", "t it"), cap="Biểu đồ Ven: giao của hai tập hợp")))
G10.append(("Chương II. Bất phương trình và hệ bất phương trình bậc nhất hai ẩn", [
  r"Bất phương trình bậc nhất hai ẩn $ax+by<c$; miền nghiệm là một nửa mặt phẳng bờ $ax+by=c$.",
  r"Cách xác định: vẽ đường thẳng $d$, thay một điểm (thường là $O$) để xét nửa mặt phẳng chứa nó.",
  r"Hệ bất phương trình: miền nghiệm là giao các miền nghiệm (thường là miền đa giác).",
  r"Bài toán tìm GTLN, GTNN của $F=ax+by$ trên miền đa giác: đạt tại một trong các <b>đỉnh</b>.",
 ], (lambda A: S(360, 160, P([(A.X(0), A.Y(0)), (A.X(4), A.Y(0)), (A.X(2), A.Y(2)), (A.X(0), A.Y(3))], "s f1"), A.axes(), A.plot(lambda x: 4 - x, 0, 4.8, "s a"), A.plot(lambda x: 3 - 0.5 * x, -0.5, 5, "s g"),
    A.pt(2, 2, "(2; 2)"), A.pt(4, 0, "", 0, 0), A.pt(0, 3, "", 0, 0), T(270, 35, "miền nghiệm của hệ", "t sm a"), cap="Miền nghiệm của hệ bất phương trình"))(Ax(90, 130, 45, 32, -0.5, 5.5, -0.5, 3.6))))
G10.append(("Chương III. Hệ thức lượng trong tam giác", [
  r"Giá trị lượng giác của góc $0^\circ\le\alpha\le180^\circ$ qua nửa đường tròn đơn vị: $M(\cos\alpha;\sin\alpha)$. $\sin(180^\circ-\alpha)=\sin\alpha$, $\cos(180^\circ-\alpha)=-\cos\alpha$.",
  r"<b>Định lí côsin</b>: $a^2=b^2+c^2-2bc\cos A$.",
  r"<b>Định lí sin</b>: $\dfrac a{\sin A}=\dfrac b{\sin B}=\dfrac c{\sin C}=2R$.",
  r"<b>Diện tích</b>: $S=\tfrac12bc\sin A=\dfrac{abc}{4R}=pr=\sqrt{p(p-a)(p-b)(p-c)}$ (Heron).",
 ], S(360, 140, P([(40, 120), (240, 120), (100, 25)], "s f1"), T(32, 132, "B", "t it"), T(248, 132, "C", "t it"), T(100, 18, "A", "t it"), T(140, 136, "a", "t it a"), T(60, 70, "c", "t it a"), T(180, 66, "b", "t it a"), arc(100, 25, 22, 237.6, 305.5), T(102, 58, "A", "t sm"),
    T(310, 60, "a² = b² + c²", "t sm"), T(310, 80, "− 2bc·cos A", "t sm"), cap="Định lí côsin")))
G10.append(("Chương IV. Vectơ", [
  r"Vectơ $\overrightarrow{AB}$: hướng, độ dài. Hai vectơ bằng nhau khi cùng hướng và cùng độ dài.",
  r"<b>Quy tắc ba điểm</b> $\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$; <b>hình bình hành</b> $\overrightarrow{AB}+\overrightarrow{AD}=\overrightarrow{AC}$; $\overrightarrow{OB}-\overrightarrow{OA}=\overrightarrow{AB}$.",
  r"Trung điểm $I$: $\overrightarrow{MA}+\overrightarrow{MB}=2\overrightarrow{MI}$; trọng tâm $G$: $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec0$.",
  r"Toạ độ: $\overrightarrow{AB}=(x_B-x_A;y_B-y_A)$, $|\vec a|=\sqrt{x^2+y^2}$.",
  r"<b>Tích vô hướng</b> $\vec a\cdot\vec b=|\vec a||\vec b|\cos(\vec a,\vec b)=xx'+yy'$; $\vec a\perp\vec b\iff\vec a\cdot\vec b=0$.",
 ], S(360, 140, P([(40, 115), (190, 115), (250, 30), (100, 30)], "s f1"), Ar(40, 115, 190, 115), Ar(40, 115, 100, 30), Ar(40, 115, 250, 30, "s g w"), T(30, 128, "A", "t it"), T(195, 130, "B", "t it"), T(258, 28, "C", "t it"), T(95, 22, "D", "t it"),
    T(305, 60, "AB + AD = AC", "t sm g"), T(305, 82, "(quy tắc hình", "t sm"), T(305, 98, "bình hành)", "t sm"), cap="Quy tắc hình bình hành")))
G10.append(("Chương V. Các số đặc trưng của mẫu số liệu không ghép nhóm", [
  r"Số gần đúng, sai số tuyệt đối, độ chính xác; quy tròn số.",
  r"<b>Số trung bình</b> $\bar x=\dfrac{x_1+\dots+x_n}n$; <b>trung vị</b> $M_e$ (giá trị chính giữa); <b>tứ phân vị</b> $Q_1,Q_2,Q_3$; <b>mốt</b> $M_o$.",
  r"<b>Khoảng biến thiên</b> $R=x_{max}-x_{min}$; <b>khoảng tứ phân vị</b> $\Delta_Q=Q_3-Q_1$; giá trị ngoại lệ ngoài $[Q_1-1{,}5\Delta_Q;\,Q_3+1{,}5\Delta_Q]$.",
  r"<b>Phương sai</b> $s^2=\dfrac1n\sum(x_i-\bar x)^2$, <b>độ lệch chuẩn</b> $s=\sqrt{s^2}$.",
 ], S(360, 100, L(40, 50, 100, 50), L(40, 38, 40, 62), R(100, 30, 130, 40, "s f1"), L(160, 30, 160, 70, "s a w"), L(230, 50, 320, 50), L(320, 38, 320, 62), T(40, 85, "min", "t sm"), T(100, 85, "Q₁", "t sm"), T(160, 85, "Q₂ = Mₑ", "t sm a"), T(230, 85, "Q₃", "t sm"), T(320, 85, "max", "t sm"), cap="Biểu đồ hộp: tứ phân vị")))
G10.append(("Chương VI. Hàm số, đồ thị và ứng dụng", [
  r"Tập xác định, tập giá trị; hàm số đồng biến (đồ thị đi lên), nghịch biến (đi xuống) trên khoảng.",
  r"<b>Hàm số bậc hai</b> $y=ax^2+bx+c$: parabol đỉnh $I\left(-\dfrac b{2a};-\dfrac\Delta{4a}\right)$, trục đối xứng $x=-\dfrac b{2a}$.",
  r"<b>Dấu tam thức bậc hai</b> $f(x)=ax^2+bx+c$: $\Delta<0$ thì $f(x)$ cùng dấu $a$; $\Delta>0$ thì “trong trái, ngoài cùng”.",
  r"Phương trình quy về bậc hai: $\sqrt{f(x)}=\sqrt{g(x)}$, $\sqrt{f(x)}=g(x)$ (bình phương, thử lại nghiệm).",
 ], (lambda A: S(360, 160, A.axes(), A.plot(lambda x: x * x - 2 * x - 3, -1.8, 3.8), L(A.X(1), A.Y(-4.4), A.X(1), A.Y(3.5), "s d"), A.pt(1, -4, "I(1; −4)", 8, 4), A.pt(-1, 0, "", 0, 0), A.pt(3, 0, "", 0, 0),
    T(290, 30, "y = x² − 2x − 3", "t sm a"), cap="Parabol, đỉnh và trục đối xứng"))(Ax(150, 95, 40, 13.5, -2.2, 4.4, -4.8, 4.4))))
G10.append(("Chương VII. Phương pháp toạ độ trong mặt phẳng", [
  r"Đường thẳng: vectơ pháp tuyến $\vec n=(a;b)$ → $a(x-x_0)+b(y-y_0)=0$; vectơ chỉ phương $\vec u$ → phương trình tham số $\begin{cases}x=x_0+u_1t\\y=y_0+u_2t\end{cases}$.",
  r"Khoảng cách từ $M(x_0;y_0)$ đến $\Delta: ax+by+c=0$: $d=\dfrac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}$. Góc giữa hai đường thẳng: $\cos\varphi=\dfrac{|\vec n_1\cdot\vec n_2|}{|\vec n_1||\vec n_2|}$.",
  r"<b>Đường tròn</b> tâm $I(a;b)$ bán kính $R$: $(x-a)^2+(y-b)^2=R^2$; tiếp tuyến tại $M$ nhận $\overrightarrow{IM}$ làm pháp tuyến.",
  r"<b>Ba đường conic</b>: elip $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$, hypebol $\dfrac{x^2}{a^2}-\dfrac{y^2}{b^2}=1$, parabol $y^2=2px$.",
 ], (lambda A: S(360, 160, A.axes(), E(A.X(0), A.Y(0), 3 * A.sx, 2 * A.sy, "s a w"), A.pt(-math.sqrt(5), 0, "F₁", -8, -8), A.pt(math.sqrt(5), 0, "F₂", -6, -8), T(310, 40, "x²/9 + y²/4 = 1", "t sm a"), cap="Elip với hai tiêu điểm"))(Ax(180, 82, 38, 28, -4, 4, -2.6, 2.6))))
G10.append(("Chương VIII. Đại số tổ hợp", [
  r"<b>Quy tắc cộng</b> (các phương án loại trừ nhau) và <b>quy tắc nhân</b> (công việc gồm nhiều công đoạn liên tiếp); sơ đồ hình cây.",
  r"<b>Hoán vị</b> $P_n=n!$; <b>chỉnh hợp</b> $A_n^k=\dfrac{n!}{(n-k)!}$ (có thứ tự); <b>tổ hợp</b> $C_n^k=\dfrac{n!}{k!(n-k)!}$ (không thứ tự).",
  r"<b>Nhị thức Newton</b> ($n\le5$): $(a+b)^4=a^4+4a^3b+6a^2b^2+4ab^3+b^4$; hệ số theo tam giác Pascal.",
 ], S(360, 150, *[T(180 + (j - i / 2) * 40, 22 + i * 26, str(math.comb(i, j)), "t b" + (" a" if j in (0, i) else "")) for i in range(5) for j in range(i + 1)], T(300, 140, "Tam giác Pascal", "t sm"), cap="Tam giác Pascal")))
G10.append(("Chương IX. Tính xác suất theo định nghĩa cổ điển", [
  r"Không gian mẫu $\Omega$, biến cố $A\subset\Omega$; biến cố đối $\overline A=\Omega\setminus A$.",
  r"<b>Định nghĩa cổ điển</b>: $P(A)=\dfrac{n(A)}{n(\Omega)}$; $0\le P(A)\le1$; $P(\overline A)=1-P(A)$.",
  r"Dùng tổ hợp để đếm: ví dụ chọn 2 bi từ 5 đỏ, 3 xanh: $P(\text{2 đỏ})=\dfrac{C_5^2}{C_8^2}=\dfrac{10}{28}$.",
  r"Nguyên lí xác suất bé: biến cố có xác suất rất nhỏ coi như không xảy ra trong một lần thử.",
 ], S(360, 120, R(20, 10, 220, 100, "s thin", 10), T(30, 28, "Ω", "t it", "start"), E(110, 62, 60, 35, "s f1"), T(110, 66, "A", "t it a"), T(200, 95, "Ā", "t it"), T(300, 50, "P(Ā) = 1 − P(A)", "t sm a"), cap="Biến cố đối")))

G11 = []
G11.append(("Chương I. Hàm số lượng giác và phương trình lượng giác", [
  r"Đơn vị radian: $180^\circ=\pi$ rad. <b>Đường tròn lượng giác</b>: $M(\cos\alpha;\sin\alpha)$, $\tan\alpha=\dfrac{\sin\alpha}{\cos\alpha}$.",
  r"$\sin^2\alpha+\cos^2\alpha=1$; công thức cộng $\cos(a\pm b)$, $\sin(a\pm b)$; nhân đôi $\sin2a=2\sin a\cos a$, $\cos2a=\cos^2a-\sin^2a$.",
  r"$y=\sin x$, $y=\cos x$ tuần hoàn chu kì $2\pi$, tập giá trị $[-1;1]$; $y=\tan x$, $y=\cot x$ chu kì $\pi$.",
  r"$\sin x=\sin\alpha\iff x=\alpha+k2\pi$ hoặc $x=\pi-\alpha+k2\pi$; $\cos x=\cos\alpha\iff x=\pm\alpha+k2\pi$; $\tan x=\tan\alpha\iff x=\alpha+k\pi$.",
 ], (lambda A: S(360, 150, A.axes("x", "y", False), A.plot(math.sin, -3.6, 6.8), A.plot(math.cos, -3.6, 6.8, "s g"), T(A.X(math.pi), A.oy + 15, "π", "t sm"), T(A.X(2 * math.pi), A.oy + 15, "2π", "t sm"), L(A.ox - 3, A.Y(1), A.ox + 3, A.Y(1), "s thin"), T(A.ox - 10, A.Y(1) + 4, "1", "t sm"),
    T(330, 30, "y = sin x", "t sm a"), T(330, 132, "y = cos x", "t sm g"), cap="Đồ thị hàm số sin và côsin"))(Ax(110, 75, 33, 40, -3.4, 7, -1.5, 1.5))))
G11.append(("Chương II. Dãy số. Cấp số cộng và cấp số nhân", [
  r"Dãy số tăng ($u_{n+1}>u_n$), giảm, bị chặn. Chứng minh bằng xét hiệu $u_{n+1}-u_n$.",
  r"<b>Cấp số cộng</b>: $u_{n+1}=u_n+d$; $u_n=u_1+(n-1)d$; $S_n=\dfrac{n(u_1+u_n)}2$.",
  r"<b>Cấp số nhân</b>: $u_{n+1}=u_n\cdot q$; $u_n=u_1q^{n-1}$; $S_n=u_1\dfrac{1-q^n}{1-q}$ ($q\ne1$).",
 ], S(360, 130, Ar(30, 115, 340, 115, "s"), *[R(45 + 40 * i, 115 - (12 + 12 * i), 26, 12 + 12 * i, "s f1") for i in range(4)], T(115, 128, "CSC: d = 12", "t sm a"), *[R(215 + 30 * i, 115 - 8 * 2 ** i, 22, 8 * 2 ** i, "s f2") for i in range(4)], T(265, 128, "CSN: q = 2", "t sm g"), cap="Cấp số cộng và cấp số nhân")))
G11.append(("Chương III. Các số đặc trưng đo xu thế trung tâm của mẫu số liệu ghép nhóm", [
  r"Mẫu số liệu ghép nhóm: các nhóm $[a_i;a_{i+1})$, giá trị đại diện $c_i=\dfrac{a_i+a_{i+1}}2$.",
  r"<b>Số trung bình</b> $\bar x=\dfrac{n_1c_1+\dots+n_kc_k}{n}$.",
  r"<b>Trung vị</b> $M_e=a_p+\dfrac{\frac n2-(m_1+\dots+m_{p-1})}{m_p}(a_{p+1}-a_p)$ với nhóm $p$ chứa trung vị; tứ phân vị tương tự.",
  r"<b>Mốt</b> $M_o=a_j+\dfrac{m_j-m_{j-1}}{(m_j-m_{j-1})+(m_j-m_{j+1})}\cdot h$ (nhóm $j$ có tần số lớn nhất).",
 ], S(360, 140, Ar(40, 120, 330, 120, "s"), Ar(40, 120, 40, 15, "s"), *[R(60 + 50 * i, 120 - v, 50, v, "s f1") for i, v in enumerate([25, 60, 95, 70, 30])], L(60 + 50 * 2 + 50 * 0.42, 20, 60 + 50 * 2 + 50 * 0.42, 120, "s d a"), T(60 + 50 * 2 + 50 * 0.42, 15, "Mₒ", "t sm a"), cap="Mốt của mẫu số liệu ghép nhóm")))
G11.append(("Chương IV. Quan hệ song song trong không gian", [
  r"Mặt phẳng được xác định bởi: 3 điểm không thẳng hàng; 1 đường thẳng và 1 điểm ngoài nó; 2 đường thẳng cắt nhau. Hình chóp, tứ diện.",
  r"Hai đường thẳng song song, chéo nhau. <b>Giao tuyến</b> của hai mặt phẳng chứa hai đường song song thì song song với chúng.",
  r"<b>Đường thẳng song song mặt phẳng</b>: $a\not\subset(P)$, $a\parallel b\subset(P)\Rightarrow a\parallel(P)$.",
  r"<b>Hai mặt phẳng song song</b>: $(P)$ chứa hai đường cắt nhau cùng song song với $(Q)$. Định lí Thalès trong không gian.",
  r"<b>Phép chiếu song song</b>; hình biểu diễn của hình không gian (giữ song song, tỉ số đoạn thẳng cùng phương).",
 ], (lambda: (lambda r: S(360, 160, r[0], (lambda p: P(p, "s f1 thin"))([r[1][0], r[1][1], r[1][2], r[1][3]]), cap="Hình hộp: các mặt đối diện song song"))(box3(70, 140, 150, 110, 90, labs={0: ("A", -10, 14), 1: ("B", 6, 14), 2: ("C", 12, 4), 3: ("D", -10, -4), 4: ("A'", -14, -2), 5: ("B'", 6, -6), 6: ("C'", 8, -6), 7: ("D'", -6, -8)})))()))
G11.append(("Chương V. Giới hạn. Hàm số liên tục", [
  r"$\lim\dfrac1n=0$, $\lim q^n=0$ ($|q|<1$). Cấp số nhân lùi vô hạn: $S=\dfrac{u_1}{1-q}$.",
  r"Giới hạn hàm số: $\lim\limits_{x\to x_0}f(x)$; giới hạn một bên; dạng $\dfrac00$ khử bằng phân tích nhân tử hoặc nhân liên hợp.",
  r"Giới hạn vô cực: chia cho luỹ thừa cao nhất của $x$; $\lim\limits_{x\to0^+}\dfrac1x=+\infty$.",
  r"$f$ <b>liên tục</b> tại $x_0$ khi $\lim\limits_{x\to x_0}f(x)=f(x_0)$. Nếu $f$ liên tục trên $[a;b]$ và $f(a)f(b)<0$ thì phương trình $f(x)=0$ có nghiệm trong $(a;b)$.",
 ], (lambda A: S(360, 150, A.axes(), A.plot(lambda x: 1 / x, 0.18, 5), A.plot(lambda x: 1 / x, -5, -0.18), T(300, 120, "y = 1/x", "t sm a"), T(A.X(0.35) + 18, 18, "→ +∞", "t sm"), cap="Giới hạn vô cực của 1/x"))(Ax(180, 75, 30, 12, -5.5, 5.5, -5.5, 5.5))))
G11.append(("Chương VI. Hàm số mũ và hàm số lôgarit", [
  r"Luỹ thừa số mũ thực: $a^{m}a^{n}=a^{m+n}$, $(a^m)^n=a^{mn}$; $a^{\frac mn}=\sqrt[n]{a^m}$.",
  r"$\log_ab=c\iff a^c=b$ ($0<a\ne1, b>0$). $\log_a(bc)=\log_ab+\log_ac$; $\log_a\dfrac bc=\log_ab-\log_ac$; $\log_ab^\alpha=\alpha\log_ab$; $\log_ab=\dfrac{\log_cb}{\log_ca}$.",
  r"$y=a^x$ và $y=\log_ax$: đồng biến khi $a>1$, nghịch biến khi $0<a<1$; đồ thị đối xứng nhau qua $y=x$.",
  r"$a^x=b\iff x=\log_ab$ ($b>0$); $\log_ax=b\iff x=a^b$. Bất phương trình: chú ý chiều khi $0<a<1$.",
 ], (lambda A: S(360, 160, A.axes(), A.plot(lambda x: 2 ** x, -3, 2.4), A.plot(lambda x: math.log2(x) if x > 0 else None, 0.05, 5, "s g"), A.plot(lambda x: x, -2, 4.2, "s d"), A.pt(0, 1, "", 0, 0), A.pt(1, 0, "", 0, 0),
    T(205, 22, "y = 2ˣ", "t sm a"), T(330, 70, "y = log₂x", "t sm g"), T(300, 30, "y = x", "t sm"), cap="Hàm số mũ và lôgarit đối xứng qua y = x"))(Ax(140, 100, 30, 22, -3.5, 5.5, -3.5, 4.5))))
G11.append(("Chương VII. Quan hệ vuông góc trong không gian", [
  r"Góc giữa hai đường thẳng; $a\perp b$ khi góc bằng $90^\circ$.",
  r"<b>Đường thẳng vuông góc mặt phẳng</b>: $d$ vuông góc với hai đường cắt nhau trong $(P)$ thì $d\perp(P)$. Định lí ba đường vuông góc.",
  r"Góc giữa đường thẳng và mặt phẳng là góc giữa đường thẳng và hình chiếu của nó.",
  r"<b>Hai mặt phẳng vuông góc</b>: mặt này chứa một đường vuông góc với mặt kia. Góc nhị diện.",
  r"<b>Khoảng cách</b> từ điểm đến mặt phẳng; giữa hai đường chéo nhau. Thể tích: chóp $V=\tfrac13Bh$, lăng trụ $V=Bh$.",
 ], (lambda: S(360, 160, *(lambda V: [solid(V, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)], hidden=[(3, 0), (2, 3), (3, 4)], ox=70, oy=140, k=1,
    labels={4: ("S", 0, -8), 0: ("A", -10, 12), 1: ("B", 8, 12), 2: ("C", 12, 0), 3: ("D", -12, 0)})[0], sq(*iso(0, 0, 0, 70, 140), (0, -1), (1, 0), 9)])([(0, 0, 0), (140, 0, 0), (140, 110, 0), (0, 110, 0), (0, 0, 110)]),
    T(290, 60, "SA ⊥ (ABCD)", "t sm a"), T(290, 85, "V = ⅓·S_ABCD·SA", "t sm"), cap="Hình chóp có cạnh bên vuông góc với đáy"))()))
G11.append(("Chương VIII. Các quy tắc tính xác suất", [
  r"Biến cố hợp $A\cup B$, giao $A\cap B$; $A,B$ <b>xung khắc</b> khi $A\cap B=\varnothing$.",
  r"<b>Quy tắc cộng</b>: $P(A\cup B)=P(A)+P(B)-P(AB)$ (xung khắc thì $P(AB)=0$).",
  r"$A,B$ <b>độc lập</b> khi việc xảy ra của biến cố này không ảnh hưởng xác suất biến cố kia; khi đó <b>quy tắc nhân</b> $P(AB)=P(A)P(B)$.",
  r"Dùng sơ đồ hình cây để tính xác suất của các biến cố phức hợp.",
 ], S(360, 130, R(20, 10, 230, 110, "s thin", 10), C(105, 65, 45, "s f1"), C(165, 65, 45, "s f2"), T(85, 70, "A", "t it"), T(190, 70, "B", "t it"), T(135, 70, "AB", "t sm a"), T(305, 55, "P(A∪B) =", "t sm"), T(305, 75, "P(A)+P(B)−P(AB)", "t sm a"), cap="Quy tắc cộng xác suất")))
G11.append(("Chương IX. Đạo hàm", [
  r"$f'(x_0)=\lim\limits_{\Delta x\to0}\dfrac{f(x_0+\Delta x)-f(x_0)}{\Delta x}$; ý nghĩa hình học: hệ số góc tiếp tuyến; ý nghĩa vật lí: vận tốc tức thời $v=s'(t)$.",
  r"<b>Tiếp tuyến</b> tại $M(x_0;y_0)$: $y=f'(x_0)(x-x_0)+y_0$.",
  r"$(x^n)'=nx^{n-1}$, $(\sqrt x)'=\dfrac1{2\sqrt x}$, $(\sin x)'=\cos x$, $(\cos x)'=-\sin x$, $(e^x)'=e^x$, $(\ln x)'=\dfrac1x$.",
  r"$(u\pm v)'=u'\pm v'$, $(uv)'=u'v+uv'$, $\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}$; hàm hợp $(f(u))'=f'(u)\cdot u'$. Đạo hàm cấp hai: gia tốc $a=v'(t)$.",
 ], (lambda A: S(360, 160, A.axes(), A.plot(lambda x: 0.5 * x * x, -2.4, 3), A.plot(lambda x: 2 * x - 2, 0, 3.2, "s g w"), A.pt(2, 2, "M", -16, -6), T(300, 30, "tiếp tuyến tại M:", "t sm g"), T(300, 48, "y = 2x − 2", "t sm g"), cap="Tiếp tuyến của đồ thị"))(Ax(140, 110, 36, 22, -2.6, 3.5, -1.5, 4.4))))

G12 = []
G12.append(("Chương I. Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số", [
  r"$f'(x)>0$ trên khoảng $K$ thì $f$ đồng biến; $f'(x)<0$ thì nghịch biến. Lập bảng biến thiên.",
  r"<b>Cực trị</b>: $f'$ đổi dấu từ $+$ sang $-$ tại $x_0$ ⇒ cực đại; từ $-$ sang $+$ ⇒ cực tiểu.",
  r"<b>GTLN, GTNN</b> trên $[a;b]$: so sánh $f$ tại các điểm tới hạn trong $(a;b)$ và tại $a,b$.",
  r"<b>Tiệm cận</b>: đứng $x=x_0$ khi $\lim\limits_{x\to x_0^\pm}f(x)=\pm\infty$; ngang $y=y_0$ khi $\lim\limits_{x\to\pm\infty}f(x)=y_0$; xiên $y=ax+b$.",
  r"Khảo sát và vẽ đồ thị $y=ax^3+bx^2+cx+d$, $y=\dfrac{ax+b}{cx+d}$, $y=\dfrac{ax^2+bx+c}{mx+n}$; bài toán tối ưu thực tế.",
 ], (lambda A: S(360, 160, A.axes(), A.plot(lambda x: x ** 3 - 3 * x, -2.2, 2.2), A.pt(-1, 2, "CĐ (−1; 2)", -60, -8), A.pt(1, -2, "CT (1; −2)", 8, 14), A.dash(-1, 2), A.dash(1, -2), T(310, 30, "y = x³ − 3x", "t sm a"), cap="Cực đại, cực tiểu của hàm bậc ba"))(Ax(180, 80, 45, 22, -2.6, 2.8, -3, 3))))
G12.append(("Chương II. Vectơ và hệ trục toạ độ trong không gian", [
  r"Vectơ trong không gian: quy tắc ba điểm, hình bình hành, <b>quy tắc hình hộp</b> $\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AA'}=\overrightarrow{AC'}$.",
  r"Hệ trục $Oxyz$: $\vec u=(x;y;z)\iff\vec u=x\vec i+y\vec j+z\vec k$; $\overrightarrow{AB}=(x_B-x_A;y_B-y_A;z_B-z_A)$.",
  r"$\vec a\cdot\vec b=xx'+yy'+zz'$; $|\vec a|=\sqrt{x^2+y^2+z^2}$; $\cos(\vec a,\vec b)=\dfrac{\vec a\cdot\vec b}{|\vec a||\vec b|}$.",
  r"Trung điểm $I\left(\tfrac{x_A+x_B}2;\tfrac{y_A+y_B}2;\tfrac{z_A+z_B}2\right)$; trọng tâm tam giác: trung bình cộng toạ độ ba đỉnh.",
 ], (lambda: (lambda o: S(360, 160, Ar(*o, *oz(150, 0, 0, *o), "s ax"), Ar(*o, *oz(0, 170, 0, *o), "s ax"), Ar(*o, *oz(0, 0, 120, *o), "s ax"), T(o[0] - 10, o[1] + 14, "O", "t sm"),
    T(*[a + b for a, b in zip(oz(150, 0, 0, *o), (8, 14))], "x", "t it"), T(*[a + b for a, b in zip(oz(0, 170, 0, *o), (8, -2))], "y", "t it"), T(*[a + b for a, b in zip(oz(0, 0, 120, *o), (-10, 0))], "z", "t it"),
    Ar(*o, *oz(100, 90, 70, *o), "s a w"), L(*oz(100, 90, 70, *o), *oz(100, 90, 0, *o), "s d"), L(*oz(100, 90, 0, *o), *oz(100, 0, 0, *o), "s d"), L(*oz(100, 90, 0, *o), *oz(0, 90, 0, *o), "s d"),
    D(*oz(100, 90, 70, *o), "dot a"), T(*[a + b for a, b in zip(oz(100, 90, 70, *o), (10, -6))], "M(x; y; z)", "t sm a", "start"), cap="Hệ trục toạ độ Oxyz"))((120, 115)))()))
G12.append(("Chương III. Các số đặc trưng đo mức độ phân tán của mẫu số liệu ghép nhóm", [
  r"<b>Khoảng biến thiên</b> $R=a_{k+1}-a_1$ (đầu mút phải nhóm cuối trừ đầu mút trái nhóm đầu).",
  r"<b>Khoảng tứ phân vị</b> $\Delta_Q=Q_3-Q_1$ (tính $Q_1,Q_3$ theo công thức của mẫu ghép nhóm).",
  r"<b>Phương sai</b> $s^2=\dfrac1n\sum n_i(c_i-\bar x)^2=\dfrac1n\sum n_ic_i^2-\bar x^2$; <b>độ lệch chuẩn</b> $s=\sqrt{s^2}$.",
  r"Độ lệch chuẩn càng lớn thì số liệu càng phân tán; dùng để so sánh độ ổn định (ví dụ kết quả thi của hai nhóm).",
 ], S(360, 140, Ar(30, 120, 340, 120, "s"), *[R(45 + 22 * i, 120 - v, 22, v, "s f1") for i, v in enumerate([10, 30, 70, 95, 70, 30, 10])], *[R(205 + 18 * i, 120 - v, 18, v, "s f2") for i, v in enumerate([25, 35, 45, 50, 45, 35, 25])],
    T(122, 135, "s nhỏ: tập trung", "t sm a"), T(268, 135, "s lớn: phân tán", "t sm g"), cap="So sánh độ phân tán")))
G12.append(("Chương IV. Nguyên hàm và tích phân", [
  r"$F$ là nguyên hàm của $f$ khi $F'(x)=f(x)$: $\int f(x)dx=F(x)+C$.",
  r"$\int x^\alpha dx=\dfrac{x^{\alpha+1}}{\alpha+1}+C$ ($\alpha\ne-1$); $\int\dfrac1xdx=\ln|x|+C$; $\int e^xdx=e^x+C$; $\int a^xdx=\dfrac{a^x}{\ln a}+C$; $\int\sin xdx=-\cos x+C$; $\int\cos xdx=\sin x+C$.",
  r"<b>Tích phân</b> $\int_a^bf(x)dx=F(b)-F(a)$ (Newton – Leibniz); tính chất tuyến tính và cộng đoạn.",
  r"<b>Diện tích</b> hình phẳng $S=\int_a^b|f(x)-g(x)|dx$; <b>thể tích</b> vật thể tròn xoay $V=\pi\int_a^bf^2(x)dx$.",
 ], (lambda A: S(360, 160, P([(A.X(0.5), A.oy)] + [(A.X(0.5 + 2.5 * i / 40), A.Y(0.25 * (0.5 + 2.5 * i / 40) ** 2 + 0.5)) for i in range(41)] + [(A.X(3), A.oy)], "s f1 thin"), A.axes(), A.plot(lambda x: 0.25 * x * x + 0.5, -0.5, 3.6),
    L(A.X(0.5), A.oy, A.X(0.5), A.Y(0.5625), "s d"), L(A.X(3), A.oy, A.X(3), A.Y(2.75), "s d"), T(A.X(0.5), A.oy + 16, "a", "t it"), T(A.X(3), A.oy + 16, "b", "t it"), T(A.X(1.8), A.Y(0.6), "S", "t b a"), T(300, 30, "S = ∫ₐᵇ f(x)dx", "t sm a"), cap="Diện tích hình thang cong"))(Ax(70, 130, 60, 32, -0.5, 3.9, -0.3, 3.6))))
G12.append(("Chương V. Phương pháp toạ độ trong không gian", [
  r"<b>Mặt phẳng</b> qua $M_0$ có pháp tuyến $\vec n=(A;B;C)$: $A(x-x_0)+B(y-y_0)+C(z-z_0)=0$. Pháp tuyến từ hai vectơ chỉ phương: $\vec n=[\vec u,\vec v]$.",
  r"Mặt phẳng theo đoạn chắn: $\dfrac xa+\dfrac yb+\dfrac zc=1$. Khoảng cách $d(M,(P))=\dfrac{|Ax_0+By_0+Cz_0+D|}{\sqrt{A^2+B^2+C^2}}$.",
  r"<b>Đường thẳng</b> qua $M_0$, chỉ phương $\vec u=(a;b;c)$: $\begin{cases}x=x_0+at\\y=y_0+bt\\z=z_0+ct\end{cases}$ hoặc chính tắc $\dfrac{x-x_0}a=\dfrac{y-y_0}b=\dfrac{z-z_0}c$.",
  r"Góc giữa hai đường thẳng, giữa đường thẳng và mặt phẳng ($\sin\varphi=\dfrac{|\vec u\cdot\vec n|}{|\vec u||\vec n|}$), giữa hai mặt phẳng.",
  r"<b>Mặt cầu</b> tâm $I(a;b;c)$ bán kính $R$: $(x-a)^2+(y-b)^2+(z-c)^2=R^2$.",
 ], (lambda o: S(360, 160, Ar(*o, *oz(150, 0, 0, *o), "s ax"), Ar(*o, *oz(0, 170, 0, *o), "s ax"), Ar(*o, *oz(0, 0, 120, *o), "s ax"), T(o[0] - 10, o[1] + 14, "O", "t sm"),
    P([oz(120, 0, 0, *o), oz(0, 140, 0, *o), oz(0, 0, 95, *o)], "s f1"), *[D(*oz(*v, *o), "dot a") for v in [(120, 0, 0), (0, 140, 0), (0, 0, 95)]],
    T(*[a + b for a, b in zip(oz(120, 0, 0, *o), (-30, 4))], "A(a;0;0)", "t sm"), T(*[a + b for a, b in zip(oz(0, 140, 0, *o), (0, 18))], "B(0;b;0)", "t sm"), T(*[a + b for a, b in zip(oz(0, 0, 95, *o), (-34, 0))], "C(0;0;c)", "t sm"),
    T(300, 25, "x/a + y/b + z/c = 1", "t sm a"), cap="Mặt phẳng theo đoạn chắn"))((110, 115))))
G12.append(("Chương VI. Xác suất có điều kiện", [
  r"<b>Xác suất có điều kiện</b> của $A$ khi biết $B$ đã xảy ra: $P(A|B)=\dfrac{P(AB)}{P(B)}$ ($P(B)>0$).",
  r"<b>Công thức nhân</b>: $P(AB)=P(B)\cdot P(A|B)$.",
  r"<b>Xác suất toàn phần</b>: $P(A)=P(B)P(A|B)+P(\overline B)P(A|\overline B)$.",
  r"<b>Công thức Bayes</b>: $P(B|A)=\dfrac{P(B)P(A|B)}{P(B)P(A|B)+P(\overline B)P(A|\overline B)}$. Dùng sơ đồ hình cây để tính.",
 ], S(360, 150, D(40, 75), L(40, 75, 120, 35, "s"), L(40, 75, 120, 115, "s"), T(78, 45, "P(B)", "t sm a"), T(78, 112, "P(B̄)", "t sm a"), T(128, 39, "B", "t b"), T(128, 119, "B̄", "t b"),
    L(140, 35, 230, 15, "s"), L(140, 35, 230, 55, "s"), L(140, 115, 230, 95, "s"), L(140, 115, 230, 135, "s"), T(185, 18, "P(A|B)", "t sm"), T(185, 132, "P(Ā|B̄)", "t sm"),
    T(240, 19, "A", "t b g", "start"), T(240, 59, "Ā", "t b", "start"), T(240, 99, "A", "t b g", "start"), T(240, 139, "Ā", "t b", "start"), T(310, 78, "P(A) = tổng", "t sm g"), T(310, 95, "các nhánh A", "t sm g"), cap="Sơ đồ cây: xác suất toàn phần")))
