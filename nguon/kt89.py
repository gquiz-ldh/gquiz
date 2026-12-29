from kt_svg import *
import math

def cube(ox, oy, a, b, c, k=1, labs=None, extra=""):
    V = [(0, 0, 0), (a, 0, 0), (a, b, 0), (0, b, 0), (0, 0, c), (a, 0, c), (a, b, c), (0, b, c)]
    s, pts = solid(V, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)], hidden=[(3, 0), (2, 3), (3, 7)], ox=ox, oy=oy, k=k, labels=labs)
    return s, pts

G8 = []
G8.append(("Chương I. Đa thức", [
  r"<b>Đơn thức</b>: tích của số và biến ($-3x^2y$); bậc là tổng số mũ các biến. Đơn thức đồng dạng có cùng phần biến.",
  r"<b>Đa thức</b> là tổng các đơn thức; bậc của đa thức là bậc cao nhất của hạng tử sau khi thu gọn.",
  r"Cộng, trừ đa thức: bỏ ngoặc, nhóm và cộng các đơn thức đồng dạng.",
  r"Nhân: $A(B+C)=AB+AC$; $(A+B)(C+D)=AC+AD+BC+BD$.",
  r"Chia đơn thức $A$ cho $B$ khi mỗi biến của $B$ có trong $A$ với số mũ không lớn hơn; chia đa thức cho đơn thức: chia từng hạng tử.",
 ], S(360, 130, R(40, 20, 120, 90, "s f1"), L(110, 20, 110, 110, "s"), L(40, 70, 160, 70, "s"), T(75, 50, "ac", "t it"), T(135, 50, "bc", "t it"), T(75, 95, "ad", "t it"), T(135, 95, "bd", "t it"),
    T(75, 15, "a", "t it a"), T(135, 15, "b", "t it a"), T(30, 50, "c", "t it a"), T(30, 95, "d", "t it a"), T(265, 60, "(a+b)(c+d)", "t b"), T(265, 85, "= ac+bc+ad+bd", "t"), cap="Nhân hai đa thức bằng diện tích")))
G8.append(("Chương II. Hằng đẳng thức đáng nhớ và ứng dụng", [
  r"$(A+B)^2=A^2+2AB+B^2$; $(A-B)^2=A^2-2AB+B^2$; $A^2-B^2=(A-B)(A+B)$.",
  r"$(A+B)^3=A^3+3A^2B+3AB^2+B^3$; $(A-B)^3=A^3-3A^2B+3AB^2-B^3$.",
  r"$A^3+B^3=(A+B)(A^2-AB+B^2)$; $A^3-B^3=(A-B)(A^2+AB+B^2)$.",
  r"<b>Phân tích đa thức thành nhân tử</b>: đặt nhân tử chung, dùng hằng đẳng thức, nhóm hạng tử.",
 ], S(360, 140, R(40, 15, 80, 80, "s f1"), R(120, 15, 40, 80, "s f2"), R(40, 95, 80, 40, "s f2"), R(120, 95, 40, 40, "s f1"), T(80, 60, "a²", "t b"), T(140, 60, "ab", "t"), T(80, 120, "ab", "t"), T(140, 120, "b²", "t"),
    T(80, 11, "a", "t it a"), T(140, 11, "b", "t it a"), T(265, 70, "(a+b)² = a²+2ab+b²", "t b"), cap="Bình phương của một tổng")))
G8.append(("Chương III. Tứ giác", [
  r"Tổng các góc của một tứ giác bằng $360^\circ$.",
  r"<b>Hình thang</b> có hai cạnh đối song song; <b>hình thang cân</b>: hai góc kề một đáy bằng nhau, hai đường chéo bằng nhau.",
  r"<b>Hình bình hành</b>: các cạnh đối song song; hai đường chéo cắt nhau tại trung điểm mỗi đường.",
  r"<b>Hình chữ nhật</b> = hình bình hành có một góc vuông (hai đường chéo bằng nhau). <b>Hình thoi</b> = hình bình hành có hai cạnh kề bằng nhau (đường chéo vuông góc, là phân giác).",
  r"<b>Hình vuông</b> vừa là hình chữ nhật vừa là hình thoi.",
 ], S(360, 130, P([(30, 110), (190, 110), (230, 30), (70, 30)], "s f1"), L(30, 110, 230, 30, "s a"), L(190, 110, 70, 30, "s a"), D(130, 70, "dot a"), T(130, 92, "O", "t it a"),
    tick(30, 110, 130, 70), tick(130, 70, 230, 30), tick(190, 110, 130, 70, 2), tick(130, 70, 70, 30, 2), T(22, 124, "A", "t it"), T(195, 124, "B", "t it"), T(238, 27, "C", "t it"), T(65, 24, "D", "t it"),
    T(300, 60, "OA = OC", "t sm"), T(300, 80, "OB = OD", "t sm"), cap="Hình bình hành: hai đường chéo cắt nhau tại trung điểm")))
