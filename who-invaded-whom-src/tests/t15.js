/* round fifty-one: map labels without the reason, the running note pulls up, the box widens, map buttons at the top of the box */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error' && !/wikipedia|ERR_FAILED|429/.test(m.text())) errs.push(m.text()); });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900); const out = {};
  out.labField = await p.evaluate(() => JSON.stringify(wi.map.getLayoutProperty('wi-mv-lab', 'text-field')));
  // map buttons at the top of each kind of box
  out.tops = {};
  for (const id of ['mongol_west']) { await p.evaluate((id) => wi.openNode(id), id); await p.waitForTimeout(600); out.tops[id] = await p.evaluate(() => { const h = document.querySelector('#detBody h3'); const n = h.nextElementSibling; return n && n.className + ':' + (n.textContent || '').slice(0, 40); }); }
  out.tops.country = await p.evaluate(async () => { wi.openNode(Object.keys(wi.N).find((k) => wi.N[k].c && wi.N[k].c.iso === 'FRA') || 'cFRA'); await new Promise((r) => setTimeout(r, 600)); const h = document.querySelector('#detBody h3'); const n = h && h.nextElementSibling; return n && n.className + ':' + n.textContent.slice(0, 40); });
  // widen the box
  await p.evaluate(() => wi.openNode('mongol_west')); await p.waitForTimeout(500);
  const w0 = await p.evaluate(() => document.querySelector('#det').offsetWidth); await p.click('#detWide'); await p.waitForTimeout(300);
  const w1 = await p.evaluate(() => document.querySelector('#det').offsetWidth); out.wide = [w0, w1];
  await p.screenshot({ path: '/tmp/t15_wide.png' }); await p.click('#detWide');
  // running note: pull up and let down
  await p.evaluate(() => { wi.closeDet && wi.closeDet(true); }); await p.click('#det button#replay').catch(() => {});
  await p.evaluate(() => wi.openNode('norman_conquest')); await p.waitForTimeout(500); await p.click('#replay'); await p.waitForTimeout(1500);
  const h0 = await p.evaluate(() => document.querySelector('#dock').offsetHeight); await p.click('#dock .bu'); await p.waitForTimeout(300);
  const h1 = await p.evaluate(() => [document.querySelector('#dock').offsetHeight, document.querySelector('#dock').classList.contains('min'), document.querySelector('#dock').classList.contains('on')]);
  await p.screenshot({ path: '/tmp/t15_dock.png' }); await p.click('#dock .bu'); await p.waitForTimeout(300);
  out.dock = [h0, h1, await p.evaluate(() => document.querySelector('#dock').offsetHeight)];
  console.log(JSON.stringify(out, null, 1)); console.log('errors', JSON.stringify(errs.slice(0, 6)));
  await b.close();
})();
