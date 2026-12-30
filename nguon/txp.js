// Kiểm tra xuất đề Word/PDF. Dùng: node txp.js
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1100, height: 900 } });
  await ctx.route('https://cdnjs.cloudflare.com/**', r => { const u = r.request().url(); const path = u.includes('/mathjax/') ? 'libs/mj/package/' + u.split('/mathjax/3.2.2/')[1] : null; if (!path) return r.abort(); r.fulfill({ path, contentType: 'application/javascript' }); });
  await ctx.route('https://cdn.jsdelivr.net/**', r => r.abort());
  const mock = fs.readFileSync('mock_live.js', 'utf8'); const errs = [];
  const p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message));
  await p.addInitScript(`window.__MOCK={id:"u_t",name:"Cô Mai",canEdit:true,owner:true};` + mock);
  await p.goto('file://' + process.cwd() + '/math-quiz.html'); await p.waitForTimeout(1500);
  if (await p.isVisible('#regName')) { await p.fill('#regName', 'Cô Mai'); if (await p.isVisible('#regSchool')) await p.fill('#regSchool', 'THCS'); await p.click('#regSave'); await p.waitForTimeout(800); }
  if (await p.isVisible('#subjModal')) { await p.click('.subj-pick:has-text("Toán")'); await p.waitForTimeout(300); }
  const files = await p.evaluate(async () => {
    const svg = 'data:image/svg+xml;utf8,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="200" height="120"><rect x="5" y="5" width="190" height="110" fill="none" stroke="black"/><circle cx="100" cy="60" r="40" fill="none" stroke="blue"/><text x="95" y="65">O</text></svg>');
    const Q = [
      { id: "x1", type: "mc", subject: "Toán", grade: "9", q: "Nghiệm của phương trình $x^2-5x+6=0$ là", choices: ["$x=2; x=3$", "$x=-2; x=-3$", "$x=1; x=6$", "Phương trình vô nghiệm"], answer: 0, explain: "Ta có $\\Delta = 25-24=1$, nên $x_{1,2}=\\dfrac{5\\pm1}{2}$." },
      { id: "x2", type: "mc", subject: "Toán", grade: "9", q: "Cho hình vẽ. Đường tròn tâm O có bán kính $R=5\\,\\text{cm}$. Diện tích hình tròn là", qImg: svg, choices: ["$25\\pi\\ \\text{cm}^2$", "$10\\pi\\ \\text{cm}^2$", "$5\\pi\\ \\text{cm}^2$", "$100\\pi\\ \\text{cm}^2$"], answer: 0 },
      { id: "x3", type: "mc", subject: "Toán", grade: "9", q: "Giá trị của $\\sqrt{16}+\\sqrt[3]{-8}$ bằng", choices: ["2", "6", "-2", "4"], answer: 0 },
      { id: "x4", type: "mc", subject: "Toán", grade: "9", q: "Hệ phương trình $\\begin{cases} x+y=3 \\\\ x-y=1 \\end{cases}$ có nghiệm là", choices: ["$(2;1)$", "$(1;2)$", "$(3;0)$", "$(0;3)$"], answer: 0 },
      { id: "x8", type: "mc", subject: "Toán", grade: "8", q: "Bảng sau cho biết tỉ lệ sản lượng các loại nông sản của một hợp tác xã:\n$\\begin{array}{|c|c|c|c|}\\hline \\text{Loại} & \\text{Lúa} & \\text{Ngô} & \\text{Khoai} \\\\ \\hline \\text{Tỉ lệ} & 50\\% & 30\\% & 20\\% \\\\ \\hline\\end{array}$\nĐể biểu diễn dữ liệu trong bảng, nên dùng biểu đồ nào?", choices: ["Biểu đồ tranh", "Biểu đồ đoạn thẳng", "Biểu đồ cột", "Biểu đồ hình quạt tròn"], answer: 3 },
      { id: "x9", type: "mc", subject: "Toán", grade: "8", q: "Bảng sau cho biết số cây keo trường trồng được: $\\begin{array}{|l|c|c|c|c|}\\hline \\text{Tháng} & 1 & 2 & 3 & 4 \\\\ \\hline \\text{Số cây} & \\frac{1}{2}\\cdot 40 & 35 & 50 & 45 \\\\ \\hline\\end{array}$ Tháng nào trồng được ít cây nhất?", choices: ["Tháng 2", "Tháng 1", "Tháng 3", "Tháng 4"], answer: 1 },
      { id: "x5", type: "tf", subject: "Toán", grade: "9", q: "Cho hàm số $y=\\left(\\dfrac{1}{2}\\right)x^2$.", choices: ["Đồ thị đi qua điểm $A(2;2)$", "Hàm số đồng biến khi $x<0$", "$\\lim\\limits_{x\\to 0} y = 0$", "$\\sum_{i=1}^{n} i = \\dfrac{n(n+1)}{2}$ và $\\vec{AB}\\cdot\\overline{CD}$"], truth: [true, false, true, true] },
      { id: "x6", type: "short", subject: "Toán", grade: "9", q: "Tính $\\dfrac{3}{4}+\\dfrac{1}{4}\\cdot 2$ (viết dạng số thập phân).", choices: [], answer: "1,25", alts: ["5/4"] },
      { id: "x7", type: "essay", subject: "Toán", grade: "9", q: "Giải bài toán bằng cách lập phương trình: Một mảnh vườn hình chữ nhật có chu vi $34\\,\\text{m}$, diện tích $60\\,\\text{m}^2$. Tính các kích thước.", choices: [], answer: "Gọi chiều dài là $x$ (m), $x>0$. Ta có $x(17-x)=60$ nên $x=12$ hoặc $x=5$. Vậy kích thước là 12 m và 5 m.", pts: 1, rubric: [{ t: "Lập được phương trình $x(17-x)=60$", kw: "", p: 0.5 }, { t: "Giải và kết luận đúng", kw: "", p: 0.5 }] },
    ];
    const H = window.__xpHook; H.add(Q);
    const e = { id: "exT", title: "Kiểm tra giữa kì I – Toán 9", kind: "gk1", duration: 45, qids: Q.map(q => q.id), classes: ["9A"], scoring: "2025", open: false };
        const out = [];
    H.setSave(async (name, blob) => { const buf = new Uint8Array(await blob.arrayBuffer()); let s = ""; for (let i = 0; i < buf.length; i += 0x8000) s += String.fromCharCode.apply(null, buf.subarray(i, i + 0x8000)); out.push({ name, b64: btoa(s) }); return true; });
    H.open(e);
    document.getElementById("xpSchool").value = "Trường THCS Thuận Bắc";
    document.getElementById("xpCodes").value = "2"; document.getElementById("xpExplain").checked = true; document.getElementById("xpLines").checked = true;
    await H.run("word"); const m1 = document.getElementById("xpMsg").textContent;
    await H.run("pdf"); const m2 = document.getElementById("xpMsg").textContent;
    return { out, m1, m2, vis: !document.getElementById("xpModal").hidden, info: document.getElementById("xpInfo").textContent };
  });
  console.log(files.m1, '|', files.m2, '| modal', files.vis, '|', files.info);
  for (const f of files.out) { fs.writeFileSync('xp_out/' + (f.name.endsWith('pdf') ? 'de.pdf' : 'de.docx'), Buffer.from(f.b64, 'base64')); console.log('file', f.name, Buffer.from(f.b64, 'base64').length); }
  await p.screenshot({ path: 'xp_out/modal.png' });
  console.log('errors', errs); await b.close();
})();
