# Sổ tay Công nghệ 8 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Công nghệ"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

# ---------- hàm vẽ phụ ----------
def flow(items, W=360, y=30, ws=104, h=46, gap=18, cls=("s f1", "s f2")):
    """Hàng hộp nối bằng mũi tên, căn giữa khung rộng W. ws: số hoặc list độ rộng."""
    n = len(items); ws = ws if isinstance(ws, list) else [ws] * n
    x = (W - sum(ws) - gap * (n - 1)) / 2; out = ""
    for i, (a, b) in enumerate(items):
        w = ws[i]
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + (20 if b else 28), a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree2(root, kids, W=360, w=100, y0=12, rw=150, kc="t b"):
    """Sơ đồ cây 1 gốc – nhiều nhánh, căn theo W."""
    n = len(kids); step = W / n
    out = R(W / 2 - rw / 2, y0, rw, 30, "s f1", 8) + T(W / 2, y0 + 20, root, "t b")
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(W / 2, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 46, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 77, a, kc) + (T(cx, y0 + 95, b, "t sm") if b else "")
    return out

def dashdot(x1, y1, x2, y2, c="s thin"):
    """Nét gạch dài – chấm (đường tâm, trục đối xứng)."""
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; out = ""; s = 0
    while s < d:
        e = min(s + 16, d); out += L(x1 + ux * s, y1 + uy * s, x1 + ux * e, y1 + uy * e, c)
        s = e + 4
        if s < d: out += L(x1 + ux * s, y1 + uy * s, x1 + ux * min(s + 1.5, d), y1 + uy * min(s + 1.5, d), c)
        s += 5.5
    return out

def dim_h(x1, x2, y, txt, ty=-5):
    """Đường kích thước nằm ngang, hai đầu mũi tên, chữ số ở trên."""
    m = (x1 + x2) / 2
    return Ar(m, y, x1, y, "s thin") + Ar(m, y, x2, y, "s thin") + T(m, y + ty, txt, "t sm")

def dim_v(x, y1, y2, txt, tx=-6):
    m = (y1 + y2) / 2
    return Ar(x, m, x, y1, "s thin") + Ar(x, m, x, y2, "s thin") + T(x + tx, m + 4, txt, "t sm", "end" if tx < 0 else "start")

def lines_fig():
    rows = [("s", "Nét liền đậm: đường bao thấy, cạnh thấy"), ("s thin", "Nét liền mảnh: đường kích thước, gióng"),
            ("s d", "Nét đứt mảnh: đường bao khuất, cạnh khuất"), (None, "Nét gạch dài – chấm mảnh: đường tâm, trục")]
    out = ""
    for i, (c, t) in enumerate(rows):
        y = 24 + i * 30
        out += (L(16, y, 116, y, c) if c else dashdot(16, y, 116, y)) + T(128, y + 4, t, "t sm", "start")
    return out

def lblock():
    """Vật thể chữ L và ba hình chiếu (phương pháp góc chiếu thứ nhất)."""
    k = 1.6; x0, y0 = 30, 96
    front = P([(x0, y0), (x0 + 60 * k, y0), (x0 + 60 * k, y0 - 20 * k), (x0 + 25 * k, y0 - 20 * k), (x0 + 25 * k, y0 - 40 * k), (x0, y0 - 40 * k)])
    ty = 112
    top = R(x0, ty, 60 * k, 40 * k) + L(x0 + 25 * k, ty, x0 + 25 * k, ty + 40 * k)
    sx = 152
    side = R(sx, y0 - 40 * k, 40 * k, 40 * k) + L(sx, y0 - 20 * k, sx + 40 * k, y0 - 20 * k, "s d")
    V = [(0, 0, 0), (60, 0, 0), (60, 0, 20), (25, 0, 20), (25, 0, 40), (0, 0, 40),
         (0, 40, 0), (60, 40, 0), (60, 40, 20), (25, 40, 20), (25, 40, 40), (0, 40, 40)]
    ed = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 6),
          (0, 6), (1, 7), (2, 8), (3, 9), (4, 10), (5, 11)]
    sol, _ = solid(V, ed, hidden=[(0, 6), (6, 7), (6, 11)], ox=262, oy=120, k=1.1)
    labs = T(78, 22, "Hình chiếu đứng", "t sm a") + T(184, 22, "Hình chiếu cạnh", "t sm a") + T(132, 140, "Hình chiếu bằng", "t sm a", "start")
    return front + top + side + sol + labs + T(310, 146, "Vật thể", "t sm")

def bushing():
    """Bản vẽ chi tiết ống lót (đơn giản)."""
    k = 3; x0, cy = 64, 86
    L_, Do, Di = 30 * k, 28 * k, 16 * k
    out = R(x0, cy - Do / 2, L_, Do) + L(x0, cy - Di / 2, x0 + L_, cy - Di / 2, "s d") + L(x0, cy + Di / 2, x0 + L_, cy + Di / 2, "s d")
    out += dashdot(x0 - 10, cy, x0 + L_ + 10, cy)
    out += dim_h(x0, x0 + L_, 32, "30") + L(x0, 28, x0, cy - Do / 2 - 2, "s thin") + L(x0 + L_, 28, x0 + L_, cy - Do / 2 - 2, "s thin")
    out += dim_v(46, cy - Do / 2, cy + Do / 2, "Ø28") + L(42, cy - Do / 2, x0 - 2, cy - Do / 2, "s thin") + L(42, cy + Do / 2, x0 - 2, cy + Do / 2, "s thin")
    cx2 = 232
    out += C(cx2, cy, Do / 2) + C(cx2, cy, Di / 2) + dashdot(cx2 - 52, cy, cx2 + 52, cy) + dashdot(cx2, cy - 52, cx2, cy + 52)
    out += Ar(cx2 + 46, cy - 46, cx2 + 17, cy - 17, "s thin") + T(cx2 + 48, cy - 48, "Ø16", "t sm", "start")
    kx = 296
    out += R(kx, 104, 80, 54, "s thin") + L(kx, 122, kx + 80, 122, "s thin") + L(kx, 140, kx + 80, 140, "s thin")
    out += T(kx + 40, 117, "ỐNG LÓT", "t sm b") + T(kx + 40, 135, "Thép", "t sm") + T(kx + 40, 153, "Tỉ lệ 1:1", "t sm")
    out += T(kx + 40, 96, "Khung tên", "t sm a")
    return out

def plan():
    """Mặt bằng nhà đơn giản (đơn vị mm)."""
    out = L(40, 20, 92, 20) + L(132, 20, 300, 20)                   # tường trên, chừa cửa sổ
    out += R(92, 17, 40, 6, "s thin") + L(92, 20, 132, 20, "s thin")  # kí hiệu cửa sổ
    out += L(40, 20, 40, 160) + L(300, 20, 300, 160)
    out += L(40, 160, 76, 160) + L(112, 160, 300, 160)              # tường dưới, chừa cửa đi
    out += L(76, 160, 76, 124, "s thin") + arc(76, 160, 36, 0, 90, "s thin")
    out += L(170, 20, 170, 40) + L(170, 70, 170, 160)               # tường ngăn, chừa cửa
    out += L(170, 70, 200, 70, "s thin") + arc(170, 70, 30, 0, 90, "s thin")
    out += L(170, 100, 214, 100) + L(254, 100, 300, 100)
    out += T(105, 96, "Phòng khách", "t sm b") + T(248, 56, "Phòng ngủ", "t sm b") + T(235, 136, "Bếp", "t sm b")
    out += dim_h(40, 300, 182, "9000", -4) + dim_v(322, 20, 160, "6000", 6)
    out += L(40, 164, 40, 186, "s thin") + L(300, 164, 300, 186, "s thin") + L(304, 20, 326, 20, "s thin") + L(304, 160, 326, 160, "s thin")
    return out

def belt():
    c1, r1, c2, r2 = (100, 78), 46, (262, 78), 26
    d = c2[0] - c1[0]; th = math.acos((r1 - r2) / d)
    out = ""
    for sg in (-1, 1):
        nx, ny = math.cos(th), sg * math.sin(th)
        out += L(c1[0] + r1 * nx, c1[1] + r1 * ny, c2[0] + r2 * nx, c2[1] + r2 * ny, "s a")
    out += C(*c1, r1, "s f1") + C(*c2, r2, "s f2") + D(*c1) + D(*c2)
    out += L(c1[0], c1[1] - r1, c1[0], c1[1] + r1, "s thin") + T(c1[0] + 6, c1[1] - 12, r"$D_1$", "t it", "start")
    out += L(c2[0], c2[1] - r2, c2[0], c2[1] + r2, "s thin") + T(c2[0] + 5, c2[1] - 6, r"$D_2$", "t it", "start")
    out += T(c1[0], 144, "Bánh dẫn", "t sm b") + T(c1[0], 160, r"$n_1$", "t it")
    out += T(c2[0], 144, "Bánh bị dẫn", "t sm b") + T(c2[0], 160, r"$n_2$", "t it")
    out += T(181, 26, "dây đai", "t sm a")
    return out

