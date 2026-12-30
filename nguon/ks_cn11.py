# Sổ tay Công nghệ 11 – Công nghệ cơ khí (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Công nghệ"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

# ---------- hàm vẽ phụ (chép từ ks_cn10, có bổ sung) ----------
def flow(items, W=360, y=30, ws=104, h=46, gap=18, cls=("s f1", "s f2"), ac="t b"):
    """Hàng hộp nối bằng mũi tên, căn giữa khung rộng W. ws: số hoặc list độ rộng."""
    n = len(items); ws = ws if isinstance(ws, list) else [ws] * n
    x = (W - sum(ws) - gap * (n - 1)) / 2; out = ""
    for i, (a, b) in enumerate(items):
        w = ws[i]
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + (20 if b else 28), a, ac) + (T(x + w / 2, y + 37, b, "t sm") if b else "")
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

def spring(x, y1, y2, n=6, w=8, c="s"):
    """Lò xo dạng răng cưa thẳng đứng từ y1 đến y2."""
    pts = [(x, y1)]; d = (y2 - y1) / (2 * n)
    for i in range(1, 2 * n): pts.append((x + (w if i % 2 else -w), y1 + i * d))
    pts.append((x, y2))
    return P(pts, c, False)

def callout(x1, y1, x2, y2, txt, a="start"):
    """Đường dẫn chú thích từ (x1,y1) tới chữ đặt ở (x2,y2)."""
    return L(x1, y1, x2, y2 - 4, "s thin") + T(x2 + (3 if a == "start" else -3), y2, txt, "t sm", a)

# ---------- các hình ----------
def mfg_fig():
    out = flow([("Vật liệu", "phôi"), ("Gia công", "tạo chi tiết"), ("Lắp ráp", "thành máy"), ("Sản phẩm", "máy, thiết bị")], W=420, ws=88, gap=18, y=16)
    out += T(210, 92, "Quá trình cơ khí chế tạo: từ vật liệu đến sản phẩm cơ khí", "t sm it")
    return out

def jobs_fig(root, kids):
    return tree2(root, kids, W=420, w=128, rw=200, kc="t")

def prop_table():
    rows = [["Nhóm tính chất", "Ví dụ đại lượng"], ["Cơ học", "độ bền, độ cứng, độ dẻo"], ["Vật lí", "khối lượng riêng, nhiệt độ nóng chảy"],
            ["Hoá học", "chịu axit, chống ăn mòn"], ["Công nghệ", "tính đúc, tính hàn, rèn, cắt gọt"]]
    return table(30, 10, rows, [120, 240])

def mat_tree():
    return tree2("Vật liệu cơ khí", [("Kim loại đen", "gang, thép"), ("Kim loại màu", "nhôm, đồng"), ("Phi kim loại", "nhựa, cao su, gốm"), ("Composite", "nền + cốt")], W=420, w=100, rw=160, kc="t")

def composite_fig():
    out = R(40, 30, 200, 90, "s f2", 4)
    for i in range(6):
        y = 42 + i * 14; out += L(48, y, 232, y, "s a")
    out += callout(240, 60, 268, 46, "Cốt (sợi thuỷ tinh,") + T(271, 62, "sợi cacbon): chịu lực", "t sm", "start")
    out += callout(200, 112, 268, 104, "Nền (nhựa, kim loại,") + T(271, 120, "gốm): liên kết cốt", "t sm", "start")
    out += T(140, 142, "Composite cốt sợi = nền + cốt", "t sm b")
    return out

def mold_fig():
    out = R(40, 30, 220, 50, "s f2") + R(40, 80, 220, 50, "s f2")
    out += L(30, 80, 270, 80, "s a")
    out += P([(100, 60), (200, 60), (200, 110), (100, 110)], "s f1")  # lòng khuôn
    out += R(80, 30, 14, 30, "s f1") + R(80, 60, 20, 10, "s f1")  # rãnh rót
    out += R(206, 30, 14, 30, "s f1")  # đậu ngót
    out += Ar(70, 8, 84, 26, "s a") + T(60, 14, "rót", "t sm a", "end")
    out += callout(260, 52, 290, 36, "Khuôn trên") + callout(260, 108, 290, 122, "Khuôn dưới")
    out += callout(270, 80, 290, 80, "Mặt phân khuôn") + callout(213, 32, 290, 16, "Đậu ngót")
    out += T(150, 90, "Lòng khuôn", "t sm") + T(150, 148, "Khuôn cát: kim loại lỏng rót qua rãnh rót", "t sm it")
    return out

def lathe_fig():
    out = R(20, 40, 40, 80, "s f2", 4) + T(40, 136, "Mâm cặp", "t sm")
    out += R(60, 62, 190, 36, "s f1") + dashdot(14, 80, 268, 80)
    out += arc(150, 80, 26, 60, 120, "s a") + T(150, 34, "Chuyển động cắt: phôi quay", "t sm a")
    out += P([(200, 100), (226, 100), (214, 130)], "s f2") + R(206, 130, 16, 30, "s")
    out += Ar(260, 145, 300, 145, "s a") + T(306, 149, "Chuyển động tiến:", "t sm a", "start") + T(306, 165, "dao chạy dọc", "t sm a", "start")
    out += T(130, 170, "Dao tiện", "t sm") + L(160, 166, 204, 150, "s thin")
    out += P([(226, 104), (236, 112), (242, 108), (246, 118)], "s thin", False) + T(250, 122, "phoi", "t sm", "start")
    return out

def robot_fig():
    out = R(40, 150, 80, 16, "s f2", 3) + R(66, 130, 28, 20, "s f1")
    out += L(80, 130, 120, 70, "s") + L(120, 70, 210, 60, "s") + L(210, 60, 240, 96, "s")
    for p in ((80, 130), (120, 70), (210, 60)): out += C(*p, 7, "s f1")
    out += L(234, 96, 228, 110, "s") + L(246, 96, 252, 110, "s") + L(234, 96, 246, 96, "s")
    out += callout(84, 160, 140, 172, "Đế (thân)") + callout(118, 66, 130, 26, "Khớp quay") + callout(170, 62, 200, 36, "Cánh tay")
    out += callout(252, 108, 290, 120, "Tay gắp")
    out += R(270, 140, 130, 30, "s thin", 6) + T(335, 160, "Bộ điều khiển", "t sm")
    out += L(120, 158, 270, 155, "s d")
    return out

def smart_fig():
    out = ""
    items = [("IoT, cảm biến", 70, 26), ("AI, dữ liệu lớn", 350, 26), ("Robot, CNC", 70, 134), ("Điện toán đám mây", 350, 134), ("Bản sao số", 210, 158)]
    for t, x, y in items:
        w = len(t) * 6.6 + 16
        out += L(210, 80, x, y, "s thin") + R(x - w / 2, y - 14, w, 22, "s f2", 6) + T(x, y + 2, t, "t sm")
    return out + C(210, 80, 40, "s f1") + T(210, 77, "Nhà máy", "t sm b") + T(210, 93, "thông minh", "t sm")

def safety_table():
    rows = [["Mối nguy", "Biện pháp"], ["Phoi bắn, vật văng", "kính, chắn bảo vệ"], ["Kẹt tay vào máy quay", "không đeo găng khi tiện, gọn tóc"],
            ["Bụi, khói hàn, ồn", "khẩu trang, nút tai, thông gió"], ["Điện giật", "nối đất, kiểm tra cách điện"]]
    return table(20, 10, rows, [150, 230])

def power_fig():
    out = flow([("Nguồn động lực", "động cơ"), ("Truyền động", "ly hợp, hộp số"), ("Máy công tác", "bánh xe, chân vịt")], W=420, ws=[124, 120, 124], gap=22, y=16, ac="t")
    out += T(210, 92, "Cấu tạo chung của máy, thiết bị cơ khí động lực", "t sm it")
    return out

def cyl_fig():
    out = R(48, 20, 104, 14, "s f2") + R(94, 8, 12, 12, "s f1") + T(112, 16, "bugi/vòi phun", "t sm", "start")
    out += L(60, 34, 60, 160) + L(140, 34, 140, 160)
    out += R(62, 100, 76, 34, "s f1") + C(100, 118, 4, "s")
    out += L(62, 58, 138, 58, "s d") + L(62, 100, 138, 100, "s a")
    out += L(100, 118, 112, 176, "s") + C(100, 186, 22, "s thin") + C(112, 176, 4, "s") + C(100, 186, 3, "s")
    out += T(146, 62, "ĐCT", "t sm b", "start") + T(146, 104, "ĐCD", "t sm b", "start")
    out += dim_v(30, 58, 100, "S", -4) + L(26, 58, 58, 58, "s thin") + L(26, 100, 58, 100, "s thin")
    out += T(270, 40, "S – hành trình pit-tông", "t sm") + T(270, 62, "Vbc – thể tích buồng cháy", "t sm")
    out += T(270, 84, "(phía trên ĐCT)", "t sm") + T(270, 106, "Vct – thể tích công tác", "t sm")
    out += T(270, 128, "(giữa ĐCT và ĐCD)", "t sm") + T(270, 150, "Vtp = Vbc + Vct", "t sm b") + T(270, 172, "ε = Vtp / Vbc", "t sm b")
    out += T(100, 50, "Vbc", "t sm a") + T(100, 84, "Vct", "t sm a")
    return out

def stroke4_fig():
    names = [("Nạp", "nạp mở – thải đóng", 1, "xuống"), ("Nén", "hai xupap đóng", 0, "lên"), ("Cháy – giãn nở", "hai xupap đóng", 1, "xuống"), ("Thải", "thải mở – nạp đóng", 0, "lên")]
    out = ""
    for i, (n, v, down, d) in enumerate(names):
        x = 12 + i * 104; cx = x + 44
        out += L(x + 14, 40, x + 14, 120) + L(x + 74, 40, x + 74, 120) + L(x + 14, 40, x + 74, 40)
        py = 92 if down else 56
        out += R(x + 16, py, 56, 22, "s f1")
        vi_open = i == 0; ve_open = i == 3
        out += L(x + 28, 26, x + 28, 44 if vi_open else 38) + L(x + 22, 44 if vi_open else 38, x + 34, 44 if vi_open else 38)
        out += L(x + 60, 26, x + 60, 44 if ve_open else 38) + L(x + 54, 44 if ve_open else 38, x + 66, 44 if ve_open else 38)
        if i == 2: out += P([(cx - 6, 50), (cx, 44), (cx + 6, 50), (cx + 2, 48), (cx, 56), (cx - 2, 48)], "s a")
        out += Ar(cx, py + 26, cx, py + 40, "s a") if down else Ar(cx, py - 2, cx, py - 14, "s a")
        out += T(cx, 140, n, "t sm b") + T(cx, 156, v, "t sm")
    out += T(40, 18, "nạp", "t sm") + T(72, 18, "thải", "t sm")
    return out

def crank_fig():
    out = L(80, 20, 80, 110) + L(160, 20, 160, 110)
    out += R(82, 40, 76, 40, "s f1") + L(82, 48, 158, 48, "s thin") + L(82, 54, 158, 54, "s thin") + C(120, 66, 5, "s")
    out += L(120, 66, 140, 150, "s") + L(124, 66, 144, 150, "s")
    out += C(120, 166, 26, "s thin") + C(142, 152, 7, "s f2") + C(120, 166, 6, "s f2")
    out += P([(96, 180), (144, 180), (132, 200), (108, 200)], "s f2")
    out += callout(158, 44, 220, 30, "Pit-tông (xéc măng ở rãnh)") + callout(124, 66, 220, 70, "Chốt pit-tông")
    out += callout(136, 110, 220, 110, "Thanh truyền") + callout(148, 152, 220, 150, "Chốt khuỷu")
    out += callout(126, 166, 220, 176, "Trục khuỷu (cổ trục)") + callout(132, 196, 220, 200, "Đối trọng")
    out += T(52, 100, "xi lanh", "t sm", "end")
    return out

def valve_fig():
    out = C(120, 40, 22, "s f2") + P([(104, 54), (120, 80), (136, 54)], "s f2") + C(120, 40, 4, "s")
    out += R(104, 82, 32, 14, "s f1")
    out += L(120, 96, 120, 196) + spring(120, 104, 150, 6, 14)
    out += L(102, 152, 138, 152, "s")
    out += P([(120, 196), (96, 210), (144, 210)], "s f1")
    out += L(40, 210, 92, 210, "s") + L(148, 210, 220, 210, "s") + L(92, 210, 98, 202, "s") + L(148, 210, 142, 202, "s")
    out += callout(142, 34, 200, 26, "Cam trên trục cam") + callout(136, 88, 200, 80, "Con đội")
    out += callout(134, 126, 200, 126, "Lò xo xupap") + callout(122, 176, 200, 170, "Thân xupap")
    out += callout(140, 206, 230, 196, "Nấm xupap – đế xupap")
    out += T(330, 60, "Cam quay đẩy xupap", "t sm a") + T(330, 76, "xuống ⇒ mở cửa khí;", "t sm a") + T(330, 98, "lò xo kéo xupap lên", "t sm a") + T(330, 114, "⇒ đóng kín cửa khí", "t sm a")
    return out

