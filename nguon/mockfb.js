// Local stand-in for the Firebase compat SDK (auth + firestore) with a tiny rules emulation. Testing only.
(() => {
  const L = (k, d) => JSON.parse(localStorage.getItem(k) || JSON.stringify(d));
  const S = (k, v) => localStorage.setItem(k, JSON.stringify(v));
  const err = (code) => Object.assign(new Error(code), { code });
  const TEACHERS = window.__MOCK_TEACHERS || ["co.hoa@gmail.com"];
  const store = L("__fbdb", {}); const saveDb = () => S("__fbdb", store);
  const subs = new Set(); const notify = () => setTimeout(() => [...subs].forEach((f) => f()), 0);
  window.__fbReads = 0; const count = (n) => { window.__fbReads += Math.max(1, n); };
  const apps = [];
  function makeAuth(name) {
    const listeners = [];
    const curKey = "__fbcur_" + name;
    const userObj = (rec) => rec && ({
      uid: rec.uid, email: rec.email, displayName: rec.displayName || "", providerData: [{ providerId: rec.provider }],
      async reauthenticateWithCredential(c) { const users = L("__fbusers", {}); if (users[rec.email].pw !== c.pw) throw err("auth/invalid-credential"); },
      async updatePassword(np) { if (np.length < 6) throw err("auth/weak-password"); const users = L("__fbusers", {}); users[rec.email].pw = np; S("__fbusers", users); },
    });
    const a = {
      get currentUser() { const e = localStorage.getItem(curKey); const users = L("__fbusers", {}); return e && users[e] ? userObj(users[e]) : null; },
      onAuthStateChanged(cb) { listeners.push(cb); setTimeout(() => cb(a.currentUser), 20); return () => {}; },
      _set(email) { if (email) localStorage.setItem(curKey, email); else localStorage.removeItem(curKey); const u = a.currentUser; listeners.forEach((cb) => setTimeout(() => cb(u), 10)); return { user: u }; },
      async signInWithEmailAndPassword(email, pw) { const users = L("__fbusers", {}); const r = users[email.toLowerCase()]; if (!r || r.pw !== pw) throw err("auth/invalid-credential"); return a._set(r.email); },
      async createUserWithEmailAndPassword(email, pw) { email = email.toLowerCase(); const users = L("__fbusers", {}); if (users[email]) throw err("auth/email-already-in-use"); if (pw.length < 6) throw err("auth/weak-password"); users[email] = { uid: "u" + Math.random().toString(36).slice(2, 10), email, pw, provider: "password" }; S("__fbusers", users); return a._set(email); },
      async signInWithPopup() { const g = window.__MOCK_GOOGLE; if (!g) throw err("auth/popup-closed-by-user"); const users = L("__fbusers", {}); if (!users[g.email]) { users[g.email] = { uid: "g" + Math.random().toString(36).slice(2, 10), email: g.email, displayName: g.name, provider: "google.com" }; S("__fbusers", users); } return a._set(g.email); },
      async signInWithRedirect() { throw err("auth/operation-not-supported-in-this-environment"); },
      async signOut() { a._set(null); },
    };
    return a;
  }
  // ---- firestore with rules ----
  const authOf = () => apps[0]._auth.currentUser;
  const isTeacher = () => { const u = authOf(); return !!(u && store["teachers/" + u.uid]); };
  function canWrite(path, data, op) {
    const u = authOf(); if (!u) return false;
    const [c, id] = path.split("/");
    const isAdm = (x) => !!(store["teachers/" + x] && !store["teachers/" + x].by);
    if (c === "teachers") { if (op === "delete") return isTeacher() && isAdm(u.uid) && !!(store[path] && store[path].by); if (store[path]) return false; return isTeacher() || (op === "set" && id === u.uid && TEACHERS.includes(u.email)); }
    if (c === "questions") {
      if (!isTeacher()) return false;
      const old = store[path];
      if (!old) return op === "set" && (data.by || "") === u.uid;
      const myKey = (store["profiles/" + u.uid] || {}).schoolKey || "";
      return isAdm(u.uid) || !("school" in old) || old.school === "" || (old.by || "") === u.uid || (old.common !== true && old.school === myKey);
    }
    if (c === "exams") return isTeacher();
    if (c === "codes") { const old = store[path]; if (!old) return op === "set" && isTeacher() && data.uid === u.uid; return isTeacher() && (old.uid === u.uid || isAdm(u.uid)); }
    if (c === "members") {
      const old = store[path];
      if (op === "delete") return !!old && (old.uid === u.uid || isTeacher());
      if (old) return false;
      if (isTeacher()) return true;
      const cd = store["codes/" + data.code];
      return data.uid === u.uid && !!cd && cd.key === data.key && id === data.key + "__" + u.uid;
    }
    if (c === "attempts") {
      if (isTeacher()) return true;
      const old = store[path];
      if (op === "delete") return false;
      if (!old) {
        if (op !== "set") return false;
        const e = store["exams/" + data.examId], now = Date.now();
        if (!e || e.open !== true || data.uid !== u.uid || data.status !== "doing" || !(Number.isInteger(data.n) && data.n >= 1)) return false;
        if (id !== data.examId + "__" + u.uid + "__" + data.n) return false;
        if (e.maxAttempts && data.n > e.maxAttempts) return false;
        if (e.openAt && now < e.openAt) return false; if (e.closeAt && now > e.closeAt) return false;
        if (e.school && e.school !== ((store["profiles/" + u.uid] || {}).schoolKey || "") && !store["members/" + e.school + "__" + u.uid]) return false;
        return true;
      }
      if (old.uid !== u.uid || old.status !== "doing") return false;
      const nd = op === "update" ? { ...old, ...data } : data;
      return nd.uid === old.uid && nd.examId === old.examId && nd.n === old.n && nd.startedAt === old.startedAt;
    }
    if (c === "wallets" || c === "inv") return !window.__MOCK_LOCK_WALLET && id === u.uid;
    if (c === "oralcls") return isTeacher();
    if (c === "oral") { if (!isTeacher()) return false; if (op === "delete") return true; return data.by === u.uid && typeof data.uid === "string" && !!data.uid && typeof data.score === "number" && data.score >= 0 && data.score <= 10; }
    if (c === "meta") return isTeacher() && isAdm(u.uid);
    if (c === "scores") return isTeacher() || op === "set" && (!data.uid || data.uid === u.uid);
    if (c === "profiles") { if (isTeacher()) return id === u.uid || !isAdm(id); if (id !== u.uid) return false; const old = store[path]; if (old && old.disabled) return false; const nd = op === "update" ? { ...old, ...data } : data; return ["student", "pending"].includes(nd.role) && !nd.disabled; }
    return false;
  }
  function canRead(path, opts) { const u = authOf(); if (!u) return false; const [c, id] = path.split("/"); if (c === "profiles" && id && id !== u.uid) return isTeacher(); if (c === "profiles" && !id) return isTeacher(); if (c === "codes" && !id) return isTeacher(); if (c === "oralcls") return isTeacher(); if (c === "oral" && !isTeacher()) return !id ? ((opts && opts.w) || []).some(([f, v]) => f === "uid" && v === u.uid) : (store[path] || {}).uid === u.uid; return true; }
  const snapDoc = (path) => ({ id: path.split("/").pop(), exists: path in store, data: () => store[path] ? JSON.parse(JSON.stringify(store[path])) : undefined, metadata: {} });
  const clean = (d) => JSON.parse(JSON.stringify(d));
  function query(colPath, opts = {}) {
    const run = () => {
      let docs = Object.keys(store).filter((k) => k.startsWith(colPath + "/") && k.split("/").length === 2).map(snapDoc);
      for (const [f, v] of opts.w || []) docs = docs.filter((d) => f in d.data() && d.data()[f] === v);
      if (opts.f) docs.sort((a, b) => ((a.data()[opts.f] ?? 0) - (b.data()[opts.f] ?? 0)) * (opts.dir === "desc" ? -1 : 1));
      if (opts.n) docs = docs.slice(0, opts.n);
      return { docs, size: docs.length, empty: !docs.length, docChanges: () => [], metadata: {} };
    };
    const needIndex = () => (opts.w || []).length && opts.f && !window.__MOCK_INDEX;
    return {
      orderBy(f, dir = "asc") { return query(colPath, { ...opts, f, dir }); }, limit(n) { return query(colPath, { ...opts, n }); },
      where(f, op, v) { return query(colPath, { ...opts, w: [...(opts.w || []), [f, v]] }); },
      async get() { if (!canRead(colPath, opts)) throw err("permission-denied"); const r = run(); count(r.size); return r; },
      onSnapshot(next, onErr) {
        if (!canRead(colPath, opts)) { setTimeout(() => onErr && onErr(err("permission-denied")), 5); return () => {}; }
        if (needIndex()) { setTimeout(() => onErr && onErr(Object.assign(err("failed-precondition"), { message: "The query requires an index. You can create it here: https://console.firebase.google.com/v1/r/project/x/firestore/indexes?create_composite=ABC" })), 5); return () => {}; }
        let last = null; const f = () => { const r = run(); const sig = JSON.stringify(r.docs.map((d) => [d.id, d.data()])); if (sig === last) return; count(last === null ? r.size : 1); last = sig; next(r); };
        subs.add(f); setTimeout(f, 10); return () => subs.delete(f);
      },
    };
  }
  const docRef = (path) => ({
    id: path.split("/").pop(), path,
    async get() { if (!canRead(path)) throw err("permission-denied"); count(1); return snapDoc(path); },
    async set(d) { if (!canWrite(path, d, "set")) throw err("permission-denied"); store[path] = clean(d); saveDb(); notify(); },
    async update(d) { if (!(path in store)) throw err("not-found"); if (!canWrite(path, d, "update")) throw err("permission-denied"); store[path] = { ...store[path], ...clean(d) }; saveDb(); notify(); },
    async delete() { if (!canWrite(path, {}, "delete")) throw err("permission-denied"); delete store[path]; saveDb(); notify(); },
    onSnapshot(next) { const f = () => next(snapDoc(path)); subs.add(f); setTimeout(f, 10); return () => subs.delete(f); },
  });
  const batch = () => { const ops = []; return {
    set(r, d) { ops.push(["set", r, d]); }, update(r, d) { ops.push(["update", r, d]); }, delete(r) { ops.push(["delete", r]); },
    async commit() { window.__fbBatches = (window.__fbBatches || 0) + 1; const snap = JSON.stringify(store);
      try { for (const [op, r, d] of ops) { const path = r.path; if (op === "update" && !(path in store)) throw err("not-found"); if (!canWrite(path, d || {}, op)) throw err("permission-denied"); if (op === "delete") delete store[path]; else store[path] = op === "update" ? { ...store[path], ...clean(d) } : clean(d); } }
      catch (e) { Object.keys(store).forEach((k) => delete store[k]); Object.assign(store, JSON.parse(snap)); throw e; }
      saveDb(); notify(); } }; };
  const collection = (p) => Object.assign(query(p), { path: p, doc: (id) => docRef(p + "/" + (id || Math.random().toString(36).slice(2))), async add(d) { const r = docRef(p + "/" + Math.random().toString(36).slice(2)); await r.set(d); return r; } });
  const fs = { doc: docRef, collection, batch, settings() {} };
  function initializeApp(cfg, name = "[DEFAULT]") { const app = { name, options: cfg, _auth: makeAuth(name), auth() { return this._auth; }, firestore() { return fs; } }; apps.push(app); return app; }
  const auth = () => apps[0]._auth;
  auth.GoogleAuthProvider = class { setCustomParameters() {} };
  auth.EmailAuthProvider = { credential: (email, pw) => ({ email, pw }) };
  window.firebase = { initializeApp, apps, auth, firestore: () => fs };
  // máy chủ token giả lập: chạy tokcore.js với quyền quản trị (bỏ qua rules), giống Cloud Functions
  window.__MOCK_TOKFN = true;
  window.GQ_TOKFN = async (payload) => {
    const u = authOf(); if (!u) throw Object.assign(new Error("auth"), { code: "unauthenticated", user: "Bạn cần đăng nhập" });
    if (window.__MOCK_TOK_DOWN) throw Object.assign(new Error("net"), { code: "unavailable" });
    window.__tokCalls = (window.__tokCalls || 0) + 1;
    const writes = [];
    const io = { now: () => Date.now(), get: async (p) => (store[p] ? clean(store[p]) : null), getMany: async (ps) => ps.map((p) => (store[p] ? clean(store[p]) : null)),
      query: async (c, f, op, v) => Object.keys(store).filter((k) => k.startsWith(c + "/") && k.split("/").length === 2 && store[k][f] === v).map((k) => ({ id: k.split("/")[1], data: clean(store[k]) })),
      set: (p, d) => writes.push([p, d, false]), update: (p, d) => writes.push([p, d, true]) };
    const { action, ...data } = payload;
    const out = await window.GQ_TOKCORE.handle(u.uid, payload.name || u.displayName || "", action, data, io);
    for (const [p, d, up] of writes) store[p] = up ? { ...store[p], ...clean(d) } : clean(d);
    saveDb(); notify();
    return clean(out);
  };
})();
