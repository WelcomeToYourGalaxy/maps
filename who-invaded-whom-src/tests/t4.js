const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } });
  const errs = []; p.on('pageerror', e => errs.push('PAGEERR ' + String(e).slice(0, 300)));
  await p.route('**/forts_undated.json', r => r.fulfill({ path: '/home/claude/welcometoyourgalaxy/maps/who-invaded-whom-src/forts_undated.json', contentType: 'application/json' }));
  await p.route(/wikipedia\.org|wikimedia\.org/, r => r.abort());
  await p.goto('http://localhost:8765/who_invaded_whom.html', { waitUntil: 'load' });
  await p.waitForFunction(() => window.wi && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000);
  await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(1200);
  const sl = (ms) => p.waitForTimeout(ms), out = {};
  // mode buttons
  await p.evaluate(() => { document.querySelector('#mMajor').click(); document.querySelector('#tlStart').click(); }); await sl(4000);
  out.major = await p.evaluate(() => ({ proj: window.wiMap.getProjection().type, playing: window.wi.S.playing, ev: window.wi.A.ev && window.wi.A.ev.id, first: window.wi.EV[0].id, scroll: document.querySelector('#tlScroll').scrollLeft }));
  await p.evaluate(() => { document.querySelector('#mAll').click(); document.querySelector('#tlStart').click(); }); await sl(4000);
  out.all = await p.evaluate(() => ({ proj: window.wiMap.getProjection().type, playing: window.wi.S.playing, mode: window.wi.S.mode, year: window.wi.S.year, scroll: document.querySelector('#tlScroll').scrollLeft }));
  // sync at 8x from 1800: label year vs the year of the borders the map holds
  await p.evaluate(() => { const w = window.wi; w.pause(); w.goYear(1800); const sel = document.querySelector('#tlSpeed'); sel.selectedIndex = sel.options.length - 1; sel.onchange({ target: sel }); });
  await sl(2500);
  out.sync = await p.evaluate(async () => { const w = window.wi; let maxLag = 0, n = 0; const so = window.wiMap.getSource('wi-pol'); const o = so.setData.bind(so); let last = w.S.year; so.setData = (d) => { last = w.S.year; return o(d); };
    document.querySelector('#tlPlay').click(); const t0 = performance.now(), y0 = w.S.year;
    while (performance.now() - t0 < 12000) { await new Promise(r => setTimeout(r, 100)); const lab = document.querySelector('#tlYear').textContent, clock = w.H.year; maxLag = Math.max(maxLag, clock - w.S.year); n++; }
    w.pause(); return { speed: w.S.speed, from: y0, to: w.S.year, label: document.querySelector('#tlYear').textContent, maxClockAheadYears: +maxLag.toFixed(1) }; });
  // dropdowns closed
  await p.evaluate(() => window.wi.openNode('napoleon')); await sl(1500);
  out.dd = await p.evaluate(() => [...document.querySelectorAll('#detBody details.dd')].map(d => d.querySelector('summary').textContent + (d.open ? ' OPEN' : ' closed')));
  await p.evaluate(() => { window.wi.pause(); const d = [...document.querySelectorAll('#detBody details.dd')][0]; d.open = true; }); 
  out.wpClick = await p.evaluate(() => !!document.querySelector('#detBody details.dd .wp'));
  // state playthrough
  out.st = await p.evaluate(async () => { const w = window.wi; const s = w.ST.find(x => x.n === 'Ottoman Empire') || w.ST[200]; w.openNode(s.id); const btn = document.querySelector('#playst'); const lab = btn && btn.textContent; if (btn) btn.click(); await new Promise(r => setTimeout(r, 3500)); const r = { name: s.n, lab, q: w.S.queue && w.S.queue.map(x => x.type === 'stop' ? 'S' : 'E').join(''), dock: document.querySelector('#dock').innerText.slice(0, 330) }; w.pause(); let withBtn = 0, bad = []; w.ST.forEach((x, i) => { if (i % 6) return; try { w.openNode(x.id); if (document.querySelector('#playst')) withBtn++; } catch (e) { bad.push(x.n + String(e).slice(0, 80)); } }); r.sampled = Math.ceil(w.ST.length / 6); r.withBtn = withBtn; r.bad = bad.slice(0, 5); return r; });
  out.names = await p.evaluate(() => ({ tabs: [...document.querySelectorAll('#keyBody [data-tab]')].map(b => b.textContent).join('|'), tl: [...document.querySelectorAll('.pgl')].map(e => e.textContent), inv: window.wi.EV.filter(e => e.inv.length).length, co: Object.keys(window.WI.coText).length }));
  console.log(JSON.stringify(out, null, 1)); console.log('errors', errs.slice(0, 6));
  await p.evaluate(() => { const w = window.wi; const s = w.ST.find(x => x.n === 'Ottoman Empire'); w.openNode(s.id); document.querySelector('#playst').click(); }); await sl(7000);
  await p.screenshot({ path: 'shot_st.png' });
  await b.close();
})();
