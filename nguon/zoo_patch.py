import sys, pathlib
SP = pathlib.Path(__file__).parent
F = SP / "math-quiz.html"
s = F.read_text()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < 1: sys.exit("NOT FOUND: " + old[:90])
    if count == 1 and n != 1: sys.exit(f"AMBIGUOUS ({n}): " + old[:90])
    if count > 1 and n != count: sys.exit(f"COUNT {n} != {count}: " + old[:90])
    s = s.replace(old, new)

CSS = r"""
.zoo-pick { display: grid; grid-template-columns: minmax(0, 250px) minmax(0, 1fr); gap: 16px; margin-top: 8px; align-items: start; }
@media (max-width: 640px) { .zoo-pick { grid-template-columns: 1fr; } .zoo-prev { max-width: 240px; margin: 0 auto; } }
.zoo-prev canvas { display: block; width: 100%; aspect-ratio: 320 / 280; border-radius: 18px; background: #fff3d6; border: 2px solid var(--line); }
.zoo-prev .hint { text-align: center; margin-top: 4px; }
.zoo-prev #zooRand { display: block; margin: 8px auto 0; }
.zoo-anis { display: grid; grid-template-columns: repeat(auto-fill, minmax(70px, 1fr)); gap: 6px; }
.zoo-ani { display: flex; flex-direction: column; align-items: center; gap: 1px; padding: 6px 4px; border: 2px solid var(--line); border-radius: 14px; background: var(--card); color: var(--ink); font: 700 12px var(--f-display); cursor: pointer; }
.zoo-ani .e { font-size: 26px; line-height: 1.1; }
.zoo-ani[aria-pressed="true"], .zoo-chip[aria-pressed="true"] { border-color: var(--accent); background: var(--accent-soft); box-shadow: 0 0 0 2px var(--accent) inset; }
.zoo-chips { display: flex; flex-wrap: wrap; gap: 6px; }
.zoo-chip { padding: 5px 11px; border: 1.5px solid var(--line); border-radius: 999px; background: var(--card); color: var(--ink); font: 600 13px var(--f-display); cursor: pointer; }
.zoo-grp { margin-top: 10px; } .zoo-grp > .label { display: block; margin-bottom: 4px; }
"""
rep(".car-pick { display: flex;", CSS.strip() + "\n.car-pick { display: flex;")

# thẻ trò chơi + khung chọn thú
rep('<button class="gcard" type="button" data-game="moba"',
    '<button class="gcard" type="button" data-game="zoo" aria-pressed="false"><canvas id="thumbZoo" aria-hidden="true"></canvas><div class="gc-body"><h3>Đua thú 3D <span class="chip">Mới · 3D</span></h3><span class="hint">Chọn thú cưng hoạt hình (12 con giáp, gấu trúc, kỳ lân, khủng long…) và diện mũ, áo, phụ kiện. Mỗi chướng ngại là một câu hỏi: đúng thì nhảy lên một bước, sai thì bị găng tay đấm bay lùi một bước. Chơi một mình hoặc tạo phòng đua với bạn bè.</span></div></button>\n          <button class="gcard" type="button" data-game="moba"')
rep('''        <div id="gMobaOpts" class="section-gap" hidden>''',
    '''        <div id="gZooOpts" class="section-gap" hidden>
          <span class="label">Chọn thú và đồ trang trí</span> <span class="hint" id="zooCount"></span>
          <div class="zoo-pick">
            <div class="zoo-prev"><canvas id="zooPrev" width="320" height="280" aria-label="Xem trước con thú của bạn"></canvas><div class="hint">Lựa chọn được lưu trên máy này</div></div>
            <div>
              <div class="zoo-anis" id="zooAnimals"></div>
              <div class="zoo-grp"><span class="label">Mũ</span><div class="zoo-chips" id="zooHats"></div></div>
              <div class="zoo-grp"><span class="label">Quần áo</span><div class="zoo-chips" id="zooClothes"></div></div>
              <div class="zoo-grp"><span class="label">Phụ kiện</span><div class="zoo-chips" id="zooAccs"></div></div>
            </div>
          </div>
        </div>
        <div id="gMobaOpts" class="section-gap" hidden>''')
