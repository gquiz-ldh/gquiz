/* ================= ĐẤU SÚNG 3D: góc nhìn thứ nhất, tối đa 8 người, chia đội, trò chơi giải trí (không có câu hỏi) =================
   Phòng chơi dùng chung hạ tầng với Đấu bom nước (bomb / bombp / bombsig, trường game: "fps") nên không cần đổi luật cơ sở dữ liệu.
   Chủ phòng tính trận (máu, đạn, trúng đạn); mỗi máy tự điều khiển nhân vật của mình để di chuyển mượt. */
const FC = { N: 30, S: 2, R: 0.35, EYE: 0.82, PITCH: 0.62, BODY_H: 1.38, HEAD_Y: 0.95, LEG_Y: 0.3, DMG_ZONE: [6, 9, 18], HP: 150, MAG: 20, RES0: 60, RES_MAX: 200, PICK: 30, PICK_CD: 12000, RELOAD: 1600, GUN_CD: 120, GUN_DMG: 8, GUN_RANGE: 34, SPREAD: 0.022, KNIFE_CD: 450, KNIFE_DMG: 30, KNIFE_RANGE: 1.9, SPD_GUN: 4.6, SPD_KNIFE: 5.6, RESPAWN: 3000, PROTECT: 1500, LIMIT: 300000, MAX: 8, WIN_FFA: 20, WIN_TEAM: 40, SENS: 0.0062, MSENS: 0.0024, MED: 50, MED_CD: 15000, KILL_HEAL: 0.1, GR0: 2, GR_MAX: 3, GR_CD: 900, GR_FUSE: 1600, GR_V: 11, GR_HALF: 2, GR_RINGS: [[0.5, 120], [1, 80], [1.5, 50], [2, 25]] };
/* vũ khí: 0 súng trường · 1 dao · 2 súng lục · 3 shotgun · 4 sniper (lựu đạn là nút ném riêng) */
const F_W = [
  { id: "rifle", name: "Súng trường", ic: "🔫", mag: 20, cd: 120, dmg: [6, 9, 18], spread: 0.022, range: 34, rel: 1600, pel: 1, spd: 4.6 },
  { id: "knife", name: "Dao", ic: "🔪", cd: 450, spd: 5.6 },
  { id: "pistol", name: "Súng lục", ic: "🔫", mag: 12, cd: 240, dmg: [9, 13, 26], spread: 0.012, range: 28, rel: 1100, pel: 1, spd: 5.2, inf: true },
  { id: "shotgun", name: "Shotgun", ic: "💥", mag: 6, cd: 850, dmg: [4, 6, 11], spread: 0.085, range: 13, rel: 2200, pel: 8, spd: 4.3 },
  { id: "sniper", name: "Sniper", ic: "🎯", mag: 5, cd: 1300, dmg: [45, 80, 150], spread: 0.003, range: 70, rel: 2600, pel: 1, spd: 3.9, semi: true },
];
const F_WORDER = [0, 2, 3, 4, 1], F_WKEY = { Digit1: 0, Digit2: 2, Digit3: 3, Digit4: 4, Digit5: 1 };
const fWNext = (w) => F_WORDER[(F_WORDER.indexOf(w) + 1) % F_WORDER.length];
const fMags0 = () => F_W.map((w) => w.mag || 0);
// sát thương lựu đạn theo vòng: khoảng cách tính theo ô (vùng nổ hình vuông 4×4 ô quanh điểm nổ)
function fGrDmg(d) { for (const [r, v] of FC.GR_RINGS) if (d <= r) return v; return 0; }
const F_COLS = ["#ff5a5f", "#3a8dff", "#22b573", "#a05cff", "#ff9f1c", "#14b8c4", "#ff6fb5", "#8a6b4e"], F_TEAMCOL = ["#ff5a5f", "#3a8dff"], F_TEAMNAME = ["Đội Đỏ", "Đội Xanh"];
/* ---- vật phẩm mua bằng token (tab Giải trí) ---- */
const F_SHOP = {
  skin: [
    { id: "gold", name: "Hoàng kim", price: 150, c: { body: 0xd9a400, light: 0xffe27a, dark: 0x8a6400, cape: 0xb3122e, band: 0xffffff } },
    { id: "ice", name: "Băng giá", price: 150, c: { body: 0x5fc8f0, light: 0xdaf6ff, dark: 0x2a7fa6, cape: 0xffffff, band: 0x3b4cca } },
    { id: "fire", name: "Rồng lửa", price: 150, c: { body: 0xe8461e, light: 0xffb36b, dark: 0x8c1d0a, cape: 0x2b1a12, band: 0xffd84a } },
    { id: "ninja", name: "Ninja đêm", price: 150, c: { body: 0x2b2f3c, light: 0x6b7286, dark: 0x14161d, cape: 0xd8434b, band: 0xd8434b } },
    { id: "candy", name: "Kẹo ngọt", price: 150, c: { body: 0xff8fc8, light: 0xffe0f0, dark: 0xc2457f, cape: 0x7be0d0, band: 0xfff27a } },
    { id: "forest", name: "Rừng xanh", price: 150, c: { body: 0x4f7d2a, light: 0xb6d98a, dark: 0x2c4a15, cape: 0x8a6b4e, band: 0xffc23d } },
  ],
  gun: [
    { id: "g-gold", name: "Súng vàng", price: 120, c: "#d9a400" },
    { id: "g-red", name: "Súng đỏ thẫm", price: 120, c: "#a3142a" },
    { id: "g-jade", name: "Súng ngọc", price: 120, c: "#13a58a" },
    { id: "g-pink", name: "Súng hồng", price: 120, c: "#ff6fb5" },
    { id: "g-white", name: "Súng trắng tuyết", price: 120, c: "#e8edf4" },
    { id: "g-camo", name: "Rằn ri", price: 150, c: "#5d6b3a", p: "camo", bg: "repeating-radial-gradient(circle at 30% 30%, #5d6b3a 0 6px, #8a7d4e 6px 11px, #2f3a22 11px 15px)" },
    { id: "g-tiger", name: "Hổ vằn", price: 150, c: "#f08a1c", p: "tiger", bg: "repeating-linear-gradient(115deg, #f08a1c 0 9px, #1d1a16 9px 13px)" },
    { id: "g-galaxy", name: "Thiên hà", price: 180, c: "#3b2a7a", p: "galaxy", bg: "radial-gradient(circle at 30% 35%, #ff7ad9 0 8%, transparent 20%), radial-gradient(circle at 70% 65%, #5ad7ff 0 10%, transparent 26%), #1b1446" },
    { id: "g-neon", name: "Neon", price: 180, c: "#16192b", p: "neon", bg: "repeating-linear-gradient(90deg, #16192b 0 10px, #39ff88 10px 13px, #16192b 13px 22px, #ff3df2 22px 25px)" },
    { id: "g-rainbow", name: "Cầu vồng", price: 200, c: "#ff5a5f", p: "rainbow", bg: "linear-gradient(90deg, #ff5a5f, #ffb020, #ffe14d, #22b573, #3a8dff, #a05cff)" },
    { id: "g-diamond", name: "Kim cương", price: 200, c: "#bfefff", p: "diamond", bg: "repeating-conic-gradient(from 45deg, #e9fbff 0 25%, #8fd9f0 0 50%) 0 0 / 14px 14px" },
  ],
  knife: [
    { id: "k-gold", name: "Dao vàng", price: 120, c: "#ffcf3a" },
    { id: "k-fire", name: "Dao lửa", price: 120, c: "#ff6a2b" },
    { id: "k-ice", name: "Dao băng", price: 120, c: "#9fe6ff" },
    { id: "k-purple", name: "Dao tím", price: 120, c: "#b07cff" },
  ],
  ammo: { id: "ammo", name: "Gói đạn đầu trận", price: 10, n: 40 },
  time: { id: "time", name: "Thêm 30 phút chơi hôm nay", price: 30, min: 30 },
};
const fShopItem = (kind, id) => (F_SHOP[kind] || []).find((x) => x.id === id) || null;
/* đồ của người chơi gửi kèm vào phòng: chỉ nhận mã vật phẩm có trong danh mục */
function fCosClean(c) { if (!c || typeof c !== "object") return null; const o = {}; if (fShopItem("skin", c.skin)) o.skin = c.skin; if (fShopItem("gun", c.gun)) o.gun = c.gun; if (fShopItem("knife", c.knife)) o.knife = c.knife; if (c.ammo === true) o.ammo = true; return Object.keys(o).length ? o : null; }
const fMyCos = () => (typeof tokCos === "function" ? fCosClean(tokCos()) : null);
const F_BOTNAMES = ["Máy Cam", "Máy Lam", "Máy Lục", "Máy Tím", "Máy Vàng", "Máy Ngọc", "Máy Hồng", "Máy Nâu"];
const F_SPAWNS = [[0, 0], [29, 29], [29, 0], [0, 29], [0, 14], [29, 15], [14, 0], [15, 29], [2, 7], [27, 22], [7, 27], [22, 2], [6, 12], [23, 17]];
const F_PICKS = [[6, 6], [23, 23], [23, 6], [6, 23], [14, 4], [15, 25], [4, 15], [25, 14]];
// hộp hồi máu
const F_MEDS = [[10, 10], [19, 19], [19, 10], [10, 19], [14, 8], [15, 21]];
let FM = null, FR = null, fSelMode = "ffa";
const fAlly = (S, a, b) => S.mode === "team" && a.team === b.team;
const fCol = (meta) => (FM && FM.mode === "team") || (meta && meta.mode === "team") ? F_TEAMCOL[meta.team || 0] : F_COLS[(meta && meta.slot || 0) % 8];
/* ---- bản đồ 30×30: đối xứng 4 góc, luôn đi được khắp nơi ---- */
function fMap(seed) {
  const rnd = bRng(seed), N = FC.N, H = N / 2, g = Array(N * N).fill(".");
  const put = (x, y, c) => { for (const [xx, yy] of [[x, y], [N - 1 - x, y], [x, N - 1 - y], [N - 1 - x, N - 1 - y]]) g[yy * N + xx] = c; };
  for (let y = 0; y < H; y++) for (let x = 0; x < H; x++) {
    if (x < 2 && y < 2) continue;
    const r = rnd(); if (r < 0.08) put(x, y, "W"); else if (r < 0.17) put(x, y, "C");
  }
  for (let k = 0; k < 7; k++) { // vài bức tường dài làm chỗ nấp
    const hor = rnd() < 0.5, len = 2 + Math.floor(rnd() * 4), x0 = 2 + Math.floor(rnd() * (H - 3)), y0 = 2 + Math.floor(rnd() * (H - 3));
    for (let i = 0; i < len; i++) { const x = hor ? x0 + i : x0, y = hor ? y0 : y0 + i; if (x < H && y < H) put(x, y, "W"); }
  }
  for (const [x, y] of F_SPAWNS.concat(F_PICKS, F_MEDS)) for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { const xx = x + dx, yy = y + dy; if (xx >= 0 && yy >= 0 && xx < N && yy < N && (Math.abs(dx) + Math.abs(dy) < 2)) g[yy * N + xx] = "."; }
  for (let guard = 0; guard < 400; guard++) {
    const seen = new Uint8Array(N * N), st = [0]; seen[0] = 1;
    while (st.length) { const i = st.pop(), x = i % N, y = (i / N) | 0; for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const nx = x + dx, ny = y + dy; if (nx < 0 || ny < 0 || nx >= N || ny >= N) continue; const j = ny * N + nx; if (!seen[j] && g[j] === ".") { seen[j] = 1; st.push(j); } } }
    const lost = []; for (let i = 0; i < N * N; i++) if (g[i] === "." && !seen[i]) lost.push(i);
    if (!lost.length) break;
    const i = lost[Math.floor(rnd() * lost.length)], x = i % N, y = (i / N) | 0, opts = [];
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const nx = x + dx, ny = y + dy; if (nx >= 0 && ny >= 0 && nx < N && ny < N && g[ny * N + nx] !== ".") opts.push(ny * N + nx); }
    if (opts.length) g[opts[Math.floor(rnd() * opts.length)]] = ".";
  }
  return g.join("");
}
function fSolid(g, cx, cz) { return cx < 0 || cz < 0 || cx >= FC.N || cz >= FC.N || g[cz * FC.N + cx] !== "."; }
function fHitWall(g, x, z, r) {
  const s = FC.S, x0 = Math.floor((x - r) / s), x1 = Math.floor((x + r) / s), z0 = Math.floor((z - r) / s), z1 = Math.floor((z + r) / s);
  for (let cz = z0; cz <= z1; cz++) for (let cx = x0; cx <= x1; cx++) if (fSolid(g, cx, cz)) { const nx = Math.max(cx * s, Math.min(x, cx * s + s)), nz = Math.max(cz * s, Math.min(z, cz * s + s)); if ((nx - x) ** 2 + (nz - z) ** 2 < r * r) return true; }
  return false;
}
function fMove(g, p, dx, dz) {
  const n = Math.max(1, Math.ceil(Math.max(Math.abs(dx), Math.abs(dz)) / 0.2));
  for (let i = 0; i < n; i++) { const sx = dx / n, sz = dz / n; if (sx && !fHitWall(g, p.x + sx, p.z, FC.R)) p.x += sx; if (sz && !fHitWall(g, p.x, p.z + sz, FC.R)) p.z += sz; }
}
/* khoảng cách tới bức tường đầu tiên theo hướng (dx,dz) */
function fRay(g, x, z, dx, dz, max) {
  const s = FC.S; let cx = Math.floor(x / s), cz = Math.floor(z / s);
  const sx = dx > 0 ? 1 : -1, sz = dz > 0 ? 1 : -1, tdx = Math.abs(s / (dx || 1e-9)), tdz = Math.abs(s / (dz || 1e-9));
  let tx = dx > 0 ? ((cx + 1) * s - x) / dx : dx < 0 ? (cx * s - x) / dx : Infinity, tz = dz > 0 ? ((cz + 1) * s - z) / dz : dz < 0 ? (cz * s - z) / dz : Infinity, t = 0;
  for (let k = 0; k < 80 && t < max; k++) { if (tx < tz) { t = tx; tx += tdx; cx += sx; } else { t = tz; tz += tdz; cz += sz; } if (fSolid(g, cx, cz)) return Math.min(t, max); }
  return max;
}
const fYawTo = (dx, dz) => Math.atan2(-dx, -dz);
const fAng = (a) => { a = (a + Math.PI) % (Math.PI * 2); if (a < 0) a += Math.PI * 2; return a - Math.PI; };
/* ---- trận đấu (máy chủ phòng) ---- */
function fNewSim(slots, mode, seed) {
  const S = { t: 0, mode, seed, g: fMap(seed), players: [], picks: F_PICKS.map(([x, y]) => ({ x: (x + 0.5) * FC.S, z: (y + 0.5) * FC.S, cd: 0 })), meds: F_MEDS.map(([x, y]) => ({ x: (x + 0.5) * FC.S, z: (y + 0.5) * FC.S, cd: 0 })), grens: [], gid: 0, ev: [], evId: 0, feed: [], over: false, res: null, rng: bRng(seed ^ 0x5bd1e995) };
  slots.slice(0, FC.MAX).forEach((s, i) => { const p = { id: s.id, name: s.name, bot: !!s.bot, team: mode === "team" ? (s.team || 0) : i, slot: i, x: 0, z: 0, yaw: 0, hp: FC.HP, w: 0, mags: fMags0(), res: FC.RES0, gr: FC.GR0, gcd: 0, rel: 0, relW: 0, cd: 0, st: 0, dt: 0, k: 0, d: 0, rs: 0, fire: false, ai: {}, lastIn: 0, cos: fCosClean(s.cos) }; if (p.cos && p.cos.ammo) p.res += F_SHOP.ammo.n; S.players.push(p); fSpawn(S, p); });
  return S;
}
function fSpawn(S, p) {
  const cands = [];
  for (const [cx, cy] of F_SPAWNS) {
    const x = (cx + 0.5) * FC.S, z = (cy + 0.5) * FC.S;
    if (S.mode === "team" && (p.team === 0 ? cx >= FC.N / 2 : cx < FC.N / 2)) continue;
    let near = 1e9; for (const q of S.players) if (q !== p && !q.st && !fAlly(S, p, q) && q.x) near = Math.min(near, Math.hypot(q.x - x, q.z - z));
    let mate = 0; for (const q of S.players) if (q !== p && Math.hypot(q.x - x, q.z - z) < 1) mate++;
    cands.push({ x, z, sc: Math.min(near, 30) - mate * 20 + S.rng() * 4 });
  }
  cands.sort((a, b) => b.sc - a.sc);
  const c = cands[0] || { x: FC.S / 2, z: FC.S / 2 };
  p.x = c.x; p.z = c.z; p.yaw = fYawTo(FC.N * FC.S / 2 - p.x, FC.N * FC.S / 2 - p.z);
  p.hp = FC.HP; p.mags = fMags0(); p.res = Math.max(p.res, 40); p.gr = Math.max(p.gr || 0, FC.GR0); p.rel = 0; p.st = 0; p.fire = false; p.rs++; p.sp = FC.PROTECT;
}
function fEv(S, e) { e.id = ++S.evId; e.at = S.t; S.ev.push(e); if (S.ev.length > 80) S.ev.shift(); }
function fDamage(S, v, a, dmg, w) {
  if (v.st || S.over || v.sp > 0) return;
  v.hp -= dmg; fEv(S, { k: "h", v: v.slot, a: a.slot, d: dmg });
  if (v.hp > 0) return;
  v.hp = 0; v.st = 1; v.dt = FC.RESPAWN; v.fire = false; v.d++;
  if (a === v) { S.feed.push([a.slot, v.slot, w]); if (S.feed.length > 6) S.feed.shift(); fEv(S, { k: "x", v: v.slot, a: a.slot, w }); return; }
  a.k++;
  if (!a.st) { const heal = Math.round(FC.HP * FC.KILL_HEAL), before = a.hp; a.hp = Math.min(FC.HP, a.hp + heal); if (a.hp > before) fEv(S, { k: "kh", s: a.slot, n: Math.round(a.hp - before) }); }
  S.feed.push([a.slot, v.slot, w]); if (S.feed.length > 6) S.feed.shift();
  fEv(S, { k: "x", v: v.slot, a: a.slot, w });
  const goal = S.mode === "team" ? FC.WIN_TEAM : FC.WIN_FFA, sc = S.mode === "team" ? S.players.filter((q) => q.team === a.team).reduce((s, q) => s + q.k, 0) : a.k;
  if (sc >= goal) fEnd(S);
}
function fEnd(S) {
  if (S.over) return; S.over = true;
  if (S.mode === "team") { const t = [0, 1].map((k) => S.players.filter((q) => q.team === k).reduce((s, q) => s + q.k, 0)); S.res = { team: t[0] === t[1] ? -1 : t[0] > t[1] ? 0 : 1, sc: t }; }
  else { const best = S.players.slice().sort((a, b) => b.k - a.k || a.d - b.d)[0]; const tie = S.players.filter((q) => q.k === best.k && q.d === best.d).length > 1; S.res = { win: tie ? -1 : best.slot }; }
}
// bắn theo 3 chiều: tia từ mắt theo hướng ngắm (xoay ngang + ngẩng/cúi); trúng chân / thân / đầu gây sát thương khác nhau
function fZone(y) { return y >= FC.HEAD_Y ? 2 : y >= FC.LEG_Y ? 1 : 0; }
function fShoot(S, p, W) {
  W = W || F_W[0];
  const hits = new Map();
  for (let i = 0; i < (W.pel || 1); i++) fShot1(S, p, W, hits, i === 0);
  for (const [q, d] of hits) fDamage(S, q, p, d.dmg, d.head ? 2 : 0);
}
function fShot1(S, p, W, hits, first) {
  const k = p.bot ? (W.id === "sniper" ? 6 : 2.4) : 1, sp = W.spread, a = p.yaw + (S.rng() - 0.5) * 2 * sp * k, fx = -Math.sin(a), fz = -Math.cos(a);
  const pt = Math.max(-FC.PITCH, Math.min(FC.PITCH, (+p.pitch || 0) + (S.rng() - 0.5) * 2 * sp * k)), sl = Math.tan(pt), E = FC.EYE;
  let bt = fRay(S.g, p.x, p.z, fx, fz, W.range), best = null, by = 0;
  if (sl < -1e-4) bt = Math.min(bt, E / -sl); // trúng sàn
  for (const q of S.players) {
    if (q === p || q.st || fAlly(S, p, q)) continue;
    const ox = q.x - p.x, oz = q.z - p.z, t = ox * fx + oz * fz; if (t < 0) continue;
    const d2 = ox * ox + oz * oz - t * t, r = 0.45; if (d2 > r * r) continue;
    const h = Math.sqrt(r * r - d2), t0 = Math.max(0, t - h), t1 = t + h;
    // đoạn tia nằm trong hình trụ của nhân vật, tìm điểm đầu tiên có độ cao 0..BODY_H
    let lo = t0, hi = t1;
    if (Math.abs(sl) > 1e-6) { const ta = (0 - E) / sl, tb = (FC.BODY_H - E) / sl; lo = Math.max(lo, Math.min(ta, tb)); hi = Math.min(hi, Math.max(ta, tb)); }
    else if (E < 0 || E > FC.BODY_H) continue;
    if (lo > hi || lo >= bt) continue;
    bt = lo; best = q; by = E + sl * lo;
  }
  const zone = best ? fZone(by) : -1, ey = Math.max(0, E + sl * bt);
  const dmg = best ? W.dmg[zone] : 0;
  fEv(S, { k: "s", s: p.slot, x: +(p.x + fx * bt).toFixed(2), z: +(p.z + fz * bt).toFixed(2), y: +ey.toFixed(2), h: best ? best.slot : -1, zn: zone, d: dmg, w: p.w, ...(first ? {} : { q: 1 }) });
  if (best) { const o = hits.get(best) || { dmg: 0, head: false }; o.dmg += dmg; o.head = o.head || zone === 2; hits.set(best, o); }
}
/* ---- lựu đạn: bay theo hướng ngắm, nảy khi chạm tường/sàn, nổ sau GR_FUSE ms ---- */
function fThrow(S, p, pitch) {
  if (p.st || !(p.gr > 0) || p.gcd > 0) return false;
  p.gr--; p.gcd = FC.GR_CD; p.sp = 0;
  const pt = Math.max(-0.3, Math.min(1.1, (pitch === undefined ? +p.pitch || 0 : pitch) + 0.18)), v = FC.GR_V, fx = -Math.sin(p.yaw), fz = -Math.cos(p.yaw);
  S.grens.push({ id: ++S.gid, s: p.slot, x: p.x + fx * 0.5, z: p.z + fz * 0.5, y: FC.EYE + 0.1, vx: fx * v * Math.cos(pt), vz: fz * v * Math.cos(pt), vy: v * Math.sin(pt) + 2.2, t: FC.GR_FUSE });
  fEv(S, { k: "gt", s: p.slot });
  return true;
}
function fGrenStep(S, dt) {
  const T = dt / 1000;
  for (const g of S.grens.slice()) {
    g.t -= dt;
    for (let k = 0; k < 2; k++) {
      const h = T / 2; g.vy -= 18 * h;
      const nx = g.x + g.vx * h, nz = g.z + g.vz * h;
      if (fSolid(S.g, Math.floor(nx / FC.S), Math.floor(g.z / FC.S))) g.vx *= -0.5; else g.x = nx;
      if (fSolid(S.g, Math.floor(g.x / FC.S), Math.floor(nz / FC.S))) g.vz *= -0.5; else g.z = nz;
      g.y += g.vy * h;
      if (g.y < 0.12) { g.y = 0.12; g.vy = Math.abs(g.vy) * 0.38; g.vx *= 0.62; g.vz *= 0.62; if (g.vy < 0.8) g.vy = 0; }
    }
    if (g.t <= 0) { S.grens.splice(S.grens.indexOf(g), 1); fBlast(S, g); }
  }
}
function fBlast(S, g) {
  const a = S.players[g.s];
  fEv(S, { k: "g", s: g.s, x: +g.x.toFixed(2), z: +g.z.toFixed(2) });
  if (!a) return;
  for (const q of S.players) {
    if (q.st || (q !== a && fAlly(S, a, q))) continue;
    const dx = q.x - g.x, dz = q.z - g.z, d = Math.max(Math.abs(dx), Math.abs(dz)) / FC.S; // khoảng cách theo ô, vùng vuông 4×4 ô
    if (d > FC.GR_HALF) continue;
    const dist = Math.hypot(dx, dz); if (dist > 0.2 && fRay(S.g, g.x, g.z, dx / dist, dz / dist, dist) < dist - 0.3) continue; // tường chắn sức nổ
    const dmg = fGrDmg(d); if (!dmg) continue;
    fDamage(S, q, a, q === a ? Math.round(dmg / 2) : dmg, 3);
  }
}
function fStab(S, p) {
  const fx = -Math.sin(p.yaw), fz = -Math.cos(p.yaw); let hit = null, bd = 1e9;
  for (const q of S.players) {
    if (q === p || q.st || fAlly(S, p, q)) continue;
    const dx = q.x - p.x, dz = q.z - p.z, d = Math.hypot(dx, dz); if (d > FC.KNIFE_RANGE || d >= bd) continue;
    if ((dx * fx + dz * fz) / (d || 1) < 0.55) continue;
    if (fRay(S.g, p.x, p.z, dx / (d || 1), dz / (d || 1), d) < d - 0.05) continue;
    hit = q; bd = d;
  }
  fEv(S, { k: "k", s: p.slot, h: hit ? hit.slot : -1 });
  if (hit) { fEv(S, { k: "kd", s: p.slot, h: hit.slot, d: FC.KNIFE_DMG }); fDamage(S, hit, p, FC.KNIFE_DMG, 1); }
}
function fReload(S, p) { const W = F_W[p.w]; if (W.mag && !p.rel && p.mags[p.w] < W.mag && (W.inf || p.res > 0) && !p.st) { p.rel = W.rel; p.relW = p.w; fEv(S, { k: "r", s: p.slot }); } }
function fStep(S, dt) {
  if (S.over) return;
  S.t += dt;
  for (const k of S.picks) if (k.cd > 0) k.cd -= dt;
  for (const k of S.meds) if (k.cd > 0) k.cd -= dt;
  fGrenStep(S, dt);
  for (const p of S.players) {
    if (p.st) { p.dt -= dt; if (p.dt <= 0) fSpawn(S, p); continue; }
    if (p.bot) fBot(S, p, dt);
    p.cd -= dt; if (p.sp > 0) p.sp -= dt; if (p.gcd > 0) p.gcd -= dt;
    if (p.rel > 0) { if (p.relW !== p.w) p.rel = 0; else { p.rel -= dt; if (p.rel <= 0) { const W = F_W[p.w], n = Math.min(W.mag - p.mags[p.w], W.inf ? 999 : p.res); p.mags[p.w] += n; if (!W.inf) p.res -= n; p.rel = 0; } } }
    if (F_W[p.w].mag && p.mags[p.w] === 0 && !p.rel) fReload(S, p);
    if (p.gThrow) { fThrow(S, p, p.gPitch); p.gThrow = 0; }
    if (!p.fire) p.lock = 0; // sniper: mỗi phát phải nhả nút bắn rồi bấm lại
    if (p.fire && p.cd <= 0 && !(F_W[p.w].semi && p.lock)) {
      p.sp = 0; const W = F_W[p.w];
      if (p.w === 1) { p.cd = FC.KNIFE_CD; fStab(S, p); }
      else if (p.mags[p.w] > 0 && !p.rel) { p.cd = Math.max(p.cd, -dt) + W.cd; p.mags[p.w]--; fShoot(S, p, W); if (W.semi) p.lock = 1; }
    }
    if (p.cd < -200) p.cd = 0;
    for (const k of S.picks) if (k.cd <= 0 && (p.res < FC.RES_MAX || p.gr < FC.GR_MAX) && Math.hypot(k.x - p.x, k.z - p.z) < 1.15) { const g0 = p.gr; p.res = Math.min(FC.RES_MAX, p.res + FC.PICK); p.gr = Math.min(FC.GR_MAX, p.gr + 1); k.cd = FC.PICK_CD; fEv(S, { k: "p", s: p.slot, g: p.gr > g0 ? 1 : 0 }); }
    for (const k of S.meds) if (k.cd <= 0 && p.hp < FC.HP && Math.hypot(k.x - p.x, k.z - p.z) < 1.15) { const h0 = p.hp; p.hp = Math.min(FC.HP, p.hp + FC.MED); k.cd = FC.MED_CD; fEv(S, { k: "m", s: p.slot, n: Math.round(p.hp - h0) }); }
  }
  if (S.t >= FC.LIMIT) fEnd(S);
}
/* ---- máy chơi cùng ---- */
function fPath(S, sx, sy, tx, ty) {
  const N = FC.N, prev = new Int16Array(N * N).fill(-1), s0 = sy * N + sx, goal = ty * N + tx, q = [s0]; prev[s0] = s0;
  for (let h = 0; h < q.length; h++) { const i = q[h]; if (i === goal) break; const x = i % N, y = (i / N) | 0; for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const nx = x + dx, ny = y + dy; if (nx < 0 || ny < 0 || nx >= N || ny >= N) continue; const j = ny * N + nx; if (prev[j] < 0 && S.g[j] === ".") { prev[j] = i; q.push(j); } } }
  if (prev[goal] < 0) return [];
  const out = []; for (let i = goal; i !== s0; i = prev[i]) out.push(i); return out.reverse();
}
function fBot(S, p, dt) {
  const ai = p.ai, cell = (o) => [Math.max(0, Math.min(FC.N - 1, Math.floor(o.x / FC.S))), Math.max(0, Math.min(FC.N - 1, Math.floor(o.z / FC.S)))];
  let tgt = null, td = 1e9;
  for (const q of S.players) { if (q === p || q.st || fAlly(S, p, q)) continue; const d = Math.hypot(q.x - p.x, q.z - p.z); if (d < td) { td = d; tgt = q; } }
  ai.t = (ai.t || 0) - dt; ai.react = (ai.react || 0) - dt;
  const see = tgt && td < F_W[0].range * 0.75 && fRay(S.g, p.x, p.z, (tgt.x - p.x) / td, (tgt.z - p.z) / td, td) >= td - 0.3;
  if (see && !ai.saw) ai.react = 280 + S.rng() * 320; ai.saw = see;
  // chọn vũ khí: sát người thì dao, gần thì shotgun, còn lại súng trường, hết đạn thì súng lục
  const has = (w) => p.mags[w] > 0 || (!F_W[w].inf && p.res > 0) || F_W[w].inf;
  let ww = see && td < 1.4 ? 1 : see && td < 5 && has(3) ? 3 : has(0) && (p.mags[0] > 0 || p.res > 0) ? 0 : 2;
  if (ww !== p.w && !(p.rel && ww !== 1 && p.w !== 1 && ai.wt > 0)) { p.w = ww; p.rel = 0; ai.wt = 600; } ai.wt = (ai.wt || 0) - dt;
  // thỉnh thoảng ném lựu đạn khi đối thủ ở tầm trung
  ai.gt = (ai.gt || 2500 + S.rng() * 4000) - dt;
  if (ai.gt <= 0) { ai.gt = 4000 + S.rng() * 5000; if (see && td > 5 && td < 15 && p.gr > 0 && S.rng() < 0.55) { let bp = 0, be = 1e9; for (let a = -0.2; a <= 1.0; a += 0.05) { const e = Math.abs(fGrReach(a) - td); if (e < be) { be = e; bp = a; } } p.yaw = fYawTo(tgt.x - p.x, tgt.z - p.z); fThrow(S, p, bp - 0.18); } }
  if (ai.t <= 0) {
    ai.t = 380 + S.rng() * 260;
    let goal = null;
    if (p.hp < FC.HP * 0.4) { let bd = 1e9; for (const k of S.meds) { if (k.cd > 0) continue; const d = Math.hypot(k.x - p.x, k.z - p.z); if (d < bd && d < 18) { bd = d; goal = k; } } }
    if (!goal && p.res < 25 && p.mags[0] < 8) { let bd = 1e9; for (const k of S.picks) { if (k.cd > 0) continue; const d = Math.hypot(k.x - p.x, k.z - p.z); if (d < bd) { bd = d; goal = k; } } }
    if (!goal) goal = tgt || { x: (FC.N / 2) * FC.S, z: (FC.N / 2) * FC.S };
    const a = cell(p), b = cell(goal); ai.path = fPath(S, a[0], a[1], b[0], b[1]); ai.str = S.rng() < 0.5 ? -1 : 1;
  }
  let want = null, mx = 0, mz = 0;
  if (see) {
    want = fYawTo(tgt.x - p.x, tgt.z - p.z);
    if (td > (p.w === 1 ? 0.9 : p.w === 3 ? 3 : 6)) { const n = ai.path && ai.path[0]; if (n !== undefined) { mx = ((n % FC.N) + 0.5) * FC.S - p.x; mz = (((n / FC.N) | 0) + 0.5) * FC.S - p.z; } }
    else { const fx = -Math.sin(p.yaw), fz = -Math.cos(p.yaw); mx = Math.cos(p.yaw) * ai.str; mz = -Math.sin(p.yaw) * ai.str; if (p.w) { mx += fx; mz += fz; } }
  } else if (ai.path && ai.path.length) {
    const n = ai.path[0], cx = ((n % FC.N) + 0.5) * FC.S, cz = (((n / FC.N) | 0) + 0.5) * FC.S;
    mx = cx - p.x; mz = cz - p.z; if (Math.hypot(mx, mz) < 0.3) ai.path.shift();
    want = fYawTo(mx, mz);
  }
  if (want !== null) { const d = fAng(want - p.yaw), rate = 3.4 * dt / 1000; p.yaw += Math.max(-rate, Math.min(rate, d)); }
  const len = Math.hypot(mx, mz);
  if (len > 0.01) { const sp = F_W[p.w].spd * 0.85 * dt / 1000; const before = [p.x, p.z]; fMove(S.g, p, mx / len * sp, mz / len * sp); if (Math.hypot(p.x - before[0], p.z - before[1]) < sp * 0.2) { ai.str = -(ai.str || 1); ai.t = 0; } }
  const aimOk = see && Math.abs(fAng(fYawTo(tgt.x - p.x, tgt.z - p.z) - p.yaw)) < (p.w === 1 ? 0.5 : p.w === 3 ? 0.22 : 0.14) && ai.react <= 0;
  p.pitch = see && tgt ? Math.atan2(0.4 + S.rng() * 0.75 - FC.EYE, Math.max(1, td)) : 0;
  ai.bt = (ai.bt || 0) + dt; if (ai.bt > 1300) ai.bt = 0;
  p.fire = !!(aimOk && (p.w === 1 ? td < FC.KNIFE_RANGE : td < F_W[p.w].range && ai.bt < 750));
  if (!p.fire && p.w !== 1 && p.mags[p.w] < F_W[p.w].mag * 0.3 && !see) fReload(S, p);
}
// tầm ném lựu đạn (bỏ qua nảy) theo góc ngẩng: để máy chơi cùng chọn góc ném
function fGrReach(a) { const pt = a + 0.18, v = FC.GR_V, vx = v * Math.cos(pt), vy = v * Math.sin(pt) + 2.2, y0 = FC.EYE + 0.1, t = (vy + Math.sqrt(vy * vy + 2 * 18 * y0)) / 18; return vx * t + 0.5; }
function fSnap(S) {
  return { t: Math.round(S.t), p: S.players.map((p) => [+p.x.toFixed(2), +p.z.toFixed(2), +p.yaw.toFixed(3), Math.max(0, Math.round(p.hp)), p.w, p.st, p.mags[p.w], p.res, p.k, p.d, p.rel > 0 ? 1 : 0, p.fire && !p.st ? 1 : 0, p.rs, p.st ? Math.max(0, Math.ceil(p.dt / 1000)) : 0, p.sp > 0 ? 1 : 0, p.gr || 0, 0, p.mags.slice()]),
    a: S.picks.map((k) => (k.cd > 0 ? 0 : 1)), m: S.meds.map((k) => (k.cd > 0 ? 0 : 1)), g: S.grens.map((g) => [+g.x.toFixed(2), +g.y.toFixed(2), +g.z.toFixed(2)]), e: S.ev.filter((e) => S.t - e.at < 450), f: S.feed.slice(), o: S.over ? 1 : 0, r: S.res };
}
function fMeta(S) { return S.players.map((p) => ({ id: p.id, name: p.name, team: p.team, slot: p.slot, bot: p.bot, ...(p.cos ? { cos: p.cos } : {}) })); }

