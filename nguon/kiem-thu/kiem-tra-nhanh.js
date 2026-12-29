const { chromium } = require('playwright');
const D = require('path').resolve(__dirname, '../dist');
(async () => {
  const b = await chromium.launch();
  for (const [file, init] of [[D + '/gquiz-offline.html', ''], [D + '/index.html', require('fs').readFileSync(__dirname + '/../mockfb.js', 'utf8')]]) {
    const p = await b.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.route('https://**', r => r.abort()); if (init) await p.addInitScript(init);
    await p.goto('file://' + file); await p.waitForTimeout(2500);
    console.log(file, 'askConfirm:', await p.evaluate(() => typeof askConfirm), 'lcStart:', await p.evaluate(() => typeof lcStart), 'errors', errs.slice(0, 3));
  }
  await b.close();
})();
