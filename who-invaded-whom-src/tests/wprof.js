// profiles the main thread and every worker during playback; prints total sampled CPU ms and top functions per thread
const { spawn } = require('child_process');
const url = process.argv[2], year = +(process.argv[3] || 1700), mode = process.argv[4] || 'all', secs = +(process.argv[5] || 12);
const ch = spawn('/usr/bin/google-chrome', ['--headless=new', '--remote-debugging-port=9333', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox', '--window-size=1400,850', '--user-data-dir=/tmp/wprof' + Date.now(), 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
(async () => {
  let info; for (let i = 0; i < 40; i++) { try { info = await (await fetch('http://localhost:9333/json/version')).json(); break; } catch (e) { await sleep(250); } }
  const ws = new WebSocket(info.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r));
  let id = 0; const wait = {}, sessions = {};
  ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && wait[d.id]) { wait[d.id](d.result || d); delete wait[d.id]; } else if (d.method === 'Target.attachedToTarget') { sessions[d.params.sessionId] = d.params.targetInfo; if (d.params.targetInfo.type === 'worker') { send('Profiler.enable', {}, d.params.sessionId); send('Runtime.runIfWaitingForDebugger', {}, d.params.sessionId); } } };
  const send = (method, params, sessionId) => new Promise((r) => { const i = ++id; wait[i] = r; ws.send(JSON.stringify({ id: i, method, params: params || {}, sessionId })); });
  const { targetInfos } = await send('Target.getTargets'); const pg = targetInfos.find((t) => t.type === 'page');
  const { sessionId: S } = await send('Target.attachToTarget', { targetId: pg.targetId, flatten: true });
  await send('Target.setAutoAttach', { autoAttach: true, waitForDebuggerOnStart: false, flatten: true }, S);
  await send('Page.enable', {}, S); await send('Runtime.enable', {}, S); await send('Profiler.enable', {}, S);
  await send('Page.navigate', { url }, S);
  const ev = async (expr) => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true }, S)).result;
  for (let i = 0; i < 200; i++) { const r = await ev('!!(window.wi && document.querySelector("#tlPlay"))'); if (r && r.value) break; await sleep(500); }
  await sleep(6000);
  if (mode !== 'major') await ev('document.querySelector("#goFree").click(); wi.goYear(' + year + ')');
  else await ev('document.querySelector("#goFree").click(); wi.setMode("major"); wi.goYear(' + year + ')');
  await sleep(4000);
  const ws_ = Object.keys(sessions).filter((k) => sessions[k].type === 'worker');
  for (const k of [S].concat(ws_)) { await send('Profiler.setSamplingInterval', { interval: 1000 }, k); await send('Profiler.start', {}, k); }
  await ev(mode === 'borders' ? 'window.__f=0;window.__y=' + year + ';setInterval(()=>{window.__f++;wi.setYear(window.__y+=3)},400)' : 'window.__f=0;(function f(){window.__f++;requestAnimationFrame(f)})(); document.querySelector("#tlPlay").click()');
  await sleep(secs * 1000);
  const fr = await ev('JSON.stringify([window.__f, document.querySelector("#tlYear").textContent])');
  console.log('frames,year', fr.value, 'workers', ws_.length);
  let wtot = 0;
  for (const k of [S].concat(ws_)) {
    const { profile } = await send('Profiler.stop', {}, k); const byId = {}; profile.nodes.forEach((n) => (byId[n.id] = n)); const self = {}; let busy = 0;
    profile.samples.forEach((sid, i) => { const n = byId[sid], f = n.callFrame.functionName; const key = f + '@' + n.callFrame.columnNumber; self[key] = (self[key] || 0) + profile.timeDeltas[i]; if (f !== '(idle)' && f !== '(program)') busy += profile.timeDeltas[i]; });
    if (k !== S) wtot += busy;
    console.log(k === S ? 'MAIN js-busy ms' : ' worker js-busy ms', Math.round(busy / 1000), Object.entries(self).filter((e) => !/^\((idle|program)\)/.test(e[0])).sort((a, b) => b[1] - a[1]).slice(0, k === S ? 12 : 6).map((e) => e[0] + ':' + Math.round(e[1] / 1000)).join(' '));
  }
  console.log('WORKER TOTAL ms', Math.round(wtot / 1000), 'over', secs, 's');
  ws.close(); ch.kill();
  process.exit(0);
})();
