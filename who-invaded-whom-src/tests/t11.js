/* round forty-seven: readable border-change labels with the reason under them, the reason in the feed, hover box and popup, and the spotlight
   that dims everything but the account or state being watched (on while A.ev or A.stop is set, off after moving to another year) */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && window.wi.map.loaded(), null, { timeout: 90000 });
  await p.waitForTimeout(2500);
  await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900);
  const out = {};
  out.base = await p.evaluate(() => ({ fo: JSON.stringify(wi.map.getPaintProperty('wi-pol-fill', 'fill-opacity')), lab: JSON.stringify(wi.map.getLayoutProperty('wi-mv-lab', 'text-field')).slice(0, 80) }));
  // watch one account
  await p.evaluate(() => { wi.pause(); wi.openNode('mongol_west'); });
  await p.waitForTimeout(1500);
  const btn = await p.$('#det button:has-text("Watch it unfold")'); out.hasBtn = !!btn; if (btn) await btn.click();
  await p.waitForTimeout(2500);
  out.spot = await p.evaluate(() => ({ ev: wi.A.ev && wi.A.ev.id, inv: wi.A.ev && wi.A.ev.inv, fo: JSON.stringify(wi.map.getPaintProperty('wi-pol-fill', 'fill-opacity')), past: wi.map.getPaintProperty('wi-past', 'line-opacity'), cur: wi.map.getPaintProperty('wi-cur', 'line-width'), mvlab: JSON.stringify(wi.map.getPaintProperty('wi-mv-lab', 'text-opacity')).slice(0, 90) }));
  await p.screenshot({ path: '/tmp/spot1.png' });
  await p.evaluate(() => { wi.pause(); wi.setMode('all'); wi.goYear(1300); }); await p.waitForTimeout(1200);
  out.off = await p.evaluate(() => ({ ev: !!wi.A.ev, fo: JSON.stringify(wi.map.getPaintProperty('wi-pol-fill', 'fill-opacity')), past: wi.map.getPaintProperty('wi-past', 'line-opacity') }));
  // labels and popup
  await p.evaluate(() => { wi.goYear(1849); wi.map.jumpTo({ center: [74, 33], zoom: 4.2 }); }); await p.waitForTimeout(3500);
  out.mv = await p.evaluate(() => { const f = wi.map.querySourceFeatures('wi-mv'); return f.slice(0, 3).map((x) => x.properties.t + ' // ' + x.properties.w); });
  await p.screenshot({ path: '/tmp/lab1.png' });
  out.pop = await p.evaluate(() => { const i = wi.MV.findIndex((m) => m[0] === 1849); wi.movePopup(i); const e = document.querySelector('.pp'); return e ? e.innerText.slice(0, 420) : null; });
  out.feed = await p.evaluate(() => { const e = document.querySelector('#feed .fm[data-m]'); return e ? e.innerText.slice(0, 300) : null; });
  // state playback spotlight
  await p.evaluate(() => { const s = wi.ST.find((x) => x.n === 'Sikh Empire'); wi.openNode(s.id); }); await p.waitForTimeout(1500);
  const pb = await p.$('#playst'); if (pb) { await pb.click(); await p.waitForTimeout(2500); }
  out.st = await p.evaluate(() => ({ stop: wi.A.stop && wi.A.stop.t, ev: wi.A.ev && wi.A.ev.id, fo: JSON.stringify(wi.map.getPaintProperty('wi-pol-fill', 'fill-opacity')).slice(0, 110) }));
  await p.screenshot({ path: '/tmp/spot2.png' });
  console.log(JSON.stringify(out, null, 1)); console.log('errors', JSON.stringify(errs.slice(0, 6)));
  await b.close();
})();
