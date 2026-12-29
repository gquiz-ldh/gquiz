import re
p='math-quiz.html'; s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:80],s.count(a)); s=s.replace(a,b)
# 1) room section
a=s.index("var RR = null;"); b=s.index("/* ================= THI ĐẤU TRỰC TIẾP")
s=s[:a]+open('room_mod.js').read()+"\n"+s[b:]
# 2) HTML: move #rMp out of race opts to after start row
i=s.index('          <div class="r-mp" id="rMp">'); j=s.index('          </div>\n        </div>\n        <div id="gMobaOpts"',i)
blk=s[i:j+len('          </div>\n')]
s=s[:i]+s[j+len('          </div>\n'):]
blk=blk.replace('<span class="label">Đua cùng bạn bè · 2–4 người trên cùng một đường đua</span>','<span class="label" id="rMpTitle">Chơi theo phòng · 2–8 người</span>')
blk=blk.replace('<div class="hint" style="margin-top:8px">Cả phòng trả lời cùng một bộ câu hỏi theo vòng đang chọn. Trả lời đúng và nhanh thì xe chạy nhanh, sai thì xe đâm chướng ngại và chậm lại. Ai về đích trước thắng.</div>','<div class="hint" style="margin-top:8px" id="rMpHint"></div>')
blk=blk.replace('aria-label="Mã phòng đua xe"','aria-label="Mã phòng chơi"').replace('Đăng nhập để tạo phòng và đua cùng bạn bè.','Đăng nhập để tạo phòng và chơi cùng bạn bè.')
blk=blk.replace('id="rMp">','id="rMp" hidden>')
k=s.index('<div class="row section-gap" id="gStartRow">'); k=s.index('\n',k)+1
s=s[:k]+blk.replace('          <','        <',1)+s[k:]
# 3) lobby call for every game
R('if (selGame === "race" && typeof rOnlineUi === "function") rOnlineUi();','if (typeof rOnlineUi === "function") rOnlineUi();')
# 4) CSS
R('.r-mp .label { display: block; margin-bottom: 8px; }','''.r-mp .label { display: block; margin-bottom: 8px; }
.r-teams { display: flex; gap: 8px; flex-wrap: wrap; margin: 10px 0 4px; }
.r-teams span { flex: 1; min-width: 120px; padding: 6px 10px; border-radius: 10px; border: 2px solid var(--tc); color: var(--ink); font-weight: 700; }
.r-teams span b { color: var(--tc); }
.r-tw { margin: 10px 0 14px; padding: 12px; border-radius: 14px; background: var(--paper); border: 1px solid var(--line); }
.r-tw-row { display: flex; justify-content: space-between; gap: 8px; flex-wrap: wrap; margin-bottom: 8px; }
.r-rope { position: relative; height: 18px; border-radius: 9px; background: linear-gradient(90deg, #e0523f33, #ffffff00 45%, #ffffff00 55%, #2f6fd633); border: 1px solid var(--line); }
.r-rope i { position: absolute; top: -5px; width: 8px; height: 26px; margin-left: -4px; border-radius: 4px; background: #e23b3b; transition: left .4s; }
.r-rope span { position: absolute; top: 0; bottom: 0; width: 3px; margin-left: -1px; background: var(--ink); opacity: .4; }
.r-tw-hp { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; } .r-tw-hp > div { display: grid; gap: 4px; } @media (max-width: 560px) { .r-tw-hp { grid-template-columns: 1fr; } }
.tug-panels.tug-one { grid-template-columns: 1fr; max-width: 560px; margin: 0 auto; }
#rRoom .b-slot { flex-wrap: wrap; } #rRoom .b-slot > div { flex: 1 1 120px; min-width: 0; } #rRoom .b-slot .btn.small[data-team] { margin-left: auto; }''')
# 5) race scene: up to 7 rivals, more lanes
R('r.lane = [-2.7, 2.7, 0][i % 3];','r.lane = [-2.7, 2.7, 0, -1.35, 1.35, -2.05, 2.05][i % 7];')
# 6) tug / moba / launch / showResult hooks
R('''function startTug(cfg) {
  const R = ROUNDS[cfg.round].tug;''','''function startTug(cfg) {
  if (cfg.mp) return startTugMp(cfg);
  const R = ROUNDS[cfg.round].tug;''')
