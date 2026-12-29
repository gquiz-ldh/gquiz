# Sổ tay Hoá học 10 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Hoá học"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def atom(cx, cy, shells, lab="", r0=18, dr=10, rn=11):
    """Mô hình nguyên tử: shells = số electron mỗi lớp."""
    out = C(cx, cy, rn, "s f1") + T(cx, cy + 4, lab, "t sm b")
    for i, n in enumerate(shells):
        r = r0 + i * dr; out += C(cx, cy, r, "s thin")
        for k in range(n):
            a = 2 * math.pi * k / n - math.pi / 2
            out += D(cx + r * math.cos(a), cy + r * math.sin(a))
    return out

def box(x, y, w, h, lines, c="s f1"):
    """Hộp bo góc có 1–2 dòng chữ nhỏ ở giữa."""
    out = R(x, y, w, h, c, 7)
    if isinstance(lines, str): lines = [lines]
    y0 = y + h / 2 + 4 - 7 * (len(lines) - 1)
    for i, s in enumerate(lines): out += T(x + w / 2, y0 + 14 * i, s, "t sm")
    return out

def chain(x, y, w, h, gap, items, c="s f1"):
    out = ""
    for i, it in enumerate(items):
        xi = x + i * (w + gap); out += box(xi, y, w, h, it, c)
        if i < len(items) - 1: out += Ar(xi + w + 1, y + h / 2, xi + w + gap - 1, y + h / 2)
    return out

def axes(ox, oy, w, h, lx, ly):
    return (Ar(ox, oy, ox + w, oy, "s") + Ar(ox, oy, ox, oy - h, "s")
            + T(ox + w, oy + 16, lx, "t sm", "end") + T(ox + 6, oy - h + 4, ly, "t sm", "start"))

def obox(x, y, es, w=20, h=22):
    """Ô orbital: es = số electron trong mỗi ô (0, 1, 2)."""
    out = ""
    for i, e in enumerate(es):
        xi = x + i * w; out += R(xi, y, w, h, "s thin")
        if e >= 1: out += Ar(xi + 6, y + h - 3, xi + 6, y + 3, "s a")
        if e >= 2: out += Ar(xi + 14, y + 3, xi + 14, y + h - 3, "s a")
    return out

def rell(cx, cy, rx, ry, ang, c="s f2"):
    """Elip xoay một góc ang (độ)."""
    a = math.radians(ang); pts = []
    for i in range(36):
        t = 2 * math.pi * i / 36; x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
    return P(pts, c)

def ptable(x0, y0, cw=20, ch=15):
    """Sơ đồ bảng tuần hoàn 18 cột, 7 chu kì, 2 hàng họ f."""
    out = ""
    for col in range(1, 19): out += T(x0 + (col - 0.5) * cw, y0 - 4, str(col), "t sm")
    for r in range(1, 8):
        out += T(x0 - 10, y0 + (r - 1) * ch + 11, str(r), "t sm b")
        for col in range(1, 19):
            if r == 1 and col not in (1, 18): continue
            if r in (2, 3) and 3 <= col <= 12: continue
            c = "s thin f1" if col <= 2 or (r == 1 and col == 18) else ("s thin f2" if col >= 13 else "s thin")
            out += R(x0 + (col - 1) * cw, y0 + (r - 1) * ch, cw, ch, c)
    for r in range(2):
        for k in range(14):
            out += R(x0 + (3 + k) * cw, y0 + 7 * ch + 10 + r * ch, cw, ch, "s d")
    return out

G10 = []
# ───────────────────────────── MỞ ĐẦU ─────────────────────────────
G10 += [
CH(r"Mở đầu. Nhập môn hoá học", [
  r"Hoá học nghiên cứu <b>thành phần, cấu trúc, tính chất, sự biến đổi</b> của các chất và ứng dụng của chúng.",
  r"Học hoá học bằng cách kết hợp <b>lí thuyết</b> với <b>thực nghiệm</b>; phương pháp nghiên cứu: xác định vấn đề → nêu giả thuyết → thực hiện nghiên cứu → viết báo cáo.",
 ], [
 U(r"Bài 1. Nhập môn hoá học", [
   r"<b>Đối tượng nghiên cứu</b> của hoá học là <b>chất</b>: thành phần (gồm những nguyên tố nào), cấu trúc (các nguyên tử liên kết với nhau ra sao), tính chất và <b>sự biến đổi</b> chất này thành chất khác (phản ứng hoá học).",
   r"Các lĩnh vực chính: <b>hoá vô cơ</b> (đơn chất, hợp chất vô cơ), <b>hoá hữu cơ</b> (hợp chất của carbon, trừ CO, CO₂, muối carbonate…), <b>hoá phân tích</b> (xác định thành phần, hàm lượng), <b>hoá lí</b> (quy luật năng lượng, tốc độ của phản ứng)…",
   r"<b>Hiện tượng vật lí</b>: chất chỉ đổi trạng thái, hình dạng, không tạo chất mới (nước đá tan, muối hoà tan). <b>Hiện tượng hoá học</b>: có chất mới sinh ra; dấu hiệu: đổi màu, tạo kết tủa, sủi bọt khí, toả nhiệt hoặc phát sáng.",
   r"<b>Vai trò</b>: hoá học gắn với mọi mặt đời sống – sản xuất phân bón, thuốc chữa bệnh, vật liệu (kim loại, chất dẻo, xi măng), nhiên liệu, xử lí môi trường…",
   r"<b>Phương pháp học tập</b>: kết hợp học lí thuyết với thí nghiệm, quan sát thực tế; tuân thủ quy tắc an toàn phòng thí nghiệm. <b>Phương pháp nghiên cứu</b> gồm 4 bước: (1) xác định vấn đề; (2) nêu giả thuyết; (3) thực hiện nghiên cứu (thí nghiệm, lí thuyết); (4) viết báo cáo, thảo luận kết quả.",
  ], S(420, 160,
      box(150, 6, 120, 28, "HOÁ HỌC nghiên cứu", "s f2"),
      Ar(180, 34, 80, 56), Ar(210, 34, 210, 56), Ar(240, 34, 345, 56),
      box(15, 58, 125, 34, ["Thành phần,", "cấu trúc"]), box(150, 58, 120, 34, ["Tính chất", "của chất"]), box(282, 58, 125, 34, ["Sự biến đổi", "chất, ứng dụng"]),
      T(210, 110, "Phương pháp nghiên cứu", "t sm b"),
      chain(5, 118, 92, 36, 14, [["Xác định", "vấn đề"], ["Nêu", "giả thuyết"], ["Thực hiện", "nghiên cứu"], ["Viết", "báo cáo"]], "s"),
      cap="Đối tượng và phương pháp nghiên cứu hoá học"),
  [(r"Phân biệt hiện tượng vật lí và hiện tượng hoá học", r"Có chất mới tạo thành → hiện tượng hoá học; chỉ thay đổi trạng thái, hình dạng, kích thước → hiện tượng vật lí.",
    [(r"Trong các quá trình sau, quá trình nào là hiện tượng hoá học: (a) cồn để trong lọ hở bị bay hơi; (b) đốt cháy cồn; (c) sắt để lâu ngoài không khí bị gỉ; (d) hoà tan đường vào nước?", [
      r"(a) cồn lỏng chuyển thành hơi cồn – vẫn là cồn → hiện tượng vật lí.",
      r"(b) cồn cháy tạo khí carbon dioxide và hơi nước → có chất mới → hiện tượng hoá học.",
      r"(c) sắt tác dụng với oxygen, hơi nước tạo gỉ sắt → hiện tượng hoá học.",
      r"(d) đường vẫn là đường, chỉ phân tán vào nước → hiện tượng vật lí.",
      r"Vậy các hiện tượng hoá học là (b) và (c)."])]),
   (r"Xác định lĩnh vực nghiên cứu của hoá học", r"Dựa vào đối tượng: hợp chất carbon → hữu cơ; chất vô cơ → vô cơ; xác định thành phần, hàm lượng → phân tích; năng lượng, tốc độ phản ứng → hoá lí.",
    [(r"Một nhóm nghiên cứu xác định hàm lượng ion nitrate trong rau xanh. Công việc này thuộc lĩnh vực nào?", [
      r"Mục tiêu là đo <i>hàm lượng</i> một chất trong mẫu.",
      r"Xác định thành phần và hàm lượng chất là nhiệm vụ của hoá học phân tích.",
      r"Vậy công việc thuộc lĩnh vực <b>hoá học phân tích</b>."])]),
  ]),
 ]),
]

