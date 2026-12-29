from kt_svg import *
import math

G6 = []
# I. Tập hợp các số tự nhiên
G6.append(("Chương I. Tập hợp các số tự nhiên", [
  r"<b>Tập hợp</b>: viết bằng cách liệt kê $A=\{0;1;2;3\}$ hoặc nêu tính chất đặc trưng $A=\{x\in\mathbb N\mid x<4\}$. Kí hiệu $a\in A$, $b\notin A$.",
  r"$\mathbb N=\{0;1;2;3;\dots\}$, $\mathbb N^*=\{1;2;3;\dots\}$. Trên tia số, số nhỏ hơn nằm bên trái.",
  r"<b>Ghi số</b>: hệ thập phân (mỗi hàng gấp 10 lần hàng liền sau), số La Mã: I = 1, V = 5, X = 10.",
  r"Phép cộng, phép nhân có tính chất giao hoán, kết hợp; phân phối: $a(b+c)=ab+ac$.",
  r"<b>Luỹ thừa</b>: $a^n=\underbrace{a\cdot a\cdots a}_{n}$; $a^m\cdot a^n=a^{m+n}$; $a^m:a^n=a^{m-n}\ (a\ne0,\ m\ge n)$; $a^0=1$.",
  r"<b>Thứ tự thực hiện</b>: ngoặc $( )\to[\ ]\to\{\ \}$; luỹ thừa → nhân, chia → cộng, trừ.",
 ], S(360, 120, C(90, 60, 52, "s f1"), T(90, 22, "A", "t it a"), D(70, 55), T(70, 75, "0"), D(95, 45), T(95, 65, "1"), D(112, 72), T(112, 92, "2"), D(80, 92), T(80, 110, "3", "t sm"),
    numline(190, 70, 340, 0, 5, marks=[(3, "a=3")]), T(265, 30, "Tia số", "t b"), cap="Biểu đồ Ven và tia số")))
# II. Chia hết
G6.append(("Chương II. Tính chia hết trong tập hợp các số tự nhiên", [
  r"$a\ \vdots\ b$ khi có $q$ sao cho $a=bq$. Nếu $a\ \vdots\ m$ và $b\ \vdots\ m$ thì $(a\pm b)\ \vdots\ m$.",
  r"<b>Dấu hiệu chia hết</b>: cho 2 (chữ số tận cùng chẵn), cho 5 (tận cùng 0 hoặc 5), cho 3 và 9 (tổng các chữ số chia hết cho 3, cho 9).",
  r"<b>Số nguyên tố</b>: lớn hơn 1, chỉ có hai ước là 1 và chính nó (2, 3, 5, 7, 11, …). Hợp số có nhiều hơn hai ước.",
  r"<b>Phân tích ra thừa số nguyên tố</b>: ví dụ $60=2^2\cdot3\cdot5$ (sơ đồ cây hoặc chia cột dọc).",
  r"<b>ƯCLN</b>: lấy các thừa số <i>chung</i> với số mũ <i>nhỏ nhất</i>. <b>BCNN</b>: lấy <i>chung và riêng</i> với số mũ <i>lớn nhất</i>.",
  r"$\text{ƯCLN}(a,b)\cdot\text{BCNN}(a,b)=a\cdot b$. Phân số tối giản khi ƯCLN của tử và mẫu bằng 1.",
 ], S(360, 150, T(80, 22, "60", "t b"), L(80, 28, 45, 58), L(80, 28, 115, 58), T(40, 72, "2", "t a"), T(120, 72, "30", "t b"), L(120, 78, 90, 108), L(120, 78, 150, 108),
    T(88, 122, "2", "t a"), T(155, 122, "15", "t b"), L(155, 128, 135, 140), L(155, 128, 175, 140), T(130, 148, "3", "t sm a"), T(182, 148, "5", "t sm a"),
    T(285, 60, "60 = 2²·3·5", "t b"), T(285, 90, "Sơ đồ cây", "t sm"), cap="Phân tích 60 ra thừa số nguyên tố")))
