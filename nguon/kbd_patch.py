import sys, pathlib
SP = pathlib.Path(__file__).parent
F = SP / "math-quiz.html"
s = F.read_text()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f"COUNT {n} != {count}: " + old[:90])
    s = s.replace(old, new)
# câu trả lời ngắn: bàn phím chữ đầy đủ (gõ được ; ( ) / - chữ), nút 🔢 để chuyển nhanh sang bàn phím số
rep('.short-in { border-radius: 16px !important; }', '.short-in { border-radius: 16px !important; }\n.kbd-tg { flex: 0 0 auto; min-width: 46px; padding: 8px 10px; border: 1.5px solid var(--line); border-radius: 14px; background: var(--card); color: var(--ink); font: 700 15px var(--f-display); cursor: pointer; }\n.kbd-tg[aria-pressed="true"] { border-color: var(--accent); background: var(--accent-soft); }\n.kbd-tg:disabled { opacity: .5; }')
rep('inp.setAttribute("aria-label", "Đáp án"); inp.inputMode = "decimal";', 'inp.setAttribute("aria-label", "Đáp án"); shortKbdInit(inp);')
rep('    inp.addEventListener("input", () => { if (/[a-zà-ỹ]/i.test(inp.value)) inp.inputMode = "text"; });\n', '')
rep('    wrap.append(inp, sub); host.appendChild(wrap);', '    const kb = shortKbd(inp); wrap.append(inp, kb, sub); host.appendChild(wrap);')
rep('inp.disabled = true; sub.disabled = true; wrap.classList.add(ok ? "ok" : "no");', 'inp.disabled = true; sub.disabled = true; kb.disabled = true; wrap.classList.add(ok ? "ok" : "no");')
rep('inp.setAttribute("aria-label", "Đáp án câu " + (i + 1));', 'inp.setAttribute("aria-label", "Đáp án câu " + (i + 1)); shortKbdInit(inp);')
rep('const w = document.createElement("div"); w.className = "short-wrap"; w.appendChild(inp); card.appendChild(w);', 'const w = document.createElement("div"); w.className = "short-wrap"; w.append(inp, shortKbd(inp)); card.appendChild(w);')
rep('function answerUI(', '''function shortKbdInit(inp) { inp.inputMode = "text"; inp.setAttribute("autocapitalize", "off"); inp.setAttribute("autocorrect", "off"); inp.spellcheck = false; inp.setAttribute("enterkeyhint", "done"); }
// nút chuyển bàn phím: mặc định bàn phím chữ (gõ được dấu ; ngoặc, phân số, chữ); bấm 🔢 để dùng bàn phím số, bấm lại để về bàn phím chữ
function shortKbd(inp) {
  const b = document.createElement("button"); b.type = "button"; b.className = "kbd-tg"; b.textContent = "🔢"; b.title = "Chuyển sang bàn phím số"; b.setAttribute("aria-label", "Chuyển bàn phím số hoặc bàn phím chữ"); b.setAttribute("aria-pressed", "false");
  b.addEventListener("pointerdown", (e) => e.preventDefault());   // giữ ô nhập đang mở bàn phím
  b.onclick = () => { const num = inp.inputMode !== "decimal"; inp.inputMode = num ? "decimal" : "text"; b.textContent = num ? "ABC" : "🔢"; b.title = num ? "Chuyển sang bàn phím chữ" : "Chuyển sang bàn phím số"; b.setAttribute("aria-pressed", String(num)); inp.blur(); setTimeout(() => inp.focus({ preventScroll: true }), 30); };
  return b;
}
function answerUI(''')
F.write_text(s)
print("kbd_patch ok")
