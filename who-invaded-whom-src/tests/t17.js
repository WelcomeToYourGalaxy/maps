/* round fifty-eight: relief on the Atlas, the 3D ground switch, hand-chosen links between accounts and border changes, and the clock
   waiting for the basemap */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error' && !/wikipedia|ERR_FAILED|429|Failed to load resource/.test(m.text())) errs.push(m.text()); });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900); const out = {};
  out.relief = await p.evaluate(() => { const m = wi.map, l = m.getLayer('atlas-relief'); return l ? m.getLayoutProperty('atlas-relief', 'visibility') : 'missing'; });
  // links
  out.links = await p.evaluate(() => { const r = {}; const find = (k) => wi.MV.findIndex((m) => m[0] + '|' + WI.B.names[m[1]] + '|' + WI.B.names[m[2]] === k);
    ['260|Sasanian Empire|Caucasian Iberia', '260|Sasanian Empire|Roman Empire', '260|Sasanian Empire|Kingdom of Armenia', '1241|Mongol Empire|Kingdom of Georgia', '1241|Mongol Empire|Principality of Kiev'].forEach((k) => { const i = find(k); const w = i >= 0 ? wi.mvWhy(i) : null; r[k] = w ? w.k + (w.go ? ':' + w.go : '') : 'no such change'; });
    const c = {}; for (let i = 0; i < wi.MV.length; i++) { const k = wi.mvWhy(i).k; c[k] = (c[k] || 0) + 1; } r.kinds = c; return r; });
  // 3D
  await p.evaluate(() => { wi.pause(); wi.map.jumpTo({ center: [86, 28.5], zoom: 6.5 }); });
  await p.evaluate(() => { const c = document.querySelector('#t3d'); c.checked = true; c.dispatchEvent(new Event('change')); });
  await p.waitForTimeout(6000);
  out.t3d = await p.evaluate(() => { const m = wi.map, t = m.getTerrain(); return { terrain: t ? t.source + ' x' + t.exaggeration : null, pitch: Math.round(m.getPitch()), rotate: m.dragRotate.isEnabled() }; });
  await p.screenshot({ path: '/tmp/t17_3d.png' });
  await p.evaluate(() => { const c = document.querySelector('#t3d'); c.checked = false; c.dispatchEvent(new Event('change')); }); await p.waitForTimeout(1200);
  out.flat = await p.evaluate(() => ({ terrain: wi.map.getTerrain(), pitch: Math.round(wi.map.getPitch()), rotate: wi.map.dragRotate.isEnabled() }));
  await p.evaluate(() => wi.map.jumpTo({ center: [30, 40], zoom: 2.2 })); await p.waitForTimeout(4000); await p.screenshot({ path: '/tmp/t17_atlas.png' });
  // clock waits for the basemap: watch an account zoomed in and sample whether the clock moved while tiles were loading
  await p.evaluate(() => { window.__s = []; wi.openNode('ww2_pacific'); }); await p.waitForTimeout(600); await p.click('#replay').catch(() => {});
  out.wait = await p.evaluate(async () => { const s = []; for (let k = 0; k < 24; k++) { const a = wi.A.el; await new Promise((r) => setTimeout(r, 250)); s.push([document.querySelector('#ldg') && document.querySelector('#ldg').classList.contains('on') ? 1 : 0, Math.round(wi.A.el - a)]); } return s; });
  await p.evaluate(() => wi.pause());
  console.log(JSON.stringify(out, null, 1)); console.log('errors', errs); await b.close();
})();
