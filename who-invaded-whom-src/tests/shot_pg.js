// Round one hundred and nine: opens one Progression or discovery and takes a picture of the page. node tests/shot_pg.js <id> <out.png>
// Also prints, for every id given after the picture name, whether its Around You Today and its links are on the page.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const id = process.argv[2] || 'g_insulin', out = process.argv[3] || '/tmp/pg.png', more = process.argv.slice(4);
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } });
  const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await p.route('**/forts_undated.json', r => r.fulfill({ path: __dirname + '/../forts_undated.json', contentType: 'application/json' }));
  await p.route(/wikipedia\.org|wikimedia\.org/, r => r.abort());
  await p.goto('http://localhost:8765/who_invaded_whom.html', { waitUntil: 'load' });
  await p.waitForFunction(() => window.wi && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000);
  await p.evaluate(() => document.querySelector('#goFree').click());
  for (const x of [id].concat(more)) {
    const r = await p.evaluate(x => { window.wi.openNode(x); const d = document.querySelector('#det') || document.body; const t = d.innerText;
      return { id: x, kind: (t.match(/PROGRESSIONS? AND DISCOVER\w+|Progression\w* and discover\w+/i) || [''])[0], today: /around you today/i.test(t), chars: t.length, links: d.querySelectorAll('a[data-id], [data-go], .lk').length }; }, x);
    console.log(JSON.stringify(r));
  }
  await p.evaluate(x => window.wi.openNode(x), id); await p.waitForTimeout(2500);
  await p.screenshot({ path: out });
  console.log('errors', errs.slice(0, 5)); await b.close();
})();
