# v104: bài kiểm tra dưới 3 điểm không được cộng token
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "EX_TOK_MIN" in s: sys.exit("tok3: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("tok3: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)
rep('''  if (!c.att.preview) tokEarn(10 + (g.score >= 8 ? 5 : 0), "Nộp bài kiểm tra" + (g.score >= 8 ? " (điểm cao)" : ""));''',
'''  if (!c.att.preview) { if (g.score >= EX_TOK_MIN) tokEarn(10 + (g.score >= 8 ? 5 : 0), "Nộp bài kiểm tra" + (g.score >= 8 ? " (điểm cao)" : "")); else setTimeout(() => toast(`Bài dưới ${EX_TOK_MIN} điểm nên không được cộng token. Cố gắng ở lần sau nhé!`), 1800); }''')
rep('''async function exSubmit(auto, reason) {''', '''const EX_TOK_MIN = 3; /* bài kiểm tra dưới 3 điểm không được cộng token */
async function exSubmit(auto, reason) {''')
rep("nộp bài kiểm tra +10 (điểm từ 8 trở lên +5 nữa)", "nộp bài kiểm tra từ 3 điểm trở lên +10 (từ 8 điểm +5 nữa; dưới 3 điểm không được cộng)")
open(P, "w", encoding="utf-8").write(s); print("tok3 ok")
