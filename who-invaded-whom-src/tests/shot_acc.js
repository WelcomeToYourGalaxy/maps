/* Round one hundred and eight: a picture of one account's route in the clear part of the screen (between the side boxes, above the timeline).
   node tests/shot_acc.js <id> <out.png> [fraction of the account played, default 0.95] */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const [id, out, fr] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1500, height: 1000 } });
  const errs = []; p.on('pageerror', (e) => errs.push('PAGEERR ' + String(e).slice(0, 300)));
  await p.route('**/forts_undated.json', (r) => r.fulfill({ path: '/home/claude/welcometoyourgalaxy/maps/who-invaded-whom-src/forts_undated.json', contentType: 'application/json' }));
  await p.route(/wikipedia\.org|wikimedia\.org/, (r) => r.abort());
  await p.goto('http://localhost:8765/who_invaded_whom.html', { waitUntil: 'load' });
  await p.waitForFunction(() => window.wi && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900);
  await p.evaluate((id) => { wi.openNode(id); wi.startEvent(wi.N[id]); }, id); await p.waitForTimeout(500);
  await p.evaluate((f) => { wi.A.el = wi.A.dur * f; }, +(fr || 0.95)); await p.waitForTimeout(2500);
  await p.evaluate(() => { wi.pause(); wi.A.run = false; });
  const pts = await p.evaluate((id) => (wi.N[id].pts || []).map((w) => [w.lng, w.lat]), id);
  const xs = pts.map((q) => q[0]), ys = pts.map((q) => q[1]);
  await p.evaluate((bb) => wi.map.fitBounds(bb, { padding: { top: 60, bottom: 360, left: 380, right: 480 }, maxZoom: 5.5, duration: 0 }), [[Math.min(...xs), Math.min(...ys)], [Math.max(...xs), Math.max(...ys)]]);
  await p.waitForTimeout(5000);
  await p.screenshot({ path: out });
  console.log('errors', errs.slice(0, 4)); await b.close();
})();