/* ---- âm thanh ngắn ---- */
let fSndN = 0, fSndT = 0;
function fSnd(kind, vol = 1) {
  if (muted) return;
  const now = performance.now(); if (now - fSndT > 1000) { fSndT = now; fSndN = 0; } if (++fSndN > 22) return;
  try {
    actx = actx || new (window.AudioContext || window.webkitAudioContext)();
    const t = actx.currentTime, o = actx.createOscillator(), g = actx.createGain();
    const P = { shot: ["square", 210, 70, 0.07, 0.05], knife: ["triangle", 700, 180, 0.12, 0.05], hit: ["triangle", 1250, 1250, 0.06, 0.06], reload: ["square", 520, 380, 0.05, 0.03], pick: ["triangle", 880, 1320, 0.12, 0.06], hurt: ["sawtooth", 160, 110, 0.12, 0.05], boom: ["sawtooth", 120, 28, 0.55, 0.16], heal: ["sine", 520, 1040, 0.25, 0.07], sniper: ["square", 140, 40, 0.18, 0.08], shotgun: ["sawtooth", 180, 50, 0.16, 0.09], pistol: ["square", 320, 110, 0.06, 0.05], throw: ["triangle", 300, 600, 0.1, 0.04] }[kind];
    if (!P) return;
    o.type = P[0]; o.frequency.setValueAtTime(P[1], t); o.frequency.exponentialRampToValueAtTime(P[2], t + P[3]);
    g.gain.setValueAtTime(P[4] * vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + P[3]);
    o.connect(g).connect(actx.destination); o.start(t); o.stop(t + P[3] + 0.02);
  } catch (e) {}
}

