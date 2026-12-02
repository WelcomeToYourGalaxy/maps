/* round fifty-nine: even band widths, titles under figures, falling states, outposts as marks, growth from the frontier, box buttons,
   stepping while paused, the Under way list pulled up while playing, switches for each part */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error' && !/wikipedia|wikimedia|ERR_FAILED|429|Failed to load resource/.test(m.text())) errs.push(m.text()); });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900); const out = {};
  const watch = async (id, ms, shot) => { await p.evaluate((id) => { wi.pause(); wi.openNode(id); }, id); await p.waitForTimeout(700); await p.click('#replay').catch(() => {}); await p.waitForTimeout(ms); await p.evaluate(() => wi.pause()); if (shot) await p.screenshot({ path: '/tmp/t18_' + shot + '.png' }); };
  // Beringia: band width along the route, in screen pixels at several points
  await watch('out_of_africa', 9000, 'beringia');
  out.tag = await p.evaluate(() => wi.map.querySourceFeatures('wi-tag').map((f) => f.properties.t));
  // Bronze Age collapse: ruin marks and falling states
  await watch('bronze_collapse', 9000, 'bronze');
  out.fall = await p.evaluate(() => ({ polys: wi.map.querySourceFeatures('wi-fall').length, pts: wi.map.querySourceFeatures('wi-fall-pt').map((f) => f.properties.t), band: wi.map.querySourceFeatures('wi-band').length }));
  // outposts in 1850
  await p.evaluate(() => { wi.pause(); document.querySelector('#detStop').click(); wi.setMode('all'); wi.goYear(1850); wi.map.jumpTo({ center: [-100, 40], zoom: 3.4 }); }); await p.waitForTimeout(4000);
  out.out = await p.evaluate(() => wi.map.querySourceFeatures('wi-out').length); await p.screenshot({ path: '/tmp/t18_us.png' });
  // growth from the frontier around 1918-1920 in Russia
  await p.evaluate(() => { wi.goYear(1916); wi.map.jumpTo({ center: [70, 55], zoom: 2.3 }); }); await p.waitForTimeout(1500);
  await p.evaluate(() => wi.play()); await p.waitForTimeout(5000); await p.evaluate(() => wi.pause()); out.y = await p.evaluate(() => wi.S.year); await p.screenshot({ path: '/tmp/t18_ru.png' });
  // feed pulled up while playing
  await p.evaluate(() => { wi.goYear(1500); wi.play(); }); await p.waitForTimeout(1500);
  out.feedState = await p.evaluate(() => [document.querySelector('#feed').className, !!wi.A.ev, wi.S.mode, document.body.className, document.querySelector('#rcol') && getComputedStyle(document.querySelector('#rcol')).display]);
  const at = () => p.evaluate(() => { const r = document.querySelector('#feed .fmin').getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; });
  let xy = await at(); await p.mouse.click(xy[0], xy[1]);
  await p.waitForTimeout(2500); out.feedMin = await p.evaluate(() => [document.querySelector('#feed').classList.contains('min'), wi.S.playing]);
  xy = await at(); await p.mouse.click(xy[0], xy[1]);
  await p.waitForTimeout(800); out.feedDown = await p.evaluate(() => document.querySelector('#feed').classList.contains('min')); await p.evaluate(() => wi.pause());
  // stepping in major mode while paused stays paused
  await p.evaluate(() => { wi.setMode('major'); wi.pause(); }); await p.waitForTimeout(500);
  await p.click('#tlPrev'); await p.waitForTimeout(1500); out.stepPaused = await p.evaluate(() => [wi.S.playing, wi.A.run, Math.round(wi.A.el)]);
  // box: close only, close and stop, pull up
  await p.evaluate(() => { wi.setMode('all'); wi.openNode('roman_expansion'); }); await p.waitForTimeout(600); await p.click('#replay').catch(() => {}); await p.waitForTimeout(1500);
  await p.click('#detMin'); await p.waitForTimeout(300); out.min = await p.evaluate(() => [document.querySelector('#det').classList.contains('min'), document.querySelector('#det').getBoundingClientRect().height]);
  await p.screenshot({ path: '/tmp/t18_min.png' });
  await p.click('#detX'); await p.waitForTimeout(800); out.closeOnly = await p.evaluate(() => [document.querySelector('#det').classList.contains('open'), !!wi.A.ev, wi.S.playing || wi.A.run]);
  // switches
  out.tog = await p.evaluate(() => { const c = document.querySelector('[data-c="tBand"]'); c.checked = false; c.dispatchEvent(new Event('change')); const v = wi.map.getLayoutProperty('wi-band', 'visibility'); c.checked = true; c.dispatchEvent(new Event('change')); return [v, wi.map.getLayoutProperty('wi-band', 'visibility'), document.querySelectorAll('[data-c^="t"]').length]; });
  console.log(JSON.stringify(out, null, 1)); console.log('errors', errs); await b.close();
})();