# III. Số nguyên
G6.append(("Chương III. Số nguyên", [
  r"$\mathbb Z=\{\dots;-2;-1;0;1;2;\dots\}$. Hai số đối nhau: $a$ và $-a$, có tổng bằng 0.",
  r"Trên trục số, số nằm bên trái nhỏ hơn. Mọi số nguyên âm nhỏ hơn 0 và nhỏ hơn mọi số nguyên dương.",
  r"<b>Cộng</b>: cùng dấu → cộng phần số tự nhiên, giữ dấu; khác dấu → lấy hiệu, dấu của số có phần số tự nhiên lớn hơn. $a-b=a+(-b)$.",
  r"<b>Quy tắc dấu ngoặc</b>: trước ngoặc là dấu “−” thì đổi dấu mọi số hạng trong ngoặc.",
  r"<b>Nhân</b>: cùng dấu → kết quả dương, khác dấu → âm. $(-a)(-b)=ab$.",
  r"Bội và ước của số nguyên: nếu $a=bq$ thì $a$ là bội của $b$, $b$ là ước của $a$ (ví dụ ước của 6: $\pm1;\pm2;\pm3;\pm6$).",
 ], S(360, 90, numline(30, 50, 330, -4, 4, marks=[(-3, "−3"), (3, "3")]), arc(180, 50, 0.1, 0, 1, "s"), T(180, 20, "Hai số đối: cách đều 0", "t sm"), cap="Trục số nguyên")))
# IV. Hình phẳng
def hexpts(cx, cy, r): return [(cx + r * math.cos(math.radians(60 * i)), cy - r * math.sin(math.radians(60 * i))) for i in range(6)]
G6.append(("Chương IV. Một số hình phẳng trong thực tiễn", [
  r"<b>Tam giác đều</b>: ba cạnh bằng nhau, ba góc bằng nhau ($60^\circ$). <b>Lục giác đều</b>: 6 cạnh, 6 góc bằng nhau, tạo bởi 6 tam giác đều.",
  r"<b>Hình chữ nhật</b>: $P=2(a+b)$, $S=ab$. <b>Hình vuông</b>: $P=4a$, $S=a^2$.",
  r"<b>Hình thoi</b>: 4 cạnh bằng nhau, hai đường chéo vuông góc; $S=\dfrac{d_1d_2}{2}$.",
  r"<b>Hình bình hành</b>: các cạnh đối song song và bằng nhau; $S=a\cdot h$.",
  r"<b>Hình thang cân</b>: hai cạnh bên bằng nhau, hai đường chéo bằng nhau; $S=\dfrac{(a+b)h}{2}$.",
 ], S(360, 130, P(hexpts(60, 65, 45), "s f1"), *[L(60, 65, x, y, "s thin") for x, y in hexpts(60, 65, 45)],
    P([(130, 110), (210, 110), (230, 40), (150, 40)], "s f2"), L(150, 40, 150, 110, "s d"), T(140, 80, "h", "t it a"), T(170, 125, "a", "t it"),
    P([(300, 20), (340, 65), (300, 110), (260, 65)], "s f1"), L(300, 20, 300, 110, "s d a"), L(260, 65, 340, 65, "s d a"), T(310, 50, "d₁", "t sm"), T(325, 80, "d₂", "t sm"),
    cap="Lục giác đều, hình bình hành, hình thoi")))
