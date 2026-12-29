// Khi thầy bình luận “duyệt” hoặc “sửa: …”: AI viết bản sửa → kiểm tra an toàn → chạy thử → ghi ra tệp cho bước mở bản xem trước.
import fs from "node:fs"; import os from "node:os"; import path from "node:path"; import crypto from "node:crypto"; import { execFileSync } from "node:child_process";
import { env, REPO, NHAN, gh, binhLuan, datNhan, coQuyen, hoiAI, docJson, banDo, mucLuc } from "./lib.mjs";
import { soSanh } from "./thu.mjs";

export function docLenh(s) {
  const t = String(s || "").normalize("NFC").trim(), d = t.toLowerCase();
  if (/^(duyệt|duyet|đồng ý|dong y|ok)[.! ]*$/.test(d)) return { l: "duyet" };
  if (/^(bỏ|bo|không|khong)[.! ]*$/.test(d)) return { l: "bo" };
  const m = /^(?:sửa|sua)\s*:\s*([\s\S]+)/i.exec(t); return m ? { l: "sua", y: m[1].trim().slice(0, 2000) } : null;
}

/* ---- Vùng cấm: cấu hình Firebase, tài khoản, mật khẩu, token ---- */
const CAM = /token|accounts|tài khoản|mật khẩu|password|firebase build|roster|quản trị|offline classroom|đăng nhập|lì xì|claude\.ai/i;
export function vungCam(html) { const { L, ds } = banDo(html); return ds.filter((x) => CAM.test(x.goc) || x.goc === "đầu trang" || (x.goc.startsWith("bắt đầu <script") && x.a < 60)); }
const chuVungCam = (html) => { const { L } = banDo(html); return vungCam(html).map((x) => L.slice(x.a, x.b).join("\n")).join("\n\u0000"); };
const NGUY_HIEM = [
  [/\b(?:fetch|eval|importScripts)\s*\(|new\s+Function|XMLHttpRequest|WebSocket|sendBeacon|EventSource/, "gọi mạng hoặc chạy mã lạ"],
  [/<script|<iframe|<object|<embed|javascript:/i, "nhúng mã ngoài"],
  [/https?:\/\/(?!www\.w3\.org\/)/i, "thêm liên kết ra ngoài"],
  [/document\.cookie|GQUIZ_FB_CONFIG|gqFb|firebase\s*\.|\btokSpend|\btokEarn|wallets?\//, "đụng tới đăng nhập hoặc token"],
  [/\bdb\s*\.|\bcol\s*\.|scoreCol|writeMany\s*\(|\.collection\s*\(|localStorage\.clear/, "ghi hoặc xoá dữ liệu chung"],
];
export function kiemAnToan(cu, moi) {
  const loi = [], dem = new Map(); for (const s of cu.split("\n")) dem.set(s, (dem.get(s) || 0) + 1);
  const them = moi.split("\n").filter((s) => { const n = dem.get(s) || 0; if (n) { dem.set(s, n - 1); return false; } return true; });
  const mat = [...dem.values()].reduce((a, b) => a + b, 0);
  if (chuVungCam(cu) !== chuVungCam(moi)) loi.push("Bản sửa đụng vào vùng cấm (cấu hình, tài khoản, mật khẩu, token).");
  for (const s of them) for (const [re, ten] of NGUY_HIEM) if (re.test(s)) loi.push(`Dòng mới có ${ten}: ${s.trim().slice(0, 120)}`);
  if (them.length > 500) loi.push(`Bản sửa quá lớn (${them.length} dòng mới).`);
  if (mat > 200) loi.push(`Bản sửa xoá hoặc thay quá nhiều (${mat} dòng).`);
  if (!them.length && !mat) loi.push("Bản sửa không thay đổi gì.");
  return { loi: [...new Set(loi)], them: them.length, mat };
}
export function cuPhap(html) {
  const tm = fs.mkdtempSync(path.join(os.tmpdir(), "cp-")), loi = [];
  try { [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].forEach((m, i) => { const f = path.join(tm, i + ".js"); fs.writeFileSync(f, m[1]); try { execFileSync(process.execPath, ["--check", f], { stdio: "pipe" }); } catch (e) { loi.push("Sai cú pháp: " + String(e.stderr).replaceAll(f, "").split("\n").filter(Boolean).slice(0, 4).join(" ").slice(0, 400)); } }); }
  finally { fs.rmSync(tm, { recursive: true, force: true }); }
  return loi;
}
export function apDung(html, tra) {
  const loi = []; let n = 0;
  for (const m of tra.matchAll(/^<<<<<<< TIM[ \t]*\r?\n([\s\S]*?)\r?\n=======[ \t]*\r?\n([\s\S]*?)\r?\n?^>>>>>>> HET/gm)) {
    n++; const k = html.split(m[1]).length - 1;
    if (!m[1].trim()) loi.push(`Khối ${n}: phần TIM trống.`);
    else if (k !== 1) loi.push(`Khối ${n}: đoạn TIM ${k ? `xuất hiện ${k} lần, hãy lấy thêm dòng cho duy nhất` : "không có trong mã, phải chép đúng từng ký tự"}: ${m[1].slice(0, 100)}`);
    else html = html.replace(m[1], () => m[2]);
  }
  if (!n) loi.push("Không có khối sửa nào đúng mẫu.");
  return { html, loi };
}
const phan = (t, a) => { const m = new RegExp(`<${a}>([\\s\\S]*?)</${a}>`).exec(t); return m ? m[1].trim().replace(/^```\w*\n?|```$/g, "").trim() : ""; };

export async function vietBanSua(goc, yeuCau, thu = soSanh) {
  const { L, ds } = banDo(goc), cam = new Set(vungCam(goc).map((x) => x.id));
  const chon = docJson(await hoiAI(`Bạn sửa ứng dụng GQUIZ (một tệp index.html, JavaScript thuần, giao diện tiếng Việt).
YÊU CẦU:\n${yeuCau}\n
MỤC LỤC MÃ NGUỒN (số trong ngoặc vuông là mã mục):\n${mucLuc(ds.filter((x) => !cam.has(x.id)))}\n
Chọn tối đa 10 mục cần đọc để làm yêu cầu, gồm cả phần HTML, CSS liên quan. Trả lời JSON {"muc":[số,…],"lam_duoc":true,"ly_do":""}. Nếu bắt buộc phải thêm bộ dữ liệu Firestore, đổi đăng nhập, token hoặc máy chủ thì lam_duoc=false và nêu ly_do bằng tiếng Việt dễ hiểu.`, { json: true }));
  if (chon.lam_duoc === false) return { khong: chon.ly_do || "Ý này cần thay đổi ngoài phạm vi cho phép." };
  let dai = 0; const doc = [];
  const goi = ds.filter((x) => L.slice(x.a, x.b).includes(":root {")).map((x) => x.id); // luôn đọc bảng màu
  for (const id of [...new Set([...goi.slice(0, 1), ...(chon.muc || []).map(Number)])].slice(0, 12)) {
    const x = ds.find((y) => y.id === id); if (!x || cam.has(id)) continue;
    const t = L.slice(x.a, x.b).map((s) => s.length > 3000 ? s.slice(0, 200) + " …[dòng dữ liệu dài, không được sửa]" : s).join("\n");
    if (dai + t.length > 260000) continue; dai += t.length; doc.push(`===== MỤC ${x.id}: ${x.ten} =====\n${t}`);
  }
  const nen = `Bạn là lập trình viên cẩn thận, sửa ứng dụng GQUIZ cho học sinh THCS vùng khó khăn.
YÊU CẦU (đã được thầy giáo duyệt):\n${yeuCau}\n
QUY TẮC:
- Sửa ít nhất có thể, không đổi phần không liên quan, giữ phong cách mã sẵn có. Dùng lại hàm sẵn có: $(id), esc(chuỗi), toast(chuỗi), isTeacher().
- Mọi chữ đưa vào innerHTML phải qua esc(). Chữ trên màn hình là tiếng Việt ngắn, dễ hiểu; dùng được trên điện thoại màn hình nhỏ; màu lấy từ biến CSS sẵn có.
- CẤM: gọi mạng, thư viện hay liên kết ngoài, dùng db/col/scoreCol, đụng tới đăng nhập, tài khoản, token. Muốn lưu thì dùng localStorage với khoá bắt đầu bằng "gquiz-cv-" và bọc try/catch.
- Bọc phần khởi tạo mới trong try/catch để lỗi của nó không làm hỏng trang.
MẪU TRẢ LỜI, không thêm gì khác:
<TOM_TAT>2–4 câu tiếng Việt cho thầy giáo: đã đổi gì, xem ở đâu</TOM_TAT>
<CACH_THU>3–5 gạch đầu dòng: cách thầy tự thử</CACH_THU>
<KIEM_TRA>thân hàm async JavaScript chạy trong trang khi vào bằng nút Chơi thử (khách, không mạng), dùng document để xác nhận tính năng có mặt, kết thúc bằng return true. Nếu tính năng chỉ hiện với giáo viên thì chỉ kiểm tra phần tử tồn tại. Hàm và biến của ứng dụng nằm trong hàm bọc nên KIEM_TRA không gọi được, chỉ dùng document, localStorage, location.hash và thao tác bấm nút; đổi màn hình thì chờ 500 ms. Không return false: điều kiện nào sai thì throw new Error('nói rõ điều gì sai, giá trị thực tế').</KIEM_TRA>
rồi một hoặc nhiều khối (đoạn TIM chép đúng từng ký tự và chỉ có một chỗ trong tệp):
<<<<<<< TIM
mã cũ
=======
mã mới
>>>>>>> HET

MÃ NGUỒN LIÊN QUAN:\n${doc.join("\n\n")}`;
  let nhac = "", cuoi = [];
  for (let lan = 1; lan <= 3; lan++) {
    const tra = await hoiAI(nen + nhac), a = apDung(goc, tra); let loi = a.loi, an = { them: 0, mat: 0 };
    if (!loi.length) { an = kiemAnToan(goc, a.html); loi = an.loi; }
    if (!loi.length) loi = cuPhap(a.html);
    const kiem = phan(tra, "KIEM_TRA");
    if (!loi.length) loi = await thu(goc, a.html, kiem);
    console.log(`Lần ${lan}: ${loi.length ? loi.length + " lỗi" : "đạt"}`);
    if (!loi.length) return { html: a.html, tomTat: phan(tra, "TOM_TAT") || "(AI không ghi tóm tắt)", cachThu: phan(tra, "CACH_THU"), them: an.them, mat: an.mat, lan };
    cuoi = loi; nhac = `\n\nLẦN TRƯỚC BẠN TRẢ LỜI:\n${tra.slice(0, 40000)}\n\nNHƯNG BỊ LỖI:\n${loi.slice(0, 12).map((x) => "- " + x).join("\n")}\nHãy trả lời lại đầy đủ theo mẫu, đã sửa các lỗi trên.`;
  }
  return { loi: cuoi };
}

async function chinh() {
  const ev = JSON.parse(fs.readFileSync(env.GITHUB_EVENT_PATH, "utf8")), so = ev.issue.number, lenh = docLenh(ev.comment.body);
  const ra = (k, v) => env.GITHUB_OUTPUT && fs.appendFileSync(env.GITHUB_OUTPUT, `${k}=${v}\n`);
  if (!lenh || ev.issue.pull_request || !(await coQuyen(ev.comment.user.login))) { console.log("Không phải lệnh hoặc người viết không có quyền."); return; }
  if (lenh.l === "bo") { await datNhan(so, NHAN.bo); await gh(`/repos/${REPO}/issues/${so}`, { method: "PATCH", body: { state: "closed", state_reason: "not_planned" } }); return; }
  await datNhan(so, NHAN.lam);
  try {
    // chỉ lấy lời của người có quyền và của chính phần mềm; bỏ qua bình luận của người lạ
    const cs = await gh(`/repos/${REPO}/issues/${so}/comments?per_page=100`), quyen = new Map();
    const tin = async (u) => { if (u.login === "github-actions[bot]") return true; if (!quyen.has(u.login)) quyen.set(u.login, await coQuyen(u.login)); return quyen.get(u.login); };
    const p = [`${ev.issue.title}\n${(ev.issue.body || "").split("\n---\n")[0]}`];
    for (const c of cs) { if (!(await tin(c.user))) continue; const l = docLenh(c.body); if (l?.l === "sua") p.push("THẦY YÊU CẦU THÊM: " + l.y); else if (c.body.startsWith("### Kế hoạch")) p.push(c.body.split("\n---\n")[0]); }
    const goc = fs.readFileSync("index.html", "utf8"), kq = await vietBanSua(goc, p.join("\n\n"));
    if (kq.khong || kq.loi) {
      await datNhan(so, NHAN.loi);
      await binhLuan(so, kq.khong ? `Phần mềm không tự làm được ý này: ${kq.khong}` : `Em đã thử 3 lần nhưng bản sửa chưa đạt nên **không gửi**. GQUIZ vẫn giữ nguyên.\n\n${kq.loi.slice(0, 5).map((x) => "- " + x.replace(/`/g, "'")).join("\n")}\n\nThầy có thể bình luận \`sửa: …\` để nói rõ hoặc thu nhỏ yêu cầu, hay \`duyệt\` để thử lại.`);
      return;
    }
    fs.mkdirSync("ket-qua", { recursive: true });
    fs.writeFileSync("ket-qua/index.html", kq.html);
    const ver = crypto.createHash("sha1").update(kq.html).digest("hex").slice(0, 10);
    fs.writeFileSync("ket-qua/sw.js", fs.readFileSync("sw.js", "utf8").replace(/const VER = "[^"]*"/, `const VER = "${ver}"`));
    fs.writeFileSync("ket-qua/tieu-de.txt", ev.issue.title.replace(/^💡\s*/, "").replace(/[\r\n]+/g, " ").slice(0, 100));
    fs.writeFileSync("ket-qua/mo-ta.md", `${kq.tomTat}\n\n**Cách thử:**\n${kq.cachThu}\n\n**Đã tự kiểm tra:** cú pháp, vùng cấm, chạy thật trong Chrome (thêm ${kq.them} dòng, bỏ ${kq.mat} dòng, đạt ở lần ${kq.lan}). Máy chưa thử được phần cần đăng nhập.\n\n**Để đăng lên GQUIZ:** bấm **Merge pull request** → **Confirm merge**. Khoảng 2–3 phút sau học sinh thấy bản mới.\n**Không ưng:** bấm **Close pull request**, hoặc vào phiếu #${so} bình luận \`sửa: …\`.\n**Đăng rồi mới thấy lỗi:** mở lại trang này, bấm **Revert** rồi Merge để quay về bản cũ.\n\nCloses #${so}\n`);
    ra("xong", "1"); ra("so", so);
  } catch (e) {
    await datNhan(so, NHAN.loi).catch(() => {}); await binhLuan(so, `Chưa làm được, GQUIZ vẫn giữ nguyên. Lý do: ${e.message}\n\nThầy bình luận \`duyệt\` để thử lại sau.`).catch(() => {}); throw e;
  }
}
if (process.argv[1]?.endsWith("lam.mjs")) chinh().catch((e) => { console.error("::error::" + e.message); process.exit(1); });
