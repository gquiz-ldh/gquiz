/* ===== Sổ tay: đọc xong luyện ngay =====
   Mỗi bài có nút “Luyện 5 câu bài này”: câu hỏi ngân hàng đúng môn/lớp/chủ đề; thiếu thì lấy ví dụ trong bài làm câu tự kiểm tra.
   Kết quả lưu trong skills/<uid>.kt (cùng tài liệu bản đồ năng lực, luật Firestore đã cho học sinh ghi của mình, giáo viên đọc).
   Vững = đúng từ 80%. Lần đầu vững một bài được KTP_TOK token. Giáo viên xem tiến độ theo lớp và giao bài (ktx, asg=1). */
const KTP_N = 5, KTP_OK = 0.8, KTP_TOK = 10, KTP_MAX = 400;
const KTP = { run: null, cls: "", asgFor: null };
try { KTP.cls = localStorage.getItem("gquiz-ktp-cls") || ""; } catch (e) {}
const ktpKey = (u, g = LN.g, s = curSubject) => (s + "|" + g + "|" + u.key).slice(0, 140);
const KTP_STOP = new Set("bai cac cua va voi trong mot nhung the cho tren duoi theo khi nao nay do la co khong duoc mot so ve tu den hay hoac neu thi ma de ra bang".split(" "));
function ktpWords(s) { return ktNorm(ktStrip(String(s || ""))).split(/[^a-z0-9]+/).filter((w) => w.length >= 2 && !KTP_STOP.has(w) && !/^\d+$/.test(w)); }
function ktpGrams(s) { const w = ktpWords(s), out = new Set(w); for (let i = 0; i + 1 < w.length; i++) out.add(w[i] + " " + w[i + 1]); return out; }
const ktpTitle = (u) => ktPlain(u.t).replace(/^\s*(bài|unit|chủ đề)\s*\d+[.:]?\s*/i, "");
/* câu ngân hàng hợp bài: so tên bài với chủ đề + nội dung câu, tên chương với chủ đề */
function ktpBankFor(u, c) {
  let pool = []; try { pool = playVis(); } catch (e) { pool = []; }
  const g = String(LN.g), ut = ktpGrams(ktpTitle(u)), ct = ktpGrams(ktPlain(c.t).replace(/^\s*(chương|chủ đề|phần|unit)\s*[\divxlc]+[.:]?\s*/i, ""));
  if (!ut.size) return [];
  const sc = [];
  for (const q of pool) {
    const qg = String(q.grade || "").replace(/\D/g, ""); if (qg && qg !== g) continue;
    const tp = ktpGrams(q.topic), body = ktpGrams(q.q);
    let s = 0;
    for (const w of ut) { const big = w.includes(" ") ? 2 : 1; if (tp.has(w)) s += 3 * big; if (body.has(w)) s += big; }
    for (const w of ct) if (tp.has(w)) s += w.includes(" ") ? 2 : 1;
    if (!qg) s -= 1;
    if (s >= 4) sc.push([s + Math.random(), q]);
  }
  return sc.sort((a, b) => b[0] - a[0]).slice(0, 30).map((x) => x[1]);
}
/* ví dụ trong bài → câu tự kiểm tra (đề, lời giải) */
/* ví dụ trong bài → câu tự kiểm tra MỨC DỄ: ít bước, đề ngắn, ví dụ đầu của dạng đầu được ưu tiên */
const ktpRealSteps = (a) => Array.isArray(a) ? a.filter((x) => !x.startsWith("#") && !/^Vậy\b/.test(x)) : [];
function ktpExamples(u) {
  const out = [];
  (u.d || []).forEach((x, di) => (x.v || []).forEach((e, vi) => {
    if (!e || !e[0]) return;
    const ns = Array.isArray(e[1]) ? ktpRealSteps(e[1]).length : 3, ql = ktPlain(e[0]).length, al = Array.isArray(e[1]) ? ktPlain(e[1].join(" ")).length : ktPlain(e[1] || "").length;
    out.push({ ex: 1, q: e[0], a: e[1], dt: x.t || "", m: x.m || "", sc: ns + ql / 120 + al / 400 + vi * 0.6 + di * 0.25 });
  }));
  out.sort((a, b) => a.sc - b.sc);
  const easy = out.filter((x) => Array.isArray(x.a) && ktpRealSteps(x.a).length <= 4 && ktPlain(x.q).length <= 320);
  return easy.length ? easy : out.slice(0, 1);
}
/* gợi ý cho một bước: chỉ nêu việc cần làm, giấu kết quả */
function ktpStepHint(x) {
  let inM = false;
  for (let k = 0; k < x.length; k++) { const ch = x[k]; if (ch === "$") { inM = !inM; continue; } if (inM) continue; if ((ch === ":" || ch === "⇒" || ch === "→") && k >= 6) return x.slice(0, k).trim() + " …"; }
  const p = x.indexOf("$"); if (p >= 12) return x.slice(0, p).trim().replace(/[,;]$/, "") + " …";
  const m = /^\$([^$]*?)=/.exec(x); if (m && m[1].trim()) return "Tính $" + m[1].trim() + " = \\ldots$";
  if (/^\$/.test(x)) return "Viết biểu thức / phương trình của bước này rồi biến đổi tiếp.";
  const c = x.search(/[;,]/); if (c >= 15) return x.slice(0, c).trim() + " …";
  const w = ktPlain(x).split(/\s+/); return w.length > 6 ? w.slice(0, Math.ceil(w.length / 2)).join(" ") + " …" : "Nhớ lại kiến thức cần nhớ của bài để làm bước này.";
}
/* “Kiến thức cần nhớ” → câu điền khuyết 4 phương án: che thuật ngữ in đậm, phương án nhiễu là thuật ngữ khác cùng chương */
const KTP_LABEL = /^(khái niệm|định nghĩa|tính chất|ví dụ|lưu ý|chú ý|cách|từ vựng|ngữ pháp|kí hiệu|ký hiệu|công thức|phân loại|ứng dụng|đặc điểm|cấu tạo|ý nghĩa|nhận biết|dấu hiệu|nhận xét|kết luận|quy tắc|các bước|bước|mẹo|ghi nhớ|tóm tắt|nội dung|vai trò|nguyên nhân|kết quả|hệ quả|bối cảnh|diễn biến)/i;
const ktpTerms = (h) => [...String(h || "").matchAll(/<b>([^<]{2,60})<\/b>/g)].map((m) => m[1].trim()).filter((t) => t.length >= 2 && !/[.:;]$/.test(t) && !KTP_LABEL.test(ktPlain(t).trim()) && !/^[\d\s.,%]+$/.test(t));
function ktpCloze(u, c) {
  const pool = new Set(); (c.units || []).forEach((x) => (x.k || []).forEach((k) => ktpTerms(k).forEach((t) => pool.add(t)))); (c.k || []).forEach((k) => ktpTerms(k).forEach((t) => pool.add(t)));
  const all = [...pool], out = [];
  const up = (t) => { const ch = ktPlain(t).trim().charAt(0); return ch && ch === ch.toUpperCase() && ch !== ch.toLowerCase(); };
  for (const k of u.k || []) {
    const ts = ktpTerms(k); let used = 0;
    for (const t of ts) {
      if (used >= 2) break;
      if (k.includes("<b>" + t + "</b>:") && (t.includes(",") || ktPlain(t).trim().split(/\s+/).length <= 2)) continue;
      const pl = ktPlain(t).toLowerCase(), L = pl.length, kp = ktPlain(k).toLowerCase();
      const ds = all.filter((x) => { const xp = ktPlain(x).toLowerCase(); return xp !== pl && !xp.includes(pl) && !pl.includes(xp) && !kp.includes(xp) && xp.length >= L * 0.4 && xp.length <= L * 2.5 + 4 && up(x) === up(t); });
      if (ds.length < 3) continue;
      for (let i = ds.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [ds[i], ds[j]] = [ds[j], ds[i]]; }
      let stem = k.split("<b>" + t + "</b>").join('<b class="ktp-gap">……</b>');
      if (!/\$/.test(t) && L >= 4) stem = stem.split(t).join("……");
      const opts = [t, ...ds.slice(0, 3)];
      for (let i = opts.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [opts[i], opts[j]] = [opts[j], opts[i]]; }
      out.push({ cz: 1, stem, opts, ans: opts.indexOf(t), full: k }); used++;
    }
  }
  return out;
}
function ktpItems(u, c) {
  const shuf = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const bk = ktpBankFor(u, c), top = shuf(bk.slice(0, 12)).slice(0, KTP_N), items = top.map((q) => ({ q }));
  if (items.length < KTP_N) {
    const ex = shuf(ktpExamples(u).slice(0, 4)), cz = shuf(ktpCloze(u, c)), need = KTP_N - items.length;
    const nEx = Math.min(ex.length, Math.max(need - cz.length, Math.min(2, need)));
    cz.slice(0, need - nEx).forEach((x) => items.push(x));
    ex.slice(0, nEx).forEach((x) => items.push(x));
  }
  return items;
}
const ktpCan = (u, c) => ktpExamples(u).length > 0 || ktpCloze(u, c).length > 0 || ktpBankFor(u, c).length > 0;
/* ---- tiến độ của học sinh ---- */
function ktpMine() { try { const d = skEnsure(); if (!d.kt || typeof d.kt !== "object") d.kt = {}; return d.kt; } catch (e) { return {}; } }
function ktpSave(u, c, right, total) {
  if (!auth.id || auth.role === "guest" || isTeacher()) return { first: false };
  const d = skEnsure(); if (!d.kt || typeof d.kt !== "object") d.kt = {};
  const k = ktpKey(u), e = d.kt[k] || { s: curSubject, g: String(LN.g), n: ktpTitle(u).slice(0, 80), ch: ktPlain(c.t).slice(0, 60), tries: 0 };
  const ok = total > 0 && right / total >= KTP_OK, first = ok && !e.ok;
  e.tries = (+e.tries || 0) + 1; e.last = [right, total]; e.at = Date.now();
  if (!e.best || right / total > e.best[0] / e.best[1]) e.best = [right, total];
  if (ok) { e.ok = 1; if (!e.okAt) e.okAt = e.at; }
  e.weak = ok ? 0 : 1;
  d.kt[k] = e;
  const keys = Object.keys(d.kt); if (keys.length > KTP_MAX) keys.sort((a, b) => (d.kt[a].at || 0) - (d.kt[b].at || 0)).slice(0, keys.length - KTP_MAX).forEach((x) => delete d.kt[x]);
  d.updatedAt = Date.now(); skSaveLocal(); clearTimeout(SK.t); SK.t = setTimeout(skFlush, 1500);
  if (first && !e.tok && total >= 3) { e.tok = 1; try { Promise.resolve(tokEarn(KTP_TOK, "luyện vững bài " + e.n)).catch(() => {}); } catch (er) {} }
  return { first, ok };
}
function ktpBadge(u) {
  if (isTeacher()) { const st = ktpClassStat(u); if (!st || (!st.ok && !st.weak)) return ""; return `<span class="kt-badge ktp-cls" title="Lớp ${esc(KTP.cls || "tất cả")}: số học sinh đã vững / cần ôn">✓${st.ok}${st.weak ? ` · ⟳${st.weak}` : ""}</span>`; }
  const e = ktpMine()[ktpKey(u)]; if (!e) return "";
  return e.ok ? `<span class="kt-badge ktp-ok">✓ Đã vững</span>` : `<span class="kt-badge ktp-weak">⟳ Cần ôn</span>`;
}
function ktpChBadge(c) {
  if (isTeacher() || !c.units.length) return "";
  const m = ktpMine(), n = c.units.filter((u) => m[ktpKey(u)] && m[ktpKey(u)].ok).length;
  return n ? `<span class="kt-badge ktp-ok">${n}/${c.units.length} bài đã vững</span>` : "";
}
/* ---- giáo viên: tiến độ lớp ---- */
function ktpStudents() {
  try { skSubscribe(); } catch (e) {}
  const ppl = new Map(); (typeof profilesAll !== "undefined" ? profilesAll : []).concat(typeof accountsAll !== "undefined" ? accountsAll : []).forEach((p) => p && ppl.set(p.id, p));
  const mySk = FB && auth.profile ? String(auth.profile.schoolKey || "") : "";
  return (SK.all || []).filter((d) => d && (!FB || !mySk || !d.schoolKey || d.schoolKey === mySk)).map((d) => {
    const p = ppl.get(d.id) || {}; if (p.role === "teacher" || p.role === "pending") return null;
    return { id: d.id, name: p.name || d.name || "Học sinh", cls: p.cls || d.cls || "", kt: d.kt && typeof d.kt === "object" ? d.kt : {} };
  }).filter(Boolean);
}
const ktpInCls = (r) => !KTP.cls || exClsMatch(KTP.cls, r.cls);
function ktpClassStat(u) {
  const k = ktpKey(u), rows = ktpStudents().filter(ktpInCls);
  const ok = [], weak = [];
  rows.forEach((r) => { const e = r.kt[k]; if (!e) return; (e.ok ? ok : weak).push(r.name); });
  return { ok: ok.length, weak: weak.length, okN: ok, weakN: weak, all: rows.length };
}
/* ---- bài được giao (ktx, asg=1) ---- */
function ktpAsgAll() {
  const sk = ktSk();
  return (KTX.all || []).filter((d) => d && d.asg && (d.subj || "Toán") === curSubject && (!FB || !sk || !d.sk || d.sk === sk));
}
function ktpAsgMine() {
  const my = String((auth.profile && auth.profile.cls) || ""), now = Date.now();
  return ktpAsgAll().filter((d) => (!d.cls || exClsMatch(d.cls, my)) && (!d.due || d.due > now - 7 * 864e5));
}
async function ktpAssign(u, c) {
  const cls = prompt("Giao bài “" + ktpTitle(u) + "” cho lớp nào? (ví dụ 8A; gõ 8 để giao cả khối 8; để trống = mọi lớp)", KTP.cls || "");
  if (cls === null) return;
  const days = prompt("Hạn hoàn thành sau mấy ngày?", "7"); if (days === null) return;
  const due = Date.now() + Math.max(1, Math.min(60, parseInt(days, 10) || 7)) * 864e5;
  const doc = { asg: 1, subj: curSubject, ag: String(LN.g), ukey: u.key, k: ktpKey(u), ut: ktpTitle(u).slice(0, 120), ct: ktPlain(c.t).slice(0, 80), cls: String(cls).trim().replace(/^lớp\s*/i, "").slice(0, 20), due };
  if (await ktWrite(doc, "asg-" + ktHash(doc.k + "|" + doc.cls + "|" + Date.now()))) { toast("Đã giao bài cho " + (doc.cls ? exClsName(doc.cls).toLowerCase() : "mọi lớp")); ktRender(); }
}
const ktpDue = (ms) => new Date(ms).toLocaleDateString("vi-VN", { day: "2-digit", month: "2-digit" });
function ktpOpenUnit(g, ukey) {
  if (String(LN.g) !== String(g)) { LN.g = String(g); }
  ktRender();
  const ud = $("ktList").querySelector(`details.kt-unit[data-k="${CSS.escape(g + "/u/" + ukey)}"]`);
  if (!ud) { toast("Không tìm thấy bài này trong sổ tay (có thể đã bị ẩn hoặc xoá)"); return; }
  const ch = ud.closest("details.kt-ch"); if (ch) ch.open = true; ud.open = true;
  setTimeout(() => ud.scrollIntoView({ behavior: "smooth", block: "start" }), 50);
}
/* khung trên cùng của sổ tay: học sinh thấy bài được giao; giáo viên chọn lớp, xem bài giao và bài cần chữa */
function ktpTop(box, chs) {
  const wrap = document.createElement("div"); wrap.className = "ktp-top";
  if (!auth.id || auth.role === "guest") return;
  if (isTeacher()) {
    const rows = ktpStudents(), classes = [...new Set(rows.map((r) => r.cls).filter(Boolean))].sort((a, b) => a.localeCompare(b, "vi", { numeric: true }));
    if (KTP.cls && !classes.some((x) => exClsMatch(KTP.cls, x))) classes.unshift(KTP.cls);
    wrap.innerHTML = `<div class="row" style="gap:8px;align-items:center;flex-wrap:wrap"><b>📊 Tiến độ luyện bài của lớp</b><select id="ktpCls" aria-label="Chọn lớp"><option value="">Tất cả học sinh</option>${classes.map((x) => `<option value="${esc(x)}">Lớp ${esc(x)}</option>`).join("")}</select><span class="hint">Mỗi bài hiện ✓ số em đã vững · ⟳ số em cần ôn. Mở bài để xem tên và giao bài.</span></div><div class="ktp-alerts"></div><div class="ktp-asg"></div>`;
    const sel = wrap.querySelector("#ktpCls"); sel.value = KTP.cls; sel.onchange = () => { KTP.cls = sel.value; try { localStorage.setItem("gquiz-ktp-cls", KTP.cls); } catch (e) {} ktRender(); };
    const weak = []; (chs || []).forEach((c) => c.units.forEach((u) => { const st = ktpClassStat(u); if (st.weak >= 3 && st.weak >= (st.ok + st.weak) * 0.4) weak.push([st.weak, u, c]); }));
    weak.sort((a, b) => b[0] - a[0]);
    const al = wrap.querySelector(".ktp-alerts");
    if (weak.length) al.innerHTML = `<div class="notice warn" style="margin-top:8px">⚠️ Bài nên chữa lại trên lớp: ` + weak.slice(0, 3).map(([n, u]) => `<a href="#" data-u="${esc(u.key)}"><b>${esc(ktpTitle(u))}</b></a> (${n} em chưa vững)`).join(" · ") + `</div>`;
    al.onclick = (ev) => { const a = ev.target.closest("a[data-u]"); if (a) { ev.preventDefault(); ktpOpenUnit(LN.g, a.dataset.u); } };
    const asg = ktpAsgAll().filter((d) => String(d.ag) === String(LN.g)).sort((a, b) => (b.due || 0) - (a.due || 0)).slice(0, 8);
    const ab = wrap.querySelector(".ktp-asg");
    if (asg.length) {
      ab.innerHTML = `<div class="hint" style="margin-top:8px"><b>Bài đã giao (lớp ${esc(LN.g)}):</b></div>` + asg.map((d) => {
        const inC = rows.filter((r) => !d.cls || exClsMatch(d.cls, r.cls)), done = inC.filter((r) => r.kt[d.k] && r.kt[d.k].ok).length;
        return `<div class="ktp-asgrow"><a href="#" data-u="${esc(d.ukey)}">${esc(d.ut)}</a> · ${d.cls ? esc(exClsName(d.cls)) : "Mọi lớp"} · hạn ${ktpDue(d.due)}${d.due < Date.now() ? " (đã hết hạn)" : ""} · <b>${done}/${inC.length}</b> em đã vững <button type="button" class="btn small" data-del="${esc(d.id)}">Bỏ giao</button></div>`;
      }).join("");
      ab.onclick = async (ev) => {
        const a = ev.target.closest("a[data-u]"); if (a) { ev.preventDefault(); ktpOpenUnit(LN.g, a.dataset.u); return; }
        const b = ev.target.closest("button[data-del]"); if (b && confirm("Bỏ giao bài này?")) { if (await ktRemove(b.dataset.del)) { toast("Đã bỏ giao bài"); ktRender(); } }
      };
    }
  } else {
    const mine = ktpMine(), asg = ktpAsgMine().sort((a, b) => (a.due || 0) - (b.due || 0));
    if (!asg.length) return;
    wrap.innerHTML = `<b>📌 Bài thầy cô giao</b>` + asg.map((d) => {
      const ok = mine[d.k] && mine[d.k].ok;
      return `<div class="ktp-asgrow">${ok ? "✅" : "⬜"} <a href="#" data-g="${esc(d.ag)}" data-u="${esc(d.ukey)}">${esc(d.ut)}</a> · Lớp ${esc(d.ag)} · hạn ${ktpDue(d.due)}${!ok && d.due < Date.now() ? ` <span class="chip lv-kho">Quá hạn</span>` : ""}${ok ? ` <span class="chip lv-de">Đã vững</span>` : ""}</div>`;
    }).join("");
    wrap.onclick = (ev) => { const a = ev.target.closest("a[data-u]"); if (a) { ev.preventDefault(); ktpOpenUnit(a.dataset.g, a.dataset.u); } };
  }
  box.appendChild(wrap);
}
/* nút + bảng tiến độ trong thân bài */
function ktpAttach(ub, u, c) {
  const can = ktpCan(u, c), T = isTeacher();
  const bar = document.createElement("div"); bar.className = "ktp-bar";
  if (can) {
    const nb = ktpBankFor(u, c).length;
    bar.innerHTML = `<button type="button" class="btn primary small" data-a="go">🎯 Luyện ${KTP_N} câu bài này</button><span class="hint">${nb >= KTP_N ? "Câu hỏi lấy từ ngân hàng." : nb ? "Câu hỏi lấy từ ngân hàng, kiến thức và ví dụ trong bài." : "Câu hỏi tạo từ kiến thức và ví dụ trong bài."} Đúng từ ${Math.round(KTP_OK * KTP_N)}/${KTP_N} câu là đã vững${T ? "" : ` · lần đầu vững được +${KTP_TOK} token`}.</span>`;
  }
  if (T) {
    const st = ktpClassStat(u);
    const b2 = document.createElement("button"); b2.type = "button"; b2.className = "btn small"; b2.dataset.a = "asg"; b2.textContent = "📌 Giao bài này"; bar.appendChild(b2);
    const info = document.createElement("div"); info.className = "ktp-cls-info hint";
    info.innerHTML = `<b>${KTP.cls ? "Lớp " + esc(KTP.cls) : "Tất cả học sinh"}</b>: ✓ ${st.ok} em đã vững${st.okN.length ? " (" + st.okN.slice(0, 30).map(esc).join(", ") + ")" : ""} · ⟳ ${st.weak} em cần ôn${st.weakN.length ? " (" + st.weakN.slice(0, 30).map(esc).join(", ") + ")" : ""} · ${Math.max(0, st.all - st.ok - st.weak)} em chưa luyện.`;
    bar.appendChild(info);
  } else {
    const e = ktpMine()[ktpKey(u)];
    if (e && e.last) { const s = document.createElement("div"); s.className = "hint"; s.textContent = `Lần gần nhất: đúng ${e.last[0]}/${e.last[1]} câu${e.ok ? " · Em đã vững bài này ✓" : " · Đọc lại phần kiến thức rồi luyện lại nhé"}`; bar.appendChild(s); }
  }
  if (!bar.childNodes.length) return;
  bar.onclick = (ev) => { const b = ev.target.closest("button[data-a]"); if (!b) return; if (b.dataset.a === "go") ktpStart(u, c); else if (b.dataset.a === "asg") ktpAssign(u, c); };
  ub.insertBefore(bar, ub.querySelector(".kt-tt"));
}
/* ---- màn luyện ---- */
function ktpStart(u, c) {
  const items = ktpItems(u, c);
  if (!items.length) { toast("Bài này chưa có câu hỏi để luyện"); return; }
  mathReady().catch(() => {});
  KTP.run = { u, c, items, i: 0, right: 0, g: String(LN.g), subj: curSubject };
  $("ktpTitle").textContent = "🎯 " + ktpTitle(u);
  $("ktpModal").hidden = false; ktpShow();
}
function ktpShow() {
  const R = KTP.run, box = $("ktpBody"); if (!R) return;
  const it = R.items[R.i];
  $("ktpProg").textContent = `Câu ${R.i + 1}/${R.items.length} · đúng ${R.right}`;
  box.innerHTML = ""; $("ktpNext").hidden = true;
  const head = document.createElement("div"); head.className = "ktp-q";
  const fb = document.createElement("div"); fb.className = "ktp-fb";
  const done = (ok, extra) => {
    if (it.done) return; it.done = 1; it.ok = ok; if (ok) R.right++;
    if (it.q && !isTeacher()) { try { skRecord(it.q, ok); } catch (e) {} try { if (!ok) wrongMark(it.q, true); } catch (e) {} }
    fb.innerHTML = `<div class="notice ${ok ? "good" : "bad"}" style="margin-top:12px"><b>${ok ? "Chính xác!" : "Chưa đúng."}</b> <span class="ktp-ex"></span></div>`;
    if (extra) { const sp = fb.querySelector(".ktp-ex"); sp.appendChild(extra); typeset(sp); }
    $("ktpProg").textContent = `Câu ${R.i + 1}/${R.items.length} · đúng ${R.right}`;
    $("ktpNext").hidden = false; $("ktpNext").textContent = R.i + 1 < R.items.length ? "Câu tiếp →" : "Xem kết quả"; $("ktpNext").focus();
  };
  const explain = (q, txt) => { const s = document.createElement("span"); const t = (txt ? txt + " " : "") + (q.explain || ""); if (t.trim()) rich(s, t); return s; };
  if (it.cz) {
    head.innerHTML = `<div class="hint">🧩 Điền vào chỗ trống (……) – kiến thức cần nhớ</div><div class="ktp-qt">${it.stem}</div>`;
    box.appendChild(head); typeset(head);
    const grid = document.createElement("div"); grid.className = "ktp-ch";
    it.opts.forEach((o, k) => {
      const b = document.createElement("button"); b.type = "button"; b.className = "ktp-opt"; b.innerHTML = `<b>${LETTERS[k]}.</b> <span>${o}</span>`;
      b.onclick = () => { if (it.done) return; const ok = k === it.ans; b.classList.add(ok ? "good" : "bad"); grid.children[it.ans].classList.add("good"); [...grid.children].forEach((x) => x.disabled = true); const sp = document.createElement("span"); sp.innerHTML = "Câu đầy đủ: " + it.full; done(ok, sp); };
      grid.appendChild(b);
    });
    box.append(grid, fb); typeset(grid);
    return;
  }
  if (it.ex) {
    const steps = Array.isArray(it.a) ? it.a.filter((x) => !x.startsWith("#") && !/^Vậy\b/.test(x)) : [];
    head.innerHTML = `<div class="hint">✍️ Tự kiểm tra – ví dụ trong bài${it.dt ? ": " + it.dt : ""} <span class="chip lv-de">Mức độ: Dễ</span></div><div class="ktp-qt">${it.q}</div><p class="hint">Em tự làm ra giấy theo từng bước. Bí ở đâu thì bấm “Gợi ý” để được hướng dẫn bước tiếp theo, làm xong bấm “Xem lời giải” để đối chiếu.</p>`;
    box.appendChild(head); typeset(head);
    const hints = []; if (it.m) hints.push(["Cách làm", it.m]); steps.forEach((x, k) => hints.push(["Bước " + (k + 1), ktpStepHint(x)]));
    const hl = document.createElement("ol"); hl.className = "ktp-hints"; hl.hidden = true;
    const sol = document.createElement("div"); sol.className = "ktp-sol"; sol.hidden = true; sol.innerHTML = `<b>Lời giải:</b> ` + ktSteps(it.a);
    const row = document.createElement("div"); row.className = "row"; row.style.gap = "8px";
    const hb = document.createElement("button"); hb.type = "button"; hb.className = "btn"; let hn = 0;
    const lab = () => { hb.textContent = hn ? `💡 Gợi ý tiếp (còn ${hints.length - hn})` : "💡 Gợi ý"; hb.hidden = hn >= hints.length; };
    lab();
    hb.onclick = () => { const [t, x] = hints[hn++]; const li = document.createElement("li"); li.innerHTML = `<b>${t}:</b> ${x}`; hl.appendChild(li); hl.hidden = false; typeset(li); it.hints = hn; lab(); };
    const see = document.createElement("button"); see.type = "button"; see.className = "btn"; see.textContent = "👀 Xem lời giải";
    const yes = document.createElement("button"); yes.type = "button"; yes.className = "btn primary"; yes.textContent = "✓ Em làm đúng"; yes.hidden = true;
    const no = document.createElement("button"); no.type = "button"; no.className = "btn"; no.textContent = "✗ Em làm chưa đúng"; no.hidden = true;
    see.onclick = () => { sol.hidden = false; typeset(sol); see.hidden = hb.hidden = true; yes.hidden = no.hidden = false; };
    yes.onclick = () => { yes.disabled = no.disabled = true; done(true); };
    no.onclick = () => { yes.disabled = no.disabled = true; const sp = document.createElement("span"); sp.textContent = "Không sao! Đọc kĩ lời giải từng bước, rồi thử tự làm lại ví dụ này mà không nhìn lời giải nhé."; done(false, sp); };
    row.append(hb, see, yes, no); box.append(hl, row, sol, fb);
    return;
  }
  const q = it.q, t = qType(q);
  const qt = document.createElement("div"); qt.className = "ktp-qt"; rich(qt, q.q, q.qImg); head.appendChild(qt); box.appendChild(head);
  if (t === "mc") {
    const ord = choiceOrder(q), grid = document.createElement("div"); grid.className = "ktp-ch";
    ord.forEach((oi, k) => {
      const b = document.createElement("button"); b.type = "button"; b.className = "ktp-opt";
      const lab = document.createElement("b"); lab.textContent = LETTERS[k] + ". "; const sp = document.createElement("span"); rich(sp, q.choices[oi], (q.choiceImgs || [])[oi], "sm");
      b.append(lab, sp);
      b.onclick = () => { if (it.done) return; const ok = oi === q.answer; b.classList.add(ok ? "good" : "bad"); grid.children[ord.indexOf(q.answer)].classList.add("good"); [...grid.children].forEach((x) => x.disabled = true); done(ok, explain(q, ok ? "" : "Đáp án đúng: " + LETTERS[ord.indexOf(q.answer)] + ".")); };
      grid.appendChild(b);
    });
    box.appendChild(grid);
  } else if (t === "tf") {
    const pick = q.choices.map(() => null), list = document.createElement("div"); list.className = "ktp-tf";
    q.choices.forEach((s, i) => {
      const r = document.createElement("div"); r.className = "ktp-tfr";
      const tx = document.createElement("span"); rich(tx, "abcdefgh"[i] + ") " + s);
      const bt = (v, l) => { const b = document.createElement("button"); b.type = "button"; b.className = "btn small"; b.textContent = l; b.onclick = () => { if (it.done) return; pick[i] = v; r.querySelectorAll("button").forEach((x) => x.classList.toggle("primary", x === b)); chk.disabled = pick.some((x) => x === null); }; return b; };
      r.append(tx, bt(true, "Đúng"), bt(false, "Sai")); list.appendChild(r);
    });
    const chk = document.createElement("button"); chk.type = "button"; chk.className = "btn primary"; chk.textContent = "Kiểm tra"; chk.disabled = true;
    chk.onclick = () => { const n = q.truth.filter((v, i) => pick[i] === v).length; [...list.children].forEach((r, i) => r.classList.add(pick[i] === q.truth[i] ? "good" : "bad")); chk.disabled = true; done(n === q.choices.length, explain(q, `Đúng ${n}/${q.choices.length} ý. Đáp án: ` + q.truth.map((v, i) => "abcdefgh"[i] + ") " + (v ? "Đ" : "S")).join(", ") + ".")); };
    box.append(list, chk);
  } else {
    const row = document.createElement("div"); row.className = "row"; row.style.gap = "8px";
    const inp = document.createElement("input"); inp.type = "text"; inp.placeholder = "Nhập đáp án"; inp.style.flex = "1 1 200px";
    const chk = document.createElement("button"); chk.type = "button"; chk.className = "btn primary"; chk.textContent = "Kiểm tra";
    const go = () => { if (it.done || !inp.value.trim()) return; const ok = checkShort(q, inp.value); inp.disabled = chk.disabled = true; done(ok, explain(q, ok ? "" : "Đáp án: " + q.answer + ".")); };
    chk.onclick = go; inp.onkeydown = (e) => { if (e.key === "Enter") go(); };
    row.append(inp, chk); box.appendChild(row); setTimeout(() => inp.focus(), 50);
  }
  box.appendChild(fb);
}
function ktpFinish() {
  const R = KTP.run; if (!R) return;
  const total = R.items.length, r = ktpSave(R.u, R.c, R.right, total), ok = total && R.right / total >= KTP_OK;
  $("ktpProg").textContent = `Đúng ${R.right}/${total}`;
  $("ktpNext").hidden = true;
  $("ktpBody").innerHTML = `<div class="ktp-res ${ok ? "good" : "bad"}"><div class="ktp-big">${ok ? "🎉" : "📖"}</div><h3>${ok ? "Em đã nắm vững bài này!" : "Em cần ôn thêm bài này"}</h3><p>Đúng <b>${R.right}/${total}</b> câu.${ok ? (r.first && !isTeacher() && total >= 3 ? ` Lần đầu vững bài: +${KTP_TOK} token.` : "") : ` Cần đúng ít nhất ${Math.ceil(KTP_OK * total)} câu. Đọc lại phần “Kiến thức cần nhớ” và các ví dụ rồi luyện lại nhé.`}</p>${isTeacher() ? `<p class="hint">Thầy cô đang làm thử: kết quả không được lưu.</p>` : ""}<div class="row" style="gap:8px;justify-content:center"><button type="button" class="btn primary" id="ktpAgain">Luyện lại</button><button type="button" class="btn" id="ktpDone">Về bài học</button></div></div>`;
  $("ktpAgain").onclick = () => { const { u, c } = R; ktpStart(u, c); };
  $("ktpDone").onclick = ktpClose;
}
function ktpClose() { $("ktpModal").hidden = true; const R = KTP.run; KTP.run = null; if (R && !$("view-learn").hidden && LN.s === "kt") ktRender(); }
$("ktpNext").addEventListener("click", () => { const R = KTP.run; if (!R) return; if (R.i + 1 < R.items.length) { R.i++; ktpShow(); } else ktpFinish(); });
$("ktpClose").addEventListener("click", ktpClose);
if (window.__MOCK) window.__ktp = { items: ktpItems, bankFor: ktpBankFor, mine: ktpMine, cz: ktpCloze, KTP, kts: () => KTS(), set: (s) => { curSubject = s; }, skAll: (a) => { SK.all = a; } };

