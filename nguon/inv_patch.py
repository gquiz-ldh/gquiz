# v86: mã QR cài ứng dụng của giáo viên kèm mã giáo viên → học sinh cài xong tự vào lớp
import sys
P = "math-quiz.html"
s = open(P, encoding="utf-8").read()

def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt:
        sys.exit("inv_patch: expected %d got %d for: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

# 1) nút "Mã QR cài ứng dụng" ngay ở khung mời học sinh (chỉ bản cài được)
rep('<button class="btn small" id="inviteQrSave">Tải mã QR</button></div>',
    '<button class="btn small" id="inviteQrSave">Tải mã QR</button><button class="btn small" id="inviteInstQr" type="button" hidden>📲 QR cài ứng dụng</button></div>')

# 2) nhận mã từ #dangky=…, #caidat=…, #lop=… (lop = start_url của app trên iPhone)
rep('function grabInvite() { const m = location.hash.match(/^#dangky=([A-Za-z0-9]{4,12})$/); if (m) { try { localStorage.setItem("gquiz-join", m[1].toUpperCase()); } catch (e) {} if (auth.id && auth.role !== "guest" && typeof joinPending === "function") setTimeout(joinPending, 0); } }',
    'function joinedCodes() { try { return JSON.parse(localStorage.getItem("gquiz-joined") || "[]"); } catch (e) { return []; } }\n'
    'function grabInvite() {\n'
    '  const m = location.hash.match(/^#(dangky|caidat|lop)=([A-Za-z0-9]{4,12})$/); if (!m) return;\n'
    '  const code = m[2].toUpperCase();\n'
    '  if (m[1] === "lop") { history.replaceState(null, "", location.pathname + location.search); if (joinedCodes().includes(code)) return; }\n'
    '  try { localStorage.setItem("gquiz-join", code); } catch (e) {}\n'
    '  if (auth.id && auth.role !== "guest" && typeof joinPending === "function") setTimeout(joinPending, 0);\n'
    '}')

rep('const QR_HASH = /^(vao=\\d{6}|bom=\\d{5}|dua=\\d{5}|sung=\\d{5}|dangky(=[A-Za-z0-9]{4,12})?|dangnhap(=[A-Za-z0-9]{4,12})?|caidat)$/;',
    'const QR_HASH = /^(vao=\\d{6}|bom=\\d{5}|dua=\\d{5}|sung=\\d{5}|dangky(=[A-Za-z0-9]{4,12})?|dangnhap(=[A-Za-z0-9]{4,12})?|caidat(=[A-Za-z0-9]{4,12})?)$/;')
# quét mã cài đặt ngay trong app: nhận mã lớp (nếu có) rồi mới hiện hướng dẫn cài
rep('  if (h === "caidat") { if (typeof instSheet === "function" && window.GQUIZ_PWA) instSheet(); else toast("Mở mã này bằng camera điện thoại để cài GQUIZ."); return true; }',
    '  if (/^caidat/.test(h)) {\n'
    '    const cm = h.match(/^caidat=([A-Za-z0-9]{4,12})$/);\n'
    '    if (cm) { try { localStorage.setItem("gquiz-join", cm[1].toUpperCase()); } catch (e) {} if (signed && typeof joinPending === "function") joinPending(); else toast("Đã nhớ mã lớp — đăng nhập xong GQUIZ sẽ đưa em vào lớp."); }\n'
    '    if (typeof instSheet === "function" && window.GQUIZ_PWA && !instStandalone()) instSheet(); else if (!cm) toast("Mở mã này bằng camera điện thoại để cài GQUIZ.");\n'
    '    return true;\n'
    '  }')

# 3) joinPending: nhớ các mã đã dùng (để start_url #lop=… không báo lại mỗi lần mở app)
rep('  if (isTeacher()) return;\n  try { const lbl = await joinCode(code); toast("Đã tham gia lớp của " + lbl); } catch (e) { toast(e?.message || "Không tham gia được lớp"); }',
    '  if (isTeacher()) return;\n'
    '  const mark = () => { try { const a = joinedCodes().filter((x) => x !== code); a.push(code); localStorage.setItem("gquiz-joined", JSON.stringify(a.slice(-20))); } catch (e) {} };\n'
    '  try { const lbl = await joinCode(code); mark(); toast("🎉 Em đã được vào lớp của " + lbl); } catch (e) { if (/Không tìm thấy|chính bạn/.test(e?.message || "")) mark(); toast(e?.message || "Không tham gia được lớp"); }')

# 4) đường dẫn cài đặt kèm mã giáo viên
rep('const INSTALL_URL = APP_URL + "#caidat";',
    'const INSTALL_URL = APP_URL + "#caidat";\n'
    '// giáo viên đã có mã lớp → mã QR cài đặt kèm mã, học sinh cài xong tự vào lớp\n'
    'const instUrl = () => (typeof myCode !== "undefined" && myCode && isTeacher() ? INSTALL_URL + "=" + myCode.id : INSTALL_URL);\n'
    'function instCode() { const m = location.hash.match(/^#caidat=([A-Za-z0-9]{4,12})$/); if (m) return m[1].toUpperCase(); try { return localStorage.getItem("gquiz-join") || ""; } catch (e) { return ""; } }\n'
    '/* iPhone/iPad: app trên màn hình chính có bộ nhớ riêng, không thấy mã đã lưu trong Safari →\n'
    '   đổi manifest để app mở lần đầu với #lop=MÃ (Android dùng chung bộ nhớ nên không cần) */\n'
    'function instIOSManifest(code) {\n'
    '  if (!code || !instIOS || !window.GQUIZ_PWA) return;\n'
    '  const link = document.querySelector(\'link[rel="manifest"]\'); if (!link || link.dataset.code === code) return;\n'
    '  fetch(link.dataset.orig || link.href).then((r) => r.json()).then((m) => {\n'
    '    const base = new URL(link.dataset.orig || link.href, location.href), abs = (u) => new URL(u, base).href;\n'
    '    m.id = abs(m.id || "./"); m.scope = abs(m.scope || "./"); m.start_url = abs(m.start_url || "./").split("#")[0] + "#lop=" + code;\n'
    '    (m.icons || []).forEach((i) => { i.src = abs(i.src); });\n'
    '    if (!link.dataset.orig) link.dataset.orig = base.href;\n'
    '    link.href = URL.createObjectURL(new Blob([JSON.stringify(m)], { type: "application/manifest+json" })); link.dataset.code = code;\n'
    '  }).catch(() => {});\n'
    '}')
rep('navigator.clipboard.writeText(INSTALL_URL); toast("Đã sao chép — dán vào Chrome/Safari để mở."); } catch (e) { prompt("Sao chép đường dẫn này:", INSTALL_URL); }',
    'navigator.clipboard.writeText(INSTALL_URL + (instCode() ? "=" + instCode() : "")); toast("Đã sao chép — dán vào Chrome/Safari để mở."); } catch (e) { prompt("Sao chép đường dẫn này:", INSTALL_URL + (instCode() ? "=" + instCode() : "")); }')
rep('href="intent://${location.host}${location.pathname}#caidat#Intent;',
    'href="intent://${location.host}${location.pathname}#caidat${instCode() ? "=" + instCode() : ""}#Intent;')
# nhắc học sinh trong bảng cài đặt
rep('function instSheet() {\n  if (instStandalone()) { toast("GQUIZ đã được cài và đang chạy như ứng dụng."); return; }\n  const head = `<b class="inst-t">📲 Cài GQUIZ vào ${instPhone ? "điện thoại" : "máy"}</b>`;',
    'function instSheet() {\n  if (instStandalone()) { toast("GQUIZ đã được cài và đang chạy như ứng dụng."); return; }\n'
    '  const icode = instCode(); instIOSManifest(icode);\n'
    '  const head = `<b class="inst-t">📲 Cài GQUIZ vào ${instPhone ? "điện thoại" : "máy"}</b>` + (icode ? `<p class="inst-p">🏫 Mã lớp <b>${esc(icode)}</b> của thầy/cô đã được ghi nhớ — cài xong, em <b>đăng ký hoặc đăng nhập</b> là tự vào lớp.</p>` : "");')
# mã QR to cho giáo viên
rep('function instQr() {\n  instOpen(`<div class="label">Cài GQUIZ trên điện thoại</div><img alt="Mã QR cài GQUIZ"><b class="inst-t">Quét mã bằng camera điện thoại</b>\n    <p class="inst-p">Mở camera (hoặc Zalo → Quét mã QR), hướng vào mã này rồi bấm vào đường dẫn hiện ra. Trang GQUIZ sẽ mở và hướng dẫn cài ngay.</p>',
    'function instQr() {\n  const url = instUrl(), withCode = url !== INSTALL_URL;\n'
    '  instOpen(`<div class="label">Cài GQUIZ trên điện thoại</div><img alt="Mã QR cài GQUIZ"><b class="inst-t">Quét mã bằng camera điện thoại</b>\n'
    '    <p class="inst-p">Mở camera (hoặc Zalo → Quét mã QR), hướng vào mã này rồi bấm vào đường dẫn hiện ra. Trang GQUIZ sẽ mở và hướng dẫn cài ngay.</p>\n'
    '    ${withCode ? `<p class="inst-p">🏫 Mã này kèm <b>mã lớp ${esc(myCode.id)}</b>: học sinh cài xong, đăng ký hoặc đăng nhập là <b>tự vào lớp của thầy/cô</b>.</p>` : ""}')
rep('    w.querySelector(".inst-url").textContent = INSTALL_URL;\n    roomQrData(INSTALL_URL).then(',
    '    w.querySelector(".inst-url").textContent = url;\n    roomQrData(url).then(')
# mở từ mã QR cài đặt (có hoặc không kèm mã)
rep('    if (location.hash !== "#caidat") return;\n',
    '    if (!/^#caidat(=[A-Za-z0-9]{4,12})?$/.test(location.hash)) return;\n'
    '    const gc = instCode();\n')
rep('    if (standalone) { toast("GQUIZ đã được cài trên máy này."); return; }\n    setTimeout(instSheet, 300);',
    '    if (standalone) { if (!gc) toast("GQUIZ đã được cài trên máy này."); return; }\n'
    '    instIOSManifest(gc); setTimeout(instSheet, 300);')
# nút ở khung mời
rep('  btn.addEventListener("click", () => { if (instPhone) instSheet(); else instQr(); });',
    '  btn.addEventListener("click", () => { if (instPhone && !isTeacher()) instSheet(); else instQr(); });\n'
    '  const ib = $("inviteInstQr"); if (ib) { ib.hidden = false; ib.addEventListener("click", () => instQr()); }')

# nhãn trò Đua thú trong danh sách lớp (trước hiện "undefined")
rep('race: "Đua xe: ", moba: "Phá trụ: ",', 'race: "Đua xe: ", zoo: "Đua thú: ", moba: "Phá trụ: ",')

open(P, "w", encoding="utf-8").write(s)
print("inv_patch ok")