def fuel_fig():
    out = flow([("Thùng", "xăng"), ("Bơm", "xăng điện"), ("Lọc", "xăng"), ("Vòi phun", "do ECU")], W=420, ws=80, gap=24, y=14, ac="t")
    out += R(150, 92, 120, 34, "s f2", 8) + T(210, 114, "ECU + cảm biến", "t sm b")
    out += Ar(270, 109, 345, 64, "s a") + T(210, 146, "ECU tính lượng xăng và thời điểm phun cho vòi phun", "t sm it")
    return out

def lube_fig():
    out = flow([("Cácte", "chứa dầu"), ("Bơm dầu", ""), ("Lọc dầu", ""), ("Đường dầu", "chính")], W=420, ws=[84, 84, 84, 90], gap=22, y=14, ac="t")
    out += R(150, 96, 140, 30, "s", 8) + T(220, 116, "Bề mặt ma sát", "t sm b")
    out += Ar(370, 60, 290, 104, "s a") + Ar(150, 111, 64, 62, "s a") + T(84, 104, "dầu chảy về", "t sm", "end")
    out += T(210, 146, "Hệ thống bôi trơn cưỡng bức (có van an toàn, van khống chế)", "t sm it")
    return out

def cool_fig():
    out = flow([("Áo nước", "nhận nhiệt"), ("Van hằng nhiệt", ""), ("Két nước", "quạt gió")], W=420, ws=[100, 130, 100], gap=24, y=14, ac="t")
    out += R(160, 96, 100, 30, "s", 8) + T(210, 116, "Bơm nước", "t sm b")
    out += Ar(330, 60, 260, 108, "s a") + Ar(160, 111, 90, 62, "s a")
    out += T(210, 146, "Nước lạnh: van đóng, nước quay về bơm, không qua két", "t sm it")
    return out

def ign_fig():
    out = flow([("Ắc quy", "nguồn"), ("Khoá điện", ""), ("ECU", "điều khiển"), ("Bô bin", "biến áp"), ("Bugi", "tia lửa")], W=430, ws=[74, 84, 74, 74, 64], gap=14, y=16, ac="t")
    out += T(215, 92, "Hệ thống đánh lửa điện tử: điện áp thấp → điện áp cao hàng chục kV", "t sm it")
    return out

def car_fig():
    out = P([(30, 120), (30, 92), (80, 86), (120, 54), (240, 54), (290, 86), (360, 92), (370, 120)], "s f2")
    out += C(95, 124, 20, "s f1") + C(305, 124, 20, "s f1") + C(95, 124, 6) + C(305, 124, 6)
    out += L(130, 60, 140, 86, "s thin") + L(180, 58, 180, 86, "s thin") + L(230, 60, 222, 86, "s thin")
    out += R(300, 92, 46, 20, "s f1", 3) + T(323, 106, "ĐC", "t sm b")
    out += callout(323, 92, 330, 30, "Động cơ") + L(180, 56, 180, 36, "s thin") + T(180, 30, "Thân vỏ", "t sm")
    out += L(115, 124, 285, 124, "s a") + T(200, 160, "Truyền lực – treo – lái – phanh (gầm ô tô)", "t sm")
    out += L(200, 128, 200, 148, "s thin") + T(60, 30, "Trang bị điện", "t sm") + L(60, 34, 80, 86, "s thin")
    return out

def trans_fig():
    out = flow([("Ly hợp", ""), ("Hộp số", ""), ("Các đăng", ""), ("TLC – vi sai", ""), ("Bán trục", "")], W=430, ws=[62, 62, 70, 92, 70], gap=10, y=16, ac="t")
    out += T(215, 152, "Mô men từ động cơ được truyền tới bánh xe chủ động", "t sm it")
    out += R(150, 100, 130, 30, "s", 8) + T(215, 120, "Bánh xe chủ động", "t sm b") + Ar(378, 62, 280, 112, "s a")
    out += R(20, 100, 90, 30, "s f2", 8) + T(65, 120, "Động cơ", "t sm b") + Ar(65, 100, 65, 64, "s a")
    return out

def susp_fig():
    out = L(40, 30, 380, 30, "s") + T(210, 22, "Khung / thân xe", "t sm")
    out += spring(170, 30, 110, 7, 14) + R(230, 40, 16, 40, "s f2") + L(238, 30, 238, 40) + L(238, 80, 238, 112)
    out += L(130, 112, 270, 112, "s") + C(200, 150, 30, "s f1") + C(200, 150, 8) + L(200, 112, 200, 142)
    out += L(156, 66, 138, 66, "s thin") + T(134, 70, "Bộ phận đàn hồi", "t sm", "end") + T(134, 86, "(lò xo, nhíp)", "t sm", "end")
    out += callout(246, 60, 284, 60, "Bộ phận giảm chấn") + callout(270, 112, 284, 112, "Bộ phận dẫn hướng")
    out += callout(226, 160, 284, 170, "Bánh xe")
    return out

def brake_fig():
    out = flow([("Bàn đạp", ""), ("Xi lanh chính", ""), ("Ống dầu", ""), ("Xi lanh bánh", ""), ("Má phanh", "")], W=430, ws=[62, 90, 62, 88, 74], gap=10, y=16, ac="t")
    out += T(215, 84, "Lực đạp → áp suất dầu → ép má phanh vào tang trống / đĩa", "t sm it")
    return out

def steer_fig():
    out = flow([("Vô lăng", ""), ("Trục lái", ""), ("Cơ cấu lái", ""), ("Dẫn động lái", ""), ("Bánh xe", "dẫn hướng")], W=436, ws=[60, 60, 76, 88, 72], gap=12, y=16, ac="t")
    out += T(218, 84, "Hệ thống lái thay đổi hướng chuyển động của ô tô", "t sm it")
    return out

def line_fig():
    out = flow([("Cấp phôi", "băng tải"), ("Gia công", "máy CNC"), ("Kiểm tra", "cảm biến"), ("Đóng gói", "robot")], W=420, ws=88, gap=18, y=16, ac="t")
    out += L(48, 80, 372, 80, "s d") + T(210, 98, "PLC / máy tính điều khiển toàn dây chuyền", "t sm a")
    return out

