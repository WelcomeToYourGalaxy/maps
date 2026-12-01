const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1100, height: 760 } });
  await p.goto('http://localhost:8765/who_invaded_whom.html'); await p.waitForFunction(() => window.wi && window.wi.map && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(3000); await p.evaluate(() => { document.querySelector('#goFree').click(); document.querySelector('#tlMin').click(); ['#key','#rcol','#tl'].forEach((q) => { document.querySelector(q).style.display = 'none'; }); }); await p.waitForTimeout(900);
  const i = await p.evaluate(() => { let best = -1, a = 0; for (let k = 0; k < wi.MV.length; k++) { const m = wi.MV[k], sp = wi.growSpan(k); if (sp && m[0] >= 1220 && m[0] <= 1260 && wi.ST[m[1]].n === 'Mongol Empire' && m[5] > a) { a = m[5]; best = k; } } return best; });
  const sp = await p.evaluate((i) => { const s = wi.growSpan(i); return { t0: s.t0, y0: s.y0, g: s.g, at: [wi.MV[i][3], wi.MV[i][4]], lose: wi.ST[wi.MV[i][2]].n }; }, i);
  console.log(JSON.stringify(sp));
  await p.evaluate((sp) => { wi.map.jumpTo({ center: [sp.at[0] + 4, sp.at[1] + 4], zoom: 3.6 }); wi.goYear(sp.t0); }, sp); await p.waitForFunction((g) => wi.GC[g] !== undefined, sp.g, { timeout: 90000 }).catch(() => console.log('timeout'));
  const ys = [sp.t0, Math.round(sp.t0 + (sp.y0 - sp.t0) * 0.4), Math.round(sp.t0 + (sp.y0 - sp.t0) * 0.75), sp.y0];
  for (let k = 0; k < ys.length; k++) { await p.evaluate((y) => wi.goYear(y), ys[k]); await p.waitForTimeout(2200); console.log(ys[k], await p.evaluate(() => { const f = wi.map.querySourceFeatures('wi-grow'); let n = 0; f.forEach((x) => { n += JSON.stringify(x.geometry.coordinates).length; }); return f.length + ' feats ' + n; })); await p.screenshot({ path: '/tmp/gr' + k + '.png' }); }
  console.log(ys.join(' '));
  await b.close();
})();
