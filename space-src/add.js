/* ---------- every spaceport, and the launch calendar ---------- */
const PORTS = (D.ports || []).map((p, i) => ({ i, lng: p[0], lat: p[1], n: p[2], c: p[3], st: p[4], tot: p[5], s20: p[6], dates: p[7], note: p[8], ids: p[9], src: p[10] }));
const PST = ["Launches to orbit since 2020", "Open, with none to orbit since 2020", "Planned, or built and not yet used", "Closed, or no launch on record today"];
const PSRC = { CT: "CelesTrak satellite catalogue", LL: "Launch Library 2", WP: "Wikipedia", WD: "Wikidata", FAA: "Federal Aviation Administration" };
const PURL = { CT: "https://celestrak.org/satcat/search.php", LL: "https://thespacedevs.com/llapi", WP: "https://en.wikipedia.org/wiki/List_of_rocket_launch_sites", WD: "https://www.wikidata.org/wiki/Q194188", FAA: "https://www.faa.gov/space/spaceports_by_state" };
const PORT_OF = {}; PORTS.forEach((p) => (p.ids || []).forEach((id) => { PORT_OF[id] = p.i; }));
const portCol = () => ["match", ["get", "st"], 0, P.sch[1], 1, P.sch[0], 2, P.ln, P.sch[2]];
const portSw = (st) => [P.sch[1], P.sch[0], P.ln, P.sch[2]][st];
function padIcon(open) {   // a slim upward delta as a distance field, so it stays sharp at every size: solid for a site that exists, outlined for one that is planned
  const s = 64, R = 8, V = [[32, 9], [51, 53], [32, 43.5], [13, 53]], d = new Uint8Array(s * s * 4);
  for (let y = 0; y < s; y++) for (let x = 0; x < s; x++) {
    let best = 1e9, inside = false;
    for (let a = 0, b = V.length - 1; a < V.length; b = a++) {
      const [ax, ay] = V[a], [bx, by] = V[b], t = Math.max(0, Math.min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)));
      best = Math.min(best, Math.hypot(x - ax - t * (bx - ax), y - ay - t * (by - ay)));
      if ((ay > y) !== (by > y) && x < (bx - ax) * (y - ay) / (by - ay) + ax) inside = !inside;
    }
    const q = open ? best - 3 : (inside ? -best : best), k = (y * s + x) * 4;   // q is the signed distance to the drawn edge
    d[k] = d[k + 1] = d[k + 2] = 255; d[k + 3] = Math.max(0, Math.min(255, Math.round(255 * (0.75 - q / R))));
  }
  return { width: s, height: s, data: d };
}
function addPorts() {
  map.addImage("pad", padIcon(false), { sdf: true, pixelRatio: 2 }); map.addImage("pad-o", padIcon(true), { sdf: true, pixelRatio: 2 });
  map.addSource("ports", { type: "geojson", data: FC(PORTS.map((p) => ptF([p.lng, p.lat], { i: p.i, st: p.st, n: p.n, k: [0.92, 0.82, 0.86, 0.62][p.st] + (p.tot > 0 ? Math.min(0.42, Math.log10(p.tot + 1) * 0.13) : 0) }))) });
  addL({ id: "ports", type: "symbol", source: "ports", layout: { "icon-image": ["match", ["get", "st"], 2, "pad-o", "pad"], "icon-allow-overlap": true, "icon-ignore-placement": true, "symbol-sort-key": ["-", 3, ["get", "st"]],
      "icon-size": ["interpolate", ["linear"], ["zoom"], 0.5, ["*", 0.52, ["get", "k"]], 3, ["*", 0.68, ["get", "k"]], 7, ["*", 0.95, ["get", "k"]], 12, ["*", 1.15, ["get", "k"]]] },
    paint: { "icon-color": portCol(), "icon-halo-color": P.halo, "icon-halo-width": 1.2, "icon-opacity": ["match", ["get", "st"], 3, 0.85, 1] } });
  addL({ id: "ports-lab", type: "symbol", source: "ports", minzoom: 3.4, layout: { "text-field": ["step", ["zoom"], ["match", ["get", "st"], 0, ["get", "n"], ""], 5, ["get", "n"]], "text-font": ["Jost-Regular"], "text-size": 11, "text-offset": [0, 0.95], "text-anchor": "top", "text-max-width": 11, "symbol-sort-key": ["get", "st"] },
    paint: { "text-color": P.ink, "text-halo-color": P.halo, "text-halo-width": 1.4 } });
}
function restylePorts() {
  if (!map.getLayer("ports")) return;
  map.setPaintProperty("ports", "icon-color", portCol()); map.setPaintProperty("ports", "icon-halo-color", P.halo);
  map.setPaintProperty("ports-lab", "text-color", P.ink); map.setPaintProperty("ports-lab", "text-halo-color", P.halo);
}
/* One rule for every layer. On the main map a layer follows its tick. Inside the story a slide draws only what it is about, until the reader ticks or unticks a layer: from then on the reader's choice holds to the end of the story. The ticks always show what is on the map. */
let LAY_USER = {};
function layOn(k) {
  if (k === "schools") { const s0 = STORY.f && TL.seg >= 0 && TL.phase !== "intro" ? STORY.steps[TL.seg] : null; return layOn("players") && !(STORY.f ? TOPSTEP || (s0 && s0.ports) : S.topOnly || S.bigOnly); }   // the smaller dots follow the same tick as the larger ones
  if (!STORY.f) return !!S[k];
  if (S.portOnly) return k === "ports";
  if (k in LAY_USER) return LAY_USER[k];
  const s = TL.seg >= 0 && TL.phase !== "intro" ? STORY.steps[TL.seg] : null;
  if (k === "ports") return !!(s && s.ports);
  if (k === "ba") return !!(s && s.rings);
  if (k === "players") return !!S.players && !(s && (s.data || s.net));
  return !!S[k];
}
function visLay() {
  const g = { ports: ["ports", "ports-lab"], ba: ["ba-case", "ba"], schools: ["schools", "school-lab"], players: ["players", "players-fp", "players-lab"], laws: ["laws"] };
  Object.keys(g).forEach((k) => { const on = layOn(k); g[k].forEach((id) => vis(id, on)); const c = $('#legBody [data-lay="' + k + '"]'); if (c) c.checked = on; });
}
function layTick(k, on) { if (STORY.f) { LAY_USER[k] = on; if (S.portOnly && !(k === "ports" && on)) setPortOnly(false); } else S[k] = on; if (STORY.f) visLay(); else { setPlayers(); paintOverview(); } }
let KEEP = null;
function setPortOnly(on) {
  if (on === !!S.portOnly) return;
  if (on) { KEEP = { players: S.players, ba: S.ba, ex: S.ex }; Object.keys(KEEP).forEach((k) => { S[k] = false; }); S.ports = true; }
  else if (KEEP) { Object.assign(S, KEEP); KEEP = null; }
  if (!STORY.f) { map.getSource("pins").setData(FC([])); map.getSource("pulse").setData(FC([])); }
  S.portOnly = on; if (on) LAY_USER = {}; setPlayers(); paintOverview(); buildLeg();
}
const portLine = (p) => (p.tot > 0 ? p.tot.toLocaleString("en") + (p.tot === 1 ? " launch" : " launches") + " to orbit since 1957, " + p.s20.toLocaleString("en") + " of them since 2020" : (p.dates ? "Years of use: " + p.dates.replace(/-/g, "\u2013").replace(/\u2013$/, "\u2013 today") : ""));
const portNext = (p) => LZ.rows.filter((r) => r.lo != null && PORT_OF[r.lo] === p.i);
function portHtml(q) {
  const p = PORTS[q.i], nx = portNext(p);
  return '<b>' + esc(p.n) + '</b><br><span class="mute">' + esc(p.c + " \u00b7 " + PST[p.st]) + (portLine(p) ? '<br>' + esc(portLine(p)) : '') + (p.note ? '<br>' + esc(p.note) : '') +
    (nx.length ? '<br>Next: ' + esc(nx[0].n) + ', ' + esc(lzDate(nx[0], true)) + (nx.length > 1 ? ' and ' + (nx.length - 1) + ' more listed' : '') : '') + '<br>Click for more.</span>';
}
function openPort(i, fly) {
  const p = PORTS[i]; if (!p) return; const nx = portNext(p);
  let h = '<div class="hp-k">Spaceport \u00b7 ' + esc(PST[p.st]) + '</div><h3>' + esc(p.n) + '</h3><div class="hp-sub">' + (CTY[p.c] ? '<a href="#" data-cty="' + esc(p.c) + '">' + esc(p.c) + '</a>' : esc(p.c)) + '</div>';
  const ds = [portLine(p), p.note].filter(Boolean); if (ds.length) h += '<div class="hp-desc">' + ds.map((x) => esc(x) + (/[.]$/.test(x) ? "" : ".")).join("<br><br>") + '</div>';
  if (nx.length) h += '<div class="hp-h">Launches listed from here: ' + nx.length + '</div>' + nx.slice(0, 60).map((r) => lzHtml(r, true)).join("") + (nx.length > 60 ? '<div class="desc">and ' + (nx.length - 60) + ' more. Search for the site in the launch box to see them all.</div>' : '');
  h += '<div class="hp-src">Listed by ' + p.src.map((s) => '<a href="' + PURL[s] + '" target="_blank" rel="noopener">' + esc(PSRC[s]) + '</a>').join(", ") + '.</div>';
  show('<div class="hp">' + h + '</div>', ["s", i]);
  if (fly) map.flyTo({ center: [p.lng, p.lat], zoom: Math.max(map.getZoom(), 4.5), padding: pad(), duration: 1200 });
}

