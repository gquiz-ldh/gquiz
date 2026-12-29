# Sổ tay Công nghệ 10 – Thiết kế và Công nghệ (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Công nghệ"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

# ---------- hàm vẽ phụ (chép từ ks_cn8, có bổ sung) ----------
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

def tree2(root, kids, W=360, w=100, y0=12, rw=150):
    """Sơ đồ cây 1 gốc – nhiều nhánh, căn theo W."""
    n = len(kids); step = W / n
    out = R(W / 2 - rw / 2, y0, rw, 30, "s f1", 8) + T(W / 2, y0 + 20, root, "t b")
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(W / 2, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 46, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 77, a, "t b") + (T(cx, y0 + 95, b, "t sm") if b else "")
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
    m = (x1 + x2) / 2
    return Ar(m, y, x1, y, "s thin") + Ar(m, y, x2, y, "s thin") + T(m, y + ty, txt, "t sm")

def dim_v(x, y1, y2, txt, tx=-6):
    m = (y1 + y2) / 2
    return Ar(x, m, x, y1, "s thin") + Ar(x, m, x, y2, "s thin") + T(x + tx, m + 4, txt, "t sm", "end" if tx < 0 else "start")

def hatch(x, y, w, h, step=8):
    """Đường gạch gạch 45° (nét mảnh) trong hình chữ nhật."""
    out = ""; c = -h + step / 2
    while c < w:
        t0, t1 = max(0, -c), min(h, w - c)
        if t1 > t0: out += L(x + c + t0, y + h - t0, x + c + t1, y + h - t1, "s thin")
        c += step
    return out

def hatch_circle(cx, cy, r, step=8):
    out = ""; c = -r * 1.4 + step / 2
    while c < r * 1.414:
        if abs(c) / math.sqrt(2) < r:
            mx, my = cx + c / 2, cy + c / 2; hl = math.sqrt(r * r - c * c / 2) / math.sqrt(2)
            out += L(mx - hl, my + hl, mx + hl, my - hl, "s thin")
        c += step
    return out

# ---------- các hình ----------
def system_fig():
    out = flow([("Đầu vào", "lệnh, năng lượng"), ("Xử lí", "biến đổi"), ("Đầu ra", "kết quả")], W=400, ws=110, gap=26, y=20)
    out += L(336, 66, 336, 96, "s d") + L(336, 96, 200, 96, "s d") + Ar(200, 96, 200, 67, "s d")
    out += T(268, 114, "phản hồi (chỉ có ở hệ thống kín)", "t sm a")
    return out

def lines_fig():
    rows = [("s", "Nét liền đậm: đường bao thấy, cạnh thấy"), ("s thin", "Nét liền mảnh: đường kích thước, gióng, gạch mặt cắt"),
            ("s d", "Nét đứt mảnh: đường bao khuất, cạnh khuất"), (None, "Nét gạch dài – chấm mảnh: đường tâm, trục")]
    out = ""
    for i, (c, t) in enumerate(rows):
        y = 24 + i * 30
        out += (L(16, y, 96, y, c) if c else dashdot(16, y, 96, y)) + T(106, y + 4, t, "t sm", "start")
    return out

def lblock():
    """Vật thể chữ L và ba hình chiếu (phương pháp góc chiếu thứ nhất)."""
    k = 1.6; x0, y0 = 30, 96
    front = P([(x0, y0), (x0 + 60 * k, y0), (x0 + 60 * k, y0 - 20 * k), (x0 + 25 * k, y0 - 20 * k), (x0 + 25 * k, y0 - 40 * k), (x0, y0 - 40 * k)])
    ty = 112
    top = R(x0, ty, 60 * k, 40 * k) + L(x0 + 25 * k, ty, x0 + 25 * k, ty + 40 * k)
    sx = 152
    side = R(sx, y0 - 40 * k, 40 * k, 40 * k) + L(sx, y0 - 20 * k, sx + 40 * k, y0 - 20 * k)
    V = [(0, 0, 0), (60, 0, 0), (60, 0, 20), (25, 0, 20), (25, 0, 40), (0, 0, 40),
         (0, 40, 0), (60, 40, 0), (60, 40, 20), (25, 40, 20), (25, 40, 40), (0, 40, 40)]
    ed = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 6),
          (0, 6), (1, 7), (2, 8), (3, 9), (4, 10), (5, 11)]
    sol, _ = solid(V, ed, hidden=[(0, 6), (6, 7), (6, 11)], ox=262, oy=120, k=1.1)
    labs = T(78, 22, "Hình chiếu đứng", "t sm a") + T(184, 22, "Hình chiếu cạnh", "t sm a") + T(132, 140, "Hình chiếu bằng", "t sm a", "start")
    return front + top + side + sol + labs + T(310, 146, "Vật thể", "t sm")

def section_fig():
    out = hatch(40, 30, 130, 30) + hatch(40, 100, 130, 30)
    out += R(40, 30, 130, 100) + L(40, 60, 170, 60) + L(40, 100, 170, 100) + dashdot(30, 80, 180, 80)
    out += T(105, 152, "Hình cắt toàn bộ (ống lót)", "t sm")
    out += R(225, 40, 150, 30) + dashdot(215, 55, 385, 55)
    out += L(300, 28, 300, 36) + L(300, 74, 300, 82) + T(306, 34, "A", "t sm", "start")
    out += hatch_circle(300, 112, 18) + C(300, 112, 18) + dashdot(276, 112, 324, 112) + dashdot(300, 88, 300, 136)
    out += T(330, 110, "A – A", "t sm", "start") + T(300, 152, "Mặt cắt rời của trục", "t sm")
    return out

def axo_fig():
    out = ""
    O = (100, 95)
    for ang, nm in ((90, "Z'"), (210, "X'"), (330, "Y'")):
        x = O[0] + 72 * math.cos(math.radians(ang)); y = O[1] - 72 * math.sin(math.radians(ang))
        out += Ar(O[0], O[1], x, y, "s")
        out += T(x + (12 if ang == 90 else (-6 if ang == 210 else 6)), y + (6 if ang == 90 else 14), nm, "t it")
    out += T(O[0] - 10, O[1] - 6, "O'", "t it", "end") + T(100, 20, "Vuông góc đều", "t sm b")
    out += T(100, 160, "góc trục 120°; p = q = r = 1", "t sm")
    O = (300, 95)
    for ang, nm in ((90, "Z'"), (180, "X'"), (315, "Y'")):
        x = O[0] + 72 * math.cos(math.radians(ang)); y = O[1] - 72 * math.sin(math.radians(ang))
        out += Ar(O[0], O[1], x, y, "s")
        out += T(x + (12 if ang == 90 else (-2 if ang == 180 else 8)), y + (6 if ang == 90 else (-8 if ang == 180 else 10)), nm, "t it")
    out += T(O[0] + 8, O[1] - 8, "O'", "t it", "start") + T(300, 20, "Xiên góc cân", "t sm b")
    out += T(300, 160, "X'O'Z' = 90°; p = r = 1, q = 0,5", "t sm")
    return out

def persp_fig():
    F = (240, 40)
    out = L(10, 40, 390, 40, "s thin") + T(12, 32, "Đường chân trời", "t sm", "start") + D(*F, "dot a") + T(248, 32, "F (điểm tụ)", "t sm a", "start")
    fr = [(80, 90), (170, 90), (170, 150), (80, 150)]
    t = 0.38
    bk = [(x + t * (F[0] - x), y + t * (F[1] - y)) for x, y in fr]
    for p in fr: out += L(*p, *F, "s d")
    out += P(fr, "s f1") + L(*fr[0], *bk[0]) + L(*fr[1], *bk[1]) + L(*fr[2], *bk[2]) + L(*bk[0], *bk[1]) + L(*bk[1], *bk[2])
    out += T(125, 166, "Mặt trước song song mặt tranh", "t sm")
    out += T(330, 120, "Các cạnh vuông góc", "t sm") + T(330, 136, "mặt tranh hội tụ về F", "t sm")
    return out

def thread_fig():
    out = L(40, 40, 250, 40) + L(40, 100, 250, 100) + L(40, 40, 40, 100) + L(250, 40, 250, 100) + L(130, 40, 130, 100)
    out += L(130, 48, 250, 48, "s thin") + L(130, 92, 250, 92, "s thin") + dashdot(30, 70, 262, 70)
    out += T(190, 30, "Đỉnh ren: nét liền đậm", "t sm")
    out += L(205, 92, 205, 108, "s thin") + T(205, 120, "Chân ren: nét liền mảnh", "t sm")
    out += L(130, 100, 112, 124, "s thin") + T(100, 136, "Giới hạn ren", "t sm")
    out += C(330, 70, 30) + arc(330, 70, 22, 0, 270, "s thin") + dashdot(292, 70, 368, 70) + dashdot(330, 32, 330, 108)
    out += T(330, 22, "Hình chiếu cạnh", "t sm a") + T(330, 136, "Vòng chân ren 3/4", "t sm")
    return out

def bushing():
    k = 3; x0, cy = 64, 86
    L_, Do, Di = 30 * k, 28 * k, 16 * k
    out = R(x0, cy - Do / 2, L_, Do) + L(x0, cy - Di / 2, x0 + L_, cy - Di / 2, "s d") + L(x0, cy + Di / 2, x0 + L_, cy + Di / 2, "s d")
    out += dashdot(x0 - 10, cy, x0 + L_ + 10, cy)
    out += dim_h(x0, x0 + L_, 32, "30") + L(x0, 28, x0, cy - Do / 2 - 2, "s thin") + L(x0 + L_, 28, x0 + L_, cy - Do / 2 - 2, "s thin")
    out += dim_v(46, cy - Do / 2, cy + Do / 2, "Ø28") + L(42, cy - Do / 2, x0 - 2, cy - Do / 2, "s thin") + L(42, cy + Do / 2, x0 - 2, cy + Do / 2, "s thin")
    cx2 = 232
    out += C(cx2, cy, Do / 2) + C(cx2, cy, Di / 2) + dashdot(cx2 - 52, cy, cx2 + 52, cy) + dashdot(cx2, cy - 52, cx2, cy + 52)
    out += T(cx2 + 14, cy - 8, "Ø16", "t sm", "start")
    kx = 296
    out += R(kx, 104, 80, 54, "s thin") + L(kx, 122, kx + 80, 122, "s thin") + L(kx, 140, kx + 80, 140, "s thin")
    out += T(kx + 40, 117, "ỐNG LÓT", "t sm b") + T(kx + 40, 135, "Thép", "t sm") + T(kx + 40, 153, "Tỉ lệ 1:1", "t sm")
    out += T(kx + 40, 96, "Khung tên", "t sm a")
    return out

