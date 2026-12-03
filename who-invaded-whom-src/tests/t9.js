/* round twenty-nine: state boxes. Written histories show; unwritten ones show the Wikipedia opening and a summary with no list of km² figures; every state's box and playback list builds. */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } });
  const errs = []; p.on('pageerror', e => errs.push('PAGEERR ' + String(e).slice(0, 300)));
  await p.route('**/forts_undated.json', r => r.fulfill({ path: '/home/claude/welcometoyourgalaxy/maps/who-invaded-whom-src/forts_undated.json', contentType: 'application/json' }));
  await p.route(/wikimedia\.org/, r => r.abort());
  await p.route(/wikipedia\.org/, r => r.fulfill({ contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify({ title: 'Test title', type: 'standard', extract: 'TESTLEAD This is the opening paragraph of the article, long enough to be shown in the box as the quoted opening for the state.' }) }));
  await p.goto('http://localhost:8765/who_invaded_whom.html', { waitUntil: 'load' });
  await p.waitForFunction(() => window.wi && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000);
  await p.evaluate(() => document.querySelector('#goFree').click());
  const find = (name) => p.evaluate((nm) => Object.keys(window.wi.N).find((id) => window.wi.N[id].type === 'st' && window.wi.N[id].n === nm), name);
  const out = {};
  for (const nm of ['Parthian Empire', 'British Colonial Empire', 'Indus Valley Civilization', 'Teotihuacan']) {
    const id = await find(nm); await p.evaluate((i) => window.wi.openNode(i), id); await p.waitForTimeout(1800);
    const t = await p.evaluate(() => document.querySelector('#det').innerText);
    out[nm] = { written: /written for this map from general knowledge/.test(t), lead: /TESTLEAD/.test(t), km2list: /it (took|lost) about [\d,]+ km/.test(t), sample: t.replace(/\s+/g, ' ').slice(0, 420) };
  }
  const all = await p.evaluate(async () => { const w = window.wi; let n = 0, plays = 0, kmStops = 0; const bad = []; for (const id of Object.keys(w.N)) { const s = w.N[id]; if (s.type !== 'st') continue; try { w.openNode(id); n++; const btn = document.querySelector('#playst'); if (btn) plays++; if (s._pl) s._pl.items.forEach((it) => { if (it.type === 'stop' && /km²/.test(it.s)) kmStops++; if (it.type === 'stop' && !it.s) bad.push('empty stop ' + s.n); }); } catch (e) { bad.push(s.n + ': ' + String(e).slice(0, 120)); } if (n % 50 === 0) await new Promise((r) => setTimeout(r, 20)); } w.pause(); const pe = Object.keys(w.N).find((id) => w.N[id].n === 'Parthian Empire' && w.N[id].type === 'st'); return { n, plays, kmStops, bad: bad.slice(0, 8), stop: w.N[pe]._pl.items.filter((i) => i.type === 'stop').map((i) => i.s) }; });
  console.log(JSON.stringify(out, null, 1)); console.log(JSON.stringify(all, null, 1)); console.log('errors', errs.slice(0, 6));
  const id = await find('Parthian Empire'); await p.evaluate((i) => window.wi.openNode(i), id); await p.waitForTimeout(2500); await p.screenshot({ path: 'shot_st.png' });
  await b.close();
})();