G8.append(("Chương IV. Định lí Thalès", [
  r"<b>Định lí Thalès</b>: trong $\triangle ABC$, $MN\parallel BC$ ($M\in AB, N\in AC$) thì $\dfrac{AM}{AB}=\dfrac{AN}{AC}$, $\dfrac{AM}{MB}=\dfrac{AN}{NC}$. Định lí đảo cũng đúng.",
  r"Hệ quả: $\dfrac{AM}{AB}=\dfrac{AN}{AC}=\dfrac{MN}{BC}$.",
  r"<b>Đường trung bình</b> của tam giác song song với cạnh thứ ba và bằng một nửa cạnh ấy.",
  r"<b>Tính chất đường phân giác</b>: $AD$ là phân giác của $\widehat A$ thì $\dfrac{DB}{DC}=\dfrac{AB}{AC}$.",
 ], S(360, 140, P([(120, 15), (30, 130), (250, 130)], "s f1"), L(84, 61, 172, 61, "s a w"), D(84, 61, "dot a"), D(172, 61, "dot a"), T(120, 10, "A", "t it"), T(22, 140, "B", "t it"), T(258, 140, "C", "t it"), T(72, 60, "M", "t it a"), T(184, 60, "N", "t it a"),
    T(305, 55, "MN ∥ BC", "t sm a"), T(305, 80, "AM/AB = AN/AC", "t sm"), cap="Định lí Thalès")))
G8.append(("Chương V. Dữ liệu và biểu đồ", [
  r"Thu thập dữ liệu bằng quan sát, phỏng vấn, lập phiếu hỏi; phân loại dữ liệu và kiểm tra tính hợp lí.",
  r"Chuyển dữ liệu từ dạng này sang dạng khác: bảng ↔ biểu đồ cột, cột kép, quạt tròn, đoạn thẳng.",
  r"Phân tích dữ liệu để phát hiện vấn đề hoặc quy luật; nhận ra biểu đồ gây hiểu lầm (trục không bắt đầu từ 0, tỉ lệ sai).",
 ], S(360, 140, Ar(40, 120, 330, 120, "s"), Ar(40, 120, 40, 15, "s"), *[R(60 + 65 * i, 120 - v, 22, v, "s f1") for i, v in enumerate([50, 70, 60, 90])], *[R(82 + 65 * i, 120 - v, 22, v, "s f2") for i, v in enumerate([65, 55, 80, 75])],
    R(250, 15, 10, 10, "s f1"), T(266, 24, "Lớp 8A", "t sm", "start"), R(250, 32, 10, 10, "s f2"), T(266, 41, "Lớp 8B", "t sm", "start"), cap="Biểu đồ cột kép")))
G8.append(("Chương VI. Phân thức đại số", [
  r"Phân thức $\dfrac AB$ ($B\ne0$); điều kiện xác định là mẫu khác 0. $\dfrac AB=\dfrac CD\iff AD=BC$.",
  r"<b>Tính chất cơ bản</b>: $\dfrac AB=\dfrac{AM}{BM}$ ($M\ne0$); rút gọn bằng cách phân tích tử, mẫu thành nhân tử rồi chia cho nhân tử chung.",
  r"Cộng, trừ: quy đồng mẫu (tìm mẫu thức chung). Nhân: $\dfrac AB\cdot\dfrac CD=\dfrac{AC}{BD}$; chia: $\dfrac AB:\dfrac CD=\dfrac AB\cdot\dfrac DC$.",
 ], S(360, 100, T(180, 40, "x² − 1        (x − 1)(x + 1)", "t b"), L(95, 48, 145, 48, "s"), L(200, 48, 320, 48, "s"), T(120, 68, "x² + x", "t b"), T(170, 58, "=", "t b"), T(260, 68, "x(x + 1)", "t b"), T(180, 92, "= (x − 1)/x   (x ≠ 0, x ≠ −1)", "t a"), cap="Rút gọn phân thức")))
