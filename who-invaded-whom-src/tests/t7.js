const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } });
  const errs = []; p.on('pageerror', e => errs.push('PAGEERR ' + String(e).slice(0, 300)));
  await p.route(/wikipedia\.org|wikimedia\.org/, r => r.abort());
  await p.goto('http://localhost:8765/who_invaded_whom.html', { waitUntil: 'load' });
  await p.waitForFunction(() => window.wi && document.querySelector('#tlPlay'), null, { timeout: 120000 }).catch(() => errs.push('never ready'));
  await p.waitForTimeout(2500);
  if (!errs.length) {
    const r = await p.evaluate(async () => { document.querySelector('#goFree').click(); const w = window.wi; w.openNode('iran_war_2026'); await new Promise(r => setTimeout(r, 9000)); const t = document.querySelector('#detBody').innerText; const e = w.N.iran_war_2026;
      return { kind: t.split('\n')[0], cos: e.cos.map(id => w.N[id].title).join(', '), links: (w.INN[e.id] || []).filter(l => w.N[l.from].type === 'ev').map(l => l.from), tracks: e.tracks.length, dock: document.querySelector('#dock').innerText.slice(0, 200), n: w.EV.length, co: Object.keys(window.WI.coText).length, last: w.EV[w.EV.length - 1].id }; });
    console.log(JSON.stringify(r, null, 1));
    await p.screenshot({ path: 'shot_iran.png' });
  }
  console.log('errors', errs); await b.close();
})();
