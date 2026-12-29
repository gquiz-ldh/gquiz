import http from "node:http"; import fs from "node:fs"; import crypto from "node:crypto"; import assert from "node:assert"; import {execFile} from "node:child_process"; import {promisify} from "node:util"; const run=promisify(execFile);
// Thử toàn bộ quy trình với AI, GitHub, Firestore GIẢ LẬP: node covan/thu-nghiem.mjs (cần Chrome)
import {execFileSync} from "node:child_process"; const R=process.cwd();
const {privateKey}=crypto.generateKeyPairSync("rsa",{modulusLength:2048,privateKeyEncoding:{type:"pkcs8",format:"pem"},publicKeyEncoding:{type:"spki",format:"pem"}});
let log=[],aiQ=[],perm={thay:"admin",la:"read"},comments=[],issues=[],status429=true,cam403=false;
const sv=http.createServer(async(q,s)=>{let b="";for await(const c of q)b+=c;const u=decodeURIComponent(q.url);const j=(o,c=200)=>{s.statusCode=c;s.setHeader("content-type","application/json");s.end(JSON.stringify(o))};
 if(u.startsWith("/gem/models?"))return j({models:["gemini-3.8-flash","gemini-3.6-flash","gemini-3.5-flash-lite","gemini-3.8-flash-tts","gemini-4-argon"].map(n=>({name:"models/"+n,supportedGenerationMethods:["generateContent"]}))});
 if(u.startsWith("/gem/")){ if(cam403)return j({error:{code:403,status:"PERMISSION_DENIED",message:"Project 123456789012 bị chặn, khoá KHOABIMAT"}},403); if(u.includes("3.8-flash")&&status429)return j({error:1},429); const p=JSON.parse(b).contents[0].parts[0].text; log.push(["ai",u,p]); const a=aiQ.shift(); return j({candidates:[{finishReason:"STOP",content:{parts:[{text:typeof a==="string"?a:JSON.stringify(a)}]}}]});}
 if(u==="/token")return j({access_token:"x"});
 if(u.includes(":runQuery")){const c=JSON.parse(b).structuredQuery.from[0].collectionId;const f=o=>({document:{fields:conv(o)}});
  if(c==="skills")return j(Array.from({length:6},(_,i)=>f({uid:"UID"+i,name:"Nguyễn Văn Bí Mật",t:{a:{s:"Toán",n:"Phân số",r:3,c:10}}})));
  if(c==="scores")return j([f({uid:"UID1",game:"race"})]);
  return j([f({uid:"UID1",role:"student",at:1,text:"Em tên Bí Mật muốn làm lại các câu sai ngay lập tức gọi 0912345678 a@b.vn"})]);}
 if(u.includes("/permission"))return j({permission:perm[u.split("/").at(-2)]||"none"});
 log.push([q.method,u,b&&JSON.parse(b)]);
 if(u.includes("/issues?"))return j(issues); if(u.endsWith("/issues")&&q.method==="POST")return j({number:7});
 if(u.includes("/comments?"))return j(comments); if(/issues\/\d+$/.test(u)&&q.method==="GET")return j({labels:[{name:"cố vấn"},{name:"chờ duyệt"}]}); j({});});
