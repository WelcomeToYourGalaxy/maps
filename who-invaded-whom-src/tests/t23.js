/* round sixty-eight: buttons of the opening box on one row, the tour's numbered and unnumbered steps, the chart of states */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const errs = [], out = {};
  for (const vp of [[1400, 850], [1280, 720], [1100, 650], [1000, 600]]) {
    const p = await b.newPage({ viewport: { width: vp[0], height: vp[1] } }); const tag = vp.join('x');
    p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error' && !/wikipedia|wikimedia|ERR_FAILED|429|Failed to load resource|CORS/.test(m.text())) errs.push(m.text()); });
    await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
    await p.waitForTimeout(2500);
    const o = out[tag] = {};
    o.goTops = await p.evaluate(() => [...new Set([...document.querySelectorAll('#intro .go button')].map((x) => Math.round(x.getBoundingClientRect().top)))].length);
    o.introScrolls = await p.evaluate(() => { const e = document.querySelector('#intro'); return e.scrollHeight > e.clientHeight + 2; });
    if (vp[0] === 1280) await p.screenshot({ path: '/tmp/t23_intro.png' });
    await p.click('#goTour'); await p.waitForTimeout(1500);
    o.tour = await p.evaluate(() => { const c = document.querySelector('#tour'), rings = [...document.querySelectorAll('.tring')].map((r) => r.textContent), nums = [...c.querySelectorAll('.tstep .tn')].map((r) => r.textContent);
      return { steps: c.querySelectorAll('.tstep').length, unnumbered: c.querySelectorAll('.tstep.nr').length, rings, numsMatchRings: JSON.stringify(rings) === JSON.stringify(nums), scrolls: c.scrollHeight > c.clientHeight + 1, ts: c.style.getPropertyValue('--ts'), boxFirst: /A box is the panel/.test(c.textContent), est: /estimate, not a record/.test(c.textContent) }; });
    await p.screenshot({ path: '/tmp/t23_tour_' + tag + '.png' });
    await p.click('#tourEnd'); await p.waitForTimeout(300);
    if (vp[0] === 1400) {
      await p.evaluate(() => { wi.pause(); wi.goYear(1500); }); await p.waitForTimeout(1500);
      await p.click('#tlChart'); await p.waitForTimeout(1500);
      o.chart = await p.evaluate(() => { const sc = document.querySelector('#hmScroll'); return { open: document.querySelector('#hm').classList.contains('open'), streams: document.querySelectorAll('#hmIn2 .hs').length, states: wi.ST.length, names: document.querySelectorAll('#hmIn2 text:not(.yt):not(.ev):not(.nowt)').length, accounts: document.querySelectorAll('#hmIn2 .evd').length, regs: [...document.querySelectorAll('#hmReg span')].map((x) => x.textContent), scrollTop: Math.round(sc.scrollTop), h: sc.scrollHeight, xscroll: sc.scrollWidth > sc.clientWidth + 1, rome117: Math.round(wi.HM.A[wi.ST.find((s) => s.n === 'Roman Empire').si][wi.HM.T.indexOf(117)] || 0), tot1900: Math.round(wi.HM.tot[wi.HM.T.indexOf(1900)]), tot2024: Math.round(wi.HM.tot[wi.HM.T.indexOf(2024)]) }; });
      await p.screenshot({ path: '/tmp/t23_chart.png' });
      await p.evaluate(() => { document.querySelector('#hmScroll').scrollTop = 600; }); await p.waitForTimeout(300); await p.screenshot({ path: '/tmp/t23_chart2.png' });
      await p.mouse.move(600, 500); await p.waitForTimeout(300); o.tip = await p.evaluate(() => document.querySelector('#ttip').textContent.slice(0, 160));
      await p.click('#hmLand'); await p.waitForTimeout(600); await p.screenshot({ path: '/tmp/t23_chart3.png' }); await p.click('#hmSt');
      await p.click('#hmIn'); await p.waitForTimeout(600); o.zoomH = await p.evaluate(() => document.querySelector('#hmScroll').scrollHeight); await p.click('#hmOut'); await p.waitForTimeout(500);
      await p.mouse.click(600, 500); await p.waitForTimeout(2500);
      o.click = await p.evaluate(() => ({ closed: !document.querySelector('#hm').classList.contains('open'), det: document.querySelector('#det').classList.contains('open'), title: (document.querySelector('#detBody h2') || {}).textContent, year: wi.S.year }));
      await p.click('#tlChart'); await p.waitForTimeout(800); await p.keyboard.press('Escape'); o.esc = await p.evaluate(() => !document.querySelector('#hm').classList.contains('open'));
    }
    await p.close();
  }
  console.log(JSON.stringify(out, null, 1)); console.log('errors', JSON.stringify(errs.slice(0, 8))); await b.close();
})();
