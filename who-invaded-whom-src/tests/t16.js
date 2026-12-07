/* round fifty-six: buttons move into the corner when the right-hand boxes are folded; the major-events strip is low; closing clears
   the map; a watched conquest spreads from its route; time taken to draw merged bodies */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error' && !/wikipedia|ERR_FAILED|429/.test(m.text())) errs.push(m.text()); });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900); const out = {};
  const pos = () => p.evaluate(() => [document.querySelector('.maplibregl-ctrl-bottom-right').getBoundingClientRect().right, document.querySelector('#worldBtn').getBoundingClientRect().right, document.body.classList.contains('rcol-min')]);
  out.ctrl0 = await pos();
  await p.evaluate(() => { const t = document.querySelector('#toggleTr'); if (!document.querySelector('#tr').classList.contains('min')) t.click(); const fm = document.querySelector('#feed .fmin'); if (fm && document.querySelector('#feed').classList.contains('on') && !document.querySelector('#feed').classList.contains('min')) fm.click(); });
  await p.waitForTimeout(400); out.ctrl1 = await pos(); await p.screenshot({ path: '/tmp/t16_corner.png' });
  // major events strip height
  await p.evaluate(() => wi.setMode('major')); await p.waitForTimeout(800);
  out.major = await p.evaluate(() => [document.querySelector('#tlScroll').offsetHeight, document.querySelector('#tl').offsetHeight, document.querySelector('.sec[data-s="ev"]').offsetHeight, document.querySelector('.sec[data-s="ev"]').scrollHeight]);
  await p.evaluate(() => wi.pause()); await p.screenshot({ path: '/tmp/t16_major.png' });
  await p.evaluate(() => wi.setMode('all')); await p.waitForTimeout(500);
  // watch an account, then close its box and press Escape: the route goes
  await p.evaluate(() => { wi.pause(); wi.openNode('mongol_west'); }); await p.waitForTimeout(700); await p.click('#replay'); await p.waitForTimeout(2500); await p.evaluate(() => wi.pause());
  out.watch = await p.evaluate(() => [!!wi.A.ev, wi.map.querySourceFeatures('wi-band').length]);
  // spread from the route while watched
  out.growKeys = await p.evaluate(async () => { for (let k = 0; k < 60; k++) { const ks = Object.keys(wi.GC).filter((g) => /mongol_west/.test(g)); if (ks.length) return ks.slice(0, 4); await new Promise((r) => setTimeout(r, 500)); } return []; });
  await p.click('#detX'); await p.waitForTimeout(500);
  out.afterClose = await p.evaluate(() => [!!wi.A.ev, wi.map.querySourceFeatures('wi-band').length, document.querySelector('#dock').classList.contains('on')]);
  // drawing time in all-of-history mode in a busy year
  out.drawMs = await p.evaluate(async () => { wi.setMode('all'); wi.goYear(1240); const t0 = performance.now(); for (let k = 0; k < 10; k++) { wi.goYear(1240 + k * 0.5); } return Math.round((performance.now() - t0) / 10); });
  console.log(JSON.stringify(out, null, 1)); console.log('errors', JSON.stringify(errs.slice(0, 6)));
  await b.close();
})();
