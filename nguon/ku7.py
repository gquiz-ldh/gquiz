from ku_common import *

def box3(ox, oy, a, b, c, k=1, labels=None, fill=True):
    V = [(0, 0, 0), (a, 0, 0), (a, b, 0), (0, b, 0), (0, 0, c), (a, 0, c), (a, b, c), (0, b, c)]
    E = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
    out, pts = solid(V, E, hidden={(2, 3), (3, 0), (3, 7)}, ox=ox, oy=oy, k=k, labels=labels)
    if fill: out = P([pts[0], pts[1], pts[5], pts[4]], r"f1") + out
    return out

U7 = {}
# ---------- Chương I. Số hữu tỉ ----------
U7[0] = [
U(r"Tập hợp các số hữu tỉ. Thứ tự", [
  r"Số hữu tỉ là số viết được dưới dạng $\dfrac ab$ với $a,b\in\mathbb Z$, $b\ne0$. Tập hợp số hữu tỉ kí hiệu $\mathbb Q$; $\mathbb N\subset\mathbb Z\subset\mathbb Q$.",
  r"Mỗi số hữu tỉ biểu diễn bởi một điểm trên trục số. Số đối của $a$ là $-a$.",
  r"So sánh: viết về cùng dạng phân số có mẫu dương (hoặc cùng dạng số thập phân) rồi so sánh. Nếu $a<b$ thì điểm $a$ nằm bên trái điểm $b$.",
  r"Tính chất bắc cầu: $a<b$ và $b<c$ thì $a<c$.",
 ], S(360, 100, numline(20, 55, 340, -2, 2, step=1, unit=80), *[L(20 + 20 * i, 51, 20 + 20 * i, 59, r"s thin") for i in range(17)], D(20 + 80 * 1.25, 55, r"dot a"), T(120, 40, r"−3/4", r"t sm a"), D(20 + 80 * 3.5, 55, r"dot a"), T(300, 40, r"1,5", r"t sm a"), cap=r"Biểu diễn −3/4 và 1,5 trên trục số"),
 [(r"Biểu diễn số hữu tỉ trên trục số", r"Viết dưới dạng phân số mẫu dương $\dfrac ab$; chia đoạn đơn vị thành $b$ phần bằng nhau.",
   [(r"Biểu diễn $\dfrac{-3}{4}$ trên trục số.", r"Chia đoạn từ 0 đến 1 thành 4 phần bằng nhau. Từ 0 đếm sang trái 3 phần, được điểm biểu diễn $-\dfrac34$.")]),
  (r"So sánh số hữu tỉ", r"Quy đồng mẫu dương hoặc đổi ra số thập phân; có thể so sánh với số trung gian (0, 1, −1).",
   [(r"So sánh $-0{,}6$ và $\dfrac{-5}{8}$.", r"$\dfrac{-5}{8}=-0{,}625$. Vì $0{,}6<0{,}625$ nên $-0{,}6>-0{,}625$, tức $-0{,}6>\dfrac{-5}8$.")]),
 ]),
U(r"Các phép tính với số hữu tỉ. Quy tắc chuyển vế", [
  r"Cộng, trừ, nhân, chia số hữu tỉ: đưa về phân số (hoặc số thập phân) rồi tính như với phân số. Các tính chất giao hoán, kết hợp, phân phối vẫn đúng.",
  r"<b>Quy tắc dấu ngoặc</b>: trước ngoặc có dấu “−” thì đổi dấu các số hạng khi bỏ ngoặc.",
  r"<b>Quy tắc chuyển vế</b>: chuyển một số hạng từ vế này sang vế kia thì đổi dấu: $x+a=b\iff x=b-a$.",
  r"Thứ tự thực hiện: ngoặc → luỹ thừa → nhân, chia → cộng, trừ.",
 ], S(360, 90, T(110, 40, r"x + a = b", r"t b"), Ar(150, 50, 215, 50, r"s a"), T(260, 40, r"x = b − a", r"t b a"), T(180, 75, r"chuyển vế: đổi dấu", r"t sm"), cap=r"Quy tắc chuyển vế"),
 [(r"Thực hiện phép tính", r"Đổi số thập phân, hỗn số ra phân số; quy đồng; rút gọn.",
   [(r"Tính $\left(-\dfrac23\right)+0{,}75-1\tfrac12$.", r"$=-\dfrac8{12}+\dfrac9{12}-\dfrac{18}{12}=-\dfrac{17}{12}$.")]),
  (r"Tính hợp lí", r"Nhóm các số hạng cùng mẫu, dùng tính chất phân phối.",
   [(r"Tính $\dfrac{3}{7}\cdot\dfrac{-5}{9}+\dfrac37\cdot\dfrac{-4}{9}$.", r"$=\dfrac37\cdot\left(\dfrac{-5}9+\dfrac{-4}9\right)=\dfrac37\cdot(-1)=-\dfrac37$.")]),
  (r"Tìm $x$", r"Dùng quy tắc chuyển vế, đưa về dạng $ax=b$.",
   [(r"Tìm $x$ biết $\dfrac12x-\dfrac34=-\dfrac54$.", r"$\dfrac12x=-\dfrac54+\dfrac34=-\dfrac12$ ⇒ $x=-1$.")]),
 ]),
U(r"Luỹ thừa với số mũ tự nhiên của một số hữu tỉ", [
  r"$x^n=\underbrace{x\cdot x\cdots x}_{n}$ ($x\in\mathbb Q$, $n\in\mathbb N^*$); $x^0=1$ ($x\ne0$).",
  r"$x^m\cdot x^n=x^{m+n}$; $x^m:x^n=x^{m-n}$ ($x\ne0$, $m\ge n$); $(x^m)^n=x^{mn}$.",
  r"$(x\cdot y)^n=x^ny^n$; $\left(\dfrac xy\right)^n=\dfrac{x^n}{y^n}$ ($y\ne0$).",
  r"Luỹ thừa bậc chẵn của số âm là số dương; bậc lẻ là số âm.",
 ], S(360, 100, table(20, 20, [[r"Công thức", r"Ví dụ"], [r"xᵐ·xⁿ = xᵐ⁺ⁿ", r"(½)²·(½)³ = (½)⁵"], [r"(xᵐ)ⁿ = xᵐⁿ", r"(0,2²)³ = 0,2⁶"]], [140, 170], 24), cap=r"Các công thức luỹ thừa"),
 [(r"Tính luỹ thừa", r"Áp dụng định nghĩa, chú ý dấu.",
   [(r"Tính $\left(-\dfrac23\right)^3$ và $(-0{,}5)^4$.", r"$\left(-\dfrac23\right)^3=-\dfrac8{27}$; $(-0{,}5)^4=0{,}0625$.")]),
  (r"Viết gọn, rút gọn biểu thức luỹ thừa", r"Đưa về cùng cơ số rồi áp dụng công thức.",
   [(r"Rút gọn $\dfrac{4^5\cdot 9^4}{2\cdot 6^9}$.", r"$=\dfrac{2^{10}\cdot3^8}{2\cdot2^9\cdot3^9}=\dfrac{2^{10}3^8}{2^{10}3^9}=\dfrac13$.")]),
  (r"Tìm $x$ trong luỹ thừa", r"Đưa hai vế về cùng cơ số hoặc cùng số mũ.",
   [(r"Tìm $x$ biết $\left(x-\dfrac12\right)^2=\dfrac9{16}$.", r"$x-\dfrac12=\pm\dfrac34$ ⇒ $x=\dfrac54$ hoặc $x=-\dfrac14$.")]),
 ]),
]
# ---------- Chương II. Số thực ----------
U7[1] = [
U(r"Số thập phân vô hạn tuần hoàn", [
  r"Phân số tối giản có mẫu dương chỉ chứa thừa số nguyên tố 2 và 5 viết được thành số thập phân <b>hữu hạn</b>; mẫu có thừa số nguyên tố khác 2 và 5 thì viết được thành số thập phân <b>vô hạn tuần hoàn</b>.",
  r"Viết gọn chu kì trong ngoặc: $\dfrac13=0{,}(3)$; $\dfrac{5}{11}=0{,}(45)$; $\dfrac16=0{,}1(6)$.",
  r"Mỗi số hữu tỉ biểu diễn bởi số thập phân hữu hạn hoặc vô hạn tuần hoàn.",
 ], S(360, 90, T(180, 35, r"5 : 11 = 0,454545… = 0,(45)", r"t b"), T(180, 65, r"chu kì 45 lặp lại mãi", r"t sm a"), cap=r"Số thập phân vô hạn tuần hoàn"),
 [(r"Nhận biết hữu hạn / vô hạn tuần hoàn", r"Rút gọn phân số, phân tích mẫu ra thừa số nguyên tố.",
   [(r"Phân số nào viết được dưới dạng số thập phân hữu hạn: $\dfrac{7}{20}$; $\dfrac{4}{15}$; $\dfrac{9}{12}$?", r"$\dfrac7{20}$: $20=2^2\cdot5$ ⇒ hữu hạn ($0{,}35$). $\dfrac4{15}$: $15=3\cdot5$ ⇒ vô hạn tuần hoàn ($0{,}2(6)$). $\dfrac9{12}=\dfrac34$ ⇒ hữu hạn ($0{,}75$).")]),
  (r"Viết số dưới dạng chu kì", r"Chia tử cho mẫu đến khi số dư lặp lại.",
   [(r"Viết $\dfrac{2}{7}$ dưới dạng số thập phân.", r"$2:7=0{,}285714285714\ldots=0{,}(285714)$.")]),
 ]),
U(r"Số vô tỉ. Căn bậc hai số học", [
  r"<b>Số vô tỉ</b> là số viết được dưới dạng số thập phân vô hạn <b>không</b> tuần hoàn, ví dụ $\sqrt2=1{,}41421\ldots$, $\pi=3{,}14159\ldots$",
  r"<b>Căn bậc hai số học</b> của $a\ge0$ là số $x\ge0$ sao cho $x^2=a$, kí hiệu $\sqrt a$. Ví dụ $\sqrt{49}=7$, $\sqrt0=0$.",
  r"$(\sqrt a)^2=a$ với $a\ge0$. Số âm không có căn bậc hai số học.",
  r"Dùng máy tính cầm tay để tính gần đúng căn bậc hai, làm tròn theo yêu cầu.",
 ], S(360, 130, R(40, 20, 90, 90, r"s f1"), P([(85, 20), (130, 65), (85, 110), (40, 65)], r"s f2"), T(85, 70, r"S = 2", r"t sm"), T(110, 38, r"√2", r"t sm a"), T(85, 125, r"hình vuông diện tích 2 có cạnh √2", r"t sm"),
    numline(200, 70, 345, 0, 2, step=1), D(200 + 1.414 * 72.5, 70, r"dot a"), T(200 + 1.414 * 72.5, 55, r"√2", r"t sm a"), cap=r"Độ dài √2 trên trục số"),
 [(r"Tính căn bậc hai số học", r"Tìm số không âm có bình phương bằng số đã cho.",
   [(r"Tính $\sqrt{81}$; $\sqrt{0{,}36}$; $\sqrt{\dfrac{25}{4}}$.", r"$9$; $0{,}6$; $\dfrac52$.")]),
  (r"Tìm $x$ biết $x^2=a$", r"$x^2=a$ ($a>0$) ⇒ $x=\pm\sqrt a$.",
   [(r"Tìm $x$ biết $x^2=16$ và $\sqrt{x}=3$.", r"$x^2=16$ ⇒ $x=4$ hoặc $x=-4$. $\sqrt x=3$ ⇒ $x=9$.")]),
 ]),
U(r"Tập hợp các số thực. Giá trị tuyệt đối", [
  r"Số hữu tỉ và số vô tỉ gọi chung là <b>số thực</b>, kí hiệu $\mathbb R$. Mỗi số thực biểu diễn bởi đúng một điểm trên trục số và ngược lại.",
  r"<b>Giá trị tuyệt đối</b> $|x|$ là khoảng cách từ điểm $x$ đến điểm 0: $|x|=x$ nếu $x\ge0$; $|x|=-x$ nếu $x<0$. Luôn có $|x|\ge0$.",
  r"So sánh số thực như so sánh số thập phân. Với $a,b\ge0$: $a<b\iff\sqrt a<\sqrt b$.",
  r"Làm tròn số thực theo độ chính xác cho trước.",
 ], S(360, 100, numline(20, 60, 340, -4, 4), Ar(180, 35, 60 + 4, 35, r"s a"), Ar(180, 35, 296, 35, r"s a"), T(120, 25, r"|−3| = 3", r"t sm a"), T(240, 25, r"|3| = 3", r"t sm a"), cap=r"Giá trị tuyệt đối là khoảng cách đến 0"),
 [(r"Tính giá trị tuyệt đối", r"Xét dấu của biểu thức bên trong.",
   [(r"Tính $|-2{,}5|+|1-\sqrt2|$.", r"$|-2{,}5|=2{,}5$; $1-\sqrt2<0$ nên $|1-\sqrt2|=\sqrt2-1$. Tổng: $1{,}5+\sqrt2$.")]),
  (r"Tìm $x$ chứa giá trị tuyệt đối", r"$|x|=a$ ($a>0$) ⇒ $x=\pm a$; $|x|=0$ ⇒ $x=0$; $|x|=a<0$ vô nghiệm.",
   [(r"Tìm $x$: $|x-1|=3$.", r"$x-1=3$ hoặc $x-1=-3$ ⇒ $x=4$ hoặc $x=-2$.")]),
  (r"Sắp xếp số thực", r"Đổi ra số thập phân gần đúng.",
   [(r"Sắp xếp tăng dần: $\sqrt5;\ 2{,}2;\ \dfrac94;\ -\sqrt3$.", r"$\sqrt5\approx2{,}236$; $\dfrac94=2{,}25$; $-\sqrt3\approx-1{,}73$. Thứ tự: $-\sqrt3<2{,}2<\sqrt5<\dfrac94$.")]),
 ]),
]
# ---------- Chương III. Góc và đường thẳng song song ----------
U7[2] = [
U(r"Góc ở vị trí đặc biệt. Tia phân giác", [
  r"<b>Hai góc kề bù</b>: có một cạnh chung, hai cạnh còn lại là hai tia đối nhau; tổng bằng $180^\circ$.",
  r"<b>Hai góc đối đỉnh</b>: mỗi cạnh của góc này là tia đối của một cạnh của góc kia. Hai góc đối đỉnh thì bằng nhau.",
  r"<b>Tia phân giác</b> $Oz$ của $\widehat{xOy}$: nằm giữa $Ox$, $Oy$ và $\widehat{xOz}=\widehat{zOy}=\dfrac12\widehat{xOy}$.",
  r"Vẽ tia phân giác bằng thước đo góc hoặc gấp giấy / compa.",
 ], S(360, 120, L(20, 95, 170, 35), L(20, 35, 170, 95), D(95, 65), T(95, 85, r"O", r"t it"), arc(95, 65, 18, 22, 158, r"s a"), arc(95, 65, 18, 202, 338, r"s a"), T(95, 40, r"1", r"t sm a"), T(95, 98, r"", r"t"),
    Ar(220, 100, 345, 100), Ar(220, 100, 290, 25), Ar(220, 100, 340, 55, r"s g"), arc(220, 100, 30, 0, 22), arc(220, 100, 36, 22, 47), T(345, 115, r"x", r"t it"), T(296, 20, r"y", r"t it"), T(350, 52, r"z", r"t it g"), cap=r"Hai góc đối đỉnh; Oz là tia phân giác"),
 [(r"Tính góc kề bù, đối đỉnh", r"Kề bù: tổng $180^\circ$. Đối đỉnh: bằng nhau.",
   [(r"Hai đường thẳng cắt nhau tại $O$ tạo thành $\widehat{AOB}=50^\circ$. Tính ba góc còn lại.", r"Góc đối đỉnh với $\widehat{AOB}$ bằng $50^\circ$; hai góc còn lại kề bù với nó nên bằng $180^\circ-50^\circ=130^\circ$.")]),
  (r"Tia phân giác", r"Góc tạo bởi tia phân giác và một cạnh bằng nửa góc.",
   [(r"$\widehat{xOy}$ và $\widehat{yOx'}$ kề bù, $\widehat{xOy}=70^\circ$. $Ot$ là tia phân giác của $\widehat{yOx'}$. Tính $\widehat{x'Ot}$.", r"$\widehat{yOx'}=110^\circ$ ⇒ $\widehat{x'Ot}=55^\circ$.")]),
 ]),
U(r"Hai đường thẳng song song. Tiên đề Euclid", [
  r"Đường thẳng $c$ cắt $a$, $b$ tạo ra các cặp góc <b>so le trong</b>, <b>đồng vị</b>, <b>trong cùng phía</b>.",
  r"<b>Dấu hiệu</b>: nếu có một cặp góc so le trong (hoặc đồng vị) bằng nhau thì $a\parallel b$.",
  r"<b>Tiên đề Euclid</b>: qua một điểm ở ngoài đường thẳng chỉ có một đường thẳng song song với đường thẳng đó.",
  r"<b>Tính chất</b>: nếu $a\parallel b$ thì các góc so le trong bằng nhau, đồng vị bằng nhau, trong cùng phía bù nhau. Nếu $a\perp c$, $b\perp c$ thì $a\parallel b$; nếu $a\parallel b$ và $c\perp a$ thì $c\perp b$.",
 ], S(360, 130, L(20, 40, 340, 40), L(20, 95, 340, 95), L(120, 120, 240, 15, r"s a"), T(345, 35, r"a", r"t it"), T(345, 90, r"b", r"t it"), T(245, 15, r"c", r"t it a"),
    arc(211, 40, 16, 180, 222, r"s g"), arc(149, 95, 16, 0, 42, r"s g"), T(180, 52, r"", r"t"), T(186, 33, r"A", r"t it"), T(160, 112, r"B", r"t it"), T(270, 125, r"so le trong bằng nhau ⇒ a ∥ b", r"t sm g"), cap=r"Góc so le trong tạo bởi đường thẳng c cắt a, b"),
 [(r"Chứng minh hai đường thẳng song song", r"Chỉ ra cặp góc so le trong (đồng vị) bằng nhau, hoặc cùng vuông góc với đường thứ ba.",
   [(r"Đường thẳng $c$ cắt $a$ tại $A$, cắt $b$ tại $B$, $\widehat{A_1}=65^\circ$, $\widehat{B_1}=65^\circ$ ở vị trí đồng vị. Hỏi $a$ và $b$ có song song không?", r"Có. Hai góc đồng vị bằng nhau nên $a\parallel b$.")]),
  (r"Tính góc khi có hai đường thẳng song song", r"Dùng tính chất so le trong, đồng vị bằng nhau, trong cùng phía bù nhau.",
   [(r"Cho $a\parallel b$, $c$ cắt $a$ tại $A$ và $b$ tại $B$. Góc trong cùng phía tại $A$ bằng $112^\circ$. Tính góc trong cùng phía tại $B$.", r"Hai góc trong cùng phía bù nhau: $180^\circ-112^\circ=68^\circ$.")]),
  (r"Bài toán có đường thẳng phụ", r"Kẻ thêm đường song song qua đỉnh góc để tách góc.",
   [(r"Cho $Ax\parallel By$, điểm $O$ nằm giữa hai đường, $\widehat{xAO}=40^\circ$, $\widehat{yBO}=30^\circ$ (cùng phía phải). Tính $\widehat{AOB}$.", r"Qua $O$ kẻ $Oz\parallel Ax$ (cũng song song $By$). Theo so le trong: $\widehat{AOz}=40^\circ$, $\widehat{zOB}=30^\circ$. Vậy $\widehat{AOB}=70^\circ$.")]),
 ]),
U(r"Định lí và chứng minh định lí", [
  r"<b>Định lí</b> là một khẳng định được suy ra từ những khẳng định đúng đã biết; thường phát biểu dạng “Nếu … thì …”.",
  r"Phần sau “Nếu” là <b>giả thiết</b> (GT), phần sau “thì” là <b>kết luận</b> (KL).",
  r"<b>Chứng minh</b> định lí: dùng lập luận suy ra kết luận từ giả thiết, mỗi bước có căn cứ.",
 ], S(360, 100, table(40, 20, [[r"GT", r"a ⊥ c, b ⊥ c"], [r"KL", r"a ∥ b"]], [60, 220], 30, head=False), T(180, 95, r"ghi giả thiết – kết luận", r"t sm a"), cap=r"Ghi giả thiết và kết luận"),
 [(r"Viết GT, KL", r"Tách phần “Nếu” và phần “thì”.",
   [(r"Viết GT, KL của định lí: “Hai góc đối đỉnh thì bằng nhau”.", r"GT: $\widehat{O_1}$ và $\widehat{O_3}$ đối đỉnh. KL: $\widehat{O_1}=\widehat{O_3}$.")]),
  (r"Chứng minh định lí", r"Viết dãy suy luận, mỗi bước kèm lí do.",
   [(r"Chứng minh: hai góc đối đỉnh thì bằng nhau.", r"$\widehat{O_1}+\widehat{O_2}=180^\circ$ (kề bù), $\widehat{O_3}+\widehat{O_2}=180^\circ$ (kề bù). Suy ra $\widehat{O_1}=\widehat{O_3}$.")]),
 ]),
]
# ---------- Chương IV. Tam giác bằng nhau ----------
A, B, C = (90, 20), (25, 115), (165, 115)
U7[3] = [
U(r"Tổng các góc trong một tam giác", [
  r"Tổng ba góc trong một tam giác bằng $180^\circ$: $\hat A+\hat B+\hat C=180^\circ$.",
  r"Tam giác vuông có hai góc nhọn phụ nhau: $\hat B+\hat C=90^\circ$.",
  r"Phân loại theo góc: tam giác nhọn (ba góc nhọn), vuông (một góc vuông), tù (một góc tù).",
 ], S(360, 130, tri(A, B, C), arc(*A, 16, 235, 305), arc(*B, 18, 0, 55), arc(*C, 18, 125, 180), T(240, 60, r"Â + B̂ + Ĉ = 180°", r"t b a"), cap=r"Tổng ba góc trong tam giác"),
 [(r"Tính góc trong tam giác", r"Dùng tổng $180^\circ$ hoặc tính chất hai góc phụ nhau trong tam giác vuông.",
   [(r"Tam giác $ABC$ có $\hat A=70^\circ$, $\hat B=\hat C$. Tính $\hat B$.", r"$\hat B+\hat C=110^\circ$ ⇒ $\hat B=\hat C=55^\circ$.")]),
  (r"Góc ngoài của tam giác", r"Góc ngoài bằng tổng hai góc trong không kề với nó.",
   [(r"Tam giác $ABC$ có $\hat A=60^\circ$, $\hat B=45^\circ$. Tính góc ngoài tại $C$.", r"Góc ngoài tại $C$ = $\hat A+\hat B=105^\circ$.")]),
 ]),
U(r"Các trường hợp bằng nhau của tam giác", [
  r"Hai tam giác bằng nhau khi có các cạnh tương ứng bằng nhau và các góc tương ứng bằng nhau. Viết $\triangle ABC=\triangle A'B'C'$ theo đúng thứ tự đỉnh tương ứng.",
  r"<b>c.c.c</b>: ba cạnh tương ứng bằng nhau.",
  r"<b>c.g.c</b>: hai cạnh và góc xen giữa tương ứng bằng nhau.",
  r"<b>g.c.g</b>: một cạnh và hai góc kề cạnh đó tương ứng bằng nhau.",
 ], S(360, 130, tri((80, 20), (20, 110), (150, 110)), tick(80, 20, 20, 110), tick(20, 110, 150, 110, 2), arc(20, 110, 18, 0, 56),
    tri((270, 20), (210, 110), (340, 110), (r"A'", r"B'", r"C'")), tick(270, 20, 210, 110), tick(210, 110, 340, 110, 2), arc(210, 110, 18, 0, 56), T(180, 15, r"c.g.c", r"t b a"), cap=r"Trường hợp cạnh – góc – cạnh"),
 [(r"Chứng minh hai tam giác bằng nhau", r"Liệt kê ba yếu tố bằng nhau, chỉ rõ trường hợp.",
   [(r"Cho $AB=AC$, $AM$ là tia phân giác của $\hat A$ ($M\in BC$). Chứng minh $\triangle ABM=\triangle ACM$.", r"$AB=AC$ (GT); $\widehat{BAM}=\widehat{CAM}$ (phân giác); $AM$ chung. Vậy $\triangle ABM=\triangle ACM$ (c.g.c).")]),
  (r"Suy ra cạnh, góc bằng nhau", r"Từ hai tam giác bằng nhau suy ra các yếu tố tương ứng.",
   [(r"Từ ví dụ trên, chứng minh $MB=MC$ và $AM\perp BC$.", r"$MB=MC$ (cạnh tương ứng). $\widehat{AMB}=\widehat{AMC}$ mà tổng bằng $180^\circ$ nên mỗi góc $90^\circ$ ⇒ $AM\perp BC$.")]),
 ]),
U(r"Tam giác vuông bằng nhau. Tam giác cân. Đường trung trực", [
  r"Hai tam giác vuông bằng nhau nếu: hai cạnh góc vuông; một cạnh góc vuông và góc nhọn kề; cạnh huyền và một góc nhọn; <b>cạnh huyền và một cạnh góc vuông</b>.",
  r"<b>Tam giác cân</b> tại $A$: $AB=AC$; hai góc ở đáy bằng nhau $\hat B=\hat C$. Ngược lại, tam giác có hai góc bằng nhau là tam giác cân. Tam giác đều: ba góc $60^\circ$.",
  r"<b>Đường trung trực</b> của đoạn $AB$: vuông góc với $AB$ tại trung điểm. Điểm nằm trên trung trực thì cách đều $A$ và $B$ (và ngược lại).",
 ], S(360, 130, tri((80, 15), (20, 115), (140, 115)), tick(80, 15, 20, 115), tick(80, 15, 140, 115), arc(20, 115, 16, 0, 59), arc(140, 115, 16, 121, 180), L(80, 15, 80, 115, r"s d"),
    L(200, 90, 340, 90), D(200, 90), D(340, 90), T(200, 108, r"A", r"t it"), T(340, 108, r"B", r"t it"), L(270, 15, 270, 125, r"s a"), sq(270, 90, (1, 0), (0, -1), 8), D(270, 35, r"dot a"), L(270, 35, 200, 90, r"s d"), L(270, 35, 340, 90, r"s d"), T(282, 32, r"M", r"t it a"), cap=r"Tam giác cân và đường trung trực"),
 [(r"Chứng minh tam giác cân", r"Chỉ ra hai cạnh bằng nhau hoặc hai góc bằng nhau.",
   [(r"Tam giác $ABC$ có $\hat A=40^\circ$, $\hat B=70^\circ$. Tam giác có cân không?", r"$\hat C=180^\circ-40^\circ-70^\circ=70^\circ=\hat B$ ⇒ tam giác cân tại $A$.")]),
  (r"Tính góc trong tam giác cân", r"Hai góc đáy bằng nhau: $\hat B=\hat C=\dfrac{180^\circ-\hat A}2$.",
   [(r"Tam giác $ABC$ cân tại $A$ có $\hat B=50^\circ$. Tính $\hat A$.", r"$\hat C=50^\circ$ ⇒ $\hat A=80^\circ$.")]),
  (r"Đường trung trực", r"Điểm cách đều hai mút thì thuộc trung trực.",
   [(r"$M$ cách đều $A$ và $B$, $N$ cũng cách đều $A$ và $B$ ($M\ne N$). Chứng minh $MN$ là trung trực của $AB$.", r"$M$, $N$ cùng thuộc trung trực của $AB$; qua hai điểm có một đường thẳng nên $MN$ là trung trực của $AB$.")]),
 ]),
]
# ---------- Chương V. Thu thập và biểu diễn dữ liệu ----------
def pie(cx, cy, r, fr, cls=(r"f1", r"f2", r"", r"f1")):
    out, a0 = r"", 90
    for i, x in enumerate(fr):
        a1 = a0 - 360 * x; p0 = (cx + r * math.cos(math.radians(a0)), cy - r * math.sin(math.radians(a0))); p1 = (cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1)))
        large = 1 if x > 0.5 else 0
        out += r'<path class="s %s" d="M%s %s L%s %s A%s %s 0 %d 1 %s %s Z"/>' % (cls[i % len(cls)], f(cx), f(cy), f(p0[0]), f(p0[1]), f(r), f(r), large, f(p1[0]), f(p1[1]))
        am = math.radians((a0 + a1) / 2); out += T(cx + r * 0.6 * math.cos(am), cy - r * 0.6 * math.sin(am) + 4, r"%d%%" % round(x * 100), r"t sm")
        a0 = a1
    return out
