/* GQUIZ – máy chủ token (Cloud Functions, thế hệ 1, Node 22, khu vực Singapore).
   Mọi thay đổi ví token đi qua hàm "tok": máy học sinh/giáo viên chỉ được đọc ví, không tự ghi. */
"use strict";
const functions = require("firebase-functions/v1");
const admin = require("firebase-admin");
const makeRun = require("./run");
admin.initializeApp();
const fs = admin.firestore();
const run = makeRun(fs);
const { HttpsError } = functions.https;
const CODES = new Set(["invalid-argument", "failed-precondition", "permission-denied", "not-found", "already-exists", "resource-exhausted", "unauthenticated"]);

exports.tok = functions
  .region("asia-southeast1")
  .runWith({ memory: "256MB", timeoutSeconds: 30, maxInstances: 10 })
  .https.onCall(async (data, context) => {
    const uid = context.auth && context.auth.uid;
    if (!uid) throw new HttpsError("unauthenticated", "Bạn cần đăng nhập");
    data = data && typeof data === "object" ? data : {};
    const action = String(data.action || "");
    const name = String(data.name || context.auth.token.name || "").slice(0, 60);
    try {
      return await run(uid, name, action, data);
    } catch (e) {
      if (e && e.user) throw new HttpsError(CODES.has(e.code) ? e.code : "failed-precondition", e.user);
      console.error("tok", action, uid, e);
      throw new HttpsError("internal", "Máy chủ token gặp lỗi, thử lại sau");
    }
  });
