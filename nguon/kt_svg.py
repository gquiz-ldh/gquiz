# Bộ vẽ hình SVG cho sổ tay kiến thức (màu theo theme qua class CSS .kt-fig)
import math

def f(v): return ("%.1f" % v).rstrip("0").rstrip(".")

def S(w, h, *body, cap=""):
    return '<svg class="kt-fig" viewBox="0 0 %s %s" role="img" aria-label="%s">%s</svg>' % (w, h, cap.replace('"', "'"), "".join(body))

def L(x1, y1, x2, y2, c="s"): return '<line class="%s" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (c, f(x1), f(y1), f(x2), f(y2))
def P(pts, c="s", close=True):
    d = "M" + " L".join("%s %s" % (f(x), f(y)) for x, y in pts) + (" Z" if close else "")
    return '<path class="%s" d="%s"/>' % (c, d)
def C(cx, cy, r, c="s"): return '<circle class="%s" cx="%s" cy="%s" r="%s"/>' % (c, f(cx), f(cy), f(r))
def E(cx, cy, rx, ry, c="s"): return '<ellipse class="%s" cx="%s" cy="%s" rx="%s" ry="%s"/>' % (c, f(cx), f(cy), f(rx), f(ry))
def R(x, y, w, h, c="s", rx=0): return '<rect class="%s" x="%s" y="%s" width="%s" height="%s" rx="%s"/>' % (c, f(x), f(y), f(w), f(h), rx)
import html as _h
TEXMAP = {}
def T(x, y, t, c="t", a="middle"):
    # nhãn bắt đầu và kết thúc bằng $ (hoặc có trong TEXMAP) là công thức: kt_tex.js đổi thành công thức MathJax
    tex = t[1:-1] if len(t) > 2 and t[0] == "$" and t[-1] == "$" else TEXMAP.get(t)
    if tex is not None:
        return '<text class="%s kt-tx" x="%s" y="%s" text-anchor="%s" data-tex="%s">%s</text>' % (c, f(x), f(y), a, _h.escape(tex), _h.escape(tex))
    return '<text class="%s" x="%s" y="%s" text-anchor="%s">%s</text>' % (c, f(x), f(y), a, t)
def D(x, y, c="dot"): return C(x, y, 3.2, c)
def Ar(x1, y1, x2, y2, c="s a"):
    a = math.atan2(y2 - y1, x2 - x1); h = 9
    p1 = (x2 - h * math.cos(a - 0.4), y2 - h * math.sin(a - 0.4)); p2 = (x2 - h * math.cos(a + 0.4), y2 - h * math.sin(a + 0.4))
    cc = c.split()[-1] if len(c.split()) > 1 else ""
    return L(x1, y1, x2, y2, c) + P([(x2, y2), p1, p2], "fa " + cc)
def arc(cx, cy, r, a1, a2, c="s a"):  # góc theo độ, chiều toán học (y lên)
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    x2, y2 = cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2))
    large = 1 if (a2 - a1) % 360 > 180 else 0
    return '<path class="%s" d="M%s %s A%s %s 0 %d 0 %s %s"/>' % (c, f(x1), f(y1), f(r), f(r), large, f(x2), f(y2))
def sq(x, y, ux, uy, s=10):  # ký hiệu góc vuông tại (x,y), hai hướng đơn vị ux, uy
    return P([(x + ux[0] * s, y + ux[1] * s), (x + ux[0] * s + uy[0] * s, y + ux[1] * s + uy[1] * s), (x + uy[0] * s, y + uy[1] * s)], "s thin", False)
def tick(x1, y1, x2, y2, n=1, c="s a"):  # dấu bằng nhau trên đoạn
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; a = math.atan2(y2 - y1, x2 - x1); nx, ny = -math.sin(a), math.cos(a); out = ""
    for i in range(n):
        o = (i - (n - 1) / 2) * 5; cx, cy = mx + o * math.cos(a), my + o * math.sin(a)
        out += L(cx - nx * 6, cy - ny * 6, cx + nx * 6, cy + ny * 6, c)
    return out