# V. Đối xứng
G6.append(("Chương V. Tính đối xứng của hình phẳng trong tự nhiên", [
  r"<b>Hình có trục đối xứng</b>: gấp theo một đường thẳng thì hai nửa trùng khít. Ví dụ: tam giác đều có 3 trục, hình vuông có 4 trục, hình tròn có vô số trục.",
  r"<b>Hình có tâm đối xứng</b>: quay $180^\circ$ quanh một điểm thì trùng với chính nó. Ví dụ: hình bình hành (tâm là giao điểm hai đường chéo), hình chữ nhật, hình tròn.",
  r"Một hình có thể vừa có trục vừa có tâm đối xứng (hình vuông, hình chữ nhật, hình thoi).",
  r"Đối xứng có nhiều trong tự nhiên: lá cây, cánh bướm, bông tuyết, hoa văn.",
 ], S(360, 130, P([(40, 110), (110, 110), (75, 25)], "s f1"), L(75, 15, 75, 120, "s d a"), T(90, 125, "trục", "t sm a"),
    R(160, 35, 80, 70, "s f2"), L(160, 35, 240, 105, "s thin"), L(240, 35, 160, 105, "s thin"), D(200, 70, "dot a"), T(200, 125, "tâm O", "t sm a"),
    P([(300, 30), (330, 70), (300, 110), (270, 70)], "s f1"), L(300, 20, 300, 120, "s d a"), L(260, 70, 340, 70, "s d a"), cap="Trục đối xứng và tâm đối xứng")))
# VI. Phân số
G6.append(("Chương VI. Phân số", [
  r"$\dfrac ab$ với $a,b\in\mathbb Z,\ b\ne0$. Hai phân số bằng nhau: $\dfrac ab=\dfrac cd\iff ad=bc$.",
  r"<b>Tính chất cơ bản</b>: $\dfrac ab=\dfrac{a\cdot m}{b\cdot m}=\dfrac{a:n}{b:n}$ ($n$ là ước chung). Rút gọn đến phân số tối giản.",
  r"So sánh: quy đồng mẫu dương rồi so sánh tử. Hỗn số $2\tfrac13=\tfrac73$.",
  r"Cộng/trừ: quy đồng mẫu; $\dfrac ab\cdot\dfrac cd=\dfrac{ac}{bd}$; $\dfrac ab:\dfrac cd=\dfrac ab\cdot\dfrac dc$.",
  r"<b>Hai bài toán</b>: giá trị phân số $\dfrac mn$ của $b$ là $b\cdot\dfrac mn$; tìm số biết $\dfrac mn$ của nó bằng $a$: $a:\dfrac mn$.",
 ], S(360, 120, *[R(30 + 50 * i, 30, 50, 50, "s " + ("f1" if i < 3 else "")) for i in range(4)], T(130, 105, "3/4 hình chữ nhật", "t sm"),
    C(290, 60, 45, "s"), P([(290, 60), (335, 60), (290, 15)], "s f2"), arc(290, 60, 45, 0, 90, "s f2"), T(290, 120, "1/4 hình tròn", "t sm"), cap="Biểu diễn phân số")))
# VII. Số thập phân
G6.append(("Chương VII. Số thập phân", [
  r"Phân số thập phân có mẫu là luỹ thừa của 10: $\dfrac{37}{100}=0{,}37$. Số thập phân âm: $-2{,}5$.",
  r"So sánh: so phần nguyên, rồi lần lượt từng hàng phần thập phân. Với số âm: số nào có “phần số” lớn hơn thì nhỏ hơn.",
  r"Cộng, trừ, nhân, chia số thập phân như số nguyên rồi đặt dấu phẩy đúng chỗ.",
  r"<b>Làm tròn</b>: chữ số bỏ đi ≥ 5 thì cộng 1 vào hàng làm tròn. Ước lượng để kiểm tra nhanh kết quả.",
  r"<b>Tỉ số phần trăm</b> của $a$ và $b$: $\dfrac{a}{b}\cdot100\%$. Tìm $m\%$ của $b$: $b\cdot\dfrac{m}{100}$.",
 ], S(360, 100, numline(30, 55, 330, 0, 1, step=0.1, lab=False), T(30, 78, "0"), T(330, 78, "1"), D(30 + 0.37 * 300, 55, "dot a"), T(30 + 0.37 * 300, 40, "0,37", "t sm a"), D(30 + 0.8 * 300, 55, "dot a"), T(270, 40, "0,8", "t sm a"), cap="Số thập phân trên tia số")))
