import json
CFG = {
  "apiKey": "AIzaSyASlQFSqad31KHMw3gX1NekRxUO4fCOEiQ",
  "authDomain": "gquiz-167d4.firebaseapp.com",
  "projectId": "gquiz-167d4",
  "storageBucket": "gquiz-167d4.firebasestorage.app",
  "messagingSenderId": "890217544440",
  "appId": "1:890217544440:web:b6e41d6faed948f771d90d",
  "measurementId": "G-Z2D0JJTVVS",
}
V = "10.14.1"
src = open('math-quiz.html', encoding='utf-8').read()
sdk = ''.join(f'<script src="https://www.gstatic.com/firebasejs/{V}/firebase-{m}-compat.js"></script>\n' for m in ("app", "auth", "firestore"))
shim = """<script>
window.GQUIZ_FIREBASE = true;
window.GQUIZ_FB_CONFIG = %s;
(function () {
  if (!window.firebase) return;
  try {
    firebase.initializeApp(window.GQUIZ_FB_CONFIG);
    var db = firebase.firestore();
    db.settings({ ignoreUndefinedProperties: true, experimentalAutoDetectLongPolling: true });
    window.gqFb = { auth: firebase.auth(), db: db, user: null, teacher: false };
    var me = {
      me: async function () { return gqFb.user ? { id: gqFb.user.uid, name: gqFb.user.displayName || "" } : null; },
      canEdit: async function () { return gqFb.teacher; }, isOwner: async function () { return gqFb.teacher; }, can: async function () { return true; }
    };
    window.claude = { use: async function (n) { return n === "db" ? db : n === "user" ? me : null; } };
  } catch (e) { console.error("Firebase", e); }
})();
</script>
""" % json.dumps(CFG, indent=2)
ENABLE_AI = False  # Gemini cần gói trả phí cho các dự án này → tắt, dùng bản Claude + Nhập JSON
AI_V = "13.3.0"
AI_CFG = {  # cấu hình dự án Firebase riêng cho AI: không đưa lên kho công khai; muốn bật AI thì tự điền và đặt ENABLE_AI = True
}
ai = ("<script>window.GQUIZ_AI_CONFIG = %s;</script>\n" % json.dumps(AI_CFG) if AI_CFG else "") + open("ai_shim.html", encoding="utf-8").read().replace("AIV", AI_V)
import sys
mock = len(sys.argv) > 1 and sys.argv[1] == 'mock'
pwa_head = ('<link rel="manifest" href="manifest.webmanifest">\n<meta name="theme-color" content="#7b4fd6">\n'
  '<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<meta name="apple-mobile-web-app-capable" content="yes">\n'
  '<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="GQUIZ">\n'
  '<meta name="apple-mobile-web-app-status-bar-style" content="default">\n<script>window.GQUIZ_PWA = true;</script>\n')
head_libs = ('<script src="../mockfb.js"></script>\n<script src="../../functions/tokcore.js"></script>\n' if mock else sdk) + shim + (ai if ENABLE_AI else "")
doc = ('<!doctype html>\n<html lang="vi">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
       '<meta name="description" content="GQUIZ – đố vui trắc nghiệm, trò chơi học tập">\n'
       + ('' if mock else pwa_head) + '<style>html,body{margin:0}</style>\n' + head_libs + '</head>\n<body>\n' + (src.replace('Claude', 'AI') if ENABLE_AI else src) + '\n</body>\n</html>\n')
import os
os.makedirs('dist', exist_ok=True)
out = 'dist/fbtest.html' if mock else 'dist/index.html'
open(out, 'w', encoding='utf-8').write(doc)
if not mock:
  import hashlib
  ver = hashlib.sha1(doc.encode('utf-8')).hexdigest()[:10]
  open('dist/sw.js', 'w', encoding='utf-8').write(open('sw_src.js', encoding='utf-8').read().replace('__VER__', ver))
print(out, round(len(doc.encode('utf-8')) / 1e3), 'KB')
