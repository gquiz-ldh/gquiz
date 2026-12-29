from ku_common import *

def pyr(ox, oy, base, apex, k=1, hidden=(), labels=None):
    V = base + [apex]; n = len(base); E = [(i, (i + 1) % n) for i in range(n)] + [(i, n) for i in range(n)]
    return solid(V, E, hidden=hidden, ox=ox, oy=oy, k=k, labels=labels)[0]

U8 = {}
# ---------- Chương I. Đa thức ----------
U8[0] = [
U(r"Đơn thức và đa thức nhiều biến", [
  r"<b>Đơn thức</b>: một số, một biến hoặc tích của số và các biến, ví dụ $-3x^2y$. Đơn thức thu gọn gồm <b>hệ số</b> và <b>phần biến</b>.",
  r"<b>Bậc của đơn thức</b> (hệ số khác 0) là tổng số mũ của các biến: $-3x^2y$ có bậc 3.",
  r"<b>Đơn thức đồng dạng</b>: hệ số khác 0 và cùng phần biến; cộng (trừ) bằng cách cộng (trừ) hệ số: $2xy^2+5xy^2=7xy^2$.",
  r"<b>Đa thức</b> là tổng của các đơn thức. Bậc của đa thức thu gọn là bậc cao nhất của các hạng tử.",
 ], S(360, 100, T(110, 45, r"−3 x²y", r"t b"), L(78, 55, 92, 55, r"s a"), L(100, 55, 135, 55, r"s g"), T(84, 74, r"hệ số", r"t sm a", r"end"), T(102, 74, r"phần biến", r"t sm g", r"start"), T(270, 45, r"bậc = 2 + 1 = 3", r"t b a"), cap=r"Hệ số, phần biến và bậc của đơn thức"),
 [(r"Thu gọn đơn thức, tìm bậc", r"Nhân các hệ số với nhau, các luỹ thừa cùng biến với nhau.",
   [(r"Thu gọn và tìm bậc: $A=2x^2y\cdot(-3xy^3)$.", r"$A=-6x^3y^4$, hệ số $-6$, bậc $7$.")]),
  (r"Thu gọn đa thức, tính giá trị", r"Gộp các hạng tử đồng dạng, rồi thay giá trị biến.",
   [(r"Thu gọn $P=x^2y-3xy+2x^2y+xy-1$ và tính tại $x=1$, $y=-2$.", r"$P=3x^2y-2xy-1$. Tại $x=1$, $y=-2$: $P=-6+4-1=-3$.")]),
 ]),
U(r"Cộng, trừ, nhân đa thức", [
  r"Cộng (trừ) đa thức: bỏ ngoặc (chú ý dấu “−” trước ngoặc) rồi thu gọn các hạng tử đồng dạng.",
  r"Nhân đơn thức với đa thức: $A(B+C)=AB+AC$.",
  r"Nhân đa thức với đa thức: $(A+B)(C+D)=AC+AD+BC+BD$, rồi thu gọn.",
 ], S(360, 120, R(30, 20, 150, 90, r"s"), L(120, 20, 120, 110, r"s"), L(30, 75, 180, 75, r"s"), T(75, 52, r"AC", r"t b"), T(150, 52, r"BC", r"t b"), T(75, 97, r"AD", r"t sm"), T(150, 97, r"BD", r"t sm"), T(75, 14, r"A", r"t it a"), T(150, 14, r"B", r"t it a"), T(20, 52, r"C", r"t it a"), T(20, 97, r"D", r"t it a"), T(275, 65, r"(A+B)(C+D)", r"t b"), cap=r"Nhân hai đa thức qua diện tích"),
 [(r"Cộng, trừ đa thức", r"Bỏ ngoặc, gộp hạng tử đồng dạng.",
   [(r"Cho $M=x^2-2xy+y^2$, $N=3xy-y^2+1$. Tính $M+N$ và $M-N$.", r"$M+N=x^2+xy+1$; $M-N=x^2-5xy+2y^2-1$.")]),
  (r"Nhân đa thức", r"Nhân từng hạng tử, thu gọn.",
   [(r"Tính $(2x-y)(x+3y)$.", r"$=2x^2+6xy-xy-3y^2=2x^2+5xy-3y^2$.")]),
  (r"Chứng minh biểu thức không phụ thuộc biến", r"Rút gọn biểu thức; kết quả là hằng số.",
   [(r"Chứng minh $(x+2)(x-3)-x(x-1)+10$ không phụ thuộc vào $x$.", r"$=x^2-x-6-x^2+x+10=4$.")]),
 ]),
U(r"Chia đa thức cho đơn thức", [
  r"Đơn thức $A$ chia hết cho đơn thức $B$ ($B\ne0$) khi mỗi biến của $B$ đều là biến của $A$ với số mũ không lớn hơn.",
  r"Chia: chia hệ số cho hệ số, luỹ thừa từng biến cho luỹ thừa cùng biến: $12x^3y^2:4xy=3x^2y$.",
  r"Chia đa thức cho đơn thức: chia từng hạng tử của đa thức cho đơn thức rồi cộng các kết quả.",
 ], S(360, 90, T(180, 40, r"(9x³y − 6x²y²) : 3x²y", r"t b"), T(180, 70, r"= 3x − 2y", r"t b a"), cap=r"Chia từng hạng tử"),
 [(r"Chia đơn thức, đa thức cho đơn thức", r"Chia lần lượt hệ số và từng luỹ thừa.",
   [(r"Tính $(15x^4y^3-10x^3y^2+5x^2y):5x^2y$.", r"$=3x^2y^2-2xy+1$.")]),
  (r"Tìm điều kiện chia hết", r"So sánh số mũ từng biến.",
   [(r"Tìm số tự nhiên $n$ để $x^5y^3$ chia hết cho $x^ny^2$.", r"Cần $n\le5$: $n\in\{0;1;2;3;4;5\}$.")]),
 ]),
]
# ---------- Chương II. Hằng đẳng thức ----------
U8[1] = [
U(r"Bảy hằng đẳng thức đáng nhớ", [
  r"$(a+b)^2=a^2+2ab+b^2$; $(a-b)^2=a^2-2ab+b^2$; $a^2-b^2=(a-b)(a+b)$.",
  r"$(a+b)^3=a^3+3a^2b+3ab^2+b^3$; $(a-b)^3=a^3-3a^2b+3ab^2-b^3$.",
  r"$a^3+b^3=(a+b)(a^2-ab+b^2)$; $a^3-b^3=(a-b)(a^2+ab+b^2)$.",
  r"Dùng hai chiều: khai triển (trái → phải) và viết gọn (phải → trái).",
 ], S(360, 130, R(30, 15, 70, 70, r"s f1"), R(100, 15, 30, 70, r"s f2"), R(30, 85, 70, 30, r"s f2"), R(100, 85, 30, 30, r"s"), T(65, 55, r"a²", r"t b"), T(115, 55, r"ab", r"t sm"), T(65, 105, r"ab", r"t sm"), T(115, 105, r"b²", r"t sm"),
    T(65, 10, r"a", r"t it a"), T(115, 10, r"b", r"t it a"), T(250, 65, r"(a + b)² = a² + 2ab + b²", r"t b a"), cap=r"Hằng đẳng thức bình phương của một tổng"),
 [(r"Khai triển, tính nhanh", r"Nhận dạng $a$, $b$ rồi áp dụng.",
   [(r"Khai triển $(2x-3)^2$ và tính nhanh $99^2$, $101\cdot99$.", r"$(2x-3)^2=4x^2-12x+9$.<br>$99^2=(100-1)^2=9801$; $101\cdot99=100^2-1=9999$.")]),
  (r"Viết gọn thành bình phương, lập phương", r"Tìm hai bình phương và hạng tử $2ab$.",
   [(r"Viết $x^2+6x+9$ và $8x^3-12x^2+6x-1$ dưới dạng luỹ thừa.", r"$(x+3)^2$; $(2x-1)^3$.")]),
  (r"Tìm giá trị nhỏ nhất", r"Đưa về $(x+a)^2+m\ge m$.",
   [(r"Tìm giá trị nhỏ nhất của $A=x^2-4x+7$.", r"$A=(x-2)^2+3\ge3$; nhỏ nhất bằng 3 khi $x=2$.")]),
 ]),
U(r"Phân tích đa thức thành nhân tử", [
  r"Phân tích thành nhân tử là viết đa thức thành tích của những đa thức.",
  r"<b>Đặt nhân tử chung</b>: $AB+AC=A(B+C)$.",
  r"<b>Dùng hằng đẳng thức</b>: $x^2-9=(x-3)(x+3)$.",
  r"<b>Nhóm hạng tử</b>: nhóm thích hợp để xuất hiện nhân tử chung hoặc hằng đẳng thức. Có thể phối hợp nhiều phương pháp.",
 ], S(360, 90, T(180, 35, r"x² − xy + 3x − 3y", r"t b"), T(180, 60, r"= x(x − y) + 3(x − y)", r"t sm"), T(180, 82, r"= (x − y)(x + 3)", r"t b a"), cap=r"Nhóm hạng tử rồi đặt nhân tử chung"),
 [(r"Đặt nhân tử chung", r"Tìm ƯCLN của hệ số và luỹ thừa thấp nhất của biến chung.",
   [(r"Phân tích $6x^3y-9x^2y^2$.", r"$=3x^2y(2x-3y)$.")]),
  (r"Dùng hằng đẳng thức", r"Nhận dạng hiệu hai bình phương, bình phương của tổng/hiệu, tổng/hiệu hai lập phương.",
   [(r"Phân tích $4x^2-25$ và $x^3+27$.", r"$(2x-5)(2x+5)$; $(x+3)(x^2-3x+9)$.")]),
  (r"Nhóm và phối hợp; ứng dụng tìm $x$", r"Phân tích thành tích rồi dùng $AB=0\iff A=0$ hoặc $B=0$.",
   [(r"Tìm $x$: $x^3-4x=0$.", r"$x(x-2)(x+2)=0$ ⇒ $x\in\{0;2;-2\}$.")]),
 ]),
]
# ---------- Chương III. Tứ giác ----------
U8[2] = [
U(r"Tứ giác. Hình thang cân", [
  r"Tứ giác $ABCD$ gồm bốn đoạn $AB, BC, CD, DA$, không có hai đoạn nào cùng nằm trên một đường thẳng. Tổng bốn góc của tứ giác bằng $360^\circ$.",
  r"<b>Hình thang</b>: tứ giác có hai cạnh đối song song. <b>Hình thang cân</b>: hình thang có hai góc kề một đáy bằng nhau.",
  r"Hình thang cân: hai cạnh bên bằng nhau, hai đường chéo bằng nhau.",
  r"Dấu hiệu: hình thang có hai đường chéo bằng nhau là hình thang cân.",
 ], S(360, 120, P([(40, 100), (180, 100), (145, 30), (75, 30)], r"s f1"), L(40, 100, 145, 30, r"s d"), L(180, 100, 75, 30, r"s d"), arc(40, 100, 16, 0, 63), arc(180, 100, 16, 117, 180), tick(40, 100, 75, 30), tick(180, 100, 145, 30),
    T(30, 112, r"D", r"t it"), T(190, 112, r"C", r"t it"), T(70, 22, r"A", r"t it"), T(150, 22, r"B", r"t it"), T(280, 55, r"AC = BD", r"t b a"), T(280, 80, r"AD = BC", r"t sm"), cap=r"Hình thang cân ABCD"),
 [(r"Tính góc tứ giác, hình thang", r"Tổng bốn góc $360^\circ$; hai góc kề một cạnh bên của hình thang bù nhau.",
   [(r"Hình thang cân $ABCD$ ($AB\parallel CD$) có $\hat D=65^\circ$. Tính các góc còn lại.", r"$\hat C=\hat D=65^\circ$; $\hat A=\hat B=180^\circ-65^\circ=115^\circ$.")]),
  (r"Chứng minh hình thang cân", r"Chỉ ra hình thang có hai góc kề đáy bằng nhau hoặc hai đường chéo bằng nhau.",
   [(r"Tam giác $ABC$ cân tại $A$; $M\in AB$, $N\in AC$ với $AM=AN$. Chứng minh $BMNC$ là hình thang cân.", r"$\triangle AMN$ cân ⇒ $\widehat{AMN}=\dfrac{180^\circ-\hat A}2=\hat B$ (đồng vị) ⇒ $MN\parallel BC$. Hình thang $BMNC$ có $\hat B=\hat C$ nên là hình thang cân.")]),
 ]),
U(r"Hình bình hành. Hình chữ nhật", [
  r"<b>Hình bình hành</b>: tứ giác có các cạnh đối song song. Tính chất: cạnh đối bằng nhau, góc đối bằng nhau, hai đường chéo cắt nhau tại trung điểm mỗi đường.",
  r"Dấu hiệu hình bình hành: cạnh đối song song; cạnh đối bằng nhau; một cặp cạnh đối song song và bằng nhau; góc đối bằng nhau; đường chéo cắt nhau tại trung điểm mỗi đường.",
  r"<b>Hình chữ nhật</b>: tứ giác có bốn góc vuông. Hai đường chéo bằng nhau và cắt nhau tại trung điểm mỗi đường.",
  r"Dấu hiệu: hình bình hành có một góc vuông, hoặc có hai đường chéo bằng nhau là hình chữ nhật. Trong tam giác vuông, trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền.",
 ], S(360, 120, P([(20, 100), (130, 100), (165, 30), (55, 30)], r"s f1"), L(20, 100, 165, 30, r"s d"), L(130, 100, 55, 30, r"s d"), D(92.5, 65, r"dot a"), T(92, 85, r"O", r"t it a"),
    R(200, 30, 140, 70, r"s f2"), L(200, 30, 340, 100, r"s d"), L(340, 30, 200, 100, r"s d"), sq(200, 100, (1, 0), (0, -1), 8), cap=r"Hình bình hành và hình chữ nhật"),
 [(r"Chứng minh hình bình hành", r"Chọn dấu hiệu phù hợp với giả thiết.",
   [(r"Cho hình bình hành $ABCD$, $E$, $F$ là trung điểm $AB$, $CD$. Chứng minh $AECF$ là hình bình hành.", r"$AE\parallel CF$ và $AE=\dfrac{AB}2=\dfrac{CD}2=CF$. Tứ giác có một cặp cạnh đối song song và bằng nhau là hình bình hành.")]),
  (r"Chứng minh hình chữ nhật; tính độ dài", r"Hình bình hành + góc vuông; dùng trung tuyến ứng với cạnh huyền.",
   [(r"Tam giác $ABC$ vuông tại $A$, $AB=6$, $AC=8$. $M$ là trung điểm $BC$. Tính $AM$.", r"$BC=\sqrt{36+64}=10$ ⇒ $AM=\dfrac{BC}2=5$.")]),
 ]),
U(r"Hình thoi. Hình vuông", [
  r"<b>Hình thoi</b>: tứ giác có bốn cạnh bằng nhau. Hai đường chéo vuông góc với nhau và là các đường phân giác của các góc.",
  r"Dấu hiệu: hình bình hành có hai cạnh kề bằng nhau, hoặc hai đường chéo vuông góc, hoặc một đường chéo là phân giác của một góc là hình thoi.",
  r"<b>Hình vuông</b>: tứ giác có bốn góc vuông và bốn cạnh bằng nhau (vừa là hình chữ nhật vừa là hình thoi).",
  r"Dấu hiệu: hình chữ nhật có hai cạnh kề bằng nhau / hai đường chéo vuông góc; hình thoi có một góc vuông / hai đường chéo bằng nhau.",
 ], S(360, 120, P([(90, 15), (150, 60), (90, 105), (30, 60)], r"s f1"), L(90, 15, 90, 105, r"s d"), L(30, 60, 150, 60, r"s d"), sq(90, 60, (1, 0), (0, -1), 7), *[tick(*a, *b) for a, b in [((90, 15), (150, 60)), ((150, 60), (90, 105)), ((90, 105), (30, 60)), ((30, 60), (90, 15))]],
    R(220, 20, 85, 85, r"s f2"), L(220, 20, 305, 105, r"s d"), L(305, 20, 220, 105, r"s d"), cap=r"Hình thoi và hình vuông"),
 [(r"Chứng minh hình thoi, hình vuông", r"Bắt đầu từ hình bình hành / hình chữ nhật rồi thêm dấu hiệu.",
   [(r"Cho hình chữ nhật $ABCD$, $M,N,P,Q$ là trung điểm $AB,BC,CD,DA$. Tứ giác $MNPQ$ là hình gì?", r"Mỗi cạnh của $MNPQ$ là đường trung bình của các tam giác nên bằng nửa một đường chéo; hai đường chéo của hình chữ nhật bằng nhau ⇒ bốn cạnh bằng nhau ⇒ <b>hình thoi</b>.")]),
  (r"Tính cạnh, diện tích hình thoi", r"Hai đường chéo vuông góc tại trung điểm; dùng Pythagore; $S=\dfrac{d_1d_2}2$.",
   [(r"Hình thoi có hai đường chéo 6 cm và 8 cm. Tính cạnh và diện tích.", r"Cạnh $=\sqrt{3^2+4^2}=5$ cm; $S=\dfrac{6\cdot8}2=24$ cm².")]),
 ]),
]
# ---------- Chương IV. Định lí Thalès ----------
U8[3] = [
U(r"Định lí Thalès trong tam giác", [
  r"Tỉ số của hai đoạn thẳng là tỉ số độ dài (cùng đơn vị). $AB$, $CD$ tỉ lệ với $A'B'$, $C'D'$ nếu $\dfrac{AB}{CD}=\dfrac{A'B'}{C'D'}$.",
  r"<b>Định lí Thalès</b>: nếu $B'C'\parallel BC$ ($B'\in AB$, $C'\in AC$) thì $\dfrac{AB'}{AB}=\dfrac{AC'}{AC}$, $\dfrac{AB'}{B'B}=\dfrac{AC'}{C'C}$.",
  r"<b>Định lí Thalès đảo</b>: nếu $\dfrac{AB'}{B'B}=\dfrac{AC'}{C'C}$ thì $B'C'\parallel BC$.",
 ], S(360, 130, tri((100, 15), (25, 115), (195, 115)), L(55, 75, 163, 75, r"s a"), T(42, 75, r"B'", r"t it a"), T(178, 75, r"C'", r"t it a"), T(290, 60, r"AB'/AB = AC'/AC", r"t b a"), T(290, 85, r"B'C' ∥ BC", r"t sm"), cap=r"Định lí Thalès trong tam giác"),
 [(r"Tính độ dài đoạn thẳng", r"Lập tỉ lệ thức từ định lí Thalès.",
   [(r"Tam giác $ABC$ có $MN\parallel BC$ ($M\in AB$, $N\in AC$), $AM=3$, $MB=2$, $AN=4{,}5$. Tính $NC$.", r"$\dfrac{AM}{MB}=\dfrac{AN}{NC}$ ⇒ $\dfrac32=\dfrac{4{,}5}{NC}$ ⇒ $NC=3$.")]),
  (r"Chứng minh song song (Thalès đảo)", r"Chứng minh hai tỉ số bằng nhau.",
   [(r"Tam giác $ABC$ có $AB=6$, $AC=9$; $D\in AB$, $E\in AC$ với $AD=2$, $AE=3$. Chứng minh $DE\parallel BC$.", r"$\dfrac{AD}{AB}=\dfrac13=\dfrac{AE}{AC}$ ⇒ $DE\parallel BC$.")]),
  (r"Đo khoảng cách gián tiếp", r"Tạo hai tam giác có cạnh song song rồi dùng tỉ lệ.",
   [(r"Cọc cao 1,5 m có bóng 2 m; cùng lúc cây có bóng 12 m. Tính chiều cao cây.", r"Tia nắng song song: $\dfrac h{1{,}5}=\dfrac{12}2$ ⇒ $h=9$ m.")]),
 ]),
U(r"Đường trung bình của tam giác", [
  r"<b>Đường trung bình</b> của tam giác là đoạn nối trung điểm hai cạnh.",
  r"Đường trung bình song song với cạnh thứ ba và bằng nửa cạnh ấy: $MN\parallel BC$, $MN=\dfrac{BC}2$.",
  r"Đường thẳng qua trung điểm một cạnh và song song với cạnh thứ hai thì đi qua trung điểm cạnh thứ ba.",
 ], S(360, 120, tri((100, 15), (25, 110), (195, 110)), L(62.5, 62.5, 147.5, 62.5, r"s a w"), tick(100, 15, 62.5, 62.5), tick(62.5, 62.5, 25, 110), tick(100, 15, 147.5, 62.5, 2), tick(147.5, 62.5, 195, 110, 2), T(50, 62, r"M", r"t it a"), T(160, 62, r"N", r"t it a"), T(290, 60, r"MN = BC/2", r"t b a"), cap=r"Đường trung bình MN"),
 [(r"Tính độ dài bằng đường trung bình", r"Xác định đường trung bình rồi lấy nửa cạnh đáy.",
   [(r"Tam giác $ABC$ có $BC=14$ cm; $M$, $N$ là trung điểm $AB$, $AC$. Tính $MN$.", r"$MN=\dfrac{14}2=7$ cm.")]),
  (r"Chứng minh song song, trung điểm", r"Dùng tính chất và dấu hiệu đường trung bình.",
   [(r"Tứ giác $ABCD$; $M,N,P,Q$ là trung điểm $AB,BC,CD,DA$. Chứng minh $MNPQ$ là hình bình hành.", r"$MN$ và $QP$ cùng là đường trung bình ứng với $AC$ ⇒ $MN\parallel QP$, $MN=QP=\dfrac{AC}2$ ⇒ hình bình hành.")]),
 ]),
U(r"Tính chất đường phân giác của tam giác", [
  r"Đường phân giác trong $AD$ của tam giác $ABC$ chia cạnh đối diện thành hai đoạn tỉ lệ với hai cạnh kề: $\dfrac{DB}{DC}=\dfrac{AB}{AC}$.",
 ], S(360, 120, tri((70, 15), (20, 105), (200, 105)), L(70, 15, 91, 105, r"s a"), T(91, 120, r"D", r"t it a"), arc(70, 15, 18, 241, 283), arc(70, 15, 22, 283, 325), T(290, 60, r"DB/DC = AB/AC", r"t b a"), cap=r"Tính chất đường phân giác"),
 [(r"Tính độ dài đoạn thẳng", r"Lập tỉ lệ $\dfrac{DB}{DC}=\dfrac{AB}{AC}$, kết hợp $DB+DC=BC$.",
   [(r"Tam giác $ABC$ có $AB=6$, $AC=9$, $BC=10$; $AD$ là phân giác. Tính $DB$, $DC$.", r"$\dfrac{DB}{DC}=\dfrac69=\dfrac23$ ⇒ $DB=\dfrac25\cdot10=4$, $DC=6$.")]),
 ]),
]
# ---------- Chương V. Dữ liệu và biểu đồ ----------
U8[4] = [
U(r"Thu thập và phân loại dữ liệu", [
  r"Phân loại: dữ liệu định tính, định lượng (rời rạc: đếm được; liên tục: đo được).",
  r"Đánh giá tính hợp lí: dữ liệu phải đúng định dạng, trong phạm vi, phù hợp mục đích; mẫu phải đại diện.",
  r"Nguồn dữ liệu: trực tiếp (điều tra, quan sát, thí nghiệm) hoặc gián tiếp (sách báo, internet).",
 ], S(360, 90, R(20, 25, 150, 45, r"s f1", 8), T(95, 52, r"rời rạc: số bạn", r"t sm"), R(190, 25, 150, 45, r"s f2", 8), T(265, 52, r"liên tục: chiều cao", r"t sm"), cap=r"Dữ liệu định lượng rời rạc và liên tục"),
 [(r"Phân loại dữ liệu", r"Đếm được → rời rạc; đo được → liên tục; không phải số → định tính.",
   [(r"Phân loại: số bàn thắng mỗi trận; thời gian chạy 100 m; tên đội bóng.", r"Rời rạc; liên tục; định tính.")]),
  (r"Phát hiện dữ liệu không hợp lí", r"Đối chiếu tổng, phần trăm, phạm vi.",
   [(r"Bảng tỉ lệ học sinh chọn môn: Toán 35%, Văn 30%, Anh 40%. Có hợp lí không?", r"Tổng $105\%>100\%$ (nếu mỗi em chọn một môn) ⇒ không hợp lí.")]),
 ]),
U(r"Biểu diễn dữ liệu bằng bảng, biểu đồ", [
  r"Chọn biểu đồ phù hợp: <b>cột / cột kép</b> để so sánh số lượng; <b>hình quạt tròn</b> để biểu diễn tỉ lệ các phần trong tổng; <b>đoạn thẳng</b> để thể hiện xu hướng theo thời gian; <b>biểu đồ tranh</b> cho dữ liệu đơn giản.",
  r"Chuyển dữ liệu từ bảng sang biểu đồ và ngược lại; biểu đồ cần có tên, đơn vị, chú giải.",
 ], S(360, 130, bars(20, 110, 150, 80, [12, 18, 9], [r"A", r"B", r"C"]), L(200, 110, 340, 110), L(200, 110, 200, 20), P([(220, 90), (260, 70), (300, 75), (330, 40)], r"s a w", False), *[D(x, y, r"dot a") for x, y in [(220, 90), (260, 70), (300, 75), (330, 40)]], cap=r"Biểu đồ cột và biểu đồ đoạn thẳng"),
 [(r"Chọn loại biểu đồ", r"Dựa vào mục đích: so sánh, tỉ lệ hay xu hướng.",
   [(r"Nên dùng biểu đồ nào để biểu diễn: a) tỉ lệ các loại chi tiêu của gia đình; b) dân số qua các năm?", r"a) Hình quạt tròn. b) Biểu đồ đoạn thẳng (hoặc cột).")]),
 ]),
U(r"Phân tích số liệu", [
  r"Phân tích để phát hiện vấn đề, quy luật: giá trị lớn nhất, nhỏ nhất, tăng giảm, chênh lệch, tỉ lệ.",
  r"Nhận ra biểu đồ gây hiểu lầm: trục đứng không bắt đầu từ 0, chia không đều, tỉ lệ hình không đúng.",
 ], S(360, 120, L(30, 100, 160, 100), L(30, 100, 30, 15), R(55, 30, 30, 70, r"s f1"), R(105, 55, 30, 45, r"s f1"), T(20, 103, r"95", r"t sm", r"end"), T(95, 115, r"trục không từ 0", r"t sm a"), L(200, 100, 340, 100), L(200, 100, 200, 15), R(225, 40, 30, 60, r"s f2"), R(275, 45, 30, 55, r"s f2"), T(195, 103, r"0", r"t sm", r"end"), T(270, 115, r"đúng tỉ lệ", r"t sm g"), cap=r"Biểu đồ gây hiểu lầm và biểu đồ đúng"),
 [(r"Phân tích, rút ra kết luận", r"Tính chênh lệch, phần trăm tăng giảm.",
   [(r"Doanh thu tháng 1 là 80 triệu, tháng 2 là 100 triệu. Doanh thu tăng bao nhiêu phần trăm?", r"$\dfrac{100-80}{80}\cdot100\%=25\%$.")]),
 ]),
]
# ---------- Chương VI. Phân thức đại số ----------
U8[5] = [
U(r"Phân thức đại số. Tính chất cơ bản", [
  r"Phân thức $\dfrac AB$ với $A$, $B$ là đa thức, $B\ne0$. Điều kiện xác định: mẫu khác 0.",
  r"$\dfrac AB=\dfrac CD\iff AD=BC$. Tính chất: $\dfrac AB=\dfrac{AM}{BM}$ ($M\ne0$); $\dfrac AB=\dfrac{A:N}{B:N}$ ($N$ là nhân tử chung).",
  r"<b>Rút gọn</b>: phân tích tử, mẫu thành nhân tử rồi chia cho nhân tử chung. <b>Quy đồng</b>: tìm mẫu thức chung.",
  r"Đổi dấu: $\dfrac AB=\dfrac{-A}{-B}$.",
 ], S(360, 90, T(180, 35, r"(x² − 4)/(x² + 2x) = (x − 2)(x + 2)/[x(x + 2)]", r"t sm"), T(180, 65, r"= (x − 2)/x   (x ≠ 0, x ≠ −2)", r"t b a"), cap=r"Rút gọn phân thức"),
 [(r"Điều kiện xác định, giá trị phân thức", r"Giải mẫu khác 0.",
   [(r"Tìm điều kiện xác định của $\dfrac{x+1}{x^2-9}$ và tính giá trị tại $x=2$.", r"$x\ne\pm3$. Tại $x=2$: $\dfrac3{-5}=-\dfrac35$.")]),
  (r"Rút gọn phân thức", r"Phân tích tử và mẫu thành nhân tử.",
   [(r"Rút gọn $\dfrac{x^2-2x+1}{x^2-1}$.", r"$=\dfrac{(x-1)^2}{(x-1)(x+1)}=\dfrac{x-1}{x+1}$ ($x\ne\pm1$).")]),
 ]),
U(r"Phép cộng, trừ phân thức", [
  r"Cùng mẫu: $\dfrac AM+\dfrac BM=\dfrac{A+B}M$. Khác mẫu: quy đồng rồi cộng.",
  r"Phân thức đối của $\dfrac AB$ là $-\dfrac AB=\dfrac{-A}B$. Trừ: $\dfrac AB-\dfrac CD=\dfrac AB+\left(-\dfrac CD\right)$.",
  r"Rút gọn kết quả nếu được.",
 ], S(360, 80, T(180, 35, r"1/(x−1) − 1/(x+1) = 2/(x² − 1)", r"t b a"), cap=r"Trừ hai phân thức khác mẫu"),
 [(r"Cộng, trừ phân thức", r"Phân tích mẫu, tìm mẫu thức chung, quy đồng.",
   [(r"Tính $\dfrac{x}{x-2}+\dfrac{4}{2-x}$.", r"$=\dfrac{x}{x-2}-\dfrac4{x-2}=\dfrac{x-4}{x-2}$.")]),
  (r"Rút gọn biểu thức", r"Thực hiện lần lượt, chú ý điều kiện.",
   [(r"Rút gọn $\dfrac{1}{x}-\dfrac1{x+1}$.", r"$=\dfrac{x+1-x}{x(x+1)}=\dfrac1{x(x+1)}$.")]),
 ]),
U(r"Phép nhân, chia phân thức", [
  r"$\dfrac AB\cdot\dfrac CD=\dfrac{AC}{BD}$. Phân thức nghịch đảo của $\dfrac AB$ ($A\ne0$) là $\dfrac BA$.",
  r"$\dfrac AB:\dfrac CD=\dfrac AB\cdot\dfrac DC$ ($\dfrac CD\ne0$).",
  r"Phân tích thành nhân tử trước khi nhân để rút gọn.",
 ], S(360, 80, T(180, 35, r"A/B : C/D = A/B · D/C", r"t b a"), cap=r"Chia là nhân với nghịch đảo"),
 [(r"Nhân, chia phân thức", r"Phân tích nhân tử, rút gọn chéo.",
   [(r"Tính $\dfrac{x^2-9}{2x}\cdot\dfrac{4x^2}{x+3}$.", r"$=\dfrac{(x-3)(x+3)\cdot4x^2}{2x(x+3)}=2x(x-3)$.")]),
  (r"Biến đổi biểu thức hữu tỉ", r"Thực hiện trong ngoặc trước.",
   [(r"Rút gọn $\left(\dfrac{1}{x-1}+\dfrac1{x+1}\right):\dfrac{2x}{x^2-1}$.", r"Trong ngoặc: $\dfrac{2x}{x^2-1}$. Chia cho $\dfrac{2x}{x^2-1}$ được $1$ ($x\ne0,\pm1$).")]),
 ]),
]
# ---------- Chương VII. PT bậc nhất, hàm số bậc nhất ----------
ax7 = Ax(150, 95, 25, 18, -5.5, 7.5, -1.5, 4.6)
U8[6] = [
U(r"Phương trình bậc nhất một ẩn. Giải bài toán bằng cách lập phương trình", [
  r"Phương trình bậc nhất một ẩn: $ax+b=0$ ($a\ne0$), có nghiệm duy nhất $x=-\dfrac ba$.",
  r"Quy tắc chuyển vế (đổi dấu) và quy tắc nhân (nhân/chia hai vế cho cùng số khác 0).",
  r"Phương trình đưa được về dạng $ax+b=0$: bỏ ngoặc, quy đồng khử mẫu, chuyển vế, thu gọn.",
  r"<b>Giải bài toán bằng lập phương trình</b>: chọn ẩn và điều kiện → biểu diễn các đại lượng → lập phương trình → giải → đối chiếu điều kiện, trả lời.",
 ], S(360, 90, T(180, 30, r"3(x − 2) = x + 4", r"t b"), T(180, 55, r"3x − 6 = x + 4  ⇒  2x = 10", r"t sm"), T(180, 80, r"x = 5", r"t b a"), cap=r"Các bước giải phương trình"),
 [(r"Giải phương trình", r"Bỏ ngoặc, khử mẫu, chuyển vế, thu gọn.",
   [(r"Giải $\dfrac{x-1}{2}-\dfrac{x+2}{3}=1$.", r"Nhân 6: $3(x-1)-2(x+2)=6$ ⇒ $x-7=6$ ⇒ $x=13$.")]),
  (r"Bài toán chuyển động", r"Quãng đường = vận tốc × thời gian.",
   [(r"Một ô tô đi từ A đến B với vận tốc 50 km/h, về với 40 km/h; tổng thời gian 4,5 giờ. Tính AB.", r"Gọi $AB=x$ km ($x>0$): $\dfrac x{50}+\dfrac x{40}=4{,}5$ ⇒ $\dfrac{9x}{200}=4{,}5$ ⇒ $x=100$ km.")]),
  (r"Bài toán năng suất, phần trăm", r"Biểu diễn đại lượng theo ẩn.",
   [(r"Hai lớp có 80 học sinh. Nếu chuyển 5 em từ lớp A sang lớp B thì hai lớp bằng nhau. Mỗi lớp có bao nhiêu em?", r"Gọi lớp A có $x$ em: $x-5=80-x+5$ ⇒ $x=45$. Lớp B có 35 em.")]),
 ]),
U(r"Hàm số và đồ thị", [
  r"Đại lượng $y$ là <b>hàm số</b> của $x$ nếu mỗi giá trị của $x$ cho đúng một giá trị của $y$. Kí hiệu $y=f(x)$.",
  r"Mặt phẳng toạ độ $Oxy$; điểm $M(x_0;y_0)$ có hoành độ $x_0$, tung độ $y_0$.",
  r"<b>Đồ thị</b> của hàm số $y=f(x)$ là tập hợp các điểm $(x;f(x))$.",
 ], S(360, 130, ax7.axes(), ax7.pt(3, 2, r"M(3; 2)"), ax7.dash(3, 2), ax7.pt(-2, 3, r"N(−2; 3)", dx=-50), ax7.dash(-2, 3), cap=r"Toạ độ điểm trên mặt phẳng toạ độ"),
 [(r"Tính giá trị hàm số", r"Thay $x$ vào công thức.",
   [(r"Cho $f(x)=2x^2-1$. Tính $f(0)$, $f(-1)$, $f(2)$.", r"$f(0)=-1$; $f(-1)=1$; $f(2)=7$.")]),
  (r"Xác định điểm thuộc đồ thị", r"Thay toạ độ vào công thức, kiểm tra đẳng thức.",
   [(r"Điểm $A(1;-1)$, $B(2;3)$ có thuộc đồ thị hàm số $y=2x-1$ không?", r"$A$: $2\cdot1-1=1\ne-1$ ⇒ không. $B$: $2\cdot2-1=3$ ⇒ có.")]),
 ]),
U(r"Hàm số bậc nhất. Hệ số góc", [
  r"Hàm số bậc nhất $y=ax+b$ ($a\ne0$). Đồ thị là đường thẳng cắt trục tung tại $(0;b)$, song song với $y=ax$ nếu $b\ne0$.",
  r"Vẽ đồ thị: xác định hai điểm, ví dụ $(0;b)$ và $\left(-\dfrac ba;0\right)$.",
  r"$a$ là <b>hệ số góc</b>: $a>0$ thì góc tạo với tia $Ox$ là góc nhọn; $a<0$ thì góc tù.",
  r"Hai đường thẳng $y=ax+b$, $y=a'x+b'$: song song $\iff a=a',\ b\ne b'$; cắt nhau $\iff a\ne a'$; trùng nhau $\iff a=a',\ b=b'$.",
 ], S(360, 130, ax7.axes(), ax7.plot(lambda x: 0.5 * x + 1, -5, 7), ax7.plot(lambda x: 0.5 * x + 3, -5, 3, r"s g w"), ax7.pt(0, 1, r"(0; 1)"), ax7.pt(-2, 0, r"", c=r"dot a"), T(320, 50, r"y = x/2 + 1", r"t sm a"), T(75, 50, r"y = x/2 + 3", r"t sm g"), cap=r"Hai đường thẳng song song (cùng hệ số góc)"),
 [(r"Vẽ đồ thị hàm số bậc nhất", r"Lấy hai điểm thuộc đồ thị rồi nối.",
   [(r"Vẽ đồ thị $y=2x-4$.", r"Cho $x=0\Rightarrow y=-4$: điểm $(0;-4)$. Cho $y=0\Rightarrow x=2$: điểm $(2;0)$. Đường thẳng qua hai điểm đó.")]),
  (r"Xác định hàm số", r"Dùng điều kiện song song, đi qua điểm để tìm $a$, $b$.",
   [(r"Tìm $a,b$ để đường thẳng $y=ax+b$ song song với $y=3x$ và đi qua $A(1;5)$.", r"$a=3$; $5=3\cdot1+b\Rightarrow b=2$. Vậy $y=3x+2$.")]),
  (r"Vị trí tương đối, giao điểm", r"So sánh hệ số; giải phương trình hoành độ giao điểm.",
   [(r"Tìm giao điểm của $y=2x-1$ và $y=-x+5$.", r"$2x-1=-x+5\Rightarrow x=2$, $y=3$. Giao điểm $(2;3)$.")]),
 ]),
]
# ---------- Chương VIII. Xác suất ----------
U8[7] = [
U(r"Kết quả có thể và kết quả thuận lợi", [
  r"Liệt kê tất cả kết quả có thể của phép thử; kết quả làm cho biến cố $A$ xảy ra gọi là <b>kết quả thuận lợi</b> cho $A$.",
  r"Các kết quả <b>đồng khả năng</b> khi chúng có khả năng xảy ra như nhau (đồng xu, xúc xắc cân đối; các thẻ giống nhau…).",
 ], S(360, 100, *[R(20 + 42 * i, 30, 36, 46, r"s f1" if (i + 1) % 2 == 0 else r"s", 6) for i in range(6)], *[T(38 + 42 * i, 60, str(i + 1), r"t b") for i in range(6)], T(318, 55, r"thuận lợi cho", r"t sm a"), T(318, 72, r"“số chẵn”", r"t sm a"), cap=r"Kết quả thuận lợi cho biến cố “số chẵn”"),
 [(r"Liệt kê kết quả", r"Liệt kê có hệ thống.",
   [(r"Chọn ngẫu nhiên một số tự nhiên có hai chữ số nhỏ hơn 20. Liệt kê kết quả thuận lợi cho biến cố “số đó là số nguyên tố”.", r"Kết quả có thể: 10 đến 19. Thuận lợi: 11; 13; 17; 19.")]),
 ]),
U(r"Xác suất lí thuyết và xác suất thực nghiệm", [
  r"Khi các kết quả đồng khả năng: $P(A)=\dfrac{\text{số kết quả thuận lợi cho }A}{\text{tổng số kết quả có thể}}$.",
  r"<b>Xác suất thực nghiệm</b>: $\dfrac kn$ với $k$ là số lần $A$ xảy ra trong $n$ lần thử.",
  r"Khi $n$ rất lớn, xác suất thực nghiệm xấp xỉ xác suất lí thuyết; dùng để ước lượng.",
 ], S(360, 120, L(30, 100, 340, 100), L(30, 100, 30, 15), L(30, 57.5, 340, 57.5, r"s d g"), T(345, 55, r"0,5", r"t sm g", r"start"), P([(40, 30), (70, 80), (100, 45), (140, 66), (190, 52), (240, 60), (290, 56), (330, 58)], r"s a w", False), T(180, 118, r"số lần tung tăng dần", r"t sm"), cap=r"Tần suất mặt sấp tiến dần về 0,5"),
 [(r"Tính xác suất lí thuyết", r"Đếm kết quả thuận lợi.",
   [(r"Hộp có 4 bi đỏ, 6 bi xanh. Lấy ngẫu nhiên 1 bi. Tính xác suất lấy được bi đỏ.", r"$P=\dfrac4{10}=0{,}4$.")]),
  (r"Ước lượng bằng xác suất thực nghiệm", r"Số lượng ≈ tổng × xác suất thực nghiệm.",
   [(r"Kiểm tra 200 sản phẩm thấy 6 phế phẩm. Ước lượng số phế phẩm trong lô 5 000 sản phẩm.", r"Xác suất thực nghiệm $\dfrac6{200}=0{,}03$ ⇒ khoảng $5000\cdot0{,}03=150$ phế phẩm.")]),
 ]),
]
# ---------- Chương IX. Tam giác đồng dạng ----------
U8[8] = [
U(r"Hai tam giác đồng dạng. Các trường hợp đồng dạng", [
  r"$\triangle A'B'C'\backsim\triangle ABC$ nếu các góc tương ứng bằng nhau và $\dfrac{A'B'}{AB}=\dfrac{B'C'}{BC}=\dfrac{C'A'}{CA}=k$ (tỉ số đồng dạng).",
  r"Đường thẳng song song với một cạnh, cắt hai cạnh kia tạo ra tam giác đồng dạng với tam giác đã cho.",
  r"<b>c.c.c</b>: ba cạnh tỉ lệ. <b>c.g.c</b>: hai cạnh tỉ lệ và góc xen giữa bằng nhau. <b>g.g</b>: hai góc bằng nhau.",
  r"Tỉ số chu vi bằng $k$; tỉ số diện tích bằng $k^2$.",
 ], S(360, 130, tri((60, 45), (20, 115), (120, 115)), arc(20, 115, 14, 0, 60), tri((240, 15), (180, 115), (330, 115), (r"A'", r"B'", r"C'")), arc(180, 115, 16, 0, 59), T(180, 20, r"k = 1,5", r"t b a"), cap=r"Hai tam giác đồng dạng"),
 [(r"Chứng minh đồng dạng", r"Thường dùng g.g (hai góc bằng nhau) hoặc c.g.c.",
   [(r"Tam giác $ABC$ vuông tại $A$, đường cao $AH$. Chứng minh $\triangle HBA\backsim\triangle ABC$.", r"$\widehat{AHB}=\widehat{BAC}=90^\circ$, $\hat B$ chung ⇒ $\triangle HBA\backsim\triangle ABC$ (g.g).")]),
  (r"Tính độ dài từ tỉ số đồng dạng", r"Lập tỉ lệ các cạnh tương ứng.",
   [(r"$\triangle ABC\backsim\triangle DEF$ với $AB=4$, $BC=6$, $DE=6$. Tính $EF$ và tỉ số diện tích.", r"$k=\dfrac{DE}{AB}=\dfrac32$ ⇒ $EF=9$. $\dfrac{S_{DEF}}{S_{ABC}}=\dfrac94$.")]),
 ]),
U(r"Định lí Pythagore và ứng dụng", [
  r"<b>Định lí Pythagore</b>: tam giác $ABC$ vuông tại $A$ thì $BC^2=AB^2+AC^2$.",
  r"<b>Định lí đảo</b>: nếu $BC^2=AB^2+AC^2$ thì tam giác $ABC$ vuông tại $A$.",
  r"Ứng dụng: tính cạnh tam giác vuông, đường chéo hình chữ nhật, khoảng cách.",
 ], S(360, 225, P([(80, 140), (80, 80), (160, 140)], r"s f1 w"), sq(80, 140, (1, 0), (0, -1), 9), P([(80, 140), (80, 80), (20, 80), (20, 140)], r"s f2"), P([(80, 140), (160, 140), (160, 220), (80, 220)], r"s f2"), P([(80, 80), (160, 140), (220, 60), (140, 0)], r"s f2"),
    T(50, 115, r"9", r"t b"), T(120, 185, r"16", r"t b"), T(150, 75, r"25", r"t b"), T(72, 112, r"3", r"t sm a", r"end"), T(120, 154, r"4", r"t sm a"), T(126, 104, r"5", r"t sm a"), T(285, 100, r"3² + 4² = 5²", r"t b a"), T(285, 125, r"9 + 16 = 25", r"t sm"), cap=r"Định lí Pythagore"),
 [(r"Tính độ dài cạnh", r"Cạnh huyền $=\sqrt{a^2+b^2}$; cạnh góc vuông $=\sqrt{c^2-b^2}$.",
   [(r"Tam giác vuông có cạnh huyền 13 cm, một cạnh góc vuông 5 cm. Tính cạnh còn lại.", r"$\sqrt{13^2-5^2}=\sqrt{144}=12$ cm.")]),
  (r"Nhận biết tam giác vuông", r"So sánh bình phương cạnh lớn nhất với tổng bình phương hai cạnh kia.",
   [(r"Tam giác có ba cạnh 7; 24; 25 có vuông không?", r"$7^2+24^2=49+576=625=25^2$ ⇒ vuông.")]),
  (r"Bài toán thực tế", r"Mô hình hoá bằng tam giác vuông.",
   [(r"Thang dài 5 m dựa vào tường, chân thang cách tường 1,4 m. Đầu thang cao bao nhiêu?", r"$\sqrt{5^2-1{,}4^2}=\sqrt{23{,}04}=4{,}8$ m.")]),
 ]),
U(r"Tam giác vuông đồng dạng. Hình đồng dạng", [
  r"Hai tam giác vuông đồng dạng nếu: có một góc nhọn bằng nhau; hoặc hai cạnh góc vuông tỉ lệ; hoặc <b>cạnh huyền và một cạnh góc vuông tỉ lệ</b>.",
  r"Tỉ số hai đường cao tương ứng bằng tỉ số đồng dạng.",
  r"<b>Hình đồng dạng phối cảnh</b> (vị tự) và hình đồng dạng: các hình có hình dạng giống nhau nhưng kích thước có thể khác.",
 ], S(360, 120, P([(30, 100), (30, 60), (90, 100)], r"s f1"), sq(30, 100, (1, 0), (0, -1), 7), P([(150, 100), (150, 20), (270, 100)], r"s f2"), sq(150, 100, (1, 0), (0, -1), 8), D(330, 60, r"dot a"), L(330, 60, 30, 60, r"s d"), L(330, 60, 90, 100, r"s d"), T(330, 50, r"O", r"t it a"), cap=r"Tam giác vuông đồng dạng"),
 [(r"Chứng minh tam giác vuông đồng dạng", r"Tìm góc nhọn bằng nhau hoặc cặp cạnh tỉ lệ.",
   [(r"Tam giác vuông $ABC$ ($\hat A=90^\circ$) có $AB=3$, $BC=5$ và tam giác vuông $DEF$ ($\hat D=90^\circ$) có $DE=6$, $EF=10$. Chúng có đồng dạng không?", r"$\dfrac{DE}{AB}=\dfrac{EF}{BC}=2$ (cạnh huyền và cạnh góc vuông tỉ lệ) ⇒ đồng dạng.")]),
  (r"Đo chiều cao bằng tam giác đồng dạng", r"Lập tỉ lệ giữa vật mẫu và vật cần đo.",
   [(r"Một người cao 1,6 m đứng cách cột đèn 6 m, bóng người dài 2 m (đầu bóng trùng đầu bóng cột đèn). Tính chiều cao cột đèn.", r"$\dfrac h{1{,}6}=\dfrac{6+2}2$ ⇒ $h=6{,}4$ m.")]),
 ]),
]
# ---------- Chương X. Hình khối ----------
U8[9] = [
U(r"Hình chóp tam giác đều", [
  r"Hình chóp tam giác đều $S.ABC$: đáy là tam giác đều, các mặt bên là các tam giác cân bằng nhau. Chân đường cao trùng tâm đáy.",
  r"Trung đoạn $d$: đường cao của mặt bên kẻ từ đỉnh. $S_{xq}=p\cdot d$ ($p$ là nửa chu vi đáy).",
  r"$V=\dfrac13S_{đáy}\cdot h$.",
 ], S(360, 130, pyr(40, 115, [(0, 0, 0), (110, 0, 0), (55, 70, 0)], (55, 23, 90), hidden={(0, 2), (1, 2), (2, 3)}, labels={0: (r"A", -8, 10), 1: (r"B", 8, 10), 2: (r"C", 8, 0), 3: (r"S", 0, -8)}), T(280, 55, r"V = 1/3 · S đáy · h", r"t b a"), T(280, 85, r"Sxq = p · d", r"t sm"), cap=r"Hình chóp tam giác đều"),
 [(r"Tính diện tích xung quanh", r"Nửa chu vi đáy nhân trung đoạn.",
   [(r"Hình chóp tam giác đều có cạnh đáy 6 cm, trung đoạn 5 cm. Tính $S_{xq}$.", r"$p=9$ cm ⇒ $S_{xq}=9\cdot5=45$ cm².")]),
  (r"Tính thể tích", r"Tính diện tích đáy rồi nhân chiều cao, chia 3.",
   [(r"Hình chóp tam giác đều có diện tích đáy 20 cm², chiều cao 9 cm. Tính thể tích.", r"$V=\dfrac13\cdot20\cdot9=60$ cm³.")]),
 ]),
U(r"Hình chóp tứ giác đều", [
  r"Hình chóp tứ giác đều $S.ABCD$: đáy là hình vuông, các mặt bên là các tam giác cân bằng nhau, chân đường cao là tâm hình vuông.",
  r"$S_{xq}=p\cdot d$; $S_{tp}=S_{xq}+S_{đáy}$; $V=\dfrac13S_{đáy}\cdot h=\dfrac13a^2h$.",
 ], S(360, 130, pyr(40, 115, [(0, 0, 0), (100, 0, 0), (100, 70, 0), (0, 70, 0)], (50, 35, 90), hidden={(2, 3), (3, 0), (3, 4)}), T(280, 55, r"V = 1/3 · a² · h", r"t b a"), cap=r"Hình chóp tứ giác đều"),
 [(r"Tính diện tích, thể tích", r"Dùng công thức, có thể cần Pythagore để tìm trung đoạn hoặc chiều cao.",
   [(r"Hình chóp tứ giác đều cạnh đáy 6 cm, chiều cao 4 cm. Tính trung đoạn, $S_{xq}$, $V$.", r"Trung đoạn $d=\sqrt{4^2+3^2}=5$ cm. $S_{xq}=12\cdot5=60$ cm². $V=\dfrac13\cdot36\cdot4=48$ cm³.")]),
  (r"Bài toán thực tế", r"Mô hình kim tự tháp, mái nhà…",
   [(r"Một chiếc lều hình chóp tứ giác đều cạnh đáy 2 m, cao 1,5 m. Tính thể tích không khí trong lều.", r"$V=\dfrac13\cdot4\cdot1{,}5=2$ m³.")]),
 ]),
]
