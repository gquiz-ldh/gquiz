# Sổ tay: đọc xong luyện ngay (luyện 5 câu mỗi bài, tiến độ, giao bài, thưởng token)
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if 'id="ktpModal"' in s: sys.exit("ktp: already applied")
MOD = open("ktp_mod.js", encoding="utf-8").read()
HTML = '''<div class="modal" id="ktpModal" hidden>
  <div class="modal-card" role="dialog" aria-modal="true" aria-labelledby="ktpTitle" style="max-width:680px">
    <div class="row"><h2 id="ktpTitle" style="margin:0;font-size:20px"></h2><span class="spacer"></span><button class="btn small" id="ktpClose" type="button">Đóng</button></div>
    <p class="hint" id="ktpProg"></p>
    <div id="ktpBody"></div>
    <div class="row section-gap" style="justify-content:flex-end"><button class="btn primary" id="ktpNext" type="button" hidden>Câu tiếp →</button></div>
  </div>
</div>
'''
CSS = '''details.kt-unit.hid { opacity: .7; border-style: dashed; }
.kt-badge.ktp-ok { background: #d9f7e6; color: #11743f; }
.kt-badge.ktp-weak { background: #fff1d6; color: #8a5a00; }
.kt-badge.ktp-cls { background: #e8e6ff; color: #3d32b8; }
.ktp-top { border: 1.5px solid var(--line); border-radius: 12px; padding: 10px 12px; margin: 8px 0; background: var(--paper); }
.ktp-top select { padding: 4px 8px; }
.ktp-asgrow { margin-top: 6px; display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.ktp-bar { margin-top: 14px; padding-top: 10px; border-top: 1.5px dashed var(--line); display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.ktp-cls-info { flex-basis: 100%; }
.ktp-qt { font-size: 17px; line-height: 1.5; margin: 6px 0 12px; }
.ktp-ch { display: grid; gap: 8px; }
.ktp-opt { text-align: left; padding: 10px 12px; border: 1.5px solid var(--line); border-radius: 10px; background: var(--paper); cursor: pointer; font: inherit; color: inherit; }
.ktp-opt.good, .ktp-tfr.good { border-color: #2ea86b; background: #e3f8ec; }
.ktp-opt.bad, .ktp-tfr.bad { border-color: #e0524f; background: #fde8e8; }
.ktp-tf { display: grid; gap: 6px; margin-bottom: 10px; }
.ktp-tfr { display: flex; gap: 6px; align-items: center; padding: 6px 8px; border: 1.5px solid var(--line); border-radius: 10px; }
.ktp-tfr > span { flex: 1; }
.ktp-sol { margin-top: 10px; padding: 10px 12px; border-left: 4px solid var(--accent); background: var(--paper); border-radius: 0 10px 10px 0; }
.ktp-res { text-align: center; padding: 10px; }
.ktp-big { font-size: 48px; }
.ktp-gap { color: var(--accent); letter-spacing: 2px; }
.ktp-hints { margin: 6px 0 10px; padding: 8px 12px 8px 30px; background: #fff8e1; border: 1.5px dashed #e0b84c; border-radius: 10px; }
.ktp-hints li { margin: 4px 0; }
.ktp-skel { font-family: ui-monospace, monospace; letter-spacing: 1px; font-weight: 700; }
.ktp-fill { margin: 10px 0 8px; font-size: 16px; }'''
for old, new in [
  ('<div class="modal" id="subjModal" hidden>', HTML + '<div class="modal" id="subjModal" hidden>'),
  ('details.kt-unit.hid { opacity: .7; border-style: dashed; }', CSS),
  ('<summary><span class="kt-cht"></span><span class="kt-badge">${c.units.length} bài</span></summary>', '<summary><span class="kt-cht"></span><span class="kt-badge">${c.units.length} bài</span>${ktpChBadge(c)}</summary>'),
  ('${u.hide ? `<span class="kt-badge hid">Đang ẩn với HS</span>` : ""}</summary>', '${u.hide ? `<span class="kt-badge hid">Đang ẩn với HS</span>` : ""}${ktpBadge(u)}</summary>'),
  ('if (ud.__f) return; ud.__f = 1; ub.innerHTML = ktUnitBody(u); ktCaption(ub);', 'if (ud.__f) return; ud.__f = 1; ub.innerHTML = ktUnitBody(u); ktCaption(ub); try { setTimeout(() => ktpAttach(ub, u, c), 0); } catch (e) {}'),
  ('\n  chs.forEach((c, i) => {\n    const d = document.createElement("details"); d.className = "kt-ch";', '\n  try { if (chs.length) ktpTop(box, chs); } catch (e) {}\n  chs.forEach((c, i) => {\n    const d = document.createElement("details"); d.className = "kt-ch";'),
  ('SK.d = d && d.t && typeof d.t === "object" ? d : { t: {}, updatedAt: 0 };', 'SK.d = d && d.t && typeof d.t === "object" ? d : { t: {}, kt: {}, updatedAt: 0 };'),
  ('SK.d = { t: v.t, updatedAt: +v.updatedAt };', 'SK.d = { t: v.t, kt: v.kt && typeof v.kt === "object" ? v.kt : (SK.d.kt || {}), updatedAt: +v.updatedAt };'),
  ('t: SK.d.t, updatedAt: +SK.d.updatedAt || Date.now() });', 't: SK.d.t, kt: SK.d.kt || {}, updatedAt: +SK.d.updatedAt || Date.now() });'),
  ('function lnRender() {\n', MOD + 'function lnRender() {\n'),
]:
    if s.count(old) != 1: sys.exit("ktp: anchor %d: %s" % (s.count(old), old[:70]))
    s = s.replace(old, new)
open(P, "w", encoding="utf-8").write(s); print("ktp ok")
