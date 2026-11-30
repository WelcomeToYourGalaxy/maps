const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } });
  const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type()==='error') errs.push(m.text().slice(0,200)); });
  await p.goto(process.argv[2] || 'http://localhost:8765/who_invaded_whom.html', { waitUntil: 'load' });
  await p.waitForFunction(() => window.wiMap && window.wiMap.loaded && document.querySelector('#tlPlay'), null, { timeout: 120000 });
  await p.waitForTimeout(6000);
  // close intro if any
  await p.evaluate(() => document.querySelector('#goFree').click());
  await p.waitForTimeout(1500);
  const startYear = +(process.argv[3] || 1700);
  const res = await p.evaluate(async (startYear) => {
    const map = window.wiMap; const st = { calls: {}, ms: {} , filt: {}, fms: 0};
    Object.keys(map.style.sourceCaches || map.style.tileManagers || {}).forEach((id) => { const s = map.getSource(id); if (!s || !s.setData || s._w) return; s._w = 1; const o = s.setData.bind(s); s.setData = (d) => { const t = performance.now(); const r = o(d); st.ms[id] = (st.ms[id] || 0) + performance.now() - t; st.calls[id] = (st.calls[id] || 0) + 1; st.n = st.n||{}; st.n[id] = (d.features||[]).length; return r; }; });
    const of = map.setFilter.bind(map); map.setFilter = (l, f) => { const t = performance.now(); const r = of(l, f); st.fms += performance.now() - t; st.filt[l] = (st.filt[l] || 0) + 1; return r; };
    let long = 0, longN = 0; try { new PerformanceObserver((l) => l.getEntries().forEach((e) => { long += e.duration; longN++; })).observe({ entryTypes: ['longtask'] }); } catch (e) {}
    window.wi.goYear(startYear);
    const tl = document.querySelector('#tlScroll');
    // jump via timeline click helper if exposed
    if (window.WI_T) window.WI_T.goYear(startYear);
    await new Promise(r => setTimeout(r, 2500));
    document.querySelector('#tlPlay').click();
    let frames = 0, run = true; const f = () => { frames++; if (run) requestAnimationFrame(f); }; requestAnimationFrame(f);
    const y0 = document.querySelector('#tlYear').textContent, t0 = performance.now();
    await new Promise(r => setTimeout(r, 15000)); run = false;
    const dt = (performance.now() - t0) / 1000;
    return { y0, y1: document.querySelector('#tlYear').textContent, fps: frames / dt, longMs: long, longN, st };
  }, startYear);
  console.log(JSON.stringify(res, null, 1)); console.log('errors', errs.slice(0, 5));
  await b.close();
})();
