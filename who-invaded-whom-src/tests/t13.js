/* round forty-nine: figure badges, conquests filled in step by step, names in the text as links, figures clickable over dots */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error' && !/wikipedia|ERR_FAILED/.test(m.text())) errs.push(m.text()); });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900); const out = {};
  out.figs = await p.evaluate(() => ['wi-f-swordman-r', 'wi-f-cavalry-r', 'wi-f-galleon-r', 'wi-f-shaking-hands-s', 'wi-f-kneeling-s', 'wi-f-person-s'].map((k) => wi.map.hasImage(k)));
  out.evfig = await p.evaluate(() => ['mongol_west', 'vikings', 'austronesian', 'crusades', 'cortes_aztec', 'us_westward', 'neolithic_farmers', 'black_death', 'ww1', 'alexander', 'atlantic_slave_trade', 'iran_war_2026', 'us_interventions'].map((id) => id + ':' + wi.evIcon(wi.N[id])));
  out.lx = await p.evaluate(() => wi.lx('Clovis, a Frankish king of about twenty based at Tournai, attacked the last Roman-ruled territory in Gaul in 486 and beat its ruler Syagrius near Soissons. Syagrius fled to the Visigoths, who handed him back to be killed. The account of the Mongols in Russia tells it.', { y: 486, c: 'Franks' }));
  out.lx2 = await p.evaluate(() => wi.lx('In 1066 William of Normandy defeated King Harold at Hastings, and Wessex lost. The Battle of Hastings was fought on 14 October.', { y: 1066 }));
  // growth: find a conquest move with a span and compute it
  out.grow = await p.evaluate(async () => { let n = 0, done = null; for (let i = 0; i < wi.MV.length && !done; i++) { const sp = wi.growSpan(i); if (sp) { n++; if (wi.MV[i][0] === 1241 || (wi.MV[i][0] > 1200 && wi.MV[i][0] < 1260 && !done)) done = { i, sp: { t0: sp.t0, y0: sp.y0, g: sp.g } }; } } return { first: done }; });
  if (out.grow.first) {
    const f = out.grow.first; await p.evaluate((y) => wi.goYear(y), Math.round((f.sp.t0 + f.sp.y0) / 2)); await p.waitForTimeout(500);
    await p.waitForFunction((g) => wi.GC[g] !== undefined, f.sp.g, { timeout: 60000 }).catch(() => {});
    await p.evaluate((y) => wi.goYear(y), Math.round((f.sp.t0 + f.sp.y0) / 2)); await p.waitForTimeout(1500);
    out.growDone = await p.evaluate((g) => ({ stages: wi.GC[g] && wi.GC[g].length, feats: wi.map.querySourceFeatures('wi-grow').length }), f.sp.g);
    out.count = await p.evaluate(() => { let n = 0; for (let i = 0; i < wi.MV.length; i++) if (wi.growSpan(i)) n++; return n; });
    const at = await p.evaluate((i) => [wi.MV[i][3], wi.MV[i][4]], f.i); await p.evaluate((a) => wi.map.jumpTo({ center: a, zoom: 3.2 }), at); await p.waitForTimeout(2500);
    await p.screenshot({ path: '/tmp/grow1.png' });
  }
  // clicking a figure over dots
  await p.evaluate(() => { wi.S.rc0 = true; wi.goYear(1849); wi.map.jumpTo({ center: [60, 38], zoom: 3.4 }); }); await p.waitForTimeout(3500);
  const pt = await p.evaluate(() => { const f = wi.map.queryRenderedFeatures({ layers: ['wi-mv-ic'] }).find((x) => { const q = wi.map.project(x.geometry.coordinates); return q.x > 400 && q.x < 1000 && q.y > 160 && q.y < 470; }); if (!f) return null; const q = wi.map.project(f.geometry.coordinates); const r = document.querySelector('#map').getBoundingClientRect(); return [q.x + r.left + 6, q.y + r.top + 6]; });
  if (pt) { await p.mouse.click(pt[0], pt[1]); await p.waitForTimeout(700); out.pop = await p.evaluate(() => { const e = document.querySelector('.pp'); return e ? e.innerText.slice(0, 120) : null; }); }
  await p.screenshot({ path: '/tmp/fig1.png' });
  // a link in an account opens a state
  await p.evaluate(() => wi.openNode('norman_conquest')); await p.waitForTimeout(1500);
  out.links = await p.evaluate(() => ({ n: document.querySelectorAll('#detBody .xl').length, inner: document.querySelectorAll('#detBody .xl.xi').length, wiki: document.querySelectorAll('#detBody .xl.xw').length, sample: Array.from(document.querySelectorAll('#detBody .xl')).slice(0, 25).map((e) => e.textContent + (e.classList.contains('xw') ? '(w)' : e.classList.contains('xp') ? '(p)' : '(i)')).join(', ') }));
  const inner = await p.$('#detBody .xl.xi'); if (inner) { const t = await inner.textContent(); await inner.click(); await p.waitForTimeout(1200); out.clicked = t + ' -> ' + await p.evaluate(() => document.querySelector('#detBody h3').textContent); }
  await p.screenshot({ path: '/tmp/lx1.png' });
  console.log(JSON.stringify(out, null, 1)); console.log('errors', JSON.stringify(errs.slice(0, 6)));
  await b.close();
})();