# VIII. Hình học cơ bản
G6.append(("Chương VIII. Những hình hình học cơ bản", [
  r"Điểm, đường thẳng; ba điểm thẳng hàng; hai đường thẳng cắt nhau, song song.",
  r"<b>Đoạn thẳng</b> $AB$ có độ dài $AB$. <b>Trung điểm</b> $M$: $M$ nằm giữa $A,B$ và $MA=MB=\dfrac{AB}2$.",
  r"<b>Tia</b> $Ox$: gốc $O$. Hai tia đối nhau tạo thành một đường thẳng.",
  r"<b>Góc</b> $\widehat{xOy}$ gồm hai tia chung gốc. Góc nhọn ($<90^\circ$), vuông ($=90^\circ$), tù ($90^\circ$–$180^\circ$), bẹt ($180^\circ$).",
 ], S(360, 120, L(20, 40, 170, 40), D(40, 40), T(40, 30, "A", "t it"), D(150, 40), T(150, 30, "B", "t it"), D(95, 40, "dot a"), T(95, 30, "M", "t it a"), tick(40, 40, 95, 40), tick(95, 40, 150, 40),
    Ar(220, 100, 340, 100), Ar(220, 100, 320, 30), D(220, 100), T(212, 115, "O", "t it"), T(345, 115, "x", "t it"), T(326, 25, "y", "t it"), arc(220, 100, 30, 0, 35), cap="Trung điểm đoạn thẳng và góc xOy")))
# IX. Dữ liệu & xác suất thực nghiệm
G6.append(("Chương IX. Dữ liệu và xác suất thực nghiệm", [
  r"Thu thập, phân loại dữ liệu; lập <b>bảng thống kê</b>, <b>biểu đồ tranh</b>, <b>biểu đồ cột</b>, <b>biểu đồ cột kép</b>.",
  r"Đọc biểu đồ: xác định giá trị lớn nhất, nhỏ nhất, so sánh và rút ra nhận xét.",
  r"<b>Xác suất thực nghiệm</b> của sự kiện A: $\dfrac{\text{số lần A xảy ra}}{\text{tổng số lần thực hiện}}$.",
  r"Ví dụ: tung đồng xu 50 lần, xuất hiện mặt sấp 23 lần → xác suất thực nghiệm $\dfrac{23}{50}=0{,}46$.",
 ], S(360, 140, Ar(40, 120, 330, 120, "s"), Ar(40, 120, 40, 15, "s"), *[R(60 + 55 * i, 120 - v, 30, v, "s f" + ("1" if i % 2 == 0 else "2")) for i, v in enumerate([60, 85, 40, 95, 70])],
    *[T(75 + 55 * i, 135, "T" + str(i + 2), "t sm") for i in range(5)], cap="Biểu đồ cột")))

G7 = []
G7.append(("Chương I. Số hữu tỉ", [
  r"Số hữu tỉ viết được dưới dạng $\dfrac ab$ ($a,b\in\mathbb Z, b\ne0$); tập hợp $\mathbb Q$. Số đối của $x$ là $-x$.",
  r"Cộng, trừ, nhân, chia số hữu tỉ như phân số; quy tắc <b>chuyển vế</b>: $x+a=b\iff x=b-a$.",
  r"<b>Luỹ thừa</b>: $x^m\cdot x^n=x^{m+n}$, $x^m:x^n=x^{m-n}$, $(x^m)^n=x^{mn}$, $(xy)^n=x^ny^n$.",
  r"Thứ tự thực hiện phép tính và quy tắc dấu ngoặc giống như với số nguyên.",
 ], S(360, 90, numline(30, 50, 330, -2, 2, step=0.5, marks=[(-1.5, "−3/2"), (0.75, "3/4")]), cap="Số hữu tỉ trên trục số")))