G8.append(("Chương VII. Phương trình bậc nhất và hàm số bậc nhất", [
  r"Phương trình bậc nhất một ẩn $ax+b=0$ ($a\ne0$) có nghiệm duy nhất $x=-\dfrac ba$. Giải bài toán bằng cách lập phương trình.",
  r"<b>Hàm số</b> $y=f(x)$: mỗi $x$ cho đúng một $y$. Mặt phẳng toạ độ $Oxy$, điểm $M(x_0;y_0)$.",
  r"<b>Hàm số bậc nhất</b> $y=ax+b$ ($a\ne0$): đồ thị là đường thẳng cắt $Oy$ tại $(0;b)$, cắt $Ox$ tại $\left(-\tfrac ba;0\right)$.",
  r"<b>Hệ số góc</b> $a$: $a>0$ thì góc tạo với $Ox$ nhọn. Hai đường thẳng $y=ax+b$, $y=a'x+b'$ song song khi $a=a', b\ne b'$; cắt nhau khi $a\ne a'$.",
 ], (lambda A: S(360, 160, A.axes(), A.plot(lambda x: 0.5 * x + 1, -2.6, 4.5), A.plot(lambda x: 0.5 * x - 1, -1.5, 4.5, "s g"), A.pt(0, 1, "(0; 1)", 8, -8), A.pt(-2, 0, "(−2; 0)", -20, -10),
    T(300, 40, "y = 0,5x + 1", "t sm a"), T(310, 92, "y = 0,5x − 1", "t sm g"), cap="Đồ thị hàm số bậc nhất; hai đường song song"))(Ax(130, 95, 35, 25, -3, 5, -2.5, 3))))
G8.append(("Chương VIII. Mở đầu về tính xác suất của biến cố", [
  r"Kết quả thuận lợi cho biến cố $E$: kết quả làm cho $E$ xảy ra.",
  r"Khi các kết quả đồng khả năng: $P(E)=\dfrac{\text{số kết quả thuận lợi cho }E}{\text{tổng số kết quả có thể}}$.",
  r"Xác suất thực nghiệm $\dfrac kn$ ($k$ lần $E$ xảy ra trong $n$ lần thử) xấp xỉ xác suất của $E$ khi $n$ đủ lớn.",
 ], S(360, 130, C(90, 65, 55, "s"), *[L(90, 65, 90 + 55 * math.cos(math.radians(60 * i)), 65 - 55 * math.sin(math.radians(60 * i)), "s") for i in range(6)], P([(90, 65), (145, 65), (90 + 55 * math.cos(math.radians(60)), 65 - 55 * math.sin(math.radians(60)))], "s f1"),
    *[T(90 + 35 * math.cos(math.radians(30 + 60 * i)), 70 - 35 * math.sin(math.radians(30 + 60 * i)), str(i + 1), "t") for i in range(6)], P([(90, 5), (84, -5), (96, -5)], "fa a"),
    T(260, 60, "P(ra số 1) = 1/6", "t b"), T(260, 85, "6 kết quả đồng khả năng", "t sm"), cap="Vòng quay may mắn")))
G8.append(("Chương IX. Tam giác đồng dạng", [
  r"$\triangle A'B'C'\backsim\triangle ABC$ khi các góc tương ứng bằng nhau và các cạnh tương ứng tỉ lệ: $\dfrac{A'B'}{AB}=\dfrac{B'C'}{BC}=\dfrac{C'A'}{CA}=k$.",
  r"<b>Các trường hợp đồng dạng</b>: c.c.c (ba cạnh tỉ lệ), c.g.c (hai cạnh tỉ lệ, góc xen giữa bằng nhau), g.g (hai góc bằng nhau).",
  r"Tam giác vuông đồng dạng: có một góc nhọn bằng nhau, hoặc hai cạnh góc vuông tỉ lệ, hoặc cạnh huyền và cạnh góc vuông tỉ lệ.",
  r"<b>Định lí Pythagore</b>: $\triangle ABC$ vuông tại $A\iff BC^2=AB^2+AC^2$.",
  r"Hình đồng dạng, hình đồng dạng phối cảnh (vị tự) trong thực tiễn.",
 ], S(360, 140, P([(30, 125), (130, 125), (30, 45)], "s f1"), sq(30, 125, (1, 0), (0, -1)), T(80, 138, "4", "t"), T(20, 90, "3", "t"), T(90, 80, "5", "t a"),
    P([(180, 125), (330, 125), (180, 5)], "s f2"), sq(180, 125, (1, 0), (0, -1)), T(255, 138, "6", "t"), T(168, 70, "4,5", "t"), T(265, 60, "7,5", "t a"), T(255, 100, "k = 1,5", "t sm g"), cap="Tam giác vuông đồng dạng, 3² + 4² = 5²")))