R('''function updTugHud() {
''','''function updTugHud() {
  if (G.mpTeam) { hud(`<span class="pill team-a">${R_TEAM_NAMES[0]}: ${G.teams[0].score} nhịp${G.my === 0 ? " · bạn" : ""}</span>`, `<span class="pill">Kéo co theo phòng · ${rLeftText(G.endAt)} · bạn kéo ${G.pulls}</span>`, `<span class="pill team-b">${R_TEAM_NAMES[1]}: ${G.teams[1].score} nhịp${G.my === 1 ? " · bạn" : ""}</span>`); return; }
''')
R('''  G = { kind: "moba", cfg, R, hero: hd, score: 0, streak: 0, correct: 0, total: 0, kills: 0, lost: 0, wrong: [], next: makeQueue(cfg.pool, cfg.round), busy: false };
''','''  G = { kind: "moba", cfg, R, hero: hd, score: 0, streak: 0, correct: 0, total: 0, kills: 0, lost: 0, wrong: [], next: makeQueue(cfg.pool, cfg.round), busy: false };
  if (cfg.mp) mobaMpSetup();
''')
R('''  $("gPanel").innerHTML = `<div class="gp-msg">${hd.name} cùng đội lính tiến ra đường giữa… Trả lời đúng để tung chiêu phá trụ phe đỏ!</div>`;''','''  $("gPanel").innerHTML = G.mpTeam ? `<div class="gp-msg">Bạn ở <b style="color:${R_TEAM_COL[G.my]}">${R_TEAM_NAMES[G.my]}</b>. Trụ hai bên nhiều máu hơn khi chơi theo phòng. Mỗi câu đúng của bạn và đồng đội đều đánh vào trụ đối phương!</div>` : `<div class="gp-msg">${hd.name} cùng đội lính tiến ra đường giữa… Trả lời đúng để tung chiêu phá trụ phe đỏ!</div>`;''')
R('''async function answerMoba(ok, info) {
  if (!G || G.busy || !G.cur) return;''','''async function answerMoba(ok, info) {
  if (!G || G.busy || !G.cur) return;
  if (G.mpTeam) return answerMobaMp(ok, info);''')
R('''function askMoba() {
  const q''','''function askMoba() {
  if (!G || G.over) return;
  const q''')
R('''function updMobaHud() {
''','''function updMobaHud() {
  if (G.mpTeam && scene && scene.S) {
    const hp = (t) => scene.S[t].reduce((a, x) => a + x.hp, 0), mx = (t) => scene.S[t].reduce((a, x) => a + x.max, 0), nc = G.streak % 3;
    hud(`<span class="pill moba-us">Đội bạn (${R_TEAM_NAMES[G.my]}) ${hp("blue")}/${mx("blue")} máu</span>`, `<span class="pill">${rLeftText(G.endAt)} · bạn gây ${G.dmg} st</span>`,
      `<span class="pill moba-them">Đội địch ${hp("red")}/${mx("red")} máu</span><span class="pill moba-ult" title="3 câu đúng liên tiếp mở chiêu cuối">Nộ ${"●".repeat(nc)}${"○".repeat(3 - nc)}</span>`);
    return;
  }
''')
R('''  const live = !!(G && G.cfg.live && LP);
  if (live) { liveFinish(r, r.win || r.passed ? "done" : "out"); r = { ...r, rec: null, passed: false }; }''','''  const live = !!(G && G.cfg.live && LP);
  if (live) { liveFinish(r, r.win || r.passed ? "done" : "out"); r = { ...r, rec: null, passed: false }; }
  const mpRoom = !!(G && G.cfg.mp);
  if (mpRoom) { rMpDone(); r = { ...r, rec: null, passed: false }; }''')
R('''  if (live) { liveResultExtra(card); return; }''','''  if (live) { liveResultExtra(card); return; }
  if (mpRoom) { rResultExtra(); return; }''')
R('kind === "sung" ? "Đấu súng 3D" : "Đua xe"}','kind === "sung" ? "Đấu súng 3D" : RR && RR.room ? GAMES[rGame(RR.room)] : "Phòng chơi"}')
open(p,'w').write(s)