# ───────────────────────────── CHƯƠNG 1 ─────────────────────────────
G10 += [
CH(r"Chương 1. Cấu tạo nguyên tử", [
  r"Nguyên tử gồm <b>hạt nhân</b> (proton, neutron) và <b>vỏ</b> (electron); số proton = số electron = $Z$; số khối $A = Z + N$.",
  r"Đồng vị: cùng $Z$, khác $N$; nguyên tử khối trung bình $\overline{A} = \dfrac{\sum A_i x_i}{100}$.",
  r"Electron phân bố vào các lớp, phân lớp, orbital theo nguyên lí vững bền, nguyên lí Pauli và quy tắc Hund.",
 ], [
 U(r"Bài 2. Thành phần của nguyên tử", [
   r"Lịch sử: năm 1897 J. J. Thomson phát hiện <b>electron</b> qua tia âm cực; năm 1911 E. Rutherford bắn hạt α vào lá vàng mỏng, phát hiện <b>hạt nhân</b> nhỏ, mang điện dương ở tâm nguyên tử; năm 1932 J. Chadwick phát hiện <b>neutron</b>.",
   r"Nguyên tử gồm <b>hạt nhân</b> (proton $p$ và neutron $n$) và <b>vỏ nguyên tử</b> (các electron $e$ chuyển động rất nhanh quanh hạt nhân).",
   r"Khối lượng, điện tích: proton $m_p \approx 1{,}673 \cdot 10^{-27}$ kg ≈ 1 amu, điện tích $+1$; neutron $m_n \approx 1{,}675 \cdot 10^{-27}$ kg ≈ 1 amu, không mang điện; electron $m_e \approx 9{,}109 \cdot 10^{-31}$ kg ≈ 0,00055 amu, điện tích $-1$ (với $1$ đơn vị điện tích $= 1{,}602 \cdot 10^{-19}$ C). Với $1\ \text{amu} = 1{,}6605 \cdot 10^{-27}$ kg.",
   r"Nguyên tử trung hoà điện: <b>số $p$ = số $e$</b>. Khối lượng nguyên tử tập trung gần hết ở hạt nhân: $m_{nt} \approx m_p + m_n$ (amu) $\approx$ số $p$ + số $n$.",
   r"Kích thước: đường kính nguyên tử cỡ $10^{-10}$ m (1 Å $= 10^{-10}$ m $= 0{,}1$ nm); hạt nhân cỡ $10^{-14}$ m, nhỏ hơn nguyên tử khoảng $10^4$ lần → nguyên tử có cấu tạo rỗng.",
   r"Lưu ý hay nhầm: tổng số hạt $= p + n + e = 2p + n$; số hạt mang điện $= 2p$; số hạt không mang điện $= n$.",
  ], S(440, 170, atom(85, 80, [2, 8, 3], "+13", 22, 14, 12), T(85, 162, "Al: 13p, 14n, 13e", "t sm"),
      table(182, 14, [["Hạt", "Điện tích", "Khối lượng (amu)"], ["proton", "+1", "≈ 1"], ["neutron", "0", "≈ 1"], ["electron", "−1", "≈ 0,00055"]], [70, 70, 110], 26),
      T(307, 140, "Hạt nhân: p, n — Vỏ: e", "t sm b"), T(307, 158, "số p = số e (trung hoà điện)", "t sm"),
      cap="Mô hình nguyên tử aluminium và các loại hạt"),
  [(r"Tính số hạt trong nguyên tử", r"Lập hệ: tổng số hạt $2p + n$; hiệu số hạt mang điện và không mang điện $2p - n$; giải tìm $p$, $n$ rồi suy ra nguyên tố.",
    [(r"Nguyên tử X có tổng số hạt là 40, trong đó số hạt mang điện nhiều hơn số hạt không mang điện là 12. Xác định số proton, neutron và tên X.", [
      r"Ta có $2p + n = 40$ và $2p - n = 12$.",
      r"Cộng vế: $4p = 52 \Rightarrow p = 13$; suy ra $n = 40 - 26 = 14$.",
      r"Nguyên tố có 13 proton là aluminium (Al).",
      r"Vậy X có 13 proton, 14 neutron, là nguyên tử Al."]),
     (r"Nguyên tử Y có tổng số hạt là 34, số hạt không mang điện là 12. Tìm số electron và khối lượng gần đúng của Y.", [
      r"$n = 12 \Rightarrow 2p = 34 - 12 = 22 \Rightarrow p = 11$.",
      r"Số $e$ = số $p$ = 11 (sodium, Na).",
      r"Khối lượng ≈ $p + n = 11 + 12 = 23$ amu.",
      r"Vậy Y có 11 electron, khối lượng ≈ 23 amu."])]),
   (r"So sánh kích thước, khối lượng", r"Lập tỉ số các đại lượng cùng đơn vị; dùng $m_p \approx 1836\, m_e$, đường kính nguyên tử ≈ $10^4$ lần đường kính hạt nhân.",
    [(r"Nếu phóng đại hạt nhân thành một quả bóng đường kính 3 cm thì nguyên tử có đường kính khoảng bao nhiêu?", [
      r"Đường kính nguyên tử gấp khoảng $\dfrac{10^{-10}}{10^{-14}} = 10^4$ lần đường kính hạt nhân.",
      r"Đường kính nguyên tử ≈ $3 \cdot 10^4$ cm $= 300$ m.",
      r"Vậy nguyên tử khi đó rộng cỡ 300 m – cho thấy nguyên tử rất rỗng."])]),
  ]),
 U(r"Bài 3. Nguyên tố hoá học", [
   r"<b>Số hiệu nguyên tử</b> $Z$ = số đơn vị điện tích hạt nhân = số proton = số electron. <b>Số khối</b> $A = Z + N$ ($N$ là số neutron).",
   r"<b>Nguyên tố hoá học</b> là tập hợp những nguyên tử có <b>cùng điện tích hạt nhân</b> (cùng $Z$). Kí hiệu nguyên tử: ${}^{A}_{Z}\mathrm{X}$, ví dụ ${}^{23}_{11}\mathrm{Na}$ có 11 p, 11 e, 12 n.",
   r"<b>Đồng vị</b>: các nguyên tử cùng số proton nhưng khác số neutron (khác số khối). Ví dụ hydrogen có ${}^{1}_{1}\mathrm{H}$ (protium), ${}^{2}_{1}\mathrm{H}$ (deuterium), ${}^{3}_{1}\mathrm{H}$ (tritium); chlorine có ${}^{35}\mathrm{Cl}$ (75,77%) và ${}^{37}\mathrm{Cl}$ (24,23%).",
   r"<b>Nguyên tử khối</b> cho biết khối lượng nguyên tử gấp bao nhiêu lần 1 amu; gần đúng bằng số khối. <b>Nguyên tử khối trung bình</b> của nguyên tố có nhiều đồng vị: $\overline{A} = \dfrac{A_1 x_1 + A_2 x_2 + \dots}{100}$ ($x_i$ là % số nguyên tử).",
   r"Các đồng vị của cùng nguyên tố có tính chất hoá học gần như nhau (cùng số electron), khác một số tính chất vật lí (khối lượng). Một số đồng vị phóng xạ dùng trong y học, xác định niên đại (${}^{14}\mathrm{C}$)…",
  ], S(420, 172,
      T(88, 96, "Na", "t b"), T(72, 82, "23", "t sm a", "end"), T(72, 104, "11", "t sm a", "end"),
      T(10, 36, "Số khối A = Z + N", "t sm", "start"), Ar(45, 42, 60, 72),
      T(10, 146, "Số hiệu nguyên tử Z", "t sm", "start"), Ar(45, 134, 60, 108),
      C(210, 72, 32, "s thin"), C(210, 72, 6, "s f1"), D(210, 40),
      C(300, 72, 32, "s thin"), C(295, 72, 6, "s f1"), C(306, 72, 6, "s f2"), D(300, 40),
      C(385, 72, 32, "s thin"), C(380, 68, 6, "s f1"), C(391, 68, 6, "s f2"), C(385, 78, 6, "s f2"), D(385, 40),
      T(210, 124, "H-1", "t sm b"), T(300, 124, "H-2", "t sm b"), T(385, 124, "H-3", "t sm b"),
      T(210, 140, "protium", "t sm"), T(300, 140, "deuterium", "t sm"), T(385, 140, "tritium", "t sm"),
      C(215, 162, 5, "s f1"), T(225, 166, "proton", "t sm", "start"), C(290, 162, 5, "s f2"), T(300, 166, "neutron", "t sm", "start"),
      cap="Kí hiệu nguyên tử và ba đồng vị của hydrogen"),
  [(r"Xác định số hạt từ kí hiệu nguyên tử", r"Từ ${}^{A}_{Z}\mathrm{X}$: số $p$ = số $e$ = $Z$; số $n$ = $A - Z$. Với ion: số $e$ = $Z$ − điện tích ion.",
    [(r"Cho biết số proton, neutron, electron của ${}^{39}_{19}\mathrm{K}$ và của ion ${}^{56}_{26}\mathrm{Fe^{3+}}$.", [
      r"${}^{39}_{19}\mathrm{K}$: $p = e = 19$; $n = 39 - 19 = 20$.",
      r"${}^{56}_{26}\mathrm{Fe}$: $p = 26$, $n = 56 - 26 = 30$; ion $\mathrm{Fe^{3+}}$ đã nhường 3 electron nên $e = 26 - 3 = 23$.",
      r"Vậy K có 19p, 20n, 19e; ion $\mathrm{Fe^{3+}}$ có 26p, 30n, 23e."])]),
   (r"Tính nguyên tử khối trung bình và phần trăm đồng vị", r"Dùng $\overline{A} = \dfrac{\sum A_i x_i}{100}$. Nếu chưa biết %, đặt ẩn $x$ cho một đồng vị, đồng vị kia là $100 - x$.",
    [(r"Boron có hai đồng vị ${}^{10}\mathrm{B}$ (19,9%) và ${}^{11}\mathrm{B}$ (80,1%). Tính nguyên tử khối trung bình của boron.", [
      r"$\overline{A} = \dfrac{10 \cdot 19{,}9 + 11 \cdot 80{,}1}{100} = \dfrac{199 + 881{,}1}{100}$.",
      r"$\overline{A} = 10{,}801$.",
      r"Vậy nguyên tử khối trung bình của boron ≈ 10,80."]),
     (r"Chlorine có nguyên tử khối trung bình 35,5 và gồm hai đồng vị ${}^{35}\mathrm{Cl}$, ${}^{37}\mathrm{Cl}$. Tính phần trăm số nguyên tử mỗi đồng vị.", [
      r"Gọi % của ${}^{35}\mathrm{Cl}$ là $x$, của ${}^{37}\mathrm{Cl}$ là $100 - x$.",
      r"$\dfrac{35x + 37(100 - x)}{100} = 35{,}5 \Rightarrow 3700 - 2x = 3550 \Rightarrow x = 75$.",
      r"Vậy ${}^{35}\mathrm{Cl}$ chiếm 75%, ${}^{37}\mathrm{Cl}$ chiếm 25%."])]),
  ]),
 U(r"Bài 4. Cấu trúc lớp vỏ electron: orbital, lớp và phân lớp", [
   r"Theo mô hình hiện đại, electron chuyển động rất nhanh quanh hạt nhân không theo quỹ đạo xác định. <b>Orbital nguyên tử</b> (AO) là khu vực không gian quanh hạt nhân mà xác suất tìm thấy electron là lớn nhất (khoảng 90%).",
   r"Hình dạng: orbital <b>s</b> hình cầu; orbital <b>p</b> hình số tám nổi, gồm 3 orbital $p_x, p_y, p_z$ định hướng theo 3 trục toạ độ; orbital d, f có hình dạng phức tạp hơn.",
   r"<b>Lớp electron</b>: các electron có năng lượng gần bằng nhau; đánh số $n = 1, 2, 3, 4, \dots$ tương ứng tên K, L, M, N, …; lớp gần hạt nhân có năng lượng thấp nhất. Lớp $n$ có $n$ phân lớp, $n^2$ orbital và chứa tối đa $2n^2$ electron.",
   r"<b>Phân lớp</b>: các electron có năng lượng bằng nhau, kí hiệu s, p, d, f. Số orbital: s có 1, p có 3, d có 5, f có 7. Mỗi orbital chứa tối đa 2 electron → số electron tối đa: s², p⁶, d¹⁰, f¹⁴.",
   r"Ví dụ: lớp L ($n = 2$) gồm phân lớp 2s, 2p; có $2^2 = 4$ orbital; tối đa 8 electron. Lớp M ($n = 3$) gồm 3s, 3p, 3d; 9 orbital; tối đa 18 electron.",
  ], S(420, 150,
      L(20, 70, 100, 70, "s thin"), L(60, 30, 60, 110, "s thin"), C(60, 70, 28, "s f1"), T(60, 135, "orbital s (hình cầu)", "t sm"),
      L(120, 70, 210, 70, "s thin"), L(165, 30, 165, 110, "s thin"), E(143, 70, 22, 10, "s f2"), E(187, 70, 22, 10, "s f2"), T(212, 66, "x", "t sm it", "end"), T(165, 135, "$p_x$", "t sm"),
      L(225, 70, 315, 70, "s thin"), L(270, 26, 270, 114, "s thin"), E(270, 48, 10, 22, "s f2"), E(270, 92, 10, 22, "s f2"), T(278, 30, "y", "t sm it", "start"), T(270, 135, "$p_y$", "t sm"),
      L(330, 70, 410, 70, "s thin"), L(370, 30, 370, 110, "s thin"), L(345, 95, 395, 45, "s thin"),
      rell(355, 85, 21, 9, -45), rell(385, 55, 21, 9, -45), T(400, 44, "z", "t sm it", "start"), T(370, 135, "$p_z$", "t sm"),
      cap="Hình dạng orbital s và ba orbital p"),
  [(r"Tính số orbital, số electron tối đa của lớp, phân lớp", r"Lớp $n$: $n$ phân lớp, $n^2$ orbital, tối đa $2n^2$ electron. Phân lớp s, p, d, f có 1, 3, 5, 7 orbital, tối đa 2, 6, 10, 14 electron.",
    [(r"Lớp N ($n = 4$) có những phân lớp nào, bao nhiêu orbital và tối đa bao nhiêu electron?", [
      r"Lớp $n = 4$ có 4 phân lớp: 4s, 4p, 4d, 4f.",
      r"Số orbital: $1 + 3 + 5 + 7 = 16 = 4^2$.",
      r"Số electron tối đa: $2 \cdot 16 = 32 = 2 \cdot 4^2$.",
      r"Vậy lớp N có 4 phân lớp, 16 orbital, tối đa 32 electron."])]),
   (r"Nhận xét kí hiệu phân lớp đúng/sai", r"Lớp $n$ chỉ có các phân lớp từ s đến phân lớp thứ $n$: lớp 1 chỉ có 1s; lớp 2 có 2s, 2p; lớp 3 có 3s, 3p, 3d.",
    [(r"Trong các kí hiệu 1p, 2d, 3d, 4f, kí hiệu nào không tồn tại?", [
      r"Lớp 1 chỉ có phân lớp s → 1p không tồn tại.",
      r"Lớp 2 chỉ có 2s, 2p → 2d không tồn tại.",
      r"3d (lớp 3 có s, p, d) và 4f (lớp 4 có s, p, d, f) đều tồn tại.",
      r"Vậy 1p và 2d là kí hiệu không tồn tại."])]),
  ]),
 U(r"Bài 4 (tiếp). Cấu hình electron nguyên tử", [
   r"<b>Nguyên lí vững bền</b>: ở trạng thái cơ bản, electron chiếm lần lượt các orbital có mức năng lượng từ thấp đến cao: $1s\ 2s\ 2p\ 3s\ 3p\ 4s\ 3d\ 4p\ 5s\ 4d\ 5p\ 6s \dots$ (chú ý 4s thấp hơn 3d).",
   r"<b>Nguyên lí Pauli</b>: mỗi orbital chứa tối đa 2 electron có chiều tự quay ngược nhau (↑↓). <b>Quy tắc Hund</b>: trong cùng một phân lớp, electron phân bố sao cho số electron độc thân là tối đa, các electron độc thân có cùng chiều tự quay.",
   r"<b>Cách viết cấu hình</b>: (1) xác định số electron = $Z$; (2) điền electron theo thứ tự mức năng lượng; (3) sắp xếp lại theo thứ tự lớp. Ví dụ Fe ($Z = 26$): $1s^22s^22p^63s^23p^63d^64s^2$, viết gọn $[\mathrm{Ar}]3d^64s^2$.",
   r"Ngoại lệ thường gặp: Cr ($Z = 24$) là $[\mathrm{Ar}]3d^54s^1$, Cu ($Z = 29$) là $[\mathrm{Ar}]3d^{10}4s^1$ vì phân lớp d bán bão hoà (d⁵) hoặc bão hoà (d¹⁰) bền hơn.",
   r"<b>Electron lớp ngoài cùng</b> quyết định tính chất: 1, 2, 3 electron → thường là <b>kim loại</b> (trừ H, He, B); 5, 6, 7 electron → thường là <b>phi kim</b>; 8 electron (He có 2) → <b>khí hiếm</b>; 4 electron → kim loại hoặc phi kim.",
  ], S(420, 180,
      T(210, 18, "Thứ tự năng lượng: 1s 2s 2p 3s 3p 4s 3d 4p 5s ...", "t sm a"),
      T(10, 58, "O (Z = 8)", "t sm b", "start"),
      obox(110, 40, [2]), obox(140, 40, [2]), obox(170, 40, [2, 1, 1]),
      T(120, 76, "1s", "t sm"), T(150, 76, "2s", "t sm"), T(200, 76, "2p", "t sm"),
      T(245, 52, "1s²2s²2p⁴", "t sm", "start"), T(245, 68, "2 electron độc thân", "t sm", "start"),
      T(10, 118, "Cl (Z = 17)", "t sm b", "start"),
      obox(110, 100, [2]), obox(140, 100, [2]), obox(170, 100, [2, 2, 2]), obox(240, 100, [2]), obox(270, 100, [2, 2, 1]),
      T(120, 136, "1s", "t sm"), T(150, 136, "2s", "t sm"), T(200, 136, "2p", "t sm"), T(250, 136, "3s", "t sm"), T(300, 136, "3p", "t sm"),
      T(110, 162, "1s²2s²2p⁶3s²3p⁵ – 1 electron độc thân, 7 e lớp ngoài cùng", "t sm", "start"),
      cap="Biểu diễn electron trong ô orbital của O và Cl"),
  [(r"Viết cấu hình electron, xác định tính chất nguyên tố", r"Điền electron theo thứ tự mức năng lượng, sắp xếp lại theo lớp; đếm electron lớp ngoài cùng để dự đoán kim loại/phi kim/khí hiếm.",
    [(r"Viết cấu hình electron của K ($Z = 19$) và S ($Z = 16$). Chúng là kim loại hay phi kim?", [
      r"K: $1s^22s^22p^63s^23p^64s^1$ → 1 electron lớp ngoài cùng → kim loại.",
      r"S: $1s^22s^22p^63s^23p^4$ → 6 electron lớp ngoài cùng → phi kim.",
      r"Vậy K là kim loại, S là phi kim."]),
     (r"Viết cấu hình electron của Fe ($Z = 26$) và cho biết số electron lớp ngoài cùng.", [
      r"Điền theo mức năng lượng: $1s^22s^22p^63s^23p^64s^23d^6$.",
      r"Sắp xếp theo lớp: $1s^22s^22p^63s^23p^63d^64s^2$, viết gọn $[\mathrm{Ar}]3d^64s^2$.",
      r"Lớp ngoài cùng là lớp 4 có 2 electron (4s²).",
      r"Vậy Fe có cấu hình $[\mathrm{Ar}]3d^64s^2$, 2 electron lớp ngoài cùng (kim loại)."])]),
   (r"Đếm số electron độc thân", r"Vẽ ô orbital của phân lớp ngoài cùng chưa bão hoà theo quy tắc Hund: điền mỗi ô 1 electron trước, rồi mới ghép đôi.",
    [(r"Nguyên tử N ($Z = 7$) có bao nhiêu electron độc thân?", [
      r"Cấu hình: $1s^22s^22p^3$.",
      r"Phân lớp 2p có 3 ô; 3 electron điền mỗi ô 1 electron cùng chiều (quy tắc Hund).",
      r"Vậy N có 3 electron độc thân."])]),
  ]),
 ]),
]

