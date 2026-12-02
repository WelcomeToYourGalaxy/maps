/* round sixty: the key in its own box with the map switches, 3D beside the globe buttons with a note on hover, height tints on the Atlas,
   no modern political names or borders on any basemap */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error' && !/wikipedia|wikimedia|ERR_FAILED|429|Failed to load resource/.test(m.text())) errs.push(m.text()); });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900); const out = {};
  await p.evaluate(() => { ['#tr', '#tr2'].forEach((q, i) => { if (document.querySelector(q).classList.contains('min')) document.querySelector(i ? '#toggleTr2' : '#toggleTr').click(); }); const f = document.querySelector('#feed'); if (f.classList.contains('on') && !f.classList.contains('min')) { const r = f.querySelector('.fmin').getBoundingClientRect(); f.querySelector('.fmin').dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, clientX: r.x + 2, clientY: r.y + 2 })); } });
  await p.waitForTimeout(500);
  out.boxes = await p.evaluate(() => ({ tr: document.querySelector('#trBody').textContent.slice(0, 120), tr2: document.querySelector('#tr2Body').textContent.slice(0, 160), lgIn2: !!document.querySelector('#tr2Body .lg'), lgIn1: !!document.querySelector('#trBody .lg'), onmapIn2: !!document.querySelector('#tr2Body [data-c="pol"]'), row: (() => { const a = document.querySelector('[data-proj="globe"]').getBoundingClientRect(), c = document.querySelector('#t3d').getBoundingClientRect(); return [Math.round(a.top), Math.round(c.top), Math.round(c.left - a.left)]; })() }));
  const i = await p.evaluate(() => { const r = document.querySelector('#trBody .info').getBoundingClientRect(); return [r.x + 8, r.y + 8]; }); await p.mouse.move(i[0], i[1]); await p.waitForTimeout(400);
  out.tip = await p.evaluate(() => [getComputedStyle(document.querySelector('#ttip')).display, document.querySelector('#ttip').textContent.slice(0, 60)]);
  await p.screenshot({ path: '/tmp/t19_panel.png' });
  out.names = await p.evaluate(() => wi.map.getStyle().layers.filter((l) => /-name-(country|state|city|town|village|road)$|^labels$|-border$|^outline-line$|places/.test(l.id) && (l.layout || {}).visibility === 'visible').map((l) => l.id));
  for (const k of ['night', 'outlines', 'satellite', 'hell', 'atlas']) { await p.evaluate((k) => { const r = document.querySelector('#trBody input[value="' + k + '"]'); r.checked = true; r.dispatchEvent(new Event('change')); }, k); await p.waitForTimeout(1200); out['vis_' + k] = await p.evaluate(() => wi.map.getStyle().layers.filter((l) => /-name-(country|state|city|town|village|road)$|^labels$|-border$|^outline-line$|places/.test(l.id) && (l.layout || {}).visibility === 'visible').map((l) => l.id)); }
  out.tint = await p.evaluate(() => ['atlas-tint', 'atlas-depth', 'atlas-relief'].map((l) => l + ':' + (wi.map.getLayer(l) ? wi.map.getLayoutProperty(l, 'visibility') : 'missing')));
  await p.evaluate(() => { wi.map.jumpTo({ center: [84, 30], zoom: 4.2 }); }); await p.waitForTimeout(6000); await p.screenshot({ path: '/tmp/t19_tint.png' });
  console.log(JSON.stringify(out, null, 1)); console.log('errors', errs); await b.close();
})();
