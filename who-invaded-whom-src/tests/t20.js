/* round sixty-two: soldiers in formation behind the front figure, banners with emblems, pins for what happened at a stop, small scenes,
   the card on pointing at a movement, the switches for each, and the sound button */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error' && !/wikipedia|wikimedia|ERR_FAILED|429|Failed to load resource/.test(m.text())) errs.push(m.text()); });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900); const out = {};
  const src = (id) => p.evaluate((id) => wi.map.getSource(id).serialize().data.features || [], id);
  /* every account has its line in data/scenes.js */
  out.scAll = await p.evaluate(() => wi.EV.filter((e) => !wi.SC[e.id]).map((e) => e.id));
  /* a watched account: block, banner, pins and one scene */
  await p.evaluate(() => wi.startEvent(wi.N.crusades)); await p.waitForTimeout(400); await p.evaluate(() => { wi.A.el = wi.A.dur * 0.55; }); await p.waitForTimeout(1500); await p.evaluate(() => { wi.pause(); wi.A.run = false; });
  const hd = await src('wi-head'); out.head = hd.map((f) => [f.properties.fm ? 'fm' : '-', f.properties.fs ? 'fs' : '-', f.properties.an, f.properties.ic || null, f.properties.bn || null]);
  out.noBadgeNoBanner = hd.every((f) => !f.properties.ic && !f.properties.bn) && !(await p.evaluate(() => !!wi.map.getLayer('wi-ban')));   /* round sixty-three: one group of figures, nothing else */
  const mk = await src('wi-mk'); out.pins = mk.map((f) => f.properties.k + (f.properties.sc ? '!' : '') + ' ' + f.properties.t);
  const sc = await src('wi-sc'); out.scenes = sc.length;
  const c = hd[hd.length - 1].geometry.coordinates;
  await p.evaluate(() => { ['#dock', '#det'].forEach((q) => document.querySelector(q).classList.remove('on')); });
  await p.evaluate((c) => wi.map.jumpTo({ center: c, zoom: 6 }), c); await p.waitForTimeout(4000);
  out.fmDrawn = await p.evaluate(() => wi.map.queryRenderedFeatures({ layers: ['wi-fm'] }).length);
  await p.evaluate((c) => wi.map.jumpTo({ center: c, zoom: 2.5 }), c); await p.waitForTimeout(3000); out.fm0Drawn = await p.evaluate(() => wi.map.queryRenderedFeatures({ layers: ['wi-fm0'] }).length); await p.evaluate((c) => wi.map.jumpTo({ center: c, zoom: 6 }), c); await p.waitForTimeout(3000);
  /* the card: pointing at the front figure */
  const pt = await p.evaluate((c) => { const q = wi.map.project(c), r = wi.map.getCanvas().getBoundingClientRect(); return [r.left + q.x, r.top + q.y - 30]; }, c);
  await p.mouse.move(pt[0], pt[1]); await p.waitForTimeout(500);
  out.card = await p.evaluate(() => document.querySelector('#ttip').textContent);
  out.cardOk = /Led by/.test(out.card) && /Made up of/.test(out.card) && !/Banner/.test(out.card) && /not yet checked/.test(out.card);
  await p.screenshot({ path: '/tmp/t20_card.png' });
  /* the pins: pointing at one */
  const m0 = mk.find((f) => f.properties.k === 'b') || mk[0];
  await p.evaluate((c) => wi.map.jumpTo({ center: c, zoom: 5 }), m0.geometry.coordinates); await p.waitForTimeout(3000);
  const mp = await p.evaluate((c) => { const q = wi.map.project(c), r = wi.map.getCanvas().getBoundingClientRect(); return [r.left + q.x, r.top + q.y - 12]; }, m0.geometry.coordinates);
  await p.mouse.move(mp[0], mp[1]); await p.waitForTimeout(500);
  out.pinCard = await p.evaluate(() => document.querySelector('#ttip').textContent.slice(0, 200));
  await p.screenshot({ path: '/tmp/t20_pin.png' });
  /* switches */
  if (await p.evaluate(() => document.querySelector('#tr2').classList.contains('min'))) await p.click('#toggleTr2');
  out.toggles = await p.evaluate(() => { const r = {}; ['tFig', 'tMk', 'tSc'].forEach((k) => { const el = document.querySelector('#tr2Body input[data-c="' + k + '"]'); if (!el) { r[k] = 'missing'; return; } el.click(); const L = { tFig: 'wi-fm', tMk: 'wi-mk', tSc: 'wi-sc' }[k]; const off = wi.map.getLayoutProperty(L, 'visibility'); el.click(); r[k] = off + '/' + wi.map.getLayoutProperty(L, 'visibility'); }); return r; }); out.togText = await p.evaluate(() => /group of small figures/.test(document.querySelector('#tr2Body').textContent) && /Small scenes/.test(document.querySelector('#tr2Body').textContent));
  out.keyText = await p.evaluate(() => /Along a route/.test(document.querySelector('#tr2Body').textContent) && /At the front of a movement/.test(document.querySelector('#tr2Body').textContent));
  /* all of history: pins and scenes for what is under way */
  await p.evaluate(() => { wi.pause(); wi.setMode('all'); wi.seekAll(1236); wi.S.speed = 16; wi.play(); }); await p.waitForTimeout(9000); await p.evaluate(() => wi.pause());
  out.allYear = await p.evaluate(() => wi.S.year); out.allPins = (await src('wi-mk')).length; out.allHeads = (await src('wi-head')).filter((f) => f.properties.fs).length;
  /* sound */
  await p.click('#tlSnd'); await p.waitForTimeout(300);
  out.snd = await p.evaluate(() => [document.querySelector('#tlSnd').textContent, !!wi.MSND.ctx, wi.MSND.timer > 0]);
  await p.evaluate(() => wi.play()); await p.waitForTimeout(2500); out.voice = await p.evaluate(() => wi.MSND.voice); await p.evaluate(() => wi.pause());
  await p.evaluate(() => wi.startEvent(wi.N.mongol_west)); await p.evaluate(() => { wi.A.run = true; }); await p.waitForTimeout(2500); out.voiceMongols = await p.evaluate(() => wi.MSND.voice); await p.evaluate(() => { wi.pause(); wi.A.run = false; }); await p.waitForTimeout(400);
  out.voicePaused = await p.evaluate(() => wi.MSND.voice);
  await p.click('#tlSnd'); out.sndOff = await p.evaluate(() => [document.querySelector('#tlSnd').textContent, wi.MSND.timer]);
  console.log(JSON.stringify(out, null, 1)); console.log('errors', errs); await b.close();
})();
