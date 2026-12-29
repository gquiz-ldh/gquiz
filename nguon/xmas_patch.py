# v89: Giao diện Giáng sinh cho toàn bộ app (bật mặc định, có nút tắt/bật; nhớ trong localStorage gquiz-xmas)
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "xmas-snow" in s: sys.exit("xmas: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("xmas: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

CSS = r'''
/* ===== Giáng sinh (html.xmas) ===== */
:root.xmas {
  --paper: #fff8f1; --grid: #fde3d9; --line: #f1e1dc;
  --accent: #d62839; --accent-soft: #ffe8ea; --accent-deep: #9e1525; --on-accent: #ffffff;
  --sun: #f4b400; --coral: #e63946; --mint: #1f9d55; --sky: #2a9d8f; --grape: #b5179e; --pink: #e85d75;
  --blob1: rgba(214, 40, 57, 0.14); --blob2: rgba(31, 157, 85, 0.14); --blob3: rgba(244, 180, 0, 0.16); --dot: rgba(214, 40, 57, 0.10);
  --lift: #f3d9d4; --xg: #1f7a45; --xr: #d62839; --xgold: #f4b400;
}
:root.xmas[data-gq="dark"] {
  --paper: #0d1f24; --grid: #14303a; --card: #13292f; --ink: #f4fbf7; --muted: #a8c9bd; --line: #24474f;
  --accent: #ff5468; --accent-soft: #3a1d26; --accent-deep: #b32035; --on-accent: #ffffff;
  --sun: #ffd166; --coral: #ff6b6b; --mint: #3ddc84; --sky: #4fd1c5; --grape: #e879f9; --pink: #ff8fab;
  --blob1: rgba(255, 84, 104, 0.10); --blob2: rgba(61, 220, 132, 0.09); --blob3: rgba(255, 209, 102, 0.08); --dot: rgba(255, 255, 255, 0.07);
  --lift: #071316; --xg: #3ddc84; --xr: #ff5468; --xgold: #ffd166;
}
#xmas-snow { position: fixed; inset: 0; width: 100vw; height: 100vh; pointer-events: none; z-index: 0; display: none; }
html.xmas #xmas-snow { display: block; }
html.xmas .wrap { position: relative; z-index: 1; }
html.xmas.pfull-on #xmas-snow { display: none; }
html.xmas h1 { background: linear-gradient(90deg, var(--xr) 0 22%, var(--xgold) 38%, var(--xg) 60%, var(--xr) 88%); -webkit-background-clip: text; background-clip: text; color: transparent; }
html.xmas .brand { position: relative; align-items: flex-start; }
html.xmas .brand .logo { margin-top: 4px; }
.xmas-hat { display: none; position: absolute; left: -12px; top: -24px; width: 62px; height: 50px; pointer-events: none; transform: rotate(-22deg); z-index: 2; filter: drop-shadow(0 3px 2px rgba(0,0,0,.18)); }
html.xmas .xmas-hat { display: block; }
.xmas-hi { display: none; font: 700 13px var(--f-body); color: var(--xr); margin-top: 3px; }
html.xmas .xmas-hi { display: block; }
.xmas-hi b { color: var(--xg); }
.xmas-lights { display: none; position: relative; height: 26px; margin: -10px -6px 8px; overflow: hidden; }
html.xmas .xmas-lights { display: block; }
.xmas-lights::before { content: ""; position: absolute; left: 0; right: 0; top: -14px; height: 22px; border-bottom: 2px solid var(--xg); border-radius: 0 0 50% 50% / 0 0 100% 100%; opacity: .7; }
.xmas-lights i { position: absolute; top: 6px; width: 9px; height: 14px; border-radius: 50% 50% 45% 45%; background: var(--c); box-shadow: 0 0 10px 2px var(--c); animation: xmasBlink 1.6s infinite ease-in-out; animation-delay: var(--d); }
.xmas-lights i::before { content: ""; position: absolute; left: 2px; top: -4px; width: 5px; height: 5px; border-radius: 1px; background: #4a5a52; }
@keyframes xmasBlink { 0%, 100% { opacity: 1; } 50% { opacity: .35; box-shadow: none; } }
html.xmas .sheet { background-image: repeating-linear-gradient(-45deg, var(--xr) 0 12px, #ffffff 12px 24px, var(--xg) 24px 36px, #ffffff 36px 48px); background-size: 100% 7px; background-repeat: no-repeat; background-position: top; }
html.xmas[data-gq="dark"] .sheet { background-image: repeating-linear-gradient(-45deg, var(--xr) 0 12px, #e8f5ef 12px 24px, var(--xg) 24px 36px, #e8f5ef 36px 48px); }
html.xmas .tab[aria-selected="true"] { color: #fff !important; background: var(--xr) !important; box-shadow: 0 3px 0 var(--accent-deep); }
html.xmas nav.tabs .tab:nth-child(even)[aria-selected="true"] { background: var(--xg) !important; box-shadow: 0 3px 0 #145a31; }
html.xmas .tab[aria-selected="true"]::after { content: " ❄"; font-size: .85em; }
html.xmas .btn.primary { background: var(--xr); border-color: var(--xr); }
html.xmas .logo { box-shadow: 0 5px 0 var(--accent-deep), 0 10px 22px -8px rgba(214, 40, 57, 0.6); }
.xmas-btn[aria-pressed="true"] { background: var(--xg, #1f7a45); color: #fff; border-color: transparent; }
.xmas-corner { display: none; position: fixed; right: 10px; bottom: 8px; z-index: 0; pointer-events: none; font-size: 40px; line-height: 1; opacity: .9; }
html.xmas .xmas-corner { display: block; }
html.xmas.pfull-on .xmas-corner { display: none; }
@media (max-width: 560px) { .xmas-hat { width: 50px; height: 40px; left: -10px; top: -20px; } .xmas-corner { font-size: 30px; } }
@media (prefers-reduced-motion: reduce) { .xmas-lights i { animation: none; } }
'''
rep("</style>\n\n<div class=\"wrap\">", CSS + "</style>\n\n<canvas id=\"xmas-snow\" aria-hidden=\"true\"></canvas><div class=\"xmas-corner\" aria-hidden=\"true\">🎄</div>\n<div class=\"wrap\">")

HAT = ('<svg class="xmas-hat" viewBox="0 0 64 52" aria-hidden="true"><path d="M8 40 C14 18 30 4 50 8 C46 14 50 22 56 30 L52 31 C46 24 40 22 34 24 C26 28 22 34 22 40 Z" fill="#d62839"/>'
       '<path d="M50 8 C46 14 50 22 56 30 L52 31 C47 25 46 18 50 8Z" fill="#a31a2a"/>'
       '<rect x="2" y="37" width="40" height="11" rx="5.5" fill="#fff"/><circle cx="55" cy="33" r="6" fill="#fff"/></svg>')
rep('<div class="brand">\n      <div class="logo"', '<div class="brand">\n      ' + HAT + '\n      <div class="logo"')
rep('<p class="sub">Đố vui trắc nghiệm mọi môn học · công thức, hình vẽ · thêm câu hỏi bằng Claude hoặc từ tệp</p>',
    '<p class="sub">Đố vui trắc nghiệm mọi môn học · công thức, hình vẽ · thêm câu hỏi bằng Claude hoặc từ tệp</p>\n        <p class="xmas-hi">🎅 Merry Christmas! <b>Giáng sinh an lành</b> và học thật vui nhé ❄️</p>')
LIGHTS = '<div class="xmas-lights" aria-hidden="true">' + "".join(
    '<i style="left:%.1f%%;--c:%s;--d:%.1fs"></i>' % (2 + i * 4.8, ["#ff3b4e", "#ffd23f", "#3ddc84", "#4fc3ff", "#ff8fd8"][i % 5], (i % 4) * 0.4) for i in range(21)) + '</div>\n'
rep('  </header>\n\n  <section id="authView"', '  </header>\n  ' + LIGHTS + '\n  <section id="authView"')
rep('<button class="btn small theme-btn" id="themeBtn" type="button" aria-pressed="false">Nền tối</button>',
    '<button class="btn small theme-btn" id="themeBtn" type="button" aria-pressed="false">Nền tối</button>\n      <button class="btn small xmas-btn" id="xmasBtn" type="button" aria-pressed="true" title="Bật/tắt giao diện Giáng sinh">🎄 Noel</button>')

JS = r'''
/* ---- Giáng sinh: bật mặc định, tuyết rơi nhẹ phía sau nội dung ---- */
const xmasSnow = (() => {
  const cv = document.getElementById("xmas-snow"); if (!cv) return { on() {}, off() {} };
  const cx = cv.getContext("2d"); let fl = [], raf = 0, W = 0, H = 0, last = 0;
  const still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function size() { const d = Math.min(2, window.devicePixelRatio || 1); W = innerWidth; H = innerHeight; cv.width = W * d; cv.height = H * d; cx.setTransform(d, 0, 0, d, 0, 0); const n = Math.round(Math.min(90, W * H / 14000)); while (fl.length < n) fl.push(mk(true)); fl.length = n; if (still) draw(0); }
  function mk(any) { return { x: Math.random() * W, y: any ? Math.random() * H : -8, r: 1.2 + Math.random() * 2.8, v: 18 + Math.random() * 34, w: Math.random() * 6.28, a: 0.45 + Math.random() * 0.5 }; }
  function draw(dt) {
    cx.clearRect(0, 0, W, H); const dark = document.documentElement.getAttribute("data-gq") === "dark";
    cx.fillStyle = dark ? "#ffffff" : "#b9d4ea";
    for (const f of fl) {
      f.y += f.v * dt; f.w += dt * 1.3; f.x += Math.sin(f.w) * 12 * dt;
      if (f.y > H + 6) { Object.assign(f, mk(false)); }
      cx.globalAlpha = f.a; cx.beginPath(); cx.arc(f.x, f.y, f.r, 0, 6.283); cx.fill();
    }
    cx.globalAlpha = 1;
  }
  function loop(t) { raf = requestAnimationFrame(loop); if (document.hidden || document.documentElement.classList.contains("pfull-on")) { last = t; return; } const dt = Math.min(0.05, (t - (last || t)) / 1000); last = t; draw(dt); }
  addEventListener("resize", () => { if (raf || still) size(); });
  return {
    on() { size(); if (!still && !raf) { last = 0; raf = requestAnimationFrame(loop); } },
    off() { if (raf) cancelAnimationFrame(raf); raf = 0; cx.clearRect(0, 0, W, H); }
  };
})();
function setXmas(on) {
  document.documentElement.classList.toggle("xmas", on);
  const b = $("xmasBtn"); b.setAttribute("aria-pressed", String(on)); b.textContent = on ? "🎄 Noel" : "🎄 Noel: tắt";
  try { localStorage.setItem("gquiz-xmas", on ? "1" : "0"); } catch (e) {}
  const tc = document.querySelector('meta[name="theme-color"]'); if (tc) tc.setAttribute("content", on ? "#d62839" : "#7b4fd6");
  on ? xmasSnow.on() : xmasSnow.off();
}
$("xmasBtn").addEventListener("click", () => setXmas(!document.documentElement.classList.contains("xmas")));
try { setXmas(localStorage.getItem("gquiz-xmas") !== "0"); } catch (e) { setXmas(true); }
'''
rep('try { setTheme(localStorage.getItem("gquiz-theme") === "dark" ? "dark" : "light"); } catch (e) { setTheme("light"); }\n',
    'try { setTheme(localStorage.getItem("gquiz-theme") === "dark" ? "dark" : "light"); } catch (e) { setTheme("light"); }\n' + JS)
open(P, "w", encoding="utf-8").write(s); print("xmas ok")
