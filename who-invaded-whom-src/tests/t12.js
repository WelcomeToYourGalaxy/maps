/* round forty-eight: icons on routes and on border changes, the kind of each border change, clicking an icon or its words opens the
   how-and-why box, the icon list in the settings box, the pull-up button on the "Under way" list, the map buttons clear of the right column */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error' && !/wikipedia|ERR_FAILED/.test(m.text())) errs.push(m.text()); });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); const out = {};
  out.intro = await p.evaluate(() => /Why a border moved/.test(document.querySelector('#intro').innerText));
  await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900);
  out.imgs = await p.evaluate(() => ['wi-f-swordman-r', 'wi-f-galleon-r', 'wi-f-cavalry-r', 'wi-f-shaking-hands-s', 'wi-f-pay-money-s', 'wi-f-person-s'].map((k) => wi.map.hasImage(k)));
  out.cats = await p.evaluate(() => { const c = {}; let hand = 0; for (let i = 0; i < wi.MV.length; i++) { const k = wi.mvCat(i); c[k] = (c[k] || 0) + 1; } return c; });
  out.sample = await p.evaluate(() => { const want = ['1867|United States of America|Russian Empire', '1803|United States of America|French Republic', '1846|Kashmir and Jammu|Sikh Empire', '1516|Kingdom of Spain|Crown of Aragon', '1640|Kingdom of Portugal|Iberian Union', '1763|British Colonial Empire|Spanish Empire', '396|Hunnic Empire|Eastern Roman Empire', '1552|Tsardom of Russia|Khanate of Kazan']; const r = {}; wi.MV.forEach((m, i) => { const k = m[0] + '|' + wi.ST[m[1]].n + '|' + wi.ST[m[2]].n; if (want.indexOf(k) >= 0) r[k] = wi.mvCat(i); }); return r; });
  out.evic = await p.evaluate(() => ['mongol_west', 'vikings', 'austronesian', 'black_death', 'atlantic_slave_trade', 'iran_war_2026', 'haiti', 'perry_japan', 'bantu_expansion', 'norman_conquest'].map((id) => id + ':' + wi.evIcon(wi.N[id])));
  // border icons and click on an icon
  await p.evaluate(() => { wi.goYear(1849); wi.map.jumpTo({ center: [60, 38], zoom: 3.4 }); }); await p.waitForTimeout(4000);
  out.icShown = await p.evaluate(() => wi.map.queryRenderedFeatures({ layers: ['wi-mv-ic'] }).length);
  const pt = await p.evaluate(() => { const f = wi.map.queryRenderedFeatures({ layers: ['wi-mv-ic'] }).find((x) => { const q = wi.map.project(x.geometry.coordinates); return q.x > 400 && q.x < 1000 && q.y > 160 && q.y < 470; }); if (!f) return null; const q = wi.map.project(f.geometry.coordinates); const r = document.querySelector('#map').getBoundingClientRect(); return [q.x + r.left, q.y + r.top]; });
  if (pt) { await p.mouse.click(pt[0], pt[1]); await p.waitForTimeout(700); out.pop = await p.evaluate(() => { const e = document.querySelector('.pp'); return e ? e.innerText.slice(0, 200) : null; }); }
  await p.screenshot({ path: '/tmp/ic1.png' });
  out.ctrl = await p.evaluate(() => { const a = document.querySelector('#worldBtn').getBoundingClientRect(), r = document.querySelector('#rcol').getBoundingClientRect(), z = document.querySelector('.maplibregl-ctrl-bottom-right .maplibregl-ctrl-group').getBoundingClientRect(); return { worldRight: Math.round(a.right), zoomRight: Math.round(z.right), rcolLeft: Math.round(r.left) }; });
  out.world = await p.evaluate(() => { const a = document.querySelector('#worldBtn').getBoundingClientRect(), t = document.querySelector('#tl').getBoundingClientRect(); return { bottom: Math.round(a.bottom), tlTop: Math.round(t.top), right: Math.round(a.right) }; });
  out.legend = await p.evaluate(() => document.querySelectorAll('#iclist .icr').length);
  // feed pull-up
  await p.evaluate(() => { document.querySelector('.maplibregl-popup-close-button') && document.querySelector('.maplibregl-popup-close-button').click(); wi.play(); }); await p.waitForTimeout(2500);
  out.feed0 = await p.evaluate(() => { const f = document.querySelector('#feed'); return { on: f.classList.contains('on'), h: Math.round(f.getBoundingClientRect().height), btn: !!f.querySelector('.fmin') }; });
  await p.evaluate(() => document.querySelector('#feed .fmin').click()); await p.waitForTimeout(600);
  out.feed1 = await p.evaluate(() => { const f = document.querySelector('#feed'); return { min: f.classList.contains('min'), h: Math.round(f.getBoundingClientRect().height) }; });
  await p.waitForTimeout(1500); out.feed2 = await p.evaluate(() => document.querySelector('#feed').classList.contains('min'));
  // route head icon while watching
  await p.evaluate(() => { wi.pause(); wi.openNode('norman_conquest'); }); await p.waitForTimeout(1200);
  const btn = await p.$('#det button:has-text("Watch it unfold")'); if (btn) await btn.click(); await p.waitForTimeout(3500);
  out.head = await p.evaluate(() => wi.map.querySourceFeatures('wi-head').map((f) => f.properties.ic).slice(0, 3));
  await p.screenshot({ path: '/tmp/ic2.png' });
  console.log(JSON.stringify(out, null, 1)); console.log('errors', JSON.stringify(errs.slice(0, 6)));
  await b.close();
})();