/* ---- dựng cảnh 3D ---- */
let F3 = null;
function fTex(THREE, draw, w = 128, h = 128) { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.anisotropy = 4; return t; }
function fNameTag(THREE, text, col) {
  const tex = fTex(THREE, (g, w, h) => { g.font = "800 34px Nunito, sans-serif"; const tw = Math.min(w - 8, g.measureText(text).width + 28); g.fillStyle = "rgba(20,16,50,.72)"; rr(g, (w - tw) / 2, 8, tw, 48, 22); g.fill(); g.fillStyle = col; g.fillRect((w - tw) / 2 + 12, 28, 10, 10); g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(text, w / 2 + 8, 33, w - 50); }, 320, 64);
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, depthTest: true, transparent: true })); sp.scale.set(1.9, 0.38, 1); sp.position.y = 2.12; return sp;
}
/* ---- mô hình 3D: nhân vật chibi, súng sơn, dao ---- */
const F_HAIR = ["#3b2a20", "#1f1b24", "#6b3e1f", "#c98b3a", "#2a2f4a", "#5a2d1a", "#141414", "#8a5a2b"];
let fMatC = null;
function fMats(THREE) {
  if (fMatC && fMatC.T === THREE) return fMatC;
  const gm = new THREE.DataTexture(new Uint8Array([110, 110, 110, 255, 185, 185, 185, 255, 255, 255, 255, 255]), 3, 1, THREE.RGBAFormat);
  gm.minFilter = gm.magFilter = THREE.NearestFilter; gm.generateMipmaps = false; gm.needsUpdate = true;
  const cache = new Map(), get = (k, mk) => { if (!cache.has(k)) cache.set(k, mk()); return cache.get(k); };
  fMatC = { T: THREE,
    toon: (c) => get("t" + c, () => new THREE.MeshToonMaterial({ color: c, gradientMap: gm })),
    std: (c, m, r) => get("s" + c + m + r, () => new THREE.MeshStandardMaterial({ color: c, metalness: m, roughness: r })),
    basic: (c) => get("b" + c, () => new THREE.MeshBasicMaterial({ color: c })) };
  return fMatC;
}
function fPart(parent, geo, mat, x, y, z, rx, ry, rz, sx, sy, sz) {
  const o = new THREE_REF.Mesh(geo, mat); o.position.set(x || 0, y || 0, z || 0); o.rotation.set(rx || 0, ry || 0, rz || 0);
  if (sx) o.scale.set(sx, sy || sx, sz || sx); parent.add(o); return o;
}
let THREE_REF = null;
/* súng sơn: báng, thân, nòng có ống che, hộp đạn tròn trên đầu, bình hơi, tay cầm, vòng cò. Hướng bắn: −Z, gốc toạ độ ở tay cầm */
/* vật liệu thân súng theo skin: màu trơn hoặc hoa văn (rằn ri, hổ vằn, thiên hà, neon, cầu vồng, kim cương) */
const fSkinMatC = new Map();
function fSkinMat(THREE, sk) {
  const M = fMats(THREE);
  if (!sk) return M.std("#4a5266", 0.3, 0.45);
  if (typeof sk === "string") return M.std(sk, 0.55, 0.3);
  if (!sk.p) return M.std(sk.c, 0.55, 0.3);
  const key = sk.id + (THREE === THREE_REF ? "" : "x"); if (fSkinMatC.has(key) && fSkinMatC.get(key).T === THREE) return fSkinMatC.get(key).m;
  const r = bRng(sk.id.length * 977 + 13);
  const tex = fTex(THREE, (c, w, h) => {
    if (sk.p === "camo") { c.fillStyle = "#5d6b3a"; c.fillRect(0, 0, w, h); for (const col of ["#8a7d4e", "#2f3a22", "#a39a6a"]) for (let i = 0; i < 9; i++) { c.fillStyle = col; c.beginPath(); c.ellipse(r() * w, r() * h, 8 + r() * 18, 6 + r() * 12, r() * 3, 0, 7); c.fill(); } }
    else if (sk.p === "tiger") { c.fillStyle = "#f08a1c"; c.fillRect(0, 0, w, h); c.strokeStyle = "#1d1a16"; c.lineWidth = 7; for (let x = -40; x < w + 40; x += 22) { c.beginPath(); c.moveTo(x, 0); c.quadraticCurveTo(x + 18, h / 2, x - 6, h); c.stroke(); } }
    else if (sk.p === "galaxy") { const gr = c.createLinearGradient(0, 0, w, h); gr.addColorStop(0, "#1b1446"); gr.addColorStop(0.5, "#5a2d9a"); gr.addColorStop(1, "#1d4f8a"); c.fillStyle = gr; c.fillRect(0, 0, w, h); for (let i = 0; i < 60; i++) { c.fillStyle = r() < 0.2 ? "#ff9be6" : "#ffffff"; c.fillRect(r() * w, r() * h, 1.5 + r() * 2, 1.5 + r() * 2); } }
    else if (sk.p === "neon") { c.fillStyle = "#16192b"; c.fillRect(0, 0, w, h); c.lineWidth = 4; for (let x = 6; x < w; x += 24) { c.strokeStyle = (x / 24) % 2 < 1 ? "#39ff88" : "#ff3df2"; c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke(); } }
    else if (sk.p === "rainbow") { const gr = c.createLinearGradient(0, 0, w, 0); ["#ff5a5f", "#ffb020", "#ffe14d", "#22b573", "#3a8dff", "#a05cff"].forEach((col, i) => gr.addColorStop(i / 5, col)); c.fillStyle = gr; c.fillRect(0, 0, w, h); }
    else { c.fillStyle = "#bfefff"; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 16) for (let x = 0; x < w; x += 16) { c.fillStyle = (x + y) % 32 ? "#e9fbff" : "#8fd9f0"; c.beginPath(); c.moveTo(x + 8, y); c.lineTo(x + 16, y + 8); c.lineTo(x + 8, y + 16); c.lineTo(x, y + 8); c.fill(); } }
  });
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  const m = new THREE.MeshStandardMaterial({ map: tex, metalness: sk.p === "diamond" || sk.p === "neon" ? 0.5 : 0.25, roughness: sk.p === "diamond" ? 0.15 : 0.45, emissive: sk.p === "neon" ? 0x112211 : 0x000000 });
  fSkinMatC.set(key, { T: THREE, m }); return m;
}
function fGun(THREE, col, bodyCol) {
  THREE_REF = THREE; const M = fMats(THREE), g = new THREE.Group();
  const body = fSkinMat(THREE, bodyCol), metal = M.std("#c2cad6", 0.4, 0.3), black = M.std("#17191f", 0.2, 0.65), acc = M.std(col, 0.15, 0.4);
  const C = (r1, r2, h, s) => new THREE.CylinderGeometry(r1, r2, h, s || 14), B = (x, y, z) => new THREE.BoxGeometry(x, y, z);
  fPart(g, B(0.075, 0.11, 0.34), body, 0, 0.03, -0.08);                         // thân
  fPart(g, B(0.08, 0.025, 0.3), acc, 0, -0.03, -0.08);                         // sọc màu đội
  fPart(g, C(0.019, 0.019, 0.44), metal, 0, 0.045, -0.44, Math.PI / 2);        // nòng
  fPart(g, C(0.034, 0.034, 0.17, 16), body, 0, 0.045, -0.3, Math.PI / 2);      // ống che nòng
  for (const z of [-0.25, -0.3, -0.35]) fPart(g, C(0.036, 0.036, 0.012, 16), black, 0, 0.045, z, Math.PI / 2);
  fPart(g, C(0.028, 0.024, 0.045), black, 0, 0.045, -0.67, Math.PI / 2);      // đầu nòng
  fPart(g, B(0.03, 0.018, 0.24), black, 0, 0.093, -0.07);                     // ray ngắm thấp
  fPart(g, B(0.04, 0.03, 0.03), black, 0, 0.11, 0.03);                         // điểm ngắm sau
  fPart(g, B(0.05, 0.15, 0.07), black, 0, -0.085, 0.04, -0.28);                // tay cầm
  for (const y of [-0.06, -0.1, -0.14]) fPart(g, B(0.054, 0.012, 0.072), body, 0, y, 0.04 + (y + 0.06) * -0.28, -0.28);
  fPart(g, new THREE.TorusGeometry(0.038, 0.007, 6, 14, Math.PI), black, 0, -0.025, -0.045, 0, Math.PI / 2, Math.PI);  // vòng cò
  fPart(g, B(0.012, 0.04, 0.012), metal, 0, -0.035, -0.04, 0.3);              // cò
  fPart(g, B(0.045, 0.1, 0.055), black, 0, -0.055, -0.26);                     // tay đỡ trước
  fPart(g, B(0.055, 0.09, 0.2), body, 0, 0.0, 0.18);                            // báng
  fPart(g, B(0.06, 0.13, 0.03), black, 0, -0.015, 0.29);                        // đệm vai
  fPart(g, C(0.034, 0.034, 0.2), metal, 0, -0.09, 0.17, Math.PI / 2);          // bình hơi
  fPart(g, C(0.036, 0.036, 0.03), acc, 0, -0.09, 0.075, Math.PI / 2);
  fPart(g, B(0.02, 0.04, 0.02), black, 0, 0.1, -0.2);                           // đầu ngắm
  const flash = fPart(g, new THREE.SphereGeometry(0.06, 10, 8), M.basic("#fff3a0"), 0, 0.045, -0.72, 0, 0, 0, 1, 1, 1.8); flash.visible = false;
  return { g, flash };
}
/* súng lục, shotgun, sniper: cùng gốc toạ độ ở tay cầm, nòng hướng −Z */
function fPistol(THREE, col, sk) {
  THREE_REF = THREE; const M = fMats(THREE), g = new THREE.Group(), body = fSkinMat(THREE, sk), black = M.std("#17191f", 0.2, 0.65), metal = M.std("#c2cad6", 0.4, 0.3), acc = M.std(col, 0.15, 0.4);
  const B = (x, y, z) => new THREE.BoxGeometry(x, y, z);
  fPart(g, B(0.06, 0.07, 0.26), body, 0, 0.05, -0.1);                 // khối trượt
  fPart(g, B(0.062, 0.012, 0.2), acc, 0, 0.012, -0.1);
  fPart(g, new THREE.CylinderGeometry(0.014, 0.014, 0.06, 10), metal, 0, 0.055, -0.25, Math.PI / 2);
  fPart(g, B(0.05, 0.14, 0.065), black, 0, -0.05, 0.0, -0.22);         // báng cầm
  fPart(g, new THREE.TorusGeometry(0.03, 0.006, 6, 12, Math.PI), black, 0, -0.005, -0.06, 0, Math.PI / 2, Math.PI);
  fPart(g, B(0.016, 0.02, 0.016), black, 0, 0.095, -0.2);
  const flash = fPart(g, new THREE.SphereGeometry(0.045, 10, 8), M.basic("#fff3a0"), 0, 0.055, -0.3, 0, 0, 0, 1, 1, 1.6); flash.visible = false;
  return { g, flash };
}
function fShotgun(THREE, col, sk) {
  THREE_REF = THREE; const M = fMats(THREE), g = new THREE.Group(), body = fSkinMat(THREE, sk), black = M.std("#17191f", 0.2, 0.65), metal = M.std("#9aa3b0", 0.5, 0.3), wood = M.std("#7a4a26", 0.05, 0.7), acc = M.std(col, 0.15, 0.4);
  const B = (x, y, z) => new THREE.BoxGeometry(x, y, z), C = (r, h) => new THREE.CylinderGeometry(r, r, h, 14);
  fPart(g, B(0.08, 0.1, 0.26), body, 0, 0.03, -0.05);
  fPart(g, C(0.024, 0.62), metal, 0, 0.06, -0.48, Math.PI / 2);        // nòng to
  fPart(g, C(0.02, 0.5), black, 0, 0.015, -0.42, Math.PI / 2);         // ống tiếp đạn
  fPart(g, B(0.07, 0.07, 0.18), wood, 0, 0.01, -0.36);                 // tay kéo
  fPart(g, B(0.082, 0.02, 0.2), acc, 0, -0.025, -0.05);
  fPart(g, B(0.05, 0.13, 0.06), black, 0, -0.07, 0.07, -0.3);
  fPart(g, B(0.06, 0.1, 0.26), wood, 0, -0.01, 0.22);                  // báng gỗ
  const flash = fPart(g, new THREE.SphereGeometry(0.09, 10, 8), M.basic("#ffd27a"), 0, 0.06, -0.82, 0, 0, 0, 1.3, 1.3, 1.6); flash.visible = false;
  return { g, flash };
}
function fSniper(THREE, col, sk) {
  THREE_REF = THREE; const M = fMats(THREE), g = new THREE.Group(), body = fSkinMat(THREE, sk), black = M.std("#17191f", 0.2, 0.65), metal = M.std("#c2cad6", 0.4, 0.3), glass = M.std("#5ad7ff", 0.6, 0.1), acc = M.std(col, 0.15, 0.4);
  const B = (x, y, z) => new THREE.BoxGeometry(x, y, z), C = (r, h) => new THREE.CylinderGeometry(r, r, h, 14);
  fPart(g, B(0.07, 0.09, 0.4), body, 0, 0.03, -0.06);
  fPart(g, C(0.016, 0.8), metal, 0, 0.045, -0.62, Math.PI / 2);        // nòng dài
  fPart(g, C(0.026, 0.07), black, 0, 0.045, -1.02, Math.PI / 2);       // giảm thanh
  fPart(g, C(0.034, 0.26), black, 0, 0.13, -0.08, Math.PI / 2);        // ống ngắm
  fPart(g, C(0.04, 0.03), black, 0, 0.13, -0.22, Math.PI / 2); fPart(g, C(0.03, 0.005), glass, 0, 0.13, -0.236, Math.PI / 2);
  fPart(g, B(0.03, 0.05, 0.03), black, 0, 0.09, -0.12); fPart(g, B(0.03, 0.05, 0.03), black, 0, 0.09, -0.02);
  fPart(g, B(0.072, 0.016, 0.3), acc, 0, -0.02, -0.06);
  fPart(g, B(0.05, 0.14, 0.06), black, 0, -0.08, 0.08, -0.3);
  fPart(g, B(0.06, 0.12, 0.28), body, 0, -0.01, 0.3); fPart(g, B(0.065, 0.14, 0.03), black, 0, -0.02, 0.45);
  for (const sx of [-1, 1]) fPart(g, C(0.008, 0.22), black, sx * 0.04, -0.08, -0.4, 0.35 * sx, 0, 0.3 * sx); // chân chống
  const flash = fPart(g, new THREE.SphereGeometry(0.05, 10, 8), M.basic("#fff3a0"), 0, 0.045, -1.08, 0, 0, 0, 1, 1, 1.8); flash.visible = false;
  return { g, flash };
}
function fGrenade(THREE) {
  THREE_REF = THREE; const M = fMats(THREE), g = new THREE.Group();
  fPart(g, new THREE.SphereGeometry(0.09, 12, 10), M.std("#3d5a2a", 0.2, 0.6), 0, 0, 0, 0, 0, 0, 1, 1.15, 1);
  for (const y of [-0.04, 0, 0.04]) fPart(g, new THREE.TorusGeometry(0.088, 0.006, 6, 16), M.std("#2a3d1d", 0.2, 0.7), 0, y, 0, Math.PI / 2);
  fPart(g, new THREE.CylinderGeometry(0.03, 0.035, 0.05, 10), M.std("#9aa3b0", 0.6, 0.3), 0, 0.11, 0);
  fPart(g, new THREE.TorusGeometry(0.025, 0.005, 6, 12), M.std("#ffd23f", 0.6, 0.3), 0.04, 0.12, 0);
  return { g };
}
// bộ súng theo chỉ số vũ khí (1 = dao, để trống)
function fGuns(THREE, col, sk) { return [fGun(THREE, col, sk), null, fPistol(THREE, col, sk), fShotgun(THREE, col, sk), fSniper(THREE, col, sk)]; }
/* dao: lưỡi vát có mũi nhọn (đùn từ hình phẳng), chắn tay, cán quấn, chuôi tròn. Mũi dao hướng −Z */
function fKnife(THREE, blade) {
  THREE_REF = THREE; const M = fMats(THREE), g = new THREE.Group();
  const sh = new THREE.Shape(); sh.moveTo(0, 0.022); sh.lineTo(0.2, 0.022); sh.quadraticCurveTo(0.27, 0.02, 0.31, -0.004); sh.quadraticCurveTo(0.22, -0.032, 0.0, -0.028); sh.closePath();
  const geo = new THREE.ExtrudeGeometry(sh, { depth: 0.008, bevelEnabled: true, bevelThickness: 0.004, bevelSize: 0.004, bevelSegments: 1, curveSegments: 10 }); geo.translate(0, 0, -0.004);
  fPart(g, geo, M.std(blade || "#eef2f7", 0.35, 0.18), 0, 0, -0.01, 0, Math.PI / 2, 0);
  fPart(g, new THREE.BoxGeometry(0.0125, 0.006, 0.17), M.std("#b9c2cf", 0.4, 0.3), 0, 0.008, -0.1);     // rãnh máu
  fPart(g, new THREE.BoxGeometry(0.026, 0.085, 0.018), M.std("#3a3f4c", 0.7, 0.35), 0, -0.004, 0);      // chắn tay
  fPart(g, new THREE.CylinderGeometry(0.017, 0.02, 0.12, 12), M.std("#3b2618", 0.05, 0.75), 0, -0.004, 0.07, Math.PI / 2);
  for (const z of [0.035, 0.065, 0.095]) fPart(g, new THREE.TorusGeometry(0.019, 0.004, 6, 14), M.std("#1b1b1b", 0.1, 0.7), 0, -0.004, z);
  fPart(g, new THREE.SphereGeometry(0.022, 12, 10), M.std("#3a3f4c", 0.7, 0.35), 0, -0.004, 0.135);
  return { g };
}
/* nhân vật: dùng chính các tướng của trò Đại chiến phá trụ (mk3().hero), cầm súng sơn hoặc dao */
const F_SKINS = [
  { body: 0x3b4cca, light: 0x8fa0ff, dark: 0x26307f, cape: 0xffc23d, band: 0xff5fa2 },   // Kiếm sĩ Gió
  { body: 0xd8434b, light: 0xff9ea3, dark: 0x8f2430, cape: 0x2a2350, band: 0xffd84a },   // tướng đỏ
  { body: 0x2f9e5b, light: 0x9be0b0, dark: 0x1d6a3c, cape: 0xff7a3d, band: 0xffffff },   // Xạ thủ Lá
  { body: 0x7b4fd6, light: 0xc6a8ff, dark: 0x4a2c8f, cape: 0x3fd8c2, band: 0xffd84a },   // Pháp sư Sao
  { body: 0xf28c28, light: 0xffd09a, dark: 0xa85a12, cape: 0x3b4cca, band: 0xffffff },
  { body: 0x14a3b8, light: 0x9eeaf5, dark: 0x0b6676, cape: 0xff5fa2, band: 0xffd84a },
  { body: 0xe0559b, light: 0xffb3d6, dark: 0x93285e, cape: 0x2f9e5b, band: 0xffffff },
  { body: 0x8a6b4e, light: 0xd8c1a6, dark: 0x5a412b, cape: 0xffc23d, band: 0x3fd8c2 },
];
const F_TEAM_CAPES = [0xffc23d, 0x3fd8c2, 0xffffff, 0x2a2350];
function fSkin(m, mode) {
  const own = m && m.cos && fShopItem("skin", m.cos.skin);
  if (own) { if (mode !== "team") return own.c; const base = F_SKINS[m.team ? 0 : 1]; return { ...base, cape: own.c.cape, band: own.c.band }; }
  if (mode === "team") { const base = F_SKINS[m.team ? 0 : 1], k = Math.floor((m.slot || 0) / 2) % 4; return { ...base, cape: F_TEAM_CAPES[k], band: [0xffd84a, 0xff5fa2, 0x9be0b0, 0xffffff][k] }; }
  return F_SKINS[(m.slot || 0) % 8];
}
function fChar(THREE, col, name, slot, skin, cos) {
  THREE_REF = THREE;
  const g = new THREE.Group(), inner = new THREE.Group(); inner.rotation.y = Math.PI; inner.scale.setScalar(0.78); g.add(inner);
  const h = mk3(THREE).hero("sword", skin || F_SKINS[(slot || 0) % 8]); inner.add(h.g);
  h.wHolder.clear ? h.wHolder.clear() : h.wHolder.children.slice().forEach((c) => h.wHolder.remove(c));
  h.shield.visible = false;
  h.arms[1].rotation.set(-1.3, 0, -0.55); h.arms[0].rotation.set(-1.3, 0, 0.55);   // hai tay đưa ra trước giữ súng
  const arm = new THREE.Group(); arm.position.set(0.05, 0.86, 0.62); arm.rotation.y = Math.PI; inner.add(arm);
  const gi = cos && fShopItem("gun", cos.gun), ki = cos && fShopItem("knife", cos.knife);
  const guns = fGuns(THREE, col, gi || null).map((x, i) => { if (!x) return null; x.g.scale.setScalar(1.25); x.g.visible = i === 0; arm.add(x.g); return x.g; });
  const gun = guns[0];
  const knife = fKnife(THREE, ki && ki.c).g; knife.scale.setScalar(1.7); knife.position.set(0.05, 0, 0); knife.visible = false; arm.add(knife);
  const tag = fNameTag(THREE, name, col); tag.position.y = 1.78; g.add(tag);
  const legs = h.legs;
  return { g, legs, gun, guns, knife, arm, tag, walk: 0, hero: h };
}
/* súng và dao nhìn từ góc thứ nhất, có tay áo màu đội và bàn tay */
function fViewModel(THREE, col, sk, cos) {
  const gi = cos && fShopItem("gun", cos.gun), ki = cos && fShopItem("knife", cos.knife);
  THREE_REF = THREE; const M = fMats(THREE), vm = new THREE.Group(), skin = M.toon("#ffd6b0"), sleeve = M.toon(sk ? "#" + sk.body.toString(16).padStart(6, "0") : col || "#5b8cff"), glove = skin;
  const GS = fGuns(THREE, col || "#5b8cff", gi || null), G = GS[0], gun = G.g;
  fPart(gun, new THREE.SphereGeometry(0.05, 14, 10), glove, 0.005, -0.1, 0.05, 0, 0, 0, 1, 1.25, 1.1);      // tay phải ở tay cầm
  fPart(gun, new THREE.CylinderGeometry(0.06, 0.07, 0.38, 14), sleeve, 0.04, -0.2, 0.22, 1.05, 0, 0.12);
  fPart(gun, new THREE.SphereGeometry(0.05, 14, 10), glove, -0.01, -0.09, -0.26, 0, 0, 0, 1.1, 1, 1.3);    // tay trái đỡ trước
  fPart(gun, new THREE.CylinderGeometry(0.055, 0.065, 0.4, 14), sleeve, -0.12, -0.2, -0.12, 0.9, 0, -0.75);
  gun.position.set(0.25, -0.25, -0.52); gun.rotation.y = 0.05; vm.add(gun);
  // súng phụ: tay cầm đơn giản
  const extra = [null, null];
  for (const i of [2, 3, 4]) {
    const X = GS[i], gg = X.g;
    fPart(gg, new THREE.SphereGeometry(0.05, 14, 10), glove, 0.005, -0.08, 0.03, 0, 0, 0, 1, 1.25, 1.1);
    fPart(gg, new THREE.CylinderGeometry(0.06, 0.07, 0.38, 14), sleeve, 0.04, -0.2, 0.2, 1.05, 0, 0.12);
    if (i !== 2) { fPart(gg, new THREE.SphereGeometry(0.05, 14, 10), glove, -0.01, -0.03, i === 3 ? -0.36 : -0.3, 0, 0, 0, 1.1, 1, 1.3); fPart(gg, new THREE.CylinderGeometry(0.055, 0.065, 0.4, 14), sleeve, -0.12, -0.16, -0.18, 0.9, 0, -0.75); }
    gg.position.set(0.25, i === 2 ? -0.22 : -0.25, i === 2 ? -0.42 : -0.5); gg.rotation.y = 0.05; gg.visible = false; vm.add(gg); extra.push(X);
  }
  const GR = fGrenade(THREE).g; fPart(GR, new THREE.SphereGeometry(0.05, 14, 10), glove, 0.02, -0.06, 0.03); GR.position.set(0.22, -0.3, -0.45); GR.visible = false; vm.add(GR);
  const knife = new THREE.Group(), K = fKnife(THREE, ki && ki.c).g; K.scale.setScalar(1.15); knife.add(K);
  fPart(knife, new THREE.SphereGeometry(0.036, 14, 10), skin, 0, -0.008, 0.08, 0, 0, 0, 1, 1.1, 1.6);
  fPart(knife, new THREE.CylinderGeometry(0.045, 0.055, 0.34, 14), sleeve, 0.015, -0.05, 0.27, 1.35, 0, 0);
  knife.position.set(0.26, -0.24, -0.5); knife.rotation.set(0.15, 0.25, 0.2); knife.visible = false; vm.add(knife);
  const guns = [G, null, extra[2], extra[3], extra[4]];
  return { vm, gun, guns, gren: GR, knife, flash: G.flash, kick: 0, swing: 0, bob: 0, gt: 0, gb: { x: 0.25, y: -0.25, z: -0.52 } };
}
/* đồ hoạ bị mất giữa trận (điện thoại thu hồi GPU khi rời app, quá tải…): chờ trình duyệt khôi phục, không được thì dựng lại */
function fCtxLost(R) {
  clearTimeout(fCtxLost.t);
  fCtxLost.t = setTimeout(() => { fCtxLost.t = 0; if (F3 && F3.R === R) fRebuild(); }, 2500);
}
function fRebuild() {
  if (!FM || !F3) return;
  const old = F3, myFm = FM; F3 = null;
  try { old.R.dispose(); } catch (e) {}
  $("fMsg").textContent = "Đang dựng lại đồ hoạ 3D…"; $("fMsg").classList.add("on");
  fBuild3(myFm.seed, myFm.meta).then((r) => {
    if (FM !== myFm || !r) { if (r) r.R.dispose(); return; }
    F3 = r; fFit(); $("fMsg").classList.remove("on");
  }).catch(() => { if (FM === myFm) $("fMsg").textContent = "Đồ hoạ 3D bị gián đoạn. Bấm Thoát rồi vào lại trận nhé."; });
}
async function fBuild3(seed, meta) {
  const THREE = await three();
  if (!FM) return null;
  // mỗi trận dùng một khung vẽ mới: khung của trận trước đã bị tắt hẳn (forceContextLoss) nên không dựng lại được
  let canvas = $("fCanvas");
  if (canvas.dataset.used) { const c2 = canvas.cloneNode(false); delete c2.dataset.used; canvas.replaceWith(c2); canvas = c2; }
  canvas.dataset.used = "1";
  const R = new THREE.WebGLRenderer({ canvas, antialias: !B_COARSE, powerPreference: "high-performance" });
  canvas.addEventListener("webglcontextlost", (e) => { e.preventDefault(); fCtxLost(R); }, false);
  canvas.addEventListener("webglcontextrestored", () => { clearTimeout(fCtxLost.t); fCtxLost.t = 0; }, false);
  R.setPixelRatio(Math.min(window.devicePixelRatio || 1, B_COARSE ? 1.25 : 1.75));
  const scene = new THREE.Scene(); scene.background = new THREE.Color("#a9dcff"); scene.fog = new THREE.Fog("#a9dcff", 30, 95);
  scene.add(new THREE.HemisphereLight("#ffffff", "#6f8a55", 0.78));
  const sun = new THREE.DirectionalLight("#fff6e0", 0.75); sun.position.set(30, 50, 10); scene.add(sun);
  const W = FC.N * FC.S, g = fMap(seed);
  const floorTex = fTex(THREE, (c, w, h) => { c.fillStyle = "#9fd77c"; c.fillRect(0, 0, w, h); c.fillStyle = "#93cc70"; c.fillRect(0, 0, w / 2, h / 2); c.fillRect(w / 2, h / 2, w / 2, h / 2); c.strokeStyle = "rgba(255,255,255,.25)"; c.lineWidth = 2; c.strokeRect(1, 1, w - 2, h - 2); });
  floorTex.wrapS = floorTex.wrapT = THREE.RepeatWrapping; floorTex.repeat.set(FC.N / 2, FC.N / 2);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(W, W), new THREE.MeshLambertMaterial({ map: floorTex })); floor.rotation.x = -Math.PI / 2; floor.position.set(W / 2, 0, W / 2); scene.add(floor);
  const out = new THREE.Mesh(new THREE.PlaneGeometry(W * 4, W * 4), new THREE.MeshLambertMaterial({ color: "#7fbf63" })); out.rotation.x = -Math.PI / 2; out.position.set(W / 2, -0.02, W / 2); scene.add(out);
  const wallTex = fTex(THREE, (c, w, h) => { c.fillStyle = "#d9c7a8"; c.fillRect(0, 0, w, h); c.strokeStyle = "#b9a684"; c.lineWidth = 4; for (let y = 0; y <= h; y += 32) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); for (let x = (y / 32) % 2 ? 0 : 32; x < w; x += 64) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 32); c.stroke(); } } });
  const crateTex = fTex(THREE, (c, w, h) => { c.fillStyle = "#c98a4b"; c.fillRect(0, 0, w, h); c.strokeStyle = "#8d5a2b"; c.lineWidth = 10; c.strokeRect(5, 5, w - 10, h - 10); c.lineWidth = 8; c.beginPath(); c.moveTo(8, 8); c.lineTo(w - 8, h - 8); c.stroke(); c.strokeStyle = "rgba(0,0,0,.15)"; c.lineWidth = 2; for (let y = 24; y < h; y += 24) { c.beginPath(); c.moveTo(10, y); c.lineTo(w - 10, y); c.stroke(); } });
  const walls = [], crates = [];
  for (let i = 0; i < g.length; i++) { if (g[i] === "W") walls.push(i); else if (g[i] === "C") crates.push(i); }
  const inst = (geo, mat, list, y) => { const m = new THREE.InstancedMesh(geo, mat, Math.max(1, list.length)); const o = new THREE.Object3D(); list.forEach((i, k) => { o.position.set(((i % FC.N) + 0.5) * FC.S, y, (((i / FC.N) | 0) + 0.5) * FC.S); o.updateMatrix(); m.setMatrixAt(k, o.matrix); }); m.count = list.length; scene.add(m); return m; };
  inst(new THREE.BoxGeometry(FC.S, 2.8, FC.S), new THREE.MeshLambertMaterial({ map: wallTex }), walls, 1.4);
  inst(new THREE.BoxGeometry(FC.S * 0.92, 1.7, FC.S * 0.92), new THREE.MeshLambertMaterial({ map: crateTex }), crates, 0.85);
  const bm = new THREE.MeshLambertMaterial({ color: "#8fa3c8" });
  for (const [x, z, w, d] of [[W / 2, -0.3, W + 1.2, 0.6], [W / 2, W + 0.3, W + 1.2, 0.6], [-0.3, W / 2, 0.6, W], [W + 0.3, W / 2, 0.6, W]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(w, 2.2, d), bm); b.position.set(x, 1.1, z); scene.add(b); }
  // cây trang trí ngoài sân
  const treeM = new THREE.MeshLambertMaterial({ color: "#3e9d4f" }), trunkM = new THREE.MeshLambertMaterial({ color: "#7a5230" }), rnd = bRng(seed + 7);
  for (let k = 0; k < 26; k++) { const a = rnd() * Math.PI * 2, r = W * 0.62 + rnd() * 10; const t = new THREE.Group(); const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.35, 2, 8), trunkM); tr.position.y = 1; t.add(tr); const lf = new THREE.Mesh(new THREE.ConeGeometry(1.6, 3.6, 9), treeM); lf.position.y = 3.4; t.add(lf); t.position.set(W / 2 + Math.cos(a) * r, 0, W / 2 + Math.sin(a) * r); scene.add(t); }
  // hộp đạn
  const picks = F_PICKS.map(([x, y]) => { const p = new THREE.Group(); const b = new THREE.Mesh(new THREE.BoxGeometry(0.55, 0.34, 0.36), new THREE.MeshLambertMaterial({ color: "#3d8b3d" })); p.add(b); const s = new THREE.Mesh(new THREE.BoxGeometry(0.56, 0.08, 0.37), new THREE.MeshLambertMaterial({ color: "#ffd23f" })); p.add(s); const ring = new THREE.Mesh(new THREE.RingGeometry(0.45, 0.6, 24), new THREE.MeshBasicMaterial({ color: "#ffd23f", transparent: true, opacity: 0.55, side: THREE.DoubleSide })); ring.rotation.x = -Math.PI / 2; ring.position.y = -0.38; p.add(ring); p.position.set((x + 0.5) * FC.S, 0.45, (y + 0.5) * FC.S); scene.add(p); return p; });
  // hộp hồi máu: hộp trắng chữ thập đỏ
  const meds = F_MEDS.map(([x, y]) => { const p = new THREE.Group(); const b = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.36, 0.5), new THREE.MeshLambertMaterial({ color: "#ffffff" })); p.add(b); const cm = new THREE.MeshLambertMaterial({ color: "#ef3b4a" }); for (const [w, d] of [[0.34, 0.1], [0.1, 0.34]]) { const c = new THREE.Mesh(new THREE.BoxGeometry(w, 0.38, d), cm); p.add(c); const c2 = new THREE.Mesh(new THREE.BoxGeometry(w, 0.1, d), cm); c2.position.y = 0.15; p.add(c2); } const ring = new THREE.Mesh(new THREE.RingGeometry(0.45, 0.6, 24), new THREE.MeshBasicMaterial({ color: "#ff6b7a", transparent: true, opacity: 0.55, side: THREE.DoubleSide })); ring.rotation.x = -Math.PI / 2; ring.position.y = -0.38; p.add(ring); p.position.set((x + 0.5) * FC.S, 0.45, (y + 0.5) * FC.S); scene.add(p); return p; });
  // lựu đạn đang bay và vụ nổ (quả cầu lửa + các vòng sát thương hình vuông 4×4 ô)
  const grens = Array.from({ length: 10 }, () => { const o = fGrenade(THREE).g; o.scale.setScalar(1.6); o.visible = false; scene.add(o); return o; });
  const booms = Array.from({ length: 4 }, () => {
    const g = new THREE.Group(); g.visible = false;
    const ball = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 12), new THREE.MeshBasicMaterial({ color: "#ffb347", transparent: true, opacity: 0.9 })); g.add(ball);
    const rings = FC.GR_RINGS.map(([r], i) => { const h = r * FC.S, geo = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-h, 0, -h), new THREE.Vector3(h, 0, -h), new THREE.Vector3(h, 0, h), new THREE.Vector3(-h, 0, h)]); const l = new THREE.LineLoop(geo, new THREE.LineBasicMaterial({ color: ["#ff2a2a", "#ff6a1a", "#ffb020", "#ffe14d"][i], transparent: true, opacity: 1 })); l.position.y = 0.06; g.add(l); return l; });
    const fill = new THREE.Mesh(new THREE.PlaneGeometry(FC.GR_HALF * 2 * FC.S, FC.GR_HALF * 2 * FC.S), new THREE.MeshBasicMaterial({ color: "#ff7a2a", transparent: true, opacity: 0.25, depthWrite: false })); fill.rotation.x = -Math.PI / 2; fill.position.y = 0.04; g.add(fill);
    scene.add(g); return { g, ball, rings, fill, t: 0 };
  });
  const cam = new THREE.PerspectiveCamera(72, 16 / 9, 0.05, 160); scene.add(cam);
  const mySlot = fMySlot(), mySkin = mySlot >= 0 ? fSkin(meta[mySlot], FM.mode) : null, view = fViewModel(THREE, mySlot >= 0 ? fCol({ ...meta[mySlot], mode: FM.mode }) : null, mySkin, mySlot >= 0 ? meta[mySlot].cos : null); cam.add(view.vm);
  const chars = meta.map((m) => { const c = fChar(THREE, fCol({ ...m, mode: FM.mode }), m.name || "Người chơi", m.slot, fSkin(m, FM.mode), m.cos); scene.add(c.g); return c; });
  // vệt đạn và vết sơn
  const tracers = Array.from({ length: 36 }, () => { const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(6), 3)); const l = new THREE.Line(geo, new THREE.LineBasicMaterial({ color: "#fff", transparent: true, opacity: 0 })); l.frustumCulled = false; scene.add(l); return { l, t: 0 }; });
  const splats = Array.from({ length: 30 }, () => { const s = new THREE.Mesh(new THREE.SphereGeometry(0.12, 8, 6), new THREE.MeshBasicMaterial({ color: "#fff", transparent: true, opacity: 0 })); scene.add(s); return { s, t: 0 }; });
  return { THREE, R, scene, cam, view, chars, picks, meds, grens, booms, bi: 0, tracers, splats, g, ti: 0, si: 0 };
}
function fFit() {
  if (!F3 || !FM) return;
  const st = $("fStage"), r = st.getBoundingClientRect(); let w = Math.round(r.width) || st.clientWidth || 960, h = Math.round(r.height) || st.clientHeight || 540;
  if ($("fWrap").classList.contains("pfull") && window.visualViewport && F_IOS) { w = Math.round(Math.min(w, visualViewport.width)) || w; h = Math.round(Math.min(h, visualViewport.height)) || h; }
  F3.R.setSize(w, h, false); F3.cam.aspect = w / h; F3.fov0 = w / h < 1.2 ? 80 : 72; F3.cam.fov = F3.fov0; F3.cam.updateProjectionMatrix();
}
function fTracer(x1, y1, z1, x2, z2, col, y2) {
  if (!F3) return; const T = F3.tracers[F3.ti++ % F3.tracers.length], a = T.l.geometry.attributes.position.array;
  a[0] = x1; a[1] = y1; a[2] = z1; a[3] = x2; a[4] = y2 === undefined ? FC.EYE : y2; a[5] = z2; T.l.geometry.attributes.position.needsUpdate = true; T.l.material.color.set(col); T.t = 1;
}
function fSplat(x, y, z, col) { if (!F3) return; const S = F3.splats[F3.si++ % F3.splats.length]; S.s.position.set(x, y, z); S.s.material.color.set(col); S.t = 1; }