# ───────────────────────────── CHƯƠNG 2 ─────────────────────────────
G10 += [
CH(r"Chương 2. Bảng tuần hoàn các nguyên tố hoá học và định luật tuần hoàn", [
  r"Bảng tuần hoàn xếp nguyên tố theo chiều tăng dần điện tích hạt nhân; cùng số lớp electron → cùng chu kì; cùng số electron hoá trị → cùng cột (nhóm).",
  r"Trong chu kì (trái → phải): bán kính giảm, độ âm điện tăng, tính kim loại giảm, tính phi kim tăng; trong nhóm A (trên → dưới): ngược lại.",
  r"Định luật tuần hoàn: tính chất của nguyên tố và đơn chất, thành phần và tính chất của hợp chất biến đổi tuần hoàn theo chiều tăng của điện tích hạt nhân.",
 ], [
 U(r"Bài 6. Cấu tạo của bảng tuần hoàn các nguyên tố hoá học", [
   r"Năm 1869, D. I. Mendeleev công bố bảng tuần hoàn đầu tiên. Bảng hiện đại có 118 nguyên tố, sắp xếp theo 3 nguyên tắc: (1) theo chiều <b>tăng dần điện tích hạt nhân</b>; (2) các nguyên tố có <b>cùng số lớp electron</b> xếp thành một hàng; (3) các nguyên tố có <b>cùng số electron hoá trị</b> xếp thành một cột.",
   r"<b>Ô nguyên tố</b> cho biết: số hiệu nguyên tử $Z$ (= số thứ tự ô), kí hiệu, tên, nguyên tử khối trung bình, độ âm điện, cấu hình electron…",
   r"<b>Chu kì</b>: dãy nguyên tố có cùng số lớp electron; số thứ tự chu kì = số lớp electron. Có 7 chu kì: chu kì 1 (2 nguyên tố), 2 và 3 (8 nguyên tố) là chu kì nhỏ; chu kì 4, 5 (18), 6, 7 (32) là chu kì lớn.",
   r"<b>Nhóm</b>: các nguyên tố có cấu hình electron hoá trị tương tự nên tính chất hoá học gần giống nhau. Bảng có 18 cột: <b>8 nhóm A</b> (IA → VIIIA, gồm nguyên tố s và p; số thứ tự nhóm = số electron lớp ngoài cùng) và <b>8 nhóm B</b> (IIIB → IIB, gồm nguyên tố d và f; nhóm VIIIB có 3 cột).",
   r"Xác định nhóm B với cấu hình $(n-1)d^a ns^b$: nếu $a + b = 3 \to 7$ thì thuộc nhóm $(a+b)$B; $a + b = 8, 9, 10$ → nhóm VIIIB; $a + b = 11$ → IB; $a + b = 12$ → IIB. Nguyên tố s, p, d, f là nguyên tố có electron cuối cùng điền vào phân lớp s, p, d, f.",
  ], S(420, 200, ptable(30, 22),
      T(170, 50, "khối d (nhóm B)", "t sm it"), T(80, 162, "họ La", "t sm", "end"), T(80, 177, "họ Ac", "t sm", "end"),
      R(40, 186, 14, 10, "s thin f1"), T(58, 195, "khối s", "t sm", "start"), R(120, 186, 14, 10, "s thin f2"), T(138, 195, "khối p", "t sm", "start"),
      R(200, 186, 14, 10, "s thin"), T(218, 195, "khối d", "t sm", "start"), R(280, 186, 14, 10, "s d"), T(298, 195, "khối f", "t sm", "start"),
      cap="Sơ đồ bảng tuần hoàn: 7 chu kì, 18 cột, các khối s, p, d, f"),
  [(r"Xác định vị trí nguyên tố từ số hiệu nguyên tử", r"Viết cấu hình electron: số ô = $Z$; số lớp electron = số chu kì; nguyên tố s, p: số electron lớp ngoài cùng = số nhóm A; nguyên tố d: dùng $a + b$.",
    [(r"Xác định vị trí của S ($Z = 16$) và Ca ($Z = 20$) trong bảng tuần hoàn.", [
      r"S: $1s^22s^22p^63s^23p^4$ → ô 16, 3 lớp → chu kì 3; electron cuối vào phân lớp p, 6 electron lớp ngoài cùng → nhóm VIA.",
      r"Ca: $1s^22s^22p^63s^23p^64s^2$ → ô 20, chu kì 4; nguyên tố s, 2 electron lớp ngoài cùng → nhóm IIA.",
      r"Vậy S ở ô 16, chu kì 3, nhóm VIA; Ca ở ô 20, chu kì 4, nhóm IIA."]),
     (r"Xác định vị trí của Fe ($Z = 26$).", [
      r"Cấu hình: $[\mathrm{Ar}]3d^64s^2$ → 4 lớp electron → chu kì 4.",
      r"Electron cuối điền vào 3d → nguyên tố d, nhóm B; $a + b = 6 + 2 = 8$ → nhóm VIIIB.",
      r"Vậy Fe ở ô 26, chu kì 4, nhóm VIIIB."])]),
   (r"Từ vị trí suy ra cấu hình electron", r"Chu kì cho số lớp; nhóm A cho số electron lớp ngoài cùng $ns^anp^b$ ($a + b$ = số nhóm).",
    [(r"Nguyên tố X ở chu kì 3, nhóm VIIA. Viết cấu hình electron và tìm $Z$.", [
      r"Chu kì 3 → 3 lớp electron; nhóm VIIA → lớp ngoài cùng $3s^23p^5$.",
      r"Cấu hình: $1s^22s^22p^63s^23p^5$ → tổng 17 electron.",
      r"Vậy $Z = 17$, X là chlorine."])]),
  ]),
 U(r"Bài 7. Xu hướng biến đổi tính chất của nguyên tử: bán kính, độ âm điện, tính kim loại – phi kim", [
   r"<b>Bán kính nguyên tử</b>: trong một chu kì, theo chiều tăng $Z$, số lớp electron không đổi nhưng điện tích hạt nhân tăng → lực hút electron mạnh hơn → <b>bán kính giảm</b>. Trong một nhóm A, từ trên xuống số lớp electron tăng → <b>bán kính tăng</b>.",
   r"<b>Độ âm điện</b> ($\chi$) đặc trưng cho khả năng hút electron liên kết của nguyên tử trong phân tử (thang Pauling). Trong chu kì: độ âm điện <b>tăng</b>; trong nhóm A: <b>giảm</b>. Fluorine có độ âm điện lớn nhất (3,98), tiếp theo là O (3,44), Cl (3,16), N (3,04).",
   r"<b>Tính kim loại</b>: khả năng nhường electron; <b>tính phi kim</b>: khả năng nhận electron. Trong chu kì: tính kim loại giảm, tính phi kim tăng. Trong nhóm A: tính kim loại tăng, tính phi kim giảm.",
   r"Tóm tắt: góc dưới bên trái bảng (Cs, Fr) có tính kim loại mạnh nhất; góc trên bên phải (F) có tính phi kim mạnh nhất (không xét khí hiếm). Bán kính càng nhỏ, độ âm điện càng lớn thì tính phi kim càng mạnh.",
  ], S(420, 178, bars(40, 150, 360, 110, [0.93, 1.31, 1.61, 1.90, 2.19, 2.58, 3.16], ["Na", "Mg", "Al", "Si", "P", "S", "Cl"], vmax=3.5),
      T(46, 30, "χ (Pauling)", "t sm", "start"),
      Ar(150, 20, 390, 20, "s a"), T(270, 14, "độ âm điện tăng, bán kính giảm", "t sm a"),
      cap="Độ âm điện các nguyên tố chu kì 3 tăng dần từ trái sang phải"),
  [(r"So sánh bán kính, độ âm điện, tính kim loại – phi kim", r"Xác định vị trí các nguyên tố; so sánh trong cùng chu kì hoặc cùng nhóm, dùng nguyên tố trung gian nếu cần.",
    [(r"Sắp xếp các nguyên tử Na, Mg, Al, K theo chiều bán kính tăng dần.", [
      r"Na, Mg, Al cùng chu kì 3 (Z = 11, 12, 13): bán kính giảm theo $Z$ → $r_{\mathrm{Al}} < r_{\mathrm{Mg}} < r_{\mathrm{Na}}$.",
      r"Na và K cùng nhóm IA, K ở chu kì 4 dưới Na → $r_{\mathrm{Na}} < r_{\mathrm{K}}$.",
      r"Vậy thứ tự bán kính tăng: Al < Mg < Na < K."]),
     (r"So sánh tính phi kim của O, S, F.", [
      r"O và F cùng chu kì 2, F đứng sau → phi kim F > O.",
      r"O và S cùng nhóm VIA, O ở trên → phi kim O > S.",
      r"Vậy tính phi kim tăng dần: S < O < F."])]),
  ]),
 U(r"Bài 7 (tiếp). Xu hướng biến đổi thành phần và tính chất của oxide, hydroxide", [
   r"Hoá trị cao nhất với oxygen của nguyên tố nhóm A bằng số thứ tự nhóm: công thức oxide cao nhất lần lượt $\mathrm{R_2O}$, $\mathrm{RO}$, $\mathrm{R_2O_3}$, $\mathrm{RO_2}$, $\mathrm{R_2O_5}$, $\mathrm{RO_3}$, $\mathrm{R_2O_7}$ (nhóm IA → VIIA). Hoá trị với hydrogen của phi kim = 8 − số nhóm: $\mathrm{RH_4}$, $\mathrm{RH_3}$, $\mathrm{RH_2}$, $\mathrm{RH}$.",
   r"Trong chu kì 3: $\mathrm{Na_2O}$, $\mathrm{MgO}$ là oxide base; $\mathrm{Al_2O_3}$ lưỡng tính; $\mathrm{SiO_2}$, $\mathrm{P_2O_5}$, $\mathrm{SO_3}$, $\mathrm{Cl_2O_7}$ là oxide acid. Hydroxide tương ứng: NaOH (base mạnh), $\mathrm{Mg(OH)_2}$ (base yếu), $\mathrm{Al(OH)_3}$ (lưỡng tính), $\mathrm{H_2SiO_3}$ (acid rất yếu), $\mathrm{H_3PO_4}$ (acid trung bình), $\mathrm{H_2SO_4}$ (acid mạnh), $\mathrm{HClO_4}$ (acid rất mạnh).",
   r"Quy luật: trong một chu kì, theo chiều tăng $Z$, <b>tính base</b> của oxide và hydroxide <b>giảm</b>, <b>tính acid tăng</b>. Trong một nhóm A, từ trên xuống, tính base tăng, tính acid giảm (ví dụ LiOH < NaOH < KOH).",
   r"Lưu ý: oxide/hydroxide lưỡng tính vừa tác dụng với acid vừa tác dụng với base mạnh, ví dụ $\mathrm{Al(OH)_3 + 3HCl \rightarrow AlCl_3 + 3H_2O}$ và $\mathrm{Al(OH)_3 + NaOH \rightarrow NaAlO_2 + 2H_2O}$.",
  ], S(420, 160,
      table(4, 10, [["Nhóm", "IA", "IIA", "IIIA", "IVA", "VA", "VIA", "VIIA"],
                    ["Oxide", "Na₂O", "MgO", "Al₂O₃", "SiO₂", "P₂O₅", "SO₃", "Cl₂O₇"],
                    ["Hydroxide", "NaOH", "Mg(OH)₂", "Al(OH)₃", "H₂SiO₃", "H₃PO₄", "H₂SO₄", "HClO₄"]], [70] + [49] * 7, 26),
      Ar(80, 108, 412, 108, "s a"), T(246, 126, "tính base giảm dần — tính acid tăng dần", "t sm a"),
      T(246, 148, "Al₂O₃ và Al(OH)₃ có tính lưỡng tính", "t sm"),
      cap="Oxide cao nhất và hydroxide của các nguyên tố chu kì 3"),
  [(r"Viết công thức và so sánh tính acid – base", r"Số nhóm A → hoá trị cao nhất → công thức oxide, hydroxide; so sánh theo quy luật chu kì, nhóm.",
    [(r"Sắp xếp các acid $\mathrm{H_2SO_4}$, $\mathrm{H_3PO_4}$, $\mathrm{HClO_4}$, $\mathrm{H_2SiO_3}$ theo chiều tính acid tăng dần.", [
      r"Si, P, S, Cl cùng chu kì 3 với $Z$ = 14, 15, 16, 17.",
      r"Trong chu kì, tính acid của hydroxide cao nhất tăng theo chiều tăng $Z$.",
      r"Vậy $\mathrm{H_2SiO_3 < H_3PO_4 < H_2SO_4 < HClO_4}$."])]),
   (r"Tìm nguyên tố từ phần trăm khối lượng", r"Từ nhóm suy ra công thức oxide cao nhất hoặc hợp chất với hydrogen; lập phương trình theo % khối lượng để tìm nguyên tử khối.",
    [(r"Nguyên tố R thuộc nhóm VIA; trong hợp chất khí với hydrogen, H chiếm 5,88% khối lượng. Xác định R.", [
      r"Nhóm VIA → hoá trị với H là $8 - 6 = 2$ → công thức $\mathrm{RH_2}$.",
      r"$\dfrac{2}{R + 2} = 0{,}0588 \Rightarrow R + 2 \approx 34 \Rightarrow R = 32$.",
      r"Vậy R là sulfur (S), hợp chất là $\mathrm{H_2S}$, oxide cao nhất $\mathrm{SO_3}$."]),
     (r"Oxide cao nhất của nguyên tố X (nhóm VA) chứa 56,34% oxygen về khối lượng. Tìm X.", [
      r"Nhóm VA → oxide cao nhất $\mathrm{X_2O_5}$.",
      r"$\dfrac{80}{2X + 80} = 0{,}5634 \Rightarrow 2X + 80 \approx 142 \Rightarrow X = 31$.",
      r"Vậy X là phosphorus (P), oxide là $\mathrm{P_2O_5}$."])]),
  ]),
 U(r"Bài 8. Định luật tuần hoàn. Ý nghĩa của bảng tuần hoàn", [
   r"<b>Định luật tuần hoàn</b>: tính chất của các nguyên tố và đơn chất cũng như thành phần và tính chất của các hợp chất tạo nên từ các nguyên tố đó biến đổi <b>tuần hoàn</b> theo chiều tăng của điện tích hạt nhân nguyên tử.",
   r"Nguyên nhân: cấu hình electron lớp ngoài cùng của nguyên tử các nguyên tố được lặp lại sau mỗi chu kì → tính chất lặp lại.",
   r"<b>Mối quan hệ</b> vị trí ↔ cấu tạo ↔ tính chất: biết vị trí (ô, chu kì, nhóm) suy ra cấu tạo nguyên tử ($Z$, số lớp, số electron lớp ngoài cùng) và tính chất (kim loại hay phi kim, hoá trị cao nhất, công thức oxide, hydroxide và tính acid – base); ngược lại, biết cấu tạo suy ra vị trí.",
   r"<b>Ý nghĩa</b>: bảng tuần hoàn là công cụ để học và dự đoán tính chất chất; Mendeleev từng để trống ô và dự đoán đúng tính chất của các nguyên tố chưa biết (gallium, germanium); giúp định hướng tìm vật liệu mới (bán dẫn ở ranh giới kim loại – phi kim, chất xúc tác từ nguyên tố d…).",
  ], S(420, 170,
      box(130, 8, 160, 40, ["Vị trí trong bảng", "(ô, chu kì, nhóm)"], "s f2"),
      box(5, 112, 170, 44, ["Cấu tạo nguyên tử", "(Z, số lớp e, e hoá trị)"]),
      box(245, 112, 170, 44, ["Tính chất", "(KL/PK, oxide, hydroxide)"]),
      Ar(150, 50, 100, 110), Ar(100, 110, 150, 50), Ar(270, 50, 320, 110), Ar(320, 110, 270, 50),
      Ar(178, 134, 242, 134), Ar(242, 134, 178, 134),
      cap="Quan hệ giữa vị trí, cấu tạo nguyên tử và tính chất"),
  [(r"Từ vị trí suy ra cấu tạo và tính chất", r"Chu kì → số lớp electron; nhóm A → số electron lớp ngoài cùng, hoá trị cao nhất; từ đó suy ra kim loại/phi kim, công thức oxide, hydroxide.",
    [(r"Nguyên tố X ở ô 12, chu kì 3, nhóm IIA. Nêu cấu tạo nguyên tử và tính chất cơ bản của X.", [
      r"$Z = 12$: 12 proton, 12 electron; cấu hình $1s^22s^22p^63s^2$; 3 lớp electron, 2 electron lớp ngoài cùng.",
      r"2 electron lớp ngoài cùng → kim loại (magnesium), hoá trị cao nhất II.",
      r"Oxide cao nhất MgO là oxide base; hydroxide $\mathrm{Mg(OH)_2}$ là base.",
      r"Vậy X là kim loại Mg, có oxide MgO và hydroxide $\mathrm{Mg(OH)_2}$ mang tính base."])]),
   (r"So sánh tính chất với các nguyên tố lân cận", r"So sánh với nguyên tố đứng trước, sau (cùng chu kì) và trên, dưới (cùng nhóm).",
    [(r"So sánh tính kim loại của Mg với Na (cùng chu kì) và với Ca (cùng nhóm).", [
      r"Na và Mg cùng chu kì 3, Na đứng trước → tính kim loại Na > Mg.",
      r"Mg và Ca cùng nhóm IIA, Ca ở dưới → tính kim loại Ca > Mg.",
      r"Vậy Mg có tính kim loại yếu hơn cả Na và Ca."])]),
  ]),
 ]),
]

