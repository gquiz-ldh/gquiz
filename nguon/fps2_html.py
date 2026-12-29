# v89: giao diện Đấu súng 3D cho vũ khí mới (chạy sau fps_patch.py / tok_patch.py)
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("fps2_html: expected %d got %d: %s" % (cnt, n, old[:100]))
    s = s.replace(old, new)

rep('Bắn súng sơn góc nhìn thứ nhất trên bản đồ 3D 20×20. Đấu tự do hoặc chia 2 đội, tối đa 8 người. Súng băng đạn 20 viên, giữ nút để bắn liên thanh, nhặt hộp đạn trên bản đồ, đổi sang dao để đánh gần. Không có câu hỏi.',
    'Bắn súng sơn trên bản đồ 3D 30×30, chọn góc nhìn thứ nhất hoặc thứ ba. Đấu tự do hoặc chia 2 đội, tối đa 8 người. Mỗi người 150 máu, có súng trường, súng lục, shotgun, sniper, dao và lựu đạn. Hạ gục đối thủ được hồi 10% máu, nhặt hộp đạn và hộp hồi máu trên bản đồ. Không có câu hỏi.')
rep('<div class="f-btns"><button class="pill" id="fFull" data-full aria-label="Toàn màn hình">⛶</button>',
    '<div class="f-btns"><button class="pill" id="fCam" type="button" aria-label="Đổi góc nhìn">👁 Thứ 1</button><button class="pill" id="fFull" data-full aria-label="Toàn màn hình">⛶</button>')
rep('<div class="f-ctl"><button type="button" id="fReload" aria-label="Nạp đạn">⟳</button>',
    '<div class="f-wbar" id="fWbar"></div>\n            <div class="f-ctl"><button type="button" id="fScope" aria-label="Ống ngắm" hidden>🔭</button><button type="button" id="fGren" aria-label="Ném lựu đạn">💣<small>2</small></button><button type="button" id="fReload" aria-label="Nạp đạn">⟳</button>')
rep('<b id="fHpTxt">100</b>', '<b id="fHpTxt">150</b>')
rep('Phím: W A S D di chuyển · bấm vào màn chơi rồi di chuột để xoay · giữ chuột trái hoặc Dấu cách để bắn liên thanh · Q hoặc 1/2 đổi súng – dao · R nạp đạn · Esc nhả chuột',
    'Phím: W A S D di chuyển · bấm vào màn chơi rồi di chuột để xoay · giữ chuột trái hoặc Dấu cách để bắn · 1 súng trường · 2 súng lục · 3 shotgun · 4 sniper · 5 dao (hoặc Q / lăn chuột) · G ném lựu đạn · chuột phải hoặc Z bật ống ngắm sniper · V đổi góc nhìn thứ 1/thứ 3 · R nạp đạn · Esc nhả chuột')
CSS = """
.f-ctl { grid-template-columns: auto auto auto; grid-template-areas: "sc rl sw" "gr fi fi"; }
#fGren { grid-area: gr; width: 58px; height: 58px; font-size: 22px; background: rgba(61,90,42,.6); align-self: center; } #fGren.off { opacity: .45; }
#fScope { grid-area: sc; width: 52px; height: 52px; font-size: 20px; } #fScope[hidden] { display: none; }
.f-ammo .f-gr { margin-left: 6px; font-weight: 800; }
.f-wbar { position: absolute; left: 50%; bottom: max(12px, env(safe-area-inset-bottom)); transform: translateX(-50%); display: flex; gap: 4px; pointer-events: none; }
.f-wbar span { background: rgba(20,16,50,.55); border: 2px solid rgba(255,255,255,.35); border-radius: 10px; padding: 2px 8px; font: 700 15px var(--f-body); }
.f-wbar span.on { border-color: #ffe14d; background: rgba(255,225,77,.28); }
.f-wbar i { font-style: normal; font-size: 10px; opacity: .8; margin-right: 3px; vertical-align: top; }
.f-wrap.mob .f-wbar { display: none; }
.f-wrap.scoped .f-stage::after { content: ""; position: absolute; inset: 0; pointer-events: none; background: radial-gradient(circle at 50% 50%, transparent 0 33vmin, rgba(0,0,0,.92) 33.5vmin); }
.f-wrap.scoped .f-cross::before, .f-wrap.scoped .f-cross::after { background: #ff3b3b; }
.f-wrap.spec .f-wbar { display: none; }
"""
rep(".b-rot { display: none;", CSS.strip() + "\n.b-rot { display: none;")
open(P, "w", encoding="utf-8").write(s); print("fps2_html ok")
