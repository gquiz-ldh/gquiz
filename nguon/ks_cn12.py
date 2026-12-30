# Sổ tay Công nghệ 12 – Công nghệ điện – điện tử (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Công nghệ"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

# ---------- hàm vẽ phụ (chép từ ks_cn10, có bổ sung) ----------
def flow(items, W=360, y=30, ws=104, h=46, gap=18, cls=("s f1", "s f2"), tc="t b"):
    """Hàng hộp nối bằng mũi tên, căn giữa khung rộng W. ws: số hoặc list độ rộng."""
    n = len(items); ws = ws if isinstance(ws, list) else [ws] * n
    x = (W - sum(ws) - gap * (n - 1)) / 2; out = ""
    for i, (a, b) in enumerate(items):
        w = ws[i]
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + (20 if b else h / 2 + 5), a, tc) + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree2(root, kids, W=360, w=100, y0=12, rw=150):
    """Sơ đồ cây 1 gốc – nhiều nhánh, căn theo W."""
    n = len(kids); step = W / n
    out = R(W / 2 - rw / 2, y0, rw, 30, "s f1", 8) + T(W / 2, y0 + 20, root, "t b")
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(W / 2, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 46, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 77, a, "t b" if len(a) * 8.5 < w - 6 else "t") + (T(cx, y0 + 95, b, "t sm") if b else "")
    return out

def box(x, y, w, h, a, b="", c="s f1", tc="t"):
    return R(x, y, w, h, c, 6) + T(x + w / 2, y + (h / 2 + 4 if not b else h / 2 - 3), a, tc) + (T(x + w / 2, y + h / 2 + 12, b, "t sm") if b else "")

def wave(x0, y0, w, amp, per, ph=0, c="s", fn=None):
    pts = []
    for i in range(121):
        x = w * i / 120; v = fn(x) if fn else math.sin(2 * math.pi * x / per + ph)
        pts.append((x0 + x, y0 - amp * v))
    return P(pts, c, False)

def resistor(x, y, w=36, h=12, c="s"):
    return R(x, y - h / 2, w, h, c)

def coil(x, y, n=4, r=6, c="s"):
    out = ""
    for i in range(n): out += arc(x + r + 2 * r * i, y, r, 0, 180, c)
    return out

def ground(x, y):
    return L(x, y, x, y + 8) + L(x - 10, y + 8, x + 10, y + 8) + L(x - 6, y + 12, x + 6, y + 12) + L(x - 2, y + 16, x + 2, y + 16)

def diode_sym(x, y, c="s", led=False):
    """Điốt nằm ngang, anot bên trái, katot bên phải, tâm (x,y)."""
    out = P([(x - 8, y - 9), (x - 8, y + 9), (x + 8, y)], c) + L(x + 8, y - 9, x + 8, y + 9, c) + L(x - 24, y, x - 8, y) + L(x + 8, y, x + 24, y)
    if led: out += Ar(x - 2, y - 12, x + 6, y - 22) + Ar(x + 6, y - 12, x + 14, y - 22)
    return out

def bjt(x, y, npn=True):
    """Tranzito: gốc B bên trái tại (x-22,y), C trên, E dưới."""
    out = L(x - 22, y, x, y) + L(x, y - 14, x, y + 14, "s w") + L(x, y - 6, x + 16, y - 20) + L(x + 16, y - 20, x + 16, y - 30)
    if npn: out += Ar(x, y + 6, x + 16, y + 20) 
    else: out += Ar(x + 16, y + 20, x + 2, y + 7)
    out += L(x + 16, y + 20, x + 16, y + 30)
    return out + T(x - 24, y - 5, "B", "t sm", "end") + T(x + 22, y - 24, "C", "t sm", "start") + T(x + 22, y + 30, "E", "t sm", "start")

def opamp(x, y, s=60):
    """Tam giác KĐTT, đỉnh trái trên (x,y), cao s. Trả về hình + toạ độ đầu vào/ra."""
    out = P([(x, y), (x, y + s), (x + s * 0.95, y + s / 2)], "s f1")
    out += T(x + 8, y + s * 0.3 + 4, "–", "t b", "start") + T(x + 8, y + s * 0.72 + 5, "+", "t b", "start")
    return out, (x, y + s * 0.3), (x, y + s * 0.72), (x + s * 0.95, y + s / 2)

def g_and(x, y, h=36):
    r = h / 2
    return '<path class="s f1" d="M%s %s L%s %s A%s %s 0 0 1 %s %s L%s %s Z"/>' % (f(x), f(y), f(x + h * 0.6), f(y), f(r), f(r), f(x + h * 0.6), f(y + h), f(x), f(y + h))

def g_or(x, y, h=36):
    w = h * 1.1
    return '<path class="s f1" d="M%s %s Q%s %s %s %s Q%s %s %s %s Q%s %s %s %s Z"/>' % (
        f(x), f(y), f(x + w * 0.6), f(y), f(x + w), f(y + h / 2), f(x + w * 0.6), f(y + h), f(x), f(y + h), f(x + h * 0.3), f(y + h / 2), f(x), f(y))

def g_not(x, y, h=30):
    return P([(x, y), (x, y + h), (x + h * 0.9, y + h / 2)], "s f1") + C(x + h * 0.9 + 4, y + h / 2, 4, "s")

def gate_io(x, y, h, wout, out_x):
    """Hai chân vào và một chân ra cho cổng."""
    return L(x - 18, y + h * 0.28, x + 4, y + h * 0.28) + L(x - 18, y + h * 0.72, x + 4, y + h * 0.72) + L(wout, y + h / 2, out_x, y + h / 2)

def square(x0, y0, hgt, edges, end):
    """Xung vuông: edges là list hoành độ đổi mức, bắt đầu mức thấp."""
    pts = [(x0, y0)]; lvl = 0
    for e in edges:
        yv = y0 - hgt * lvl; pts.append((e, yv)); lvl = 1 - lvl; pts.append((e, y0 - hgt * lvl))
    pts.append((end, y0 - hgt * lvl))
    return P(pts, "s", False)

# ---------- các hình ----------
def ktd_fig():
    out = flow([("Sản xuất", "nhà máy điện"), ("Truyền tải", "cao áp"), ("Phân phối", "trung, hạ áp"), ("Sử dụng", "phụ tải")], W=440, ws=98, gap=12, y=18, tc="t")
    out += T(220, 92, "Kĩ thuật điện: sản xuất, truyền tải, phân phối, sử dụng điện năng", "t sm it")
    out += T(220, 112, "và chế tạo, vận hành các thiết bị điện", "t sm it")
    return out

def jobs_fig(root, kids):
    return tree2(root, kids, W=420, w=128, rw=170)

def grid_fig():
    out = box(8, 16, 86, 40, "Nhà máy", "6 – 22 kV", "s f1") + Ar(94, 36, 110, 36)
    out += box(110, 16, 92, 40, "MBA tăng áp", "", "s f2") + Ar(202, 36, 218, 36)
    out += box(218, 16, 104, 40, "Lưới truyền tải", "500/220/110 kV", "s f1") + Ar(322, 36, 338, 36)
    out += box(338, 16, 94, 40, "Trạm hạ áp", "", "s f2")
    out += L(385, 56, 385, 78) + L(385, 78, 330, 78) + Ar(330, 78, 330, 96)
    out += box(262, 96, 112, 40, "Lưới phân phối", "35/22/10 kV", "s f1") + Ar(262, 116, 246, 116)
    out += box(150, 96, 96, 40, "MBA phân phối", "", "s f2") + Ar(150, 116, 134, 116)
    out += box(20, 96, 114, 40, "Hộ tiêu thụ", "0,4 kV (380/220 V)", "s f1")
    out += T(220, 162, "Điện áp được nâng lên để truyền xa, hạ xuống để sử dụng", "t sm it")
    return out

def three_wave():
    out = Ar(30, 70, 410, 70, "s ax") + Ar(30, 128, 30, 12, "s ax") + T(408, 86, "t", "t it") + T(40, 16, "u", "t it", "start")
    out += wave(30, 70, 360, 46, 240, 0, "s a")
    out += wave(30, 70, 360, 46, 240, -2 * math.pi / 3, "s")
    out += wave(30, 70, 360, 46, 240, 2 * math.pi / 3, "s d")
    out += T(112, 20, "pha A", "t sm a") + T(392, 128, "pha B", "t sm") + T(300, 132, "pha C (nét đứt)", "t sm", "end")
    out += L(90, 70, 90, 120, "s g") + L(170, 70, 170, 120, "s g") + Ar(130, 112, 90, 112, "s thin") + Ar(130, 112, 170, 112, "s thin")
    out += T(130, 106, "120°", "t sm")
    return out

def star_fig():
    out = ""
    O = (90, 90)
    for i, (ang, nm) in enumerate(((90, "A"), (210, "B"), (330, "C"))):
        x = O[0] + 60 * math.cos(math.radians(ang)); y = O[1] - 60 * math.sin(math.radians(ang))
        out += L(O[0], O[1], x, y, "s a" if i == 0 else "s") + D(x, y)
        out += T(x + (0 if ang == 90 else (-10 if ang == 210 else 10)), y + (-8 if ang == 90 else 16), nm, "t b")
    out += D(*O, "dot a") + T(O[0] + 6, O[1] + 18, "O (trung tính)", "t sm", "start")
    out += T(90, 172, "Nối hình sao (Y)", "t sm b")
    # tam giác
    A = (320, 34); B = (268, 124); Cc = (372, 124)
    out += P([A, B, Cc], "s") + D(*A) + D(*B) + D(*Cc)
    out += T(320, 24, "A", "t b") + T(256, 138, "B", "t b") + T(384, 138, "C", "t b")
    out += T(320, 172, "Nối tam giác (Δ)", "t sm b")
    out += T(196, 40, "$U_d=\\sqrt{3}\\,U_p$", "t sm a") + T(196, 62, "$I_d=I_p$", "t sm a")
    out += T(392, 70, "$U_d=U_p$", "t sm a") + T(392, 92, "$I_d=\\sqrt{3}\\,I_p$", "t sm a")
    return out

def plant_fig():
    out = T(8, 20, "Nhiệt điện:", "t b", "start")
    out += flow([("Nhiên liệu", ""), ("Lò hơi", ""), ("Tua bin", ""), ("Máy phát", "")], W=440, ws=88, h=30, gap=14, y=28, tc="t")
    out += T(8, 88, "Thuỷ điện:", "t b", "start")
    out += flow([("Hồ chứa", ""), ("Ống dẫn", ""), ("Tua bin", ""), ("Máy phát", "")], W=440, ws=88, h=30, gap=14, y=96, tc="t")
    out += T(220, 150, "nhiệt năng/thế năng → cơ năng → điện năng", "t sm it")
    return out

def home_fig():
    out = box(10, 60, 70, 40, "Lưới", "0,4 kV") + Ar(80, 80, 96, 80)
    out += box(96, 60, 70, 40, "Công tơ", "đo kWh", "s f2") + Ar(166, 80, 182, 80)
    out += box(182, 60, 78, 40, "Aptomat", "tổng + RCD") + L(260, 80, 280, 80)
    out += L(280, 24, 280, 136)
    for i, (a, b) in enumerate((("Nhánh chiếu sáng", ""), ("Nhánh ổ cắm", ""), ("Nhánh điều hoà", ""))):
        y = 24 + i * 56
        out += Ar(280, y, 296, y) + R(296, y - 15, 136, 30, "s f2" if i % 2 else "s", 6) + T(364, y + 4, a, "t sm b")
    out += T(130, 146, "mỗi nhánh có aptomat nhánh riêng", "t sm it")
    return out

def dev_table():
    rows = [["Thiết bị", "Chức năng chính"], ["Cầu dao", "đóng/cắt bằng tay, có cầu chì"], ["Aptomat (MCB)", "tự cắt khi quá tải, ngắn mạch"],
            ["RCD/ELCB", "tự cắt khi có dòng rò (chống giật)"], ["Công tắc", "đóng/cắt mạch đèn, quạt"], ["Ổ cắm, phích", "lấy điện cho đồ dùng"]]
    return table(20, 10, rows, [120, 280])

def meter_fig():
    out = L(40, 30, 40, 66) + R(30, 66, 20, 36, "s f2") + L(40, 102, 40, 140) + T(22, 88, "U", "t it", "end")
    out += L(40, 30, 126, 30) + C(140, 30, 14, "s f1") + T(140, 35, "A", "t b") + L(154, 30, 300, 30) + T(140, 12, "ampe kế: nối tiếp", "t sm a")
    out += L(300, 30, 300, 140) + L(40, 140, 200, 140) + resistor(200, 140, 46, 14, "s f2") + L(246, 140, 300, 140) + T(223, 164, "Tải", "t sm")
    out += L(200, 140, 200, 104) + L(246, 140, 246, 104) + L(200, 104, 209, 104) + L(237, 104, 246, 104)
    out += C(223, 104, 14, "s f1") + T(223, 109, "V", "t b") + T(223, 78, "vôn kế: song song", "t sm a")
    return out