def plan():
    out = L(40, 20, 92, 20) + L(132, 20, 300, 20)
    out += R(92, 17, 40, 6, "s thin") + L(92, 20, 132, 20, "s thin")
    out += L(40, 20, 40, 160) + L(300, 20, 300, 160)
    out += L(40, 160, 76, 160) + L(112, 160, 300, 160)
    out += L(76, 160, 76, 124, "s thin") + arc(76, 160, 36, 0, 90, "s thin")
    out += L(170, 20, 170, 40) + L(170, 70, 170, 160)
    out += L(170, 70, 200, 70, "s thin") + arc(170, 70, 30, 0, 90, "s thin")
    out += L(170, 100, 214, 100) + L(254, 100, 300, 100)
    out += T(105, 96, "Phòng khách", "t sm b") + T(248, 56, "Phòng ngủ", "t sm b") + T(235, 136, "Bếp", "t sm b")
    out += dim_h(40, 300, 182, "9000", -4) + dim_v(322, 20, 160, "6000", 6)
    out += L(40, 164, 40, 186, "s thin") + L(300, 164, 300, 186, "s thin") + L(304, 20, 326, 20, "s thin") + L(304, 160, 326, 160, "s thin")
    return out

def steps5():
    it = [("1. Xác định", "vấn đề, tiêu chí"), ("2. Đề xuất,", "chọn giải pháp"), ("3. Xây dựng", "nguyên mẫu"),
          ("4. Thử nghiệm", "đánh giá"), ("5. Lập hồ sơ", "kĩ thuật")]
    w, h = 112, 46; pos = [(8, 18), (134, 18), (260, 18), (260, 96), (134, 96)]
    out = ""
    for i, ((a, b), (x, y)) in enumerate(zip(it, pos)):
        out += R(x, y, w, h, "s f1" if i % 2 == 0 else "s f2", 8) + T(x + w / 2, y + 20, a, "t b") + T(x + w / 2, y + 37, b, "t sm")
    out += Ar(120, 41, 134, 41) + Ar(246, 41, 260, 41) + Ar(345, 64, 345, 96) + Ar(260, 119, 246, 119)
    out += Ar(284, 96, 284, 64, "s d") + T(276, 85, "chưa đạt: cải tiến", "t sm a", "end")
    return out

def timeline():
    out = Ar(14, 74, 410, 74, "s")
    data = [("Lần 1", "Cuối TK XVIII", "Máy hơi nước", "cơ giới hoá"), ("Lần 2", "Cuối TK XIX", "Điện năng", "dây chuyền"),
            ("Lần 3", "Nửa sau TK XX", "Máy tính", "tự động hoá"), ("Lần 4", "Đầu TK XXI", "AI, IoT", "số hoá, kết nối")]
    for i, (a, b, c, d) in enumerate(data):
        x = 62 + i * 100
        out += D(x, 74, "dot a") + T(x, 30, a, "t b") + T(x, 52, b, "t sm") + T(x, 98, c, "t sm b") + T(x, 116, d, "t sm")
    return out

def sci_fig():
    out = flow([("Khoa học", "khám phá quy luật"), ("Kĩ thuật", "ứng dụng nguyên lí"), ("Công nghệ", "biến đổi vật liệu")], W=440, ws=128, gap=22, y=16)
    out += L(375, 62, 375, 92, "s d") + L(375, 92, 65, 92, "s d") + Ar(65, 92, 65, 63, "s d")
    out += T(220, 110, "Công nghệ tạo công cụ mới thúc đẩy khoa học, kĩ thuật", "t sm a")
    return out

def cad_fig():
    out = flow([("Thiết lập", "khổ giấy, lớp nét"), ("Vẽ hình", "Line, Circle"), ("Ghi kích thước", "chú thích"), ("In, lưu", "xuất bản vẽ")], W=440, ws=[100, 92, 112, 84], gap=16, y=20)
    out += T(220, 96, "Quy trình lập bản vẽ kĩ thuật bằng phần mềm CAD", "t sm it")
    return out

def addsub_fig():
    out = R(30, 30, 90, 60, "s f2") + R(52, 50, 46, 40, "s f1") + T(75, 108, "Cắt gọt: bỏ bớt", "t sm") + T(75, 124, "vật liệu (tạo phoi)", "t sm")
    for i in range(6): out += R(250, 90 - i * 10, 100 - i * 8, 10, "s f1" if i % 2 else "s f2")
    out += Ar(380, 40, 380, 85, "s a") + T(384, 36, "", "t sm")
    out += T(300, 108, "In 3D: đắp từng lớp", "t sm") + T(300, 124, "(công nghệ đắp dần)", "t sm")
    out += T(202, 64, "so với", "t sm it")
    return out

def eval_table():
    rows = [["Tiêu chí", "Trọng số", "Máy A", "Máy B"], ["Hiệu quả", "0,4", "8", "7"], ["Độ tin cậy", "0,3", "6", "9"], ["Kinh tế", "0,2", "7", "6"], ["Môi trường", "0,1", "5", "8"]]
    return table(40, 12, rows, [110, 90, 70, 70])

