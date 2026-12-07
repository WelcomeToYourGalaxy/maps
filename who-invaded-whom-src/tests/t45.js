/* Round one hundred and ten: the three parts of the timeline and the lines under them; the major strip growing with the timeline's dragged
   height; the mode buttons and the stop button keeping the year; a jump into the middle of an account drawing it part-way; battles and wars
   going to their place and year when opened, with a ring; wars and battles as icons; Around You Today in every war box and in battle boxes;
   the Yemen account; the view following a watched account leg by leg. */
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
  const errs = []; p.on('pageerror', (e) => errs.push('PAGEERR ' + String(e).slice(0, 300)));
  await p.route('**/forts_undated.json', (r) => r.fulfill({ path: '/home/claude/welcometoyourgalaxy/maps/who-invaded-whom-src/forts_undated.json', contentType: 'application/json' }));
  await p.route(/wikipedia\.org|wikimedia\.org/, (r) => r.abort());
  await p.goto('http://localhost:8765/who_invaded_whom.html', { waitUntil: 'load' }); await p.waitForFunction(() => window.wi && document.querySelector('#tlPlay'), null, { timeout: 120000 }); await p.waitForTimeout(3000);
  await p.evaluate(() => { localStorage.removeItem('wiSecH'); localStorage.removeItem('wiTlH'); document.querySelector('#goFree').click(); }); await p.waitForTimeout(2000);
  const out = {}, fail = [];
  const secs = () => p.evaluate(() => { const o = {}; document.querySelectorAll('#tlTrack .sec').forEach((s) => { o[s.dataset.s] = s.style.display === 'none' ? null : [s.offsetHeight, s.classList.contains('named')]; }); o.tl = document.querySelector('#tlScroll').offsetHeight; return o; });
  const dragAt = async (sel, dy) => { const g = await (await p.$(sel)).boundingBox(); const y = g.y + g.height / 2; await p.mouse.move(700, y); await p.mouse.down(); await p.mouse.move(700, y + dy, { steps: 6 }); await p.mouse.up(); await p.waitForTimeout(300); };
  await p.evaluate(() => { wi.pause(); wi.goYear(1500); }); await p.waitForTimeout(700);
  out.base = await secs(); if (!out.base.ev || !out.base.pg || !out.base.wr || out.base.pg[1]) fail.push('three parts not shown in their short form');
  /* the line under a part makes it taller and gives its bars names; a double-click sets it back */
  await dragAt('.sgrip[data-s="pg"]', 120); out.pgTall = await secs(); if (!(out.pgTall.pg[0] >= out.base.pg[0] + 100) || !out.pgTall.pg[1]) fail.push('progressions part does not grow or take names');
  out.pgNames = await p.evaluate(() => [...document.querySelectorAll('#tlTrack .sec[data-s="pg"] .nmd .ev span')].filter((s) => s.offsetWidth > 0).length); if (out.pgNames < 20) fail.push('no names on progressions');
  await dragAt('.sgrip[data-s="wr"]', 90); out.wrTall = await secs(); if (!out.wrTall.wr[1]) fail.push('wars part does not take names when dragged');
  await dragAt('.sgrip[data-s="ev"]', 70); out.evTall = await secs(); if (!out.evTall.ev[1] || out.evTall.ev[0] < out.base.ev[0] + 50) fail.push('accounts part does not grow');
  out.yearAfterDrag = await p.evaluate(() => wi.S.year); if (out.yearAfterDrag !== 1500) fail.push('dragging a line moved the year');
  for (const s of ['pg', 'wr', 'ev']) { const g = await (await p.$('.sgrip[data-s="' + s + '"]')).boundingBox(); await p.mouse.dblclick(700, g.y + 3); await p.waitForTimeout(200); }
  out.reset = await secs(); if (out.reset.pg[0] !== out.base.pg[0] || out.reset.ev[0] !== out.base.ev[0] || out.reset.wr[0] !== out.base.wr[0]) fail.push('double-click does not set a part back');
  /* the mode buttons keep the year */
  await p.evaluate(() => document.querySelector('#mMajor').click()); await p.waitForTimeout(1200);
  out.major = await p.evaluate(() => [wi.S.year, wi.S.mode, wi.S.playing]); if (out.major[0] !== 1500 || out.major[1] !== 'major') fail.push('Major button changed the year');
  out.majSecs = await secs(); if (out.majSecs.pg || !out.majSecs.ev[1]) fail.push('major strip wrong');
  /* dragging the whole timeline taller opens the major strip to more of its rows */
  { const g = await (await p.$('#tlGrip')).boundingBox(); await p.mouse.move(700, g.y + 6); await p.mouse.down(); await p.mouse.move(700, g.y - 250, { steps: 6 }); await p.mouse.up(); await p.waitForTimeout(300); }
  out.majTall = await secs(); if (!(out.majTall.ev[0] >= out.majSecs.ev[0] + 200)) fail.push('major strip does not grow with the timeline');
  { const g = await (await p.$('#tlGrip')).boundingBox(); await p.mouse.dblclick(700, g.y + 6); await p.waitForTimeout(300); }
  await p.evaluate(() => document.querySelector('#mAll').click()); await p.waitForTimeout(1500);
  out.all = await p.evaluate(() => [wi.S.year, wi.S.mode, wi.S.playing]); if (out.all[0] !== 1500 || out.all[1] !== 'all') fail.push('All button changed the year');
  /* a jump into the middle of an account draws it part-way, not finished */
  await p.evaluate(() => wi.goYear(1670)); await p.waitForTimeout(700);
  out.partway = await p.evaluate(() => { const a = wi.H.act.beaver_wars; return a ? +(a.el / a.dur).toFixed(2) : null; }); if (!(out.partway > 0.2 && out.partway < 0.8)) fail.push('account under way not drawn part-way: ' + out.partway);
  /* the stop button holds the year */
  await p.evaluate(() => { wi.S.speed = 8; wi.openNode('beaver_wars'); }); await p.waitForTimeout(6000);
  const yb = await p.evaluate(() => { wi.pause(); wi.A.run = false; return wi.S.year; }); await p.evaluate(() => document.querySelector('#detStop').click()); await p.waitForTimeout(1500);
  out.stop = [yb, await p.evaluate(() => wi.S.year)]; if (out.stop[0] !== out.stop[1]) fail.push('stop changed the year');
  /* the view follows a watched account: close in on short legs, far out for an ocean crossing, back out at the end */
  await p.evaluate(() => { wi.S.speed = 6; wi.openNode('columbus_caribbean'); });
  const zs = []; for (let i = 0; i < 26; i++) { await p.waitForTimeout(1200); const c = await p.evaluate(() => [+wi.map.getZoom().toFixed(2), wi.A.done]); zs.push(c[0]); if (c[1] && i > 4) { await p.waitForTimeout(2500); zs.push(await p.evaluate(() => +wi.map.getZoom().toFixed(2))); break; } }
  out.zooms = [Math.min(...zs), Math.max(...zs), zs[zs.length - 1]]; if (!(out.zooms[1] - out.zooms[0] > 0.8)) fail.push('view does not zoom with the account');
  await p.evaluate(() => { document.querySelector('#detStop').click(); wi.S.speed = 2; }); await p.waitForTimeout(1200);
  /* a battle and a war go to their place and year, with a ring */
  const bid = await p.evaluate(() => wi.BT.find((x) => /Battle of Hastings/.test(x.n)).id);
  await p.evaluate((id) => wi.openNode(id), bid); await p.waitForTimeout(3000);
  out.battle = await p.evaluate(() => ({ y: wi.S.year, z: +wi.map.getZoom().toFixed(1), c: wi.map.getCenter().toArray().map((v) => +v.toFixed(1)), ring: wi.S.sel ? 1 : 0, now: !!document.querySelector('#detBody .now'), ic: wi.map.queryRenderedFeatures({ layers: ['wi-bt-ic'] }).length }));
  if (out.battle.y !== 1066 || out.battle.z < 5 || out.battle.ring !== 1 || !out.battle.now || !out.battle.ic) fail.push('battle focus');
  await p.screenshot({ path: 'tests/r110_battle.png' });
  const wid = await p.evaluate(() => wi.WARS.find((x) => x.n === "Thirty Years' War").id);
  await p.evaluate((id) => wi.openNode(id), wid); await p.waitForTimeout(3000);
  out.war = await p.evaluate(() => ({ y: wi.S.year, z: +wi.map.getZoom().toFixed(1), c: wi.map.getCenter().toArray().map((v) => +v.toFixed(0)), marks: wi.map.queryRenderedFeatures({ layers: ['wi-war'] }).map((f) => f.properties.n) }));
  if (out.war.y !== 1618 || out.war.marks.indexOf("Thirty Years' War") < 0 || Math.abs(out.war.c[0] - 11) > 12) fail.push('war focus');
  await p.screenshot({ path: 'tests/r110_war.png' });
  await p.evaluate(() => document.querySelector('#detStop').click()); await p.waitForTimeout(800);
  out.ringGone = await p.evaluate(() => (wi.S.sel ? 1 : 0)); if (out.ringGone) fail.push('ring stays after the box is closed');
  /* every war has a place of its own choosing and an Around You Today */
  out.wars = await p.evaluate(() => { const o = { n: 0, no: [], far: [] }; wi.WARS.forEach((w) => { wi.openNode(w.id); const h = document.querySelector('#detBody .now'); if (h && h.textContent.length > 200) o.n++; else o.no.push(w.n); if (!w.atName && !w.noAt) o.far.push(w.n); }); return o; });
  if (out.wars.no.length || out.wars.far.length) fail.push('wars without text or place');
  await p.evaluate(() => { wi.pause(); document.querySelector('#detStop').click(); }); await p.waitForTimeout(800);
  /* the Yemen account */
  out.yemen = await p.evaluate(() => { const e = wi.N.yemen_2014, w = wi.WARS.find((x) => x.n === 'Yemeni civil war'); wi.openNode('yemen_2014'); return { tracks: e.tracks.length, stops: e.pts.length, tied: (wi.INN[w.id] || []).some((l) => l.from === 'yemen_2014'), from: (wi.INN.yemen_2014 || []).map((l) => l.from).filter((x) => wi.N[x].type === 'ev'), box: document.querySelector('#detBody').innerText.length }; });
  if (out.yemen.tracks !== 6 || !out.yemen.tied || out.yemen.from.length !== 3 || out.yemen.box < 8000) fail.push('yemen account');
  await p.waitForTimeout(7000); await p.screenshot({ path: 'tests/r110_yemen_2014.png' });
  await p.evaluate(() => { localStorage.removeItem('wiSecH'); localStorage.removeItem('wiTlH'); });
  console.log(JSON.stringify(out)); console.log('fail', fail); console.log('errors', errs.slice(0, 6));
  await b.close();
})();
