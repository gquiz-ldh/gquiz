/* ================= ĐUA THÚ 3D: thú hoạt hình chạy trên đường đua, mỗi chướng ngại là một câu hỏi.
   Đúng: nhảy qua chướng ngại, tiến 1 bước. Sai: chướng ngại bật ra một cú đấm, thú bay lùi 1 bước, mắt xoay vòng. ================= */
const ZOO_ANIMALS = [
  { k: "chuot", n: "Chuột", e: "🐭", c: 0x9aa0b4, belly: 0xe9e4ee, ear: "big", inner: 0xffb3c8, snout: "small", nose: 0xff7aa2, tail: "thin", whisk: 1 },
  { k: "trau", n: "Trâu", e: "🐃", c: 0x4a4f60, belly: 0x6c7285, ear: "side", horn: "buffalo", snout: "muzzle", muz: 0x8d93a6, tail: "tuft" },
  { k: "bo", n: "Bò sữa", e: "🐮", c: 0xffffff, spots: 0x2a2a36, ear: "side", horn: "small", snout: "muzzle", muz: 0xffb6c4, tail: "thin" },
  { k: "ho", n: "Hổ", e: "🐯", c: 0xff9b2f, belly: 0xfff4e2, stripes: 0x2a2a36, ear: "round", inner: 0xfff4e2, snout: "muzzle", muz: 0xfff4e2, tail: "long", whisk: 1 },
  { k: "meo", n: "Mèo", e: "🐱", c: 0xffc56d, belly: 0xffffff, ear: "pointy", inner: 0xffb3c8, snout: "small", nose: 0xff7aa2, tail: "long", whisk: 1 },
  { k: "tho", n: "Thỏ", e: "🐰", c: 0xffffff, belly: 0xffe6ee, ear: "long", inner: 0xffb3c8, snout: "small", nose: 0xff7aa2, tail: "puff", teeth: 1 },
  { k: "rong", n: "Rồng", e: "🐲", c: 0x41d27e, belly: 0xfff1a8, horn: "dragon", spikes: 0xff7a3d, snout: "muzzle", muz: 0x8ff0b0, tail: "spike", whisk: 1 },
  { k: "ran", n: "Rắn", e: "🐍", c: 0x5cc23a, belly: 0xd9f59a, snake: 1, dots: 0x3d9a2a },
  { k: "ngua", n: "Ngựa", e: "🐴", c: 0xc07d42, mane: 0x5a3416, ear: "pointy", inner: 0xe8c39a, snout: "long", muz: 0xe8c39a, tail: "mane" },
  { k: "de", n: "Dê", e: "🐐", c: 0xd6a873, belly: 0xf1dcc0, horn: "goat", hornC: 0x6b4a2a, beard: 1, beardC: 0xf1dcc0, ear: "side", snout: "muzzle", muz: 0xffd9c4, tail: "puff" },
  { k: "khi", n: "Khỉ", e: "🐵", c: 0x9c6338, face: 0xffd7aa, ear: "monkey", snout: "monkey", tail: "curl" },
  { k: "ga", n: "Gà", e: "🐔", c: 0xffffff, comb: 0xff3b3b, snout: "beak", wings: 1, legs2: 1, tail: "feather" },
  { k: "cho", n: "Chó", e: "🐶", c: 0xe9b273, belly: 0xfff4e2, ear: "floppy", earC: 0x8a5a2e, snout: "muzzle", muz: 0xfff4e2, tail: "wag" },
  { k: "heo", n: "Heo", e: "🐷", c: 0xffb6ca, ear: "pig", snout: "pig", muz: 0xff8fb0, tail: "curl" },
  { k: "rua", n: "Rùa", e: "🐢", c: 0x92e27c, turtle: 1, shell: 0x3f9f4c, shellDot: 0xc9f08a },
  { k: "gautruc", n: "Gấu trúc", e: "🐼", c: 0xffffff, ear: "round", earC: 0x2a2a36, inner: 0x2a2a36, patch: 0x2a2a36, limbs: 0x2a2a36, snout: "small", nose: 0x2a2a36, tail: "puff" },
  { k: "gau", n: "Gấu nâu", e: "🐻", c: 0xa8703f, belly: 0xe8c39a, ear: "round", inner: 0xe8c39a, snout: "muzzle", muz: 0xe8c39a, tail: "puff", tailC: 0xa8703f },
  { k: "koala", n: "Koala", e: "🐨", c: 0xa9aebd, belly: 0xe9ecf3, ear: "big", inner: 0xffffff, snout: "koala" },
  { k: "cao", n: "Cáo", e: "🦊", c: 0xff8a3d, belly: 0xffffff, ear: "pointy", inner: 0x2a2a36, snout: "long", muz: 0xffffff, tail: "fox", whisk: 1 },
  { k: "sutu", n: "Sư tử", e: "🦁", c: 0xffc456, belly: 0xfff1d0, lion: 0xc96a1e, ear: "round", inner: 0xfff1d0, snout: "muzzle", muz: 0xfff1d0, tail: "tuft", whisk: 1 },
  { k: "voi", n: "Voi", e: "🐘", c: 0x9fb3d1, ear: "elephant", inner: 0xffc2d4, snout: "trunk", tail: "thin" },
  { k: "huou", n: "Hươu cao cổ", e: "🦒", c: 0xffcc55, spots: 0xb86b2a, horn: "ossicone", ear: "side", snout: "long", muz: 0xffe2a0, tail: "tuft" },
  { k: "ech", n: "Ếch", e: "🐸", c: 0x6fd65a, belly: 0xd8f7a8, frog: 1 },
  { k: "canhcut", n: "Cánh cụt", e: "🐧", c: 0x2a3350, belly: 0xffffff, face: 0xffffff, snout: "beak", wings: 1, legs2: 1 },
  { k: "vit", n: "Vịt", e: "🦆", c: 0xd8d2c4, belly: 0x9a5b34, headC: 0x1f8a46, ring: 0xffffff, wingC: 0x8a6a4a, snout: "duck", beakC: 0xffc21f, wings: 1, legs2: 1, tail: "duckt" },
  { k: "cu", n: "Cú mèo", e: "🦉", c: 0x9c6b43, belly: 0xe9cfa6, face: 0xf4e2c4, ear: "tuft", snout: "beak", wings: 1, legs2: 1, bigEyes: 1 },
  { k: "kylan", n: "Kỳ lân", e: "🦄", c: 0xffffff, mane: 0xff8fc8, rainbowMane: 1, horn: "uni", ear: "pointy", inner: 0xffc2e0, snout: "long", muz: 0xffe6f2, tail: "rainbow" },
  { k: "khunglong", n: "Khủng long", e: "🦖", c: 0x3fb84f, belly: 0xc9ef8a, spikes: 0x2a8a3a, snout: "rex", muz: 0x5ccf68, tail: "spike", fangs: 1, rex: 1 },
];
const ZOO_HATS = [["", "Không đội"], ["party", "🎉 Mũ sinh nhật"], ["crown", "👑 Vương miện"], ["nonla", "🎋 Nón lá"], ["cowboy", "🤠 Mũ cao bồi"], ["beanie", "🧶 Mũ len"], ["tophat", "🎩 Mũ ảo thuật"], ["flower", "🌸 Vòng hoa"], ["chef", "👨‍🍳 Mũ đầu bếp"], ["santa", "🎅 Mũ ông già Noel"], ["pirate", "🏴‍☠️ Mũ cướp biển"], ["cap", "🧢 Mũ lưỡi trai"], ["wizard", "🧙 Mũ phù thuỷ"], ["grad", "🎓 Mũ tốt nghiệp"], ["viking", "⚔️ Mũ chiến binh"], ["bunny", "🐰 Băng đô tai thỏ"]];
const ZOO_CLOTHES = [["", "Không mặc"], ["tee", "👕 Áo thun"], ["cape", "🦸 Áo choàng"], ["tutu", "🩰 Váy xoè"], ["scarf", "🧣 Khăn quàng"], ["overall", "👖 Quần yếm"], ["aodai", "👘 Áo dài đỏ"], ["jersey", "⚽ Áo bóng đá"], ["tux", "🤵 Áo vest nơ"], ["raincoat", "🧥 Áo mưa vàng"], ["armor", "🛡️ Áo giáp hiệp sĩ"], ["hawaii", "🌺 Áo hoa đi biển"], ["float", "🛟 Phao vịt"]];
const ZOO_ACCS = [["", "Không có"], ["glasses", "🕶️ Kính râm"], ["bow", "🎀 Nơ"], ["backpack", "🎒 Ba lô"], ["wings", "🪽 Cánh thiên thần"], ["balloon", "🎈 Bóng bay"], ["headset", "🎧 Tai nghe"], ["heartglass", "💖 Kính trái tim"], ["mustache", "🥸 Ria mép"], ["umbrella", "☂️ Ô cầu vồng"], ["guitar", "🎸 Đàn ghi-ta"], ["wand", "🪄 Đũa phép"], ["medal", "🥇 Huy chương"], ["flag", "🇻🇳 Cờ đỏ sao vàng"], ["jetpack", "🚀 Ba lô phản lực"], ["pacifier", "🍼 Núm vú giả"]];
const ZOO_OBS = ["rock", "log", "poop", "hole", "spikes", "mud", "cactus"];
const ZOO_OBS_NAME = { rock: "Cục đá to", log: "Khúc gỗ", poop: "Bãi phân", hole: "Cái hố sâu", spikes: "Hàng gai nhọn", mud: "Vũng bùn", cactus: "Cây xương rồng" };
const ZOO_R = { luyen: { n: 8, time: 0, ai: 0.42 }, loai: { n: 10, time: 45, ai: 0.5 }, banket: { n: 12, time: 38, ai: 0.58 }, chungket: { n: 14, time: 30, ai: 0.66 } };
Object.keys(ZOO_R).forEach((k) => { if (ROUNDS[k]) ROUNDS[k].zoo = ZOO_R[k]; });
const ZOO_D = 3.2, ZOO_LANE = 2.6;
const ZOO_GROSS = ["Eo ơi! 🤢", "Ọe! Thối quá!", "Kinh quá! 🤮", "Ai ỉa ở đây vậy?!", "Dính chân rồi! 😖"];
const ZOO_OUCH = ["BỐP!", "BỤP!", "ÚI DA!", "BINH!", "OÁI!"], ZOO_YAY = ["Hấp!", "Tuyệt!", "Vèo!", "Hay quá!", "Nhảy nè!"];
function zooOpt(list, v) { return list.some((x) => x[0] === v) ? v : ""; }
function zooMine() {
  let o = {}; try { o = JSON.parse(localStorage.getItem("gquiz-zoo") || "{}") || {}; } catch (e) {}
  return { a: ZOO_ANIMALS.some((x) => x.k === o.a) ? o.a : "cho", hat: zooOpt(ZOO_HATS, o.hat), cloth: zooOpt(ZOO_CLOTHES, o.cloth), acc: zooOpt(ZOO_ACCS, o.acc) };
}
function zooSave(p) { const o = { ...zooMine(), ...p }; try { localStorage.setItem("gquiz-zoo", JSON.stringify(o)); } catch (e) {} return o; }
function zooClean(z) { z = z || {}; return { a: ZOO_ANIMALS.some((x) => x.k === z.a) ? z.a : "meo", hat: zooOpt(ZOO_HATS, z.hat), cloth: zooOpt(ZOO_CLOTHES, z.cloth), acc: zooOpt(ZOO_ACCS, z.acc) }; }
const zooA = (k) => ZOO_ANIMALS.find((x) => x.k === k) || ZOO_ANIMALS[0];

/* ---- âm thanh vui nhộn (WebAudio, không cần tệp) ---- */
function zooSfx(type) {
  if (muted) return;
  try {
    actx = actx || new (window.AudioContext || window.webkitAudioContext)();
    const a = actx, t = a.currentTime;
    const osc = (wave, f0, f1, dur, vol, at = 0) => { const o = a.createOscillator(), g = a.createGain(); o.type = wave; o.frequency.setValueAtTime(f0, t + at); o.frequency.exponentialRampToValueAtTime(f1, t + at + dur); g.gain.setValueAtTime(0.0001, t + at); g.gain.exponentialRampToValueAtTime(vol, t + at + 0.015); g.gain.exponentialRampToValueAtTime(0.0001, t + at + dur); o.connect(g).connect(a.destination); o.start(t + at); o.stop(t + at + dur + 0.03); };
    const noise = (dur, vol, freq, at = 0) => { const b = a.createBuffer(1, Math.ceil(a.sampleRate * dur), a.sampleRate), d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / d.length); const s = a.createBufferSource(), f = a.createBiquadFilter(), g = a.createGain(); s.buffer = b; f.type = "lowpass"; f.frequency.value = freq; g.gain.value = vol; s.connect(f).connect(g).connect(a.destination); s.start(t + at); };
    if (type === "boing") { osc("sine", 260, 820, 0.22, 0.22); osc("triangle", 520, 1300, 0.18, 0.06, 0.02); }
    else if (type === "land") { osc("sine", 180, 90, 0.12, 0.18); }
    else if (type === "punch") { noise(0.16, 0.5, 1100); osc("sine", 150, 45, 0.2, 0.45); }
    else if (type === "slide") { osc("triangle", 1200, 240, 0.55, 0.14); }
    else if (type === "splat") { noise(0.22, 0.35, 500); osc("sine", 120, 60, 0.25, 0.25); }
    else if (type === "dizzy") { [1568, 1976, 1568, 2349].forEach((f, i) => osc("triangle", f, f * 0.98, 0.12, 0.06, 0.12 * i)); }
    else if (type === "honk") { osc("square", 330, 300, 0.12, 0.05); osc("square", 247, 220, 0.18, 0.05, 0.14); }
    else if (type === "squeak") { osc("sine", 900, 1500, 0.1, 0.12); osc("sine", 1300, 1800, 0.08, 0.08, 0.1); }
    else if (type === "fall") { osc("sine", 1300, 160, 0.65, 0.13); osc("triangle", 650, 90, 0.6, 0.05, 0.05); }
    else if (type === "squish") { noise(0.35, 0.5, 380); osc("sine", 240, 70, 0.3, 0.32); osc("sine", 95, 55, 0.22, 0.22, 0.14); }
    else if (type === "skid") { osc("sine", 1500, 260, 0.75, 0.13); noise(0.65, 0.16, 900, 0.05); }
    else if (type === "fart") { osc("sawtooth", 96, 64, 0.5, 0.13); osc("square", 118, 82, 0.38, 0.05, 0.06); noise(0.42, 0.12, 240); }
    else if (type === "ew") { osc("triangle", 560, 300, 0.32, 0.11); osc("triangle", 330, 250, 0.4, 0.09, 0.3); osc("sine", 180, 150, 0.35, 0.05, 0.3); }
    else if (type === "shake") { [0, 0.11, 0.22, 0.33].forEach((at) => noise(0.06, 0.22, 1800, at)); }
    else if (type === "yay") { [523, 659, 784, 1046, 1318].forEach((f, i) => osc("triangle", f, f, 0.16, 0.12, 0.08 * i)); }
  } catch (e) {}
}