# ───────────────────────────── CHƯƠNG 3 ─────────────────────────────
G10 += [
CH(r"Chương 3. Liên kết hoá học", [
  r"Quy tắc octet: nguyên tử có xu hướng đạt 8 electron lớp ngoài cùng (giống khí hiếm) bằng cách nhường, nhận hoặc góp chung electron.",
  r"Hiệu độ âm điện $\Delta\chi$: $< 0{,}4$ cộng hoá trị không phân cực; $0{,}4 \le \Delta\chi < 1{,}7$ cộng hoá trị phân cực; $\ge 1{,}7$ liên kết ion.",
  r"Liên kết hydrogen và tương tác van der Waals là lực hút yếu giữa các phân tử, ảnh hưởng đến nhiệt độ sôi, độ tan.",
 ], [
 U(r"Bài 10. Quy tắc octet", [
   r"<b>Liên kết hoá học</b> là sự kết hợp giữa các nguyên tử tạo thành phân tử hay tinh thể bền vững hơn.",
   r"Khí hiếm (trừ He có 2 electron) có 8 electron lớp ngoài cùng nên rất bền, hầu như không tham gia phản ứng. <b>Quy tắc octet</b>: khi tạo liên kết, nguyên tử các nguyên tố có xu hướng nhường, nhận hoặc góp chung electron để đạt cấu hình bền của khí hiếm gần nhất (8 electron lớp ngoài cùng, hoặc 2 electron với H, Li…).",
   r"Kim loại (ít electron lớp ngoài) có xu hướng <b>nhường</b> electron tạo ion dương (cation): $\mathrm{Na \rightarrow Na^+ + 1e}$, $\mathrm{Mg \rightarrow Mg^{2+} + 2e}$, $\mathrm{Al \rightarrow Al^{3+} + 3e}$.",
   r"Phi kim (nhiều electron lớp ngoài) có xu hướng <b>nhận</b> electron tạo ion âm (anion): $\mathrm{Cl + 1e \rightarrow Cl^-}$, $\mathrm{O + 2e \rightarrow O^{2-}}$; hoặc <b>góp chung</b> electron với phi kim khác.",
   r"Lưu ý: quy tắc octet có ngoại lệ, ví dụ $\mathrm{BF_3}$ (B chỉ có 6 electron), $\mathrm{PCl_5}$ (P có 10 electron), NO (số electron lẻ).",
  ], S(420, 180,
      atom(70, 45, [2, 8, 1], "+11", 18, 10), Ar(122, 45, 172, 45), T(147, 38, "− 1e", "t sm a"), atom(225, 45, [2, 8], "+11", 18, 10),
      T(275, 40, "Na⁺: 2, 8", "t sm b", "start"), T(275, 58, "giống khí hiếm Ne", "t sm", "start"),
      atom(70, 135, [2, 8, 7], "+17", 18, 10), Ar(122, 135, 172, 135), T(147, 128, "+ 1e", "t sm a"), atom(225, 135, [2, 8, 8], "+17", 18, 10),
      T(275, 130, "Cl⁻: 2, 8, 8", "t sm b", "start"), T(275, 148, "giống khí hiếm Ar", "t sm", "start"),
      cap="Nguyên tử Na nhường 1 electron, Cl nhận 1 electron để đạt octet"),
  [(r"Biểu diễn sự tạo thành ion theo quy tắc octet", r"Viết cấu hình nguyên tử; kim loại nhường hết electron lớp ngoài cùng, phi kim nhận thêm cho đủ 8; so sánh với khí hiếm gần nhất.",
    [(r"Biểu diễn sự tạo thành ion từ Mg ($Z = 12$) và O ($Z = 8$). Các ion có cấu hình giống khí hiếm nào?", [
      r"Mg: $1s^22s^22p^63s^2$ có 2 electron lớp ngoài cùng → $\mathrm{Mg \rightarrow Mg^{2+} + 2e}$; $\mathrm{Mg^{2+}}$: $1s^22s^22p^6$.",
      r"O: $1s^22s^22p^4$ có 6 electron lớp ngoài cùng → $\mathrm{O + 2e \rightarrow O^{2-}}$; $\mathrm{O^{2-}}$: $1s^22s^22p^6$.",
      r"Cả hai ion đều có 10 electron, cấu hình $1s^22s^22p^6$ của neon.",
      r"Vậy $\mathrm{Mg^{2+}}$ và $\mathrm{O^{2-}}$ đều có cấu hình bền giống khí hiếm Ne."])]),
  ]),
 U(r"Bài 11. Liên kết ion", [
   r"<b>Ion</b> là nguyên tử hay nhóm nguyên tử mang điện. Ion đơn nguyên tử: $\mathrm{Na^+}$, $\mathrm{Ca^{2+}}$, $\mathrm{Cl^-}$, $\mathrm{S^{2-}}$; ion đa nguyên tử: $\mathrm{NH_4^+}$, $\mathrm{OH^-}$, $\mathrm{NO_3^-}$, $\mathrm{SO_4^{2-}}$, $\mathrm{CO_3^{2-}}$, $\mathrm{PO_4^{3-}}$.",
   r"<b>Liên kết ion</b> là liên kết được hình thành bởi <b>lực hút tĩnh điện</b> giữa các ion mang điện tích trái dấu; thường tạo thành giữa kim loại điển hình và phi kim điển hình. Ví dụ: $\mathrm{2Na + Cl_2 \rightarrow 2NaCl}$ – mỗi Na nhường 1 electron cho Cl.",
   r"<b>Tinh thể ion</b>: các ion sắp xếp luân phiên đều đặn trong không gian. Trong tinh thể NaCl, mỗi ion $\mathrm{Na^+}$ được bao quanh bởi 6 ion $\mathrm{Cl^-}$ và ngược lại.",
   r"<b>Tính chất hợp chất ion</b>: ở điều kiện thường là chất rắn, khá rắn nhưng giòn; nhiệt độ nóng chảy, nhiệt độ sôi cao (NaCl nóng chảy ở 801 °C); nhiều chất tan tốt trong nước; dẫn điện khi nóng chảy hoặc khi tan trong nước, ở thể rắn không dẫn điện.",
  ], S(420, 172,
      "".join(L(30 + i * 38, 25, 30 + i * 38, 139, "s thin") + L(30, 25 + i * 38, 144, 25 + i * 38, "s thin") for i in range(4)),
      "".join((C(30 + i * 38, 25 + j * 38, 14, "s f2") + T(30 + i * 38, 29 + j * 38, "−", "t sm b")) if (i + j) % 2 == 0 else
              (C(30 + i * 38, 25 + j * 38, 9, "s f1") + T(30 + i * 38, 29 + j * 38, "+", "t sm b")) for i in range(4) for j in range(4)),
      T(185, 40, "Na → Na⁺ + 1e", "t sm", "start"), T(185, 62, "Cl + 1e → Cl⁻", "t sm", "start"),
      T(185, 84, "Na⁺ + Cl⁻ → NaCl", "t sm b", "start"),
      T(185, 112, "Mỗi ion Na⁺ được bao quanh", "t sm", "start"), T(185, 128, "bởi 6 ion Cl⁻ (và ngược lại)", "t sm", "start"),
      C(40, 160, 5, "s f1"), T(50, 164, "Na⁺", "t sm", "start"), C(100, 160, 7, "s f2"), T(112, 164, "Cl⁻", "t sm", "start"),
      cap="Mô hình một lớp tinh thể NaCl và sự hình thành liên kết ion"),
  [(r"Mô tả sự hình thành liên kết ion", r"Viết quá trình nhường electron của kim loại, nhận electron của phi kim; cân bằng số electron cho – nhận; các ion hút nhau tạo hợp chất.",
    [(r"Mô tả sự hình thành liên kết trong phân tử $\mathrm{Na_2O}$.", [
      r"Mỗi nguyên tử Na nhường 1 electron: $\mathrm{Na \rightarrow Na^+ + 1e}$.",
      r"Nguyên tử O nhận 2 electron: $\mathrm{O + 2e \rightarrow O^{2-}}$.",
      r"Để cân bằng electron cần 2 nguyên tử Na cho 1 nguyên tử O: $\mathrm{2Na^+ + O^{2-} \rightarrow Na_2O}$.",
      r"Vậy $\mathrm{Na_2O}$ được tạo bởi lực hút tĩnh điện giữa 2 ion $\mathrm{Na^+}$ và 1 ion $\mathrm{O^{2-}}$ (liên kết ion)."]),
     (r"Viết công thức hợp chất ion tạo bởi $\mathrm{Ca^{2+}}$ với $\mathrm{Cl^-}$ và với $\mathrm{PO_4^{3-}}$.", [
      r"Tổng điện tích phải bằng 0.",
      r"$\mathrm{Ca^{2+}}$ và $\mathrm{Cl^-}$: cần 1 Ca, 2 Cl → $\mathrm{CaCl_2}$.",
      r"$\mathrm{Ca^{2+}}$ và $\mathrm{PO_4^{3-}}$: $3 \cdot (+2) + 2 \cdot (-3) = 0$ → $\mathrm{Ca_3(PO_4)_2}$.",
      r"Vậy các hợp chất là $\mathrm{CaCl_2}$ và $\mathrm{Ca_3(PO_4)_2}$."])]),
  ]),
 U(r"Bài 12. Liên kết cộng hoá trị: sự hình thành, công thức Lewis", [
   r"<b>Liên kết cộng hoá trị</b> là liên kết được tạo nên giữa hai nguyên tử bằng một hay nhiều <b>cặp electron dùng chung</b>; thường gặp giữa các nguyên tử phi kim. Mỗi cặp electron chung biểu diễn bằng một gạch nối.",
   r"<b>Liên kết đơn</b> (1 cặp chung, “–”): $\mathrm{H{-}H}$, $\mathrm{H{-}Cl}$; <b>liên kết đôi</b> (2 cặp, “=”): $\mathrm{O{=}O}$, $\mathrm{O{=}C{=}O}$; <b>liên kết ba</b> (3 cặp, “≡”): $\mathrm{N{\equiv}N}$.",
   r"<b>Công thức Lewis</b> biểu diễn cả cặp electron liên kết và cặp electron chưa liên kết (dấu chấm). Cách viết: (1) tính tổng số electron hoá trị; (2) vẽ khung (nguyên tử có độ âm điện nhỏ hơn thường ở giữa, H luôn ở ngoài); (3) điền electron để các nguyên tử ngoài đủ octet; (4) nếu nguyên tử trung tâm thiếu electron thì chuyển cặp chưa liên kết thành liên kết đôi/ba.",
   r"<b>Liên kết cho – nhận</b>: cặp electron chung chỉ do một nguyên tử đóng góp, biểu diễn bằng mũi tên “→” từ nguyên tử cho sang nguyên tử nhận. Ví dụ: $\mathrm{NH_3 + H^+ \rightarrow NH_4^+}$, N dùng cặp electron chưa liên kết cho $\mathrm{H^+}$.",
   r"Công thức cấu tạo chỉ giữ các gạch liên kết, bỏ cặp electron chưa liên kết: $\mathrm{H{-}O{-}H}$, $\mathrm{H{-}N(H){-}H}$, $\mathrm{CH_4}$ có 4 liên kết đơn C–H.",
  ], S(420, 130,
      T(25, 65, "H", "t b"), L(34, 60, 51, 60), T(60, 65, "O", "t b"), L(69, 60, 86, 60), T(95, 65, "H", "t b"),
      C(56, 44, 1.8, "dot"), C(64, 44, 1.8, "dot"), C(56, 76, 1.8, "dot"), C(64, 76, 1.8, "dot"),
      T(170, 65, "O", "t b"), L(179, 57, 201, 57), L(179, 63, 201, 63), T(210, 65, "C", "t b"), L(219, 57, 241, 57), L(219, 63, 241, 63), T(250, 65, "O", "t b"),
      C(166, 44, 1.8, "dot"), C(174, 44, 1.8, "dot"), C(166, 76, 1.8, "dot"), C(174, 76, 1.8, "dot"),
      C(246, 44, 1.8, "dot"), C(254, 44, 1.8, "dot"), C(246, 76, 1.8, "dot"), C(254, 76, 1.8, "dot"),
      T(330, 65, "N", "t b"), L(339, 55, 361, 55), L(339, 60, 361, 60), L(339, 65, 361, 65), T(370, 65, "N", "t b"),
      C(318, 56, 1.8, "dot"), C(318, 64, 1.8, "dot"), C(382, 56, 1.8, "dot"), C(382, 64, 1.8, "dot"),
      T(60, 102, "H₂O: 2 liên kết đơn", "t sm"), T(210, 102, "CO₂: 2 liên kết đôi", "t sm"), T(350, 102, "N₂: liên kết ba", "t sm"),
      T(210, 124, "dấu chấm: cặp electron chưa liên kết; gạch nối: cặp electron chung", "t sm it"),
      cap="Công thức Lewis của H₂O, CO₂ và N₂"),
  [(r"Viết công thức Lewis, công thức cấu tạo", r"Đếm tổng electron hoá trị → vẽ khung → điền electron cho nguyên tử ngoài → kiểm tra octet nguyên tử trung tâm, tạo liên kết bội nếu thiếu.",
    [(r"Viết công thức Lewis và công thức cấu tạo của $\mathrm{NH_3}$.", [
      r"Tổng electron hoá trị: N có 5, mỗi H có 1 → $5 + 3 = 8$ electron (4 cặp).",
      r"N ở giữa, nối với 3 nguyên tử H bằng 3 liên kết đơn (dùng 3 cặp).",
      r"Cặp còn lại là cặp electron chưa liên kết trên N; N có đủ 8 electron, mỗi H có 2 electron.",
      r"Vậy công thức cấu tạo là N liên kết đơn với 3 H, trên N còn 1 cặp electron chưa liên kết (công thức Lewis)."]),
     (r"Giải thích vì sao phân tử $\mathrm{N_2}$ có liên kết ba.", [
      r"Mỗi N có 5 electron lớp ngoài cùng, cần thêm 3 electron để đạt octet.",
      r"Hai nguyên tử N mỗi bên góp 3 electron tạo 3 cặp electron chung.",
      r"Mỗi N còn 1 cặp electron chưa liên kết, có đủ $6 + 2 = 8$ electron.",
      r"Vậy giữa hai nguyên tử N có liên kết ba $\mathrm{N{\equiv}N}$ rất bền."])]),
  ]),
 U(r"Bài 12 (tiếp). Độ phân cực, liên kết σ, π và năng lượng liên kết", [
   r"Dựa vào <b>hiệu độ âm điện</b> $\Delta\chi$ (thang Pauling): $0 \le \Delta\chi < 0{,}4$ → liên kết cộng hoá trị <b>không phân cực</b> (cặp electron chung nằm giữa: $\mathrm{H_2}$, $\mathrm{Cl_2}$, $\mathrm{CH_4}$); $0{,}4 \le \Delta\chi < 1{,}7$ → cộng hoá trị <b>phân cực</b> (cặp electron lệch về nguyên tử có độ âm điện lớn hơn: HCl, $\mathrm{H_2O}$); $\Delta\chi \ge 1{,}7$ → <b>liên kết ion</b> (NaCl, KF). Đây là cách phân loại gần đúng.",
   r"<b>Liên kết σ</b> (sigma) hình thành do sự xen phủ <b>trục</b> giữa hai orbital (vùng xen phủ nằm trên trục nối hai hạt nhân), bền. <b>Liên kết π</b> (pi) do sự xen phủ <b>bên</b> của hai orbital p song song, kém bền hơn σ.",
   r"Liên kết đơn gồm 1σ; liên kết đôi gồm 1σ + 1π; liên kết ba gồm 1σ + 2π. Ví dụ $\mathrm{C_2H_4}$ có 5σ, 1π; $\mathrm{C_2H_2}$ có 3σ, 2π.",
   r"<b>Năng lượng liên kết</b> $E_b$ (kJ/mol) là năng lượng cần để phá vỡ 1 mol liên kết ở thể khí thành nguyên tử. $E_b$ càng lớn liên kết càng bền: H–F 565, H–Cl 432, H–Br 366, H–I 298 kJ/mol → độ bền HF > HCl > HBr > HI.",
  ], S(420, 186,
      R(20, 40, 120, 30, "s f2"), R(140, 40, 140, 30, "s f1"), R(280, 40, 120, 30, "s"),
      T(80, 60, "CHT không cực", "t sm"), T(210, 60, "CHT phân cực", "t sm"), T(340, 60, "liên kết ion", "t sm"),
      T(20, 32, "0", "t sm"), T(140, 32, "0,4", "t sm"), T(280, 32, "1,7", "t sm"), T(210, 18, "hiệu độ âm điện Δχ", "t sm a"),
      T(80, 90, "H₂, Cl₂, CH₄", "t sm it"), T(210, 90, "HCl, H₂O, NH₃", "t sm it"), T(340, 90, "NaCl, MgO, KF", "t sm it"),
      E(92, 138, 30, 11, "s f2"), E(138, 138, 30, 11, "s f2"), L(50, 138, 180, 138, "s d"), D(92, 138), D(138, 138),
      T(115, 180, "σ: xen phủ trục", "t sm"),
      E(285, 125, 8, 15, "s f2"), E(285, 151, 8, 15, "s f2"), E(305, 125, 8, 15, "s f2"), E(305, 151, 8, 15, "s f2"),
      L(265, 138, 325, 138, "s d"), D(285, 138), D(305, 138), T(295, 180, "π: xen phủ bên", "t sm"),
      cap="Phân loại liên kết theo hiệu độ âm điện; xen phủ σ và π"),
  [(r"Xác định loại liên kết theo hiệu độ âm điện", r"Tính $\Delta\chi = |\chi_A - \chi_B|$ rồi so sánh với các mốc 0,4 và 1,7.",
    [(r"Cho độ âm điện: Na 0,93; H 2,20; C 2,55; Cl 3,16. Xác định loại liên kết trong NaCl, HCl, $\mathrm{CH_4}$, $\mathrm{Cl_2}$.", [
      r"NaCl: $\Delta\chi = 3{,}16 - 0{,}93 = 2{,}23 \ge 1{,}7$ → liên kết ion.",
      r"HCl: $\Delta\chi = 3{,}16 - 2{,}20 = 0{,}96$ → cộng hoá trị phân cực (cặp electron lệch về Cl).",
      r"$\mathrm{CH_4}$: $\Delta\chi = 2{,}55 - 2{,}20 = 0{,}35 < 0{,}4$ → cộng hoá trị không phân cực.",
      r"$\mathrm{Cl_2}$: $\Delta\chi = 0$ → cộng hoá trị không phân cực.",
      r"Vậy NaCl có liên kết ion, HCl phân cực, $\mathrm{CH_4}$ và $\mathrm{Cl_2}$ không phân cực."])]),
   (r"Đếm số liên kết σ, π", r"Viết công thức cấu tạo; mỗi liên kết đơn = 1σ, đôi = 1σ + 1π, ba = 1σ + 2π.",
    [(r"Đếm số liên kết σ và π trong $\mathrm{CO_2}$ và $\mathrm{C_2H_4}$ ($\mathrm{CH_2{=}CH_2}$).", [
      r"$\mathrm{O{=}C{=}O}$ có 2 liên kết đôi → 2σ + 2π.",
      r"$\mathrm{C_2H_4}$ có 4 liên kết đơn C–H (4σ) và 1 liên kết đôi C=C (1σ + 1π).",
      r"Vậy $\mathrm{CO_2}$ có 2σ, 2π; $\mathrm{C_2H_4}$ có 5σ, 1π."])]),
  ]),
 U(r"Bài 13. Liên kết hydrogen và tương tác van der Waals", [
   r"<b>Liên kết hydrogen</b> là liên kết yếu hình thành giữa nguyên tử H (đã liên kết với nguyên tử có độ âm điện lớn F, O, N, mang một phần điện tích dương δ+) với nguyên tử có độ âm điện lớn khác (F, O, N) còn cặp electron chưa liên kết. Ví dụ giữa các phân tử $\mathrm{H_2O}$, HF, $\mathrm{NH_3}$, $\mathrm{C_2H_5OH}$.",
   r"Ảnh hưởng: liên kết hydrogen làm tăng nhiệt độ sôi, nhiệt độ nóng chảy và độ tan trong nước. Ví dụ $\mathrm{H_2O}$ sôi ở 100 °C trong khi $\mathrm{H_2S}$ sôi ở −60 °C; HF sôi ở 19,5 °C còn HCl ở −85 °C; $\mathrm{NH_3}$, ethanol tan rất tốt trong nước. Nước đá có cấu trúc rỗng nhờ liên kết hydrogen nên nhẹ hơn nước lỏng.",
   r"<b>Tương tác van der Waals</b> là lực hút tĩnh điện yếu giữa các phân tử (do lưỡng cực tạm thời hoặc vĩnh cửu). Tương tác này tăng khi khối lượng và kích thước phân tử tăng → nhiệt độ sôi tăng: $\mathrm{F_2}$ (−188 °C) < $\mathrm{Cl_2}$ (−34 °C) < $\mathrm{Br_2}$ (59 °C) < $\mathrm{I_2}$ (184 °C).",
   r"Độ mạnh: liên kết ion, cộng hoá trị ≫ liên kết hydrogen > tương tác van der Waals.",
  ], S(440, 172,
      C(90, 70, 13, "s f2"), T(90, 74, "O", "t sm b"), L(101, 76, 113, 82, "s"), L(87, 83, 84, 92, "s"), C(118, 85, 7, "s f1"), C(83, 98, 7, "s f1"),
      C(170, 108, 13, "s f2"), T(170, 112, "O", "t sm b"), L(181, 102, 193, 96, "s"), L(173, 121, 176, 130, "s"), C(199, 93, 7, "s f1"), C(178, 136, 7, "s f1"),
      C(262, 72, 13, "s f2"), T(262, 76, "O", "t sm b"), L(273, 78, 285, 84, "s"), L(258, 85, 255, 94, "s"), C(290, 87, 7, "s f1"), C(253, 100, 7, "s f1"),
      L(124, 89, 158, 102, "s d"), L(205, 89, 249, 76, "s d"),
      T(90, 50, "δ−", "t sm a"), T(130, 104, "δ+", "t sm a"),
      T(375, 40, "Nhiệt độ sôi", "t sm b"), T(375, 62, "H₂O: 100 °C", "t sm"), T(375, 80, "H₂S: −60 °C", "t sm"),
      T(375, 102, "HF: 19,5 °C", "t sm"), T(375, 120, "HCl: −85 °C", "t sm"),
      L(30, 158, 70, 158, "s d"), T(78, 162, "liên kết hydrogen", "t sm", "start"), L(220, 158, 260, 158, "s"), T(268, 162, "liên kết O–H", "t sm", "start"),
      cap="Liên kết hydrogen giữa các phân tử nước"),
  [(r"Giải thích nhiệt độ sôi, độ tan", r"Xét chất có liên kết hydrogen hay không (H gắn với F, O, N); nếu cùng loại tương tác thì phân tử khối lớn hơn có tương tác van der Waals mạnh hơn.",
    [(r"Ethanol $\mathrm{C_2H_5OH}$ và dimethyl ether $\mathrm{CH_3OCH_3}$ có cùng phân tử khối 46. Chất nào sôi ở nhiệt độ cao hơn? Giải thích.", [
      r"Ethanol có nhóm O–H nên các phân tử tạo được liên kết hydrogen với nhau.",
      r"Dimethyl ether không có H gắn với O nên không có liên kết hydrogen giữa các phân tử.",
      r"Cần nhiều năng lượng hơn để tách các phân tử ethanol (78,3 °C so với −24 °C của ether).",
      r"Vậy ethanol có nhiệt độ sôi cao hơn do có liên kết hydrogen."]),
     (r"Giải thích vì sao nhiệt độ sôi tăng dần từ $\mathrm{F_2}$ đến $\mathrm{I_2}$.", [
      r"Các halogen là phân tử không phân cực, giữa chúng chỉ có tương tác van der Waals.",
      r"Từ $\mathrm{F_2}$ đến $\mathrm{I_2}$, khối lượng và kích thước phân tử tăng → tương tác van der Waals tăng.",
      r"Vậy nhiệt độ sôi tăng: $\mathrm{F_2 < Cl_2 < Br_2 < I_2}$."])]),
  ]),
 ]),
]

