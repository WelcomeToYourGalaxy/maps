const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } });
  const errs = []; p.on('pageerror', e => errs.push('PAGEERR ' + String(e).slice(0, 300))); p.on('console', m => { if (m.type()==='error' && !/Failed to load resource/.test(m.text())) errs.push(m.text().slice(0,200)); });
  await p.route('**/forts_undated.json', r => r.fulfill({ path: '/home/claude/welcometoyourgalaxy/maps/who-invaded-whom-src/forts_undated.json', contentType: 'application/json' }));
  await p.goto('http://localhost:8765/who_invaded_whom.html', { waitUntil: 'load' });
  await p.waitForFunction(() => window.wi && document.querySelector('#tlPlay'), null, { timeout: 120000 }).catch(e => errs.push('never ready'));
  await p.waitForTimeout(4000);
  console.log('errors after load', errs);
  if (!errs.some(e => /never ready|PAGEERR/.test(e))) {
    await p.evaluate(() => document.querySelector('#goFree').click());
    await p.waitForTimeout(1500);
    const r = await p.evaluate(async () => {
      const out = {}; const w = window.wi, map = window.wiMap; const sl = (ms) => new Promise(r => setTimeout(r, ms));
      // early slide: nothing dated should be drawn
      w.goYear(-60000); map.jumpTo({ center: [10, 48], zoom: 4.2 }); await sl(9000);
      const cnt = (ls) => { const o = {}; ls.forEach(l => { if (map.getLayer(l)) o[l] = map.queryRenderedFeatures({ layers: [l] }).length; else o[l] = 'no layer'; }); return o; };
      out.early = cnt(['wi-fort', 'wi-rec', 'wi-bt', 'wi-pi', 'wi-cl', 'wi-pg']); out.fortlab = (document.querySelector('#fortlab') || {}).textContent;
      w.goYear(1200); await sl(4000); out.y1200 = cnt(['wi-fort', 'wi-rec', 'wi-bt']);
      w.goYear(1960); await sl(4000); out.y1960 = cnt(['wi-fort', 'wi-rec', 'wi-bt']);
      w.goYear(-900); map.jumpTo({ center: [9, 40], zoom: 5 }); await sl(4000); out.sardinia900bce = cnt(['wi-fort']);
      // boxes
      const open = (id) => { w.openNode(id); return document.querySelector('#detBody').innerText; };
      const t1 = open('g_greek_thought'); out.pg = { connected: /Everything on the Map Connected/.test(t1), kind: t1.split('\n')[0], now: (t1.match(/Around You Today\n?([\s\S]{0,90})/i) || [])[1], drawBtn: !!document.querySelector('#showln') };
      await sl(500);
      const co = Object.values(w.N).find(n => n.c && n.c.iso === 'VNM'); const t2 = open(co.id); out.vnm = { play: (document.querySelector('#playco') || {}).textContent };
      const co2 = Object.values(w.N).find(n => n.c && n.c.iso === 'KEN'); const t3 = open(co2.id); out.ken = { play: (document.querySelector('#playco') || {}).textContent, paras: document.querySelectorAll('#detBody .seq p').length, hasHist: /Mau Mau/.test(t3) };
      document.querySelector('#playco').click(); await sl(3000);
      out.kenPlay = { dock: document.querySelector('#dock').innerText.slice(0, 260), detOpen: document.querySelector('#det').classList.contains('open'), q: w.S.queue && w.S.queue.length, types: w.S.queue && w.S.queue.map(x => x.type === 'stop' ? 'S' : 'E').join('') };
      w.step(1); await sl(1500); out.kenStep = document.querySelector('#dock').innerText.slice(0, 200);
      w.pause();
      out.tl = [...document.querySelectorAll('.pgl span')].map(e => e.textContent + '@' + Math.round(e.getBoundingClientRect().top - document.querySelector('#tlTrack').getBoundingClientRect().top));
      out.tabs = [...document.querySelectorAll('#keyBody [data-tab]')].map(b => b.textContent).join('|');
      out.cos = w.EV.map(e => e.cos.length).reduce((a, b) => a + b, 0);
      return out;
    });
    console.log(JSON.stringify(r, null, 1));
    await p.evaluate(() => { document.querySelector('#detX').click(); window.wi.setMode('all'); window.wi.goYear(1850); window.wiMap.jumpTo({ center: [10, 30], zoom: 1.4 }); });
    await p.waitForTimeout(5000);
    await p.screenshot({ path: 'shot_tl.png', clip: { x: 0, y: 560, width: 1400, height: 290 } });
    await p.screenshot({ path: 'shot_all.png' });
  }
  console.log('errors end', errs.slice(0, 8));
  await b.close();
})();