G7.append(("Chương II. Số thực", [
  r"Số hữu tỉ viết được thành số thập phân hữu hạn hoặc vô hạn tuần hoàn: $\dfrac13=0{,}(3)$.",
  r"<b>Số vô tỉ</b>: số thập phân vô hạn không tuần hoàn, ví dụ $\sqrt2=1{,}41421\ldots$, $\pi$. $\mathbb R=\mathbb Q\cup\mathbb I$.",
  r"<b>Căn bậc hai số học</b> của $a\ge0$ là số $x\ge0$ sao cho $x^2=a$, kí hiệu $\sqrt a$.",
  r"<b>Giá trị tuyệt đối</b>: $|x|=x$ nếu $x\ge0$, $|x|=-x$ nếu $x<0$; luôn có $|x|\ge0$.",
  r"Làm tròn số theo độ chính xác cho trước.",
 ], S(360, 120, numline(30, 90, 330, 0, 2, step=1, unit=140), R(30, 20, 140, 70, "s thin"), L(30, 90, 170, 20, "s a"), arc(30, 90, 156.5, 0, 26.6, "s d"), D(186.5, 90, "dot a"), T(186, 112, "√2", "t a"),
    T(100, 15, "1", "t sm"), cap="Biểu diễn √2 trên trục số")))
G7.append(("Chương III. Góc và đường thẳng song song", [
  r"<b>Hai góc kề bù</b> có tổng $180^\circ$. <b>Hai góc đối đỉnh</b> thì bằng nhau.",
  r"<b>Tia phân giác</b> $Oz$ của $\widehat{xOy}$: $\widehat{xOz}=\widehat{zOy}=\tfrac12\widehat{xOy}$.",
  r"Đường thẳng $c$ cắt $a,b$: nếu có một cặp góc so le trong bằng nhau (hoặc đồng vị bằng nhau) thì $a\parallel b$.",
  r"<b>Tiên đề Euclid</b>: qua một điểm ngoài đường thẳng chỉ có một đường thẳng song song với nó. Nếu $a\parallel b$ thì các góc so le trong, đồng vị bằng nhau.",
  r"<b>Định lí</b> gồm giả thiết và kết luận; chứng minh là dùng lập luận suy ra kết luận.",
 ], S(360, 140, L(30, 40, 330, 40), L(30, 110, 330, 110), T(340, 45, "a", "t it"), T(340, 115, "b", "t it"), L(130, 135, 230, 15, "s a"), T(238, 15, "c", "t it a"),
    arc(147.1, 110, 18, 0, 50), arc(205.4, 40, 18, 180, 230), T(175, 103, "1", "t sm"), T(185, 58, "2", "t sm"), T(260, 80, "∠1 = ∠2 (so le trong)", "t sm"), cap="Hai đường thẳng song song")))
G7.append(("Chương IV. Tam giác bằng nhau", [
  r"Tổng ba góc trong một tam giác bằng $180^\circ$. Góc ngoài bằng tổng hai góc trong không kề với nó.",
  r"<b>Các trường hợp bằng nhau</b>: cạnh–cạnh–cạnh (c.c.c), cạnh–góc–cạnh (c.g.c), góc–cạnh–góc (g.c.g).",
  r"<b>Tam giác vuông</b> bằng nhau: hai cạnh góc vuông; cạnh góc vuông–góc nhọn kề; cạnh huyền–góc nhọn; cạnh huyền–cạnh góc vuông.",
  r"<b>Tam giác cân</b>: hai cạnh bên bằng nhau, hai góc ở đáy bằng nhau. Tam giác đều có ba góc $60^\circ$.",
  r"<b>Đường trung trực</b> của đoạn thẳng: vuông góc tại trung điểm; điểm trên trung trực cách đều hai đầu mút.",
 ], S(360, 130, P([(30, 110), (140, 110), (70, 25)], "s f1"), P([(200, 110), (310, 110), (240, 25)], "s f2"), tick(30, 110, 140, 110), tick(200, 110, 310, 110), tick(30, 110, 70, 25, 2), tick(200, 110, 240, 25, 2), tick(140, 110, 70, 25, 3), tick(310, 110, 240, 25, 3),
    T(25, 125, "A", "t it"), T(145, 125, "B", "t it"), T(70, 18, "C", "t it"), T(195, 125, "A'", "t it"), T(318, 125, "B'", "t it"), T(240, 18, "C'", "t it"), cap="Hai tam giác bằng nhau (c.c.c)")))
