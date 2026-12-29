/* ================= PHÒNG CHƠI NHIỀU NGƯỜI (2–8 người) cho mọi trò có câu hỏi =================
   Mỗi máy tự chạy ván của mình (cùng bộ câu hỏi, cùng thứ tự) và gửi tiến độ lên phòng (racerp/<mã>__<uid>).
   Đua xe: xe của các bạn hiện trên đường theo tiến độ thật. Kéo co, Phá trụ: chia 2 đội, câu đúng của mọi thành viên
   cộng dồn cho cả đội (kéo dây / đánh trụ đối phương). Các trò còn lại: xếp hạng theo điểm. */
var RR = null;
const rPid = (code, uid) => code + "__" + String(uid).replace(/[^A-Za-z0-9_\-.~:@+]/g, "_").slice(0, 120);
const R_OFF = 8; // 1 đoạn chướng ngại = 8 đơn vị lệch trên màn hình
const R_MAX = 8;
const R_TEAM_GAMES = ["tug", "moba"];
const R_TEAM_TIME = { tug: 4 * 60000, moba: 6 * 60000 };
const R_TEAM_NAMES = ["Đội Đỏ", "Đội Xanh"], R_TEAM_COL = ["#e0523f", "#2f6fd6"];
const rGame = (r) => (r && r.game) || "race";
const rIsTeam = (r) => R_TEAM_GAMES.includes(rGame(r));
const R_HINT = {
  race: "Cả phòng trả lời cùng một bộ câu hỏi. Trả lời đúng và nhanh thì xe chạy nhanh, sai thì xe đâm chướng ngại và chậm lại. Ai về đích trước thắng.",
  tug: "Chia 2 đội Đỏ – Xanh, mỗi bạn trả lời trên máy của mình. Mỗi câu đúng của bất kỳ ai trong đội đều kéo dây về phía đội đó. Đội kéo dây qua vạch trước (hoặc dẫn trước khi hết 4 phút) thắng.",
  moba: "Chia 2 đội Đỏ – Xanh. Trụ và nhà chính nhiều máu hơn khi chơi theo phòng. Mỗi câu đúng của bất kỳ ai trong đội đều tung chiêu đánh trụ đối phương. Phá nhà chính địch trước (hoặc gây nhiều sát thương hơn khi hết 6 phút) thắng.",
  other: "Cả phòng cùng chơi trò này với cùng một bộ câu hỏi, mỗi bạn trên máy của mình. Kết thúc ván, xếp hạng theo điểm.",
};
function rOnlineUi() {
  const on = bOnline(), box = $("rMp");
  if (box) box.hidden = !GAME_KEYS.includes(selGame);
  ["rRandom", "rCreate", "rJoinBtn", "rCode"].forEach((id) => { const el = $(id); if (el) el.disabled = !on; });
  const n = $("rOnlineNote"); if (n) n.hidden = on;
  const t = $("rMpTitle"); if (t) t.textContent = R_TEAM_GAMES.includes(selGame) ? "Chơi theo phòng · 2–8 người, chia 2 đội" : selGame === "race" ? "Đua cùng bạn bè · 2–8 người trên cùng một đường đua" : "Chơi theo phòng · 2–8 người cùng chơi";
  const h = $("rMpHint"); if (h) h.textContent = R_HINT[selGame] || R_HINT.other;
  const c = $("rCreate"); if (c) c.textContent = selGame === "race" ? "Tạo phòng đua" : "Tạo phòng";
}
function rList() { return RR ? [...RR.players.values()].filter((p) => !roomKicked(RR.room, p.uid)).sort((a, b) => (a.joinedAt || 0) - (b.joinedAt || 0)) : []; }
function rCol(p) { return CAR_COLORS[(+p.car || 0) % CAR_COLORS.length][1]; }
function rTeamOf(uid) { const t = RR && RR.room && RR.room.teams ? RR.room.teams[uid] : undefined; return t === 1 ? 1 : 0; }
function rTeamSize() { const l = rList(); return Math.max(1, ...[0, 1].map((k) => l.filter((p) => rTeamOf(p.uid) === k).length)); }
// màu riêng cho từng em (trùng màu xe thì đổi sang màu khác) để khán giả dễ phân biệt
function rColMap(list) {
  const used = new Set(), m = new Map(), all = CAR_COLORS.map((c) => c[1]).concat([0x2fbf71, 0xff8a3d, 0x30c5d8, 0xf06bc4, 0x8a6b4e, 0x14a3b8, 0xe0559b, 0x7b4fd6]);
  for (const p of list) { let c = rIsTeam(RR && RR.room) ? parseInt(R_TEAM_COL[rTeamOf(p.uid)].slice(1), 16) : rCol(p); if (!rIsTeam(RR && RR.room) && used.has(c)) c = all.find((x) => !used.has(x)) || c; used.add(c); m.set(p.uid, c); }
  return m;
}
function rHex(c) { return "#" + c.toString(16).padStart(6, "0"); }
function rPool() {
  const by = new Map(bank.map((q) => [q.id, q]));
  for (const [id, q] of qExtra) if (q && !by.has(id)) by.set(id, q);
  const pool = (RR.room.qids || []).map((id) => by.get(id)).filter(Boolean);
  pool.liveSeq = true;
  return pool;
}
function rWrite(data) { if (!RR) return Promise.resolve(); return db.doc("racerp/" + rPid(RR.code, auth.id)).update({ ...data, at: Date.now() }).catch(() => {}); }
// tổng của một đội (dùng số liệu mới nhất của chính mình)
function rTeamSum(team, key) {
  if (!RR) return 0;
  const run = RR.room.run, mine = G && G.cfg && G.cfg.mp ? rMyLive() : null;
  return rList().filter((p) => p.run === run && rTeamOf(p.uid) === team).reduce((s, p) => s + (+((p.uid === auth.id && mine ? mine : p)[key]) || 0), 0);
}
// bảng xếp hạng của ván hiện tại
function rStandings(run, meLive) {
  const list = rList().filter((p) => p.run === run).map((p) => (meLive && p.uid === auth.id ? { ...p, ...meLive } : p));
  if (rGame(RR && RR.room) === "race") {
    list.sort((a, b) => {
      const fa = a.fin > 0, fb = b.fin > 0;
      if (fa !== fb) return fa ? -1 : 1;
      if (fa) return a.fin - b.fin;
      if (!!a.out !== !!b.out) return a.out ? 1 : -1;
      return (b.prog || 0) - (a.prog || 0);
    });
  } else list.sort((a, b) => (b.score || 0) - (a.score || 0) || (b.correct || 0) - (a.correct || 0));
  return list;
}
function rStateText(p, n) {
  if (rGame(RR && RR.room) !== "race") {
    const pts = `${(p.score || 0).toLocaleString("vi-VN")} điểm · đúng ${p.correct || 0}/${p.total || 0}`;
    return (p.fin > 0 ? "Xong · " : p.out ? "Dừng · " : "Đang chơi · ") + pts;
  }
  if (p.fin > 0) return `Về đích · ${(p.fin / 1000).toFixed(1)} giây`;
  if (p.out) return "Dừng đua";
  return `Đang đua · ${Math.min(100, Math.round(((p.prog || 0) / (n + 0.5)) * 100))}%`;
}
/* ---------- tạo / vào / rời phòng ---------- */
async function rCreate(isPublic) {
  if (!bOnline()) { toast("Hãy đăng nhập để tạo phòng"); return; }
  const pool = uniqPool(gamePool()).filter((q) => q.id && !String(q.id).startsWith("demo"));
  if (!pool.length) { toast("Chưa có câu hỏi phù hợp để mở phòng"); return; }
  $("rCreate").disabled = true;
  try {
    let code = "";
    for (let k = 0; k < 6; k++) {
      code = String(10000 + Math.floor(Math.random() * 90000));
      const d = await withTimeout(db.doc("racer/" + code).get(), 8000).catch(() => null);
      if (!d || !d.exists || ((d.data() || {}).status === "closed" && Date.now() - ((d.data() || {}).hb || 0) > 3600e3)) break;
    }
    const tokQ = await tokRoomQids(pool, 150, "Mở phòng chơi"); if (!tokQ) return;
    const now = Date.now();
    const room = { code, game: selGame, host: auth.id, hostName: bMyName(), spec: isTeacher(), public: !!isPublic, status: "lobby", round: selRound, subject: curSubject, topic: $("gTopic").value || "",
      qids: tokQ, run: 0, startAt: 0, n: 1, teams: {}, createdAt: now, hb: now };
    try { await db.doc("racer/" + code).set(room); } catch (e) { toast(permErr(e) ? "Tài khoản này chưa có quyền tạo phòng." : "Không tạo được phòng, kiểm tra mạng"); return; }
    await rEnter(code, room, true);
  } finally { $("rCreate").disabled = false; rOnlineUi(); }
}
async function rRandom() {
  if (!bOnline()) { toast("Hãy đăng nhập để ghép phòng"); return; }
  $("rRandom").disabled = true;
  try {
    const snap = await withTimeout(db.collection("racer").where("status", "==", "lobby").where("public", "==", true).get(), 10000);
    const now = Date.now();
    const rooms = snap.docs.map((d) => d.data()).filter((r) => r && rGame(r) === selGame && r.host !== auth.id && now - (r.hb || 0) < 45000 && (r.n || 1) < R_MAX).sort((a, b) => (b.n || 1) - (a.n || 1));
    for (const r of rooms) { if (await rJoin(r.code, true)) return; }
    toast("Chưa có phòng đang chờ, đã tạo phòng mới cho bạn");
    await rCreate(true);
  } catch (e) { toast("Chưa ghép được phòng, thử lại"); }
  finally { $("rRandom").disabled = false; rOnlineUi(); }
}
async function rJoin(code, quiet) {
  code = String(code || "").replace(/\D/g, "");
  if (code.length !== 5) { if (!quiet) toast("Mã phòng gồm 5 chữ số"); return false; }
  if (!bOnline()) { toast("Hãy đăng nhập để vào phòng"); return false; }
  let d;
  try { const s = await withTimeout(db.doc("racer/" + code).get(), 10000); if (!s.exists) throw { code: "nf" }; d = s.data(); }
  catch (e) {
    // mã phòng của Đấu bom nước / Đấu súng 3D nhập nhầm ô: chuyển sang đúng trò
    if (e?.code === "nf") { try { const b = await withTimeout(db.doc("bomb/" + code).get(), 8000); if (b.exists) { const g = (b.data() || {}).game === "fps" ? "fps" : "bomb"; if (g === "fps") { location.hash = "fun"; show("fun"); } else gOpenPanel(g); return g === "fps" ? fJoin(code) : bJoin(code); } } catch (er) {} }
    if (!quiet) toast(e?.code === "nf" ? "Không tìm thấy phòng " + code : "Chưa kết nối được phòng"); return false;
  }
  if (rGame(d) !== selGame && GAME_KEYS.includes(rGame(d))) gOpenPanel(rGame(d));
  if (d.host === auth.id && d.status !== "closed") { await rEnter(code, d, true); return true; }
  if (d.status === "closed") { if (!quiet) toast("Phòng đã đóng"); return false; }
  if (roomKicked(d, auth.id)) { if (!quiet) toast("Chủ phòng đã mời bạn ra khỏi phòng này nên bạn không vào lại được"); return false; }
  if (d.status === "play" && !isTeacher()) { if (!quiet) toast("Phòng đang chơi, chờ ván sau nhé"); return false; }
  try {
    const ps = await withTimeout(db.collection("racerp").where("code", "==", code).get(), 8000);
    if (!isTeacher() && ps.docs.length >= R_MAX && !ps.docs.some((x) => (x.data() || {}).uid === auth.id)) { if (!quiet) toast("Phòng đã đủ 8 người"); return false; }
  } catch (e) {}
  await rEnter(code, d, false);
  return true;
}
async function rEnter(code, room, host) {
  rLeave(true, true);
  const me = { code, uid: auth.id, name: bMyName(), ...bMyInfo(), rw: RW.me.tier, car: curCar(), run: room.run || 0, prog: 0, fin: 0, out: false, hearts: null, score: 0, correct: 0, total: 0, pulls: 0, dmg: 0, joinedAt: Date.now(), at: Date.now() };
  const watch = (host && room.spec) || (!host && isTeacher()); // giáo viên: luôn là khán giả, không chơi
  try { if (!watch) await db.doc("racerp/" + rPid(code, auth.id)).set(me); }
  catch (e) { toast(permErr(e) ? "Tài khoản này chưa có quyền vào phòng." : "Không vào được phòng, kiểm tra mạng"); if (host) db.doc("racer/" + code).update({ status: "closed" }).catch(() => {}); return; }
  RR = { code, host, watch, room, players: watch ? new Map() : new Map([[auth.id, me]]), unsubs: [], hb: null, ranRun: room.status === "play" ? room.run : (room.run || 0), sendT: null, last: "" };
  if (G) stopGame();
  $("gLobby").hidden = true; $("gStage").hidden = true; $("rRoom").hidden = false;
  RR.unsubs.push(db.doc("racer/" + code).onSnapshot((s) => { if (!RR || RR.code !== code) return; if (!s.exists) { rGone("Phòng đã bị xoá"); return; } RR.room = s.data(); rOnRoom(); }, () => {}));
  RR.unsubs.push(db.collection("racerp").where("code", "==", code).onSnapshot((snap) => { if (!RR || RR.code !== code) return; RR.players = new Map(snap.docs.map((d) => { const x = d.data(); return [x.uid, x]; })); rOnPlayers(); }, () => {}));
  if (host) RR.hb = setInterval(() => { if (RR && RR.host && RR.room.status !== "closed") db.doc("racer/" + code).update({ hb: Date.now() }).catch(() => {}); }, 20000);
  sfx("ok");
  rRoomUi();
  if (watch && room.status === "play") rSpecStart();
}
function rLeave(silent, quiet) {
  if (!RR) return;
  const rr = RR;
  if (!silent && rr.host && rr.room.status === "play") { askConfirm("Bạn là chủ phòng. Rời phòng sẽ đóng phòng chơi của mọi người. Rời phòng?", "Rời phòng").then((ok) => { if (ok && RR === rr) rLeave(true); }); return; }
  RR = null;
  rr.unsubs.forEach((u) => { try { u(); } catch (e) {} }); clearInterval(rr.hb); clearInterval(rr.sendT); if (rr.spec) { cancelAnimationFrame(rr.spec.raf); clearInterval(rr.spec.syncT); if (rr.spec.stage) { stopGame(); $("gStage").hidden = true; $("gOverlay").hidden = true; } }
  if (rr.host) {
    db.doc("racer/" + rr.code).update({ status: "closed", hb: Date.now() }).catch(() => {});
    writeMany([...rr.players.keys()].map((uid) => ({ path: "racerp/" + rPid(rr.code, uid), op: "delete" }))).catch(() => {});
  } else db.doc("racerp/" + rPid(rr.code, auth.id)).delete().catch(() => {});
  $("rRoom").hidden = true;
  if (!quiet) { if (G && G.cfg.mp) { stopGame(); $("gOverlay").hidden = true; $("gStage").hidden = true; } $("gLobby").hidden = false; if (typeof updateLobby === "function") updateLobby(); }
}
function rGone(msg) {
  if (!RR) return;
  const playing = G && G.cfg.mp;
  if (playing) { RR.closed = true; toast(msg + ". Bạn vẫn chơi nốt ván này."); return; }
  rLeave(true); toast(msg);
}
/* ---------- phòng chờ ---------- */
function rOnRoom() {
  const r = RR.room;
  if (r.status === "closed") { rGone("Chủ phòng đã đóng phòng"); return; }
  if (!RR.host && roomKicked(r, auth.id)) { rLeave(true); toast("Chủ phòng đã mời bạn ra khỏi phòng"); return; }
  if (r.status === "play" && r.run > RR.ranRun) { RR.ranRun = r.run; if (RR.watch) rSpecStart(); else rCountdown(); return; }
  if (RR.watch && RR.spec && r.status !== "play") { rSpecStop(); $("rRoom").hidden = false; $("gLobby").hidden = true; rRoomUi(); return; }
  // giáo viên dừng ván giữa chừng: em đang chơi thì dừng và về phòng
  if (r.status === "lobby" && G && G.cfg.mp && !G.mpFin && !G.mpOut) { G.mpOut = true; const me = rMyLive() || {}; rWrite({ out: true, prog: me.prog || 0, score: me.score || 0 }); rBackToRoom(); toast("Thầy cô đã dừng ván chơi"); return; }
  if (RR.spec) return;
  if (!(G && G.cfg.mp) && !RR.counting) rRoomUi();
}
function rOnPlayers() {
  const r = RR.room, list = rList();
  if (RR.host) {
    const out = [...RR.players.values()].filter((p) => roomKicked(r, p.uid));
    if (out.length) writeMany(out.map((p) => ({ path: "racerp/" + rPid(RR.code, p.uid), op: "delete" }))).catch(() => {});
    if ((r.n || 0) !== list.length && r.status !== "closed") { r.n = list.length; db.doc("racer/" + RR.code).update({ n: list.length }).catch(() => {}); }
    // chia đội: người mới vào được xếp vào đội ít người hơn
    if (rIsTeam(r) && r.status === "lobby") {
      const teams = { ...(r.teams || {}) }; let changed = false;
      for (const p of list) if (teams[p.uid] !== 0 && teams[p.uid] !== 1) { const c = [0, 1].map((k) => list.filter((x) => teams[x.uid] === k).length); teams[p.uid] = c[0] <= c[1] ? 0 : 1; changed = true; }
      if (changed) { r.teams = teams; db.doc("racer/" + RR.code).update({ teams }).catch(() => {}); }
    }
    if (r.status === "play") {
      const cur = list.filter((p) => p.run === r.run);
      const allDone = cur.length && cur.every((p) => p.fin > 0 || p.out);
      if ((allDone || Date.now() - (r.startAt || 0) > 15 * 60000) && !RR.ending) {
        RR.ending = true;
        setTimeout(() => { if (RR && RR.host) db.doc("racer/" + RR.code).update({ status: "lobby", hb: Date.now() }).then(() => { if (RR) RR.ending = false; }, () => { if (RR) RR.ending = false; }); }, 1500);
      }
    }
  }
  if (RR.spec) return;
  if (G && G.cfg.mp) { rTeamSync(); rMini(); rStandRender(); }
  else if (!$("rRoom").hidden && !RR.counting) rRoomUi();
}
function rRoomUi() {
  if (!RR) return;
  const r = RR.room, list = rList(), box = $("rRoom"), game = rGame(r), team = rIsTeam(r);
  const n = (ROUNDS[r.round] && ROUNDS[r.round].race && ROUNDS[r.round].race.n) || 8;
  const cm = rColMap(list);
  const slot = (i) => {
    const p = list[i];
    if (!p) return `<div class="b-slot empty"><span class="b-dot"></span><div><b>Chỗ trống</b><small>Chờ người chơi</small></div></div>`;
    const st = r.status === "play" && p.run === r.run ? rStateText(p, n) : p.uid === r.host ? "Chủ phòng" : "Sẵn sàng";
    const tm = team ? rTeamOf(p.uid) : -1;
    return `<div class="b-slot${p.uid === auth.id ? " me" : ""}"><span class="b-dot" style="background:${team ? R_TEAM_COL[tm] : rHex(cm.get(p.uid) || rCol(p))}"></span><div><b>${esc(rwName(p.rw, p.name || "Bạn"))}${p.uid === auth.id ? " · bạn" : ""}</b><small>${team ? R_TEAM_NAMES[tm] + " · " : ""}${esc(st)}</small>${roomWho(p) ? `<small class="b-who">${esc(roomWho(p))}</small>` : ""}</div>${RR.host && team && r.status === "lobby" ? `<button class="btn small" data-team="${esc(p.uid)}" title="Chuyển sang đội kia">Đổi đội</button>` : ""}${RR.host && p.uid !== auth.id && r.status !== "closed" ? `<button class="btn small b-kick" data-kick="${esc(p.uid)}" title="Mời ra khỏi phòng">Mời ra</button>` : ""}</div>`;
  };
  const last = r.run > 0 && r.status === "lobby" ? rStandings(r.run) : [];
  const lastHtml = last.length ? `<div class="label section-gap">Kết quả ván vừa rồi</div><div class="r-stand">${last.map((p, i) => `<div class="${p.uid === auth.id ? "me" : ""}"><span>${i + 1}. ${esc(p.name || "Bạn")}${team ? " · " + R_TEAM_NAMES[rTeamOf(p.uid)] : ""}</span><span>${esc(game === "race" ? (p.fin > 0 ? (p.fin / 1000).toFixed(1) + " giây" : p.out ? "Không về đích" : "—") : (p.score || 0).toLocaleString("vi-VN") + " điểm")}</span></div>`).join("")}</div>` : "";
  const need = r.spec ? 1 : 2;
  const cnt = [0, 1].map((k) => list.filter((p) => rTeamOf(p.uid) === k).length);
  const teamOk = !team || (cnt[0] > 0 && cnt[1] > 0);
  const waiting = r.status === "play" ? "Ván chơi đang diễn ra…" : RR.host ? (list.length < need ? (r.spec ? `Chờ học sinh vào phòng: đọc mã phòng cho các em nhập ở trò ${GAMES[game]}, mục Chơi theo phòng.` : "Cần ít nhất 2 người. Gửi mã phòng cho bạn bè hoặc bật ghép ngẫu nhiên.") : !teamOk ? "Mỗi đội cần ít nhất 1 người. Bấm Đổi đội để chia lại." : "Đủ người rồi, bấm Bắt đầu!") : "Đã vào phòng. Chờ chủ phòng bắt đầu…";
  const teamHead = team ? `<div class="r-teams">${[0, 1].map((k) => `<span style="--tc:${R_TEAM_COL[k]}"><b>${R_TEAM_NAMES[k]}</b> ${cnt[k]} người</span>`).join("")}</div>` : "";
  box.innerHTML = `<div class="b-room-head"><div><div class="label">${game === "race" ? "Phòng đua xe" : "Phòng chơi · " + esc(GAMES[game] || "")}</div><div class="b-code">${esc(RR.code)}</div>${r.spec || RR.watch ? `<div class="notice" style="margin:6px 0">👁 ${RR.watch ? "Bạn là giáo viên: bạn không chơi mà xem trực tiếp với vai trò khán giả." : "Thầy cô " + esc(r.hostName || "") + " đang xem trực tiếp với vai trò khán giả."}</div>` : ""}<div class="hint">${esc((ROUNDS[r.round] || {}).label || "")}${game === "race" ? ` · ${n} chướng ngại` : ""} · ${esc(r.subject || "")}${r.topic ? " · " + esc(r.topic) : ""} · tối đa ${R_MAX} người${team ? " · chia 2 đội" : ""}</div></div>
    ${RR.host ? `<label class="b-pub"><input type="checkbox" id="rPub"${r.public ? " checked" : ""}> Cho ghép ngẫu nhiên</label>` : ""}</div>
    ${r.status === "lobby" ? roomInviteHtml() : ""}${teamHead}
    <div class="b-slots">${Array.from({ length: R_MAX }, (_, i) => slot(i)).join("")}</div>${lastHtml}<div class="notice section-gap">${waiting}</div>
    <div class="row section-gap">${RR.host ? `<button class="btn primary" id="rStartBtn"${r.status !== "lobby" || list.length < need || !teamOk ? " disabled" : ""}>${game === "race" ? (r.run ? "Đua ván mới" : "Bắt đầu đua") : r.run ? "Chơi ván mới" : "Bắt đầu"}</button>` : ""}<button class="btn" id="rLeaveBtn">Rời phòng</button></div>`;
  const pub = $("rPub"); if (pub) pub.onchange = () => { RR.room.public = pub.checked; db.doc("racer/" + RR.code).update({ public: pub.checked, hb: Date.now() }).catch(() => {}); };
  const st = $("rStartBtn"); if (st) st.onclick = rStart;
  box.querySelectorAll("[data-kick]").forEach((b) => b.onclick = () => { const p = list.find((x) => x.uid === b.dataset.kick); if (p) roomKickAsk(p.name, () => rKick(p.uid)); });
  box.querySelectorAll("[data-team]").forEach((b) => b.onclick = () => { const teams = { ...(RR.room.teams || {}) }; teams[b.dataset.team] = rTeamOf(b.dataset.team) ? 0 : 1; RR.room.teams = teams; db.doc("racer/" + RR.code).update({ teams }).catch(() => toast("Chưa đổi được đội, thử lại")); rRoomUi(); });
  roomInviteWire(box, "dua", RR.code);
  $("rLeaveBtn").onclick = () => rLeave(false);
}
function rKick(uid) {
  if (!RR || !RR.host) return;
  const code = RR.code, kicked = [...new Set([...(RR.room.kicked || []), uid])].slice(-50);
  RR.room.kicked = kicked; RR.players.delete(uid);
  db.doc("racer/" + code).update({ kicked, n: rList().length, hb: Date.now() }).catch(() => toast("Chưa mời ra được, thử lại"));
  db.doc("racerp/" + rPid(code, uid)).delete().catch(() => {});
  if (!RR.spec) rRoomUi();
  toast("Đã mời ra khỏi phòng");
}
async function rStart() {
  if (!RR || !RR.host || RR.room.status !== "lobby") return;
  const list = rList();
  if (list.length < (RR.room.spec ? 1 : 2)) { toast(RR.room.spec ? "Chưa có học sinh trong phòng" : "Cần ít nhất 2 người để chơi"); return; }
  if (rIsTeam(RR.room) && [0, 1].some((k) => !list.some((p) => rTeamOf(p.uid) === k))) { toast("Mỗi đội cần ít nhất 1 người"); return; }
  const run = (RR.room.run || 0) + 1;
  $("rStartBtn").disabled = true;
  try { await db.doc("racer/" + RR.code).update({ status: "play", run, startAt: Date.now() + 4500, qids: shuffle((RR.room.qids || []).slice()), hb: Date.now() }); }
  catch (e) { toast("Không bắt đầu được, thử lại"); rRoomUi(); }
}
function rCountdown() {
  const r = RR.room, rr = RR, game = rGame(r);
  RR.counting = true;
  rWrite({ run: r.run, prog: 0, fin: 0, out: false, hearts: null, score: 0, correct: 0, total: 0, pulls: 0, dmg: 0, car: selCar });
  ensureQs(r.qids || []).catch(() => {});
  if (G) { stopGame(); $("gOverlay").hidden = true; }
  $("gStage").hidden = true; $("gLobby").hidden = true; $("rRoom").hidden = false;
  const tm = rIsTeam(r) ? `<div class="notice" style="margin:8px auto;max-width:360px;border-color:${R_TEAM_COL[rTeamOf(auth.id)]}">Bạn ở <b style="color:${R_TEAM_COL[rTeamOf(auth.id)]}">${R_TEAM_NAMES[rTeamOf(auth.id)]}</b></div>` : "";
  $("rRoom").innerHTML = `<div style="text-align:center"><div class="label">Phòng ${esc(RR.code)} · ${esc(GAMES[game] || "")} · ván ${r.run}</div><h2>${game === "race" ? "Chuẩn bị xuất phát!" : "Chuẩn bị!"}</h2>${tm}<div class="b-code" id="rCount" style="font-size:72px">3</div><div class="hint">${game === "race" ? "Trả lời đúng và nhanh để xe bứt tốc." : rIsTeam(r) ? "Mỗi câu đúng của bạn giúp cả đội." : "Trả lời đúng để ghi thật nhiều điểm."}</div></div>`;
  const step = () => {
    if (RR !== rr) return;
    const left = r.startAt - Date.now();
    if (left <= 0) { RR.counting = false; rLaunch(); return; }
    const el = $("rCount"); const n = Math.ceil(left / 1000);
    if (el && el.textContent !== String(n)) { el.textContent = n; sfx("tick"); }
    setTimeout(step, 200);
  };
  step();
}
async function rLaunch() {
  if (!RR) return;
  let pool = rPool();
  if (pool.length < (RR.room.qids || []).length) { await ensureQs(RR.room.qids || []).catch(() => {}); if (!RR) return; pool = rPool(); }
  if (!pool.length) { toast("Không tải được câu hỏi của phòng"); rRoomUi(); return; }
  const game = rGame(RR.room);
  if (game === "race") {
    // xe của các bạn: màu xe riêng, trùng màu thì đổi màu khác
    const used = new Set([CAR_COLORS[curCar()][1]]), extra = [0x2fbf71, 0xff8a3d, 0x30c5d8, 0xf06bc4, 0x8a6b4e, 0x14a3b8, 0xe0559b];
    RR.rivals = rList().filter((p) => p.uid !== auth.id).slice(0, R_MAX - 1).map((p) => {
      let col = rCol(p); if (used.has(col)) col = CAR_COLORS.map((c) => c[1]).concat(extra).find((c) => !used.has(c)) || col;
      used.add(col); return { id: p.uid, name: String(p.name || "Bạn").slice(0, 16), col };
    });
  }
  $("rRoom").hidden = true;
  const name = bMyName(), team = rTeamOf(auth.id);
  launch({ game, round: RR.room.round, name, pool, topic: RR.room.topic || "", mp: RR.code, team, vsAI: false, ai: "vua", teamA: R_TEAM_NAMES[0], teamB: R_TEAM_NAMES[1], teams: game === "heist" ? [name] : null });
  if (game !== "race") rMpBegin();
}
/* ---------- Giáo viên xem trực tiếp (khán giả) ---------- */
function rSpecStart() {
  const r = RR.room, rr = RR, game = rGame(r);
  rSpecStop();
  if (G) { stopGame(); $("gOverlay").hidden = true; }
  $("gLobby").hidden = true;
  const n = (ROUNDS[r.round] && ROUNDS[r.round].race && ROUNDS[r.round].race.n) || 8;
  RR.spec = { n, disp: new Map(), raf: 0, fx: [], game };
  const team = rIsTeam(r), stage = game !== "race";
  const table = `<div class="table-wrap"><table class="b-res r-spec-table"><thead><tr><th>Hạng</th><th>Học sinh</th>${team ? "<th>Đội</th>" : ""}<th>${game === "race" ? "Tiến độ" : "Đóng góp"}</th><th class="n">Đúng</th><th class="n">Điểm</th><th>Trạng thái</th></tr></thead><tbody id="rSpecRows"></tbody></table></div>`;
  const head = `<div class="r-spec-head"><div><div class="label">👁 Đang xem trực tiếp · ${esc(GAMES[game] || "")} · phòng ${esc(RR.code)} · ván ${r.run}</div><h2 id="rSpecTitle">Chuẩn bị…</h2></div><div class="row">${stage ? "" : `<button class="btn" id="rSpecFull" data-full type="button" aria-label="Toàn màn hình">⛶<span class="fs-l"> Toàn màn hình</span></button>`}${RR.host ? `<button class="btn" id="rSpecStop" type="button">Dừng ván</button>` : ""}</div></div>`;
  if (stage) {
    // giống Đấu bom nước / Đấu súng 3D: giáo viên nhìn thấy màn chơi chung, cập nhật trực tiếp theo các em
    RR.spec.stage = true;
    $("rRoom").hidden = true; $("gStage").hidden = false; $("gOverlay").hidden = true;
    const is3d = game === "moba";
    $("gCanvas").hidden = is3d; $("g3d").hidden = !is3d; fitCanvas(); parts = [];
    $("gPanel").innerHTML = `<div class="r-spec-panel">${head}${team ? `<div class="r-tw" id="rTeamView"></div>` : ""}${table}</div>`;
    hud(`<span class="pill">👁 Khán giả</span>`, `<span class="pill" id="rSpecHud">${esc(GAMES[game] || "")} · phòng ${esc(RR.code)}</span>`, "");
    rSpecScene(game).then(() => { if (RR !== rr || !RR.spec) return; if (!raf) raf = requestAnimationFrame(frame); });
    RR.spec.syncT = setInterval(() => { if (RR !== rr || !RR.spec) return; rSpecRows(); rSpecSync(); }, 400);
    $("gStage").scrollIntoView({ block: "start", behavior: "smooth" });
  } else {
    $("gStage").hidden = true; $("rRoom").hidden = false;
    $("rRoom").innerHTML = head + `<div class="r-track"><canvas id="rTrack" aria-label="Đường đua trực tiếp"></canvas></div>` + table;
    $("rSpecFull").onclick = () => fullToggle($("rRoom")); fullSync();
    const loop = (t) => { if (!RR || !RR.spec) return; rSpecDraw(t); RR.spec.raf = requestAnimationFrame(loop); };
    RR.spec.raf = requestAnimationFrame(loop);
  }
  const sb = $("rSpecStop"); if (sb) sb.onclick = () => askConfirm("Dừng ván này? Các em đang chơi sẽ dừng lại và quay về phòng.", "Dừng ván").then((ok) => { if (ok && RR === rr) db.doc("racer/" + RR.code).update({ status: "lobby", stopped: Date.now(), hb: Date.now() }).catch(() => {}); });
  rSpecRows();
}
function rSpecStop() {
  if (!RR || !RR.spec) return;
  const sp = RR.spec; RR.spec = null;
  cancelAnimationFrame(sp.raf); clearInterval(sp.syncT);
  if (sp.stage) { stopGame(); if (pFullEl || document.fullscreenElement) try { fullExit(); } catch (e) {} $("gStage").hidden = true; $("gOverlay").hidden = true; }
}
// dựng màn chơi chung cho khán giả
async function rSpecScene(game) {
  if (game === "tug") { const s = rTeamState(); scene = TugScene(s.W, R_TEAM_NAMES.slice()); return; }
  if (game === "moba") {
    try {
      const THREE = await three(); if (!RR || !RR.spec) return;
      renderer3(); fit3();
      scene = MobaScene(THREE, MOBA_HEROES[selHero] || MOBA_HEROES[0]);
      const k = 2 * rTeamSize();
      for (const t of ["blue", "red"]) scene.S[t].forEach((x) => { x.hp = x.max = MOBA_HP[x.i] * k; x.bar.fg.scale.x = 1; });
      RR.spec.busy = true; if (!raf) raf = requestAnimationFrame(frame); await scene.intro(); if (RR && RR.spec) RR.spec.busy = false;
    } catch (e) { $("gCanvas").hidden = false; $("g3d").hidden = true; scene = SpecArena(game); }
    return;
  }
  scene = SpecArena(game);
}
// cập nhật màn chơi chung theo dữ liệu của các em
function rSpecSync() {
  if (!RR || !RR.spec || !scene) return;
  const game = RR.spec.game, list = rStandings(RR.room.run), allDone = list.length && list.every((p) => p.fin > 0 || p.out);
  if (game === "tug" && scene.pull) {
    const s = rTeamState(); let k = 0;
    while (scene.pos !== s.D && k < 3) { scene.pull(scene.pos < s.D ? 1 : 0); k++; }
    scene.pos = s.D;
    const h = $("rSpecHud"); if (h) h.textContent = `${R_TEAM_NAMES[0]} ${s.pulls[0]} – ${s.pulls[1]} ${R_TEAM_NAMES[1]} · ${rLeftText(RR.room.startAt + R_TEAM_TIME.tug)}`;
    if (scene.winner === null && (s.win !== undefined || (allDone && s.D !== 0))) scene.finish(s.win !== undefined ? s.win : s.D < 0 ? 0 : 1);
  } else if (game === "moba" && scene.S) {
    // phe xanh trên màn hình = Đội Xanh, phe đỏ = Đội Đỏ
    const s = rTeamState(), want = { red: s.dmg[1], blue: s.dmg[0] };
    const h = $("rSpecHud"); if (h) h.textContent = `${R_TEAM_NAMES[0]} còn ${s.hp[0]} máu · ${R_TEAM_NAMES[1]} còn ${s.hp[1]} máu · ${rLeftText(RR.room.startAt + R_TEAM_TIME.moba)}`;
    if (RR.spec.busy) return;
    for (const side of ["red", "blue"]) {
      const d = want[side] - mobaLost(side); if (d <= 0) continue;
      if (d > 4 || !scene.alive(side)) { mobaApply(side, d); continue; }
      RR.spec.busy = true; const sp = RR.spec;
      (side === "red" ? scene.attack(d >= 2 ? 2 : 0, Math.min(2, d)) : scene.hurt(Math.min(2, d))).catch(() => {}).then(() => { sp.busy = false; });
      break;
    }
  } else if (scene.arena) {
    scene.sync(list);
    const h = $("rSpecHud"); if (h) h.textContent = `${GAMES[game]} · ${list.filter((p) => p.fin > 0).length}/${list.length} em đã xong`;
  }
}
/* Đấu trường khán giả cho các trò chơi cá nhân: mỗi em một làn, nhân vật tiến lên theo điểm */
const ARENA_LOOK = {
  hunt: { sky: ["#8fd3ff", "#e8f7ff"], ground: "#7ccc5a", goal: "🧰", title: "TRUY TÌM BÁU VẬT" },
  heist: { sky: ["#2b2f55", "#58609a"], ground: "#6b7393", goal: "💰", title: "CƯỚP NGÂN HÀNG" },
  monster: { sky: ["#6a5acd", "#c9b8ff"], ground: "#5b8f4a", goal: "👾", title: "SĂN QUÁI VẬT" },
  climb: { sky: ["#ffb36b", "#ffe7c4"], ground: "#a9835a", goal: "⚡", title: "LEO THANG NĂNG LƯỢNG" },
  fish: { sky: ["#6ed0f0", "#d8f6ff"], ground: "#3fa2d6", goal: "🐟", title: "CÂU CÁ NĂNG LƯỢNG" },
};
function SpecArena(game) {
  const L = ARENA_LOOK[game] || ARENA_LOOK.hunt, kids = new Map(), floats = [];
  const SH = ["#ff8a3d", "#3a8dff", "#22b573", "#a05cff", "#ff5a5f", "#14b8c4", "#ff6fb5", "#8a6b4e"], SK = ["#f3c9a0", "#d39a6d", "#e8b48a", "#f3d2b3"], HR = ["#3b2a20", "#1d1d1d", "#6b3e1f", "#2a1c12"];
  let order = [];
  return {
    t: 0, arena: true,
    sync(list) {
      const top = Math.max(800, 1.15 * Math.max(0, ...list.map((p) => p.score || 0)));
      order = list.map((p) => p.uid);
      list.forEach((p, i) => {
        let k = kids.get(p.uid);
        if (!k) { const j = kids.size; k = { x: 120, tx: 120, i: j, cor: 0, tot: 0, cheer: 0, sad: 0, ph: 0 }; kids.set(p.uid, k); }
        Object.assign(k, { name: String(p.name || "Bạn").slice(0, 14), score: p.score || 0, hearts: p.hearts, fin: p.fin > 0, out: !!p.out, rank: i + 1 });
        k.tx = 120 + ((p.score || 0) / top) * 640 + (p.fin > 0 ? 60 : 0);
        if ((p.correct || 0) > k.cor) { k.cheer = 0.9; floats.push({ uid: p.uid, txt: "+" + ((p.correct || 0) - k.cor) + " ✓", col: "#1f9d55", t: 0 }); sfx("tick"); }
        else if ((p.total || 0) > k.tot) { k.sad = 0.8; floats.push({ uid: p.uid, txt: "✗", col: "#e2405b", t: 0 }); }
        k.cor = p.correct || 0; k.tot = p.total || 0;
      });
    },
    update(dt) {
      for (const k of kids.values()) { const d = k.tx - k.x; k.x += d * Math.min(1, dt * 2.5); k.ph += Math.abs(d) > 2 ? dt * 12 : 0; k.cheer = Math.max(0, k.cheer - dt); k.sad = Math.max(0, k.sad - dt); }
      for (const f of floats) f.t += dt; while (floats.length && floats[0].t > 1.4) floats.shift();
    },
    draw(c, t) {
      const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, L.sky[0]); g.addColorStop(1, L.sky[1]); c.fillStyle = g; c.fillRect(0, 0, W, H);
      for (let i = 0; i < 3; i++) cloud(c, ((i * 330 + t * 10) % 1200) - 140, 30 + (i % 2) * 18, 0.6, 0.6);
      c.textAlign = "center"; c.textBaseline = "middle";
      const n = Math.max(1, order.length), top = 66, laneH = (H - top - 10) / n, s = Math.min(0.62, laneH / 120);
      order.forEach((uid, li) => {
        const k = kids.get(uid); if (!k) return;
        const y0 = top + li * laneH, gy = y0 + laneH - 6;
        c.fillStyle = li % 2 ? "rgba(255,255,255,.10)" : "rgba(255,255,255,.18)"; c.fillRect(0, y0, W, laneH);
        c.fillStyle = L.ground; c.fillRect(0, gy - 2, W, 6);
        c.font = `${Math.round(Math.min(30, laneH * 0.55))}px sans-serif`; c.fillText(L.goal, 880, gy - laneH * 0.35);
        c.strokeStyle = "rgba(255,255,255,.7)"; c.setLineDash([8, 6]); c.beginPath(); c.moveTo(850, y0 + 4); c.lineTo(850, gy); c.stroke(); c.setLineDash([]);
        const pose = k.cheer > 0 || k.fin ? "cheer" : k.sad > 0 ? "hit" : Math.abs(k.tx - k.x) > 2 ? "walk" : "idle";
        c.globalAlpha = k.out ? 0.45 : 1;
        drawKid(c, Math.min(850, k.x), gy, { s, shirt: SH[k.i % 8], pants: "#3d5a80", skin: SK[k.i % 4], hair: HR[k.i % 4], hat: "band", band: "#ffd84a", pose, phase: k.ph, t, mouth: k.sad > 0 ? "o" : "smile" });
        c.globalAlpha = 1;
        c.textAlign = "left"; c.font = `800 ${Math.round(Math.max(11, Math.min(16, laneH * 0.26)))}px Nunito, sans-serif`;
        c.fillStyle = "#1d2344"; c.fillText(`${k.rank}. ${k.name}`, 10, y0 + 14);
        c.fillStyle = "#3b2a7a"; c.fillText(`${k.score.toLocaleString("vi-VN")} điểm${typeof k.hearts === "number" && k.hearts < 10 ? " " + "♥".repeat(Math.max(0, k.hearts)) : ""}${k.fin ? " · 🏁 xong" : k.out ? " · dừng" : ""}`, 10, y0 + 14 + Math.max(12, Math.min(18, laneH * 0.3)));
        for (const f of floats) if (f.uid === uid) { c.globalAlpha = Math.max(0, 1 - f.t / 1.4); c.fillStyle = f.col; c.font = "900 18px Nunito, sans-serif"; c.textAlign = "center"; c.fillText(f.txt, Math.min(850, k.x), gy - 120 * s - f.t * 30); c.globalAlpha = 1; }
        c.textAlign = "center";
      });
      if (!order.length) { c.fillStyle = "#fff"; c.font = "bold 20px Lexend, sans-serif"; c.fillText("Chờ các em bắt đầu…", W / 2, H / 2); }
      drawParts(c, 0);
    },
  };
}
// tình hình 2 đội (kéo co: vị trí dây; phá trụ: máu trụ còn lại)
function rTeamState() {
  const r = RR.room, game = rGame(r), size = rTeamSize();
  if (game === "tug") {
    const R = ROUNDS[r.round].tug, W = R.win + size - 1, pulls = [0, 1].map((k) => rTeamSum(k, "pulls")), D = pulls[1] - pulls[0];
    return { game, W, pulls, D, win: Math.abs(D) >= W ? (D < 0 ? 0 : 1) : undefined };
  }
  const k = 2 * size, total = MOBA_HP.reduce((s, x) => s + x * k, 0), dmg = [0, 1].map((t) => rTeamSum(t, "dmg"));
  return { game, total, dmg, hp: [Math.max(0, total - dmg[1]), Math.max(0, total - dmg[0])], win: dmg[0] >= total ? 0 : dmg[1] >= total ? 1 : undefined };
}
function rSpecRows() {
  const tb = $("rSpecRows"); if (!tb || !RR || !RR.spec) return;
  const r = RR.room, n = RR.spec.n, game = rGame(r), team = rIsTeam(r), list = rStandings(r.run), left = r.startAt - Date.now(), cm = rColMap(rList());
  const tt = $("rSpecTitle"), allDone = list.length && list.every((p) => p.fin > 0 || p.out);
  if (tt) {
    if (left > 0) tt.textContent = `Bắt đầu sau ${Math.ceil(left / 1000)} giây…`;
    else if (allDone) tt.textContent = game === "race" ? "Cuộc đua đã kết thúc!" : "Ván chơi đã kết thúc!";
    else if (game === "race") tt.textContent = `Đang đua · ${list.filter((p) => p.fin > 0).length}/${list.length} em đã về đích`;
    else if (team) { const rest = Math.max(0, r.startAt + R_TEAM_TIME[game] - Date.now()); tt.textContent = `Đang đấu · còn ${Math.floor(rest / 60000)}:${String(Math.floor(rest / 1000) % 60).padStart(2, "0")}`; }
    else tt.textContent = `Đang chơi · ${list.filter((p) => p.fin > 0).length}/${list.length} em đã xong`;
  }
  if (team) {
    const s = rTeamState(), tv = $("rTeamView");
    if (tv) tv.innerHTML = game === "tug"
      ? `<div class="r-tw-row"><b style="color:${R_TEAM_COL[0]}">${R_TEAM_NAMES[0]} · ${s.pulls[0]} câu đúng</b><b style="color:${R_TEAM_COL[1]}">${s.pulls[1]} câu đúng · ${R_TEAM_NAMES[1]}</b></div><div class="r-rope"><i style="left:${50 + (s.D / s.W) * 46}%"></i><span style="left:4%"></span><span style="left:96%"></span></div><div class="hint" style="text-align:center">${s.win !== undefined ? R_TEAM_NAMES[s.win] + " đã kéo dây qua vạch!" : s.D === 0 ? "Dây đang ở giữa" : (s.D < 0 ? R_TEAM_NAMES[0] : R_TEAM_NAMES[1]) + ` dẫn ${Math.abs(s.D)}/${s.W} nhịp`}</div>`
      : `<div class="r-tw-hp">${[0, 1].map((k) => `<div><span><b style="color:${R_TEAM_COL[k]}">${R_TEAM_NAMES[k]}</b> · trụ còn ${s.hp[k]}/${s.total} máu</span><span class="r-bar"><i style="width:${(s.hp[k] / s.total) * 100}%;background:${R_TEAM_COL[k]}"></i></span><small>Đã gây ${s.dmg[k]} sát thương</small></div>`).join("")}</div>`;
  }
  tb.innerHTML = list.map((p, i) => {
    const hearts = typeof p.hearts === "number" && p.hearts < 10 ? " · " + "♥".repeat(Math.max(0, p.hearts)) : "";
    const st = esc(game === "race" ? (p.fin > 0 ? (p.fin / 1000).toFixed(1) + " giây" : p.out ? "Dừng đua" : "Đang đua") : p.fin > 0 ? "Đã xong" : p.out ? "Đã dừng" : "Đang chơi") + hearts;
    let prog;
    if (game === "race") { const pct = Math.min(100, Math.round(((p.fin > 0 ? n + 0.5 : p.prog || 0) / (n + 0.5)) * 100)), ob = Math.min(n, Math.floor(p.prog || 0) + (p.fin > 0 ? 0 : 1)); prog = `<span class="r-bar"><i style="width:${pct}%"></i></span> ${p.fin > 0 ? "Về đích" : `chướng ngại ${ob}/${n}`}`; }
    else prog = game === "tug" ? `${p.pulls || 0} nhịp kéo` : game === "moba" ? `${p.dmg || 0} sát thương` : `${(p.score || 0).toLocaleString("vi-VN")} điểm`;
    const col = team ? R_TEAM_COL[rTeamOf(p.uid)] : rHex(cm.get(p.uid) || rCol(p));
    return `<tr><td>${i + 1}</td><td><span class="b-dot" style="background:${col};display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px"></span>${esc(p.name || "Bạn")}</td>${team ? `<td>${R_TEAM_NAMES[rTeamOf(p.uid)]}</td>` : ""}<td>${prog}</td><td class="n">${p.correct || 0}/${p.total || 0}</td><td class="n">${(p.score || 0).toLocaleString("vi-VN")}</td><td>${st}</td></tr>`;
  }).join("") || `<tr><td colspan="${team ? 7 : 6}">Chưa có học sinh.</td></tr>`;
}
function rSpecDraw(t) {
  const c = $("rTrack"); if (!c || !RR || !RR.spec) return;
  const S = RR.spec, r = RR.room, n = S.n, list = rList(), lanes = Math.max(2, list.length), cm = rColMap(list);
  const W = Math.max(300, c.clientWidth || 600), laneH = W < 520 ? (lanes > 4 ? 32 : 42) : (lanes > 4 ? 44 : 56), top = 26, H = top + lanes * laneH + 18, dpr = Math.min(2, window.devicePixelRatio || 1);
  if (c.width !== Math.round(W * dpr) || c.height !== Math.round(H * dpr)) { c.width = Math.round(W * dpr); c.height = Math.round(H * dpr); c.style.height = H + "px"; }
  const g = c.getContext("2d"); g.setTransform(dpr, 0, 0, dpr, 0, 0);
  const x0 = W < 520 ? 70 : 110, x1 = W - 34, total = n + 0.5, X = (p) => x0 + (x1 - x0) * Math.max(0, Math.min(1, p / total));
  // nền: cỏ, đường, vạch kẻ
  g.fillStyle = "#9fdc7a"; g.fillRect(0, 0, W, H);
  g.fillStyle = "#5b6178"; g.fillRect(x0 - 26, top - 6, x1 - x0 + 52, lanes * laneH + 12);
  g.strokeStyle = "rgba(255,246,208,.8)"; g.lineWidth = 2; g.setLineDash([14, 12]); g.lineDashOffset = -(t / 40) % 26;
  for (let i = 1; i < lanes; i++) { g.beginPath(); g.moveTo(x0 - 26, top + i * laneH); g.lineTo(x1 + 26, top + i * laneH); g.stroke(); }
  g.setLineDash([]);
  // chướng ngại (vị trí k + 0.8) và vạch đích
  g.font = "700 11px Nunito, sans-serif"; g.textAlign = "center"; g.textBaseline = "alphabetic";
  for (let k = 0; k < n; k++) {
    const x = X(k + 0.8);
    g.fillStyle = "rgba(255,122,26,.9)"; for (let i = 0; i < lanes; i++) { g.beginPath(); g.moveTo(x, top + i * laneH + laneH * 0.3); g.lineTo(x - 6, top + i * laneH + laneH * 0.72); g.lineTo(x + 6, top + i * laneH + laneH * 0.72); g.closePath(); g.fill(); }
    g.fillStyle = "#2a2350"; g.fillText(String(k + 1), x, top - 10);
  }
  const fx = X(total);
  for (let i = 0; i < Math.ceil((lanes * laneH + 12) / 8); i++) for (let j = 0; j < 2; j++) { g.fillStyle = (i + j) % 2 ? "#222230" : "#ffffff"; g.fillRect(fx + j * 8 - 8, top - 6 + i * 8, 8, 8); }
  g.fillStyle = "#2a2350"; g.fillText("ĐÍCH", fx, top - 10);
  // xe của từng em
  list.forEach((p, i) => {
    const cur = p.run === r.run ? (p.fin > 0 ? total : p.prog || 0) : 0;
    let d = S.disp.get(p.uid); d = d === undefined ? cur : d + (cur - d) * 0.08; S.disp.set(p.uid, d);
    const y = top + i * laneH + laneH / 2, x = X(d), col = rHex(cm.get(p.uid) || rCol(p)), bob = p.fin > 0 || p.out ? 0 : Math.sin(t / 60 + i) * 1.2;
    g.globalAlpha = p.out ? 0.45 : 1;
    g.fillStyle = "rgba(0,0,0,.18)"; g.fillRect(x - 18, y + 8, 36, 5);
    g.fillStyle = "#222230"; for (const wx of [-11, 9]) for (const wy of [-9, 9]) { g.beginPath(); g.arc(x + wx, y + wy + bob, 4.5, 0, 7); g.fill(); }
    g.fillStyle = col; g.beginPath(); g.roundRect ? g.roundRect(x - 18, y - 9 + bob, 36, 18, 6) : g.rect(x - 18, y - 9 + bob, 36, 18); g.fill();
    g.fillStyle = "#bfe9ff"; g.fillRect(x - 3, y - 6 + bob, 9, 12);
    g.globalAlpha = 1;
    g.textAlign = "right"; g.fillStyle = "#1d2344"; g.font = `800 ${W < 520 ? 11 : 13}px Nunito, sans-serif`;
    g.fillText(String(p.name || "Bạn").slice(0, W < 520 ? 8 : 14), x0 - 32, y + 4);
    if (p.fin > 0) { g.textAlign = "left"; g.fillText("🏁", x + 22, y + 5); } else if (p.out) { g.textAlign = "left"; g.fillText("✖", x + 22, y + 5); }
  });
  if (!S.rowsAt || t - S.rowsAt > 500) { S.rowsAt = t; rSpecRows(); }
}
/* ---------- trong ván chơi ---------- */
function rMpScene() { return { rivals: (RR && RR.rivals) || [] }; }
function rMyScore() {
  if (!G) return 0;
  if (G.kind === "heist") return (G.teams && G.teams[0] && (G.teams[0].money || 0)) || 0;
  if (G.kind === "tug" && !G.mpTeam) return G.teams[0].score;
  return G.score || 0;
}
function rMyLive() {
  if (!G || !G.cfg || !G.cfg.mp) return null;
  const base = { fin: G.mpFin || 0, out: !!G.mpOut, score: rMyScore(), correct: G.kind === "tug" && !G.mpTeam ? G.teams[0].correct : G.correct || 0, total: G.total || 0, pulls: G.pulls || 0, dmg: G.dmg || 0 };
  if (G.kind === "race") base.prog = scene && scene.progress ? scene.progress(G.idx) : 0;
  return base;
}
function rMpBegin(n) {
  if (!RR) return;
  if (!G || !G.cfg || !G.cfg.mp) { if ((n || 0) < 100) setTimeout(() => rMpBegin((n || 0) + 1), 120); return; }   // trò 3D tạo ván chậm hơn một chút
  G.mpT0 = performance.now(); RR.disp = new Map(); RR.last = "";
  if (G.kind === "race") {
    scene.mpOff = (id) => {
      const p = RR && RR.players.get(id), target = p && p.run === RR.room.run ? (p.fin > 0 ? G.R.n + 0.5 : p.prog || 0) : 0;
      let d = RR.disp.get(id); d = d === undefined ? target : d + (target - d) * 0.08;
      RR.disp.set(id, d);
      return Math.max(-3, Math.min(13, (d - scene.progress(G.idx)) * R_OFF));
    };
    scene.mpPos = () => {
      const me = rMyLive(); if (!me || !RR) return 1;
      return 1 + rList().filter((o) => o.uid !== auth.id && o.run === RR.room.run && (o.fin > 0 ? !me.fin || o.fin < me.fin : !o.out && !me.fin && (o.prog || 0) > me.prog)).length;
    };
  }
  const stage = document.querySelector("#gStage .stage");
  if (stage && !$("rMini")) { const m = document.createElement("div"); m.className = "r-mini"; m.id = "rMini"; stage.appendChild(m); }
  clearInterval(RR.sendT); RR.sendT = setInterval(rMpSend, 450);
  rMini();
}
function rMpSend() {
  if (!RR || !G || !G.cfg.mp) { if (RR) clearInterval(RR.sendT); return; }
  const me = rMyLive(); if (!me) return;
  const data = { run: RR.room.run, score: me.score, hearts: Number.isFinite(G.hearts) ? G.hearts : null, correct: me.correct, total: me.total, pulls: me.pulls, dmg: me.dmg };
  if (G.kind === "race") data.prog = Math.round(me.prog * 1000) / 1000;
  const sig = JSON.stringify(data);
  if (sig !== RR.last) { RR.last = sig; rWrite(data); }
  rTeamSync(); rMini();
  if (G.kind === "race") updRaceHud();
}
// đồng bộ kết quả cả đội vào màn chơi (kéo co: dây; phá trụ: máu trụ)
function rTeamSync() {
  if (!RR || !G || !G.mpTeam || G.over) return;
  if (G.kind === "tug") tugMpSync();
  else if (G.kind === "moba") mobaMpSync();
}
function rMini() {
  const m = $("rMini"); if (!m || !RR || !G) return;
  const list = rStandings(RR.room.run, rMyLive()), game = rGame(RR.room), team = rIsTeam(RR.room);
  const dot = (p) => team ? R_TEAM_COL[rTeamOf(p.uid)] : rHex(p.uid === auth.id && game === "race" ? CAR_COLORS[curCar()][1] : ((RR.rivals || []).find((x) => x.id === p.uid) || {}).col || rCol(p));
  const tail = (p) => game === "race" ? (p.fin > 0 ? " 🏁" : p.out ? " ✖" : "") : ` · ${game === "tug" ? (p.pulls || 0) + " nhịp" : game === "moba" ? (p.dmg || 0) + " st" : (p.score || 0).toLocaleString("vi-VN")}${p.fin > 0 ? " ✓" : p.out ? " ✖" : ""}`;
  m.innerHTML = list.map((p, i) => `<div class="${p.uid === auth.id ? "me" : ""}"><span>${i + 1}</span><i style="background:${dot(p)}"></i>${esc(String(p.name || "Bạn").slice(0, 14))}${tail(p)}</div>`).join("");
}
function rMpEnd(finished) {
  const el = performance.now() - (G.mpT0 || performance.now());
  if (RR) clearInterval(RR.sendT);
  if (finished) G.mpFin = Math.max(1, Math.round(el)); else G.mpOut = true;
  const run = RR ? RR.room.run : 0;
  const others = RR ? rList().filter((p) => p.uid !== auth.id && p.run === run) : [];
  const N = others.length + 1;
  const pos = finished ? 1 + others.filter((o) => o.fin > 0 && o.fin < G.mpFin).length : N;
  const bonus = finished ? [500, 300, 150, 50][pos - 1] || 0 : 0;
  G.score += Math.round(bonus * ROUNDS[G.cfg.round].mult);
  rWrite({ prog: finished ? G.R.n + 0.5 : Math.round(scene.progress(G.idx) * 1000) / 1000, fin: G.mpFin || 0, out: !finished, score: G.score, correct: G.correct, total: G.total, hearts: Number.isFinite(G.hearts) ? G.hearts : null });
  if (finished && pos === 1) sfx("win"); else if (!finished) sfx("lose");
  const acc = G.total ? G.correct / G.total : 0;
  const title = finished ? (pos === 1 ? `Về đích đầu tiên! Hạng 1/${N}` : `Về đích hạng ${pos}/${N}`) : "Xe hỏng giữa đường!";
  later(() => {
    showResult({ title, win: finished && pos === 1, passed: false, wrong: G.wrong, rec: null,
      lines: [finished ? `Thời gian: ${(G.mpFin / 1000).toFixed(1)} giây` : "Hết lượt sai, xe dừng đua", `Điểm: ${G.score.toLocaleString("vi-VN")}`, `Đúng ${G.correct}/${G.total} câu (${Math.round(acc * 100)}%)`, bonus ? `Thưởng hạng ${pos}: +${bonus}` : ""] });
    rResultExtra();
  }, finished ? 1200 : 300);
}
// các trò khác: ván kết thúc (hiện bảng kết quả) thì báo lên phòng
function rMpDone() {
  if (!G || !G.cfg.mp || G.kind === "race" || G.mpFin) return;
  if (RR) clearInterval(RR.sendT);
  G.mpFin = Math.max(1, Math.round(performance.now() - (G.mpT0 || performance.now())));
  const me = rMyLive();
  rWrite({ fin: G.mpFin, out: false, score: me.score, correct: me.correct, total: me.total, pulls: me.pulls, dmg: me.dmg, hearts: Number.isFinite(G.hearts) ? G.hearts : null });
}
function rResultExtra() {
  const card = document.querySelector("#gOverlay .result-card"); if (!card) return;
  const rk = card.querySelector(".res-rank"); rk.innerHTML = `<div class="label">${G && G.kind === "race" ? "Bảng xếp hạng phòng đua" : "Bảng xếp hạng phòng chơi"}</div><div class="r-stand" id="rStand"></div>`;
  const btns = card.querySelector(".res-btns"); btns.innerHTML = "";
  const b1 = document.createElement("button"); b1.className = "btn primary"; b1.textContent = RR && !RR.closed ? "Về phòng chờ" : "Về sảnh"; b1.onclick = rBackToRoom; btns.appendChild(b1);
  if (RR && !RR.closed) { const b2 = document.createElement("button"); b2.className = "btn"; b2.textContent = "Rời phòng"; b2.onclick = () => { rBackToRoom(); rLeave(false); }; btns.appendChild(b2); }
  rStandRender();
}
function rStandRender() {
  const box = $("rStand"); if (!box || !RR || !G) return;
  const list = rStandings(RR.room.run, rMyLive()), n = G.R && G.R.n, team = rIsTeam(RR.room);
  const head = team ? `<div class="r-teams">${[0, 1].map((k) => `<span style="--tc:${R_TEAM_COL[k]}"><b>${R_TEAM_NAMES[k]}</b> ${rGame(RR.room) === "tug" ? rTeamSum(k, "pulls") + " nhịp kéo" : rTeamSum(k, "dmg") + " sát thương"}</span>`).join("")}</div>` : "";
  box.innerHTML = head + list.map((p, i) => `<div class="${p.uid === auth.id ? "me" : ""}"><span>${i + 1}. ${esc(p.name || "Bạn")}${team ? ` <b style="color:${R_TEAM_COL[rTeamOf(p.uid)]}">●</b>` : ""}</span><span>${esc(rStateText(p, n))}</span></div>`).join("");
  if (G.kind === "race" && G.mpFin) { // cập nhật lại hạng của mình nếu có bạn về đích sát nút
    const pos = list.findIndex((p) => p.uid === auth.id) + 1, h = document.querySelector("#gOverlay .result-card h2");
    if (h && pos) h.textContent = pos === 1 ? `Về đích đầu tiên! Hạng 1/${list.length}` : `Về đích hạng ${pos}/${list.length}`;
  }
}
function rBackToRoom() {
  if (RR) clearInterval(RR.sendT);
  stopGame(); $("gOverlay").hidden = true; $("gStage").hidden = true;
  if (RR && RR.closed) { rLeave(true); }
  if (RR) { $("rRoom").hidden = false; rRoomUi(); } else { $("gLobby").hidden = false; if (typeof updateLobby === "function") updateLobby(); }
}
// Nút Thoát khi đang chơi theo phòng: hỏi lại, dừng ván của mình, quay về phòng
document.addEventListener("click", (e) => {
  if (e.target && e.target.id === "gQuit" && RR && RR.spec && RR.spec.stage) {
    e.stopImmediatePropagation(); e.preventDefault();
    const rr = RR;
    if (!RR.host) { rLeave(true); toast("Đã thôi xem phòng"); return; }
    askConfirm("Dừng ván này và về phòng chờ? Các em đang chơi sẽ dừng lại.", "Dừng ván").then((ok) => { if (ok && RR === rr) db.doc("racer/" + RR.code).update({ status: "lobby", stopped: Date.now(), hb: Date.now() }).catch(() => {}); });
    return;
  }
  if (!e.target || e.target.id !== "gQuit" || !G || !G.cfg.mp) return;
  e.stopImmediatePropagation(); e.preventDefault();
  if (!$("gOverlay").hidden || G.mpFin || G.mpOut) { rBackToRoom(); return; }
  askConfirm(G.kind === "race" ? "Thoát cuộc đua? Xe của bạn sẽ dừng lại và xếp sau các bạn còn đang đua." : "Thoát ván chơi? Bạn sẽ dừng lại, điểm đã ghi vẫn được tính.", "Thoát").then((ok) => {
    if (!ok || !G || !G.cfg.mp) return;
    G.mpOut = true; const me = rMyLive() || {};
    rWrite({ out: true, prog: Math.round((me.prog || 0) * 1000) / 1000, score: me.score || 0, correct: me.correct || 0, total: me.total || 0, pulls: me.pulls || 0, dmg: me.dmg || 0 });
    rBackToRoom();
  });
}, true);
$("rCreate").addEventListener("click", () => rCreate(false));
$("rRandom").addEventListener("click", rRandom);
$("rJoinBtn").addEventListener("click", () => rJoin($("rCode").value));
$("rCode").addEventListener("keydown", (e) => { if (e.key === "Enter") rJoin($("rCode").value); });
$("rCode").addEventListener("input", (e) => { e.target.value = e.target.value.replace(/\D/g, "").slice(0, 5); });

