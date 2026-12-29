import re, sys, pathlib
SP = pathlib.Path(__file__).parent
F = SP / "math-quiz.html"
s = F.read_text()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < 1: sys.exit("NOT FOUND: " + old[:90])
    if count == 1 and n != 1: sys.exit(f"AMBIGUOUS ({n}): " + old[:90])
    s = s.replace(old, new)

CSS = r"""
/* ===== Đấu súng 3D ===== */
.f-wrap { position: relative; }
.f-stage { position: relative; width: 100%; aspect-ratio: 16 / 9; max-height: 78vh; border-radius: 18px; overflow: hidden; background: #a9dcff; touch-action: none; user-select: none; -webkit-user-select: none; -webkit-touch-callout: none; }
.f-stage canvas#fCanvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
.f-wrap:fullscreen, .f-wrap.pfull { background: #10131f; padding: 0; }
.f-wrap:fullscreen .f-stage, .f-wrap.pfull .f-stage { position: fixed; top: 0; right: 0; bottom: 0; left: 0; width: auto; height: auto; max-height: none; aspect-ratio: auto; border-radius: 0; }
.f-stage, .f-stage * { -webkit-user-select: none; user-select: none; -webkit-touch-callout: none; -webkit-tap-highlight-color: transparent; }
@supports not (aspect-ratio: 16 / 9) { .f-wrap:not(.pfull) .f-stage { height: 0; padding-bottom: 56.25%; } }
.f-hud { position: absolute; inset: 0; pointer-events: none; font-family: var(--f-body); color: #fff; text-shadow: 0 1px 3px rgba(0,0,0,.6); }
.f-top { position: absolute; top: 8px; left: 50%; transform: translateX(-50%); display: flex; gap: 8px; align-items: center; background: rgba(20,16,50,.55); padding: 5px 14px; border-radius: 999px; font: 700 14px var(--f-body); white-space: nowrap; max-width: calc(100% - 300px); overflow: hidden; }
.f-top small { opacity: .8; font-weight: 600; }
.f-btns { position: absolute; top: 8px; right: max(8px, env(safe-area-inset-right)); display: flex; gap: 6px; pointer-events: auto; }
.f-mini { position: absolute; top: 8px; left: max(8px, env(safe-area-inset-left)); width: 120px; height: 120px; border-radius: 10px; border: 2px solid rgba(255,255,255,.6); }
.f-feed { position: absolute; top: 48px; right: max(10px, env(safe-area-inset-right)); display: grid; gap: 3px; justify-items: end; font-size: 13px; }
.f-feed div { background: rgba(255,255,255,.88); color: #1d2433; text-shadow: none; padding: 2px 9px; border-radius: 8px; }
.f-cross { position: absolute; left: 50%; top: 50%; width: 26px; height: 26px; transform: translate(-50%,-50%); }
.f-cross::before, .f-cross::after { content: ""; position: absolute; background: #fff; box-shadow: 0 0 2px #000; }
.f-cross::before { left: 12px; top: 0; width: 2px; height: 26px; clip-path: polygon(0 0,100% 0,100% 38%,0 38%,0 62%,100% 62%,100% 100%,0 100%); }
.f-cross::after { top: 12px; left: 0; height: 2px; width: 26px; clip-path: polygon(0 0,38% 0,38% 100%,0 100%,0 0,62% 0,100% 0,100% 100%,62% 100%); }
.f-hitm { position: absolute; left: 50%; top: 50%; width: 34px; height: 34px; transform: translate(-50%,-50%) rotate(45deg); opacity: 0; border: 3px dashed #ffe14d; border-radius: 4px; }
.f-hitm.on { animation: fHit .25s ease-out; } .f-hitm.head { border-color: #ff3b3b; border-style: solid; width: 42px; height: 42px; }
.f-dmg { position: absolute; left: 50%; top: calc(50% + 34px); transform: translateX(-50%); font: 900 15px Nunito, sans-serif; color: #fff; text-shadow: 0 1px 3px #000; opacity: 0; pointer-events: none; white-space: nowrap; }
.f-dmg.on { animation: fDmgA .7s ease-out; } .f-dmg.z2 { color: #ffdf3b; font-size: 18px; } .f-dmg.z0 { color: #cfe3ff; }
@keyframes fDmgA { 0% { opacity: 1; transform: translate(-50%, 0); } 100% { opacity: 0; transform: translate(-50%, -18px); } } @keyframes fHit { 0% { opacity: 1; } 100% { opacity: 0; } }
.f-dmg { position: absolute; inset: 0; opacity: 0; box-shadow: inset 0 0 90px 30px rgba(255,60,90,.8); }
.f-dmg.on { animation: fHit .45s ease-out; }
.f-bl { position: absolute; left: max(12px, env(safe-area-inset-left)); bottom: max(12px, env(safe-area-inset-bottom)); display: grid; gap: 4px; min-width: 180px; }
.f-hp { position: relative; height: 18px; border-radius: 999px; background: rgba(20,16,50,.6); overflow: hidden; border: 2px solid rgba(255,255,255,.7); }
.f-hp i { position: absolute; inset: 0 auto 0 0; width: 100%; background: linear-gradient(90deg,#22c55e,#7ee787); transition: width .15s; }
.f-hp i.low { background: linear-gradient(90deg,#ef4444,#f97316); }
.f-hp span { position: relative; display: block; text-align: center; font: 800 12px var(--f-mono); line-height: 14px; }
.f-ammo { background: rgba(20,16,50,.6); border-radius: 12px; padding: 4px 12px; display: flex; gap: 6px; align-items: baseline; }
.f-ammo b { font: 800 26px var(--f-mono); } .f-ammo small { font-size: 13px; opacity: .9; }
.f-dead { position: absolute; left: 50%; top: 36%; transform: translate(-50%,-50%); background: rgba(20,16,50,.75); padding: 12px 22px; border-radius: 16px; text-align: center; display: grid; gap: 2px; }
.f-dead b { font-size: 22px; color: #ff8fa3; }
.f-toast { position: absolute; left: 50%; top: 62%; transform: translateX(-50%); font: 800 18px var(--f-body); opacity: 0; white-space: nowrap; }
.f-toast.on { animation: fToast 1.6s ease-out; } @keyframes fToast { 0% { opacity: 0; transform: translate(-50%, 8px); } 12%, 70% { opacity: 1; transform: translate(-50%, 0); } 100% { opacity: 0; } }
.f-msg { position: absolute; inset: 0; display: none; align-items: center; justify-content: center; font: 700 18px var(--f-body); color: #1d2433; background: rgba(255,255,255,.6); }
.f-msg.on { display: flex; }
.f-ctl { position: absolute; right: max(14px, env(safe-area-inset-right)); bottom: max(14px, env(safe-area-inset-bottom)); display: grid; grid-template-columns: auto auto; grid-template-areas: "rl sw" "fi fi"; gap: 10px; justify-items: end; align-items: end; pointer-events: none; }
.f-ctl button { pointer-events: auto; border: 3px solid rgba(255,255,255,.85); color: #fff; background: rgba(20,16,50,.5); border-radius: 50%; font: 800 22px var(--f-body); display: grid; place-items: center; line-height: 1; touch-action: none; -webkit-tap-highlight-color: transparent; }
.f-ctl button small { font-size: 11px; font-weight: 700; }
#fSwap { grid-area: sw; width: 64px; height: 64px; } #fReload { grid-area: rl; width: 52px; height: 52px; font-size: 18px; }
#fFire { grid-area: fi; width: 96px; height: 96px; font-size: 30px; background: rgba(255,90,95,.6); }
#fFire.on { background: rgba(255,90,95,.9); transform: scale(.95); }
#fFire { margin-bottom: 34px; transition: transform .18s ease-out; } #fFire.float { transition: none; box-shadow: 0 0 0 6px rgba(255,90,95,.25); }
.f-joy { position: absolute; width: 124px; height: 124px; margin: -62px 0 0 -62px; border-radius: 50%; background: rgba(255,255,255,.18); border: 3px solid rgba(255,255,255,.6); pointer-events: none; }
.f-joy i { position: absolute; left: 50%; top: 50%; width: 54px; height: 54px; border-radius: 50%; background: rgba(255,255,255,.75); transform: translate(-50%,-50%); }
.f-joyhint { position: absolute; left: max(18px, env(safe-area-inset-left)); bottom: 96px; font: 700 13px var(--f-body); opacity: .85; pointer-events: none; }
.f-wrap:not(.mob) .f-joyhint { display: none; }
.f-wrap.mob #fFull { display: none; }
.f-wrap:not(.mob) .f-ctl { transform: scale(.8); transform-origin: right bottom; }

.f-keys { margin-top: 8px; }
.f-wrap.mob .f-keys { display: none; }
.f-wrap.spec .f-ctl, .f-wrap.spec .f-cross, .f-wrap.spec .f-bl, .f-wrap.spec .f-joyhint, .f-wrap.spec .f-keys { display: none; }
.f-specbar { position: absolute; left: 50%; bottom: 12px; transform: translateX(-50%); display: flex; gap: 6px; align-items: center; pointer-events: auto; background: rgba(20,16,50,.55); padding: 6px 10px; border-radius: 999px; color: #fff; white-space: nowrap; }
.f-specbar span { font: 700 13px var(--f-body); padding: 0 6px; }
.f-wrap.locked .f-stage { cursor: none; }
.f-over { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; background: rgba(10,12,30,.55); pointer-events: auto; overflow: auto; padding: 10px; }
.f-end { background: var(--card); color: var(--ink); border-radius: 18px; padding: 16px 20px; min-width: min(420px, 92%); max-width: 560px; display: grid; gap: 8px; text-shadow: none; }
.f-end h2 { margin: 0; text-align: center; } .f-end-sc { text-align: center; font: 800 22px var(--f-body); } .f-end-b { justify-content: center; }
.f-tab { width: 100%; border-collapse: collapse; font-size: 14px; } .f-tab th, .f-tab td { padding: 4px 8px; text-align: left; border-bottom: 1px solid var(--line); }
.f-tab td i { display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 6px; }
.f-tab tr.me td { font-weight: 800; background: color-mix(in srgb, var(--accent) 14%, transparent); }
.f-rot { display: none; position: absolute; inset: 0; z-index: 60; flex-direction: column; align-items: center; justify-content: center; gap: 14px; padding: 24px; text-align: center; background: #f6f3ff; background: color-mix(in srgb, var(--paper) 96%, transparent); color: var(--ink); text-shadow: none; pointer-events: auto; }
.f-rot .ic { font-size: 64px; line-height: 1; animation: bRot 1.8s ease-in-out infinite; } .f-rot b { font-size: 20px; } .f-rot p { margin: 0; color: var(--muted); max-width: 320px; }
@media (orientation: portrait) { .f-wrap.mob:not(.port-ok):not(.spec) .f-rot { display: flex; } }
.f-wrap.fs-lost::after { content: "Chạm vào màn hình để chơi tiếp"; position: absolute; left: 50%; top: 12px; transform: translateX(-50%); z-index: 70; padding: 6px 14px; border-radius: 999px; background: rgba(16,19,31,.82); color: #fff; font-weight: 700; font-size: 14px; pointer-events: none; white-space: nowrap; }
@media (max-height: 430px) { .f-mini { width: 92px; height: 92px; } .f-top { font-size: 12px; max-width: calc(100% - 240px); } #fFire { width: 84px; height: 84px; } .f-ammo b { font-size: 22px; } }
.f-board { position: absolute; left: max(8px, env(safe-area-inset-left)); top: 136px; display: grid; gap: 3px; font-size: 13px; }
.f-board div { display: grid; grid-template-columns: 10px minmax(0, 130px) auto auto; gap: 6px; align-items: center; background: rgba(20,16,50,.6); padding: 2px 9px; border-radius: 8px; position: relative; overflow: hidden; }
.f-board div i { width: 10px; height: 10px; border-radius: 50%; } .f-board span { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.f-board em { position: absolute; left: 0; bottom: 0; height: 2px; background: #7ee787; } .f-board div.dead { opacity: .55; }
.f-slots { grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); }
"""
rep(".b-rot { display: none;", CSS.strip() + "\n.b-rot { display: none;")