/* ---- dựng một con thú hoạt hình (đầu to, mắt tròn, má hồng) kèm đồ trang trí ---- */
function zooBuild(THREE, B, cos) {
  const { mat, sph, at } = B;
  const cyl = (r1, r2, h, m, s = 16, open = false) => new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, s, 1, open), m);
  const box = (x, y, z, m) => new THREE.Mesh(new THREE.BoxGeometry(x, y, z), m);
  const cone = (r, h, m, s = 16) => new THREE.Mesh(new THREE.ConeGeometry(r, h, s), m);
  const tor = (r, t, m, arc = Math.PI * 2) => new THREE.Mesh(new THREE.TorusGeometry(r, t, 8, 20, arc), m);
  const hsph = (r, m) => new THREE.Mesh(new THREE.SphereGeometry(r, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2), m);
  cos = zooClean(cos); const A = zooA(cos.a);
  const root = new THREE.Group(), rig = new THREE.Group(), head = new THREE.Group(), body = new THREE.Group();
  root.add(rig); rig.add(body);
  const C = mat(A.c), BL = mat(A.belly ?? A.c), DK = mat(0x1d1d28), PINK = mat(A.inner ?? 0xffb3c8);
  const H = { root, rig, head, body, A, cos, legs: [], ears: [], extra: {} };
  let headY = 1.3, headZ = -0.18;
  // thân
  if (A.snake) {
    for (let i = 0; i < 6; i++) { const r = 0.34 - i * 0.035; const s = sph(r, i % 2 ? mat(A.dots) : C); at(s, Math.sin(i * 1.3) * 0.18, r, 0.05 + i * 0.36); body.add(s); H.legs.push(s); }
    const neck = sph(0.3, C); neck.scale.set(1, 1.5, 1); at(neck, 0, 0.62, -0.18); body.add(neck);
    headY = 1.18; headZ = -0.3;
  } else {
    const b = sph(0.52, C); b.scale.set(1, 0.92, 1.08); at(b, 0, 0.62, 0); body.add(b);
    if (A.belly && !A.turtle) { const bl = sph(0.42, BL); bl.scale.set(0.9, 0.85, 0.5); at(bl, 0, 0.6, -0.28); body.add(bl); }
    if (A.spots) [[0.32, 0.75, 0.15], [-0.28, 0.55, 0.3], [0.1, 0.9, 0.38]].forEach(([x, y, z]) => { const s = sph(0.16, mat(A.spots)); s.scale.set(1, 0.8, 0.5); at(s, x, y, z); s.lookAt(0, 0.62, 0); body.add(s); });
    if (A.stripes) for (let i = 0; i < 3; i++) for (const sx of [-1, 1]) { const s = box(0.05, 0.38, 0.1, mat(A.stripes)); at(s, sx * 0.5, 0.66, -0.1 + i * 0.22); s.rotation.z = sx * 0.2; body.add(s); }
    if (A.turtle) {
      const sh = hsph(0.62, mat(A.shell)); sh.scale.set(1, 0.75, 1.1); at(sh, 0, 0.55, 0.05); body.add(sh);
      [[0, 1.0, 0.05], [0.33, 0.85, -0.2], [-0.33, 0.85, -0.2], [0.33, 0.85, 0.32], [-0.33, 0.85, 0.32], [0, 0.85, 0.5]].forEach(([x, y, z]) => { const d = sph(0.13, mat(A.shellDot)); d.scale.set(1, 0.4, 1); at(d, x, y, z); d.lookAt(x * 3, y + 1, z * 3); body.add(d); });
      const rim = tor(0.6, 0.06, mat(0xfff1a8)); rim.rotation.x = Math.PI / 2; rim.scale.set(1, 1.1, 1); at(rim, 0, 0.55, 0.05); body.add(rim);
      headY = 1.05; headZ = -0.55;
    }
    if (A.wings) for (const sx of [-1, 1]) { const w = sph(0.24, A.wingC ? mat(A.wingC) : C); w.scale.set(0.35, 0.75, 1); at(w, sx * 0.5, 0.68, 0.05); w.rotation.z = sx * 0.2; body.add(w); H.extra["wing" + sx] = w; }
    if (A.rex) for (const sx of [-1, 1]) { const ar = cyl(0.05, 0.045, 0.26, C, 8); ar.rotation.x = -1.1; at(ar, sx * 0.3, 0.85, -0.42); body.add(ar); body.add(at(sph(0.06, C), sx * 0.3, 0.8, -0.55)); }
    if (A.spikes) for (let i = 0; i < 4; i++) { const s = cone(0.09, 0.22, mat(A.spikes), 8); at(s, 0, 1.06 - i * 0.12, 0.05 + i * 0.2); s.rotation.x = 0.5 + i * 0.25; body.add(s); }
    if (A.ring) { const rg = tor(0.3, 0.05, mat(A.ring)); rg.rotation.x = Math.PI / 2; at(rg, 0, 1.0, -0.12); body.add(rg); }
    // chân
    const legM = A.legs2 ? mat(0xffa41b) : A.limbs ? mat(A.limbs) : C;
    const legPos = A.rex ? [[-0.24, 0.12], [0.24, 0.12]] : A.legs2 ? [[-0.18, 0], [0.18, 0]] : [[-0.25, -0.24], [0.25, -0.24], [-0.25, 0.26], [0.25, 0.26]];
    for (const [x, z] of legPos) { const lg = new THREE.Group(); at(lg, x, 0.3, z); body.add(lg); const l = A.rex ? cyl(0.16, 0.13, 0.32, legM, 10) : cyl(A.legs2 ? 0.04 : 0.1, A.legs2 ? 0.04 : 0.12, 0.3, legM, 10); at(l, 0, -0.12, 0); lg.add(l); const f = sph(A.legs2 ? 0.08 : 0.13, A.legs2 || A.limbs ? legM : mat(A.belly ?? A.c), 12, 8); f.scale.set(1, 0.6, 1.25); at(f, 0, -0.27, -0.03); lg.add(f); H.legs.push(lg); }
  }
  // đuôi
  const tail = new THREE.Group(); at(tail, 0, A.snake ? 0.2 : 0.62, A.snake ? 2.1 : 0.52); body.add(tail); H.extra.tail = tail;
  if (A.tail === "thin") { const t = cyl(0.03, 0.02, 0.7, mat(A.nose ?? A.c), 8); t.rotation.x = 1.1; at(t, 0, 0.18, 0.28); tail.add(t); }
  else if (A.tail === "long" || A.tail === "wag") { const t = cyl(0.07, 0.05, 0.55, C, 10); t.rotation.x = -0.7; at(t, 0, 0.2, 0.2); tail.add(t); if (A.stripes) { const s = cyl(0.075, 0.075, 0.08, mat(A.stripes), 10); s.rotation.x = -0.7; at(s, 0, 0.3, 0.3); tail.add(s); } }
  else if (A.tail === "puff") tail.add(at(sph(0.15, mat(A.tailC ?? 0xffffff)), 0, 0, 0.02));
  else if (A.tail === "fox") { const t = sph(0.2, C); t.scale.set(0.8, 0.8, 2.2); t.rotation.x = -0.6; at(t, 0, 0.18, 0.32); tail.add(t); const tip = sph(0.13, mat(0xffffff)); at(tip, 0, 0.44, 0.7); tail.add(tip); }
  else if (A.tail === "tuft") { const t = cyl(0.03, 0.03, 0.55, C, 8); t.rotation.x = 0.9; at(t, 0, -0.05, 0.22); tail.add(t); tail.add(at(sph(0.08, mat(A.lion ?? 0x5a3416)), 0, -0.22, 0.45)); }
  else if (A.tail === "duckt") { const t = cone(0.12, 0.25, C, 8); t.rotation.x = -2.2; at(t, 0, 0.1, 0.08); tail.add(t); }
  else if (A.tail === "rainbow") [0xff5c5c, 0xffa83d, 0xffe14d, 0x6fd65a, 0x5ac8fa, 0xb07cff].forEach((c, i) => tail.add(at(sph(0.12 - i * 0.008, mat(c)), 0, 0.12 + i * 0.07, 0.05 + i * 0.09)));
  else if (A.tail === "curl") { const t = tor(0.1, 0.03, mat(A.muz ?? A.c)); at(t, 0, 0.08, 0.05); t.rotation.y = Math.PI / 2; tail.add(t); }
  else if (A.tail === "spike") { const t = cone(0.14, 0.6, C, 10); t.rotation.x = -1.9; at(t, 0, -0.1, 0.25); tail.add(t); tail.add(at(cone(0.08, 0.18, mat(A.spikes), 6), 0, 0.02, 0.42)); }
  else if (A.tail === "mane") { const t = cone(0.13, 0.55, mat(A.mane), 10); t.rotation.x = -2.4; at(t, 0, -0.12, 0.2); tail.add(t); }
  else if (A.tail === "feather") [-0.3, 0, 0.3].forEach((r, i) => { const f = sph(0.12, mat([0xff7a3d, 0x3aa8ff, 0x2fbf71][i])); f.scale.set(0.4, 1.4, 0.6); f.rotation.z = r; at(f, r * 0.4, 0.22, 0.05); tail.add(f); });
  // đầu
  at(head, 0, headY, headZ); rig.add(head);
  const hs = sph(A.turtle ? 0.44 : 0.56, mat(A.headC ?? A.c)); hs.scale.set(1.05, 0.95, 0.95); head.add(hs);
  const hr = A.turtle ? 0.44 / 0.56 : 1; head.scale.setScalar(A.turtle ? 1 : 1); H.hr = hr;
  if (A.face) { const f = sph(0.4, mat(A.face)); f.scale.set(1.12, 0.95, 0.5); at(f, 0, -0.05, -0.33); head.add(f); }
  if (A.stripes) for (const x of [-0.14, 0, 0.14]) { const s = box(0.05, 0.2, 0.06, mat(A.stripes)); at(s, x, 0.42, -0.25); s.rotation.x = -0.5; head.add(s); }
  if (A.spots) { const s = sph(0.15, mat(A.spots)); s.scale.set(1, 0.8, 0.4); at(s, 0.3, 0.25, -0.35); s.lookAt(0.9, 0.7, -1); head.add(s); }
  const fz = A.turtle ? -0.4 : -0.5, eyeZ = A.face ? -0.52 : fz + 0.03, eyeY = A.frog ? 0.4 : 0.08;
  if (A.patch) for (const sx of [-1, 1]) { const pt = sph(0.15, mat(A.patch)); pt.scale.set(0.95, 1.25, 0.4); pt.rotation.z = sx * 0.45; at(pt, sx * 0.2, 0.05, eyeZ + 0.05); head.add(pt); }
  if (A.frog) for (const sx of [-1, 1]) head.add(at(sph(0.18, mat(A.c)), sx * 0.22, 0.38, eyeZ + 0.12));
  const eyes = [], xeyes = [], eyeW = mat(0xffffff, { emissive: 0x777777 });
  for (const sx of [-1, 1]) {
    const e = new THREE.Group(); at(e, sx * 0.2 * hr, eyeY, eyeZ); if (A.bigEyes) e.scale.setScalar(1.3); head.add(e);
    const w = sph(0.13, eyeW, 16, 12); w.scale.set(1, 1.18, 0.5); e.add(w);
    const p = sph(0.088, DK, 14, 10); p.scale.set(1, 1.15, 0.5); at(p, -sx * 0.01, -0.01, -0.05); e.add(p);
    const hl = sph(0.032, mat(0xffffff, { emissive: 0xffffff })); at(hl, 0.03, 0.05, -0.1); e.add(hl);
    eyes.push(e);
    const x = new THREE.Group(); at(x, sx * 0.2 * hr, eyeY, eyeZ - 0.03); if (A.bigEyes) x.scale.setScalar(1.3); x.visible = false; head.add(x);
    // mắt xoáy ốc khi chóng mặt
    const xw = sph(0.13, eyeW, 16, 12); xw.scale.set(1, 1.15, 0.45); x.add(xw); const sp = tor(0.09, 0.02, DK, Math.PI * 1.6); at(sp, 0, 0, -0.06); x.add(sp); const sp2 = tor(0.045, 0.018, DK, Math.PI * 1.5); sp2.rotation.z = 1.5; at(sp2, 0, 0, -0.06); x.add(sp2); x.userData.sp = [sp, sp2];
    xeyes.push(x);
    const ck = sph(0.075, mat(0xff8fa3, { transparent: true, opacity: 0.65 })); ck.scale.set(1.25, 0.7, 0.4); at(ck, sx * 0.34 * hr, -0.1, fz + 0.1); head.add(ck);
  }
  H.eyes = eyes; H.xeyes = xeyes;
  // tai
  const earM = mat(A.earC ?? A.c);
  for (const sx of [-1, 1]) {
    let e = null;
    if (A.ear === "round") { e = new THREE.Group(); e.add(sph(0.15, earM)); const i = sph(0.09, PINK); at(i, 0, 0, -0.07); e.add(i); e.scale.z = 0.5; at(e, sx * 0.36, 0.42, -0.02); }
    else if (A.ear === "big") { e = new THREE.Group(); e.add(sph(0.25, earM)); const i = sph(0.16, PINK); at(i, 0, 0, -0.1); e.add(i); e.scale.z = 0.4; at(e, sx * 0.42, 0.42, 0.04); }
    else if (A.ear === "pointy") { e = new THREE.Group(); e.add(cone(0.15, 0.32, earM, 10)); const i = cone(0.08, 0.2, PINK, 8); at(i, 0, -0.03, -0.06); e.add(i); at(e, sx * 0.3, 0.52, 0); e.rotation.z = -sx * 0.32; }
    else if (A.ear === "long") { e = new THREE.Group(); const o = sph(0.12, earM); o.scale.set(0.85, 3, 0.45); e.add(o); const i = sph(0.07, PINK); i.scale.set(0.8, 3, 0.4); at(i, 0, 0, -0.04); e.add(i); at(e, sx * 0.17, 0.82, 0.05); e.rotation.z = -sx * 0.14; }
    else if (A.ear === "floppy") { e = new THREE.Group(); const o = sph(0.16, earM); o.scale.set(0.6, 1.6, 0.45); at(o, 0, -0.18, 0); e.add(o); at(e, sx * 0.5, 0.25, 0.02); e.rotation.z = sx * 0.35; }
    else if (A.ear === "side") { e = sph(0.12, earM); e.scale.set(1.8, 0.7, 0.6); at(e, sx * 0.58, 0.18, 0.02); }
    else if (A.ear === "monkey") { e = new THREE.Group(); e.add(sph(0.15, earM)); const i = sph(0.1, mat(A.face)); at(i, 0, 0, -0.06); e.add(i); e.scale.z = 0.5; at(e, sx * 0.58, 0.05, 0); }
    else if (A.ear === "elephant") { e = new THREE.Group(); const o = sph(0.36, earM); o.scale.set(0.25, 1.05, 1); e.add(o); const i = sph(0.26, PINK); i.scale.set(0.2, 1, 0.95); at(i, -sx * 0.03, 0, -0.02); e.add(i); at(e, sx * 0.6, 0.05, 0.08); e.rotation.y = sx * 0.35; }
    else if (A.ear === "tuft") { e = cone(0.09, 0.3, mat(0x6b4426), 8); at(e, sx * 0.3, 0.55, 0); e.rotation.z = -sx * 0.5; }
    else if (A.ear === "pig") { e = cone(0.12, 0.22, earM, 8); at(e, sx * 0.3, 0.5, -0.06); e.rotation.x = -0.5; e.rotation.z = -sx * 0.3; }
    if (e) { head.add(e); H.ears.push(e); }
  }
  // sừng, bờm, mào, râu
  if (A.horn === "curve") for (const sx of [-1, 1]) { const h = tor(0.2, 0.05, mat(0xfff1d6), Math.PI); at(h, sx * 0.42, 0.4, 0); h.rotation.set(0, Math.PI / 2, sx * 0.4); head.add(h); }
  if (A.horn === "small") for (const sx of [-1, 1]) { const h = cone(0.06, 0.2, mat(0xfff1d6), 8); at(h, sx * 0.26, 0.56, 0); h.rotation.z = -sx * 0.3; head.add(h); }
  if (A.horn === "buffalo") for (const sx of [-1, 1]) { const hg = new THREE.Group(), h = tor(0.32, 0.075, mat(0xe9e0cc), Math.PI * 0.55); h.rotation.z = Math.PI / 2; at(h, 0.78, 0.0, 0); hg.add(h); hg.add(at(sph(0.075, mat(0xe9e0cc)), 0.46, 0, 0)); at(hg, 0, 0.36, 0.05); hg.scale.x = sx; head.add(hg); }
  if (A.horn === "goat" || A.horn === "dragon") for (const sx of [-1, 1]) { const h = cone(0.07, 0.38, mat(A.horn === "dragon" ? 0xffd23f : A.hornC ?? 0xd9c7a3), 8); at(h, sx * 0.2, 0.6, 0.1); h.rotation.set(0.6, 0, -sx * 0.25); head.add(h); }
  if (A.horn === "uni") { const h = new THREE.Group(), gold = mat(0xffd23f, { emissive: 0x664400 }); h.add(cone(0.08, 0.48, gold, 12)); for (let i = 0; i < 3; i++) { const r = tor(0.065 - i * 0.017, 0.012, mat(0xffffff)); r.rotation.x = Math.PI / 2; at(r, 0, -0.14 + i * 0.12, 0); h.add(r); } at(h, 0, 0.66, -0.22); h.rotation.x = -0.45; head.add(h); }
  if (A.horn === "ossicone") for (const sx of [-1, 1]) { head.add(at(cyl(0.04, 0.045, 0.24, mat(0xffcc55), 8), sx * 0.16, 0.62, 0.05)); head.add(at(sph(0.07, mat(0xb86b2a)), sx * 0.16, 0.76, 0.05)); }
  if (A.lion) for (let i = 0; i < 14; i++) { const a = (i / 14) * Math.PI * 2, m = sph(0.2, mat(i % 2 ? A.lion : 0xe08a2e), 10, 8); at(m, Math.cos(a) * 0.55, Math.sin(a) * 0.52 + 0.02, 0.12); head.add(m); }
  if (A.mane) for (let i = 0; i < 5; i++) { const m = box(0.1, 0.22, 0.16, mat(A.rainbowMane ? [0xff5c5c, 0xffa83d, 0xffe14d, 0x6fd65a, 0x5ac8fa][i] : A.mane)); at(m, 0, 0.5 - i * 0.06, -0.1 + i * 0.14); m.rotation.x = 0.3 + i * 0.2; head.add(m); }
  if (A.comb) for (let i = 0; i < 3; i++) head.add(at(sph(0.1 - i * 0.012, mat(A.comb)), 0, 0.55 + (i === 1 ? 0.05 : 0), -0.18 + i * 0.13));
  if (A.beard) { const b = cone(0.07, 0.22, mat(A.beardC ?? 0xffffff), 8); b.rotation.x = Math.PI; at(b, 0, -0.5, -0.38); head.add(b); }
  // mõm, mũi, miệng
  let mouthY = -0.17, mouthZ = fz - 0.02;
  if (A.snout === "muzzle") { const m = sph(0.24, mat(A.muz)); m.scale.set(1.15, 0.78, 0.7); at(m, 0, -0.14, fz + 0.06); head.add(m); const n = sph(0.07, DK); n.scale.set(1.3, 0.9, 0.8); at(n, 0, -0.06, fz - 0.1); head.add(n); mouthY = -0.24; mouthZ = fz - 0.09; }
  else if (A.snout === "small") { head.add(at(sph(0.05, mat(A.nose)), 0, -0.05, fz - 0.03)); }
  else if (A.snout === "pig") { const s = cyl(0.16, 0.16, 0.14, mat(A.muz), 18); s.rotation.x = Math.PI / 2; at(s, 0, -0.1, fz - 0.03); head.add(s); for (const sx of [-1, 1]) head.add(at(sph(0.035, mat(0x9b3a5b)), sx * 0.06, -0.1, fz - 0.11)); mouthY = -0.3; mouthZ = fz + 0.02; }
  else if (A.snout === "long") { const m = sph(0.27, mat(A.muz)); m.scale.set(0.95, 0.75, 1.15); at(m, 0, -0.18, fz - 0.02); head.add(m); for (const sx of [-1, 1]) head.add(at(sph(0.035, DK), sx * 0.09, -0.14, fz - 0.31)); mouthY = -0.3; mouthZ = fz - 0.22; }
  else if (A.snout === "monkey") { const m = sph(0.2, mat(A.face)); m.scale.set(1.2, 0.8, 0.7); at(m, 0, -0.18, fz - 0.06); head.add(m); for (const sx of [-1, 1]) head.add(at(sph(0.025, DK), sx * 0.05, -0.12, fz - 0.2)); mouthY = -0.24; mouthZ = fz - 0.19; }
  else if (A.snout === "beak") { const b = cone(0.1, 0.24, mat(0xffa41b), 10); b.rotation.x = -Math.PI / 2; at(b, 0, -0.06, fz - 0.1); head.add(b); if (A.comb) { const w = sph(0.06, mat(0xff3b3b)); w.scale.set(0.8, 1.4, 0.8); at(w, 0, -0.22, fz - 0.03); head.add(w); } mouthY = -0.12; mouthZ = fz - 0.2; }
  else if (A.snout === "koala") { const n = sph(0.13, DK); n.scale.set(0.85, 1.25, 0.7); at(n, 0, -0.08, fz - 0.06); head.add(n); mouthY = -0.27; mouthZ = fz + 0.01; }
  else if (A.snout === "trunk") { const tm = mat(A.c); for (let i = 0; i < 6; i++) { const r = 0.11 - i * 0.01, t = sph(r, tm, 12, 8); at(t, 0, -0.1 - i * 0.085 + (i > 4 ? 0.05 : 0), fz - 0.08 - i * 0.05 - (i > 4 ? 0.06 : 0)); head.add(t); } const tip = cyl(0.065, 0.075, 0.05, mat(A.c), 12); tip.rotation.x = -0.9; at(tip, 0, -0.5, fz - 0.42); head.add(tip); for (const sx of [-1, 1]) { const tk = cone(0.04, 0.2, mat(0xfffbe8), 8); tk.rotation.x = -2.2; at(tk, sx * 0.17, -0.26, fz - 0.06); head.add(tk); } mouthY = -0.3; mouthZ = fz + 0.06; }
  else if (A.snout === "rex") { const m = sph(0.3, mat(A.muz)); m.scale.set(1.0, 0.7, 1.2); at(m, 0, -0.16, fz - 0.04); head.add(m); for (const sx of [-1, 1]) head.add(at(sph(0.03, DK), sx * 0.1, -0.06, fz - 0.36)); mouthY = -0.3; mouthZ = fz - 0.25; }
  else if (A.snout === "duck") { const b = sph(0.16, mat(A.beakC ?? 0xff9a1f)); b.scale.set(1.25, 0.38, 1.3); at(b, 0, -0.12, fz - 0.12); head.add(b); mouthY = -0.06; mouthZ = fz - 0.3; }
  else if (A.snake) { mouthY = -0.2; }
  if (A.whisk) for (const sx of [-1, 1]) for (const r of [-0.12, 0.12]) { const w = box(0.26, 0.012, 0.012, DK); at(w, sx * 0.3, -0.12 + r * 0.3, fz - 0.02); w.rotation.z = sx * r; head.add(w); }
  if (A.teeth) for (const sx of [-1, 1]) head.add(at(box(0.05, 0.07, 0.02, mat(0xffffff)), sx * 0.028, -0.15, fz - 0.03));
  if (A.fangs) for (const sx of [-1, 1]) { const f = cone(0.025, 0.07, mat(0xffffff), 6); f.rotation.x = Math.PI; at(f, sx * 0.06, mouthY - 0.02, mouthZ - 0.03); head.add(f); }
  const smile = tor(A.frog ? 0.2 : 0.07, A.frog ? 0.022 : 0.018, mat(0x3a1a24), Math.PI); smile.rotation.z = Math.PI; at(smile, 0, mouthY + 0.02, mouthZ); head.add(smile);
  const ouch = sph(0.075, mat(0x5a1a2a)); ouch.scale.set(1, 1.35, 0.45); at(ouch, 0, mouthY - 0.02, mouthZ); ouch.visible = false; head.add(ouch);
  const tongue = sph(0.08, mat(0xff5c8a)); tongue.scale.set(1, 2.1, 0.5); at(tongue, 0.04, mouthY - 0.11, mouthZ - 0.01); tongue.rotation.z = 0.35; tongue.visible = false; head.add(tongue);
  if (A.snake) { const f = new THREE.Group(); for (const sx of [-1, 1]) { const p = box(0.025, 0.012, 0.14, mat(0xff3b5c)); at(p, sx * 0.025, 0, -0.07); p.rotation.y = sx * 0.3; f.add(p); } at(f, 0, mouthY - 0.02, mouthZ - 0.1); f.visible = false; head.add(f); H.extra.fork = f; }
  H.smile = smile; H.ouch = ouch; H.tongue = tongue;
  // giọt mồ hôi + sao bay quanh đầu khi chóng mặt
  const sweat = sph(0.07, mat(0x7fd6ff, { transparent: true, opacity: 0.9 })); sweat.scale.set(0.8, 1.3, 0.8); at(sweat, 0.42, 0.42, -0.2); sweat.visible = false; head.add(sweat); H.sweat = sweat;
  const stars = new THREE.Group(); at(stars, 0, 0.95, 0); stars.visible = false; head.add(stars); H.stars = stars;
  for (let i = 0; i < 5; i++) { const s = new THREE.Mesh(new THREE.OctahedronGeometry(0.15, 0), mat([0xffd23f, 0xff7ab8, 0x7fd6ff][i % 3], { emissive: 0x665500 })); const a = (i / 5) * Math.PI * 2; at(s, Math.cos(a) * 0.6, Math.sin(a * 2) * 0.06, Math.sin(a) * 0.6); stars.add(s); }
  // ---- đồ trang trí ----
  const top = A.turtle ? 0.42 : 0.52;
  const hat = new THREE.Group(); at(hat, 0, top, 0.02); head.add(hat);
  if (cos.hat === "party") { const c = cone(0.2, 0.5, mat(0xff5fa2), 16); at(c, 0, 0.22, 0); hat.add(c); for (let i = 0; i < 3; i++) { const r = tor(0.16 - i * 0.05, 0.022, mat([0xffd23f, 0x3aa8ff, 0x2fbf71][i])); r.rotation.x = Math.PI / 2; at(r, 0, 0.06 + i * 0.13, 0); hat.add(r); } hat.add(at(sph(0.08, mat(0xffd23f)), 0, 0.48, 0)); hat.rotation.z = 0.25; }
  else if (cos.hat === "crown") { const gold = mat(0xffd23f, { emissive: 0x664400 }); hat.add(at(cyl(0.25, 0.25, 0.16, gold, 18, true), 0, 0.06, 0)); for (let i = 0; i < 6; i++) { const a = (i / 6) * Math.PI * 2; hat.add(at(cone(0.05, 0.14, gold, 6), Math.cos(a) * 0.24, 0.2, Math.sin(a) * 0.24)); hat.add(at(sph(0.035, mat([0xff3b5c, 0x3aa8ff][i % 2])), Math.cos(a) * 0.255, 0.07, Math.sin(a) * 0.255)); } }
  else if (cos.hat === "nonla") { const c = cone(0.72, 0.36, mat(0xead18e), 24); at(c, 0, 0.1, 0); hat.add(c); const r = tor(0.5, 0.012, mat(0xc9a65a)); r.rotation.x = Math.PI / 2; at(r, 0, 0.02, 0); hat.add(r); }
  else if (cos.hat === "cowboy") { const br = mat(0xa0632f); hat.add(at(cyl(0.58, 0.58, 0.04, br, 24), 0, 0, 0)); hat.add(at(cyl(0.24, 0.28, 0.3, br, 18), 0, 0.16, 0)); hat.add(at(cyl(0.285, 0.285, 0.06, mat(0xff3b5c), 18), 0, 0.06, 0)); }
  else if (cos.hat === "beanie") { const b = hsph(0.5, mat(0x3aa8ff)); b.scale.y = 0.75; at(b, 0, -0.18, 0); hat.add(b); hat.add(at(cyl(0.5, 0.5, 0.1, mat(0xffffff), 20), 0, -0.16, 0)); hat.add(at(sph(0.11, mat(0xff5fa2)), 0, 0.22, 0)); }
  else if (cos.hat === "tophat") { const k = mat(0x2a2a36); hat.add(at(cyl(0.42, 0.42, 0.04, k, 22), 0, 0, 0)); hat.add(at(cyl(0.25, 0.25, 0.46, k, 20), 0, 0.24, 0)); hat.add(at(cyl(0.255, 0.255, 0.08, mat(0xff3b5c), 20), 0, 0.08, 0)); hat.rotation.z = -0.15; }
  else if (cos.hat === "flower") { const r = tor(0.38, 0.05, mat(0x2fbf71)); r.rotation.x = Math.PI / 2; at(r, 0, -0.06, 0); hat.add(r); for (let i = 0; i < 7; i++) { const a = (i / 7) * Math.PI * 2; hat.add(at(sph(0.08, mat([0xff5fa2, 0xffd23f, 0xffffff, 0xb07cff][i % 4])), Math.cos(a) * 0.38, -0.02, Math.sin(a) * 0.38)); } }
  else if (cos.hat === "chef") { const w = mat(0xffffff, { emissive: 0x222222 }); hat.add(at(cyl(0.26, 0.24, 0.26, w, 18), 0, 0.12, 0)); for (let i = 0; i < 5; i++) { const a = (i / 5) * Math.PI * 2; hat.add(at(sph(0.15, w), Math.cos(a) * 0.15, 0.33, Math.sin(a) * 0.15)); } hat.add(at(sph(0.17, w), 0, 0.4, 0)); }
  else if (cos.hat === "santa") { const rd = mat(0xe8323c); const c = cone(0.3, 0.6, rd, 16); c.rotation.z = 0.35; at(c, 0.08, 0.25, 0); hat.add(c); const tr = tor(0.3, 0.07, mat(0xffffff)); tr.rotation.x = Math.PI / 2; hat.add(at(tr, 0, 0.02, 0)); hat.add(at(sph(0.1, mat(0xffffff)), 0.3, 0.48, 0)); }
  else if (cos.hat === "pirate") { const k = mat(0x23202c); const br = cyl(0.56, 0.56, 0.04, k, 22); br.scale.z = 0.62; at(br, 0, 0, 0); hat.add(br); const cr = hsph(0.33, k); cr.scale.y = 0.8; hat.add(cr); const fl = box(1.0, 0.34, 0.05, k); at(fl, 0, 0.16, -0.2); fl.rotation.x = 0.18; hat.add(fl); const tr = box(1.0, 0.035, 0.06, mat(0xffd23f)); at(tr, 0, 0.32, -0.23); tr.rotation.x = 0.18; hat.add(tr); hat.add(at(sph(0.07, mat(0xffffff)), 0, 0.2, -0.25)); for (const sx of [-1, 1]) { const bn = box(0.16, 0.03, 0.03, mat(0xffffff)); bn.rotation.z = sx * 0.7; at(bn, 0, 0.11, -0.25); hat.add(bn); } }
  else if (cos.hat === "cap") { const bl = mat(0xff5c5c); const c = hsph(0.47, bl); c.scale.y = 0.62; at(c, 0, -0.12, 0); hat.add(c); const br = cyl(0.3, 0.3, 0.03, bl, 18); br.scale.z = 1.2; at(br, 0, -0.1, -0.42); hat.add(br); hat.add(at(sph(0.05, mat(0xffffff)), 0, 0.17, 0)); }
  else if (cos.hat === "wizard") { const pu = mat(0x6b4fd8); hat.add(at(cyl(0.5, 0.5, 0.03, pu, 22), 0, 0, 0)); const c = cone(0.26, 0.75, pu, 16); c.rotation.z = -0.2; at(c, -0.06, 0.37, 0); hat.add(c); for (let i = 0; i < 4; i++) hat.add(at(new THREE.Mesh(new THREE.OctahedronGeometry(0.05, 0), mat(0xffd23f, { emissive: 0x664400 })), Math.cos(i * 1.7) * 0.18, 0.15 + i * 0.12, -0.18 + i * 0.03)); }
  else if (cos.hat === "grad") { const k = mat(0x23202c); hat.add(at(cyl(0.27, 0.29, 0.16, k, 18), 0, 0.02, 0)); const bd = box(0.7, 0.04, 0.7, k); bd.rotation.y = Math.PI / 4; at(bd, 0, 0.12, 0); hat.add(bd); hat.add(at(sph(0.04, mat(0xffd23f)), 0, 0.15, 0)); const ts = cyl(0.015, 0.015, 0.3, mat(0xffd23f), 5); at(ts, 0.3, 0.0, -0.1); hat.add(ts); hat.add(at(cone(0.04, 0.1, mat(0xffd23f), 6), 0.3, -0.16, -0.1)); }
  else if (cos.hat === "viking") { const c = hsph(0.45, mat(0xb9c0cc, { emissive: 0x222233 })); c.scale.y = 0.7; at(c, 0, -0.12, 0); hat.add(c); const tr = tor(0.45, 0.04, mat(0xc9973a)); tr.rotation.x = Math.PI / 2; hat.add(at(tr, 0, -0.1, 0)); for (const sx of [-1, 1]) { const h = cone(0.08, 0.36, mat(0xfff6e0), 10); h.rotation.z = -sx * 0.9; at(h, sx * 0.48, 0.1, 0); hat.add(h); } }
  else if (cos.hat === "bunny") { const bd = tor(0.5, 0.035, mat(0xff8fc8), Math.PI); bd.rotation.y = Math.PI / 2; at(bd, 0, -0.45, 0); hat.add(bd); for (const sx of [-1, 1]) { const e = sph(0.1, mat(0xffffff)); e.scale.set(0.8, 3, 0.4); e.rotation.z = -sx * 0.15; at(e, sx * 0.18, 0.25, 0); hat.add(e); const i = sph(0.06, mat(0xffb3c8)); i.scale.set(0.7, 3, 0.3); i.rotation.z = -sx * 0.15; at(i, sx * 0.18, 0.25, -0.03); hat.add(i); } }
  if (A.ear === "long" && cos.hat && cos.hat !== "flower") hat.position.y += 0.05;
  if (A.horn === "uni" && cos.hat && cos.hat !== "flower" && cos.hat !== "bunny") hat.position.y += 0.12;
  const cl = new THREE.Group(); body.add(cl); H.extra.cloth = cl;
  const sy = A.snake ? 0.62 : 0.62, sz = A.snake ? -0.18 : 0;
  if (!A.turtle) {
    if (cos.cloth === "tee") { cl.add(at(cyl(0.535, 0.545, 0.42, mat(0x3aa8ff), 22, true), 0, sy + 0.08, sz)); const st = new THREE.Mesh(new THREE.CircleGeometry(0.13, 5), mat(0xffd23f)); at(st, 0, sy + 0.1, sz - 0.55); st.rotation.y = Math.PI; cl.add(st); }
    else if (cos.cloth === "cape") { const c = box(0.8, 0.9, 0.04, mat(0xff3b3b)); at(c, 0, -0.42, 0); const pv = new THREE.Group(); at(pv, 0, 1.0, 0.42); pv.rotation.x = 0.25; pv.add(c); cl.add(pv); H.extra.cape = pv; }
    else if (cos.cloth === "tutu") { const t = cyl(0.55, 0.85, 0.2, mat(0xff8fc8, { side: THREE.DoubleSide }), 20, true); at(t, 0, sy - 0.12, sz); cl.add(t); }
    else if (cos.cloth === "scarf") { const s = tor(0.34, 0.08, mat(0xff3b3b)); s.rotation.x = Math.PI / 2; at(s, 0, 0.98, -0.08); cl.add(s); const tl = box(0.16, 0.4, 0.06, mat(0xffd23f)); at(tl, 0.18, 0.8, -0.4); tl.rotation.z = 0.2; cl.add(tl); H.extra.scarf = tl; }
    else if (cos.cloth === "aodai") { const rd = mat(0xe8323c, { side: THREE.DoubleSide }); cl.add(at(cyl(0.54, 0.56, 0.42, rd, 22, true), 0, sy + 0.06, sz)); for (const dz of [-1, 1]) { const f = box(0.42, 0.52, 0.03, rd); at(f, 0, sy - 0.32, sz + dz * 0.5); f.rotation.x = dz * -0.18; cl.add(f); const st = new THREE.Mesh(new THREE.CircleGeometry(0.08, 5), mat(0xffd23f)); at(st, 0, sy - 0.22, sz + dz * 0.53); if (dz < 0) st.rotation.y = Math.PI; cl.add(st); } const co = tor(0.3, 0.04, mat(0xffd23f)); co.rotation.x = Math.PI / 2; at(co, 0, sy + 0.3, sz - 0.05); cl.add(co); }
    else if (cos.cloth === "jersey") { cl.add(at(cyl(0.535, 0.545, 0.42, mat(0x2fbf71), 22, true), 0, sy + 0.08, sz)); for (const y of [0, 0.16]) cl.add(at(cyl(0.548, 0.548, 0.05, mat(0xffffff), 22, true), 0, sy + y, sz)); const n = new THREE.Mesh(new THREE.CircleGeometry(0.12, 18), mat(0xffffff)); at(n, 0, sy + 0.08, sz - 0.56); n.rotation.y = Math.PI; cl.add(n); }
    else if (cos.cloth === "tux") { cl.add(at(cyl(0.535, 0.545, 0.42, mat(0x23202c), 22, true), 0, sy + 0.08, sz)); const sh = box(0.26, 0.4, 0.05, mat(0xffffff)); at(sh, 0, sy + 0.08, sz - 0.52); cl.add(sh); for (let i = 0; i < 2; i++) cl.add(at(sph(0.025, mat(0x23202c)), 0, sy + 0.02 + i * 0.1, sz - 0.56)); const bt = new THREE.Group(); for (const sx of [-1, 1]) { const c = cone(0.08, 0.14, mat(0xe8323c), 8); c.rotation.z = sx * Math.PI / 2; at(c, sx * 0.07, 0, 0); bt.add(c); } at(bt, 0, sy + 0.3, sz - 0.55); cl.add(bt); }
    else if (cos.cloth === "raincoat") { const y = mat(0xffd23f, { side: THREE.DoubleSide }); cl.add(at(cyl(0.53, 0.7, 0.6, y, 22, true), 0, sy - 0.02, sz)); const hd = tor(0.3, 0.09, y, Math.PI * 1.3); hd.rotation.set(0, Math.PI / 2, 0.6); at(hd, 0, 1.05, 0.18); cl.add(hd); for (let i = 0; i < 3; i++) cl.add(at(sph(0.03, mat(0x3aa8ff)), 0, sy + 0.15 - i * 0.14, sz - 0.6 - i * 0.03)); }
    else if (cos.cloth === "armor") { const st = mat(0xc9d1de, { emissive: 0x222233 }); cl.add(at(cyl(0.55, 0.56, 0.44, st, 22, true), 0, sy + 0.06, sz)); const rim = tor(0.555, 0.03, mat(0xffd23f)); rim.rotation.x = Math.PI / 2; cl.add(at(rim, 0, sy + 0.28, sz)); const sd = new THREE.Group(); const sp = cyl(0.22, 0.22, 0.05, mat(0x3b6fd6), 6); sp.rotation.z = Math.PI / 2; sd.add(sp); const cr = box(0.06, 0.24, 0.24, mat(0xffd23f)); at(cr, 0.03, 0, 0); sd.add(cr); at(sd, 0.6, sy, sz); cl.add(sd); }
    else if (cos.cloth === "hawaii") { cl.add(at(cyl(0.535, 0.545, 0.42, mat(0x30c5d8), 22, true), 0, sy + 0.08, sz)); for (let i = 0; i < 9; i++) { const a = (i / 9) * Math.PI * 2; cl.add(at(sph(0.07, mat([0xff5fa2, 0xffd23f, 0xffffff][i % 3]), 8, 6), Math.cos(a) * 0.55, sy + 0.02 + (i % 3) * 0.1, sz + Math.sin(a) * 0.55)); } }
    else if (cos.cloth === "float") { const ring = tor(0.6, 0.16, mat(0xffd23f)); ring.rotation.x = Math.PI / 2; at(ring, 0, sy - 0.08, sz); cl.add(ring); const dh = sph(0.18, mat(0xffd23f)); at(dh, 0, sy + 0.12, sz - 0.72); cl.add(dh); const bk = sph(0.09, mat(0xff9a1f)); bk.scale.set(1.2, 0.45, 1.2); at(bk, 0, sy + 0.08, sz - 0.88); cl.add(bk); for (const sx of [-1, 1]) cl.add(at(sph(0.03, mat(0x1d1d28)), sx * 0.07, sy + 0.18, sz - 0.86)); }
    else if (cos.cloth === "overall") { cl.add(at(cyl(0.54, 0.5, 0.36, mat(0x3b6fd6), 22, true), 0, sy - 0.12, sz)); for (const sx of [-1, 1]) { const s = box(0.08, 0.5, 0.05, mat(0x3b6fd6)); at(s, sx * 0.2, sy + 0.22, sz - 0.47); cl.add(s); cl.add(at(sph(0.04, mat(0xffd23f)), sx * 0.2, sy + 0.12, sz - 0.5)); } }
  }
  const ac = new THREE.Group(); rig.add(ac); H.extra.acc = ac;
  if (cos.acc === "glasses") { const g = new THREE.Group(); for (const sx of [-1, 1]) { const l = cyl(0.13, 0.13, 0.03, mat(0x1d1d28, { emissive: 0x111133 }), 18); l.rotation.x = Math.PI / 2; at(l, sx * 0.2 * hr, 0, 0); g.add(l); } g.add(at(box(0.16, 0.025, 0.025, DK), 0, 0.03, 0)); at(g, 0, eyeY + 0.02, eyeZ - 0.08); g.userData.y0 = g.position.y; head.add(g); H.extra.glasses = g; }
  else if (cos.acc === "bow") { const g = new THREE.Group(); for (const sx of [-1, 1]) { const c = cone(0.11, 0.2, mat(0xff3b5c), 10); c.rotation.z = sx * Math.PI / 2; at(c, sx * 0.1, 0, 0); g.add(c); } g.add(sph(0.05, mat(0xff3b5c))); at(g, 0, A.snake ? 0.9 : 0.98, A.snake ? -0.45 : -0.44); ac.add(g); }
  else if (cos.acc === "backpack") { const b = box(0.5, 0.5, 0.25, mat(0xffd23f)); at(b, 0, 0.72, 0.52); ac.add(b); ac.add(at(box(0.4, 0.18, 0.06, mat(0xff8a3d)), 0, 0.62, 0.66)); }
  else if (cos.acc === "wings") for (const sx of [-1, 1]) { const pv = new THREE.Group(); at(pv, sx * 0.2, 0.95, 0.42); const w = sph(0.3, mat(0xffffff, { emissive: 0x444444 })); w.scale.set(1.3, 0.75, 0.2); at(w, sx * 0.3, 0.1, 0); pv.add(w); pv.rotation.y = sx * -0.5; ac.add(pv); H.extra["fly" + sx] = pv; }
  else if (cos.acc === "balloon") { const g = new THREE.Group(); const s = cyl(0.008, 0.008, 1.3, mat(0xffffff), 4); at(s, 0, 0.65, 0); g.add(s); const b = sph(0.28, mat(0xff3b5c, { emissive: 0x330000 })); b.scale.y = 1.15; at(b, 0, 1.45, 0); g.add(b); at(g, 0.48, 0.75, 0.3); ac.add(g); H.extra.balloon = g; }
  else if (cos.acc === "headset") { const k = mat(0x2a2a36); const band = tor(0.52, 0.04, k, Math.PI); at(band, 0, 0.05, 0); band.rotation.y = Math.PI / 2; head.add(band); for (const sx of [-1, 1]) { const c = cyl(0.14, 0.14, 0.1, mat(0xff5fa2), 16); c.rotation.z = Math.PI / 2; at(c, sx * 0.55, 0.0, 0); head.add(c); } }
  if (cos.acc === "heartglass") { const g = new THREE.Group(), pk = mat(0xff4f9a, { emissive: 0x440022 }); for (const sx of [-1, 1]) { const ht = new THREE.Group(); for (const hx of [-1, 1]) { const b = cyl(0.065, 0.065, 0.03, pk, 14); b.rotation.x = Math.PI / 2; at(b, hx * 0.055, 0.03, 0); ht.add(b); } const tp = cone(0.1, 0.13, pk, 4); tp.rotation.z = Math.PI; tp.scale.z = 0.25; at(tp, 0, -0.06, 0); ht.add(tp); at(ht, sx * 0.2 * hr, 0, 0); g.add(ht); } g.add(at(box(0.14, 0.022, 0.022, DK), 0, 0.04, 0)); at(g, 0, eyeY + 0.02, eyeZ - 0.08); g.userData.y0 = g.position.y; head.add(g); H.extra.glasses = g; }
  else if (cos.acc === "mustache") { const g = new THREE.Group(), br = mat(0x4a2c17); for (const sx of [-1, 1]) { const m = sph(0.08, br); m.scale.set(1.6, 0.55, 0.6); m.rotation.z = sx * -0.25; at(m, sx * 0.1, 0, 0); g.add(m); const cu = tor(0.04, 0.018, br, Math.PI); cu.rotation.z = sx > 0 ? 0 : Math.PI; at(cu, sx * 0.22, 0.03, 0); g.add(cu); } at(g, 0, mouthY + 0.08, mouthZ - 0.05); head.add(g); }
  else if (cos.acc === "pacifier") { const g = new THREE.Group(); const sh = cyl(0.1, 0.1, 0.03, mat(0x5ac8fa), 16); sh.rotation.x = Math.PI / 2; g.add(sh); const rg = tor(0.07, 0.02, mat(0xff8fc8)); at(rg, 0, 0, -0.04); g.add(rg); at(g, 0, mouthY - 0.02, mouthZ - 0.06); head.add(g); }
  else if (cos.acc === "umbrella") { const g = new THREE.Group(); g.add(at(cyl(0.015, 0.015, 1.1, mat(0x8a5a2e), 5), 0, 0.55, 0)); const cols = [0xff5c5c, 0xffa83d, 0xffe14d, 0x6fd65a, 0x5ac8fa, 0xb07cff]; for (let i = 0; i < 6; i++) { const seg = new THREE.Mesh(new THREE.ConeGeometry(0.62, 0.3, 6, 1, true, (i / 6) * Math.PI * 2, Math.PI / 3), mat(cols[i], { side: THREE.DoubleSide })); at(seg, 0, 1.2, 0); g.add(seg); } at(g, 0.5, 0.5, 0.1); g.rotation.z = -0.15; ac.add(g); H.extra.umb = g; }
  else if (cos.acc === "guitar") { const g = new THREE.Group(), wd = mat(0xd9893a); g.add(at(sph(0.2, wd), 0, 0, 0)); g.add(at(sph(0.15, wd), 0, 0.22, 0)); g.children.forEach((c) => c.scale.z = 0.35); g.add(at(sph(0.06, DK), 0, 0.05, -0.06)); g.add(at(box(0.06, 0.5, 0.04, mat(0x6b4426)), 0, 0.55, 0)); g.rotation.z = 0.5; at(g, 0, 0.72, 0.56); ac.add(g); }
  else if (cos.acc === "wand") { const g = new THREE.Group(); g.add(at(cyl(0.015, 0.015, 0.55, mat(0x2a2a36), 5), 0, 0.27, 0)); const st = new THREE.Mesh(new THREE.OctahedronGeometry(0.1, 0), mat(0xffd23f, { emissive: 0x886600 })); st.scale.z = 0.4; at(st, 0, 0.6, 0); g.add(st); at(g, 0.55, 0.45, -0.15); g.rotation.z = -0.4; ac.add(g); H.extra.wand = st; }
  else if (cos.acc === "medal") { const g = new THREE.Group(); for (const sx of [-1, 1]) { const rb = box(0.07, 0.3, 0.02, mat(0xe8323c)); rb.rotation.z = sx * 0.35; at(rb, sx * 0.07, 0.12, 0); g.add(rb); } const d = cyl(0.1, 0.1, 0.03, mat(0xffd23f, { emissive: 0x664400 }), 18); d.rotation.x = Math.PI / 2; g.add(d); at(g, 0, A.snake ? 0.75 : 0.72, A.snake ? -0.48 : -0.52); ac.add(g); }
  else if (cos.acc === "flag") { const g = new THREE.Group(); g.add(at(cyl(0.015, 0.015, 1.2, mat(0xdddddd), 5), 0, 0.6, 0)); const fl = box(0.02, 0.32, 0.48, mat(0xda251d)); at(fl, 0, 1.04, -0.24); g.add(fl); const st = new THREE.Mesh(new THREE.CircleGeometry(0.09, 5), mat(0xffff00, { side: THREE.DoubleSide })); st.rotation.y = Math.PI / 2; at(st, 0.015, 1.04, -0.24); g.add(st); at(g, 0, 0.6, 0.5); ac.add(g); H.extra.flagF = fl; }
  else if (cos.acc === "jetpack") { const g = new THREE.Group(); const fl = []; for (const sx of [-1, 1]) { g.add(at(cyl(0.11, 0.11, 0.45, mat(0xc9d1de, { emissive: 0x222233 }), 12), sx * 0.13, 0, 0)); g.add(at(cone(0.11, 0.14, mat(0xff5c5c), 12), sx * 0.13, 0.3, 0)); const f = cone(0.08, 0.25, mat(0xffa83d, { emissive: 0xff6600 }), 8); f.rotation.x = Math.PI; at(f, sx * 0.13, -0.36, 0); g.add(f); fl.push(f); } at(g, 0, 0.75, 0.55); ac.add(g); H.extra.flames = fl; }
  const shad = new THREE.Mesh(new THREE.CircleGeometry(0.62, 24), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.16 })); shad.rotation.x = -Math.PI / 2; shad.position.y = 0.02; root.add(shad); H.shadow = shad;
  return H;
}
// biểu cảm: "happy" (bình thường), "shock" (sắp bị đấm), "dizzy" (mắt xoáy, lè lưỡi, sao bay)
function zooFace(H, mode) {
  const d = mode === "dizzy", s = mode === "shock", gr = mode === "gross";
  H.eyes.forEach((e, i) => { e.visible = !d; if (gr) { e.scale.set(1.2, 0.2, 1); e.rotation.z = i ? -0.35 : 0.35; } else { e.scale.setScalar(s ? 1.35 : 1); e.rotation.z = 0; } });
  H.xeyes.forEach((e) => { e.visible = d; });
  H.smile.visible = !d && !s && !gr; H.ouch.visible = s; H.tongue.visible = d || gr; H.sweat.visible = s || d || gr; H.stars.visible = d;
  if (H.extra.green) H.extra.green.visible = gr;
  if (H.extra.fork) H.extra.fork.visible = d;
  const gl = H.extra.glasses; if (gl) { gl.rotation.z = d ? 0.55 : 0; gl.position.y = d ? gl.userData.y0 - 0.18 : gl.userData.y0; gl.position.x = d ? 0.06 : 0; }   // kính văng lệch xuống mũi
}