/* ---------- Kéo co theo phòng: mỗi bạn trả lời trên máy mình, dây theo tổng câu đúng của 2 đội ---------- */
function startTugMp(cfg) {
  const R = ROUNDS[cfg.round].tug, my = cfg.team ? 1 : 0, W = R.win + rTeamSize() - 1;
  scene = TugScene(W, R_TEAM_NAMES.slice());
  G = { kind: "tug", mpTeam: true, cfg, R, W, my, names: R_TEAM_NAMES.slice(), qn: 0, teams: [{ score: 0, correct: 0 }, { score: 0, correct: 0 }], total: 0, correct: 0, score: 0, pulls: 0, streak: 0, wrong: [], next: makeQueue(cfg.pool, cfg.round), endAt: ((RR && RR.room.startAt) || Date.now()) + R_TEAM_TIME.tug, over: false };
  updTugHud();
  $("gPanel").innerHTML = `<div class="gp-msg">Bạn ở <b style="color:${R_TEAM_COL[my]}">${R_TEAM_NAMES[my]}</b>. Mỗi câu đúng kéo dây một nhịp về phía đội mình!</div>`;
  later(() => askTugMp(), 900);
  G.syncT = setInterval(() => { if (G && G.kind === "tug" && G.mpTeam) { tugMpSync(); updTugHud(); } }, 400); gameTimers.push(G.syncT);
}
function askTugMp() {
  if (!G || G.over) return;
  const q = G.next(), order = qType(q) === "mc" ? choiceOrder(q) : null;
  G.cur = { q, order, t0: performance.now(), locked: [false, true], done: false, uis: [] };
  const p = $("gPanel"); p.innerHTML = "";
  const head = document.createElement("div"); head.className = "gp-head";
  head.innerHTML = `<span class="gp-tag"></span><div class="timebar"${G.R.time ? "" : " hidden"}><i></i></div>`;
  head.querySelector(".gp-tag").textContent = (qType(q) !== "mc" ? TYPE_NAME[qType(q)] + " · " : "") + `Trả lời đúng để ${R_TEAM_NAMES[G.my]} kéo dây. Sai thì chờ câu sau.`;
  p.appendChild(head);
  const qt = document.createElement("div"); qt.className = "gp-q"; rich(qt, q.q, q.qImg, "sm"); p.appendChild(qt);
  const box = document.createElement("div"); box.className = "team " + (G.my ? "blue" : "red"); box.id = "team" + G.my;
  box.innerHTML = `<div class="team-name"><b></b><span class="hint"></span></div>`; box.querySelector("b").textContent = R_TEAM_NAMES[G.my] + " · bạn";
  const wrap = document.createElement("div"); wrap.className = "tug-panels tug-one"; wrap.appendChild(box); p.appendChild(wrap);
  const ui = answerUI(box, q, { order, cls: "opts", keys: ["1", "2", "3", "4"], onAnswer: (ok) => answerTugMp(ok) });
  box.querySelector(".hint").textContent = ui.hint;
  G.cur.ui = ui; G.cur.uis = [ui];
  const slowType = qType(q) === "mc" ? 1 : qType(q) === "tf" && q.choices.length > 1 ? 1.8 : 1.3;
  const bar = head.querySelector(".timebar i");
  if (G.R.time) startTimer(G.R.time * slowType, (left, frac) => { bar.style.width = frac * 100 + "%"; bar.classList.toggle("low", left < 6); }, () => answerTugMp(false, true));
}
function answerTugMp(ok, timeout) {
  if (!G || !G.cur || G.cur.done || G.over) return;
  G.cur.done = true; clearInterval(qTimer);
  const { q, t0, ui } = G.cur;
  if (!ui.done) ui.lock(); ui.reveal();
  G.total++; G.qn++;
  const msg = document.createElement("div"); msg.className = "gp-msg " + (ok ? "good" : "");
  if (ok) {
    const el = (performance.now() - t0) / 1000, bonus = G.R.time ? Math.round(Math.max(0, 1 - el / G.R.time) * 50) : 0;
    G.correct++; G.pulls++; G.streak++; G.score += Math.round((100 + bonus + (qType(q) === "mc" ? 0 : 30)) * ROUNDS[G.cfg.round].mult);
    scene.pull(G.my); sfx("ok");
    msg.textContent = `Chính xác! ${R_TEAM_NAMES[G.my]} kéo được một nhịp.`;
    rWrite({ pulls: G.pulls, score: G.score, correct: G.correct, total: G.total });
  } else {
    G.streak = 0; G.wrong.push(q); sfx("bad");
    msg.textContent = timeout ? "Hết giờ! " : "Chưa đúng! ";
    const s = document.createElement("span"); rich(s, "Đáp án: " + answerText(q)); msg.appendChild(s);
    rWrite({ score: G.score, correct: G.correct, total: G.total });
  }
  $("gPanel").prepend(msg);
  tugMpSync(); updTugHud();
  if (!G.over) later(() => askTugMp(), ok ? 1000 : 1900);
}
function tugMpSync() {
  if (!G || !G.mpTeam || G.kind !== "tug" || G.over || !RR) return;
  const pulls = [0, 1].map((k) => rTeamSum(k, "pulls"));
  G.teams[0].score = pulls[0]; G.teams[1].score = pulls[1];
  const D = pulls[1] - pulls[0];
  let k = 0;
  while (scene.pos !== D && k < 3) { scene.pull(scene.pos < D ? 1 : 0); k++; }
  scene.pos = D;
  if (Math.abs(D) >= G.W) return tugMpEnd(D < 0 ? 0 : 1);
  if (Date.now() >= G.endAt) return tugMpEnd(D === 0 ? (pulls[0] === pulls[1] ? null : pulls[0] > pulls[1] ? 0 : 1) : D < 0 ? 0 : 1);
}
function tugMpEnd(w) {
  if (!G || G.over) return;
  G.over = true; clearInterval(qTimer); clearInterval(G.syncT);
  if (G.cur && G.cur.ui && !G.cur.ui.done) G.cur.ui.lock();
  if (w !== null) scene.finish(w); sfx(w === G.my ? "win" : "lose");
  const won = w === G.my, bonus = won ? Math.round(300 * ROUNDS[G.cfg.round].mult) : 0; G.score += bonus;
  later(() => {
    if (!G) return;
    showResult({ title: w === null ? "Hai đội hoà!" : won ? `${R_TEAM_NAMES[G.my]} thắng! 🎉` : `${R_TEAM_NAMES[w]} thắng · đội bạn thua`, win: won, passed: false, rec: null, wrong: G.wrong,
      lines: [`${R_TEAM_NAMES[0]}: ${G.teams[0].score} nhịp kéo · ${R_TEAM_NAMES[1]}: ${G.teams[1].score} nhịp kéo`, `Bạn kéo ${G.pulls} nhịp · đúng ${G.correct}/${G.total} câu`, `Điểm: ${G.score.toLocaleString("vi-VN")}`, bonus ? `Thưởng đội thắng: +${bonus}` : ""] });
  }, 2000);
}
/* ---------- Phá trụ theo phòng: trụ nhiều máu hơn, câu đúng của cả đội cùng đánh trụ địch ---------- */
function mobaMpSetup() {
  const k = 2 * rTeamSize();
  for (const team of ["blue", "red"]) scene.S[team].forEach((s) => { s.hp = s.max = MOBA_HP[s.i] * k; s.bar.fg.scale.x = 1; });
  Object.assign(G, { mpTeam: true, my: G.cfg.team ? 1 : 0, dmg: 0, over: false, endAt: ((RR && RR.room.startAt) || Date.now()) + R_TEAM_TIME.moba, attacking: false });
  G.syncT = setInterval(() => { if (G && G.kind === "moba" && G.mpTeam) { mobaMpSync(); updMobaHud(); } }, 500); gameTimers.push(G.syncT);
}
function mobaLost(team) { return scene.S[team].reduce((s, x) => s + (x.max - x.hp), 0); }
function mobaApply(team, dmg) {
  let left = dmg, n = 0;
  while (left > 0 && n++ < 6) { const idx = scene.target(team); if (idx < 0) break; const st = scene.S[team][idx], take = Math.min(left, st.hp); scene.hitStruct(team, idx, take); left -= take; }
}
function mobaMpSync() {
  if (!G || !G.mpTeam || G.kind !== "moba" || G.over || !RR) return;
  const mine = rTeamSum(G.my, "dmg"), theirs = rTeamSum(1 - G.my, "dmg");
  if (!G.attacking) { const d = mine - mobaLost("red"); if (d > 0) mobaApply("red", d); }
  const d2 = theirs - mobaLost("blue"); if (d2 > 0) mobaApply("blue", d2);
  G.kills = 3 - scene.alive("red"); G.lost = 3 - scene.alive("blue");
  if (!scene.alive("red")) return mobaMpEnd("win");
  if (!scene.alive("blue")) return mobaMpEnd("lose");
  if (Date.now() >= G.endAt) return mobaMpEnd("time");
}
function mobaMpEnd(how) {
  if (!G || G.over) return;
  G.over = true; clearInterval(qTimer); clearInterval(G.syncT);
  if (G.cur && G.cur.ui && !G.cur.ui.done) G.cur.ui.lock();
  const mine = rTeamSum(G.my, "dmg"), theirs = rTeamSum(1 - G.my, "dmg");
  const win = how === "win" || (how === "time" && mine > theirs), draw = how === "time" && mine === theirs;
  const mult = ROUNDS[G.cfg.round].mult; if (win) G.score += Math.round((how === "win" ? 600 : 250) * mult);
  sfx(win ? "win" : "lose");
  const title = how === "win" ? `${R_TEAM_NAMES[G.my]} thắng! Nhà chính địch đã vỡ` : how === "lose" ? "Thất bại! Nhà chính đội bạn bị phá" : draw ? "Hết giờ · Hai đội hoà" : win ? `Hết giờ · ${R_TEAM_NAMES[G.my]} thắng nhờ gây nhiều sát thương hơn` : "Hết giờ · Đội bạn thua sát thương";
  later(() => showResult({ title, win, passed: false, rec: null, wrong: G.wrong,
    lines: [`Đội bạn gây ${mine} sát thương · đội địch gây ${theirs}`, `Bạn gây ${G.dmg} sát thương · đúng ${G.correct}/${G.total} câu`, `Phá ${G.kills}/3 công trình địch · mất ${G.lost}/3 công trình`, `Điểm: ${G.score.toLocaleString("vi-VN")}`] }), 1400);
}

