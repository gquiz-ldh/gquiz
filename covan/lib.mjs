// GQUIZ Cố vấn – phần dùng chung: gọi AI Gemini, GitHub, Firestore. Không cần cài thư viện nào.
// Kho mã này CÔNG KHAI: không bao giờ in ra nhật ký tên học sinh, uid hay nguyên văn góp ý.
import crypto from "node:crypto";

export const env = process.env;
export const REPO = env.GITHUB_REPOSITORY || "gquiz-ldh/gquiz";
export const NHAN = { goc: "cố vấn", cho: "chờ duyệt", lam: "đang làm", dang: "chờ đăng", bo: "đã bỏ", loi: "chưa làm được" };
const ngu = (ms) => new Promise((r) => setTimeout(r, ms));

/* ---------- GitHub ---------- */
export async function gh(path, opt = {}) {
  const r = await fetch((env.GITHUB_API_URL || "https://api.github.com") + path, {
    method: opt.method || "GET",
    headers: { authorization: "Bearer " + env.GITHUB_TOKEN, accept: "application/vnd.github+json", "content-type": "application/json", "user-agent": "gquiz-covan" },
    body: opt.body ? JSON.stringify(opt.body) : undefined,
  });
  const t = await r.text();
  if (!r.ok) { const e = new Error(`GitHub ${r.status} ở ${path}: ${t.slice(0, 200)}`); e.status = r.status; throw e; }
  return t ? JSON.parse(t) : null;
}
export const binhLuan = (so, body) => gh(`/repos/${REPO}/issues/${so}/comments`, { method: "POST", body: { body } });
export async function datNhan(so, nhan) {
  const cu = (await gh(`/repos/${REPO}/issues/${so}`)).labels.map((l) => l.name);
  const khac = cu.filter((n) => !Object.values(NHAN).includes(n) || n === NHAN.goc);
  await gh(`/repos/${REPO}/issues/${so}`, { method: "PATCH", body: { labels: [...new Set([...khac, NHAN.goc, nhan])] } });
}
// Chỉ người có quyền ghi vào kho mã mới điều khiển được phần mềm (kho công khai, ai cũng bình luận được)
export async function coQuyen(login) {
  try { return ["admin", "write"].includes((await gh(`/repos/${REPO}/collaborators/${encodeURIComponent(login)}/permission`)).permission); }
  catch (e) { return false; }
}

