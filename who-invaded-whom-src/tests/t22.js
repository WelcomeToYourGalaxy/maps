/* round sixty-six: the short opening box, the guided tour, and the Why switch */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error' && !/wikipedia|wikimedia|ERR_FAILED|429|Failed to load resource|CORS/.test(m.text())) errs.push(m.text()); });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); const out = {};
  const shut = () => p.evaluate(() => { const x = document.querySelector('#detX'); if (document.querySelector('#det').classList.contains('open')) x.click(); });
  out.intro = await p.evaluate(() => { const e = document.querySelector('#intro'); return [e.querySelectorAll('p').length, e.querySelector('p').textContent, !!e.querySelector('#istat svg'), !!e.querySelector('.keys'), [...e.querySelectorAll('.go button')].map((x) => x.textContent)]; });
  await p.screenshot({ path: '/tmp/t22_intro.png' });
  await p.click('#goTour'); await p.waitForTimeout(1500);
  out.tour = await p.evaluate(() => { const c = document.querySelector('#tour'), cr = c.getBoundingClientRect(), rings = [...document.querySelectorAll('.tring')];
    const ov = rings.filter((r) => { const rr = r.getBoundingClientRect(); return !(cr.right < rr.left || cr.left > rr.right || cr.bottom < rr.top || cr.top > rr.bottom); }).map((r) => r.textContent);
    return { steps: c.querySelectorAll('.tstep').length, rings: rings.map((r) => r.textContent), ringsUnderPanel: ov, onScreen: cr.top >= 0 && cr.bottom <= innerHeight && cr.left >= 0 && cr.right <= innerWidth, scrolls: c.scrollHeight > c.clientHeight + 2, box: [Math.round(cr.left), Math.round(cr.top), Math.round(cr.width), Math.round(cr.height)] }; });
  await p.screenshot({ path: '/tmp/t22_tour.png' });
  await p.click('#tourEnd'); await p.waitForTimeout(300);
  out.tourClosed = await p.evaluate(() => !document.querySelector('#tour').classList.contains('on'));
  /* Why switch */
  await p.click('#tlWhy'); out.whyBtn = await p.evaluate(() => [document.querySelector('#tlWhy').textContent, wi.S.why]);
  const popTxt = () => p.evaluate(() => { const e = document.querySelector('.maplibregl-popup-content'); return e ? e.textContent.slice(0, 260) : null; });
  const fake = (fn) => p.evaluate((fn) => { wi.S.why = true; const m = wi.map; /* arm as a click would */ m.fire('click', { lngLat: m.getCenter(), point: { x: -50, y: -50 }, originalEvent: {} }); }, fn);
  /* a click on a territory */
  await p.evaluate(() => { wi.pause(); wi.goYear(100); wi.map.jumpTo({ center: [-4, 39.5], zoom: 4 }); }); await p.waitForTimeout(4000);
  await p.mouse.click(700, 330); await p.waitForTimeout(700); out.state = await popTxt(); out.detOpen = await p.evaluate(() => document.querySelector('#det').classList.contains('open'));
  await p.screenshot({ path: '/tmp/t22_why.png' });
  /* a border change and an account, found on screen */
  await p.evaluate(() => { wi.goYear(1220); wi.map.jumpTo({ center: [60, 40], zoom: 2.6 }); }); await p.waitForTimeout(4500);
  let pt = await p.evaluate(() => { const vis = (f) => { const q = wi.map.project(f.geometry.coordinates); return q.x > 400 && q.x < 1000 && q.y > 80 && q.y < 500; }; const f = wi.map.queryRenderedFeatures({ layers: ['wi-mv-ic'] }).filter(vis)[0]; if (!f) return null; const q = wi.map.project(f.geometry.coordinates), r = wi.map.getCanvas().getBoundingClientRect(); return [r.left + q.x, r.top + q.y]; });
  await shut(); if (pt) { await p.mouse.click(pt[0], pt[1]); await p.waitForTimeout(700); out.move = await popTxt(); }
  pt = await p.evaluate(() => { const f = wi.map.queryRenderedFeatures({ layers: ['wi-dots-ic'] }).find((f) => wi.N[f.properties.id] && wi.N[f.properties.id].type === 'ev'); if (!f) return null; const q = wi.map.project(f.geometry.coordinates), r = wi.map.getCanvas().getBoundingClientRect(); return [r.left + q.x, r.top + q.y]; });
  if (pt) { await p.mouse.click(pt[0], pt[1]); await p.waitForTimeout(700); out.account = await popTxt(); }
  pt = await p.evaluate(() => { const vis = (f) => { const q = wi.map.project(f.geometry.coordinates); return q.x > 400 && q.x < 1000 && q.y > 80 && q.y < 500; }; const f = wi.map.queryRenderedFeatures({ layers: ['wi-ct0'] }).filter(vis)[0]; if (!f) return null; const q = wi.map.project(f.geometry.coordinates), r = wi.map.getCanvas().getBoundingClientRect(); return [r.left + q.x, r.top + q.y]; });
  if (pt) { await p.mouse.click(pt[0], pt[1]); await p.waitForTimeout(700); out.city = await popTxt(); }
  out.detOpen2 = await p.evaluate(() => document.querySelector('#det').classList.contains('open'));
  /* off again: a click opens the full page */
  await p.click('#tlWhy'); await p.evaluate(() => { wi.goYear(100); wi.map.jumpTo({ center: [-4, 39.5], zoom: 4 }); }); await p.waitForTimeout(4000); await p.mouse.click(700, 330); await p.waitForTimeout(900);
  out.offOpensPage = await p.evaluate(() => document.querySelector('#det').classList.contains('open'));
  console.log(JSON.stringify(out, null, 1)); console.log('errors', JSON.stringify(errs.slice(0, 8))); await b.close();
})();
