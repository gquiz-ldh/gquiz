"use strict";
const { handle } = require("./tokcore");
/* Chạy một lệnh token trong một giao dịch Firestore: đọc hết rồi mới ghi */
module.exports = function makeRun(fs) {
  return (uid, name, action, data) => fs.runTransaction(async (tx) => {
    const writes = [];
    const io = {
      now: () => Date.now(),
      get: async (p) => { const s = await tx.get(fs.doc(p)); return s.exists ? s.data() : null; },
      getMany: async (ps) => { if (!ps.length) return []; const ss = await tx.getAll(...ps.map((p) => fs.doc(p))); return ss.map((s) => (s.exists ? s.data() : null)); },
      query: async (c, f, op, v) => { const s = await tx.get(fs.collection(c).where(f, op, v).limit(300)); return s.docs.map((d) => ({ id: d.id, data: d.data() })); },
      set: (p, d) => writes.push(["set", p, d]),
      update: (p, d) => writes.push(["update", p, d]),
    };
    const out = await handle(uid, name, action, data, io);
    for (const [op, p, d] of writes) op === "set" ? tx.set(fs.doc(p), d) : tx.update(fs.doc(p), d);
    return out;
  });
};