/* ---------- Gemini ---------- */
const GEM = () => env.GEMINI_BASE || "https://generativelanguage.googleapis.com/v1beta";
let dsModel = null;
export function xepModel(names) {
  const a = names.map((n) => { const m = /^(?:models\/)?(gemini-(\d+(?:\.\d+)?)-flash(-lite)?)$/.exec(n); return m && { id: m[1], v: +m[2], lite: !!m[3] }; }).filter(Boolean);
  const chon = (lite, k) => a.filter((x) => x.lite === lite).sort((x, y) => y.v - x.v).slice(0, k).map((x) => x.id);
  return [...chon(false, 3), ...chon(true, 2)];
}
async function layModel() {
  if (dsModel) return dsModel;
  if (env.GEMINI_MODEL) return (dsModel = env.GEMINI_MODEL.split(",").map((s) => s.trim()).filter(Boolean));
  const r = await fetch(GEM() + "/models?pageSize=1000", { headers: { "x-goog-api-key": env.GEMINI_API_KEY } });
  if (!r.ok) throw new Error(`Khoá GEMINI_API_KEY không dùng được (Google trả về ${r.status}). Hãy tạo khoá mới ở aistudio.google.com/apikey.`);
  const ds = ((await r.json()).models || []).filter((m) => (m.supportedGenerationMethods || []).includes("generateContent")).map((m) => m.name);
  dsModel = xepModel(ds);
  if (!dsModel.length) throw new Error("Không tìm thấy mô hình Gemini Flash nào cho khoá này.");
  return dsModel;
}
// Lý do Google từ chối; che khoá, số dự án và liên kết vì nhật ký công khai
async function lyDoGoogle(r) {
  try {
    const e = JSON.parse(await r.text()).error || {}, ma = (e.details || []).map((d) => d.reason).find(Boolean) || e.status || "";
    return ` ${ma} – ${chePII(String(e.message || "").replaceAll(env.GEMINI_API_KEY, "[khoá]").replace(/projects?[ /][\w-]+/gi, "dự án").replace(/\d{6,}/g, "[số]")).slice(0, 200)}`;
  } catch (e) { return ""; }
}
// Hết lượt miễn phí ở mô hình này thì tự chuyển sang mô hình kế tiếp
export async function hoiAI(noiDung, { json = false } = {}) {
  if (!env.GEMINI_API_KEY) throw new Error("Chưa có secret GEMINI_API_KEY. Xem covan/HUONG-DAN.md, bước 1.");
  const loi = [], ma = [];
  for (const m of await layModel()) {
    for (let lan = 0; lan < 2; lan++) {
      let r;
      try {
        r = await fetch(`${GEM()}/models/${m}:generateContent`, {
          method: "POST", headers: { "content-type": "application/json", "x-goog-api-key": env.GEMINI_API_KEY }, signal: AbortSignal.timeout(280000),
          body: JSON.stringify({ contents: [{ role: "user", parts: [{ text: noiDung }] }], generationConfig: { maxOutputTokens: 60000, ...(json ? { responseMimeType: "application/json" } : {}) } }),
        });
      } catch (e) { loi.push(`${m}: mạng lỗi`); await ngu(+env.CHO_MS || 15000); continue; }
      if (r.ok) {
        const d = await r.json(), c = d.candidates?.[0];
        const t = (c?.content?.parts || []).filter((p) => !p.thought).map((p) => p.text || "").join("");
        if (t && c.finishReason !== "MAX_TOKENS") { console.log("AI:", m); return t; }
        loi.push(`${m}: trả lời trống hoặc bị cắt`); break;
      }
      ma.push(r.status); loi.push(`${m}: ${r.status}${await lyDoGoogle(r)}`);
      if (r.status >= 500 && lan === 0) { await ngu(+env.CHO_MS || 15000); continue; }
      break;
    }
  }
  const vi = ma.includes(429) ? " (có thể đã hết lượt miễn phí hôm nay)" : ma.length && ma.every((x) => x === 401 || x === 403) ? " vì Google từ chối khoá GEMINI_API_KEY. Hãy tạo khoá mới bằng Gmail cá nhân, xem covan/HUONG-DAN.md" : "";
  throw new Error(`AI chưa trả lời được${vi}: ` + loi.join("; "));
}
export function docJson(t) {
  const s = t.replace(/^\s*```(?:json)?/i, "").replace(/```\s*$/, "");
  const a = s.indexOf("{"), b = s.lastIndexOf("}");
  return JSON.parse(s.slice(a, b + 1));
}

/* ---------- Firestore (chỉ đọc) ---------- */
const FS = () => env.FIRESTORE_BASE || "https://firestore.googleapis.com/v1";
async function khoaTruyCap(sa) {
  const b64 = (o) => Buffer.from(JSON.stringify(o)).toString("base64url"), now = Math.floor(Date.now() / 1000);
  const uri = sa.token_uri || "https://oauth2.googleapis.com/token";
  const dau = b64({ alg: "RS256", typ: "JWT" }) + "." + b64({ iss: sa.client_email, scope: "https://www.googleapis.com/auth/datastore", aud: uri, iat: now, exp: now + 3000 });
  const jwt = dau + "." + crypto.sign("RSA-SHA256", Buffer.from(dau), sa.private_key).toString("base64url");
  const r = await fetch(uri, { method: "POST", body: new URLSearchParams({ grant_type: "urn:ietf:params:oauth:grant-type:jwt-bearer", assertion: jwt }) });
  if (!r.ok) throw new Error("đăng nhập Firebase lỗi " + r.status);
  return (await r.json()).access_token;
}
const gia = (v) => !v ? null : "integerValue" in v ? +v.integerValue : "doubleValue" in v ? v.doubleValue : "stringValue" in v ? v.stringValue : "booleanValue" in v ? v.booleanValue
  : "mapValue" in v ? banGhi(v.mapValue.fields) : "arrayValue" in v ? (v.arrayValue.values || []).map(gia) : null;
