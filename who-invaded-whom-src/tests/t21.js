/* round sixty-three: one group of small figures per movement (no badge, no banner), one width along a movement, icons that scale with
   zoom, the cities layer (rising, growing, shrinking, leaving the record), and the new notes and histories */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error' && !/wikipedia|wikimedia|ERR_FAILED|429|Failed to load resource/.test(m.text())) errs.push(m.text()); });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900); const out = {};
  const src = (id) => p.evaluate((id) => wi.map.getSource(id).serialize().data.features || [], id);
  /* every icon layer's size changes with zoom */
  out.zoomSized = await p.evaluate(() => ['wi-dots-ic', 'wi-head-ic', 'wi-mv-ic', 'wi-fm0', 'wi-fm', 'wi-mk', 'wi-mk2', 'wi-sc', 'wi-sc2', 'wi-fall-pt', 'wi-ct0'].filter((l) => !/"zoom"/.test(JSON.stringify(wi.map.getLayoutProperty(l, 'icon-size')))));
  /* a watched account with several strands: one group, on the strand now moving; one width for the whole account */
  await p.evaluate(() => wi.startEvent(wi.N.out_of_africa)); await p.waitForTimeout(400); await p.evaluate(() => { wi.A.el = wi.A.dur * 0.8; }); await p.waitForTimeout(1500); await p.evaluate(() => { wi.pause(); wi.A.run = false; });
  const hd = await src('wi-head'); out.heads = hd.map((f) => [!!f.properties.fs, !!f.properties.fm, f.properties.an, f.properties.ic || null]);
  out.tracks = await p.evaluate(() => wi.N.out_of_africa.tracks.length); out.width = await p.evaluate(() => [wi.N.out_of_africa._w, wi.N.vikings && wi.N.vikings._w]);
  await p.evaluate(() => { const x = document.querySelector('#detX'); if (x) x.click(); });
  /* cities: none before the first figure, some in 3000 BCE, many in 100 CE, with Rome among them */
  await p.evaluate(() => { wi.setMode('all'); wi.pause(); wi.goYear(-6000); }); await p.waitForTimeout(1200); out.ct6000 = (await src('wi-ct')).length;
  await p.evaluate(() => wi.goYear(-3000)); await p.waitForTimeout(1200); out.ct3000 = (await src('wi-ct')).map((f) => f.properties.n).slice(0, 6);
  await p.evaluate(() => wi.goYear(100)); await p.waitForTimeout(1500); const c100 = await src('wi-ct'); out.ct100 = c100.length; const rome = c100.find((f) => f.properties.n === 'Rome'); out.rome = rome && [rome.properties.k, rome.properties.z, rome.properties.ic];
  out.romeCard = await p.evaluate(() => { const i = wi.CT.findIndex((c) => c[0] === 'Rome'); return wi.ctCard(i).replace(/<[^>]+>/g, ' ').slice(0, 260); });
  await p.evaluate(() => { const i = wi.CT.findIndex((c) => c[0] === 'Rome'); wi.cityPopup(i); }); await p.waitForTimeout(600);
  out.popup = await p.evaluate(() => { const e = document.querySelector('.maplibregl-popup-content'); return e ? [/Every figure the tables give/.test(e.textContent), /Reba, Reitsma and Seto/.test(e.textContent), e.querySelectorAll('tr').length] : null; });
  /* a city losing half its people shows the broken wall; one past its last figure is grey; a long gap is a break in the record */
  out.states = await p.evaluate(() => { const at = (n, y) => { const c = wi.CT.find((x) => x[0] === n), a = c && wi.ctAt(c, y); return a ? a.st : null; }; return { romeFall: at('Rome', 450), uruk: [at('Uruk', -3400), at('Uruk', -1150), at('Uruk', -900)], lyon: [at('Lyon', 150), at('Lyon', 250), at('Lyon', 600)] }; });
  out.newRing = await p.evaluate(() => { wi.goYear(763); return null; }); await p.waitForTimeout(1200); out.newRing = (await src('wi-ctnew')).length;
  /* far out only the largest are drawn; the switch hides them */
  await p.evaluate(() => wi.map.jumpTo({ center: [30, 35], zoom: 1.6 })); await p.waitForTimeout(3500); out.farDrawn = await p.evaluate(() => wi.map.queryRenderedFeatures({ layers: ['wi-ct0'] }).length);
  if (await p.evaluate(() => document.querySelector('#tr2').classList.contains('min'))) await p.click('#toggleTr2');
  out.sw = await p.evaluate(() => { const el = document.querySelector('#tr2Body input[data-c="ct"]'); if (!el) return 'missing'; el.click(); const off = wi.map.getLayoutProperty('wi-ct0', 'visibility'); el.click(); return off + '/' + wi.map.getLayoutProperty('wi-ct0', 'visibility'); });
  out.keyText = await p.evaluate(() => { const t = document.querySelector('#tr2Body').textContent; return [/One group of small figures/.test(t), /Each city is one small figure/.test(t), /villages and small towns are not in them/.test(t), !/banner in the colour/.test(t)]; });
  /* round sixty-four: every city at every zoom; no label layer lets text lie on text; figures under every label and icon */
  out.allCities = await p.evaluate(() => [wi.map.getSource('wi-ct').serialize().data.features.length, wi.map.getLayer('wi-ct0').minzoom || 0, !wi.map.getLayer('wi-ct1'), JSON.stringify(wi.map.getFilter('wi-ct0') || null)]);
  out.overlapText = await p.evaluate(() => wi.map.getStyle().layers.filter((l) => l.type === 'symbol' && l.layout && l.layout['text-field'] && l.layout['text-allow-overlap']).map((l) => l.id));
  out.figUnder = await p.evaluate(() => { const ids = wi.map.getStyle().layers.map((l) => l.id), f = ids.indexOf('wi-fm'); return ['wi-tag', 'wi-mv-lab', 'wi-mv-ic', 'wi-dots-ic', 'wi-ct0', 'wi-mk', 'wi-sc', 'wi-pol-lab'].every((l) => ids.indexOf(l) > f); });
  /* notes and histories of this round */
  out.text = await p.evaluate(() => [Object.keys(WI.mvwhy).length, Object.keys(WI.sthist).length, !!WI.sthist['Goryeo'], !!WI.mvwhy['1516|Grand Principality of Moscow|House of Jagiellon'], !!WI.sthist['Balhae'], !!WI.mvwhy['1453|Kingdom of France|Kingdom of England'], !!WI.sthist['Kingdom of Scotland'], !!WI.sthist['Aghlabid Dynasty'], !!WI.mvwhy['1990|Iraqi Republic|State of Kuwait'], !!WI.mvwhy['1450|Kingdom of France|Kingdom of England'], !!WI.sthist['Shang Dynasty'], !!WI.mvwhy['1898|United States of America|Kingdom of Spain']]);
  console.log(JSON.stringify(out, null, 1)); console.log('errors', JSON.stringify(errs.slice(0, 8))); await b.close();
})();
