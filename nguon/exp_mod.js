/* =================== Xuất đề kiểm tra: Word (.docx, công thức Equation sửa được) và PDF =================== */
let xpExam = null, xpSave = (n, b) => saveFile(n, b);
const XP_FONT = "Times New Roman";
const xpEscX = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c])).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, "");
const xpNum = (x) => (Math.round((+x || 0) * 1000) / 1000).toLocaleString("vi-VN", { maximumFractionDigits: 3 });
const XP_ROMAN = ["I", "II", "III", "IV", "V"];
/* bộ sinh số ngẫu nhiên có hạt giống: cùng đề + cùng mã đề luôn ra cùng thứ tự */
function xpRng(seed) { let h = 2166136261; for (const c of String(seed)) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return () => { h += 0x6D2B79F5; let t = h; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function xpShuf(a, rnd) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
/* Văn bản có $…$ → các đoạn chữ / công thức / xuống dòng */
function xpSegs(text) {
  const out = [], s = String(text ?? ""), re = /\$\$([\s\S]+?)\$\$|\$([^$]+?)\$|\\\(([\s\S]+?)\\\)|\\\[([\s\S]+?)\\\]/g;
  let last = 0, m;
  const pushT = (t) => t.split("\n").forEach((x, i) => { if (i) out.push({ br: 1 }); if (x) out.push({ t: x }); });
  while ((m = re.exec(s))) { if (m.index > last) pushT(s.slice(last, m.index)); out.push({ m: (m[1] ?? m[2] ?? m[3] ?? m[4]).trim() }); last = re.lastIndex; }
  if (last < s.length) pushT(s.slice(last));
  return out;
}
const xpPlain = (t) => String(t ?? "").replace(/\$+/g, "");
function xpSubject(qs) {
  const c = {}; qs.forEach((q) => { const s = q.subject || ""; if (s) c[s] = (c[s] || 0) + 1; });
  const top = Object.entries(c).sort((a, b) => b[1] - a[1])[0];
  return top ? top[0] : (typeof curSubject !== "undefined" ? curSubject : "");
}
function xpGrade(e, qs) {
  const g = exClassesOf(e).map((c) => exGradeOf(c) || (exClsKey(c).match(/^(6|7|8|9|10|11|12)(?!\d)/) || [])[1]).find(Boolean);
  if (g) return g;
  const c = {}; qs.forEach((q) => { if (q.grade) c[q.grade] = (c[q.grade] || 0) + 1; });
  const top = Object.entries(c).sort((a, b) => b[1] - a[1])[0]; return top ? top[0] : "";
}
/* ---- Dựng nội dung chung (khối) cho cả Word và PDF ---- */
/* khối: {k:"p", r:[đoạn], al, b, i, sz, ind, sp}, {k:"tbl", rows:[[{r, b, al, sh}]], w:[tỉ lệ], bd}, {k:"grp", items}, {k:"pb"}, {k:"sec", foot} */
const xpP = (r, o = {}) => ({ k: "p", r: typeof r === "string" ? [{ t: r }] : r, ...o });
function xpVersions(e, o) {
  const qs = exQs(e), types = ["mc", "tf", "short", "essay"];
  const total = qs.reduce((s, q) => s + exWeight(e, q), 0) || 1, scale = 10 / total;
  const vs = [];
  for (let v = 0; v < o.codes; v++) {
    const code = String(101 + v), rnd = xpRng((e.id || e.title || "") + ":" + code), mix = v > 0 && o.shuffle;
    const parts = [];
    for (const t of types) {
      let items = qs.filter((q) => qType(q) === t);
      if (!items.length) continue;
      if (mix) items = xpShuf(items, rnd);
      parts.push({ t, items: items.map((q) => {
        let ord = q.choices.map((_, i) => i);
        if (mix && t === "mc" && !q.choices.some((c) => FIXED.test(c))) ord = xpShuf(ord, rnd);
        return { q, ord, pts: exWeight(e, q) * scale };
      }) });
    }
    vs.push({ code, parts });
  }
  return { vs, scale, total };
}
function xpHead(e, o, code) {
  const kind = (EX_KINDS[e.kind] || EX_KINDS.tx)[0];
  const left = [xpP([{ t: (o.school || "TRƯỜNG ………………………………").toUpperCase(), b: 1 }], { al: "c" }), xpP([{ t: "––––––––––" }], { al: "c" })];
  if (o.codes > 1 || o.showCode) left.push(xpP([{ t: "Mã đề: " + code, b: 1 }], { al: "c" }));
  const right = [xpP([{ t: "ĐỀ KIỂM TRA " + kind.toUpperCase(), b: 1 }], { al: "c" }),
    xpP([{ t: "Môn: " + (o.subj || "………") + (o.grade ? " – Lớp " + o.grade : ""), b: 1 }], { al: "c" }),
    xpP([{ t: "Thời gian làm bài: " + (+e.duration || 45) + " phút (không kể thời gian phát đề)", i: 1 }], { al: "c" })];
  const out = [{ k: "tbl", w: [40, 60], bd: 0, rows: [[{ c: left }, { c: right }]] }];
  if (e.title && !/^đề kiểm tra$/i.test(e.title.trim())) out.push(xpP([{ t: e.title, b: 1 }], { al: "c", sp: 6 }));
  out.push(xpP("Họ và tên: ……………………………………………………   Lớp: …………", { sp: 8 }));
  return out;
}
function xpPartTitle(p, idx, n, pts) {
  const R = XP_ROMAN[idx] || String(idx + 1), last = n > 1 ? `từ câu 1 đến câu ${n}` : "câu 1";
  const tx = {
    mc: [`PHẦN ${R}. Câu trắc nghiệm nhiều phương án lựa chọn.`, ` Học sinh trả lời ${last}. Mỗi câu hỏi học sinh chỉ chọn một phương án.`],
    tf: [`PHẦN ${R}. Câu trắc nghiệm đúng sai.`, ` Học sinh trả lời ${last}. Trong mỗi ý a), b), c), d) ở mỗi câu, học sinh chọn đúng hoặc sai.`],
    short: [`PHẦN ${R}. Câu trắc nghiệm trả lời ngắn.`, ` Học sinh trả lời ${last}.`],
    essay: [`PHẦN ${R}. Tự luận.`, ""],
  }[p.t];
  return xpP([{ t: tx[0], b: 1 }, { t: tx[1] }, { t: ` (${xpNum(pts)} điểm)`, i: 1 }], { sp: 6, kn: 1 });
}
/* bố cục phương án: 4 cột / 2 cột / 1 cột theo độ dài */
function xpChoiceCols(q, ord) {
  const len = (i) => xpPlain(q.choices[i]).length + ((q.choiceImgs || [])[i] ? 40 : 0);
  const m = Math.max(...ord.map(len));
  return m <= 22 ? 4 : m <= 50 ? 2 : 1;
}
function xpQBlocks(p, it, n, o) {
  const q = it.q, lab = [{ t: `Câu ${n}`, b: 1 }, ...(p.t === "essay" ? [{ t: ` (${xpNum(it.pts)} điểm)`, b: 1, i: 1 }] : []), { t: ". ", b: 1 }];
  const items = [xpP(lab.concat(xpSegs(q.q)), { al: "j" })];
  if (q.qImg) items.push(xpP([{ img: q.qImg, maxw: 0.7 }], { al: "c" }));
  if (p.t === "mc") {
    const cols = xpChoiceCols(q, it.ord), cells = it.ord.map((oi, k) => ({ r: [{ t: LETTERS[k] + ". ", b: 1 }].concat(xpSegs(q.choices[oi]), (q.choiceImgs || [])[oi] ? [{ br: 1 }, { img: q.choiceImgs[oi], maxw: 0.9 / cols }] : []) }));
    const rows = []; for (let i = 0; i < cells.length; i += cols) { const row = cells.slice(i, i + cols); while (row.length < cols) row.push({ r: [] }); rows.push(row); }
    items.push({ k: "tbl", w: Array(cols).fill(100 / cols), bd: 0, ind: 1, rows });
  } else if (p.t === "tf") {
    q.choices.forEach((c, i) => items.push(xpP([{ t: "abcdefgh"[i] + ") ", b: 1 }].concat(xpSegs(c)), { ind: 1, al: "j" })));
  } else if (p.t === "essay" && o.lines) {
    const k = Math.max(3, Math.min(12, Math.round(it.pts * 4)));
    for (let i = 0; i < k; i++) items.push({ k: "line" });
  }
  return { k: "grp", items };
}
function xpExamBlocks(e, o, ver) {
  const out = xpHead(e, o, ver.code);
  ver.parts.forEach((p, idx) => {
    out.push(xpPartTitle(p, idx, p.items.length, p.items.reduce((s, it) => s + it.pts, 0)));
    p.items.forEach((it, i) => out.push(xpQBlocks(p, it, i + 1, o)));
  });
  out.push(xpP([{ t: "––––––––– HẾT –––––––––", b: 1 }], { al: "c", sp: 10 }));
  out.push(xpP([{ t: "Học sinh không được sử dụng tài liệu. Giáo viên coi kiểm tra không giải thích gì thêm.", i: 1, sz: 11 }], { al: "c" }));
  return out;
}
const xpCell = (r, o = {}) => ({ r: typeof r === "string" ? [{ t: r }] : r, al: "c", ...o });
function xpKeyBlocks(e, o, ver, scaleInfo) {
  const out = [xpP([{ t: "ĐÁP ÁN VÀ HƯỚNG DẪN CHẤM", b: 1, sz: 14 }], { al: "c" }),
    xpP([{ t: (e.title || "Đề kiểm tra") + (o.codes > 1 ? " – Mã đề " + ver.code : ""), b: 1 }], { al: "c", sp: 6 })];
  ver.parts.forEach((p, idx) => {
    const R = XP_ROMAN[idx] || String(idx + 1), sum = p.items.reduce((s, it) => s + it.pts, 0);
    const name = { mc: "Trắc nghiệm nhiều phương án lựa chọn", tf: "Trắc nghiệm đúng sai", short: "Trắc nghiệm trả lời ngắn", essay: "Tự luận" }[p.t];
    let note = "";
    if (p.t === "mc") note = `Mỗi câu trả lời đúng được ${xpNum(p.items[0].pts)} điểm.`;
    if (p.t === "tf") note = e.scoring !== "equal" ? `Mỗi câu tối đa ${xpNum(p.items[0].pts)} điểm: đúng 1 ý được ${xpNum(p.items[0].pts * 0.1)} điểm; đúng 2 ý được ${xpNum(p.items[0].pts * 0.25)} điểm; đúng 3 ý được ${xpNum(p.items[0].pts * 0.5)} điểm; đúng cả 4 ý được ${xpNum(p.items[0].pts)} điểm.` : `Mỗi ý đúng được ${xpNum(p.items[0].pts / 4)} điểm.`;
    if (p.t === "short") note = `Mỗi câu trả lời đúng được ${xpNum(p.items[0].pts)} điểm.`;
    out.push(xpP([{ t: `PHẦN ${R}. ${name}`, b: 1 }, { t: ` (${xpNum(sum)} điểm). `, i: 1 }, { t: note }], { sp: 6, kn: 1 }));
    if (p.t === "mc") {
      const per = 10;
      for (let i = 0; i < p.items.length; i += per) {
        const sl = p.items.slice(i, i + per);
        out.push({ k: "tbl", bd: 1, w: [16].concat(Array(per).fill(84 / per)), rows: [
          [xpCell("Câu", { b: 1, sh: 1 })].concat(Array.from({ length: per }, (_, k) => xpCell(sl[k] ? String(i + k + 1) : "", { b: 1, sh: 1 }))),
          [xpCell("Đáp án", { b: 1 })].concat(Array.from({ length: per }, (_, k) => xpCell(sl[k] ? LETTERS[sl[k].ord.indexOf(sl[k].q.answer)] || "?" : ""))),
        ] });
      }
    } else if (p.t === "tf") {
      const rows = [[xpCell("Câu", { b: 1, sh: 1 }), xpCell("Ý", { b: 1, sh: 1 }), xpCell("Đáp án (Đ/S)", { b: 1, sh: 1 })]];
      p.items.forEach((it, i) => it.q.choices.forEach((_, j) => rows.push([xpCell(j ? "" : String(i + 1), { b: 1 }), xpCell("abcdefgh"[j] + ")"), xpCell(it.q.truth[j] ? "Đ" : "S", { b: 1 })])));
      out.push({ k: "tbl", bd: 1, w: [20, 20, 60], rows });
    } else if (p.t === "short") {
      const rows = [[xpCell("Câu", { b: 1, sh: 1 }), xpCell("Đáp án", { b: 1, sh: 1 })]];
      p.items.forEach((it, i) => rows.push([xpCell(String(i + 1), { b: 1 }), xpCell([].concat(...[it.q.answer, ...(it.q.alts || [])].filter((x) => String(x ?? "").trim()).map((x, k) => (k ? [{ t: " hoặc ", i: 1 }] : []).concat(xpSegs(x)))))]));
      out.push({ k: "tbl", bd: 1, w: [20, 80], rows });
    } else {
      const rows = [[xpCell("Câu", { b: 1, sh: 1 }), xpCell("Nội dung", { b: 1, sh: 1 }), xpCell("Điểm", { b: 1, sh: 1 })]];
      p.items.forEach((it, i) => {
        const q = it.q, rub = Array.isArray(q.rubric) ? q.rubric : [], rsum = rub.reduce((s, x) => s + (+x.p || 0), 0) || 1;
        const guide = String(q.answer || "").trim();
        const c = guide ? xpSegs(guide) : [{ t: "Giáo viên chấm theo đáp án của tổ chuyên môn.", i: 1 }];
        rows.push([xpCell(String(i + 1), { b: 1 }), { r: c, al: "l" }, xpCell(xpNum(it.pts), { b: 1 })]);
        rub.forEach((x) => rows.push([xpCell(""), { r: [{ t: "– " }].concat(xpSegs(x.t || x.kw)), al: "l" }, xpCell(xpNum(it.pts * (+x.p || 0) / rsum))]));
      });
      out.push({ k: "tbl", bd: 1, w: [12, 72, 16], rows });
    }
  });
  if (o.explain) {
    const has = ver.parts.some((p) => p.items.some((it) => String(it.q.explain || "").trim()));
    if (has) {
      out.push(xpP([{ t: "LỜI GIẢI CHI TIẾT", b: 1 }], { al: "c", sp: 10 }));
      ver.parts.forEach((p, idx) => p.items.forEach((it, i) => {
        const ex = String(it.q.explain || "").trim(); if (!ex) return;
        out.push({ k: "grp", items: [xpP([{ t: `Phần ${XP_ROMAN[idx]} – Câu ${i + 1}. `, b: 1 }].concat(xpSegs(ex)), { al: "j" })] });
      }));
    }
  }
  return out;
}
function xpDoc(e, o) {
  const { vs } = xpVersions(e, o), secs = [];
  for (const v of vs) secs.push({ foot: `Mã đề ${v.code}`, blocks: xpExamBlocks(e, o, v) });
  if (o.key) for (const v of vs) secs.push({ foot: "Đáp án" + (o.codes > 1 ? " – Mã đề " + v.code : ""), blocks: xpKeyBlocks(e, o, v) });
  return secs;
}
/* ---- Ảnh: tải về, đổi sang PNG để Word/PDF dùng được ---- */
const xpImgCache = new Map();
async function xpImg(src) {
  src = safeSrc(src); if (!src) return null;
  if (xpImgCache.has(src)) return xpImgCache.get(src);
  const pr = (async () => {
    try {
      const blob = src.startsWith("data:") ? await (await fetch(src)).blob() : await (await fetch(src)).blob();
      const url = URL.createObjectURL(blob);
      const im = new Image(); im.src = url; await im.decode();
      let w = im.naturalWidth || 300, h = im.naturalHeight || 200; const k = Math.min(1, 1600 / w); w = Math.round(w * k); h = Math.round(h * k);
      const cv = document.createElement("canvas"); cv.width = w; cv.height = h; const g = cv.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, w, h); g.drawImage(im, 0, 0, w, h);
      URL.revokeObjectURL(url);
      const dataUrl = cv.toDataURL("image/png"), bin = atob(dataUrl.split(",")[1]), bytes = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      return { w, h, dataUrl, bytes };
    } catch (er) { return null; }
  })();
  xpImgCache.set(src, pr); return pr;
}
async function xpPreload(secs) {
  const srcs = new Set();
  const walk = (b) => { if (!b) return; if (b.k === "grp") b.items.forEach(walk); else if (b.k === "tbl") b.rows.forEach((r) => r.forEach((c) => (c.c || []).forEach(walk) || (c.r || []).forEach((x) => x.img && srcs.add(x.img)))); else if (b.r) b.r.forEach((x) => x.img && srcs.add(x.img)); };
  secs.forEach((s) => s.blocks.forEach(walk));
  await Promise.all([...srcs].map(xpImg));
}
/* ---- Công thức: TeX → MathML (MathJax) → OMML (Word Equation) ---- */
const XP_NARY = "∑∏∐∫∬∭∮⋃⋂⋁⋀";
function xpOmml(tex, asTable) {
  let mml;
  try { mml = window.MathJax.tex2mml(tex, { display: false }); } catch (er) { return null; }
  const doc = new DOMParser().parseFromString(mml.replace(/&nbsp;/g, "&#160;"), "application/xml");
  if (doc.getElementsByTagName("parsererror").length) return null;
  const K = (el) => [...el.children];
  const run = (txt, sty, nor) => `<m:r><m:rPr>${nor ? "<m:nor/>" : ""}${sty ? `<m:sty m:val="${sty}"/>` : ""}</m:rPr><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t xml:space="preserve">${xpEscX(txt)}</m:t></m:r>`;
  const e = (x) => `<m:e>${x}</m:e>`;
  const naryOf = (el) => { const b = K(el)[0]; if (!b || b.localName !== "mo") return ""; const c = b.textContent.trim(); return c.length === 1 && XP_NARY.includes(c) ? c : ""; };
  const seq = (nodes) => {
    let s = "";
    for (let i = 0; i < nodes.length; i++) {
      const n = nodes[i], ln = n.localName, ch = /^(munderover|munder|mover|msubsup|msub|msup)$/.test(ln) ? naryOf(n) : "";
      if (ch) {
        const k = K(n), sub = /munder|msub/.test(ln) ? cv(k[1]) : "", sup = ln === "mover" || ln === "msup" ? cv(k[1]) : ln === "munderover" || ln === "msubsup" ? cv(k[2]) : "";
        const lim = /^mu/.test(ln) ? "undOvr" : "subSup";
        const body = i + 1 < nodes.length ? cv(nodes[++i]) : "";
        s += `<m:nary><m:naryPr><m:chr m:val="${ch}"/><m:limLoc m:val="${lim}"/>${sub ? "" : '<m:subHide m:val="1"/>'}${sup ? "" : '<m:supHide m:val="1"/>'}</m:naryPr><m:sub>${sub}</m:sub><m:sup>${sup}</m:sup>${e(body)}</m:nary>`;
      } else s += cv(n);
    }
    return s;
  };
  const fenceMo = (n) => n && n.localName === "mo" && (n.getAttribute("fence") === "true" || /OPEN|CLOSE/.test(n.getAttribute("data-mjx-texclass") || "") && n.getAttribute("stretchy") !== "false");
  function cv(n) {
    if (!n) return "";
    const ln = n.localName, k = K(n);
    switch (ln) {
      case "math": case "mstyle": case "mpadded": case "menclose": case "mtd": case "merror": return seq(k);
      case "semantics": return k.length ? cv(k[0]) : "";
      case "mphantom": case "annotation": case "annotation-xml": case "none": case "mprescripts": return "";
      case "mrow": case "TeXAtom": {
        if (k.length >= 2 && fenceMo(k[0]) && fenceMo(k[k.length - 1]) && k[0].getAttribute("data-mjx-texclass") !== "CLOSE") {
          const b = k[0].textContent.trim(), en = k[k.length - 1].textContent.trim();
          return `<m:d><m:dPr><m:begChr m:val="${xpEscX(b)}"/><m:endChr m:val="${xpEscX(en)}"/></m:dPr>${e(seq(k.slice(1, -1)))}</m:d>`;
        }
        return seq(k);
      }
      case "mi": { const t = n.textContent, v = n.getAttribute("mathvariant"); return run(t, v === "bold" ? "b" : v === "normal" || t.length > 1 ? "p" : "", 0); }
      case "mn": return run(n.textContent, "p");
      case "mo": { const t = n.textContent; return t === "\u2061" || t === "\u2062" ? "" : run(t, "p"); }
      case "mtext": case "ms": return run(n.textContent.replace(/\u00a0/g, " "), "p", 1);
      case "mspace": { const w = parseFloat(n.getAttribute("width") || "0"); return w > 0.2 ? run(" ", "p") : ""; }
      case "mfrac": { const nb = /^0/.test(n.getAttribute("linethickness") || ""); return `<m:f>${nb ? '<m:fPr><m:type m:val="noBar"/></m:fPr>' : ""}<m:num>${cv(k[0])}</m:num><m:den>${cv(k[1])}</m:den></m:f>`; }
      case "msup": return `<m:sSup>${e(cv(k[0]))}<m:sup>${cv(k[1])}</m:sup></m:sSup>`;
      case "msub": return `<m:sSub>${e(cv(k[0]))}<m:sub>${cv(k[1])}</m:sub></m:sSub>`;
      case "msubsup": return `<m:sSubSup>${e(cv(k[0]))}<m:sub>${cv(k[1])}</m:sub><m:sup>${cv(k[2])}</m:sup></m:sSubSup>`;
      case "msqrt": return `<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/>${e(seq(k))}</m:rad>`;
      case "mroot": return `<m:rad><m:deg>${cv(k[1])}</m:deg>${e(cv(k[0]))}</m:rad>`;
      case "mover": case "munder": {
        const acc = k[1] && k[1].localName === "mo" ? k[1].textContent.trim() : "";
        if (ln === "mover" && acc && /^[\u2192\u20d7\u02c6\u005e\u02dc\u007e\u00af\u203e\u2015\u2212\u02d9\u00a8\u2190\u2194\u0302\u0303\u0304\u0307]$/.test(acc)) {
          if (/^[\u00af\u203e\u2015\u2212\u0304]$/.test(acc)) return `<m:bar><m:barPr><m:pos m:val="top"/></m:barPr>${e(cv(k[0]))}</m:bar>`;
          return `<m:acc><m:accPr><m:chr m:val="${xpEscX(acc === "^" ? "\u0302" : acc === "~" ? "\u0303" : acc)}"/></m:accPr>${e(cv(k[0]))}</m:acc>`;
        }
        if (ln === "munder" && acc && /^[\u00af\u203e\u2015_\u2212]$/.test(acc)) return `<m:bar><m:barPr><m:pos m:val="bot"/></m:barPr>${e(cv(k[0]))}</m:bar>`;
        return ln === "mover" ? `<m:limUpp>${e(cv(k[0]))}<m:lim>${cv(k[1])}</m:lim></m:limUpp>` : `<m:limLow>${e(cv(k[0]))}<m:lim>${cv(k[1])}</m:lim></m:limLow>`;
      }
      case "munderover": return `<m:limUpp>${e(`<m:limLow>${e(cv(k[0]))}<m:lim>${cv(k[1])}</m:lim></m:limLow>`)}<m:lim>${cv(k[2])}</m:lim></m:limUpp>`;
      case "mtable": {
        const rows = k.filter((r) => /mtr|mlabeledtr/.test(r.localName)), nc = Math.max(1, ...rows.map((r) => K(r).length));
        const al = (n.getAttribute("columnalign") || "").split(/\s+/)[0] === "left" ? "left" : "center";
        return `<m:m><m:mPr><m:mcs><m:mc><m:mcPr><m:count m:val="${nc}"/><m:mcJc m:val="${al}"/></m:mcPr></m:mc></m:mcs></m:mPr>${rows.map((r) => { const c = K(r); while (c.length < nc) c.push(null); return `<m:mr>${c.map((x) => e(x ? cv(x) : "")).join("")}</m:mr>`; }).join("")}</m:m>`;
      }
      case "mmultiscripts": return seq(k);
      default: return k.length ? seq(k) : n.textContent ? run(n.textContent, "p") : "";
    }
  }
  if (asTable) {
    const t = doc.getElementsByTagName("mtable")[0]; if (!t) return null;
    return K(t).filter((r) => /mtr|mlabeledtr/.test(r.localName)).map((r) => K(r).map((c) => {
      const plain = [...c.getElementsByTagName("*")].every((x) => /^(mtext|mn|mrow|mstyle|mtd|TeXAtom|mo)$/.test(x.localName)) && !c.getElementsByTagName("mo").length;
      return plain ? { t: c.textContent.replace(/\u00a0/g, " ").trim() } : { om: `<m:oMath>${cv(c)}</m:oMath>` };
    }));
  }
  return `<m:oMath>${cv(doc.documentElement)}</m:oMath>`;
}
/* bảng kẻ khung viết bằng \begin{array}{|c|c|}…\hline → in thành bảng thật */
const xpIsGrid = (tex) => /^\s*\\begin\{array\}\s*\{[^}]*\|/.test(tex) || /^\s*\\begin\{array\}[\s\S]*\\hline[\s\S]*\\end\{array\}\s*$/.test(tex);
/* ---- Gói .docx: zip không nén ---- */
let xpCrcT = null;
function xpCrc(u8) {
  if (!xpCrcT) { xpCrcT = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; xpCrcT[n] = c >>> 0; } }
  let c = 0xFFFFFFFF; for (let i = 0; i < u8.length; i++) c = xpCrcT[(c ^ u8[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0;
}
async function xpDeflate(u8) {
  if (typeof CompressionStream === "undefined") return null;
  try { return new Uint8Array(await new Response(new Blob([u8]).stream().pipeThrough(new CompressionStream("deflate-raw"))).arrayBuffer()); } catch (er) { return null; }
}
async function xpZip(files) {
  const enc = new TextEncoder(), parts = [], cen = []; let off = 0;
  for (const [name, data] of files) {
    const nm = enc.encode(name), raw = typeof data === "string" ? enc.encode(data) : data, crc = xpCrc(raw);
    const z = /\.png$/.test(name) ? null : await xpDeflate(raw), d = z && z.length < raw.length ? z : raw, meth = d === raw ? 0 : 8;
    const h = new DataView(new ArrayBuffer(30));
    h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x0800, true); h.setUint16(8, meth, true); h.setUint32(10, 0x00210000, true);
    h.setUint32(14, crc, true); h.setUint32(18, d.length, true); h.setUint32(22, raw.length, true); h.setUint16(26, nm.length, true); h.setUint16(28, 0, true);
    parts.push(new Uint8Array(h.buffer), nm, d);
    const c = new DataView(new ArrayBuffer(46));
    c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(8, 0x0800, true); c.setUint16(10, meth, true); c.setUint32(12, 0x00210000, true);
    c.setUint32(16, crc, true); c.setUint32(20, d.length, true); c.setUint32(24, raw.length, true); c.setUint16(28, nm.length, true); c.setUint32(42, off, true);
    cen.push(new Uint8Array(c.buffer), nm);
    off += 30 + nm.length + d.length;
  }
  const csize = cen.reduce((s, x) => s + x.length, 0), end = new DataView(new ArrayBuffer(22));
  end.setUint32(0, 0x06054b50, true); end.setUint16(8, files.length, true); end.setUint16(10, files.length, true); end.setUint32(12, csize, true); end.setUint32(16, off, true);
  return new Blob([...parts, ...cen, new Uint8Array(end.buffer)], { type: "application/vnd.openxmlformats-officedocument.wordprocessingml.document" });
}
async function xpDocx(secs) {
  await mathReady();
  await xpPreload(secs);
  const media = [], mediaIdx = new Map(); let picId = 0;
  const CW = 9354; /* chiều rộng vùng chữ (twip): A4 – lề 2,5 cm + 2 cm */
  const rPr = (x, sz) => `<w:rPr>${x.b ? "<w:b/>" : ""}${x.i ? "<w:i/>" : ""}${x.u ? '<w:u w:val="single"/>' : ""}${(x.sz || sz) ? `<w:sz w:val="${(x.sz || sz) * 2}"/><w:szCs w:val="${(x.sz || sz) * 2}"/>` : ""}</w:rPr>`;
  const imgXml = async (x, wTw) => {
    const im = await xpImg(x.img); if (!im) return `<w:r><w:t>[Hình]</w:t></w:r>`;
    let rid = mediaIdx.get(x.img); if (!rid) { rid = "rIdImg" + (media.length + 1); media.push({ rid, bytes: im.bytes, name: `image${media.length + 1}.png` }); mediaIdx.set(x.img, rid); }
    const maxPx = Math.round(wTw / 15 * (x.maxw || 0.7)), k = Math.min(1, maxPx / im.w, 300 / im.h * 1.6), cx = Math.round(im.w * k * 9525), cy = Math.round(im.h * k * 9525), id = ++picId;
    return `<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="${cx}" cy="${cy}"/><wp:docPr id="${id}" name="Hình ${id}"/><a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr><pic:cNvPr id="${id}" name="image${id}.png"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="${rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="${cx}" cy="${cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>`;
  };
  const runs = async (r, p, wTw) => {
    let s = "";
    for (const x of r) {
      if (x.br) s += "<w:r><w:br/></w:r>";
      else if (x.img) s += await imgXml(x, wTw);
      else if (x.m != null) { const om = xpOmml(x.m); s += om || `<w:r>${rPr(p)}<w:t xml:space="preserve">${xpEscX(x.m)}</w:t></w:r>`; }
      else if (x.t) s += `<w:r>${rPr({ ...x, b: x.b || p.b, i: x.i || p.i }, p.sz)}<w:t xml:space="preserve">${xpEscX(x.t)}</w:t></w:r>`;
    }
    return s;
  };
  const grid = (rows, wTw) => {
    const nc = Math.max(1, ...rows.map((r) => r.length)), w = Math.min(wTw, nc * 1500), cw = Math.floor(w / nc);
    const bd = ["top", "left", "bottom", "right", "insideH", "insideV"].map((x) => `<w:${x} w:val="single" w:sz="4" w:space="0" w:color="000000"/>`).join("");
    return `<w:tbl><w:tblPr><w:tblW w:w="${cw * nc}" w:type="dxa"/><w:jc w:val="center"/><w:tblBorders>${bd}</w:tblBorders><w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>${Array(nc).fill(`<w:gridCol w:w="${cw}"/>`).join("")}</w:tblGrid>` +
      rows.map((r) => `<w:tr><w:trPr><w:cantSplit/></w:trPr>${Array.from({ length: nc }, (_, i) => { const c = r[i] || { t: "" }; return `<w:tc><w:tcPr><w:tcW w:w="${cw}" w:type="dxa"/><w:vAlign w:val="center"/></w:tcPr><w:p><w:pPr><w:spacing w:before="20" w:after="20"/><w:jc w:val="center"/></w:pPr>${c.om || (c.t ? `<w:r><w:t xml:space="preserve">${xpEscX(c.t)}</w:t></w:r>` : "")}</w:p></w:tc>`; }).join("")}</w:tr>`).join("") + `</w:tbl>`;
  };
  const para = async (p, keep, wTw = CW) => {
    const gi = p.r.findIndex((x) => x.m != null && xpIsGrid(x.m));
    if (gi >= 0) {
      const rows = xpOmml(p.r[gi].m, true);
      if (rows && rows.length) {
        const trim = (a) => { a = a.slice(); while (a.length && a[0].br) a.shift(); while (a.length && a[a.length - 1].br) a.pop(); return a; };
        const before = trim(p.r.slice(0, gi)), after = trim(p.r.slice(gi + 1));
        return (before.length ? await para({ ...p, r: before }, true, wTw) : "") + grid(rows, wTw) + (after.length ? await para({ ...p, r: after, sp: 0 }, keep, wTw) : '<w:p><w:pPr><w:spacing w:after="0" w:line="120" w:lineRule="exact"/></w:pPr></w:p>');
      }
    }
    const jc = { c: "center", r: "right", j: "both" }[p.al];
    const ppr = `<w:pPr>${keep ? "<w:keepNext/>" : ""}<w:spacing w:before="${(p.sp || 0) * 20}" w:after="40"/>${p.ind ? '<w:ind w:left="284"/>' : ""}${jc ? `<w:jc w:val="${jc}"/>` : ""}</w:pPr>`;
    return `<w:p>${ppr}${await runs(p.r, p, wTw)}</w:p>`;
  };
  const table = async (t, keep) => {
    const avail = CW - (t.ind ? 284 : 0), ws = t.w.map((x) => Math.round(avail * x / 100));
    const bd = t.bd ? ["top", "left", "bottom", "right", "insideH", "insideV"].map((s) => `<w:${s} w:val="single" w:sz="4" w:space="0" w:color="000000"/>`).join("") : ["top", "left", "bottom", "right", "insideH", "insideV"].map((s) => `<w:${s} w:val="nil"/>`).join("");
    let s = `<w:tbl><w:tblPr><w:tblW w:w="${avail}" w:type="dxa"/>${t.ind ? '<w:tblInd w:w="284" w:type="dxa"/>' : ""}<w:tblBorders>${bd}</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="${t.bd ? 80 : 0}" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>${ws.map((w) => `<w:gridCol w:w="${w}"/>`).join("")}</w:tblGrid>`;
    for (const row of t.rows) {
      s += `<w:tr><w:trPr><w:cantSplit/></w:trPr>`;
      for (let i = 0; i < row.length; i++) {
        const c = row[i];
        s += `<w:tc><w:tcPr><w:tcW w:w="${ws[i]}" w:type="dxa"/>${c.sh ? '<w:shd w:val="clear" w:color="auto" w:fill="E7E6E6"/>' : ""}</w:tcPr>`;
        if (c.c) { for (const p of c.c) s += await para(p, false, ws[i]); }
        else s += await para({ r: c.r || [], al: c.al, b: c.b }, keep, ws[i]);
        s += `</w:tc>`;
      }
      s += `</w:tr>`;
    }
    return s + `</w:tbl>`;
  };
  const block = async (b, keep) => {
    if (b.k === "p") return para(b, keep || !!b.kn);
    if (b.k === "tbl") return (await table(b, keep)) + (keep ? "" : '<w:p><w:pPr><w:spacing w:after="0" w:line="120" w:lineRule="exact"/></w:pPr></w:p>');
    if (b.k === "line") return `<w:p><w:pPr>${keep ? "<w:keepNext/>" : ""}<w:pBdr><w:bottom w:val="dotted" w:sz="6" w:space="1" w:color="000000"/><w:between w:val="dotted" w:sz="6" w:space="1" w:color="000000"/></w:pBdr><w:spacing w:before="0" w:after="0" w:line="400" w:lineRule="exact"/></w:pPr></w:p>`;
    if (b.k === "grp") { let s = ""; for (let i = 0; i < b.items.length; i++) s += await block(b.items[i], i < b.items.length - 1 && b.items.length < 8); return s; }
    return "";
  };
  const foots = [];
  let body = "";
  for (let si = 0; si < secs.length; si++) {
    const sec = secs[si];
    for (const b of sec.blocks) body += await block(b, false);
    const fid = "rIdFt" + (si + 1); foots.push({ fid, text: sec.foot });
    const sect = `<w:sectPr><w:footerReference w:type="default" r:id="${fid}"/><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1418" w:header="567" w:footer="567" w:gutter="0"/><w:pgNumType w:start="1"/></w:sectPr>`;
    body += si < secs.length - 1 ? `<w:p><w:pPr>${sect}</w:pPr></w:p>` : sect;
  }
  const NS = `xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"`;
  const fld = (code) => `<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> ${code} </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>`;
  const files = [
    ["[Content_Types].xml", `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/><Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>${foots.map((f, i) => `<Override PartName="/word/footer${i + 1}.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>`).join("")}</Types>`],
    ["_rels/.rels", `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>`],
    ["word/styles.xml", `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="${XP_FONT}" w:hAnsi="${XP_FONT}" w:eastAsia="${XP_FONT}" w:cs="${XP_FONT}"/><w:sz w:val="26"/><w:szCs w:val="26"/><w:lang w:val="vi-VN"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="40" w:line="276" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style><w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:tblPr><w:tblCellMar><w:left w:w="108" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style></w:styles>`],
    ["word/settings.xml", `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"><w:updateFields w:val="false"/><m:mathPr><m:mathFont m:val="Cambria Math"/><m:dispDef/><m:lMargin m:val="0"/><m:rMargin m:val="0"/><m:defJc m:val="left"/><m:wrapIndent m:val="1440"/><m:intLim m:val="subSup"/><m:naryLim m:val="undOvr"/></m:mathPr><w:defaultTabStop w:val="720"/><w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>`],
    ["word/document.xml", `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document ${NS}><w:body>${body}</w:body></w:document>`],
  ];
  foots.forEach((f, i) => files.push([`word/footer${i + 1}.xml`, `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr ${NS}><w:p><w:pPr><w:jc w:val="right"/></w:pPr><w:r><w:rPr><w:i/><w:sz w:val="20"/></w:rPr><w:t xml:space="preserve">${xpEscX(f.text)} – Trang </w:t></w:r>${fld("PAGE")}<w:r><w:t>/</w:t></w:r>${fld("SECTIONPAGES")}</w:p></w:ftr>`]));
  files.push(["word/_rels/document.xml.rels", `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rIdSt" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/><Relationship Id="rIdSe" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>${foots.map((f, i) => `<Relationship Id="${f.fid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer${i + 1}.xml"/>`).join("")}${media.map((m) => `<Relationship Id="${m.rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/${m.name}"/>`).join("")}</Relationships>`]);
  media.forEach((m) => files.push(["word/media/" + m.name, m.bytes]));
  return await xpZip(files);
}
/* ---- PDF: dựng trang A4 bằng HTML (công thức SVG của MathJax), chụp thành ảnh, ghép PDF ---- */
const XP_PW = 794, XP_PH = 1123, XP_ML = 94, XP_MR = 76, XP_MT = 64, XP_MB = 72;
const XP_CSS = `.xp-pg{width:${XP_PW}px;height:${XP_PH}px;background:#fff;color:#000;position:relative;box-sizing:border-box;padding:${XP_MT}px ${XP_MR}px ${XP_MB}px ${XP_ML}px;font:17px/1.4 "${XP_FONT}","Times",serif;overflow:hidden}
.xp-pg p,.xp-m p{margin:0 0 3px}.xp-m{width:${XP_PW - XP_ML - XP_MR}px;font:17px/1.4 "${XP_FONT}","Times",serif;color:#000;background:#fff}
.xp-c{text-align:center}.xp-r{text-align:right}.xp-j{text-align:justify}.xp-ind{padding-left:19px}
.xp-t{border-collapse:collapse;width:100%;table-layout:fixed;margin:0 0 6px}.xp-t td{vertical-align:top;padding:1px 4px 1px 0}.xp-t.bd td{border:1px solid #000;padding:2px 5px}.xp-t td.sh{background:#e7e6e6}
.xp-t td.c{text-align:center}.xp-grid{display:block;text-align:center;margin:5px 0;text-align-last:center}.xp-ln{height:26px;border-bottom:1.5px dotted #000;margin:0}.xp-img{max-width:100%;display:inline-block;vertical-align:middle}.xp-ft{position:absolute;right:${XP_MR}px;bottom:30px;font-style:italic;font-size:13px}
mjx-container{display:inline-block!important;margin:0!important}mjx-container svg{vertical-align:middle;overflow:visible}`;
async function xpHtmlRuns(r, p) {
  const frag = document.createDocumentFragment();
  for (let xi = 0; xi < r.length; xi++) {
    const x = r[xi], nearGrid = (j) => r[j] && r[j].m != null && xpIsGrid(r[j].m);
    if (x.br) { if (!nearGrid(xi - 1) && !nearGrid(xi + 1)) frag.appendChild(document.createElement("br")); }
    else if (x.img) { const im = await xpImg(x.img); if (im) { const el = document.createElement("img"); el.className = "xp-img"; el.src = im.dataUrl; const maxW = (XP_PW - XP_ML - XP_MR) * (x.maxw || 0.7), k = Math.min(1, maxW / im.w, 320 / im.h); el.width = Math.round(im.w * k); el.height = Math.round(im.h * k); frag.appendChild(el); } }
    else if (x.m != null) { try { const g = xpIsGrid(x.m), n = window.MathJax.tex2svg(g ? "\\def\\arraystretch{1.35}" + x.m : x.m, { display: false }); n.querySelectorAll("mjx-assistive-mml").forEach((a) => a.remove()); if (g) { const d = document.createElement("div"); d.className = "xp-grid"; d.appendChild(n); frag.appendChild(d); } else frag.appendChild(n); } catch (er) { frag.appendChild(document.createTextNode("$" + x.m + "$")); } }
    else if (x.t) { let el = document.createTextNode(x.t); const b = x.b || p.b, i = x.i || p.i; if (b || i || x.sz || p.sz) { const s = document.createElement("span"); if (b) s.style.fontWeight = "bold"; if (i) s.style.fontStyle = "italic"; if (x.sz || p.sz) s.style.fontSize = Math.round((x.sz || p.sz) * 1.31) + "px"; s.appendChild(el); el = s; } frag.appendChild(el); }
  }
  return frag;
}
async function xpHtmlBlock(b) {
  if (b.k === "p") { const el = document.createElement("p"); if (b.al) el.className = "xp-" + b.al; if (b.ind) el.classList.add("xp-ind"); if (b.sp) el.style.marginTop = Math.round(b.sp * 1.33) + "px"; el.appendChild(await xpHtmlRuns(b.r, b)); return el; }
  if (b.k === "tbl") {
    const t = document.createElement("table"); t.className = "xp-t" + (b.bd ? " bd" : ""); if (b.ind) t.style.marginLeft = "19px", t.style.width = "calc(100% - 19px)";
    const cg = document.createElement("colgroup"); b.w.forEach((w) => { const c = document.createElement("col"); c.style.width = w + "%"; cg.appendChild(c); }); t.appendChild(cg);
    for (const row of b.rows) { const tr = t.insertRow(); for (const c of row) { const td = tr.insertCell(); if (c.sh) td.classList.add("sh"); if (c.al === "c") td.classList.add("c"); if (c.c) for (const p of c.c) td.appendChild(await xpHtmlBlock(p)); else { if (c.b) td.style.fontWeight = "bold"; td.appendChild(await xpHtmlRuns(c.r || [], c)); } } }
    return t;
  }
  if (b.k === "line") { const d = document.createElement("div"); d.className = "xp-ln"; return d; }
  if (b.k === "grp") { const d = document.createElement("div"); for (const x of b.items) d.appendChild(await xpHtmlBlock(x)); return d; }
  return document.createElement("div");
}
/* chia khối vào các trang; khối cao hơn một trang thì để nguyên trên trang riêng (bị cắt phần thừa) */
async function xpPages(secs) {
  await mathReady(); await xpPreload(secs);
  const st = document.createElement("style"); st.textContent = XP_CSS;
  const box = document.createElement("div"); box.className = "xp-m"; box.style.cssText = "position:fixed;left:-20000px;top:0;";
  document.head.appendChild(st); document.body.appendChild(box);
  const pages = [], avail = XP_PH - XP_MT - XP_MB - 12;
  try {
    for (const sec of secs) {
      const sp = []; let cur = [], h = 0;
      const bl = []; for (let i = 0; i < sec.blocks.length; i++) { const b = sec.blocks[i]; if (b.kn && i + 1 < sec.blocks.length) { bl.push({ k: "grp", items: [b, sec.blocks[++i]] }); } else bl.push(b); }
      for (const b of bl) {
        const el = await xpHtmlBlock(b); box.appendChild(el);
        const cs = getComputedStyle(el), bh = el.getBoundingClientRect().height + parseFloat(cs.marginTop || 0) + parseFloat(cs.marginBottom || 0);
        box.removeChild(el);
        if (cur.length && h + bh > avail) { sp.push(cur); cur = []; h = 0; }
        cur.push(el); h += bh;
      }
      if (cur.length) sp.push(cur);
      sp.forEach((els, i) => pages.push({ els, foot: `${sec.foot} – Trang ${i + 1}/${sp.length}` }));
    }
  } finally { box.remove(); st.remove(); }
  return pages;
}
function xpPageEl(pg) {
  const d = document.createElement("div"); d.className = "xp-pg"; pg.els.forEach((e) => d.appendChild(e));
  const f = document.createElement("div"); f.className = "xp-ft"; f.textContent = pg.foot; d.appendChild(f); return d;
}
function xpMjCss() { try { return window.MathJax.svgStylesheet().textContent || ""; } catch (er) { return ""; } }
async function xpRaster(pg, scale = 2) {
  const d = xpPageEl(pg); d.setAttribute("xmlns", "http://www.w3.org/1999/xhtml");
  const st = document.createElement("style"); st.textContent = xpMjCss() + XP_CSS; d.insertBefore(st, d.firstChild);
  const xml = new XMLSerializer().serializeToString(d);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${XP_PW}" height="${XP_PH}"><foreignObject x="0" y="0" width="100%" height="100%">${xml}</foreignObject></svg>`;
  const im = new Image(); im.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg); await im.decode();
  const cv = document.createElement("canvas"); cv.width = XP_PW * scale; cv.height = XP_PH * scale;
  const g = cv.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, cv.width, cv.height); g.drawImage(im, 0, 0, cv.width, cv.height);
  const blob = await new Promise((res, rej) => { try { cv.toBlob((b) => b ? res(b) : rej(new Error("toBlob")), "image/jpeg", 0.9); } catch (er) { rej(er); } });
  return { bytes: new Uint8Array(await blob.arrayBuffer()), w: cv.width, h: cv.height };
}
function xpPdf(imgs) {
  const enc = new TextEncoder(), chunks = [], offs = []; let pos = 0;
  const put = (x) => { const u = typeof x === "string" ? enc.encode(x) : x; chunks.push(u); pos += u.length; };
  const obj = (n, body) => { offs[n] = pos; put(`${n} 0 obj\n`); body(); put("\nendobj\n"); };
  const W = 595.28, H = 841.89, n = imgs.length;
  put("%PDF-1.4\n%\xE2\xE3\xCF\xD3\n");
  obj(1, () => put("<< /Type /Catalog /Pages 2 0 R >>"));
  obj(2, () => put(`<< /Type /Pages /Count ${n} /Kids [${imgs.map((_, i) => `${3 + i * 3} 0 R`).join(" ")}] >>`));
  imgs.forEach((im, i) => {
    const p = 3 + i * 3, c = p + 1, x = p + 2, cs = `q ${W} 0 0 ${H} 0 0 cm /Im0 Do Q`;
    obj(p, () => put(`<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${W} ${H}] /Resources << /XObject << /Im0 ${x} 0 R >> >> /Contents ${c} 0 R >>`));
    obj(c, () => put(`<< /Length ${cs.length} >>\nstream\n${cs}\nendstream`));
    obj(x, () => { put(`<< /Type /XObject /Subtype /Image /Width ${im.w} /Height ${im.h} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${im.bytes.length} >>\nstream\n`); put(im.bytes); put("\nendstream"); });
  });
  const xref = pos, total = 3 + n * 3;
  put(`xref\n0 ${total}\n0000000000 65535 f \n`);
  for (let i = 1; i < total; i++) put(String(offs[i]).padStart(10, "0") + " 00000 n \n");
  put(`trailer\n<< /Size ${total} /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF`);
  return new Blob(chunks, { type: "application/pdf" });
}
/* trình duyệt không cho chụp trang (Safari…): mở hộp in để chọn “Lưu thành PDF” */
async function xpPrint(pages) {
  const fr = document.createElement("iframe"); fr.style.cssText = "position:fixed;right:0;bottom:0;width:0;height:0;border:0";
  document.body.appendChild(fr);
  const d = fr.contentDocument; d.open(); d.write(`<!doctype html><html><head><meta charset="utf-8"><style>${xpMjCss()}${XP_CSS}@page{size:A4;margin:0}body{margin:0}.xp-pg{page-break-after:always}</style></head><body></body></html>`); d.close();
  pages.forEach((pg) => d.body.appendChild(d.importNode(xpPageEl(pg), true)));
  await new Promise((r) => setTimeout(r, 300));
  fr.contentWindow.focus(); fr.contentWindow.print();
  setTimeout(() => fr.remove(), 60000);
}
/* ---- Hộp thoại ---- */
function xpOpts() {
  return { school: $("xpSchool").value.trim(), subj: $("xpSubj").value.trim(), grade: $("xpGrade").value.trim(), codes: Math.max(1, Math.min(8, +$("xpCodes").value || 1)),
    shuffle: $("xpShuffle").checked, key: $("xpKey").checked, explain: $("xpExplain").checked, lines: $("xpLines").checked, showCode: true };
}
function xpFileName(e, o, ext) { return (xpPlain(e.title || "De kiem tra").replace(/[\\/:*?"<>|]+/g, " ").trim().slice(0, 60) || "De kiem tra") + (o.codes > 1 ? ` (${o.codes} mã đề)` : "") + "." + ext; }
function exExportOpen(e) {
  xpExam = e; const qs = exQs(e);
  if (!qs.length) { toast("Đề chưa có câu hỏi nào để xuất"); return; }
  try { $("xpSchool").value = localStorage.getItem("gq_xpSchool") || ""; } catch (er) {}
  $("xpSubj").value = xpSubject(qs); $("xpGrade").value = xpGrade(e, qs);
  const cnt = {}; qs.forEach((q) => { const t = qType(q); cnt[t] = (cnt[t] || 0) + 1; });
  $("xpInfo").textContent = `${e.title || "Đề kiểm tra"} · ${qs.length} câu (` + ["mc", "tf", "short", "essay"].filter((t) => cnt[t]).map((t) => `${cnt[t]} ${EX_TYPE_NAME[t].toLowerCase()}`).join(", ") + `) · ${+e.duration || 45} phút`;
  $("xpLines").closest("label").hidden = !cnt.essay;
  $("xpMsg").textContent = ""; $("xpModal").hidden = false;
}
async function xpRun(kind) {
  const e = xpExam; if (!e) return;
  const o = xpOpts(), msg = $("xpMsg"), btns = [$("xpWord"), $("xpPdf")];
  try { localStorage.setItem("gq_xpSchool", o.school); } catch (er) {}
  btns.forEach((b) => b.disabled = true);
  msg.innerHTML = `<span class="spin"></span> Đang tạo tệp…`;
  try {
    const secs = xpDoc(e, o);
    if (kind === "word") {
      const blob = await xpDocx(secs);
      if (await xpSave(xpFileName(e, o, "docx"), blob)) msg.textContent = "Đã tạo tệp Word. Công thức là Equation của Word, thầy cô sửa trực tiếp được.";
    } else {
      const pages = await xpPages(secs), imgs = [];
      try {
        for (let i = 0; i < pages.length; i++) { msg.innerHTML = `<span class="spin"></span> Đang dựng trang ${i + 1}/${pages.length}…`; imgs.push(await xpRaster(pages[i])); }
      } catch (er) {
        msg.textContent = "Trình duyệt này không tự tạo được PDF. Trong hộp in, chọn “Lưu thành PDF” (Save as PDF).";
        await xpPrint(await xpPages(secs)); return;
      }
      if (await xpSave(xpFileName(e, o, "pdf"), xpPdf(imgs))) msg.textContent = `Đã tạo tệp PDF (${pages.length} trang khổ A4).`;
    }
  } catch (er) {
    if (er?.code === "cancelled" || er?.code === "declined") msg.textContent = "Đã huỷ tải tệp.";
    else msg.textContent = "Không tạo được tệp" + (er?.message ? ": " + er.message : "") + ".";
  } finally { btns.forEach((b) => b.disabled = false); }
}
$("xpClose").addEventListener("click", () => { $("xpModal").hidden = true; });
$("xpModal").addEventListener("click", (ev) => { if (ev.target === $("xpModal")) $("xpModal").hidden = true; });
$("xpCodes").addEventListener("change", () => { $("xpShuffle").disabled = +$("xpCodes").value < 2; });
$("xpWord").addEventListener("click", () => xpRun("word"));
$("xpPdf").addEventListener("click", () => xpRun("pdf"));

/* chỉ dùng khi chạy kiểm thử tự động (bản giả lập) */
if (window.__MOCK) window.__xpHook = { open: exExportOpen, run: xpRun, setSave: (f) => { xpSave = f; }, add: (qs) => qs.forEach((q) => bank.push(q)) };