CARD = '''          <button class="gcard" type="button" data-game="fps" aria-pressed="false"><canvas id="thumbFps" aria-hidden="true"></canvas><div class="gc-body"><h3>Đấu súng 3D <span class="chip">Mới · 8 người · Giải trí</span></h3><span class="hint">Bắn súng sơn góc nhìn thứ nhất trên bản đồ 3D 20×20. Đấu tự do hoặc chia 2 đội, tối đa 8 người. Súng băng đạn 20 viên, giữ nút để bắn liên thanh, nhặt hộp đạn trên bản đồ, đổi sang dao để đánh gần. Không có câu hỏi.</span></div></button>
'''


LOBBY = '''        <div id="fLobby" class="b-lobby section-gap">
          <div class="label" style="margin-bottom:8px">Kiểu đấu</div>
          <div class="rounds" id="fModes">
            <button class="rcard" type="button" data-mode="ffa" aria-pressed="true"><span class="rstep">2–8 người</span><b>Đấu tự do</b><span class="hint">Mỗi người một phe. Ai hạ được ${FB_WIN_FFA} đối thủ trước, hoặc nhiều nhất khi hết 5 phút, thì thắng.</span></button>
            <button class="rcard" type="button" data-mode="team" aria-pressed="false"><span class="rstep">Tối đa 4 đấu 4</span><b>Chia đội</b><span class="hint">Đội Đỏ đấu Đội Xanh. Đội đạt ${FB_WIN_TEAM} lần hạ trước, hoặc nhiều hơn khi hết 5 phút, thì thắng. Không bắn trúng đồng đội.</span></button>
          </div>
          <div class="b-actions section-gap">
            <button class="btn primary" id="fBots">Chơi với máy</button>
            <button class="btn" id="fRandom">Ghép phòng ngẫu nhiên</button>
            <button class="btn" id="fCreate">Tạo phòng</button>
            <span class="b-joinrow"><input id="fCode" type="text" inputmode="numeric" maxlength="5" placeholder="Mã phòng" aria-label="Mã phòng đấu súng" autocomplete="off"><button class="btn" id="fJoinBtn">Vào phòng</button><button class="btn qr-icon" type="button" data-qrscan aria-label="Quét mã QR">⌗</button></span>
          </div>
          <div class="notice section-gap" id="fTimeNote" hidden></div>
          <div class="notice warn section-gap" id="fOnlineNote" hidden>Đăng nhập để tạo phòng và chơi cùng bạn bè. Không cần mạng vẫn chơi được với máy.</div>
          <details class="b-rules section-gap"><summary>Luật chơi và phím bấm</summary>
            <ul>
              <li><b>Điện thoại</b> (xoay ngang): ngón trái kéo ở nửa trái màn hình để di chuyển (cần điều hướng). <b>Chạm vào vùng hình quạt ở góc phải dưới (khoảng 1/3 màn hình): nút bắn 🎯 nhảy tới dưới ngón tay và bắn liên thanh khi giữ</b>, vừa giữ vừa kéo để di chuyển tâm ngắm (kéo ra ngoài vùng quạt vẫn ngắm tiếp); thả tay nút về chỗ cũ. Vuốt ở phía trên bên phải (ngoài vùng quạt) để chỉ xoay tâm ngắm, không bắn. Nút 🔪/🔫 đổi vũ khí, nút ⟳ nạp đạn.</li>
              <li><b>Máy tính</b>: W A S D di chuyển, bấm vào màn chơi để khoá chuột rồi di chuột để ngắm (cả lên – xuống), <b>giữ chuột trái (hoặc Dấu cách) để bắn liên thanh</b>. Q (hoặc 1 / 2) đổi súng – dao, R nạp đạn, Esc mở lại chuột.</li>
              <li>Súng: băng đạn <b>20 viên</b>, hết băng tự động nạp (1,6 giây) từ đạn dự trữ. Hộp đạn vàng trên bản đồ cho thêm 30 viên, xuất hiện lại sau 12 giây.</li>
              <li><b>Sát thương theo vị trí trúng</b>: đầu 18 (cao nhất 🎯), thân 9, chân 6. Ngắm cao lên đầu để hạ nhanh hơn.</li>
              <li>Dao: đánh gần, mỗi nhát 20 sát thương, không tốn đạn, cầm dao chạy nhanh hơn.</li>
              <li>Đạn là bóng sơn: trúng thì mất máu, hết máu thì bị hạ và hồi sinh sau 3 giây ở vị trí an toàn.</li>
              <li>Trận dài tối đa 5 phút. Thầy cô tạo phòng sẽ xem trận trực tiếp ở chế độ khán giả (toàn cảnh hoặc theo từng học sinh).</li>
            </ul>
          </details>
        </div>
'''
LOBBY = LOBBY.replace("${FB_WIN_FFA}", "20").replace("${FB_WIN_TEAM}", "40")
FUNHEAD = '''    <!-- GIẢI TRÍ -->
    <section id="view-fun" role="tabpanel" aria-labelledby="tab-fun" hidden>
      <div id="funLobby">
        <div class="fun-head"><canvas id="thumbFps" aria-hidden="true"></canvas><div><h2>Đấu súng 3D <span class="chip">8 người · Giải trí</span></h2><p class="lead">Bắn súng sơn góc nhìn thứ nhất trên bản đồ 3D 20×20. Đấu tự do hoặc chia 2 đội, tối đa 8 người. Súng băng đạn 20 viên, giữ nút để bắn liên thanh, nhặt hộp đạn trên bản đồ, đổi sang dao để đánh gần. Không có câu hỏi.</p></div></div>
'''


