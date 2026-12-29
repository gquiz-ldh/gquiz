# Kiểm tra MỘT tệp sổ tay ks_<môn><lớp>.py độc lập (không đụng bản dựng chung).
# Dùng: python3 ks_check.py ks_anh7.py   → in thống kê + lỗi; ghi chk_<tên>.html/.png (ảnh tổng hợp các hình)
import sys, importlib, re, json, subprocess, xml.etree.ElementTree as ET
SUBJECTS = ["Toán", "Ngữ văn", "Tiếng Việt", "Tiếng Anh", "Khoa học tự nhiên", "Vật lí", "Hoá học", "Sinh học", "Lịch sử", "Địa lí",
            "Lịch sử và Địa lí", "Tin học", "Công nghệ", "Giáo dục công dân", "Khoa học", "Tự nhiên và Xã hội"]
fn = sys.argv[1]; mod = fn[:-3] if fn.endswith(".py") else fn
m = importlib.import_module(mod)
err = []
def E(w, msg): err.append(f"{w}: {msg}")
def dollars(w, s):
    if not isinstance(s, str): E(w, "không phải chuỗi"); return
    if s.startswith("<svg"): return
    if s.count("$") % 2: E(w, "số dấu $ lẻ: " + s[:70])
    for mm in re.finditer(r"\$([^$]*)\$", s):
        if "<b>" in mm.group(1) or "<i>" in mm.group(1): E(w, "thẻ HTML trong công thức: " + mm.group(0)[:60])
if m.SUBJ not in SUBJECTS: E("SUBJ", f"'{m.SUBJ}' không có trong danh sách môn")
if not isinstance(m.G, dict) or len(m.G) != 1: E("G", "G phải là dict đúng 1 lớp, ví dụ {'7': [...]}")
nu = nd = nv = 0; figs = []
for g, chs in m.G.items():
    if g not in [str(i) for i in range(1, 13)]: E("G", f"khoá lớp '{g}' phải là chuỗi '1'…'12'")
    if len(chs) < 4: E(g, f"chỉ có {len(chs)} chương – cần đủ chương trình cả năm")
    for ci, c in enumerate(chs):
        w = f"chương {ci+1}"
        for k in ("t", "k", "u"):
            if k not in c: E(w, f"thiếu '{k}'")
        for s in c.get("k", []): dollars(w, s)
        if not c.get("u"): E(w, "chưa có bài nào")
        for ui, u in enumerate(c.get("u", [])):
            nu += 1; wu = f"{w} bài {ui+1} «{u.get('t','')[:30]}»"
            if len(u.get("k", [])) < 2: E(wu, "lí thuyết quá ngắn (cần ≥ 2 đoạn)")
            for s in u.get("k", []): dollars(wu, s)
            f = u.get("f", "")
            if not (isinstance(f, str) and f.startswith('<svg class="kt-fig"')): E(wu, "thiếu hình minh hoạ S(...)")
            else:
                try: ET.fromstring(f)
                except Exception as ex: E(wu, f"hình SVG lỗi: {ex}")
                figs.append((u["t"], f))
            if len(u.get("d", [])) < 1: E(wu, "cần ≥ 1 dạng bài")
            for di, d in enumerate(u.get("d", [])):
                nd += 1; wd = f"{wu} dạng {di+1}"
                dollars(wd, d["t"]); dollars(wd, d["m"])
                if not d["v"]: E(wd, "chưa có ví dụ")
                for vi, v in enumerate(d["v"]):
                    nv += 1; wv = f"{wd} ví dụ {vi+1}"
                    if len(v) != 2: E(wv, "ví dụ phải là (đề, [các bước])"); continue
                    q, steps = v; dollars(wv, q)
                    if isinstance(steps, str): steps = [steps]
                    if len(steps) < 2: E(wv, "lời giải cần ≥ 2 bước")
                    for s in steps: dollars(wv, s)
                    if not steps or not steps[-1].lstrip().startswith("Vậy"): E(wv, "bước cuối phải bắt đầu bằng 'Vậy…'")
print(f"{m.SUBJ} {list(m.G)}: {len(list(m.G.values())[0])} chương, {nu} bài, {nd} dạng, {nv} ví dụ, {len(figs)} hình")
# ảnh tổng hợp các hình (nhãn công thức $..$ hiện dạng chữ thô – bình thường)
import os
head = (open("khtn_figs.html", encoding="utf-8").read().split("<body>")[0] + "<body>") if os.path.exists("khtn_figs.html") else \
    '<!doctype html><meta charset=utf-8><style>' + open("kt_fig.css", encoding="utf-8").read() + 'div{width:440px;display:inline-block;vertical-align:top;border:1px solid #ccc;margin:3px}</style><body>'

out = "chk_" + mod
open(out + ".html", "w", encoding="utf-8").write(head + "".join(f"<div><b>{t}</b>{f}</div>" for t, f in figs) + "</body></html>")
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1300,height:800}});await p.goto('file://'+process.cwd()+'/%s.html');await p.screenshot({path:'%s.png',fullPage:true});await b.close();})();" % (out, out)
r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
print("ảnh hình:", out + ".png" if r.returncode == 0 else "LỖI chụp " + r.stderr[-200:])
if err: print(f"✗ {len(err)} LỖI:"); print("\n".join(err[:60])); sys.exit(1)
print("✓ ĐẠT")
