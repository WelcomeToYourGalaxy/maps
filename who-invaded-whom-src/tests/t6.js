const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } });
  const errs = []; p.on('pageerror', e => errs.push('PAGEERR ' + String(e).slice(0, 300))); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errs.push(m.text().slice(0, 200)); });
  await p.route(/wikipedia\.org|wikimedia\.org/, r => r.abort());
  await p.goto('http://localhost:8765/who_invaded_whom.html', { waitUntil: 'load' });
  await p.waitForFunction(() => window.wi && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000);
  const r = await p.evaluate(async () => {
    document.querySelector('#goFree').click(); const w = window.wi, map = window.wiMap, sl = (ms) => new Promise(r => setTimeout(r, ms)); const merr = []; map.on('error', (e) => merr.push(String(e.error && e.error.message || e.error).slice(0, 160)));
    const so = map.getSource('wi-pol'); let full = 0, diff = 0, sent = 0; const o1 = so.setData.bind(so), o2 = so.updateData.bind(so); so.setData = (d) => { full++; return o1(d); }; so.updateData = (d) => { diff++; sent += (d.add || []).length; return o2(d); };
    const out = { workers: maplibregl.getWorkerCount ? maplibregl.getWorkerCount() : '?', ratio0: map.getPixelRatio() };
    w.goYear(1700); await sl(2500); map.jumpTo({ center: [15, 30], zoom: 0.8 });
    document.querySelector('#tlPlay').click(); await sl(14000); w.pause(); await sl(4000);
    out.afterPlay = { year: w.S.year, full, diff, avgSentPerDiff: diff ? +(sent / diff).toFixed(1) : 0, ratio: map.getPixelRatio() };
    // is what the map holds the same as a full set for this year?
    const have = {}; map.querySourceFeatures('wi-pol').forEach(f => { have[f.id] = 1; });
    const y = Math.min(w.S.year, 2024); let want = 0, missing = 0; const B = window.WI.B; B.recs.forEach((r, i) => { if (r[1] <= y && r[2] >= y) { want++; if (!have[i + 1]) missing++; } });
    const extra = Object.keys(have).filter(id => { const r = B.recs[id - 1]; return !(r[1] <= y && r[2] >= y); }).length;
    out.check = { want, held: Object.keys(have).length, missing, extra };
    // basemap switch then diff still fine
    const rad = [...document.querySelectorAll('#trBody input[name=bm]')]; if (rad[1]) { rad[1].checked = true; rad[1].onchange(); } await sl(5000); w.goYear(1705); await sl(2500); w.goYear(1706); await sl(2000);
    out.afterBase = { held: new Set(map.querySourceFeatures('wi-pol').map(f => f.id)).size };
    out.cur = document.querySelector('#tlCur').style.transform; out.merr = merr.slice(0, 5);
    return out;
  });
  console.log(JSON.stringify(r, null, 1)); console.log('errors', errs.slice(0, 5));
  await b.close();
})();