WRAP = '''      <div id="fRoom" class="b-room" hidden></div>
      <div id="fWrap" class="f-wrap" hidden>
        <div class="f-stage" id="fStage">
          <canvas id="fCanvas" aria-label="Màn chơi đấu súng 3D"></canvas>
          <div class="f-hud">
            <canvas class="f-mini" id="fMini" width="200" height="200" aria-label="Bản đồ nhỏ"></canvas>
            <div class="f-top"><span id="fTime"></span><span id="fScore"></span></div>
            <div class="f-btns"><button class="pill" id="fFull" data-full aria-label="Toàn màn hình">⛶</button><button class="pill" id="fQuit">Thoát</button></div>
            <div class="f-feed" id="fFeed"></div>
            <div class="f-board" id="fBoard" hidden></div>
            <div class="f-dmg" id="fDmg"></div>
            <div class="f-cross"></div><div class="f-hitm" id="fHitm"></div><div class="f-dmg" id="fDmg"></div>
            <div class="f-toast" id="fToast"></div>
            <div class="f-dead" id="fDead" hidden></div>
            <div class="f-bl"><div class="f-hp"><i id="fHpBar"></i><span>❤ <b id="fHpTxt">100</b></span></div><div class="f-ammo" id="fAmmo"></div></div>
            <div class="f-joyhint">◀ Kéo ở đây để đi</div>
            <div class="f-joy" id="fJoy" hidden><i></i></div>
            <div class="f-ctl"><button type="button" id="fReload" aria-label="Nạp đạn">⟳</button><button type="button" id="fSwap" aria-label="Đổi vũ khí">🔪<small>Dao</small></button><button type="button" id="fFire" aria-label="Bắn (giữ để bắn liên thanh)">🎯<small>Bắn</small></button></div>
            <div class="f-specbar" id="fSpecBar" hidden><button class="pill" id="fSpecAll">Toàn cảnh</button><button class="pill" id="fSpecPrev" aria-label="Người trước">◀</button><span id="fSpecWho">Toàn cảnh</span><button class="pill" id="fSpecNext" aria-label="Người sau">▶</button></div>
          </div>
          <div class="f-msg" id="fMsg"></div>
          <div class="f-over" id="fOver" hidden></div>
          <div class="f-rot"><div class="ic" aria-hidden="true">📱</div><b>Xoay ngang điện thoại để chơi</b><p>Ngón trái di chuyển, ngón phải xoay và giữ nút để bắn.</p><button class="btn small" id="fRotSkip" type="button">Vẫn chơi màn hình dọc</button></div>
        </div>
        <div class="hint f-keys">Phím: W A S D di chuyển · bấm vào màn chơi rồi di chuột để xoay · giữ chuột trái hoặc Dấu cách để bắn liên thanh · Q hoặc 1/2 đổi súng – dao · R nạp đạn · Esc nhả chuột</div>
      </div>
'''
rep('    <!-- RANK -->\n    <section id="view-rank"', FUNHEAD + LOBBY + '        <div id="tokShop" class="section-gap"></div>\n      </div>\n' + WRAP + '    </section>\n\n    <!-- RANK -->\n    <section id="view-rank"')
rep('<button class="tab" role="tab" id="tab-game" data-view="game" aria-selected="true">Đấu trường</button>', '<button class="tab" role="tab" id="tab-game" data-view="game" aria-selected="true">Đấu trường</button>\n    <button class="tab" role="tab" id="tab-fun" data-view="fun" aria-selected="false">Giải trí</button>')
rep('const VIEWS = ["game", "rank",', 'const VIEWS = ["game", "fun", "rank",')
rep(".b-rot { display: none;", "#tab-fun[aria-selected=\"true\"] { background: #ff8a3d; }\n.fun-head { display: flex; gap: 16px; align-items: center; flex-wrap: wrap; }\n.fun-head canvas { width: 220px; max-width: 100%; aspect-ratio: 16/10; border-radius: 14px; background: #a9dcff; }\n.fun-head h2 { margin: 0 0 6px; }\n.fun-head > div { flex: 1 1 260px; }\n.b-rot { display: none;")