/* ---- màn chơi ---- */
function fShowStage(on) {
  $("fWrap").hidden = !on; $("funLobby").hidden = on; $("fRoom").hidden = true;
  if (on) $("fWrap").scrollIntoView({ block: "start", behavior: "smooth" });
}
/* iPhone/iPad: Safari không có toàn màn hình thật cho trang web, tự phóng to khi xoay, và chạm giữ lâu sẽ mở kính lúp/chọn chữ.
   Trong lúc chơi: khoá thu phóng, dùng toàn bộ màn hình kể cả vùng tai thỏ, chặn cuộn/nảy trang và đo lại khung 3D sau khi xoay. */
const F_IOS = /iP(hone|od|ad)/.test(navigator.platform || "") || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1) || /iPhone|iPad|iPod/.test(navigator.userAgent || "");
let fVpOld = null;
function fViewport(on) {
  const m = document.querySelector('meta[name="viewport"]'); if (!m) return;
  if (on) { if (fVpOld === null) fVpOld = m.getAttribute("content") || ""; m.setAttribute("content", "width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover"); }
  else if (fVpOld !== null) { m.setAttribute("content", fVpOld); fVpOld = null; }
}
function fFixIos() {
  if (!FM) return;
  try { window.scrollTo(0, 0); } catch (e) {}
  fFit();
}
["orientationchange", "resize"].forEach((ev) => window.addEventListener(ev, () => { if (!FM) return; [60, 250, 600, 1000].forEach((ms) => setTimeout(fFixIos, ms)); }));
if (window.visualViewport) visualViewport.addEventListener("resize", () => { if (FM) setTimeout(fFixIos, 50); });
// chặn cử chỉ mặc định của Safari (cuộn, nảy, phóng to, kính lúp) trong màn chơi; nút bấm và bảng kết quả vẫn bấm được
const fTouchBlock = (e) => { if (!FM || $("fWrap").hidden) return; if (e.target.closest && e.target.closest(".f-over, .f-rot, .f-btns, .f-specbar, .cfm, .r-qrbig")) return; if (e.cancelable) e.preventDefault(); };
$("fStage").addEventListener("touchstart", fTouchBlock, { passive: false });
document.addEventListener("touchmove", fTouchBlock, { passive: false });
["gesturestart", "gesturechange"].forEach((ev) => document.addEventListener(ev, (e) => { if (FM && !$("fWrap").hidden) e.preventDefault(); }, { passive: false }));
document.addEventListener("dblclick", (e) => { if (FM && !$("fWrap").hidden && e.target.closest("#fStage")) e.preventDefault(); }, { passive: false });
/* ---- giới hạn thời gian chơi: mỗi học sinh tối đa 2 giờ mỗi ngày (giáo viên xem không tính) ---- */
const F_LIMIT = 2 * 3600e3;
function fDayKey() { const d = new Date(); return "gquiz-fps-time:" + (auth.id || "khach") + ":" + d.getFullYear() + "-" + (d.getMonth() + 1) + "-" + d.getDate(); }
function fUsed() { try { return +localStorage.getItem(fDayKey()) || 0; } catch (e) { return 0; } }
function fAddUsed(ms) { if (!(ms > 0)) return; try { localStorage.setItem(fDayKey(), String(Math.round(fUsed() + ms))); } catch (e) {} }
const fNoLimit = () => typeof isTeacher === "function" && isTeacher();
const fLimitMs = () => F_LIMIT + (typeof tokExtraMs === "function" ? tokExtraMs() : 0);
function fLimited() { return !fNoLimit() && fUsed() >= fLimitMs(); }
function fLeftMin() { return Math.max(0, Math.ceil((fLimitMs() - fUsed()) / 60000)); }
function fLimitMsg() { toast("Hôm nay bạn đã hết giờ chơi Đấu súng 3D. Mua thêm 30 phút bằng 30 token ở Cửa hàng, hoặc ngày mai chơi tiếp nhé!"); }
function fFlushTime() { if (FM && FM.acc) { fAddUsed(FM.acc); FM.acc = 0; } }
function fStartView(opts) {
  if (!opts.spec && fLimited()) { fLimitMsg(); if (FR) fLeaveRoom(true); $("fRoom").hidden = true; $("funLobby").hidden = false; fLobbyUi(); return; }
  fStopView();
  if (!opts.spec && typeof tokMatchStart === "function") { const mi = (opts.meta || []).find((m) => m.id === (opts.local ? bMe() : auth.id)); if (mi && mi.cos && mi.cos.ammo) tokMatchStart(); }
  FM = { ...opts, snaps: [], last: null, ev: 0, me: null, myRs: -1, joy: { x: 0, y: 0 }, keys: new Set(), lmag: FC.MAG, lres: FC.RES0, lgr: FC.GR0, lcd: 0, tp: fTpPref(), scope: false, lastSend: 0, raf: 0, over: false, deadAt: 0, specMode: "over", specIdx: 0, hpPrev: FC.HP, lastT: 0, hud: 0, mini: 0 };
  fShowStage(true); $("fOver").hidden = true; $("fDead").hidden = true;
  const w = $("fWrap"); w.classList.toggle("spec", !!opts.spec); $("fSpecBar").hidden = !opts.spec; $("fBoard").hidden = !opts.spec; $("fBoard").innerHTML = "";
  w.classList.remove("port-ok", "fs-lost"); w.classList.toggle("mob", B_COARSE && !opts.spec);
  if (B_COARSE) { if (!fullOn()) fullToggle(w); bOrientLock(); fViewport(true); setTimeout(fFixIos, 120); }
  $("fMsg").textContent = "Đang dựng bản đồ 3D…"; $("fMsg").classList.add("on");
  const myFm = FM;
  fBuild3(opts.seed, opts.meta).then((r) => {
    if (FM !== myFm || !r) { if (r) r.R.dispose(); return; }
    F3 = r; fFit(); $("fMsg").classList.remove("on");
    if (FM.host) FM.ticker = bTicker(fHostTick, 33);
    const loop = (t) => { if (FM !== myFm) return; fFrame(t); FM.raf = requestAnimationFrame(loop); };
    FM.raf = requestAnimationFrame(loop);
  }).catch(() => { $("fMsg").textContent = "Máy này chưa chạy được đồ hoạ 3D (WebGL)."; });
  music.play("bomb");
}
function fStopView() {
  if (!FM) return;
  fFlushTime();
  cancelAnimationFrame(FM.raf); if (FM.ticker) FM.ticker.stop();
  if (document.pointerLockElement) try { document.exitPointerLock(); } catch (e) {}
  FM = null; music.stop(); bOrientFree(); fViewport(false);
  if (F3) { try { F3.R.dispose(); F3.R.forceContextLoss && F3.R.forceContextLoss(); } catch (e) {} F3 = null; }
}
function fHostTick() {
  if (!FM || !FM.sim) return;
  const now = performance.now(); let dt = Math.min(1500, now - (FM.lastTk || now - 33)); FM.lastTk = now;
  const S = FM.sim, me = !FM.spec && S.players.find((p) => p.id === bMe());
  if (me && FM.me && !me.st) { me.x = FM.me.x; me.z = FM.me.z; me.yaw = FM.me.yaw; me.pitch = FM.me.pitch || 0; if (me.w !== FM.me.w) { me.w = FM.me.w; me.rel = 0; } me.fire = FM.me.fire; if (FM.me.r) { FM.me.r = 0; fReload(S, me); } if (FM.me.g) { FM.me.g = 0; me.gThrow = 1; me.gPitch = me.pitch; } }
  while (dt > 0 && !S.over) { const st = Math.min(50, dt); fStep(S, st); dt -= st; }
  const snap = fSnap(S); fOnSnap(snap);
  if (FM.bcast && now - (FM.lastBcast || 0) > 50) { FM.lastBcast = now; FM.bcast(snap, now); }
  if (S.over && !FM.endSent) { FM.endSent = true; FM.onEnd && FM.onEnd(snap); }
}
function fMySlot() { if (!FM || FM.spec) return -1; const m = (FM.meta || []).find((x) => x.id === bMe()); return m ? m.slot : -1; }
function fOnSnap(s) {
  if (!FM) return;
  if (!FM.host && FM.last && s.t < FM.last.t && !s.o) return;
  FM.snaps.push({ s, at: performance.now() }); if (FM.snaps.length > 8) FM.snaps.shift();
  FM.last = s;
  const ms = fMySlot(), mp = ms >= 0 ? s.p[ms] : null;
  if (mp) {
    if (!FM.me || mp[12] !== FM.myRs) { FM.myRs = mp[12]; FM.me = { x: mp[0], z: mp[1], yaw: mp[2], pitch: 0, w: FM.me ? FM.me.w : 0, fire: false, r: 0, g: 0 }; FM.lmag = mp[17] ? mp[17][FM.me.w] : mp[6]; FM.lres = mp[7]; }
    else if (!FM.host && Math.hypot(mp[0] - FM.me.x, mp[1] - FM.me.z) > 3) { FM.me.x = mp[0]; FM.me.z = mp[1]; }
    const hm = mp[17] ? mp[17][FM.me.w] : mp[6];
    if (mp[4] === FM.me.w && (hm > FM.lmag + 2 || !FM.me.fire || mp[10])) FM.lmag = hm;
    FM.lres = mp[7]; FM.lgr = mp[15] || 0; if (mp[4] === FM.me.w) FM.lrel = !!mp[10];
    if (mp[3] < FM.hpPrev && !mp[5]) { const d = $("fDmg"); d.classList.remove("on"); void d.offsetWidth; d.classList.add("on"); fSnd("hurt"); }
    FM.hpPrev = mp[3];
    if (mp[5] && !FM.meDead) { FM.meDead = true; FM.me.fire = false; }
    else if (!mp[5] && FM.meDead) { FM.meDead = false; }
  }
  for (const e of s.e || []) if (e.id > FM.ev) { FM.ev = e.id; fOnEvent(e, s); }
  if (s.o && !FM.over) { FM.over = true; FM.me && (FM.me.fire = false); setTimeout(() => fShowEnd(s), 1300); }
}
function fNm(slot) { const m = (FM && FM.meta || []).find((x) => x.slot === slot); return m ? m.name : "?"; }
function fOnEvent(e, s) {
  const me = fMySlot(), P = s.p;
  if (e.k === "s") {
    if (e.s === me) { if (e.h >= 0 && !e.q) fHitMark(e.zn, e.d); return; }
    if (e.h === me && e.zn === 2 && !e.q) fToast("Bạn bị trúng đầu! −" + (e.d || ""));
    const sp = P[e.s]; if (!sp) return;
    const col = fCol((FM.meta || [])[e.s]);
    const fx = -Math.sin(sp[2]), fz = -Math.cos(sp[2]);
    const ey = e.y === undefined ? FC.EYE : e.y;
    fTracer(sp[0] + fx * 0.6 + Math.cos(sp[2]) * 0.2, 0.7, sp[1] + fz * 0.6 - Math.sin(sp[2]) * 0.2, e.x, e.z, col, ey);
    fSplat(e.x, Math.max(0.08, ey), e.z, e.h >= 0 ? col : "#ffffff");
    const ref = FM.me || (F3 && F3.cam.position) || { x: 0, z: 0 }, d = Math.hypot(sp[0] - ref.x, sp[1] - ref.z);
    if (d < 26 && !e.q) fSnd(e.w === 4 ? "sniper" : e.w === 3 ? "shotgun" : e.w === 2 ? "pistol" : "shot", Math.max(0.15, 1 - d / 26) * 0.7);
  } else if (e.k === "k") { if (e.s !== me) fSnd("knife", 0.6); }
  else if (e.k === "kd") { if (e.s === me) fHitMark(1, e.d, "🔪 Chém −"); }
  else if (e.k === "g") {
    fBoom(e.x, e.z);
    const ref = FM.me || (F3 && F3.cam.position) || { x: 0, z: 0 }, d = Math.hypot(e.x - ref.x, e.z - ref.z); fSnd("boom", Math.max(0.2, 1 - d / 40));
  }
  else if (e.k === "gt") { if (e.s !== me) fSnd("throw", 0.5); }
  else if (e.k === "kh" && e.s === me) { fSnd("heal"); fToast(`Hạ gục! +${e.n} máu`); }
  else if (e.k === "m" && e.s === me) { fSnd("heal"); fToast(`+${e.n} máu`); }
  else if (e.k === "x") {
    fFeed(s);
    if (e.a === me) { fSnd("pick"); fToast(`Bạn đã hạ ${fNm(e.v)}!`); }
    else if (e.v === me) { sfx("lose"); fToast(`Bạn bị ${fNm(e.a)} hạ`); }
  } else if (e.k === "p" && e.s === me) { fSnd("pick"); fToast("+30 viên đạn" + (e.g ? " · +1 lựu đạn 💣" : "")); }
  else if (e.k === "r" && e.s === me) fSnd("reload");
}
function fHitMark(zn, dmg, lbl) {
  const h = $("fHitm"); h.classList.remove("on", "head"); void h.offsetWidth; h.classList.add("on"); if (zn === 2) h.classList.add("head"); fSnd("hit");
  if (zn >= 0) { const d = $("fDmg"); if (d) { d.textContent = (lbl || (zn === 2 ? "🎯 Trúng đầu −" : zn === 1 ? "Trúng thân −" : "Trúng chân −")) + (dmg || ""); d.className = "f-dmg on z" + zn; void d.offsetWidth; } if (zn === 2) fSnd("pick", 0.7); }
}
function fBoom(x, z) {
  if (!F3) return; const B = F3.booms[F3.bi++ % F3.booms.length]; B.g.position.set(x, 0, z); B.g.visible = true; B.t = 1;
  const ref = FM && FM.me; if (ref && !FM.meDead) { const d = Math.hypot(x - ref.x, z - ref.z); if (d < 9) FM.shake = Math.max(FM.shake || 0, 1 - d / 9); }
}
const fTpPref = () => { try { return localStorage.getItem("gquiz-fps-tp") === "1"; } catch (e) { return false; } };
function fSetTp(on) { if (!FM) return; FM.tp = !!on; try { localStorage.setItem("gquiz-fps-tp", on ? "1" : "0"); } catch (e) {} fToast(on ? "👁 Góc nhìn thứ 3" : "👁 Góc nhìn thứ nhất"); const b = $("fCam"); if (b) b.textContent = on ? "👁 Thứ 3" : "👁 Thứ 1"; }
function fSetScope(on) { if (!FM || !FM.me) return; FM.scope = !!on && FM.me.w === 4 && !FM.meDead; $("fWrap").classList.toggle("scoped", FM.scope && !FM.tp); }
function fSetW(w) { if (!FM || !FM.me || FM.meDead || FM.me.w === w) return; FM.me.w = w; FM.lrel = false; const mp = FM.last && FM.last.p[fMySlot()]; FM.lmag = mp && mp[17] ? mp[17][w] : FM.lmag; if (w !== 4) fSetScope(false); fSendIn(performance.now(), true); fHud(fInterp(performance.now())); }
function fGrenThrow() {
  if (!FM || !FM.me || FM.meDead || FM.spec || FM.over) return;
  if (!(FM.lgr > 0)) { fToast("Hết lựu đạn! Nhặt hộp đạn để có thêm"); return; }
  if ((FM.lgcd || 0) > performance.now()) return;
  FM.lgcd = performance.now() + FC.GR_CD; FM.lgr--; FM.me.g = 1; if (F3) F3.view.gt = 1; fSnd("throw"); fSendIn(performance.now(), true);
}
function fToast(t) { const el = $("fToast"); el.textContent = t; el.classList.remove("on"); void el.offsetWidth; el.classList.add("on"); }
function fFeed(s) {
  $("fFeed").innerHTML = (s.f || []).slice(-4).map(([a, v, w]) => `<div><b style="color:${fCol((FM.meta || [])[a])}">${esc(fNm(a))}</b> ${w === 1 ? "🔪" : w === 2 ? "🔫🎯" : w === 3 ? "💣" : "🔫"} <b style="color:${fCol((FM.meta || [])[v])}">${esc(fNm(v))}</b></div>`).join("");
}
/* nội suy vị trí người khác theo các ảnh trận gần nhất */
function fInterp(now) {
  const a = FM.snaps; if (!a.length) return null;
  const rt = now - (FM.host ? 70 : 115);
  let i = a.length - 1; while (i > 0 && a[i - 1].at > rt) i--;
  if (i === 0 || a[i].at <= rt) return a[a.length - 1].s.p;
  const s0 = a[i - 1], s1 = a[i], k = Math.max(0, Math.min(1, (rt - s0.at) / ((s1.at - s0.at) || 1)));
  return s1.s.p.map((p, j) => { const q = s0.s.p[j]; if (!q || q[12] !== p[12] || Math.hypot(p[0] - q[0], p[1] - q[1]) > 4) return p; const r = p.slice(); r[0] = q[0] + (p[0] - q[0]) * k; r[1] = q[1] + (p[1] - q[1]) * k; r[2] = q[2] + fAng(p[2] - q[2]) * k; return r; });
}
function fLocal(dt) {
  const m = FM.me; if (!m || FM.spec || FM.over) return;
  if (FM.meDead) { m.fire = false; return; }
  const K = FM.keys; let fw = 0, sr = 0;
  if (K.has("KeyW") || K.has("ArrowUp")) fw += 1; if (K.has("KeyS") || K.has("ArrowDown")) fw -= 1;
  if (K.has("KeyA")) sr -= 1; if (K.has("KeyD")) sr += 1;
  if (K.has("ArrowLeft")) m.yaw += 2.4 * dt; if (K.has("ArrowRight")) m.yaw -= 2.4 * dt;
  fw += -FM.joy.y; sr += FM.joy.x;
  const len = Math.hypot(fw, sr); if (len > 1) { fw /= len; sr /= len; }
  const sp = F_W[m.w].spd * (FM.scope ? 0.55 : 1) * dt, fx = -Math.sin(m.yaw), fz = -Math.cos(m.yaw), rx = Math.cos(m.yaw), rz = -Math.sin(m.yaw);
  if (len > 0.05) fMove(F3.g, m, (fw * fx + sr * rx) * sp, (fw * fz + sr * rz) * sp);
  FM.moving = len > 0.05;
  // bắn: hiện ngay trên máy mình, máy chủ phòng tính trúng
  FM.lcd -= dt * 1000;
  const W = F_W[m.w];
  if (W.mag && FM.lmag === 0 && (W.inf || FM.lres > 0) && !FM.lrel) FM.lrel = true;
  if (!m.fire) FM.lock = 0;
  if (m.fire && FM.lcd <= 0 && !(W.semi && FM.lock)) {
    const V = F3.view;
    if (m.w === 1) { FM.lcd = FC.KNIFE_CD; V.swing = 1; fSnd("knife"); }
    else if (FM.lmag > 0 && !FM.lrel) {
      FM.lcd = Math.max(FM.lcd, -dt * 1000) + W.cd; FM.lmag--; V.kick = m.w === 4 ? 2 : m.w === 3 ? 1.6 : 1; const VG = V.guns[m.w]; if (VG) { VG.flash.visible = true; V.flashG = VG; } V.flashT = 0.05;
      for (let i = 0; i < (W.pel || 1); i++) {
        const a = m.yaw + (Math.random() - 0.5) * 2 * W.spread, dx = -Math.sin(a), dz = -Math.cos(a), sl = Math.tan((m.pitch || 0) + (W.pel > 1 ? (Math.random() - 0.5) * 2 * W.spread : 0));
        let t = fRay(F3.g, m.x, m.z, dx, dz, W.range); if (sl < -1e-4) t = Math.min(t, FC.EYE / -sl);
        fTracer(m.x + dx * 0.7 + rx * 0.25, FC.EYE - 0.12 + sl * 0.7, m.z + dz * 0.7 + rz * 0.25, m.x + dx * t, m.z + dz * t, m.w === 4 ? "#bff4ff" : "#fff3a0", Math.max(0, FC.EYE + sl * t));
      }
      fSnd(m.w === 4 ? "sniper" : m.w === 3 ? "shotgun" : m.w === 2 ? "pistol" : "shot", 0.9); if (W.semi) FM.lock = 1;
      if (m.w === 4) { m.pitch = Math.min(FC.PITCH, (m.pitch || 0) + 0.03); }
    } else if (FM.lmag === 0 && FM.lres === 0 && !W.inf && !FM.noAmmoSaid) { FM.noAmmoSaid = true; fToast("Hết đạn! Nhặt hộp đạn hoặc đổi sang súng lục / dao"); setTimeout(() => { if (FM) FM.noAmmoSaid = false; }, 2500); }
  }
  if (FM.lcd < -300) FM.lcd = 0;
}
function fSendIn(now, force) {
  if (!FM || FM.host || FM.spec || !FM.me || !FM.send) return;
  const m = FM.me, sig = (m.fire ? 1 : 0) + "," + m.w + "," + (m.g ? 1 : 0);
  if (!force && now - FM.lastSend < 50 && sig === FM.lastSig) return;
  FM.lastSend = now; FM.lastSig = sig;
  FM.send({ t: "in", x: +m.x.toFixed(2), z: +m.z.toFixed(2), y: +m.yaw.toFixed(3), p: +(m.pitch || 0).toFixed(3), f: m.fire ? 1 : 0, w: m.w, r: m.r ? 1 : 0, ...(m.g ? { g: 1 } : {}) }); m.r = 0; m.g = 0;
}
function fFrame(t) {
  if (!F3 || !FM) return;
  const dt = Math.min(0.05, (t - (FM.lastT || t)) / 1000); FM.lastT = t;
  fLocal(dt); fSendIn(t);
  if (!FM.spec && FM.me && !FM.over && !fNoLimit() && !FM.limitHit) {
    FM.acc = (FM.acc || 0) + dt * 1000;
    if (FM.acc > 5000) {
      const before = fUsed(); fFlushTime(); const used = fUsed();
      for (const [m, txt] of [[10, "Còn 10 phút chơi của hôm nay"], [1, "Còn 1 phút chơi của hôm nay"]]) if (before < fLimitMs() - m * 60000 && used >= fLimitMs() - m * 60000) fToast(txt);
      if (used >= fLimitMs() && !FM.limitHit) { FM.limitHit = true; fToast("Đã hết giờ chơi hôm nay: chơi nốt trận này, sau đó nghỉ nhé!"); } // không ngắt trận đang chơi
    }
  }
  const P = fInterp(t), me = fMySlot(), S = FM.last;
  const C = F3.cam, V = F3.view;
  // nhân vật
  (P || []).forEach((p, i) => {
    const c = F3.chars[i]; if (!c) return;
    const isMe = i === me && !FM.spec;
    const tpMe = isMe && FM.tp && FM.me && !FM.meDead;
    c.g.visible = !isMe || tpMe;
    if (isMe && !tpMe) return;
    if (tpMe) { p = p.slice(); p[0] = FM.me.x; p[1] = FM.me.z; p[2] = FM.me.yaw; p[4] = FM.me.w; p[11] = FM.me.fire ? 1 : 0; }
    const dead = p[5] === 1;
    const mx = p[0] - c.g.position.x, mz = p[1] - c.g.position.z, mv = Math.hypot(mx, mz);
    c.g.position.set(p[0], dead ? 0.15 : 0, p[1]); c.g.rotation.set(0, p[2], dead ? Math.PI / 2 : 0);
    c.walk += mv * 3.2; const sw = mv > 0.004 && !dead ? Math.sin(c.walk) * 0.6 : 0; c.legs[0].rotation.x = sw; c.legs[1].rotation.x = -sw;
    c.guns.forEach((gg, k) => { if (gg) gg.visible = p[4] === k; }); c.knife.visible = p[4] === 1;
    if (tpMe) { const mv2 = FM.moving ? 1 : 0; c.walk += mv2 * dt * 9; const sw2 = mv2 ? Math.sin(c.walk) * 0.6 : 0; c.legs[0].rotation.x = sw2; c.legs[1].rotation.x = -sw2; c.tag.visible = false; c.arm.rotation.x = -(FM.me.pitch || 0) * 0.6; c.g.visible = true; return; }
    c.arm.rotation.x = p[11] && p[4] === 1 ? Math.sin(t / 60) * 0.8 : 0;
    c.tag.visible = !dead;
    c.g.visible = !(p[14] && Math.floor(t / 120) % 2);
  });
  if (S) S.a.forEach((on, i) => { const k = F3.picks[i]; k.visible = !!on; k.rotation.y = t / 700; k.position.y = 0.45 + Math.sin(t / 400 + i) * 0.08; });
  if (S && S.m) S.m.forEach((on, i) => { const k = F3.meds[i]; if (!k) return; k.visible = !!on; k.rotation.y = -t / 800; k.position.y = 0.45 + Math.sin(t / 380 + i) * 0.08; });
  F3.grens.forEach((o, i) => { const g = S && S.g && S.g[i]; o.visible = !!g; if (g) { o.position.set(g[0], g[1], g[2]); o.rotation.x = t / 90; o.rotation.z = t / 130; } });
  for (const B of F3.booms) if (B.t > 0) { B.t -= dt * 1.25; const k = Math.max(0, B.t); B.ball.scale.setScalar(0.4 + (1 - k) * 2.2); B.ball.position.y = 0.6 + (1 - k) * 0.6; B.ball.material.opacity = k * 0.9; B.fill.material.opacity = k * 0.3; B.rings.forEach((l, j) => { l.material.opacity = Math.min(1, k * 1.6); l.scale.setScalar(Math.min(1, (1 - k) * 4 + 0.2 + j * 0)); }); if (B.t <= 0) B.g.visible = false; }
  // máy quay
  if (FM.spec || !FM.me) {
    V.vm.visible = false;
    const list = P || [];
    if (FM.specMode === "follow" && list.length) {
      FM.specIdx = ((FM.specIdx % list.length) + list.length) % list.length; const p = list[FM.specIdx], fx = -Math.sin(p[2]), fz = -Math.cos(p[2]);
      C.position.lerp(new F3.THREE.Vector3(p[0] - fx * 4.2, 3.2, p[1] - fz * 4.2), 0.15); C.lookAt(p[0] + fx * 3, 1.1, p[1] + fz * 3);
    } else { const W = FC.N * FC.S; C.position.set(W / 2 + Math.sin(t / 9000) * 7, 46, W + 16); C.lookAt(W / 2, 0, W / 2 + 1); }
    const far = FM.specMode === "follow" ? 95 : 200; if (F3.scene.fog.far !== far) { F3.scene.fog.far = far; F3.scene.fog.near = far === 95 ? 30 : 120; }
  } else {
    const m = FM.me; V.vm.visible = !FM.meDead && !FM.tp && !FM.scope;
    const shake = FM.shake > 0 ? (FM.shake -= dt * 1.8, Math.max(0, FM.shake)) : 0, sx = shake ? (Math.random() - 0.5) * shake * 0.25 : 0, sy = shake ? (Math.random() - 0.5) * shake * 0.2 : 0;
    if (FM.meDead) { C.position.set(m.x, 3.2, m.z); C.rotation.set(-0.9, m.yaw, 0, "YXZ"); }
    else if (FM.tp) {
      // góc nhìn thứ 3: sau lưng hơi lệch vai phải, lùi lại khi gần tường
      const fx = -Math.sin(m.yaw), fz = -Math.cos(m.yaw), rx = Math.cos(m.yaw), rz = -Math.sin(m.yaw), pt = m.pitch || 0;
      const want = 3.0, bx = -fx, bz = -fz, ox = m.x + rx * 0.45, oz = m.z + rz * 0.45;
      const dist = Math.max(0.6, Math.min(want, fRay(F3.g, ox, oz, bx, bz, want) - 0.3));
      const lift = (want - dist) * 0.45; C.position.set(ox + bx * dist * Math.cos(pt * 0.6) + sx, 1.6 + lift - Math.sin(pt) * dist * 0.6 + sy, oz + bz * dist * Math.cos(pt * 0.6)); C.rotation.set(pt - 0.12 - lift * 0.25, m.yaw, 0, "YXZ");
    }
    else {
      V.bob += FM.moving ? dt * 9 : 0;
      C.position.set(m.x + sx, FC.EYE + (FM.moving ? Math.sin(V.bob * 2) * 0.03 : 0) + sy, m.z); C.rotation.set(m.pitch || 0, m.yaw, 0, "YXZ");
    }
    const fovW = FM.scope && m.w === 4 ? 22 : F3.fov0 || 72; if (Math.abs(C.fov - fovW) > 0.1) { C.fov += (fovW - C.fov) * Math.min(1, dt * 14); C.updateProjectionMatrix(); }
    V.gt = Math.max(0, (V.gt || 0) - dt * 2.5); V.gren.visible = V.gt > 0;
    if (V.gt > 0) { V.gren.position.set(0.22, -0.3 + Math.sin(V.gt * Math.PI) * 0.2, -0.45 - (1 - V.gt) * 0.3); }
    const VG = V.guns[m.w] && V.gt <= 0 ? V.guns[m.w].g : null;
    V.guns.forEach((x) => { if (x) x.g.visible = !!VG && x.g === VG; }); V.knife.visible = m.w === 1 && V.gt <= 0;
    V.kick = Math.max(0, V.kick - dt * 14);
    if (VG) { const by = m.w === 2 ? -0.22 : V.gb.y, bz = m.w === 2 ? -0.42 : m.w === 0 ? V.gb.z : -0.5; VG.position.z = bz + V.kick * 0.06; VG.rotation.x = V.kick * 0.1; VG.position.x = V.gb.x + Math.sin(V.bob) * 0.012; VG.position.y = by - (FM.lrel ? 0.16 : 0); VG.rotation.z = FM.lrel ? 0.5 : 0; }
    if (V.flashT !== undefined) { V.flashT -= dt; if (V.flashT <= 0) { V.flash.visible = false; if (V.flashG) V.flashG.flash.visible = false; } }
    V.swing = Math.max(0, V.swing - dt * 4.5); V.knife.rotation.set(0.15 - Math.sin(V.swing * Math.PI) * 1.1, 0.25 + Math.sin(V.swing * Math.PI) * 0.6, 0.2);
  }
  for (const T of F3.tracers) if (T.t > 0) { T.t -= dt * 9; T.l.material.opacity = Math.max(0, T.t); }
  for (const s of F3.splats) if (s.t > 0) { s.t -= dt * 2.5; s.s.material.opacity = Math.max(0, s.t); s.s.scale.setScalar(1 + (1 - s.t) * 1.5); }
  F3.R.render(F3.scene, C);
  if (t - FM.hud > 120) { FM.hud = t; fHud(P); }
}
function fHud(P) {
  const S = FM.last; if (!S) return;
  const me = fMySlot(), mp = me >= 0 ? S.p[me] : null, meta = FM.meta || [];
  const left = Math.max(0, FC.LIMIT - S.t), tt = Math.floor(left / 60000) + ":" + String(Math.floor(left / 1000) % 60).padStart(2, "0");
  $("fTime").textContent = "⏱ " + tt;
  if (FM.mode === "team") { const sc = [0, 1].map((k) => S.p.reduce((s, p, i) => s + ((meta[i] || {}).team === k ? p[8] : 0), 0)); $("fScore").innerHTML = `<b style="color:${F_TEAMCOL[0]}">Đỏ ${sc[0]}</b> – <b style="color:${F_TEAMCOL[1]}">${sc[1]} Xanh</b> <small>· tới ${FC.WIN_TEAM}</small>`; }
  else { const order = S.p.map((p, i) => [i, p[8]]).sort((a, b) => b[1] - a[1]); const top = order[0]; $("fScore").innerHTML = (mp ? `Hạng <b>${order.findIndex((x) => x[0] === me) + 1}</b>/${S.p.length} · <b>${mp[8]}</b> hạ · ` : "") + `Dẫn đầu: <b>${esc(fNm(top[0]))}</b> ${top[1]} <small>· tới ${FC.WIN_FFA}</small>`; }
  if (mp) {
    $("fHpBar").style.width = Math.round(mp[3] / FC.HP * 100) + "%"; $("fHpBar").classList.toggle("low", mp[3] <= FC.HP * 0.3); $("fHpTxt").textContent = mp[3];
    const m = FM.me || { w: 0 }, W = F_W[m.w] || F_W[0], nx = F_W[fWNext(m.w)];
    $("fAmmo").innerHTML = (m.w === 1 ? `<b>🔪</b><small>Dao · đánh gần · ${FC.KNIFE_DMG} sát thương</small>` : `<b>${FM.lrel ? "Đang nạp…" : FM.lmag}</b><small>${W.ic} ${W.name} · ${W.inf ? "∞" : FM.lres + " viên"}</small>`) + `<small class="f-gr">💣 ${FM.lgr}</small>`;
    $("fSwap").innerHTML = `${nx.ic}<small>${nx.name}</small>`;
    $("fFire").innerHTML = m.w === 1 ? "🔪<small>Chém</small>" : "🎯<small>Bắn</small>";
    const gb = $("fGren"); if (gb) { gb.innerHTML = `💣<small>${FM.lgr}</small>`; gb.classList.toggle("off", !(FM.lgr > 0)); }
    const sb = $("fScope"); if (sb) sb.hidden = m.w !== 4;
    const wb = $("fWbar"); if (wb) wb.innerHTML = F_WORDER.map((k, i) => `<span class="${k === m.w ? "on" : ""}"><i>${i + 1}</i>${F_W[k].ic}</span>`).join("") + `<span><i>G</i>💣${FM.lgr}</span>`;
    const dead = mp[5] === 1; $("fDead").hidden = !dead && !mp[14];
    if (!dead && mp[14]) $("fDead").innerHTML = `<b style="color:#9be7ff">🛡 Được bảo vệ</b><span>Bắn để bỏ bảo vệ</span>`;
    if (dead) $("fDead").innerHTML = `<b>Bạn bị hạ!</b><span>Hồi sinh sau ${mp[13] || 1} giây…</span>`;
  }
  if (FM.spec) {
    const rows = S.p.map((p, i) => ({ i, p, m: meta[i] || {} })).sort((a, b) => (FM.mode === "team" ? (a.m.team - b.m.team) : 0) || b.p[8] - a.p[8] || a.p[9] - b.p[9]);
    $("fBoard").innerHTML = rows.map(({ i, p, m }) => `<div${p[5] ? ' class="dead"' : ""}><i style="background:${fCol(m)}"></i><span>${esc(m.name || "?")}</span><b>${p[8]}</b><small>/${p[9]}</small><em style="width:${p[3] * 0.4}px"></em></div>`).join("");
  }
  fMini(P);
}
function fMini(P) {
  const c = $("fMini"), g = c.getContext("2d"), N = FC.N, s = c.width / N, me = fMySlot(), meta = FM.meta || [];
  if (!F3) return;
  g.clearRect(0, 0, c.width, c.height); g.fillStyle = "rgba(20,30,40,.45)"; g.fillRect(0, 0, c.width, c.height);
  for (let i = 0; i < F3.g.length; i++) if (F3.g[i] !== ".") { g.fillStyle = F3.g[i] === "W" ? "rgba(255,255,255,.75)" : "rgba(255,190,120,.75)"; g.fillRect((i % N) * s, ((i / N) | 0) * s, s, s); }
  const S = FM.last; if (S) S.a.forEach((on, i) => { if (on) { g.fillStyle = "#ffd23f"; g.fillRect((F_PICKS[i][0] + 0.2) * s, (F_PICKS[i][1] + 0.2) * s, s * 0.6, s * 0.6); } });
  if (S && S.m) S.m.forEach((on, i) => { if (on) { const x = F_MEDS[i][0] * s, y = F_MEDS[i][1] * s; g.fillStyle = "#fff"; g.fillRect(x + s * 0.1, y + s * 0.1, s * 0.8, s * 0.8); g.fillStyle = "#ef3b4a"; g.fillRect(x + s * 0.4, y + s * 0.2, s * 0.2, s * 0.6); g.fillRect(x + s * 0.2, y + s * 0.4, s * 0.6, s * 0.2); } });
  if (S && S.g) S.g.forEach((q) => { g.fillStyle = "#ff7a2a"; g.beginPath(); g.arc(q[0] / FC.S * s, q[2] / FC.S * s, s * 0.35, 0, 7); g.fill(); });
  const mm = meta[me];
  (P || []).forEach((p, i) => {
    if (p[5] || i === me) return;
    const ally = FM.mode === "team" && mm && (meta[i] || {}).team === mm.team;
    if (!FM.spec && !ally && !p[11]) return;    // đối thủ chỉ hiện khi đang nổ súng
    g.fillStyle = fCol(meta[i]); g.beginPath(); g.arc(p[0] / FC.S * s, p[1] / FC.S * s, s * 0.45, 0, 7); g.fill();
  });
  const m = FM.me; if (m && !FM.spec) { g.save(); g.translate(m.x / FC.S * s, m.z / FC.S * s); g.rotate(-m.yaw); g.fillStyle = "#fff"; g.beginPath(); g.moveTo(0, -s * 0.9); g.lineTo(s * 0.55, s * 0.6); g.lineTo(-s * 0.55, s * 0.6); g.closePath(); g.fill(); g.restore(); }
}
function fShowEnd(s) {
  if (!FM) return;
  const meta = FM.meta || [], me = fMySlot(), o = $("fOver"), r = s.r || {};
  const rows = s.p.map((p, i) => ({ i, k: p[8], d: p[9], m: meta[i] || {} })).sort((a, b) => b.k - a.k || a.d - b.d);
  let title = "Hết trận!";
  if (FM.mode === "team") { const w = r.team; title = w === -1 ? "Hai đội hoà!" : `${F_TEAMNAME[w]} thắng!`; if (me >= 0 && w >= 0) title += (meta[me].team === w ? " 🎉 Đội bạn thắng" : " · Đội bạn thua"); }
  else if (r.win === -1) title = "Hoà!"; else if (r.win === me) title = "🏆 Bạn thắng!"; else if (r.win >= 0) title = `${fNm(r.win)} thắng!`;
  if (me >= 0) sfx(title.includes("thắng") && (title.includes("Bạn") || title.includes("Đội bạn thắng")) ? "win" : "lose");
  o.innerHTML = `<div class="f-end"><h2></h2>${FM.mode === "team" && r.sc ? `<div class="f-end-sc"><b style="color:${F_TEAMCOL[0]}">Đỏ ${r.sc[0]}</b> – <b style="color:${F_TEAMCOL[1]}">${r.sc[1]} Xanh</b></div>` : ""}<table class="f-tab"><thead><tr><th>#</th><th>Người chơi</th><th>Hạ</th><th>Bị hạ</th></tr></thead><tbody>${rows.map((x, k) => `<tr${x.i === me ? ' class="me"' : ""}><td>${k + 1}</td><td><i style="background:${fCol(x.m)}"></i>${esc(x.m.name || "?")}${x.m.bot ? " (máy)" : ""}</td><td><b>${x.k}</b></td><td>${x.d}</td></tr>`).join("")}</tbody></table><div class="row f-end-b"></div></div>`;
  o.querySelector("h2").textContent = title;
  const box = o.querySelector(".f-end-b"), mk = (t, pri, fn) => { const b = document.createElement("button"); b.className = "btn" + (pri ? " primary" : ""); b.textContent = t; b.onclick = fn; box.appendChild(b); };
  if (!FM.spec && fLimited()) { const n = document.createElement("div"); n.className = "notice warn"; n.style.width = "100%"; n.textContent = "⏳ Hôm nay bạn đã hết giờ chơi nên không vào được trận tiếp theo. Mua thêm 30 phút ở Cửa hàng (30 token) hoặc ngày mai chơi tiếp nhé!"; box.appendChild(n); }
  else if (FM.local) mk("Chơi lại", true, () => fPlayBots());
  else if (FR) mk(FR.host ? "Về phòng chờ, chơi tiếp" : "Về phòng chờ", true, () => fBackToRoom());
  mk("Về sảnh", false, () => fQuit(true));
  o.hidden = false; if (document.pointerLockElement) try { document.exitPointerLock(); } catch (e) {}
}
/* ---- rời app rồi quay lại: Android tự thoát toàn màn hình và mở khoá xoay → giữ khung chơi phủ kín màn hình, chạm 1 lần để vào lại toàn màn hình ---- */
function fFsReal() { return !!(document.fullscreenElement || document.webkitFullscreenElement); }
function fFsLost() {
  const w = $("fWrap");
  if (!FM || w.hidden || !w.classList.contains("mob") || fFsReal()) return;
  if (!pFullEl) fullPseudo(w);
  if (!w.classList.contains("fs-lost")) { w.classList.add("fs-lost"); fViewport(true); }
  setTimeout(fFixIos, 80); setTimeout(fFixIos, 400);
}
function fFsBack() {
  const w = $("fWrap");
  if (!FM || !w.classList.contains("fs-lost")) return;
  w.classList.remove("fs-lost");
  const req = w.requestFullscreen || w.webkitRequestFullscreen;
  if (req && document.fullscreenEnabled !== false && !fFsReal()) {
    try { const p = req.call(w); if (p && p.then) p.then(() => { bOrientLock(); setTimeout(fFixIos, 150); }).catch(() => {}); } catch (e) {}
  }
  bOrientLock(); setTimeout(fFixIos, 150);
}
["fullscreenchange", "webkitfullscreenchange"].forEach((ev) => document.addEventListener(ev, () => setTimeout(fFsLost, 60)));
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState !== "visible" || !FM) return;
  FM.lastT = 0; FM.keys.clear(); FM.joy = { x: 0, y: 0 }; if (FM.me) FM.me.fire = false;
  [150, 600].forEach((ms) => setTimeout(fFsLost, ms));
});
window.addEventListener("pageshow", () => setTimeout(fFsLost, 200));
["pointerup", "touchend", "click"].forEach((ev) => $("fWrap").addEventListener(ev, fFsBack, true));
function fQuit(force) {
  if (FM && !FM.over && !force) { askConfirm(FM.local ? "Thoát trận này?" : FR && FR.host ? "Bạn là chủ phòng. Thoát sẽ kết thúc trận của mọi người. Thoát?" : "Thoát khỏi trận?", "Thoát").then((ok) => { if (ok) fQuit(true); }); return; }
  fullExit(); fStopView(); $("fWrap").hidden = true;
  if (FR) fLeaveRoom(true);
  $("funLobby").hidden = false; fLobbyUi();
}
function fPlayBots() {
  if (fLimited()) { fLimitMsg(); fLobbyUi(); return; }
  const team = fSelMode === "team", n = team ? 8 : 6, slots = [{ id: bMe(), name: bMyName(), team: 0, cos: fMyCos() }];
  for (let i = 1; i < n; i++) slots.push({ id: "bot" + i, name: F_BOTNAMES[i - 1], bot: true, team: team ? (i < 4 ? 0 : 1) : i });
  const seed = (Math.random() * 1e9) | 0, sim = fNewSim(slots, fSelMode, seed);
  fStartView({ host: true, local: true, sim, seed, meta: fMeta(sim), mode: fSelMode });
}
/* ---- điều khiển: cần điều hướng (trái), vuốt để xoay, nút bắn giữ để bắn liên thanh (phải) ---- */
(function fCtlInit() {
  const st = $("fStage"), tr = new Map(), joy = $("fJoy"), knob = joy.querySelector("i"), JR = 56;
  const look = (t, x, y) => { if (FM && FM.me && !FM.meDead) { const k = FM.scope ? 0.35 : 1; FM.me.yaw -= (x - t.lx) * FC.SENS * k; if (y !== undefined && t.ly !== undefined) FM.me.pitch = Math.max(-FC.PITCH, Math.min(FC.PITCH, (FM.me.pitch || 0) - (y - t.ly) * FC.SENS * 0.8 * k)); } t.lx = x; t.ly = y; };
  st.addEventListener("pointerdown", (e) => {
    if (!FM || FM.spec || e.target.closest("button,.overlay,.f-end")) return;
    if (e.pointerType === "mouse") {
      if (!B_COARSE && st.requestPointerLock && document.pointerLockElement !== st && e.target === $("fCanvas")) { try { const p = st.requestPointerLock(); if (p && p.catch) p.catch(() => {}); } catch (er) {} }
      if (document.pointerLockElement === st) { if (e.button === 0 && FM.me) FM.me.fire = true; else if (e.button === 2 && FM.me) fSetScope(!FM.scope); return; }
      tr.set(e.pointerId, { kind: "look", lx: e.clientX, ly: e.clientY }); return;
    }
    e.preventDefault();
    const r = st.getBoundingClientRect();
    if (e.clientX - r.left < r.width * 0.45 && ![...tr.values()].some((t) => t.kind === "joy")) {
      tr.set(e.pointerId, { kind: "joy", x0: e.clientX, y0: e.clientY }); joy.hidden = false; joy.style.left = (e.clientX - r.left) + "px"; joy.style.top = (e.clientY - r.top) + "px"; knob.style.transform = "translate(-50%,-50%)";
    } else if (FM.me && !FM.meDead && fInFan(r, e.clientX, e.clientY)) {
      // chạm trong vùng hình quạt góc phải dưới: nút bắn nhảy tới dưới ngón tay, giữ để bắn, kéo để di chuyển tâm ngắm.
      // chạm ngoài vùng quạt (phía trên bên phải): chỉ vuốt để ngắm, không bắn
      const t = { kind: "fire", lx: e.clientX, ly: e.clientY }; tr.set(e.pointerId, t); fFloat(t, e.clientX, e.clientY);
      FM.me.fire = true; fire.classList.add("on");
    } else tr.set(e.pointerId, { kind: "look", lx: e.clientX, ly: e.clientY });
  });
  const fire = $("fFire");
  // vùng bắn: hình quạt (một phần tư hình tròn) ở góc phải dưới màn chơi
  const fFanR = (r) => Math.min(r.width / 3, r.height * 0.75); // bán kính ≈ 1/3 chiều ngang màn chơi
  const fInFan = (r, x, y) => { const dx = r.right - x, dy = r.bottom - y; return dx >= 0 && dy >= 0 && Math.hypot(dx, dy) <= fFanR(r); };
  // nút bắn đi theo ngón tay (giới hạn trong khung chơi), thả tay thì về chỗ cũ
  const fFloat = (t, x, y) => {
    if (t.hx === undefined) { const prev = fire.style.transform; fire.style.transform = "none"; const b = fire.getBoundingClientRect(); fire.style.transform = prev; t.hx = b.left + b.width / 2; t.hy = b.top + b.height / 2; t.hr = b.width / 2; }
    // nút đi theo ngón tay nhưng chỉ trong vùng quạt; ngón tay kéo ra ngoài vẫn tiếp tục ngắm
    const r = st.getBoundingClientRect(), R = fFanR(r), ox = r.right, oy = r.bottom;
    let dx = Math.max(t.hr + 4, ox - x), dy = Math.max(t.hr + 4, oy - y); const d = Math.hypot(dx, dy), lim = R - t.hr * 0.6;
    if (d > lim) { dx *= lim / d; dy *= lim / d; dx = Math.max(t.hr + 4, dx); dy = Math.max(t.hr + 4, dy); }
    const cx = ox - dx, cy = oy - dy;
    fire.classList.add("float"); fire.style.transform = `translate(${Math.round(cx - t.hx)}px, ${Math.round(cy - t.hy)}px)`;
  };
  fire.addEventListener("pointerdown", (e) => { e.preventDefault(); e.stopPropagation(); if (!FM || !FM.me) return; const t = { kind: "fire", lx: e.clientX, ly: e.clientY }; tr.set(e.pointerId, t); fFloat(t, e.clientX, e.clientY); FM.me.fire = true; fire.classList.add("on"); try { fire.setPointerCapture(e.pointerId); } catch (er) {} });
  const move = (e) => {
    if (document.pointerLockElement === st && e.pointerType === "mouse") { if (FM && FM.me && !FM.meDead) { const k = FM.scope ? 0.35 : 1; FM.me.yaw -= (e.movementX || 0) * FC.MSENS * k; FM.me.pitch = Math.max(-FC.PITCH, Math.min(FC.PITCH, (FM.me.pitch || 0) - (e.movementY || 0) * FC.MSENS * k)); } return; }
    const t = tr.get(e.pointerId); if (!t || !FM) return;
    if (t.kind === "joy") { let dx = e.clientX - t.x0, dy = e.clientY - t.y0; const l = Math.hypot(dx, dy); if (l > JR) { dx *= JR / l; dy *= JR / l; } FM.joy = { x: dx / JR, y: dy / JR }; knob.style.transform = `translate(calc(-50% + ${dx}px), calc(-50% + ${dy}px))`; }
    else { look(t, e.clientX, e.clientY); if (t.kind === "fire" && t.hx !== undefined) fFloat(t, e.clientX, e.clientY); }
  };
  const up = (e) => {
    if (document.pointerLockElement === st && e.pointerType === "mouse") { if (FM && FM.me && e.button === 0) FM.me.fire = false; return; }
    const t = tr.get(e.pointerId); if (!t) return; tr.delete(e.pointerId);
    if (t.kind === "joy") { if (FM) FM.joy = { x: 0, y: 0 }; joy.hidden = true; }
    if (t.kind === "fire") { if (FM && FM.me) FM.me.fire = false; fire.classList.remove("on", "float"); fire.style.transform = ""; }
  };
  window.addEventListener("pointermove", move, { passive: true }); window.addEventListener("pointerup", up); window.addEventListener("pointercancel", up);
  fire.addEventListener("pointermove", move); fire.addEventListener("pointerup", up); fire.addEventListener("pointercancel", up);
  fire.addEventListener("contextmenu", (e) => e.preventDefault()); st.addEventListener("contextmenu", (e) => e.preventDefault());
  const swap = () => { if (!FM || !FM.me || FM.meDead) return; fSetW(fWNext(FM.me.w)); };
  const tap = (id, fn) => { const b = $(id); if (b) b.addEventListener("pointerdown", (e) => { e.preventDefault(); e.stopPropagation(); fn(); }); };
  tap("fSwap", swap);
  tap("fGren", () => fGrenThrow());
  tap("fScope", () => { if (FM) fSetScope(!FM.scope); });
  const cb = $("fCam"); if (cb) cb.addEventListener("click", () => { if (FM) fSetTp(!FM.tp); fSetScope(FM && FM.scope); });
  $("fReload").addEventListener("pointerdown", (e) => { e.preventDefault(); e.stopPropagation(); if (!FM || !FM.me) return; const W = F_W[FM.me.w]; if (W.mag && FM.lmag < W.mag && (W.inf || FM.lres > 0)) { FM.me.r = 1; FM.lrel = true; fSetScope(false); fSendIn(performance.now(), true); } });
  st.addEventListener("wheel", (e) => { if (!FM || !FM.me || FM.spec || FM.meDead) return; e.preventDefault(); const i = F_WORDER.indexOf(FM.me.w), n = F_WORDER.length; fSetW(F_WORDER[(i + (e.deltaY > 0 ? 1 : n - 1)) % n]); }, { passive: false });
  document.addEventListener("pointerlockchange", () => { if (document.pointerLockElement !== st && FM && FM.me) FM.me.fire = false; $("fWrap").classList.toggle("locked", document.pointerLockElement === st); });
  const KEYS = new Set(["KeyW", "KeyA", "KeyS", "KeyD", "ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "Space"]);
  document.addEventListener("keydown", (e) => {
    if (!FM || $("fWrap").hidden || FM.spec || e.target.closest("input,textarea,select") || document.querySelector(".cfm")) return;
    if (KEYS.has(e.code)) { e.preventDefault(); FM.keys.add(e.code); }
    if (e.code === "Space" || e.code === "KeyJ") { if (FM.me) FM.me.fire = true; }
    else if (e.code === "KeyQ" || e.code === "Tab") { e.preventDefault(); if (!e.repeat) swap(); }
    else if (e.code in F_WKEY) fSetW(F_WKEY[e.code]);
    else if (e.code === "KeyG" && !e.repeat) fGrenThrow();
    else if (e.code === "KeyV" && !e.repeat) { fSetTp(!FM.tp); fSetScope(FM.scope); }
    else if ((e.code === "KeyZ" || e.code === "KeyE") && !e.repeat) fSetScope(!FM.scope);
    else if (e.code === "KeyR") $("fReload").dispatchEvent(new PointerEvent("pointerdown"));
  });
  document.addEventListener("keyup", (e) => { if (!FM) return; FM.keys.delete(e.code); if ((e.code === "Space" || e.code === "KeyJ") && FM.me) FM.me.fire = false; });
  window.addEventListener("blur", () => { if (FM) { FM.keys.clear(); if (FM.me) FM.me.fire = false; FM.joy = { x: 0, y: 0 }; } });
  new ResizeObserver(() => fFit()).observe(st);
  $("fQuit").addEventListener("click", () => fQuit(false));
  $("fFull").addEventListener("click", () => fullToggle($("fWrap")));
  $("fRotSkip").addEventListener("click", () => { $("fWrap").classList.add("port-ok"); setTimeout(fFit, 60); });
  $("fSpecAll").addEventListener("click", () => { if (FM) FM.specMode = "over"; });
  $("fSpecPrev").addEventListener("click", () => { if (FM) { FM.specMode = "follow"; FM.specIdx--; fSpecLabel(); } });
  $("fSpecNext").addEventListener("click", () => { if (FM) { FM.specMode = "follow"; FM.specIdx++; fSpecLabel(); } });
})();
function fSpecLabel() { if (!FM) return; const n = (FM.meta || []).length; const i = ((FM.specIdx % n) + n) % n; $("fSpecWho").textContent = FM.specMode === "follow" ? "Đang theo: " + fNm(i) : "Toàn cảnh"; }
document.querySelectorAll("#fModes .rcard").forEach((b) => b.addEventListener("click", () => { fSelMode = b.dataset.mode; fLobbyUi(); }));
function fLobbyUi() {
  $("fLobby").hidden = false;
  const online = bOnline();
  ["fRandom", "fCreate", "fJoinBtn", "fCode"].forEach((id) => { $(id).disabled = !online; });
  $("fOnlineNote").hidden = online;
  const tn = $("fTimeNote"); if (tn) { const lim = fLimited(), left = fLeftMin(); tn.hidden = fNoLimit(); tn.className = "notice section-gap" + (lim ? " warn" : ""); tn.textContent = lim ? "⏳ Hôm nay bạn đã hết giờ chơi. Mua thêm 30 phút ở Cửa hàng bên dưới (30 token) hoặc ngày mai quay lại nhé!" : `⏳ Mỗi ngày chơi tối đa 2 giờ${typeof tokExtraMs === "function" && tokExtraMs() ? " (+" + Math.round(tokExtraMs() / 60000) + " phút đã mua)" : ""} · hôm nay còn ${left >= 60 ? Math.floor(left / 60) + " giờ" + (left % 60 ? " " + (left % 60) + " phút" : "") : left + " phút"}.`; ["fBots", "fRandom", "fCreate", "fJoinBtn"].forEach((id) => { if (lim) $(id).disabled = true; }); if (!lim) $("fBots").disabled = false; }
  document.querySelectorAll("#fModes .rcard").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.mode === fSelMode)));
}
$("fBots").addEventListener("click", fPlayBots);