G7.append(("Chương V. Thu thập và biểu diễn dữ liệu", [
  r"Phân loại dữ liệu: định tính / định lượng; kiểm tra tính hợp lí của dữ liệu.",
  r"<b>Biểu đồ hình quạt tròn</b>: biểu diễn tỉ lệ các phần so với toàn thể (cả hình tròn ứng với 100%, mỗi 1% ứng với $3{,}6^\circ$).",
  r"<b>Biểu đồ đoạn thẳng</b>: biểu diễn sự thay đổi của đại lượng theo thời gian.",
  r"Đọc, phân tích biểu đồ để phát hiện xu hướng, giá trị cao nhất, thấp nhất.",
 ], S(360, 140, C(80, 70, 55, "s"), P([(80, 70), (135, 70)], "s", False), arc(80, 70, 55, 0, 144, "s f1"), P([(80, 70), (135, 70), (80 + 55 * math.cos(math.radians(144)), 70 - 55 * math.sin(math.radians(144)))], "s f1"),
    T(95, 50, "40%", "t sm"), T(80, 105, "60%", "t sm"), Ar(180, 120, 340, 120, "s"), Ar(180, 120, 180, 20, "s"), P([(200, 100), (235, 70), (270, 80), (305, 40), (330, 55)], "s a w", False), *[D(x, y, "dot a") for x, y in [(200, 100), (235, 70), (270, 80), (305, 40), (330, 55)]],
    cap="Biểu đồ quạt tròn và biểu đồ đoạn thẳng")))
G7.append(("Chương VI. Tỉ lệ thức và đại lượng tỉ lệ", [
  r"<b>Tỉ lệ thức</b> $\dfrac ab=\dfrac cd\iff ad=bc$.",
  r"<b>Dãy tỉ số bằng nhau</b>: $\dfrac ab=\dfrac cd=\dfrac{a+c}{b+d}=\dfrac{a-c}{b-d}$.",
  r"<b>Tỉ lệ thuận</b>: $y=kx$ ($k\ne0$) ⇒ $\dfrac{y_1}{x_1}=\dfrac{y_2}{x_2}=k$.",
  r"<b>Tỉ lệ nghịch</b>: $y=\dfrac ax$ ($a\ne0$) ⇒ $x_1y_1=x_2y_2=a$.",
 ], (lambda A: S(360, 150, A.axes(), A.plot(lambda x: 1.2 * x, 0, 3.5), T(300, 30, "y = kx", "t a"), (lambda B: B.plot(lambda x: 2 / x, 0.35, 4.5, "s w g") + T(330, 112, "y = a/x", "t g"))(A), cap="Tỉ lệ thuận và tỉ lệ nghịch"))(Ax(60, 130, 55, 25, -0.3, 4.8, -0.3, 4.6))))
G7.append(("Chương VII. Biểu thức đại số và đa thức một biến", [
  r"Biểu thức đại số chứa số, biến và phép toán; tính giá trị bằng cách thay biến bởi số.",
  r"<b>Đa thức một biến</b> thu gọn, sắp xếp theo luỹ thừa giảm dần; bậc là số mũ cao nhất; hệ số cao nhất, hệ số tự do.",
  r"<b>Nghiệm</b> của $P(x)$: giá trị $a$ với $P(a)=0$.",
  r"Cộng, trừ đa thức: cộng các hạng tử cùng bậc. Nhân đa thức: $A(B+C)=AB+AC$.",
  r"<b>Chia đa thức</b> (đặt tính như chia số): $A=B\cdot Q+R$, bậc $R$ nhỏ hơn bậc $B$.",
 ], S(360, 110, T(20, 35, "P(x) = 3x³ − 2x² + x − 5", "t b", "start"), L(60, 45, 60, 60, "s thin"), T(60, 75, "hệ số cao nhất: 3", "t sm a"), L(236, 45, 236, 60, "s thin"), T(236, 75, "hệ số tự do: −5", "t sm a"), T(180, 100, "Bậc của P(x) là 3", "t sm"), cap="Đa thức một biến")))
