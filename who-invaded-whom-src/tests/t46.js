/* Round one hundred and eleven: every row of the key is a switch (kinds of movement, figures, kinds of border change, pins, cities, and
   the rows of the first part of the key in step with the switches under On the map); pictures shown whole at both widths of the box;
   the wheel and an up-and-down drag reaching rows out of sight on the timeline; the About box without the removed sentences and with
   the list of entries that carry a recording. */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
  const errs = []; p.on('pageerror', (e) => errs.push('PAGEERR ' + String(e).slice(0, 300)));
  await p.route('**/forts_undated.json', (r) => r.fulfill({ path: '/home/claude/welcometoyourgalaxy/maps/who-invaded-whom-src/forts_undated.json', contentType: 'application/json' }));
  /* a tall picture and a wide one stand in for Wikipedia's */
  const svg = (w, h) => '<svg xmlns="http://www.w3.org/2000/svg" width="' + w + '" height="' + h + '" viewBox="0 0 ' + w + ' ' + h + '"><rect width="' + w + '" height="' + h + '" fill="#567"/><circle cx="' + w / 2 + '" cy="' + h / 2 + '" r="40" fill="#fff"/></svg>';
  let tall = true;
  await p.route(/wikipedia\.org|wikimedia\.org/, (r) => { const u = r.request().url();
    if (/rest_v1\/page\/summary/.test(u)) return r.fulfill({ contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify({ title: 'T', thumbnail: { source: 'https://upload.wikimedia.org/x/' + (tall ? 'tall' : 'wide') + '/320px-a.svg' }, originalimage: { width: 2000, height: 3000 } }) });
    if (/upload\.wikimedia\.org\/x\/tall/.test(u)) return r.fulfill({ contentType: 'image/svg+xml', body: svg(500, 1400) });
    if (/upload\.wikimedia\.org\/x\/wide/.test(u)) return r.fulfill({ contentType: 'image/svg+xml', body: svg(1400, 500) });
    return r.abort(); });
  await p.goto('http://localhost:8765/who_invaded_whom.html', { waitUntil: 'load' }); await p.waitForFunction(() => window.wi && document.querySelector('#tlPlay'), null, { timeout: 120000 }); await p.waitForTimeout(3000);
  await p.evaluate(() => { localStorage.removeItem('wiSecH'); localStorage.removeItem('wiTlH'); document.querySelector('#goFree').click(); }); await p.waitForTimeout(2500);
  const out = {}, fail = [];
  await p.evaluate(() => { ['#toggleTr', '#toggleTr2'].forEach((q) => { const t = document.querySelector(q); if (t.parentNode.classList.contains('min')) t.click(); }); wi.pause(); wi.goYear(1500); }); await p.waitForTimeout(1500);
  /* 1. every row of the key carries a switch */
  out.rows = await p.evaluate(() => ({ g: document.querySelectorAll('#tr2Body input[data-g]').length, l: document.querySelectorAll('#tr2Body input[data-l]').length, bare: [...document.querySelectorAll('#tr2Body .icr, #tr2Body .lg > *')].filter((r) => !r.querySelector('input')).length }));
  if (out.rows.g < 60 || out.rows.l < 15 || out.rows.bare) fail.push('rows without a switch');
  const srcN = (id) => p.evaluate((id) => (wi.map.getSource(id)._data && (wi.map.getSource(id)._data.features || wi.map.getSource(id)._data.geojson && wi.map.getSource(id)._data.geojson.features) || []).length, id);
  const mvCats = () => p.evaluate(() => { const y = wi.S.year, o = {}; wi.map.querySourceFeatures('wi-mv').forEach((f) => { const c = wi.mvCat(f.properties.i); o[c] = (o[c] || 0) + 1; }); return o; });
  const tick = (key, on) => p.evaluate(([key, on]) => { const c = document.querySelector('#tr2Body input[data-g="' + key + '"]'); if (c.checked !== on) c.click(); }, [key, on]);
  /* kinds of border change */
  await p.evaluate(() => { wi.goYear(1700); }); await p.waitForTimeout(1500);
  out.mv0 = await mvCats(); const top = Object.keys(out.mv0).sort((a, c) => out.mv0[c] - out.mv0[a])[0];
  await tick('m:' + top, false); await p.waitForTimeout(900); out.mv1 = await mvCats();
  if (!out.mv0[top] || out.mv1[top]) fail.push('a kind of border change is not taken off: ' + top);
  if (Object.keys(out.mv0).filter((k) => k !== top).some((k) => out.mv1[k] !== out.mv0[k])) fail.push('other kinds of border change were touched');
  await tick('m:' + top, true); await p.waitForTimeout(900); out.mv2 = await mvCats(); if (out.mv2[top] !== out.mv0[top]) fail.push('a kind of border change does not come back');
  /* all off, all on */
  await p.evaluate(() => document.querySelector('#tr2Body [data-none="m:"]').click()); await p.waitForTimeout(900); out.mvNone = await mvCats(); if (Object.keys(out.mvNone).length) fail.push('all off leaves border changes');
  await p.evaluate(() => document.querySelector('#tr2Body [data-all="m:"]').click()); await p.waitForTimeout(900); out.mvAll = await mvCats(); if (JSON.stringify(out.mvAll) !== JSON.stringify(out.mv0)) fail.push('all on does not restore');
  /* kinds of movement and figures: dots, earlier routes and what is under way */
  const accts = () => p.evaluate(() => { const ids = (l) => { const f = wi.map.getFilter(l); return f[2][1]; }; return { dots: ids('wi-dots').length, past: ids('wi-past').length, dotIds: ids('wi-dots') }; });
  out.a0 = await accts();
  const kinds = await p.evaluate(() => { const o = {}; wi.EV.forEach((e) => { if (e.y[0] <= wi.S.year) { const k = document.querySelector('#tr2Body input[data-g="k:conquest"]') && 1; } }); return [...document.querySelectorAll('#tr2Body input[data-g^="k:"]')].map((c) => c.dataset.g); });
  await tick('k:conquest', false); await p.waitForTimeout(700); out.a1 = await accts(); if (!(out.a1.dots < out.a0.dots)) fail.push('conquests not taken off the dots');
  await p.evaluate(() => document.querySelector('#tr2Body [data-none="k:"]').click()); await p.waitForTimeout(700); out.a2 = await accts(); if (out.a2.dots !== 0 || out.a2.past !== 0) fail.push('all kinds off leaves accounts: ' + out.a2.dots + ' ' + out.a2.past);
  out.heads = await p.evaluate(() => { wi.seekAll(1700); return ['wi-head', 'wi-cur', 'wi-band', 'wi-tag'].map((s) => { const d = wi.map.getSource(s)._data; return ((d && d.features) || (d && d.geojson && d.geojson.features) || []).length; }); });
  await p.evaluate(() => document.querySelector('#tr2Body [data-all="k:"]').click()); await p.waitForTimeout(700); out.a3 = await accts(); if (out.a3.dots !== out.a0.dots) fail.push('all kinds on does not restore');
  await tick('f:pikeman', false); await p.waitForTimeout(700); out.a4 = await accts(); if (!(out.a4.dots < out.a0.dots)) fail.push('a figure row does not take its accounts off'); await tick('f:pikeman', true);
  /* pins and cities */
  await p.waitForTimeout(600);
  const ctN = () => p.evaluate(() => wi.map.querySourceFeatures('wi-ct').length);
  out.ct0 = await ctN(); await p.evaluate(() => document.querySelector('#tr2Body [data-none="c"]').click()); await p.waitForTimeout(900); out.ct1 = await ctN(); if (!out.ct0 || out.ct1) fail.push('cities not taken off: ' + out.ct0 + ' ' + out.ct1);
  await p.evaluate(() => document.querySelector('#tr2Body [data-all="c"]').click()); await p.waitForTimeout(900); out.ct2 = await ctN(); if (!out.ct2) fail.push('cities do not come back');
  /* the first part of the key stays in step with the switches under On the map */
  out.sync = await p.evaluate(() => { const row = document.querySelector('#tr2Body input[data-l="bt"]'), sw = document.querySelector('#tr2Body input[data-c="bt"]'); row.click(); const a = [wi.S.bt, sw.checked, wi.map.getLayoutProperty('wi-bt', 'visibility')]; sw.click(); return a.concat([wi.S.bt, row.checked, wi.map.getLayoutProperty('wi-bt', 'visibility')]); });
  if (JSON.stringify(out.sync) !== JSON.stringify([false, false, 'none', true, true, 'visible'])) fail.push('key row and switch out of step');
  out.multi = await p.evaluate(() => { const row = document.querySelector('#tr2Body input[data-l="tBand,tLine,tFig,tTag"]'); row.click(); const a = [wi.S.tBand, wi.S.tLine, wi.map.getLayoutProperty('wi-band', 'visibility')]; row.click(); return a.concat([wi.S.tBand, wi.map.getLayoutProperty('wi-band', 'visibility')]); });
  if (JSON.stringify(out.multi) !== JSON.stringify([false, false, 'none', true, 'visible'])) fail.push('the invasion row does not switch its parts');
  await p.screenshot({ path: 'tests/r111_key.png' });
  /* 2. pictures whole at both widths */
  const pic = async () => { await p.waitForTimeout(1500); return p.evaluate(() => { const im = document.querySelector('#detBody figure img'), d = document.querySelector('#det'); if (!im) return null; const r = im.getBoundingClientRect(), fit = getComputedStyle(im).objectFit; return { w: Math.round(r.width), h: Math.round(r.height), ratio: +(r.width / r.height).toFixed(3), nat: +(im.naturalWidth / im.naturalHeight).toFixed(3), fit, boxH: d.clientHeight, boxW: d.clientWidth, src: im.getAttribute('src') }; }); };
  for (const shape of ['tall', 'wide']) {
    tall = shape === 'tall'; await p.evaluate((id) => { if (document.body.classList.contains('det-wide')) document.querySelector('#detWide').click(); wi.openNode(id); }, shape === 'tall' ? 'napoleon' : 'ww1');
    const a = await pic(); await p.screenshot({ path: 'tests/r111_pic_' + shape + '.png' }); await p.evaluate(() => document.querySelector('#detWide').click()); const w = await pic(); await p.screenshot({ path: 'tests/r111_pic_' + shape + '_wide.png' });
    out['pic_' + shape] = [a, w];
    [a, w].forEach((x, i) => { if (!x) return fail.push('no picture ' + shape); if (Math.abs(x.ratio - x.nat) > 0.04) fail.push('picture cut or stretched: ' + shape + (i ? ' widened' : '')); if (x.h > x.boxH) fail.push('picture taller than its box: ' + shape); if (x.w > x.boxW) fail.push('picture wider than its box'); });
    if (w && !/960px/.test(w.src)) fail.push('the widened box does not ask for the larger copy');
  }
  await p.evaluate(() => { document.querySelector('#detWide').click(); document.querySelector('#detStop').click(); }); await p.waitForTimeout(800);
  /* 3. the timeline: wheel and drag up and down reach rows out of sight; with nothing out of sight the wheel slides through time */
  await p.evaluate(() => { wi.goYear(1500); }); await p.waitForTimeout(600);
  const tl = () => p.evaluate(() => { const sc = document.querySelector('#tlScroll'), ev = document.querySelector('#tlTrack .sec[data-s="ev"]'); return { left: Math.round(sc.scrollLeft), top: Math.round(sc.scrollTop), ev: Math.round(ev.scrollTop), room: ev.scrollHeight - ev.clientHeight, y: wi.S.year }; });
  const evBox = async () => (await p.$('#tlTrack .sec[data-s="ev"]')).boundingBox();
  let bx = await evBox(); out.w0 = await tl(); await p.mouse.move(700, bx.y + bx.height / 2); await p.mouse.wheel(0, 240); await p.waitForTimeout(300); out.w1 = await tl();
  if (out.w0.room <= 1 && !(out.w1.left > out.w0.left)) fail.push('with nothing out of sight the wheel no longer slides through time');
  await p.evaluate(() => document.querySelector('#mMajor').click()); await p.waitForTimeout(1500);
  bx = await evBox(); out.m0 = await tl(); await p.mouse.move(700, bx.y + bx.height / 2); await p.mouse.wheel(0, 120); await p.waitForTimeout(300); out.m1 = await tl();
  if (!(out.m0.room > 1) || !(out.m1.ev > out.m0.ev) || out.m1.left !== out.m0.left) fail.push('the wheel does not scroll rows out of sight');
  await p.keyboard.down('Shift'); await p.mouse.wheel(0, 200); await p.keyboard.up('Shift'); await p.waitForTimeout(300); out.m2 = await tl(); if (!(out.m2.left > out.m1.left) || out.m2.ev !== out.m1.ev) fail.push('Shift and the wheel does not slide through time');
  await p.evaluate(() => { document.querySelector('#tlTrack .sec[data-s="ev"]').scrollTop = 0; }); out.d0 = await tl();
  await p.mouse.move(700, bx.y + bx.height - 8); await p.mouse.down(); await p.mouse.move(703, bx.y + bx.height - 30, { steps: 4 }); await p.mouse.move(712, bx.y + 6, { steps: 6 }); await p.mouse.up(); await p.waitForTimeout(300); out.d1 = await tl();
  if (!(out.d1.ev > out.d0.ev + 20) || out.d1.left !== out.d0.left) fail.push('an up-and-down drag does not scroll the rows, or slides sideways');
  await p.mouse.move(700, bx.y + 20); await p.mouse.down(); await p.mouse.move(640, bx.y + 24, { steps: 6 }); await p.mouse.up(); await p.waitForTimeout(300); out.d2 = await tl(); if (!(out.d2.left > out.d1.left) || out.d2.ev !== out.d1.ev) fail.push('a sideways drag does not slide through time alone');
  await p.evaluate(() => document.querySelector('#mAll').click()); await p.waitForTimeout(1200);
  /* 4. About and Method */
  out.about = await p.evaluate(() => { document.querySelector('#aboutBtn').click(); const a = document.querySelector('#about'), t = a.textContent; return { gone: !/it says three things in order/.test(t) && !/Invasions are the thread because/.test(t), snd: a.querySelectorAll('.sndl li').length, n: Object.keys(WI.snd).length, first: a.querySelector('.sndl li').textContent.slice(0, 80), stale: /Everything this led to|start switched off|not written by hand/.test(t + document.querySelector('#method').textContent) }; });
  if (!out.about.gone) fail.push('the removed sentences are still in About'); if (out.about.snd !== out.about.n || !out.about.n) fail.push('the list of recordings is short'); if (out.about.stale) fail.push('stale words left in About or Method');
  await p.screenshot({ path: 'tests/r111_about.png' });
  out.sndGo = await p.evaluate(() => { document.querySelector('#about .sndgo').click(); return [document.querySelector('#about').classList.contains('open'), document.querySelector('#det').classList.contains('open'), document.querySelector('#detBody h3').textContent]; });
  if (out.sndGo[0] || !out.sndGo[1]) fail.push('a name in the list of recordings does not open its entry');
  console.log(JSON.stringify(out, null, 1)); console.log(errs.length ? errs.join('\n') : 'no page errors'); console.log(fail.length ? 'FAIL: ' + fail.join(' | ') : 'ALL PASS');
  await b.close();
})();