def pen():
    """Cấu tạo bút thử điện."""
    out = P([(24, 68), (66, 60), (66, 76)], "s f1")
    out += R(66, 55, 200, 26, "s", 6)
    out += R(92, 62, 40, 12, "s f1") + E(172, 68, 18, 8, "s a")
    zz = [(200 + i * 6, 68 + (6 if i % 2 else -6)) for i in range(9)]
    out += P([(196, 68)] + zz + [(252, 68)], "s thin", False)
    out += R(258, 53, 56, 30, "s f2", 4) + P([(272, 53), (272, 44), (330, 44), (330, 60)], "s", False)
    out += T(112, 34, "Điện trở", "t sm") + L(112, 38, 112, 62, "s thin")
    out += T(172, 34, "Đèn báo", "t sm") + L(172, 38, 172, 60, "s thin")
    out += T(308, 30, "Kẹp kim loại", "t sm")
    out += T(42, 104, "Đầu bút", "t sm") + L(42, 94, 44, 70, "s thin")
    out += T(130, 104, "Thân bút (cách điện)", "t sm") + L(130, 94, 130, 81, "s thin")
    out += T(226, 104, "Lò xo", "t sm") + L(226, 94, 226, 74, "s thin")
    out += T(296, 104, "Nắp bút", "t sm") + L(296, 94, 296, 83, "s thin")
    return out

def circuit():
    out = ""
    # dây: trái (pin ở giữa), trên (công tắc, cầu chì), phải (đèn), dưới
    out += L(40, 40, 40, 76) + L(40, 92, 40, 130)
    out += L(24, 76, 56, 76) + L(32, 92, 48, 92) + L(32, 93, 48, 93)
    out += T(50, 72, "+", "t sm", "start") + T(66, 88, "Nguồn (pin)", "t sm", "start")
    out += L(40, 40, 140, 40) + D(140, 40) + L(140, 40, 174, 22) + D(180, 40)
    out += T(160, 15, "Công tắc", "t sm")
    out += L(180, 40, 232, 40) + R(232, 34, 40, 12, "s f1") + L(232, 40, 272, 40, "s thin") + L(272, 40, 320, 40)
    out += T(252, 62, "Cầu chì", "t sm")
    out += L(320, 40, 320, 71) + C(320, 85, 14) + L(310, 75, 330, 95, "s thin") + L(330, 75, 310, 95, "s thin") + L(320, 99, 320, 130)
    out += T(300, 89, "Đèn (tải)", "t sm", "end")
    out += L(40, 130, 320, 130) + T(180, 148, "Dây dẫn", "t sm")
    return out

def steps5():
    """Quy trình thiết kế kĩ thuật 5 bước (2 hàng)."""
    it = [("1. Xác định", "vấn đề, tiêu chí"), ("2. Đề xuất,", "chọn giải pháp"), ("3. Xây dựng", "nguyên mẫu"),
          ("4. Thử nghiệm", "đánh giá"), ("5. Lập hồ sơ", "kĩ thuật")]
    w, h = 112, 46; pos = [(8, 18), (134, 18), (260, 18), (260, 96), (134, 96)]
    out = ""
    for i, ((a, b), (x, y)) in enumerate(zip(it, pos)):
        out += R(x, y, w, h, "s f1" if i % 2 == 0 else "s f2", 8) + T(x + w / 2, y + 20, a, "t b") + T(x + w / 2, y + 37, b, "t sm")
    out += Ar(120, 41, 134, 41) + Ar(246, 41, 260, 41) + Ar(345, 64, 345, 96) + Ar(260, 119, 246, 119)
    out += Ar(284, 96, 284, 64, "s d") + T(276, 85, "chưa đạt: cải tiến", "t sm a", "end")
    return out


