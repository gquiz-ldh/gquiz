// Thử luật /gopy trong firestore.rules bằng trình giả lập Firestore (cần Java, không đụng dữ liệu thật):
// npx firebase-tools@13 emulators:exec --only firestore --project demo-gquiz "node covan/thu-luat.mjs"
import assert from "node:assert";
const M = process.env.FIRESTORE_EMULATOR_HOST;
if (!M) { console.error("Chỉ chạy trong trình giả lập, xem dòng 2 của tệp này."); process.exit(1); }
const GOC = `http://${M}/v1/projects/demo-gquiz/databases/(default)/documents`;
const b64 = (o) => Buffer.from(JSON.stringify(o)).toString("base64url");
const the = (uid) => uid && `Bearer ${b64({ alg: "none", typ: "JWT" })}.${b64({ sub: uid, user_id: uid, iat: 1, exp: 9999999999, aud: "demo-gquiz", iss: "https://securetoken.google.com/demo-gquiz", firebase: { sign_in_provider: "custom", identities: {} } })}.`;
const dong = (o) => ({ fields: Object.fromEntries(Object.entries(o).map(([k, v]) => [k, typeof v === "string" ? { stringValue: v } : Number.isInteger(v) ? { integerValue: String(v) } : { doubleValue: v }])) });
const goi = async (uid, method, duong, body) => { const r = await fetch(GOC + duong, { method, headers: { "content-type": "application/json", ...(uid ? { authorization: uid === "CHU" ? "Bearer owner" : the(uid) } : {}) }, body: body && JSON.stringify(body) }); await r.text(); return r.status; };
const ghi = (uid, id, o) => goi(uid, "PATCH", "/gopy/" + id, dong(o)); // giống lệnh set() của trang
let dat = 0;
const la = async (ten, mong, p) => { assert.equal(await p, mong, ten); dat++; console.log("đạt:", ten); };

// quản trị = có trong teachers và không có trường 'by'
assert.equal(await goi("CHU", "PATCH", "/teachers/qt", dong({ email: "qt@x.vn" })), 200);
assert.equal(await goi("CHU", "PATCH", "/teachers/gv", dong({ email: "gv@x.vn", by: "qt" })), 200);
const ngay = (lech = 0) => { const v = new Date(Date.now() + 7 * 36e5 + lech * 864e5); return v.getUTCFullYear() * 10000 + (v.getUTCMonth() + 1) * 100 + v.getUTCDate(); };
const D = ngay(), mau = (uid, them = {}) => ({ uid, role: "student", text: "Em muốn làm lại câu sai", at: Date.now(), ...them });

await la("học sinh gửi góp ý", 200, ghi("a", `a__${D}`, mau("a")));
await la("gửi lần hai trong ngày bị chặn", 403, ghi("a", `a__${D}`, mau("a", { text: "Góp ý thứ hai" })));
await la("giáo viên gửi góp ý", 200, ghi("gv", `gv__${D}`, mau("gv", { role: "teacher" })));
await la("300 ký tự tiếng Việt", 200, ghi("dai", `dai__${D}`, mau("dai", { text: "ế".repeat(300) })));
await la("chưa đăng nhập", 403, ghi("", `b__${D}`, mau("b")));
await la("giả danh người khác", 403, ghi("b", `c__${D}`, mau("c")));
await la("uid không khớp tên bản ghi", 403, ghi("b", `c__${D}`, mau("b")));
for (const [ten, lech] of [["ngày mai", 1], ["hôm qua", -1]]) await la("ghi cho " + ten, 403, ghi("b", `b__${ngay(lech)}`, mau("b")));
for (const [ten, them] of [["thừa trường", { ten: "x" }], ["vai lạ", { role: "admin" }], ["quá ngắn", { text: "abcd" }], ["quá dài", { text: "a".repeat(301) }], ["nội dung không phải chữ", { text: 123456 }], ["giờ cũ", { at: Date.now() - 36e5 }], ["giờ tương lai", { at: Date.now() + 36e5 }], ["giờ số lẻ", { at: Date.now() + 0.5 }]]) await la(ten, 403, ghi("b", `b__${D}`, mau("b", them)));
{ const o = mau("b"); delete o.role; await la("thiếu trường", 403, ghi("b", `b__${D}`, o)); }
for (const [ten, uid] of [["người gửi", "a"], ["giáo viên thường", "gv"], ["người chưa đăng nhập", ""]]) {
  await la(ten + " không đọc được", 403, goi(uid, "GET", `/gopy/a__${D}`));
  await la(ten + " không liệt kê được", 403, goi(uid, "GET", "/gopy"));
  await la(ten + " không xoá được", 403, goi(uid, "DELETE", `/gopy/a__${D}`));
}
await la("quản trị cũng không sửa được", 403, ghi("qt", `a__${D}`, mau("a")));
await la("quản trị đọc", 200, goi("qt", "GET", `/gopy/a__${D}`));
await la("quản trị liệt kê", 200, goi("qt", "GET", "/gopy"));
await la("quản trị xoá", 200, goi("qt", "DELETE", `/gopy/a__${D}`));
console.log(`Luật /gopy: ${dat} phép thử đều đạt`);