G8.append(("Chương X. Một số hình khối trong thực tiễn", [
  r"<b>Hình chóp tam giác đều</b>: đáy là tam giác đều, các mặt bên là tam giác cân bằng nhau. <b>Hình chóp tứ giác đều</b>: đáy là hình vuông.",
  r"Diện tích xung quanh hình chóp đều: $S_{xq}=p\cdot d$ ($p$ là nửa chu vi đáy, $d$ là trung đoạn).",
  r"Thể tích hình chóp: $V=\dfrac13S_{đáy}\cdot h$.",
 ], (lambda: S(360, 160, *(lambda V: [solid(V, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)], hidden=[(3, 0), (2, 3), (3, 4)], ox=110, oy=140, k=1,
    labels={4: ("S", 0, -8), 0: ("A", -10, 12), 1: ("B", 8, 12), 2: ("C", 12, 0), 3: ("D", -12, 0)})[0], (lambda p, q: L(*p, *q, "s d a"))(iso(60, 60, 0, 110, 140), iso(60, 60, 110, 110, 140)), T(iso(60, 60, 40, 110, 140)[0] + 10, iso(60, 60, 40, 110, 140)[1], "h", "t it a")])(
    [(0, 0, 0), (120, 0, 0), (120, 120, 0), (0, 120, 0), (60, 60, 110)]), T(300, 70, "V = ⅓·S_đáy·h", "t b"), cap="Hình chóp tứ giác đều S.ABCD"))()))

G9 = []
G9.append(("Chương I. Phương trình và hệ hai phương trình bậc nhất hai ẩn", [
  r"Phương trình $ax+by=c$ ($a,b$ không đồng thời bằng 0) có vô số nghiệm; tập nghiệm biểu diễn bởi một đường thẳng.",
  r"Hệ $\begin{cases}ax+by=c\\a'x+b'y=c'\end{cases}$: giải bằng <b>phương pháp thế</b> hoặc <b>cộng đại số</b>.",
  r"Số nghiệm của hệ ứng với vị trí hai đường thẳng: cắt nhau (1 nghiệm), song song (vô nghiệm), trùng nhau (vô số nghiệm).",
  r"Giải bài toán bằng cách lập hệ phương trình: chọn ẩn, đặt điều kiện, lập hệ, giải và đối chiếu.",
 ], (lambda A: S(360, 160, A.axes(), A.plot(lambda x: 3 - x, -1.2, 4.5), A.plot(lambda x: x - 1, -1.2, 4.5, "s g"), A.pt(2, 1, "(2; 1)", 8, 16), A.dash(2, 1), T(70, 30, "x + y = 3", "t sm a", "start"), T(250, 30, "x − y = 1", "t sm g", "start"), cap="Nghiệm của hệ là giao điểm hai đường thẳng"))(Ax(110, 110, 40, 25, -1.5, 5, -1.8, 3.6))))
G9.append(("Chương II. Phương trình và bất phương trình bậc nhất một ẩn", [
  r"<b>Phương trình tích</b> $(ax+b)(cx+d)=0\iff ax+b=0$ hoặc $cx+d=0$.",
  r"<b>Phương trình chứa ẩn ở mẫu</b>: tìm điều kiện xác định → quy đồng, khử mẫu → giải → đối chiếu điều kiện.",
  r"<b>Bất đẳng thức</b>: cộng cùng một số giữ chiều; nhân với số dương giữ chiều, nhân với số âm đổi chiều.",
  r"Bất phương trình bậc nhất $ax+b>0$ ($a\ne0$): chuyển vế, chia cho $a$ (đổi chiều nếu $a<0$). Biểu diễn tập nghiệm trên trục số.",
 ], S(360, 100, numline(30, 60, 330, -2, 4, lab=True), L(30 + 2 * 50, 60, 330, 60, "s a w"), C(130, 60, 5, "s a"), C(130, 60, 3, "kt-hole"), T(230, 35, "x > 0", "t a"), T(130, 30, "(loại 0)", "t sm"), cap="Tập nghiệm x > 0 trên trục số")))
