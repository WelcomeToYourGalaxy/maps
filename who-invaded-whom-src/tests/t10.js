/* round thirty-two: even-pace hover box; hide-timeline button on the left and clear of an open box; one list of gains and losses with how/why;
   pause stops a major event mid-bar; play-from-start returns to the whole world; a long migration does not drag the clock past the next account; mvWhy coverage */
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
  await p.evaluate(() => document.querySelector('#goFree').click()); await p.waitForTimeout(800);
  const out = {};
  await p.hover('#tlEven'); await p.waitForTimeout(300);
  out.evenTip = await p.evaluate(() => { const t = document.querySelector('#ttip'), r = t.getBoundingClientRect(); return { shown: getComputedStyle(t).display !== 'none', text: t.innerText.slice(0, 60), onScreen: r.top >= 0 && r.bottom <= innerHeight && r.right <= innerWidth }; });
  await p.mouse.move(700, 200); await p.waitForTimeout(200);
  out.tipGone = await p.evaluate(() => getComputedStyle(document.querySelector('#ttip')).display === 'none');
  // open a state box, then check the hide button is reachable and works with the box still open
  const id = await p.evaluate(() => Object.keys(window.wi.N).find((i) => window.wi.N[i].type === 'st' && window.wi.N[i].n === 'Parthian Empire'));
  await p.evaluate((i) => window.wi.openNode(i), id); await p.waitForTimeout(1500);
  out.minBtn = await p.evaluate(() => { const m = document.querySelector('#tlMin').getBoundingClientRect(), s = document.querySelector('#tlStart').getBoundingClientRect(), top = document.elementFromPoint(m.left + m.width / 2, m.top + m.height / 2); return { leftOfStart: m.right <= s.left + 1, hit: top && top.id }; });
  await p.click('#tlMin'); await p.waitForTimeout(400);
  out.afterHide = await p.evaluate(() => ({ tlMin: document.querySelector('#tl').classList.contains('min'), boxOpen: document.querySelector('#det').classList.contains('open') }));
  await p.click('#tlMin'); await p.waitForTimeout(300);
  out.list = await p.evaluate(() => { const t = document.querySelector('#det').innerText, rows = [...document.querySelectorAll('.mvall .mvl')], ys = rows.map((r) => window.wi.MV[+r.dataset.m][0]); return { oldHeads: /Land It Gained|Land It Lost/i.test(t), rows: rows.length, inOrder: ys.every((y, i) => !i || ys[i - 1] <= y), first3: rows.slice(0, 3).map((r) => r.innerText.replace(/\s+/g, ' ').slice(0, 230)) }; });
  out.why = await p.evaluate(() => { const c = {}; for (let i = 0; i < window.wi.MV.length; i++) { const k = window.wi.mvWhy(i).k; c[k] = (c[k] || 0) + 1; } return c; });
  await p.evaluate(() => document.querySelector('#detX').click());
  // play from the start after zooming in close
  await p.evaluate(() => { window.wi.setMode('all'); window.wi.map.jumpTo({ center: [45, 33], zoom: 6.5 }); }); await p.waitForTimeout(600);
  await p.click('#tlStart'); await p.waitForTimeout(2600);
  out.startZoom = await p.evaluate(() => ({ zoom: +window.wi.map.getZoom().toFixed(2), playing: window.wi.S.playing, year: window.wi.S.year }));
  await p.evaluate(() => window.wi.pause());
  // major mode: pause mid-bar
  await p.evaluate(() => { document.querySelector('#mMajor').click(); document.querySelector('#tlStart').click(); });   /* round 110: the mode button keeps the year, so the run is sent to its start by the start button */ await p.waitForTimeout(2500);
  const el1 = await p.evaluate(() => window.wi.A.el); await p.click('#tlPlay'); await p.waitForTimeout(200);
  const el2 = await p.evaluate(() => window.wi.A.el); await p.waitForTimeout(1500);
  const el3 = await p.evaluate(() => ({ el: window.wi.A.el, done: window.wi.A.done, dur: window.wi.A.dur, playing: window.wi.S.playing }));
  out.pause = { movedBefore: el1 > 0, frozen: el3.el === el2, midBar: !el3.done && el3.el < el3.dur, playing: el3.playing };
  await p.click('#tlPlay'); await p.waitForTimeout(800);
  out.resume = await p.evaluate((e) => window.wi.A.el > e, el2);
  // the run through the long migrations: the year must never pass the start of the account after next by more than a little
  await p.evaluate(() => { document.querySelector('#tlSpeed').value = '32'; document.querySelector('#tlSpeed').dispatchEvent(new Event('change')); });
  const seq = []; let last = null; const t0 = Date.now();
  while (Date.now() - t0 < 70000) { const s = await p.evaluate(() => ({ id: window.wi.A.ev && window.wi.A.ev.id, y: window.wi.S.year, cap: window.wi.A.cap })); if (!last || s.id !== last.id) { seq.push({ id: s.id, y0: s.y, cap: s.cap, max: s.y }); } seq[seq.length - 1].max = Math.max(seq[seq.length - 1].max, s.y); last = s; if (seq.length > 8) break; await p.waitForTimeout(120); }
  out.seq = seq.map((s) => s.id + ' start ' + s.y0 + ' max ' + s.max + (s.cap != null ? ' (held at ' + s.cap + ')' : ''));
  out.dock = await p.evaluate(() => document.querySelector('#dock').innerText.replace(/\s+/g, ' ').slice(0, 160));
  console.log(JSON.stringify(out, null, 1)); console.log('errors', errs.slice(0, 6));
  await p.evaluate(() => window.wi.pause());
  await p.evaluate((i) => window.wi.openNode(i), id); await p.waitForTimeout(2500); await p.evaluate(() => { const h = [...document.querySelectorAll('.hp-h')].find((x) => /Land Gained/.test(x.textContent)); if (h) h.scrollIntoView(); }); await p.waitForTimeout(500); await p.screenshot({ path: 'shot_st.png' });
  await b.close();
})();