# --- tích hợp sảnh ---
rep('  if (selGame !== "bomb") scBoard("lobby", selGame, selRound);', '  if (selGame !== "bomb" && selGame !== "fps") scBoard("lobby", selGame, selRound);')
rep('  $("gEmpty").hidden = n > 0 || selGame === "bomb"; $("gStart").disabled = n === 0;', '  $("gEmpty").hidden = n > 0 || selGame === "bomb" || selGame === "fps"; $("gStart").disabled = n === 0;')
rep('  if (typeof bLobbyUi === "function") bLobbyUi();\n}', '  if (typeof bLobbyUi === "function") bLobbyUi();\n  if (typeof fLobbyUi === "function") fLobbyUi();\n}')
rep('''  const on = selGame === "bomb";
  $("bLobby").hidden = !on;
  ["gRounds", "gStartRow"].forEach((id) => { const el = $(id); if (el) el.hidden = on; });
  const lab = $("gRoundsLabel"); if (lab) lab.hidden = on;''', '''  const on = selGame === "bomb", own = on || selGame === "fps";
  $("bLobby").hidden = !on;
  ["gRounds", "gStartRow"].forEach((id) => { const el = $(id); if (el) el.hidden = own; });
  const lab = $("gRoundsLabel"); if (lab) lab.hidden = own;''')