# ───────────────────────────── CHƯƠNG 4 ─────────────────────────────
G10 += [
CH(r"Chương 4. Phản ứng oxi hoá – khử", [
  r"Số oxi hoá là điện tích hình thức của nguyên tử khi giả định mọi liên kết đều là liên kết ion.",
  r"Chất khử nhường electron (số oxi hoá tăng, bị oxi hoá); chất oxi hoá nhận electron (số oxi hoá giảm, bị khử).",
  r"Cân bằng bằng phương pháp thăng bằng electron: tổng electron nhường = tổng electron nhận.",
 ], [
 U(r"Bài 15. Số oxi hoá", [
   r"<b>Số oxi hoá</b> của một nguyên tử trong phân tử là điện tích của nguyên tử đó nếu giả định cặp electron chung thuộc hẳn về nguyên tử có độ âm điện lớn hơn. Viết dấu trước, số sau, đặt phía trên kí hiệu: $\overset{+1}{\mathrm{H}}\overset{-1}{\mathrm{Cl}}$.",
   r"Quy tắc: (1) số oxi hoá của nguyên tử trong <b>đơn chất</b> bằng 0; (2) trong hợp chất, H thường là +1 (trừ hydride kim loại như NaH: −1), O thường là −2 (trừ $\mathrm{OF_2}$: +2, peroxide $\mathrm{H_2O_2}$: −1); kim loại nhóm IA, IIA, Al lần lượt là +1, +2, +3; F luôn là −1.",
   r"(3) Tổng số oxi hoá của các nguyên tử trong <b>phân tử</b> bằng 0; (4) trong <b>ion đơn nguyên tử</b>, số oxi hoá bằng điện tích ion; trong <b>ion đa nguyên tử</b>, tổng số oxi hoá bằng điện tích ion.",
   r"Ví dụ: S trong $\mathrm{H_2S}$, S, $\mathrm{SO_2}$, $\mathrm{H_2SO_4}$ lần lượt −2, 0, +4, +6; N trong $\mathrm{NH_3}$, $\mathrm{N_2}$, NO, $\mathrm{NO_2}$, $\mathrm{HNO_3}$ lần lượt −3, 0, +2, +4, +5. Số oxi hoá có thể là phân số khi tính trung bình, ví dụ Fe trong $\mathrm{Fe_3O_4}$ là $+\tfrac{8}{3}$.",
  ], S(420, 170,
      table(5, 8, [["Đối tượng", "Số oxi hoá"], ["Đơn chất", "0"], ["H trong hợp chất", "+1 (hydride KL: −1)"], ["O trong hợp chất", "−2 (trừ OF₂, peroxide)"],
                   ["KL nhóm IA / IIA / Al", "+1 / +2 / +3"], ["Tổng trong phân tử / ion", "0 / điện tích ion"]], [165, 165], 26),
      T(380, 36, "H₂SO₄", "t b"), T(380, 54, "S: +6", "t sm a"), T(380, 88, "KMnO₄", "t b"), T(380, 106, "Mn: +7", "t sm a"),
      T(380, 140, "NH₄⁺", "t b"), T(380, 158, "N: −3", "t sm a"),
      cap="Quy tắc xác định số oxi hoá và ví dụ"),
  [(r"Tính số oxi hoá của một nguyên tố", r"Gọi số oxi hoá cần tìm là $x$; áp dụng quy tắc cho các nguyên tố đã biết (H +1, O −2, KL…); cho tổng bằng 0 (phân tử) hoặc bằng điện tích (ion).",
    [(r"Tính số oxi hoá của Mn trong $\mathrm{KMnO_4}$, Cr trong $\mathrm{K_2Cr_2O_7}$ và N trong $\mathrm{NH_4^+}$.", [
      r"$\mathrm{KMnO_4}$: $(+1) + x + 4(-2) = 0 \Rightarrow x = +7$.",
      r"$\mathrm{K_2Cr_2O_7}$: $2(+1) + 2x + 7(-2) = 0 \Rightarrow 2x = 12 \Rightarrow x = +6$.",
      r"$\mathrm{NH_4^+}$: $x + 4(+1) = +1 \Rightarrow x = -3$.",
      r"Vậy Mn là +7, Cr là +6, N là −3."]),
     (r"Tính số oxi hoá của S trong $\mathrm{SO_4^{2-}}$ và của Fe trong $\mathrm{Fe_3O_4}$.", [
      r"$\mathrm{SO_4^{2-}}$: $x + 4(-2) = -2 \Rightarrow x = +6$.",
      r"$\mathrm{Fe_3O_4}$: $3x + 4(-2) = 0 \Rightarrow x = +\tfrac{8}{3}$ (giá trị trung bình; thực tế gồm 1 Fe +2 và 2 Fe +3).",
      r"Vậy S có số oxi hoá +6, Fe có số oxi hoá trung bình $+\tfrac{8}{3}$."])]),
  ]),
 U(r"Bài 15 (tiếp). Phản ứng oxi hoá – khử và cân bằng phương trình", [
   r"<b>Phản ứng oxi hoá – khử</b> là phản ứng có sự <b>thay đổi số oxi hoá</b> của một số nguyên tố, do có sự chuyển electron giữa các chất.",
   r"<b>Chất khử</b> (chất bị oxi hoá) nhường electron, số oxi hoá tăng. <b>Chất oxi hoá</b> (chất bị khử) nhận electron, số oxi hoá giảm. <b>Quá trình oxi hoá</b>: sự nhường electron; <b>quá trình khử</b>: sự nhận electron. Mẹo nhớ: “khử cho – O nhận”.",
   r"<b>Cân bằng theo phương pháp thăng bằng electron</b> (4 bước): (1) xác định số oxi hoá, tìm chất oxi hoá, chất khử; (2) viết quá trình oxi hoá, quá trình khử; (3) tìm hệ số sao cho tổng electron nhường = tổng electron nhận; (4) đặt hệ số vào phương trình, cân bằng các nguyên tố còn lại (thường kiểm tra H, O sau cùng).",
   r"<b>Ý nghĩa</b>: phản ứng oxi hoá – khử có mặt khắp nơi: đốt cháy nhiên liệu, luyện kim ($\mathrm{Fe_2O_3 + 3CO \xrightarrow{t^\circ} 2Fe + 3CO_2}$), sản xuất hoá chất ($\mathrm{4NH_3 + 5O_2 \xrightarrow{Pt,\ t^\circ} 4NO + 6H_2O}$), pin và acquy, hô hấp, quang hợp; mặt có hại: sự gỉ kim loại, cháy nổ.",
  ], S(420, 172,
      T(60, 85, "Fe₂O₃", "t b"), T(108, 85, "+", "t b"), T(150, 85, "3CO", "t b"), T(205, 85, "→", "t b"),
      T(250, 85, "2Fe", "t b"), T(292, 85, "+", "t b"), T(345, 85, "3CO₂", "t b"),
      T(52, 64, "+3", "t sm a"), T(154, 64, "+2", "t sm a"), T(244, 64, "0", "t sm a"), T(342, 64, "+4", "t sm a"),
      P([(52, 52), (52, 34), (244, 34), (244, 52)], "s a", False), T(148, 28, "Fe⁺³ + 3e → Fe⁰ : quá trình khử", "t sm a"),
      P([(154, 96), (154, 116), (342, 116), (342, 96)], "s", False), T(248, 132, "C⁺² → C⁺⁴ + 2e : quá trình oxi hoá", "t sm"),
      T(210, 160, "Chất oxi hoá: Fe₂O₃ — Chất khử: CO", "t sm b"),
      cap="Sự thay đổi số oxi hoá trong phản ứng khử iron(III) oxide bằng CO"),
  [(r"Xác định chất oxi hoá, chất khử", r"Tính số oxi hoá các nguyên tố trước và sau phản ứng; chất chứa nguyên tố có số oxi hoá tăng là chất khử, giảm là chất oxi hoá.",
    [(r"Trong phản ứng $\mathrm{MnO_2 + 4HCl \xrightarrow{t^\circ} MnCl_2 + Cl_2 + 2H_2O}$, chất nào là chất oxi hoá, chất khử?", [
      r"Mn: +4 (trong $\mathrm{MnO_2}$) → +2 (trong $\mathrm{MnCl_2}$): số oxi hoá giảm → $\mathrm{MnO_2}$ là chất oxi hoá.",
      r"Cl: −1 (trong HCl) → 0 (trong $\mathrm{Cl_2}$): số oxi hoá tăng → HCl là chất khử.",
      r"Chỉ 2 trong 4 phân tử HCl bị oxi hoá, 2 phân tử còn lại đóng vai trò môi trường (tạo muối $\mathrm{MnCl_2}$).",
      r"Vậy $\mathrm{MnO_2}$ là chất oxi hoá, HCl là chất khử."])]),
   (r"Cân bằng phương trình bằng phương pháp thăng bằng electron", r"Viết quá trình oxi hoá, quá trình khử; nhân hệ số để electron nhường = electron nhận; đặt hệ số và cân bằng phần còn lại.",
    [(r"Cân bằng: $\mathrm{Cu + HNO_3 \rightarrow Cu(NO_3)_2 + NO + H_2O}$.", [
      r"Cu: 0 → +2; N: +5 → +2. Chất khử là Cu, chất oxi hoá là $\mathrm{HNO_3}$.",
      r"Quá trình oxi hoá: $\mathrm{\overset{0}{Cu} \rightarrow \overset{+2}{Cu} + 2e}$ (×3); quá trình khử: $\mathrm{\overset{+5}{N} + 3e \rightarrow \overset{+2}{N}}$ (×2).",
      r"Đặt hệ số: 3Cu, 3$\mathrm{Cu(NO_3)_2}$, 2NO; số N cần: $6 + 2 = 8$ → 8$\mathrm{HNO_3}$; cân bằng H: 4$\mathrm{H_2O}$; kiểm tra O: $24 = 18 + 2 + 4$ ✓.",
      r"Vậy $\mathrm{3Cu + 8HNO_3 \rightarrow 3Cu(NO_3)_2 + 2NO + 4H_2O}$."]),
     (r"Cân bằng: $\mathrm{KMnO_4 + HCl \rightarrow KCl + MnCl_2 + Cl_2 + H_2O}$.", [
      r"Mn: +7 → +2 (nhận 5e); Cl: −1 → 0, mỗi $\mathrm{Cl_2}$ ứng với 2 Cl nhường 2e.",
      r"$\mathrm{\overset{+7}{Mn} + 5e \rightarrow \overset{+2}{Mn}}$ (×2); $\mathrm{2\overset{-1}{Cl} \rightarrow \overset{0}{Cl_2} + 2e}$ (×5).",
      r"Đặt hệ số: 2$\mathrm{KMnO_4}$, 2KCl, 2$\mathrm{MnCl_2}$, 5$\mathrm{Cl_2}$; Cl cần $2 + 4 + 10 = 16$ → 16HCl; H: 8$\mathrm{H_2O}$; O: $8 = 8$ ✓.",
      r"Vậy $\mathrm{2KMnO_4 + 16HCl \rightarrow 2KCl + 2MnCl_2 + 5Cl_2 + 8H_2O}$."])]),
  ]),
 ]),
]

