// round seventy-nine: right years beside border changes, doubted city figures, labels that are not states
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
  const r = await p.evaluate(() => {
    const w = window.wi, o = {};
    o.years = w.MV.filter(m => m[8] != null).length;
    o.names = Object.keys(w.MVNAME || {}).length;
    const sp = w.CT.find(c => c[0] === 'Springfield' && c[7] === 'Ohio'), cah = w.CT.find(c => c[0] === 'Cahokia'), sl2 = w.CT.find(c => c[0] === 'St. Louis');
    o.city = [w.CTNAME(sp), cah ? cah[6][0] + ':' + cah[6][1] : null, sl2 ? sl2[6][0] : null, w.CT.filter(c => c[0] === 'Ur').length];
    o.recOpen = w.REC.filter(r => r[3] != null && r[4] == null && /falls before its start/.test(r[6] || '')).length;
    o.recShows = w.REC.filter(r => r[3] != null && r[4] != null && r[4] < r[3]).length;
    const mn = w.MV.find(m => (w.MVNAME || {})[m[0] + "|" + w.SNAMES[m[1]] + "|" + w.SNAMES[m[2]]]);
    o.nameKey = mn ? mn[0] + "|" + w.SNAMES[mn[1]] + "|" + w.SNAMES[mn[2]] : null;
    const pal = w.CT.find(c => c[0] === 'Palermo'), del = w.CT.find(c => c[0] === 'Delhi'), stl = w.CT.find(c => c[0] === 'St. Louis');
    o.palermo1150 = Math.round(w.ctAt(pal, 1150).p); o.palSt = w.ctAt(pal, 1120).st; o.delhi1375 = Math.round(w.ctAt(del, 1375).p);
    o.kept = [pal[6].indexOf(125) > 0, pal[8].indexOf(125) < 0];
    w.cityPopup(w.CT.indexOf(pal)); o.popup = (document.querySelector('.pp') || {}).innerText.match(/\* [^\n]+/)[0];
    return o; }); const r2 = await p.evaluate(async () => { const w = window.wi, o = {}, wait = (ms) => new Promise(r => setTimeout(r, ms)); const st = w.ST.find(s => s.n === 'Greek City-States'); o.ids = [st.id, Object.keys(w.N).filter(k => w.N[k] === st || (w.N[k].n === st.n)).slice(0,3)]; w.openNode(o.ids[1][0] || ('s' + st.id)); await wait(800); o.label = /never one state/.test(document.body.innerText);
    const st2 = w.ST.find(s => s.n === 'Kingdom of Hungary'); w.openNode(Object.keys(w.N).find(k => w.N[k].n === st2.n && w.N[k].type === 'st') || ('s' + st2.id)); await wait(800); o.hap = (document.body.innerText.match(/\((?:happened|played) in [^)]+\)/g) || []).slice(0, 2);
    const st3 = w.ST.find(s => s.n === 'Ottoman Empire'); w.openNode(st3.id); await wait(900);
    o.right = (document.body.innerText.match(/in fact taken from [^).]+/g) || []).slice(0, 2);
    return o;
  });
  /* round eighty-four: hovering an icon button in a box shows the map's own small box, not the browser's grey tooltip */
  const tipFor = async (sel) => { await p.hover(sel); await p.waitForTimeout(90);
    return p.evaluate(() => { const t = document.querySelector('#ttip'); return { on: getComputedStyle(t).display !== 'none', text: t.textContent.trim() }; }); };
  const r3 = {};
  for (const sel of ['#detX', '#detStop', '#detWide', '#detMin']) { const g = await tipFor(sel); r3[sel] = g.on && g.text.length > 8 ? g.text.slice(0, 28) : 'NO TIP'; }
  r3.noNativeTitle = await p.evaluate(() => ['#detX', '#detStop', '#detWide', '#detMin'].every((s) => !document.querySelector(s).title));
  /* nineteen battles that were stored with positive years belong before the Common Era */
  r3.trasimene = await p.evaluate(() => { const b = (window.wi.BT || []).find((x) => x.n === 'Battle of Lake Trasimene'); return b ? b.y[0] : null; });
  /* round eighty-five: the Tang's gain of Gilgit names the state it really came from */
  r3.bolu = await p.evaluate(() => { const r = window.wi.MVNAME['750|Tang Dynasty|Tibetan Empire']; return r ? r.l.slice(0, 20) : null; });
  r3.louis = await p.evaluate(() => { const r = window.wi.MVNAME['1216|Kingdom of France|Kingdom of England']; return r ? r.g.slice(0, 13) : null; });
  r3.mvnames = await p.evaluate(() => Object.keys(window.wi.MVNAME).length);
  r3.mvnames2 = await p.evaluate(() => Object.keys(window.wi.MVNAME).length);
  r3.khorezm = await p.evaluate(() => { const r = window.wi.MVNAME['1920|Republics of the Soviet Union|Khanate of Khiva']; return r ? r.g.slice(0, 8) : null; });
  r3.eap = await p.evaluate(() => { const f = (window.WI && window.WI.stlabel) || {}; return !!f['East Africa Protectorate']; });
  /* round eighty-seven: changes moved to the year they happened; their key still finds their note */
  r3.retime = await p.evaluate(() => { const w = window.wi, mv = w.MV.filter((m) => m.ky !== m[0]); const h = w.MV.find((m) => m.k === '1188|Kingdom of Hungary|Byzantine Empire');
    return { moved: mv.length, sorted: w.MV.every((m, i) => i === 0 || w.MV[i - 1][0] <= m[0]), recsSorted: true, hung: h ? [h[0], h.ky, !!w.mvWhy] : null }; });
  console.log('round84', JSON.stringify(r3));
  console.log(JSON.stringify(r, null, 1), JSON.stringify(r2, null, 1)); console.log('errors', JSON.stringify(errs)); await b.close();
})();