rep('''  $("liveOpen").disabled = !uniqPool(gamePool()).length || selGame === "bomb";
  $("liveOpen").title = selGame === "bomb" ? "Đấu bom nước có phòng chơi riêng, không dùng chế độ trình chiếu" : "";''', '''  $("liveOpen").disabled = !uniqPool(gamePool()).length || selGame === "bomb" || selGame === "fps";
  $("liveOpen").title = selGame === "bomb" ? "Đấu bom nước có phòng chơi riêng, không dùng chế độ trình chiếu" : selGame === "fps" ? "Đấu súng 3D có phòng chơi riêng: thầy cô bấm Tạo phòng để xem trận ở chế độ khán giả" : "";''')
rep('  else if (kind === "bomb") bThumb(c);', '  else if (kind === "bomb") bThumb(c);\n  else if (kind === "fps") fThumb(c);')
# phòng bom và phòng súng dùng chung bộ sưu tập: chuyển đúng loại
rep('''  if (d.host === auth.id) { bEnterRoom(code, d, true); return; }
  if (roomKicked(d, auth.id)) { toast("Chủ phòng đã mời bạn ra khỏi phòng này nên bạn không vào lại được"); return; }
  if (d.status !== "lobby") { toast(d.status === "play" ? "Phòng đang trong trận, chờ ván sau nhé" : "Phòng đã đóng"); return; }
  if ((d.slots || []).filter((s) => !s.bot).length >= 4)''', '''  if (d.game === "fps") { location.hash = "fun"; show("fun"); return fJoin(code); }
  if (d.host === auth.id) { bEnterRoom(code, d, true); return; }
  if (roomKicked(d, auth.id)) { toast("Chủ phòng đã mời bạn ra khỏi phòng này nên bạn không vào lại được"); return; }
  if (d.status !== "lobby") { toast(d.status === "play" ? "Phòng đang trong trận, chờ ván sau nhé" : "Phòng đã đóng"); return; }
  if ((d.slots || []).filter((s) => !s.bot).length >= 4)''')