G9.append(("Chương III. Căn bậc hai và căn bậc ba", [
  r"$\sqrt a$ xác định khi $a\ge0$; $\sqrt{A^2}=|A|$.",
  r"$\sqrt{AB}=\sqrt A\cdot\sqrt B$ ($A,B\ge0$); $\sqrt{\dfrac AB}=\dfrac{\sqrt A}{\sqrt B}$ ($A\ge0,B>0$).",
  r"Đưa thừa số ra ngoài/vào trong dấu căn: $\sqrt{A^2B}=|A|\sqrt B$. <b>Trục căn thức ở mẫu</b>: $\dfrac{1}{\sqrt a-\sqrt b}=\dfrac{\sqrt a+\sqrt b}{a-b}$.",
  r"<b>Căn bậc ba</b>: $\sqrt[3]a=x\iff x^3=a$, xác định với mọi $a$; $\sqrt[3]{-8}=-2$.",
 ], (lambda A: S(360, 150, A.axes(), A.plot(lambda x: math.sqrt(x) if x >= 0 else None, 0, 9), A.plot(lambda x: math.copysign(abs(x) ** (1 / 3), x), -8, 9, "s g"), A.pt(4, 2, "(4; 2)", 4, -10), A.pt(-8, -2, "", 0, 0),
    T(320, 38, "y = √x", "t sm a"), T(330, 70, "y = ∛x", "t sm g"), cap="Đồ thị căn bậc hai và căn bậc ba"))(Ax(150, 80, 20, 25, -8.5, 9.5, -2.4, 3))))
G9.append(("Chương IV. Hệ thức lượng trong tam giác vuông", [
  r"Tỉ số lượng giác của góc nhọn $\alpha$: $\sin\alpha=\dfrac{\text{đối}}{\text{huyền}}$, $\cos\alpha=\dfrac{\text{kề}}{\text{huyền}}$, $\tan\alpha=\dfrac{\text{đối}}{\text{kề}}$, $\cot\alpha=\dfrac{\text{kề}}{\text{đối}}$.",
  r"Hai góc phụ nhau: $\sin\alpha=\cos(90^\circ-\alpha)$, $\tan\alpha=\cot(90^\circ-\alpha)$.",
  r"Hệ thức cạnh – góc: $b=a\sin B=a\cos C$; $b=c\tan B=c\cot C$.",
  r"Giải tam giác vuông: biết hai yếu tố (ít nhất một cạnh) thì tìm được các yếu tố còn lại.",
 ], S(360, 140, P([(40, 120), (260, 120), (40, 20)], "s f1"), sq(40, 120, (1, 0), (0, -1)), arc(260, 120, 34, 155.5, 180), T(220, 112, "α", "t it a"), T(150, 136, "cạnh kề", "t sm"), T(10, 75, "cạnh đối", "t sm", "start"), T(170, 58, "cạnh huyền", "t sm a"),
    T(320, 50, "sin α = đối/huyền", "t sm"), T(320, 72, "cos α = kề/huyền", "t sm"), T(320, 94, "tan α = đối/kề", "t sm"), cap="Tỉ số lượng giác của góc nhọn")))