/* ---- cảnh đua ---- */
function zooObstacle(THREE, B, kind, xs) {
  const { mat, sph, at } = B;
  const cyl = (r1, r2, h, m, s = 14) => new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, s), m);
  const box = (x, y, z, m) => new THREE.Mesh(new THREE.BoxGeometry(x, y, z), m);
  const cone = (r, h, m, s = 12) => new THREE.Mesh(new THREE.ConeGeometry(r, h, s), m);
  const g = new THREE.Group(), x0 = Math.min(...xs) - 1.1, x1 = Math.max(...xs) + 1.1;
  if (kind === "log") {
    const l = cyl(0.34, 0.34, x1 - x0, mat(0x9b6236), 16); l.rotation.z = Math.PI / 2; at(l, (x0 + x1) / 2, 0.34, 0); g.add(l);
    for (const x of [x0, x1]) { const e = cyl(0.3, 0.3, 0.02, mat(0xe8c08a), 16); e.rotation.z = Math.PI / 2; at(e, x + (x === x0 ? -0.01 : 0.01), 0.34, 0); g.add(e); }
    for (const x of xs) { const m = new THREE.Group(); m.add(at(cyl(0.05, 0.06, 0.18, mat(0xfff1d6), 8), 0, 0.09, 0)); const cap = new THREE.Mesh(new THREE.SphereGeometry(0.13, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), mat(0xff3b3b)); at(cap, 0, 0.17, 0); m.add(cap); for (let i = 0; i < 3; i++) m.add(at(sph(0.025, mat(0xffffff)), Math.cos(i * 2) * 0.08, 0.27, Math.sin(i * 2) * 0.08)); at(m, x + 0.5, 0.62, 0.05); g.add(m); }
  }
  for (const x of xs) {
    if (kind === "rock") { const r = sph(0.55, mat(0x8d8378), 9, 7); r.scale.set(1.15, 0.8, 0.95); at(r, x, 0.42, 0); g.add(r); g.add(at(sph(0.25, mat(0x766c62), 8, 6), x + 0.55, 0.18, 0.2)); const moss = sph(0.2, mat(0x6fd05a), 8, 6); moss.scale.y = 0.4; at(moss, x - 0.15, 0.82, 0); g.add(moss); }
    else if (kind === "poop") {
      const br = mat(0x8a5428);
      [[0.36, 0.22], [0.27, 0.5], [0.17, 0.72]].forEach(([r, y]) => { const s = sph(r, br, 16, 10); s.scale.y = 0.7; at(s, x, y, 0); g.add(s); });
      const tip = cone(0.1, 0.2, br, 10); at(tip, x, 0.9, 0); tip.rotation.z = 0.4; g.add(tip);
      for (const sx of [-1, 1]) { g.add(at(sph(0.06, mat(0xffffff, { emissive: 0x666666 })), x + sx * 0.1, 0.52, -0.25)); g.add(at(sph(0.03, mat(0x1d1d28)), x + sx * 0.1, 0.52, -0.3)); }
      const fly = new THREE.Group(); for (let i = 0; i < 2; i++) { const f = sph(0.04, mat(0x1d1d28)); at(f, Math.cos(i * 3) * 0.45, 0, Math.sin(i * 3) * 0.45); fly.add(f); } at(fly, x, 1.15, 0); fly.userData.spin = 4; g.add(fly);
      const stink = new THREE.Group(); for (let i = 0; i < 3; i++) { const w = new THREE.Mesh(new THREE.TorusGeometry(0.08, 0.015, 6, 10, Math.PI), mat(0x9bd36a, { transparent: true, opacity: 0.7 })); at(w, (i - 1) * 0.16, i * 0.12, 0); w.rotation.z = (i % 2 ? 1 : -1) * 0.6; stink.add(w); } at(stink, x, 1.3, 0); stink.userData.bob = 1; g.add(stink);
    }
    else if (kind === "hole") { const h = new THREE.Mesh(new THREE.CircleGeometry(0.7, 24), mat(0x2a1a10)); h.rotation.x = -Math.PI / 2; h.scale.set(1.1, 0.8, 1); at(h, x, 0.025, 0); g.add(h); const rim = new THREE.Mesh(new THREE.TorusGeometry(0.72, 0.1, 8, 24), mat(0xb07a45)); rim.rotation.x = Math.PI / 2; rim.scale.set(1.1, 0.8, 1); at(rim, x, 0.04, 0); g.add(rim); const sign = new THREE.Group(); sign.add(at(cyl(0.03, 0.03, 0.6, mat(0x8a5a2e), 6), 0, 0.3, 0)); const plate = cone(0.2, 0.32, mat(0xffd23f), 3); at(plate, 0, 0.7, 0); sign.add(plate); at(sign, x + 0.85, 0, 0); g.add(sign); }
    else if (kind === "spikes") { g.add(at(box(1.4, 0.1, 0.5, mat(0x9b6236)), x, 0.05, 0)); for (let i = 0; i < 4; i++) g.add(at(cone(0.13, 0.5, mat(0xdfe6f2, { emissive: 0x333344 }), 8), x - 0.5 + i * 0.33, 0.35, 0)); }
    else if (kind === "mud") { const m = new THREE.Mesh(new THREE.CircleGeometry(0.8, 24), mat(0x7a4a22)); m.rotation.x = -Math.PI / 2; m.scale.set(1.15, 0.75, 1); at(m, x, 0.03, 0); g.add(m); for (let i = 0; i < 3; i++) { const b = sph(0.08 + i * 0.03, mat(0x8f5a2d), 10, 8); at(b, x - 0.3 + i * 0.3, 0.06, (i - 1) * 0.15); b.userData.bob = 2 + i; g.add(b); } }
    else if (kind === "cactus") { const gm = mat(0x3fbf5a); g.add(at(cyl(0.18, 0.2, 1.0, gm, 10), x, 0.5, 0)); for (const sx of [-1, 1]) { g.add(at(cyl(0.09, 0.09, 0.32, gm, 8), x + sx * 0.3, 0.6 + sx * 0.08, 0)); const a = cyl(0.09, 0.09, 0.22, gm, 8); a.rotation.z = Math.PI / 2; at(a, x + sx * 0.2, 0.45 + sx * 0.08, 0); g.add(a); } g.add(at(sph(0.1, mat(0xff5fa2)), x, 1.05, 0)); }
  }
  return g;
}
function zooGlove(THREE, B) {
  const { mat, sph, at } = B;
  const g = new THREE.Group(), spring = new THREE.Group();
  for (let i = 0; i < 8; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.11, 0.025, 6, 14), mat(0xc9ced9, { emissive: 0x222233 })); at(r, 0, 0, i * 0.12); spring.add(r); }
  g.add(spring);
  const glove = new THREE.Group(); const fist = sph(0.3, mat(0xff2d3c, { emissive: 0x330000 })); fist.scale.set(1, 0.9, 1.1); glove.add(fist);
  glove.add(at(sph(0.13, mat(0xff2d3c)), 0.24, 0.05, -0.05));
  const cuff = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.16, 14), mat(0xffffff)); cuff.rotation.x = Math.PI / 2; at(cuff, 0, 0, -0.3); glove.add(cuff);
  g.add(glove); g.visible = false;
  return { g, spring, glove, set(ext) { spring.scale.z = Math.max(0.01, ext / 0.96); glove.position.z = ext + 0.25; } };
}
function zooBots(myA, n) {
  const pool = shuffle(ZOO_ANIMALS.filter((a) => a.k !== myA)), names = { chuot: "Tí", trau: "Sửu", bo: "Bông", ho: "Dần", meo: "Mimi", tho: "Bunny", rong: "Thìn", ran: "Tỵ", ngua: "Ngọ", de: "Mùi", khi: "Thân", ga: "Dậu", cho: "Tuất", heo: "Hợi", rua: "Rùa Rùa" };
  const hats = ZOO_HATS.map((h) => h[0]), cls = ZOO_CLOTHES.map((h) => h[0]), acs = ZOO_ACCS.map((h) => h[0]);
  return pool.slice(0, n || 2).map((a, i) => ({ id: "bot" + i, name: names[a.k] || a.n, zoo: { a: a.k, hat: hats[(i * 3 + 2) % hats.length], cloth: cls[(i * 2 + 1) % cls.length], acc: acs[(i * 4 + 1) % acs.length] }, bot: true }));
}
function ZooScene(THREE, mine, n, kinds, opp, mp) {
  const B = mk3(THREE), { mat, sph, at } = B;
  const cyl = (r1, r2, h, m, s = 16) => new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, s), m);
  const box = (x, y, z, m) => new THREE.Mesh(new THREE.BoxGeometry(x, y, z), m);
  const s3 = new THREE.Scene();
  s3.background = new THREE.Color(0x9fdcff); s3.fog = new THREE.Fog(0x9fdcff, 34, 95);
  s3.add(new THREE.HemisphereLight(0xffffff, 0x7fbf5a, 0.9));
  const sun = new THREE.DirectionalLight(0xfff4e0, 0.75); sun.position.set(8, 14, 6); s3.add(sun);
  const cam = new THREE.PerspectiveCamera(50, 16 / 9, 0.1, 200);
  const lanes = [0, ...opp.map((_, i) => -ZOO_LANE * (i + 1))], xs = lanes, L = n * ZOO_D;
  const xmin = Math.min(...xs) - 1.6, xmax = 1.6, roadW = xmax - xmin, midX = (xmin + xmax) / 2;
  const zz = (k) => -k * ZOO_D;
  // cỏ, đường đất, ô bước nhiều màu
  const grass = new THREE.Mesh(new THREE.PlaneGeometry(260, L + 160), mat(0x86e06c)); grass.rotation.x = -Math.PI / 2; at(grass, midX, 0, -L / 2); s3.add(grass);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(roadW, L + 14), mat(0xf6c983)); road.rotation.x = -Math.PI / 2; at(road, midX, 0.01, -L / 2 + 2); s3.add(road);
  for (const x of [xmin, xmax]) { const e = box(0.25, 0.18, L + 14, mat(0xffffff)); at(e, x, 0.09, -L / 2 + 2); s3.add(e); }
  const padCols = [0xff6b8b, 0xffc23d, 0x5fd17a, 0x3aa8ff, 0xb07cff, 0xff8a3d];
  for (let k = 0; k <= n; k++) for (const x of xs) { const p = cyl(0.62, 0.62, 0.06, mat(padCols[k % padCols.length]), 20); at(p, x, 0.04, zz(k)); s3.add(p); }
  for (let i = 1; i < xs.length; i++) for (let k = 0; k < n * 2; k++) { const d = box(0.1, 0.02, 0.9, mat(0xffffff)); at(d, (xs[i - 1] + xs[i]) / 2, 0.03, -k * ZOO_D / 2 - 0.4); s3.add(d); }
  // vạch xuất phát, cổng đích, cầu vồng
  const start = box(roadW, 0.03, 0.3, mat(0xffffff)); at(start, midX, 0.05, 1.0); s3.add(start);
  const arch = new THREE.Group();
  for (const x of [xmin - 0.2, xmax + 0.2]) { arch.add(at(cyl(0.22, 0.22, 4.4, mat(0xff5fa2)), x, 2.2, 0)); for (let i = 0; i < 4; i++) arch.add(at(sph(0.35, mat(padCols[i])), x + (i % 2 ? 0.3 : -0.3), 4.6 + i * 0.3, (i - 1.5) * 0.25)); }
  const nb = Math.ceil(roadW / 0.6); for (let i = 0; i < nb; i++) for (let r = 0; r < 2; r++) arch.add(at(box(0.6, 0.38, 0.12, mat((i + r) % 2 ? 0x222230 : 0xffffff)), xmin + 0.3 + i * (roadW / nb), 3.9 + r * 0.38, 0));
  at(arch, 0, 0, zz(n) - 0.9); s3.add(arch);
  // phông nền phía xa (máy quay nhìn ngang đường đua về phía -x): đồi, cầu vồng, mây
  const rb = new THREE.Group(); [0xff4d4d, 0xff9a2f, 0xffd23f, 0x5fd17a, 0x3aa8ff, 0x8a5cff].forEach((c, i) => { const r = new THREE.Mesh(new THREE.TorusGeometry(26 - i * 1.3, 0.65, 8, 40, Math.PI), new THREE.MeshBasicMaterial({ color: c })); rb.add(r); }); rb.rotation.y = Math.PI / 2; at(rb, xmin - 55, -3, -L * 0.6); s3.add(rb);
  for (let k = 0; k < 14; k++) { const h = sph(11 + (k % 3) * 4, mat([0x6fd05a, 0x5fc04d, 0x86e06c][k % 3]), 20, 12); h.scale.y = 0.42; at(h, xmin - 30 - (k % 2) * 9, -3, 24 - k * ((L + 60) / 13)); s3.add(h); }
  for (let k = 0; k < 12; k++) { const c = new THREE.Group(); for (let j = 0; j < 3; j++) c.add(at(sph(1.2 + (j % 2) * 0.5, mat(0xffffff)), 0, (j % 2) * 0.5, j * 1.4)); at(c, xmin - 26 - (k % 3) * 6, 9 + (k % 3) * 2.5, 20 - k * ((L + 50) / 11)); c.userData.drift = 0.3 + (k % 3) * 0.15; s3.add(c); }
  // cây và cờ dây ở phía xa, hoa thấp ở phía gần máy quay (không che con thú)
  const md = (v, m) => ((v % m) + m) % m;
  for (let k = -3; k < n + 6; k++) {
    const x = xmin - 2.6 - md(k, 3) * 1.5, t = B.tree(md(k, 3) === 0 ? "pine" : "oak", k + 10); t.scale.setScalar(0.8 + md(k, 3) * 0.2); at(t, x, 0, zz(k) - 1.2); s3.add(t);
    for (let j = 0; j < 3; j++) s3.add(at(sph(0.13, mat([0xff6b8b, 0xffffff, 0xb07cff, 0xffd23f][md(k + j, 4)])), x + 1.4 + j * 0.3, 0.13, zz(k) + j * 0.7));
    for (let j = 0; j < 4; j++) { const f = new THREE.Group(); f.add(at(cyl(0.02, 0.02, 0.3, mat(0x3fbf5a), 5), 0, 0.15, 0)); f.add(at(sph(0.11, mat([0xff6b8b, 0xffd23f, 0xb07cff, 0xffffff][md(k + j, 4)]), 10, 8), 0, 0.32, 0)); at(f, xmax + 0.8 + md(k * 7 + j * 3, 5) * 0.35, 0, zz(k) - j * 0.8); s3.add(f); }
  }
  for (const x of [xmin - 0.4]) for (let k = 0; k <= n; k++) {
    s3.add(at(cyl(0.05, 0.05, 2.4, mat(0xffffff), 6), x, 1.2, zz(k)));
    for (let j = 0; j < 5; j++) { const f = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.34, 3), mat(padCols[(j + k) % padCols.length])); f.rotation.x = Math.PI; at(f, x, 2.15, zz(k) - (j + 0.5) * (ZOO_D / 5)); s3.add(f); }
  }
  // chướng ngại giữa các ô
  const obs = kinds.map((kd, k) => { const g = zooObstacle(THREE, B, kd, xs); at(g, 0, 0, zz(k) - ZOO_D / 2); s3.add(g); return g; });
  // các con thú
  const mk = (cos, x, id, name, bot) => { const H = zooBuild(THREE, B, cos); at(H.root, x, 0, zz(0)); s3.add(H.root); const gl = zooGlove(THREE, B); at(gl.g, x, 1.25, 0); s3.add(gl.g); return { H, x, id, name, bot, pos: 0, z: zz(0), anim: null, glove: gl, fin: 0, wait: [] }; };
  const me = mk(mine, 0, auth.id || "me", "Bạn");
  const rivals = opp.map((p, i) => mk(p.zoo, lanes[i + 1], p.id, p.name, p.bot));
  const all = [me, ...rivals];
  const labelLayer = $("g3dLabels");
  if (labelLayer) rivals.forEach((r) => { r.tag = document.createElement("div"); r.tag.className = "rtag"; r.tag.textContent = zooA(r.H.cos.a).e + " " + r.name; r.tag.style.setProperty("--c", "#ff8a3d"); labelLayer.appendChild(r.tag); });
  const fx = [];
  const sc = {
    t: 0, three: true, me, rivals, n, camZ: zz(0),
    label(text, pos, color, big) {
      if (!labelLayer) return; const v = pos.clone().project(cam);
      const d = document.createElement("div"); d.className = "flt" + (big ? " big" : ""); d.textContent = text; d.style.color = color || "#ff5a5f";
      d.style.left = ((v.x + 1) / 2 * 100) + "%"; d.style.top = ((1 - v.y) / 2 * 100) + "%"; labelLayer.appendChild(d); setTimeout(() => d.remove(), 1400);
    },
    burst(pos, colors, num = 16, spd = 3, size = 0.1) {
      for (let k = 0; k < num; k++) { const c = colors[k % colors.length]; const m = k % 3 ? sph(size * (0.6 + Math.random() * 0.8), mat(c, { emissive: c, emissiveIntensity: 0.3 }), 8, 6) : box(size * 1.6, size * 0.4, size, mat(c)); m.position.copy(pos); s3.add(m); const a = Math.random() * Math.PI * 2, u = 0.4 + Math.random(); fx.push({ m, v: new THREE.Vector3(Math.cos(a) * spd * u, 2 + Math.random() * spd, Math.sin(a) * spd * u), life: 0, max: 0.8 + Math.random() * 0.6 }); }
    },
    // nhảy qua chướng ngại lên ô kế tiếp
    hop(a, fast) {
      return new Promise((res) => { a.anim = { type: "hop", t: 0, dur: fast ? 0.85 : 0.7, z0: a.z, z1: zz(a.pos + 1), flip: !!fast, res }; zooSfx("boing"); if (a === me) zooSfx("squeak"); });
    },
    // bị găng tay đấm, bay lùi một ô (đang ở vạch xuất phát thì bay lên rồi rơi lại chỗ cũ)
    punch(a) {
      if (kinds[a.pos] === "poop") return this.slip(a);
      if (kinds[a.pos] === "hole") return this.pit(a);
      return new Promise((res) => { a.anim = { type: "hit", t: 0, dur: 2.7, z0: a.z, z1: zz(Math.max(0, a.pos - 1)), res, hit: false, spin: Math.random() < 0.5 ? 1 : -1 }; zooFace(a.H, "shock"); });
    },
    // dẫm phải bãi phân: bước tới, PẸP!, trượt chân chổng vó lùi một ô, ngã ngồi, nhăn mặt lắc chân
    slip(a) {
      return new Promise((res) => { a.anim = { type: "slip", t: 0, dur: 3.1, z0: a.z, zp: a.z - ZOO_D / 2 + 0.25, z1: zz(Math.max(0, a.pos - 1)), res }; });
    },
    // lọt hố: hụt chân rơi xuống hố, găng tay từ dưới hố đấm hất bay lên, lộn ngược về sau một ô, nảy rồi choáng
    pit(a) {
      return new Promise((res) => { const zp = a.z - ZOO_D / 2, z1 = zz(Math.max(0, a.pos - 1)); a.anim = { type: "pit", t: 0, dur: 3.5, z0: a.z, zp, z1, zb: z1 - (z1 - zp) * 0.22, res }; });
    },
    // chân dính phân (giữ tới hết cuộc đua) + làn hơi thối bốc lên
    poopFeet(a) {
      const H = a.H; if (H.poopy) return; H.poopy = true;
      const br = mat(0x7a4a22), br2 = mat(0x9a6230);
      H.legs.forEach((lg, i) => {
        if (H.A.snake) { if (i > 1) return; const b = sph(0.16, br, 10, 8); b.scale.set(1.2, 0.45, 1.1); at(b, 0, -0.18, 0); lg.add(b); return; }
        const b = sph(0.17, br, 12, 8); b.scale.set(1.15, 0.5, 1.3); at(b, 0, -0.3, -0.03); lg.add(b);
        const t2 = sph(0.08, br2, 10, 8); t2.scale.y = 0.8; at(t2, 0.04, -0.22, -0.08); lg.add(t2);
      });
      const st = new THREE.Group(); st.userData.stink = 1;
      for (let i = 0; i < 3; i++) { const w = new THREE.Mesh(new THREE.TorusGeometry(0.1, 0.02, 6, 12, Math.PI), mat(0x9bd36a, { transparent: true, opacity: 0.8 })); w.rotation.z = (i % 2 ? 1 : -1) * 0.6; w.position.x = (i - 1) * 0.22; st.add(w); }
      H.root.add(st); H.stink = st;
      if (!H.extra.green) { const g = new THREE.Group(); for (const sx of [-1, 1]) { const c = sph(0.1, mat(0x8fd14f, { transparent: true, opacity: 0.75 })); c.scale.set(1.3, 0.8, 0.4); const e = H.eyes[sx < 0 ? 0 : 1]; at(c, e.position.x * 1.55, e.position.y - 0.17, e.position.z + 0.06); g.add(c); } g.visible = false; H.head.add(g); H.extra.green = g; }
    },
    cheer(a) { a.anim = { type: "cheer", t: 0, dur: 99 }; },
    position() { return 1 + rivals.filter((r) => (r.fin && (!me.fin || r.fin < me.fin)) || (!r.fin && !me.fin && r.pos > me.pos)).length; },
    // phòng chơi: vị trí của các bạn theo dữ liệu phòng, mỗi lần đổi chạy hoạt cảnh nhảy/bị đấm
    mpTarget: null,
    update(dt) {
      const t = this.t;
      for (const a of all) {
        const H = a.H;
        if (mp && a !== me && this.mpTarget && !a.anim) {
          const tg = this.mpTarget(a.id);
          if (tg != null && tg !== a.pos) { if (tg > a.pos) this.hop(a, false).then(() => { a.pos++; }); else this.punch(a).then(() => { a.pos = Math.max(0, a.pos - 1); }); }
        }
        const an = a.anim;
        H.rig.position.set(0, 0, 0); H.rig.rotation.set(0, 0, 0); H.rig.scale.set(1, 1, 1); H.head.rotation.set(0, 0, 0);
        if (!a.anim) {
          // đứng chờ: nhún nhảy nhẹ, chớp mắt, vẫy đuôi
          H.rig.position.y = Math.abs(Math.sin(t * 3 + a.x)) * 0.06; H.rig.scale.y = 1 + Math.sin(t * 6 + a.x) * 0.02;
          H.head.rotation.z = Math.sin(t * 1.7 + a.x) * 0.08;
          const blink = (t * 0.7 + a.x * 0.13) % 3 < 0.08; H.eyes.forEach((e) => { e.scale.y = blink ? 0.15 : 1; });
          if (a.fin) { H.rig.position.y = Math.abs(Math.sin(t * 7)) * 0.5; H.rig.rotation.y = Math.sin(t * 3) * 0.6; }
        } else if (an.type === "hop") {
          an.t += dt; const k = Math.min(1, an.t / an.dur), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
          a.z = an.z0 + (an.z1 - an.z0) * e;
          if (k < 0.12) { const s = k / 0.12; H.rig.scale.set(1 + 0.2 * s, 1 - 0.3 * s, 1 + 0.2 * s); }
          else if (k < 0.88) { const s = (k - 0.12) / 0.76; H.rig.position.y = Math.sin(s * Math.PI) * 2.0; H.rig.scale.set(0.9, 1.18, 0.9); if (an.flip) H.rig.rotation.x = -s * Math.PI * 2; H.legs.forEach((l, i) => { l.rotation.x = (i % 2 ? 1 : -1) * 0.6; }); }
          else { const s = (k - 0.88) / 0.12; H.rig.scale.set(1 + 0.25 * (1 - s), 1 - 0.3 * (1 - s), 1 + 0.25 * (1 - s)); if (!an.landed) { an.landed = true; zooSfx("land"); this.burst(new THREE.Vector3(a.x, 0.2, an.z1), [0xf6c983, 0xffffff], 8, 1.5, 0.08); } }
          if (k >= 1) { a.anim = null; a.z = an.z1; if (a === me) { this.burst(new THREE.Vector3(a.x, 1.6, a.z), [0xffd23f, 0xff5fa2, 0x3aa8ff, 0x5fd17a], 18, 3); this.label(ZOO_YAY[Math.floor(Math.random() * ZOO_YAY.length)], new THREE.Vector3(a.x, 2.1, a.z - 0.4), "#15956e"); } an.res(); }
        } else if (an.type === "hit") {
          an.t += dt; const T = an.t, gl = a.glove, zo = an.z0 - ZOO_D / 2, reach = ZOO_D / 2 - 0.55;
          gl.g.position.set(a.x, 1.3, zo);
          if (T < 0.38) { gl.g.visible = true; gl.set(reach * Math.min(1, T / 0.3)); H.rig.rotation.x = 0.15; H.head.rotation.z = Math.sin(T * 60) * 0.06; }
          else if (!an.hit) { an.hit = true; zooSfx("punch"); setTimeout(() => zooSfx("slide"), 120); this.burst(new THREE.Vector3(a.x, 1.4, an.z0 - 0.4), [0xffd23f, 0xffffff, 0xff7a3d], 16, 3.5, 0.1); this.label(ZOO_OUCH[Math.floor(Math.random() * ZOO_OUCH.length)], new THREE.Vector3(a.x, 1.75, an.z0 - 0.6), "#ff2d55", a === me); zooFace(H, "dizzy"); }
          if (T >= 0.38 && T < 0.9) gl.set(reach * Math.max(0, 1 - (T - 0.38) / 0.5)); else if (T >= 0.9) gl.g.visible = false;
          if (T >= 0.38 && T < 1.05) { // bay lùi, lộn nhào
            const s = (T - 0.38) / 0.67; a.z = an.z0 + (an.z1 - an.z0) * s + (an.z1 === an.z0 ? Math.sin(s * Math.PI) * 0.8 : 0);
            H.rig.position.y = Math.sin(s * Math.PI) * 1.7; H.rig.rotation.x = s * Math.PI * 2; H.rig.rotation.z = an.spin * s * Math.PI;
            H.legs.forEach((l, i) => { l.rotation.x = Math.sin(T * 40 + i) * 0.9; }); H.ears.forEach((e, i) => { e.rotation.x = Math.sin(T * 30 + i) * 0.5; });
          } else if (T >= 1.05 && T < 1.5) { // rơi bẹp dí như cái bánh
            if (!an.splat) { an.splat = true; zooSfx("splat"); a.z = an.z1; }
            const s = (T - 1.05) / 0.45; H.rig.scale.set(1.5 - 0.1 * s, 0.32 + 0.05 * s, 1.5 - 0.1 * s); H.rig.rotation.z = an.spin * Math.PI * (1 - s) * 0;
          } else if (T >= 1.5) { // bật dậy lảo đảo, sao bay quanh đầu
            if (!an.dz) { an.dz = true; zooSfx("dizzy"); }
            const s = T - 1.5, w = Math.max(0, 1 - s / 1.2);
            H.rig.scale.set(1 + Math.sin(s * 18) * 0.18 * w, 1 - Math.sin(s * 18) * 0.18 * w, 1 + Math.sin(s * 18) * 0.18 * w);
            H.rig.rotation.z = Math.sin(s * 7) * 0.22; H.head.rotation.z = Math.sin(s * 9) * 0.35; H.head.rotation.y = Math.sin(s * 5) * 0.3;
            H.stars.rotation.y += dt * 6; H.xeyes.forEach((e, i) => { e.rotation.z += dt * (i ? 9 : -9); });
            if (T > 2.35) { zooFace(H, "happy"); H.head.rotation.y = Math.sin(s * 30) * 0.4; } // lắc đầu tỉnh lại
          }
          if (T >= an.dur) { a.anim = null; a.z = an.z1; zooFace(H, "happy"); gl.g.visible = false; an.res(); }
        } else if (an.type === "pit") {
          an.t += dt; const T = an.t, gl = a.glove;
          if (T < 0.4) { // bước tới miệng hố
            const s = T / 0.4; a.z = an.z0 + (an.zp - an.z0) * s; H.rig.position.y = Math.abs(Math.sin(s * Math.PI * 2)) * 0.2; H.legs.forEach((l, i) => { l.rotation.x = Math.sin(T * 24 + i * Math.PI) * 0.7; });
          } else if (T < 0.6) { // khựng lại giữa không trung, nhìn xuống… ối!
            if (!an.look) { an.look = true; zooFace(H, "shock"); this.label("Ối…", new THREE.Vector3(a.x, 1.8, an.zp - 0.4), "#3b4cca", a === me); }
            a.z = an.zp; H.head.rotation.x = 0.5; H.legs.forEach((l, i) => { l.rotation.x = Math.sin(T * 40 + i) * 0.5; });
          } else if (T < 0.95) { // rơi tõm xuống hố
            if (!an.fall) { an.fall = true; zooSfx("fall"); this.label("ÁÁÁ!", new THREE.Vector3(a.x, 1.6, an.zp - 0.4), "#ff2d55", a === me); }
            const s = (T - 0.6) / 0.35; H.rig.position.y = -1.9 * s * s; H.rig.scale.set(0.85, 1.2, 0.85); H.ears.forEach((e2) => { e2.rotation.x = -0.8; });
          } else if (T < 1.3) { // dưới hố: găng tay trồi lên… BỐP!
            H.rig.position.y = -1.9;
            gl.g.visible = true; gl.g.rotation.x = -Math.PI / 2; gl.g.position.set(a.x, -1.7, an.zp);
            const s = Math.max(0, (T - 1.1) / 0.2); gl.set(2.9 * s);
            if (s > 0) H.rig.position.y = -1.9 + 1.9 * s;
          } else if (T < 2.25) { // bay vút lên, lộn ngược về phía sau
            if (!an.launch) { an.launch = true; zooSfx("punch"); setTimeout(() => zooSfx("boing"), 60); zooFace(H, "dizzy"); this.burst(new THREE.Vector3(a.x, 0.3, an.zp), [0x6b4a2a, 0xb07a45, 0xffd23f], 18, 3, 0.1); this.label(ZOO_OUCH[Math.floor(Math.random() * ZOO_OUCH.length)], new THREE.Vector3(a.x, 2.4, an.zp - 0.5), "#ff2d55", a === me); }
            const s = (T - 1.3) / 0.95; a.z = an.zp + (an.zb - an.zp) * s;
            H.rig.position.y = Math.sin(s * Math.PI) * 3.4; H.rig.rotation.x = s * Math.PI * 2; H.rig.rotation.z = Math.sin(s * Math.PI) * 0.4;
            H.legs.forEach((l, i) => { l.rotation.x = Math.sin(T * 40 + i) * 1.1; }); H.ears.forEach((e2, i) => { e2.rotation.x = Math.sin(T * 30 + i) * 0.6; });
            gl.set(2.9 * Math.max(0, 1 - (T - 1.4) / 0.4)); if (T > 1.85) { gl.g.visible = false; gl.g.rotation.x = 0; }
          } else if (T < 2.65) { // chạm đất bẹp dí, nảy thêm một cái về sau
            if (!an.land1) { an.land1 = true; zooSfx("splat"); gl.g.visible = false; gl.g.rotation.x = 0; this.burst(new THREE.Vector3(a.x, 0.2, an.zb), [0xf6c983, 0xffffff], 10, 1.8, 0.08); }
            const s = (T - 2.25) / 0.4; a.z = an.zb + (an.z1 - an.zb) * s;
            if (s < 0.25) { const k = s / 0.25; H.rig.scale.set(1.45 - 0.3 * k, 0.4 + 0.4 * k, 1.45 - 0.3 * k); }
            else { const k = (s - 0.25) / 0.75; H.rig.position.y = Math.sin(k * Math.PI) * 0.8; H.rig.rotation.x = Math.sin(k * Math.PI) * 0.5; }
          } else { // rơi xuống choáng váng: mắt xoáy, sao bay quanh đầu
            if (!an.dz) { an.dz = true; a.z = an.z1; zooSfx("land"); setTimeout(() => zooSfx("dizzy"), 120); }
            const s = T - 2.65, w = Math.max(0, 1 - s / 0.9);
            H.rig.scale.set(1 + Math.sin(s * 18) * 0.18 * w, 1 - Math.sin(s * 18) * 0.18 * w, 1 + Math.sin(s * 18) * 0.18 * w);
            H.rig.rotation.z = Math.sin(s * 7) * 0.22; H.head.rotation.z = Math.sin(s * 9) * 0.35; H.head.rotation.y = Math.sin(s * 5) * 0.3;
            H.stars.rotation.y += dt * 6; H.xeyes.forEach((e2, i) => { e2.rotation.z += dt * (i ? 9 : -9); });
          }
          if (T >= an.dur) { a.anim = null; a.z = an.z1; zooFace(H, "happy"); gl.g.visible = false; gl.g.rotation.x = 0; an.res(); }
        } else if (an.type === "slip") {
          an.t += dt; const T = an.t;
          if (T < 0.5) { // hí hửng bước tới… ngay chỗ bãi phân
            const s = T / 0.5; a.z = an.z0 + (an.zp - an.z0) * s; H.rig.position.y = Math.abs(Math.sin(s * Math.PI * 2)) * 0.25;
            H.legs.forEach((l, i) => { l.rotation.x = Math.sin(T * 24 + i * Math.PI) * 0.7; });
          } else if (T < 0.8) { // PẸP! lún chân vào phân
            if (!an.step) { an.step = true; zooSfx("squish"); this.poopFeet(a); zooFace(H, "shock"); this.burst(new THREE.Vector3(a.x, 0.25, an.zp), [0x8a5428, 0x6b3e1f, 0xa8703a], 18, 2.2, 0.09); this.label("PẸP! 💩", new THREE.Vector3(a.x, 1.75, an.zp - 0.5), "#8a5428", a === me); }
            const s = (T - 0.5) / 0.3, k = Math.sin(s * Math.PI); a.z = an.zp; H.rig.scale.set(1 + 0.22 * k, 1 - 0.28 * k, 1 + 0.22 * k); H.head.rotation.x = 0.45 * k; // cúi nhìn xuống chân
          } else if (T < 1.65) { // trượt chân, chổng vó, trượt lùi một ô, chân đạp loạn xạ
            if (!an.skid) { an.skid = true; zooSfx("skid"); }
            const s = (T - 0.8) / 0.85, e = 1 - Math.pow(1 - s, 2), f = Math.min(1, s * 2.4);
            a.z = an.zp + (an.z1 - an.zp) * e;
            H.rig.rotation.x = f * 1.3; H.rig.position.y = Math.sin(f * Math.PI / 2) * 0.35 + Math.sin(s * Math.PI) * 0.25;
            H.legs.forEach((l, i) => { l.rotation.x = Math.sin(T * 32 + i * 1.7) * 1.3; }); H.ears.forEach((e2, i) => { e2.rotation.x = Math.sin(T * 30 + i) * 0.5; });
            H.head.rotation.z = Math.sin(T * 26) * 0.25;
            if (Math.random() < dt * 30) this.burst(new THREE.Vector3(a.x + (Math.random() - 0.5) * 0.3, 0.06, a.z), [0x7a4a22, 0x8a5428], 1, 0.35, 0.07); // vệt phân trên đường
          } else if (T < 1.95) { // ngã ngồi phịch… và xì hơi
            if (!an.thud) { an.thud = true; a.z = an.z1; zooSfx("splat"); setTimeout(() => zooSfx("fart"), 160); zooFace(H, "gross"); this.label(ZOO_GROSS[Math.floor(Math.random() * ZOO_GROSS.length)], new THREE.Vector3(a.x, 1.9, an.z1 - 0.5), "#5f8a1f", a === me); this.burst(new THREE.Vector3(a.x, 0.5, an.z1 + 0.3), [0x9bd36a, 0xc9f08f], 8, 1.2, 0.1); }
            const s = (T - 1.65) / 0.3; H.rig.rotation.x = 1.3 * (1 - s) + 0.35 * s; H.rig.scale.set(1.25 - 0.15 * s, 0.72 + 0.16 * s, 1.25 - 0.15 * s);
          } else { // ngồi dậy, nhăn mặt quay đi, giơ chân lắc cho văng phân
            if (!an.shk) { an.shk = true; zooSfx("ew"); setTimeout(() => zooSfx("shake"), 380); }
            const s = T - 1.95; H.rig.rotation.x = 0.35 * Math.max(0, 1 - s * 2);
            const lg = H.legs[0]; if (lg && !H.A.snake) lg.rotation.x = -0.9 + Math.sin(s * 30) * 0.45;
            H.head.rotation.y = 0.45 + Math.sin(s * 5) * 0.12; H.head.rotation.z = Math.sin(s * 7) * 0.2; H.rig.rotation.z = Math.sin(s * 30) * 0.05;
            if (Math.random() < dt * 9) this.burst(new THREE.Vector3(a.x, 0.3, a.z - 0.2), [0x7a4a22], 1, 1.3, 0.05);
          }
          if (T >= an.dur) { a.anim = null; a.z = an.z1; zooFace(H, "happy"); an.res(); }
        } else if (an.type === "cheer") {
          an.t += dt; H.rig.position.y = Math.abs(Math.sin(an.t * 7)) * 0.7; H.rig.rotation.y = Math.sin(an.t * 4) * 0.5; H.head.rotation.z = Math.sin(an.t * 8) * 0.2;
          if (Math.random() < dt * 4) this.burst(new THREE.Vector3(a.x, 2.4, a.z), [0xffd23f, 0xff5fa2, 0x3aa8ff, 0x5fd17a, 0xb07cff], 6, 3);
        }
        H.root.position.set(a.x, 0, a.z);
        // hơi quay mặt về phía máy quay; lúc bị đấm choáng thì quay hẳn ra để thấy rõ mắt xoáy, lưỡi lè
        const A2 = a.anim, yawT = !A2 ? -0.55 : A2.type === "hop" ? -0.2 : A2.type === "hit" ? (A2.t < 1.05 ? -0.35 : -1.15) : A2.type === "slip" ? (A2.t < 0.8 ? -0.3 : -1.0) : A2.type === "pit" ? (A2.t < 2.25 ? -0.35 : -1.15) : -0.6;
        a.yaw = (a.yaw ?? yawT) + (yawT - (a.yaw ?? yawT)) * Math.min(1, dt * 7); H.root.rotation.y = a.yaw;
        H.shadow.scale.setScalar(Math.max(0.4, 1 - Math.max(0, H.rig.position.y) * 0.25)); H.shadow.position.y = 0.02 - H.rig.position.y; H.shadow.visible = H.rig.position.y > -0.15;
        if (H.extra.tail) H.extra.tail.rotation.y = Math.sin(t * (H.A.tail === "wag" ? 14 : 4) + a.x) * (H.A.tail === "wag" ? 0.6 : 0.25);
        if (H.extra.cape) H.extra.cape.rotation.x = 0.3 + Math.sin(t * 8 + a.x) * 0.12 + (a.anim ? 0.6 : 0);
        if (H.extra.umb) H.extra.umb.rotation.z = -0.15 + Math.sin(t * 2 + a.x) * 0.08;
        if (H.extra.flames) H.extra.flames.forEach((f, i) => { f.scale.y = 0.7 + Math.abs(Math.sin(t * 22 + i)) * 0.6 + (a.anim && a.anim.type === "hop" ? 0.9 : 0); });
        if (H.extra.wand) H.extra.wand.rotation.y += dt * 4;
        if (H.stink) H.stink.children.forEach((w, i) => { const k = (t * 0.55 + i / 3) % 1; w.position.y = 0.3 + k * 1.1; w.position.z = 0.1; w.material.opacity = 0.85 * (1 - k); w.scale.setScalar(0.7 + k * 0.6); });
        if (H.extra.flagF) H.extra.flagF.rotation.y = Math.sin(t * 5 + a.x) * 0.25;
        if (H.extra.balloon) { H.extra.balloon.rotation.z = Math.sin(t * 1.6 + a.x) * 0.15; H.extra.balloon.rotation.x = Math.sin(t * 1.2) * 0.1; }
        for (const sx of [-1, 1]) { if (H.extra["fly" + sx]) H.extra["fly" + sx].rotation.y = sx * (-0.5 + Math.sin(t * (a.anim ? 18 : 5)) * 0.35); if (H.extra["wing" + sx]) H.extra["wing" + sx].rotation.z = sx * (0.2 + (a.anim && a.anim.type === "hop" ? Math.abs(Math.sin(t * 25)) * 1.0 : 0)); }
        if (H.A.snake && !a.anim) H.legs.forEach((s, i) => { s.position.x = Math.sin(t * 4 + i * 1.3) * 0.18; });
        if (a.tag) {
          const v = new THREE.Vector3(a.x, 2.5 + H.rig.position.y, a.z); v.project(cam);
          const show = v.z < 1 && Math.abs(v.x) < 1.05 && Math.abs(v.y) < 1.05; a.tag.style.display = show ? "" : "none";
          if (show) { a.tag.style.left = ((v.x + 1) / 2 * 100) + "%"; a.tag.style.top = ((1 - v.y) / 2 * 100) + "%"; }
        }
      }
      for (const o of obs) o.traverse((m) => { if (m.userData.spin) m.rotation.y += dt * m.userData.spin; if (m.userData.bob) m.position.y = (m.userData.y0 ??= m.position.y) + Math.abs(Math.sin(t * m.userData.bob)) * 0.08; });
      s3.children.forEach((c) => { if (c.userData.drift) { c.position.z -= dt * c.userData.drift; if (c.position.z < -L - 40) c.position.z = 30; } });
      for (const p of fx) { p.life += dt; p.v.y -= 7 * dt; p.m.position.addScaledVector(p.v, dt); p.m.rotation.x += dt * 5; p.m.scale.setScalar(Math.max(0.01, 1 - p.life / p.max)); }
      for (let i = fx.length - 1; i >= 0; i--) if (fx[i].life >= fx[i].max) { s3.remove(fx[i].m); fx.splice(i, 1); }
      // chase camera kiểu đua xe: đứng sau lưng con thú của mình, nhìn thẳng về vạch đích
      this.camZ += (me.z - this.camZ) * Math.min(1, dt * 3);
      this.camX = (this.camX ?? me.x) + (me.x - (this.camX ?? me.x)) * Math.min(1, dt * 3);
      const wide = Math.min(1, rivals.length / 4), bob = Math.sin(t * 0.5) * 0.12;
      cam.position.set(this.camX * 0.6 + bob, 2.9 + wide * 0.7, this.camZ + 5.0 + wide * 1.1);
      cam.lookAt(this.camX * 0.4, 1.1, this.camZ - 6);
      const fov = 52 + wide * 6; if (cam.fov !== fov) { cam.fov = fov; cam.updateProjectionMatrix(); }
    },
    draw() { if (R3) R3.render(s3, cam); },
  };
  sc.update(0);
  return sc;
}