async function answerMobaMp(ok, info) {
  if (G.over) return;
  G.busy = true; clearInterval(qTimer);
  const { q, t0, ui } = G.cur; ui.reveal(); G.total++;
  const mult = ROUNDS[G.cfg.round].mult;
  const box = document.createElement("div"); box.className = "gp-after";
  const msg = document.createElement("div"); msg.className = "gp-msg " + (ok ? "good" : ""); box.appendChild(msg);
  if (!ok) { const a = document.createElement("div"); a.className = "gp-msg"; rich(a, "Đáp án: " + answerText(q)); box.appendChild(a); }
  $("gPanel").appendChild(box);
  if (ok) {
    const sk = mobaSkill(), d = sk === 2 ? 2 : 1; G.correct++; G.streak++;
    const el = (performance.now() - t0) / 1000, fast = G.R.time ? el < G.R.time / 2 : el < 8;
    G.score += Math.round((100 + (fast ? 50 : 0) + (G.streak >= 3 ? 20 * (G.streak - 2) : 0)) * mult);
    G.attacking = true; // đặt trước khi ghi: ghi lên phòng có thể gọi đồng bộ ngay lập tức
    G.dmg += d;
    rWrite({ dmg: G.dmg, score: G.score, correct: G.correct, total: G.total });
    msg.textContent = sk === 2 ? `Chính xác ${G.streak} câu liên tiếp! Chiêu cuối ${G.hero.skills[2]} gây 2 sát thương.` : `Chính xác${fast ? " và nhanh" : ""}! ${G.hero.name} tung ${G.hero.skills[sk]} vào trụ địch.`;
    updMobaHud();
    G.attacking = true;
    try { await scene.attack(sk, d); } catch (e) {}
    if (G && G.kind === "moba") G.attacking = false;
  } else {
    G.streak = 0; G.wrong.push(q);
    rWrite({ score: G.score, correct: G.correct, total: G.total });
    msg.textContent = (info && info.timeout ? "Hết giờ! " : "Chưa đúng! ") + "Lần này bạn chưa tung được chiêu. Đồng đội vẫn đang tấn công!";
    updMobaHud();
    await new Promise((res) => later(res, 1500));
  }
  if (!G || G.kind !== "moba" || G.over) return;
  mobaMpSync(); updMobaHud();
  if (G && !G.over) askMoba();
}
function rLeftText(endAt) { const rest = Math.max(0, endAt - Date.now()); return `Còn ${Math.floor(rest / 60000)}:${String(Math.floor(rest / 1000) % 60).padStart(2, "0")}`; }