G9.append(("Chương V. Đường tròn", [
  r"Đường tròn $(O;R)$; đường kính là dây lớn nhất; đường kính vuông góc với dây thì đi qua trung điểm dây.",
  r"Vị trí đường thẳng và đường tròn theo $d$ (khoảng cách từ $O$): $d<R$ cắt, $d=R$ tiếp xúc, $d>R$ không giao.",
  r"<b>Tiếp tuyến</b> vuông góc với bán kính tại tiếp điểm; hai tiếp tuyến cắt nhau tại $M$ thì $MA=MB$.",
  r"Độ dài cung $l=\dfrac{\pi Rn}{180}$; diện tích hình quạt $S=\dfrac{\pi R^2n}{360}$; hình vành khuyên $S=\pi(R^2-r^2)$.",
  r"Vị trí tương đối của hai đường tròn theo $OO'$, $R$, $r$.",
 ], S(360, 150, C(110, 75, 55, "s f1"), D(110, 75), T(100, 80, "O", "t it"), L(110, 75, 110 + 55 * math.cos(math.radians(40)), 75 - 55 * math.sin(math.radians(40)), "s"), T(150, 62, "R", "t it"),
    (lambda ax, ay: L(ax - 70 * math.sin(math.radians(40)), ay - 70 * math.cos(math.radians(40)), ax + 70 * math.sin(math.radians(40)), ay + 70 * math.cos(math.radians(40)), "s a w") + D(ax, ay, "dot a") + T(ax + 10, ay - 8, "A", "t it a") + sq(ax, ay, (-math.cos(math.radians(40)), math.sin(math.radians(40))), (math.sin(math.radians(40)), math.cos(math.radians(40)))))(110 + 55 * math.cos(math.radians(40)), 75 - 55 * math.sin(math.radians(40))),
    T(290, 60, "Tiếp tuyến ⊥ OA", "t sm a"), T(290, 85, "l = πRn/180", "t sm"), cap="Tiếp tuyến của đường tròn")))
G9.append(("Chương VI. Hàm số y = ax² (a ≠ 0). Phương trình bậc hai một ẩn", [
  r"Đồ thị $y=ax^2$ là parabol đỉnh $O$, nhận $Oy$ làm trục đối xứng; $a>0$ quay bề lõm lên trên, $a<0$ xuống dưới.",
  r"$ax^2+bx+c=0$ ($a\ne0$), $\Delta=b^2-4ac$: $\Delta>0$ có 2 nghiệm $x_{1,2}=\dfrac{-b\pm\sqrt\Delta}{2a}$; $\Delta=0$ nghiệm kép $-\dfrac b{2a}$; $\Delta<0$ vô nghiệm.",
  r"Với $b=2b'$: $\Delta'=b'^2-ac$, $x_{1,2}=\dfrac{-b'\pm\sqrt{\Delta'}}{a}$.",
  r"<b>Định lí Viète</b>: $x_1+x_2=-\dfrac ba$, $x_1x_2=\dfrac ca$. Nếu $a+b+c=0$ thì $x_1=1$, $x_2=\dfrac ca$.",
  r"Hai số có tổng $S$, tích $P$ là nghiệm của $x^2-Sx+P=0$ (cần $S^2\ge4P$).",
 ], (lambda A: S(360, 160, A.axes(), A.plot(lambda x: 0.5 * x * x, -3, 3), A.plot(lambda x: -0.5 * x * x, -3, 3, "s g"), A.pt(2, 2, "(2; 2)", 6, 10), T(250, 25, "y = ½x²", "t sm a"), T(250, 145, "y = −½x²", "t sm g"), cap="Parabol y = ax²"))(Ax(180, 82, 35, 16, -3.5, 3.6, -4.5, 4.6))))
G9.append(("Chương VII. Tần số và tần số tương đối", [
  r"<b>Tần số</b> $n_i$: số lần giá trị $x_i$ xuất hiện; <b>tần số tương đối</b> $f_i=\dfrac{n_i}{N}\cdot100\%$.",
  r"Bảng tần số, biểu đồ tần số (cột, đoạn thẳng), biểu đồ tần số tương đối (quạt tròn, cột).",
  r"<b>Ghép nhóm</b> số liệu thành các khoảng $[a;b)$; bảng tần số ghép nhóm và biểu đồ <b>tần số ghép nhóm</b> (histogram).",
 ], S(360, 140, Ar(40, 120, 330, 120, "s"), Ar(40, 120, 40, 15, "s"), *[R(60 + 50 * i, 120 - v, 50, v, "s f" + ("1" if i % 2 == 0 else "2")) for i, v in enumerate([30, 65, 90, 55, 25])], *[T(60 + 50 * i, 135, str(150 + 5 * i), "t sm") for i in range(6)], T(300, 25, "Chiều cao (cm)", "t sm"), cap="Biểu đồ tần số ghép nhóm")))
