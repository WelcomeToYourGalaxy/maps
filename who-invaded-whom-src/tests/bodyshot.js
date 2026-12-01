/* pictures of movements drawn as bodies, for checking by eye */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } }); const errs = [];
  p.on('pageerror', (e) => errs.push(String(e)));
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(900);
  for (const [id, f, c, z] of [['bantu_expansion', 0.85, [22, -5], 3.1], ['mongol_west', 0.6, [40, 52], 3.3], ['out_of_africa', 0.35, [70, 25], 2.4], ['neolithic_farmers', 0.7, [15, 45], 3.4]]) {
    await p.evaluate((id) => { wi.pause(); wi.openNode(id); }, id); await p.waitForTimeout(900); await p.click('#replay');
    await p.waitForTimeout(700); await p.evaluate((f) => { wi.A.el = wi.A.dur * f; }, f); await p.waitForTimeout(2200); await p.evaluate(() => wi.pause());
    await p.evaluate(() => { document.querySelector('#det').classList.remove('open'); document.body.classList.remove('det-open'); document.querySelector('#dock').classList.add('min'); });
    await p.evaluate(([c, z]) => wi.map.jumpTo({ center: c, zoom: z }), [c, z]); await p.waitForTimeout(2500);
    await p.screenshot({ path: '/tmp/body_' + id + '.png' });
  }
  console.log('errors', JSON.stringify(errs.slice(0, 5))); await b.close();
})();
