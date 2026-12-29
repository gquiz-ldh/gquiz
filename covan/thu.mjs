// Chạy thử GQUIZ trong Chrome thật, NGẮT MẠNG (không đụng tới dữ liệu học sinh), so với bản đang dùng.
import fs from "node:fs"; import http from "node:http"; import os from "node:os"; import path from "node:path"; import { spawn } from "node:child_process";
const ngu = (ms) => new Promise((r) => setTimeout(r, ms));
const MAN = ["game", "fun", "exam", "rank", "play", "learn"];

export async function chay(html, { kiem = "", anh = "" } = {}) {
  const sv = http.createServer((q, s) => { if (q.url.split("?")[0] === "/") { s.setHeader("content-type", "text/html; charset=utf-8"); s.end(html); } else { s.statusCode = 404; s.end(); } });
  await new Promise((r) => sv.listen(0, "127.0.0.1", r));
  const tm = fs.mkdtempSync(path.join(os.tmpdir(), "covan-"));
  // môi trường sạch: mã do AI viết không nhìn thấy khoá nào
  const cr = spawn(process.env.CHROME || "google-chrome", ["--headless=new", "--remote-debugging-port=0", "--user-data-dir=" + tm, "--window-size=390,844", "--no-first-run", "--disable-background-networking", "--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1", "--enable-unsafe-swiftshader", ...(process.getuid?.() === 0 ? ["--no-sandbox"] : []), "about:blank"], { env: { PATH: process.env.PATH, HOME: tm }, stdio: "ignore" });
  const loi = []; let ws;
  try {
    let cong = ""; for (let i = 0; i < 100 && !cong; i++) { await ngu(200); try { cong = fs.readFileSync(path.join(tm, "DevToolsActivePort"), "utf8").split("\n")[0]; } catch (e) {} }
    if (!cong) throw new Error("Không mở được Chrome");
    const tab = (await (await fetch(`http://127.0.0.1:${cong}/json/list`)).json()).find((t) => t.type === "page");
    ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
    let n = 0; const doi = new Map();
    ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id) { doi.get(d.id)?.(d); doi.delete(d.id); } else if (d.method === "Runtime.exceptionThrown") { const x = d.params.exceptionDetails; loi.push(String(x.exception?.description || x.exception?.value || x.text).split("\n").slice(0, 2).join(" ").replace(/http:\/\/127\.0\.0\.1:\d+\//g, "").slice(0, 300)); } };
    const goi = (method, params = {}) => new Promise((r, j) => { const id = ++n, h = setTimeout(() => { doi.delete(id); j(new Error("Trang bị treo ở " + method)); }, 30000); doi.set(id, (d) => { clearTimeout(h); r(d.result || {}); }); ws.send(JSON.stringify({ id, method, params })); });
    const js = async (expression) => { const r = await goi("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) throw new Error((r.exceptionDetails.exception?.description || r.exceptionDetails.text || "lỗi").split("\n")[0].slice(0, 300)); return r.result?.value; };
    await goi("Runtime.enable"); await goi("Page.enable");
    await goi("Page.navigate", { url: `http://127.0.0.1:${sv.address().port}/` });
    let san = false; for (let i = 0; i < 40 && !san; i++) { await ngu(500); san = await js("!!window.__quiz && document.readyState !== 'loading'"); }
    if (!san) return { loi: [...loi, "Trang không khởi động được"], trong: MAN, kiem: null };
    await ngu(1500);
    await js("(()=>{const g=document.getElementById('guestBtn'); if(g) g.click();})()"); await ngu(1500);
    // đóng các hộp chào nếu có, chọn môn đầu tiên
    await js("document.querySelectorAll('.modal:not([hidden])').forEach(m=>{const b=m.querySelector('[data-subj],[data-s]'); if(b) b.click(); else m.hidden=true;})"); await ngu(600);
    const trong = [];
    for (const v of MAN) {
      await js(`location.hash=${JSON.stringify(v)}`); await ngu(500);
      const cao = await js(`(()=>{const e=document.getElementById('view-${v}'); return e&&!e.hidden?e.getBoundingClientRect().height:0})()`);
      if (!(cao > 40)) trong.push(v);
      if (anh) { const s = await goi("Page.captureScreenshot", { format: "png" }); if (s.data) fs.writeFileSync(path.join(anh, v + ".png"), Buffer.from(s.data, "base64")); }
    }
    let kq = null;
    if (kiem) { try { const v = await js(`(async()=>{${kiem}\n})()`); kq = v === true ? true : `KIEM_TRA trả về ${JSON.stringify(v) ?? "undefined"} thay vì true, không rõ điều kiện nào sai. Có thể chính KIEM_TRA viết sai: hãy viết lại đơn giản hơn, mỗi điều kiện sai thì throw new Error nói rõ.`; } catch (e) { kq = e.message; } }
    return { loi, trong, kiem: kq };
  } finally { try { ws?.close(); } catch (e) {} cr.kill("SIGKILL"); sv.close(); sv.closeAllConnections?.(); await ngu(300); fs.rmSync(tm, { recursive: true, force: true, maxRetries: 5 }); }
}
// So hai bản: chỉ tính lỗi MỚI phát sinh
export async function soSanh(cu, moi, kiem, anh) {
  const a = await chay(cu), b = await chay(moi, { kiem, anh });
  const co = new Set(a.loi), them = [...new Set(b.loi.filter((x) => !co.has(x)))], trong = b.trong.filter((v) => !a.trong.includes(v));
  const kq = [...them.map((x) => "Lỗi mới khi chạy: " + x), ...trong.map((v) => `Màn hình “${v}” không hiện nữa`)];
  if (kiem && b.kiem !== true) kq.push("Phép thử tính năng không đạt: " + b.kiem);
  return kq;
}