/* the calendar: a copy is stored in this file, and a newer one is read from Launch Library 2 when the page opens */
const LZ = { rows: [], at: "", live: false, f: "all", q: "" };
const LZB = new RegExp((D.lau && D.lau.by) || "$^");   // launches that leave Earth orbit for the Moon, a planet, an asteroid or a comet
const LZH = ((D.lau && D.lau.hl) || []).map((x) => [new RegExp(x[0]), x[1], x[2]]);
const LZMON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
function lzMark(r) { r.b = LZB.test(r.n); if (r.x) return r; const m = LZH.find((x) => x[0].test(r.r + " | " + r.n)); if (m) { r.h = m[1]; r.u = m[2]; } return r; }
function lzOld(r) { const t = Date.parse(r.t + "Z"), day = 864e5; return /Minute|Hour/.test(r.p) ? t < Date.now() - day : t < Date.now() - 40 * day; }
function lzSet(rows, at, live) { LZ.rows = rows.filter((r) => !lzOld(r)).map(lzMark).sort((a, b) => (a.t < b.t ? -1 : a.t > b.t ? 1 : 0)); LZ.at = at; LZ.live = live; }
function lzDate(r, long) {
  const d = new Date(r.t + "Z"), y = d.getUTCFullYear(), m = LZMON[d.getUTCMonth()];
  if (/Minute|Hour/.test(r.p)) return d.toLocaleDateString("en-GB", { day: "numeric", month: "short" }) + (long ? " " + d.getFullYear() : "") + ", " + d.toLocaleTimeString("en-GB", { hour: "2-digit", minute: "2-digit" });
  if (r.p === "Day") return d.getUTCDate() + " " + m.slice(0, 3) + (long ? " " + y : "");
  return long ? lzGroup(r) : "";
}
// the date on a launch's tab: always a day. Where the calendar knows only a month, quarter or year it stores the last day of that period, and the tab says no day is set
function lzTab(r) {
  const d = new Date(r.t + "Z"), f = (x, utc) => x.toLocaleDateString("en-GB", Object.assign({ day: "numeric", month: "short", year: "numeric" }, utc ? { timeZone: "UTC" } : {}));
  if (/Minute|Hour/.test(r.p)) return esc(f(d) + ", " + d.toLocaleTimeString("en-GB", { hour: "2-digit", minute: "2-digit" }));
  if (r.p === "Day") return esc(f(d, true));
  if (/Decade/.test(r.p) || isNaN(d)) return 'No date set';
  return esc(f(d, true)) + '<i>no day set</i>';
}
function lzGroup(r) {
  const d = new Date(r.t + "Z"), y = d.getUTCFullYear(), m = d.getUTCMonth();
  if (/Minute|Hour/.test(r.p)) return LZMON[d.getMonth()] + " " + d.getFullYear();
  if (/Day|Month/.test(r.p)) return LZMON[m] + " " + y;
  const q = r.p.match(/Quarter (\d)/); if (q) return LZMON[q[1] * 3 - 3] + " to " + LZMON[q[1] * 3 - 1] + " " + y;
  if (/Half 1/.test(r.p)) return "First half of " + y; if (/Half 2/.test(r.p)) return "Second half of " + y;
  if (/Fiscal/.test(r.p)) return "Fiscal year " + y; if (/Decade/.test(r.p)) return "No year set"; return "Some time in " + y;
}
const LZS = { 12: "Cape Canaveral", 27: "Kennedy Space Center", 11: "Vandenberg", 13: "Kourou", 10: "Mahia", 14: "Sriharikota", 21: "Wallops Island", 26: "Tanegashima", 8: "Wenchang", 16: "Xichang", 17: "Jiuquan", 15: "Baikonur", 24: "Uchinoura", 9: "Naro", 18: "Vostochny", 181: "Bowen", 150: "Alc\u00e2ntara", 32: "Hokkaido", 185: "Haiyang", 178: "Esrange", 186: "Etlaq, Oman", 161: "And\u00f8ya", 157: "SaxaVord", 166: "Kii", 3: "at sea", 144: "from an aircraft" };
const lzSite = (r) => r.lo == null ? "" : LZS[r.lo] || (PORT_OF[r.lo] != null ? PORTS[PORT_OF[r.lo]].n : (D.lau.loc[r.lo] || ""));
const LZP = { "China Aerospace Science and Technology Corporation": "CASC", "Indian Space Research Organization": "ISRO", "National Aeronautics and Space Administration": "NASA", "Russian Federal Space Agency (ROSCOSMOS)": "Roscosmos", "Korea Aerospace Research Institute": "KARI", "Japan Aerospace Exploration Agency": "JAXA", "China National Space Administration": "CNSA", "Mitsubishi Heavy Industries": "Mitsubishi", "United Launch Alliance": "ULA", "Unknown": "" };
const LZSEC = new RegExp(D.lau.sec), LZMIL = new RegExp(D.lau.mil);
const lzGov = (r) => r.ty >= 0 ? D.lau.types[r.ty] === "Government/Top Secret" : !r.x && (LZSEC.test(r.n) || LZMIL.test(r.n));
const lzSec = (r) => lzGov(r) && LZSEC.test(r.n), lzMil = (r) => lzGov(r) && !LZSEC.test(r.n);
function lzHtml(r, long) {
  const w0 = r.pr >= 0 ? D.lau.prov[r.pr] : "", who = w0 in LZP ? LZP[w0] : w0;
  return '<button type="button" class="lz' + (r.h ? " hl" : "") + (lzMil(r) ? " mil" : lzSec(r) ? " sec" : "") + '" data-lz="' + esc(r.id) + '">' + (r.h ? '<span class="lz-k">Headliner</span>' : '') + '<span class="lz-t"><span class="lz-n">' + esc(r.n) + '</span><span class="lz-d">' + lzTab(r) + '</span></span>' +
    (r.h ? '<span class="lz-h" style="display:block">' + esc(r.h) + '</span>' : '') + '<span class="lz-m" style="display:block">' + esc([r.r === "Unknown" ? "" : r.r.replace(/ Block 5$/, ""), lzSite(r), who && !r.r.startsWith(who.split(" ")[0]) ? who : ""].filter(Boolean).join(" \u00b7 ")) + '</span></button>';
}
const LZF = { all: () => true, hl: (r) => !!r.h, by: (r) => !!r.b, mil: lzMil, sec: lzSec };
const LZTIP = {
  all: "Every flight on the public launch calendar, whatever it carries.",
  by: "Flights that leave Earth orbit, bound for the Moon, a planet, an asteroid or a comet.",
  hl: "The biggest news, picked for this map: crews, Moon and planet missions, major telescopes, first flights of large rockets and business firsts.",
  mil: "Flights booked for armed forces, such as the U.S. Space Force. Some of their cargo is undisclosed too.",
  sec: "Flights for a spy agency: the U.S. National Reconnaissance Office (NROL) or Japan\u2019s Cabinet Satellite Intelligence Center (IGS)." };