rep('<option value="moba">Đại chiến phá trụ</option><option value="climb">', '<option value="zoo">Đua thú 3D</option><option value="moba">Đại chiến phá trụ</option><option value="climb">')
rep('race: "Đua xe vượt chướng ngại", moba:', 'race: "Đua xe vượt chướng ngại", zoo: "Đua thú 3D", moba:')
rep('const GAME_KEYS = ["hunt", "tug", "heist", "monster", "race", "moba",', 'const GAME_KEYS = ["hunt", "tug", "heist", "monster", "race", "zoo", "moba",')
rep('  $("gRaceOpts").hidden = selGame !== "race";\n', '  $("gRaceOpts").hidden = selGame !== "race";\n  $("gZooOpts").hidden = selGame !== "zoo"; if (selGame === "zoo") zooPicker();\n')
rep('const is3d = cfg.game === "monster" || cfg.game === "race" || cfg.game === "moba";', 'const is3d = cfg.game === "monster" || cfg.game === "race" || cfg.game === "moba" || cfg.game === "zoo";')
rep('(cfg.game === "race" ? startRace(cfg) : cfg.game === "moba"', '(cfg.game === "race" ? startRace(cfg) : cfg.game === "zoo" ? startZoo(cfg) : cfg.game === "moba"')
rep('G.kind === "race" || G.kind === "moba") {\n    if (G.cur?.ui', 'G.kind === "race" || G.kind === "zoo" || G.kind === "moba") {\n    if (G.cur?.ui')
rep('await thumbRace(); await thumbMoba(); }, 300);', 'await thumbRace(); await thumbZoo(); await thumbMoba(); }, 300);')
rep('  moba: { bpm: 140, root: 62,', '  zoo: { bpm: 144, root: 67, scale: "major", prog: [0, 3, 4, 0], lead: "square", bass: "triangle", style: "adventure" },\n  moba: { bpm: 140, root: 62,')

# mã trò chơi
rep('/* ================= ĐẠI CHIẾN PHÁ TRỤ', (SP / "zoo_mod.js").read_text() + '\n/* ================= ĐẠI CHIẾN PHÁ TRỤ')

# ---- phòng chơi: Đua thú dùng chung cách xếp hạng theo tiến độ như đua xe ----
rep('const rGame = (r) => (r && r.game) || "race";',
    'const rGame = (r) => (r && r.game) || "race";\nconst rRaceLike = (g) => g === "race" || g === "zoo";\nconst rN = (r) => { const R = ROUNDS[r && r.round] || {}; return ((rGame(r) === "zoo" ? R.zoo : R.race) || {}).n || 8; };')
rep('  tug: "Chia 2 đội Đỏ – Xanh, mỗi bạn', '  zoo: "Cả phòng cùng đua trên một đường, mỗi bạn một con thú tự chọn. Trả lời đúng thì nhảy lên một bước, sai thì bị đấm lùi một bước. Ai về đích trước thắng.",\n  tug: "Chia 2 đội Đỏ – Xanh, mỗi bạn')
rep('selGame === "race" ? "Đua cùng bạn bè · 2–8 người trên cùng một đường đua"', 'rRaceLike(selGame) ? "Đua cùng bạn bè · 2–8 người trên cùng một đường đua"')
rep('c.textContent = selGame === "race" ? "Tạo phòng đua"', 'c.textContent = rRaceLike(selGame) ? "Tạo phòng đua"')
rep('if (rGame(RR && RR.room) === "race") {', 'if (rRaceLike(rGame(RR && RR.room))) {')
rep('if (rGame(RR && RR.room) !== "race") {', 'if (!rRaceLike(rGame(RR && RR.room))) {')
rep('rw: RW.me.tier, car: curCar(), run:', 'rw: RW.me.tier, car: curCar(), zoo: zooMine(), run:')
rep('pulls: 0, dmg: 0, car: selCar });', 'pulls: 0, dmg: 0, car: selCar, zoo: zooMine() });')
rep('const n = (ROUNDS[r.round] && ROUNDS[r.round].race && ROUNDS[r.round].race.n) || 8;', 'const n = rN(r);', count=2)
rep('esc(game === "race" ? (p.fin > 0 ? (p.fin / 1000).toFixed(1) + " giây" : p.out ? "Không về đích"', 'esc(rRaceLike(game) ? (p.fin > 0 ? (p.fin / 1000).toFixed(1) + " giây" : p.out ? "Không về đích"')
rep('${game === "race" ? ` · ${n} chướng ngại` : ""}', '${rRaceLike(game) ? ` · ${n} chướng ngại` : ""}')
rep('  $("rRoom").hidden = true;\n  const name = bMyName(), team = rTeamOf(auth.id);',
    '  if (game === "zoo") RR.rivals = rList().filter((p) => p.uid !== auth.id).slice(0, R_MAX - 1).map((p) => ({ id: p.uid, name: String(p.name || "Bạn").slice(0, 16), zoo: p.zoo }));\n  $("rRoom").hidden = true;\n  const name = bMyName(), team = rTeamOf(auth.id);')
