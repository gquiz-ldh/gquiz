# Lớp online: dạy học trực tuyến + tin nhắn học sinh ↔ thầy cô
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if 'id="view-online"' in s: sys.exit("olc: already applied")
MOD = open("olc_mod.js", encoding="utf-8").read()
TAB = '<button class="tab" role="tab" id="tab-online" data-view="online" aria-selected="false">Lớp online<span class="chal-badge" id="olBadge" hidden></span></button>\n    '
SEC = '''<section id="view-online" role="tabpanel" aria-labelledby="tab-online" hidden>
      <h2>Lớp online</h2>
      <p class="lead" style="margin:0">Học trực tuyến cùng thầy cô: vào phòng video, xem bảng chung, trả lời câu hỏi của cả lớp, giơ tay và trò chuyện. Nhắn tin riêng với thầy cô và xem thông báo của lớp.</p>
      <div class="seg section-gap" id="olSeg" role="radiogroup" aria-label="Mục lớp online"><button type="button" data-s="live" class="on" aria-checked="true">🔴 Học trực tuyến</button><button type="button" data-s="msg" aria-checked="false">💬 Tin nhắn &amp; thông báo</button></div>
      <div id="olBody" class="section-gap"></div>
    </section>
    '''
CSS = '''.offline #tab-online { display: none !important; }
#tab-online[aria-selected="true"] { background: var(--accent); }
#olBadge.ol-live { background: #e0241b; animation: olPulse 1.4s infinite; }
@keyframes olPulse { 50% { opacity: .55; } }
.ol-card { border: 1.5px solid var(--line); border-radius: 14px; padding: 12px 14px; margin-bottom: 12px; background: var(--paper); }
.ol-card h3 { margin: 0 0 8px; font-size: 17px; }
.ol-form { display: grid; gap: 8px; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); margin-bottom: 6px; }
.ol-form label { display: grid; gap: 4px; font-weight: 600; font-size: 14px; }
.ol-grid { display: grid; gap: 12px; grid-template-columns: minmax(0, 3fr) minmax(0, 2fr); }
@media (max-width: 820px) { .ol-grid { grid-template-columns: 1fr; } }
.ol-dot { width: 12px; height: 12px; border-radius: 50%; background: #e0241b; display: inline-block; animation: olPulse 1.4s infinite; flex: none; }
.ol-invite { display: flex; gap: 10px; align-items: center; }
.ol-board { min-height: 80px; padding: 10px 12px; border: 1.5px dashed var(--line); border-radius: 12px; background: var(--card); margin-bottom: 8px; }
.ol-btext { font-size: 17px; line-height: 1.55; }
.ol-tools { display: grid; gap: 8px; margin-top: 8px; }
.ol-tools textarea, .ol-compose textarea { width: 100%; box-sizing: border-box; font: inherit; padding: 8px 10px; border-radius: 10px; border: 1.5px solid var(--line); resize: vertical; }
.ol-pick input { width: 100%; box-sizing: border-box; }
.ol-qrow { display: flex; gap: 8px; align-items: center; padding: 6px 0; border-bottom: 1px dashed var(--line); }
.ol-qt { flex: 1; font-size: 14px; }
.ol-stat { margin: 6px 0; }
.ol-bars { display: grid; gap: 4px; }
.ol-bar { display: grid; grid-template-columns: 22px 1fr 34px; gap: 6px; align-items: center; }
.ol-bar i { display: block; height: 14px; border-radius: 7px; background: var(--accent); min-width: 2px; }
.ol-bar.ok i { background: #2ea86b; }
.ol-pollrow { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
.ol-poll { text-align: center !important; font-size: 20px; font-weight: 800; }
.ktp-opt.pick { border-color: var(--accent); box-shadow: 0 0 0 2px var(--accent) inset; }
.ol-hands { margin-bottom: 8px; padding: 6px 8px; background: #fff3cd; border-radius: 10px; }
.ol-hand { background: #ffe08a; }
.ol-p { opacity: .55; }
.ol-p.on { opacity: 1; background: #d9f7e6; }
.ol-x { border: none; background: transparent; cursor: pointer; font-size: 14px; padding: 0 2px; color: var(--muted); }
.ol-abs { margin-top: 8px; }
.ol-chat { max-height: 320px; overflow-y: auto; display: grid; gap: 6px; padding-right: 4px; }
.ol-msg { padding: 6px 9px; border-radius: 10px; background: var(--card); border: 1px solid var(--line); font-size: 14px; }
.ol-msg.tch { background: #e8e6ff; }
.ol-msg.me { border-color: var(--accent); }
.ol-send { gap: 6px; margin-top: 8px; }
.ol-send input { flex: 1; }
.ol-thread { max-height: 420px; overflow-y: auto; display: flex; flex-direction: column; gap: 8px; padding: 6px 2px; }
.ol-bub { max-width: 80%; align-self: flex-start; }
.ol-bub.me { align-self: flex-end; text-align: right; }
.ol-bubm { display: inline-block; text-align: left; padding: 8px 12px; border-radius: 14px; background: var(--card); border: 1px solid var(--line); }
.ol-bub.me .ol-bubm { background: var(--accent); color: var(--card); border-color: var(--accent); }
.ol-bub small { display: block; color: var(--muted); font-size: 11px; margin-top: 2px; }
.ol-compose { display: flex; gap: 8px; align-items: flex-end; margin-top: 8px; }
.ol-ann { padding: 8px 10px; border-radius: 10px; background: #fff8e1; border: 1px solid #f0d890; margin-bottom: 6px; }
.ol-inbox { display: grid; grid-template-columns: minmax(200px, 1fr) minmax(0, 2fr); gap: 12px; }
@media (max-width: 760px) { .ol-inbox { grid-template-columns: 1fr; } }
.ol-inl { border-right: 1px dashed var(--line); padding-right: 10px; }
.ol-th { padding: 8px; border-radius: 10px; cursor: pointer; margin-top: 6px; border: 1px solid transparent; }
.ol-th:hover { background: var(--card); }
.ol-th.on { border-color: var(--accent); background: var(--card); }
.ol-th.un b { color: var(--accent); }
.ol-pastrow { padding: 6px 0; border-bottom: 1px dashed var(--line); }
.ol-linkbox { display: flex; gap: 14px; flex-wrap: wrap; align-items: flex-start; margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--line); }
.ol-linkbox canvas { border-radius: 10px; border: 1px solid var(--line); background: #fff; }
.ol-card input:not([type=checkbox]):not([type=radio]), .ol-card select { padding: 8px 10px; border: 1.5px solid var(--line); border-radius: 10px; font: inherit; background: var(--card); color: var(--ink); box-sizing: border-box; }
'''
for old, new in [
  ('<button class="tab" role="tab" id="tab-rank"', TAB + '<button class="tab" role="tab" id="tab-rank"'),
  ('<section id="view-ai" role="tabpanel"', SEC + '<section id="view-ai" role="tabpanel"'),
  ('const VIEWS = ["game", "fun", "rank", "play", "learn", "exam", "ai", "write", "import", "bank", "class"];', 'const VIEWS = ["game", "fun", "rank", "play", "learn", "exam", "online", "ai", "write", "import", "bank", "class"];'),
  ('if (view === "learn") { try { lnRender(); } catch (e) {} updateWrongBtn(); }', 'if (view === "learn") { try { lnRender(); } catch (e) {} updateWrongBtn(); }\n  if (view === "online") { try { olSubscribe(); olRender(); } catch (e) {} }'),
  ('.offline #tab-exam { display: none !important; }', '.offline #tab-exam { display: none !important; }\n' + CSS),
  ('function lnRender() {\n', MOD + 'function lnRender() {\n'),
]:
    if s.count(old) != 1: sys.exit("olc: anchor %d: %s" % (s.count(old), old[:70]))
    s = s.replace(old, new, 1)
open(P, "w", encoding="utf-8").write(s); print("olc ok")