G8 = [
# ===================== CHƯƠNG I =====================
CH(r"Chương I. Vẽ kĩ thuật", [
  r"Tiêu chuẩn trình bày bản vẽ kĩ thuật: khổ giấy, tỉ lệ, nét vẽ, ghi kích thước.",
  r"Hình chiếu vuông góc của khối đa diện, khối tròn xoay; đọc bản vẽ chi tiết, bản vẽ lắp, bản vẽ nhà.",
 ], [
 U(r"Bài 1. Tiêu chuẩn trình bày bản vẽ kĩ thuật", [
   r"<b>Bản vẽ kĩ thuật</b> trình bày thông tin kĩ thuật của sản phẩm (hình dạng, kích thước, yêu cầu kĩ thuật) theo các <b>tiêu chuẩn</b> thống nhất (TCVN, ISO), để mọi người làm kĩ thuật đều đọc hiểu giống nhau.",
   r"<b>Khổ giấy</b> (mm): A0 $1189 \times 841$; A1 $841 \times 594$; A2 $594 \times 420$; A3 $420 \times 297$; A4 $297 \times 210$. Khổ sau có được bằng cách chia đôi cạnh dài của khổ trước. Mỗi bản vẽ có <b>khung bản vẽ</b> và <b>khung tên</b> đặt ở góc phải phía dưới.",
   r"<b>Tỉ lệ</b> là tỉ số giữa kích thước đo trên hình biểu diễn và kích thước thực tương ứng: thu nhỏ (1:2, 1:5, 1:10…), nguyên hình (1:1), phóng to (2:1, 5:1…). Dù vẽ theo tỉ lệ nào, con số kích thước ghi trên bản vẽ luôn là <b>kích thước thực</b> của vật.",
   r"<b>Nét vẽ</b>: nét liền đậm (đường bao thấy, cạnh thấy); nét liền mảnh (đường kích thước, đường gióng, đường gạch mặt cắt); nét đứt mảnh (đường bao khuất, cạnh khuất); nét gạch dài – chấm mảnh (đường tâm, trục đối xứng).",
   r"<b>Ghi kích thước</b>: đường kích thước (nét liền mảnh, song song với phần tử được ghi, hai đầu có mũi tên); đường gióng (nét liền mảnh, vuông góc với đường kích thước, kẻ quá mũi tên khoảng 2–4 mm); chữ số kích thước ghi phía trên đường kích thước, đơn vị là <b>mm</b> (không ghi đơn vị). Đường kính ghi kí hiệu Ø, bán kính ghi kí hiệu R.",
  ], S(400, 130, lines_fig(), cap="Các loại nét vẽ thường dùng"),
  [(r"Tính kích thước theo tỉ lệ", r"Kích thước trên bản vẽ = kích thước thực × tỉ lệ. Ngược lại: kích thước thực = kích thước trên bản vẽ : tỉ lệ. Đổi về cùng đơn vị mm.",
    [(r"Một chiếc bàn dài 1,2 m được vẽ theo tỉ lệ 1:10. Trên bản vẽ, chiều dài bàn là bao nhiêu? Con số kích thước ghi trên bản vẽ là bao nhiêu?", [
      r"Đổi: $1{,}2$ m $= 1200$ mm.",
      r"Chiều dài trên bản vẽ: $1200 \cdot \dfrac{1}{10} = 120$ mm.",
      r"Con số kích thước luôn ghi kích thước thực: $1200$.",
      r"Vậy trên bản vẽ đoạn đó dài 120 mm nhưng con số ghi là 1200."]),
     (r"Trên bản vẽ tỉ lệ 2:1, một chi tiết đo được 36 mm. Kích thước thực của chi tiết là bao nhiêu?", [
      r"Tỉ lệ 2:1 là phóng to 2 lần: kích thước trên bản vẽ gấp 2 lần kích thước thực.",
      r"Kích thước thực: $36 : 2 = 18$ mm.",
      r"Vậy chi tiết thực dài 18 mm."])]),
   (r"Khổ giấy và nét vẽ", r"Nhớ kích thước khổ A0 và quy tắc chia đôi cạnh dài; xác định loại nét theo vai trò của đường (thấy, khuất, tâm, kích thước).",
    [(r"Từ một tờ A0 có thể cắt được bao nhiêu tờ A4? Cạnh thấy và cạnh khuất được vẽ bằng nét gì?", [
      r"A0 → A1 → A2 → A3 → A4: chia đôi 4 lần, số tờ là $2^4 = 16$.",
      r"Cạnh thấy vẽ bằng nét liền đậm; cạnh khuất vẽ bằng nét đứt mảnh.",
      r"Vậy một tờ A0 cắt được 16 tờ A4; cạnh thấy – nét liền đậm, cạnh khuất – nét đứt mảnh."])]),
  ]),
 U(r"Bài 2. Hình chiếu vuông góc", [
   r"<b>Phép chiếu vuông góc</b>: các tia chiếu song song với nhau và vuông góc với mặt phẳng chiếu. Hình nhận được trên mặt phẳng chiếu gọi là <b>hình chiếu</b>.",
   r"Ba mặt phẳng chiếu vuông góc với nhau: mặt phẳng chiếu đứng (chính diện), bằng (nằm ngang), cạnh (bên phải). Ba hình chiếu: <b>hình chiếu đứng</b> (hướng chiếu từ trước tới), <b>hình chiếu bằng</b> (từ trên xuống), <b>hình chiếu cạnh</b> (từ trái sang).",
   r"<b>Vị trí</b> (phương pháp góc chiếu thứ nhất): hình chiếu bằng đặt <b>dưới</b> hình chiếu đứng, hình chiếu cạnh đặt <b>bên phải</b> hình chiếu đứng. Hình chiếu đứng thể hiện chiều dài và chiều cao; hình chiếu bằng – chiều dài và chiều rộng; hình chiếu cạnh – chiều rộng và chiều cao.",
   r"<b>Khối đa diện</b> (giới hạn bởi các đa giác phẳng): hình hộp chữ nhật (3 hình chiếu đều là hình chữ nhật), hình lăng trụ đều, hình chóp đều (hình chiếu bằng là đa giác đều, hai hình chiếu kia là tam giác cân).",
   r"<b>Khối tròn xoay</b> (tạo ra khi quay một hình phẳng quanh một trục): hình trụ (2 hình chiếu là hình chữ nhật, 1 là hình tròn), hình nón (2 tam giác cân, 1 hình tròn), hình cầu (cả 3 hình chiếu là hình tròn bằng nhau). Cạnh bị che khuất vẽ nét đứt.",
  ], S(370, 186, lblock(), cap="Vật thể chữ L và ba hình chiếu vuông góc; cạnh khuất vẽ nét đứt"),
  [(r"Nhận dạng khối từ hình chiếu", r"Xem hình dạng của cả ba hình chiếu: hình tròn xuất hiện ⇒ khối tròn xoay (trụ, nón, cầu); toàn đa giác ⇒ khối đa diện. Đối chiếu với đặc điểm từng khối.",
    [(r"Một vật thể có hình chiếu đứng và hình chiếu cạnh là tam giác cân, hình chiếu bằng là hình tròn. Đó là khối gì?", [
      r"Có hình chiếu là hình tròn ⇒ khối tròn xoay.",
      r"Hai hình chiếu còn lại là tam giác cân (không phải hình chữ nhật, không phải hình tròn).",
      r"Vậy vật thể là hình nón (trục đặt thẳng đứng)."]),
     (r"Hình chiếu bằng là hình vuông có hai đường chéo, hai hình chiếu còn lại là tam giác cân. Đó là khối gì?", [
      r"Ba hình chiếu đều là đa giác ⇒ khối đa diện.",
      r"Hình chiếu bằng là hình vuông có các đường chéo (các cạnh bên hội tụ ở đỉnh) ⇒ đáy là hình vuông.",
      r"Vậy đó là hình chóp đều đáy vuông."])]),
   (r"Xác định vị trí và kích thước trên hình chiếu", r"Nhớ: đứng – trên trái, bằng – dưới đứng, cạnh – bên phải đứng; đứng (dài × cao), bằng (dài × rộng), cạnh (rộng × cao).",
    [(r"Một hình hộp chữ nhật dài 60 mm, rộng 40 mm, cao 30 mm. Hãy cho biết kích thước của ba hình chiếu.", [
      r"Hình chiếu đứng: hình chữ nhật $60 \times 30$ (dài × cao).",
      r"Hình chiếu bằng: hình chữ nhật $60 \times 40$ (dài × rộng), đặt dưới hình chiếu đứng.",
      r"Hình chiếu cạnh: hình chữ nhật $40 \times 30$ (rộng × cao), đặt bên phải hình chiếu đứng.",
      r"Vậy ba hình chiếu là các hình chữ nhật $60 \times 30$, $60 \times 40$ và $40 \times 30$."])]),
  ]),
 U(r"Bài 3. Bản vẽ chi tiết", [
   r"<b>Bản vẽ chi tiết</b> trình bày hình dạng, kích thước và yêu cầu kĩ thuật của một chi tiết máy; dùng để <b>chế tạo và kiểm tra</b> chi tiết.",
   r"Nội dung gồm 4 phần: <b>hình biểu diễn</b> (hình chiếu, hình cắt – thể hiện hình dạng); <b>kích thước</b> (các kích thước cần cho chế tạo); <b>yêu cầu kĩ thuật</b> (gia công, xử lí bề mặt, nhiệt luyện…); <b>khung tên</b> (tên chi tiết, vật liệu, tỉ lệ, cơ sở thiết kế…).",
   r"<b>Trình tự đọc</b>: (1) khung tên → (2) hình biểu diễn → (3) kích thước → (4) yêu cầu kĩ thuật. Khi đọc, trả lời: tên gọi, vật liệu, tỉ lệ; tên các hình chiếu; kích thước chung và kích thước các phần; yêu cầu gia công, xử lí.",
   r"Lưu ý: đường kính ghi Ø trước con số; lỗ hoặc phần bị che ở hình chiếu đứng vẽ bằng nét đứt; đường tâm, trục vẽ nét gạch dài – chấm.",
  ], S(380, 170, bushing(), cap="Bản vẽ chi tiết ống lót (đơn giản hoá)"),
  [(r"Đọc bản vẽ chi tiết", r"Đọc lần lượt theo trình tự: khung tên → hình biểu diễn → kích thước → yêu cầu kĩ thuật; ghi lại thông tin từng bước.",
    [(r"Đọc bản vẽ ống lót ở hình trên: tên, vật liệu, tỉ lệ, các hình biểu diễn và kích thước.", [
      r"Khung tên: tên chi tiết là ống lót, vật liệu thép, tỉ lệ 1:1.",
      r"Hình biểu diễn: hình chiếu đứng (hình chữ nhật, lỗ bên trong vẽ nét đứt) và hình chiếu cạnh (hai đường tròn đồng tâm).",
      r"Kích thước: chiều dài 30 mm, đường kính ngoài Ø28 mm, đường kính lỗ Ø16 mm.",
      r"Bề dày thành ống: $(28 - 16) : 2 = 6$ mm.",
      r"Vậy ống lót là ống thép dài 30 mm, đường kính ngoài 28 mm, lỗ 16 mm, thành dày 6 mm."])]),
  ]),
 U(r"Bài 4. Bản vẽ lắp", [
   r"<b>Bản vẽ lắp</b> diễn tả hình dạng, kết cấu của một sản phẩm và <b>vị trí tương quan</b> giữa các chi tiết; dùng trong thiết kế, lắp ráp và sử dụng sản phẩm.",
   r"Nội dung: <b>hình biểu diễn</b> (hình dạng, vị trí các chi tiết); <b>kích thước</b> (kích thước chung, kích thước lắp ráp giữa các chi tiết); <b>bảng kê</b> (số thứ tự, tên gọi, số lượng, vật liệu của từng chi tiết); <b>khung tên</b> (tên sản phẩm, tỉ lệ…).",
   r"<b>Trình tự đọc</b>: khung tên → bảng kê → hình biểu diễn → kích thước → phân tích chi tiết (vị trí từng chi tiết) → tổng hợp (trình tự tháo, lắp; công dụng sản phẩm).",
   r"So với bản vẽ chi tiết: bản vẽ lắp có thêm <b>bảng kê</b>, không có yêu cầu kĩ thuật gia công từng chi tiết; kích thước chủ yếu là kích thước chung và kích thước lắp.",
  ], S(360, 162, table(35, 14, [["STT", "Tên gọi chi tiết", "SL", "Vật liệu"], ["1", "Vòng đai", "2", "Thép"], ["2", "Đai ốc M10", "2", "Thép"], ["3", "Vòng đệm", "2", "Thép"], ["4", "Bu lông M10", "2", "Thép"]], [44, 130, 40, 76]), T(180, 154, "Bảng kê của bản vẽ lắp bộ vòng đai", "t sm it"), cap="Bảng kê trong bản vẽ lắp"),
  [(r"Đọc bảng kê và trình tự lắp", r"Từ bảng kê đếm số loại và tổng số chi tiết; từ hình biểu diễn xác định chi tiết nào lắp trước, chi tiết nào lắp sau (tháo theo thứ tự ngược lại).",
    [(r"Theo bảng kê bộ vòng đai ở trên, sản phẩm có mấy loại chi tiết và tổng cộng bao nhiêu chi tiết? Nêu trình tự lắp.", [
      r"Có 4 loại chi tiết: vòng đai, đai ốc, vòng đệm, bu lông.",
      r"Tổng số chi tiết: $2 + 2 + 2 + 2 = 8$.",
      r"Trình tự lắp: đặt hai nửa vòng đai ôm vật → luồn bu lông qua lỗ → lắp vòng đệm → vặn đai ốc.",
      r"Vậy bộ vòng đai có 4 loại, 8 chi tiết; tháo theo thứ tự ngược với khi lắp."])]),
  ]),
 U(r"Bài 5. Bản vẽ nhà", [
   r"<b>Bản vẽ nhà</b> gồm các hình biểu diễn (mặt bằng, mặt đứng, mặt cắt) và số liệu xác định hình dạng, kích thước, kết cấu của ngôi nhà; dùng để thiết kế và thi công.",
   r"<b>Mặt bằng</b> là hình cắt bằng (mặt phẳng cắt nằm ngang đi qua cửa sổ), thể hiện vị trí, kích thước tường, phòng, cửa đi, cửa sổ, đồ đạc – là hình biểu diễn <b>quan trọng nhất</b>. <b>Mặt đứng</b> là hình chiếu vuông góc mặt ngoài (thường là mặt chính), thể hiện hình dáng bên ngoài. <b>Mặt cắt</b> là hình cắt bằng mặt phẳng song song với mặt đứng hoặc mặt cạnh, thể hiện các bộ phận và kích thước theo chiều cao.",
   r"<b>Kí hiệu quy ước</b>: cửa đi một cánh (nét mảnh và cung tròn chỉ chiều mở), cửa đi hai cánh, cửa sổ đơn, cửa sổ kép, cầu thang… Kích thước ghi theo mm.",
   r"<b>Trình tự đọc</b>: khung tên (tên ngôi nhà, tỉ lệ) → hình biểu diễn (tên các hình) → kích thước (chung, từng phòng, từng bộ phận) → các bộ phận (số phòng, số cửa, khu phụ…).",
  ], S(380, 196, plan(), cap="Mặt bằng nhà một tầng (kích thước mm)"),
  [(r"Tính diện tích từ bản vẽ nhà", r"Đổi kích thước từ mm sang m (chia 1000) rồi nhân chiều dài với chiều rộng.",
    [(r"Ngôi nhà trên có kích thước chung $9000 \times 6000$; phòng khách chiếm $4500 \times 6000$. Tính diện tích cả nhà và phòng khách.", [
      r"Đổi: $9000$ mm $= 9$ m; $6000$ mm $= 6$ m; $4500$ mm $= 4{,}5$ m.",
      r"Diện tích cả nhà: $9 \cdot 6 = 54$ m².",
      r"Diện tích phòng khách: $4{,}5 \cdot 6 = 27$ m².",
      r"Vậy nhà rộng 54 m², phòng khách chiếm 27 m² (một nửa)."])]),
   (r"Nhận biết các hình biểu diễn", r"Hỏi: hình nào cho thấy cách bố trí các phòng (mặt bằng), hình dáng bên ngoài (mặt đứng), chiều cao các bộ phận (mặt cắt)?",
    [(r"Muốn biết chiều cao từ nền đến mái của ngôi nhà, em xem hình biểu diễn nào? Muốn biết số phòng thì xem hình nào?", [
      r"Chiều cao nền, tường, mái được thể hiện trên mặt cắt (và mặt đứng).",
      r"Số phòng, vị trí cửa thể hiện rõ nhất trên mặt bằng.",
      r"Vậy chiều cao xem mặt cắt; số phòng xem mặt bằng."])]),
  ]),
 ]),
# ===================== CHƯƠNG II =====================
CH(r"Chương II. Cơ khí", [
  r"Vật liệu cơ khí: kim loại đen, kim loại màu, vật liệu phi kim loại.",
  r"Truyền và biến đổi chuyển động; gia công cơ khí bằng tay; ngành nghề cơ khí.",
 ], [
 U(r"Bài 6. Vật liệu cơ khí", [
   r"<b>Kim loại đen</b>: thành phần chủ yếu là sắt (Fe) và cacbon (C). <b>Thép</b>: tỉ lệ cacbon $\le 2{,}14\%$ – cứng, dẻo, bền, dùng làm dụng cụ, chi tiết máy, kết cấu xây dựng. <b>Gang</b>: tỉ lệ cacbon $> 2{,}14\%$ – cứng, giòn, chịu nén tốt, dùng đúc vỏ máy, nắp cống, chảo.",
   r"<b>Kim loại màu</b>: không chứa (hoặc chứa rất ít) sắt; thường dùng ở dạng hợp kim. <b>Đồng và hợp kim đồng</b> (đồng thau, đồng thanh): dẫn điện, dẫn nhiệt tốt, chống ăn mòn – dùng làm dây điện, đồ trang trí. <b>Nhôm và hợp kim nhôm</b>: nhẹ, dẫn điện tốt, ít bị gỉ – dùng làm khung cửa, xoong nồi, vỏ máy bay.",
   r"<b>Vật liệu phi kim loại</b>: <b>chất dẻo nhiệt</b> (nóng chảy khi đun, tái chế được – chai nhựa, áo mưa), <b>chất dẻo nhiệt rắn</b> (không chảy lại khi đun – vỏ ổ cắm, tay cầm xoong); <b>cao su</b> (dẻo, đàn hồi, cách điện – lốp xe, ống dẫn, đệm).",
   r"Tính chất cần biết: cơ tính (cứng, dẻo, bền), lí tính (khối lượng riêng, nhiệt độ nóng chảy, tính dẫn điện, dẫn nhiệt), hoá tính (chống ăn mòn), tính công nghệ (khả năng gia công: đúc, rèn, hàn, cắt gọt).",
  ], S(400, 130, tree2("Vật liệu cơ khí", [("Kim loại đen", "thép, gang"), ("Kim loại màu", "đồng, nhôm"), ("Phi kim loại", "chất dẻo, cao su")], W=400, w=120, rw=150), cap="Phân loại vật liệu cơ khí"),
  [(r"Phân biệt gang và thép", r"So sánh tỉ lệ cacbon với mốc $2{,}14\%$: không quá $2{,}14\%$ là thép, lớn hơn là gang.",
    [(r"Hai mẫu kim loại đen có tỉ lệ cacbon lần lượt là $0{,}45\%$ và $3{,}5\%$. Mẫu nào là thép, mẫu nào là gang? Mẫu nào giòn hơn?", [
      r"$0{,}45\% \le 2{,}14\%$ ⇒ mẫu thứ nhất là thép.",
      r"$3{,}5\% > 2{,}14\%$ ⇒ mẫu thứ hai là gang.",
      r"Gang nhiều cacbon nên cứng và giòn hơn thép.",
      r"Vậy mẫu 0,45% C là thép, mẫu 3,5% C là gang và gang giòn hơn."])]),
   (r"Chọn vật liệu phù hợp", r"Xác định yêu cầu của sản phẩm (dẫn điện, nhẹ, cách điện, chịu lực, đàn hồi…) rồi chọn vật liệu có tính chất tương ứng.",
    [(r"Chọn vật liệu cho: lõi dây điện, vỏ dây điện, khung cửa sổ.", [
      r"Lõi dây điện cần dẫn điện tốt ⇒ đồng (hoặc nhôm).",
      r"Vỏ dây điện cần cách điện, mềm dẻo ⇒ chất dẻo (nhựa PVC) hoặc cao su.",
      r"Khung cửa sổ cần nhẹ, ít gỉ ⇒ hợp kim nhôm.",
      r"Vậy chọn: lõi đồng, vỏ chất dẻo, khung hợp kim nhôm."])]),
  ]),
 U(r"Bài 7. Truyền và biến đổi chuyển động", [
   r"<b>Vì sao cần truyền chuyển động</b>: các bộ phận của máy thường đặt xa nhau và có tốc độ quay khác nhau, nhưng đều được dẫn động từ một chuyển động ban đầu (động cơ).",
   r"<b>Truyền động ma sát – truyền động đai</b>: gồm bánh dẫn, bánh bị dẫn và dây đai; chuyển động truyền nhờ lực ma sát giữa dây đai và bánh đai. Tỉ số truyền: $i = \dfrac{n_2}{n_1} = \dfrac{D_1}{D_2}$ – bánh nào lớn hơn thì quay chậm hơn. Ưu điểm: êm, cấu tạo đơn giản; nhược: có thể trượt.",
   r"<b>Truyền động ăn khớp</b>: bộ truyền bánh răng, bộ truyền xích (xe đạp). Tỉ số truyền: $i = \dfrac{n_2}{n_1} = \dfrac{Z_1}{Z_2}$ ($Z$: số răng). Truyền chính xác, không trượt.",
   r"<b>Biến đổi chuyển động</b>: biến chuyển động quay thành tịnh tiến hoặc lắc. <b>Cơ cấu tay quay – con trượt</b> (quay ⇄ tịnh tiến: máy khâu, động cơ đốt trong); <b>cơ cấu tay quay – thanh lắc</b> (quay ⇄ lắc: máy dệt, xe tự đẩy).",
  ], S(360, 170, belt(), cap="Truyền động đai: bánh lớn quay chậm, bánh nhỏ quay nhanh"),
  [(r"Tính tỉ số truyền và tốc độ quay", r"Dùng $\dfrac{n_2}{n_1} = \dfrac{D_1}{D_2}$ (đai) hoặc $\dfrac{n_2}{n_1} = \dfrac{Z_1}{Z_2}$ (ăn khớp) ⇒ $n_2 = n_1 \cdot \dfrac{D_1}{D_2}$ hoặc $n_2 = n_1 \cdot \dfrac{Z_1}{Z_2}$.",
    [(r"Bánh dẫn có đường kính 60 cm quay 100 vòng/phút, bánh bị dẫn có đường kính 20 cm. Tính tỉ số truyền và tốc độ bánh bị dẫn.", [
      r"Tỉ số truyền: $i = \dfrac{D_1}{D_2} = \dfrac{60}{20} = 3$.",
      r"Tốc độ bánh bị dẫn: $n_2 = n_1 \cdot i = 100 \cdot 3 = 300$ vòng/phút.",
      r"Vậy $i = 3$, bánh bị dẫn quay 300 vòng/phút (nhanh gấp 3 lần)."]),
     (r"Xe đạp có đĩa 48 răng, líp 16 răng. Khi đạp đĩa quay 1 vòng thì líp (và bánh sau) quay mấy vòng?", [
      r"Đĩa là bánh dẫn ($Z_1 = 48$), líp là bánh bị dẫn ($Z_2 = 16$).",
      r"$i = \dfrac{Z_1}{Z_2} = \dfrac{48}{16} = 3$.",
      r"Đĩa quay 1 vòng ⇒ líp quay $1 \cdot 3 = 3$ vòng.",
      r"Vậy mỗi vòng đạp, bánh sau quay 3 vòng."])]),
   (r"Nhận biết cơ cấu biến đổi chuyển động", r"Xác định chuyển động vào (thường là quay) và chuyển động ra (tịnh tiến hay lắc) để gọi tên cơ cấu.",
    [(r"Trong máy khâu đạp chân, bàn đạp lắc qua lại làm bánh đà quay; kim máy chuyển động lên xuống. Đó là những cơ cấu nào?", [
      r"Bàn đạp lắc → bánh đà quay: cơ cấu tay quay – thanh lắc (thanh lắc là khâu dẫn).",
      r"Trục quay → kim lên xuống (tịnh tiến): cơ cấu tay quay – con trượt.",
      r"Vậy máy khâu dùng cả cơ cấu tay quay – thanh lắc và tay quay – con trượt."])]),
  ]),
 U(r"Bài 8. Gia công cơ khí bằng tay", [
   r"<b>Dụng cụ</b>: đo và kiểm tra (thước lá, thước cặp, ê ke, thước đo góc); vạch dấu (mũi vạch, chấm dấu, búa); kẹp chặt (ê tô, kìm); gia công (cưa, đục, dũa, khoan, búa).",
   r"<b>Quy trình chung</b>: đo kích thước → vạch dấu → kẹp phôi trên ê tô → cưa hoặc đục bỏ phần thừa → dũa cho phẳng, đúng kích thước → khoan lỗ (nếu cần) → kiểm tra.",
   r"<b>Kĩ thuật</b>: cưa – đứng thẳng, tay phải nắm cán, tay trái giữ đầu khung, đẩy cưa đi thì ấn, kéo về thì nhẹ tay; dũa – hai tay ấn đều khi đẩy, kéo về không ấn để mặt dũa phẳng. Thước cặp đo được kích thước ngoài, trong, chiều sâu với độ chính xác 0,1 mm (hoặc 0,05; 0,02 mm).",
   r"<b>An toàn</b>: kẹp phôi chắc chắn; không dùng dũa, cưa không có cán hoặc cán bị vỡ; không thổi phoi bằng miệng, không dùng tay gạt phoi; khi cưa sắp đứt phải đẩy cưa nhẹ, đỡ phần sắp rơi.",
  ], S(420, 110, flow([("Đo", "thước cặp"), ("Vạch dấu", "mũi vạch"), ("Cưa, đục", "bỏ phần thừa"), ("Dũa, khoan", "hoàn thiện")], W=420, ws=92, gap=14, y=22), T(210, 98, "Trình tự gia công một chi tiết bằng tay", "t sm it"), cap="Quy trình gia công cơ khí bằng tay"),
  [(r"Đọc kết quả thước cặp", r"Kết quả = số mm nguyên trên thước chính (vạch ngay trước vạch 0 của du xích) + (số thứ tự vạch du xích trùng với một vạch thước chính) × độ chính xác.",
    [(r"Thước cặp độ chính xác 0,1 mm: vạch 0 của du xích nằm sau vạch 23 mm của thước chính, vạch thứ 7 của du xích trùng với một vạch thước chính. Đọc kết quả.", [
      r"Phần nguyên: $23$ mm.",
      r"Phần lẻ: $7 \cdot 0{,}1 = 0{,}7$ mm.",
      r"Kết quả: $23 + 0{,}7 = 23{,}7$ mm.",
      r"Vậy kích thước đo được là 23,7 mm."])]),
   (r"Sắp xếp quy trình, nhận ra thao tác sai", r"Đối chiếu với trình tự đo → vạch dấu → kẹp → cưa/đục → dũa → kiểm tra và các quy tắc an toàn.",
    [(r"Bạn Nam cưa một thanh thép: kẹp thanh thép lỏng, cưa xong thì thổi mạt sắt cho sạch. Chỉ ra chỗ sai.", [
      r"Kẹp phôi lỏng làm phôi rung, lưỡi cưa dễ gãy, gây nguy hiểm ⇒ phải kẹp chặt trên ê tô.",
      r"Thổi mạt sắt có thể làm mạt bắn vào mắt ⇒ phải dùng chổi lông quét.",
      r"Vậy Nam sai ở hai chỗ: kẹp phôi không chặt và dùng miệng thổi phoi."])]),
  ]),
 U(r"Bài 9. Ngành nghề phổ biến trong lĩnh vực cơ khí", [
   r"<b>Kĩ sư cơ khí</b>: nghiên cứu, thiết kế, tổ chức chế tạo, vận hành, bảo dưỡng máy móc, thiết bị cơ khí. Đào tạo ở các trường đại học kĩ thuật.",
   r"<b>Kĩ thuật viên kĩ thuật cơ khí</b>: hỗ trợ kĩ sư nghiên cứu, thiết kế; lắp đặt, kiểm tra, sửa chữa thiết bị. Đào tạo ở cao đẳng, trung cấp.",
   r"<b>Thợ cơ khí</b> (thợ cơ khí chế tạo, thợ lắp ráp, thợ sửa chữa, thợ hàn, thợ tiện, thợ phay…): trực tiếp gia công, lắp ráp, sửa chữa máy móc. Đào tạo nghề ở cao đẳng, trung cấp nghề.",
   r"<b>Phẩm chất, năng lực phù hợp</b>: sức khoẻ tốt, khéo tay, cẩn thận, kiên trì, yêu thích kĩ thuật; học tốt Toán, Vật lí, Công nghệ; đọc được bản vẽ kĩ thuật; tuân thủ an toàn lao động.",
  ], S(400, 130, tree2("Nghề cơ khí", [("Kĩ sư", "thiết kế, chế tạo"), ("Kĩ thuật viên", "hỗ trợ, lắp đặt"), ("Thợ cơ khí", "gia công, sửa chữa")], W=400, w=120, rw=130), cap="Các nhóm nghề trong lĩnh vực cơ khí"),
  [(r"Xác định nghề theo mô tả công việc", r"Thiết kế, nghiên cứu ⇒ kĩ sư; hỗ trợ kĩ thuật, lắp đặt, kiểm tra ⇒ kĩ thuật viên; trực tiếp gia công, sửa chữa ⇒ thợ cơ khí.",
    [(r"Anh Minh làm việc ở xưởng, hằng ngày dùng máy tiện để gia công trục, bạc theo bản vẽ. Anh làm nghề gì? Cần những phẩm chất nào?", [
      r"Công việc: trực tiếp gia công chi tiết trên máy tiện.",
      r"Đó là thợ cơ khí (thợ tiện).",
      r"Cần: đọc được bản vẽ, khéo tay, cẩn thận, chính xác, tuân thủ an toàn lao động.",
      r"Vậy anh Minh là thợ tiện – một nghề thuộc nhóm thợ cơ khí."])]),
  ]),
 ]),
# ===================== CHƯƠNG III =====================
CH(r"Chương III. An toàn điện", [
  r"Nguyên nhân gây tai nạn điện và biện pháp phòng tránh.",
  r"Dụng cụ, thiết bị bảo vệ an toàn điện; sơ cứu người bị tai nạn điện.",
 ], [
 U(r"Bài 10. Nguyên nhân gây tai nạn điện", [
   r"Dòng điện chạy qua cơ thể có thể gây co giật, bỏng, ngừng tim, ngừng thở, thậm chí tử vong. Mức nguy hiểm phụ thuộc cường độ dòng điện, đường đi qua cơ thể và thời gian tiếp xúc.",
   r"<b>Bốn nguyên nhân chính</b>: (1) chạm trực tiếp vào vật mang điện (dây trần, ổ cắm, phích cắm hở); (2) chạm vào vật đã bị nhiễm điện (vỏ kim loại của đồ dùng điện bị rò điện); (3) vi phạm khoảng cách an toàn với lưới điện cao áp, trạm biến áp; (4) đến gần dây điện bị đứt rơi xuống đất.",
   r"<b>Biện pháp phòng tránh</b>: không chạm tay vào ổ điện, dây điện hở; kiểm tra cách điện của đồ dùng; nối đất vỏ kim loại; không thả diều, trèo cột gần đường dây cao áp; thấy dây điện đứt thì tránh xa và báo người lớn, điện lực.",
   r"Lưu ý: không dùng tay ướt chạm vào thiết bị điện; ngắt nguồn điện trước khi sửa chữa; không cắm quá nhiều thiết bị vào cùng một ổ cắm.",
  ], S(420, 130, tree2("Nguyên nhân tai nạn điện", [("Tiếp xúc", "vật mang điện"), ("Rò điện", "vỏ máy kim loại"), ("Lưới cao áp", "đến quá gần"), ("Dây đứt", "rơi xuống đất")], W=420, w=100, rw=200, kc="t"), cap="Bốn nguyên nhân chính gây tai nạn điện"),
  [(r"Nhận diện tình huống nguy hiểm", r"Xét xem người có chạm vào vật mang điện, vật nhiễm điện, ở gần lưới cao áp hoặc dây đứt hay không; nêu nguyên nhân và cách phòng tránh.",
    [(r"Sau cơn bão, một đoạn dây điện bị đứt nằm trên vũng nước ở đường đi học. Em cần làm gì?", [
      r"Dây điện đứt rơi xuống đất (nước) có thể làm vùng xung quanh nhiễm điện ⇒ nguy hiểm khi đến gần.",
      r"Không lại gần, không chạm vào dây hay vũng nước; đi đường khác.",
      r"Báo ngay cho người lớn hoặc công ty điện lực để xử lí.",
      r"Vậy em phải tránh xa dây đứt và báo cho người lớn, điện lực."])]),
  ]),
 U(r"Bài 11. Dụng cụ, thiết bị bảo vệ an toàn điện", [
   r"<b>Vật liệu, dụng cụ cách điện</b>: thảm cao su, găng tay cao su, ủng cao su cách điện, giá cách điện; kìm, tua vít có chuôi bọc cách điện. Dùng khi sửa chữa, kiểm tra điện.",
   r"<b>Bút thử điện</b> (kiểm tra vật có điện hay không). Cấu tạo: đầu bút (kim loại), điện trở, đèn báo, lò xo, thân bút cách điện, nắp bút có kẹp kim loại. Cách dùng: tay chạm vào kẹp kim loại ở nắp bút, đầu bút chạm vào vật cần kiểm tra; đèn báo sáng ⇒ vật có điện. Tuyệt đối không chạm tay vào đầu bút.",
   r"<b>Thiết bị bảo vệ</b>: <b>cầu chì</b> (dây chảy bị đứt khi dòng điện quá lớn – quá tải, ngắn mạch); <b>aptomat (CB)</b> tự ngắt khi quá tải, ngắn mạch, đóng lại được; <b>aptomat chống giật</b> (chống dòng rò, ELCB/RCBO) tự ngắt khi có dòng điện rò qua người hoặc ra vỏ máy.",
   r"Khi sử dụng cần chọn thiết bị bảo vệ có dòng điện định mức phù hợp; kiểm tra dụng cụ cách điện không thủng, rách trước khi dùng.",
  ], S(380, 116, pen(), cap="Cấu tạo bút thử điện"),
  [(r"Sử dụng bút thử điện", r"Cầm bút, ngón tay chạm kẹp kim loại; đầu bút chạm vào vị trí cần thử; đèn sáng ⇒ có điện. Thử cả hai lỗ ổ cắm để tìm dây pha (lửa).",
    [(r"Dùng bút thử điện kiểm tra một ổ cắm: chạm lỗ bên trái đèn không sáng, lỗ bên phải đèn sáng. Kết luận gì?", [
      r"Lỗ làm đèn sáng nối với dây pha (dây lửa) – có điện áp so với đất.",
      r"Lỗ không làm đèn sáng nối với dây trung tính (dây nguội).",
      r"Ổ cắm có điện bình thường; khi sửa phải ngắt nguồn trước.",
      r"Vậy lỗ phải là dây pha, lỗ trái là dây trung tính và ổ cắm có điện."])]),
   (r"Chọn thiết bị bảo vệ", r"Xác định nguy cơ cần bảo vệ: quá tải, ngắn mạch ⇒ cầu chì hoặc aptomat; điện giật do dòng rò ⇒ aptomat chống giật.",
    [(r"Gia đình muốn lắp thiết bị cho bình nóng lạnh để tự ngắt điện khi vỏ bình bị rò điện. Nên chọn thiết bị nào?", [
      r"Nguy cơ chính là dòng điện rò ra vỏ bình, có thể gây điện giật.",
      r"Cầu chì, aptomat thường chỉ ngắt khi quá tải hoặc ngắn mạch, không phát hiện dòng rò nhỏ.",
      r"Vậy nên lắp aptomat chống giật (chống dòng rò) cho bình nóng lạnh."])]),
  ]),
 U(r"Bài 12. Sơ cứu người bị tai nạn điện", [
   r"<b>Bước 1 – Tách nạn nhân ra khỏi nguồn điện</b>: nhanh chóng ngắt cầu dao, aptomat, rút phích cắm; nếu không ngắt được thì đứng trên vật cách điện khô (ván gỗ, thảm cao su), dùng vật cách điện khô (gậy gỗ, tre) gạt dây điện ra. Tuyệt đối không chạm tay trực tiếp vào nạn nhân khi chưa tách khỏi nguồn điện.",
   r"<b>Bước 2 – Kiểm tra</b> tình trạng nạn nhân: còn tỉnh hay không, còn thở hay không. Gọi ngay cấp cứu <b>115</b>.",
   r"<b>Bước 3 – Sơ cứu</b>: nạn nhân tỉnh ⇒ đặt nằm nơi thoáng, theo dõi, đưa đến cơ sở y tế. Nạn nhân bất tỉnh, ngừng thở ⇒ đặt nằm ngửa trên mặt phẳng cứng, thực hiện <b>ép tim ngoài lồng ngực</b> kết hợp <b>hô hấp nhân tạo</b> (thổi ngạt) theo chu kì 30 lần ép tim – 2 lần thổi ngạt, cho đến khi nạn nhân tự thở hoặc nhân viên y tế đến.",
   r"Hô hấp nhân tạo: nâng cằm, ngửa đầu để thông đường thở, bịt mũi nạn nhân, thổi hơi vào miệng. Ép tim: hai bàn tay chồng lên nhau đặt ở giữa ngực, ấn sâu khoảng 5 cm, tốc độ 100–120 lần/phút.",
  ], S(430, 110, flow([("Ngắt điện", "tách nạn nhân"), ("Kiểm tra", "tỉnh? thở?"), ("Sơ cứu", "ép tim, thổi ngạt"), ("Gọi 115", "đưa đi viện")], W=430, ws=[96, 90, 112, 90], gap=14, y=22), T(215, 98, "Không chạm tay trần vào nạn nhân khi còn dính điện", "t sm a"), cap="Các bước sơ cứu người bị điện giật"),
  [(r"Xử lí tình huống điện giật", r"Thực hiện đúng thứ tự: tách khỏi nguồn điện an toàn → kiểm tra → sơ cứu phù hợp, gọi 115.",
    [(r"Một người bị điện giật, tay còn dính vào dây điện hở; cầu dao ở xa không kịp ngắt. Em làm gì?", [
      r"Không chạm trực tiếp vào người bị nạn vì em cũng sẽ bị giật.",
      r"Đứng trên tấm ván gỗ khô, dùng gậy tre (gỗ) khô gạt dây điện ra khỏi người bị nạn; đồng thời gọi người lớn ngắt điện.",
      r"Kiểm tra nạn nhân; nếu ngừng thở thì ép tim, thổi ngạt và gọi 115.",
      r"Vậy phải tách nạn nhân bằng vật cách điện khô trước rồi mới sơ cứu."])]),
   (r"Tính số lần ép tim, thổi ngạt", r"Mỗi chu kì gồm 30 lần ép tim và 2 lần thổi ngạt; nhân với số chu kì.",
    [(r"Thực hiện 5 chu kì hồi sinh tim phổi thì có bao nhiêu lần ép tim và thổi ngạt?", [
      r"Ép tim: $30 \cdot 5 = 150$ lần.",
      r"Thổi ngạt: $2 \cdot 5 = 10$ lần.",
      r"Vậy 5 chu kì gồm 150 lần ép tim và 10 lần thổi ngạt."])]),
  ]),
 ]),
# ===================== CHƯƠNG IV =====================
CH(r"Chương IV. Kĩ thuật điện", [
  r"Cấu trúc chung của mạch điện; mạch điện điều khiển đơn giản dùng mô đun cảm biến.",
  r"Lắp ráp mạch điện điều khiển đơn giản; ngành nghề trong lĩnh vực kĩ thuật điện.",
 ], [
 U(r"Bài 13. Cấu trúc chung của mạch điện", [
   r"<b>Mạch điện</b> là tập hợp các phần tử (nguồn điện, phụ tải, thiết bị đóng cắt, điều khiển, bảo vệ, dây dẫn) được nối với nhau để dòng điện chạy qua, thực hiện một chức năng nhất định.",
   r"Các thành phần: <b>nguồn điện</b> (pin, acquy, lưới điện – cung cấp năng lượng); <b>thiết bị đóng cắt, điều khiển</b> (công tắc, nút ấn, rơ le… – đóng, ngắt, điều khiển mạch); <b>thiết bị bảo vệ</b> (cầu chì, aptomat); <b>phụ tải</b> (đèn, quạt, bếp… – tiêu thụ điện năng biến thành dạng năng lượng khác); <b>dây dẫn</b> nối các phần tử.",
   r"<b>Sơ đồ mạch điện</b> dùng kí hiệu quy ước: nguồn pin (vạch dài là cực dương, vạch ngắn là cực âm), công tắc, cầu chì (hình chữ nhật có dây xuyên qua), bóng đèn (vòng tròn có dấu ×).",
   r"Phụ tải có công suất $P$ dùng điện áp $U$ thì cường độ dòng điện $I = \dfrac{P}{U}$ – căn cứ để chọn dây dẫn, cầu chì phù hợp.",
  ], S(360, 156, circuit(), cap="Sơ đồ mạch điện đơn giản"),
  [(r"Xác định thành phần của mạch điện", r"Với mỗi phần tử hỏi: nó cung cấp điện (nguồn), tiêu thụ điện (tải), đóng cắt – điều khiển, bảo vệ hay chỉ dẫn điện?",
    [(r"Mạch đèn học gồm: phích cắm vào ổ điện 220 V, dây điện, công tắc, bóng đèn LED. Phân loại các phần tử.", [
      r"Nguồn điện: lưới điện 220 V (qua ổ cắm, phích cắm).",
      r"Thiết bị đóng cắt: công tắc. Phụ tải: bóng đèn LED.",
      r"Truyền dẫn: dây điện.",
      r"Vậy mạch có đủ nguồn, công tắc, phụ tải và dây dẫn (bảo vệ nhờ cầu chì/aptomat của nhà)."])]),
   (r"Tính dòng điện để chọn cầu chì", r"Tính $I = \dfrac{P}{U}$ rồi chọn cầu chì (aptomat) có dòng định mức lớn hơn một chút.",
    [(r"Một bếp điện 1100 W – 220 V. Tính dòng điện định mức của bếp. Nên chọn cầu chì 3 A hay 6 A?", [
      r"$I = \dfrac{P}{U} = \dfrac{1100}{220} = 5$ A.",
      r"Cầu chì 3 A nhỏ hơn 5 A ⇒ bị đứt ngay khi bếp hoạt động bình thường.",
      r"Cầu chì 6 A lớn hơn một chút so với 5 A ⇒ phù hợp.",
      r"Vậy dòng định mức là 5 A, nên chọn cầu chì 6 A."])]),
  ]),
 U(r"Bài 14. Mạch điện điều khiển đơn giản", [
   r"<b>Mạch điện điều khiển</b> dùng để đóng, cắt, thay đổi chế độ làm việc của phụ tải theo yêu cầu (bằng tay hoặc tự động). Cấu trúc: <b>nguồn điện → khối điều khiển → phụ tải</b>.",
   r"<b>Mô đun cảm biến</b> là bộ phận nhận biết sự thay đổi của môi trường và tự động điều khiển phụ tải. Ví dụ: <b>cảm biến ánh sáng</b> (quang trở – điện trở giảm khi ánh sáng mạnh) bật đèn khi trời tối; <b>cảm biến nhiệt độ</b> bật quạt, báo cháy khi nóng; <b>cảm biến độ ẩm</b> bật bơm tưới khi đất khô.",
   r"Mô đun cảm biến thường gồm: cảm biến, mạch xử lí (có biến trở để chỉnh <b>ngưỡng</b> tác động) và <b>rơ le</b> đóng – cắt mạch phụ tải. Nhờ rơ le, mạch điều khiển điện áp thấp (5 V, 12 V) có thể đóng cắt phụ tải 220 V.",
   r"Ứng dụng: đèn đường tự bật khi tối, hệ thống tưới cây tự động, báo cháy, quạt thông gió tự động trong nhà thông minh.",
  ], S(420, 110, flow([("Nguồn điện", "pin, adapter"), ("Mô đun cảm biến", "cảm biến + rơ le"), ("Phụ tải", "đèn, quạt, bơm")], W=420, ws=[112, 142, 112], gap=22, y=20), T(210, 96, "Cảm biến nhận tín hiệu → rơ le đóng / cắt phụ tải", "t sm it"), cap="Cấu trúc mạch điện điều khiển dùng mô đun cảm biến"),
  [(r"Chọn cảm biến và mô tả hoạt động", r"Xác định đại lượng môi trường cần theo dõi (ánh sáng, nhiệt độ, độ ẩm) ⇒ loại cảm biến; mô tả khi vượt ngưỡng thì rơ le đóng/cắt phụ tải nào.",
    [(r"Thiết kế mạch tự động bật bơm tưới khi đất trong chậu cây bị khô. Chọn cảm biến và mô tả nguyên lí.", [
      r"Đại lượng cần theo dõi: độ ẩm đất ⇒ dùng mô đun cảm biến độ ẩm.",
      r"Đất khô (độ ẩm dưới ngưỡng) ⇒ mạch xử lí cho rơ le đóng ⇒ bơm chạy.",
      r"Đất đủ ẩm ⇒ rơ le ngắt ⇒ bơm dừng. Chỉnh biến trở để đặt ngưỡng phù hợp với loại cây.",
      r"Vậy mạch gồm nguồn – mô đun cảm biến độ ẩm (có rơ le) – máy bơm."])]),
  ]),
 U(r"Bài 15. Lắp ráp mạch điện điều khiển đơn giản", [
   r"<b>Chuẩn bị</b>: nguồn điện (pin, bộ đổi nguồn), mô đun cảm biến (ánh sáng, nhiệt độ hoặc độ ẩm), phụ tải (đèn, còi, quạt nhỏ), dây nối, đế đèn; dụng cụ: kìm, tua vít, đồng hồ vạn năng, băng dính cách điện.",
   r"<b>Quy trình lắp ráp</b>: (1) tìm hiểu sơ đồ nguyên lí, sơ đồ lắp ráp; (2) kiểm tra linh kiện; (3) nối nguồn vào mô đun (đúng cực + / –); (4) nối phụ tải vào tiếp điểm rơ le; (5) kiểm tra mối nối, vận hành thử và chỉnh ngưỡng.",
   r"<b>Kiểm tra – vận hành</b>: thay đổi điều kiện môi trường (che sáng, làm nóng, làm ẩm) để xem phụ tải có bật/tắt đúng không. Nếu không hoạt động: kiểm tra nguồn, cực tính, mối nối, ngưỡng đặt trên biến trở.",
   r"<b>An toàn</b>: chỉ lắp khi đã ngắt nguồn; mối nối chắc chắn, bọc cách điện; nếu phụ tải dùng điện 220 V phải có người lớn, giáo viên hướng dẫn.",
  ], S(420, 110, flow([("Đọc sơ đồ", "nguyên lí, lắp"), ("Chuẩn bị", "linh kiện"), ("Lắp mạch", "nối dây"), ("Kiểm tra", "vận hành thử")], W=420, ws=92, gap=16, y=22), T(210, 98, "Quy trình lắp ráp mạch điện điều khiển", "t sm it"), cap="Quy trình lắp ráp mạch điện"),
  [(r"Tìm lỗi khi mạch không hoạt động", r"Kiểm tra lần lượt: nguồn → cực tính → mối nối → rơ le, ngưỡng đặt → phụ tải.",
    [(r"Lắp mạch đèn tự bật khi trời tối, che kín cảm biến nhưng đèn không sáng (đèn báo nguồn trên mô đun vẫn sáng). Tìm nguyên nhân có thể.", [
      r"Đèn báo nguồn sáng ⇒ mô đun đã có điện, nguồn và cực tính đúng.",
      r"Kiểm tra ngưỡng: có thể biến trở đặt ngưỡng quá thấp ⇒ chỉnh lại.",
      r"Kiểm tra mối nối phụ tải với tiếp điểm rơ le và bản thân bóng đèn.",
      r"Vậy lỗi nằm ở ngưỡng đặt, mối nối phụ tải hoặc bóng đèn, cần kiểm tra lần lượt."])]),
  ]),
 U(r"Bài 16. Ngành nghề phổ biến trong lĩnh vực kĩ thuật điện", [
   r"<b>Kĩ sư điện</b>: nghiên cứu, thiết kế, chỉ đạo xây dựng, vận hành hệ thống điện (sản xuất, truyền tải, phân phối điện), thiết bị điện. <b>Kĩ sư điện tử</b>: nghiên cứu, thiết kế, chế tạo thiết bị, hệ thống điện tử, viễn thông.",
   r"<b>Kĩ thuật viên kĩ thuật điện</b>: hỗ trợ kĩ sư; lắp đặt, kiểm tra, sửa chữa hệ thống, thiết bị điện. Đào tạo ở cao đẳng, trung cấp.",
   r"<b>Thợ điện</b> (thợ lắp đặt điện trong nhà, thợ đường dây, thợ sửa chữa thiết bị điện, điện tử): trực tiếp lắp đặt, bảo dưỡng, sửa chữa.",
   r"<b>Phẩm chất phù hợp</b>: cẩn thận, tỉ mỉ, kỉ luật, tuân thủ nghiêm quy tắc an toàn điện; học tốt Toán, Vật lí, Công nghệ; sức khoẻ tốt, không sợ độ cao (thợ đường dây).",
  ], S(440, 130, tree2("Nghề kĩ thuật điện", [("Kĩ sư điện", "hệ thống điện"), ("Kĩ sư điện tử", "thiết bị điện tử"), ("Kĩ thuật viên", "lắp đặt, kiểm tra"), ("Thợ điện", "lắp, sửa chữa")], W=440, w=106, rw=170, kc="t"), cap="Các nghề phổ biến trong lĩnh vực kĩ thuật điện"),
  [(r"Tư vấn chọn nghề", r"Đối chiếu sở thích, năng lực, điều kiện sức khoẻ của người học với yêu cầu và môi trường làm việc của từng nghề.",
    [(r"Bạn Lan học tốt Toán, Vật lí, thích thiết kế mạch điện tử và lập trình cho thiết bị. Nên tìm hiểu nghề nào? Học ở đâu?", [
      r"Sở thích thiết kế, chế tạo thiết bị điện tử phù hợp với công việc của kĩ sư điện tử.",
      r"Năng lực Toán, Vật lí tốt đáp ứng yêu cầu học đại học khối kĩ thuật.",
      r"Có thể học ngành Kĩ thuật điện tử – viễn thông ở các trường đại học kĩ thuật.",
      r"Vậy Lan nên tìm hiểu nghề kĩ sư điện tử."])]),
  ]),
 ]),
# ===================== CHƯƠNG V =====================
CH(r"Chương V. Thiết kế kĩ thuật", [
  r"Mục đích, vai trò của thiết kế kĩ thuật; một số ngành nghề liên quan.",
  r"Quy trình thiết kế kĩ thuật và vận dụng để thiết kế một sản phẩm đơn giản.",
 ], [
 U(r"Bài 17. Khái quát về thiết kế kĩ thuật", [
   r"<b>Thiết kế kĩ thuật</b> là quá trình tạo ra giải pháp (sản phẩm, quy trình, hệ thống) đáp ứng một nhu cầu hoặc giải quyết một vấn đề kĩ thuật; kết quả thường được thể hiện bằng bản vẽ, mô hình, nguyên mẫu và hồ sơ kĩ thuật.",
   r"<b>Mục đích</b>: hình thành ý tưởng, xác định hình dạng, cấu tạo, vật liệu, kích thước của sản phẩm để chế tạo được; cải tiến sản phẩm cũ cho tốt hơn.",
   r"<b>Vai trò</b>: <b>phát triển sản phẩm</b> (tạo ra sản phẩm mới, tiện ích hơn); <b>phát triển công nghệ</b> (đổi mới quy trình, máy móc); góp phần nâng cao chất lượng cuộc sống, tiết kiệm tài nguyên, bảo vệ môi trường.",
   r"<b>Ngành nghề liên quan</b>: kĩ sư thiết kế (cơ khí, điện, điện tử…), kiến trúc sư (thiết kế công trình), nhà thiết kế công nghiệp (thiết kế kiểu dáng sản phẩm), nhà thiết kế thời trang…",
  ], S(400, 130, tree2("Vai trò của thiết kế kĩ thuật", [("Sản phẩm", "tạo mới, cải tiến"), ("Công nghệ", "đổi mới quy trình"), ("Cuộc sống", "tiện ích, bền vững")], W=400, w=120, rw=210), cap="Vai trò của thiết kế kĩ thuật"),
  [(r"Nhận biết vai trò của thiết kế", r"Xét sản phẩm/giải pháp mới mang lại gì: sản phẩm mới, công nghệ mới hay lợi ích cho đời sống, môi trường.",
    [(r"Chiếc quạt điện được thiết kế lại: thêm điều khiển từ xa, động cơ tiết kiệm điện hơn. Việc thiết kế này có vai trò gì?", [
      r"Thêm điều khiển từ xa ⇒ sản phẩm tiện ích hơn (phát triển sản phẩm).",
      r"Động cơ tiết kiệm điện ⇒ áp dụng công nghệ mới, tiết kiệm năng lượng.",
      r"Người dùng thuận tiện hơn, giảm tiền điện, giảm tác động môi trường.",
      r"Vậy thiết kế lại quạt giúp phát triển sản phẩm, công nghệ và nâng cao chất lượng cuộc sống."])]),
  ]),
 U(r"Bài 18. Quy trình thiết kế kĩ thuật", [
   r"<b>Bước 1. Xác định vấn đề, xây dựng tiêu chí</b>: tìm hiểu nhu cầu, nêu rõ vấn đề cần giải quyết và các tiêu chí sản phẩm phải đạt (chức năng, kích thước, vật liệu, chi phí, thẩm mĩ, an toàn).",
   r"<b>Bước 2. Tìm hiểu tổng quan, đề xuất và lựa chọn giải pháp</b>: tìm hiểu các sản phẩm, giải pháp đã có; đề xuất nhiều phương án, so sánh theo tiêu chí để chọn phương án tốt nhất.",
   r"<b>Bước 3. Xây dựng nguyên mẫu</b>: vẽ phác, lập bản vẽ, chế tạo mô hình hoặc sản phẩm mẫu. <b>Bước 4. Thử nghiệm, đánh giá</b>: kiểm tra nguyên mẫu theo các tiêu chí; nếu chưa đạt thì quay lại điều chỉnh, cải tiến. <b>Bước 5. Lập hồ sơ kĩ thuật</b>: bản vẽ, thuyết minh, hướng dẫn sử dụng.",
   r"Quy trình mang tính <b>lặp lại</b>: sau thử nghiệm có thể quay về các bước trước để cải tiến. Khi làm dự án thiết kế (giá để bút, đèn học, giá sách…) cần lập kế hoạch, phân công và trình bày sản phẩm.",
  ], S(380, 156, steps5(), cap="Quy trình thiết kế kĩ thuật năm bước"),
  [(r"Vận dụng quy trình thiết kế", r"Lần lượt trả lời theo 5 bước: vấn đề và tiêu chí → các phương án, chọn phương án → nguyên mẫu → thử nghiệm, đánh giá → hồ sơ.",
    [(r"Thiết kế một giá để bút từ vật liệu tái chế. Hãy nêu công việc ở mỗi bước.", [
      r"Bước 1: bàn học bừa bộn ⇒ cần giá để bút; tiêu chí: chứa được khoảng 10 bút, chắc chắn, đẹp, dùng vật liệu tái chế, chi phí thấp.",
      r"Bước 2: tham khảo mẫu có sẵn; phương án: ống giấy, hộp sữa, chai nhựa; chọn ống giấy cứng ghép 3 ngăn vì chắc, dễ làm.",
      r"Bước 3: vẽ phác, ghi kích thước; cắt, dán, trang trí thành sản phẩm mẫu.",
      r"Bước 4: cắm thử bút, kiểm tra độ vững; nếu đổ thì làm đế rộng hơn.",
      r"Bước 5: lập hồ sơ gồm bản vẽ, danh sách vật liệu, các bước làm.",
      r"Vậy sản phẩm được hoàn thiện qua đủ 5 bước của quy trình thiết kế kĩ thuật."])]),
   (r"Xác định bước trong quy trình", r"Đọc mô tả công việc và đối chiếu với nội dung của từng bước.",
    [(r"Nhóm em đặt chiếc đèn học tự làm lên bàn, đo độ sáng và thấy chưa đủ, nên thay bóng có công suất phù hợp hơn. Đây là bước nào?", [
      r"Công việc là kiểm tra sản phẩm mẫu theo tiêu chí (độ sáng).",
      r"Phát hiện chưa đạt rồi điều chỉnh, cải tiến.",
      r"Vậy đây là bước 4 – thử nghiệm, đánh giá (kèm quay lại điều chỉnh nguyên mẫu)."])]),
  ]),
 ]),
]

G = {"8": G8}