class Ax:
    """Hệ trục: gốc (ox,oy) pixel, đơn vị sx,sy pixel; vẽ trong [x0,x1]x[y0,y1] đơn vị."""
    def __init__(s, ox, oy, sx, sy, x0, x1, y0, y1): s.ox, s.oy, s.sx, s.sy, s.x0, s.x1, s.y0, s.y1 = ox, oy, sx, sy, x0, x1, y0, y1
    def X(s, x): return s.ox + x * s.sx
    def Y(s, y): return s.oy - y * s.sy
    def axes(s, lx="x", ly="y", ticks=True):
        out = Ar(s.X(s.x0), s.oy, s.X(s.x1) + 8, s.oy, "s ax") + Ar(s.ox, s.Y(s.y0), s.ox, s.Y(s.y1) - 8, "s ax")
        out += T(s.X(s.x1) + 6, s.oy + 16, lx, "t it") + T(s.ox - 10, s.Y(s.y1) - 4, ly, "t it") + T(s.ox - 9, s.oy + 15, "O", "t sm")
        if ticks:
            for i in range(math.ceil(s.x0), int(s.x1) + 1):
                if i: out += L(s.X(i), s.oy - 3, s.X(i), s.oy + 3, "s thin")
            for i in range(math.ceil(s.y0), int(s.y1) + 1):
                if i: out += L(s.ox - 3, s.Y(i), s.ox + 3, s.Y(i), "s thin")
        return out
    def plot(s, fn, a, b, c="s a w", n=120):
        pts, segs = [], []
        for i in range(n + 1):
            x = a + (b - a) * i / n
            try: y = fn(x)
            except Exception: y = None
            if y is None or y != y or abs(y) > 1e6 or y < s.y0 - 0.5 or y > s.y1 + 0.5:
                if len(pts) > 1: segs.append(pts)
                pts = []; continue
            pts.append((s.X(x), s.Y(y)))
        if len(pts) > 1: segs.append(pts)
        return "".join(P(p, c, False) for p in segs)
    def pt(s, x, y, lab="", dx=8, dy=-6, c="dot"):
        return D(s.X(x), s.Y(y), c) + (T(s.X(x) + dx, s.Y(y) + dy, lab, "t sm", "start") if lab else "")
    def dash(s, x, y):
        return L(s.X(x), s.Y(y), s.X(x), s.oy, "s d") + L(s.X(x), s.Y(y), s.ox, s.Y(y), "s d")

def iso(x, y, z, ox=0, oy=0, k=1):
    """Phép chiếu xiên kiểu sách giáo khoa: trục x sang phải, y vào trong (chéo), z lên."""
    return (ox + k * (x + 0.5 * y * 0.7), oy - k * (z + 0.5 * y * 0.7))

def solid(V, edges, hidden=(), ox=0, oy=0, k=1, labels=None, c="s"):
    pts = [iso(*v, ox=ox, oy=oy, k=k) for v in V]; out = ""
    for i, j in edges: out += L(*pts[i], *pts[j], "s d" if (i, j) in hidden or (j, i) in hidden else c)
    if labels:
        for i, (lab, dx, dy) in labels.items(): out += T(pts[i][0] + dx, pts[i][1] + dy, lab, "t it")
    return out, pts

def numline(x0, y, x1, a, b, step=1, unit=None, marks=(), lab=True):
    unit = unit or (x1 - x0) / (b - a); out = Ar(x0 - 6, y, x1 + 10, y, "s")
    v = a
    while v <= b + 1e-9:
        X = x0 + (v - a) * unit; out += L(X, y - 5, X, y + 5, "s thin")
        if lab: out += T(X, y + 20, ("%g" % v).replace("-", "−"), "t sm")
        v += step
    for (val, txt) in marks: X = x0 + (val - a) * unit; out += D(X, y, "dot a") + T(X, y - 12, txt, "t sm a")
    return out

try:
    from kt_texmap import TEXMAP as _TM
    TEXMAP.update(_TM)
except ImportError: pass