G7.append(("Chương VIII. Làm quen với biến cố và xác suất của biến cố", [
  r"<b>Biến cố chắc chắn</b> (luôn xảy ra, xác suất 1), <b>không thể</b> (không bao giờ xảy ra, xác suất 0), <b>ngẫu nhiên</b> (có thể xảy ra hoặc không).",
  r"Xác suất của biến cố là số đo khả năng xảy ra, nằm trong $[0;1]$.",
  r"Khi các kết quả <i>đồng khả năng</i> và có $n$ kết quả, mỗi kết quả có xác suất $\dfrac1n$ (tung xúc xắc: $\tfrac16$).",
 ], S(360, 110, R(30, 30, 60, 60, "s f1", 10), *[D(x, y, "dot") for x, y in [(45, 45), (75, 45), (45, 75), (75, 75), (60, 60)]], T(60, 105, "xúc xắc", "t sm"),
    L(130, 60, 330, 60, "s w"), *[L(130 + 200 * v, 52, 130 + 200 * v, 68, "s") for v in (0, 0.5, 1)], T(130, 85, "0", "t"), T(230, 85, "0,5", "t"), T(330, 85, "1", "t"), T(130, 40, "không thể", "t sm"), T(330, 40, "chắc chắn", "t sm"), cap="Thang xác suất")))
G7.append(("Chương IX. Quan hệ giữa các yếu tố trong một tam giác", [
  r"Trong tam giác, góc đối diện cạnh lớn hơn thì lớn hơn và ngược lại.",
  r"Đường vuông góc ngắn hơn mọi đường xiên; đường xiên có hình chiếu lớn hơn thì lớn hơn.",
  r"<b>Bất đẳng thức tam giác</b>: $|b-c|<a<b+c$.",
  r"Các đường đồng quy: 3 trung tuyến (trọng tâm $G$, $AG=\tfrac23AM$), 3 phân giác (cách đều 3 cạnh), 3 trung trực (cách đều 3 đỉnh), 3 đường cao (trực tâm).",
 ], (lambda A, B, Cc: S(360, 150, P([A, B, Cc], "s f1"), L(*A, (B[0] + Cc[0]) / 2, (B[1] + Cc[1]) / 2, "s a"), L(*B, (A[0] + Cc[0]) / 2, (A[1] + Cc[1]) / 2, "s a"), L(*Cc, (A[0] + B[0]) / 2, (A[1] + B[1]) / 2, "s a"),
    D((A[0] + B[0] + Cc[0]) / 3, (A[1] + B[1] + Cc[1]) / 3, "dot a"), T((A[0] + B[0] + Cc[0]) / 3 + 12, (A[1] + B[1] + Cc[1]) / 3 - 4, "G", "t it a"), T(A[0], A[1] - 8, "A", "t it"), T(B[0] - 10, B[1] + 14, "B", "t it"), T(Cc[0] + 10, Cc[1] + 14, "C", "t it"),
    T(300, 70, "AG = 2/3 AM", "t sm"), cap="Ba đường trung tuyến đồng quy tại trọng tâm G"))((140, 20), (40, 135), (260, 135))))
G7.append(("Chương X. Một số hình khối trong thực tiễn", [
  r"<b>Hình hộp chữ nhật</b> $a\times b\times c$: $S_{xq}=2(a+b)c$, $V=abc$. <b>Hình lập phương</b> cạnh $a$: $S_{xq}=4a^2$, $V=a^3$.",
  r"<b>Lăng trụ đứng</b> tam giác/tứ giác: các mặt bên là hình chữ nhật; $S_{xq}=C_{đáy}\cdot h$, $V=S_{đáy}\cdot h$.",
 ], (lambda V: S(360, 150, solid(V, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)], hidden=[(3, 0), (3, 2), (3, 7)], ox=60, oy=135, k=1, labels={0: ("a", 60, 14), 1: ("b", 25, 0), 5: ("c", 12, 40)})[0], cap="Hình hộp chữ nhật"))(
    [(0, 0, 0), (130, 0, 0), (130, 90, 0), (0, 90, 0), (0, 0, 80), (130, 0, 80), (130, 90, 80), (0, 90, 80)])))
