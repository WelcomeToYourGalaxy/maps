/* Round one hundred and two: the wars button expands the timeline in both modes (in "Major events, one by one" the wars sit under the major
   strip), and the top edge of the timeline can be dragged to any height, is remembered, and a double-click fits it to its rows again. */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 780 } });
  const errs = []; p.on('pageerror', (e) => errs.push('PAGEERR ' + String(e).slice(0, 300)));
  await p.route('**/forts_undated.json', (r) => r.fulfill({ path: '/home/claude/welcometoyourgalaxy/maps/who-invaded-whom-src/forts_undated.json', contentType: 'application/json' }));
  await p.route(/wikipedia\.org|wikimedia\.org/, (r) => r.abort());
  const load = async (btn) => { await p.goto('http://localhost:8765/who_invaded_whom.html', { waitUntil: 'load' }); await p.waitForFunction(() => window.wi && document.querySelector('#tlPlay'), null, { timeout: 120000 }); await p.waitForTimeout(3000); await p.evaluate((s) => document.querySelector(s).click(), btn); await p.waitForTimeout(2500); };
  const h = () => p.evaluate(() => Math.round(document.querySelector('#tlScroll').getBoundingClientRect().height));
  const drag = async (dy) => { const g = await (await p.$('#tlGrip')).boundingBox(); await p.mouse.move(g.x + g.width / 2, g.y + 6); await p.mouse.down(); await p.mouse.move(g.x + g.width / 2, g.y + 6 + dy, { steps: 8 }); await p.mouse.up(); await p.waitForTimeout(300); };
  const out = {}, fail = [];
  await load('#goMajor');
  out.major = await h(); await p.click('#tlWars'); await p.waitForTimeout(500); out.majorWars = await h();
  out.wlanes = await p.evaluate(() => (document.querySelector('.sec[data-s="wr"]').classList.contains('named') ? getComputedStyle(document.querySelector('.sec[data-s="wr"]')).display : 'none'));
  if (!(out.majorWars > out.major + 100) || out.wlanes !== 'block') fail.push('wars do not expand in major mode');
  await p.screenshot({ path: 'tests/r102_major_wars.png' });
  await p.click('#tlWars'); await p.waitForTimeout(400); out.majorBack = await h(); if (out.majorBack !== out.major) fail.push('wars do not fold back in major mode');
  await p.evaluate(() => document.querySelector('#mAll').click()); await p.waitForTimeout(1500); await p.evaluate(() => wi.pause());
  out.all = await h(); await p.click('#tlWars'); await p.waitForTimeout(500); out.allWars = await h(); if (!(out.allWars > out.all + 100)) fail.push('wars do not expand in all mode');
  await drag(-120); out.dragUp = await h(); await drag(260); out.dragDown = await h();
  if (!(out.dragDown < out.dragUp - 150)) fail.push('drag does not resize');
  out.scrollY = await p.evaluate(() => getComputedStyle(document.querySelector('#tlScroll')).overflowY); if (out.scrollY !== 'auto') fail.push('short timeline does not scroll');
  out.stored = await p.evaluate(() => localStorage.getItem('wiTlH'));
  await load('#goFree'); out.afterReload = await h(); if (Math.abs(out.afterReload - out.dragDown) > 3) fail.push('height not remembered');
  const g = await (await p.$('#tlGrip')).boundingBox(); await p.mouse.dblclick(g.x + g.width / 2, g.y + 6); await p.waitForTimeout(300); out.fitted = await h();
  await drag(-1500); out.capped = await h(); if (out.capped > 780 - 140) fail.push('no height cap');
  await p.evaluate(() => localStorage.removeItem('wiTlH'));
  console.log(JSON.stringify(out)); console.log('fail', fail); console.log('errors', errs.slice(0, 6));
  await b.close();
})();