const banGhi = (f) => Object.fromEntries(Object.entries(f || {}).map(([k, v]) => [k, gia(v)]));
export async function moFirestore() {
  if (!env.FIREBASE_SERVICE_ACCOUNT) return null;
  const sa = JSON.parse(env.FIREBASE_SERVICE_ACCOUNT), tok = await khoaTruyCap(sa);
  return async (col, { truong, tu, limit = 500 } = {}) => {
    const q = { from: [{ collectionId: col }], limit };
    if (truong) { q.where = { fieldFilter: { field: { fieldPath: truong }, op: "GREATER_THAN_OR_EQUAL", value: { integerValue: String(tu) } } }; q.orderBy = [{ field: { fieldPath: truong }, direction: "DESCENDING" }]; }
    const r = await fetch(`${FS()}/projects/${sa.project_id}/databases/(default)/documents:runQuery`, { method: "POST", headers: { authorization: "Bearer " + tok, "content-type": "application/json" }, body: JSON.stringify({ structuredQuery: q }) });
    if (!r.ok) throw new Error(`đọc ${col} lỗi ${r.status}`);
    return (await r.json()).filter((x) => x.document).map((x) => banGhi(x.document.fields));
  };
}

/* ---------- Bảo vệ thông tin riêng ---------- */
export const chePII = (s) => String(s || "").replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, "[email]").replace(/(?:\+?84|0)(?:[ .-]?\d){8,10}/g, "[số điện thoại]").replace(/https?:\/\/\S+/g, "[liên kết]").replace(/\s+/g, " ").trim().slice(0, 400);
const chuan = (s) => String(s).toLowerCase().replace(/[^\p{L}\p{N}]+/gu, " ").trim();
// true nếu văn bản chép lại nguyên văn từ 6 từ liền nhau trở lên của một góp ý
export function chepNguyenVan(van, gopY) {
  const v = " " + chuan(van) + " ";
  return gopY.some((g) => { const w = chuan(g).split(" "); for (let i = 0; i + 6 <= w.length; i++) if (v.includes(" " + w.slice(i, i + 6).join(" ") + " ")) return true; return false; });
}

/* ---------- Bản đồ mã nguồn GQUIZ ---------- */
export function banDo(html) {
  const L = html.split("\n"), moc = [];
  L.forEach((s, i) => {
    let m;
    if ((m = /^\/\* ?[-=]{2,}\s*(.+)/.exec(s))) moc.push([i, m[1].replace(/[-=*/ ]+$/, "").slice(0, 110)]);
    else if ((m = /^\s*<section id="([\w-]+)"/.exec(s))) moc.push([i, "HTML màn hình " + m[1]]);
    else if ((m = /^<div class="modal[^"]*" id="([\w-]+)"/.exec(s))) moc.push([i, "HTML hộp " + m[1]]);
    else if (/^<script|^<style/.test(s)) moc.push([i, "bắt đầu " + s.slice(0, 40)]);
  });
  if (!moc.length || moc[0][0] > 0) moc.unshift([0, "đầu trang"]);
  const ds = [];
  moc.forEach(([a, ten], k) => {
    const b = k + 1 < moc.length ? moc[k + 1][0] : L.length;
    for (let i = a, p = 1; i < b; i += 350, p++) { // mục quá dài thì chia phần để AI đọc vừa sức
      const c = Math.min(b, i + 350), doan = L.slice(i, c);
      const ham = [...new Set(doan.flatMap((s) => [...s.slice(0, 300).matchAll(/^(?:async )?function (\w+)|^(?:const|let) (\w+) = (?:async )?\(/g)].map((m) => m[1] || m[2])))];
      ds.push({ id: ds.length + 1, ten: ten + (b - a > 350 ? ` (phần ${p})` : ""), goc: ten, a: i, b: c, ham });
    }
  });
  return { L, ds };
}
export const mucLuc = (ds) => ds.map((x) => `[${x.id}] ${x.ten} · ${x.b - x.a} dòng${x.ham.length ? " · hàm: " + x.ham.slice(0, 40).join(", ") : ""}`).join("\n");