rep('''function bEnterRoom(code, room, host) {
  bLeaveRoom(true);''', '''function bEnterRoom(code, room, host) {
  bLeaveRoom(true); if (typeof fLeaveRoom === "function" && FR) fLeaveRoom(true);''')
# mời bằng QR: #sung=12345
rep('const ROOM_KIND = { bom: "bomb", dua: "race" };', 'const ROOM_KIND = { bom: "bomb", dua: "race", sung: "fps" };')
rep('''<div class="label">${kind === "bom" ? "Đấu bom nước" : "Đua xe"} · quét mã để vào phòng</div>''', '''<div class="label">${kind === "bom" ? "Đấu bom nước" : kind === "sung" ? "Đấu súng 3D" : "Đua xe"} · quét mã để vào phòng</div>''')
rep('  const m = location.hash.match(/^#(bom|dua)=(\\d{5})$/);', '  const m = location.hash.match(/^#(bom|dua|sung)=(\\d{5})$/);')
rep('  const m = v && v.match(/^(bom|dua):(\\d{5})$/); if (!m) return;', '  const m = v && v.match(/^(bom|dua|sung):(\\d{5})$/); if (!m) return;')
rep('''  const join = () => m[1] === "bom" ? bJoin(m[2]) : rJoin(m[2]);
  const inRoom = () => m[1] === "bom" ? !!(BR && BR.code === m[2]) : !!(RR && RR.code === m[2]);''', '''  const join = () => m[1] === "bom" ? bJoin(m[2]) : m[1] === "sung" ? fJoin(m[2]) : rJoin(m[2]);
  const inRoom = () => m[1] === "bom" ? !!(BR && BR.code === m[2]) : m[1] === "sung" ? !!(FR && FR.code === m[2]) : !!(RR && RR.code === m[2]);''')