/* ---- phòng chơi nhiều người (giống Đấu bom nước, tối đa 8 người) ---- */
async function fCreateRoom(isPublic) {
  if (fLimited()) { fLimitMsg(); fLobbyUi(); return; }
  if (!bOnline()) { toast("Hãy đăng nhập để tạo phòng"); return; }
  let code = "";
  for (let k = 0; k < 6; k++) { code = String(10000 + Math.floor(Math.random() * 90000)); const d = await withTimeout(db.doc("bomb/" + code).get(), 8000).catch(() => null); if (!d || !d.exists || ["closed", "end"].includes((d.data() || {}).status) && Date.now() - ((d.data() || {}).hb || 0) > 3600e3) break; }
  const spec = isTeacher();
  const room = { game: "fps", code, host: auth.id, hostName: bMyName(), mode: fSelMode, public: !!isPublic, status: "lobby", spec, slots: spec ? [] : [{ id: auth.id, name: bMyName(), team: 0, bot: false, ...(fMyCos() ? { cos: fMyCos() } : {}) }], createdAt: Date.now(), hb: Date.now(), v: 1 };
  try { await db.doc("bomb/" + code).set(room); } catch (e) { toast(permErr(e) ? "Tài khoản này chưa có quyền tạo phòng." : "Không tạo được phòng, kiểm tra mạng"); return; }
  fEnterRoom(code, room, true);
}
async function fRandom() {
  if (fLimited()) { fLimitMsg(); fLobbyUi(); return; }
  if (!bOnline()) { toast("Hãy đăng nhập để ghép phòng"); return; }
  $("fRandom").disabled = true;
  try {
    const snap = await withTimeout(db.collection("bomb").where("status", "==", "lobby").where("public", "==", true).where("mode", "==", fSelMode).get(), 10000);
    const now = Date.now(), humans = (r) => (r.slots || []).filter((s) => !s.bot).length;
    const rooms = snap.docs.map((d) => d.data()).filter((r) => r && r.game === "fps" && r.host !== auth.id && now - (r.hb || 0) < 45000 && humans(r) < FC.MAX).sort((a, b) => humans(b) - humans(a) || a.createdAt - b.createdAt);
    if (rooms.length) { await fJoin(rooms[0].code); return; }
    toast("Chưa có phòng đang chờ, đã tạo phòng mới cho bạn"); await fCreateRoom(true);
  } catch (e) { toast("Không ghép được phòng, kiểm tra mạng"); }
  finally { $("fRandom").disabled = false; }
}
async function fJoin(code) {
  code = String(code || "").replace(/\D/g, "");
  if (code.length !== 5) { toast("Mã phòng gồm 5 chữ số"); return; }
  if (!bOnline()) { toast("Hãy đăng nhập để vào phòng"); return; }
  if (fLimited()) { fLimitMsg(); fLobbyUi(); return; }
  let d; try { const s = await withTimeout(db.doc("bomb/" + code).get(), 10000); if (!s.exists) throw { code: "nf" }; d = s.data(); } catch (e) { toast(e?.code === "nf" ? "Không tìm thấy phòng " + code : "Chưa kết nối được phòng"); return; }
  if (d.game !== "fps") { location.hash = "game"; show("game"); gOpenPanel("bomb"); return bJoin(code); }
  if (d.host === auth.id) { fEnterRoom(code, d, true); return; }
  if (roomKicked(d, auth.id)) { toast("Chủ phòng đã mời bạn ra khỏi phòng này nên bạn không vào lại được"); return; }
  if (d.status !== "lobby") { toast(d.status === "play" ? "Phòng đang trong trận, chờ ván sau nhé" : "Phòng đã đóng"); return; }
  if ((d.slots || []).filter((s) => !s.bot).length >= FC.MAX) { toast("Phòng đã đủ 8 người"); return; }
  try { await db.doc("bombp/" + bPid(code, auth.id)).set({ code, uid: auth.id, name: bMyName(), ...bMyInfo(), ...(fMyCos() ? { cos: fMyCos() } : {}), at: Date.now() }); }
  catch (e) { toast(permErr(e) ? "Tài khoản của bạn chỉ có quyền xem nên chưa vào được phòng." : "Không vào được phòng"); return; }
  fEnterRoom(code, d, false);
}
function fEnterRoom(code, room, host) {
  fLeaveRoom(true); if (typeof bLeaveRoom === "function" && BR) bLeaveRoom(true);
  FR = { code, room, host, unsubs: [], peers: new Map(), members: new Map(), sigSeen: new Set(), relayIn: new Map(), hbTimer: null, joinT: Date.now() };
  $("funLobby").hidden = true; $("fRoom").hidden = false; $("fWrap").hidden = true;
  FR.unsubs.push(db.doc("bomb/" + code).onSnapshot((s) => { if (!FR || FR.code !== code) return; if (!s.exists) { fRoomGone("Phòng đã bị xoá"); return; } FR.room = s.data(); fOnRoom(); }, () => {}));
  if (host) {
    FR.unsubs.push(db.collection("bombp").where("code", "==", code).onSnapshot((snap) => { if (FR) fHostMembers(snap.docs.map((d) => ({ id: d.id, ...d.data() }))); }, () => {}));
    FR.unsubs.push(db.collection("bombsig").where("code", "==", code).onSnapshot((snap) => { if (FR) snap.docs.forEach((d) => fHostSig(d.data())); }, () => {}));
    FR.hbTimer = setInterval(() => { if (FR && FR.room.status === "lobby") db.doc("bomb/" + code).update({ hb: Date.now() }).catch(() => {}); }, 20000);
  } else FR.unsubs.push(db.doc("bombsig/" + bPid(code, auth.id)).onSnapshot((s) => { if (FR && s.exists) fClientSig(s.data()); }, () => {}));
  fRoomUi();
}
function fLeaveRoom(silent) {
  if (!FR) return;
  const fr = FR; FR = null;
  fr.unsubs.forEach((u) => { try { u(); } catch (e) {} }); clearInterval(fr.hbTimer);
  for (const p of fr.peers.values()) { try { p.pc && p.pc.close(); } catch (e) {} }
  try { fr.pc && fr.pc.close(); } catch (e) {}
  if (fr.host) { db.doc("bomb/" + fr.code).update({ status: "closed", hb: Date.now() }).catch(() => {}); writeMany([...fr.members.keys()].flatMap((uid) => [{ path: "bombp/" + bPid(fr.code, uid), op: "delete" }, { path: "bombsig/" + bPid(fr.code, uid), op: "delete" }])).catch(() => {}); }
  else db.doc("bombp/" + bPid(fr.code, auth.id)).delete().catch(() => {});
  $("fRoom").hidden = true;
  if (!silent) { $("funLobby").hidden = false; fLobbyUi(); }
}
function fRoomGone(msg) { const playing = FM && !FM.local; fLeaveRoom(true); if (playing) { fullExit(); fStopView(); $("fWrap").hidden = true; } $("funLobby").hidden = false; fLobbyUi(); toast(msg); }
function fKick(uid) {
  if (!FR || !FR.host) return;
  const code = FR.code, room = FR.room, kicked = [...new Set([...(room.kicked || []), uid])].slice(-50), slots = (room.slots || []).filter((s) => s.id !== uid);
  if (room.mode !== "team" && room.status === "lobby") slots.forEach((s, i) => { s.team = i; });
  room.kicked = kicked; room.slots = slots;
  if (FM && FM.sim && FM.host) { const p = FM.sim.players.find((x) => x.id === uid); if (p) { p.st = 1; p.dt = 1e12; p.fire = false; } }
  const peer = FR.peers.get(uid); if (peer) { try { peer.pc && peer.pc.close(); } catch (e) {} FR.peers.delete(uid); }
  FR.members.delete(uid);
  db.doc("bomb/" + code).update(room.status === "lobby" ? { kicked, slots, hb: Date.now() } : { kicked, hb: Date.now() }).catch(() => toast("Chưa mời ra được, thử lại"));
  writeMany([{ path: "bombp/" + bPid(code, uid), op: "delete" }, { path: "bombsig/" + bPid(code, uid), op: "delete" }]).catch(() => {});
  fRoomUi(); toast("Đã mời ra khỏi phòng");
}
function fSaveSlots(slots) { FR.room.slots = slots; fRoomUi(); return db.doc("bomb/" + FR.code).update({ slots }).catch(() => {}); }
function fHostMembers(list) {
  const room = FR.room, slots = (room.slots || []).slice();
  const out = list.filter((m) => roomKicked(room, m.uid));
  if (out.length) { list = list.filter((m) => !roomKicked(room, m.uid)); writeMany(out.flatMap((m) => [{ path: "bombp/" + bPid(FR.code, m.uid), op: "delete" }, { path: "bombsig/" + bPid(FR.code, m.uid), op: "delete" }])).catch(() => {}); }
  const ids = new Set(list.map((m) => m.uid));
  FR.members = new Map(list.map((m) => [m.uid, m]));
  let changed = false;
  if (room.status === "lobby") {
    for (let i = slots.length - 1; i >= 0; i--) if (!slots[i].bot && slots[i].id !== auth.id && !ids.has(slots[i].id)) { slots.splice(i, 1); changed = true; }
    for (const m of list) {
      if (slots.some((s) => s.id === m.uid)) continue;
      if (slots.length >= FC.MAX) { const bi = slots.map((s) => s.bot).lastIndexOf(true); if (bi < 0) continue; slots.splice(bi, 1); }
      const t0 = slots.filter((s) => s.team === 0).length, t1 = slots.filter((s) => s.team === 1).length;
      slots.push({ id: m.uid, name: String(m.name || "Người chơi").slice(0, 24), who: roomWho(m).slice(0, 90), team: room.mode === "team" ? (t0 <= t1 ? 0 : 1) : slots.length, bot: false, ...(fCosClean(m.cos) ? { cos: fCosClean(m.cos) } : {}) });
      changed = true; sfx("ok");
    }
  }
  for (const m of list) if (!FR.peers.has(m.uid)) fHostConnect(m.uid);
  for (const [uid, p] of FR.peers) if (!ids.has(uid)) { try { p.pc && p.pc.close(); } catch (e) {} FR.peers.delete(uid); }
  for (const m of list) if (Array.isArray(m.q)) {
    const last = FR.relayIn.get(m.uid) || 0;
    for (const it of m.q) { const seq = it && it.n, msg = it && it.m; if (seq > last) { FR.relayIn.set(m.uid, seq); fHostMsg(m.uid, msg); } }
  }
  if (changed) fSaveSlots(slots); else fRoomUi();
}
async function fHostConnect(uid) {
  const peer = { pc: null, ch: null, open: false, relay: false };
  FR.peers.set(uid, peer);
  const code = FR.code;
  if (typeof RTCPeerConnection === "undefined") { peer.relay = true; fRoomUi(); return; }
  try {
    const pc = new RTCPeerConnection({ iceServers: B_ICE }); peer.pc = pc;
    const ch = pc.createDataChannel("g", { ordered: true }); peer.ch = ch;
    try { peer.sch = pc.createDataChannel("s", { ordered: false, maxRetransmits: 0 }); } catch (e) {}
    ch.onopen = () => { peer.open = true; peer.relay = false; fRoomUi(); if (FR && FR.room.status === "play" && FM && FM.sim) ch.send(JSON.stringify({ t: "meta", meta: FM.meta, mode: FM.mode, seed: FM.seed })); };
    ch.onclose = () => { peer.open = false; };
    ch.onmessage = (e) => { try { fHostMsg(uid, JSON.parse(e.data)); } catch (er) {} };
    if (peer.sch) peer.sch.onmessage = (e) => { try { fHostMsg(uid, JSON.parse(e.data)); } catch (er) {} };
    await pc.setLocalDescription(await pc.createOffer());
    await bIceDone(pc, 2500);
    if (!FR || FR.code !== code) return;
    await db.doc("bombsig/" + bPid(code, uid)).set({ code, uid, host: auth.id, offer: pc.localDescription.sdp, at: Date.now() });
  } catch (e) { peer.relay = true; }
  setTimeout(() => { if (FR && FR.peers.get(uid) === peer && !peer.open) { peer.relay = true; fRoomUi(); } }, 12000);
}
function fHostSig(d) { if (!d || !d.answer) return; const peer = FR.peers.get(d.uid); if (!peer || !peer.pc || peer.pc.remoteDescription) return; peer.pc.setRemoteDescription({ type: "answer", sdp: d.answer }).catch(() => { peer.relay = true; }); }
function fHostMsg(uid, m) {
  if (!m || m.t !== "in" || !FM || !FM.sim || !FM.host) return;
  const S = FM.sim, p = S.players.find((x) => x.id === uid); if (!p || p.st) { if (p) p.fire = false; return; }
  const now = performance.now(), nx = +m.x, nz = +m.z;
  if (isFinite(nx) && isFinite(nz)) {
    const lim = 5.6 * Math.max(0.05, Math.min(1.5, (now - (p.lastIn || now - 100)) / 1000)) * 1.6 + 0.6;
    if (Math.hypot(nx - p.x, nz - p.z) <= lim && !fHitWall(S.g, nx, nz, FC.R * 0.7)) { p.x = nx; p.z = nz; }
  }
  p.lastIn = now; if (isFinite(+m.y)) p.yaw = +m.y; if (isFinite(+m.p)) p.pitch = Math.max(-FC.PITCH, Math.min(FC.PITCH, +m.p)); p.fire = !!m.f;
  const w = [0, 1, 2, 3, 4].includes(m.w) ? m.w : 0; if (w !== p.w) { p.w = w; p.rel = 0; }
  if (m.r) fReload(S, p);
  if (m.g) { p.gThrow = 1; p.gPitch = p.pitch; }
}
/* chủ phòng chỉ nhận trang phục, màu súng/dao, gói đạn mà người chơi thật sự đã mua (đối chiếu inv/{uid}, do luật Firestore giữ khớp với ví) */
async function fVerifyCos(slots) {
  return Promise.all(slots.map(async (sl) => {
    if (sl.bot || !sl.cos) return sl;
    if (sl.id === auth.id) return { ...sl, cos: fMyCos() || undefined };
    let inv = null; try { const d = await withTimeout(db.doc("inv/" + sl.id).get(), 5000); inv = d.exists ? d.data() : null; } catch (e) {}
    const own = new Set((inv && inv.items) || []), c = {};
    for (const k of ["skin", "gun", "knife"]) if (sl.cos[k] && own.has(sl.cos[k])) c[k] = sl.cos[k];
    if (sl.cos.ammo && inv && +inv.ammo > 0) c.ammo = true;
    const o = { ...sl }; if (Object.keys(c).length) o.cos = c; else delete o.cos; return o;
  }));
}
async function fHostStart() {
  const room = FR.room, slots = await fVerifyCos(room.slots || []);
  if (slots.length < 2) { toast("Cần ít nhất 2 người chơi (có thể thêm máy)"); return; }
  if (room.mode === "team" && (!slots.some((s) => s.team === 0) || !slots.some((s) => s.team === 1))) { toast("Mỗi đội cần ít nhất một người"); return; }
  const seed = (Math.random() * 1e9) | 0, sim = fNewSim(slots, room.mode, seed), meta = fMeta(sim);
  try { await db.doc("bomb/" + FR.code).update({ status: "play", seed, meta, startedAt: Date.now(), s: null, result: null }); } catch (e) { toast("Không bắt đầu được, thử lại"); return; }
  FR.room.status = "play";
  for (const p of FR.peers.values()) if (p.open) try { p.ch.send(JSON.stringify({ t: "meta", meta, mode: room.mode, seed })); } catch (e) {}
  fStartView({ host: true, spec: !!room.spec, sim, seed, meta, mode: room.mode, code: FR.code,
    bcast: (snap, now) => {
      if (!FR) return;
      const txt = JSON.stringify({ t: "s", s: snap }); let relay = false;
      for (const p of FR.peers.values()) {
        if (p.open) { const c = p.sch && p.sch.readyState === "open" ? p.sch : p.ch; if (c.bufferedAmount < 96000) { try { c.send(txt); } catch (e) {} } }
        else if (p.relay) relay = true;
      }
      if (relay && now - (FM.lastRelay || 0) > 250) { FM.lastRelay = now; db.doc("bomb/" + FR.code).update({ s: JSON.stringify(snap) }).catch(() => {}); }
    },
    onEnd: (snap) => { if (!FR) return; const txt = JSON.stringify({ t: "s", s: snap }); for (const p of FR.peers.values()) if (p.open) try { p.ch.send(txt); } catch (e) {} db.doc("bomb/" + FR.code).update({ status: "end", result: snap.r || null, s: JSON.stringify(snap) }).catch(() => {}); } });
}
function fBackToRoom() {
  fStopView(); $("fWrap").hidden = true; fullExit();
  if (!FR) { $("funLobby").hidden = false; return; }
  if (FR.host) db.doc("bomb/" + FR.code).update({ status: "lobby", s: null, hb: Date.now() }).catch(() => {});
  $("fRoom").hidden = false; fRoomUi();
}
async function fClientSig(d) {
  if (!d.offer || FR.sigSeen.has(d.at)) return;
  FR.sigSeen.add(d.at);
  const code = FR.code;
  if (typeof RTCPeerConnection === "undefined") { FR.relay = true; fRoomUi(); return; }
  try {
    if (FR.pc) { try { FR.pc.close(); } catch (e) {} }
    const pc = new RTCPeerConnection({ iceServers: B_ICE }); FR.pc = pc; FR.chOpen = false;
    pc.ondatachannel = (e) => {
      const ch = e.channel;
      if (ch.label === "s") { FR.sch = ch; ch.onmessage = (ev) => { try { fClientMsg(JSON.parse(ev.data)); } catch (er) {} }; return; }
      FR.ch = ch;
      ch.onopen = () => { if (!FR) return; FR.chOpen = true; FR.relay = false; fRoomUi(); };
      ch.onclose = () => { if (FR) FR.chOpen = false; };
      ch.onmessage = (ev) => { try { fClientMsg(JSON.parse(ev.data)); } catch (er) {} };
    };
    await pc.setRemoteDescription({ type: "offer", sdp: d.offer });
    await pc.setLocalDescription(await pc.createAnswer());
    await bIceDone(pc, 2500);
    if (!FR || FR.code !== code) return;
    await db.doc("bombsig/" + bPid(code, auth.id)).update({ answer: pc.localDescription.sdp, aat: Date.now() });
  } catch (e) { FR.relay = true; }
  setTimeout(() => { if (FR && FR.code === code && !FR.chOpen) { FR.relay = true; fRoomUi(); } }, 12000);
}
function fClientMsg(m) { if (m.t === "s") { if (FM && !FM.host) fOnSnap(m.s); } else if (m.t === "meta" && FR) FR.meta = m.meta; }
let fRelaySeq = 0, fRelayQ = [], fRelayTimer = null;
function fClientSend(msg) {
  if (!FR) return;
  if (FR.chOpen && FR.ch) { try { const c = FR.sch && FR.sch.readyState === "open" && !msg.r ? FR.sch : FR.ch; c.send(JSON.stringify(msg)); return; } catch (e) {} }
  fRelayQ.push({ n: ++fRelaySeq, m: msg }); if (fRelayQ.length > 12) fRelayQ = fRelayQ.slice(-12);
  if (fRelayTimer) return;
  fRelayTimer = setTimeout(() => { fRelayTimer = null; if (!FR) return; db.doc("bombp/" + bPid(FR.code, auth.id)).update({ q: fRelayQ.slice(), at: Date.now() }).catch(() => {}); }, 150);
}
function fOnRoom() {
  const r = FR.room;
  if (r.status === "closed") { if (!FR.host) fRoomGone("Chủ phòng đã đóng phòng"); return; }
  if (!FR.host && roomKicked(r, auth.id)) { fRoomGone("Chủ phòng đã mời bạn ra khỏi phòng"); return; }
  if (!FR.host) {
    const inSlots = (r.slots || []).some((s) => s.id === auth.id);
    if (r.status === "lobby" && !inSlots && Date.now() - FR.joinT > 10000 && !FM) { fRoomGone("Phòng đã đủ người"); return; }
    if (r.status === "play" && inSlots && (!FM || FM.over) && r.seed && r.seed !== FR.playedSeed && (FR.playedSeed = r.seed)) fStartView({ host: false, seed: r.seed, meta: r.meta || FR.meta || [], mode: r.mode, code: FR.code, send: fClientSend });
    if (FM && !FM.host && !FR.chOpen && r.s) { try { fOnSnap(JSON.parse(r.s)); } catch (e) {} }
  }
  if (!FM || FM.over) fRoomUi();
}
function fRoomUi() {
  if (!FR) return;
  const r = FR.room, slots = r.slots || [], box = $("fRoom"), team = r.mode === "team";
  const conn = (id) => {
    if (id === r.host) return "Chủ phòng";
    if (FR.host) { const p = FR.peers.get(id); return !p ? "Đang kết nối…" : p.open ? "Kết nối trực tiếp" : p.relay ? "Qua máy chủ dữ liệu (chậm hơn)" : "Đang kết nối…"; }
    if (id === auth.id) return FR.chOpen ? "Kết nối trực tiếp" : FR.relay ? "Qua máy chủ dữ liệu (chậm hơn)" : "Đang kết nối…";
    return "";
  };
  const lobby = r.status === "lobby";
  const slotHtml = Array.from({ length: FC.MAX }, (_, i) => {
    const s = slots[i];
    if (!s) return `<div class="b-slot empty"><span class="b-dot"></span><div><b>Chỗ trống</b><small>${FR.host ? "Chờ người chơi hoặc thêm máy" : "Chờ người chơi"}</small></div>${FR.host && lobby ? `<button class="btn small" data-addbot="1">+ Máy</button>` : ""}</div>`;
    const col = team ? F_TEAMCOL[s.team || 0] : F_COLS[i % 8];
    return `<div class="b-slot${s.id === auth.id ? " me" : ""}"><span class="b-dot" style="background:${col}"></span><div><b>${esc(s.name)}${s.bot ? " (máy)" : ""}${s.id === auth.id ? " · bạn" : ""}</b><small>${team ? F_TEAMNAME[s.team || 0] + " · " : ""}${esc(s.bot ? "Máy chơi cùng" : conn(s.id))}</small>${s.who && !s.bot ? `<small class="b-who">${esc(s.who)}</small>` : ""}</div>${FR.host && lobby ? `${team ? `<button class="btn small" data-team="${i}">Đổi đội</button>` : ""}${s.bot ? `<button class="btn small" data-rm="${i}">Bỏ</button>` : ""}` : ""}${FR.host && !s.bot && s.id !== auth.id && r.status !== "closed" ? `<button class="btn small b-kick" data-kick="${esc(s.id)}">Mời ra</button>` : ""}</div>`;
  }).join("");
  const waiting = r.status === "play" ? "Trận đang diễn ra…" : r.status === "end" ? "Trận vừa kết thúc." : FR.host ? "Đủ người thì bấm Bắt đầu. Phòng thiếu người có thể thêm máy chơi cùng." : (slots.some((s) => s.id === auth.id) ? "Đã vào phòng. Chờ chủ phòng bắt đầu…" : "Đang xin vào phòng…");
  box.innerHTML = `<div class="b-room-head"><div><div class="label">Phòng đấu súng 3D</div><div class="b-code">${esc(FR.code)}</div>${r.spec ? `<div class="notice" style="margin:6px 0">👁 ${FR.host ? "Bạn là giáo viên: bạn không chơi mà xem trận trực tiếp với vai trò khán giả." : "Thầy cô " + esc(r.hostName || "") + " đang xem trận với vai trò khán giả."}</div>` : ""}<div class="hint">${team ? "Chia 2 đội Đỏ – Xanh" : "Đấu tự do, mỗi người một phe"} · tối đa 8 người · ${r.public ? "cho phép ghép ngẫu nhiên" : "chỉ vào bằng mã phòng"}</div></div>
    ${FR.host ? `<label class="b-pub"><input type="checkbox" id="fPub"${r.public ? " checked" : ""}> Cho ghép ngẫu nhiên</label>` : ""}</div>
    ${lobby ? roomInviteHtml() : ""}
    <div class="b-slots f-slots">${slotHtml}</div><div class="notice section-gap">${waiting}</div>
    <div class="row section-gap">${FR.host ? `<button class="btn primary" id="fStartBtn"${!lobby ? " disabled" : ""}>Bắt đầu trận</button>` : ""}<button class="btn" id="fLeave">Rời phòng</button></div>`;
  box.querySelectorAll("[data-addbot]").forEach((b) => b.onclick = () => { const sl = slots.slice(); const n = sl.filter((s) => s.bot).length; const t0 = sl.filter((s) => s.team === 0).length, t1 = sl.filter((s) => s.team === 1).length; sl.push({ id: "bot" + Date.now().toString(36) + n, name: F_BOTNAMES[n % 8], bot: true, team: team ? (t0 <= t1 ? 0 : 1) : sl.length }); fSaveSlots(sl); });
  box.querySelectorAll("[data-rm]").forEach((b) => b.onclick = () => { const sl = slots.slice(); sl.splice(+b.dataset.rm, 1); if (!team) sl.forEach((s, i) => { s.team = i; }); fSaveSlots(sl); });
  box.querySelectorAll("[data-kick]").forEach((b) => b.onclick = () => { const s = slots.find((x) => x.id === b.dataset.kick); if (s) roomKickAsk(s.name, () => fKick(s.id)); });
  box.querySelectorAll("[data-team]").forEach((b) => b.onclick = () => { const sl = slots.map((s) => ({ ...s })); const s = sl[+b.dataset.team]; s.team = s.team ? 0 : 1; fSaveSlots(sl); });
  const pub = $("fPub"); if (pub) pub.onchange = () => { FR.room.public = pub.checked; db.doc("bomb/" + FR.code).update({ public: pub.checked, hb: Date.now() }).catch(() => {}); fRoomUi(); };
  const st = $("fStartBtn"); if (st) st.onclick = fHostStart;
  roomInviteWire(box, "sung", FR.code);
  $("fLeave").onclick = () => { if (FR.host && r.status === "play") { askConfirm("Rời phòng sẽ kết thúc trận của mọi người. Rời phòng?", "Rời phòng").then((ok) => { if (ok && FR) fLeaveRoom(false); }); return; } fLeaveRoom(false); };
}
$("fCreate").addEventListener("click", () => fCreateRoom(false));
$("fRandom").addEventListener("click", fRandom);
$("fJoinBtn").addEventListener("click", () => fJoin($("fCode").value));
$("fCode").addEventListener("keydown", (e) => { if (e.key === "Enter") fJoin($("fCode").value); });
$("fCode").addEventListener("input", (e) => { e.target.value = e.target.value.replace(/\D/g, "").slice(0, 5); });
function fThumb(c) {
  const g = c.createLinearGradient(0, 0, 0, 540); g.addColorStop(0, "#8fd0ff"); g.addColorStop(0.55, "#d6efff"); c.fillStyle = g; c.fillRect(0, 0, 960, 540);
  c.fillStyle = "#93cc70"; c.beginPath(); c.moveTo(0, 300); c.lineTo(960, 300); c.lineTo(960, 540); c.lineTo(0, 540); c.fill();
  c.strokeStyle = "rgba(255,255,255,.35)"; c.lineWidth = 3; for (let k = -6; k <= 6; k++) { c.beginPath(); c.moveTo(480 + k * 40, 300); c.lineTo(480 + k * 260, 540); c.stroke(); } for (let y = 320; y < 540; y += (y - 280) * 0.45) { c.beginPath(); c.moveTo(0, y); c.lineTo(960, y); c.stroke(); }
  const crate = (x, y, s) => { c.fillStyle = "#c98a4b"; c.fillRect(x, y, s, s); c.strokeStyle = "#8d5a2b"; c.lineWidth = s * 0.08; c.strokeRect(x + s * 0.05, y + s * 0.05, s * 0.9, s * 0.9); c.beginPath(); c.moveTo(x + s * 0.08, y + s * 0.08); c.lineTo(x + s * 0.92, y + s * 0.92); c.stroke(); };
  c.fillStyle = "#d9c7a8"; c.fillRect(120, 200, 190, 130); c.fillStyle = "#c4b190"; c.fillRect(120, 200, 190, 12);
  crate(640, 248, 96); crate(700, 200, 60); crate(90, 300, 120);
  // nhân vật đối thủ
  const ch = (x, y, s, col) => { c.fillStyle = "#1d1d28"; c.beginPath(); c.ellipse(x - 11 * s, y + 30 * s, 9 * s, 5 * s, 0, 0, 7); c.ellipse(x + 11 * s, y + 30 * s, 9 * s, 5 * s, 0, 0, 7); c.fill(); c.fillStyle = col; for (const sx of [-1, 1]) { c.beginPath(); c.moveTo(x + sx * 10 * s, y - 24 * s); c.lineTo(x + sx * 22 * s, y - 40 * s); c.lineTo(x + sx * 24 * s, y - 18 * s); c.fill(); } c.beginPath(); c.ellipse(x, y, 28 * s, 30 * s, 0, 0, 7); c.fill(); c.fillStyle = "rgba(255,255,255,.45)"; c.beginPath(); c.ellipse(x, y + 12 * s, 17 * s, 13 * s, 0, 0, 7); c.fill(); c.fillStyle = "#ffd84a"; c.fillRect(x - 27 * s, y - 20 * s, 54 * s, 6 * s); for (const sx of [-1, 1]) { c.fillStyle = "#fff"; c.beginPath(); c.ellipse(x + sx * 9 * s, y - 4 * s, 6 * s, 8 * s, 0, 0, 7); c.fill(); c.fillStyle = "#1d1d28"; c.beginPath(); c.ellipse(x + sx * 8 * s, y - 2 * s, 3.5 * s, 5 * s, 0, 0, 7); c.fill(); } };
  ch(470, 250, 1.6, "#3a8dff"); ch(580, 262, 1.1, "#22b573");
  c.strokeStyle = "#fff3a0"; c.lineWidth = 4; c.beginPath(); c.moveTo(760, 470); c.lineTo(486, 262); c.stroke();
  // súng góc nhìn thứ nhất
  c.save(); c.translate(760, 470); c.rotate(-0.55); c.fillStyle = "#3a3f5c"; rr(c, -40, -36, 250, 72, 14); c.fill(); c.fillStyle = "#5b8cff"; c.fillRect(-20, -30, 170, 10); c.fillStyle = "#262a3f"; c.fillRect(-120, -14, 90, 28); c.fillStyle = "#ffb020"; c.fillRect(40, 30, 40, 70); c.restore();
  c.strokeStyle = "#fff"; c.lineWidth = 4; c.beginPath(); c.moveTo(480, 250); c.lineTo(480, 266); c.moveTo(480, 286); c.lineTo(480, 302); c.moveTo(452, 276); c.lineTo(468, 276); c.moveTo(492, 276); c.lineTo(508, 276); c.stroke();
  c.fillStyle = "rgba(20,16,50,.7)"; rr(c, 24, 470, 220, 48, 14); c.fill(); c.fillStyle = "#fff"; c.font = "800 26px Nunito, sans-serif"; c.fillText("🔫 18 / 60", 44, 503);
}
try { thumb($("thumbFps"), "fps"); } catch (e) {}