def ground_fig():
    out = L(20, 30, 400, 30) + T(24, 24, "Dây pha L", "t sm", "start") + L(20, 52, 400, 52, "s thin") + T(24, 66, "Dây trung tính N", "t sm", "start")
    out += R(200, 80, 120, 60, "s f1", 6) + T(260, 106, "Vỏ kim loại", "t sm b") + T(260, 122, "thiết bị", "t sm b")
    out += L(240, 30, 240, 80) + L(280, 52, 280, 80, "s thin")
    out += L(320, 110, 370, 110, "s a") + L(370, 110, 370, 160, "s a") + L(352, 160, 388, 160, "s a") + L(358, 166, 382, 166, "s a") + L(364, 172, 376, 172, "s a")
    out += T(364, 100, "dây nối đất (PE)", "t sm a")
    out += T(120, 150, "Rò điện ra vỏ → dòng chạy xuống đất,", "t sm") + T(120, 166, "RCD/aptomat cắt mạch", "t sm")
    return out

def ktdt_fig():
    out = flow([("Đầu vào", "cảm biến, tín hiệu"), ("Xử lí", "mạch điện tử, IC"), ("Đầu ra", "loa, đèn, động cơ")], W=420, ws=118, gap=24, y=18)
    out += box(150, 92, 120, 32, "Khối nguồn", "", "s f2")
    out += Ar(210, 92, 210, 66, "s d") + Ar(150, 108, 79, 66, "s d") + Ar(270, 108, 341, 66, "s d")
    return out

def color_fig():
    out = L(14, 40, 54, 40) + L(226, 40, 266, 40) + R(54, 22, 172, 36, "s f2", 14)
    cols = [("#a0522d", "nâu 1"), ("#111", "đen 0"), ("#e53935", "đỏ ×10²"), ("#d4af37", "nhũ vàng ±5%")]
    for i, (col, nm) in enumerate(cols):
        x = 80 + i * 34 + (20 if i == 3 else 0)
        out += '<rect x="%s" y="22" width="12" height="36" style="fill:%s;stroke:none"/>' % (x, col)
        out += L(x + 6, 58, x + 6, 72 + i * 15, "s thin") + T(x + 10, 80 + i * 15, nm, "t sm", "start")
    out += T(140, 150, "1 0 × 10² = 1000 Ω = 1 kΩ ± 5%", "t sm b")
    rows = [["Màu", "Số"], ["đen", "0"], ["nâu", "1"], ["đỏ", "2"], ["cam", "3"], ["vàng", "4"]]
    rows2 = [["Màu", "Số"], ["lục", "5"], ["lam", "6"], ["tím", "7"], ["xám", "8"], ["trắng", "9"]]
    out += table(290, 8, rows, [44, 26], rh=22) + table(366, 8, rows2, [44, 26], rh=22)
    return out

def semi_fig():
    out = diode_sym(60, 40) + T(60, 76, "Điốt", "t sm b") + T(30, 30, "A", "t sm") + T(90, 30, "K", "t sm")
    out += diode_sym(170, 40, led=True) + T(170, 76, "LED", "t sm b")
    out += bjt(280, 44) + T(286, 96, "Tranzito NPN", "t sm b")
    out += bjt(380, 44, False) + T(386, 96, "PNP", "t sm b")
    out += T(220, 124, "Điốt dẫn dòng theo một chiều: từ anot A sang katot K", "t sm it")
    return out

def rect_fig():
    out = Ar(20, 60, 200, 60, "s ax") + wave(24, 60, 168, 34, 84) + T(110, 118, "Điện áp vào xoay chiều", "t sm")
    out += Ar(208, 60, 226, 60, "s a")
    out += Ar(236, 100, 420, 100, "s ax") + wave(240, 100, 168, 34, 84, 0, "s a", fn=lambda x: abs(math.sin(2 * math.pi * x / 84)))
    out += T(330, 118, "Sau chỉnh lưu cầu (hai nửa chu kì)", "t sm")
    out += wave(240, 100, 168, 0, 84, 0, "s d", fn=lambda x: -1.0) + T(414, 60, "có tụ lọc: gần phẳng", "t sm a", "end")
    return out

def sig_fig():
    out = T(100, 16, "Tín hiệu tương tự", "t sm b") + Ar(14, 70, 190, 70, "s ax") + wave(18, 70, 168, 34, 84, 0, "s a")
    out += T(320, 16, "Tín hiệu số", "t sm b") + Ar(234, 104, 420, 104, "s ax") + square(238, 104, 60, [262, 290, 318, 330, 358, 392], 410)
    out += T(226, 48, "1", "t sm", "end") + T(226, 108, "0", "t sm", "end")
    out += T(100, 128, "biến thiên liên tục", "t sm it") + T(320, 128, "chỉ có hai mức 0 và 1", "t sm it")
    return out

def opamp_inv():
    oa, im, ip, o = opamp(200, 40, 70)
    out = oa
    out += L(60, im[1], 80, im[1]) + resistor(80, im[1], 40, 12, "s f2") + L(120, im[1], 200, im[1]) + T(100, im[1] - 12, "$R_1$", "t it")
    out += D(150, im[1]) + L(150, im[1], 150, 26) + L(150, 26, 220, 26) + resistor(220, 26, 44, 12, "s f2") + L(264, 26, 320, 26) + L(320, 26, 320, o[1]) + T(242, 14, "$R_f$", "t it")
    out += L(o[0], o[1], 360, o[1]) + D(320, o[1]) + D(360, o[1]) + T(366, o[1] + 4, "$U_{ra}$", "t it", "start")
    out += D(60, im[1]) + T(54, im[1] + 4, "$U_{vào}$", "t it", "end")
    out += L(170, ip[1], 200, ip[1]) + L(170, ip[1], 170, 130) + ground(170, 130)
    out += T(290, 156, "$K=\\dfrac{U_{ra}}{U_{vào}}=-\\dfrac{R_f}{R_1}$", "t a")
    return out

def opamp_cmp():
    out = Ar(20, 70, 300, 70, "s ax") + T(298, 86, "t", "t it")
    out += wave(24, 70, 260, 44, 130, 0, "s") + L(24, 48, 284, 48, "s d") + T(306, 52, "$U_{ch}$", "t it a", "start")
    xs = []
    for k in range(2):
        a = 130 * k + 130 * math.asin(0.5) / (2 * math.pi); b = 130 * k + 65 - 130 * math.asin(0.5) / (2 * math.pi)
        xs += [24 + a, 24 + b]
    out += Ar(20, 150, 300, 150, "s ax") + square(24, 150, 26, xs, 284) + T(306, 136, "$U_{ra}$", "t it a", "start")
    for x in xs: out += L(x, 48, x, 124, "s g")
    out += T(170, 18, "Vào &gt; ngưỡng thì ra mức cao", "t sm b")
    return out

def gates_fig():
    out = ""
    # AND
    x, y = 40, 30
    out += g_and(x, y) + gate_io(x, y, 36, x + 39.6, x + 64) + T(x + 22, y - 8, "AND", "t sm b") + T(x + 70, y + 22, "A·B", "t sm", "start")
    x = 180
    out += g_or(x, y) + L(x - 18, y + 10, x + 8, y + 10) + L(x - 18, y + 26, x + 8, y + 26) + L(x + 39.6, y + 18, x + 64, y + 18) + T(x + 20, y - 8, "OR", "t sm b") + T(x + 70, y + 22, "A+B", "t sm", "start")
    x = 330
    out += g_not(x, y + 3) + L(x - 18, y + 18, x, y + 18) + L(x + 35, y + 18, x + 58, y + 18) + T(x + 14, y - 8, "NOT", "t sm b") + T(x + 30, y + 58, "Y = Ā", "t sm")
    x, y = 110, 112
    out += g_and(x, y) + C(x + 43.6, y + 18, 4) + gate_io(x, y, 36, x + 47.6, x + 70) + T(x + 22, y - 8, "NAND", "t sm b")
    x = 260
    out += g_or(x, y) + C(x + 43.6, y + 18, 4) + L(x - 18, y + 10, x + 8, y + 10) + L(x - 18, y + 26, x + 8, y + 26) + L(x + 47.6, y + 18, x + 70, y + 18) + T(x + 20, y - 8, "NOR", "t sm b")
    return out

def truth_fig():
    rows = [["A", "B", "AND", "OR", "NAND", "NOR", "XOR"]]
    for a in (0, 1):
        for b in (0, 1):
            rows.append([str(a), str(b), str(a & b), str(a | b), str(1 - (a & b)), str(1 - (a | b)), str(a ^ b)])
    return table(30, 10, rows, [40, 40, 56, 56, 64, 56, 56], rh=24)

def counter_fig():
    out = T(30, 34, "CLK", "t sm b", "end") + square(40, 40, 22, [60 + 40 * i for i in range(9)], 400)
    out += T(30, 84, "$Q_0$", "t it", "end") + square(40, 90, 22, [100 + 80 * i for i in range(4)], 400)
    out += T(30, 134, "$Q_1$", "t it", "end") + square(40, 140, 22, [180, 340], 400)
    for i in range(4): out += L(100 + 80 * i, 44, 100 + 80 * i, 146, "s g")
    out += T(220, 164, "Bộ đếm 2 bit: Q1Q0 = 00 → 01 → 10 → 11 → 00 (đổi trạng thái ở sườn xuống)", "t sm it")
    return out

def mcu_fig():
    out = R(110, 14, 220, 120, "s thin", 10) + T(220, 30, "Vi điều khiển (một chip)", "t sm b")
    out += box(124, 40, 70, 36, "CPU", "", "s f1", "t b") + box(246, 40, 70, 36, "Bộ nhớ", "Flash, RAM", "s f2")
    out += box(124, 88, 70, 36, "Timer, ADC", "", "s f2") + box(246, 88, 70, 36, "Cổng I/O", "", "s f1")
    out += L(194, 58, 246, 58) + L(194, 106, 246, 106) + L(220, 58, 220, 106, "s a") + T(226, 86, "bus", "t sm a", "start")
    out += Ar(30, 66, 110, 66) + T(60, 56, "cảm biến", "t sm") + T(60, 84, "nút nhấn", "t sm")
    out += Ar(330, 106, 420, 106) + T(380, 96, "LED, rơ le", "t sm") + T(380, 124, "động cơ", "t sm")
    return out

def blink_fig():
    out = R(150, 6, 120, 24, "s f1", 12) + T(210, 22, "Bắt đầu", "t sm b") + Ar(210, 30, 210, 40)
    out += box(120, 40, 180, 26, "setup(): chân 13 là OUTPUT", "", "s f2", "t sm") + Ar(210, 66, 210, 78)
    steps = ["LED sáng (HIGH)", "chờ 1000 ms", "LED tắt (LOW)", "chờ 1000 ms"]
    for i, s in enumerate(steps):
        y = 78 + i * 34
        out += box(150, y, 120, 24, s, "", "s", "t sm") + (Ar(210, y + 24, 210, y + 34) if i < 3 else "")
    out += L(270, 192, 320, 192, "s a") + L(320, 192, 320, 90, "s a") + Ar(320, 90, 270, 90, "s a") + T(326, 146, "loop()", "t sm a", "start")
    return out

def auto_light():
    out = flow([("Cảm biến", "quang trở/LDR"), ("Vi điều khiển", "so sánh ngưỡng"), ("Cơ cấu chấp hành", "rơ le, đèn")], W=440, ws=[110, 120, 140], gap=18, y=18, tc="t")
    out += T(220, 96, "Trời tối (giá trị ADC < ngưỡng) ⇒ bật đèn; trời sáng ⇒ tắt đèn".replace("<", "&lt;"), "t sm it")
    return out

