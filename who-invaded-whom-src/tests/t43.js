/* Round one hundred and eight: the eight new accounts of the first two files (data/events32.js, data/events33.js) open, play, draw their route, pins and figures, and show their hand-tied border
   changes; their boxes carry the four sections and the links to other accounts. Pictures at zoom 5 or less go to tests/r108_<id>.png. */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const IDS = ['time_of_troubles', 'british_civil_wars', 'hungary_1848', 'russo_turkish_1877', 'indonesia_independence', 'angola_civil_war', 'south_sudan_wars', 'menelik_conquests'];
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } });
  const errs = []; p.on('pageerror', (e) => errs.push('PAGEERR ' + String(e).slice(0, 300)));
  await p.route('**/forts_undated.json', (r) => r.fulfill({ path: '/home/claude/welcometoyourgalaxy/maps/who-invaded-whom-src/forts_undated.json', contentType: 'application/json' }));
  await p.route(/wikipedia\.org|wikimedia\.org/, (r) => r.abort());
  await p.goto('http://localhost:8765/who_invaded_whom.html', { waitUntil: 'load' });
  await p.waitForFunction(() => window.wi && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900);
  const src = (id) => p.evaluate((id) => (wi.map.getSource(id) ? wi.map.getSource(id).serialize().data.features || [] : []), id);
  const out = {};
  for (const id of IDS) {
    const r = {};
    r.box = await p.evaluate((id) => { wi.openNode(id); const t = document.querySelector('#det').textContent; return { before: /Before/i.test(t), after: /After/i.test(t), today: /Around You Today/i.test(t), len: t.length }; }, id);
    await p.evaluate((id) => wi.startEvent(wi.N[id]), id); await p.waitForTimeout(500);
    await p.evaluate(() => { wi.A.el = wi.A.dur * 0.6; }); await p.waitForTimeout(2500);
    await p.evaluate(() => { wi.pause(); wi.A.run = false; });
    r.route = (await src('wi-cur')).length; r.pins = (await src('wi-mk')).length; r.heads = (await src('wi-head')).length;
    r.tied = await p.evaluate((id) => (WI.evmv[id] || []).length, id);
    const pts = await p.evaluate((id) => { const e = wi.N[id]; return (e.pts || []).map((w) => [w.lng, w.lat]); }, id);
    if (pts.length) {
      const xs = pts.map((q) => q[0]), ys = pts.map((q) => q[1]);
      await p.evaluate((bb) => { ['#dock', '#det'].forEach((q) => { const el = document.querySelector(q); if (el) el.classList.remove('on'); }); wi.map.fitBounds(bb, { padding: 80, maxZoom: 5, duration: 0 }); }, [[Math.min(...xs), Math.min(...ys)], [Math.max(...xs), Math.max(...ys)]]);
      await p.waitForTimeout(4000);
      await p.screenshot({ path: 'tests/r108_' + id + '.png' });
    }
    out[id] = r;
  }
  console.log(JSON.stringify(out, null, 1)); console.log('errors', errs.slice(0, 6));
  await b.close();
})();
