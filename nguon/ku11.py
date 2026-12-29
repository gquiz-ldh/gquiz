from ku_common import *

def pyr4(ox, oy, k=1, top=(50, 35, 95), lab=True, extra=r""):
    V = [(0, 0, 0), (100, 0, 0), (100, 70, 0), (0, 70, 0), top]
    E = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)]
    out, pts = solid(V, E, hidden={(2, 3), (3, 0), (3, 4)}, ox=ox, oy=oy, k=k,
                     labels={0: (r"A", -8, 12), 1: (r"B", 8, 12), 2: (r"C", 10, 4), 3: (r"D", -10, 0), 4: (r"S", 0, -8)} if lab else None)
    return out, pts

def sab(ox, oy):  # hình chóp S.ABCD có SA ⊥ đáy
    V = [(0, 0, 0), (100, 0, 0), (100, 70, 0), (0, 70, 0), (0, 0, 95)]
    E = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)]
    return solid(V, E, hidden={(2, 3), (3, 0), (0, 4) if False else (9, 9)}, ox=ox, oy=oy,
                 labels={0: (r"A", -8, 12), 1: (r"B", 8, 12), 2: (r"C", 10, 4), 3: (r"D", -10, 0), 4: (r"S", 0, -8)})

U11 = {}
axt = Ax(175, 70, 26, 40, -6.6, 6.6, -1.3, 1.4)
# ---------- Chương I. Lượng giác ----------
U11[0] = [
U(r"Góc lượng giác. Giá trị lượng giác", [
  r"Góc lượng giác $(Ou,Ov)$ có số đo $\alpha+k360^\circ$ ($k\in\mathbb Z$). Đổi đơn vị: $180^\circ=\pi$ rad.",
  r"Trên đường tròn lượng giác, điểm $M$ biểu diễn góc $\alpha$ có toạ độ $(\cos\alpha;\sin\alpha)$; $\tan\alpha=\dfrac{\sin\alpha}{\cos\alpha}$, $\cot\alpha=\dfrac{\cos\alpha}{\sin\alpha}$.",
  r"$-1\le\sin\alpha,\cos\alpha\le1$; $\sin^2\alpha+\cos^2\alpha=1$; $1+\tan^2\alpha=\dfrac1{\cos^2\alpha}$.",
  r"Góc liên quan đặc biệt: đối nhau ($\cos$ bằng), bù nhau ($\sin$ bằng), phụ nhau (sin bằng cos), hơn kém $\pi$ ($\tan$ bằng).",
 ], S(360, 150, (lambda A: A.axes() + C(A.ox, A.oy, 60, r"s") + L(A.ox, A.oy, A.X(math.cos(0.8)), A.Y(math.sin(0.8)), r"s a w") + A.pt(math.cos(0.8), math.sin(0.8), r"M") + A.dash(math.cos(0.8), math.sin(0.8)) + arc(A.ox, A.oy, 16, 0, 46) + T(A.ox + 24, A.oy - 6, r"$\alpha$", r"t sm a", r"start") + T(A.X(1) + 6, A.oy + 14, r"A(1; 0)", r"t sm", r"start"))(Ax(120, 75, 60, 60, -1.3, 1.5, -1.2, 1.2)), T(290, 50, r"$M(\cos\alpha;\sin\alpha)$", r"t sm a"), T(290, 85, r"$180^\circ=\pi\ \text{rad}$", r"t sm"), cap=r"Đường tròn lượng giác"),
 [(r"Đổi độ – radian, biểu diễn góc", r"$a^\circ=\dfrac{a\pi}{180}$ rad.",
   [(r"Đổi $135^\circ$ sang radian và $\dfrac{7\pi}6$ sang độ.", r"$135^\circ=\dfrac{3\pi}4$; $\dfrac{7\pi}6=210^\circ$.")]),
  (r"Tính giá trị lượng giác", r"Xác định dấu theo góc phần tư rồi dùng hệ thức cơ bản.",
   [(r"Cho $\cos\alpha=-\dfrac35$, $\pi<\alpha<\dfrac{3\pi}2$. Tính $\sin\alpha$, $\tan\alpha$.", r"Góc phần tư III: $\sin\alpha<0$ ⇒ $\sin\alpha=-\dfrac45$; $\tan\alpha=\dfrac43$.")]),
 ]),
U(r"Công thức lượng giác", [
  r"<b>Cộng</b>: $\cos(a\pm b)=\cos a\cos b\mp\sin a\sin b$; $\sin(a\pm b)=\sin a\cos b\pm\cos a\sin b$; $\tan(a\pm b)=\dfrac{\tan a\pm\tan b}{1\mp\tan a\tan b}$.",
  r"<b>Nhân đôi</b>: $\sin2a=2\sin a\cos a$; $\cos2a=\cos^2a-\sin^2a=2\cos^2a-1=1-2\sin^2a$.",
  r"<b>Biến đổi tích thành tổng</b>: $\cos a\cos b=\dfrac12[\cos(a-b)+\cos(a+b)]$, …",
  r"<b>Tổng thành tích</b>: $\cos u+\cos v=2\cos\dfrac{u+v}2\cos\dfrac{u-v}2$; $\sin u+\sin v=2\sin\dfrac{u+v}2\cos\dfrac{u-v}2$.",
 ], S(360, 100, T(180, 30, r"$\sin2a=2\sin a\cos a$", r"t b a"), T(180, 70, r"$\cos2a=2\cos^2a-1$", r"t b"), cap=r"Công thức nhân đôi"),
 [(r"Tính giá trị", r"Tách góc thành tổng/hiệu các góc đặc biệt.",
   [(r"Tính $\cos15^\circ$.", r"$\cos(45^\circ-30^\circ)=\dfrac{\sqrt2}2\cdot\dfrac{\sqrt3}2+\dfrac{\sqrt2}2\cdot\dfrac12=\dfrac{\sqrt6+\sqrt2}4$.")]),
  (r"Công thức nhân đôi", r"Tìm $\sin a$, $\cos a$ trước.",
   [(r"Cho $\sin a=\dfrac35$, $0<a<\dfrac\pi2$. Tính $\sin2a$, $\cos2a$.", r"$\cos a=\dfrac45$; $\sin2a=\dfrac{24}{25}$; $\cos2a=1-2\cdot\dfrac9{25}=\dfrac7{25}$.")]),
  (r"Rút gọn, chứng minh đẳng thức", r"Dùng công thức biến đổi phù hợp.",
   [(r"Rút gọn $A=\dfrac{\sin2a}{1+\cos2a}$.", r"$=\dfrac{2\sin a\cos a}{2\cos^2a}=\tan a$.")]),
 ]),
U(r"Hàm số lượng giác", [
  r"$y=\sin x$, $y=\cos x$: tập xác định $\mathbb R$, tập giá trị $[-1;1]$, tuần hoàn chu kì $2\pi$. $\sin$ là hàm lẻ, $\cos$ là hàm chẵn.",
  r"$y=\tan x$: $D=\mathbb R\setminus\{\tfrac\pi2+k\pi\}$; $y=\cot x$: $D=\mathbb R\setminus\{k\pi\}$; tuần hoàn chu kì $\pi$, tập giá trị $\mathbb R$.",
  r"$y=\sin x$ đồng biến trên $\left(-\dfrac\pi2+k2\pi;\dfrac\pi2+k2\pi\right)$.",
 ], S(360, 140, axt.axes(ticks=False), axt.plot(math.sin, -6.5, 6.5), axt.plot(math.cos, -6.5, 6.5, r"s g w"), T(310, 12, r"$y=\sin x$", r"t sm a"), T(330, 125, r"$y=\cos x$", r"t sm g"), T(axt.X(math.pi), axt.oy + 16, r"$\pi$", r"t sm"), T(axt.X(-math.pi), axt.oy + 16, r"$-\pi$", r"t sm"), cap=r"Đồ thị y = sin x và y = cos x"),
 [(r"Tìm tập xác định", r"Mẫu khác 0; $\tan$ cần $\cos x\ne0$.",
   [(r"Tìm tập xác định của $y=\dfrac{1}{\sin x-1}$.", r"$\sin x\ne1\iff x\ne\dfrac\pi2+k2\pi$.")]),
  (r"Giá trị lớn nhất, nhỏ nhất", r"Dùng $-1\le\sin x\le1$.",
   [(r"Tìm GTLN, GTNN của $y=3-2\cos x$.", r"$1\le y\le5$: GTLN 5 khi $\cos x=-1$; GTNN 1 khi $\cos x=1$.")]),
 ]),
U(r"Phương trình lượng giác cơ bản", [
  r"$\sin x=\sin\alpha\iff x=\alpha+k2\pi$ hoặc $x=\pi-\alpha+k2\pi$.",
  r"$\cos x=\cos\alpha\iff x=\pm\alpha+k2\pi$.",
  r"$\tan x=\tan\alpha\iff x=\alpha+k\pi$; $\cot x=\cot\alpha\iff x=\alpha+k\pi$.",
  r"$\sin x=m$ có nghiệm khi $|m|\le1$. Dùng máy tính để tìm $\alpha$ khi $m$ không đặc biệt.",
 ], S(360, 140, axt.axes(ticks=False), axt.plot(math.sin, -6.5, 6.5), L(axt.X(-6.6), axt.Y(0.5), axt.X(6.6), axt.Y(0.5), r"s d g"), *[axt.pt(x, 0.5, c=r"dot a") for x in (math.pi / 6, 5 * math.pi / 6, math.pi / 6 - 2 * math.pi, 5 * math.pi / 6 - 2 * math.pi)], T(320, 12, r"$y=\tfrac12$", r"t sm g"), cap=r"Nghiệm của sin x = 1/2"),
 [(r"Giải phương trình cơ bản", r"Đưa về dạng $\sin x=\sin\alpha$.",
   [(r"Giải $\sin x=\dfrac12$.", r"$x=\dfrac\pi6+k2\pi$ hoặc $x=\dfrac{5\pi}6+k2\pi$ ($k\in\mathbb Z$).")]),
  (r"Phương trình dạng $\cos(ax+b)=m$", r"Giải theo $ax+b$ rồi suy ra $x$.",
   [(r"Giải $\cos\left(2x-\dfrac\pi3\right)=-1$.", r"$2x-\dfrac\pi3=\pi+k2\pi\iff x=\dfrac{2\pi}3+k\pi$.")]),
  (r"Nghiệm trong khoảng cho trước", r"Giải tổng quát rồi chọn $k$.",
   [(r"Tìm nghiệm của $\tan x=1$ trong $(0;2\pi)$.", r"$x=\dfrac\pi4+k\pi$ ⇒ $x=\dfrac\pi4$; $x=\dfrac{5\pi}4$.")]),
 ]),
]
# ---------- Chương II. Dãy số ----------
U11[1] = [
U(r"Dãy số", [
  r"Dãy số là hàm số $u:\mathbb N^*\to\mathbb R$, viết $(u_n)$; $u_n$ là số hạng tổng quát.",
  r"Cho dãy số bằng công thức số hạng tổng quát, hệ thức truy hồi, mô tả.",
  r"Dãy tăng: $u_{n+1}>u_n$; giảm: $u_{n+1}<u_n$. Bị chặn trên/dưới/bị chặn.",
 ], S(360, 120, (lambda A: A.axes(r"n", r"uₙ") + r"".join(A.pt(n, 3 - 2 / n, c=r"dot a") for n in range(1, 9)) + L(A.X(0), A.Y(3), A.X(9), A.Y(3), r"s d"))(Ax(40, 105, 34, 28, -0.5, 9.3, -0.4, 3.3)), T(290, 95, r"$u_n=3-\dfrac2n$", r"t sm a"), cap=r"Dãy số tăng và bị chặn trên"),
 [(r"Tìm số hạng, công thức", r"Thay $n$; dự đoán quy luật.",
   [(r"Cho $u_1=2$, $u_{n+1}=2u_n-1$. Tính $u_2,u_3,u_4$.", r"$u_2=3$, $u_3=5$, $u_4=9$.")]),
  (r"Xét tính tăng, giảm", r"Xét hiệu $u_{n+1}-u_n$ hoặc tỉ số.",
   [(r"Xét tính đơn điệu của $u_n=\dfrac{n}{n+1}$.", r"$u_{n+1}-u_n=\dfrac{1}{(n+1)(n+2)}>0$ ⇒ dãy tăng.")]),
 ]),
U(r"Cấp số cộng", [
  r"$u_{n+1}=u_n+d$ ($d$: công sai). $u_n=u_1+(n-1)d$.",
  r"Tính chất: $u_k=\dfrac{u_{k-1}+u_{k+1}}2$.",
  r"Tổng $n$ số hạng đầu: $S_n=\dfrac{n(u_1+u_n)}2=\dfrac{n[2u_1+(n-1)d]}2$.",
 ], S(360, 100, *[R(20 + 50 * i, 70 - 10 * i, 40, 10 + 10 * i, r"s f1") for i in range(6)], T(110, 28, r"$u_n=u_1+(n-1)d$", r"t sm a"), cap=r"Cấp số cộng: mỗi bậc thêm d"),
 [(r"Tìm số hạng, công sai", r"Lập hệ theo $u_1$, $d$.",
   [(r"Cấp số cộng có $u_3=7$, $u_8=22$. Tìm $u_1$, $d$.", r"$\begin{cases}u_1+2d=7\\u_1+7d=22\end{cases}$ ⇒ $d=3$, $u_1=1$.")]),
  (r"Tính tổng", r"Áp dụng $S_n$.",
   [(r"Tính tổng $1+4+7+\dots+100$.", r"$d=3$, $100=1+(n-1)3\Rightarrow n=34$; $S=\dfrac{34\cdot101}2=1717$.")]),
 ]),
U(r"Cấp số nhân", [
  r"$u_{n+1}=u_n\cdot q$ ($q$: công bội). $u_n=u_1q^{n-1}$.",
  r"Tính chất: $u_k^2=u_{k-1}u_{k+1}$.",
  r"$S_n=u_1\dfrac{1-q^n}{1-q}$ ($q\ne1$).",
 ], S(360, 110, *[R(20 + 45 * i, 95 - 2.5 * 2 ** i, 35, 2.5 * 2 ** i, r"s f2") for i in range(6)], T(110, 28, r"$u_n=u_1q^{n-1}$", r"t sm a"), cap=r"Cấp số nhân công bội 2"),
 [(r"Tìm số hạng, công bội", r"Lập hệ, chia vế để khử $u_1$.",
   [(r"Cấp số nhân có $u_2=6$, $u_5=48$. Tìm $u_1$, $q$.", r"$q^3=8\Rightarrow q=2$, $u_1=3$.")]),
  (r"Bài toán tăng trưởng", r"Sau mỗi kì nhân với $(1+r)$.",
   [(r"Gửi 100 triệu đồng, lãi suất 6%/năm, lãi nhập gốc. Sau 5 năm có bao nhiêu?", r"$100\cdot1{,}06^5\approx133{,}8$ triệu đồng.")]),
 ]),
]
# ---------- Chương III. Ghép nhóm ----------
U11[2] = [
U(r"Mẫu số liệu ghép nhóm", [
  r"Số liệu được chia thành các nhóm $[a_1;a_2),[a_2;a_3),\dots$ với tần số $n_1,n_2,\dots$",
  r"<b>Giá trị đại diện</b> của nhóm $[a_i;a_{i+1})$ là $c_i=\dfrac{a_i+a_{i+1}}2$.",
  r"Ghép nhóm khi số liệu nhiều, giá trị phân tán (thường chia các nhóm có độ dài bằng nhau).",
 ], S(360, 120, table(20, 20, [[r"Nhóm", r"[40;50)", r"[50;60)", r"[60;70)", r"[70;80)"], [r"Tần số", r"4", r"10", r"12", r"4"]], [60, 65, 65, 65, 65], 28), cap=r"Bảng tần số ghép nhóm"),
 [(r"Lập bảng ghép nhóm", r"Chọn độ dài nhóm, đếm số giá trị mỗi nhóm.",
   [(r"Tính giá trị đại diện của các nhóm trong bảng trên.", r"$45;\ 55;\ 65;\ 75$.")]),
 ]),
U(r"Các số đặc trưng của mẫu ghép nhóm", [
  r"<b>Số trung bình</b> $\bar x=\dfrac{n_1c_1+\dots+n_kc_k}n$.",
  r"<b>Trung vị</b>: nhóm chứa trung vị $[a_p;a_{p+1})$ là nhóm đầu tiên có tần số tích luỹ $\ge\dfrac n2$; $M_e=a_p+\dfrac{\frac n2-(n_1+\dots+n_{p-1})}{n_p}(a_{p+1}-a_p)$.",
  r"Tứ phân vị $Q_1$, $Q_3$ tính tương tự với $\dfrac n4$, $\dfrac{3n}4$.",
  r"<b>Mốt</b>: nhóm $[a_j;a_{j+1})$ có tần số lớn nhất; $M_o=a_j+\dfrac{n_j-n_{j-1}}{(n_j-n_{j-1})+(n_j-n_{j+1})}h$.",
 ], S(360, 130, L(30, 110, 330, 110), L(30, 110, 30, 15), *[R(40 + 70 * i, 110 - 6 * v, 70, 6 * v, r"s f1" if i != 2 else r"s f2") for i, v in enumerate([4, 10, 12, 4])], *[T(40 + 70 * i, 125, t, r"t sm") for i, t in enumerate([r"40", r"50", r"60", r"70", r"80"])], T(215, 30, r"nhóm chứa mốt", r"t sm g"), cap=r"Nhóm có tần số lớn nhất chứa mốt"),
 [(r"Tính số trung bình", r"Dùng giá trị đại diện.",
   [(r"Với bảng $[40;50)$: 4, $[50;60)$: 10, $[60;70)$: 12, $[70;80)$: 4. Tính $\bar x$.", r"$\bar x=\dfrac{4\cdot45+10\cdot55+12\cdot65+4\cdot75}{30}=\dfrac{1810}{30}\approx60{,}3$.")]),
  (r"Tính trung vị, mốt", r"Xác định nhóm rồi áp dụng công thức.",
   [(r"Tính trung vị và mốt của mẫu trên.", r"$\dfrac n2=15$; tích luỹ 4, 14, 26 ⇒ nhóm $[60;70)$: $M_e=60+\dfrac{15-14}{12}\cdot10\approx60{,}83$.<br>Mốt: nhóm $[60;70)$, $M_o=60+\dfrac{12-10}{(12-10)+(12-4)}\cdot10=62$.")]),
 ]),
]
# ---------- Chương IV. Quan hệ song song ----------
U11[3] = [
U(r"Đường thẳng và mặt phẳng. Hình chóp, hình tứ diện", [
  r"Các tính chất thừa nhận: qua ba điểm không thẳng hàng có duy nhất một mặt phẳng; nếu đường thẳng có hai điểm thuộc mặt phẳng thì mọi điểm của nó thuộc mặt phẳng.",
  r"Mặt phẳng xác định bởi: ba điểm không thẳng hàng; một đường thẳng và một điểm ngoài nó; hai đường thẳng cắt nhau.",
  r"<b>Giao tuyến</b> của hai mặt phẳng: tìm hai điểm chung. <b>Giao điểm</b> của đường thẳng $a$ và mp $(P)$: tìm đường thẳng $b\subset(P)$ cắt $a$.",
 ], S(360, 150, pyr4(40, 130)[0], T(290, 60, r"$(SAC)\cap(SBD)=SO$", r"t sm a"), cap=r"Hình chóp S.ABCD"),
 [(r"Tìm giao tuyến", r"Tìm hai điểm chung của hai mặt phẳng.",
   [(r"Hình chóp $S.ABCD$ đáy là tứ giác có $AC$ cắt $BD$ tại $O$. Tìm giao tuyến của $(SAC)$ và $(SBD)$.", r"$S$ và $O$ là hai điểm chung ⇒ giao tuyến là $SO$.")]),
  (r"Tìm giao điểm của đường thẳng và mặt phẳng", r"Chọn mặt phẳng phụ chứa đường thẳng, tìm giao tuyến.",
   [(r"Gọi $M$ là trung điểm $SC$. Tìm giao điểm của $AM$ với $(SBD)$.", r"$AM\subset(SAC)$; $(SAC)\cap(SBD)=SO$. Gọi $I=AM\cap SO$ thì $I$ là giao điểm cần tìm.")]),
 ]),
U(r"Hai đường thẳng song song. Đường thẳng song song với mặt phẳng", [
  r"Hai đường thẳng song song: cùng nằm trong một mặt phẳng và không có điểm chung. Hai đường thẳng chéo nhau: không cùng nằm trong mặt phẳng nào.",
  r"Hai mặt phẳng cắt nhau lần lượt chứa hai đường thẳng song song thì giao tuyến song song (hoặc trùng) với hai đường thẳng đó.",
  r"$a\parallel(P)$ nếu $a\not\subset(P)$ và $a\parallel b$ với $b\subset(P)$. Nếu $a\parallel(P)$, mp $(Q)$ chứa $a$ cắt $(P)$ theo giao tuyến $d$ thì $d\parallel a$.",
 ], S(360, 140, P([(20, 120), (230, 120), (300, 70), (90, 70)], r"s f2"), L(60, 105, 230, 105, r"s"), L(70, 40, 240, 40, r"s a w"), T(250, 45, r"a", r"t it a", r"start"), T(240, 110, r"b", r"t it", r"start"), T(285, 115, r"(P)", r"t sm"), T(150, 25, r"$a\parallel b\subset(P)\Rightarrow a\parallel(P)$", r"t sm a"), cap=r"Đường thẳng song song với mặt phẳng"),
 [(r"Chứng minh hai đường thẳng song song", r"Dùng đường trung bình, định lí giao tuyến.",
   [(r"Hình chóp $S.ABCD$ đáy hình bình hành. Tìm giao tuyến của $(SAB)$ và $(SCD)$.", r"$AB\parallel CD$ ⇒ giao tuyến là đường thẳng qua $S$ song song với $AB$.")]),
  (r"Chứng minh đường thẳng song song mặt phẳng", r"Tìm đường thẳng trong mặt phẳng song song với nó.",
   [(r"$M$, $N$ là trung điểm $SA$, $SB$. Chứng minh $MN\parallel(ABCD)$.", r"$MN$ là đường trung bình của $\triangle SAB$ ⇒ $MN\parallel AB\subset(ABCD)$ ⇒ $MN\parallel(ABCD)$.")]),
 ]),
U(r"Hai mặt phẳng song song. Hình lăng trụ. Phép chiếu song song", [
  r"$(P)\parallel(Q)$ nếu $(P)$ chứa hai đường thẳng cắt nhau cùng song song với $(Q)$.",
  r"Hai mặt phẳng song song bị cắt bởi mặt phẳng thứ ba theo hai giao tuyến song song. <b>Định lí Thalès</b> trong không gian.",
  r"Hình lăng trụ: hai đáy là hai đa giác bằng nhau nằm trên hai mặt phẳng song song, các cạnh bên song song và bằng nhau. Hình hộp: lăng trụ có đáy là hình bình hành.",
  r"<b>Phép chiếu song song</b> giữ nguyên tính thẳng hàng, song song, tỉ số độ dài trên đường thẳng; dùng để vẽ hình không gian.",
 ], S(360, 140, solid([(0, 0, 0), (110, 0, 0), (40, 60, 0), (0, 0, 70), (110, 0, 70), (40, 60, 70)], [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)], hidden={(0, 2), (1, 2), (2, 5)}, ox=40, oy=125, labels={3: (r"A'", -10, -4), 0: (r"A", -8, 12), 1: (r"B", 8, 12)})[0], T(290, 60, r"$(ABC)\parallel(A'B'C')$", r"t sm a"), cap=r"Hình lăng trụ tam giác"),
 [(r"Chứng minh hai mặt phẳng song song", r"Tìm hai đường thẳng cắt nhau song song với mặt phẳng kia.",
   [(r"Hình hộp $ABCD.A'B'C'D'$. Chứng minh $(AB'D')\parallel(C'BD)$.", r"$AB'\parallel DC'$ và $AD'\parallel BC'$ (các hình bình hành) ⇒ hai đường cắt nhau của $(AB'D')$ song song với $(C'BD)$.")]),
  (r"Thiết diện", r"Kẻ các giao tuyến song song theo tính chất hai mặt phẳng song song.",
   [(r"Mặt phẳng qua trung điểm $M$ của $SA$ song song với đáy cắt hình chóp $S.ABCD$ theo thiết diện là hình gì?", r"Thiết diện $MNPQ$ với $N,P,Q$ là trung điểm $SB,SC,SD$; đồng dạng với đáy tỉ số $\dfrac12$.")]),
 ]),
]
# ---------- Chương V. Giới hạn ----------
U11[4] = [
U(r"Giới hạn của dãy số", [
  r"$\lim\dfrac1{n^k}=0$ ($k>0$); $\lim q^n=0$ khi $|q|<1$; $\lim c=c$.",
  r"Nếu $\lim u_n=a$, $\lim v_n=b$ thì $\lim(u_n\pm v_n)=a\pm b$, $\lim u_nv_n=ab$, $\lim\dfrac{u_n}{v_n}=\dfrac ab$ ($b\ne0$).",
  r"<b>Cấp số nhân lùi vô hạn</b> ($|q|<1$): $S=\dfrac{u_1}{1-q}$.",
  r"Giới hạn vô cực: $\lim n^k=+\infty$; $\lim q^n=+\infty$ khi $q>1$.",
 ], S(360, 120, (lambda A: A.axes(r"n", r"uₙ") + r"".join(A.pt(n, 2 + (-1) ** n * 1.6 / n, c=r"dot a") for n in range(1, 11)) + L(A.X(0), A.Y(2), A.X(10.5), A.Y(2), r"s d g"))(Ax(30, 110, 30, 25, -0.3, 10.8, -0.3, 3.8)), T(310, 30, r"$u_n\to2$", r"t b g"), cap=r"Dãy số dần tới 2"),
 [(r"Tính giới hạn dạng phân thức", r"Chia tử và mẫu cho luỹ thừa cao nhất của $n$.",
   [(r"Tính $\lim\dfrac{3n^2-n+1}{2n^2+5}$.", r"$=\lim\dfrac{3-\frac1n+\frac1{n^2}}{2+\frac5{n^2}}=\dfrac32$.")]),
  (r"Tổng cấp số nhân lùi vô hạn", r"$S=\dfrac{u_1}{1-q}$.",
   [(r"Tính $1+\dfrac12+\dfrac14+\dots$ và viết $0{,}(3)$ thành phân số.", r"$S=\dfrac1{1-\frac12}=2$. $0{,}(3)=\dfrac{0{,}3}{1-0{,}1}=\dfrac13$.")]),
 ]),
U(r"Giới hạn của hàm số", [
  r"$\lim\limits_{x\to x_0}f(x)=L$; giới hạn một bên $\lim\limits_{x\to x_0^+}$, $\lim\limits_{x\to x_0^-}$. Tồn tại giới hạn khi hai giới hạn một bên bằng nhau.",
  r"Dạng $\dfrac00$: phân tích nhân tử hoặc nhân liên hợp để khử.",
  r"Giới hạn tại vô cực: $\lim\limits_{x\to\pm\infty}\dfrac c{x^k}=0$. Giới hạn vô cực: $\lim\limits_{x\to0^+}\dfrac1x=+\infty$.",
 ], S(360, 130, (lambda A: A.axes() + A.plot(lambda x: x + 2, -1.5, 3.5) + C(A.X(2), A.Y(4), 4, r"s a") + A.dash(2, 4))(Ax(110, 115, 40, 22, -2, 4, -0.5, 4.5)), T(285, 50, r"$\lim\limits_{x\to2}\dfrac{x^2-4}{x-2}=4$", r"t sm a"), cap=r"Đồ thị có “lỗ” tại x = 2"),
 [(r"Khử dạng 0/0", r"Phân tích nhân tử, rút gọn.",
   [(r"Tính $\lim\limits_{x\to2}\dfrac{x^2-4}{x-2}$.", r"$=\lim\limits_{x\to2}(x+2)=4$.")]),
  (r"Nhân liên hợp", r"Nhân tử và mẫu với biểu thức liên hợp.",
   [(r"Tính $\lim\limits_{x\to0}\dfrac{\sqrt{x+4}-2}{x}$.", r"$=\lim\limits_{x\to0}\dfrac{1}{\sqrt{x+4}+2}=\dfrac14$.")]),
  (r"Giới hạn tại vô cực", r"Chia cho luỹ thừa cao nhất của $x$.",
   [(r"Tính $\lim\limits_{x\to+\infty}\dfrac{2x-1}{x+3}$.", r"$=2$.")]),
 ]),
U(r"Hàm số liên tục", [
  r"$f$ liên tục tại $x_0$ khi $\lim\limits_{x\to x_0}f(x)=f(x_0)$.",
  r"Hàm đa thức, phân thức, lượng giác liên tục trên từng khoảng của tập xác định.",
  r"Nếu $f$ liên tục trên $[a;b]$ và $f(a)f(b)<0$ thì phương trình $f(x)=0$ có ít nhất một nghiệm trong $(a;b)$.",
 ], S(360, 130, (lambda A: A.axes() + A.plot(lambda x: x ** 3 - x - 1, -1.2, 1.9) + A.pt(1, -1, r"f(1) < 0", dy=16) + A.pt(1.8, 1.8 ** 3 - 2.8, r"f(2) > 0", dx=-60) + A.pt(1.3247, 0, c=r"dot a"))(Ax(110, 70, 60, 18, -1.5, 2.3, -2.2, 3)), cap=r"Phương trình có nghiệm trong (1; 2)"),
 [(r"Xét tính liên tục tại một điểm", r"So sánh giới hạn và giá trị hàm số.",
   [(r"Tìm $a$ để $f(x)=\begin{cases}\dfrac{x^2-1}{x-1}&x\ne1\\a&x=1\end{cases}$ liên tục tại $x=1$.", r"$\lim\limits_{x\to1}f(x)=2$ ⇒ $a=2$.")]),
  (r"Chứng minh phương trình có nghiệm", r"Tìm $a,b$ với $f(a)f(b)<0$.",
   [(r"Chứng minh $x^3-x-1=0$ có nghiệm trong $(1;2)$.", r"$f(1)=-1<0$, $f(2)=5>0$, $f$ liên tục ⇒ có nghiệm thuộc $(1;2)$.")]),
 ]),
]
# ---------- Chương VI. Mũ và logarit ----------
axe = Ax(150, 115, 30, 20, -4.5, 6, -2.4, 5.2)
U11[5] = [
U(r"Luỹ thừa với số mũ thực", [
  r"$a^{-n}=\dfrac1{a^n}$; $a^{\frac mn}=\sqrt[n]{a^m}$ ($a>0$).",
  r"$a^\alpha a^\beta=a^{\alpha+\beta}$; $\dfrac{a^\alpha}{a^\beta}=a^{\alpha-\beta}$; $(a^\alpha)^\beta=a^{\alpha\beta}$; $(ab)^\alpha=a^\alpha b^\alpha$.",
  r"So sánh: $a>1$ thì $a^\alpha>a^\beta\iff\alpha>\beta$; $0<a<1$ thì ngược lại.",
 ], S(360, 90, T(180, 30, r"$8^{\frac23}=\sqrt[3]{8^2}=4$", r"t b a"), T(180, 65, r"$2^{-3}=\dfrac18$", r"t b"), cap=r"Luỹ thừa với số mũ hữu tỉ, số mũ âm"),
 [(r"Tính, rút gọn biểu thức luỹ thừa", r"Đưa về cùng cơ số.",
   [(r"Rút gọn $A=\dfrac{a^{\frac43}\cdot a^{\frac23}}{a^{\frac12}}$ ($a>0$).", r"$A=a^{2-\frac12}=a^{\frac32}=a\sqrt a$.")]),
  (r"So sánh luỹ thừa", r"Đưa về cùng cơ số hoặc cùng số mũ.",
   [(r"So sánh $2^{\sqrt3}$ và $2^{1{,}7}$.", r"$\sqrt3\approx1{,}732>1{,}7$, cơ số $2>1$ ⇒ $2^{\sqrt3}>2^{1{,}7}$.")]),
 ]),
U(r"Logarit", [
  r"$\log_ab=\alpha\iff a^\alpha=b$ ($0<a\ne1$, $b>0$). $\log_a1=0$, $\log_aa=1$, $a^{\log_ab}=b$.",
  r"$\log_a(bc)=\log_ab+\log_ac$; $\log_a\dfrac bc=\log_ab-\log_ac$; $\log_ab^\alpha=\alpha\log_ab$.",
  r"Đổi cơ số: $\log_ab=\dfrac{\log_cb}{\log_ca}$. Logarit thập phân $\log b$, logarit tự nhiên $\ln b$.",
 ], S(360, 90, T(180, 30, r"$\log_2 8=3\iff2^3=8$", r"t b a"), T(180, 65, r"$\log_a(bc)=\log_ab+\log_ac$", r"t sm"), cap=r"Định nghĩa và tính chất logarit"),
 [(r"Tính giá trị logarit", r"Đưa $b$ về luỹ thừa của $a$.",
   [(r"Tính $\log_3\dfrac1{27}$ và $\log_2 12-\log_2 3$.", r"$-3$; $\log_2 4=2$.")]),
  (r"Biểu diễn logarit qua logarit khác", r"Dùng tính chất và đổi cơ số.",
   [(r"Cho $\log_2 3=a$. Tính $\log_2 18$ và $\log_9 8$ theo $a$.", r"$\log_218=1+2a$; $\log_98=\dfrac{3}{2a}$.")]),
 ]),
U(r"Hàm số mũ và hàm số logarit", [
  r"$y=a^x$ ($0<a\ne1$): $D=\mathbb R$, giá trị dương; đồng biến nếu $a>1$, nghịch biến nếu $0<a<1$; đồ thị qua $(0;1)$.",
  r"$y=\log_ax$: $D=(0;+\infty)$; đồng biến nếu $a>1$, nghịch biến nếu $0<a<1$; đồ thị qua $(1;0)$.",
  r"Đồ thị $y=a^x$ và $y=\log_ax$ đối xứng nhau qua đường thẳng $y=x$.",
 ], S(360, 140, axe.axes(), axe.plot(lambda x: 2 ** x, -4.5, 2.3), axe.plot(lambda x: math.log2(x) if x > 0 else None, 0.2, 6, r"s g w"), axe.plot(lambda x: x, -2.4, 5.2, r"s d"), T(110, 25, r"$y=2^x$", r"t sm a"), T(320, 45, r"$y=\log_2x$", r"t sm g"), cap=r"Đồ thị y = 2ˣ và y = log₂x đối xứng qua y = x"),
 [(r"Tập xác định hàm logarit", r"Biểu thức trong log dương.",
   [(r"Tìm tập xác định của $y=\log_3(x^2-4)$.", r"$x^2-4>0\iff x<-2$ hoặc $x>2$.")]),
  (r"Bài toán tăng trưởng mũ", r"$A=A_0e^{rt}$ hoặc $A=A_0(1+r)^t$.",
   [(r"Một quần thể vi khuẩn ban đầu 500 con, tăng gấp đôi sau mỗi giờ. Sau bao lâu có 16 000 con?", r"$500\cdot2^t=16000\iff2^t=32\iff t=5$ giờ.")]),
 ]),
U(r"Phương trình, bất phương trình mũ và logarit", [
  r"$a^x=b$ ($b>0$) $\iff x=\log_ab$. $\log_ax=b\iff x=a^b$.",
  r"Đưa về cùng cơ số: $a^{f(x)}=a^{g(x)}\iff f(x)=g(x)$; $\log_af(x)=\log_ag(x)\iff f(x)=g(x)>0$.",
  r"Bất phương trình: $a>1$ giữ chiều, $0<a<1$ đổi chiều; luôn đặt điều kiện cho logarit.",
 ], S(360, 90, T(180, 30, r"$2^{x+1}=8\iff x+1=3\iff x=2$", r"t b a"), T(180, 65, r"$\log_2(x-1)=3\iff x=9$", r"t b"), cap=r"Đưa về cùng cơ số"),
 [(r"Phương trình mũ", r"Đưa về cùng cơ số hoặc đặt ẩn phụ.",
   [(r"Giải $4^x-3\cdot2^x+2=0$.", r"Đặt $t=2^x>0$: $t^2-3t+2=0\Rightarrow t=1$ hoặc $t=2$ ⇒ $x=0$ hoặc $x=1$.")]),
  (r"Phương trình logarit", r"Đặt điều kiện, dùng tính chất.",
   [(r"Giải $\log_2x+\log_2(x-2)=3$.", r"ĐK $x>2$. $x(x-2)=8\iff x=4$ (nhận) hoặc $x=-2$ (loại).")]),
  (r"Bất phương trình", r"Chú ý cơ số và điều kiện.",
   [(r"Giải $\log_{\frac12}(x-1)>-2$.", r"ĐK $x>1$. Cơ số nhỏ hơn 1: $x-1<4\iff x<5$. Vậy $1<x<5$.")]),
 ]),
]
# ---------- Chương VII. Quan hệ vuông góc ----------
sabc, sp = sab(40, 140)
U11[6] = [
U(r"Hai đường thẳng vuông góc. Đường thẳng vuông góc với mặt phẳng", [
  r"Góc giữa hai đường thẳng $a$, $b$: góc giữa hai đường thẳng cùng đi qua một điểm và lần lượt song song với $a$, $b$.",
  r"$a\perp(P)$ khi $a$ vuông góc với mọi đường thẳng trong $(P)$. <b>Điều kiện</b>: $a$ vuông góc với hai đường thẳng cắt nhau trong $(P)$.",
  r"<b>Định lí ba đường vuông góc</b>: $a'$ là hình chiếu của $a$ trên $(P)$, $b\subset(P)$: $b\perp a\iff b\perp a'$.",
 ], S(360, 160, sabc, sq(sp[0][0], sp[0][1], (1, 0), (0, -1), 9), T(280, 60, r"$SA\perp(ABCD)$", r"t sm a"), T(280, 90, r"$BC\perp(SAB)$", r"t sm"), cap=r"SA vuông góc với mặt đáy"),
 [(r"Chứng minh đường thẳng vuông góc mặt phẳng", r"Chỉ ra vuông góc với hai đường cắt nhau.",
   [(r"$S.ABCD$ có đáy hình vuông, $SA\perp(ABCD)$. Chứng minh $BC\perp(SAB)$.", r"$BC\perp AB$ (hình vuông) và $BC\perp SA$ (vì $SA\perp$ đáy) ⇒ $BC\perp(SAB)$.")]),
  (r"Chứng minh hai đường thẳng vuông góc", r"Chứng minh một đường vuông góc với mặt phẳng chứa đường kia.",
   [(r"Từ ví dụ trên, chứng minh $BC\perp SB$.", r"$BC\perp(SAB)$ mà $SB\subset(SAB)$ ⇒ $BC\perp SB$.")]),
 ]),
U(r"Hai mặt phẳng vuông góc. Góc nhị diện", [
  r"$(P)\perp(Q)$ khi $(P)$ chứa một đường thẳng vuông góc với $(Q)$.",
  r"Nếu $(P)\perp(Q)$ thì đường thẳng nằm trong $(P)$, vuông góc với giao tuyến sẽ vuông góc với $(Q)$.",
  r"<b>Góc nhị diện</b> $[P,d,Q]$: góc giữa hai tia vuông góc với cạnh $d$ tại cùng một điểm, nằm trong hai nửa mặt phẳng.",
 ], S(360, 140, P([(20, 120), (220, 120), (290, 80), (90, 80)], r"s f2"), P([(90, 80), (290, 80), (290, 10), (90, 10)], r"s f1"), L(160, 100, 160, 40, r"s a w"), T(175, 50, r"a", r"t it a", r"start"), T(300, 115, r"(Q)", r"t sm"), T(300, 25, r"(P)", r"t sm"), cap=r"Hai mặt phẳng vuông góc"),
 [(r"Chứng minh hai mặt phẳng vuông góc", r"Tìm đường thẳng trong mặt này vuông góc với mặt kia.",
   [(r"Với $S.ABCD$ như trên, chứng minh $(SBC)\perp(SAB)$.", r"$BC\subset(SBC)$ và $BC\perp(SAB)$ ⇒ $(SBC)\perp(SAB)$.")]),
  (r"Tính góc nhị diện", r"Xác định hai tia cùng vuông góc với cạnh.",
   [(r"$S.ABCD$ đáy hình vuông cạnh $a$, $SA\perp$ đáy, $SA=a$. Tính góc nhị diện $[S,BC,A]$.", r"$AB\perp BC$, $SB\perp BC$ ⇒ góc cần tìm là $\widehat{SBA}$; $\tan\widehat{SBA}=\dfrac{SA}{AB}=1$ ⇒ $45^\circ$.")]),
 ]),
U(r"Khoảng cách và góc giữa đường thẳng với mặt phẳng", [
  r"Góc giữa $a$ và $(P)$ là góc giữa $a$ và hình chiếu $a'$ của nó trên $(P)$.",
  r"Khoảng cách từ $M$ đến $(P)$ là $MH$ với $H$ là hình chiếu vuông góc của $M$ trên $(P)$.",
  r"Khoảng cách giữa hai đường thẳng chéo nhau là độ dài đoạn vuông góc chung.",
 ], S(360, 140, P([(20, 120), (230, 120), (300, 75), (90, 75)], r"s f2"), D(170, 20, r"dot a"), L(170, 20, 170, 100, r"s a"), D(170, 100), T(178, 108, r"H", r"t it", r"start"), T(178, 22, r"M", r"t it a", r"start"), L(170, 20, 90, 100, r"s"), L(90, 100, 170, 100, r"s d"), arc(90, 100, 22, 0, 45), T(300, 40, r"$d(M,(P))=MH$", r"t sm a"), cap=r"Hình chiếu và khoảng cách"),
 [(r"Tính góc giữa đường thẳng và mặt phẳng", r"Tìm hình chiếu của đường thẳng.",
   [(r"$S.ABCD$ đáy hình vuông cạnh $a$, $SA\perp$ đáy, $SA=a\sqrt2$. Tính góc giữa $SC$ và đáy.", r"Hình chiếu của $SC$ là $AC=a\sqrt2$; $\tan\widehat{SCA}=\dfrac{SA}{AC}=1$ ⇒ $45^\circ$.")]),
  (r"Tính khoảng cách từ điểm đến mặt phẳng", r"Dựng đường vuông góc, dùng hệ thức lượng.",
   [(r"Với $SA=a$, tính khoảng cách từ $A$ đến $(SBC)$.", r"Kẻ $AH\perp SB$ ⇒ $AH\perp(SBC)$. $\dfrac1{AH^2}=\dfrac1{a^2}+\dfrac1{a^2}$ ⇒ $AH=\dfrac{a\sqrt2}2$.")]),
 ]),
U(r"Thể tích khối chóp, khối lăng trụ", [
  r"Khối chóp: $V=\dfrac13S_{đáy}\cdot h$. Khối lăng trụ: $V=S_{đáy}\cdot h$.",
  r"Khối chóp cụt đều: $V=\dfrac h3\left(S+\sqrt{SS'}+S'\right)$.",
 ], S(360, 150, pyr4(40, 135)[0], T(280, 60, r"$V=\tfrac13S_{\text{đáy}}\cdot h$", r"t b a"), cap=r"Thể tích khối chóp"),
 [(r"Thể tích khối chóp", r"Xác định chiều cao và diện tích đáy.",
   [(r"$S.ABCD$ đáy hình vuông cạnh $a$, $SA\perp$ đáy, $SA=a\sqrt3$. Tính thể tích.", r"$V=\dfrac13a^2\cdot a\sqrt3=\dfrac{a^3\sqrt3}3$.")]),
  (r"Thể tích khối lăng trụ", r"$V=S_{đáy}\cdot h$.",
   [(r"Lăng trụ đứng tam giác đều cạnh đáy $a$, cạnh bên $2a$. Tính thể tích.", r"$V=\dfrac{a^2\sqrt3}4\cdot2a=\dfrac{a^3\sqrt3}2$.")]),
 ]),
]
# ---------- Chương VIII. Quy tắc tính xác suất ----------
U11[7] = [
U(r"Biến cố hợp, giao. Biến cố độc lập", [
  r"$A\cup B$: $A$ hoặc $B$ xảy ra. $A\cap B$ (hay $AB$): cả $A$ và $B$ cùng xảy ra.",
  r"$A$, $B$ <b>xung khắc</b> khi $A\cap B=\varnothing$.",
  r"$A$, $B$ <b>độc lập</b> khi việc xảy ra hay không của biến cố này không ảnh hưởng đến xác suất của biến cố kia.",
 ], S(360, 120, R(20, 15, 200, 95, r"s thin", 10), C(95, 62, 40, r"s f1"), C(145, 62, 40, r"s f2"), T(70, 66, r"A", r"t b"), T(170, 66, r"B", r"t b"), T(120, 66, r"AB", r"t sm a"), T(290, 55, r"$A\cup B,\ A\cap B$", r"t sm"), cap=r"Biến cố hợp và giao"),
 [(r"Mô tả biến cố hợp, giao", r"Dùng tập hợp các kết quả.",
   [(r"Gieo xúc xắc. $A$: “số chẵn”, $B$: “số lớn hơn 3”. Mô tả $A\cup B$, $AB$.", r"$A\cup B=\{2;4;5;6\}$; $AB=\{4;6\}$.")]),
 ]),
U(r"Công thức cộng và công thức nhân xác suất", [
  r"<b>Công thức cộng</b>: $P(A\cup B)=P(A)+P(B)-P(AB)$; nếu $A$, $B$ xung khắc thì $P(A\cup B)=P(A)+P(B)$.",
  r"<b>Công thức nhân</b>: nếu $A$, $B$ độc lập thì $P(AB)=P(A)\cdot P(B)$.",
  r"Sơ đồ cây giúp tính xác suất của các biến cố qua nhiều bước.",
 ], S(360, 120, D(30, 60), L(30, 60, 110, 30), L(30, 60, 110, 90), T(70, 35, r"0,8", r"t sm a"), T(70, 92, r"0,2", r"t sm"), T(122, 34, r"trúng", r"t sm", r"start"), T(122, 94, r"trượt", r"t sm", r"start"), L(160, 30, 230, 15), L(160, 30, 230, 45), T(195, 15, r"0,7", r"t sm a"), T(240, 19, r"trúng – trúng", r"t sm a", r"start"), T(300, 70, r"$0{,}8\cdot0{,}7=0{,}56$", r"t sm a"), cap=r"Sơ đồ cây với hai biến cố độc lập"),
 [(r"Công thức cộng", r"Xác định $P(AB)$.",
   [(r"Lớp có 40% học sinh giỏi Toán, 30% giỏi Văn, 15% giỏi cả hai. Chọn ngẫu nhiên 1 em, xác suất em giỏi ít nhất một môn?", r"$0{,}4+0{,}3-0{,}15=0{,}55$.")]),
  (r"Công thức nhân", r"Biến cố độc lập.",
   [(r"Hai xạ thủ bắn độc lập, xác suất trúng lần lượt 0,8 và 0,7. Tính xác suất có đúng một người bắn trúng.", r"$0{,}8\cdot0{,}3+0{,}2\cdot0{,}7=0{,}38$.")]),
 ]),
]
# ---------- Chương IX. Đạo hàm ----------
axd = Ax(110, 115, 40, 22, -1.5, 4.8, -0.5, 4.6)
U11[8] = [
U(r"Đạo hàm. Ý nghĩa hình học và vật lí", [
  r"$f'(x_0)=\lim\limits_{x\to x_0}\dfrac{f(x)-f(x_0)}{x-x_0}$ (nếu tồn tại hữu hạn).",
  r"<b>Ý nghĩa hình học</b>: $f'(x_0)$ là hệ số góc tiếp tuyến tại $M(x_0;f(x_0))$; phương trình tiếp tuyến $y=f'(x_0)(x-x_0)+f(x_0)$.",
  r"<b>Ý nghĩa vật lí</b>: vận tốc tức thời $v(t)=s'(t)$.",
 ], S(360, 145, axd.axes(), axd.plot(lambda x: x * x / 4 + 0.5, -1.5, 4), axd.plot(lambda x: 1 * (x - 2) + 1.5, 0.2, 4.4, r"s g"), axd.pt(2, 1.5, r"M", dx=-14, dy=-8, c=r"dot a"), T(270, 136, r"$y=f'(x_0)(x-x_0)+y_0$", r"t sm g"), cap=r"Tiếp tuyến tại M"),
 [(r"Tính đạo hàm bằng định nghĩa", r"Lập tỉ số $\dfrac{\Delta y}{\Delta x}$ rồi tính giới hạn.",
   [(r"Tính $f'(2)$ với $f(x)=x^2$.", r"$\lim\limits_{x\to2}\dfrac{x^2-4}{x-2}=\lim\limits_{x\to2}(x+2)=4$.")]),
  (r"Viết phương trình tiếp tuyến", r"Tính $f'(x_0)$ và $f(x_0)$.",
   [(r"Viết tiếp tuyến của $y=x^3-3x$ tại điểm có hoành độ $x_0=2$.", r"$y'=3x^2-3$, $y'(2)=9$, $y(2)=2$: $y=9(x-2)+2=9x-16$.")]),
 ]),
U(r"Các quy tắc tính đạo hàm", [
  r"$(x^n)'=nx^{n-1}$; $(\sqrt x)'=\dfrac1{2\sqrt x}$; $\left(\dfrac1x\right)'=-\dfrac1{x^2}$.",
  r"$(u\pm v)'=u'\pm v'$; $(uv)'=u'v+uv'$; $\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}$; hàm hợp $(f(u))'=f'(u)\cdot u'$.",
  r"$(\sin x)'=\cos x$; $(\cos x)'=-\sin x$; $(\tan x)'=\dfrac1{\cos^2x}$; $(e^x)'=e^x$; $(a^x)'=a^x\ln a$; $(\ln x)'=\dfrac1x$; $(\log_ax)'=\dfrac1{x\ln a}$.",
 ], S(360, 120, table(20, 10, [[r"$f(x)$", r"$f'(x)$"], [r"$x^n$", r"$nx^{n-1}$"], [r"$\sin x$", r"$\cos x$"], [r"$e^x$", r"$e^x$"], [r"$\ln x$", r"$\frac1x$"]], [110, 110], 21), cap=r"Bảng đạo hàm cơ bản"),
 [(r"Đạo hàm của tổng, tích, thương", r"Áp dụng quy tắc.",
   [(r"Tính đạo hàm $y=\dfrac{2x+1}{x-1}$.", r"$y'=\dfrac{2(x-1)-(2x+1)}{(x-1)^2}=\dfrac{-3}{(x-1)^2}$.")]),
  (r"Đạo hàm hàm hợp", r"$[f(u)]'=f'(u)u'$.",
   [(r"Tính đạo hàm $y=\sqrt{x^2+3}$ và $y=\sin(2x+1)$.", r"$y'=\dfrac{x}{\sqrt{x^2+3}}$; $y'=2\cos(2x+1)$.")]),
 ]),
U(r"Đạo hàm cấp hai", [
  r"$f''(x)=(f'(x))'$.",
  r"<b>Ý nghĩa cơ học</b>: gia tốc tức thời $a(t)=v'(t)=s''(t)$.",
 ], S(360, 90, T(180, 30, r"$s(t)\ \xrightarrow{'}\ v(t)\ \xrightarrow{'}\ a(t)$", r"t b a"), T(180, 65, r"$a(t)=s''(t)$", r"t b"), cap=r"Quãng đường, vận tốc, gia tốc"),
 [(r"Tính đạo hàm cấp hai", r"Đạo hàm hai lần.",
   [(r"Tính $y''$ với $y=x^3-2x^2+\sin x$.", r"$y'=3x^2-4x+\cos x$; $y''=6x-4-\sin x$.")]),
  (r"Bài toán chuyển động", r"$v=s'$, $a=s''$.",
   [(r"Chất điểm chuyển động theo $s(t)=t^3-3t^2+5$ (m). Tính vận tốc, gia tốc tại $t=2$ s.", r"$v=3t^2-6t$ ⇒ $v(2)=0$ m/s; $a=6t-6$ ⇒ $a(2)=6$ m/s².")]),
 ]),
]
