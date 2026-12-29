# Lời giải chi tiết từng bước — Toán 12
S12 = {
"0.0.0.0": [
 r"Tập xác định $D=\mathbb R$.",
 r"Đạo hàm: $y'=3x^2-3$; $y'=0\Leftrightarrow x^2=1\Leftrightarrow x=\pm1$.",
 r"Xét dấu $y'$ (tam thức bậc hai, $a=3>0$): $y'>0$ khi $x<-1$ hoặc $x>1$; $y'<0$ khi $-1<x<1$.",
 r"$y'>0$ ⇒ hàm số đồng biến; $y'<0$ ⇒ nghịch biến.",
 r"Vậy hàm số đồng biến trên $(-\infty;-1)$ và $(1;+\infty)$; nghịch biến trên $(-1;1)$."],
"0.0.1.0": [
 r"Từ bảng xét dấu ở ví dụ trên: $y'$ đổi dấu từ $+$ sang $-$ khi qua $x=-1$; từ $-$ sang $+$ khi qua $x=1$.",
 r"Tại $x=-1$: hàm số đạt cực đại, $y_{CĐ}=y(-1)=-1+3=2$.",
 r"Tại $x=1$: hàm số đạt cực tiểu, $y_{CT}=y(1)=1-3=-2$.",
 r"Vậy điểm cực đại $(-1;2)$, điểm cực tiểu $(1;-2)$."],
"0.0.2.0": [
 r"$y'=3x^2-6mx+3$.",
 r"Hàm bậc ba có hai điểm cực trị ⇔ $y'=0$ có hai nghiệm phân biệt (khi đó $y'$ đổi dấu hai lần).",
 r"Chia hai vế cho 3: $y'=0\Leftrightarrow x^2-2mx+1=0$, có $\Delta'=m^2-1$.",
 r"Điều kiện $\Delta'>0\Leftrightarrow m^2>1\Leftrightarrow m<-1$ hoặc $m>1$.",
 r"Vậy $|m|>1$."],
"0.1.0.0": [
 r"$f$ liên tục trên $[0;2]$; $f'(x)=3x^2-3=0\Leftrightarrow x=\pm1$; chỉ nhận $x=1\in[0;2]$.",
 r"Tính giá trị tại các đầu mút và điểm tới hạn: $f(0)=0$; $f(1)=1-3=-2$; $f(2)=8-6=2$.",
 r"So sánh ba giá trị: lớn nhất 2, nhỏ nhất $-2$.",
 r"Vậy $\max\limits_{[0;2]}f=2$ tại $x=2$; $\min\limits_{[0;2]}f=-2$ tại $x=1$."],
"0.1.1.0": [
 r"Sau khi cắt, đáy hộp là hình vuông cạnh $12-2x$, chiều cao $x$; điều kiện $0<x<6$.",
 r"Thể tích: $V(x)=x(12-2x)^2$.",
 r"Đạo hàm: $V'=(12-2x)^2+x\cdot2(12-2x)(-2)=(12-2x)(12-2x-4x)=(12-2x)(12-6x)$.",
 r"$V'=0\Leftrightarrow x=6$ (loại) hoặc $x=2$. Trên $(0;6)$: $V'>0$ khi $x<2$, $V'<0$ khi $x>2$ ⇒ $V$ đạt lớn nhất tại $x=2$.",
 r"$V(2)=2\cdot8^2=128$ (cm³).",
 r"Vậy cắt $x=2$ cm thì hộp có thể tích lớn nhất $128$ cm³."],
"0.2.0.0": [
 r"Tập xác định $D=\mathbb R\setminus\{1\}$.",
 r"Tiệm cận đứng: $\lim\limits_{x\to1^+}\dfrac{2x+1}{x-1}=+\infty$ (tử $\to3>0$, mẫu $\to0^+$) ⇒ $x=1$ là TCĐ.",
 r"Tiệm cận ngang: $\lim\limits_{x\to\pm\infty}\dfrac{2x+1}{x-1}=\lim\dfrac{2+\frac1x}{1-\frac1x}=2$ ⇒ $y=2$ là TCN.",
 r"Vậy đồ thị có TCĐ $x=1$ và TCN $y=2$."],
"0.2.1.0": [
 r"Chia tử cho mẫu: $\dfrac{x^2+x+1}{x}=x+1+\dfrac1x$.",
 r"Xét $\lim\limits_{x\to\pm\infty}[y-(x+1)]=\lim\limits_{x\to\pm\infty}\dfrac1x=0$.",
 r"Theo định nghĩa, $y=x+1$ là tiệm cận xiên.",
 r"Vậy tiệm cận xiên là $y=x+1$ (ngoài ra còn TCĐ $x=0$)."],
"0.3.0.0": [
 r"Tập xác định $\mathbb R$. Giới hạn: $\lim\limits_{x\to+\infty}y=-\infty$, $\lim\limits_{x\to-\infty}y=+\infty$ (vì $a=-1<0$).",
 r"$y'=-3x^2+6x=-3x(x-2)$; $y'=0\Leftrightarrow x=0$ hoặc $x=2$.",
 r"Bảng biến thiên: $y'<0$ trên $(-\infty;0)$ và $(2;+\infty)$ (nghịch biến); $y'>0$ trên $(0;2)$ (đồng biến).",
 r"Cực tiểu $(0;-4)$; cực đại $(2;0)$. $y''=-6x+6=0\Leftrightarrow x=1$ ⇒ tâm đối xứng $I(1;-2)$.",
 r"Giao trục: $Oy$ tại $(0;-4)$; $Ox$: $-x^3+3x^2-4=0\Leftrightarrow-(x+1)(x-2)^2=0\Leftrightarrow x=-1$ hoặc $x=2$ (kép, đồ thị tiếp xúc $Ox$).",
 r"Vậy đồ thị đi qua $(-1;0)$, $(0;-4)$, $(1;-2)$, $(2;0)$, $(3;-4)$, nhận $I(1;-2)$ làm tâm đối xứng."],
"0.3.1.0": [
 r"Số nghiệm của $x^3-3x=m$ bằng số giao điểm của đồ thị $y=x^3-3x$ với đường thẳng nằm ngang $y=m$.",
 r"Đồ thị $y=x^3-3x$ có CĐ $(-1;2)$ và CT $(1;-2)$ (đã tính ở bài 1).",
 r"Đường $y=m$ cắt đồ thị tại 3 điểm khi nó nằm giữa hai giá trị cực trị: $y_{CT}<m<y_{CĐ}$.",
 r"Vậy $-2<m<2$."],
"1.0.0.0": [
 r"Quy tắc hình bình hành: $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}$.",
 r"Quy tắc ba điểm: $\overrightarrow{BA'}=\overrightarrow{BA}+\overrightarrow{AA'}$.",
 r"Cộng: $\overrightarrow{AC}+\overrightarrow{BA'}=\overrightarrow{AB}+\overrightarrow{BA}+\overrightarrow{AD}+\overrightarrow{AA'}=\vec0+\overrightarrow{AD}+\overrightarrow{AA'}$.",
 r"$ADD'A'$ là hình bình hành ⇒ $\overrightarrow{AD}+\overrightarrow{AA'}=\overrightarrow{AD'}$.",
 r"Vậy $\overrightarrow{AC}+\overrightarrow{BA'}=\overrightarrow{AD'}$ (đpcm)."],
"1.0.1.0": [
 r"$A'B'CD$ là hình bình hành ⇒ $\overrightarrow{A'D}=\overrightarrow{B'C}$.",
 r"Góc giữa $\overrightarrow{AC}$ và $\overrightarrow{A'D}$ bằng góc giữa $\overrightarrow{AC}$ và $\overrightarrow{B'C}$, cũng bằng góc giữa $\overrightarrow{CA}$ và $\overrightarrow{CB'}$ (đổi hướng cả hai vectơ).",
 r"$AC$, $CB'$, $B'A$ đều là đường chéo của các mặt hình vuông ⇒ bằng nhau ⇒ tam giác $AB'C$ đều.",
 r"$\left(\overrightarrow{CA},\overrightarrow{CB'}\right)=\widehat{ACB'}=60^\circ$.",
 r"Vậy góc giữa $\overrightarrow{AC}$ và $\overrightarrow{A'D}$ bằng $60^\circ$."],
"1.1.0.0": [
 r"$\overrightarrow{AB}=(3-1;\,0-2;\,1-(-1))=(2;-2;2)$.",
 r"$AB=\sqrt{2^2+(-2)^2+2^2}=\sqrt{12}=2\sqrt3$.",
 r"Trung điểm: $I\left(\dfrac{1+3}{2};\dfrac{2+0}{2};\dfrac{-1+1}{2}\right)=(2;1;0)$.",
 r"Vậy $\overrightarrow{AB}=(2;-2;2)$, $AB=2\sqrt3$, $I(2;1;0)$."],
"1.1.1.0": [
 r"Tích vô hướng: $\vec u\cdot\vec v=1\cdot0+1\cdot1+0\cdot1=1$.",
 r"Độ dài: $|\vec u|=\sqrt2$, $|\vec v|=\sqrt2$.",
 r"$\cos(\vec u,\vec v)=\dfrac{1}{\sqrt2\cdot\sqrt2}=\dfrac12$.",
 r"Vậy góc giữa hai vectơ bằng $60^\circ$."],
"1.1.2.0": [
 r"Quãng đường bay thẳng là độ dài đoạn $AB$.",
 r"$\overrightarrow{AB}=(30;40;0)$ (độ cao không đổi).",
 r"$AB=\sqrt{30^2+40^2+0^2}=\sqrt{2\,500}=50$.",
 r"Vậy drone bay $50$ m."],
"2.0.0.0": [
 r"Khoảng biến thiên $R=$ đầu mút phải nhóm cuối – đầu mút trái nhóm đầu $=50-0=50$ (phút).",
 r"Cỡ mẫu $n=3+8+12+9+4=36$ ⇒ $\dfrac n4=9$.",
 r"Tần số tích luỹ: $3;\ 11;\ 23;\dots$ ⇒ nhóm chứa $Q_1$ là $[10;20)$ (tích luỹ đầu tiên $\ge9$).",
 r"$Q_1=u_m+\dfrac{\frac n4-C}{n_m}\cdot h=10+\dfrac{9-3}{8}\cdot10=17{,}5$.",
 r"Vậy $R=50$ phút, $Q_1=17{,}5$ phút."],
"2.1.0.0": [
 r"Giá trị đại diện: $c_1=1$, $c_2=3$, $c_3=5$; tần số $2;6;2$; $n=10$.",
 r"$\bar x=\dfrac{2\cdot1+6\cdot3+2\cdot5}{10}=\dfrac{30}{10}=3$.",
 r"$\dfrac{\sum n_ic_i^2}{n}=\dfrac{2\cdot1+6\cdot9+2\cdot25}{10}=\dfrac{106}{10}=10{,}6$.",
 r"Phương sai: $s^2=10{,}6-\bar x^2=10{,}6-9=1{,}6$.",
 r"Vậy $\bar x=3$, $s^2=1{,}6$ (độ lệch chuẩn $s\approx1{,}26$)."],
"2.1.1.0": [
 r"Độ lệch chuẩn đo mức độ phân tán của điểm số quanh số trung bình.",
 r"Hai vận động viên có cùng điểm trung bình; so sánh: $s_B=0{,}8<s_A=1{,}2$.",
 r"Điểm của B ít dao động hơn ⇒ ổn định hơn.",
 r"Vậy vận động viên B thi đấu ổn định hơn."],
"3.0.0.0": [
 r"Nguyên hàm của tổng bằng tổng các nguyên hàm.",
 r"$\int3x^2dx=x^3$; $\int\dfrac2xdx=2\ln|x|$; $\int e^xdx=e^x$.",
 r"Ghép lại và thêm hằng số $C$.",
 r"Vậy $\int\left(3x^2-\dfrac2x+e^x\right)dx=x^3-2\ln|x|+e^x+C$."],
"3.0.1.0": [
 r"Họ nguyên hàm: $F(x)=\int(2x+1)dx=x^2+x+C$.",
 r"Dùng điều kiện $F(1)=5$: $1+1+C=5$ ⇒ $C=3$.",
 r"Vậy $F(x)=x^2+x+3$."],
"3.1.0.0": [
 r"Tìm một nguyên hàm: $F(x)=x^3-x^2$.",
 r"Công thức Newton – Leibniz: $\int_0^2(3x^2-2x)dx=F(2)-F(0)$.",
 r"$F(2)=8-4=4$; $F(0)=0$.",
 r"Vậy tích phân bằng $4$."],
"3.1.1.0": [
 r"Bỏ dấu giá trị tuyệt đối: $|x-1|=1-x$ khi $0\le x\le1$; $|x-1|=x-1$ khi $1\le x\le2$.",
 r"Tách tích phân: $\int_0^1(1-x)dx+\int_1^2(x-1)dx$.",
 r"$\int_0^1(1-x)dx=\left[x-\dfrac{x^2}2\right]_0^1=\dfrac12$; $\int_1^2(x-1)dx=\left[\dfrac{x^2}2-x\right]_1^2=0-\left(-\dfrac12\right)=\dfrac12$.",
 r"Cộng: $\dfrac12+\dfrac12=1$.",
 r"Vậy $\int_0^2|x-1|dx=1$."],
"3.1.2.0": [
 r"Xe dừng khi $v(t)=0\Leftrightarrow10-2t=0\Leftrightarrow t=5$ (s).",
 r"Quãng đường là tích phân của vận tốc: $s=\int_0^5(10-2t)dt$.",
 r"$=\left[10t-t^2\right]_0^5=50-25=25$.",
 r"Vậy xe đi thêm $25$ m kể từ lúc phanh."],
"3.2.0.0": [
 r"Hoành độ giao điểm: $x^2=x\Leftrightarrow x=0$ hoặc $x=1$.",
 r"Trên $[0;1]$: $x\ge x^2$ (ví dụ $x=\tfrac12$: $\tfrac12>\tfrac14$).",
 r"$S=\int_0^1|x-x^2|dx=\int_0^1(x-x^2)dx=\left[\dfrac{x^2}2-\dfrac{x^3}3\right]_0^1$.",
 r"$=\dfrac12-\dfrac13=\dfrac16$.",
 r"Vậy diện tích bằng $\dfrac16$."],
"3.2.1.0": [
 r"Công thức thể tích khối tròn xoay quanh $Ox$: $V=\pi\int_a^bf^2(x)dx$.",
 r"Với $f(x)=\sqrt x$, $a=0$, $b=4$: $f^2(x)=x$.",
 r"$V=\pi\int_0^4x\,dx=\pi\left[\dfrac{x^2}{2}\right]_0^4=\pi\cdot8$.",
 r"Vậy $V=8\pi$."],
"4.0.0.0": [
 r"Ba điểm nằm trên ba trục toạ độ: $A(a;0;0)$, $B(0;b;0)$, $C(0;0;c)$ với $a=1$, $b=2$, $c=3$.",
 r"Phương trình mặt phẳng theo đoạn chắn: $\dfrac xa+\dfrac yb+\dfrac zc=1$ ⇒ $\dfrac x1+\dfrac y2+\dfrac z3=1$.",
 r"Nhân hai vế với 6: $6x+3y+2z=6$.",
 r"Vậy $(ABC): 6x+3y+2z-6=0$."],
"4.0.1.0": [
 r"Công thức: $d(M,(P))=\dfrac{|ax_0+by_0+cz_0+d|}{\sqrt{a^2+b^2+c^2}}$.",
 r"Tử: $|2\cdot1-2+2\cdot3-3|=|3|=3$.",
 r"Mẫu: $\sqrt{4+1+4}=3$.",
 r"Vậy $d(M,(P))=1$."],
"4.1.0.0": [
 r"Đường thẳng vuông góc với $(P)$ ⇒ vectơ chỉ phương bằng vectơ pháp tuyến của $(P)$: $\vec u=(2;-1;1)$.",
 r"Đi qua $A(1;2;3)$.",
 r"Phương trình chính tắc: $\dfrac{x-1}{2}=\dfrac{y-2}{-1}=\dfrac{z-3}{1}$.",
 r"Vậy $d: \dfrac{x-1}{2}=\dfrac{y-2}{-1}=\dfrac{z-3}{1}$."],
"4.1.1.0": [
 r"Vectơ chỉ phương của $d$: $\vec u=(1;0;1)$; mặt phẳng $(Oxy)$: $z=0$ có $\vec n=(0;0;1)$.",
 r"Công thức: $\sin\varphi=\dfrac{|\vec u\cdot\vec n|}{|\vec u|\cdot|\vec n|}=\dfrac{|0+0+1|}{\sqrt2\cdot1}=\dfrac{1}{\sqrt2}$.",
 r"$\sin\varphi=\dfrac{\sqrt2}{2}$ ⇒ $\varphi=45^\circ$.",
 r"Vậy góc giữa $d$ và $(Oxy)$ bằng $45^\circ$."],
"4.2.0.0": [
 r"Dạng $x^2+y^2+z^2-2ax-2by-2cz+d=0$: $-2a=-2$, $-2b=4$, $-2c=-6$ ⇒ $a=1$, $b=-2$, $c=3$; $d=-2$.",
 r"Tâm $I(1;-2;3)$.",
 r"$R=\sqrt{a^2+b^2+c^2-d}=\sqrt{1+4+9+2}=\sqrt{16}=4$.",
 r"Vậy tâm $I(1;-2;3)$, bán kính $R=4$."],
"4.2.1.0": [
 r"Mặt cầu tiếp xúc với $(P)$ ⇒ bán kính bằng khoảng cách từ tâm đến $(P)$.",
 r"$R=d(I,(P))=\dfrac{|2\cdot1+2\cdot2-(-1)+3|}{\sqrt{4+4+1}}=\dfrac{|2+4+1+3|}{3}=\dfrac{10}{3}$.",
 r"Phương trình: $(x-1)^2+(y-2)^2+(z+1)^2=R^2=\dfrac{100}{9}$.",
 r"Vậy $(S): (x-1)^2+(y-2)^2+(z+1)^2=\dfrac{100}{9}$."],
"5.0.0.0": [
 r"Gọi $B$: “tổng bằng 8”, $A$: “có một mặt 6 chấm”. Cần tính $P(A\mid B)=\dfrac{n(AB)}{n(B)}$.",
 r"Liệt kê $B=\{(2;6),(3;5),(4;4),(5;3),(6;2)\}$ ⇒ $n(B)=5$.",
 r"Trong $B$, các kết quả có mặt 6: $(2;6)$, $(6;2)$ ⇒ $n(AB)=2$.",
 r"$P(A\mid B)=\dfrac25$.",
 r"Vậy xác suất là $\dfrac25$."],
"5.0.1.0": [
 r"Gọi $A_1$: “bi thứ nhất đỏ”, $A_2$: “bi thứ hai đỏ”. Cần $P(A_1A_2)=P(A_1)\cdot P(A_2\mid A_1)$.",
 r"$P(A_1)=\dfrac{4}{10}$.",
 r"Biết bi đầu đỏ (không hoàn lại): còn 3 đỏ trong 9 bi ⇒ $P(A_2\mid A_1)=\dfrac39$.",
 r"$P(A_1A_2)=\dfrac4{10}\cdot\dfrac39=\dfrac{12}{90}=\dfrac2{15}$.",
 r"Vậy xác suất cả hai bi đều đỏ là $\dfrac2{15}$."],
"5.1.0.0": [
 r"Gọi $H_1$, $H_2$: “sản phẩm do máy I, II sản xuất”: $P(H_1)=0{,}6$, $P(H_2)=0{,}4$ (hệ đầy đủ).",
 r"Gọi $A$: “sản phẩm là phế phẩm”: $P(A\mid H_1)=0{,}02$, $P(A\mid H_2)=0{,}03$.",
 r"Công thức xác suất toàn phần: $P(A)=P(H_1)P(A\mid H_1)+P(H_2)P(A\mid H_2)$.",
 r"$=0{,}6\cdot0{,}02+0{,}4\cdot0{,}03=0{,}012+0{,}012=0{,}024$.",
 r"Vậy xác suất lấy được phế phẩm là $0{,}024$ (2,4%)."],
"5.1.1.0": [
 r"Cần $P(H_1\mid A)$: biết sản phẩm là phế phẩm, xác suất nó do máy I làm.",
 r"Công thức Bayes: $P(H_1\mid A)=\dfrac{P(H_1)\cdot P(A\mid H_1)}{P(A)}$.",
 r"Thay số: $\dfrac{0{,}6\cdot0{,}02}{0{,}024}=\dfrac{0{,}012}{0{,}024}$.",
 r"$=0{,}5$.",
 r"Vậy xác suất phế phẩm đó do máy I sản xuất là $0{,}5$."],
}