G11 = [
# ===================== CHƯƠNG I =====================
CH(r"Chương I. Giới thiệu chung về cơ khí chế tạo (Công nghệ 11 – Công nghệ cơ khí)", [
  r"Vai trò, đặc điểm và quy trình chế tạo cơ khí: thiết kế → chế tạo phôi → gia công → lắp ráp → kiểm tra.",
  r"Một số ngành nghề trong lĩnh vực cơ khí chế tạo và yêu cầu đối với người lao động.",
 ], [
 U(r"Bài 1. Khái quát về cơ khí chế tạo", [
   r"<b>Cơ khí chế tạo</b> là lĩnh vực sản xuất ra các máy móc, thiết bị, dụng cụ, chi tiết máy phục vụ mọi ngành kinh tế. <b>Vai trò</b>: cung cấp máy móc, công cụ cho công nghiệp, nông nghiệp, giao thông, y tế, quốc phòng…; giảm nhẹ lao động nặng nhọc, tăng năng suất và chất lượng sản phẩm; là nền tảng của công nghiệp hoá, hiện đại hoá.",
   r"<b>Đặc điểm</b>: sản phẩm rất đa dạng (từ con ốc đến máy bay); đòi hỏi độ chính xác cao (sai số có thể chỉ vài micromet); sử dụng nhiều loại vật liệu và nhiều phương pháp gia công khác nhau; có xu hướng ứng dụng tự động hoá, máy CNC, robot, sản xuất thông minh.",
   r"<b>Quy trình chế tạo cơ khí</b> (tổng quát): (1) đọc/lập <b>bản vẽ kĩ thuật</b> sản phẩm; (2) <b>chế tạo phôi</b> (đúc, rèn, cắt từ thép cán…); (3) <b>gia công chi tiết</b> (cắt gọt, nhiệt luyện, xử lí bề mặt) đạt hình dạng, kích thước, độ nhẵn yêu cầu; (4) <b>lắp ráp</b> các chi tiết thành bộ phận, sản phẩm; (5) <b>kiểm tra</b>, chạy thử, sơn, đóng gói.",
   r"Lưu ý: <i>phôi</i> là vật liệu đã được tạo hình sơ bộ để đưa vào gia công; <i>chi tiết máy</i> là phần tử có cấu tạo hoàn chỉnh, không tháo rời được nữa (bu lông, bánh răng, trục…).",
  ], S(420, 104, mfg_fig(), cap="Quá trình cơ khí chế tạo"),
  [(r"Sắp xếp các bước của quy trình chế tạo cơ khí", r"Nhớ thứ tự: bản vẽ → phôi → gia công chi tiết → lắp ráp → kiểm tra, hoàn thiện.",
    [(r"Sắp xếp các công việc sau khi chế tạo một chiếc kìm: (a) lắp hai má kìm bằng đinh tán; (b) rèn dập thép thành hai má kìm thô; (c) đọc bản vẽ; (d) mài, khoan lỗ, nhiệt luyện má kìm; (e) kiểm tra độ kẹp, bọc cán nhựa.", [
      r"Bước đầu luôn là đọc bản vẽ kĩ thuật: (c).",
      r"Chế tạo phôi bằng rèn dập: (b); gia công chi tiết (mài, khoan, nhiệt luyện): (d).",
      r"Lắp ráp: (a); kiểm tra và hoàn thiện: (e).",
      r"Vậy thứ tự là (c) → (b) → (d) → (a) → (e)."])]),
   (r"Nêu vai trò của cơ khí chế tạo trong một ngành", r"Chỉ ra máy móc, thiết bị do cơ khí chế tạo cung cấp cho ngành đó và lợi ích mang lại (năng suất, chất lượng, an toàn).",
    [(r"Nêu vai trò của cơ khí chế tạo đối với nông nghiệp.", [
      r"Cung cấp máy cày, máy gặt đập liên hợp, máy bơm nước, máy sấy nông sản, hệ thống tưới.",
      r"Giúp cơ giới hoá, giảm sức lao động, tăng năng suất, giảm tổn thất sau thu hoạch.",
      r"Vậy cơ khí chế tạo giúp nông nghiệp cơ giới hoá, hiện đại hoá và tăng hiệu quả sản xuất."])]),
  ]),
 U(r"Bài 2. Ngành nghề trong lĩnh vực cơ khí chế tạo", [
   r"<b>Kĩ sư cơ khí</b>: nghiên cứu, thiết kế máy và thiết bị, lập quy trình công nghệ, giám sát quá trình sản xuất; thường tốt nghiệp đại học ngành kĩ thuật cơ khí, cơ điện tử, chế tạo máy.",
   r"<b>Kĩ thuật viên cơ khí</b>: hỗ trợ kĩ sư, lập trình và vận hành máy CNC, kiểm tra chất lượng, bảo trì thiết bị. <b>Thợ cơ khí</b>: trực tiếp gia công, lắp ráp, sửa chữa (thợ tiện, phay, hàn, nguội, lắp ráp, vận hành máy); thường được đào tạo ở trường cao đẳng, trung cấp nghề.",
   r"<b>Yêu cầu chung</b>: có sức khoẻ tốt; cẩn thận, kiên trì, tỉ mỉ, có tính kỉ luật và tuân thủ an toàn lao động; đọc được bản vẽ kĩ thuật; với kĩ sư cần khả năng tư duy sáng tạo, kiến thức toán – lí, tin học và ngoại ngữ.",
   r"Môi trường làm việc: nhà máy, xưởng chế tạo, viện nghiên cứu, công ty thiết kế; ngành có nhu cầu nhân lực lớn trong thời kì công nghiệp hoá.",
  ], S(420, 130, jobs_fig("Ngành nghề cơ khí chế tạo", [("Kĩ sư", "thiết kế, giám sát"), ("Kĩ thuật viên", "CNC, kiểm tra"), ("Thợ cơ khí", "tiện, phay, hàn")]), cap="Một số ngành nghề trong cơ khí chế tạo"),
  [(r"Xác định nghề phù hợp với mô tả công việc", r"Thiết kế, lập quy trình ⇒ kĩ sư; vận hành, lập trình, kiểm tra ⇒ kĩ thuật viên; trực tiếp gia công bằng tay/máy ⇒ thợ.",
    [(r"Bạn A thích vẽ, tính toán và muốn tự thiết kế máy gặt lúa mini. Bạn B khéo tay, thích trực tiếp nối các khung thép. Mỗi bạn hợp với nghề nào?", [
      r"Bạn A: thiết kế, tính toán máy ⇒ công việc của kĩ sư cơ khí (cần học đại học ngành cơ khí).",
      r"Bạn B: trực tiếp nối khung thép ⇒ thợ hàn (học nghề hàn ở trường cao đẳng, trung cấp).",
      r"Vậy A hợp với nghề kĩ sư cơ khí, B hợp với nghề thợ hàn."])]),
  ]),
 ]),
# ===================== CHƯƠNG II =====================
CH(r"Chương II. Vật liệu cơ khí", [
  r"Khái niệm, tính chất cơ học – vật lí – hoá học – công nghệ của vật liệu; phân loại vật liệu cơ khí.",
  r"Vật liệu thông dụng (gang, thép, kim loại màu, chất dẻo, cao su) và vật liệu mới (composite, nano, vật liệu nhớ hình).",
 ], [
 U(r"Bài 3. Khái quát về vật liệu cơ khí", [
   r"<b>Vật liệu cơ khí</b> là những vật liệu được dùng để chế tạo chi tiết máy, dụng cụ, kết cấu. Có hai nhóm lớn: <b>vật liệu kim loại</b> (kim loại đen: gang, thép; kim loại màu: nhôm, đồng…) và <b>vật liệu phi kim loại</b> (chất dẻo, cao su, gốm, gỗ); ngoài ra có <b>vật liệu composite</b> kết hợp nhiều loại.",
   r"<b>Tính chất cơ học</b> (quan trọng nhất khi chọn vật liệu): <b>độ bền</b> – khả năng chống lại biến dạng dẻo hay phá huỷ dưới tác dụng của ngoại lực, đặc trưng bởi giới hạn bền $\sigma_b = \dfrac{F_{max}}{A_0}$ (N/mm² hay MPa); <b>độ cứng</b> – khả năng chống lại biến dạng dẻo cục bộ khi có vật khác ấn vào (đơn vị HB, HRC, HV); <b>độ dẻo</b> – khả năng biến dạng dẻo trước khi đứt, đặc trưng bởi độ dãn dài tương đối $\delta = \dfrac{l_1 - l_0}{l_0}\cdot 100\%$.",
   r"<b>Tính chất vật lí</b>: khối lượng riêng, nhiệt độ nóng chảy, tính dẫn điện, dẫn nhiệt. <b>Tính chất hoá học</b>: khả năng chống ăn mòn, chịu axit, muối. <b>Tính công nghệ</b>: khả năng gia công (tính đúc, tính rèn, tính hàn, tính cắt gọt).",
   r"Lưu ý: vật liệu càng cứng thường càng khó cắt gọt và càng giòn; độ cứng HRC dùng cho vật liệu cứng (thép đã tôi), HB cho vật liệu mềm hơn (gang, thép chưa tôi, kim loại màu).",
  ], S(420, 136, prop_table(), cap="Các nhóm tính chất của vật liệu cơ khí"),
  [(r"Tính giới hạn bền và độ dãn dài", r"$\sigma_b = \dfrac{F_{max}}{A_0}$ với $A_0$ là diện tích tiết diện ban đầu (mm²); $\delta = \dfrac{l_1 - l_0}{l_0}\cdot 100\%$.",
    [(r"Một mẫu thép tiết diện tròn đường kính 10 mm bị kéo đứt khi lực đạt 31 400 N. Chiều dài ban đầu 50 mm, sau khi đứt ghép lại dài 60 mm. Tính $\sigma_b$ và $\delta$.", [
      r"Diện tích tiết diện: $A_0 = \dfrac{\pi d^2}{4} = \dfrac{3{,}14 \cdot 10^2}{4} = 78{,}5$ mm².",
      r"$\sigma_b = \dfrac{31\,400}{78{,}5} = 400$ N/mm² $= 400$ MPa.",
      r"$\delta = \dfrac{60 - 50}{50}\cdot 100\% = 20\%$.",
      r"Vậy giới hạn bền là 400 MPa và độ dãn dài tương đối là 20%."])]),
   (r"Chọn tính chất phù hợp với yêu cầu", r"Chi tiết chịu lực lớn cần độ bền; chịu mài mòn cần độ cứng; cần uốn, dập cần độ dẻo; làm việc trong môi trường ẩm, hoá chất cần chống ăn mòn.",
    [(r"Lưỡi dao cắt cần tính chất cơ học nào nổi bật? Dây điện cần tính chất vật lí nào?", [
      r"Lưỡi dao phải cắt vào vật liệu khác mà không mòn, không bị ấn lõm ⇒ cần độ cứng cao.",
      r"Dây điện phải truyền dòng điện với hao phí nhỏ ⇒ cần tính dẫn điện tốt (đồng, nhôm).",
      r"Vậy lưỡi dao cần độ cứng cao, dây điện cần tính dẫn điện tốt."])]),
  ]),
 U(r"Bài 4. Một số vật liệu thông dụng", [
   r"<b>Gang</b>: hợp kim sắt – cacbon với hàm lượng cacbon $> 2{,}14\%$. Gang cứng, giòn, tính đúc tốt, giá rẻ. Gang xám (cacbon ở dạng graphit tấm) dùng làm thân máy, bệ máy, vỏ hộp số; gang trắng rất cứng, giòn; gang cầu bền, dẻo hơn, làm trục khuỷu, bánh răng.",
   r"<b>Thép</b>: hợp kim sắt – cacbon với cacbon $\le 2{,}14\%$. <b>Thép cacbon</b>: thép thường (làm thép xây dựng, kết cấu), thép chất lượng tốt (chi tiết máy), thép dụng cụ (dao, khuôn). <b>Thép hợp kim</b>: thêm Cr, Ni, Mn, W… để tăng độ bền, chịu nhiệt, chống gỉ (thép không gỉ inox chứa khoảng $\ge 10{,}5\%$ Cr).",
   r"<b>Kim loại màu</b>: <b>nhôm</b> nhẹ (khối lượng riêng $2{,}7\ \mathrm{g/cm^3}$), dẫn điện tốt, chống ăn mòn; hợp kim nhôm (đura) dùng làm vỏ máy bay, piston. <b>Đồng</b> ($8{,}9\ \mathrm{g/cm^3}$) dẫn điện, dẫn nhiệt rất tốt; <b>đồng thau</b> = Cu + Zn, <b>đồng thanh</b> = Cu + Sn (hoặc Al…) dùng làm ổ trượt, bạc lót.",
   r"<b>Vật liệu phi kim loại</b>: <b>chất dẻo nhiệt</b> (nóng chảy khi nung, tái chế được: PE, PP, PVC); <b>chất dẻo nhiệt rắn</b> (đóng rắn sau khi gia nhiệt lần đầu, không tái chế được, chịu nhiệt tốt: bakelit); <b>cao su</b> đàn hồi, cách điện, làm lốp xe, đệm, gioăng.",
  ], S(420, 130, mat_tree(), cap="Phân loại vật liệu cơ khí thông dụng"),
  [(r"Phân biệt gang và thép, chọn vật liệu", r"So sánh hàm lượng cacbon với 2,14%; gang dùng cho chi tiết đúc chịu nén, giảm rung; thép dùng cho chi tiết chịu kéo, uốn, va đập.",
    [(r"Chọn vật liệu cho: (a) thân máy tiện; (b) lò xo; (c) vỏ máy bay; (d) lốp xe đạp.", [
      r"(a) Thân máy hình dạng phức tạp, cần cứng vững, giảm rung ⇒ gang xám (đúc).",
      r"(b) Lò xo cần đàn hồi, bền ⇒ thép (thép lò xo).",
      r"(c) Vỏ máy bay cần nhẹ, bền ⇒ hợp kim nhôm (đura) hoặc composite.",
      r"(d) Lốp xe cần đàn hồi, chống mài mòn ⇒ cao su.",
      r"Vậy (a) gang xám, (b) thép lò xo, (c) hợp kim nhôm, (d) cao su."])]),
   (r"Tính khối lượng chi tiết", r"$m = D \cdot V$ ($D$: khối lượng riêng). Thép $\approx 7{,}85\ \mathrm{g/cm^3}$, nhôm $2{,}7\ \mathrm{g/cm^3}$.",
    [(r"Một tấm có thể tích $200\ \mathrm{cm^3}$. Tính khối lượng nếu làm bằng thép và bằng nhôm. Dùng nhôm giảm được bao nhiêu phần trăm khối lượng?", [
      r"Thép: $m = 7{,}85 \cdot 200 = 1570$ g.",
      r"Nhôm: $m = 2{,}7 \cdot 200 = 540$ g.",
      r"Giảm: $\dfrac{1570 - 540}{1570}\cdot 100\% \approx 65{,}6\%$.",
      r"Vậy tấm thép nặng 1570 g, tấm nhôm 540 g; dùng nhôm giảm khoảng 65,6% khối lượng."])]),
  ]),
 U(r"Bài 5. Vật liệu mới", [
   r"<b>Vật liệu composite</b> gồm hai thành phần: <b>vật liệu nền</b> (nhựa, kim loại hoặc gốm) liên kết và bảo vệ, truyền lực; <b>vật liệu cốt</b> (sợi thuỷ tinh, sợi cacbon, hạt) chịu lực chính. Composite nhẹ, bền, chống ăn mòn; dùng làm vỏ tàu, cánh máy bay, khung xe đạp thể thao, cánh quạt điện gió, bồn chứa.",
   r"<b>Vật liệu nano</b>: có ít nhất một chiều kích thước cỡ nanomet (1–100 nm). Ở kích thước này vật liệu có tính chất đặc biệt: siêu bền, siêu cứng, kháng khuẩn, tự làm sạch. Ví dụ: ống nano cacbon, lớp phủ nano chống bám bẩn, chống mài mòn cho dụng cụ cắt.",
   r"<b>Vật liệu thông minh</b>: có thể thay đổi tính chất khi môi trường thay đổi. Ví dụ <b>hợp kim nhớ hình</b> (Ni–Ti): bị biến dạng ở nhiệt độ thấp, khi được nung nóng sẽ trở lại hình dạng ban đầu; dùng trong y tế (stent, dây niềng răng), van an toàn, khớp nối.",
   r"Lưu ý: composite không phải hợp kim – các thành phần trong composite vẫn giữ nguyên tính chất riêng và có ranh giới phân chia, còn hợp kim là sự hoà tan, kết hợp ở mức nguyên tử.",
  ], S(420, 152, composite_fig(), cap="Cấu tạo vật liệu composite cốt sợi"),
  [(r"Nhận biết vật liệu mới qua ứng dụng", r"Dấu hiệu: nền + cốt (sợi, hạt) ⇒ composite; kích thước 1–100 nm ⇒ nano; tự thay đổi, trở lại hình dạng theo nhiệt độ ⇒ vật liệu nhớ hình.",
    [(r"Dây niềng răng tự kéo về hình dạng định sẵn khi ấm lên trong khoang miệng; cần câu cá làm từ sợi cacbon tẩm nhựa epoxy. Mỗi sản phẩm dùng vật liệu gì?", [
      r"Dây niềng tự trở về hình dạng định sẵn khi nhiệt độ tăng ⇒ hợp kim nhớ hình (Ni–Ti).",
      r"Cần câu gồm sợi cacbon (cốt) trong nhựa epoxy (nền) ⇒ composite cốt sợi.",
      r"Vậy dây niềng dùng hợp kim nhớ hình, cần câu dùng vật liệu composite."])]),
  ]),
 ]),
# ===================== CHƯƠNG III =====================
CH(r"Chương III. Gia công cơ khí", [
  r"Gia công không phoi: đúc, gia công áp lực (rèn, dập, cán, kéo), hàn.",
  r"Gia công cắt gọt (tiện, phay, khoan, bào, mài); quy trình công nghệ gia công chi tiết và máy CNC.",
 ], [
 U(r"Bài 6. Phương pháp gia công không phoi", [
   r"<b>Đúc</b>: rót kim loại (hoặc vật liệu) ở trạng thái lỏng vào khuôn có hình dạng, kích thước của vật đúc; sau khi kim loại kết tinh, nguội ta thu được vật đúc. <b>Đúc trong khuôn cát</b> gồm các bước: chuẩn bị mẫu và vật liệu làm khuôn → làm khuôn (khuôn trên, khuôn dưới, lòng khuôn, rãnh rót, đậu ngót) → nấu chảy kim loại → rót vào khuôn → phá khuôn lấy vật đúc, làm sạch. Ưu điểm: đúc được vật phức tạp, rất nặng, mọi kim loại; nhược điểm: dễ rỗ khí, rỗ co, độ chính xác thấp.",
   r"<b>Gia công áp lực</b>: dùng ngoại lực tác dụng làm kim loại <b>biến dạng dẻo</b> để tạo hình, khối lượng và thành phần vật liệu không đổi. Gồm: <b>rèn tự do</b> (búa tay hoặc búa máy, kim loại nung nóng biến dạng tự do), <b>dập thể tích</b> (kim loại bị ép đầy lòng khuôn), dập tấm, cán (thép tấm, thép hình), kéo sợi. Sản phẩm có cơ tính cao nhưng không gia công được vật liệu giòn như gang.",
   r"<b>Hàn</b>: nối các chi tiết kim loại bằng cách nung nóng chỗ nối đến trạng thái chảy (hoặc dẻo); sau khi kim loại kết tinh tạo thành mối hàn liền khối. <b>Hàn hồ quang tay</b>: dùng nhiệt của hồ quang điện giữa que hàn và vật hàn; <b>hàn hơi</b>: dùng nhiệt của ngọn lửa khí cháy (axetilen) với oxygen. Ưu điểm: tiết kiệm kim loại, nối được kết cấu phức tạp; nhược điểm: mối hàn dễ nứt, cong vênh do ứng suất nhiệt.",
   r"Điểm chung: các phương pháp trên <b>không tạo phoi</b>, tiết kiệm vật liệu, năng suất cao, thường dùng để chế tạo phôi hoặc kết cấu.",
  ], S(420, 160, mold_fig(), cap="Khuôn đúc cát và các bộ phận chính"),
  [(r"Nhận biết phương pháp gia công không phoi", r"Kim loại lỏng rót vào khuôn ⇒ đúc; kim loại rắn bị lực làm biến dạng dẻo ⇒ gia công áp lực; nối các chi tiết bằng nhiệt ⇒ hàn.",
    [(r"Cho biết phương pháp chế tạo: (a) chân vịt tàu thuỷ bằng đồng thanh; (b) đầu bu lông được ép trong khuôn; (c) khung cửa sắt nối từ các thanh thép hộp.", [
      r"(a) Chân vịt hình dạng phức tạp, rót đồng lỏng vào khuôn ⇒ đúc.",
      r"(b) Ép kim loại đầy lòng khuôn ⇒ gia công áp lực (dập thể tích).",
      r"(c) Nối các thanh thép thành khung ⇒ hàn.",
      r"Vậy (a) đúc, (b) dập thể tích, (c) hàn."])]),
   (r"Giải thích ưu, nhược điểm", r"Gắn ưu, nhược điểm với bản chất phương pháp: kim loại lỏng (đúc) – dễ rỗ; biến dạng dẻo (áp lực) – cần vật liệu dẻo; nung cục bộ (hàn) – ứng suất, cong vênh.",
    [(r"Vì sao không thể rèn gang mà phải chế tạo chi tiết gang bằng đúc?", [
      r"Rèn đòi hỏi vật liệu biến dạng dẻo được dưới tác dụng của lực.",
      r"Gang có hàm lượng cacbon cao, cứng và giòn, khi bị đập sẽ nứt vỡ; nhưng gang có tính đúc tốt (chảy loãng, điền đầy khuôn).",
      r"Vậy chi tiết gang được chế tạo bằng phương pháp đúc chứ không rèn."])]),
  ]),
 U(r"Bài 7. Phương pháp gia công cắt gọt", [
   r"<b>Gia công cắt gọt</b> là phương pháp lấy đi một phần kim loại của phôi dưới dạng <b>phoi</b> nhờ dụng cụ cắt, để được chi tiết có hình dạng, kích thước và độ nhẵn bóng bề mặt theo yêu cầu. Dụng cụ cắt phải cứng hơn vật liệu gia công. Ưu điểm: độ chính xác và độ nhẵn cao; nhược điểm: tốn vật liệu (phoi), năng suất thấp hơn gia công không phoi.",
   r"<b>Tiện</b>: phôi quay tròn (chuyển động cắt), dao tiện tịnh tiến dọc hoặc ngang (chuyển động tiến); gia công mặt trụ, mặt côn, mặt đầu, ren, lỗ. Vận tốc cắt: $v = \dfrac{\pi D n}{1000}$ (m/phút), với $D$ (mm) là đường kính phôi, $n$ (vòng/phút) là tốc độ quay.",
   r"<b>Phay</b>: dao phay nhiều lưỡi quay, phôi tịnh tiến; gia công mặt phẳng, rãnh, bánh răng. <b>Khoan</b>: mũi khoan vừa quay vừa tiến dọc trục để tạo lỗ. <b>Bào</b>: dao (hoặc phôi) tịnh tiến khứ hồi, gia công mặt phẳng dài. <b>Mài</b>: đá mài quay với tốc độ cao, gia công tinh đạt độ chính xác và độ nhẵn cao, mài được vật liệu đã tôi cứng.",
   r"Hai chuyển động cơ bản khi cắt: <b>chuyển động cắt</b> (chuyển động chính, tốc độ lớn, tạo ra phoi) và <b>chuyển động tiến</b> (đưa lớp kim loại mới vào vùng cắt).",
  ], S(420, 180, lathe_fig(), cap="Nguyên lí cắt khi tiện"),
  [(r"Tính vận tốc cắt khi tiện", r"$v = \dfrac{\pi D n}{1000}$ (m/phút); suy ra $n = \dfrac{1000 v}{\pi D}$.",
    [(r"Tiện phôi thép đường kính 50 mm với tốc độ trục chính 500 vòng/phút. Tính vận tốc cắt. Muốn giữ nguyên vận tốc đó khi tiện phôi 100 mm thì phải chọn tốc độ quay bao nhiêu?", [
      r"$v = \dfrac{3{,}14 \cdot 50 \cdot 500}{1000} = 78{,}5$ m/phút.",
      r"Với $D = 100$ mm: $n = \dfrac{1000 \cdot 78{,}5}{3{,}14 \cdot 100} = 250$ vòng/phút.",
      r"Vậy vận tốc cắt là 78,5 m/phút; với phôi 100 mm cần quay 250 vòng/phút (đường kính gấp đôi thì tốc độ quay giảm một nửa)."])]),
   (r"Chọn phương pháp cắt gọt phù hợp", r"Mặt trụ, ren ⇒ tiện; mặt phẳng, rãnh, bánh răng ⇒ phay (bào cho mặt phẳng dài); lỗ ⇒ khoan; gia công tinh, vật đã tôi ⇒ mài.",
    [(r"Chọn phương pháp gia công: (a) trục bậc có ren ở đầu; (b) rãnh then trên trục; (c) lỗ lắp bu lông trên tấm thép; (d) làm nhẵn bề mặt trục đã tôi cứng.", [
      r"(a) Trục bậc và ren là mặt tròn xoay ⇒ tiện.",
      r"(b) Rãnh then ⇒ phay.",
      r"(c) Lỗ ⇒ khoan.",
      r"(d) Vật đã tôi cứng, cần độ nhẵn cao ⇒ mài.",
      r"Vậy (a) tiện, (b) phay, (c) khoan, (d) mài."])]),
  ]),
 U(r"Bài 8. Quy trình công nghệ gia công chi tiết và máy CNC", [
   r"<b>Quy trình công nghệ gia công</b> là trình tự các bước biến phôi thành chi tiết: (1) nghiên cứu bản vẽ chi tiết (vật liệu, kích thước, yêu cầu kĩ thuật); (2) chọn phôi; (3) xác định trình tự gia công (các nguyên công: tiện, phay, khoan, nhiệt luyện, mài…), chọn máy, dụng cụ cắt, đồ gá, chế độ cắt; (4) gia công; (5) kiểm tra chất lượng.",
   r"Nguyên tắc sắp xếp: gia công <b>thô trước, tinh sau</b>; gia công mặt làm chuẩn trước; nhiệt luyện (tôi) đặt trước nguyên công mài tinh; các bề mặt có yêu cầu chính xác cao gia công cuối cùng để tránh bị va chạm, biến dạng.",
   r"<b>Máy CNC</b> (Computer Numerical Control – điều khiển số bằng máy tính): chương trình gia công (mã G, M) điều khiển chuyển động của dao và phôi theo các trục toạ độ. Quy trình: thiết kế mô hình bằng phần mềm CAD → lập chương trình gia công bằng CAM → nạp chương trình vào máy CNC → gá phôi, dao, chạy thử → gia công tự động. Ưu điểm: chính xác cao, gia công được hình dạng phức tạp, sản phẩm đồng đều, năng suất cao, ít phụ thuộc tay nghề.",
  ], S(420, 104, flow([("Bản vẽ", "CAD"), ("Lập trình", "CAM, mã G"), ("Máy CNC", "gia công"), ("Kiểm tra", "đo, đánh giá")], W=420, ws=88, gap=18, y=16, ac="t"), T(210, 92, "Quy trình gia công chi tiết trên máy CNC", "t sm it"), cap="Quy trình gia công trên máy CNC"),
  [(r"Lập trình tự gia công một chi tiết", r"Đi từ bản vẽ → phôi → các nguyên công thô → tinh → nhiệt luyện → mài → kiểm tra; ưu tiên gia công mặt chuẩn trước.",
    [(r"Lập trình tự gia công một trục bậc bằng thép có rãnh then, yêu cầu bề mặt cổ trục cứng và nhẵn.", [
      r"Đọc bản vẽ, chọn phôi thép thanh tròn, cắt đủ chiều dài.",
      r"Tiện mặt đầu, khoan lỗ tâm (làm chuẩn); tiện thô rồi tiện tinh các bậc trục.",
      r"Phay rãnh then; nhiệt luyện (tôi) bề mặt cổ trục.",
      r"Mài tinh cổ trục; kiểm tra kích thước, độ nhẵn.",
      r"Vậy trình tự: chọn phôi → tiện (thô, tinh) → phay rãnh then → tôi → mài → kiểm tra."])]),
   (r"So sánh máy CNC với máy công cụ thông thường", r"Xét: cách điều khiển, độ chính xác, khả năng làm hình phức tạp, năng suất, yêu cầu người vận hành.",
    [(r"Một xưởng cần làm 1000 chi tiết giống hệt nhau có biên dạng cong phức tạp. Nên dùng máy phay thường hay máy phay CNC? Giải thích.", [
      r"Máy phay thường do thợ điều khiển bằng tay, khó làm biên dạng cong và sản phẩm không đồng đều.",
      r"Máy CNC chạy theo chương trình nên gia công được biên dạng phức tạp, chính xác, lặp lại giống nhau, năng suất cao.",
      r"Vậy nên dùng máy phay CNC."])]),
  ]),
 ]),
# ===================== CHƯƠNG IV =====================
CH(r"Chương IV. Sản xuất cơ khí", [
  r"Tự động hoá trong sản xuất cơ khí: robot công nghiệp, dây chuyền sản xuất tự động.",
  r"Sản xuất thông minh; an toàn, vệ sinh lao động và bảo vệ môi trường trong sản xuất cơ khí.",
 ], [
 U(r"Bài 9. Tự động hoá và robot công nghiệp", [
   r"<b>Tự động hoá</b> là việc dùng máy móc, thiết bị điều khiển để thực hiện các công việc thay con người, ít hoặc không cần con người can thiệp trực tiếp. Lợi ích: tăng năng suất, chất lượng ổn định, giảm chi phí, giải phóng con người khỏi công việc nặng nhọc, độc hại, nguy hiểm.",
   r"<b>Robot công nghiệp</b> là tay máy đa năng, được lập trình để thực hiện nhiều thao tác khác nhau. Cấu tạo chung: <b>tay máy</b> (đế, các khâu nối nhau bằng khớp quay hoặc khớp tịnh tiến, khâu tác động cuối như tay gắp, mỏ hàn, súng phun sơn), <b>cơ cấu chấp hành</b> (động cơ điện, xi lanh khí nén, thuỷ lực), <b>cảm biến</b>, <b>bộ điều khiển</b>.",
   r"Ứng dụng của robot trong cơ khí: hàn, sơn, lắp ráp, cấp – tháo phôi cho máy CNC, vận chuyển, đóng gói, kiểm tra. Robot làm việc liên tục, chính xác, được dùng ở môi trường độc hại (sơn, hàn), nặng nhọc (bê vật nặng).",
   r"Số <b>bậc tự do</b> của robot bằng số chuyển động độc lập của tay máy (thường bằng số khớp); robot hàn, sơn phổ biến có 6 bậc tự do.",
  ], S(420, 182, robot_fig(), cap="Cấu tạo của một robot công nghiệp"),
  [(r"Phân tích ứng dụng tự động hoá, robot", r"Chỉ ra công việc robot thay thế, khâu tác động cuối phù hợp và lợi ích (năng suất, chất lượng, an toàn).",
    [(r"Trong xưởng sơn vỏ ô tô, người ta dùng robot thay công nhân. Robot cần khâu tác động cuối gì và vì sao nên dùng robot?", [
      r"Công việc là phun sơn ⇒ khâu tác động cuối là súng phun sơn.",
      r"Môi trường sơn có hơi dung môi độc hại, dễ cháy, ảnh hưởng sức khoẻ công nhân.",
      r"Robot phun đều, lớp sơn đồng nhất, tiết kiệm sơn, làm việc liên tục.",
      r"Vậy robot dùng súng phun sơn, giúp bảo vệ sức khoẻ người lao động và nâng cao chất lượng, năng suất."])]),
  ]),
 U(r"Bài 10. Dây chuyền sản xuất tự động", [
   r"<b>Dây chuyền sản xuất tự động</b> là tổ hợp các máy và thiết bị được sắp xếp theo trình tự công nghệ, liên kết bằng hệ thống vận chuyển (băng tải, robot) và hệ thống điều khiển chung (PLC, máy tính), tự động thực hiện các công đoạn sản xuất từ phôi đến sản phẩm.",
   r"Thành phần: máy gia công (máy CNC, máy dập), thiết bị vận chuyển – cấp phôi (băng tải, robot), thiết bị kiểm tra (cảm biến, camera), hệ thống điều khiển. Ví dụ: dây chuyền lắp ráp ô tô, dây chuyền đóng chai nước giải khát, dây chuyền sản xuất linh kiện điện tử.",
   r"Ưu điểm: năng suất rất cao, chất lượng đồng đều, giảm nhân công, giảm giá thành khi sản xuất hàng loạt lớn. Nhược điểm: vốn đầu tư lớn, khó thay đổi sản phẩm (dây chuyền cứng); dây chuyền <b>linh hoạt</b> (FMS) dùng máy CNC và robot có thể chuyển đổi nhanh sang sản phẩm khác.",
  ], S(420, 110, line_fig(), cap="Sơ đồ một dây chuyền sản xuất tự động"),
  [(r"Tính năng suất dây chuyền", r"Nếu nhịp sản xuất (thời gian ra một sản phẩm) là $t$ thì số sản phẩm trong thời gian $T$ là $N = \dfrac{T}{t}$ (cùng đơn vị).",
    [(r"Một dây chuyền đóng chai cứ 1,5 giây ra một chai. Mỗi ca làm việc 8 giờ thì đóng được bao nhiêu chai (bỏ qua thời gian dừng)?", [
      r"$T = 8\ \text{giờ} = 8 \cdot 3600 = 28\,800$ giây.",
      r"$N = \dfrac{28\,800}{1{,}5} = 19\,200$ chai.",
      r"Vậy mỗi ca dây chuyền đóng được 19 200 chai."])]),
  ]),
 U(r"Bài 11. Sản xuất thông minh", [
   r"<b>Sản xuất thông minh</b> là hình thức sản xuất ứng dụng các công nghệ của Cách mạng công nghiệp lần thứ tư: <b>Internet vạn vật</b> (IoT) – máy móc gắn cảm biến, kết nối, trao đổi dữ liệu; <b>trí tuệ nhân tạo</b> (AI) và <b>dữ liệu lớn</b> – phân tích dữ liệu, dự báo hỏng hóc, tối ưu sản xuất; <b>điện toán đám mây</b>; robot, máy CNC; <b>bản sao số</b> (digital twin) – mô hình ảo của nhà máy để mô phỏng; in 3D.",
   r"Đặc điểm: các thiết bị tự giám sát, tự điều chỉnh và phối hợp với nhau; sản xuất linh hoạt theo nhu cầu cá nhân hoá; quản lí theo thời gian thực; tiết kiệm năng lượng và nguyên liệu.",
   r"Lợi ích: nâng cao năng suất, chất lượng, giảm lãng phí, giảm thời gian dừng máy nhờ <b>bảo trì dự đoán</b>. Thách thức: chi phí đầu tư lớn, yêu cầu nhân lực có trình độ cao, rủi ro an ninh mạng.",
  ], S(420, 176, smart_fig(), cap="Các công nghệ cốt lõi của sản xuất thông minh"),
  [(r"Nhận diện công nghệ trong nhà máy thông minh", r"Ghép mỗi hoạt động với công nghệ: thu thập dữ liệu ⇒ cảm biến, IoT; phân tích, dự báo ⇒ AI, dữ liệu lớn; mô phỏng ảo ⇒ bản sao số; lưu trữ, truy cập từ xa ⇒ điện toán đám mây.",
    [(r"Một nhà máy gắn cảm biến rung trên các máy CNC, dữ liệu gửi lên máy chủ; phần mềm phân tích và cảnh báo trước 3 ngày khi ổ trục sắp hỏng. Đã ứng dụng những công nghệ nào?", [
      r"Cảm biến gửi dữ liệu qua mạng ⇒ Internet vạn vật (IoT).",
      r"Lưu và xử lí dữ liệu trên máy chủ ⇒ dữ liệu lớn, điện toán đám mây.",
      r"Phân tích, dự báo hỏng hóc ⇒ trí tuệ nhân tạo, bảo trì dự đoán.",
      r"Vậy nhà máy đã ứng dụng IoT, dữ liệu lớn – điện toán đám mây và AI để bảo trì dự đoán."])]),
  ]),
 U(r"Bài 12. An toàn và vệ sinh lao động trong sản xuất cơ khí", [
   r"<b>Nguy cơ mất an toàn</b> trong xưởng cơ khí: phoi văng bắn, vật gia công bị văng khi gá không chặt; bị cuốn, kẹp vào bộ phận quay (mâm cặp, dây đai); điện giật; bỏng khi hàn, đúc; tiếng ồn, bụi, khói hàn, hoá chất.",
   r"<b>Biện pháp</b>: mặc bảo hộ (quần áo gọn, giày, kính, mặt nạ hàn, nút tai, khẩu trang); buộc gọn tóc, không đeo găng tay khi làm việc với máy tiện, máy khoan; kiểm tra máy trước khi vận hành; gá chặt phôi, dao; không dùng tay gạt phoi; ngắt điện khi sửa chữa; che chắn bộ phận chuyển động; nối đất thiết bị điện.",
   r"<b>Bảo vệ môi trường</b>: thu gom phoi kim loại để tái chế; xử lí dầu thải, nước làm mát, khói bụi trước khi thải; giảm tiếng ồn; sử dụng tiết kiệm năng lượng, vật liệu.",
  ], S(420, 140, safety_table(), cap="Một số mối nguy và biện pháp an toàn trong xưởng cơ khí"),
  [(r"Xử lí tình huống an toàn lao động", r"Xác định mối nguy (cơ học, điện, nhiệt, hoá chất) và đề xuất biện pháp phòng ngừa tương ứng.",
    [(r"Một bạn học sinh đeo găng tay vải, để tóc dài xoã khi đứng máy khoan và dùng tay gạt phoi. Hãy chỉ ra các sai phạm và cách khắc phục.", [
      r"Găng tay vải và tóc dài có thể bị mũi khoan đang quay cuốn vào gây tai nạn nghiêm trọng.",
      r"Dùng tay gạt phoi dễ bị phoi sắc cắt tay, phoi nóng gây bỏng.",
      r"Khắc phục: tháo găng, buộc gọn tóc, đội mũ; dùng chổi lông hoặc móc chuyên dụng để gạt phoi khi máy đã dừng; đeo kính bảo hộ.",
      r"Vậy có ba sai phạm (găng tay, tóc xoã, gạt phoi bằng tay), cần khắc phục bằng trang phục gọn gàng và dụng cụ gạt phoi."])]),
  ]),
 ]),
# ===================== CHƯƠNG V =====================
CH(r"Chương V. Giới thiệu chung về cơ khí động lực", [
  r"Khái niệm, vai trò của cơ khí động lực; cấu tạo chung của máy động lực: nguồn động lực – hệ thống truyền động – máy công tác.",
  r"Một số ngành nghề trong lĩnh vực cơ khí động lực.",
 ], [
 U(r"Bài 13. Khái quát về cơ khí động lực", [
   r"<b>Cơ khí động lực</b> là lĩnh vực cơ khí liên quan đến các máy, thiết bị có <b>nguồn động lực</b> riêng để tạo ra chuyển động: ô tô, xe máy, máy kéo, tàu thuỷ, máy bay, đầu máy xe lửa, máy xây dựng (máy xúc, máy ủi), máy phát điện…",
   r"<b>Cấu tạo chung</b> của máy cơ khí động lực gồm: <b>nguồn động lực</b> (động cơ đốt trong, động cơ điện, động cơ phản lực) tạo ra cơ năng; <b>hệ thống truyền động</b> (ly hợp, hộp số, trục, xích, bánh răng…) truyền và biến đổi mô men, tốc độ; <b>máy công tác</b> (bánh xe, chân vịt, cánh quạt, gầu xúc) thực hiện nhiệm vụ của máy.",
   r"<b>Vai trò</b>: phục vụ giao thông vận tải (vận chuyển người, hàng hoá), sản xuất nông nghiệp (máy cày, máy gặt), xây dựng, quốc phòng, phát điện; góp phần phát triển kinh tế. Xu hướng: tiết kiệm nhiên liệu, giảm khí thải, chuyển sang xe điện, xe hybrid, xe tự lái.",
  ], S(420, 104, power_fig(), cap="Cấu tạo chung của máy cơ khí động lực"),
  [(r"Phân tích cấu tạo chung của máy động lực", r"Tìm bộ phận sinh công (nguồn động lực), bộ phận truyền và biến đổi chuyển động (truyền động), bộ phận thực hiện nhiệm vụ (máy công tác).",
    [(r"Phân tích cấu tạo chung của một chiếc tàu thuỷ chạy bằng động cơ diesel.", [
      r"Nguồn động lực: động cơ diesel.",
      r"Hệ thống truyền động: ly hợp, hộp số (hộp giảm tốc), trục chân vịt.",
      r"Máy công tác: chân vịt quay đẩy nước, tạo lực đẩy tàu.",
      r"Vậy tàu thuỷ gồm động cơ diesel → hộp giảm tốc, trục → chân vịt."])]),
  ]),
 U(r"Bài 14. Ngành nghề trong lĩnh vực cơ khí động lực", [
   r"<b>Kĩ sư cơ khí động lực</b> (ô tô, máy động lực, tàu thuỷ, hàng không): nghiên cứu, thiết kế, cải tiến động cơ, phương tiện; quản lí kĩ thuật trong nhà máy lắp ráp, trung tâm đăng kiểm.",
   r"<b>Kĩ thuật viên, thợ</b>: thợ sửa chữa, bảo dưỡng ô tô – xe máy, thợ máy tàu thuỷ, kĩ thuật viên bảo dưỡng máy bay, thợ vận hành máy xây dựng, nhân viên kiểm định khí thải; được đào tạo ở các trường cao đẳng, trung cấp.",
   r"<b>Yêu cầu</b>: sức khoẻ tốt; hiểu biết cấu tạo, nguyên lí máy; cẩn thận, trách nhiệm (liên quan an toàn tính mạng); kĩ năng chẩn đoán, sử dụng thiết bị đo hiện đại, tin học, ngoại ngữ (tài liệu kĩ thuật). Ngành có cơ hội việc làm rộng vì số lượng phương tiện ngày càng tăng.",
  ], S(420, 130, jobs_fig("Nghề cơ khí động lực", [("Kĩ sư", "thiết kế, cải tiến"), ("Thợ sửa chữa", "ô tô, xe máy"), ("Thợ máy", "tàu, máy bay")]), cap="Một số nghề trong lĩnh vực cơ khí động lực"),
  [(r"Tư vấn hướng nghiệp", r"So sánh sở thích, năng lực của người học với yêu cầu, nơi đào tạo của nghề.",
    [(r"Bạn C thích tháo lắp xe máy, kiên nhẫn tìm nguyên nhân hư hỏng nhưng không muốn học đại học ngay. Hãy gợi ý nghề và con đường học.", [
      r"Sở thích tháo lắp, chẩn đoán hư hỏng phù hợp với công việc sửa chữa, bảo dưỡng.",
      r"Có thể học trung cấp hoặc cao đẳng nghề công nghệ ô tô, sau đó làm ở gara, trung tâm bảo dưỡng; có thể liên thông lên đại học sau.",
      r"Vậy bạn C có thể chọn nghề kĩ thuật viên sửa chữa ô tô – xe máy qua đào tạo cao đẳng, trung cấp."])]),
  ]),
 ]),
# ===================== CHƯƠNG VI =====================
CH(r"Chương VI. Động cơ đốt trong", [
  r"Khái niệm, phân loại, các thông số cơ bản ($V_{ct}$, $V_{tp}$, $\varepsilon$) và nguyên lí làm việc của động cơ 4 kì, 2 kì.",
  r"Thân máy, nắp máy, cơ cấu trục khuỷu – thanh truyền, cơ cấu phân phối khí và các hệ thống: nhiên liệu, bôi trơn, làm mát, đánh lửa, khởi động.",
 ], [
 U(r"Bài 15. Khái quát về động cơ đốt trong", [
   r"<b>Động cơ đốt trong</b> là động cơ nhiệt, trong đó nhiên liệu được đốt cháy <b>bên trong xi lanh</b>, nhiệt năng của khí cháy được biến thành cơ năng. Cấu tạo chung gồm: thân máy và nắp máy; hai cơ cấu (cơ cấu trục khuỷu – thanh truyền, cơ cấu phân phối khí); các hệ thống: cung cấp nhiên liệu và không khí, bôi trơn, làm mát, khởi động, (đánh lửa – chỉ ở động cơ xăng).",
   r"<b>Phân loại</b>: theo nhiên liệu (xăng, diesel, khí ga); theo số hành trình pit-tông trong một chu trình (4 kì, 2 kì); theo số xi lanh và cách bố trí (một xi lanh, nhiều xi lanh thẳng hàng, chữ V); theo phương pháp làm mát (bằng nước, bằng không khí).",
   r"<b>Thông số cơ bản</b>: <b>điểm chết trên (ĐCT)</b> và <b>điểm chết dưới (ĐCD)</b> là vị trí pit-tông xa nhất và gần nhất tâm trục khuỷu; <b>hành trình pit-tông</b> $S = 2R$ ($R$: bán kính quay trục khuỷu); <b>thể tích buồng cháy</b> $V_{bc}$; <b>thể tích công tác</b> $V_{ct} = \dfrac{\pi D^2}{4} S$; <b>thể tích toàn phần</b> $V_{tp} = V_{bc} + V_{ct}$; <b>tỉ số nén</b> $\varepsilon = \dfrac{V_{tp}}{V_{bc}}$ (động cơ xăng khoảng 6–12, diesel khoảng 14–22).",
   r"Lưu ý: dung tích động cơ nhiều xi lanh = số xi lanh × $V_{ct}$ (thường tính bằng lít hoặc cm³ – cc); <b>kì</b> là một hành trình của pit-tông tương ứng nửa vòng quay trục khuỷu.",
  ], S(420, 214, cyl_fig(), cap="Sơ đồ xi lanh và các thông số cơ bản của động cơ"),
  [(r"Tính thể tích công tác, tỉ số nén", r"$V_{ct} = \dfrac{\pi D^2}{4} S$ (đổi D, S sang dm để có lít); $V_{tp} = V_{bc} + V_{ct}$; $\varepsilon = \dfrac{V_{tp}}{V_{bc}}$; $S = 2R$.",
    [(r"Một động cơ 4 xi lanh có đường kính xi lanh $D = 80$ mm, bán kính quay trục khuỷu $R = 45$ mm, thể tích buồng cháy mỗi xi lanh 0,05 lít. Tính hành trình, thể tích công tác một xi lanh, dung tích động cơ và tỉ số nén.", [
      r"$S = 2R = 90$ mm $= 0{,}9$ dm; $D = 0{,}8$ dm.",
      r"$V_{ct} = \dfrac{3{,}14 \cdot 0{,}8^2}{4} \cdot 0{,}9 \approx 0{,}452$ lít.",
      r"Dung tích động cơ: $4 \cdot 0{,}452 \approx 1{,}81$ lít.",
      r"$V_{tp} = 0{,}05 + 0{,}452 = 0{,}502$ lít; $\varepsilon = \dfrac{0{,}502}{0{,}05} \approx 10$.",
      r"Vậy $S = 90$ mm, $V_{ct} \approx 0{,}452$ lít, dung tích khoảng 1,81 lít, tỉ số nén $\approx 10$ (phù hợp động cơ xăng)."])]),
   (r"Phân loại động cơ đốt trong", r"Xét lần lượt: nhiên liệu, số kì, số xi lanh và cách bố trí, cách làm mát.",
    [(r"Một xe máy ghi: động cơ xăng, 4 kì, 1 xi lanh, làm mát bằng không khí, dung tích 110 cm³. Hãy phân loại động cơ.", [
      r"Theo nhiên liệu: động cơ xăng; theo số kì: 4 kì.",
      r"Theo số xi lanh: một xi lanh; theo làm mát: làm mát bằng không khí (có cánh tản nhiệt).",
      r"Vậy đó là động cơ xăng 4 kì, một xi lanh, làm mát bằng không khí, $V_{ct} = 110\ \mathrm{cm^3}$."])]),
  ]),
 U(r"Bài 16. Nguyên lí làm việc của động cơ đốt trong", [
   r"<b>Động cơ 4 kì</b>: một chu trình gồm 4 hành trình pit-tông, trục khuỷu quay <b>2 vòng</b> (720°). <b>Kì 1 – nạp</b>: pit-tông đi từ ĐCT xuống ĐCD, xupap nạp mở, thải đóng, hoà khí (động cơ xăng) hoặc không khí (diesel) được hút vào xi lanh. <b>Kì 2 – nén</b>: pit-tông đi lên, hai xupap đóng, khí bị nén; cuối kì nén, bugi bật tia lửa (xăng) hoặc vòi phun phun nhiên liệu tơi sương (diesel).",
   r"<b>Kì 3 – cháy, giãn nở (sinh công)</b>: nhiên liệu cháy, áp suất và nhiệt độ tăng cao đẩy pit-tông từ ĐCT xuống ĐCD, qua thanh truyền làm trục khuỷu quay; đây là kì duy nhất sinh công. <b>Kì 4 – thải</b>: pit-tông đi lên, xupap thải mở, khí thải bị đẩy ra ngoài. Các kì không sinh công nhờ quán tính của bánh đà.",
   r"<b>Động cơ diesel</b> khác động cơ xăng: nạp không khí, tỉ số nén cao làm không khí nóng tới vài trăm độ C, nhiên liệu phun vào <b>tự bốc cháy</b> (không có bugi). <b>Động cơ 2 kì</b>: một chu trình hoàn thành trong 2 hành trình pit-tông, trục khuỷu quay <b>1 vòng</b>; thường không có xupap mà dùng các cửa nạp, thải, quét trên thành xi lanh do pit-tông đóng mở; công suất lớn hơn ở cùng kích thước nhưng tốn nhiên liệu, ô nhiễm hơn.",
   r"Ở động cơ 4 kì, trục cam quay <b>chậm bằng một nửa</b> trục khuỷu (mỗi xupap mở một lần trong 2 vòng trục khuỷu).",
  ], S(430, 166, stroke4_fig(), cap="Bốn kì của động cơ 4 kì"),
  [(r"Xác định trạng thái các kì", r"Dựa vào chiều chuyển động của pit-tông và trạng thái hai xupap: xuống + nạp mở ⇒ nạp; lên + đóng hết ⇒ nén; xuống + đóng hết ⇒ cháy – giãn nở; lên + thải mở ⇒ thải.",
    [(r"Pit-tông đang đi từ ĐCD lên ĐCT, cả hai xupap đều đóng. Động cơ đang ở kì nào và kì tiếp theo là gì?", [
      r"Pit-tông đi lên, hai xupap đóng ⇒ khí trong xi lanh đang bị nén ⇒ kì nén.",
      r"Cuối kì nén nhiên liệu được đốt cháy, kì tiếp theo pit-tông bị đẩy xuống.",
      r"Vậy động cơ đang ở kì nén, kì tiếp theo là kì cháy – giãn nở (sinh công)."])]),
   (r"Tính số chu trình, số vòng quay trục cam", r"4 kì: 1 chu trình = 2 vòng trục khuỷu, $n_{cam} = \dfrac{n}{2}$; 2 kì: 1 chu trình = 1 vòng trục khuỷu.",
    [(r"Động cơ 4 kì quay 3000 vòng/phút. Mỗi xi lanh thực hiện bao nhiêu chu trình trong 1 giây? Trục cam quay bao nhiêu vòng/phút? Nếu là động cơ 2 kì thì sao?", [
      r"Động cơ 4 kì: số chu trình mỗi phút $= \dfrac{3000}{2} = 1500$, tức $\dfrac{1500}{60} = 25$ chu trình/giây.",
      r"Trục cam: $n_{cam} = \dfrac{3000}{2} = 1500$ vòng/phút.",
      r"Động cơ 2 kì: mỗi vòng một chu trình ⇒ $\dfrac{3000}{60} = 50$ chu trình/giây.",
      r"Vậy động cơ 4 kì: 25 chu trình/giây, trục cam 1500 vòng/phút; động cơ 2 kì: 50 chu trình/giây."])]),
  ]),
 U(r"Bài 17. Thân máy và cơ cấu trục khuỷu – thanh truyền", [
   r"<b>Thân máy</b> (thân xi lanh và cácte) và <b>nắp máy</b> là nơi lắp đặt các cơ cấu, hệ thống của động cơ. Thân xi lanh chứa các xi lanh (có thể làm liền hoặc ống lót xi lanh rời), có áo nước (làm mát bằng nước) hoặc cánh tản nhiệt (làm mát bằng không khí). Nắp máy cùng đỉnh pit-tông và xi lanh tạo thành buồng cháy, trên đó lắp bugi hoặc vòi phun, xupap. Vật liệu: gang hoặc hợp kim nhôm.",
   r"<b>Cơ cấu trục khuỷu – thanh truyền</b> biến chuyển động tịnh tiến của pit-tông thành chuyển động quay của trục khuỷu (và ngược lại ở các kì nạp, nén, thải). Gồm: <b>pit-tông</b> (đỉnh, đầu có rãnh lắp xéc măng khí và xéc măng dầu, thân có lỗ chốt pit-tông), <b>thanh truyền</b> (đầu nhỏ lắp chốt pit-tông, thân, đầu to lắp với chốt khuỷu, có bạc lót), <b>trục khuỷu</b> (cổ trục, chốt khuỷu, má khuỷu, đối trọng; đầu trục lắp bánh răng dẫn động trục cam, đuôi trục lắp bánh đà).",
   r"Nhiệm vụ của <b>xéc măng</b>: xéc măng khí ngăn khí cháy lọt xuống cácte; xéc măng dầu gạt dầu bôi trơn bám trên thành xi lanh về cácte, không cho dầu lên buồng cháy. <b>Bánh đà</b> tích năng lượng ở kì sinh công, giúp trục khuỷu quay đều qua các kì còn lại.",
  ], S(400, 210, crank_fig(), cap="Cơ cấu trục khuỷu – thanh truyền"),
  [(r"Nêu nhiệm vụ của chi tiết", r"Xác định chi tiết thuộc bộ phận nào, tham gia biến đổi chuyển động hay làm kín, tích năng lượng, chịu lực…",
    [(r"Động cơ xe máy bị “ăn dầu” (dầu lọt lên buồng cháy, khói thải màu xanh). Chi tiết nào có thể đã mòn? Giải thích.", [
      r"Xéc măng dầu có nhiệm vụ gạt dầu trên thành xi lanh về cácte.",
      r"Khi xéc măng (và xi lanh) mòn, khe hở lớn, dầu bị hút lên buồng cháy và bị đốt cháy tạo khói xanh.",
      r"Vậy nguyên nhân có thể do xéc măng dầu và xi lanh bị mòn, cần thay xéc măng, sửa hoặc thay xi lanh."])]),
   (r"Mối quan hệ hành trình – bán kính quay", r"$S = 2R$; trong một vòng quay trục khuỷu, pit-tông đi được quãng đường $2S$.",
    [(r"Trục khuỷu có bán kính quay 30 mm, quay 6000 vòng/phút. Tính hành trình pit-tông và tốc độ trung bình của pit-tông.", [
      r"$S = 2R = 60$ mm $= 0{,}06$ m.",
      r"Mỗi vòng pit-tông đi $2S = 0{,}12$ m; mỗi giây quay $\dfrac{6000}{60} = 100$ vòng.",
      r"Tốc độ trung bình: $v_{tb} = 0{,}12 \cdot 100 = 12$ m/s.",
      r"Vậy hành trình là 60 mm, tốc độ trung bình của pit-tông là 12 m/s."])]),
  ]),
 U(r"Bài 18. Cơ cấu phân phối khí", [
   r"<b>Nhiệm vụ</b>: đóng, mở các cửa nạp, cửa thải đúng lúc để nạp khí mới vào xi lanh và thải khí đã cháy ra ngoài. Động cơ 4 kì dùng <b>cơ cấu phân phối khí dùng xupap</b>; động cơ 2 kì thường dùng <b>van trượt</b> (pit-tông đóng mở các cửa).",
   r"<b>Cấu tạo</b> (xupap đặt trên nắp máy – xupap treo): <b>trục cam</b> với các vấu cam, con đội, (đũa đẩy, cò mổ nếu trục cam đặt dưới), <b>xupap</b> (nấm và thân), lò xo xupap, đế xupap, ống dẫn hướng. Trục cam được trục khuỷu dẫn động qua bánh răng, xích hoặc đai răng, quay với tốc độ bằng một nửa trục khuỷu.",
   r"<b>Nguyên lí</b>: trục cam quay, vấu cam tác động lên con đội (hoặc cò mổ) đẩy xupap đi xuống, nén lò xo ⇒ cửa khí mở. Khi vấu cam quay qua, lò xo đẩy xupap trở lại tì kín lên đế ⇒ cửa khí đóng. Mỗi xupap mở một lần trong một chu trình (2 vòng quay trục khuỷu).",
   r"Lưu ý: đường kính nấm xupap nạp thường lớn hơn xupap thải để nạp được nhiều khí; khe hở nhiệt xupap phải được điều chỉnh đúng – quá nhỏ làm xupap đóng không kín, quá lớn gây tiếng gõ.",
  ], S(420, 220, valve_fig(), cap="Cơ cấu phân phối khí dùng xupap"),
  [(r"Giải thích nguyên lí đóng mở xupap", r"Theo chuỗi: trục khuỷu → (bánh răng/xích) → trục cam → cam → con đội/cò mổ → xupap; lò xo đóng xupap.",
    [(r"Vì sao trục cam ở động cơ 4 kì phải quay chậm bằng một nửa trục khuỷu?", [
      r"Một chu trình 4 kì ứng với 2 vòng quay trục khuỷu.",
      r"Trong một chu trình, mỗi xupap chỉ được mở một lần, mà mỗi vòng quay cam chỉ đẩy xupap mở một lần.",
      r"Vậy trục cam phải quay 1 vòng khi trục khuỷu quay 2 vòng, tức tỉ số truyền 2 : 1."])]),
  ]),
 U(r"Bài 19. Hệ thống cung cấp nhiên liệu và không khí", [
   r"<b>Nhiệm vụ</b>: cung cấp hoà khí (xăng – không khí) hoặc nhiên liệu và không khí sạch vào xi lanh với lượng và thành phần phù hợp chế độ làm việc của động cơ.",
   r"<b>Động cơ xăng dùng bộ chế hoà khí</b> (đời cũ): xăng được hút ra hoà trộn với không khí ở họng khuếch tán tạo hoà khí rồi nạp vào xi lanh. <b>Động cơ xăng phun xăng điện tử</b> (EFI): thùng xăng → bơm xăng điện → lọc xăng → bộ điều áp → <b>vòi phun</b>; <b>bộ điều khiển (ECU)</b> nhận tín hiệu từ các cảm biến (lưu lượng khí nạp, tốc độ, nhiệt độ, vị trí bướm ga, oxygen) để tính lượng xăng và thời điểm phun. Ưu điểm phun xăng: hoà khí chính xác, tiết kiệm nhiên liệu, giảm khí thải.",
   r"<b>Động cơ diesel</b>: thùng nhiên liệu → bơm chuyển → lọc → <b>bơm cao áp</b> → <b>vòi phun</b> phun nhiên liệu áp suất cao, tơi sương vào buồng cháy cuối kì nén; hệ thống <i>common rail</i> dùng ống tích áp chung và vòi phun điều khiển điện tử. Không khí được lọc qua bầu lọc gió, có thể được tăng áp bằng turbo.",
  ], S(420, 160, fuel_fig(), cap="Sơ đồ hệ thống phun xăng điện tử"),
  [(r"Phân biệt hệ thống nhiên liệu xăng và diesel", r"Xăng: tạo hoà khí, đốt bằng bugi, phun áp suất thấp; diesel: phun nhiên liệu áp suất cao vào không khí nén nóng, tự cháy, cần bơm cao áp.",
    [(r"Vì sao động cơ diesel cần bơm cao áp còn động cơ phun xăng chỉ cần bơm áp suất thấp?", [
      r"Ở động cơ diesel, nhiên liệu phải phun vào buồng cháy cuối kì nén, khi áp suất khí trong xi lanh rất cao; nhiên liệu cần áp suất lớn hơn nhiều để phun vào và được xé tơi.",
      r"Ở động cơ phun xăng (phun trên đường ống nạp), xăng phun vào nơi có áp suất thấp nên chỉ cần áp suất khoảng vài bar.",
      r"Vậy động cơ diesel cần bơm cao áp để phun nhiên liệu tơi sương vào khí đã nén, còn động cơ xăng chỉ cần bơm áp suất thấp."])]),
  ]),
 U(r"Bài 20. Hệ thống bôi trơn", [
   r"<b>Nhiệm vụ</b>: đưa dầu bôi trơn tới các bề mặt ma sát (cổ trục, chốt khuỷu, xi lanh – pit-tông, trục cam…) để <b>giảm ma sát, giảm mài mòn</b>; đồng thời làm mát, tẩy rửa mạt kim loại, làm kín khe hở và chống gỉ.",
   r"<b>Phân loại</b>: bôi trơn bằng vung té (dầu được vung tung toé nhờ chi tiết quay), bôi trơn bằng pha dầu vào nhiên liệu (động cơ 2 kì cỡ nhỏ), <b>bôi trơn cưỡng bức</b> (dùng bơm đẩy dầu đi khắp nơi – phổ biến nhất).",
   r"<b>Hệ thống bôi trơn cưỡng bức</b>: cácte chứa dầu → bơm dầu (hút qua lưới lọc) → bầu lọc dầu → đường dầu chính → các đường dầu nhánh tới bề mặt ma sát → dầu chảy về cácte. <b>Van an toàn bơm dầu</b> mở khi áp suất quá cao, cho dầu quay về; <b>van khống chế két dầu</b> cho dầu qua két làm mát khi dầu quá nóng; đồng hồ (hoặc đèn) báo áp suất dầu.",
   r"Lưu ý sử dụng: kiểm tra mức dầu, thay dầu và lọc dầu định kì; đèn báo áp suất dầu sáng khi động cơ đang chạy là dấu hiệu nguy hiểm, phải dừng máy kiểm tra.",
  ], S(420, 156, lube_fig(), cap="Sơ đồ hệ thống bôi trơn cưỡng bức"),
  [(r"Giải thích hoạt động, xử lí sự cố bôi trơn", r"Lần theo đường đi của dầu: cácte → bơm → lọc → đường dầu chính → bề mặt ma sát → cácte; xét vai trò các van.",
    [(r"Nếu bầu lọc dầu bị tắc hoàn toàn thì dầu có còn tới các bề mặt ma sát không? Vì sao vẫn cần thay lọc định kì?", [
      r"Ở bầu lọc có van an toàn (van rẽ) mở khi lọc tắc, dầu đi tắt không qua lõi lọc tới đường dầu chính nên động cơ vẫn được bôi trơn.",
      r"Tuy nhiên dầu không được lọc, mạt kim loại và cặn bẩn sẽ theo dầu làm mòn nhanh các bề mặt ma sát.",
      r"Vậy dầu vẫn tới bề mặt ma sát nhờ van an toàn nhưng là dầu bẩn, nên phải thay lọc dầu định kì."])]),
  ]),
 U(r"Bài 21. Hệ thống làm mát", [
   r"<b>Nhiệm vụ</b>: giữ nhiệt độ các chi tiết của động cơ không quá nóng và cũng không quá nguội (nhiệt độ nước làm mát thường khoảng 80–90 °C). Quá nóng gây bó kẹt pit-tông, cháy dầu bôi trơn; quá nguội làm nhiên liệu cháy kém, tốn nhiên liệu, mài mòn tăng.",
   r"<b>Làm mát bằng nước tuần hoàn cưỡng bức</b>: bơm nước đẩy nước qua <b>áo nước</b> quanh xi lanh, nắp máy để nhận nhiệt → <b>van hằng nhiệt</b> → <b>két nước</b> (có quạt gió) toả nhiệt → bơm. Van hằng nhiệt tự động điều chỉnh: nước còn nguội ⇒ van đóng đường tới két, nước đi tắt về bơm (động cơ nhanh đạt nhiệt độ làm việc); nước nóng ⇒ van mở, nước qua két để làm mát.",
   r"<b>Làm mát bằng không khí</b>: thân xi lanh và nắp máy có các <b>cánh tản nhiệt</b> làm tăng diện tích toả nhiệt; dùng ở xe máy, máy nông nghiệp nhỏ; có thể dùng quạt gió cưỡng bức. Ưu điểm: đơn giản, gọn nhẹ; nhược điểm: làm mát kém đều, ồn.",
  ], S(420, 156, cool_fig(), cap="Sơ đồ hệ thống làm mát bằng nước tuần hoàn cưỡng bức"),
  [(r"Phân tích hoạt động của van hằng nhiệt", r"Xét nhiệt độ nước: thấp ⇒ nước không qua két; cao ⇒ nước qua két để làm mát.",
    [(r"Một ô tô bị tháo bỏ van hằng nhiệt (nước luôn qua két). Vào mùa đông, động cơ sẽ hoạt động thế nào?", [
      r"Không có van hằng nhiệt, nước luôn chảy qua két và được làm mát kể cả khi động cơ còn nguội.",
      r"Động cơ lâu đạt nhiệt độ làm việc, mùa đông có thể luôn ở trạng thái quá nguội.",
      r"Nhiên liệu cháy không hết, tốn nhiên liệu, tăng khí thải và mài mòn.",
      r"Vậy không nên tháo van hằng nhiệt; động cơ sẽ bị quá nguội, hiệu suất giảm."])]),
  ]),
 U(r"Bài 22. Hệ thống đánh lửa và hệ thống khởi động", [
   r"<b>Hệ thống đánh lửa</b> (chỉ có ở động cơ xăng) tạo tia lửa điện cao áp ở bugi để đốt cháy hoà khí <b>đúng thời điểm</b> (cuối kì nén, trước ĐCT một góc gọi là <b>góc đánh lửa sớm</b>). Hệ thống đánh lửa điện tử gồm: nguồn (ắc quy, máy phát), khoá điện, cảm biến, bộ điều khiển (ECU/IC), <b>bô bin</b> (biến áp nâng điện áp từ 12 V lên khoảng hàng chục kV), bugi.",
   r"<b>Hệ thống khởi động</b> làm quay trục khuỷu đến tốc độ đủ để động cơ tự nổ được. Các phương pháp: khởi động bằng tay (giật dây, đạp cần), bằng <b>động cơ điện</b> (phổ biến – máy khởi động lấy điện ắc quy, bánh răng khởi động ăn khớp với vành răng bánh đà), bằng khí nén, bằng động cơ phụ.",
   r"Lưu ý: sau khi động cơ đã nổ, bánh răng khởi động phải tách khỏi vành răng bánh đà (nhờ khớp một chiều, cơ cấu gài) để động cơ không kéo ngược máy khởi động quay quá nhanh gây hỏng; mỗi lần khởi động không nên quá khoảng 5–10 giây.",
  ], S(430, 104, ign_fig(), cap="Sơ đồ khối hệ thống đánh lửa điện tử"),
  [(r"Phân tích hệ thống đánh lửa – khởi động", r"Đánh lửa: nguồn → điều khiển → bô bin → bugi; chỉ động cơ xăng có. Khởi động: nguồn → máy khởi động → bánh đà → trục khuỷu.",
    [(r"Vì sao động cơ diesel không có hệ thống đánh lửa nhưng vẫn cần hệ thống khởi động?", [
      r"Động cơ diesel có tỉ số nén cao, không khí bị nén nóng làm nhiên liệu phun vào tự bốc cháy ⇒ không cần bugi, không cần hệ thống đánh lửa.",
      r"Nhưng lúc đầu trục khuỷu đứng yên, phải có lực bên ngoài làm pit-tông chuyển động để nạp và nén khí.",
      r"Vậy động cơ diesel không cần hệ thống đánh lửa nhưng vẫn cần hệ thống khởi động để quay trục khuỷu lúc ban đầu."])]),
  ]),
 ]),
# ===================== CHƯƠNG VII =====================
CH(r"Chương VII. Ô tô", [
  r"Khái quát về ô tô: công dụng, phân loại, cấu tạo chung (động cơ, gầm, thân vỏ, trang bị điện).",
  r"Hệ thống truyền lực, bánh xe và hệ thống treo, hệ thống phanh, hệ thống lái; sử dụng ô tô an toàn, bảo vệ môi trường.",
 ], [
 U(r"Bài 23. Khái quát về ô tô", [
   r"<b>Ô tô</b> là phương tiện giao thông đường bộ tự hành, có từ 4 bánh trở lên, dùng để chở người, hàng hoá hoặc làm nhiệm vụ đặc biệt. <b>Phân loại</b>: theo công dụng (xe con, xe khách, xe tải, xe chuyên dùng: cứu thương, cứu hoả); theo nguồn động lực (động cơ đốt trong, điện, hybrid); theo cầu chủ động (một cầu chủ động, hai cầu chủ động 4WD).",
   r"<b>Cấu tạo chung</b>: <b>động cơ</b> – nguồn động lực; <b>gầm ô tô</b> gồm hệ thống truyền lực, bánh xe và hệ thống treo, hệ thống phanh, hệ thống lái, khung xe; <b>thân vỏ</b> – khoang lái, khoang hành khách, khoang hành lí; <b>hệ thống điện và trang bị điện</b> – ắc quy, máy phát, đèn, còi, điều hoà, các hệ thống điều khiển điện tử.",
   r"<b>Sử dụng ô tô an toàn và bảo vệ môi trường</b>: tuân thủ luật giao thông, thắt dây an toàn, không lái xe khi đã uống rượu bia; bảo dưỡng định kì (dầu máy, lốp, phanh, đèn); kiểm định khí thải; lái xe tiết kiệm nhiên liệu (tăng tốc đều, không để máy nổ khi dừng lâu); xu hướng xe điện giảm khí thải tại nơi sử dụng.",
  ], S(400, 172, car_fig(), cap="Cấu tạo chung của ô tô"),
  [(r"Phân loại và nêu cấu tạo chung ô tô", r"Xác định công dụng, nguồn động lực, số cầu chủ động; nhóm các bộ phận vào: động cơ – gầm – thân vỏ – điện.",
    [(r"Xếp các bộ phận sau vào nhóm cấu tạo của ô tô: hộp số, đèn pha, vô lăng, giảm xóc, ắc quy, cửa xe, bàn đạp phanh.", [
      r"Thuộc gầm ô tô: hộp số (truyền lực), vô lăng (hệ thống lái), giảm xóc (hệ thống treo), bàn đạp phanh (hệ thống phanh).",
      r"Thuộc trang bị điện: đèn pha, ắc quy.",
      r"Thuộc thân vỏ: cửa xe.",
      r"Vậy gầm: hộp số, vô lăng, giảm xóc, bàn đạp phanh; điện: đèn pha, ắc quy; thân vỏ: cửa xe."])]),
  ]),
 U(r"Bài 24. Hệ thống truyền lực", [
   r"<b>Nhiệm vụ</b>: truyền và biến đổi mô men, tốc độ từ động cơ tới các bánh xe chủ động; thay đổi chiều chuyển động (lùi); ngắt truyền lực khi cần. Sơ đồ (xe dẫn động cầu sau): động cơ → <b>ly hợp</b> → <b>hộp số</b> → <b>truyền động các đăng</b> → <b>truyền lực chính và bộ vi sai</b> → <b>bán trục</b> → bánh xe chủ động.",
   r"<b>Ly hợp</b>: nối, ngắt truyền động từ động cơ tới hộp số khi khởi hành, chuyển số; ly hợp ma sát dùng đĩa ma sát ép giữa bánh đà và đĩa ép bằng lò xo. <b>Hộp số</b>: thay đổi tỉ số truyền để thay đổi lực kéo và tốc độ, có số lùi và số 0 (số trung gian); hộp số cơ khí (số sàn) hoặc tự động. Tỉ số truyền $i = \dfrac{n_1}{n_2} = \dfrac{Z_2}{Z_1}$ (chỉ số 1: bánh răng dẫn, 2: bánh răng bị dẫn); $i > 1$ giảm tốc, tăng mô men.",
   r"<b>Truyền động các đăng</b>: truyền mô men giữa các trục không thẳng hàng, có góc thay đổi. <b>Truyền lực chính</b>: giảm tốc, tăng mô men một lần nữa và đổi hướng truyền 90°. <b>Bộ vi sai</b>: cho phép hai bánh xe chủ động quay với tốc độ khác nhau khi xe quay vòng (bánh ngoài quay nhanh hơn bánh trong); với vi sai đối xứng $n_{\text{trái}} + n_{\text{phải}} = 2 n_0$ ($n_0$: tốc độ vỏ vi sai).",
   r"Tỉ số truyền chung của hệ thống: $i = i_{hs} \cdot i_0$ ($i_{hs}$: tỉ số truyền hộp số, $i_0$: tỉ số truyền lực chính); tốc độ bánh xe $n_{bx} = \dfrac{n_{\text{đc}}}{i_{hs} \cdot i_0}$ (khi đi thẳng).",
  ], S(430, 162, trans_fig(), cap="Sơ đồ hệ thống truyền lực của ô tô"),
  [(r"Tính tốc độ bánh xe, tỉ số truyền", r"$n_{bx} = \dfrac{n_{\text{đc}}}{i_{hs} \cdot i_0}$; vận tốc xe $v = \pi d \cdot n_{bx}$ ($d$: đường kính bánh xe); vi sai: $n_1 + n_2 = 2n_0$.",
    [(r"Động cơ quay 3000 vòng/phút, xe đang ở số có $i_{hs} = 1$, truyền lực chính $i_0 = 4$, đường kính bánh xe 0,6 m. Tính tốc độ quay bánh xe và vận tốc xe (km/h) khi đi thẳng.", [
      r"$n_{bx} = \dfrac{3000}{1 \cdot 4} = 750$ vòng/phút.",
      r"Mỗi vòng xe đi $\pi d = 3{,}14 \cdot 0{,}6 = 1{,}884$ m ⇒ $v = 1{,}884 \cdot 750 = 1413$ m/phút.",
      r"$v = 1413 \cdot 60 : 1000 \approx 84{,}8$ km/h.",
      r"Vậy bánh xe quay 750 vòng/phút, xe chạy khoảng 84,8 km/h."]),
     (r"Khi xe quay vòng, vỏ vi sai quay 500 vòng/phút, bánh xe phía ngoài quay 550 vòng/phút. Bánh phía trong quay bao nhiêu?", [
      r"Vi sai đối xứng: $n_{\text{ngoài}} + n_{\text{trong}} = 2n_0 = 1000$ vòng/phút.",
      r"$n_{\text{trong}} = 1000 - 550 = 450$ vòng/phút.",
      r"Vậy bánh phía trong quay 450 vòng/phút."])]),
  ]),
 U(r"Bài 25. Bánh xe và hệ thống treo", [
   r"<b>Bánh xe</b> đỡ toàn bộ khối lượng xe, truyền lực kéo, lực phanh xuống mặt đường và giảm chấn động nhờ lốp đàn hồi. Cấu tạo: lốp (có săm hoặc không săm), vành (mâm), moay ơ. Kí hiệu lốp ví dụ <b>205/55 R16</b>: bề rộng lốp 205 mm, chiều cao thành lốp bằng 55% bề rộng, R – lốp bố tròn (radial), lắp vành đường kính 16 inch.",
   r"<b>Hệ thống treo</b> nối đàn hồi giữa khung (thân) xe và bánh xe, giảm và dập tắt dao động khi xe chạy trên đường không bằng phẳng, giúp xe êm dịu, ổn định. Gồm ba bộ phận: <b>bộ phận đàn hồi</b> (lò xo trụ, nhíp lá, thanh xoắn, túi khí) – giảm va đập; <b>bộ phận giảm chấn</b> (giảm xóc thuỷ lực) – dập tắt nhanh dao động; <b>bộ phận dẫn hướng</b> (các đòn, thanh) – giữ đúng quỹ đạo chuyển động của bánh xe.",
   r"Phân loại: <b>hệ thống treo phụ thuộc</b> (hai bánh trên cùng một dầm cầu, dao động bánh này ảnh hưởng bánh kia; bền, đơn giản – xe tải) và <b>hệ thống treo độc lập</b> (mỗi bánh treo riêng, êm hơn – xe con).",
  ], S(400, 196, susp_fig(), cap="Các bộ phận của hệ thống treo"),
  [(r"Đọc kí hiệu lốp", r"Dạng $A/B\ \mathrm{R}D$: $A$ – bề rộng (mm); $B$ – tỉ lệ chiều cao/bề rộng (%); R – lốp radial; $D$ – đường kính vành (inch, 1 inch = 25,4 mm).",
    [(r"Lốp có kí hiệu 205/55 R16. Tính chiều cao thành lốp và đường kính ngoài của bánh xe.", [
      r"Chiều cao thành lốp: $205 \cdot 55\% = 112{,}75$ mm.",
      r"Đường kính vành: $16 \cdot 25{,}4 = 406{,}4$ mm.",
      r"Đường kính ngoài: $406{,}4 + 2 \cdot 112{,}75 = 631{,}9$ mm.",
      r"Vậy thành lốp cao khoảng 112,75 mm, đường kính ngoài bánh xe khoảng 632 mm."])]),
   (r"Nêu nhiệm vụ các bộ phận hệ thống treo", r"Đàn hồi – hấp thụ va đập; giảm chấn – dập tắt dao động; dẫn hướng – giữ quỹ đạo bánh xe.",
    [(r"Một xe có giảm xóc bị chảy hết dầu. Khi qua ổ gà xe sẽ thế nào?", [
      r"Lò xo vẫn hấp thụ va đập nhưng giảm xóc không còn dập tắt dao động.",
      r"Thân xe nhún lên xuống nhiều lần, bánh xe dễ nảy khỏi mặt đường, giảm bám đường.",
      r"Vậy xe bị dao động kéo dài, kém êm và kém an toàn (phanh, lái kém hiệu quả), cần thay giảm xóc."])]),
  ]),
 U(r"Bài 26. Hệ thống phanh", [
   r"<b>Nhiệm vụ</b>: giảm tốc độ, dừng hẳn xe và giữ xe đứng yên trên dốc. Gồm <b>phanh chính</b> (phanh chân) và <b>phanh dừng</b> (phanh tay). Cơ cấu phanh có hai loại: <b>phanh tang trống</b> (guốc phanh có má phanh ép vào mặt trong tang trống) và <b>phanh đĩa</b> (má phanh kẹp hai mặt đĩa phanh quay cùng bánh xe; toả nhiệt tốt, hiệu quả hơn).",
   r"<b>Phanh dẫn động thuỷ lực</b> (xe con): đạp bàn đạp → pit-tông xi lanh chính tạo áp suất dầu → dầu truyền theo đường ống tới các xi lanh bánh xe → pit-tông đẩy má phanh ép vào tang trống/đĩa → lực ma sát làm bánh xe chậm lại. Theo định luật Pascal, áp suất truyền nguyên vẹn: $p = \dfrac{F_1}{A_1} = \dfrac{F_2}{A_2}$ nên $F_2 = F_1 \dfrac{A_2}{A_1}$. Có bộ trợ lực chân không giúp giảm lực đạp. <b>Phanh khí nén</b> dùng ở xe tải lớn, xe khách.",
   r"<b>Hệ thống chống bó cứng phanh (ABS)</b>: cảm biến tốc độ bánh xe báo về bộ điều khiển; khi bánh sắp bị bó cứng, bộ điều khiển giảm rồi tăng áp suất phanh liên tục giúp bánh vẫn lăn, xe không bị trượt, người lái vẫn điều khiển được hướng.",
  ], S(430, 100, brake_fig(), cap="Sơ đồ hệ thống phanh dẫn động thuỷ lực"),
  [(r"Tính lực phanh thuỷ lực", r"$F_2 = F_1 \dfrac{A_2}{A_1} = F_1 \left(\dfrac{d_2}{d_1}\right)^2$ với $d$ là đường kính pit-tông.",
    [(r"Pit-tông xi lanh chính đường kính 20 mm chịu lực 400 N. Pit-tông xi lanh bánh xe đường kính 40 mm. Tính áp suất dầu và lực ép lên má phanh.", [
      r"$A_1 = \dfrac{3{,}14 \cdot 20^2}{4} = 314$ mm²; $p = \dfrac{400}{314} \approx 1{,}27$ N/mm² ($\approx 1{,}27$ MPa).",
      r"$F_2 = F_1 \left(\dfrac{d_2}{d_1}\right)^2 = 400 \cdot \left(\dfrac{40}{20}\right)^2 = 1600$ N.",
      r"Vậy áp suất dầu khoảng 1,27 MPa và lực ép lên má phanh là 1600 N (gấp 4 lần lực ban đầu)."])]),
   (r"Giải thích tác dụng của ABS", r"So sánh khi bánh bị bó cứng (trượt lết, mất lái) và khi có ABS (bánh vẫn lăn, giữ được lái).",
    [(r"Vì sao xe có ABS vẫn đánh lái tránh chướng ngại vật được khi phanh gấp trên đường trơn?", [
      r"Không có ABS, bánh xe bị bó cứng, trượt lết trên đường; bánh trượt không tạo được lực ngang nên quay vô lăng xe vẫn lao thẳng.",
      r"ABS liên tục điều chỉnh áp suất phanh để bánh xe không bị bó cứng mà vẫn lăn có trượt nhỏ.",
      r"Vậy nhờ ABS bánh xe vẫn bám đường và đổi hướng được, người lái có thể đánh lái tránh chướng ngại vật."])]),
  ]),
 U(r"Bài 27. Hệ thống lái", [
   r"<b>Nhiệm vụ</b>: thay đổi và giữ đúng hướng chuyển động của ô tô theo ý muốn người lái. Gồm: <b>vô lăng</b> (vành lái), <b>trục lái</b>, <b>cơ cấu lái</b> (biến chuyển động quay của vô lăng thành chuyển động của các đòn dẫn động, đồng thời tăng lực – loại bánh răng – thanh răng, trục vít – con lăn…), <b>dẫn động lái</b> (các đòn, thanh kéo, khớp cầu) và các <b>bánh xe dẫn hướng</b>.",
   r"<b>Nguyên lí</b>: người lái quay vô lăng → trục lái quay bánh răng → thanh răng chuyển động ngang → các thanh kéo, đòn quay làm bánh xe dẫn hướng quay quanh trụ đứng → xe đổi hướng. Khi quay vòng, bánh dẫn hướng phía trong quay một góc lớn hơn bánh phía ngoài (nhờ hình thang lái) để các bánh lăn không trượt.",
   r"<b>Trợ lực lái</b> (thuỷ lực hoặc điện – EPS) giúp giảm lực quay vô lăng, đặc biệt khi xe đứng yên hoặc chạy chậm. Yêu cầu của hệ thống lái: quay vòng ngoặt, nhẹ nhàng, chính xác, ổn định, tự trả lái về vị trí đi thẳng.",
  ], S(436, 100, steer_fig(), cap="Sơ đồ khối hệ thống lái"),
  [(r"Mô tả đường truyền chuyển động trong hệ thống lái", r"Nêu lần lượt: vô lăng → trục lái → cơ cấu lái → dẫn động lái → bánh xe dẫn hướng; tỉ số truyền cơ cấu lái $i = \dfrac{\text{góc quay vô lăng}}{\text{góc quay bánh xe}}$.",
    [(r"Cơ cấu lái của một xe có tỉ số truyền 16. Muốn bánh xe dẫn hướng quay 30° thì người lái phải quay vô lăng bao nhiêu? Vì sao tỉ số truyền lớn giúp lái nhẹ?", [
      r"Góc quay vô lăng $= 16 \cdot 30^\circ = 480^\circ$ (khoảng 1,33 vòng).",
      r"Tỉ số truyền lớn: góc quay vô lăng lớn nhưng lực tác dụng lên vô lăng được khuếch đại khoảng 16 lần (bỏ qua ma sát) khi tới bánh xe.",
      r"Vậy phải quay vô lăng 480°; tỉ số truyền lớn giúp lái nhẹ nhưng phải quay nhiều vòng hơn."])]),
  ]),
 ]),
]
G = {"11": G11}