rep('const QR_HASH = /^(vao=\\d{6}|bom=\\d{5}|dua=\\d{5}|', 'const QR_HASH = /^(vao=\\d{6}|bom=\\d{5}|dua=\\d{5}|sung=\\d{5}|')

JS = (SP / "fps_mod.js").read_text()
rep('try { thumb($("thumbBomb"), "bomb"); } catch (e) {}\n', 'try { thumb($("thumbBomb"), "bomb"); } catch (e) {}\n' + JS + "\ntry { thumb($(\"thumbFps\"), \"fps\"); } catch (e) {}\n")
rep('''  location.hash = "game"; show("game");
  const card = document.querySelector(`.gcard[data-game="${ROOM_KIND[m[1]]}"]`); if (card && selGame !== ROOM_KIND[m[1]]) card.click();''', '''  if (m[1] === "sung") { location.hash = "fun"; show("fun"); } else { location.hash = "game"; show("game");
  const card = document.querySelector(`.gcard[data-game="${ROOM_KIND[m[1]]}"]`); if (card && selGame !== ROOM_KIND[m[1]]) card.click(); }''')
F.write_text(s)
print("ok", len(s))
s = F.read_text()
s = s.replace("bomb: () => ({ BM, BR, sim: BM && BM.sim }),", "bomb: () => ({ BM, BR, sim: BM && BM.sim }), fps: () => ({ FM, FR, F3, FC }),", 1)
F.write_text(s); print("dbg ok")
