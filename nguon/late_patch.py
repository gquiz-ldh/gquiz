# v95: vào phòng khi trận đang diễn ra
# - Phòng chơi cùng bạn bè (racer: Truy tìm báu vật, Đua xe, Đua thú, Kéo co, Cướp ngân hàng…): vào giữa ván, đếm ngược 3 giây rồi chơi ngay
# - Thi đấu trực tiếp (live): đã vào được giữa trận; đổi lời nhắn cho người vào muộn
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "R_LATE_MS" in s: sys.exit("late: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("late: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

# 1) không chặn khi phòng đang chơi
rep('''  if (d.status === "play" && !isTeacher()) { if (!quiet) toast("Phòng đang chơi, chờ ván sau nhé"); return false; }\n''', '')
# 2) vào giữa ván: chạy ván hiện tại ngay
rep('''  RR = { code, host, watch, room, players: watch ? new Map() : new Map([[auth.id, me]]), unsubs: [], hb: null, ranRun: room.status === "play" ? room.run : (room.run || 0), sendT: null, last: "" };''',
    '''  const late = !host && !watch && room.status === "play";
  RR = { code, host, watch, room, players: watch ? new Map() : new Map([[auth.id, me]]), unsubs: [], hb: null, ranRun: room.status === "play" ? room.run : (room.run || 0), sendT: null, last: "", late };''')
rep('''  rRoomUi();
  if (watch && room.status === "play") rSpecStart();''', '''  if (late) { toast("Phòng đang chơi: bạn vào giữa ván"); rCountdown(); return; }
  rRoomUi();
  if (watch && room.status === "play") rSpecStart();''')
# 3) đếm ngược: người vào muộn đếm 3 giây từ lúc vào
rep('''function rCountdown() {
  const r = RR.room, rr = RR, game = rGame(r);''', '''const R_LATE_MS = 3200;
function rCountdown() {
  const r = RR.room, rr = RR, game = rGame(r);
  const late = !!RR.late || (r.startAt || 0) < Date.now() - 500, at = late ? Date.now() + R_LATE_MS : r.startAt; RR.late = false;''')
rep('''<h2>${game === "race" ? "Chuẩn bị xuất phát!" : "Chuẩn bị!"}</h2>${tm}''', '''<h2>${late ? "Vào giữa ván!" : game === "race" ? "Chuẩn bị xuất phát!" : "Chuẩn bị!"}</h2>${late ? `<div class="hint">Các bạn đang chơi, bạn vào ngay sau khi đếm ngược.</div>` : ""}${tm}''')
rep('''    const left = r.startAt - Date.now();
    if (left <= 0) { RR.counting = false; rLaunch(); return; }
    const el = $("rCount");''', '''    const left = at - Date.now();
    if (left <= 0) { RR.counting = false; rLaunch(); return; }
    const el = $("rCount");''')
# 4) chia đội cho cả người vào giữa ván
rep('''    if (rIsTeam(r) && r.status === "lobby") {
      const teams = { ...(r.teams || {}) }; let changed = false;''', '''    if (rIsTeam(r) && r.status !== "closed") {
      const teams = { ...(r.teams || {}) }; let changed = false;''')
# 5) Thi đấu trực tiếp: lời nhắn khi vào muộn
rep('''  } else if (d.status === "play" && !LP.final) {
    w.innerHTML = `${head}<h2>Chuẩn bị!</h2><div class="lw-count" id="lwCount">3</div><div class="lw-sub">Trận đấu sắp bắt đầu…</div>`;''',
    '''  } else if (d.status === "play" && !LP.final) {
    const late = (d.startAt || 0) < Date.now() - 1000;
    w.innerHTML = late ? `${head}<h2>Vào giữa trận!</h2><div class="lw-count" id="lwCount">3</div><div class="lw-sub">Trận đấu đang diễn ra. Em vào chơi ngay, thời gian còn lại tính chung với cả lớp.</div>` : `${head}<h2>Chuẩn bị!</h2><div class="lw-count" id="lwCount">3</div><div class="lw-sub">Trận đấu sắp bắt đầu…</div>`;''')
# đếm ngược 3 giây cho người vào muộn (trước đây vào ngay sau 1 giây)
rep('''  const startIn = Math.max(0, Math.min(5000, LP.doc.startAt - Date.now()));''', '''  const startIn = LP.doc.startAt < Date.now() - 1000 ? 3000 : Math.max(0, Math.min(5000, LP.doc.startAt - Date.now()));''')
open(P, "w", encoding="utf-8").write(s); print("late ok")
