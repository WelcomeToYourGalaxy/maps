/* round fifty (updated in fifty-one: no files of figures, one figure at the front, bodies in three layers): routes as bands with files of figures, conquest fill on a background thread with hatching, default speed */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error' && !/wikipedia|ERR_FAILED|429/.test(m.text())) errs.push(m.text()); });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900); const out = {};
  out.speed = await p.evaluate(() => [wi.S.speed, document.querySelector('#tlSpeed').selectedOptions[0].textContent]);
  for (const [id, f] of [['mongol_west', 0.7], ['norman_conquest', 0.9], ['austronesian', 0.6], ['bantu_expansion', 0.8], ['out_of_africa', 0.5], ['neolithic_farmers', 0.6], ['indo_european', 0.5], ['arab_conquests', 0.4]]) {
    await p.evaluate((id) => { wi.pause(); wi.openNode(id); }, id); await p.waitForTimeout(1200);
    const btn = await p.$('#det button:has-text("Watch it unfold")'); if (btn) await btn.click();
    await p.waitForTimeout(800); await p.evaluate((f) => { wi.A.el = wi.A.dur * f; }, f); await p.waitForTimeout(2500); await p.evaluate(() => wi.pause());
    await p.waitForTimeout(800);
    out[id] = await p.evaluate(() => ({ bands: wi.map.querySourceFeatures('wi-band').length, heads: wi.map.querySourceFeatures('wi-head').map((x) => x.properties.ic).filter((x, i, a) => a.indexOf(x) === i), layers: wi.map.querySourceFeatures('wi-band').map((x) => x.properties.lv).filter((x, i, a) => a.indexOf(x) === i) }));
    await p.evaluate(() => { document.querySelector('#det').classList.remove('open'); document.body.classList.remove('det-open'); });
    await p.screenshot({ path: '/tmp/band_' + id + '.png' });
  }
  // all of history at 1240
  await p.evaluate(() => { wi.setMode('all'); wi.goYear(1238); wi.map.jumpTo({ center: [60, 45], zoom: 2.4 }); wi.play(); }); await p.waitForTimeout(4000); await p.evaluate(() => wi.pause()); await p.waitForTimeout(1000);
  out.all = await p.evaluate(() => ({ bands: wi.map.querySourceFeatures('wi-band').length, noRow: !wi.map.getLayer('wi-row') && !wi.map.getLayer('wi-past-fig') }));
  await p.screenshot({ path: '/tmp/band_all.png' });
  // conquest fill on the worker
  out.grow = await p.evaluate(async () => { const g = '696:1236'; wi.goYear(1231); for (let k = 0; k < 120 && wi.GC[g] === undefined; k++) await new Promise((r) => setTimeout(r, 500)); return wi.GC[g] ? wi.GC[g].length : 'none'; });
  console.log(JSON.stringify(out, null, 1)); console.log('errors', JSON.stringify(errs.slice(0, 6)));
  await b.close();
})();