rep('if (game !== "race") rMpBegin();', 'if (!rRaceLike(game)) rMpBegin();')
rep('const team = rIsTeam(r), stage = game !== "race";', 'const team = rIsTeam(r), stage = !rRaceLike(game);')
rep('<th>${game === "race" ? "Tiến độ" : "Đóng góp"}</th>', '<th>${rRaceLike(game) ? "Tiến độ" : "Đóng góp"}</th>')
rep('tt.textContent = game === "race" ? "Cuộc đua đã kết thúc!"', 'tt.textContent = rRaceLike(game) ? "Cuộc đua đã kết thúc!"')
rep('else if (game === "race") tt.textContent = `Đang đua', 'else if (rRaceLike(game)) tt.textContent = `Đang đua')
rep('const st = esc(game === "race" ? (p.fin > 0', 'const st = esc(rRaceLike(game) ? (p.fin > 0')
rep('    if (game === "race") { const pct =', '    if (rRaceLike(game)) { const pct =')
rep('''    g.globalAlpha = p.out ? 0.45 : 1;
    g.fillStyle = "rgba(0,0,0,.18)"; g.fillRect(x - 18, y + 8, 36, 5);''',
    '''    g.globalAlpha = p.out ? 0.45 : 1;
    if (S.game === "zoo") { // thú của từng em nhún nhảy trên làn
      const hop = p.fin > 0 || p.out ? 0 : Math.abs(Math.sin(t / 180 + i)) * 5;
      g.fillStyle = "rgba(0,0,0,.18)"; g.beginPath(); g.ellipse(x, y + laneH * 0.3, 14, 4, 0, 0, 7); g.fill();
      g.font = `${Math.round(laneH * 0.62)}px sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(zooA((p.zoo || {}).a).e, x, y - hop); g.textBaseline = "alphabetic";
      g.globalAlpha = 1; g.textAlign = "right"; g.fillStyle = "#1d2344"; g.font = `800 ${W < 520 ? 11 : 13}px Nunito, sans-serif`;
      g.fillText(String(p.name || "Bạn").slice(0, W < 520 ? 8 : 14), x0 - 32, y + 4);
      if (p.fin > 0) { g.textAlign = "left"; g.fillText("🏁", x + 22, y + 5); } else if (p.out) { g.textAlign = "left"; g.fillText("✖", x + 22, y + 5); }
      return;
    }
    g.fillStyle = "rgba(0,0,0,.18)"; g.fillRect(x - 18, y + 8, 36, 5);''')
rep('  if (G.kind === "race") base.prog = scene && scene.progress ? scene.progress(G.idx) : 0;',
    '  if (G.kind === "race") base.prog = scene && scene.progress ? scene.progress(G.idx) : 0;\n  if (G.kind === "zoo") base.prog = G.pos || 0;')
rep('  if (G.kind === "race") data.prog = Math.round(me.prog * 1000) / 1000;', '  if (rRaceLike(G.kind)) data.prog = Math.round(me.prog * 1000) / 1000;')
rep('  if (G.kind === "race") updRaceHud();', '  if (G.kind === "race") updRaceHud();\n  if (G.kind === "zoo") zooHud();')
rep('const tail = (p) => game === "race" ?', 'const tail = (p) => rRaceLike(game) ?')
rep('if (!G || !G.cfg.mp || G.kind === "race" || G.mpFin) return;', 'if (!G || !G.cfg.mp || rRaceLike(G.kind) || G.mpFin) return;')
rep('${G && G.kind === "race" ? "Bảng xếp hạng phòng đua"', '${G && rRaceLike(G.kind) ? "Bảng xếp hạng phòng đua"')
rep('  if (G.kind === "race" && G.mpFin) {', '  if (rRaceLike(G.kind) && G.mpFin) {')

rep(" chal: { CH: () => CH,", " zoo: { mine: () => zooMine(), save: (o) => zooSave(o), scene: () => scene, G: () => G, list: ZOO_ANIMALS, hats: ZOO_HATS, clothes: ZOO_CLOTHES, accs: ZOO_ACCS, prev: (a) => zooPreview(a) }, chal: { CH: () => CH,")
F.write_text(s)
print("zoo_patch ok")