/* ---- luồng chơi ---- */
function zooHud() {
  if (!G || !scene) return;
  const pos = scene.position(), N = scene.rivals.length + 1;
  hud(`<span class="pill">${zooA(zooMine().a).e} Bước ${G.pos}/${G.R.n}</span><span class="pill">Điểm ${G.score.toLocaleString("vi-VN")}</span>`,
    `<span class="pill">${ROUNDS[G.cfg.round].label} · Câu ${Math.min(G.total + 1, G.maxQ)}/${G.maxQ}</span>`,
    `<span class="pill race-pos">Hạng ${pos}/${N}</span>`);
}
function zooSeed(str) { let x = 7; for (const ch of String(str)) x = (x * 31 + ch.charCodeAt(0)) >>> 0; return () => ((x = (x * 1664525 + 1013904223) >>> 0) / 4294967296); }
async function startZoo(cfg) {
  const THREE = await three();
  renderer3(); fit3();
  const R = ROUNDS[cfg.round].zoo, mine = zooMine();
  const rnd = cfg.mp ? zooSeed(cfg.mp + ":" + ((RR && RR.room && RR.room.run) || 0)) : Math.random;
  let last = ""; const kinds = Array.from({ length: R.n }, () => { let k; do k = ZOO_OBS[Math.floor(rnd() * ZOO_OBS.length)]; while (k === last); last = k; return k; });
  const opp = cfg.mp ? ((RR && RR.rivals) || []).map((p) => ({ id: p.id, name: p.name, zoo: zooClean(p.zoo) })) : zooBots(mine.a, 2);
  scene = ZooScene(THREE, mine, R.n, kinds, opp, !!cfg.mp);
  G = { kind: "zoo", cfg, R, kinds, pos: 0, score: 0, streak: 0, correct: 0, total: 0, wrong: [], next: makeQueue(cfg.pool, cfg.round), busy: false, maxQ: Math.max(R.n * 3, 20), finOrder: 0 };
  if (cfg.mp) { rMpBegin(); scene.mpTarget = (id) => { const p = RR && RR.players.get(id); if (!p || p.run !== RR.room.run) return null; return p.fin > 0 ? R.n : Math.max(0, Math.min(R.n, Math.round(p.prog || 0))); }; }
  zooHud();
  $("gPanel").innerHTML = `<div class="gp-msg">3… 2… 1… Chạy nào! 🐾</div>`;
  sfx("go");
  later(zooAsk, 900);
}
function zooAsk() {
  if (!G || G.kind !== "zoo") return;
  const q = G.next(), order = qType(q) === "mc" ? choiceOrder(q) : null;
  G.cur = { q, order, t0: performance.now() }; G.busy = false;
  zooHud();
  const p = $("gPanel"); p.innerHTML = "";
  const head = document.createElement("div"); head.className = "gp-head";
  head.innerHTML = `<span class="gp-tag"></span><div class="timebar"${G.R.time ? "" : " hidden"}><i></i></div>`;
  head.querySelector(".gp-tag").textContent = `${ZOO_OBS_NAME[G.kinds[G.pos]] || "Chướng ngại"} chắn đường! Đúng thì nhảy qua, ${G.kinds[G.pos] === "poop" ? "sai sẽ dẫm phải phân 💩" : G.kinds[G.pos] === "hole" ? "sai sẽ lọt hố và bị đấm bay ngược 🕳️" : "sai sẽ bị ăn một cú đấm"}.` + (qType(q) !== "mc" ? " · " + TYPE_NAME[qType(q)] : "");
  p.appendChild(head);
  const qt = document.createElement("div"); qt.className = "gp-q"; rich(qt, q.q, q.qImg, "sm"); p.appendChild(qt);
  G.cur.ui = answerUI(p, q, { order, letterKeys: true, autofocus: true, onAnswer: (ok, info) => answerZoo(ok, info) });
  const bar = head.querySelector(".timebar i");
  if (G.R.time) startTimer(G.R.time * (qType(q) === "tf" && q.choices.length > 1 ? 1.6 : 1), (left, frac) => { bar.style.width = frac * 100 + "%"; bar.classList.toggle("low", left < 6); }, () => G?.cur?.ui.timeout());
}
// thú máy: mỗi câu có xác suất nhảy qua hoặc bị đấm
function zooBotsMove() {
  if (!G || G.cfg.mp || !scene) return;
  scene.rivals.forEach((r, i) => {
    if (r.fin || r.anim) return;
    const x = Math.random();
    later(() => {
      if (!G || !scene || r.anim) return;
      if (x < G.R.ai) scene.hop(r, false).then(() => { r.pos++; if (r.pos >= G.R.n && !r.fin) { r.fin = ++G.finOrder; scene.cheer(r); } if (G) zooHud(); });
      else if (x < G.R.ai + (1 - G.R.ai) * 0.55) scene.punch(r).then(() => { r.pos = Math.max(0, r.pos - 1); if (G) zooHud(); });
    }, 250 + i * 320);
  });
}
async function answerZoo(ok, info) {
  if (!G || G.busy || !G.cur) return;
  G.busy = true; clearInterval(qTimer);
  const { q, t0, ui } = G.cur; ui.reveal(); G.total++;
  const practice = G.cfg.round === "luyen" && !G.cfg.mp;
  const box = document.createElement("div"); box.className = "gp-after";
  const msg = document.createElement("div"); msg.className = "gp-msg " + (ok ? "good" : ""); box.appendChild(msg);
  if (!ok) { const a = document.createElement("div"); a.className = "gp-msg"; rich(a, "Đáp án: " + answerText(q)); box.appendChild(a); }
  if (practice && q.explain) { const ex = document.createElement("div"); ex.className = "explain"; rich(ex, q.explain); box.appendChild(ex); }
  $("gPanel").appendChild(box);
  zooBotsMove();
  const me = scene.me;
  if (ok) {
    G.correct++; G.streak++;
    const el = (performance.now() - t0) / 1000, fast = G.R.time ? el < G.R.time / 2 : el < 8;
    G.score += Math.round((100 + (fast ? 50 : 0) + (G.streak >= 3 ? 20 * (G.streak - 2) : 0)) * ROUNDS[G.cfg.round].mult);
    msg.textContent = fast ? "Chính xác và nhanh! Lộn một vòng qua chướng ngại 🤸" : "Chính xác! Nhảy qua chướng ngại 🐾";
    await scene.hop(me, fast);
    if (!G) return;
    G.pos++; me.pos = G.pos; zooHud();
    if (G.pos >= G.R.n) { me.fin = ++G.finOrder; scene.cheer(me); zooSfx("yay"); return zooEnd(true); }
  } else {
    G.streak = 0; G.wrong.push(q);
    msg.textContent = (info && info.timeout ? "Hết giờ! " : "Chưa đúng! ") + (G.kinds[G.pos] === "poop" ? "Pẹp! Dẫm phải phân, trượt chân lùi về sau 🤢💩" : G.kinds[G.pos] === "hole" ? "Á! Lọt hố rồi, bị găng đấm bay ngược về sau 😵" : G.pos > 0 ? "Bốp! Bị đấm bay lùi 1 bước 😵" : "Bốp! Bị đấm một cú, may mà đang ở vạch xuất phát 😵");
    await scene.punch(me);
    if (!G) return;
    G.pos = Math.max(0, G.pos - 1); me.pos = G.pos; zooHud();
  }
  if (!G) return;
  if (G.total >= G.maxQ) return zooEnd(false);
  if (practice) await new Promise((res) => { const b = document.createElement("button"); b.className = "btn primary"; b.textContent = "Chạy tiếp"; b.onclick = () => { b.disabled = true; res(); }; box.appendChild(b); b.focus({ preventScroll: true }); });
  if (G) zooAsk();
}
function zooEnd(finished) {
  if (!G) return;
  if (G.cfg.mp) return zooMpEnd(finished);
  const pos = scene.position(), N = scene.rivals.length + 1;
  const acc = G.total ? G.correct / G.total : 0;
  const posBonus = finished ? [500, 300, 100][pos - 1] || 0 : 0;
  G.score += Math.round(posBonus * ROUNDS[G.cfg.round].mult);
  const passed = ROUNDS[G.cfg.round].pass ? finished && acc >= ROUNDS[G.cfg.round].pass : finished;
  if (finished && pos === 1) sfx("win"); else if (!finished) sfx("lose");
  const lbl = ROUNDS[G.cfg.round].label.toLowerCase();
  const title = !finished ? `Hết lượt câu hỏi · Dừng ở bước ${G.pos}/${G.R.n}` : NEXT_ROUND[G.cfg.round] ? (passed ? `Về đích hạng ${pos}/${N} · Vượt qua ${lbl}!` : `Về đích hạng ${pos}/${N} · Chưa đạt ${lbl}`) : `Về đích hạng ${pos}/${N}!`;
  later(() => showResult({ title, win: finished && passed, passed, wrong: G.wrong,
    lines: [`Điểm: ${G.score.toLocaleString("vi-VN")}`, `Đúng ${G.correct}/${G.total} câu (${Math.round(acc * 100)}%)`, posBonus ? `Thưởng hạng ${pos}: +${posBonus}` : ""],
    rec: ROUNDS[G.cfg.round].rank ? { name: G.cfg.name, score: Math.min(16000, G.score), correct: G.correct, total: G.total, game: "zoo", round: G.cfg.round, passed, mode: finished ? "Về đích hạng " + pos : "Chưa về đích", topic: G.cfg.topic } : null }), finished ? 1800 : 400);
}
function zooMpEnd(finished) {
  const el = performance.now() - (G.mpT0 || performance.now());
  if (RR) clearInterval(RR.sendT);
  if (finished) G.mpFin = Math.max(1, Math.round(el)); else G.mpOut = true;
  const run = RR ? RR.room.run : 0, others = RR ? rList().filter((p) => p.uid !== auth.id && p.run === run) : [], N = others.length + 1;
  const pos = finished ? 1 + others.filter((o) => o.fin > 0 && o.fin < G.mpFin).length : 1 + others.filter((o) => o.fin > 0 || (!o.out && (o.prog || 0) > G.pos)).length;
  const bonus = finished ? [500, 300, 150, 50][pos - 1] || 0 : 0;
  G.score += Math.round(bonus * ROUNDS[G.cfg.round].mult);
  rWrite({ prog: G.pos, fin: G.mpFin || 0, out: !finished, score: G.score, correct: G.correct, total: G.total, hearts: null });
  if (finished && pos === 1) sfx("win"); else if (!finished) sfx("lose");
  const acc = G.total ? G.correct / G.total : 0;
  later(() => {
    showResult({ title: finished ? (pos === 1 ? `Về đích đầu tiên! Hạng 1/${N}` : `Về đích hạng ${pos}/${N}`) : `Hết lượt câu hỏi · Hạng ${pos}/${N}`, win: finished && pos === 1, passed: false, wrong: G.wrong, rec: null,
      lines: [finished ? `Thời gian: ${(G.mpFin / 1000).toFixed(1)} giây` : `Hết lượt câu hỏi · dừng ở bước ${G.pos}/${G.R.n}`, `Điểm: ${G.score.toLocaleString("vi-VN")}`, `Đúng ${G.correct}/${G.total} câu (${Math.round(acc * 100)}%)`, bonus ? `Thưởng hạng ${pos}: +${bonus}` : ""] });
    rResultExtra();
  }, finished ? 1800 : 300);
}