G9.append(("Chương VIII. Xác suất của biến cố trong một số mô hình xác suất đơn giản", [
  r"<b>Phép thử ngẫu nhiên</b> và <b>không gian mẫu</b> $\Omega$: tập hợp tất cả kết quả có thể.",
  r"Mô tả không gian mẫu bằng liệt kê, <b>bảng</b> (gieo 2 xúc xắc: 36 kết quả) hoặc <b>sơ đồ cây</b>.",
  r"Khi các kết quả đồng khả năng: $P(A)=\dfrac{n(A)}{n(\Omega)}$.",
 ], S(360, 150, T(40, 75, "Xu 1", "t sm"), L(60, 75, 110, 40, "s"), L(60, 75, 110, 110, "s"), T(122, 44, "S", "t b"), T(122, 114, "N", "t b"), L(130, 40, 190, 20, "s"), L(130, 40, 190, 60, "s"), L(130, 110, 190, 90, "s"), L(130, 110, 190, 130, "s"),
    T(202, 24, "S → SS", "t sm", "start"), T(202, 64, "N → SN", "t sm", "start"), T(202, 94, "S → NS", "t sm", "start"), T(202, 134, "N → NN", "t sm", "start"), T(300, 15, "n(Ω) = 4", "t sm a"), cap="Sơ đồ cây khi tung hai đồng xu")))
G9.append(("Chương IX. Đường tròn ngoại tiếp và đường tròn nội tiếp", [
  r"<b>Góc nội tiếp</b> bằng nửa số đo cung bị chắn; góc nội tiếp chắn nửa đường tròn là góc vuông.",
  r"Đường tròn ngoại tiếp tam giác có tâm là giao ba đường trung trực; tam giác vuông: tâm là trung điểm cạnh huyền. Tam giác đều cạnh $a$: $R=\dfrac{a\sqrt3}3$, $r=\dfrac{a\sqrt3}6$.",
  r"Đường tròn nội tiếp có tâm là giao ba đường phân giác.",
  r"<b>Tứ giác nội tiếp</b> khi tổng hai góc đối bằng $180^\circ$. <b>Đa giác đều</b>: các cạnh và các góc bằng nhau.",
 ], S(360, 150, C(110, 75, 60, "s"), (lambda pts: P(pts, "s f1") + "".join(D(x, y) for x, y in pts))([(110 + 60 * math.cos(math.radians(a)), 75 - 60 * math.sin(math.radians(a))) for a in (100, 200, 290, 20)]),
    T(95, 8, "A", "t it"), T(40, 105, "B", "t it"), T(135, 148, "C", "t it"), T(180, 55, "D", "t it"), T(270, 65, "Â + Ĉ = 180°", "t sm a"), T(270, 88, "B̂ + D̂ = 180°", "t sm a"), cap="Tứ giác nội tiếp")))
G9.append(("Chương X. Một số hình khối trong thực tiễn", [
  r"<b>Hình trụ</b> (bán kính $r$, chiều cao $h$): $S_{xq}=2\pi rh$, $V=\pi r^2h$.",
  r"<b>Hình nón</b> (đường sinh $l$): $S_{xq}=\pi rl$, $V=\dfrac13\pi r^2h$, $l^2=r^2+h^2$.",
  r"<b>Hình cầu</b> bán kính $R$: $S=4\pi R^2$, $V=\dfrac43\pi R^3$.",
 ], S(360, 150, E(60, 30, 40, 12, "s f1"), L(20, 30, 20, 120), L(100, 30, 100, 120), '<path class="s" d="M20 120 A40 12 0 0 0 100 120"/>', '<path class="s d" d="M20 120 A40 12 0 0 1 100 120"/>', L(60, 120, 100, 120, "s a"), T(80, 135, "r", "t it a"), L(60, 30, 60, 120, "s d"), T(68, 80, "h", "t it"),
    P([(180, 120), (220, 25), (260, 120)], "s", False), E(220, 120, 40, 12, "s f2"), L(220, 25, 220, 120, "s d"), T(245, 70, "l", "t it a"),
    C(315, 75, 38, "s f1"), E(315, 75, 38, 10, "s d"), L(315, 75, 353, 75, "s a"), T(333, 68, "R", "t it a"), cap="Hình trụ, hình nón, hình cầu")))