# ───────────────────────────── CHƯƠNG 5 ─────────────────────────────
G10 += [
CH(r"Chương 5. Năng lượng hoá học", [
  r"Phản ứng toả nhiệt có $\Delta_r H < 0$; phản ứng thu nhiệt có $\Delta_r H > 0$. Điều kiện chuẩn: áp suất 1 bar, 25 °C (298 K), nồng độ 1 mol/L.",
  r"$\Delta_r H^\circ_{298} = \sum \Delta_f H^\circ_{298}(\text{sp}) - \sum \Delta_f H^\circ_{298}(\text{cđ})$; với các chất khí: $\Delta_r H^\circ_{298} = \sum E_b(\text{cđ}) - \sum E_b(\text{sp})$.",
 ], [
 U(r"Bài 17. Phản ứng toả nhiệt, thu nhiệt. Enthalpy tạo thành", [
   r"<b>Phản ứng toả nhiệt</b> giải phóng năng lượng dạng nhiệt ra môi trường (đốt cháy than, xăng, phản ứng trung hoà, vôi sống tác dụng với nước). <b>Phản ứng thu nhiệt</b> nhận nhiệt từ môi trường (nung đá vôi, nhiệt phân $\mathrm{KMnO_4}$, hoà tan $\mathrm{NH_4NO_3}$ làm lạnh cốc nước).",
   r"<b>Biến thiên enthalpy của phản ứng</b> $\Delta_r H$ (kJ) là nhiệt lượng toả ra hay thu vào của phản ứng ở áp suất không đổi. Ở điều kiện chuẩn (1 bar, 298 K, nồng độ 1 mol/L) kí hiệu $\Delta_r H^\circ_{298}$. Toả nhiệt: $\Delta_r H < 0$; thu nhiệt: $\Delta_r H > 0$.",
   r"<b>Phương trình nhiệt hoá học</b> = phương trình hoá học + trạng thái các chất + giá trị $\Delta_r H$. Ví dụ: $\mathrm{CH_4(g) + 2O_2(g) \rightarrow CO_2(g) + 2H_2O(l)}$ $\Delta_r H^\circ_{298} = -890{,}3$ kJ. Nhiệt lượng tỉ lệ với lượng chất phản ứng; đảo chiều phản ứng thì đổi dấu $\Delta_r H$.",
   r"<b>Enthalpy tạo thành chuẩn</b> $\Delta_f H^\circ_{298}$ của một chất là biến thiên enthalpy khi tạo thành 1 mol chất đó từ các <b>đơn chất bền nhất</b> ở điều kiện chuẩn. $\Delta_f H^\circ_{298}$ của đơn chất bền ($\mathrm{O_2}$, $\mathrm{H_2}$, $\mathrm{N_2}$, C graphite…) bằng 0. Chất có $\Delta_f H$ càng âm thường càng bền.",
  ], S(420, 186,
      Ar(20, 150, 20, 22, "s"), T(28, 28, "H", "t sm it", "start"),
      L(35, 55, 95, 55, "s a"), T(65, 48, "chất đầu", "t sm"), L(120, 125, 185, 125, "s a"), T(152, 142, "sản phẩm", "t sm"),
      Ar(108, 57, 108, 123, "s"), T(114, 95, "ΔH &lt; 0", "t sm b", "start"),
      Ar(225, 150, 225, 22, "s"), T(233, 28, "H", "t sm it", "start"),
      L(240, 125, 300, 125, "s a"), T(270, 142, "chất đầu", "t sm"), L(325, 55, 395, 55, "s a"), T(360, 48, "sản phẩm", "t sm"),
      Ar(313, 123, 313, 57, "s"), T(319, 95, "ΔH &gt; 0", "t sm b", "start"),
      T(110, 165, "Phản ứng toả nhiệt", "t sm b"), T(315, 165, "Phản ứng thu nhiệt", "t sm b"),
      T(110, 181, "VD: đốt cháy CH₄", "t sm"), T(315, 181, "VD: nung CaCO₃", "t sm"),
      cap="Sơ đồ biến thiên enthalpy của phản ứng toả nhiệt và thu nhiệt"),
  [(r"Nhận biết phản ứng toả nhiệt, thu nhiệt", r"Dựa vào dấu $\Delta_r H$ hoặc hiện tượng: cần đun nóng liên tục → thu nhiệt; tự duy trì, làm nóng môi trường → toả nhiệt.",
    [(r"Cho: (1) $\mathrm{CaCO_3(s) \rightarrow CaO(s) + CO_2(g)}$ $\Delta_r H^\circ_{298} = +178{,}3$ kJ; (2) $\mathrm{C(s) + O_2(g) \rightarrow CO_2(g)}$ $\Delta_r H^\circ_{298} = -393{,}5$ kJ. Phản ứng nào toả nhiệt?", [
      r"(1) có $\Delta_r H > 0$ → thu nhiệt (phải nung liên tục).",
      r"(2) có $\Delta_r H < 0$ → toả nhiệt.",
      r"Vậy phản ứng (2) toả nhiệt, phản ứng (1) thu nhiệt."])]),
   (r"Tính nhiệt lượng theo phương trình nhiệt hoá học", r"Nhiệt lượng $Q = n \cdot |\Delta_r H|$ với $n$ là số mol (theo hệ số) của chất phản ứng.",
    [(r"Đốt cháy hoàn toàn 8 g $\mathrm{CH_4}$ theo phương trình $\mathrm{CH_4(g) + 2O_2(g) \rightarrow CO_2(g) + 2H_2O(l)}$, $\Delta_r H^\circ_{298} = -890{,}3$ kJ. Tính nhiệt lượng toả ra.", [
      r"$n_{\mathrm{CH_4}} = \dfrac{8}{16} = 0{,}5$ mol.",
      r"Đốt 1 mol $\mathrm{CH_4}$ toả 890,3 kJ → 0,5 mol toả $0{,}5 \cdot 890{,}3 = 445{,}15$ kJ.",
      r"Vậy nhiệt lượng toả ra ≈ 445 kJ."]),
     (r"Cần đốt bao nhiêu gam carbon (graphite) để thu được 787 kJ nhiệt, biết $\mathrm{C(s) + O_2(g) \rightarrow CO_2(g)}$ $\Delta_r H^\circ_{298} = -393{,}5$ kJ?", [
      r"$n_{\mathrm{C}} = \dfrac{787}{393{,}5} = 2$ mol.",
      r"$m_{\mathrm{C}} = 2 \cdot 12 = 24$ g.",
      r"Vậy cần đốt 24 g carbon."])]),
  ]),
 U(r"Bài 17 (tiếp). Tính biến thiên enthalpy của phản ứng", [
   r"<b>Theo enthalpy tạo thành</b>: $\Delta_r H^\circ_{298} = \sum \Delta_f H^\circ_{298}(\text{sp}) - \sum \Delta_f H^\circ_{298}(\text{cđ})$, mỗi giá trị nhân với hệ số của chất trong phương trình. Nhớ $\Delta_f H^\circ_{298}$ của đơn chất bền bằng 0 và phân biệt trạng thái ($\mathrm{H_2O(l)}$ −285,8 kJ/mol; $\mathrm{H_2O(g)}$ −241,8 kJ/mol).",
   r"<b>Theo năng lượng liên kết</b> (khi các chất đều ở thể khí): $\Delta_r H^\circ_{298} = \sum E_b(\text{cđ}) - \sum E_b(\text{sp})$ – năng lượng cần phá vỡ liên kết chất đầu trừ năng lượng giải phóng khi hình thành liên kết sản phẩm. Chú ý đếm đủ số liên kết trong mỗi phân tử nhân với hệ số.",
   r"Lưu ý thứ tự trừ ngược nhau ở hai công thức: dùng $\Delta_f H$ thì “sản phẩm trừ chất đầu”, dùng $E_b$ thì “chất đầu trừ sản phẩm”. Giá trị tính theo $E_b$ chỉ gần đúng vì $E_b$ là giá trị trung bình.",
   r"Ứng dụng: chọn nhiên liệu toả nhiều nhiệt, tính lượng nhiên liệu cần dùng, đánh giá phản ứng có cần cung cấp nhiệt hay không.",
  ], S(420, 190,
      table(5, 5, [["Chất", "ΔfH° (kJ/mol)"], ["CO₂(g)", "−393,5"], ["H₂O(l)", "−285,8"], ["H₂O(g)", "−241,8"], ["CH₄(g)", "−74,8"],
                   ["CaCO₃(s)", "−1206,9"], ["CaO(s)", "−635,1"], ["C₂H₅OH(l)", "−277,6"], ["đơn chất bền", "0"]], [100, 105], 20),
      table(225, 5, [["Liên kết", "Eb (kJ/mol)"], ["H–H", "436"], ["Cl–Cl", "243"], ["H–Cl", "432"], ["O=O", "498"],
                     ["O–H", "467"], ["C–H", "414"], ["N≡N", "945"], ["N–H", "391"]], [90, 100], 20),
      cap="Một số giá trị enthalpy tạo thành chuẩn và năng lượng liên kết"),
  [(r"Tính $\Delta_r H$ theo enthalpy tạo thành", r"Viết phương trình cân bằng, tra $\Delta_f H^\circ_{298}$, nhân với hệ số, lấy tổng sản phẩm trừ tổng chất đầu.",
    [(r"Tính $\Delta_r H^\circ_{298}$ của phản ứng $\mathrm{CaCO_3(s) \rightarrow CaO(s) + CO_2(g)}$ (số liệu ở bảng).", [
      r"$\Delta_r H^\circ_{298} = [\Delta_f H(\mathrm{CaO}) + \Delta_f H(\mathrm{CO_2})] - \Delta_f H(\mathrm{CaCO_3})$.",
      r"$= (-635{,}1) + (-393{,}5) - (-1206{,}9) = +178{,}3$ kJ.",
      r"Vậy $\Delta_r H^\circ_{298} = +178{,}3$ kJ > 0, phản ứng thu nhiệt."]),
     (r"Tính $\Delta_r H^\circ_{298}$ của phản ứng đốt cháy ethanol: $\mathrm{C_2H_5OH(l) + 3O_2(g) \rightarrow 2CO_2(g) + 3H_2O(l)}$.", [
      r"Tổng sản phẩm: $2(-393{,}5) + 3(-285{,}8) = -787 - 857{,}4 = -1644{,}4$ kJ.",
      r"Tổng chất đầu: $-277{,}6 + 3 \cdot 0 = -277{,}6$ kJ.",
      r"$\Delta_r H^\circ_{298} = -1644{,}4 - (-277{,}6) = -1366{,}8$ kJ.",
      r"Vậy đốt 1 mol ethanol toả khoảng 1366,8 kJ."])]),
   (r"Tính $\Delta_r H$ theo năng lượng liên kết", r"Đếm số liên kết mỗi loại trong chất đầu và sản phẩm (nhân hệ số); $\Delta_r H = \sum E_b(\text{cđ}) - \sum E_b(\text{sp})$.",
    [(r"Tính $\Delta_r H^\circ_{298}$ của phản ứng $\mathrm{H_2(g) + Cl_2(g) \rightarrow 2HCl(g)}$.", [
      r"Chất đầu: 1 liên kết H–H và 1 liên kết Cl–Cl: $436 + 243 = 679$ kJ.",
      r"Sản phẩm: 2 liên kết H–Cl: $2 \cdot 432 = 864$ kJ.",
      r"$\Delta_r H^\circ_{298} = 679 - 864 = -185$ kJ.",
      r"Vậy phản ứng toả nhiệt, $\Delta_r H^\circ_{298} \approx -185$ kJ."]),
     (r"Tính $\Delta_r H^\circ_{298}$ của phản ứng $\mathrm{N_2(g) + 3H_2(g) \rightarrow 2NH_3(g)}$.", [
      r"Chất đầu: $E_b(\mathrm{N{\equiv}N}) + 3E_b(\mathrm{H{-}H}) = 945 + 3 \cdot 436 = 2253$ kJ.",
      r"Sản phẩm: mỗi $\mathrm{NH_3}$ có 3 liên kết N–H → $6 \cdot 391 = 2346$ kJ.",
      r"$\Delta_r H^\circ_{298} = 2253 - 2346 = -93$ kJ.",
      r"Vậy phản ứng tổng hợp ammonia toả nhiệt, $\Delta_r H^\circ_{298} \approx -93$ kJ."])]),
  ]),
 ]),
]

