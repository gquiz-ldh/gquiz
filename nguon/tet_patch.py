# v113: đổi giao diện Giáng sinh thành giao diện Tết (đỏ – vàng, hoa mai/đào rơi, đèn lồng, câu chúc Xuân Đinh Mùi 2027)
import sys, re
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "tet-petal" in s: sys.exit("tet: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("tet: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

# --- bảng màu ---
a = s.index(":root.xmas {"); b = s.index("#xmas-snow {", a)
s = s[:a] + r''':root.xmas {
  --paper: #fff8ee; --grid: #fbe3c8; --line: #f2dcc4;
  --accent: #c8102e; --accent-soft: #ffe9e4; --accent-deep: #8f0b20; --on-accent: #ffffff;
  --sun: #f2b705; --coral: #e63946; --mint: #2e8b57; --sky: #2a9d8f; --grape: #b5179e; --pink: #f06292;
  --blob1: rgba(200, 16, 46, 0.13); --blob2: rgba(242, 183, 5, 0.18); --blob3: rgba(240, 98, 146, 0.13); --dot: rgba(200, 16, 46, 0.09);
  --lift: #f1d6bd; --xg: #a86f00; --xr: #c8102e; --xgold: #f2b705; --xgd: #6e4900;
}
:root.xmas[data-gq="dark"] {
  --paper: #23090d; --grid: #3a1218; --card: #2c0e13; --ink: #fff6e8; --muted: #e3c3a6; --line: #4f1f26;
  --accent: #ff4d5e; --accent-soft: #4a1720; --accent-deep: #b3192c; --on-accent: #ffffff;
  --sun: #ffcf33; --coral: #ff6b6b; --mint: #3ddc84; --sky: #4fd1c5; --grape: #e879f9; --pink: #ff8fab;
  --blob1: rgba(255, 77, 94, 0.10); --blob2: rgba(255, 207, 51, 0.09); --blob3: rgba(255, 143, 171, 0.08); --dot: rgba(255, 220, 150, 0.07);
  --lift: #120306; --xg: #c98a00; --xr: #ff4d5e; --xgold: #ffcf33; --xgd: #6e4900;
}
''' + s[b:]
rep("html.xmas nav.tabs .tab:nth-child(even)[aria-selected=\"true\"] { background: var(--xg) !important; box-shadow: 0 3px 0 #145a31; }",
    "html.xmas nav.tabs .tab:nth-child(even)[aria-selected=\"true\"] { background: var(--xg) !important; box-shadow: 0 3px 0 var(--xgd); }")
rep('html.xmas .tab[aria-selected="true"]::after { content: " ❄"; font-size: .85em; }', 'html.xmas .tab[aria-selected="true"]::after { content: " 🌸"; font-size: .85em; }')
rep("html.xmas .sheet { background-image: repeating-linear-gradient(-45deg, var(--xr) 0 12px, #ffffff 12px 24px, var(--xg) 24px 36px, #ffffff 36px 48px);",
    "html.xmas .sheet { background-image: repeating-linear-gradient(90deg, var(--xr) 0 18px, var(--xgold) 18px 24px);")
rep("html.xmas[data-gq=\"dark\"] .sheet { background-image: repeating-linear-gradient(-45deg, var(--xr) 0 12px, #e8f5ef 12px 24px, var(--xg) 24px 36px, #e8f5ef 36px 48px); }",
    "html.xmas[data-gq=\"dark\"] .sheet { background-image: repeating-linear-gradient(90deg, var(--xr) 0 18px, var(--xgold) 18px 24px); }")
rep("0 10px 22px -8px rgba(214, 40, 57, 0.6)", "0 10px 22px -8px rgba(200, 16, 46, 0.6)")
rep('.xmas-btn[aria-pressed="true"] { background: var(--xg, #1f7a45);', '.xmas-btn[aria-pressed="true"] { background: var(--xr, #c8102e);')
# chữ GQUIZ: đỏ – vàng
rep("html.xmas h1 { background: linear-gradient(90deg, var(--xr) 0 22%, var(--xgold) 38%, var(--xg) 60%, var(--xr) 88%);",
    "html.xmas h1 { background: linear-gradient(90deg, var(--xr) 0 30%, var(--xgold) 50%, var(--xr) 72%);")
# đèn nháy → dây đèn lồng đỏ đung đưa
rep(".xmas-lights { display: none; position: relative; height: 26px; margin: -10px -6px 8px; overflow: hidden; }",
    ".xmas-lights { display: none; position: relative; height: 40px; margin: -10px -6px 6px; overflow: hidden; }")
rep(".xmas-lights::before { content: \"\"; position: absolute; left: 0; right: 0; top: -14px; height: 22px; border-bottom: 2px solid var(--xg); border-radius: 0 0 50% 50% / 0 0 100% 100%; opacity: .7; }",
    ".xmas-lights::before { content: \"\"; position: absolute; left: 0; right: 0; top: -14px; height: 22px; border-bottom: 2px solid var(--xgold); border-radius: 0 0 50% 50% / 0 0 100% 100%; opacity: .9; }")
i0 = s.index(".xmas-lights i {"); i1 = s.index("\n", s.index("@keyframes xmasBlink", i0))
s = s[:i0] + r'''.xmas-lights i { position: absolute; top: 4px; width: 14px; height: 17px; border-radius: 45%; background: radial-gradient(circle at 50% 40%, #ff5a4a, var(--c) 70%); box-shadow: 0 0 10px 1px rgba(255, 120, 60, .55); transform-origin: 50% -4px; animation: tetSwing 2.6s infinite ease-in-out; animation-delay: var(--d); }
.xmas-lights i::before { content: ""; position: absolute; left: 3px; right: 3px; top: -3px; height: 3px; border-radius: 1px; background: var(--xgold); box-shadow: 0 19px 0 var(--xgold); }
.xmas-lights i::after { content: ""; position: absolute; left: 6px; top: 19px; width: 2px; height: 8px; background: var(--xgold); border-radius: 1px; }
.xmas-lights i.tet-hoa { width: 12px; height: 12px; top: 6px; border-radius: 0; background: none; box-shadow: none; animation: none; font-size: 13px; line-height: 12px; }
.xmas-lights i.tet-hoa::before, .xmas-lights i.tet-hoa::after { display: none; }
@keyframes tetSwing { 0%, 100% { transform: rotate(-7deg); } 50% { transform: rotate(7deg); } }''' + s[i1:]
rep("@media (prefers-reduced-motion: reduce) { .xmas-lights i { animation: none; } }", "@media (prefers-reduced-motion: reduce) { .xmas-lights i { animation: none; } }\n.tet-petal{}")
LANT = '<div class="xmas-lights" aria-hidden="true">' + "".join(
    ('<i class="tet-hoa" style="left:%.1f%%">%s</i>' % (2 + i * 4.8, "🌼" if i % 4 == 1 else "🌸") if i % 2 else
     '<i style="left:%.1f%%;--c:%s;--d:%.1fs"></i>' % (2 + i * 4.8, "#d0141f" if i % 4 == 0 else "#e8241a", (i % 3) * 0.5)) for i in range(21)) + '</div>'
s, n = re.subn(r'<div class="xmas-lights" aria-hidden="true">.*?</div>', LANT, s, count=1)
if n != 1: sys.exit("tet: lights not found")
# mũ Noel → đèn lồng treo cạnh logo
h0 = s.index('<svg class="xmas-hat"'); h1 = s.index("</svg>", h0) + 6
s = s[:h0] + ('<svg class="xmas-hat" viewBox="0 0 64 52" aria-hidden="true"><line x1="32" y1="0" x2="32" y2="8" stroke="#a86f00" stroke-width="2"/>'
     '<rect x="24" y="7" width="16" height="5" rx="2" fill="#f2b705"/><ellipse cx="32" cy="25" rx="17" ry="14" fill="#c8102e"/>'
     '<path d="M22 14 Q32 25 22 36 M42 14 Q32 25 42 36 M32 11 V39" stroke="#8f0b20" stroke-width="1.4" fill="none"/>'
     '<text x="32" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#ffd23f" font-family="serif">福</text>'
     '<rect x="24" y="37" width="16" height="5" rx="2" fill="#f2b705"/><path d="M29 42 h6 l1 9 h-8z" fill="#f2b705"/></svg>') + s[h1:]
rep(".xmas-hat { display: none; position: absolute; left: -12px; top: -24px; width: 62px; height: 50px; pointer-events: none; transform: rotate(-22deg);",
    ".xmas-hat { display: none; position: absolute; left: -18px; top: -14px; width: 44px; height: 48px; pointer-events: none; transform-origin: 50% 0; animation: tetSwing 3s infinite ease-in-out;")
rep("@media (max-width: 560px) { .xmas-hat { width: 50px; height: 40px; left: -10px; top: -20px; }", "@media (max-width: 560px) { .xmas-hat { width: 36px; height: 40px; left: -14px; top: -12px; }")
# chữ, nút, góc màn hình
rep('<p class="xmas-hi">🎅 Merry Christmas! <b>Giáng sinh an lành</b> và học thật vui nhé ❄️</p>',
    '<p class="xmas-hi">🧧 Chúc mừng năm mới! <b>Xuân Đinh Mùi 2027</b> – học giỏi, chăm ngoan, vạn sự như ý 🌸</p>')
rep('title="Bật/tắt giao diện Giáng sinh">🎄 Noel</button>', 'title="Bật/tắt giao diện Tết">🧧 Tết</button>')
rep('<div class="xmas-corner" aria-hidden="true">🎄</div>', '<div class="xmas-corner" aria-hidden="true">🧧</div>')
rep('b.textContent = on ? "🎄 Noel" : "🎄 Noel: tắt";', 'b.textContent = on ? "🧧 Tết" : "🧧 Tết: tắt";')
rep('localStorage.setItem("gquiz-xmas", on ? "1" : "0")', 'localStorage.setItem("gquiz-tet", on ? "1" : "0")')
rep('setXmas(localStorage.getItem("gquiz-xmas") !== "0")', 'setXmas(localStorage.getItem("gquiz-tet") !== "0")')
rep('tc.setAttribute("content", on ? "#d62839" : "#7b4fd6")', 'tc.setAttribute("content", on ? "#c8102e" : "#7b4fd6")')
rep("/* ---- Giáng sinh: bật mặc định, tuyết rơi nhẹ phía sau nội dung ---- */", "/* ---- Tết: bật mặc định, cánh hoa mai, hoa đào rơi nhẹ phía sau nội dung ---- */")
# tuyết → hoa mai (vàng), hoa đào (hồng) xoay nhẹ
rep("const n = Math.round(Math.min(90, W * H / 14000));", "const n = Math.round(Math.min(34, W * H / 30000));")
rep("function mk(any) { return { x: Math.random() * W, y: any ? Math.random() * H : -8, r: 1.2 + Math.random() * 2.8, v: 18 + Math.random() * 34, w: Math.random() * 6.28, a: 0.45 + Math.random() * 0.5 }; }",
    "function mk(any) { return { x: Math.random() * W, y: any ? Math.random() * H : -12, r: 3.2 + Math.random() * 3.6, v: 14 + Math.random() * 22, w: Math.random() * 6.28, a: 0.55 + Math.random() * 0.4, rot: Math.random() * 6.28, vr: (Math.random() - 0.5) * 1.6, mai: Math.random() < 0.55 }; }")
d0 = s.index("  function draw(dt) {", s.index("const xmasSnow")); d1 = s.index("  function loop(t)", d0)
s = s[:d0] + r'''  function petal(f) {
    cx.save(); cx.translate(f.x, f.y); cx.rotate(f.rot); cx.globalAlpha = f.a; cx.fillStyle = f.mai ? "#f7c600" : "#ff9eb8";
    for (let k = 0; k < 5; k++) { cx.rotate(1.2566); cx.beginPath(); cx.ellipse(0, -f.r * 0.62, f.r * 0.42, f.r * 0.62, 0, 0, 6.283); cx.fill(); }
    cx.fillStyle = f.mai ? "#d1495b" : "#c2185b"; cx.beginPath(); cx.arc(0, 0, f.r * 0.24, 0, 6.283); cx.fill(); cx.restore();
  }
  function draw(dt) {
    cx.clearRect(0, 0, W, H);
    for (const f of fl) {
      f.y += f.v * dt; f.w += dt * 1.1; f.x += Math.sin(f.w) * 16 * dt; f.rot += f.vr * dt;
      if (f.y > H + 10) { Object.assign(f, mk(false)); }
      petal(f);
    }
    cx.globalAlpha = 1;
  }
''' + s[d1:]
rep("/* ===== Giáng sinh (html.xmas) ===== */", "/* ===== Tết (html.xmas – tên lớp giữ từ bản Noel) ===== */")
open(P, "w", encoding="utf-8").write(s); print("tet ok")