function lzNext() {
  const r = LZ.rows.find((x) => /Minute|Hour/.test(x.p) && Date.parse(x.t + "Z") > Date.now()); if (!r) { $("#lauNext").innerHTML = ""; return; }
  const s = Math.floor((Date.parse(r.t + "Z") - Date.now()) / 60000), d = Math.floor(s / 1440), h = Math.floor(s / 60) % 24, m = s % 60, w = (n, u) => n + " " + u + (n === 1 ? "" : "s");
  $("#lauNext").innerHTML = "Next: <b>" + esc(r.n) + "</b> on a " + esc(r.r.replace(/ Block 5$/, "")) + ", in " + (d ? w(d, "day") : (h ? w(h, "hour") + " " : "") + w(m, "minute"));
  const b = LZ.rows.find((x) => x.h); if (b) $("#lauNext").innerHTML += '<br>Next headliner: <a href="#" data-lz="' + esc(b.id) + '">' + esc(b.n) + '</a>, ' + esc(lzDate(b, true).replace(/ \d{4}, .*$/, ""));
}
function lzList() {
  const q = LZ.q.toLowerCase(), rows = LZ.rows.filter(LZF[LZ.f]).filter((r) => !q || (r.n + " " + r.r + " " + lzSite(r) + " " + (r.pr >= 0 ? D.lau.prov[r.pr] : "") + " " + (r.h || "") + " " + lzGroup(r)).toLowerCase().includes(q));
  const g = []; const at = {}; rows.forEach((r) => { const k = lzGroup(r); if (!(k in at)) { at[k] = g.length; g.push([k, []]); } g[at[k]][1].push(r); });
  if ("No year set" in at) g.push(g.splice(at["No year set"], 1)[0]);
  $("#lauList").innerHTML = g.map((x) => '<div class="lz-g"><span>' + esc(x[0]) + '</span><span class="n">' + x[1].length + '</span></div>' + x[1].map((r) => lzHtml(r)).join("")).join("") || '<div class="sub">Nothing matches.</div>';
  $("#lauList").scrollTop = 0;
  $$("#lauBox .fc").forEach((c) => c.classList.toggle("on", c.dataset.f === LZ.f));
}
function buildLau() {
  const n = (f) => LZ.rows.filter(LZF[f]).length;
  $("#lauCtl").innerHTML = [["all", "All"], ["by", "Moon and planets"], ["hl", "Headliners"], ["mil", "Military"], ["sec", "Secret"]].map((x) => '<span class="fc" role="button" tabindex="0" aria-label="' + esc(x[1] + ": " + LZTIP[x[0]]) + '" data-f="' + x[0] + '">' + x[1] + '<span class="n">' + n(x[0]) + '</span></span>').join("");
  $("#lauUp").textContent = (LZ.live ? "live, " : "as of ") + new Date(LZ.at).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" });
  lzNext(); lzList();
}
async function lzLive() {
  const K = "ffa-launches-1"; let got = null;
  try { const c = JSON.parse(localStorage.getItem(K) || "null"); if (c && Date.now() - c.at < 6 * 36e5) got = c; } catch (e) {}
  if (!got) {
    try {
      const out = []; let u = "https://ll.thespacedevs.com/2.3.0/launches/upcoming/?limit=100&mode=list";
      for (let k = 0; u && k < 9; k++) { const r = await fetch(u); if (!r.ok) return; const j = await r.json(); j.results.forEach((l) => out.push([l.id, l.name, (l.net || "").slice(0, 16), (l.net_precision || {}).name || ""])); u = j.next; }
      if (u || out.length < 50) return;
      got = { at: Date.now(), rows: out }; try { localStorage.setItem(K, JSON.stringify(got)); } catch (e) {}
    } catch (e) { return; }
  }
  const old = {}; D.lau.rows.forEach((r) => { old[r.id] = r; });
  const rows = got.rows.map((x) => { const i = x[1].indexOf(" | "), o = old[x[0]]; return { id: x[0], r: i < 0 ? "" : x[1].slice(0, i).trim(), n: i < 0 ? x[1] : x[1].slice(i + 3).trim(), t: x[2], p: x[3], ty: o ? o.ty : -1, pr: o ? o.pr : -1, lo: o ? o.lo : null }; });
  lzSet(rows.concat(D.lau.rows.filter((r) => r.x)), new Date(got.at).toISOString(), true); buildLau();
}
function lzGo(id) {
  const r = LZ.rows.find((x) => x.id === id); if (!r) return;
  $$(".lz.on").forEach((b) => b.classList.remove("on")); $$('#lauList .lz[data-lz="' + id + '"]').forEach((b) => { b.classList.add("on"); const L = $("#lauList"), t = b.offsetTop - L.offsetTop; if (t < L.scrollTop + 24 || t + b.offsetHeight > L.scrollTop + L.clientHeight) L.scrollTop = t - 40; });
  const p = r.lo != null && PORT_OF[r.lo] != null ? PORTS[PORT_OF[r.lo]] : null; if (!p) return;
  if (STORY.f) { TL.free = true; pauseTL(); }
  map.getSource("pins").setData(FC([ptF([p.lng, p.lat], { n: r.n + ", from " + p.n })])); map.getSource("pulse").setData(FC([ptF([p.lng, p.lat])]));
  map.flyTo({ center: [p.lng, p.lat], zoom: Math.max(map.getZoom(), 6.8), padding: pad(), duration: 2000 });
}
function setOv(v) { document.body.classList.toggle("lau-view", v === "lau"); $$("#ovSw button").forEach((b) => b.classList.toggle("on", b.dataset.ov === v)); }
function wireLau() {
  if (window.innerWidth <= 820) { $("#tr").classList.add("min"); $("#toggleTr").textContent = "+"; }
  lzSet(D.lau.rows.map((r) => Object.assign({}, r)), D.lau.asof, false); buildLau(); setOv("lau");
  $$("#ovSw button").forEach((b) => b.addEventListener("click", () => setOv(b.dataset.ov)));
  $("#lauCtl").addEventListener("click", (e) => { const c = e.target.closest(".fc"); if (c) { LZ.f = c.dataset.f; lzList(); } });
  const ftip = (e) => { const c = e.target.closest(".fc"); if (!c) return; const b = c.getBoundingClientRect(); tip('<b>' + esc(c.firstChild.textContent) + '</b><br><span class="mute">' + esc(LZTIP[c.dataset.f]) + '</span>', b.left, b.bottom - 6); };
  $("#lauCtl").addEventListener("mouseover", ftip); $("#lauCtl").addEventListener("focusin", ftip);
  $("#lauCtl").addEventListener("mouseout", () => tip("")); $("#lauCtl").addEventListener("focusout", () => tip(""));
  $("#lauCtl").addEventListener("keydown", (e) => { const c = e.target.closest(".fc"); if (c && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); LZ.f = c.dataset.f; lzList(); } });
  $("#toggleLau").addEventListener("click", () => { const k = $("#lauBox"); k.classList.toggle("min"); $("#toggleLau").textContent = k.classList.contains("min") ? "+" : "\u2212"; });
  $("#lauQ").addEventListener("input", (e) => { LZ.q = e.target.value.trim(); lzList(); });
  document.addEventListener("click", (e) => { const b = e.target.closest && e.target.closest("[data-lz]"); if (!b) return; if (b.tagName === "A") e.preventDefault(); if (b.closest("#det")) closeDet(); lzGo(b.dataset.lz); });
  setInterval(lzNext, 60000); lzLive();
}
