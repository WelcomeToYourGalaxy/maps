const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 850 } });
  await p.goto('http://127.0.0.1:8765/who_invaded_whom.html', { waitUntil: 'load', timeout: 180000 });
  await p.waitForFunction(() => window.wi && window.wi.N, null, { timeout: 180000 });
  const r = await p.evaluate(() => {
    const w = window.wi, N = w.N, ST = w.ST || [], out = [];
    const SI = {}; ST.forEach((s) => { SI['s' + s.id] = s.y; });
    const yearOf = (id) => SI[id] || (N[id] && N[id].y) || null;
    let links = 0, scanned = 0;
    Object.keys(N).forEach((id) => {
      const n = N[id]; if (!n || !n.y) return;
      const parts = [n.d, n.why, n.b, n.now, n.to].filter((x) => typeof x === 'string' && x.length > 30);
      if (!parts.length) return;
      scanned++;
      const y = n.y[0];
      const html = w.lx(parts.join(' ').slice(0, 5000), { y });
      const re = /data-xg="([^"]+)"[^>]*>([^<]{2,60})</g; let m;
      while ((m = re.exec(html))) { (() => {
        links++; if (m[1][0] === 'c') return; const t = yearOf(m[1]); if (!t) return;
        const d = y < t[0] ? t[0] - y : y > t[1] ? y - t[1] : 0;
        if (d > 400) out.push([(n.title || n.t || id).slice(0, 38), y, m[2], m[1], t[0], t[1], d]);
      })(); }
    });
    const by = {}; out.forEach((o) => { const k = o[2] + ' -> ' + o[3]; by[k] = (by[k] || 0) + 1; });
    const top = Object.keys(by).sort((a, c) => by[c] - by[a]).slice(0, 30).map((k) => [k, by[k]]);
    return { scanned, links, hits: out.length, out };
  });
  console.log(JSON.stringify(r, null, 1)); await b.close();
})();