G12 = [
# ===================== CHƯƠNG I =====================
CH(r"Chương I. Giới thiệu chung về kĩ thuật điện (Công nghệ 12 – Công nghệ điện – điện tử)", [
  r"Kĩ thuật điện nghiên cứu, ứng dụng việc sản xuất, truyền tải, phân phối, sử dụng điện năng và chế tạo thiết bị điện.",
  r"Các ngành nghề kĩ thuật điện: kĩ sư, kĩ thuật viên, thợ điện; yêu cầu về năng lực, phẩm chất, an toàn.",
 ], [
 U(r"Bài 1. Khái quát về kĩ thuật điện", [
   r"<b>Kĩ thuật điện</b> là lĩnh vực kĩ thuật ứng dụng các hiện tượng, định luật điện – từ để <b>sản xuất, truyền tải, phân phối, điều khiển và sử dụng điện năng</b>, đồng thời thiết kế, chế tạo, lắp đặt, vận hành, bảo dưỡng các thiết bị, hệ thống điện.",
   r"<b>Vai trò</b>: điện năng dễ chuyển hoá thành các dạng năng lượng khác (cơ năng – động cơ, nhiệt năng – bếp điện, quang năng – đèn, hoá năng – nạp ắc quy), truyền đi xa dễ dàng, điều khiển và tự động hoá thuận tiện. Kĩ thuật điện là nền tảng của công nghiệp, nông nghiệp, giao thông, thông tin và sinh hoạt.",
   r"<b>Các lĩnh vực chính</b>: sản xuất điện (nhà máy nhiệt điện, thuỷ điện, điện hạt nhân, điện gió, điện mặt trời); truyền tải và phân phối (đường dây, trạm biến áp); sử dụng điện (chiếu sáng, động cơ, thiết bị gia dụng); đo lường, điều khiển và tự động hoá; chế tạo thiết bị điện (máy biến áp, máy điện, khí cụ điện).",
   r"<b>Triển vọng</b>: lưới điện thông minh (smart grid), năng lượng tái tạo, xe điện, nhà thông minh… Lưu ý: kĩ thuật điện chủ yếu xử lí <i>năng lượng</i> điện (công suất lớn); kĩ thuật điện tử chủ yếu xử lí <i>tín hiệu</i> (công suất nhỏ).",
  ], S(440, 124, ktd_fig(), cap="Các khâu của kĩ thuật điện"),
  [(r"Nhận biết lĩnh vực của kĩ thuật điện", r"Xác định công việc thuộc khâu nào: sản xuất, truyền tải – phân phối, sử dụng, đo lường – điều khiển hay chế tạo thiết bị.",
    [(r"Xếp các hoạt động sau vào lĩnh vực của kĩ thuật điện: (a) vận hành tua bin ở nhà máy thuỷ điện; (b) kéo đường dây 220 kV; (c) lắp đặt hệ thống chiếu sáng toà nhà; (d) chế tạo máy biến áp.", [
      r"(a) Tua bin – máy phát tạo ra điện ⇒ sản xuất điện năng.",
      r"(b) Đường dây cao áp đưa điện đi xa ⇒ truyền tải điện năng.",
      r"(c) Chiếu sáng là biến điện năng thành quang năng ⇒ sử dụng điện năng.",
      r"(d) Máy biến áp là thiết bị điện ⇒ chế tạo thiết bị điện.",
      r"Vậy (a) sản xuất, (b) truyền tải, (c) sử dụng, (d) chế tạo thiết bị điện."])]),
   (r"Phân tích sự chuyển hoá điện năng", r"Xét dạng năng lượng đầu ra có ích của thiết bị: cơ năng, nhiệt năng, quang năng hay hoá năng.",
    [(r"Điện năng được chuyển hoá thành dạng năng lượng nào trong: máy bơm nước, ấm siêu tốc, đèn LED, sạc pin điện thoại?", [
      r"Máy bơm: động cơ điện quay ⇒ cơ năng.",
      r"Ấm siêu tốc: dây đốt nóng ⇒ nhiệt năng.",
      r"Đèn LED ⇒ quang năng; sạc pin ⇒ hoá năng tích trong pin.",
      r"Vậy lần lượt là cơ năng, nhiệt năng, quang năng và hoá năng."])]),
  ]),
 U(r"Bài 2. Ngành nghề trong lĩnh vực kĩ thuật điện", [
   r"<b>Kĩ sư điện</b>: nghiên cứu, thiết kế, tính toán hệ thống điện, nhà máy, trạm biến áp, thiết bị điện; chỉ đạo thi công, vận hành. Thường cần trình độ đại học. <b>Kĩ thuật viên điện</b>: hỗ trợ kĩ sư, lắp đặt, thử nghiệm, vận hành, bảo trì hệ thống (trình độ cao đẳng, trung cấp).",
   r"<b>Thợ điện</b> (thợ lắp đặt, sửa chữa điện): đi dây, lắp đặt, sửa chữa mạng điện, thiết bị điện dân dụng và công nghiệp; <b>thợ vận hành</b> trạm, đường dây. Nơi làm việc: nhà máy điện, công ti điện lực, khu công nghiệp, toà nhà, công ti xây lắp.",
   r"<b>Yêu cầu</b>: kiến thức toán, vật lí, kĩ thuật điện; đọc được bản vẽ, sơ đồ điện; sử dụng dụng cụ đo; có sức khoẻ, không sợ độ cao (với nghề đường dây); cẩn thận, kỉ luật, <b>tuân thủ tuyệt đối quy tắc an toàn điện</b>; làm việc nhóm, cập nhật công nghệ mới.",
   r"Khi chọn nghề cần đối chiếu sở thích, năng lực, điều kiện sức khoẻ với yêu cầu nghề và nhu cầu thị trường lao động (năng lượng tái tạo, tự động hoá đang cần nhiều nhân lực).",
  ], S(420, 130, jobs_fig("Nghề kĩ thuật điện", [("Kĩ sư điện", "thiết kế, tính toán"), ("Kĩ thuật viên", "lắp đặt, vận hành"), ("Thợ điện", "đi dây, sửa chữa")]), cap="Một số nghề trong lĩnh vực kĩ thuật điện"),
  [(r"Xác định nghề phù hợp với công việc", r"Thiết kế, tính toán ⇒ kĩ sư; lắp đặt, thử nghiệm, vận hành có hướng dẫn ⇒ kĩ thuật viên; thi công, sửa chữa trực tiếp ⇒ thợ điện.",
    [(r"Công việc “tính toán, lựa chọn máy biến áp và dây dẫn cho trạm biến áp khu công nghiệp” và “sửa ổ cắm bị cháy trong căn hộ” thuộc nghề nào?", [
      r"Tính toán, lựa chọn thiết bị cho trạm là công việc thiết kế ⇒ kĩ sư điện.",
      r"Sửa ổ cắm trong căn hộ là sửa chữa điện dân dụng ⇒ thợ điện.",
      r"Vậy lần lượt là kĩ sư điện và thợ điện (dân dụng)."])]),
   (r"Đánh giá sự phù hợp với nghề", r"So sánh năng lực, sở thích, sức khoẻ của bản thân với yêu cầu của nghề.",
    [(r"Một bạn học tốt Vật lí, thích lắp ráp, nhưng sợ độ cao. Có nên chọn nghề thợ đường dây tải điện cao áp không? Gợi ý nghề khác.", [
      r"Thợ đường dây phải làm việc trên cột điện cao ⇒ không hợp với người sợ độ cao.",
      r"Bạn có thế mạnh Vật lí và thích lắp ráp ⇒ hợp với lắp đặt, sửa chữa điện dân dụng, kĩ thuật viên tủ điện, hoặc kĩ sư thiết kế.",
      r"Vậy không nên chọn thợ đường dây; có thể chọn kĩ thuật viên lắp đặt điện hoặc học kĩ sư điện."])]),
  ]),
 ]),
# ===================== CHƯƠNG II =====================
CH(r"Chương II. Hệ thống điện quốc gia", [
  r"Hệ thống điện quốc gia gồm nguồn điện, lưới điện (truyền tải, phân phối) và phụ tải, liên kết thống nhất.",
  r"Mạch điện xoay chiều ba pha: nối sao, nối tam giác; quan hệ giữa đại lượng dây và đại lượng pha.",
  r"Sản xuất điện năng: nhiệt điện, thuỷ điện, điện hạt nhân, điện gió, điện mặt trời.",
 ], [
 U(r"Bài 3. Hệ thống điện quốc gia", [
   r"<b>Hệ thống điện quốc gia</b> gồm <b>nguồn điện</b> (các nhà máy điện), <b>lưới điện</b> (đường dây và trạm biến áp) và <b>các hộ tiêu thụ</b> (phụ tải), được liên kết và điều khiển thống nhất để sản xuất, truyền tải, phân phối điện liên tục, an toàn, kinh tế.",
   r"<b>Lưới truyền tải</b> có điện áp cao: 500 kV (đường dây 500 kV Bắc – Nam), 220 kV, 110 kV. <b>Lưới phân phối</b>: trung áp 35 kV, 22 kV, 15 kV, 10 kV, 6 kV và hạ áp 0,4 kV (380/220 V) đưa điện đến hộ dùng. Máy phát trong nhà máy thường có điện áp 6–22 kV, phải qua <b>máy biến áp tăng áp</b> trước khi truyền đi.",
   r"<b>Vì sao truyền tải ở điện áp cao?</b> Công suất hao phí trên dây: $\Delta P = \dfrac{P^2 R}{U^2}$ (coi $\cos\varphi = 1$). Tăng $U$ lên $n$ lần thì $\Delta P$ giảm $n^2$ lần, tiết kiệm dây dẫn và năng lượng.",
   r"<b>Phụ tải</b>: công nghiệp, nông nghiệp, dịch vụ, sinh hoạt. Đặc điểm: điện năng không tích trữ được với quy mô lớn nên sản xuất phải cân bằng với tiêu thụ từng thời điểm; trung tâm điều độ điều phối nguồn theo đồ thị phụ tải (cao điểm buổi tối).",
  ], S(440, 172, grid_fig(), cap="Sơ đồ khối hệ thống điện quốc gia"),
  [(r"Tính công suất hao phí trên đường dây", r"Dùng $\Delta P = \dfrac{P^2 R}{U^2}$ ($\cos\varphi = 1$); đổi đơn vị về W, V, Ω.",
    [(r"Truyền công suất $P = 1\ \text{MW}$ trên đường dây có điện trở tổng $R = 10\ \Omega$. Tính hao phí khi $U = 10\ \text{kV}$ và khi $U = 100\ \text{kV}$.", [
      r"$U = 10^4$ V: $\Delta P = \dfrac{(10^6)^2 \cdot 10}{(10^4)^2} = 10^5\ \text{W} = 100\ \text{kW}$ (10% công suất).",
      r"$U = 10^5$ V: $\Delta P = \dfrac{10^{12} \cdot 10}{10^{10}} = 10^3\ \text{W} = 1\ \text{kW}$.",
      r"Điện áp tăng 10 lần thì hao phí giảm 100 lần.",
      r"Vậy hao phí là 100 kW và 1 kW; truyền tải ở điện áp cao giảm mạnh tổn thất."])]),
   (r"Xác định cấp điện áp của lưới", r"Từ 110 kV trở lên: truyền tải; 6–35 kV: phân phối trung áp; 0,4 kV: hạ áp sinh hoạt.",
    [(r"Cho các đường dây 500 kV, 22 kV, 0,4 kV. Mỗi đường dây thuộc lưới nào?", [
      r"500 kV ⇒ lưới truyền tải (siêu cao áp).",
      r"22 kV ⇒ lưới phân phối trung áp.",
      r"0,4 kV ⇒ lưới phân phối hạ áp đến các hộ gia đình.",
      r"Vậy lần lượt là truyền tải, phân phối trung áp, phân phối hạ áp."])]),
  ]),
 U(r"Bài 4. Mạch điện xoay chiều ba pha", [
   r"<b>Nguồn ba pha</b> (máy phát điện ba pha) có ba cuộn dây đặt lệch nhau 120° trong không gian, tạo ra ba sức điện động cùng biên độ, cùng tần số (50 Hz ở Việt Nam), lệch pha nhau $\dfrac{2\pi}{3}$ (một phần ba chu kì). Các pha kí hiệu A, B, C; đầu cuối X, Y, Z.",
   r"<b>Nối hình sao (Y)</b>: ba điểm cuối X, Y, Z nối chung thành <b>điểm trung tính O</b>; có thể kéo dây trung tính (mạch 4 dây). Khi đó $U_d = \sqrt{3}\,U_p$, $I_d = I_p$. <b>Nối tam giác (Δ)</b>: đầu pha này nối cuối pha kia; $U_d = U_p$, $I_d = \sqrt{3}\,I_p$ (tải đối xứng).",
   r"<b>Đại lượng pha</b>: điện áp, dòng điện trên mỗi pha (cuộn dây nguồn hoặc tải). <b>Đại lượng dây</b>: điện áp giữa hai dây pha, dòng trên dây pha. Mạng hạ áp 380/220 V: $U_d = 380$ V, $U_p = 220$ V, vì $220\sqrt{3} \approx 380$.",
   r"<b>Ưu điểm</b> của điện ba pha: tiết kiệm dây dẫn, tạo từ trường quay cho động cơ không đồng bộ ba pha, cung cấp được hai cấp điện áp. <b>Dây trung tính</b> giữ cho điện áp pha trên tải không đối xứng (sinh hoạt) ổn định; không được lắp cầu chì, aptomat một cực trên dây trung tính.",
   r"Công suất tải ba pha đối xứng: $P = 3U_pI_p\cos\varphi = \sqrt{3}\,U_dI_d\cos\varphi$.",
  ], S(420, 140, three_wave(), cap="Ba điện áp pha lệch nhau 120°"),
  [(r"Tính đại lượng dây, đại lượng pha", r"Sao: $U_d = \sqrt{3}U_p$, $I_d = I_p$. Tam giác: $U_d = U_p$, $I_d = \sqrt{3}I_p$. Dòng pha $I_p = \dfrac{U_p}{Z_p}$.",
    [(r"Tải ba pha gồm ba điện trở $R = 22\ \Omega$ nối hình sao vào mạng 380/220 V. Tính $U_p$, $I_p$, $I_d$ và công suất tải.", [
      r"Nối sao: $U_p = \dfrac{U_d}{\sqrt{3}} = \dfrac{380}{\sqrt{3}} \approx 220$ V.",
      r"$I_p = \dfrac{U_p}{R} = \dfrac{220}{22} = 10$ A; $I_d = I_p = 10$ A.",
      r"$P = 3U_pI_p = 3 \cdot 220 \cdot 10 = 6600$ W.",
      r"Vậy $U_p = 220$ V, $I_p = I_d = 10$ A, $P = 6{,}6$ kW."]),
     (r"Ba điện trở $R = 38\ \Omega$ nối tam giác vào mạng có $U_d = 380$ V. Tính dòng pha và dòng dây.", [
      r"Nối tam giác: $U_p = U_d = 380$ V.",
      r"$I_p = \dfrac{380}{38} = 10$ A.",
      r"$I_d = \sqrt{3}\,I_p \approx 17{,}3$ A.",
      r"Vậy $I_p = 10$ A, $I_d \approx 17{,}3$ A."])]),
   (r"Chọn cách nối tải", r"Điện áp định mức của mỗi pha tải bằng $U_p$ của mạng nếu nối sao (bằng $U_d/\sqrt{3}$), bằng $U_d$ nếu nối tam giác.",
    [(r"Động cơ ba pha ghi Δ/Y – 220/380 V. Mạng điện 380/220 V thì phải nối động cơ thế nào?", [
      r"Mỗi cuộn dây động cơ chịu được 220 V.",
      r"Nối sao vào mạng $U_d = 380$ V thì mỗi cuộn chịu $U_p = 220$ V (đúng định mức); nối tam giác thì mỗi cuộn chịu 380 V (quá áp).",
      r"Vậy phải nối động cơ hình sao (Y)."])]),
  ]),
 U(r"Bài 5. Sản xuất điện năng", [
   r"<b>Nhà máy nhiệt điện</b>: đốt than, dầu, khí → lò hơi tạo hơi nước áp suất cao → làm quay tua bin hơi → quay máy phát điện. Chuyển hoá: hoá năng → nhiệt năng → cơ năng → điện năng. Hiệu suất khoảng 30–40%; gây khí thải $\mathrm{CO_2}$, bụi.",
   r"<b>Nhà máy thuỷ điện</b>: nước từ hồ chứa trên cao theo ống dẫn chảy xuống làm quay tua bin nước → máy phát. Chuyển hoá: thế năng của nước → động năng → điện năng. Công suất phụ thuộc lưu lượng và chiều cao cột nước; không khí thải nhưng ảnh hưởng hệ sinh thái, phụ thuộc mùa mưa. Ví dụ: thuỷ điện Hoà Bình, Sơn La.",
   r"<b>Điện hạt nhân</b>: nhiệt từ phản ứng phân hạch hạt nhân urani tạo hơi nước quay tua bin. <b>Điện gió</b>: gió quay cánh tua bin gắn máy phát. <b>Điện mặt trời</b>: pin quang điện biến trực tiếp quang năng thành điện năng một chiều, qua bộ nghịch lưu (inverter) đổi thành xoay chiều để hoà lưới.",
   r"<b>Năng lượng tái tạo</b> (gió, mặt trời, thuỷ năng, sinh khối) sạch, vô tận nhưng phụ thuộc thời tiết, nên cần kết hợp nhiều loại nguồn và hệ thống lưu trữ.",
  ], S(440, 160, plant_fig(), cap="Nguyên lí nhà máy nhiệt điện và thuỷ điện"),
  [(r"Phân tích quá trình chuyển hoá năng lượng", r"Lần theo dòng năng lượng từ nguồn ban đầu tới máy phát; gọi tên từng dạng năng lượng.",
    [(r"Trình bày chuỗi chuyển hoá năng lượng trong nhà máy điện gió và điện mặt trời.", [
      r"Điện gió: động năng của gió → cơ năng quay cánh và trục tua bin → điện năng ở máy phát.",
      r"Điện mặt trời: quang năng → điện năng một chiều trong pin quang điện → bộ nghịch lưu đổi thành xoay chiều.",
      r"Vậy điện gió qua khâu cơ năng và máy phát, còn pin mặt trời biến đổi trực tiếp quang năng thành điện năng."])]),
   (r"Tính điện năng sản xuất", r"$A = P \cdot t$; điện năng thực tế $= P \cdot t \cdot$ hệ số khai thác (nếu có). Đổi 1 MWh = 1000 kWh.",
    [(r"Một hệ điện mặt trời áp mái công suất 5 kW, trung bình mỗi ngày phát tương đương 4 giờ đầy công suất. Tính điện năng một tháng (30 ngày).", [
      r"Điện năng mỗi ngày: $A_1 = 5 \cdot 4 = 20$ kWh.",
      r"Một tháng: $A = 20 \cdot 30 = 600$ kWh.",
      r"Vậy hệ thống phát khoảng 600 kWh mỗi tháng."])]),
  ]),
 ]),
# ===================== CHƯƠNG III =====================
CH(r"Chương III. Mạng điện hạ áp dùng trong sinh hoạt", [
  r"Cấu trúc mạng điện hạ áp: lưới 0,4 kV → công tơ → aptomat tổng → các nhánh → thiết bị.",
  r"Thiết bị đóng cắt, bảo vệ và lấy điện; dụng cụ đo điện; an toàn và tiết kiệm điện năng.",
 ], [
 U(r"Bài 6. Cấu trúc mạng điện hạ áp dùng trong sinh hoạt", [
   r"<b>Mạng điện hạ áp sinh hoạt</b> nhận điện từ máy biến áp phân phối (22/0,4 kV), cấp cho hộ gia đình điện áp một pha 220 V (một dây pha và dây trung tính) hoặc ba pha 380/220 V cho hộ có thiết bị lớn. Tần số 50 Hz.",
   r"<b>Cấu trúc</b> mạng điện trong nhà: đường dây từ lưới → <b>công tơ điện</b> (đo điện năng tiêu thụ) → <b>aptomat tổng</b> (thường kết hợp chống dòng rò) → <b>bảng điện</b> chia thành các <b>mạch nhánh</b> (chiếu sáng, ổ cắm, điều hoà, bình nóng lạnh…), mỗi nhánh có aptomat riêng → công tắc, ổ cắm → đồ dùng điện.",
   r"<b>Yêu cầu</b>: đảm bảo cung cấp đủ công suất, an toàn cho người và thiết bị, dễ kiểm tra sửa chữa, thẩm mĩ, tiết kiệm. Dây dẫn chọn theo dòng điện (tiết diện đủ lớn); dây pha phải qua thiết bị đóng cắt; nên có dây nối đất bảo vệ (PE) cho thiết bị vỏ kim loại.",
   r"Chia nhánh giúp khi một nhánh sự cố chỉ nhánh đó bị cắt, các nhánh khác vẫn hoạt động; thiết bị công suất lớn (điều hoà, bình nóng lạnh) nên đi nhánh riêng.",
  ], S(440, 156, home_fig(), cap="Cấu trúc mạng điện hạ áp trong gia đình"),
  [(r"Tính dòng điện và tổng công suất của mạch nhánh", r"Tổng công suất $P = \sum P_i$; dòng điện một pha $I = \dfrac{P}{U}$ (coi $\cos\varphi \approx 1$), $U = 220$ V.",
    [(r"Nhánh ổ cắm phòng khách cấp cho ti vi 150 W, quạt 60 W, nồi lẩu 1500 W dùng đồng thời. Tính dòng điện của nhánh.", [
      r"Tổng công suất: $P = 150 + 60 + 1500 = 1710$ W.",
      r"$I = \dfrac{P}{U} = \dfrac{1710}{220} \approx 7{,}8$ A.",
      r"Vậy dòng điện của nhánh khoảng 7,8 A."])]),
   (r"Nhận xét sơ đồ mạng điện", r"Kiểm tra thứ tự công tơ → aptomat tổng → nhánh; thiết bị đóng cắt phải đặt trên dây pha; thiết bị lớn có nhánh riêng.",
    [(r"Một bạn lắp công tắc đèn trên dây trung tính. Đèn vẫn tắt bật bình thường. Cách lắp này có an toàn không?", [
      r"Khi công tắc ngắt dây trung tính, đui đèn vẫn nối với dây pha nên vẫn có điện.",
      r"Thay bóng đèn khi tưởng đã tắt có thể bị điện giật.",
      r"Vậy không an toàn; công tắc phải lắp trên dây pha."])]),
  ]),
 U(r"Bài 7. Thiết bị đóng cắt và lấy điện trong gia đình", [
   r"<b>Cầu dao</b>: đóng cắt mạch bằng tay, thường kèm cầu chì bảo vệ; ngày nay ít dùng. <b>Cầu chì</b>: dây chảy nóng chảy và ngắt mạch khi dòng vượt mức. <b>Aptomat (MCB)</b>: tự động cắt mạch khi <b>quá tải</b> (nhờ phần tử nhiệt – băng kép) hoặc <b>ngắn mạch</b> (nhờ cuộn từ), đóng lại được sau khi khắc phục sự cố.",
   r"<b>Aptomat chống dòng rò (RCD, RCCB, ELCB)</b>: so sánh dòng điện đi vào trên dây pha và dòng về trên dây trung tính; khi chênh lệch (dòng rò qua người hoặc qua vỏ thiết bị xuống đất) vượt ngưỡng (thường 30 mA) thì cắt mạch trong khoảng vài chục mili giây, bảo vệ người khỏi điện giật.",
   r"<b>Công tắc</b>: đóng cắt mạch đèn, quạt (công tắc hai cực, ba cực/đảo chiều để điều khiển một đèn ở hai nơi). <b>Ổ cắm, phích cắm</b>: lấy điện cho đồ dùng; loại ba chấu có cực nối đất.",
   r"<b>Chọn aptomat</b>: dòng định mức $I_{đm}$ lớn hơn dòng làm việc lâu dài của mạch nhưng nhỏ hơn dòng cho phép của dây dẫn; thường chọn $I_{đm} \approx (1{,}25 \div 1{,}5) I_{tt}$ rồi lấy giá trị tiêu chuẩn gần nhất (6, 10, 16, 20, 25, 32, 40, 50, 63 A). Điện áp định mức không nhỏ hơn điện áp mạng.",
  ], S(440, 160, dev_table(), cap="Thiết bị đóng cắt, bảo vệ và lấy điện"),
  [(r"Chọn aptomat cho mạch điện", r"Tính $I_{tt} = \dfrac{P}{U}$, nhân hệ số 1,25–1,5, chọn giá trị tiêu chuẩn ngay trên.",
    [(r"Chọn aptomat cho nhánh bình nóng lạnh 2500 W, điện áp 220 V.", [
      r"$I_{tt} = \dfrac{2500}{220} \approx 11{,}4$ A.",
      r"$I_{đm} \approx 1{,}25 \cdot 11{,}4 \approx 14{,}2$ A đến $1{,}5 \cdot 11{,}4 \approx 17$ A.",
      r"Giá trị tiêu chuẩn phù hợp: 16 A.",
      r"Vậy chọn aptomat 16 A – 230 V (nên kèm chống giật vì bình nóng lạnh dùng trong nhà tắm)."])]),
   (r"Giải thích hoạt động của thiết bị bảo vệ", r"Xác định sự cố: quá tải, ngắn mạch hay rò điện; mỗi loại do bộ phận nào phát hiện.",
    [(r"Vì sao khi chạm vào vỏ máy giặt bị rò điện thì RCD cắt, còn aptomat thường (MCB) không cắt?", [
      r"Dòng điện rò qua người xuống đất chỉ khoảng vài chục mA, rất nhỏ so với dòng định mức của MCB (hàng chục A) nên MCB không nhận biết.",
      r"RCD so sánh dòng đi và dòng về; phần đi xuống đất tạo chênh lệch ≥ 30 mA nên RCD tác động.",
      r"Vậy RCD bảo vệ người khỏi điện giật, còn MCB chỉ bảo vệ quá tải và ngắn mạch."])]),
  ]),
 U(r"Bài 8. Đồng hồ đo điện", [
   r"<b>Ampe kế</b> đo cường độ dòng điện, mắc <b>nối tiếp</b> với tải (điện trở trong rất nhỏ). <b>Vôn kế</b> đo điện áp, mắc <b>song song</b> với đoạn mạch cần đo (điện trở trong rất lớn). <b>Oát kế</b> đo công suất; <b>công tơ điện</b> đo điện năng tiêu thụ, đơn vị kWh (1 kWh = 1 “số điện” = $3{,}6 \cdot 10^6$ J).",
   r"<b>Đồng hồ vạn năng</b> (VOM, DMM) đo được điện áp một chiều (DCV), xoay chiều (ACV), dòng điện (DCA), điện trở (Ω), kiểm tra thông mạch, điốt… Khi đo phải chọn đúng đại lượng và thang đo lớn hơn giá trị dự kiến; <b>không đo điện trở khi mạch đang có điện</b>; không để thang đo dòng hoặc điện trở khi đo điện áp.",
   r"<b>Kí hiệu trên mặt đồng hồ</b>: dòng một chiều (—), xoay chiều (~); cấp chính xác (ví dụ 1,5 nghĩa là sai số tối đa 1,5% thang đo). <b>Ampe kìm</b> đo dòng xoay chiều mà không cần cắt mạch (kẹp quanh một dây dẫn).",
   r"Điện năng tiêu thụ: $A = P \cdot t$ (kWh khi $P$ tính bằng kW, $t$ bằng giờ). Chỉ số công tơ tháng này trừ tháng trước là điện năng đã dùng.",
  ], S(360, 170, meter_fig(), cap="Cách mắc ampe kế và vôn kế"),
  [(r"Tính điện năng và tiền điện", r"$A = \sum P_i t_i$ (kWh); hoặc lấy hiệu hai chỉ số công tơ; tiền điện = số kWh × đơn giá (tính theo bậc nếu có).",
    [(r"Gia đình dùng 4 bóng LED 15 W mỗi ngày 6 giờ và một tủ lạnh 120 W chạy trung bình 12 giờ/ngày. Tính điện năng tiêu thụ trong 30 ngày.", [
      r"Đèn: $4 \cdot 15 \cdot 6 = 360$ Wh/ngày $= 0{,}36$ kWh/ngày.",
      r"Tủ lạnh: $120 \cdot 12 = 1440$ Wh/ngày $= 1{,}44$ kWh/ngày.",
      r"30 ngày: $(0{,}36 + 1{,}44) \cdot 30 = 54$ kWh.",
      r"Vậy gia đình tiêu thụ 54 kWh (54 số điện)."])]),
   (r"Chọn thang đo và cách mắc", r"Đo dòng: nối tiếp, thang A; đo áp: song song, thang V (AC hay DC); thang đo phải lớn hơn giá trị cần đo.",
    [(r"Dùng đồng hồ vạn năng đo điện áp ổ cắm 220 V. Chọn thang nào trong các thang ACV 20 V, ACV 200 V, ACV 750 V, DCV 1000 V?", [
      r"Điện áp ổ cắm là xoay chiều ⇒ chọn thang ACV.",
      r"Thang phải lớn hơn 220 V (giá trị đỉnh và dao động) ⇒ loại 20 V, 200 V.",
      r"Vậy chọn thang ACV 750 V và mắc que đo song song (cắm vào hai lỗ ổ điện)."])]),
  ]),
 U(r"Bài 9. An toàn điện và sử dụng điện tiết kiệm", [
   r"<b>Nguyên nhân tai nạn điện</b>: chạm trực tiếp vào vật mang điện (dây trần, ổ cắm hỏng); chạm vào vỏ thiết bị bị rò điện; vi phạm khoảng cách an toàn với lưới điện cao áp; điện áp bước khi dây điện đứt rơi xuống đất. Dòng điện xoay chiều qua người từ khoảng 10 mA đã gây co giật, khó tự rời ra; vài chục mA trở lên có thể nguy hiểm tính mạng.",
   r"<b>Biện pháp an toàn</b>: cách điện tốt dây dẫn; che chắn vật mang điện; <b>nối đất bảo vệ</b> vỏ kim loại thiết bị; dùng RCD chống giật; cắt điện trước khi sửa chữa và treo biển báo; dùng dụng cụ cách điện (găng, ủng, thảm cao su, bút thử điện); không đến gần, thả diều gần đường dây cao áp.",
   r"<b>Cứu người bị điện giật</b>: nhanh chóng tách nạn nhân khỏi nguồn điện (ngắt aptomat, rút phích; hoặc dùng vật cách điện khô gạt dây điện), không chạm tay trực tiếp vào nạn nhân; sau đó sơ cứu (kiểm tra thở, hô hấp nhân tạo, ép tim nếu cần) và gọi cấp cứu 115.",
   r"<b>Tiết kiệm điện</b>: dùng thiết bị hiệu suất cao (đèn LED, thiết bị có nhãn năng lượng nhiều sao, biến tần), tắt thiết bị khi không dùng, đặt điều hoà 26–28 °C, tận dụng ánh sáng và thông gió tự nhiên, tránh dùng nhiều thiết bị lớn vào giờ cao điểm.",
  ], S(420, 180, ground_fig(), cap="Nối đất bảo vệ vỏ thiết bị"),
  [(r"Xử lí tình huống an toàn điện", r"Ưu tiên cắt nguồn điện; dùng vật cách điện; không chạm trực tiếp; sau đó sơ cứu, gọi cấp cứu.",
    [(r"Thấy một người đang bị điện giật do cầm vào dây điện hở của quạt. Em xử lí thế nào?", [
      r"Không chạm tay vào người bị nạn.",
      r"Nhanh chóng rút phích cắm quạt hoặc ngắt aptomat; nếu không kịp, đứng trên vật khô cách điện và dùng gậy gỗ khô gạt dây điện ra.",
      r"Đặt nạn nhân nằm thoáng, kiểm tra hơi thở; nếu ngừng thở thì hô hấp nhân tạo, ép tim; gọi 115.",
      r"Vậy phải tách nạn nhân khỏi nguồn điện an toàn trước, rồi mới sơ cứu."])]),
   (r"So sánh điện năng để tiết kiệm", r"Tính $A = P \cdot t$ cho từng phương án và so sánh.",
    [(r"Thay 10 bóng sợi đốt 60 W bằng 10 bóng LED 9 W (độ sáng tương đương), mỗi ngày bật 5 giờ. Một tháng 30 ngày tiết kiệm bao nhiêu kWh?", [
      r"Công suất giảm: $10 \cdot (60 - 9) = 510$ W $= 0{,}51$ kW.",
      r"Điện năng tiết kiệm: $0{,}51 \cdot 5 \cdot 30 = 76{,}5$ kWh.",
      r"Vậy mỗi tháng tiết kiệm 76,5 kWh."])]),
  ]),
 ]),
# ===================== CHƯƠNG IV =====================
CH(r"Chương IV. Giới thiệu chung về kĩ thuật điện tử", [
  r"Kĩ thuật điện tử nghiên cứu, ứng dụng linh kiện, mạch điện tử để thu, phát, xử lí, lưu trữ tín hiệu và điều khiển.",
  r"Ngành nghề trong lĩnh vực điện tử: kĩ sư, kĩ thuật viên, thợ lắp ráp – sửa chữa điện tử.",
 ], [
 U(r"Bài 10. Khái quát về kĩ thuật điện tử", [
   r"<b>Kĩ thuật điện tử</b> là lĩnh vực nghiên cứu, thiết kế, chế tạo và ứng dụng các <b>linh kiện, mạch điện tử</b> để tạo ra, biến đổi, khuếch đại, xử lí, truyền và lưu trữ <b>tín hiệu</b>; đồng thời điều khiển các thiết bị. Công suất xử lí thường nhỏ, tốc độ cao.",
   r"<b>Cấu trúc chung</b> của một thiết bị điện tử: <b>khối đầu vào</b> (cảm biến, micro, ăng ten, nút nhấn – thu nhận tín hiệu) → <b>khối xử lí</b> (khuếch đại, lọc, tính toán, vi điều khiển) → <b>khối đầu ra</b> (loa, màn hình, đèn, động cơ, rơ le); tất cả được <b>khối nguồn</b> cấp điện một chiều.",
   r"<b>Vai trò</b>: trong sản xuất (máy CNC, robot, dây chuyền tự động), đời sống (điện thoại, ti vi, máy tính, thiết bị gia dụng thông minh), y tế (máy siêu âm, điện tim), giao thông, quốc phòng, thông tin liên lạc.",
   r"<b>Phân loại</b>: <i>điện tử tương tự</i> xử lí tín hiệu biến thiên liên tục (khuếch đại âm thanh); <i>điện tử số</i> xử lí tín hiệu rời rạc hai mức 0/1 (máy tính, vi điều khiển). <b>Xu hướng</b>: thu nhỏ (vi mạch tích hợp), tiết kiệm năng lượng, thông minh, kết nối IoT.",
  ], S(420, 132, ktdt_fig(), cap="Sơ đồ khối chung của thiết bị điện tử"),
  [(r"Phân tích sơ đồ khối thiết bị điện tử", r"Xác định bộ phận thu tín hiệu (đầu vào), bộ phận xử lí, bộ phận chấp hành/hiển thị (đầu ra) và nguồn.",
    [(r"Phân tích các khối của chiếc loa kéo karaoke.", [
      r"Đầu vào: micro biến âm thanh thành tín hiệu điện; cổng Bluetooth nhận nhạc.",
      r"Xử lí: mạch trộn, lọc, tạo vang và khuếch đại công suất.",
      r"Đầu ra: loa biến tín hiệu điện thành âm thanh lớn; nguồn: ắc quy và mạch sạc.",
      r"Vậy loa kéo gồm đầu vào (micro, Bluetooth), xử lí (trộn, khuếch đại), đầu ra (loa) và khối nguồn."])]),
  ]),
 U(r"Bài 11. Ngành nghề trong lĩnh vực kĩ thuật điện tử", [
   r"<b>Kĩ sư điện tử</b>: nghiên cứu, thiết kế mạch, vi mạch, hệ thống nhúng, viễn thông; lập trình phần mềm cho thiết bị (firmware). <b>Kĩ thuật viên điện tử</b>: lắp ráp, kiểm tra, đo thử, vận hành, bảo trì thiết bị và dây chuyền sản xuất điện tử.",
   r"<b>Thợ lắp ráp, sửa chữa điện tử</b>: hàn linh kiện, sửa chữa điện thoại, ti vi, máy tính, thiết bị gia dụng; <b>nhân viên kiểm định chất lượng</b> trong nhà máy linh kiện điện tử, bán dẫn.",
   r"<b>Yêu cầu</b>: nền tảng toán, vật lí, tin học, tiếng Anh kĩ thuật; đọc sơ đồ mạch, sử dụng máy đo (đồng hồ vạn năng, máy hiện sóng); khéo léo, tỉ mỉ, kiên nhẫn; an toàn điện, chống tĩnh điện; ham học hỏi vì công nghệ đổi mới nhanh. Việt Nam là nơi đặt nhiều nhà máy điện tử, bán dẫn nên nhu cầu nhân lực cao.",
  ], S(420, 130, jobs_fig("Nghề điện tử", [("Kĩ sư điện tử", "thiết kế, lập trình"), ("Kĩ thuật viên", "lắp ráp, đo thử"), ("Thợ sửa chữa", "hàn, thay linh kiện")]), cap="Một số nghề trong lĩnh vực kĩ thuật điện tử"),
  [(r"Xác định nghề theo mô tả công việc", r"Thiết kế, lập trình ⇒ kĩ sư; lắp ráp, đo thử trên dây chuyền ⇒ kĩ thuật viên; sửa thiết bị hỏng ⇒ thợ sửa chữa.",
    [(r"“Thiết kế bo mạch và viết chương trình cho đồng hồ thông minh” và “kiểm tra, đo thử bo mạch trên dây chuyền” là công việc của nghề nào?", [
      r"Thiết kế mạch và viết firmware là công việc nghiên cứu, thiết kế ⇒ kĩ sư điện tử.",
      r"Đo thử, kiểm tra bo mạch trên dây chuyền ⇒ kĩ thuật viên điện tử.",
      r"Vậy lần lượt là kĩ sư điện tử và kĩ thuật viên điện tử."])]),
  ]),
 ]),
# ===================== CHƯƠNG V =====================
CH(r"Chương V. Linh kiện điện tử", [
  r"Linh kiện thụ động: điện trở, tụ điện, cuộn cảm – công dụng, kí hiệu, thông số, cách đọc giá trị.",
  r"Linh kiện bán dẫn: điốt, LED, tranzito, vi mạch tích hợp (IC); mạch chỉnh lưu tạo nguồn một chiều.",
 ], [
 U(r"Bài 12. Điện trở, tụ điện, cuộn cảm", [
   r"<b>Điện trở</b> (R) dùng để hạn chế dòng điện, phân chia điện áp. Đơn vị ôm (Ω); $1\ \text{k}\Omega = 10^3\ \Omega$, $1\ \text{M}\Omega = 10^6\ \Omega$. Thông số: trị số, sai số, công suất định mức. Loại đặc biệt: biến trở, nhiệt điện trở, quang điện trở (LDR – điện trở giảm khi ánh sáng mạnh).",
   r"<b>Đọc mã màu 4 vạch</b>: vạch 1, 2 là hai chữ số; vạch 3 là hệ số nhân $10^n$; vạch 4 là sai số (nhũ vàng ±5%, nhũ bạc ±10%, nâu ±1%). Bảng màu: đen 0, nâu 1, đỏ 2, cam 3, vàng 4, lục 5, lam 6, tím 7, xám 8, trắng 9.",
   r"<b>Tụ điện</b> (C) tích phóng điện, ngăn dòng một chiều, cho dòng xoay chiều đi qua; dùng lọc nguồn, ghép tín hiệu, tạo dao động. Đơn vị fara (F); thường dùng μF, nF, pF. Dung kháng $X_C = \dfrac{1}{2\pi f C}$. Tụ hoá có cực tính (+/–), phải mắc đúng chiều và không vượt điện áp định mức.",
   r"<b>Cuộn cảm</b> (L) cho dòng một chiều đi qua dễ, cản dòng xoay chiều; dùng trong mạch lọc, mạch cộng hưởng, biến áp. Đơn vị henry (H). Cảm kháng $X_L = 2\pi f L$: tần số càng cao cản càng mạnh (ngược với tụ).",
  ], S(440, 160, color_fig(), cap="Mã vạch màu của điện trở"),
  [(r"Đọc giá trị điện trở theo vạch màu", r"Ghép chữ số vạch 1, vạch 2, nhân $10^{\text{vạch 3}}$, đọc sai số ở vạch 4.",
    [(r"Điện trở có các vạch: vàng – tím – cam – nhũ vàng. Tính trị số và khoảng giá trị.", [
      r"Vàng = 4, tím = 7 ⇒ 47; cam = 3 ⇒ nhân $10^3$.",
      r"$R = 47 \cdot 10^3 = 47\ \text{k}\Omega$; nhũ vàng: sai số ±5%.",
      r"$5\% \cdot 47 = 2{,}35$ kΩ ⇒ $R$ từ 44,65 kΩ đến 49,35 kΩ.",
      r"Vậy $R = 47\ \text{k}\Omega \pm 5\%$."]),
     (r"Cần điện trở 220 Ω, sai số ±5%. Các vạch màu là gì?", [
      r"$220 = 22 \cdot 10^1$.",
      r"Vạch 1: đỏ (2), vạch 2: đỏ (2), vạch 3: nâu ($10^1$), vạch 4: nhũ vàng.",
      r"Vậy mã màu là đỏ – đỏ – nâu – nhũ vàng."])]),
   (r"Tính dung kháng, cảm kháng", r"$X_C = \dfrac{1}{2\pi f C}$, $X_L = 2\pi f L$; đổi đơn vị μF, mH sang F, H.",
    [(r"Tính dung kháng của tụ $C = 10\ \mu\text{F}$ ở tần số 50 Hz.", [
      r"$X_C = \dfrac{1}{2\pi \cdot 50 \cdot 10 \cdot 10^{-6}} = \dfrac{1}{3{,}14 \cdot 10^{-3}}$.",
      r"$X_C \approx 318\ \Omega$.",
      r"Vậy dung kháng khoảng 318 Ω."])]),
  ]),
 U(r"Bài 13. Linh kiện bán dẫn và vi mạch", [
   r"<b>Điốt</b> có một tiếp giáp P–N, hai cực anot (A) và katot (K); chỉ dẫn điện theo một chiều từ A sang K khi <b>phân cực thuận</b> (điện áp rơi khoảng 0,6–0,7 V với điốt silic), không dẫn khi phân cực ngược. Dùng để chỉnh lưu, bảo vệ ngược cực. <b>Điốt ổn áp (Zener)</b> làm việc ở vùng đánh thủng ngược, giữ điện áp ổn định.",
   r"<b>LED</b> (điốt phát quang) phát sáng khi phân cực thuận, điện áp khoảng 1,8–3,3 V tuỳ màu, dòng khoảng 10–20 mA, phải mắc kèm <b>điện trở hạn dòng</b> $R = \dfrac{U_{nguồn} - U_{LED}}{I_{LED}}$. Chân dài thường là anot.",
   r"<b>Tranzito lưỡng cực (BJT)</b> có ba cực: gốc (B), góp (C), phát (E); loại NPN và PNP (mũi tên ở cực E chỉ chiều dòng). Dòng nhỏ vào cực B điều khiển dòng lớn qua C–E: $I_C = \beta I_B$ ($\beta$ là hệ số khuếch đại dòng, thường 50–300). Dùng để <b>khuếch đại</b> và làm <b>khoá điện tử</b> (đóng/ngắt rơ le, đèn).",
   r"<b>Vi mạch tích hợp (IC)</b>: rất nhiều tranzito, điện trở, tụ… chế tạo trên một phiến bán dẫn silic, đóng vỏ có chân. Có IC tương tự (khuếch đại thuật toán, ổn áp 7805) và IC số (cổng logic, vi xử lí, bộ nhớ). Ưu điểm: nhỏ gọn, tin cậy, tiết kiệm năng lượng, giá rẻ khi sản xuất hàng loạt.",
  ], S(440, 136, semi_fig(), cap="Kí hiệu điốt, LED và tranzito"),
  [(r"Tính điện trở hạn dòng cho LED", r"$R = \dfrac{U_{nguồn} - U_{LED}}{I_{LED}}$, chọn giá trị tiêu chuẩn lớn hơn gần nhất.",
    [(r"Mắc LED đỏ ($U_{LED} = 2$ V, $I = 20$ mA) vào nguồn 5 V. Tính điện trở hạn dòng.", [
      r"Điện áp trên điện trở: $5 - 2 = 3$ V.",
      r"$R = \dfrac{3}{0{,}02} = 150\ \Omega$.",
      r"Vậy dùng điện trở khoảng 150 Ω (có thể chọn 220 Ω để LED bền hơn)."])]),
   (r"Tính dòng điện qua tranzito", r"$I_C = \beta I_B$; $I_E = I_B + I_C$.",
    [(r"Tranzito có $\beta = 100$, dòng gốc $I_B = 0{,}2$ mA. Tính $I_C$ và $I_E$.", [
      r"$I_C = 100 \cdot 0{,}2 = 20$ mA.",
      r"$I_E = I_B + I_C = 0{,}2 + 20 = 20{,}2$ mA.",
      r"Vậy $I_C = 20$ mA, $I_E = 20{,}2$ mA."])]),
  ]),
 U(r"Bài 14. Mạch chỉnh lưu và nguồn một chiều", [
   r"<b>Nguồn một chiều</b> cho thiết bị điện tử được tạo từ điện lưới 220 V xoay chiều qua các khối: <b>biến áp</b> (hạ áp) → <b>chỉnh lưu</b> (đổi xoay chiều thành một chiều nhấp nháy) → <b>lọc</b> (tụ điện san phẳng) → <b>ổn áp</b> (IC 7805 cho 5 V, 7812 cho 12 V) → tải.",
   r"<b>Chỉnh lưu nửa chu kì</b>: một điốt, chỉ cho nửa chu kì dương qua; đơn giản nhưng điện áp ra gợn lớn, hiệu suất thấp. <b>Chỉnh lưu cầu</b>: bốn điốt, ở mỗi nửa chu kì có hai điốt dẫn, dòng qua tải luôn cùng chiều; tận dụng cả hai nửa chu kì, tần số gợn gấp đôi (100 Hz), dễ lọc.",
   r"<b>Tụ lọc</b> mắc song song với tải: nạp khi điện áp tăng, phóng khi điện áp giảm, làm điện áp gần phẳng, xấp xỉ giá trị đỉnh $U_0 = U\sqrt{2}$ (trừ sụt áp điốt). Ví dụ: biến áp ra 9 V hiệu dụng, sau chỉnh lưu cầu và lọc được khoảng $9\sqrt{2} - 1{,}4 \approx 11{,}3$ V.",
  ], S(430, 130, rect_fig(), cap="Dạng sóng trước và sau chỉnh lưu cầu"),
  [(r"Tính điện áp một chiều sau chỉnh lưu và lọc", r"$U_{ra} \approx U\sqrt{2} - n \cdot 0{,}7$ (n là số điốt dẫn nối tiếp: 1 với nửa chu kì, 2 với cầu).",
    [(r"Biến áp hạ 220 V xuống 12 V (hiệu dụng), qua chỉnh lưu cầu silic và tụ lọc lớn. Ước tính điện áp một chiều khi không tải.", [
      r"Điện áp đỉnh: $U_0 = 12\sqrt{2} \approx 17$ V.",
      r"Chỉnh lưu cầu có 2 điốt dẫn nối tiếp: sụt $2 \cdot 0{,}7 = 1{,}4$ V.",
      r"$U_{ra} \approx 17 - 1{,}4 = 15{,}6$ V.",
      r"Vậy điện áp một chiều khoảng 15,6 V (có thể đưa vào IC 7812 để có 12 V ổn định)."])]),
   (r"Xác định chức năng các khối nguồn", r"Biến áp: đổi mức điện áp; điốt: chỉnh lưu; tụ: lọc; IC ổn áp: giữ điện áp ra không đổi.",
    [(r"Một bộ nguồn bị hỏng tụ lọc (mất điện dung). Điện áp ra thay đổi thế nào?", [
      r"Không còn tụ nạp – phóng nên điện áp sau chỉnh lưu nhấp nháy theo dạng nửa sin.",
      r"Giá trị trung bình giảm (khoảng $0{,}9U$ với cầu) và gợn rất lớn, thiết bị có thể kêu ù, chạy chập chờn.",
      r"Vậy điện áp ra giảm và gợn mạnh; cần thay tụ lọc."])]),
  ]),
 ]),
# ===================== CHƯƠNG VI =====================
CH(r"Chương VI. Điện tử tương tự", [
  r"Tín hiệu tương tự, tín hiệu số; mạch khuếch đại và hệ số khuếch đại.",
  r"Khuếch đại thuật toán (op-amp): mạch khuếch đại đảo, không đảo, mạch so sánh, mạch cộng.",
 ], [
 U(r"Bài 15. Tín hiệu điện tử và mạch khuếch đại", [
   r"<b>Tín hiệu</b> là đại lượng vật lí mang thông tin. <b>Tín hiệu tương tự</b> (analog) biến thiên liên tục theo thời gian (điện áp từ micro, cảm biến nhiệt). <b>Tín hiệu số</b> (digital) chỉ nhận các mức rời rạc, thường hai mức: 0 (mức thấp) và 1 (mức cao). Chuyển đổi bằng bộ ADC (tương tự → số) và DAC (số → tương tự).",
   r"Đặc trưng của tín hiệu tuần hoàn: biên độ, chu kì $T$, tần số $f = \dfrac{1}{T}$. Âm thanh nghe được có tần số khoảng 20 Hz – 20 kHz.",
   r"<b>Mạch khuếch đại</b> làm tăng biên độ (điện áp, dòng điện hoặc công suất) của tín hiệu mà giữ nguyên dạng. <b>Hệ số khuếch đại điện áp</b> $K = \dfrac{U_{ra}}{U_{vào}}$; tính theo đềxiben: $K_{dB} = 20\lg K$. Năng lượng để khuếch đại lấy từ nguồn một chiều cấp cho mạch.",
   r"Nếu tín hiệu vào quá lớn, đầu ra bị <b>bão hoà</b> (bị xén đỉnh, méo) vì không thể vượt quá điện áp nguồn.",
  ], S(430, 136, sig_fig(), cap="Tín hiệu tương tự và tín hiệu số"),
  [(r"Tính hệ số khuếch đại", r"$K = \dfrac{U_{ra}}{U_{vào}}$; $K_{dB} = 20 \lg K$; $U_{ra} = K \cdot U_{vào}$.",
    [(r"Tín hiệu micro 20 mV được khuếch đại lên 2 V. Tính hệ số khuếch đại và đổi ra dB.", [
      r"$K = \dfrac{2}{0{,}02} = 100$.",
      r"$K_{dB} = 20 \lg 100 = 20 \cdot 2 = 40$ dB.",
      r"Vậy $K = 100$ lần, tương đương 40 dB."])]),
   (r"Phân biệt tín hiệu tương tự và số", r"Liên tục, vô số giá trị ⇒ tương tự; chỉ một số mức rời rạc ⇒ số.",
    [(r"Tín hiệu nào là tương tự, tín hiệu nào là số: (a) điện áp ra của cảm biến nhiệt LM35; (b) tín hiệu từ nút nhấn nối vào vi điều khiển; (c) tín hiệu âm thanh từ micro?", [
      r"(a) Điện áp thay đổi liên tục theo nhiệt độ ⇒ tương tự.",
      r"(b) Nút nhấn chỉ cho hai mức: nhấn (1) hoặc không (0) ⇒ số.",
      r"(c) Âm thanh biến thiên liên tục ⇒ tương tự.",
      r"Vậy (a), (c) là tín hiệu tương tự; (b) là tín hiệu số."])]),
  ]),
 U(r"Bài 16. Khuếch đại thuật toán", [
   r"<b>Khuếch đại thuật toán</b> (KĐTT, op-amp) là vi mạch khuếch đại có hai đầu vào: <b>đầu vào đảo</b> (–) và <b>đầu vào không đảo</b> (+), một đầu ra; được cấp nguồn đối xứng ($\pm U_{CC}$) hoặc nguồn đơn. Ví dụ IC 741, LM358.",
   r"<b>KĐTT lí tưởng</b>: hệ số khuếch đại vòng hở rất lớn (coi như vô cùng), điện trở vào rất lớn (dòng vào hai đầu bằng 0), điện trở ra bằng 0. Khi có hồi tiếp âm, điện áp hai đầu vào coi như bằng nhau.",
   r"<b>Mạch khuếch đại đảo</b>: tín hiệu vào đầu (–) qua $R_1$, điện trở hồi tiếp $R_f$ nối từ đầu ra về đầu (–), đầu (+) nối đất. $K = -\dfrac{R_f}{R_1}$: tín hiệu ra ngược pha với tín hiệu vào. <b>Mạch khuếch đại không đảo</b>: tín hiệu vào đầu (+); $K = 1 + \dfrac{R_f}{R_1}$, cùng pha. Trường hợp $R_f = 0$: mạch lặp điện áp ($K = 1$).",
   r"<b>Mạch cộng đảo</b>: $U_{ra} = -R_f\left(\dfrac{U_1}{R_1} + \dfrac{U_2}{R_2}\right)$. Điện áp ra luôn bị giới hạn trong khoảng $\pm U_{CC}$ (bão hoà).",
  ], S(420, 170, opamp_inv(), cap="Mạch khuếch đại đảo dùng KĐTT"),
  [(r"Tính hệ số khuếch đại và điện áp ra của mạch KĐTT", r"Đảo: $K = -\dfrac{R_f}{R_1}$; không đảo: $K = 1 + \dfrac{R_f}{R_1}$; $U_{ra} = K U_{vào}$, kiểm tra không vượt $\pm U_{CC}$.",
    [(r"Mạch khuếch đại đảo có $R_1 = 10\ \text{k}\Omega$, $R_f = 100\ \text{k}\Omega$, nguồn $\pm 12$ V. Tính $U_{ra}$ khi $U_{vào} = 0{,}5$ V và khi $U_{vào} = 2$ V.", [
      r"$K = -\dfrac{100}{10} = -10$.",
      r"$U_{vào} = 0{,}5$ V: $U_{ra} = -10 \cdot 0{,}5 = -5$ V (trong giới hạn).",
      r"$U_{vào} = 2$ V: tính được $-20$ V, vượt $-12$ V nên mạch bão hoà, $U_{ra} \approx -12$ V.",
      r"Vậy $U_{ra} = -5$ V và khoảng $-12$ V (bão hoà)."]),
     (r"Thiết kế mạch không đảo có hệ số khuếch đại 11 với $R_1 = 1\ \text{k}\Omega$.", [
      r"$K = 1 + \dfrac{R_f}{R_1} = 11 \Rightarrow \dfrac{R_f}{R_1} = 10$.",
      r"$R_f = 10 \cdot 1 = 10\ \text{k}\Omega$.",
      r"Vậy chọn $R_f = 10\ \text{k}\Omega$."])]),
   (r"Tính điện áp ra mạch cộng đảo", r"$U_{ra} = -R_f\left(\dfrac{U_1}{R_1} + \dfrac{U_2}{R_2}\right)$.",
    [(r"Mạch cộng đảo có $R_1 = R_2 = R_f = 10\ \text{k}\Omega$, $U_1 = 1$ V, $U_2 = 2$ V. Tính $U_{ra}$.", [
      r"$U_{ra} = -10\left(\dfrac{1}{10} + \dfrac{2}{10}\right)$.",
      r"$U_{ra} = -(1 + 2) = -3$ V.",
      r"Vậy $U_{ra} = -3$ V (bằng tổng hai điện áp vào, đổi dấu)."])]),
  ]),
 U(r"Bài 17. Mạch so sánh và ứng dụng của khuếch đại thuật toán", [
   r"<b>Mạch so sánh</b>: KĐTT làm việc vòng hở (không hồi tiếp âm), so sánh điện áp vào với <b>điện áp ngưỡng</b> $U_{ch}$. Đưa tín hiệu vào đầu (+), ngưỡng vào đầu (–): nếu $U_{vào} > U_{ch}$ thì đầu ra ở mức cao ($\approx +U_{CC}$); nếu $U_{vào} < U_{ch}$ thì đầu ra ở mức thấp ($\approx -U_{CC}$ hoặc 0 V với nguồn đơn).",
   r"Ngưỡng thường tạo bằng <b>cầu phân áp</b>: $U_{ch} = U \cdot \dfrac{R_2}{R_1 + R_2}$, hoặc dùng biến trở để chỉnh được.",
   r"<b>Ứng dụng</b>: mạch báo sáng/tối dùng quang trở, mạch báo nhiệt độ cao, báo mực nước, biến tín hiệu sin thành xung vuông; mạch khuếch đại tín hiệu cảm biến, khuếch đại âm thanh, mạch lọc tích cực.",
  ], S(380, 160, opamp_cmp(), cap="Mạch so sánh: sin vào, xung vuông ra"),
  [(r"Xác định trạng thái đầu ra mạch so sánh", r"Tính ngưỡng bằng cầu phân áp; so sánh điện áp ở đầu (+) với đầu (–): (+) lớn hơn thì ra mức cao.",
    [(r"Đầu (–) của KĐTT (nguồn đơn 0 – 12 V) nối cầu phân áp $R_1 = R_2 = 10\ \text{k}\Omega$ từ nguồn 12 V; đầu (+) nối cảm biến nhiệt cho 5 V ở 30 °C và 7 V ở 50 °C. Xác định đầu ra ở hai nhiệt độ.", [
      r"Ngưỡng: $U_{ch} = 12 \cdot \dfrac{10}{20} = 6$ V.",
      r"30 °C: $5 < 6$ ⇒ đầu ra mức thấp (≈ 0 V).",
      r"50 °C: $7 > 6$ ⇒ đầu ra mức cao (≈ 12 V), có thể bật còi báo.",
      r"Vậy đầu ra thấp ở 30 °C và cao ở 50 °C – đây là mạch báo nhiệt độ cao (ngưỡng tương ứng khoảng 40 °C)."])]),
  ]),
 ]),
# ===================== CHƯƠNG VII =====================
CH(r"Chương VII. Điện tử số", [
  r"Tín hiệu số, hệ nhị phân; các cổng logic cơ bản AND, OR, NOT, NAND, NOR, XOR và bảng chân lí.",
  r"Mạch logic tổ hợp; mạch dãy: trigơ (flip-flop), bộ đếm.",
 ], [
 U(r"Bài 18. Tín hiệu số và các cổng logic cơ bản", [
   r"<b>Điện tử số</b> dùng hai mức logic: <b>1</b> (mức cao, ví dụ gần 5 V hoặc 3,3 V) và <b>0</b> (mức thấp, gần 0 V). Số trong hệ nhị phân: mỗi chữ số là một <b>bit</b>; 8 bit = 1 byte. Đổi nhị phân sang thập phân: $1011_2 = 1\cdot 2^3 + 0\cdot 2^2 + 1\cdot 2 + 1 = 11$.",
   r"<b>Cổng AND</b> (VÀ): $Y = A \cdot B$, ra 1 chỉ khi mọi đầu vào bằng 1. <b>Cổng OR</b> (HOẶC): $Y = A + B$, ra 1 khi có ít nhất một đầu vào bằng 1. <b>Cổng NOT</b> (ĐẢO): $Y = \overline{A}$, đảo mức logic.",
   r"<b>Cổng NAND</b>: $Y = \overline{A \cdot B}$ (AND rồi đảo), ra 0 chỉ khi mọi đầu vào bằng 1. <b>Cổng NOR</b>: $Y = \overline{A + B}$, ra 1 chỉ khi mọi đầu vào bằng 0. <b>Cổng XOR</b>: $Y = A \oplus B$, ra 1 khi hai đầu vào khác nhau. Kí hiệu: vòng tròn nhỏ ở đầu ra biểu thị phép đảo.",
   r"Cổng logic được chế tạo trong các IC số, ví dụ họ TTL 74xx: 7408 (4 cổng AND), 7432 (OR), 7404 (6 cổng NOT), 7400 (NAND), 7402 (NOR), 7486 (XOR). NAND và NOR là <b>cổng vạn năng</b>: chỉ dùng một loại có thể tạo ra mọi cổng khác.",
  ], S(420, 170, gates_fig(), cap="Kí hiệu các cổng logic cơ bản"),
  [(r"Xác định đầu ra của cổng logic", r"Áp dụng quy tắc từng cổng hoặc tra bảng chân lí.",
    [(r"Cho $A = 1$, $B = 0$. Tìm đầu ra của các cổng AND, OR, NAND, NOR, XOR.", [
      r"AND: $1 \cdot 0 = 0$; OR: $1 + 0 = 1$.",
      r"NAND $= \overline{0} = 1$; NOR $= \overline{1} = 0$.",
      r"XOR: hai đầu vào khác nhau ⇒ 1.",
      r"Vậy AND = 0, OR = 1, NAND = 1, NOR = 0, XOR = 1."])]),
   (r"Đổi số nhị phân – thập phân", r"Nhị phân → thập phân: cộng các luỹ thừa của 2 ứng với bit 1. Thập phân → nhị phân: chia liên tiếp cho 2, lấy số dư viết ngược.",
    [(r"Đổi 13 sang nhị phân 4 bit và đổi $10110_2$ sang thập phân.", [
      r"13 : 2 = 6 dư 1; 6 : 2 = 3 dư 0; 3 : 2 = 1 dư 1; 1 : 2 = 0 dư 1 ⇒ viết ngược: $1101_2$.",
      r"$10110_2 = 16 + 0 + 4 + 2 + 0 = 22$.",
      r"Vậy $13 = 1101_2$ và $10110_2 = 22$."])]),
  ]),
 U(r"Bài 19. Mạch logic tổ hợp", [
   r"<b>Mạch logic tổ hợp</b> là mạch ghép các cổng logic, trong đó đầu ra tại mỗi thời điểm <b>chỉ phụ thuộc các đầu vào tại thời điểm đó</b> (không có nhớ). Mô tả bằng biểu thức logic, bảng chân lí hoặc sơ đồ cổng.",
   r"<b>Các bước thiết kế</b>: (1) xác định đầu vào, đầu ra và quy ước mức 0/1; (2) lập bảng chân lí theo yêu cầu; (3) viết biểu thức logic (lấy tổng các tích ứng với hàng có đầu ra bằng 1) và rút gọn; (4) vẽ sơ đồ, chọn IC, lắp mạch và kiểm tra.",
   r"Một số quy tắc đại số logic: $A \cdot 1 = A$, $A + 0 = A$, $A + 1 = 1$, $A \cdot 0 = 0$, $A + \overline{A} = 1$, $A \cdot \overline{A} = 0$; định lí De Morgan: $\overline{A \cdot B} = \overline{A} + \overline{B}$, $\overline{A + B} = \overline{A} \cdot \overline{B}$.",
   r"Ví dụ mạch tổ hợp: mạch so sánh bằng nhau (XNOR), bộ cộng nửa (tổng $S = A \oplus B$, nhớ $C = A \cdot B$), mạch giải mã hiển thị LED 7 đoạn, mạch biểu quyết.",
  ], S(440, 140, truth_fig(), cap="Bảng chân lí các cổng hai đầu vào"),
  [(r"Tính đầu ra mạch theo biểu thức", r"Thay giá trị đầu vào vào biểu thức, tính theo thứ tự: đảo → AND → OR.",
    [(r"Mạch có $Y = A \cdot B + \overline{C}$. Lập giá trị $Y$ khi $(A, B, C) = (1, 1, 1)$, $(0, 1, 1)$, $(0, 0, 0)$.", [
      r"$(1, 1, 1)$: $1 \cdot 1 + 0 = 1$.",
      r"$(0, 1, 1)$: $0 \cdot 1 + 0 = 0$.",
      r"$(0, 0, 0)$: $0 + 1 = 1$.",
      r"Vậy $Y$ lần lượt bằng 1, 0, 1."])]),
   (r"Thiết kế mạch logic theo yêu cầu", r"Lập bảng chân lí, viết biểu thức từ các hàng ra 1, rút gọn, chọn cổng.",
    [(r"Thiết kế mạch báo động: còi kêu (Y = 1) khi công tắc kích hoạt K = 1 <b>và</b> có ít nhất một trong hai cảm biến cửa A, B báo mở (= 1).", [
      r"Điều kiện “ít nhất một cửa mở” là $A + B$.",
      r"Kết hợp với kích hoạt: $Y = K \cdot (A + B)$.",
      r"Sơ đồ: một cổng OR (A, B) nối vào một đầu của cổng AND, đầu kia là K; dùng IC 7432 và 7408.",
      r"Vậy $Y = K\cdot(A + B)$, gồm một cổng OR và một cổng AND."])]),
  ]),
 U(r"Bài 20. Mạch dãy: trigơ và bộ đếm", [
   r"<b>Mạch dãy</b> có đầu ra phụ thuộc cả đầu vào hiện tại và <b>trạng thái trước đó</b> – tức là có khả năng <b>nhớ</b>. Phần tử nhớ cơ bản là <b>trigơ</b> (flip-flop), lưu được 1 bit.",
   r"<b>Trigơ RS</b>: S = 1, R = 0 ⇒ Q = 1 (đặt); S = 0, R = 1 ⇒ Q = 0 (xoá); S = R = 0 ⇒ giữ nguyên trạng thái; S = R = 1 là trạng thái cấm. Có thể ghép từ hai cổng NOR hoặc NAND. <b>Trigơ D</b>: khi có xung nhịp, Q nhận giá trị của D. <b>Trigơ T, JK</b>: có chế độ lật trạng thái mỗi xung nhịp.",
   r"<b>Bộ đếm</b> ghép nhiều trigơ, đếm số xung nhịp CLK: bộ đếm $n$ bit đếm được $2^n$ trạng thái (từ 0 đến $2^n - 1$). Ở bộ đếm nhị phân không đồng bộ, $Q_0$ đổi trạng thái sau mỗi xung, $Q_1$ đổi sau mỗi 2 xung… nên tần số giảm một nửa qua mỗi tầng (chia tần).",
   r"<b>Ứng dụng</b>: bộ nhớ, thanh ghi, đồng hồ số, đếm sản phẩm trên băng chuyền, chia tần số.",
  ], S(420, 172, counter_fig(), cap="Giản đồ xung bộ đếm nhị phân 2 bit"),
  [(r"Xác định trạng thái trigơ RS", r"Tra quy tắc: S đặt Q = 1, R xoá Q = 0, cả hai 0 giữ nguyên, cả hai 1 cấm.",
    [(r"Trigơ RS ban đầu Q = 0. Lần lượt đưa vào (S, R) = (1, 0), (0, 0), (0, 1), (0, 0). Tìm Q sau mỗi bước.", [
      r"(1, 0): đặt ⇒ Q = 1.",
      r"(0, 0): giữ ⇒ Q = 1.",
      r"(0, 1): xoá ⇒ Q = 0; (0, 0): giữ ⇒ Q = 0.",
      r"Vậy Q lần lượt là 1, 1, 0, 0."])]),
   (r"Tính số bit của bộ đếm", r"Bộ đếm $n$ bit đếm được $2^n$ trạng thái; cần đếm $N$ thì chọn $n$ nhỏ nhất để $2^n \ge N$.",
    [(r"Cần đếm từ 0 đến 99 sản phẩm bằng bộ đếm nhị phân. Cần ít nhất bao nhiêu trigơ?", [
      r"Cần 100 trạng thái.",
      r"$2^6 = 64 < 100 \le 128 = 2^7$.",
      r"Vậy cần ít nhất 7 trigơ (bộ đếm 7 bit)."])]),
  ]),
 ]),
# ===================== CHƯƠNG VIII =====================
CH(r"Chương VIII. Vi điều khiển", [
  r"Vi điều khiển: cấu trúc (CPU, bộ nhớ, cổng vào/ra, ngoại vi), phân loại, ứng dụng; bo mạch Arduino.",
  r"Lập trình vi điều khiển: cấu trúc chương trình setup()/loop(), lệnh vào/ra số và tương tự; thiết kế sản phẩm điều khiển đơn giản.",
 ], [
 U(r"Bài 21. Khái quát về vi điều khiển", [
   r"<b>Vi điều khiển</b> (microcontroller, MCU) là một máy tính thu nhỏ tích hợp trên <b>một chip</b>, gồm: <b>bộ xử lí trung tâm (CPU)</b>; <b>bộ nhớ chương trình</b> (Flash), <b>bộ nhớ dữ liệu</b> (SRAM), EEPROM; <b>cổng vào/ra (I/O)</b>; các ngoại vi như bộ định thời (timer), bộ chuyển đổi tương tự – số (ADC), PWM, giao tiếp nối tiếp (UART, I2C, SPI); các khối nối với nhau bằng <b>bus</b>.",
   r"<b>Nguyên lí</b>: chương trình nạp vào bộ nhớ Flash; CPU đọc và thực hiện lần lượt các lệnh: đọc tín hiệu từ cảm biến, nút nhấn qua cổng vào, xử lí, rồi xuất tín hiệu điều khiển ra cổng ra (LED, rơ le, động cơ, màn hình).",
   r"<b>Phân loại</b>: theo độ rộng dữ liệu (8 bit, 16 bit, 32 bit); theo họ (8051, AVR, PIC, ARM). Bo mạch phổ biến trong học tập: <b>Arduino Uno</b> dùng chip ATmega328P (8 bit, 16 MHz, Flash 32 KB), có 14 chân vào/ra số (D0–D13, trong đó 6 chân PWM) và 6 chân vào tương tự (A0–A5, ADC 10 bit cho giá trị 0–1023), làm việc ở 5 V.",
   r"<b>Ứng dụng</b>: đồ gia dụng (máy giặt, lò vi sóng, điều hoà), đồ chơi, robot, thiết bị y tế, ô tô, hệ thống nhà thông minh, IoT. Ưu điểm: nhỏ gọn, rẻ, tiêu thụ ít điện, thay đổi chức năng chỉ cần nạp lại chương trình.",
  ], S(440, 150, mcu_fig(), cap="Cấu trúc khối của vi điều khiển"),
  [(r"Nhận biết các khối của vi điều khiển", r"Xác định vai trò: CPU xử lí; Flash lưu chương trình; RAM lưu dữ liệu tạm; I/O giao tiếp bên ngoài; ADC đổi tín hiệu tương tự sang số.",
    [(r"Trong máy giặt dùng vi điều khiển, hãy chỉ ra thiết bị nối với cổng vào, cổng ra và nơi lưu chương trình giặt.", [
      r"Cổng vào: các nút chọn chế độ, cảm biến mực nước, cảm biến cửa.",
      r"Cổng ra: van cấp nước, bơm xả, động cơ (qua mạch công suất), màn hình hiển thị.",
      r"Chương trình giặt lưu trong bộ nhớ Flash; dữ liệu tạm (thời gian còn lại) trong RAM.",
      r"Vậy vi điều khiển đọc nút và cảm biến, chạy chương trình trong Flash, điều khiển van, bơm, động cơ, màn hình."])]),
   (r"Tính giá trị ADC", r"ADC $n$ bit với điện áp tham chiếu $U_{ref}$: giá trị số $N = \dfrac{U}{U_{ref}} (2^n - 1)$.",
    [(r"Chân A0 của Arduino Uno (ADC 10 bit, tham chiếu 5 V) nhận điện áp 2 V. Giá trị đọc được khoảng bao nhiêu?", [
      r"$2^{10} - 1 = 1023$.",
      r"$N = \dfrac{2}{5} \cdot 1023 \approx 409$.",
      r"Vậy analogRead(A0) trả về khoảng 409."])]),
  ]),
 U(r"Bài 22. Lập trình vi điều khiển", [
   r"Quy trình: viết chương trình trên máy tính (ví dụ Arduino IDE, ngôn ngữ C/C++ hoặc lập trình kéo thả khối) → biên dịch kiểm tra lỗi → nạp xuống vi điều khiển qua cáp USB → chạy thử, sửa lỗi.",
   r"<b>Cấu trúc chương trình Arduino</b>: hàm <b>setup()</b> chạy một lần khi khởi động (khai báo chế độ chân: pinMode(chân, OUTPUT/INPUT)); hàm <b>loop()</b> lặp lại mãi các lệnh điều khiển.",
   r"<b>Lệnh cơ bản</b>: digitalWrite(chân, HIGH/LOW) xuất mức 1/0; digitalRead(chân) đọc mức logic; analogRead(chân) đọc ADC 0–1023; analogWrite(chân, 0–255) xuất PWM (điều chỉnh độ sáng, tốc độ); delay(ms) tạm dừng; cấu trúc if…else, for, biến.",
   r"Ví dụ nháy LED: trong setup() đặt chân 13 là OUTPUT; trong loop(): digitalWrite(13, HIGH); delay(1000); digitalWrite(13, LOW); delay(1000); ⇒ LED sáng 1 s, tắt 1 s, chu kì 2 s. Lưu ý: chân I/O chỉ cấp dòng nhỏ (khoảng 20 mA), tải lớn phải qua tranzito hoặc rơ le.",
  ], S(360, 206, blink_fig(), cap="Lưu đồ chương trình nháy LED"),
  [(r"Phân tích chương trình điều khiển", r"Đọc lần lượt setup() rồi loop(); tính thời gian theo các lệnh delay; xác định trạng thái đầu ra.",
    [(r"Trong loop() có: digitalWrite(8, HIGH); delay(300); digitalWrite(8, LOW); delay(700);. LED ở chân 8 hoạt động thế nào? Một phút nháy bao nhiêu lần?", [
      r"LED sáng 300 ms rồi tắt 700 ms, chu kì $300 + 700 = 1000$ ms = 1 s.",
      r"Một phút có 60 s ⇒ 60 chu kì.",
      r"Vậy LED sáng 0,3 s – tắt 0,7 s, nháy 60 lần mỗi phút."])]),
   (r"Tính giá trị PWM", r"analogWrite nhận 0–255; độ rộng xung (%) $= \dfrac{giá\ trị}{255} \cdot 100\%$; điện áp trung bình $= 5 \cdot \dfrac{giá\ trị}{255}$ V.",
    [(r"Muốn LED sáng với điện áp trung bình khoảng 40% của 5 V, cần gọi analogWrite với giá trị nào? Điện áp trung bình bao nhiêu?", [
      r"Giá trị $= 0{,}4 \cdot 255 = 102$.",
      r"Điện áp trung bình $= 0{,}4 \cdot 5 = 2$ V.",
      r"Vậy dùng analogWrite(chân, 102), điện áp trung bình khoảng 2 V."])]),
  ]),
 U(r"Bài 23. Thiết kế sản phẩm ứng dụng vi điều khiển", [
   r"Hệ thống điều khiển dùng vi điều khiển gồm: <b>khối cảm biến</b> (ánh sáng, nhiệt độ, độ ẩm, chuyển động, khoảng cách) → <b>vi điều khiển</b> (đọc, so sánh với ngưỡng, ra quyết định) → <b>cơ cấu chấp hành</b> (đèn, còi, rơ le, động cơ, bơm) qua mạch đệm công suất.",
   r"<b>Quy trình thiết kế</b>: xác định yêu cầu → chọn linh kiện (cảm biến, MCU, cơ cấu chấp hành, nguồn) → vẽ sơ đồ nối dây → viết lưu đồ thuật toán và chương trình → lắp ráp, nạp chương trình → thử nghiệm, hiệu chỉnh ngưỡng → đánh giá, hoàn thiện.",
   r"Ví dụ <b>đèn tự động</b>: quang trở trong cầu phân áp nối chân A0; nếu analogRead(A0) nhỏ hơn ngưỡng (trời tối) thì digitalWrite(chân rơ le, HIGH) bật đèn, ngược lại tắt. Ví dụ khác: tưới cây tự động theo độ ẩm đất, quạt tự bật khi nóng, báo trộm bằng cảm biến hồng ngoại (PIR).",
   r"An toàn: phần điện 220 V (đèn, bơm) phải cách li qua rơ le, có vỏ che, không chạm khi đang cấp điện; mạch vi điều khiển dùng nguồn một chiều thấp áp.",
  ], S(440, 110, auto_light(), cap="Sơ đồ khối hệ thống đèn tự động"),
  [(r"Thiết kế thuật toán điều khiển theo ngưỡng", r"Xác định đại lượng đo, ngưỡng, điều kiện bật/tắt; viết bằng cấu trúc if…else trong loop().",
    [(r"Thiết kế thuật toán cho hệ thống tưới: cảm biến độ ẩm đất ở A1 (giá trị lớn khi đất khô); bơm nối rơ le chân 7; tưới khi giá trị &gt; 700, ngừng khi ≤ 700.", [
      r"setup(): pinMode(7, OUTPUT).",
      r"loop(): đọc x = analogRead(A1).",
      r"Nếu x &gt; 700 thì digitalWrite(7, HIGH) (bật bơm), ngược lại digitalWrite(7, LOW); delay(1000) rồi lặp.",
      r"Vậy hệ thống tự bật bơm khi đất khô và tắt khi đủ ẩm, kiểm tra mỗi giây."])]),
  ]),
 ]),
]
G = {"12": G12}
