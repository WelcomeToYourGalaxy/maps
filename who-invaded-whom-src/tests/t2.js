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
  await p.evaluate(() => document.querySelector('#goFree').click());
  const r = await p.evaluate(async () => {
    const w = window.wi, ids = Object.keys(w.N), pick = [], bad = [];
    const by = {}; ids.forEach(id => { const n = w.N[id], t = n.c ? 'co' : n.type; (by[t] = by[t] || []).push(id); });
    Object.keys(by).forEach(t => { const a = by[t]; const lim = (t === 'bt' || t === 'rc') ? 60 : t === 'st' ? 150 : 1e9; const stp = Math.max(1, Math.floor(a.length / lim)); for (let i = 0; i < a.length; i += stp) pick.push(a[i]); });
    let n = 0; for (const id of pick) { try { w.openNode(id); n++; } catch (e) { bad.push(id + ': ' + String(e).slice(0, 120)); } if (n % 40 === 0) await new Promise(r => setTimeout(r, 30)); }
    // every country's playback list builds
    let plays = 0, stops = 0; by.co.forEach(id => { try { w.openNode(id); const btn = document.querySelector('#playco'); if (btn) plays++; } catch (e) { bad.push('co ' + id + String(e).slice(0, 100)); } });
    w.pause();
    return { opened: n, of: pick.length, types: Object.keys(by).map(t => t + ':' + by[t].length).join(' '), bad: bad.slice(0, 10), plays };
  });
  console.log(JSON.stringify(r)); console.log('errors', errs.slice(0, 6));
  await p.evaluate(() => { document.querySelector('#detX').click(); window.wi.setMode('all'); window.wi.goYear(1850); });
  await p.waitForTimeout(4000);
  await p.screenshot({ path: 'shot_tl.png', clip: { x: 0, y: 560, width: 1400, height: 290 } });
  await p.evaluate(() => document.querySelector('#tlWars').click()); await p.waitForTimeout(1500);
  await p.screenshot({ path: 'shot_tl2.png', clip: { x: 0, y: 380, width: 1400, height: 470 } });
  await b.close();
})();