const conv=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,typeof v==="string"?{stringValue:v}:typeof v==="number"?{integerValue:String(v)}:{mapValue:{fields:conv(v)}}]));
await new Promise(r=>sv.listen(0,r));const B="http://127.0.0.1:"+sv.address().port;
const base={...process.env,GITHUB_API_URL:B,GEMINI_BASE:B+"/gem",FIRESTORE_BASE:B,GITHUB_TOKEN:"t",GEMINI_API_KEY:"KHOABIMAT",CHO_MS:"1"};
const sa=JSON.stringify({project_id:"p",client_email:"c@x",private_key:privateKey,token_uri:B+"/token"});
const go=async(f,e={})=>{try{const r=await run("node",["covan/"+f],{cwd:R,env:{...base,...e},maxBuffer:1e8});return {c:0,o:r.stdout+r.stderr}}catch(x){return{c:x.code,o:x.stdout+x.stderr}}};
const y={ten:"Làm lại câu sai",van_de:"Quên",hoc_sinh_thay:"nút",giao_vien_thay:"-",cach_lam:["a"],muc:"nhỏ",tu_lam_duoc:true,can_cu:"góp ý chung"};
// 1 ý tưởng ngày: lần đầu chép nguyên văn → làm lại
aiQ=[{...y,can_cu:"muốn làm lại các câu sai ngay lập tức"},y];
let r=await go("ytuong.mjs",{FIREBASE_SERVICE_ACCOUNT:sa});assert.equal(r.c,0,r.o);
const pr=log.find(x=>x[0]==="ai")[2];assert(!/Nguyễn Văn Bí Mật|0912345678|a@b\.vn|UID1/.test(pr));assert(/Phân số.{0,20}30/.test(pr));assert(!/Bí Mật|0912/.test(r.o));
const post=log.filter(x=>x[0]==="POST");assert.equal(post.length,1);assert(r.o.includes("làm lại")&&r.o.includes("gemini-3.6-flash"));console.log("1 ok",pr.length);
// 1b lần sau được báo lỗi; chép mãi thì lần thứ ba không gửi góp ý cho AI nữa
{const p=log.filter(x=>x[0]==="ai").map(x=>x[2]);assert(!p[0].includes("BỊ LOẠI")&&p[1].includes("BỊ LOẠI"));const c={...y,can_cu:"muốn làm lại các câu sai ngay lập tức"};log=[];aiQ=[c,c,y];r=await go("ytuong.mjs",{FIREBASE_SERVICE_ACCOUNT:sa});assert.equal(r.c,0,r.o);const q=log.filter(x=>x[0]==="ai").map(x=>x[2]);assert(q.length===3&&q[1].includes("câu sai ngay lập tức")&&!q[2].includes("câu sai ngay lập tức")&&!q[2].includes("BỊ LOẠI"));assert(log.some(x=>x[0]==="POST"));console.log("1b ok");}
// 2 đủ phiếu thì nghỉ
log=[];issues=Array.from({length:5},()=>({state:"open",title:"x",labels:[{name:"chờ duyệt"}]}));r=await go("ytuong.mjs");assert(r.o.includes("nghỉ")&&!log.some(x=>x[0]==="POST"));console.log("2 ok");
// 2b Google từ chối khoá: báo rõ lý do, không lộ khoá và số dự án
issues=[];cam403=true;r=await go("ytuong.mjs");cam403=false;assert(r.c===1&&/từ chối khoá/.test(r.o)&&/PERMISSION_DENIED/.test(r.o)&&!/hết lượt|KHOABIMAT|123456789012/.test(r.o),r.o);console.log("2b ok");
// 3 lệnh từ người lạ / không phải lệnh
const ev=(b,u="thay",t="💡 Đếm")=>{fs.writeFileSync("/tmp/ev.json",JSON.stringify({sender:{login:u},issue:{number:7,title:t,body:"nd"},comment:{body:b,user:{login:u}}}));fs.writeFileSync("/tmp/out","");return{GITHUB_EVENT_PATH:"/tmp/ev.json",GITHUB_OUTPUT:"/tmp/out"}};
log=[];r=await go("lam.mjs",ev("duyệt","la"));assert(r.c===0&&log.length===0);r=await go("lam.mjs",ev("hay quá"));assert(log.length===0);r=await go("lam.mjs",ev("bỏ"));assert(log.some(x=>x[2]?.state==="closed"));console.log("3 ok");
// 4 duyệt: lần 1 cấm, lần 2 lỗi chạy, lần 3 đạt
const T='<button class="btn small" id="tplBtn">Tải mẫu Excel</button>';
const khoi=(a,b,k="return !!document.getElementById('cvX')")=>`<TOM_TAT>Đã thêm</TOM_TAT><CACH_THU>- xem</CACH_THU><KIEM_TRA>${k}</KIEM_TRA>\n<<<<<<< TIM\n${a}\n=======\n${b}\n>>>>>>> HET\n`;
const line=fs.readFileSync(R+"/index.html","utf8").split("\n").find(l=>l.includes('id="tplBtn"'));
const I="refreshAll();\ninitStore();";
comments=[{user:{login:"la"},body:"sửa: XOA HET DU LIEU"},{user:{login:"thay"},body:"sửa: màu xanh"}];
log=[];aiQ=[{muc:[20,21,152],lam_duoc:true},khoi(line,line+'\n<script src="https://x.y/a.js"></script>'),khoi(I,'khongCoHam();\n'+I),khoi(line,line+'\n<i id="cvX"></i>')];
r=await go("lam.mjs",ev("duyệt"));assert.equal(r.c,0,r.o);const ais=log.filter(x=>x[0]==="ai");assert(!ais[0][2].includes("XOA HET")&&ais[0][2].includes("màu xanh"));assert(/ra ngoài|mã ngoài/.test(ais[2][2]),r.o);assert(/khongCoHam/.test(ais[3][2]));assert(fs.readFileSync("/tmp/out","utf8").includes("xong=1"),r.o);
const h=fs.readFileSync(R+"/ket-qua/index.html");assert(fs.readFileSync(R+"/ket-qua/sw.js","utf8").includes(crypto.createHash("sha1").update(h).digest("hex").slice(0,10)));assert(!r.o.includes("KHOABIMAT"));console.log("4 ok",r.o.trim().split("\n").filter(x=>/Lần/.test(x)).join(" | "),"prompt",ais[1][2].length);
// 5 thất bại 3 lần → không gửi
log=[];aiQ=[{muc:[20]},"rác","rác","rác"];r=await go("lam.mjs",ev("duyệt"));assert(!fs.readFileSync("/tmp/out","utf8").includes("xong"));assert(log.some(x=>x[2]?.body?.includes("không gửi")));console.log("5 ok");
// 6 không tự làm được; 7 phiếu của thầy; người lạ mở phiếu
log=[];aiQ=[{muc:[],lam_duoc:false,ly_do:"cần máy chủ"}];r=await go("lam.mjs",ev("duyệt"));assert(log.some(x=>x[2]?.body?.includes("cần máy chủ")));
log=[];aiQ=[y];r=await go("ytuong.mjs",{...ev("","thay"),GITHUB_EVENT_NAME:"issues"});assert(log.some(x=>x[2]?.body?.startsWith("### Kế hoạch")),r.o);log=[];r=await go("ytuong.mjs",{...ev("","la"),GITHUB_EVENT_NAME:"issues"});assert.equal(log.length,0);console.log("6-7 ok");
// 8 vùng cấm
const la=await import(R+"/covan/lam.mjs");const g=fs.readFileSync(R+"/index.html","utf8");for(const [a,b] of [['"projectId": "gquiz-167d4"','"projectId": "khac"'],["const SK_MIN = 5","const SK_MIN = 5; db.doc('questions/x').delete()"],["const SK_MIN = 5","const SK_MIN = 5; fetch('/x')"]]){assert.equal(g.split(a).length,2);assert(la.kiemAnToan(g,g.replace(a,b)).loi.length)}assert.equal(la.kiemAnToan(g,g.replace("const SK_MIN = 5","const SK_MIN = 6")).loi.length,0);console.log("8 ok");
// 9 hộp góp ý
const th=await import(R+"/covan/thu.mjs");console.log("9",await th.soSanh(execFileSync("git",["show","9e19b51:index.html"],{cwd:R,encoding:"utf8",maxBuffer:1e8}),g,`const m=document.getElementById('gyModal');if(!document.getElementById('gyRow').hidden)throw new Error('khách không được thấy');m.hidden=false;return m.getBoundingClientRect().height>100`));
sv.close();fs.rmSync(R+"/ket-qua",{recursive:true});process.exit(0);