# ───────────────────────────── CHƯƠNG 6 ─────────────────────────────
G10 += [
CH(r"Chương 6. Tốc độ phản ứng", [
  r"Tốc độ phản ứng là đại lượng đặc trưng cho sự biến thiên nồng độ của chất phản ứng hoặc sản phẩm trong một đơn vị thời gian.",
  r"Các yếu tố ảnh hưởng: nồng độ, áp suất (chất khí), nhiệt độ, diện tích bề mặt tiếp xúc, chất xúc tác.",
 ], [
 U(r"Bài 19. Tốc độ phản ứng và biểu thức tốc độ", [
   r"<b>Tốc độ phản ứng</b> là đại lượng đặc trưng cho sự biến thiên nồng độ của một trong các chất phản ứng hoặc sản phẩm trong một đơn vị thời gian; đơn vị thường dùng: mol/(L·s) hay M/s.",
   r"Với phản ứng $a\mathrm{A} + b\mathrm{B} \rightarrow c\mathrm{C} + d\mathrm{D}$, <b>tốc độ trung bình</b>: $\overline{v} = -\dfrac{1}{a}\dfrac{\Delta C_{\mathrm{A}}}{\Delta t} = -\dfrac{1}{b}\dfrac{\Delta C_{\mathrm{B}}}{\Delta t} = \dfrac{1}{c}\dfrac{\Delta C_{\mathrm{C}}}{\Delta t} = \dfrac{1}{d}\dfrac{\Delta C_{\mathrm{D}}}{\Delta t}$ (dấu “−” vì nồng độ chất đầu giảm).",
   r"<b>Định luật tác dụng khối lượng</b> (Guldberg – Waage): ở nhiệt độ không đổi, tốc độ phản ứng tỉ lệ thuận với tích nồng độ các chất phản ứng với số mũ thích hợp. Với phản ứng đơn giản $a\mathrm{A} + b\mathrm{B} \rightarrow$ sản phẩm: $v = k \cdot C_{\mathrm{A}}^a \cdot C_{\mathrm{B}}^b$, trong đó $k$ là <b>hằng số tốc độ</b>, chỉ phụ thuộc bản chất phản ứng và nhiệt độ.",
   r"Khi $C_{\mathrm{A}} = C_{\mathrm{B}} = 1$ M thì $v = k$, nên $k$ còn gọi là tốc độ riêng. Theo thời gian, nồng độ chất phản ứng giảm nên tốc độ phản ứng giảm dần.",
  ], S(420, 176, axes(40, 150, 340, 130, "t", "C (M)"),
      P([(x, 150 - 110 * math.exp(-(x - 40) / 90)) for x in range(40, 371, 5)], "s a", False),
      P([(x, 150 - 110 * (1 - math.exp(-(x - 40) / 90))) for x in range(40, 371, 5)], "s", False),
      T(372, 134, "chất phản ứng", "t sm a", "end"), T(372, 64, "sản phẩm", "t sm", "end"),
      L(90, 87, 90, 150, "s d"), L(170, 124, 170, 150, "s d"), L(90, 87, 170, 87, "s d"), Ar(170, 89, 170, 122, "s"),
      T(176, 110, "ΔC", "t sm b", "start"), T(90, 164, "t₁", "t sm"), T(170, 164, "t₂", "t sm"), T(130, 164, "Δt", "t sm b"),
      cap="Nồng độ chất phản ứng giảm, sản phẩm tăng theo thời gian"),
  [(r"Tính tốc độ trung bình của phản ứng", r"$\overline{v} = \pm\dfrac{1}{\text{hệ số}} \cdot \dfrac{\Delta C}{\Delta t}$; dấu “−” với chất đầu, “+” với sản phẩm.",
    [(r"Cho phản ứng $\mathrm{Br_2 + HCOOH \rightarrow 2HBr + CO_2}$. Nồng độ $\mathrm{Br_2}$ ban đầu là 0,012 M, sau 50 giây còn 0,010 M. Tính tốc độ trung bình của phản ứng theo $\mathrm{Br_2}$ trong 50 giây đó.", [
      r"$\Delta C_{\mathrm{Br_2}} = 0{,}010 - 0{,}012 = -0{,}002$ M.",
      r"$\overline{v} = -\dfrac{\Delta C_{\mathrm{Br_2}}}{\Delta t} = \dfrac{0{,}002}{50} = 4 \cdot 10^{-5}$ M/s.",
      r"Vậy tốc độ trung bình của phản ứng là $4 \cdot 10^{-5}$ mol/(L·s)."]),
     (r"Phản ứng $\mathrm{2N_2O_5(g) \rightarrow 4NO_2(g) + O_2(g)}$. Sau 100 s, nồng độ $\mathrm{O_2}$ tăng thêm 0,005 M. Tính tốc độ trung bình của phản ứng và tốc độ giảm nồng độ $\mathrm{N_2O_5}$.", [
      r"$\overline{v} = \dfrac{1}{1}\dfrac{\Delta C_{\mathrm{O_2}}}{\Delta t} = \dfrac{0{,}005}{100} = 5 \cdot 10^{-5}$ M/s.",
      r"$-\dfrac{1}{2}\dfrac{\Delta C_{\mathrm{N_2O_5}}}{\Delta t} = \overline{v} \Rightarrow$ tốc độ giảm nồng độ $\mathrm{N_2O_5}$ là $2 \cdot 5 \cdot 10^{-5} = 10^{-4}$ M/s.",
      r"Vậy $\overline{v} = 5 \cdot 10^{-5}$ M/s, nồng độ $\mathrm{N_2O_5}$ giảm $10^{-4}$ M mỗi giây."])]),
   (r"Vận dụng định luật tác dụng khối lượng", r"Viết $v = k C_{\mathrm{A}}^a C_{\mathrm{B}}^b$ rồi lập tỉ số $\dfrac{v_2}{v_1}$ khi thay đổi nồng độ.",
    [(r"Phản ứng $\mathrm{2NO(g) + O_2(g) \rightarrow 2NO_2(g)}$ có $v = k \cdot C_{\mathrm{NO}}^2 \cdot C_{\mathrm{O_2}}$. Tốc độ thay đổi thế nào khi nồng độ NO tăng gấp đôi, nồng độ $\mathrm{O_2}$ giữ nguyên?", [
      r"$v_1 = k C_{\mathrm{NO}}^2 C_{\mathrm{O_2}}$; $v_2 = k (2C_{\mathrm{NO}})^2 C_{\mathrm{O_2}} = 4 k C_{\mathrm{NO}}^2 C_{\mathrm{O_2}}$.",
      r"$\dfrac{v_2}{v_1} = 4$.",
      r"Vậy tốc độ phản ứng tăng 4 lần."])]),
  ]),
 U(r"Bài 19 (tiếp). Các yếu tố ảnh hưởng đến tốc độ phản ứng", [
   r"<b>Nồng độ</b>: nồng độ chất phản ứng tăng → số va chạm hiệu quả tăng → tốc độ tăng. <b>Áp suất</b> (với phản ứng có chất khí): tăng áp suất làm tăng nồng độ khí → tốc độ tăng.",
   r"<b>Nhiệt độ</b>: tăng nhiệt độ → tốc độ tăng. Quy tắc Van't Hoff: khi tăng thêm 10 °C, tốc độ của nhiều phản ứng tăng từ 2 đến 4 lần: $\dfrac{v_{T_2}}{v_{T_1}} = \gamma^{\frac{T_2 - T_1}{10}}$, với $\gamma$ là hệ số nhiệt độ Van't Hoff.",
   r"<b>Diện tích bề mặt tiếp xúc</b> (chất rắn): chia nhỏ chất rắn làm tăng diện tích tiếp xúc → tốc độ tăng (đá vôi dạng bột tan trong HCl nhanh hơn dạng viên; nhai kĩ giúp tiêu hoá tốt).",
   r"<b>Chất xúc tác</b>: làm tăng tốc độ phản ứng nhưng <b>không bị biến đổi</b> về chất và lượng sau phản ứng, do làm giảm năng lượng hoạt hoá $E_a$. Ví dụ $\mathrm{MnO_2}$ xúc tác phân huỷ $\mathrm{H_2O_2}$: $\mathrm{2H_2O_2 \xrightarrow{MnO_2} 2H_2O + O_2}$; enzyme là chất xúc tác sinh học.",
   r"<b>Ứng dụng</b>: bảo quản thực phẩm trong tủ lạnh (giảm nhiệt độ), dùng nồi áp suất nấu nhanh, đập nhỏ than khi đốt, thổi không khí vào lò (tăng nồng độ $\mathrm{O_2}$), dùng xúc tác trong công nghiệp (Fe trong tổng hợp $\mathrm{NH_3}$, $\mathrm{V_2O_5}$ trong sản xuất $\mathrm{H_2SO_4}$).",
  ], S(420, 184, axes(40, 160, 350, 140, "tiến trình phản ứng", "Năng lượng"),
      L(50, 100, 100, 100, "s"), L(300, 130, 380, 130, "s"),
      P([(100 + i * 2, 100 + 30 * (i / 100) - 65 * math.exp(-((i - 50) / 22) ** 2)) for i in range(101)], "s a", False),
      P([(100 + i * 2, 100 + 30 * (i / 100) - 25 * math.exp(-((i - 50) / 22) ** 2)) for i in range(101)], "s d", False),
      T(200, 34, "Ea (không xúc tác)", "t sm a"), T(200, 140, "Ea (có xúc tác) thấp hơn", "t sm"),
      T(75, 94, "chất đầu", "t sm"), T(340, 124, "sản phẩm", "t sm"),
      cap="Chất xúc tác làm giảm năng lượng hoạt hoá của phản ứng"),
  [(r"Vận dụng quy tắc Van't Hoff", r"$\dfrac{v_2}{v_1} = \gamma^{\frac{T_2 - T_1}{10}}$; thời gian phản ứng tỉ lệ nghịch với tốc độ: $\dfrac{t_1}{t_2} = \dfrac{v_2}{v_1}$.",
    [(r"Một phản ứng có $\gamma = 2$. Khi tăng nhiệt độ từ 20 °C lên 50 °C thì tốc độ phản ứng tăng bao nhiêu lần?", [
      r"$\dfrac{T_2 - T_1}{10} = \dfrac{50 - 20}{10} = 3$.",
      r"$\dfrac{v_{50}}{v_{20}} = 2^3 = 8$.",
      r"Vậy tốc độ phản ứng tăng 8 lần."]),
     (r"Ở 30 °C một phản ứng kết thúc sau 81 phút. Biết $\gamma = 3$, ở 70 °C phản ứng kết thúc sau bao lâu?", [
      r"$\dfrac{v_{70}}{v_{30}} = 3^{\frac{70 - 30}{10}} = 3^4 = 81$.",
      r"Tốc độ tăng 81 lần nên thời gian giảm 81 lần: $t = \dfrac{81}{81} = 1$ phút.",
      r"Vậy ở 70 °C phản ứng kết thúc sau 1 phút."])]),
   (r"Giải thích các biện pháp thực tế", r"Xác định yếu tố được thay đổi (nồng độ, nhiệt độ, diện tích bề mặt, xúc tác) và chiều ảnh hưởng của nó đến tốc độ.",
    [(r"Giải thích: (a) thực phẩm bảo quản trong tủ lạnh lâu hỏng hơn; (b) than đá được đập nhỏ trước khi cho vào lò.", [
      r"(a) Nhiệt độ thấp làm giảm tốc độ các phản ứng phân huỷ, lên men gây hỏng thực phẩm.",
      r"(b) Đập nhỏ than làm tăng diện tích bề mặt tiếp xúc với oxygen → than cháy nhanh, hoàn toàn hơn.",
      r"Vậy (a) do yếu tố nhiệt độ, (b) do yếu tố diện tích bề mặt tiếp xúc."])]),
  ]),
 ]),
]

