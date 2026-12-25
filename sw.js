/* GQUIZ service worker: cho phép cài ứng dụng và mở nhanh/khi mạng yếu.
   - Trang chính: lấy bản mới từ mạng trước, mất mạng thì dùng bản đã lưu.
   - Thư viện (cdnjs, gstatic firebasejs, Google Fonts): dùng bản đã lưu, cập nhật ngầm.
   - Không đụng tới dữ liệu Firestore/đăng nhập (Firebase tự xử lý). */
const VER = "226fd9d06f";
const CACHE = "gquiz-" + VER;
const CORE = ["./", "./index.html", "./manifest.webmanifest", "./icon-192.png", "./icon-512.png", "./icon-maskable-512.png", "./apple-touch-icon.png", "./icon.svg"];
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k.startsWith("gquiz-") && k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
const LIB = /^https:\/\/(cdnjs\.cloudflare\.com|www\.gstatic\.com\/firebasejs|fonts\.googleapis\.com|fonts\.gstatic\.com|cdn\.jsdelivr\.net)\//;
self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (req.mode === "navigate" && url.origin === location.origin) {
    e.respondWith(fetch(req).then((r) => { if (r.ok) { const cp = r.clone(); caches.open(CACHE).then((c) => c.put("./index.html", cp)); } return r; })
      .catch(() => caches.match("./index.html").then((r) => r || caches.match("./"))));
    return;
  }
  if (url.origin === location.origin && CORE.some((p) => url.pathname.endsWith(p.slice(1)) && p !== "./")) {
    e.respondWith(caches.match(req).then((r) => r || fetch(req)));
    return;
  }
  if (LIB.test(req.url)) {
    e.respondWith(caches.open(CACHE).then((c) => c.match(req).then((hit) => {
      const net = fetch(req).then((r) => { if (r && (r.ok || r.type === "opaque")) c.put(req, r.clone()); return r; }).catch(() => hit);
      return hit || net;
    })));
  }
});
