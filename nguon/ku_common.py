# Cấu trúc bài học trong sổ tay: U(tên bài, [lý thuyết], hình, [(dạng, phương pháp, [(đề, lời giải), ...]), ...])
from kt_svg import *
import math

def U(t, k, f, d):
    return {"t": t, "k": k, "f": f, "d": [{"t": a, "m": b, "v": [list(x) for x in c]} for (a, b, c) in d]}

def bars(x0, y0, w, h, vals, labels, vmax=None, c="s f1", gap=10, show=True):
    """Biểu đồ cột đơn giản: gốc trái dưới (x0,y0)."""
    vmax = vmax or max(vals); n = len(vals); bw = (w - gap * (n + 1)) / n; out = L(x0, y0, x0 + w, y0, "s") + L(x0, y0, x0, y0 - h - 6, "s")
    for i, (v, lab) in enumerate(zip(vals, labels)):
        x = x0 + gap + i * (bw + gap); bh = h * v / vmax
        out += R(x, y0 - bh, bw, bh, c) + T(x + bw / 2, y0 + 15, lab, "t sm")
        if show: out += T(x + bw / 2, y0 - bh - 4, ("%g" % v).replace(".", ","), "t sm a")
    return out

def table(x0, y0, rows, cw, rh=24, head=True):
    """Bảng: rows là list các hàng (list chuỗi); cw là list độ rộng cột."""
    out = ""
    for r, row in enumerate(rows):
        x = x0
        for c, cell in enumerate(row):
            out += R(x, y0 + r * rh, cw[c], rh, "s thin" + (" f1" if head and r == 0 else "")) + T(x + cw[c] / 2, y0 + r * rh + rh * 0.68, cell, "t sm" + (" b" if head and r == 0 else ""))
            x += cw[c]
    return out

def tri(A, B, Cc, names=("A", "B", "C"), off=((0, -8), (-10, 14), (10, 14)), c="s f1"):
    out = P([A, B, Cc], c)
    for p, n, (dx, dy) in zip((A, B, Cc), names, off): out += T(p[0] + dx, p[1] + dy, n, "t it")
    return out

def lab(p, n, dx=0, dy=-8, c="t it"): return T(p[0] + dx, p[1] + dy, n, c)
