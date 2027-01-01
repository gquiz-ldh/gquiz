// Giả lập window.claude (db + user) để thử bản artifact trên máy, không cần claude.ai.
// Cấu hình trước khi nạp: window.__MOCK = { id, name, canEdit, owner, readOnly }.
// Dữ liệu nằm trong localStorage "__mockdb"; nhiều tab cùng một trình duyệt dùng chung và tự đồng bộ.
// Có kiểm tra luật giống bản Claude (đường dẫn {self}): dm/<id khác> bị chặn với học sinh.
(() => {
  const cfg = window.__MOCK || { id: "u_student", name: "Lan", canEdit: false };
  const KEY = "__mockdb";
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { return {}; } };
  let store = load();
  const subs = [];
  const notify = () => subs.slice().forEach((f) => { try { f(); } catch (e) { console.error(e); } });
  const save = (path) => { const cur = load(); if (path in store) cur[path] = store[path]; else delete cur[path]; localStorage.setItem(KEY, JSON.stringify(cur)); store = cur; };
  window.addEventListener("storage", (e) => { if (e.key === KEY) { store = load(); notify(); } });
  const nestedArr = (v, inArr) => Array.isArray(v) ? (inArr || v.some((x) => nestedArr(x, true))) : v && typeof v === "object" ? Object.values(v).some((x) => nestedArr(x, false)) : false;
  const snapDoc = (path) => ({ id: path.split("/").pop(), exists: path in store, data: () => store[path], metadata: {} });
  /* luật giống bản artifact: admin = giáo viên (canEdit) */
  const ADMIN_W = ["questions", "profiles", "accounts", "exams", "codes", "meta", "skills", "ktx", "olc", "dm", "ann"];
  const canWrite = (path) => {
    if (cfg.readOnly) return false;
    if (cfg.canEdit) return true;
    const seg = path.split("/");
    if ((seg[0] === "profiles" || seg[0] === "skills" || seg[0] === "dm") && seg[1] === cfg.id) return true;
    return !ADMIN_W.includes(seg[0]);
  };
  const canRead = (path) => cfg.canEdit || !(path.split("/")[0] === "dm" && path.split("/")[1] !== cfg.id);
  function query(colPath, opts = {}) {
    const run = () => {
      const depth = colPath.split("/").length + 1;
      let docs = canRead(colPath + "/x") ? Object.keys(store).filter((k) => k.startsWith(colPath + "/") && k.split("/").length === depth).map(snapDoc) : [];
      for (const [f, v] of opts.w || []) docs = docs.filter((d) => d.data() && d.data()[f] === v);
      if (opts.f) docs.sort((a, b) => ((a.data()[opts.f] ?? 0) - (b.data()[opts.f] ?? 0)) * (opts.dir === "desc" ? -1 : 1));
      if (opts.n) docs = docs.slice(0, opts.n);
      return { docs, size: docs.length, empty: !docs.length, docChanges: () => [], metadata: {} };
    };
    return {
      orderBy: (f, dir = "asc") => query(colPath, { ...opts, f, dir }),
      limit: (n) => query(colPath, { ...opts, n }),
      where: (f, op, v) => query(colPath, { ...opts, w: [...(opts.w || []), [f, v]] }),
      get: async () => run(),
      onSnapshot(next) { const f = () => next(run()); subs.push(f); setTimeout(f, 10); return () => { const i = subs.indexOf(f); if (i >= 0) subs.splice(i, 1); }; },
    };
  }
  const deny = () => { throw { code: "permission_denied", message: "permission denied" }; };
  const docRef = (path) => ({
    async get() { if (!canRead(path)) deny(); if (!(path in store)) store = load(); return snapDoc(path); },
    async set(d) { if (!canWrite(path)) deny(); if (nestedArr(d, false)) throw { code: "invalid-argument", message: "Nested arrays (" + path + ")" }; store[path] = JSON.parse(JSON.stringify(d)); save(path); notify(); },
    async update(d) { if (!canWrite(path)) deny(); if (!(path in store)) throw { code: "not_found" }; store[path] = { ...store[path], ...JSON.parse(JSON.stringify(d)) }; save(path); notify(); },
    async delete() { if (!canWrite(path)) deny(); delete store[path]; save(path); notify(); },
    onSnapshot(next) { const f = () => next(canRead(path) ? snapDoc(path) : { exists: false, data: () => undefined }); subs.push(f); setTimeout(f, 10); return () => { const i = subs.indexOf(f); if (i >= 0) subs.splice(i, 1); }; },
  });
  const collection = (p) => Object.assign(query(p), { path: p, doc: (id) => docRef(p + "/" + (id || Math.random().toString(36).slice(2))), async add(d) { const r = docRef(p + "/" + Math.random().toString(36).slice(2)); await r.set(d); return r; } });
  const db = { doc: docRef, collection };
  const user = { me: async () => (cfg.trace && console.log('MOCK me'), { id: cfg.id, name: cfg.name }), canEdit: async () => !!cfg.canEdit, isOwner: async () => !!cfg.owner, can: async (n) => n === "data.write" ? !cfg.readOnly : null };
  window.claude = { use: async (n) => (cfg.trace && console.log('MOCK use ' + n), 0) || (n === "db" ? db : n === "user" ? user : null) };
})();
