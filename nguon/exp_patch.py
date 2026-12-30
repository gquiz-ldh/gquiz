# Xuất đề kiểm tra ra Word (.docx) và PDF
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if 'id="xpModal"' in s: sys.exit("exp: already applied")
MOD = open("exp_mod.js", encoding="utf-8").read()
HTML = '''<div class="modal" id="xpModal" hidden>
  <div class="modal-card" role="dialog" aria-modal="true" aria-labelledby="xpTitle" style="max-width:560px">
    <div class="row"><h2 id="xpTitle" style="margin:0">📄 Xuất đề ra Word / PDF</h2><span class="spacer"></span><button class="btn small" id="xpClose" type="button">Đóng</button></div>
    <p class="hint" id="xpInfo"></p>
    <div class="grid section-gap">
      <div class="field"><label class="label" for="xpSchool">Tên trường</label><input id="xpSchool" type="text" maxlength="80" placeholder="Ví dụ: Trường THCS …"></div>
      <div class="field"><label class="label" for="xpSubj">Môn</label><input id="xpSubj" type="text" maxlength="40"></div>
      <div class="field"><label class="label" for="xpGrade">Lớp</label><input id="xpGrade" type="text" maxlength="10"></div>
      <div class="field"><label class="label" for="xpCodes">Số mã đề</label><select id="xpCodes"><option value="1">1 mã đề</option><option value="2">2 mã đề</option><option value="3">3 mã đề</option><option value="4" selected>4 mã đề</option><option value="6">6 mã đề</option><option value="8">8 mã đề</option></select></div>
    </div>
    <div class="section-gap" style="display:grid;gap:6px">
      <label><input type="checkbox" id="xpShuffle" checked> Trộn thứ tự câu và phương án A–D ở các mã đề (mã 101 giữ nguyên thứ tự gốc)</label>
      <label><input type="checkbox" id="xpKey" checked> Kèm đáp án và hướng dẫn chấm (in ở cuối tệp)</label>
      <label><input type="checkbox" id="xpExplain"> Kèm lời giải chi tiết</label>
      <label><input type="checkbox" id="xpLines"> Chừa dòng kẻ để học sinh làm phần tự luận</label>
    </div>
    <div class="row section-gap"><button class="btn primary" id="xpWord" type="button">Tải Word (.docx)</button><button class="btn" id="xpPdf" type="button">Tải PDF</button></div>
    <p class="hint" id="xpMsg" aria-live="polite"></p>
  </div>
</div>
'''
for old, new in [
  ('<div class="modal" id="subjModal" hidden>', HTML + '<div class="modal" id="subjModal" hidden>'),
  ('      btn("Làm thử", "", () => exStart(e, true));\n', '      btn("Làm thử", "", () => exStart(e, true));\n      btn("Xuất Word/PDF", "", () => exExportOpen(e));\n'),
  ('/* ---------- Giáo viên: tạo / sửa đề ---------- */\n', MOD + '/* ---------- Giáo viên: tạo / sửa đề ---------- */\n'),
]:
    if s.count(old) != 1: sys.exit("exp: anchor %d: %s" % (s.count(old), old[:60]))
    s = s.replace(old, new)
open(P, "w", encoding="utf-8").write(s); print("exp ok")