/* ---- chọn thú và đồ trang trí (sảnh) ---- */
let zooPrevT = 0;
function zooPicker() {
  const box = $("gZooOpts"); if (!box) return;
  const m = zooMine();
  const chips = (id, list, key) => { const host = $(id); host.innerHTML = ""; list.forEach(([v, label]) => { const b = document.createElement("button"); b.type = "button"; b.className = "zoo-chip"; b.textContent = label; b.setAttribute("aria-pressed", String(m[key] === v)); b.onclick = () => { zooSave({ [key]: v }); zooPicker(); zooSfx("squeak"); }; host.appendChild(b); }); };
  const grid = $("zooAnimals"); grid.innerHTML = "";
  ZOO_ANIMALS.forEach((a) => { const b = document.createElement("button"); b.type = "button"; b.className = "zoo-ani"; b.setAttribute("aria-pressed", String(m.a === a.k)); b.innerHTML = `<span class="e">${a.e}</span><span>${esc(a.n)}</span>`; b.onclick = () => { zooSave({ a: a.k }); zooPicker(); zooSfx("boing"); }; grid.appendChild(b); });
  chips("zooHats", ZOO_HATS, "hat"); chips("zooClothes", ZOO_CLOTHES, "cloth"); chips("zooAccs", ZOO_ACCS, "acc");
  const prev = box.querySelector(".zoo-prev");
  if (prev && !$("zooRand")) { const b = document.createElement("button"); b.type = "button"; b.id = "zooRand"; b.className = "btn small"; b.textContent = "🎲 Phối đồ ngẫu nhiên"; b.onclick = () => { const pick = (l) => l[1 + Math.floor(Math.random() * (l.length - 1))][0]; zooSave({ a: ZOO_ANIMALS[Math.floor(Math.random() * ZOO_ANIMALS.length)].k, hat: pick(ZOO_HATS), cloth: pick(ZOO_CLOTHES), acc: pick(ZOO_ACCS) }); zooPicker(); zooSfx("boing"); }; prev.appendChild(b); }
  const cnt = $("zooCount"); if (cnt) cnt.textContent = `${ZOO_ANIMALS.length} con thú · ${ZOO_HATS.length - 1} mũ · ${ZOO_CLOTHES.length - 1} bộ quần áo · ${ZOO_ACCS.length - 1} phụ kiện`;
  clearTimeout(zooPrevT); zooPrevT = setTimeout(zooPreview, 60);
}
// ảnh xem trước: vẽ con thú bằng renderer 3D chung rồi chép sang khung 2D
async function zooPreview(ang) {
  const c = $("zooPrev"); if (!c || $("gZooOpts").hidden || (G && scene)) return;
  try {
    const THREE = await three(); renderer3();
    const host = $("g3d"), wasHidden = host.hidden; host.hidden = false; host.style.width = "640px"; R3.setSize(640, 560, false);
    const B = mk3(THREE), s3 = new THREE.Scene(); s3.background = new THREE.Color(0xfff3d6);
    s3.add(new THREE.HemisphereLight(0xffffff, 0xffd9a8, 0.95)); const sun = new THREE.DirectionalLight(0xffffff, 0.6); sun.position.set(3, 6, -5); s3.add(sun);
    const ped = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 1.1, 0.25, 32), B.mat(0xff8fc8)); ped.position.y = -0.13; s3.add(ped);
    const H = zooBuild(THREE, B, zooMine()); H.root.rotation.y = Math.PI + (ang || 0.55); s3.add(H.root);
    const cam = new THREE.PerspectiveCamera(36, 640 / 560, 0.1, 50); cam.position.set(0, 2.0, 5.4); cam.lookAt(0, 1.0, 0);
    R3.render(s3, cam);
    c.width = 320; c.height = 280; c.getContext("2d").drawImage(host, 0, 0, 320, 280);
    host.hidden = wasHidden; host.style.width = "";
  } catch (e) {}
}
async function thumbZoo() {
  try {
    const THREE = await three(); const c = $("thumbZoo"); if (!c) return;
    renderer3(); const host = $("g3d"); const wasHidden = host.hidden; host.hidden = false; host.style.width = "960px"; R3.setSize(960, 540, false);
    const lab = $("g3dLabels"), keep = lab ? lab.innerHTML : "";
    const s = ZooScene(THREE, { a: "cho", hat: "party", cloth: "scarf", acc: "" }, 4, ["poop", "log", "rock", "spikes"], [{ id: "a", name: "", zoo: { a: "heo", hat: "crown" } }, { id: "b", name: "", zoo: { a: "tho", acc: "glasses" } }], false);
    s.rivals[0].z = -ZOO_D; s.rivals[1].z = -ZOO_D * 0.5; s.rivals[1].H.rig.position.y = 1;
    s.t = 1; s.update(0.016); s.draw();
    if (lab) lab.innerHTML = keep;
    c.width = 480; c.height = 270; c.getContext("2d").drawImage(host, 0, 0, 480, 270);
    host.hidden = wasHidden; host.style.width = "";
  } catch (e) { const c = $("thumbZoo"); if (!c) return; const g = c.getContext("2d"); c.width = 480; c.height = 270; g.fillStyle = "#9fdcff"; g.fillRect(0, 0, 480, 270); g.font = "90px sans-serif"; g.textAlign = "center"; g.fillText("🐶🐷🐰", 240, 170); }
}
