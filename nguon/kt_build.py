import sys
# Gom nội dung sổ tay → kt_mod.js (dữ liệu tĩnh) + kt_preview.html để xem thử
import json, sys, importlib
data = {}
import re
def fix(x):  # trong công thức, < và > phải thành \lt \gt để không bị hiểu là thẻ HTML
    return re.sub(r"\$[^$]+\$", lambda m: m.group(0).replace("<", "\\lt ").replace(">", "\\gt "), x)
for mod, grades in [("kt67", ["6", "7"]), ("kt89", ["8", "9"]), ("kt1012", ["10", "11", "12"])]:
    try: m = importlib.import_module(mod)
    except ModuleNotFoundError: continue
    for g in grades:
        if hasattr(m, "G" + g): data[g] = [{"t": t, "k": [fix(x) for x in k], "f": fg} for (t, k, fg) in getattr(m, "G" + g)]
def fixall(o):
    if isinstance(o, str): return o if o.startswith("<svg") else fix(o)
    if isinstance(o, list): return [fixall(x) for x in o]
    if isinstance(o, dict): return {k: (v if k == "f" else fixall(v)) for k, v in o.items()}
    return o
for g in list(data):
    try: um = importlib.import_module("ku" + g)
    except ModuleNotFoundError: continue
    UU = getattr(um, "U" + g)
    try: SOL = getattr(importlib.import_module("sol" + g), "S" + g)
    except ModuleNotFoundError: SOL = {}
    used = set(); miss = 0
    for ci, us in UU.items():
        for ui, u in enumerate(us):
            for di, d in enumerate(u["d"]):
                for vi, v in enumerate(d["v"]):
                    k = "%d.%d.%d.%d" % (ci, ui, di, vi)
                    if k in SOL: v[1] = SOL[k]; used.add(k)
                    else: miss += 1
    bad = set(SOL) - used
    if bad: sys.exit("sol%s: unknown keys %s" % (g, sorted(bad)))
    print("sol", g, "steps", len(used), "missing", miss)
    for i, us in UU.items(): data[g][i]["u"] = fixall(us)
print("units", {g: sum(len(c.get("u", [])) for c in v) for g, v in data.items()})
import subprocess, glob
ALL = {"Toán": data}
import os, re as _re
_MAXG = int(os.environ.get("KT_MAXG", "12"))  # KT_MAXG=10: bỏ qua sổ tay lớp 11–12 đang viết dở
for fn in sorted(f for f in glob.glob("ks_*.py") if f != "ks_check.py" and int(_re.search(r"(\d+)\.py$", f).group(1)) <= _MAXG):  # sổ tay các môn khác: SUBJ = "tên môn"; G = {"lớp": [chương {t,k,f,u}]}
    m = importlib.import_module(fn[:-3]); sj = m.SUBJ
    for g, chs in m.G.items():
        ALL.setdefault(sj, {})[g] = fixall(chs)
        print("subj", sj, g, "chapters", len(chs), "units", sum(len(c.get("u", [])) for c in chs))
json.dump(ALL, open("kt_raw.json", "w", encoding="utf-8"), ensure_ascii=False)
subprocess.run(["node", "kt_tex.js"], check=True)
_d = json.load(open("kt_done.json", encoding="utf-8")); ALLD = _d["data"]; data = ALLD["Toán"]
js = "const KT_ALL = " + json.dumps(ALLD, ensure_ascii=False).replace("</", "<\\/") + ";\nconst KT_TOAN = KT_ALL[\"Toán\"];\nconst KT_DEFS = " + json.dumps(_d["defs"]).replace("</", "<\\/") + ";\n"
open("kt_mod.js", "w", encoding="utf-8").write(js)
print("kt_mod.js", len(js), {g: len(v) for g, v in data.items()})
CSS = open("kt_css.css", encoding="utf-8").read() if len(sys.argv) > 1 else ""
html = """<!doctype html><meta charset=utf-8><style>h4{color:var(--accent);margin:14px 0 4px}.pu{border-top:1px dashed #ccc;margin-top:10px}body{font:15px Nunito,sans-serif;max-width:860px;margin:auto;--ink:#2a2350;--accent:#d62839;--accent-soft:#ffe8ea;--muted:#6d6890;--card:#fff;--line:#ece6f7;--xg:#1f7a45;color:var(--ink)}%s</style>
<script>window.MathJax={tex:{inlineMath:[['$','$']]},svg:{fontCache:'global'}}</script><script src="libs/mj/package/es5/tex-mml-svg.js"></script><div id=o></div><script>%s
document.body.insertAdjacentHTML('afterbegin','<div style="position:absolute;width:0;height:0;overflow:hidden">'+KT_DEFS+'</div>');const o=document.getElementById('o');const only=location.hash.slice(1);for(const g in KT_TOAN){if(only&&only!==g)continue;KT_TOAN[g].forEach((c,i)=>{const d=document.createElement('div');d.className='kt-ch';d.id='g'+g+'c'+i;d.innerHTML='<h3>Lớp '+g+' · '+c.t+'</h3><div class=kt-body><ul>'+c.k.map(x=>'<li>'+x+'</li>').join('')+'</ul><div class=kt-figbox>'+c.f+'</div></div>'+(c.u||[]).map((u,j)=>'<div class=pu id=g'+g+'c'+i+'u'+j+'><h4>Bài '+(j+1)+'. '+u.t+'</h4><div class=kt-body><ul>'+u.k.map(x=>'<li>'+x+'</li>').join('')+'</ul><div class=kt-figbox>'+u.f+'</div></div>'+u.d.map((x,k)=>'<p><b>Dạng '+(k+1)+'. '+x.t+'</b><br><i>Phương pháp:</i> '+x.m+'</p>'+x.v.map(p=>'<p>Ví dụ: '+p[0]+'<br><b>Giải.</b> '+p[1]+'</p>').join('')).join('')+'</div>').join('');o.appendChild(d)})}</script>""" % (open("kt_fig.css", encoding="utf-8").read(), js)
open("kt_preview.html", "w", encoding="utf-8").write(html)