G10 = [
# ===================== CHƯƠNG I =====================
CH(r"Chương I. Đại cương về công nghệ (Công nghệ 10 – Thiết kế và Công nghệ)", [
  r"Khoa học, kĩ thuật, công nghệ và mối quan hệ; công nghệ với tự nhiên, con người, xã hội.",
  r"Hệ thống kĩ thuật; một số công nghệ phổ biến và công nghệ mới; đánh giá công nghệ; các cuộc cách mạng công nghiệp.",
 ], [
 U(r"Bài 1. Công nghệ và đời sống", [
   r"<b>Khoa học</b> là hệ thống tri thức về bản chất, quy luật của tự nhiên, xã hội, tư duy (ví dụ: định luật cảm ứng điện từ). <b>Kĩ thuật</b> là việc ứng dụng các nguyên lí khoa học để thiết kế, chế tạo, vận hành máy móc, công trình (ví dụ: chế tạo máy phát điện). <b>Công nghệ</b> là giải pháp, quy trình, bí quyết kĩ thuật, có hoặc không kèm công cụ, phương tiện, dùng để biến đổi nguồn lực (vật liệu, năng lượng, thông tin) thành sản phẩm.",
   r"<b>Mối quan hệ</b>: khoa học là cơ sở cho kĩ thuật và công nghệ; kĩ thuật biến nguyên lí khoa học thành thiết bị, sản phẩm; công nghệ là cách làm ra sản phẩm hàng loạt. Ngược lại, công nghệ và kĩ thuật tạo ra công cụ mới (kính hiển vi điện tử, máy tính…) giúp khoa học phát triển.",
   r"<b>Công nghệ với tự nhiên</b>: khai thác tài nguyên, có thể gây ô nhiễm (khí thải, chất thải nhựa) nhưng cũng có công nghệ xử lí chất thải, năng lượng sạch giúp bảo vệ môi trường. <b>Với con người</b>: nâng cao năng suất, giải phóng lao động nặng nhọc, cải thiện sức khoẻ; nhưng có thể gây lệ thuộc, mất việc làm ở một số nghề. <b>Với xã hội</b>: thay đổi cách sản xuất, giao tiếp, học tập, đòi hỏi người lao động có kĩ năng mới.",
   r"Lưu ý hay nhầm: một phát minh (định luật, hiện tượng) là thành tựu <b>khoa học</b>; một thiết bị cụ thể là sản phẩm <b>kĩ thuật</b>; cách thức sản xuất ra sản phẩm (quy trình, phương pháp) mới là <b>công nghệ</b>.",
  ], S(440, 122, sci_fig(), cap="Mối quan hệ giữa khoa học, kĩ thuật và công nghệ"),
  [(r"Phân biệt khoa học – kĩ thuật – công nghệ", r"Hỏi: đó là <i>hiểu biết về quy luật</i> (khoa học), <i>thiết bị, công trình chế tạo dựa trên nguyên lí</i> (kĩ thuật) hay <i>cách thức, quy trình biến đổi vật liệu, năng lượng, thông tin thành sản phẩm</i> (công nghệ)?",
    [(r"Xếp các nội dung sau vào khoa học, kĩ thuật hay công nghệ: (a) định luật Ohm; (b) chế tạo động cơ điện; (c) quy trình hàn điện nối hai tấm thép.", [
      r"(a) Định luật Ohm mô tả quy luật giữa cường độ dòng điện, hiệu điện thế và điện trở ⇒ khoa học.",
      r"(b) Chế tạo động cơ điện là ứng dụng nguyên lí điện từ để làm ra thiết bị ⇒ kĩ thuật.",
      r"(c) Hàn điện là phương pháp, quy trình gia công nối kim loại ⇒ công nghệ.",
      r"Vậy (a) khoa học, (b) kĩ thuật, (c) công nghệ."])]),
   (r"Phân tích tác động của công nghệ", r"Nêu cả mặt tích cực và tiêu cực đối với tự nhiên, con người, xã hội; đề xuất cách hạn chế mặt tiêu cực.",
    [(r"Phân tích tác động của công nghệ sản xuất túi ni lông.", [
      r"Tích cực: túi rẻ, nhẹ, bền, tiện dụng, sản xuất hàng loạt nhanh.",
      r"Tiêu cực: túi khó phân huỷ (hàng trăm năm), gây ô nhiễm đất, nước, đại dương, hại sinh vật; đốt sinh khí độc.",
      r"Giải pháp: hạn chế dùng, tái chế, chuyển sang túi phân huỷ sinh học, túi vải, túi giấy.",
      r"Vậy công nghệ sản xuất túi ni lông mang lại tiện ích nhưng gây hại môi trường, cần sử dụng có trách nhiệm."])]),
  ]),
 U(r"Bài 2. Hệ thống kĩ thuật", [
   r"<b>Hệ thống kĩ thuật</b> là tập hợp các phần tử có liên kết với nhau, cùng thực hiện một nhiệm vụ kĩ thuật. Cấu trúc chung gồm ba phần: <b>đầu vào</b> (năng lượng, vật liệu, tín hiệu, lệnh) → <b>bộ phận xử lí</b> (biến đổi) → <b>đầu ra</b> (sản phẩm, chuyển động, kết quả).",
   r"Ví dụ: hệ thống đèn cầu thang: đầu vào là tín hiệu từ cảm biến chuyển động; xử lí là mạch điều khiển; đầu ra là đèn sáng. Xe đạp: đầu vào là lực đạp; xử lí là bộ truyền xích (đĩa – xích – líp); đầu ra là bánh sau quay.",
   r"<b>Hệ thống mở (mạch hở)</b>: không có tín hiệu phản hồi, đầu ra không ảnh hưởng tới quá trình điều khiển (máy giặt chạy theo thời gian định sẵn, quạt điện bật số). <b>Hệ thống kín (mạch kín)</b>: có bộ phận đo đầu ra và gửi <b>tín hiệu phản hồi</b> về bộ xử lí để tự điều chỉnh (bàn là có rơ le nhiệt, điều hoà giữ nhiệt độ, tủ lạnh có thermostat).",
   r"Hệ thống kĩ thuật lớn có thể gồm nhiều hệ thống con (ô tô gồm hệ thống động lực, truyền động, phanh, lái, điện…). Phần tử hỏng có thể làm cả hệ thống ngừng hoạt động.",
  ], S(400, 124, system_fig(), cap="Cấu trúc hệ thống kĩ thuật: đầu vào – xử lí – đầu ra; hệ thống kín có thêm phản hồi"),
  [(r"Phân tích cấu trúc hệ thống kĩ thuật", r"Xác định cái gì đi vào (đầu vào), bộ phận nào biến đổi (xử lí), kết quả là gì (đầu ra); có tín hiệu đo đầu ra quay về điều chỉnh không ⇒ kín hay mở.",
    [(r"Phân tích hệ thống điều hoà nhiệt độ giữ phòng ở 26 °C.", [
      r"Đầu vào: điện năng và lệnh đặt nhiệt độ 26 °C từ điều khiển.",
      r"Xử lí: mạch điều khiển và máy nén làm lạnh môi chất.",
      r"Đầu ra: luồng khí lạnh làm giảm nhiệt độ phòng.",
      r"Cảm biến nhiệt đo nhiệt độ phòng gửi về mạch điều khiển để bật/tắt máy nén ⇒ có phản hồi.",
      r"Vậy điều hoà là hệ thống kĩ thuật kín (có phản hồi)."]),
     (r"Một quạt điện bật số 2 thì chạy mãi với tốc độ đó, không phụ thuộc nhiệt độ phòng. Đó là hệ thống mở hay kín?", [
      r"Đầu vào: điện và lệnh chọn số; xử lí: động cơ và mạch chọn tốc độ; đầu ra: cánh quạt quay.",
      r"Không có bộ phận đo kết quả đầu ra gửi về để điều chỉnh.",
      r"Vậy quạt điện thông thường là hệ thống mở."])]),
  ]),
 U(r"Bài 3. Một số công nghệ phổ biến", [
   r"<b>Công nghệ luyện kim</b>: tách kim loại từ quặng. Luyện gang trong lò cao từ quặng sắt, than cốc và chất trợ dung; luyện thép bằng cách giảm hàm lượng cacbon trong gang (thép có $\le 2{,}14\%$ C, gang có $> 2{,}14\%$ C). Luyện kim màu: nhôm, đồng…",
   r"<b>Công nghệ đúc</b>: nấu chảy kim loại rồi rót vào khuôn có hình dạng sản phẩm, để nguội thu vật đúc (đúc khuôn cát, đúc áp lực). <b>Gia công cắt gọt</b>: lấy đi một phần vật liệu dưới dạng <b>phoi</b> bằng dụng cụ cắt (tiện, phay, khoan, bào, mài). <b>Gia công áp lực</b>: dùng ngoại lực làm kim loại biến dạng dẻo, <b>không tạo phoi</b> (rèn, dập, cán, kéo). <b>Hàn</b>: nối các chi tiết kim loại bằng cách nung nóng chỗ nối đến chảy (hoặc dẻo), khi nguội tạo mối hàn liền khối.",
   r"<b>Công nghệ sản xuất điện năng</b>: nhiệt điện (đốt than, khí → hơi nước quay tua bin), thuỷ điện (thế năng của nước), điện hạt nhân (năng lượng phân hạch), điện gió, điện mặt trời (pin quang điện). Điện năng được truyền tải bằng lưới điện cao áp để giảm hao phí.",
   r"<b>Công nghệ điện – quang</b> (điện → ánh sáng: đèn LED, đèn huỳnh quang), <b>điện – nhiệt</b> (điện → nhiệt: bàn là, nồi cơm điện), <b>điện – cơ</b> (điện → cơ năng: động cơ điện trong quạt, máy bơm).",
  ], S(420, 130, tree2("Công nghệ cơ khí", [("Luyện kim", "gang, thép"), ("Đúc", "rót vào khuôn"), ("Cắt gọt", "tạo phoi"), ("Áp lực", "rèn, dập"), ("Hàn", "nối liền")], W=420, w=78, rw=160), cap="Một số công nghệ phổ biến trong cơ khí"),
  [(r"Nhận biết công nghệ chế tạo", r"Có kim loại lỏng rót khuôn ⇒ đúc; có phoi ⇒ cắt gọt; biến dạng bằng lực, không phoi ⇒ áp lực; nối chi tiết bằng nhiệt ⇒ hàn; chuyển hoá điện năng ⇒ xem dạng năng lượng đầu ra.",
    [(r"Cho biết công nghệ dùng trong mỗi trường hợp: (a) làm lưỡi dao bằng cách nung đỏ thép rồi đập; (b) khoan lỗ trên tấm thép; (c) quạt điện; (d) nồi cơm điện.", [
      r"(a) Nung đỏ rồi đập, thép biến dạng dẻo, không tạo phoi ⇒ gia công áp lực (rèn).",
      r"(b) Khoan tạo phoi ⇒ gia công cắt gọt.",
      r"(c) Quạt điện biến điện năng thành cơ năng ⇒ công nghệ điện – cơ.",
      r"(d) Nồi cơm điện biến điện năng thành nhiệt năng ⇒ công nghệ điện – nhiệt.",
      r"Vậy (a) áp lực, (b) cắt gọt, (c) điện – cơ, (d) điện – nhiệt."])]),
   (r"Phân biệt gang và thép", r"Dựa vào hàm lượng cacbon: $\le 2{,}14\%$ là thép, $> 2{,}14\%$ là gang. Gang giòn, đúc tốt; thép dẻo, bền, rèn được.",
    [(r"Một hợp kim sắt – cacbon chứa 3,5% cacbon. Đó là gang hay thép? Nên gia công bằng đúc hay rèn?", [
      r"$3{,}5\% > 2{,}14\%$ ⇒ đó là gang.",
      r"Gang cứng, giòn nên khó rèn, nhưng có tính đúc tốt.",
      r"Vậy đó là gang, nên chế tạo chi tiết bằng phương pháp đúc."])]),
  ]),
 U(r"Bài 4. Một số công nghệ mới", [
   r"<b>Công nghệ nano</b>: phân tích, chế tạo, ứng dụng vật liệu ở kích thước nanomet ($1\ \text{nm} = 10^{-9}$ m), tạo vật liệu có tính chất đặc biệt (siêu bền, kháng khuẩn, tự làm sạch). <b>Công nghệ vật liệu mới</b>: composite, vật liệu thông minh, gốm kĩ thuật.",
   r"<b>CAD/CAM/CNC</b>: thiết kế trên máy tính (CAD), lập trình gia công (CAM), máy công cụ điều khiển số (CNC) tự động gia công chính xác. <b>In 3D</b> (sản xuất đắp dần, <i>additive manufacturing</i>): tạo vật thể từ mô hình 3D bằng cách đắp từng lớp vật liệu; khác với cắt gọt (bớt dần vật liệu).",
   r"<b>Năng lượng tái tạo</b>: mặt trời, gió, sinh khối… sạch, không cạn kiệt. <b>Internet vạn vật (IoT)</b>: các thiết bị gắn cảm biến kết nối Internet, trao đổi dữ liệu (nhà thông minh, nông nghiệp thông minh). <b>Robot thông minh</b>, <b>trí tuệ nhân tạo (AI)</b>: máy có khả năng học, nhận dạng, ra quyết định.",
   r"Đặc điểm chung của công nghệ mới: dựa trên thành tựu khoa học mới, năng suất và độ chính xác cao, tiết kiệm vật liệu – năng lượng, thân thiện môi trường, có xu hướng tự động hoá và kết nối.",
  ], S(420, 136, addsub_fig(), cap="Cắt gọt (bớt vật liệu) so với in 3D (đắp từng lớp)"),
  [(r"Nhận diện công nghệ mới trong ứng dụng", r"Tìm dấu hiệu: kích thước nano; mô hình máy tính → máy gia công tự động (CAD/CAM/CNC); đắp lớp (in 3D); thiết bị kết nối Internet (IoT); máy tự học, nhận dạng (AI).",
    [(r"Một vườn rau có cảm biến độ ẩm gửi dữ liệu qua Internet về điện thoại, hệ thống tự bật bơm tưới khi đất khô. Đây là ứng dụng công nghệ nào?", [
      r"Cảm biến đo độ ẩm và gửi dữ liệu qua Internet ⇒ các thiết bị kết nối, trao đổi dữ liệu.",
      r"Hệ thống tự điều khiển bơm từ xa dựa trên dữ liệu.",
      r"Vậy đây là ứng dụng Internet vạn vật (IoT) trong nông nghiệp thông minh."]),
     (r"Vì sao in 3D tiết kiệm vật liệu hơn cắt gọt khi làm một chi tiết rỗng phức tạp?", [
      r"Cắt gọt bắt đầu từ phôi đặc, phải bỏ đi phần vật liệu thừa thành phoi.",
      r"In 3D chỉ đắp vật liệu đúng vào vị trí cần có của chi tiết.",
      r"Vậy in 3D tiết kiệm vật liệu và làm được hình dạng phức tạp, rỗng bên trong."])]),
  ]),
 U(r"Bài 5. Đánh giá công nghệ", [
   r"<b>Đánh giá công nghệ</b> là đưa ra nhận định về một công nghệ dựa trên các tiêu chí, để lựa chọn, sử dụng, cải tiến phù hợp. Bốn tiêu chí cơ bản: <b>hiệu quả</b> (năng suất, chất lượng sản phẩm), <b>độ tin cậy</b> (hoạt động ổn định, ít hỏng hóc), <b>kinh tế</b> (chi phí đầu tư, vận hành, giá thành), <b>môi trường</b> (mức độ ô nhiễm, tiết kiệm tài nguyên).",
   r"<b>Đánh giá sản phẩm công nghệ</b> dựa trên: chức năng, cấu tạo, tính năng kĩ thuật (thông số), tính thẩm mĩ, độ bền, giá thành, an toàn cho người dùng và môi trường.",
   r"Khi so sánh nhiều phương án có thể cho điểm từng tiêu chí và nhân <b>trọng số</b> (mức độ quan trọng): điểm tổng $= \sum (\text{trọng số} \times \text{điểm})$; phương án có điểm tổng cao hơn được ưu tiên.",
   r"Lưu ý: tiêu chí quan trọng thay đổi theo hoàn cảnh (gia đình thu nhập thấp coi trọng giá; vùng ô nhiễm coi trọng môi trường), nên phải xác định nhu cầu trước khi đánh giá.",
  ], S(400, 140, eval_table(), cap="Bảng cho điểm hai máy theo bốn tiêu chí có trọng số"),
  [(r"Đánh giá có trọng số", r"Nhân điểm từng tiêu chí với trọng số rồi cộng lại; so sánh điểm tổng.",
    [(r"Theo bảng ở hình, nên chọn máy A hay máy B?", [
      r"Máy A: $0{,}4 \cdot 8 + 0{,}3 \cdot 6 + 0{,}2 \cdot 7 + 0{,}1 \cdot 5 = 3{,}2 + 1{,}8 + 1{,}4 + 0{,}5 = 6{,}9$.",
      r"Máy B: $0{,}4 \cdot 7 + 0{,}3 \cdot 9 + 0{,}2 \cdot 6 + 0{,}1 \cdot 8 = 2{,}8 + 2{,}7 + 1{,}2 + 0{,}8 = 7{,}5$.",
      r"$7{,}5 > 6{,}9$.",
      r"Vậy nên chọn máy B (dù hiệu quả thấp hơn nhưng tin cậy và thân thiện môi trường hơn)."])]),
   (r"Đánh giá sản phẩm công nghệ", r"Lần lượt xét chức năng, cấu tạo, thông số kĩ thuật, thẩm mĩ, độ bền, giá thành, an toàn.",
    [(r"Nêu các tiêu chí cần xem khi đánh giá một chiếc nồi cơm điện trước khi mua.", [
      r"Chức năng: nấu cơm, giữ ấm, nấu cháo…; cấu tạo: lòng nồi chống dính, vỏ cách nhiệt.",
      r"Thông số: công suất (W), dung tích (lít) phù hợp số người.",
      r"Thẩm mĩ, độ bền, thương hiệu bảo hành, giá thành, an toàn điện.",
      r"Vậy cần đánh giá nồi theo chức năng, cấu tạo, thông số, thẩm mĩ, độ bền, giá và an toàn."])]),
  ]),
 U(r"Bài 6. Cách mạng công nghiệp", [
   r"<b>Cách mạng công nghiệp lần thứ nhất</b> (khoảng cuối thế kỉ XVIII – nửa đầu thế kỉ XIX, khởi đầu ở Anh): máy hơi nước được cải tiến và ứng dụng ⇒ <b>cơ giới hoá</b>, thay lao động thủ công bằng máy móc (dệt, giao thông đường sắt, tàu thuỷ).",
   r"<b>Lần thứ hai</b> (cuối thế kỉ XIX – đầu thế kỉ XX): điện năng, động cơ đốt trong, dây chuyền lắp ráp ⇒ <b>sản xuất hàng loạt</b>, điện khí hoá. <b>Lần thứ ba</b> (từ khoảng những năm 1960–1970 đến cuối thế kỉ XX): điện tử, máy tính, Internet ⇒ <b>tự động hoá</b> sản xuất.",
   r"<b>Lần thứ tư</b> (từ đầu thế kỉ XXI): trí tuệ nhân tạo, IoT, dữ liệu lớn, điện toán đám mây, robot, in 3D ⇒ <b>số hoá, kết nối</b>, hệ thống thực – ảo; nhà máy thông minh.",
   r"Ảnh hưởng: tăng năng suất lao động, thay đổi cơ cấu kinh tế và việc làm (nhiều nghề mới, một số nghề cũ mất đi), đặt ra yêu cầu người lao động có kĩ năng số, tự học suốt đời.",
  ], S(420, 128, timeline(), cap="Bốn cuộc cách mạng công nghiệp"),
  [(r"Xác định cuộc cách mạng công nghiệp", r"Gắn thành tựu với đặc trưng: hơi nước – cơ giới hoá (1); điện, dây chuyền – sản xuất hàng loạt (2); điện tử, máy tính – tự động hoá (3); AI, IoT, dữ liệu lớn – số hoá, kết nối (4).",
    [(r"Các thành tựu sau thuộc cuộc cách mạng công nghiệp nào: (a) dây chuyền lắp ráp ô tô; (b) máy tính điều khiển dây chuyền tự động; (c) nhà máy dùng IoT và AI tự tối ưu sản xuất?", [
      r"(a) Dây chuyền lắp ráp, sản xuất hàng loạt ⇒ lần thứ hai.",
      r"(b) Máy tính, điện tử tự động hoá ⇒ lần thứ ba.",
      r"(c) IoT, AI, kết nối thực – ảo ⇒ lần thứ tư.",
      r"Vậy (a) lần 2, (b) lần 3, (c) lần 4."])]),
  ]),
 ]),
# ===================== CHƯƠNG II =====================
CH(r"Chương II. Công nghệ và nghề nghiệp", [
  r"Một số ngành nghề trong lĩnh vực kĩ thuật, công nghệ; yêu cầu, thị trường lao động và định hướng nghề nghiệp.",
 ], [
 U(r"Bài 7. Ngành nghề trong lĩnh vực kĩ thuật, công nghệ", [
   r"Các lĩnh vực: cơ khí (chế tạo máy, động lực), điện – điện tử, tự động hoá, xây dựng, công nghệ thông tin, vật liệu, năng lượng… Mỗi lĩnh vực có nhiều nghề ở các trình độ khác nhau.",
   r"<b>Kĩ sư</b> (đào tạo đại học): nghiên cứu, thiết kế, chế tạo, giám sát, quản lí kĩ thuật. <b>Kĩ thuật viên</b> (cao đẳng, trung cấp): hỗ trợ kĩ sư, lắp đặt, vận hành, kiểm tra, bảo dưỡng thiết bị. <b>Thợ</b> (công nhân kĩ thuật): trực tiếp gia công, lắp ráp, sửa chữa (thợ hàn, thợ điện, thợ tiện…).",
   r"<b>Yêu cầu chung</b>: sức khoẻ tốt; kiến thức toán, vật lí, công nghệ; kĩ năng sử dụng dụng cụ, máy móc, đọc bản vẽ; phẩm chất cẩn thận, kỉ luật, trách nhiệm, an toàn lao động, sáng tạo; ngoại ngữ, tin học.",
   r"<b>Thị trường lao động</b> kĩ thuật – công nghệ có nhu cầu lớn và tăng do công nghiệp hoá, tự động hoá; cần tìm hiểu nghề (công việc, môi trường làm việc, nơi đào tạo, cơ hội việc làm) và đối chiếu với sở thích, năng lực bản thân để chọn nghề.",
  ], S(420, 130, tree2("Nhân lực kĩ thuật", [("Kĩ sư", "thiết kế, giám sát"), ("Kĩ thuật viên", "lắp đặt, vận hành"), ("Thợ", "gia công, sửa chữa")], W=420, w=124, rw=150), cap="Ba trình độ nhân lực trong lĩnh vực kĩ thuật, công nghệ"),
  [(r"Xác định nghề và trình độ", r"Dựa vào công việc chính: thiết kế, nghiên cứu, quản lí ⇒ kĩ sư; hỗ trợ, vận hành, kiểm tra ⇒ kĩ thuật viên; trực tiếp gia công, sửa chữa ⇒ thợ.",
    [(r"Người A thiết kế hệ thống điện cho toà nhà; người B lắp đặt, đi dây điện theo bản vẽ; người C vận hành, kiểm tra trạm biến áp. Họ làm nghề gì, trình độ nào?", [
      r"A thiết kế hệ thống ⇒ kĩ sư điện.",
      r"B trực tiếp lắp đặt, đi dây ⇒ thợ điện.",
      r"C vận hành, kiểm tra thiết bị ⇒ kĩ thuật viên điện.",
      r"Vậy A là kĩ sư, B là thợ, C là kĩ thuật viên, cùng thuộc lĩnh vực điện."])]),
   (r"Tự đánh giá sự phù hợp với nghề", r"Liệt kê yêu cầu của nghề (sức khoẻ, kiến thức, kĩ năng, phẩm chất) và so sánh với bản thân; tìm hiểu nơi đào tạo.",
    [(r"Một bạn thích lắp ráp đồ điện tử, học tốt Vật lí, cẩn thận nhưng bị mù màu. Bạn có nên chọn nghề kĩ thuật viên điện tử không?", [
      r"Ưu điểm: sở thích lắp ráp, học tốt Vật lí, cẩn thận – phù hợp nghề.",
      r"Hạn chế: nghề điện tử cần phân biệt vạch màu điện trở, màu dây; mù màu là trở ngại lớn.",
      r"Có thể cân nhắc nghề gần (lập trình nhúng, tự động hoá) ít phụ thuộc màu sắc hoặc tham khảo ý kiến chuyên gia tư vấn.",
      r"Vậy bạn cần cân nhắc kĩ; nên chọn nghề gần phù hợp với cả sở thích và điều kiện sức khoẻ."])]),
  ]),
 ]),
# ===================== CHƯƠNG III =====================
CH(r"Chương III. Vẽ kĩ thuật cơ sở", [
  r"Tiêu chuẩn trình bày bản vẽ kĩ thuật; hình chiếu vuông góc; mặt cắt và hình cắt.",
  r"Hình chiếu trục đo; hình chiếu phối cảnh.",
 ], [
 U(r"Bài 8. Bản vẽ kĩ thuật và các tiêu chuẩn trình bày bản vẽ kĩ thuật", [
   r"<b>Bản vẽ kĩ thuật</b> là tài liệu trình bày thông tin kĩ thuật của sản phẩm (hình dạng, kích thước, vật liệu, yêu cầu kĩ thuật) theo các <b>tiêu chuẩn</b> thống nhất (TCVN, ISO) – là “ngôn ngữ” chung của người làm kĩ thuật.",
   r"<b>Khổ giấy</b> (mm): A0 $1189 \times 841$; A1 $841 \times 594$; A2 $594 \times 420$; A3 $420 \times 297$; A4 $297 \times 210$ (khổ sau bằng một nửa khổ trước). Khung tên đặt ở góc phải phía dưới. <b>Tỉ lệ</b>: thu nhỏ (1:2, 1:5…), nguyên hình 1:1, phóng to (2:1, 5:1…); con số kích thước luôn ghi kích thước <b>thực</b>.",
   r"<b>Nét vẽ</b>: liền đậm (đường bao, cạnh thấy), liền mảnh (đường kích thước, đường gióng, gạch mặt cắt), đứt mảnh (cạnh khuất), gạch dài – chấm mảnh (đường tâm, trục đối xứng). Chiều rộng nét đậm thường lấy $0{,}5$ mm hoặc $0{,}7$ mm; nét mảnh bằng một nửa.",
   r"<b>Chữ viết</b>: rõ ràng, thống nhất, dễ đọc. Khổ chữ $h$ (chiều cao chữ hoa, mm) theo dãy $1{,}8;\ 2{,}5;\ 3{,}5;\ 5;\ 7;\ 10;\ 14;\ 20$. Chiều rộng nét chữ thường bằng $\dfrac{1}{10}h$.",
   r"<b>Ghi kích thước</b>: đường kích thước (liền mảnh, song song phần tử được ghi, có mũi tên hai đầu); đường gióng (liền mảnh, vuông góc đường kích thước, vượt quá mũi tên 2–4 mm); chữ số ghi trên đường kích thước, đơn vị mm (không ghi). Đường kính ghi Ø, bán kính ghi R.",
  ], S(400, 130, lines_fig(), cap="Các loại nét vẽ và công dụng"),
  [(r"Tính toán theo tỉ lệ và khổ giấy", r"Kích thước trên bản vẽ = kích thước thực × tỉ lệ. Mỗi lần chia đôi cạnh dài, diện tích giảm một nửa, số tờ gấp đôi.",
    [(r"Một chi tiết dài 240 mm, vẽ theo tỉ lệ 1:2. Trên bản vẽ chi tiết dài bao nhiêu và ghi con số nào?", [
      r"Kích thước trên bản vẽ: $240 \cdot \dfrac{1}{2} = 120$ mm.",
      r"Con số kích thước luôn ghi giá trị thực: 240.",
      r"Vậy trên bản vẽ đoạn đó dài 120 mm nhưng ghi số 240."]),
     (r"Một tờ A1 cắt được bao nhiêu tờ A4?", [
      r"A1 → A2 → A3 → A4: chia đôi 3 lần.",
      r"Số tờ: $2^3 = 8$.",
      r"Vậy một tờ A1 cắt được 8 tờ A4."])]),
   (r"Khổ chữ và nét chữ", r"Chiều rộng nét chữ $d = \dfrac{h}{10}$, với $h$ là khổ chữ.",
    [(r"Chữ khổ 5 có chiều cao và chiều rộng nét chữ bằng bao nhiêu?", [
      r"Khổ chữ 5 nghĩa là chữ hoa cao $h = 5$ mm.",
      r"Chiều rộng nét: $d = \dfrac{5}{10} = 0{,}5$ mm.",
      r"Vậy chữ cao 5 mm, nét chữ rộng 0,5 mm."])]),
  ]),
 U(r"Bài 9. Hình chiếu vuông góc", [
   r"<b>Phép chiếu vuông góc</b>: các tia chiếu song song, vuông góc với mặt phẳng chiếu. Ba mặt phẳng chiếu vuông góc nhau: chiếu đứng, chiếu bằng, chiếu cạnh. Ba hình chiếu: <b>đứng</b> (nhìn từ trước), <b>bằng</b> (nhìn từ trên), <b>cạnh</b> (nhìn từ trái).",
   r"<b>Phương pháp góc chiếu thứ nhất</b> (TCVN dùng): hình chiếu bằng đặt <b>dưới</b> hình chiếu đứng, hình chiếu cạnh đặt <b>bên phải</b> hình chiếu đứng. <b>Phương pháp góc chiếu thứ ba</b>: hình chiếu bằng đặt <b>trên</b>, hình chiếu cạnh đặt <b>bên trái</b> hình chiếu đứng.",
   r"Quan hệ kích thước: hình chiếu đứng thể hiện chiều <b>dài và cao</b>; hình chiếu bằng – <b>dài và rộng</b>; hình chiếu cạnh – <b>rộng và cao</b>. Các hình chiếu “dóng” thẳng hàng với nhau; cạnh khuất vẽ nét đứt.",
   r"<b>Cách vẽ</b>: quan sát vật thể, chọn hướng chiếu đứng thể hiện rõ hình dạng nhất; vẽ mờ các khối bao; vẽ chi tiết; tô đậm nét thấy, vẽ nét khuất, đường tâm; ghi kích thước, hoàn thiện khung tên.",
  ], S(370, 186, lblock(), cap="Vật thể chữ L và ba hình chiếu (góc chiếu thứ nhất)"),
  [(r"Xác định kích thước và vị trí hình chiếu", r"Đứng: dài × cao; bằng: dài × rộng; cạnh: rộng × cao. Vị trí theo phương pháp góc chiếu đang dùng.",
    [(r"Khối hộp dài 80 mm, rộng 50 mm, cao 30 mm. Nêu hình dạng, kích thước của ba hình chiếu (góc chiếu thứ nhất).", [
      r"Hình chiếu đứng: hình chữ nhật $80 \times 30$.",
      r"Hình chiếu bằng: hình chữ nhật $80 \times 50$, đặt dưới hình chiếu đứng.",
      r"Hình chiếu cạnh: hình chữ nhật $50 \times 30$, đặt bên phải hình chiếu đứng.",
      r"Vậy ba hình chiếu là các hình chữ nhật $80 \times 30$, $80 \times 50$, $50 \times 30$."])]),
   (r"Nhận dạng vật thể từ hình chiếu", r"Có hình tròn ⇒ khối tròn xoay; ba hình chữ nhật ⇒ hộp; tam giác cân ⇒ chóp hoặc nón.",
    [(r"Hình chiếu đứng và cạnh là hai hình chữ nhật bằng nhau, hình chiếu bằng là hình tròn. Vật thể là gì?", [
      r"Có hình chiếu là hình tròn ⇒ khối tròn xoay, trục thẳng đứng.",
      r"Hai hình chiếu còn lại là hình chữ nhật ⇒ khối trụ.",
      r"Vậy vật thể là hình trụ đặt đứng."])]),
  ]),
 U(r"Bài 10. Mặt cắt và hình cắt", [
   r"Dùng một mặt phẳng cắt tưởng tượng cắt vật thể. <b>Mặt cắt</b> là hình biểu diễn phần vật thể <b>tiếp xúc</b> với mặt phẳng cắt. <b>Hình cắt</b> là hình biểu diễn mặt cắt <b>và</b> các đường bao của phần vật thể sau mặt phẳng cắt (phần trước mặt phẳng cắt coi như bỏ đi).",
   r"Mặt cắt dùng để biểu diễn tiết diện ngang của vật (trục, thanh). <b>Mặt cắt chập</b>: vẽ ngay trên hình chiếu, đường bao bằng nét liền mảnh. <b>Mặt cắt rời</b>: vẽ ngoài hình chiếu, đường bao bằng nét liền đậm, có kí hiệu (A – A).",
   r"Hình cắt dùng để biểu diễn hình dạng bên trong vật thể. <b>Hình cắt toàn bộ</b>: dùng một mặt phẳng cắt toàn bộ vật. <b>Hình cắt một nửa</b>: với vật đối xứng, một nửa vẽ hình cắt, một nửa vẽ hình chiếu, ranh giới là đường trục (nét gạch dài – chấm). <b>Hình cắt cục bộ</b>: chỉ cắt một phần nhỏ, ranh giới là nét lượn sóng.",
   r"Phần vật thể tiếp xúc mặt phẳng cắt được kẻ <b>đường gạch gạch</b> (nét liền mảnh, nghiêng $45^\circ$, cách đều). Phần rỗng (lỗ) không kẻ gạch.",
  ], S(400, 162, section_fig(), cap="Hình cắt toàn bộ của ống lót và mặt cắt rời của trục"),
  [(r"Chọn loại hình biểu diễn", r"Muốn thấy tiết diện ngang ⇒ mặt cắt (chập nếu đơn giản, rời nếu tránh rối hình); muốn thấy bên trong ⇒ hình cắt (toàn bộ, một nửa nếu đối xứng, cục bộ nếu chỉ một chỗ).",
    [(r"Một ống trụ rỗng, đối xứng, cần thể hiện vừa hình dạng ngoài vừa lỗ bên trong trên một hình chiếu đứng. Nên dùng hình cắt nào?", [
      r"Vật đối xứng qua trục.",
      r"Cần cả hình dạng ngoài (vẽ hình chiếu một nửa) và bên trong (vẽ hình cắt nửa kia).",
      r"Vậy nên dùng hình cắt một nửa, ranh giới là đường trục nét gạch dài – chấm."]),
     (r"Trên hình cắt toàn bộ của ống lót (hình), những vùng nào được kẻ gạch? Vì sao?", [
      r"Mặt phẳng cắt đi qua trục ống, cắt vào hai thành ống.",
      r"Hai thành ống là phần đặc tiếp xúc mặt phẳng cắt ⇒ kẻ gạch 45°.",
      r"Lỗ giữa rỗng, không có vật liệu ⇒ không kẻ gạch.",
      r"Vậy chỉ hai thành ống được kẻ gạch, phần lỗ để trống."])]),
  ]),
 U(r"Bài 11. Hình chiếu trục đo", [
   r"<b>Hình chiếu trục đo</b> là hình biểu diễn ba chiều của vật thể, xây dựng bằng phép chiếu song song lên một mặt phẳng, giúp hình dung vật nhanh. Hệ trục toạ độ $Oxyz$ gắn với vật chiếu thành các <b>trục đo</b> $O'X', O'Y', O'Z'$; góc giữa các trục đo gọi là <b>góc trục đo</b>.",
   r"<b>Hệ số biến dạng</b>: tỉ số độ dài hình chiếu của một đoạn trên trục đo với độ dài thật của đoạn đó: $p = \dfrac{O'A'}{OA}$ (trục $x$), $q = \dfrac{O'B'}{OB}$ (trục $y$), $r = \dfrac{O'C'}{OC}$ (trục $z$).",
   r"<b>Hình chiếu trục đo vuông góc đều</b>: ba góc trục đo bằng $120^\circ$, quy ước $p = q = r = 1$. <b>Hình chiếu trục đo xiên góc cân</b>: $\widehat{X'O'Z'} = 90^\circ$, $\widehat{X'O'Y'} = \widehat{Y'O'Z'} = 135^\circ$, $p = r = 1$, $q = 0{,}5$.",
   r"Tính chất: đoạn thẳng song song với một trục toạ độ thì hình chiếu song song với trục đo tương ứng; hai đoạn song song thì hình chiếu song song. Trong hình chiếu vuông góc đều, đường tròn thành elip; trong xiên góc cân, đường tròn nằm trong mặt song song $X'O'Z'$ vẫn là đường tròn.",
   r"<b>Cách vẽ</b> (vật hộp): vẽ hệ trục đo; đặt các kích thước dài, rộng, cao lên các trục (nhân hệ số biến dạng); vẽ các cạnh song song; xoá nét thừa, tô đậm.",
  ], S(400, 172, axo_fig(), cap="Trục đo của hai loại hình chiếu trục đo thường dùng"),
  [(r"Tính kích thước trên hình chiếu trục đo", r"Độ dài trên trục đo = kích thước thật × hệ số biến dạng của trục tương ứng ($x$: $p$, $y$: $q$, $z$: $r$).",
    [(r"Vẽ hình chiếu trục đo xiên góc cân của hộp dài 60 mm (theo $x$), rộng 40 mm (theo $y$), cao 30 mm (theo $z$). Các cạnh vẽ dài bao nhiêu?", [
      r"Theo $O'X'$: $60 \cdot 1 = 60$ mm.",
      r"Theo $O'Y'$: $40 \cdot 0{,}5 = 20$ mm.",
      r"Theo $O'Z'$: $30 \cdot 1 = 30$ mm.",
      r"Vậy vẽ các cạnh dài 60 mm, 20 mm và 30 mm."]),
     (r"Cũng hộp trên, vẽ hình chiếu trục đo vuông góc đều thì các cạnh dài bao nhiêu?", [
      r"Quy ước $p = q = r = 1$.",
      r"Các cạnh giữ nguyên: 60 mm, 40 mm, 30 mm, đặt theo ba trục lệch nhau $120^\circ$.",
      r"Vậy các cạnh vẽ dài 60 mm, 40 mm và 30 mm."])]),
  ]),
 U(r"Bài 12. Hình chiếu phối cảnh", [
   r"<b>Hình chiếu phối cảnh</b> là hình biểu diễn được xây dựng bằng <b>phép chiếu xuyên tâm</b> (các tia chiếu đi qua một điểm – điểm nhìn), cho hình ảnh giống như mắt người quan sát: vật càng xa trông càng nhỏ. Thường dùng trong bản vẽ kiến trúc, xây dựng.",
   r"Các yếu tố: <b>điểm nhìn</b> (mắt người quan sát), <b>mặt tranh</b> (mặt phẳng chiếu thẳng đứng), <b>mặt phẳng vật thể</b> (mặt nằm ngang đặt vật), <b>mặt phẳng tầm mắt</b> (mặt ngang qua điểm nhìn), <b>đường chân trời</b> (giao của mặt phẳng tầm mắt với mặt tranh), <b>điểm tụ</b> (nơi các đường song song hội tụ, nằm trên đường chân trời).",
   r"<b>Phối cảnh một điểm tụ</b>: mặt tranh song song với một mặt của vật thể (thường mặt trước); các cạnh vuông góc mặt tranh hội tụ về một điểm. <b>Phối cảnh hai điểm tụ</b>: mặt tranh không song song với mặt nào của vật (chỉ song song cạnh đứng); hai nhóm cạnh ngang hội tụ về hai điểm tụ.",
   r"Vị trí đường chân trời quyết định góc nhìn: đặt thấp (nhìn từ dưới lên, công trình hùng vĩ), ngang tầm mắt, hay cao (nhìn từ trên xuống, thấy mặt trên).",
  ], S(400, 172, persp_fig(), cap="Phối cảnh một điểm tụ của một khối hộp"),
  [(r"Phân biệt các loại phối cảnh", r"Đếm số điểm tụ: mặt trước vật song song mặt tranh ⇒ một điểm tụ; vật đặt xoay chéo, chỉ cạnh đứng song song mặt tranh ⇒ hai điểm tụ.",
    [(r"Bức vẽ một con đường thẳng dài, hai hàng cây nhỏ dần và gặp nhau tại một điểm ở xa. Đó là loại phối cảnh nào? Điểm gặp nhau gọi là gì?", [
      r"Hai mép đường song song nhưng trên hình hội tụ tại một điểm ⇒ đặc trưng của phép chiếu xuyên tâm.",
      r"Chỉ có một điểm hội tụ, nằm trên đường chân trời.",
      r"Vậy đó là phối cảnh một điểm tụ; điểm gặp nhau là điểm tụ."]),
     (r"Vì sao bản vẽ phối cảnh không dùng để chế tạo chi tiết máy?", [
      r"Trong phối cảnh, các đoạn bằng nhau ở xa bị vẽ ngắn hơn ở gần ⇒ không giữ đúng tỉ lệ kích thước.",
      r"Chế tạo cần kích thước chính xác, dễ đo trên hình ⇒ dùng hình chiếu vuông góc.",
      r"Vậy phối cảnh chỉ dùng để minh hoạ hình dáng (kiến trúc), không dùng làm bản vẽ chế tạo."])]),
  ]),
 ]),
# ===================== CHƯƠNG IV =====================
CH(r"Chương IV. Bản vẽ kĩ thuật", [
  r"Biểu diễn quy ước ren; bản vẽ chi tiết, bản vẽ lắp; bản vẽ xây dựng.",
 ], [
 U(r"Bài 13. Biểu diễn quy ước ren", [
   r"<b>Ren</b> dùng để ghép nối (bu lông, đai ốc, vít) hoặc truyền chuyển động (vít me). <b>Ren ngoài</b> (ren trục) hình thành ở mặt ngoài chi tiết; <b>ren trong</b> (ren lỗ) hình thành ở mặt trong lỗ. Vì đường xoắn ốc phức tạp nên ren được vẽ <b>theo quy ước</b>.",
   r"<b>Ren nhìn thấy</b> (ren ngoài, hoặc ren trong trên hình cắt): đường đỉnh ren và đường giới hạn ren vẽ <b>nét liền đậm</b>; đường chân ren vẽ <b>nét liền mảnh</b>; trên hình chiếu cạnh, vòng đỉnh ren là đường tròn đậm đóng kín, vòng chân ren là đường tròn mảnh chỉ vẽ khoảng <b>3/4 vòng</b>. Với ren ngoài, đỉnh ren ở ngoài; với ren trong, đỉnh ren ở trong (đường kính lỗ).",
   r"<b>Ren bị che khuất</b>: các đường đỉnh ren, chân ren, giới hạn ren đều vẽ <b>nét đứt</b>. Đường gạch gạch trên hình cắt ren trong kẻ đến đường đỉnh ren.",
   r"<b>Kí hiệu ren</b>: kiểu ren (M – ren hệ mét, Tr – ren hình thang, Sq – ren vuông), đường kính danh nghĩa $d$, bước ren $P$ (ren bước lớn không ghi), hướng xoắn (ren trái ghi LH; ren phải không ghi). Ví dụ: M20 × 1,5 LH.",
  ], S(400, 142, thread_fig(), cap="Quy ước vẽ ren ngoài"),
  [(r"Đọc kí hiệu ren", r"Tách lần lượt: kiểu ren – đường kính danh nghĩa – bước ren – hướng xoắn (có LH là ren trái).",
    [(r"Giải thích kí hiệu M16 × 1,5 LH và Tr40 × 7.", [
      r"M16 × 1,5 LH: ren hệ mét, đường kính danh nghĩa 16 mm, bước ren 1,5 mm (ren bước nhỏ), hướng xoắn trái.",
      r"Tr40 × 7: ren hình thang, đường kính danh nghĩa 40 mm, bước ren 7 mm, hướng xoắn phải (không ghi).",
      r"Vậy hai kí hiệu cho biết kiểu ren, đường kính, bước ren và hướng xoắn như trên."])]),
   (r"Nhận biết nét vẽ ren", r"Ren thấy: đỉnh đậm, chân mảnh, vòng chân 3/4; ren khuất: tất cả nét đứt.",
    [(r"Trên hình chiếu cạnh của một bu lông (ren ngoài), hai đường tròn của ren vẽ thế nào?", [
      r"Ren ngoài: đỉnh ren ở đường kính lớn, chân ren ở đường kính nhỏ.",
      r"Vòng đỉnh ren (lớn) vẽ đường tròn nét liền đậm, khép kín.",
      r"Vòng chân ren (nhỏ) vẽ nét liền mảnh, khoảng 3/4 vòng.",
      r"Vậy vòng ngoài vẽ đậm kín, vòng trong vẽ mảnh 3/4 vòng."])]),
  ]),
 U(r"Bài 14. Bản vẽ cơ khí", [
   r"<b>Bản vẽ chi tiết</b> thể hiện hình dạng, kích thước, vật liệu, yêu cầu kĩ thuật của một chi tiết, dùng để chế tạo và kiểm tra. Nội dung: <b>hình biểu diễn</b> (hình chiếu, hình cắt, mặt cắt), <b>kích thước</b>, <b>yêu cầu kĩ thuật</b> (độ nhám, nhiệt luyện, dung sai…), <b>khung tên</b> (tên chi tiết, vật liệu, tỉ lệ, người vẽ…).",
   r"<b>Đọc bản vẽ chi tiết</b>: khung tên → hình biểu diễn → kích thước → yêu cầu kĩ thuật → tổng hợp (hình dạng, công dụng chi tiết). <b>Lập bản vẽ chi tiết</b>: chọn phương án biểu diễn → vẽ mờ → tô đậm → ghi kích thước, yêu cầu kĩ thuật, khung tên.",
   r"<b>Bản vẽ lắp</b> thể hiện hình dạng, kết cấu và vị trí tương quan của một nhóm chi tiết lắp với nhau, dùng để lắp ráp, kiểm tra. Nội dung: hình biểu diễn, kích thước (chung, lắp ghép), <b>bảng kê</b> (số thứ tự, tên, số lượng, vật liệu từng chi tiết), khung tên.",
   r"<b>Đọc bản vẽ lắp</b>: khung tên → bảng kê → hình biểu diễn → kích thước → phân tích chi tiết → tổng hợp (trình tự tháo, lắp, công dụng).",
  ], S(380, 170, bushing(), cap="Bản vẽ chi tiết ống lót (đơn giản hoá)"),
  [(r"Đọc bản vẽ chi tiết", r"Theo trình tự: khung tên (tên, vật liệu, tỉ lệ) → hình biểu diễn → kích thước → yêu cầu kĩ thuật → tổng hợp.",
    [(r"Đọc bản vẽ ống lót ở hình.", [
      r"Khung tên: ống lót, vật liệu thép, tỉ lệ 1:1.",
      r"Hình biểu diễn: hình chiếu đứng (lỗ khuất vẽ nét đứt) và hình chiếu cạnh (hai đường tròn đồng tâm).",
      r"Kích thước: dài 30 mm, đường kính ngoài Ø28, đường kính lỗ Ø16.",
      r"Tổng hợp: ống trụ rỗng, thành dày $(28 - 16) : 2 = 6$ mm, dùng lót trục.",
      r"Vậy ống lót là ống thép trụ rỗng dài 30 mm, Ø28/Ø16, thành dày 6 mm."])]),
   (r"So sánh bản vẽ chi tiết và bản vẽ lắp", r"Xét mục đích, số chi tiết biểu diễn, nội dung (bản vẽ lắp có bảng kê, bản vẽ chi tiết có yêu cầu kĩ thuật chế tạo).",
    [(r"Nêu điểm khác nhau chính giữa bản vẽ chi tiết và bản vẽ lắp.", [
      r"Bản vẽ chi tiết: biểu diễn một chi tiết, đủ kích thước và yêu cầu kĩ thuật để chế tạo.",
      r"Bản vẽ lắp: biểu diễn cả nhóm chi tiết, chỉ ghi kích thước chung và lắp ghép; có bảng kê các chi tiết.",
      r"Vậy bản vẽ chi tiết dùng để chế tạo một chi tiết, bản vẽ lắp dùng để lắp ráp nhiều chi tiết thành sản phẩm."])]),
  ]),
 U(r"Bài 15. Bản vẽ xây dựng", [
   r"<b>Bản vẽ xây dựng</b> gồm các bản vẽ thể hiện công trình (nhà, cầu, đường…), dùng để thiết kế, thi công. Thường gặp: bản vẽ mặt bằng tổng thể, bản vẽ nhà, bản vẽ kết cấu, điện nước.",
   r"<b>Mặt bằng</b>: hình cắt bằng của ngôi nhà, mặt phẳng cắt nằm ngang đi qua cửa sổ (cách sàn khoảng 1,5 m); thể hiện vị trí, kích thước tường, cửa, phòng, đồ đạc – là hình biểu diễn quan trọng nhất. <b>Mặt đứng</b>: hình chiếu vuông góc mặt ngoài nhà lên mặt phẳng chiếu đứng hoặc cạnh, thể hiện kiến trúc, hình dáng bên ngoài. <b>Mặt cắt</b>: hình cắt bằng mặt phẳng song song mặt phẳng chiếu đứng hoặc cạnh, thể hiện kết cấu, chiều cao tầng, mái.",
   r"Kích thước trên bản vẽ xây dựng ghi bằng mm; cao độ (độ cao so với mốc ±0,000) ghi bằng m. Dùng <b>kí hiệu quy ước</b> cho cửa đi, cửa sổ, cầu thang, vật liệu, thiết bị vệ sinh…",
   r"<b>Đọc bản vẽ nhà</b>: khung tên (tên công trình, tỉ lệ) → hình biểu diễn (mặt bằng, mặt đứng, mặt cắt) → kích thước (chung, từng phòng, từng bộ phận) → các bộ phận (số phòng, cửa, cầu thang…) → tổng hợp.",
  ], S(380, 196, plan(), cap="Mặt bằng nhà một tầng (kích thước mm)"),
  [(r"Tính diện tích từ bản vẽ mặt bằng", r"Đọc kích thước (mm), đổi sang m, nhân dài × rộng.",
    [(r"Theo mặt bằng ở hình, ngôi nhà có kích thước chung bao nhiêu và diện tích là bao nhiêu (bỏ qua bề dày tường)?", [
      r"Chiều dài 9000 mm $= 9$ m; chiều rộng 6000 mm $= 6$ m.",
      r"Diện tích: $9 \cdot 6 = 54\ \text{m}^2$.",
      r"Vậy nhà dài 9 m, rộng 6 m, diện tích khoảng 54 m²."])]),
   (r"Nhận biết hình biểu diễn của bản vẽ nhà", r"Mặt phẳng cắt ngang ⇒ mặt bằng; hình chiếu mặt ngoài ⇒ mặt đứng; cắt đứng ⇒ mặt cắt.",
    [(r"Muốn biết chiều cao các tầng và kết cấu mái, cần xem hình biểu diễn nào? Muốn biết bố trí các phòng thì xem hình nào?", [
      r"Chiều cao tầng, kết cấu mái thể hiện khi cắt nhà bằng mặt phẳng thẳng đứng ⇒ mặt cắt.",
      r"Bố trí phòng, cửa, tường thể hiện khi cắt bằng mặt phẳng nằm ngang ⇒ mặt bằng.",
      r"Vậy xem mặt cắt để biết chiều cao, mái; xem mặt bằng để biết bố trí phòng."])]),
  ]),
 ]),
# ===================== CHƯƠNG V =====================
CH(r"Chương V. Vẽ kĩ thuật với sự hỗ trợ của máy tính", [
  r"Hệ thống CAD: phần cứng, phần mềm; quy trình lập bản vẽ kĩ thuật trên máy tính.",
 ], [
 U(r"Bài 16. Vẽ kĩ thuật với sự hỗ trợ của máy tính", [
   r"<b>CAD</b> (<i>Computer Aided Design</i>) là thiết kế, vẽ kĩ thuật có sự hỗ trợ của máy tính. Ưu điểm: chính xác, nhanh, dễ sửa chữa, sao chép, lưu trữ, chia sẻ; dựng được mô hình 3D, mô phỏng; liên kết với CAM để gia công tự động.",
   r"<b>Phần cứng</b>: máy tính có cấu hình phù hợp, chuột, bàn phím, bảng vẽ điện tử; thiết bị xuất: màn hình, máy in, máy vẽ (plotter). <b>Phần mềm</b>: vẽ 2D (AutoCAD, LibreCAD…), mô hình 3D (Inventor, SolidWorks, Fusion 360, SketchUp…).",
   r"<b>Quy trình lập bản vẽ</b>: thiết lập bản vẽ (khổ giấy, đơn vị, lớp – layer, kiểu nét, kiểu chữ) → vẽ các hình biểu diễn (lệnh Line, Circle, Rectangle, Offset, Trim, Mirror…) → ghi kích thước, chú thích, khung tên → lưu và in (xuất) bản vẽ.",
   r"Với mô hình 3D: phác thảo 2D (sketch) → tạo khối (đùn – extrude, xoay – revolve) → chỉnh sửa (khoét lỗ, vát mép) → phần mềm tự xuất ra các hình chiếu 2D.",
  ], S(440, 110, cad_fig(), cap="Các bước lập bản vẽ kĩ thuật bằng phần mềm CAD"),
  [(r"Lập trình tự vẽ bằng phần mềm CAD", r"Theo bốn bước: thiết lập → vẽ hình → ghi kích thước, chú thích → lưu, in; chọn lệnh phù hợp với từng nét.",
    [(r"Nêu trình tự dùng phần mềm CAD vẽ hình chiếu cạnh của ống lót (hai đường tròn đồng tâm Ø28 và Ø16, có đường tâm).", [
      r"Thiết lập: khổ A4, đơn vị mm, tạo các lớp nét liền đậm và nét gạch chấm.",
      r"Vẽ: lệnh Circle vẽ hai đường tròn cùng tâm, đường kính 28 và 16 (lớp nét đậm); lệnh Line vẽ hai đường tâm (lớp nét gạch chấm).",
      r"Ghi kích thước đường kính bằng lệnh Dimension, điền khung tên.",
      r"Vậy trình tự là thiết lập → vẽ đường tròn và đường tâm → ghi kích thước, khung tên → lưu, in."])]),
   (r"So sánh vẽ tay và vẽ bằng máy tính", r"So sánh về tốc độ, độ chính xác, sửa chữa, lưu trữ, chi phí, yêu cầu kĩ năng.",
    [(r"Vì sao các công ti thiết kế hiện nay hầu hết dùng CAD thay cho vẽ tay?", [
      r"CAD vẽ nhanh, chính xác, sửa chữa và sao chép dễ dàng.",
      r"Bản vẽ lưu trữ, chia sẻ qua mạng, tích hợp mô hình 3D, mô phỏng và gia công CNC.",
      r"Vậy CAD giúp tăng năng suất, chất lượng thiết kế nên được dùng rộng rãi (vẽ tay vẫn cần cho phác thảo ý tưởng)."])]),
  ]),
 ]),
# ===================== CHƯƠNG VI =====================
CH(r"Chương VI. Thiết kế kĩ thuật", [
  r"Mục đích, vai trò của thiết kế kĩ thuật; quy trình thiết kế; các yếu tố ảnh hưởng và nguyên tắc thiết kế.",
  r"Phương pháp, phương tiện hỗ trợ thiết kế; dự án thiết kế sản phẩm đơn giản.",
 ], [
 U(r"Bài 17. Khái quát về thiết kế kĩ thuật", [
   r"<b>Thiết kế kĩ thuật</b> là quá trình sáng tạo, sử dụng kiến thức khoa học, kĩ thuật để tạo ra giải pháp (sản phẩm, công nghệ, hệ thống) đáp ứng nhu cầu hoặc giải quyết vấn đề thực tiễn; kết quả là hồ sơ kĩ thuật (bản vẽ, thuyết minh) để chế tạo.",
   r"<b>Mục đích</b>: tạo ra sản phẩm mới hoặc cải tiến sản phẩm có sẵn, phát triển công nghệ mới, đáp ứng nhu cầu ngày càng cao của con người.",
   r"<b>Vai trò</b>: đối với sản phẩm – quyết định chức năng, chất lượng, giá thành; đối với công nghệ – thúc đẩy đổi mới quy trình sản xuất; đối với đời sống – nâng cao tiện nghi, an toàn, bảo vệ môi trường.",
   r"<b>Nghề liên quan</b>: kĩ sư thiết kế cơ khí, điện, điện tử, kiến trúc sư, nhà thiết kế công nghiệp (kiểu dáng), kĩ sư xây dựng… cần tư duy sáng tạo, kiến thức kĩ thuật, kĩ năng vẽ và dùng phần mềm thiết kế.",
  ], S(400, 130, tree2("Vai trò của thiết kế kĩ thuật", [("Sản phẩm", "tạo mới, cải tiến"), ("Công nghệ", "đổi mới quy trình"), ("Cuộc sống", "tiện ích, bền vững")], W=400, w=120, rw=210), cap="Vai trò của thiết kế kĩ thuật"),
  [(r"Nhận biết hoạt động thiết kế kĩ thuật", r"Hoạt động có xác định nhu cầu, tìm giải pháp kĩ thuật và tạo ra hồ sơ/nguyên mẫu để chế tạo ⇒ thiết kế kĩ thuật; chỉ sản xuất theo bản vẽ có sẵn ⇒ không phải.",
    [(r"Hoạt động nào là thiết kế kĩ thuật: (a) cải tiến tay cầm cho dụng cụ của người cao tuổi dễ cầm hơn; (b) công nhân tiện 100 trục theo bản vẽ có sẵn?", [
      r"(a) Xuất phát từ nhu cầu, tạo ra giải pháp mới cải tiến sản phẩm ⇒ thiết kế kĩ thuật.",
      r"(b) Chỉ gia công theo bản vẽ đã có, không tạo giải pháp mới ⇒ sản xuất (chế tạo).",
      r"Vậy (a) là thiết kế kĩ thuật, (b) không phải."])]),
  ]),
 U(r"Bài 18. Quy trình thiết kế kĩ thuật", [
   r"Quy trình gồm 5 bước: <b>(1) Xác định vấn đề, xây dựng tiêu chí</b> (sản phẩm cần đạt yêu cầu gì: chức năng, kích thước, giá…); <b>(2) Tìm hiểu tổng quan, đề xuất và lựa chọn giải pháp</b>; <b>(3) Xây dựng nguyên mẫu</b> (mô hình, sản phẩm mẫu); <b>(4) Thử nghiệm, đánh giá</b> theo tiêu chí; <b>(5) Lập hồ sơ kĩ thuật</b> (bản vẽ, thuyết minh, hướng dẫn sử dụng).",
   r"Quy trình mang tính <b>lặp</b>: nếu thử nghiệm chưa đạt tiêu chí thì quay lại điều chỉnh giải pháp, cải tiến nguyên mẫu rồi thử lại.",
   r"Tiêu chí phải cụ thể, đo được (ví dụ “giá đỡ chịu được 2 kg”, “giá thành dưới 100 nghìn đồng”), để dùng đánh giá ở bước 4.",
   r"Hồ sơ kĩ thuật giúp người khác hiểu, chế tạo lại và sử dụng sản phẩm đúng cách.",
  ], S(380, 156, steps5(), cap="Quy trình thiết kế kĩ thuật năm bước"),
  [(r"Áp dụng quy trình thiết kế", r"Lần lượt trình bày nội dung của 5 bước cho sản phẩm cụ thể; nêu vòng lặp nếu thử nghiệm chưa đạt.",
    [(r"Trình bày quy trình thiết kế một giá để điện thoại bằng gỗ cho học sinh.", [
      r"Bước 1: Vấn đề – cần đặt điện thoại nghiêng khi học trực tuyến; tiêu chí: giữ chắc máy 6–7 inch, góc nghiêng 60–70°, gọn, rẻ.",
      r"Bước 2: Tìm hiểu các mẫu giá sẵn có; đề xuất phương án chữ A, chữ L có rãnh; chọn chữ L có rãnh vì đơn giản, chắc.",
      r"Bước 3: Vẽ phác, làm nguyên mẫu từ gỗ ép.",
      r"Bước 4: Thử đặt điện thoại, kiểm tra góc, độ vững; nếu bị đổ thì mở rộng đế và làm lại.",
      r"Bước 5: Lập bản vẽ, thuyết minh vật liệu, cách làm.",
      r"Vậy sản phẩm được thiết kế theo 5 bước, có điều chỉnh khi thử nghiệm chưa đạt."])]),
  ]),
 U(r"Bài 19. Những yếu tố ảnh hưởng trong thiết kế kĩ thuật", [
   r"<b>Yếu tố về sản phẩm</b>: <b>nhu cầu</b> người dùng; <b>an toàn</b> (cho người dùng, môi trường); <b>thẩm mĩ</b> (hình dáng, màu sắc); <b>nhân trắc học</b> (kích thước phù hợp cơ thể người: chiều cao bàn ghế, tay cầm); <b>năng lượng</b> (tiêu thụ ít, dùng năng lượng sạch); <b>vòng đời sản phẩm</b> (từ nguyên liệu, sản xuất, sử dụng đến thải bỏ, tái chế).",
   r"<b>Yếu tố về nguồn lực</b>: <b>tài chính</b> (kinh phí), <b>vật liệu</b> (sẵn có, tính chất phù hợp), <b>công cụ, công nghệ</b> chế tạo, <b>năng lực</b> của người thiết kế, thời gian.",
   r"Các yếu tố có thể mâu thuẫn (bền hơn thì đắt hơn, đẹp hơn thì khó chế tạo hơn), người thiết kế phải cân nhắc để đạt phương án tối ưu theo tiêu chí đã đặt.",
  ], S(420, 130, tree2("Yếu tố ảnh hưởng", [("Sản phẩm", "nhu cầu, an toàn"), ("Thẩm mĩ", "nhân trắc học"), ("Nguồn lực", "tài chính, vật liệu"), ("Công nghệ", "công cụ, năng lực")], W=420, w=100, rw=160), cap="Các nhóm yếu tố ảnh hưởng đến thiết kế kĩ thuật"),
  [(r"Phân tích yếu tố ảnh hưởng", r"Với mỗi sản phẩm, xét lần lượt các yếu tố về sản phẩm (nhu cầu, an toàn, thẩm mĩ, nhân trắc, năng lượng, vòng đời) và nguồn lực (tài chính, vật liệu, công nghệ, nhân lực).",
    [(r"Khi thiết kế bàn học cho học sinh tiểu học cần chú ý những yếu tố nào?", [
      r"Nhân trắc học: chiều cao mặt bàn, ghế phù hợp chiều cao trẻ (có thể điều chỉnh được).",
      r"An toàn: bo tròn góc cạnh, sơn không độc, kết cấu vững.",
      r"Thẩm mĩ: màu sắc tươi sáng; vật liệu: gỗ hoặc thép sơn tĩnh điện bền, giá hợp lí.",
      r"Vậy cần ưu tiên nhân trắc học, an toàn, sau đó thẩm mĩ, vật liệu và chi phí."])]),
  ]),
 U(r"Bài 20. Nguyên tắc thiết kế kĩ thuật", [
   r"<b>Giải quyết đúng vấn đề</b>: sản phẩm phải đáp ứng nhu cầu, tiêu chí đặt ra ban đầu.",
   r"<b>Đơn giản hoá</b>: cấu tạo càng đơn giản càng dễ chế tạo, lắp ráp, sửa chữa, ít hỏng; <b>tiêu chuẩn hoá</b>: dùng chi tiết theo tiêu chuẩn (bu lông, ổ bi) để dễ thay thế, giảm giá thành.",
   r"<b>Tối ưu</b>: đạt hiệu quả cao nhất với chi phí, vật liệu, năng lượng ít nhất. <b>Bền vững</b>: thân thiện môi trường, tiết kiệm tài nguyên, có thể tái chế. <b>Đáp ứng thời hạn</b>: hoàn thành thiết kế đúng tiến độ.",
   r"Áp dụng nguyên tắc giúp sản phẩm chất lượng, dễ sản xuất hàng loạt, có tính cạnh tranh.",
  ], S(420, 130, tree2("Nguyên tắc thiết kế", [("Đúng vấn đề", "đáp ứng nhu cầu"), ("Đơn giản", "dễ chế tạo"), ("Tối ưu", "chi phí thấp"), ("Bền vững", "thân thiện MT")], W=420, w=100, rw=160), cap="Một số nguyên tắc thiết kế kĩ thuật"),
  [(r"Vận dụng nguyên tắc thiết kế", r"Chỉ ra nguyên tắc tương ứng với đặc điểm của sản phẩm: ít chi tiết ⇒ đơn giản hoá; dùng chi tiết tiêu chuẩn ⇒ tiêu chuẩn hoá; vật liệu tái chế ⇒ bền vững.",
    [(r"Một chiếc ghế lắp ghép dùng toàn bu lông M6 cùng loại, khung bằng nhựa tái chế, chỉ gồm 5 chi tiết. Thiết kế đã tuân theo những nguyên tắc nào?", [
      r"Chỉ 5 chi tiết ⇒ đơn giản hoá, dễ lắp ráp.",
      r"Dùng bu lông M6 cùng loại ⇒ tiêu chuẩn hoá, dễ thay thế.",
      r"Nhựa tái chế ⇒ bền vững, thân thiện môi trường.",
      r"Vậy thiết kế tuân theo nguyên tắc đơn giản hoá, tiêu chuẩn hoá và bền vững."])]),
  ]),
 U(r"Bài 21. Phương pháp và phương tiện hỗ trợ thiết kế kĩ thuật", [
   r"<b>Phương pháp</b>: <b>tư duy sáng tạo</b> (động não – brainstorming, sơ đồ tư duy để tìm nhiều ý tưởng); <b>phác thảo</b> bằng tay để ghi nhanh ý tưởng; <b>mô hình hoá</b> (làm mô hình vật lí, mô hình 3D trên máy tính); <b>mô phỏng</b> (thử sức bền, chuyển động trên phần mềm); <b>thử nghiệm</b> trên nguyên mẫu.",
   r"<b>Phương tiện</b>: dụng cụ vẽ (bút, thước, compa, ê ke), dụng cụ đo (thước cặp, thước cuộn), dụng cụ gia công nguyên mẫu (cưa, khoan, dao rọc, súng bắn keo), máy tính với phần mềm CAD, máy in 3D, máy cắt laser.",
   r"<b>Dự án thiết kế</b> (bài thực hành cuối năm): học sinh làm theo nhóm, áp dụng quy trình 5 bước để thiết kế một sản phẩm đơn giản (giá sách mini, hộp đựng bút, mô hình cầu…), trình bày hồ sơ và nguyên mẫu, tự đánh giá theo tiêu chí.",
  ], S(420, 110, flow([("Động não", "nhiều ý tưởng"), ("Phác thảo", "vẽ tay"), ("Mô hình", "3D, vật lí"), ("Thử nghiệm", "đánh giá")], W=420, ws=88, gap=18, y=20), T(210, 96, "Các phương pháp hỗ trợ theo tiến trình thiết kế", "t sm it"), cap="Phương pháp hỗ trợ thiết kế"),
  [(r"Chọn phương pháp, phương tiện phù hợp", r"Gắn mỗi giai đoạn thiết kế với phương pháp/phương tiện: tìm ý tưởng – động não; ghi ý tưởng – phác thảo; kiểm tra hình dạng, kết cấu – mô hình, mô phỏng; đánh giá – thử nghiệm.",
    [(r"Nhóm em thiết kế mô hình cầu bằng que kem chịu tải 3 kg. Nên dùng phương pháp, phương tiện nào ở mỗi giai đoạn?", [
      r"Tìm ý tưởng: động não, tham khảo các kiểu kết cấu giàn tam giác.",
      r"Phác thảo kết cấu bằng bút chì, thước; tính chiều dài các thanh.",
      r"Làm nguyên mẫu bằng que kem, súng bắn keo; có thể mô phỏng sức chịu tải bằng phần mềm.",
      r"Thử nghiệm: treo tải tăng dần đến 3 kg, ghi lại điểm yếu để cải tiến.",
      r"Vậy dùng động não → phác thảo → mô hình (que kem, keo) → thử nghiệm tải."])]),
  ]),
 ]),
]
G = {"10": G10}
