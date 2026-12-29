# v116: giáo viên 1000 token/ngày; lì xì Tết mỗi ngày cho học sinh (5–200 token, càng cao càng hiếm)
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "lxAmount" in s: sys.exit("lixi: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("lixi: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

# 1) giáo viên 1000 token miễn phí mỗi ngày; ví GV cũ được nâng ngay một lần (qv: 2)
rep("const TOK_FREE_T = 200,", "const TOK_FREE_T = 1000,")
rep('role: isTeacher() ? "teacher" : "student", day: t, free: tokQuota(),', 'role: isTeacher() ? "teacher" : "student", ...(isTeacher() ? { qv: 2 } : {}), day: t, free: tokQuota(),')
rep("    if (TK.w.day !== tokToday()) { const n = tokNorm(TK.w); TK.w = n; ref.update({ day: n.day, free: n.free, at: Date.now() }).catch(() => {}); }",
    "    const qUp = isTeacher() && (+TK.w.qv || 0) < 2;\n"
    "    if (TK.w.day !== tokToday() || qUp) { const n = tokNorm(TK.w); if (qUp) { n.free = Math.max(+n.free || 0, tokQuota()); n.qv = 2; } TK.w = n; ref.update({ day: n.day, free: n.free, ...(qUp ? { qv: 2 } : {}), at: Date.now() }).catch(() => {}); }")

# 2) lì xì
CSS = r'''
/* ---- v116: lì xì Tết ---- */
.lx-btn { position: fixed; left: 14px; bottom: calc(14px + env(safe-area-inset-bottom, 0px)); z-index: 60; border: 0; cursor: pointer;
  width: 62px; height: 78px; border-radius: 10px; background: linear-gradient(160deg, #e3262f, #a50d18); color: #ffd75e; font: 800 12px/1.1 inherit;
  box-shadow: 0 6px 18px rgba(165, 13, 24, .45), inset 0 0 0 2px #f2b705; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; padding-bottom: 7px;
  animation: lxWiggle 2.4s ease-in-out infinite; }
.lx-btn::before { content: "福"; position: absolute; top: 12px; left: 50%; transform: translateX(-50%); width: 32px; height: 32px; border-radius: 50%;
  background: radial-gradient(circle at 35% 35%, #ffe680, #f2b705); color: #a50d18; font: 800 19px/32px serif; text-align: center; }
.lx-btn:hover, .lx-btn:focus-visible { animation-play-state: paused; transform: scale(1.06); }
@keyframes lxWiggle { 0%, 70%, 100% { transform: rotate(0); } 75% { transform: rotate(-9deg); } 82% { transform: rotate(8deg); } 89% { transform: rotate(-5deg); } 95% { transform: rotate(3deg); } }
.lx-stage { position: relative; height: 310px; display: flex; align-items: flex-end; justify-content: center; overflow: hidden; margin: 6px 0 4px; }
.lx-env { position: relative; width: 170px; height: 220px; border-radius: 14px; background: linear-gradient(160deg, #e3262f, #9e0b16); box-shadow: 0 10px 28px rgba(120, 0, 10, .4), inset 0 0 0 3px #f2b705; cursor: pointer; z-index: 2; }
.lx-env::before { content: "福"; position: absolute; top: 58px; left: 50%; transform: translateX(-50%); width: 72px; height: 72px; border-radius: 50%;
  background: radial-gradient(circle at 35% 35%, #ffe680, #f2b705); color: #a50d18; font: 800 44px/72px serif; text-align: center; box-shadow: 0 2px 8px rgba(0,0,0,.25); }
.lx-env::after { content: "Xuân Đinh Mùi"; position: absolute; bottom: 18px; left: 0; right: 0; text-align: center; color: #ffd75e; font-weight: 800; letter-spacing: .5px; }
.lx-flap { position: absolute; top: 0; left: 0; right: 0; height: 52px; border-radius: 14px 14px 50% 50% / 14px 14px 40px 40px; background: #c8102e; box-shadow: inset 0 -3px 0 #f2b705; transform-origin: top; transition: transform .45s ease; z-index: 3; }
.lx-env.shake { animation: lxShake .5s ease-in-out 2; }
@keyframes lxShake { 25% { transform: rotate(-6deg); } 75% { transform: rotate(6deg); } }
.lx-env.open .lx-flap { transform: rotateX(180deg); }
.lx-card { position: absolute; left: 50%; bottom: 40px; width: 140px; transform: translate(-50%, 0); background: #fffaf0; color: #7a0a12; border-radius: 10px; padding: 14px 8px; text-align: center;
  box-shadow: 0 4px 14px rgba(0,0,0,.2); z-index: 1; transition: transform .7s cubic-bezier(.2,.9,.3,1.3) .35s; }
.lx-env.open ~ .lx-card { transform: translate(-50%, -150px); z-index: 4; }
.lx-card b { display: block; font-size: 34px; line-height: 1.1; color: #c8102e; }
.lx-card small { display: block; margin-top: 4px; font-weight: 700; color: #6e4900; }
.lx-rain { position: absolute; inset: 0; pointer-events: none; z-index: 5; }
.lx-rain i { position: absolute; top: -30px; font-style: normal; font-size: 20px; animation: lxFall 2.2s ease-in forwards; }
@keyframes lxFall { to { transform: translateY(300px) rotate(300deg); opacity: 0; } }
.lx-odds { font-size: .82em; opacity: .8; text-align: center; }
@media (max-width: 600px) { .lx-btn { width: 50px; height: 64px; font-size: 11px; } .lx-btn::before { width: 26px; height: 26px; font-size: 16px; line-height: 26px; top: 10px; } }
@media (prefers-reduced-motion: reduce) { .lx-btn, .lx-env.shake { animation: none; } .lx-card { transition: none; } }
'''
rep("</style>", CSS + "</style>", s.count("</style>") and 1)

HTML = '''<button class="lx-btn" id="lxBtn" type="button" hidden aria-label="Mở lì xì Tết hôm nay">Lì xì</button>
<div class="modal" id="lxModal" hidden>
  <div class="modal-card" role="dialog" aria-modal="true" aria-labelledby="lxTitle" style="max-width:380px">
    <h2 id="lxTitle" style="text-align:center;margin:.2em 0">🧧 Lì xì Tết</h2>
    <p class="hint" id="lxSub" style="text-align:center;margin:0">Mỗi ngày một bao lì xì, bấm vào bao để mở!</p>
    <div class="lx-stage" id="lxStage"></div>
    <p class="lx-odds" id="lxOdds"></p>
    <div class="row" style="justify-content:center;gap:8px"><button class="btn" id="lxClose" type="button">Đóng</button></div>
  </div>
</div>
'''
rep('<div class="toast" id="toast" hidden role="status"></div>', HTML + '<div class="toast" id="toast" hidden role="status"></div>')

JS = r'''/* ---- v116: lì xì Tết – mỗi học sinh một bao mỗi ngày (giờ VN), từ 29/12/2026 đến hết mùng 10 Tết Đinh Mùi (15/2/2027) ----
   Số token của bao do mã băm SHA-256 của (tài khoản + ngày) quyết định, nên luật Firestore tự tính lại được: không ai chọn được bao to. */
const LX_FROM = 20261229, LX_TO = 20270215;
// [số token, ngưỡng cộng dồn trên 4096] – càng nhiều token càng hiếm
const LX_TIERS = [[5, 1434], [10, 2458], [20, 3072], [30, 3482], [50, 3768], [80, 3932], [100, 4034], [150, 4075], [200, 4096]];
function lxSha256Hex(str) {
  const K = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
  const b = new TextEncoder().encode(str), l = b.length, n = ((l + 9 + 63) >> 6) << 6, m = new Uint8Array(n);
  m.set(b); m[l] = 0x80; const bits = l * 8; for (let i = 0; i < 4; i++) m[n - 1 - i] = (bits >>> (8 * i)) & 255;
  const H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19], W = new Array(64);
  const r = (x, k) => (x >>> k) | (x << (32 - k));
  for (let o = 0; o < n; o += 64) {
    for (let i = 0; i < 16; i++) W[i] = (m[o + 4 * i] << 24) | (m[o + 4 * i + 1] << 16) | (m[o + 4 * i + 2] << 8) | m[o + 4 * i + 3];
    for (let i = 16; i < 64; i++) { const s0 = r(W[i - 15], 7) ^ r(W[i - 15], 18) ^ (W[i - 15] >>> 3), s1 = r(W[i - 2], 17) ^ r(W[i - 2], 19) ^ (W[i - 2] >>> 10); W[i] = (W[i - 16] + s0 + W[i - 7] + s1) | 0; }
    let [a, bb, c, d, e, f, g, h] = H;
    for (let i = 0; i < 64; i++) {
      const t1 = (h + (r(e, 6) ^ r(e, 11) ^ r(e, 25)) + ((e & f) ^ (~e & g)) + K[i] + W[i]) | 0, t2 = ((r(a, 2) ^ r(a, 13) ^ r(a, 22)) + ((a & bb) ^ (a & c) ^ (bb & c))) | 0;
      h = g; g = f; f = e; e = (d + t1) | 0; d = c; c = bb; bb = a; a = (t1 + t2) | 0;
    }
    H[0] = (H[0] + a) | 0; H[1] = (H[1] + bb) | 0; H[2] = (H[2] + c) | 0; H[3] = (H[3] + d) | 0; H[4] = (H[4] + e) | 0; H[5] = (H[5] + f) | 0; H[6] = (H[6] + g) | 0; H[7] = (H[7] + h) | 0;
  }
  return H.map((x) => (x >>> 0).toString(16).padStart(8, "0")).join("");
}
function lxAmount(uid, day) { const r = parseInt(lxSha256Hex(uid + ":" + day + ":gquiz-lixi").slice(0, 3), 16); return LX_TIERS.find(([, c]) => r < c)[0]; }
const lxSeason = () => { const t = tokToday(); return t >= LX_FROM && t <= LX_TO; };
const lxAvail = () => tokOn() && !TK.denied && !isTeacher() && !tokAdmin() && lxSeason() && !!TK.w && TK.w.lxDay !== tokToday();
function lxUi() { const b = $("lxBtn"); if (b) b.hidden = !lxAvail(); }
// nhận lì xì: ghi vào ô "tự kiếm thêm" (không tính vào giới hạn 1000 token thưởng/ngày)
async function lxClaim() {
  const w = tokNorm(TK.w), t = tokToday(), n = lxAmount(auth.id, t);
  await tokWrite({ day: w.day, free: w.free, bonus: tokR1((+w.bonus || 0) + n), earned: tokR1((+w.earned || 0) + n), lxDay: t, lxLast: n, log: tokLog(w, n, "🧧 Lì xì Tết") });
  return n;
}
const lxWish = (n) => n >= 200 ? "Đại cát đại lợi! Bao to nhất năm 🎉" : n >= 100 ? "Lộc lớn đầu xuân! 🌟" : n >= 50 ? "Năm mới phát tài! 🍀" : n >= 20 ? "An khang thịnh vượng! 🌸" : "Vạn sự như ý! 🌼";
function lxOpen() {
  if (!lxAvail()) return;
  const st = $("lxStage"); st.innerHTML = '<div class="lx-env" id="lxEnv" tabindex="0" role="button" aria-label="Bấm để mở bao lì xì"><div class="lx-flap"></div></div><div class="lx-card" id="lxCard"><b>?</b><small></small></div>';
  $("lxSub").textContent = "Mỗi ngày một bao lì xì, bấm vào bao để mở!";
  $("lxOdds").textContent = "Bao có từ 5 đến 200 token – bao càng to càng hiếm. Hạn nhận: hết mùng 10 Tết (15/2/2027).";
  $("lxModal").hidden = false;
  const env = $("lxEnv"); let busy = false;
  const go = async () => {
    if (busy) return; busy = true; env.classList.add("shake");
    let n = 0;
    try { [n] = await Promise.all([lxClaim(), new Promise((r) => setTimeout(r, 1000))]); }
    catch (e) { env.classList.remove("shake"); busy = false; toast(permErr(e) ? "Chưa mở được lì xì: máy chủ chưa cập nhật luật mới" : "Chưa mở được lì xì, kiểm tra mạng rồi thử lại"); return; }
    env.classList.remove("shake"); env.classList.add("open");
    $("lxCard").innerHTML = `<b>+${n}</b>token<small>${lxWish(n)}</small>`;
    $("lxSub").textContent = "Token đã vào ô ② Tự kiếm thêm. Mai nhớ quay lại nhận bao mới nhé!";
    const rain = document.createElement("div"); rain.className = "lx-rain";
    rain.innerHTML = Array.from({ length: n >= 100 ? 26 : 14 }, (_, i) => `<i style="left:${Math.random() * 95}%;animation-delay:${(Math.random() * 0.9 + 0.4).toFixed(2)}s">${["🪙", "🌸", "🌼", "🧧"][i % 4]}</i>`).join("");
    st.appendChild(rain); lxUi();
  };
  env.addEventListener("click", go); env.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
  setTimeout(() => env.focus(), 50);
}
$("lxBtn").addEventListener("click", lxOpen);
$("lxClose").addEventListener("click", () => { $("lxModal").hidden = true; });
$("lxModal").addEventListener("click", (e) => { if (e.target === $("lxModal")) $("lxModal").hidden = true; });
{ const _tokUi0 = tokUi; tokUi = function () { _tokUi0(); lxUi(); }; }
'''
rep('$("tokPill").addEventListener("click", () => tokOpen());', JS + '$("tokPill").addEventListener("click", () => tokOpen());')
open(P, "w", encoding="utf-8").write(s); print("lixi ok")