U7[4] = [
U(r"Thu thập và phân loại dữ liệu", [
  r"Dữ liệu <b>định tính</b> (màu sắc, ý kiến, loại …) và dữ liệu <b>định lượng</b> (số đo, số lượng). Định lượng chia thành rời rạc và liên tục.",
  r"Dữ liệu cần <b>đại diện</b> cho toàn thể đối tượng điều tra; kiểm tra tính hợp lí trước khi phân tích.",
  r"Các cách thu thập: quan sát, làm thí nghiệm, lập phiếu hỏi, phỏng vấn, tìm trên sách báo, internet.",
 ], S(360, 100, table(20, 15, [[r"Dữ liệu", r"Loại"], [r"Môn thể thao yêu thích", r"định tính"], [r"Chiều cao (cm)", r"định lượng"]], [200, 110], 24), cap=r"Phân loại dữ liệu"),
 [(r"Phân loại dữ liệu", r"Dữ liệu là số đo/số đếm → định lượng; còn lại → định tính.",
   [(r"Cho các dữ liệu: cân nặng học sinh, xếp loại học lực, số anh chị em, màu áo. Phân loại.", r"Định lượng: cân nặng, số anh chị em. Định tính: xếp loại học lực, màu áo.")]),
  (r"Tính đại diện của dữ liệu", r"Mẫu phải chọn đa dạng, không chỉ một nhóm nhỏ đặc biệt.",
   [(r"Muốn biết thời gian dùng điện thoại của học sinh toàn trường, bạn An chỉ hỏi các bạn trong câu lạc bộ game. Kết quả có đại diện không?", r"Không, vì câu lạc bộ game chỉ là một nhóm có thói quen đặc biệt, không đại diện cho toàn trường.")]),
 ]),
U(r"Biểu đồ hình quạt tròn", [
  r"Biểu đồ hình quạt tròn biểu diễn tỉ lệ phần trăm của từng phần so với toàn thể; cả hình tròn ứng với $100\%$.",
  r"Góc ở tâm của mỗi hình quạt: $360^\circ\cdot\text{tỉ lệ}$ (ví dụ $25\%$ ứng với $90^\circ$).",
  r"Đọc biểu đồ: so sánh các phần, tính số lượng = tổng × tỉ lệ phần trăm.",
 ], S(360, 130, pie(80, 65, 55, [0.4, 0.25, 0.2, 0.15]), R(170, 25, 12, 12, r"s f1"), T(190, 35, r"Bóng đá 40%", r"t sm", r"start"), R(170, 50, 12, 12, r"s f2"), T(190, 60, r"Cầu lông 25%", r"t sm", r"start"), R(170, 75, 12, 12, r"s"), T(190, 85, r"Bơi 20%", r"t sm", r"start"), T(190, 110, r"Khác 15%", r"t sm", r"start"), cap=r"Biểu đồ hình quạt tròn môn thể thao yêu thích"),
 [(r"Đọc biểu đồ hình quạt", r"Đọc tỉ lệ từng phần, nhân với tổng số để ra số lượng.",
   [(r"Lớp 7A có 40 học sinh; biểu đồ cho 40% thích bóng đá, 25% cầu lông. Có bao nhiêu em thích bóng đá, cầu lông?", r"Bóng đá: $40\cdot40\%=16$ em. Cầu lông: $40\cdot25\%=10$ em.")]),
  (r"Lập biểu đồ hình quạt", r"Tính tỉ lệ phần trăm từng phần, đổi ra góc ở tâm.",
   [(r"Kết quả khảo sát: 18 em đi bộ, 12 em đi xe đạp, 10 em được đưa đón. Tính tỉ lệ phần trăm và góc ở tâm.", r"Tổng 40. Đi bộ $45\%$ ($162^\circ$); xe đạp $30\%$ ($108^\circ$); đưa đón $25\%$ ($90^\circ$).")]),
 ]),
U(r"Biểu đồ đoạn thẳng", [
  r"Biểu đồ đoạn thẳng biểu diễn sự thay đổi của một đại lượng theo thời gian: các điểm nối bởi đoạn thẳng.",
  r"Trục ngang: thời gian; trục đứng: giá trị đại lượng.",
  r"Đọc biểu đồ: tìm thời điểm tăng, giảm, giá trị lớn nhất, nhỏ nhất, xu hướng.",
 ], S(360, 130, L(30, 110, 340, 110), L(30, 110, 30, 15), P([(70, 85), (130, 60), (190, 70), (250, 35), (310, 45)], r"s a w", False), *[D(x, y, r"dot a") for x, y in [(70, 85), (130, 60), (190, 70), (250, 35), (310, 45)]],
    *[T(x, 126, n, r"t sm") for x, n in [(70, r"T1"), (130, r"T2"), (190, r"T3"), (250, r"T4"), (310, r"T5")]], cap=r"Biểu đồ đoạn thẳng theo tháng"),
 [(r"Đọc biểu đồ đoạn thẳng", r"Xác định toạ độ từng điểm, so sánh các điểm kề nhau.",
   [(r"Nhiệt độ trung bình 5 tháng: 18, 21, 20, 25, 24 (°C). Tháng nào tăng nhiều nhất so với tháng trước?", r"Tháng 4 tăng $25-20=5^\circ$C — tăng nhiều nhất.")]),
  (r"Nhận xét xu hướng", r"Quan sát hướng đi lên, đi xuống của đường gấp khúc.",
   [(r"Dựa vào dữ liệu trên, nhận xét chung về nhiệt độ.", r"Nhiệt độ có xu hướng tăng từ tháng 1 đến tháng 4, giảm nhẹ ở tháng 3 và tháng 5.")]),
 ]),
]
# ---------- Chương VI. Tỉ lệ thức và đại lượng tỉ lệ ----------
U7[5] = [
U(r"Tỉ lệ thức", [
  r"Tỉ lệ thức là đẳng thức của hai tỉ số $\dfrac ab=\dfrac cd$ (hay $a:b=c:d$); $a,d$ là ngoại tỉ, $b,c$ là trung tỉ.",
  r"Tính chất: $\dfrac ab=\dfrac cd\Rightarrow ad=bc$ (tích ngoại tỉ bằng tích trung tỉ).",
  r"Từ $ad=bc$ ($a,b,c,d\ne0$) lập được bốn tỉ lệ thức: $\dfrac ab=\dfrac cd$, $\dfrac ac=\dfrac bd$, $\dfrac db=\dfrac ca$, $\dfrac dc=\dfrac ba$.",
 ], S(360, 90, T(180, 40, r"a/b = c/d  ⇒  a·d = b·c", r"t b"), L(110, 55, 255, 55, r"s thin"), T(180, 75, r"ngoại tỉ: a, d    trung tỉ: b, c", r"t sm a"), cap=r"Tính chất tỉ lệ thức"),
 [(r"Tìm số hạng chưa biết", r"$x=\dfrac{bc}{d}$ (ngoại tỉ chưa biết = tích trung tỉ : ngoại tỉ đã biết).",
   [(r"Tìm $x$: $\dfrac{x}{15}=\dfrac{-4}{6}$.", r"$6x=15\cdot(-4)=-60$ ⇒ $x=-10$.")]),
  (r"Lập tỉ lệ thức", r"Từ đẳng thức tích lập các tỉ lệ thức.",
   [(r"Lập các tỉ lệ thức từ $2\cdot15=5\cdot6$.", r"$\dfrac25=\dfrac6{15}$; $\dfrac26=\dfrac5{15}$; $\dfrac{15}5=\dfrac62$; $\dfrac{15}6=\dfrac52$.")]),
 ]),
U(r"Dãy tỉ số bằng nhau", [
  r"$\dfrac ab=\dfrac cd=\dfrac ef=\dfrac{a+c+e}{b+d+f}=\dfrac{a-c+e}{b-d+f}$ (các mẫu khác 0).",
  r"Nói các số $x,y,z$ tỉ lệ với $a,b,c$: $\dfrac xa=\dfrac yb=\dfrac zc$ hay $x:y:z=a:b:c$.",
  r"Dạng toán: biết tổng (hiệu) và tỉ số → tìm các số.",
 ], S(360, 100, R(30, 40, 90, 26, r"s f1"), R(120, 40, 135, 26, r"s f2"), T(75, 58, r"x: 2 phần", r"t sm"), T(187, 58, r"y: 3 phần", r"t sm"), T(140, 30, r"x + y = 50", r"t sm a"), T(300, 58, r"1 phần = 10", r"t b a"), cap=r"Chia 50 theo tỉ lệ 2 : 3"),
 [(r"Tìm hai số biết tổng và tỉ số", r"Đặt $\dfrac xa=\dfrac yb=k$, dùng tính chất dãy tỉ số bằng nhau.",
   [(r"Tìm $x,y$ biết $\dfrac x2=\dfrac y3$ và $x+y=50$.", r"$\dfrac x2=\dfrac y3=\dfrac{x+y}{5}=10$ ⇒ $x=20$, $y=30$.")]),
  (r"Bài toán chia tỉ lệ", r"Gọi ẩn, lập dãy tỉ số, áp dụng tính chất.",
   [(r"Ba lớp 7A, 7B, 7C trồng 120 cây theo tỉ lệ $3:4:5$. Mỗi lớp trồng bao nhiêu cây?", r"$\dfrac a3=\dfrac b4=\dfrac c5=\dfrac{120}{12}=10$ ⇒ 30, 40, 50 cây.")]),
 ]),
U(r"Đại lượng tỉ lệ thuận, tỉ lệ nghịch", [
  r"$y$ <b>tỉ lệ thuận</b> với $x$ theo hệ số $k$ ($k\ne0$): $y=kx$. Khi đó $\dfrac{y_1}{x_1}=\dfrac{y_2}{x_2}=k$ và $\dfrac{x_1}{x_2}=\dfrac{y_1}{y_2}$.",
  r"$y$ <b>tỉ lệ nghịch</b> với $x$ theo hệ số $a$ ($a\ne0$): $y=\dfrac ax$ hay $xy=a$. Khi đó $x_1y_1=x_2y_2=a$ và $\dfrac{x_1}{x_2}=\dfrac{y_2}{y_1}$.",
  r"Nhận biết: cùng tăng (giảm) theo cùng một tỉ số → tỉ lệ thuận; một đại lượng tăng bao nhiêu lần thì đại lượng kia giảm bấy nhiêu lần → tỉ lệ nghịch.",
 ], S(360, 130, table(10, 15, [[r"x", r"1", r"2", r"3"], [r"y = 2x", r"2", r"4", r"6"], [r"y = 6/x", r"6", r"3", r"2"]], [60, 35, 35, 35], 24),
    T(260, 40, r"y = kx: tỉ số y/x không đổi", r"t sm a"), T(260, 75, r"xy = a: tích không đổi", r"t sm g"), cap=r"Bảng giá trị tỉ lệ thuận và tỉ lệ nghịch"),
 [(r"Bài toán tỉ lệ thuận", r"Lập tỉ số bằng nhau hoặc dùng dãy tỉ số.",
   [(r"5 m dây đồng nặng 43 g. 12 m dây cùng loại nặng bao nhiêu gam?", r"Khối lượng tỉ lệ thuận với chiều dài: $\dfrac{43}5=\dfrac x{12}$ ⇒ $x=103{,}2$ g.")]),
  (r"Bài toán tỉ lệ nghịch", r"Tích không đổi: $x_1y_1=x_2y_2$.",
   [(r"12 công nhân làm xong một việc trong 10 ngày. Muốn xong trong 8 ngày cần bao nhiêu công nhân (năng suất như nhau)?", r"Số người tỉ lệ nghịch với số ngày: $12\cdot10=x\cdot8$ ⇒ $x=15$ công nhân.")]),
  (r"Chia tỉ lệ nghịch", r"$x,y,z$ tỉ lệ nghịch với $a,b,c$ ⇔ $x,y,z$ tỉ lệ thuận với $\dfrac1a,\dfrac1b,\dfrac1c$.",
   [(r"Ba đội máy cày cùng diện tích hết 3, 4, 6 ngày. Ba đội có tổng 18 máy. Mỗi đội có mấy máy?", r"Số máy tỉ lệ nghịch với số ngày: $3a=4b=6c$ ⇒ $\dfrac a4=\dfrac b3=\dfrac c2=\dfrac{18}9=2$ ⇒ 8, 6, 4 máy.")]),
 ]),
]
# ---------- Chương VII. Biểu thức đại số và đa thức một biến ----------
U7[6] = [
U(r"Biểu thức đại số", [
  r"Biểu thức đại số gồm số, chữ (biến) nối bởi các phép toán. Ví dụ chu vi hình chữ nhật $2(a+b)$.",
  r"Tính giá trị biểu thức: thay giá trị của biến vào rồi thực hiện phép tính.",
  r"Viết gọn: $x\cdot y=xy$; $4\cdot x=4x$; $x\cdot x=x^2$.",
 ], S(360, 100, R(40, 25, 120, 60, r"s f1"), T(100, 20, r"a", r"t it"), T(30, 60, r"b", r"t it"), T(270, 45, r"P = 2(a + b)", r"t b"), T(270, 75, r"S = a·b", r"t b a"), cap=r"Biểu thức chu vi, diện tích"),
 [(r"Viết biểu thức đại số", r"Dịch lời văn thành phép toán.",
   [(r"Viết biểu thức tính số tiền mua $x$ quyển vở giá 8 000 đồng và $y$ bút giá 5 000 đồng.", r"$8000x+5000y$ (đồng).")]),
  (r"Tính giá trị biểu thức", r"Thay số, chú ý dấu ngoặc với số âm.",
   [(r"Tính $3x^2-2x+1$ tại $x=-2$.", r"$3\cdot4-2\cdot(-2)+1=12+4+1=17$.")]),
 ]),
U(r"Đa thức một biến. Nghiệm của đa thức", [
  r"<b>Đơn thức một biến</b>: $ax^n$. <b>Đa thức một biến</b> là tổng các đơn thức một biến; thu gọn và sắp xếp theo luỹ thừa giảm dần.",
  r"<b>Bậc</b> của đa thức (thu gọn, khác 0) là số mũ lớn nhất của biến. Hệ số cao nhất, hệ số tự do.",
  r"$x=a$ là <b>nghiệm</b> của đa thức $P(x)$ nếu $P(a)=0$.",
 ], S(360, 120, Ax(180, 95, 35, 25, -4, 4.5, -1, 3.4).axes(), Ax(180, 95, 35, 25, -4, 4.5, -1, 3.4).plot(lambda x: (x * x - 4) / 2 + 1, -3, 3), D(180 + 1.414 * 35, 95, r"dot a"), D(180 - 1.414 * 35, 95, r"dot a"), T(290, 118, r"nghiệm: P(a) = 0", r"t sm a"), cap=r"Nghiệm là hoành độ giao điểm với trục Ox"),
 [(r"Thu gọn, sắp xếp, tìm bậc", r"Cộng các đơn thức cùng bậc, sắp xếp giảm dần.",
   [(r"Thu gọn và tìm bậc: $P(x)=3x^2-5x+x^3-x^2+4-x^3+2x$.", r"$P(x)=2x^2-3x+4$, bậc 2, hệ số cao nhất 2, hệ số tự do 4.")]),
  (r"Kiểm tra nghiệm, tìm nghiệm", r"Thay giá trị; giải $P(x)=0$ với đa thức bậc nhất.",
   [(r"Tìm nghiệm của $P(x)=2x-6$. $x=-1$ có là nghiệm của $Q(x)=x^2+x$ không?", r"$2x-6=0$ ⇒ $x=3$. $Q(-1)=1-1=0$ nên $x=-1$ là nghiệm của $Q$.")]),
 ]),
U(r"Phép cộng, trừ, nhân, chia đa thức một biến", [
  r"Cộng, trừ: thu gọn các hạng tử cùng bậc (đặt theo cột dọc cho dễ).",
  r"Nhân: $A(B+C)=AB+AC$; nhân mỗi hạng tử của đa thức này với từng hạng tử của đa thức kia.",
  r"Chia đa thức cho đa thức (đặt tính như chia số): $A=B\cdot Q+R$, bậc $R$ nhỏ hơn bậc $B$; $R=0$ là chia hết.",
 ], S(360, 120, T(40, 30, r"x² − 5x + 6", r"t b", r"start"), L(150, 15, 150, 110, r"s"), L(150, 40, 250, 40, r"s"), T(160, 30, r"x − 2", r"t b", r"start"), T(160, 58, r"x − 3", r"t b a", r"start"),
    T(40, 55, r"x² − 2x", r"t sm", r"start"), L(40, 62, 130, 62, r"s thin"), T(55, 80, r"−3x + 6", r"t sm", r"start"), T(55, 100, r"−3x + 6", r"t sm", r"start"), L(55, 106, 130, 106, r"s thin"), T(110, 120, r"0", r"t sm a"), cap=r"Chia x² − 5x + 6 cho x − 2"),
 [(r"Cộng, trừ đa thức", r"Đặt các hạng tử cùng bậc thẳng cột.",
   [(r"Cho $P=2x^3-x+5$, $Q=x^3+3x^2-4$. Tính $P-Q$.", r"$P-Q=x^3-3x^2-x+9$.")]),
  (r"Nhân đa thức", r"Nhân từng hạng tử rồi thu gọn.",
   [(r"Tính $(x-2)(x^2+2x+4)$.", r"$=x^3+2x^2+4x-2x^2-4x-8=x^3-8$.")]),
  (r"Chia đa thức", r"Chia hạng tử bậc cao nhất, nhân ngược, trừ; lặp lại.",
   [(r"Chia $2x^2+3x-5$ cho $x-1$.", r"$2x^2+3x-5=(x-1)(2x+5)$; thương $2x+5$, dư 0.")]),
 ]),
]
# ---------- Chương VIII. Biến cố và xác suất ----------
U7[7] = [
U(r"Làm quen với biến cố", [
  r"<b>Biến cố chắc chắn</b>: luôn xảy ra. <b>Biến cố không thể</b>: không bao giờ xảy ra. <b>Biến cố ngẫu nhiên</b>: có thể xảy ra hoặc không.",
  r"Ví dụ gieo xúc xắc: “số chấm nhỏ hơn 7” chắc chắn; “số chấm bằng 8” không thể; “số chấm chẵn” ngẫu nhiên.",
 ], S(360, 90, R(20, 30, 100, 40, r"s f2", 8), T(70, 55, r"chắc chắn", r"t sm"), R(130, 30, 100, 40, r"s f1", 8), T(180, 55, r"ngẫu nhiên", r"t sm"), R(240, 30, 100, 40, r"s", 8), T(290, 55, r"không thể", r"t sm"), cap=r"Ba loại biến cố"),
 [(r"Phân loại biến cố", r"Xét tất cả kết quả có thể của phép thử.",
   [(r"Hộp có 5 bi đỏ. Lấy ra 1 bi. Phân loại: A “lấy được bi đỏ”, B “lấy được bi xanh”.", r"A chắc chắn; B không thể.")]),
 ]),
U(r"Xác suất của biến cố", [
  r"Xác suất là số đo khả năng xảy ra của biến cố, nằm từ 0 đến 1. Biến cố chắc chắn có xác suất 1; không thể có xác suất 0.",
  r"Khi các kết quả <b>đồng khả năng</b>, xác suất = $\dfrac{\text{số kết quả thuận lợi}}{\text{tổng số kết quả có thể}}$.",
  r"Ví dụ gieo đồng xu cân đối: $P(\text{sấp})=\dfrac12$; gieo xúc xắc: $P(\text{mặt 6})=\dfrac16$.",
 ], S(360, 90, numline(30, 50, 330, 0, 1, step=0.5, lab=False), T(30, 75, r"0 không thể", r"t sm"), T(180, 75, r"1/2", r"t sm"), T(330, 75, r"1 chắc chắn", r"t sm"), D(130, 50, r"dot a"), T(130, 35, r"1/3", r"t sm a"), cap=r"Thang xác suất từ 0 đến 1"),
 [(r"Tính xác suất (đồng khả năng)", r"Đếm số kết quả thuận lợi và tổng số kết quả.",
   [(r"Chọn ngẫu nhiên một số trong 1; 2; …; 10. Tính xác suất chọn được số chia hết cho 3.", r"Thuận lợi: 3; 6; 9 → 3 kết quả. $P=\dfrac3{10}$.")]),
  (r"So sánh khả năng", r"Biến cố có xác suất lớn hơn thì dễ xảy ra hơn.",
   [(r"Túi có 3 bi đỏ, 5 bi xanh, 2 bi vàng (cùng kích thước). Lấy 1 bi, màu nào có khả năng cao nhất?", r"$P(\text{xanh})=\dfrac5{10}$ lớn nhất; đỏ $\dfrac3{10}$, vàng $\dfrac2{10}$.")]),
 ]),
]
# ---------- Chương IX. Quan hệ giữa các yếu tố trong tam giác ----------
U7[8] = [
U(r"Góc và cạnh đối diện. Bất đẳng thức tam giác", [
  r"Trong một tam giác, góc đối diện với cạnh lớn hơn là góc lớn hơn; cạnh đối diện với góc lớn hơn là cạnh lớn hơn.",
  r"Tam giác vuông: cạnh huyền lớn nhất. Tam giác tù: cạnh đối diện góc tù lớn nhất.",
  r"<b>Bất đẳng thức tam giác</b>: mỗi cạnh nhỏ hơn tổng hai cạnh kia và lớn hơn hiệu của chúng: $|b-c|<a<b+c$.",
 ], S(360, 120, tri((70, 20), (20, 105), (190, 105)), T(45, 58, r"c", r"t it"), T(140, 58, r"b", r"t it"), T(105, 120, r"a", r"t it"), T(280, 55, r"|b − c| < a < b + c", r"t b a"), cap=r"Bất đẳng thức tam giác"),
 [(r"So sánh góc, cạnh", r"Cạnh lớn hơn đối diện góc lớn hơn.",
   [(r"Tam giác $ABC$ có $AB=5$, $BC=7$, $AC=6$. Sắp xếp các góc theo thứ tự tăng dần.", r"$AB<AC<BC$ ⇒ $\hat C<\hat B<\hat A$.")]),
  (r"Kiểm tra ba đoạn lập được tam giác", r"Chỉ cần cạnh lớn nhất nhỏ hơn tổng hai cạnh còn lại.",
   [(r"Bộ ba nào là độ dài ba cạnh tam giác: (2; 3; 6), (4; 5; 8)?", r"$6>2+3$ ⇒ không. $8<4+5$ ⇒ có.")]),
  (r"Tìm độ dài cạnh nguyên", r"Áp dụng $|b-c|<a<b+c$.",
   [(r"Tam giác có hai cạnh 2 cm và 7 cm, cạnh thứ ba là số nguyên lẻ. Tìm cạnh thứ ba.", r"$5<a<9$, $a$ lẻ ⇒ $a=7$ cm.")]),
 ]),
U(r"Đường vuông góc và đường xiên", [
  r"Từ điểm $A$ ngoài đường thẳng $d$, kẻ $AH\perp d$ ($H\in d$): $AH$ là <b>đường vuông góc</b>, $H$ là chân; $AB$ ($B\in d$, $B\ne H$) là <b>đường xiên</b>.",
  r"Đường vuông góc ngắn hơn mọi đường xiên: $AH<AB$. $AH$ gọi là khoảng cách từ $A$ đến $d$.",
 ], S(360, 120, L(20, 100, 340, 100), D(120, 25), T(120, 15, r"A", r"t it"), L(120, 25, 120, 100, r"s a"), sq(120, 100, (1, 0), (0, -1), 8), T(120, 115, r"H", r"t it"), L(120, 25, 260, 100, r"s"), T(260, 115, r"B", r"t it"), T(345, 95, r"d", r"t it"), T(270, 45, r"AH < AB", r"t b a"), cap=r"Đường vuông góc ngắn nhất"),
 [(r"So sánh đường vuông góc, đường xiên", r"Đường vuông góc là ngắn nhất.",
   [(r"Cho tam giác $ABC$ vuông tại $A$, $M$ thuộc cạnh $AC$. Chứng minh $BM<BC$.", r"$BA\perp AC$; $BM$, $BC$ là hai đường xiên. Tam giác $ABM$ vuông tại $A$ nên $\widehat{AMB}$ nhọn, suy ra $\widehat{BMC}$ (kề bù) là góc tù. Trong $\triangle BMC$, cạnh đối diện góc tù lớn nhất: $BC>BM$.")]),
 ]),
U(r"Các đường đồng quy của tam giác", [
  r"Ba <b>đường trung tuyến</b> đồng quy tại <b>trọng tâm</b> $G$: $AG=\dfrac23AM$ ($M$ là trung điểm $BC$).",
  r"Ba <b>đường phân giác</b> đồng quy tại điểm cách đều ba cạnh (tâm đường tròn nội tiếp).",
  r"Ba <b>đường trung trực</b> đồng quy tại điểm cách đều ba đỉnh (tâm đường tròn ngoại tiếp).",
  r"Ba <b>đường cao</b> đồng quy tại <b>trực tâm</b> $H$.",
 ], S(360, 130, tri((90, 15), (20, 115), (170, 115)), L(90, 15, 95, 115, r"s d"), L(20, 115, 130, 65, r"s d"), L(170, 115, 55, 65, r"s d"), D(93.3, 81.7, r"dot a"), T(108, 90, r"G", r"t it a"), T(270, 50, r"AG = 2/3 AM", r"t b a"), T(270, 80, r"G: trọng tâm", r"t sm"), cap=r"Ba đường trung tuyến đồng quy tại trọng tâm G"),
 [(r"Tính chất trọng tâm", r"$AG=\dfrac23AM$, $GM=\dfrac13AM$.",
   [(r"Trung tuyến $AM=9$ cm, $G$ là trọng tâm. Tính $AG$, $GM$.", r"$AG=6$ cm, $GM=3$ cm.")]),
  (r"Nhận biết các điểm đồng quy", r"Cách đều ba cạnh → giao phân giác; cách đều ba đỉnh → giao trung trực.",
   [(r"Cần đặt trạm nước cách đều ba nhà $A$, $B$, $C$. Chọn vị trí nào?", r"Giao điểm ba đường trung trực của tam giác $ABC$.")]),
 ]),
]
# ---------- Chương X. Hình khối ----------
U7[9] = [
U(r"Hình hộp chữ nhật và hình lập phương", [
  r"Hình hộp chữ nhật có 6 mặt là hình chữ nhật, 8 đỉnh, 12 cạnh, 4 đường chéo. Hình lập phương có 6 mặt là hình vuông.",
  r"Diện tích xung quanh: $S_{xq}=2(a+b)\cdot c$. Thể tích: $V=abc$.",
  r"Hình lập phương cạnh $a$: $S_{xq}=4a^2$, $S_{tp}=6a^2$, $V=a^3$.",
 ], S(360, 130, box3(40, 115, 110, 60, 55, labels={0: (r"A", -6, 12), 1: (r"B", 6, 12), 4: (r"A'", -10, -4)}), T(95, 128, r"a", r"t it a"), T(170, 100, r"b", r"t it a"), T(30, 85, r"c", r"t it a"), T(290, 55, r"V = a·b·c", r"t b a"), T(290, 85, r"Sxq = 2(a+b)·c", r"t sm"), cap=r"Hình hộp chữ nhật"),
 [(r"Tính diện tích, thể tích", r"Xác định đúng ba kích thước, đổi cùng đơn vị.",
   [(r"Bể cá hình hộp dài 60 cm, rộng 40 cm, cao 50 cm. Tính thể tích và lượng nước khi bể đầy $\dfrac45$.", r"$V=60\cdot40\cdot50=120\,000$ cm³ $=120$ lít. Nước: $96$ lít.")]),
  (r"Bài toán thực tế (sơn, ốp)", r"Diện tích cần sơn = diện tích xung quanh (+ đáy nếu có) − cửa.",
   [(r"Sơn các mặt ngoài của hình lập phương cạnh 3 dm (không sơn đáy). Tính diện tích cần sơn.", r"$5\cdot3^2=45$ dm².")]),
 ]),
U(r"Hình lăng trụ đứng tam giác, tứ giác", [
  r"Lăng trụ đứng có hai đáy song song và bằng nhau (tam giác, tứ giác…), các mặt bên là hình chữ nhật, cạnh bên vuông góc với đáy.",
  r"$S_{xq}=C_{\text{đáy}}\cdot h$ (chu vi đáy nhân chiều cao). $V=S_{\text{đáy}}\cdot h$.",
 ], S(360, 130, *[s for s in [solid([(0, 0, 0), (80, 0, 0), (30, 50, 0), (0, 0, 70), (80, 0, 70), (30, 50, 70)], [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)], hidden={(0, 2), (1, 2), (2, 5)}, ox=50, oy=115, k=1)[0]]], T(270, 55, r"V = S đáy · h", r"t b a"), T(270, 85, r"Sxq = C đáy · h", r"t sm"), cap=r"Hình lăng trụ đứng tam giác"),
 [(r"Tính diện tích xung quanh, thể tích", r"Tính chu vi, diện tích đáy trước.",
   [(r"Lăng trụ đứng đáy là tam giác vuông có hai cạnh góc vuông 3 cm, 4 cm; chiều cao 10 cm. Tính $S_{xq}$, $V$.", r"Cạnh huyền 5 cm, chu vi đáy 12 cm ⇒ $S_{xq}=120$ cm². $S_{đáy}=6$ cm² ⇒ $V=60$ cm³.")]),
  (r"Lăng trụ đáy hình thang (thực tế)", r"Đáy hình thang: $S=\dfrac{(a+b)h}2$.",
   [(r"Một con mương dài 50 m, mặt cắt hình thang đáy trên 2 m, đáy dưới 1 m, sâu 1 m. Tính thể tích đất cần đào.", r"$S_{đáy}=\dfrac{(2+1)\cdot1}2=1{,}5$ m² ⇒ $V=1{,}5\cdot50=75$ m³.")]),
 ]),
]
