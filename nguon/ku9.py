from ku_common import *

U9 = {}
axh = Ax(170, 100, 26, 16, -5.5, 6, -1.5, 5.5)
# ---------- Chương I. Hệ hai phương trình bậc nhất hai ẩn ----------
U9[0] = [
U(r"Phương trình và hệ hai phương trình bậc nhất hai ẩn", [
  r"Phương trình bậc nhất hai ẩn: $ax+by=c$ ($a$, $b$ không đồng thời bằng 0). Có vô số nghiệm; tập nghiệm biểu diễn bởi một đường thẳng.",
  r"Hệ hai phương trình bậc nhất hai ẩn $\begin{cases}ax+by=c\\a'x+b'y=c'\end{cases}$. Nghiệm của hệ là nghiệm chung của hai phương trình.",
  r"Minh hoạ hình học: hai đường thẳng cắt nhau → hệ có nghiệm duy nhất; song song → vô nghiệm; trùng nhau → vô số nghiệm.",
 ], S(360, 130, axh.axes(), axh.plot(lambda x: 4 - x, -1.5, 5.5), axh.plot(lambda x: x - 2, -0.5, 6, r"s g w"), axh.pt(3, 1, r"(3; 1)", dy=-10, c=r"dot a"), T(70, 30, r"x + y = 4", r"t sm a"), T(320, 30, r"x − y = 2", r"t sm g"), cap=r"Nghiệm của hệ là giao điểm hai đường thẳng"),
 [(r"Kiểm tra nghiệm", r"Thay cặp số vào từng phương trình.",
   [(r"Cặp số $(3;1)$ có là nghiệm của hệ $\begin{cases}x+y=4\\x-y=2\end{cases}$ không?", r"$3+1=4$ ✓; $3-1=2$ ✓ ⇒ là nghiệm.")]),
  (r"Viết nghiệm tổng quát", r"Rút $y$ theo $x$ (hoặc ngược lại).",
   [(r"Viết nghiệm tổng quát của $2x-y=3$.", r"$y=2x-3$; nghiệm $(x;\,2x-3)$ với $x\in\mathbb R$.")]),
 ]),
U(r"Giải hệ phương trình (phương pháp thế, cộng đại số)", [
  r"<b>Phương pháp thế</b>: từ một phương trình rút một ẩn theo ẩn kia, thế vào phương trình còn lại được phương trình một ẩn.",
  r"<b>Phương pháp cộng đại số</b>: nhân hai phương trình với số thích hợp để hệ số của một ẩn bằng nhau hoặc đối nhau, rồi cộng (trừ) vế theo vế.",
  r"Có thể dùng máy tính cầm tay để kiểm tra nghiệm.",
 ], S(360, 100, T(180, 25, r"2x + 3y = 7", r"t b"), T(180, 48, r"2x −  y = 3", r"t b"), L(110, 56, 250, 56, r"s"), T(180, 78, r"trừ vế:  4y = 4  ⇒  y = 1, x = 2", r"t b a"), cap=r"Phương pháp cộng đại số"),
 [(r"Phương pháp thế", r"Rút ẩn có hệ số 1 hoặc −1.",
   [(r"Giải hệ $\begin{cases}x-2y=1\\3x+y=10\end{cases}$.", r"$x=1+2y$. Thế: $3(1+2y)+y=10\Rightarrow y=1$, $x=3$. Nghiệm $(3;1)$.")]),
  (r"Phương pháp cộng", r"Làm cho hệ số một ẩn đối nhau.",
   [(r"Giải hệ $\begin{cases}3x+2y=12\\5x-4y=-2\end{cases}$.", r"Nhân PT đầu với 2: $6x+4y=24$; cộng: $11x=22\Rightarrow x=2$, $y=3$.")]),
 ]),
U(r"Giải bài toán bằng cách lập hệ phương trình", [
  r"Các bước: chọn hai ẩn và đặt điều kiện → biểu diễn các đại lượng → lập hai phương trình → giải hệ → kiểm tra điều kiện, trả lời.",
  r"Các dạng thường gặp: tìm số, chuyển động, năng suất – làm chung làm riêng, phần trăm, hình học.",
 ], S(360, 90, R(20, 25, 150, 45, r"s f1", 8), T(95, 45, r"x: số gà", r"t sm"), T(95, 62, r"y: số chó", r"t sm"), T(260, 40, r"x + y = 36", r"t b a"), T(260, 65, r"2x + 4y = 100", r"t b a"), cap=r"Bài toán gà – chó"),
 [(r"Bài toán cổ, tìm số", r"Gọi hai ẩn là hai số cần tìm.",
   [(r"Vừa gà vừa chó, bó lại cho tròn, ba mươi sáu con, một trăm chân chẵn. Hỏi có bao nhiêu gà, bao nhiêu chó?", r"$\begin{cases}x+y=36\\2x+4y=100\end{cases}$ ⇒ $y=14$, $x=22$. Có 22 gà, 14 chó.")]),
  (r"Bài toán làm chung, làm riêng", r"Năng suất = $\dfrac1{\text{thời gian}}$; lập phương trình phần việc.",
   [(r"Hai vòi cùng chảy 4 giờ đầy bể. Nếu vòi I chảy 1 giờ, vòi II chảy 6 giờ thì đầy bể. Mỗi vòi chảy riêng bao lâu đầy?", r"Đặt $u=\dfrac1x$, $v=\dfrac1y$ (phần bể/giờ): $\begin{cases}4u+4v=1\\u+6v=1\end{cases}$ ⇒ $v=\dfrac3{20}$, $u=\dfrac1{10}$. Vòi I: 10 giờ; vòi II: $\dfrac{20}3$ giờ (6 giờ 40 phút).")]),
 ]),
]
# ---------- Chương II. PT và BPT bậc nhất một ẩn ----------
U9[1] = [
U(r"Phương trình quy về phương trình bậc nhất một ẩn", [
  r"<b>Phương trình tích</b>: $A(x)\cdot B(x)=0\iff A(x)=0$ hoặc $B(x)=0$.",
  r"<b>Phương trình chứa ẩn ở mẫu</b>: tìm điều kiện xác định → quy đồng, khử mẫu → giải → chỉ nhận nghiệm thoả điều kiện.",
 ], S(360, 90, T(180, 30, r"(2x − 1)(x + 3) = 0", r"t b"), T(180, 60, r"x = 1/2  hoặc  x = −3", r"t b a"), cap=r"Phương trình tích"),
 [(r"Giải phương trình tích", r"Phân tích thành nhân tử, cho từng nhân tử bằng 0.",
   [(r"Giải $x^2-3x=2x-6$.", r"$x(x-3)-2(x-3)=0\iff(x-3)(x-2)=0$ ⇒ $x=3$ hoặc $x=2$.")]),
  (r"Phương trình chứa ẩn ở mẫu", r"Không quên điều kiện xác định.",
   [(r"Giải $\dfrac{x+1}{x-2}-\dfrac{1}{x}=\dfrac{2}{x(x-2)}$.", r"ĐKXĐ: $x\ne0$, $x\ne2$. Khử mẫu: $x(x+1)-(x-2)=2\iff x^2=0\iff x=0$ (loại). Phương trình vô nghiệm.")]),
 ]),
U(r"Bất đẳng thức và tính chất", [
  r"$a<b$, $a>b$, $a\le b$, $a\ge b$ là bất đẳng thức.",
  r"Cộng cùng một số vào hai vế, chiều không đổi: $a<b\Rightarrow a+c<b+c$.",
  r"Nhân với số <b>dương</b>: giữ chiều; nhân với số <b>âm</b>: <b>đổi chiều</b>: $a<b,\ c<0\Rightarrow ac>bc$.",
  r"Tính chất bắc cầu: $a<b$, $b<c\Rightarrow a<c$.",
 ], S(360, 90, T(180, 30, r"a < b  và  c < 0", r"t b"), T(180, 60, r"⇒  a·c > b·c  (đổi chiều)", r"t b a"), cap=r"Nhân với số âm thì đổi chiều"),
 [(r"So sánh, chứng minh bất đẳng thức", r"Dùng tính chất cộng, nhân; xét hiệu $A-B$.",
   [(r"Cho $a>b$. So sánh $-3a+1$ và $-3b+1$.", r"$a>b\Rightarrow-3a<-3b\Rightarrow-3a+1<-3b+1$.")]),
  (r"Chứng minh bằng xét hiệu", r"Biến đổi hiệu thành bình phương.",
   [(r"Chứng minh $a^2+b^2\ge2ab$.", r"$a^2+b^2-2ab=(a-b)^2\ge0$.")]),
 ]),
U(r"Bất phương trình bậc nhất một ẩn", [
  r"Bất phương trình bậc nhất một ẩn: $ax+b<0$ (hoặc $>,\le,\ge$) với $a\ne0$.",
  r"Giải: chuyển vế (đổi dấu); chia hai vế cho $a$ — nếu $a<0$ phải <b>đổi chiều</b>.",
  r"Biểu diễn tập nghiệm trên trục số: gạch bỏ phần không thuộc tập nghiệm; dùng ngoặc tròn (không lấy đầu mút) hoặc ngoặc vuông (lấy đầu mút).",
 ], S(360, 90, numline(30, 55, 330, -2, 4), R(30, 47, 150, 16, r"s thin f1"), T(105, 38, r"gạch bỏ", r"t sm a"), T(180, 75, r"", r"t"), C(30 + 150, 55, 5, r"s a"), T(260, 30, r"x > 1", r"t b a"), cap=r"Biểu diễn tập nghiệm x > 1"),
 [(r"Giải bất phương trình", r"Chú ý đổi chiều khi chia cho số âm.",
   [(r"Giải $5-2x\ge x-7$.", r"$-3x\ge-12\iff x\le4$.")]),
  (r"Bài toán thực tế", r"Lập bất phương trình từ điều kiện “không quá”, “ít nhất”.",
   [(r"Bạn Hà có 200 000 đồng, mua một hộp bút giá 50 000 đồng và một số quyển vở giá 12 000 đồng/quyển. Mua được nhiều nhất bao nhiêu quyển vở?", r"$50000+12000x\le200000\iff x\le12{,}5$. Mua nhiều nhất 12 quyển.")]),
 ]),
]
# ---------- Chương III. Căn bậc hai, căn bậc ba ----------
U9[2] = [
U(r"Căn bậc hai và căn thức bậc hai", [
  r"Căn bậc hai của số $a\ge0$ là số $x$ mà $x^2=a$. Số $a>0$ có hai căn bậc hai là $\sqrt a$ và $-\sqrt a$.",
  r"$\sqrt{A}$ xác định khi $A\ge0$.",
  r"Hằng đẳng thức $\sqrt{A^2}=|A|$.",
  r"So sánh: với $a,b\ge0$, $a<b\iff\sqrt a<\sqrt b$.",
 ], S(360, 120, Ax(40, 100, 25, 25, -0.5, 9, -0.5, 3.4).axes(ticks=True), Ax(40, 100, 25, 25, -0.5, 9, -0.5, 3.4).plot(lambda x: math.sqrt(x) if x >= 0 else None, 0, 9), T(250, 40, r"y = √x", r"t b a"), cap=r"Đồ thị y = √x"),
 [(r"Điều kiện xác định", r"Biểu thức dưới căn không âm; mẫu khác 0.",
   [(r"Tìm điều kiện xác định của $\sqrt{2x-6}$ và $\dfrac1{\sqrt{x-1}}$.", r"$2x-6\ge0\iff x\ge3$. $x-1>0\iff x>1$.")]),
  (r"Dùng $\sqrt{A^2}=|A|$", r"Xét dấu biểu thức trong giá trị tuyệt đối.",
   [(r"Rút gọn $\sqrt{(2-\sqrt5)^2}$.", r"$=|2-\sqrt5|=\sqrt5-2$ (vì $\sqrt5>2$).")]),
 ]),
U(r"Biến đổi đơn giản biểu thức chứa căn", [
  r"$\sqrt{AB}=\sqrt A\cdot\sqrt B$ ($A,B\ge0$); $\sqrt{\dfrac AB}=\dfrac{\sqrt A}{\sqrt B}$ ($A\ge0$, $B>0$).",
  r"Đưa thừa số ra ngoài: $\sqrt{A^2B}=|A|\sqrt B$. Đưa vào trong: $A\sqrt B=\sqrt{A^2B}$ ($A\ge0$).",
  r"Trục căn thức ở mẫu: $\dfrac{A}{\sqrt B}=\dfrac{A\sqrt B}{B}$; $\dfrac{C}{\sqrt A\pm\sqrt B}=\dfrac{C(\sqrt A\mp\sqrt B)}{A-B}$.",
  r"Rút gọn biểu thức: đưa về căn đồng dạng, cộng trừ hệ số.",
 ], S(360, 90, T(180, 30, r"√12 + √27 − √48", r"t b"), T(180, 55, r"= 2√3 + 3√3 − 4√3", r"t sm"), T(180, 80, r"= √3", r"t b a"), cap=r"Đưa thừa số ra ngoài dấu căn"),
 [(r"Rút gọn biểu thức số", r"Phân tích số dưới căn thành tích có thừa số chính phương.",
   [(r"Rút gọn $\sqrt{50}-3\sqrt8+\sqrt{18}$.", r"$=5\sqrt2-6\sqrt2+3\sqrt2=2\sqrt2$.")]),
  (r"Trục căn thức ở mẫu", r"Nhân với biểu thức liên hợp.",
   [(r"Trục căn: $\dfrac{2}{\sqrt3-1}$.", r"$=\dfrac{2(\sqrt3+1)}{3-1}=\sqrt3+1$.")]),
  (r"Rút gọn biểu thức chứa biến", r"Đặt điều kiện, phân tích, quy đồng.",
   [(r"Rút gọn $P=\dfrac{x-4}{\sqrt x-2}$ với $x\ge0$, $x\ne4$.", r"$x-4=(\sqrt x-2)(\sqrt x+2)$ ⇒ $P=\sqrt x+2$.")]),
 ]),
U(r"Căn bậc ba", [
  r"Căn bậc ba của số $a$ là số $x$ sao cho $x^3=a$, kí hiệu $\sqrt[3]a$. Mọi số thực đều có đúng một căn bậc ba.",
  r"$\sqrt[3]{a^3}=a$; $(\sqrt[3]a)^3=a$; $a<b\iff\sqrt[3]a<\sqrt[3]b$.",
  r"$\sqrt[3]{ab}=\sqrt[3]a\cdot\sqrt[3]b$.",
 ], S(360, 110, R(40, 30, 60, 60, r"s f1"), P([(40, 30), (70, 10), (130, 10), (100, 30)], r"s f2"), P([(100, 30), (130, 10), (130, 70), (100, 90)], r"s f2"), T(70, 105, r"cạnh = ∛V", r"t sm a"), T(260, 50, r"∛(−27) = −3", r"t b a"), T(260, 80, r"∛64 = 4", r"t b"), cap=r"Cạnh hình lập phương là căn bậc ba của thể tích"),
 [(r"Tính căn bậc ba", r"Tìm số có lập phương bằng số đã cho.",
   [(r"Tính $\sqrt[3]{-125}+\sqrt[3]{0{,}008}$.", r"$-5+0{,}2=-4{,}8$.")]),
  (r"Bài toán thể tích", r"Cạnh hình lập phương $a=\sqrt[3]V$.",
   [(r"Một khối lập phương có thể tích 343 cm³. Tính độ dài cạnh.", r"$a=\sqrt[3]{343}=7$ cm.")]),
 ]),
]
# ---------- Chương IV. Hệ thức lượng trong tam giác vuông ----------
U9[3] = [
U(r"Tỉ số lượng giác của góc nhọn", [
  r"Tam giác $ABC$ vuông tại $A$, góc nhọn $\alpha=\hat B$: $\sin\alpha=\dfrac{\text{đối}}{\text{huyền}}=\dfrac{AC}{BC}$; $\cos\alpha=\dfrac{\text{kề}}{\text{huyền}}=\dfrac{AB}{BC}$.",
  r"$\tan\alpha=\dfrac{\text{đối}}{\text{kề}}=\dfrac{AC}{AB}$; $\cot\alpha=\dfrac{\text{kề}}{\text{đối}}=\dfrac{AB}{AC}$.",
  r"Hai góc phụ nhau: $\sin\alpha=\cos(90^\circ-\alpha)$, $\tan\alpha=\cot(90^\circ-\alpha)$.",
  r"Giá trị đặc biệt: $\sin30^\circ=\dfrac12$, $\sin45^\circ=\dfrac{\sqrt2}2$, $\sin60^\circ=\dfrac{\sqrt3}2$, $\tan45^\circ=1$.",
 ], S(360, 130, P([(40, 110), (200, 110), (200, 25)], r"s f1"), sq(200, 110, (-1, 0), (0, -1), 9), arc(40, 110, 28, 0, 28), T(80, 103, r"α", r"t it a"), T(30, 120, r"B", r"t it"), T(210, 120, r"A", r"t it"), T(210, 22, r"C", r"t it"), T(120, 125, r"kề", r"t sm"), T(218, 70, r"đối", r"t sm", r"start"), T(105, 58, r"huyền", r"t sm"),
    T(300, 50, r"sin = đối/huyền", r"t sm a"), T(300, 72, r"cos = kề/huyền", r"t sm a"), T(300, 94, r"tan = đối/kề", r"t sm a"), cap=r"Tỉ số lượng giác của góc nhọn α"),
 [(r"Tính tỉ số lượng giác", r"Xác định cạnh đối, kề, huyền đối với góc đang xét.",
   [(r"Tam giác $ABC$ vuông tại $A$, $AB=3$, $AC=4$. Tính $\sin B$, $\cos B$, $\tan B$.", r"$BC=5$. $\sin B=\dfrac45$; $\cos B=\dfrac35$; $\tan B=\dfrac43$.")]),
  (r"Dùng góc phụ nhau", r"$\sin\alpha=\cos(90^\circ-\alpha)$.",
   [(r"Tính $\sin^2 20^\circ+\sin^2 70^\circ$.", r"$\sin70^\circ=\cos20^\circ$ ⇒ tổng $=\sin^2 20^\circ+\cos^2 20^\circ=1$.")]),
 ]),
U(r"Hệ thức giữa cạnh và góc. Giải tam giác vuông", [
  r"Trong tam giác vuông: cạnh góc vuông = cạnh huyền × sin góc đối = cạnh huyền × cos góc kề.",
  r"Cạnh góc vuông = cạnh góc vuông kia × tan góc đối = cạnh góc vuông kia × cot góc kề.",
  r"<b>Giải tam giác vuông</b>: biết hai cạnh hoặc một cạnh và một góc nhọn → tìm các cạnh, góc còn lại.",
  r"Ứng dụng: đo chiều cao, khoảng cách (góc nâng, góc hạ).",
 ], S(360, 130, L(20, 110, 330, 110), L(260, 110, 260, 20, r"s w"), L(60, 110, 260, 20, r"s d a"), arc(60, 110, 30, 0, 24), T(105, 102, r"35°", r"t sm a"), sq(260, 110, (-1, 0), (0, -1), 8), T(160, 125, r"50 m", r"t sm"), T(275, 65, r"h", r"t it a"), T(160, 30, r"h = 50·tan 35°", r"t b"), cap=r"Đo chiều cao bằng góc nâng"),
 [(r"Giải tam giác vuông", r"Dùng tổng hai góc nhọn $90^\circ$ và hệ thức cạnh – góc.",
   [(r"Tam giác $ABC$ vuông tại $A$, $BC=10$, $\hat B=30^\circ$. Tính $AC$, $AB$, $\hat C$.", r"$\hat C=60^\circ$; $AC=10\sin30^\circ=5$; $AB=10\cos30^\circ=5\sqrt3\approx8{,}66$.")]),
  (r"Bài toán thực tế", r"Vẽ hình, xác định góc nâng/góc hạ.",
   [(r"Từ điểm cách chân tháp 50 m, nhìn đỉnh tháp với góc nâng $35^\circ$. Tính chiều cao tháp.", r"$h=50\tan35^\circ\approx35{,}0$ m.")]),
 ]),
]
# ---------- Chương V. Đường tròn ----------
U9[4] = [
U(r"Đường tròn. Cung và dây", [
  r"Đường tròn $(O;R)$ là tập hợp các điểm cách $O$ một khoảng $R$. Tâm là tâm đối xứng; mỗi đường kính là trục đối xứng.",
  r"Dây cung: đường kính là dây lớn nhất. Góc ở tâm có số đo bằng số đo cung bị chắn.",
  r"Độ dài cung $n^\circ$: $l=\dfrac{\pi Rn}{180}$. Diện tích hình quạt: $S=\dfrac{\pi R^2n}{360}=\dfrac{lR}2$.",
  r"Hình vành khuyên giữa hai đường tròn đồng tâm: $S=\pi(R^2-r^2)$.",
 ], S(360, 130, C(80, 65, 50, r"s"), P([(80, 65), (130, 65)], r"s", False), arc(80, 65, 50, 0, 70, r"s a w"), P([(80, 65), (130, 65), (97.1, 18)], r"s f1 thin"), arc(80, 65, 14, 0, 70), T(100, 58, r"n°", r"t sm a"), D(80, 65), T(72, 80, r"O", r"t it"),
    C(260, 65, 50, r"s f1"), C(260, 65, 25, r"kt-hole"), C(260, 65, 25, r"s"), T(260, 125, r"vành khuyên", r"t sm a"), cap=r"Hình quạt và hình vành khuyên"),
 [(r"Độ dài cung, diện tích quạt", r"Thay $R$, $n$ vào công thức.",
   [(r"Đường tròn bán kính 6 cm. Tính độ dài cung $60^\circ$ và diện tích hình quạt tương ứng.", r"$l=\dfrac{\pi\cdot6\cdot60}{180}=2\pi\approx6{,}28$ cm; $S=\dfrac{\pi\cdot36\cdot60}{360}=6\pi\approx18{,}85$ cm².")]),
  (r"Hình vành khuyên", r"$S=\pi(R^2-r^2)$.",
   [(r"Tính diện tích vành khuyên giữa hai đường tròn đồng tâm bán kính 5 cm và 3 cm.", r"$\pi(25-9)=16\pi\approx50{,}27$ cm².")]),
 ]),
U(r"Vị trí tương đối của đường thẳng và đường tròn. Tiếp tuyến", [
  r"Gọi $d$ là khoảng cách từ $O$ đến đường thẳng: $d<R$ cắt nhau (2 điểm chung); $d=R$ tiếp xúc (1 điểm); $d>R$ không giao nhau.",
  r"<b>Tiếp tuyến</b> vuông góc với bán kính tại tiếp điểm. Dấu hiệu: đường thẳng đi qua điểm $A$ trên đường tròn và vuông góc với $OA$ là tiếp tuyến.",
  r"<b>Hai tiếp tuyến cắt nhau</b> tại $M$: $MA=MB$; $MO$ là phân giác của $\widehat{AMB}$ và $\widehat{AOB}$.",
  r"Hai đường tròn $(O;R)$, $(O';r)$: cắt nhau khi $R-r<OO'<R+r$; tiếp xúc ngoài khi $OO'=R+r$; tiếp xúc trong khi $OO'=R-r$.",
 ], S(360, 130, C(110, 65, 45, r"s f1"), D(110, 65), T(100, 70, r"O", r"t it"), D(320, 65, r"dot a"), T(330, 70, r"M", r"t it a"),
    L(110, 65, 129.3, 24.4, r"s"), L(110, 65, 129.3, 105.6, r"s"), L(320, 65, 129.3, 24.4, r"s a"), L(320, 65, 129.3, 105.6, r"s a"), L(110, 65, 320, 65, r"s d"), T(130, 16, r"A", r"t it"), T(130, 122, r"B", r"t it"), sq(129.3, 24.4, (0.9, -0.43), (-0.43, -0.9), 0), T(225, 125, r"MA = MB", r"t b a"), cap=r"Hai tiếp tuyến cắt nhau tại M"),
 [(r"Xét vị trí tương đối", r"So sánh khoảng cách $d$ với bán kính $R$.",
   [(r"Đường tròn $(O;5)$, đường thẳng $a$ cách $O$ là 3. Vị trí tương đối? Tính độ dài dây cung tạo thành.", r"$3<5$ ⇒ cắt nhau. Dây cung $=2\sqrt{5^2-3^2}=8$.")]),
  (r"Tiếp tuyến", r"Tiếp tuyến ⊥ bán kính; dùng Pythagore.",
   [(r"Từ $M$ cách tâm $O$ là 10 cm, kẻ tiếp tuyến $MA$ tới $(O;6)$. Tính $MA$.", r"$MA=\sqrt{10^2-6^2}=8$ cm.")]),
 ]),
]
# ---------- Chương VI. Hàm số y = ax², PT bậc hai ----------
axp = Ax(180, 110, 28, 12, -4.5, 4.5, -1, 8.6)
U9[5] = [
U(r"Hàm số $y=ax^2$ ($a\ne0$)", [
  r"Đồ thị là đường cong <b>parabol</b> đỉnh $O$, nhận trục $Oy$ làm trục đối xứng.",
  r"$a>0$: parabol nằm phía trên trục hoành, $O$ là điểm thấp nhất. $a<0$: nằm phía dưới, $O$ là điểm cao nhất.",
  r"Vẽ đồ thị: lập bảng giá trị với $x=0;\pm1;\pm2$ rồi nối các điểm.",
 ], S(360, 130, axp.axes(), axp.plot(lambda x: x * x / 2, -4.2, 4.2), *[axp.pt(x, x * x / 2) for x in (-4, -2, 0, 2, 4)], T(300, 30, r"y = x²/2", r"t b a"), cap=r"Đồ thị y = x²/2"),
 [(r"Tính giá trị, tìm hệ số $a$", r"Thay toạ độ điểm vào $y=ax^2$.",
   [(r"Đồ thị $y=ax^2$ đi qua $A(2;-8)$. Tìm $a$.", r"$-8=4a\Rightarrow a=-2$.")]),
  (r"Giao điểm parabol và đường thẳng", r"Giải phương trình hoành độ $ax^2=mx+n$.",
   [(r"Tìm giao điểm của $y=x^2$ và $y=x+2$.", r"$x^2-x-2=0\Rightarrow x=-1$ hoặc $x=2$. Giao điểm $(-1;1)$, $(2;4)$.")]),
 ]),
U(r"Phương trình bậc hai một ẩn. Công thức nghiệm", [
  r"$ax^2+bx+c=0$ ($a\ne0$). $\Delta=b^2-4ac$.",
  r"$\Delta>0$: hai nghiệm phân biệt $x_{1,2}=\dfrac{-b\pm\sqrt\Delta}{2a}$. $\Delta=0$: nghiệm kép $x=-\dfrac b{2a}$. $\Delta<0$: vô nghiệm.",
  r"Công thức thu gọn với $b=2b'$: $\Delta'=b'^2-ac$, $x_{1,2}=\dfrac{-b'\pm\sqrt{\Delta'}}a$.",
  r"Nhẩm nghiệm: $a+b+c=0$ ⇒ $x_1=1$, $x_2=\dfrac ca$; $a-b+c=0$ ⇒ $x_1=-1$, $x_2=-\dfrac ca$.",
 ], S(360, 130, axp.axes(), axp.plot(lambda x: (x * x - 1) * 1.5 + 0.5, -2.5, 2.5), axp.plot(lambda x: x * x / 2 + 2, -3.5, 3.5, r"s g w"), T(310, 35, r"Δ < 0", r"t sm g"), T(310, 95, r"Δ > 0: 2 nghiệm", r"t sm a"), cap=r"Số nghiệm theo dấu của Δ"),
 [(r"Giải bằng công thức nghiệm", r"Tính $\Delta$ (hoặc $\Delta'$) rồi áp dụng.",
   [(r"Giải $2x^2-5x+2=0$.", r"$\Delta=25-16=9$ ⇒ $x_1=\dfrac{5+3}4=2$, $x_2=\dfrac{5-3}4=\dfrac12$.")]),
  (r"Phương trình khuyết", r"Khuyết $c$: đặt nhân tử $x$. Khuyết $b$: $x^2=-\dfrac ca$.",
   [(r"Giải $3x^2-12=0$ và $x^2+5x=0$.", r"$x^2=4\Rightarrow x=\pm2$. $x(x+5)=0\Rightarrow x=0$ hoặc $x=-5$.")]),
  (r"Biện luận số nghiệm theo tham số", r"Xét dấu $\Delta$.",
   [(r"Tìm $m$ để $x^2-2x+m=0$ có hai nghiệm phân biệt.", r"$\Delta'=1-m>0\iff m<1$.")]),
 ]),
U(r"Định lí Viète. Giải bài toán bằng lập phương trình", [
  r"Nếu $x_1,x_2$ là hai nghiệm của $ax^2+bx+c=0$ thì $x_1+x_2=-\dfrac ba$, $x_1x_2=\dfrac ca$.",
  r"Hai số có tổng $S$, tích $P$ (với $S^2\ge4P$) là nghiệm của $x^2-Sx+P=0$.",
  r"Biểu thức đối xứng: $x_1^2+x_2^2=S^2-2P$; $\dfrac1{x_1}+\dfrac1{x_2}=\dfrac SP$.",
  r"Bài toán lập phương trình bậc hai: diện tích, chuyển động, năng suất, tăng trưởng.",
 ], S(360, 90, T(180, 30, r"x₁ + x₂ = −b/a", r"t b a"), T(180, 60, r"x₁ · x₂ = c/a", r"t b a"), cap=r"Hệ thức Viète"),
 [(r"Tính biểu thức nghiệm", r"Biến đổi theo $S$ và $P$.",
   [(r"Cho $x^2-3x-1=0$ có hai nghiệm $x_1,x_2$. Tính $x_1^2+x_2^2$.", r"$S=3$, $P=-1$ ⇒ $x_1^2+x_2^2=9+2=11$.")]),
  (r"Tìm hai số biết tổng và tích", r"Giải $x^2-Sx+P=0$.",
   [(r"Tìm hai số có tổng 7 và tích 12.", r"$x^2-7x+12=0\Rightarrow x=3$; $x=4$.")]),
  (r"Bài toán lập phương trình bậc hai", r"Chọn ẩn, lập phương trình, loại nghiệm không thoả.",
   [(r"Mảnh vườn hình chữ nhật có chiều dài hơn chiều rộng 4 m, diện tích 96 m². Tính các kích thước.", r"$x(x+4)=96\Rightarrow x^2+4x-96=0\Rightarrow x=8$ (loại $-12$). Rộng 8 m, dài 12 m.")]),
 ]),
]
# ---------- Chương VII. Tần số ----------
U9[6] = [
U(r"Bảng tần số và biểu đồ tần số", [
  r"<b>Tần số</b> của một giá trị là số lần giá trị đó xuất hiện trong mẫu dữ liệu.",
  r"Bảng tần số gồm các giá trị và tần số tương ứng; biểu diễn bằng biểu đồ cột hoặc đoạn thẳng.",
 ], S(360, 130, table(15, 15, [[r"Điểm", r"6", r"7", r"8", r"9"], [r"Tần số", r"3", r"8", r"6", r"3"]], [55, 30, 30, 30, 30], 24), bars(200, 115, 150, 80, [3, 8, 6, 3], [r"6", r"7", r"8", r"9"]), cap=r"Bảng tần số và biểu đồ tần số"),
 [(r"Lập bảng tần số", r"Liệt kê các giá trị khác nhau, đếm số lần xuất hiện.",
   [(r"Số con của 10 gia đình: 1; 2; 2; 3; 1; 2; 0; 2; 1; 2. Lập bảng tần số.", r"Giá trị 0: 1; 1: 3; 2: 5; 3: 1. Tổng tần số 10.")]),
 ]),
U(r"Tần số tương đối. Bảng tần số ghép nhóm", [
  r"<b>Tần số tương đối</b> $f=\dfrac{n_i}{N}\cdot100\%$ ($N$ là cỡ mẫu). Biểu diễn bằng biểu đồ hình quạt hoặc cột.",
  r"Dữ liệu liên tục được chia thành các nhóm $[a;b)$; bảng tần số ghép nhóm và <b>biểu đồ tần số ghép nhóm</b> (các cột liền nhau, biểu đồ tần số dạng histogram).",
 ], S(360, 130, L(30, 110, 330, 110), L(30, 110, 30, 15), *[R(40 + 55 * i, 110 - h, 55, h, r"s f1") for i, h in enumerate([25, 55, 85, 45, 20])], *[T(40 + 55 * i, 125, t, r"t sm") for i, t in enumerate([r"150", r"155", r"160", r"165", r"170", r"175"])], cap=r"Biểu đồ tần số ghép nhóm chiều cao (cm)"),
 [(r"Tính tần số tương đối", r"Chia tần số cho cỡ mẫu.",
   [(r"Trong 40 học sinh có 14 em đạt điểm 8. Tính tần số tương đối của điểm 8.", r"$\dfrac{14}{40}\cdot100\%=35\%$.")]),
  (r"Lập bảng ghép nhóm", r"Chia khoảng đều, đếm số giá trị thuộc mỗi nhóm (lấy đầu trái, không lấy đầu phải).",
   [(r"Chiều cao (cm): 152, 158, 161, 163, 155, 167, 160, 171, 158, 164. Lập bảng với các nhóm $[150;155)$, $[155;160)$, …", r"$[150;155)$: 1; $[155;160)$: 3; $[160;165)$: 4; $[165;170)$: 1; $[170;175)$: 1.")]),
 ]),
]
# ---------- Chương VIII. Xác suất ----------
U9[7] = [
U(r"Phép thử ngẫu nhiên và không gian mẫu", [
  r"<b>Phép thử ngẫu nhiên</b>: không biết trước kết quả. <b>Không gian mẫu</b> $\Omega$: tập hợp tất cả các kết quả có thể.",
  r"Mô tả không gian mẫu bằng liệt kê, <b>bảng</b> (hai lần thử) hoặc <b>sơ đồ cây</b>.",
 ], S(360, 130, D(40, 65), L(40, 65, 110, 30), L(40, 65, 110, 100), T(122, 34, r"S", r"t b"), T(122, 104, r"N", r"t b"), L(130, 30, 200, 15), L(130, 30, 200, 45), L(130, 100, 200, 85), L(130, 100, 200, 115), T(215, 19, r"SS", r"t sm a", r"start"), T(215, 49, r"SN", r"t sm a", r"start"), T(215, 89, r"NS", r"t sm a", r"start"), T(215, 119, r"NN", r"t sm a", r"start"), T(300, 65, r"|Ω| = 4", r"t b"), cap=r"Sơ đồ cây gieo đồng xu hai lần"),
 [(r"Mô tả không gian mẫu", r"Dùng sơ đồ cây hoặc bảng.",
   [(r"Gieo một đồng xu rồi gieo một xúc xắc. Không gian mẫu có bao nhiêu phần tử?", r"$\Omega=\{S1,\dots,S6,N1,\dots,N6\}$, có $2\cdot6=12$ phần tử.")]),
 ]),
U(r"Xác suất của biến cố", [
  r"Khi các kết quả đồng khả năng: $P(A)=\dfrac{n(A)}{n(\Omega)}$.",
  r"Dùng bảng $6\times6$ để tính xác suất khi gieo hai xúc xắc.",
 ], S(360, 140, *[R(30 + 18 * i, 15 + 18 * j, 18, 18, r"s thin" + (r" f1" if i + j + 2 == 7 else r"")) for i in range(6) for j in range(6)], T(84, 135, r"tổng bằng 7: 6 ô", r"t sm a"), T(270, 70, r"P = 6/36 = 1/6", r"t b a"), cap=r"Bảng kết quả gieo hai xúc xắc"),
 [(r"Tính xác suất bằng liệt kê", r"Đếm $n(A)$ và $n(\Omega)$.",
   [(r"Gieo hai đồng xu. Tính xác suất được ít nhất một mặt sấp.", r"$\Omega=\{SS,SN,NS,NN\}$; $A=\{SS,SN,NS\}$ ⇒ $P(A)=\dfrac34$.")]),
  (r"Dùng bảng hai chiều", r"Kẻ bảng, đánh dấu ô thuận lợi.",
   [(r"Gieo hai xúc xắc. Tính xác suất tổng số chấm bằng 7.", r"Có 6 cặp: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) ⇒ $P=\dfrac6{36}=\dfrac16$.")]),
 ]),
]
# ---------- Chương IX. Đường tròn ngoại tiếp, nội tiếp ----------
def onc(cx, cy, r, deg): return (cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg)))
U9[8] = [
U(r"Góc nội tiếp", [
  r"<b>Góc nội tiếp</b>: đỉnh nằm trên đường tròn, hai cạnh chứa hai dây cung.",
  r"Số đo góc nội tiếp bằng <b>nửa</b> số đo cung bị chắn (bằng nửa góc ở tâm cùng chắn cung đó).",
  r"Các góc nội tiếp cùng chắn một cung thì bằng nhau. Góc nội tiếp chắn nửa đường tròn là góc vuông.",
 ], S(360, 130, C(110, 65, 52, r"s"), D(110, 65), T(100, 80, r"O", r"t it"), L(*onc(110, 65, 52, 110), *onc(110, 65, 52, 210), r"s a"), L(*onc(110, 65, 52, 110), *onc(110, 65, 52, 330), r"s a"), L(110, 65, *onc(110, 65, 52, 210), r"s g"), L(110, 65, *onc(110, 65, 52, 330), r"s g"),
    T(*[v + d for v, d in zip(onc(110, 65, 52, 110), (0, -8))], r"M", r"t it a"), T(*[v + d for v, d in zip(onc(110, 65, 52, 210), (-10, 12))], r"A", r"t it"), T(*[v + d for v, d in zip(onc(110, 65, 52, 330), (10, 12))], r"B", r"t it"), T(270, 55, r"∠AMB = ½ ∠AOB", r"t b a"), cap=r"Góc nội tiếp và góc ở tâm"),
 [(r"Tính góc nội tiếp", r"Góc nội tiếp = ½ góc ở tâm cùng chắn cung.",
   [(r"$\widehat{AOB}=120^\circ$ ($O$ là tâm). Tính góc nội tiếp $\widehat{AMB}$ chắn cung nhỏ $AB$.", r"$\widehat{AMB}=60^\circ$.")]),
  (r"Chứng minh dùng góc nội tiếp", r"Góc chắn nửa đường tròn vuông; các góc cùng chắn một cung bằng nhau.",
   [(r"$AB$ là đường kính, $C$ trên đường tròn, $AC=6$, $BC=8$. Tính bán kính.", r"$\widehat{ACB}=90^\circ$ ⇒ $AB=10$ ⇒ $R=5$.")]),
 ]),
U(r"Đường tròn ngoại tiếp, nội tiếp tam giác", [
  r"<b>Đường tròn ngoại tiếp</b> tam giác đi qua ba đỉnh; tâm là giao ba đường trung trực.",
  r"Tam giác vuông: tâm ngoại tiếp là trung điểm cạnh huyền, $R=\dfrac{\text{cạnh huyền}}2$. Tam giác đều cạnh $a$: $R=\dfrac{a\sqrt3}3$, $r=\dfrac{a\sqrt3}6$.",
  r"<b>Đường tròn nội tiếp</b> tiếp xúc ba cạnh; tâm là giao ba đường phân giác trong.",
 ], S(360, 130, C(100, 70, 50, r"s"), tri(onc(100, 70, 50, 90), onc(100, 70, 50, 210), onc(100, 70, 50, 330)), D(100, 70, r"dot a"), tri((260, 31), (221.9, 97), (298.1, 97), (r"", r"", r"")), C(260, 75, 22, r"s a"), D(260, 75, r"dot a"), cap=r"Đường tròn ngoại tiếp và nội tiếp tam giác đều"),
 [(r"Tính bán kính", r"Áp dụng công thức cho tam giác vuông, tam giác đều.",
   [(r"Tam giác đều cạnh 6 cm. Tính bán kính đường tròn ngoại tiếp và nội tiếp.", r"$R=\dfrac{6\sqrt3}3=2\sqrt3$ cm; $r=\sqrt3$ cm.")]),
  (r"Tam giác vuông", r"Tâm là trung điểm cạnh huyền.",
   [(r"Tam giác vuông có hai cạnh góc vuông 5 và 12. Tính bán kính đường tròn ngoại tiếp.", r"Cạnh huyền 13 ⇒ $R=6{,}5$.")]),
 ]),
U(r"Tứ giác nội tiếp. Đa giác đều", [
  r"Tứ giác có bốn đỉnh nằm trên một đường tròn là <b>tứ giác nội tiếp</b>.",
  r"Tính chất: tổng hai góc đối bằng $180^\circ$. Dấu hiệu: tổng hai góc đối bằng $180^\circ$; hoặc hai đỉnh kề cùng nhìn cạnh nối hai đỉnh còn lại dưới một góc bằng nhau.",
  r"Hình chữ nhật, hình vuông, hình thang cân là tứ giác nội tiếp.",
  r"<b>Đa giác đều</b>: các cạnh bằng nhau, các góc bằng nhau; luôn có đường tròn ngoại tiếp và nội tiếp cùng tâm. Phép quay tâm $O$ góc $\dfrac{360^\circ}n$ giữ nguyên $n$-giác đều.",
 ], S(360, 130, C(110, 65, 52, r"s"), P([onc(110, 65, 52, a) for a in (100, 200, 290, 20)], r"s f1"), arc(*onc(110, 65, 52, 100), 12, 230, 300), arc(*onc(110, 65, 52, 290), 12, 50, 120), T(270, 55, r"Â + Ĉ = 180°", r"t b a"), cap=r"Tứ giác nội tiếp"),
 [(r"Tính góc tứ giác nội tiếp", r"Hai góc đối bù nhau.",
   [(r"Tứ giác $ABCD$ nội tiếp có $\hat A=75^\circ$, $\hat B=110^\circ$. Tính $\hat C$, $\hat D$.", r"$\hat C=105^\circ$; $\hat D=70^\circ$.")]),
  (r"Chứng minh tứ giác nội tiếp", r"Chỉ ra tổng hai góc đối bằng $180^\circ$.",
   [(r"Tam giác $ABC$ có hai đường cao $BE$, $CF$. Chứng minh $AEHF$ nội tiếp ($H$ là trực tâm).", r"$\widehat{AEH}+\widehat{AFH}=90^\circ+90^\circ=180^\circ$ ⇒ $AEHF$ nội tiếp.")]),
 ]),
]
# ---------- Chương X. Hình trụ, nón, cầu ----------
U9[9] = [
U(r"Hình trụ và hình nón", [
  r"<b>Hình trụ</b> bán kính đáy $r$, chiều cao $h$: $S_{xq}=2\pi rh$; $S_{tp}=2\pi rh+2\pi r^2$; $V=\pi r^2h$.",
  r"<b>Hình nón</b> bán kính đáy $r$, đường sinh $l$, chiều cao $h$ ($l^2=r^2+h^2$): $S_{xq}=\pi rl$; $V=\dfrac13\pi r^2h$.",
  r"Hình trụ tạo thành khi quay hình chữ nhật quanh một cạnh; hình nón khi quay tam giác vuông quanh một cạnh góc vuông.",
 ], S(360, 140, E(80, 25, 45, 12, r"s f2"), L(35, 25, 35, 115), L(125, 25, 125, 115), r'<path class="s" d="M35 115 A45 12 0 0 0 125 115"/>', r'<path class="s d" d="M35 115 A45 12 0 0 1 125 115"/>', L(80, 115, 125, 115, r"s a"), T(100, 110, r"r", r"t it a"), L(80, 25, 80, 115, r"s d"), T(88, 75, r"h", r"t it a"),
    E(260, 115, 50, 13, r"s"), L(210, 115, 260, 20), L(310, 115, 260, 20), L(260, 20, 260, 115, r"s d"), L(260, 115, 310, 115, r"s a"), T(296, 62, r"l", r"t it a"), cap=r"Hình trụ và hình nón"),
 [(r"Tính diện tích, thể tích hình trụ", r"Xác định $r$, $h$.",
   [(r"Cốc hình trụ đường kính đáy 8 cm, cao 10 cm. Tính thể tích.", r"$V=\pi\cdot4^2\cdot10=160\pi\approx502{,}7$ cm³.")]),
  (r"Hình nón", r"Tìm đường sinh hoặc chiều cao bằng Pythagore.",
   [(r"Hình nón có bán kính đáy 3 cm, chiều cao 4 cm. Tính $S_{xq}$ và $V$.", r"$l=5$ ⇒ $S_{xq}=15\pi$ cm²; $V=\dfrac13\pi\cdot9\cdot4=12\pi$ cm³.")]),
 ]),
U(r"Hình cầu", [
  r"Hình cầu tâm $O$, bán kính $R$: tạo thành khi quay nửa hình tròn quanh đường kính.",
  r"Diện tích mặt cầu $S=4\pi R^2$; thể tích $V=\dfrac43\pi R^3$.",
  r"Cắt hình cầu bởi mặt phẳng được hình tròn; mặt phẳng qua tâm cho đường tròn lớn.",
 ], S(360, 130, C(110, 65, 55, r"s f1"), E(110, 65, 55, 15, r"s d"), D(110, 65), L(110, 65, 165, 65, r"s a"), T(138, 58, r"R", r"t it a"), T(270, 50, r"S = 4πR²", r"t b a"), T(270, 80, r"V = 4/3 πR³", r"t b a"), cap=r"Hình cầu"),
 [(r"Tính diện tích mặt cầu, thể tích", r"Thay bán kính (chú ý đường kính).",
   [(r"Quả bóng có đường kính 22 cm. Tính diện tích mặt ngoài.", r"$R=11$ ⇒ $S=4\pi\cdot121=484\pi\approx1520{,}5$ cm².")]),
  (r"Bài toán kết hợp", r"Tính riêng từng khối rồi cộng/trừ.",
   [(r"Một khối gỗ hình trụ $r=3$ cm, $h=6$ cm, khoét bỏ một nửa hình cầu bán kính 3 cm ở một đầu. Tính thể tích còn lại.", r"$V_{trụ}=54\pi$; $V_{\frac12cầu}=\dfrac23\pi\cdot27=18\pi$ ⇒ còn $36\pi\approx113{,}1$ cm³.")]),
 ]),
]