# ───────────────────────────── CHƯƠNG 7 ─────────────────────────────
G10 += [
CH(r"Chương 7. Nguyên tố nhóm VIIA (halogen)", [
  r"Nhóm VIIA gồm F, Cl, Br, I, At, Ts; cấu hình electron lớp ngoài cùng $ns^2np^5$; đơn chất dạng phân tử $\mathrm{X_2}$.",
  r"Halogen có tính oxi hoá mạnh, giảm dần từ $\mathrm{F_2}$ đến $\mathrm{I_2}$; tính acid và tính khử của HX tăng dần từ HF đến HI.",
 ], [
 U(r"Bài 21. Nhóm halogen: trạng thái tự nhiên và tính chất vật lí", [
   r"<b>Vị trí, cấu tạo</b>: nhóm VIIA gồm fluorine (F), chlorine (Cl), bromine (Br), iodine (I), astatine (At, phóng xạ) và tennessine (Ts, nhân tạo). Nguyên tử có 7 electron lớp ngoài cùng $ns^2np^5$, dễ nhận thêm 1 electron: $\mathrm{X + 1e \rightarrow X^-}$. Đơn chất là phân tử hai nguyên tử $\mathrm{X_2}$ có liên kết cộng hoá trị không phân cực.",
   r"<b>Trạng thái tự nhiên</b>: halogen hoạt động mạnh nên chỉ tồn tại ở dạng hợp chất. F có trong fluorite $\mathrm{CaF_2}$, cryolite $\mathrm{Na_3AlF_6}$, men răng; Cl chủ yếu ở dạng NaCl trong nước biển, mỏ muối, KCl trong sylvite; Br và I ít hơn, iodine có trong rong biển, tuyến giáp người.",
   r"<b>Tính chất vật lí</b> (ở 25 °C): $\mathrm{F_2}$ khí màu lục nhạt; $\mathrm{Cl_2}$ khí màu vàng lục, mùi xốc, độc; $\mathrm{Br_2}$ lỏng màu nâu đỏ, dễ bay hơi, độc, gây bỏng; $\mathrm{I_2}$ rắn màu tím đen, dễ thăng hoa. Từ $\mathrm{F_2}$ đến $\mathrm{I_2}$: nhiệt độ nóng chảy, nhiệt độ sôi tăng (do tương tác van der Waals tăng), màu đậm dần.",
   r"<b>Số oxi hoá</b>: F chỉ có số oxi hoá −1 trong hợp chất (độ âm điện lớn nhất); Cl, Br, I có −1 và còn có +1, +3, +5, +7 khi liên kết với nguyên tố có độ âm điện lớn hơn (O, F). Độ âm điện giảm dần: F 3,98; Cl 3,16; Br 2,96; I 2,66.",
  ], S(420, 182,
      table(6, 6, [["", "F₂", "Cl₂", "Br₂", "I₂"], ["Trạng thái", "khí", "khí", "lỏng", "rắn"], ["Màu", "lục nhạt", "vàng lục", "nâu đỏ", "tím đen"],
                   ["t° sôi (°C)", "−188", "−34", "59", "184"], ["Z", "9", "17", "35", "53"], ["Độ âm điện", "3,98", "3,16", "2,96", "2,66"]], [120, 72, 72, 72, 72], 24),
      Ar(130, 164, 410, 164, "s a"), T(270, 178, "tính oxi hoá giảm dần từ F₂ đến I₂", "t sm a"),
      cap="Một số đặc điểm của các halogen (25 °C)"),
  [(r"Giải thích xu hướng tính chất vật lí, cấu tạo", r"Dựa vào số lớp electron, bán kính, khối lượng phân tử và tương tác van der Waals; viết cấu hình electron lớp ngoài cùng $ns^2np^5$.",
    [(r"Viết cấu hình electron của Br ($Z = 35$) và cho biết vì sao bromine dễ tạo ion $\mathrm{Br^-}$.", [
      r"Br: $1s^22s^22p^63s^23p^63d^{10}4s^24p^5$, viết gọn $[\mathrm{Ar}]3d^{10}4s^24p^5$.",
      r"Lớp ngoài cùng có 7 electron ($4s^24p^5$), thiếu 1 electron để đạt octet giống Kr.",
      r"Vậy Br dễ nhận 1 electron: $\mathrm{Br + 1e \rightarrow Br^-}$."]),
     (r"Vì sao ở điều kiện thường $\mathrm{Cl_2}$ là chất khí còn $\mathrm{I_2}$ là chất rắn?", [
      r"Cả hai là phân tử không phân cực, giữa các phân tử chỉ có tương tác van der Waals.",
      r"$\mathrm{I_2}$ (M = 254) lớn hơn nhiều $\mathrm{Cl_2}$ (M = 71) → tương tác van der Waals mạnh hơn → nhiệt độ nóng chảy, sôi cao hơn.",
      r"Vậy $\mathrm{Cl_2}$ ở thể khí, $\mathrm{I_2}$ ở thể rắn."])]),
  ]),
 U(r"Bài 21 (tiếp). Tính chất hoá học, điều chế và ứng dụng của halogen", [
   r"<b>Tác dụng với kim loại</b> tạo muối halide (kim loại lên số oxi hoá cao): $\mathrm{2Na + Cl_2 \xrightarrow{t^\circ} 2NaCl}$; $\mathrm{2Fe + 3Cl_2 \xrightarrow{t^\circ} 2FeCl_3}$; $\mathrm{2Al + 3Br_2 \rightarrow 2AlBr_3}$.",
   r"<b>Tác dụng với hydrogen</b> tạo hydrogen halide, khả năng phản ứng giảm từ $\mathrm{F_2}$ đến $\mathrm{I_2}$: $\mathrm{F_2}$ nổ mạnh với $\mathrm{H_2}$ ngay ở −252 °C trong bóng tối; $\mathrm{H_2 + Cl_2 \xrightarrow{a/s} 2HCl}$ (nổ khi chiếu sáng); $\mathrm{Br_2}$ cần đun nóng; $\mathrm{H_2 + I_2 \rightleftharpoons 2HI}$ (đun nóng, thuận nghịch).",
   r"<b>Tác dụng với nước, dung dịch kiềm</b>: $\mathrm{Cl_2 + H_2O \rightleftharpoons HCl + HClO}$ (nước chlorine có tính tẩy màu, sát khuẩn); $\mathrm{2F_2 + 2H_2O \rightarrow 4HF + O_2}$; $\mathrm{Cl_2 + 2NaOH \rightarrow NaCl + NaClO + H_2O}$ (nước Javel); $\mathrm{3Cl_2 + 6KOH \xrightarrow{t^\circ} 5KCl + KClO_3 + 3H_2O}$.",
   r"<b>Halogen mạnh đẩy halogen yếu</b> ra khỏi dung dịch muối: $\mathrm{Cl_2 + 2NaBr \rightarrow 2NaCl + Br_2}$; $\mathrm{Br_2 + 2NaI \rightarrow 2NaBr + I_2}$ → tính oxi hoá $\mathrm{Cl_2 > Br_2 > I_2}$. Iodine làm hồ tinh bột hoá xanh tím.",
   r"<b>Điều chế chlorine</b>: phòng thí nghiệm $\mathrm{MnO_2 + 4HCl(đặc) \xrightarrow{t^\circ} MnCl_2 + Cl_2 + 2H_2O}$ hoặc dùng $\mathrm{KMnO_4}$; công nghiệp điện phân dung dịch NaCl bão hoà có màng ngăn: $\mathrm{2NaCl + 2H_2O \xrightarrow{đpdd,\ cmn} 2NaOH + H_2 + Cl_2}$. <b>Ứng dụng</b>: khử trùng nước, sản xuất chất tẩy rửa, nhựa PVC; $\mathrm{I_2}$ pha cồn sát trùng.",
  ], S(420, 160,
      box(160, 62, 100, 36, "Cl₂", "s f2"),
      box(5, 8, 140, 36, ["+ kim loại (Na, Fe)", "→ NaCl, FeCl₃"]), box(5, 62, 140, 36, ["+ H₂ (ánh sáng)", "→ 2HCl"]), box(5, 116, 140, 36, ["+ H₂O ⇌", "HCl + HClO"]),
      box(275, 8, 140, 36, ["+ NaOH", "→ NaCl + NaClO"]), box(275, 62, 140, 36, ["+ NaBr", "→ NaCl + Br₂"]), box(275, 116, 140, 36, ["Điều chế: MnO₂", "+ HCl đặc, t°"], "s"),
      Ar(160, 72, 147, 40), Ar(160, 80, 147, 80), Ar(160, 88, 147, 120),
      Ar(260, 72, 273, 40), Ar(260, 80, 273, 80), Ar(273, 120, 260, 88),
      cap="Sơ đồ tính chất hoá học và điều chế chlorine"),
  [(r"Viết phương trình, so sánh tính oxi hoá của halogen", r"Halogen là chất oxi hoá (số oxi hoá 0 → −1); halogen mạnh hơn đẩy halogen yếu hơn khỏi muối; với Fe, chlorine tạo $\mathrm{Fe^{3+}}$.",
    [(r"Sục khí chlorine vào dung dịch KI có pha hồ tinh bột. Nêu hiện tượng và viết phương trình.", [
      r"$\mathrm{Cl_2}$ có tính oxi hoá mạnh hơn $\mathrm{I_2}$ nên đẩy iodine ra khỏi muối: $\mathrm{Cl_2 + 2KI \rightarrow 2KCl + I_2}$.",
      r"$\mathrm{I_2}$ sinh ra làm hồ tinh bột chuyển màu xanh tím.",
      r"Vậy dung dịch chuyển xanh tím do tạo $\mathrm{I_2}$; chứng tỏ tính oxi hoá $\mathrm{Cl_2 > I_2}$."])]),
   (r"Tính toán theo phương trình phản ứng của halogen", r"Đổi khối lượng/thể tích ra mol (khí ở điều kiện chuẩn 25 °C, 1 bar: $V = n \cdot 24{,}79$ L); dùng tỉ lệ hệ số.",
    [(r"Cho 8,7 g $\mathrm{MnO_2}$ tác dụng hết với dung dịch HCl đặc, đun nóng. Tính thể tích khí $\mathrm{Cl_2}$ thu được ở điều kiện chuẩn.", [
      r"$n_{\mathrm{MnO_2}} = \dfrac{8{,}7}{87} = 0{,}1$ mol.",
      r"$\mathrm{MnO_2 + 4HCl \rightarrow MnCl_2 + Cl_2 + 2H_2O}$ → $n_{\mathrm{Cl_2}} = n_{\mathrm{MnO_2}} = 0{,}1$ mol.",
      r"$V_{\mathrm{Cl_2}} = 0{,}1 \cdot 24{,}79 = 2{,}479$ L.",
      r"Vậy thu được ≈ 2,48 L khí chlorine."]),
     (r"Đốt 5,6 g Fe trong khí chlorine dư. Tính khối lượng muối thu được và thể tích $\mathrm{Cl_2}$ (đkc) đã phản ứng.", [
      r"$n_{\mathrm{Fe}} = \dfrac{5{,}6}{56} = 0{,}1$ mol; $\mathrm{2Fe + 3Cl_2 \xrightarrow{t^\circ} 2FeCl_3}$.",
      r"$n_{\mathrm{FeCl_3}} = 0{,}1$ mol → $m = 0{,}1 \cdot 162{,}5 = 16{,}25$ g.",
      r"$n_{\mathrm{Cl_2}} = \dfrac{3}{2} \cdot 0{,}1 = 0{,}15$ mol → $V = 0{,}15 \cdot 24{,}79 \approx 3{,}72$ L.",
      r"Vậy thu được 16,25 g $\mathrm{FeCl_3}$, đã dùng ≈ 3,72 L $\mathrm{Cl_2}$."])]),
  ]),
 U(r"Bài 22. Hydrogen halide. Muối halide", [
   r"<b>Hydrogen halide</b> HX (HF, HCl, HBr, HI) là chất khí ở điều kiện thường, tan tốt trong nước tạo dung dịch <b>hydrohalic acid</b>. Nhiệt độ sôi: HF 20 °C (bất thường cao do liên kết hydrogen), HCl −85 °C, HBr −67 °C, HI −35 °C (tăng theo phân tử khối).",
   r"<b>Tính acid</b>: HF là acid yếu; HCl, HBr, HI là acid mạnh; tính acid tăng dần HF < HCl < HBr < HI (độ bền liên kết H–X giảm). Hydrochloric acid có đủ tính chất của acid: làm quỳ tím hoá đỏ, tác dụng với kim loại đứng trước H ($\mathrm{Fe + 2HCl \rightarrow FeCl_2 + H_2}$), base, oxide base, muối ($\mathrm{CaCO_3 + 2HCl \rightarrow CaCl_2 + CO_2 + H_2O}$). HF ăn mòn thuỷ tinh: $\mathrm{SiO_2 + 4HF \rightarrow SiF_4 + 2H_2O}$.",
   r"<b>Tính khử của ion halide</b> tăng dần $\mathrm{F^- < Cl^- < Br^- < I^-}$. Với $\mathrm{H_2SO_4}$ đặc: NaCl chỉ tạo HCl ($\mathrm{NaCl(s) + H_2SO_4(đ) \xrightarrow{t^\circ} NaHSO_4 + HCl}$); NaBr bị oxi hoá thành $\mathrm{Br_2}$: $\mathrm{2NaBr + 2H_2SO_4 \rightarrow Na_2SO_4 + Br_2 + SO_2 + 2H_2O}$; NaI khử S xuống −2: $\mathrm{8NaI + 5H_2SO_4 \rightarrow 4Na_2SO_4 + 4I_2 + H_2S + 4H_2O}$.",
   r"<b>Nhận biết ion halide</b> bằng dung dịch $\mathrm{AgNO_3}$: $\mathrm{Cl^-}$ tạo AgCl kết tủa trắng, $\mathrm{Br^-}$ tạo AgBr vàng nhạt, $\mathrm{I^-}$ tạo AgI vàng; AgF tan nên $\mathrm{F^-}$ không tạo kết tủa. Ví dụ $\mathrm{NaCl + AgNO_3 \rightarrow AgCl\downarrow + NaNO_3}$.",
   r"<b>Ứng dụng</b>: NaCl (muối ăn, nguyên liệu sản xuất $\mathrm{Cl_2}$, NaOH); KI, $\mathrm{KIO_3}$ trộn vào muối ăn phòng bệnh bướu cổ; NaF trong kem đánh răng chống sâu răng; HCl dùng tẩy gỉ kim loại, sản xuất hoá chất; dịch vị dạ dày chứa HCl loãng.",
  ], S(420, 160, T(210, 14, "Nhỏ dung dịch AgNO₃ vào dung dịch muối", "t sm b"),
      "".join(R(x - 15, 40, 30, 92, "s", 12) + L(x - 15, 70, x + 15, 70, "s thin") for x in (60, 160, 260, 360)),
      R(147, 104, 26, 26, "s f1", 10), R(247, 104, 26, 26, "s f2", 10), R(347, 104, 26, 26, "s f2", 10),
      T(60, 34, "NaF", "t sm"), T(160, 34, "NaCl", "t sm"), T(260, 34, "NaBr", "t sm"), T(360, 34, "NaI", "t sm"),
      T(60, 148, "không kết tủa", "t sm"), T(160, 148, "AgCl trắng", "t sm"), T(260, 148, "AgBr vàng nhạt", "t sm"), T(360, 148, "AgI vàng", "t sm"),
      cap="Nhận biết ion halide bằng dung dịch silver nitrate"),
  [(r"Nhận biết các dung dịch muối halide", r"Dùng $\mathrm{AgNO_3}$: không kết tủa ($\mathrm{F^-}$), trắng ($\mathrm{Cl^-}$), vàng nhạt ($\mathrm{Br^-}$), vàng ($\mathrm{I^-}$); có thể kết hợp nước chlorine và hồ tinh bột để nhận $\mathrm{I^-}$.",
    [(r"Trình bày cách phân biệt 4 dung dịch mất nhãn: NaF, NaCl, NaBr, NaI.", [
      r"Lấy mỗi dung dịch một ít làm mẫu thử, nhỏ dung dịch $\mathrm{AgNO_3}$ vào.",
      r"Mẫu không có kết tủa là NaF; mẫu có kết tủa trắng là NaCl: $\mathrm{NaCl + AgNO_3 \rightarrow AgCl\downarrow + NaNO_3}$.",
      r"Mẫu có kết tủa vàng nhạt là NaBr (AgBr); mẫu có kết tủa vàng là NaI (AgI).",
      r"Vậy chỉ cần dung dịch $\mathrm{AgNO_3}$ là phân biệt được cả 4 dung dịch."])]),
   (r"Bài toán hydrochloric acid", r"Viết phương trình; đổi ra mol; tính theo tỉ lệ hệ số; khí ở đkc $V = 24{,}79\,n$ (L).",
    [(r"Cho 10 g $\mathrm{CaCO_3}$ tác dụng hết với dung dịch HCl. Tính thể tích $\mathrm{CO_2}$ (đkc) và khối lượng HCl đã phản ứng.", [
      r"$n_{\mathrm{CaCO_3}} = \dfrac{10}{100} = 0{,}1$ mol; $\mathrm{CaCO_3 + 2HCl \rightarrow CaCl_2 + CO_2 + H_2O}$.",
      r"$n_{\mathrm{CO_2}} = 0{,}1$ mol → $V = 0{,}1 \cdot 24{,}79 = 2{,}479$ L.",
      r"$n_{\mathrm{HCl}} = 0{,}2$ mol → $m_{\mathrm{HCl}} = 0{,}2 \cdot 36{,}5 = 7{,}3$ g.",
      r"Vậy thu được ≈ 2,48 L $\mathrm{CO_2}$ và đã dùng 7,3 g HCl."]),
     (r"Hoà tan 5,6 g Fe trong dung dịch HCl dư. Tính thể tích khí $\mathrm{H_2}$ (đkc) và khối lượng muối.", [
      r"$n_{\mathrm{Fe}} = 0{,}1$ mol; $\mathrm{Fe + 2HCl \rightarrow FeCl_2 + H_2}$ (HCl chỉ oxi hoá Fe lên +2).",
      r"$n_{\mathrm{H_2}} = n_{\mathrm{FeCl_2}} = 0{,}1$ mol → $V = 2{,}479$ L; $m_{\mathrm{FeCl_2}} = 0{,}1 \cdot 127 = 12{,}7$ g.",
      r"Vậy thu được ≈ 2,48 L $\mathrm{H_2}$ và 12,7 g $\mathrm{FeCl_2}$."])]),
  ]),
 ]),
]

G = {"10": G10}
