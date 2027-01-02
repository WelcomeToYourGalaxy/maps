/* ---------- the cards: one layout for every body, person, company, spaceport and country ---------- */
// a strip of short facts in equal columns
const facts = (l) => { l = l.filter((x) => x && x[1] !== "" && x[1] != null); return l.length ? '<dl class="facts n' + Math.min(4, l.length) + '">' + l.map((x) => '<div><dt>' + esc(x[0]) + '</dt><dd>' + x[1] + '</dd></div>').join("") + '</dl>' : ""; };
// a list: the name on the left, what it is to this body on the right
const sect = (t, rows) => rows.length ? '<section><h4>' + esc(t) + '</h4><div class="rows">' + rows.join("") + '</div></section>' : "";
const prow = (k, how) => { const p = PBY[k]; return p ? '<a href="#" class="rw" data-pl="' + k + '"><b><i class="sw dot' + (p.t === "ppl" ? " pr" : "") + '" style="background:' + typeCol(p.t) + '"></i>' + esc(p.n) + '</b><span>' + esc(how || "") + '</span></a>' : ""; };
const ctyA = (c) => CTY[c] ? '<a href="#" data-cty="' + esc(c) + '">' + esc(c) + '</a>' : esc(c || "");
const PRECN = { b: "At the building or site", s: "On its street", t: "In the town. The exact address was not confirmed.", c: "Only the country is known. The dot is at the capital." };
const foot = (src, prec) => '<footer><span>' + src + '</span>' + (prec ? '<span>' + esc(prec) + '</span>' : '') + '</footer>';
const cardHtml = (kick, col, title, body) => '<article class="cd"><div class="ck">' + (col ? '<i class="sw dot" style="background:' + col + '"></i>' : '') + esc(kick) + '</div><h3>' + esc(title) + '</h3>' + body + '</article>';
const upc = (s) => s ? s.charAt(0).toUpperCase() + s.slice(1) : "";
const stop = (s) => s ? s + (/[.!?]$/.test(s) ? "" : ".") : "";
function monCard(k) {   // the money and contracts lines on a body's card
  const l = MONOF[k] || []; return sect("Money and contracts", l.map(([s, r]) => '<a class="rw mo" href="' + esc(r[3]) + '" target="_blank" rel="noopener"><span>' + esc(r[1] ? upc(r[1]) : s) + '</span><b>' + esc(r[2]) + '</b></a>'));
}
function openPlayer(k, fly) {
  const p = PBY[k]; if (!p) return; const t = TYPES[TYPE_I[p.t]], owns = p.links || [], by = OWNED_BY[p.k] || [], ppl = PLAY.filter((q) => q.org === p.k), lb = Object.keys(LBOD).find((b) => LBOD[b].k === p.k);
  let h = p.role ? facts([["Post", esc(p.role)], ["Body", '<a href="#" data-pl="' + p.org + '">' + esc(PBY[p.org].n) + '</a>'], ["Since", esc(p.y || "")]]) : facts([["Place", esc(p.city)], ["Country", ctyA(p.c)]]);
  if (p.d) h += '<p>' + p.d + '</p>';
  h += sect("Pays, owns or controls", owns.map((x) => prow(x[0], upc(x[1])))) + sect("Paid, owned or controlled by", by.map((x) => prow(x[0], upc(x[1])))) + sect("People", ppl.map((q) => prow(q.k, q.role))) + monCard(p.k);
  if (lb) h += sect("Space laws it is tied to", LBOD[lb].laws.map((i) => '<a href="#" class="rw" data-lw="' + i + '"><b>' + esc(LAWS[i].n) + '</b><span>' + esc((LAWS[i].why && upc(LAWS[i].why[lb])) || String(LAWS[i].y)) + '</span></a>'));
  h += sect("In the story", p.flows.map((id) => { const f = FBY[id]; return '<a href="#" class="rw" data-flow="' + id + '"><b>' + esc(f.title) + '</b><span>Chapter ' + (f.i + 1) + '</span></a>'; }));
  h += foot('Source: <a href="' + esc(p.url) + '" target="_blank" rel="noopener">' + esc(host(p.url)) + '</a>' + (p.role ? ", checked December 2026" : ""), p.role ? "Shown beside the body" : PRECN[p.prec]);
  show(cardHtml(p.role ? "Person" : t[1], p.role ? "" : typeCol(p.t), p.n, h), ["p", k]);
  map.getSource("plinks").setData(FC(owns.map(([k2]) => lineF(arcPts([p.lng, p.lat], [PBY[k2].lng, PBY[k2].lat], 0.12))).concat(by.map(([k2]) => lineF(arcPts([PBY[k2].lng, PBY[k2].lat], [p.lng, p.lat], 0.12))))));
  map.setFilter("players-hi", ["in", ["get", "k"], ["literal", [p.k]]]);
  if (fly) snap([p.lng, p.lat], p.prec === "t" ? 9.5 : 12.5, $("#det"));
}
const OSRC = { J: "Jane\u2019s Space Systems and Industry 2010\u20132011", W: "Wikidata", N: "New Space Tracker", P: "Space Atlas", X: "SpaceNexus", B: "Space Bandits", I: "the members of the International Astronautical Federation", L: "the small launcher list of NewSpace Index", U: "the spending records of the United States government", A: "" };
function openOrg(i, fly) {   // the card of one of the small dots
  const p = D.pts[i]; if (!p) return; const g = TYPES[p[6]], lk = p[10] ? '<a href="' + esc(p[10]) + '" target="_blank" rel="noopener">' + esc(host(p[10])) + '</a>' : "";
  show(cardHtml(g[1], orgCol(p[6]), p[2], facts([["Place", esc(p[8] || "")], ["Country", ctyA(p[5])], ["Founded", p[7] ? String(p[7]) : ""]]) + (p[4] ? '<p>' + esc(stop(upc(p[4]))) + '</p>' : '') +
    foot((OSRC[p[9]] ? "Listed in " + OSRC[p[9]] + (lk ? " \u00b7 " + lk : "") : "Source: " + lk) + (p[9] === "J" ? "<br>Names and owners may have changed since that directory was printed." : ""), PRECN[p[11]])), ["o", i]);
  if (fly) snap([p[0], p[1]], p[11] === "c" ? 5 : p[11] === "t" ? 9.5 : 12.5, $("#det"));
}
function openPort(i, fly) {
  const p = PORTS[i]; if (!p) return; const nx = portNext(p), yr = (p.dates || "").replace(/-/g, "\u2013").replace(/\u2013$/, "\u2013 today");
  show(cardHtml("Spaceport", portSw(p.st), p.n, facts([["Status", esc(PST[p.st])], ["Country", ctyA(p.c)], ["Reached orbit", p.tot > 0 ? p.tot.toLocaleString("en") + " times" : "Never"], p.tot > 0 ? ["Since 2020", p.s20.toLocaleString("en")] : ["Years of use", esc(yr)]]) +
    (p.note ? '<p>' + esc(stop(p.note)) + '</p>' : '') +
    (nx.length ? '<section><h4>Launches listed from here: ' + nx.length + '</h4><div class="lzs">' + nx.slice(0, 60).map((r) => lzHtml(r, true)).join("") + (nx.length > 60 ? '<div class="desc">and ' + (nx.length - 60) + ' more. Search for the site in the launch box to see them all.</div>' : '') + '</div></section>' : '') +
    foot("Listed by " + p.src.map((s) => '<a href="' + PURL[s] + '" target="_blank" rel="noopener">' + esc(PSRC[s]) + '</a>').join(", "), "")), ["s", i]);
  if (fly) snap([p.lng, p.lat], 11, $("#det"));
}
function openCountry(name, fly) {
  const c = CTY[name]; if (!c) return;
  const rows = Object.keys(SER).map((k) => { const s = SER[k], v = s.v[c.iso]; return v ? '<div class="rw mo" title="' + esc(s.srcname) + '"><span>' + esc(s.label) + '</span><b>' + esc(s.cat ? s.cats[v[0] ? 1 : 0] : fmtv(v[0], s)) + '</b></div>' : ''; }).filter(Boolean);
  const own = c.players.map((k) => PBY[k]), sm = D.pts.map((p, i) => [p, i]).filter((x) => x[0][5] === name), sp = PORTS.filter((p) => p.c === name), lw = LAWS.filter((x) => x.n.startsWith(name + ":") || x.n.startsWith(name + " and "));
  const row = (a, n, x) => '<a href="#" class="rw" ' + a + '><b>' + esc(n) + '</b><span>' + esc(x) + '</span></a>';
  show(cardHtml(c.r ? RBY[c.r].n : "Country", "", name, facts([["Organisations", String(own.filter((p) => !p.role).length + sm.length)], ["Spaceports", String(sp.length)], ["Space laws here", String(lw.length)]]) + sect("Figures", rows) + sect("Organisations and people", own.map((p) => prow(p.k, p.role || TYPES[TYPE_I[p.t]][1])).concat(sm.slice().sort((a, b) => a[0][2].localeCompare(b[0][2])).map(([p, i]) => '<a href="#" class="rw" data-og="' + i + '"><b><i class="sw dot" style="background:' + orgCol(p[6]) + '"></i>' + esc(p[2]) + '</b><span>' + esc(TYPES[p[6]][1]) + '</span></a>'))) +
    sect("Spaceports", sp.map((p) => row('data-sp="' + p.i + '"', p.n, PST[p.st]))) + sect("Space laws", lw.map((x) => row('data-lw="' + x.i + '"', x.n, String(x.y)))) + foot("Counted from this map", "")), ["c", name]);
  map.getSource("plinks").setData(FC([]));
  if (fly && D.cen[c.iso]) snap(D.cen[c.iso], Math.min(4.2, Math.max(3.2, map.getZoom())), $("#det"));
}
document.addEventListener("click", (e) => {   // rows inside a card that lead to a law, a spaceport or a small dot
  const a = e.target.closest && e.target.closest("#det [data-lw],#det [data-sp],#det [data-og]"); if (!a) return; e.preventDefault();
  if (a.dataset.lw) { closeDet(); PIC.law(+a.dataset.lw); } else if (a.dataset.sp) openPort(+a.dataset.sp, true); else openOrg(+a.dataset.og, true);
});
/* ---------- moving the map to a place. The pictures for the destination are asked for first, so they arrive while the map is still moving ---------- */
function ahead(ll, z, off) {
  try {
    const st = map.getStyle(), W = window.innerWidth, H = window.innerHeight, used = new Set(st.layers.filter((l) => l.source && (!l.layout || l.layout.visibility !== "none") && (l.minzoom || 0) <= z && (l.maxzoom == null || l.maxzoom > z)).map((l) => l.source)), px = 512 * Math.pow(2, z);
    const s1 = Math.sin(ll[1] * Math.PI / 180), cx = (ll[0] + 180) / 360 * px, cy = (0.5 - Math.log((1 + s1) / (1 - s1)) / (4 * Math.PI)) * px + (off || 0), urls = [];
    used.forEach((id) => { const s = st.sources[id], src = map.getSource(id), t = (s.tiles && s.tiles[0]) || (src && src.tiles && src.tiles[0]); if (!t || !/^https/.test(t) || (s.type !== "raster" && s.type !== "vector")) return;
      const ts = s.type === "vector" ? 512 : s.tileSize || 512, tz = Math.max(0, Math.min((src && src.maxzoom) || s.maxzoom || 22, s.type === "vector" ? Math.floor(z) : Math.round(z + Math.log2(512 / ts)))), n = Math.pow(2, tz), sz = px / n;
      for (let x = Math.floor((cx - W / 2) / sz); x <= Math.floor((cx + W / 2) / sz); x++) for (let y = Math.max(0, Math.floor((cy - H / 2) / sz)); y <= Math.min(n - 1, Math.floor((cy + H / 2) / sz)); y++) urls.push([Math.hypot((x + 0.5) * sz - cx, (y + 0.5) * sz - cy), t.replace("{z}", tz).replace("{x}", ((x % n) + n) % n).replace("{y}", y)]); });
    urls.sort((a, b) => a[0] - b[0]).slice(0, 70).forEach((u) => fetch(u[1], { priority: "high" }).then((r) => r.arrayBuffer()).catch(() => {}));
  } catch (e) {}
}
function snap(ll, z, el) {   // the place comes to rest in the clear strip above the open box
  const wide = window.innerWidth > 820, pd = pad(), H = window.innerHeight, b = el ? el.getBoundingClientRect() : null, low = b && b.height ? Math.min(H - 70, H - b.top + 4) : pd.bottom || 0, top = b && b.height ? 52 : pd.top || 0;
  ahead(ll, z, (low - top) / 2);
  const a = map.project(ll), c = map.project(map.getCenter()), near = Math.abs(map.getZoom() - z) < 2 && Math.hypot(a.x - c.x, a.y - c.y) < window.innerWidth;
  map.flyTo({ center: ll, zoom: z, padding: { left: wide ? pd.left || 0 : 0, right: wide ? pd.right || 0 : 0, top, bottom: low }, duration: near ? 550 : 950, curve: 1.2, essential: true });
}
/* ---------- bodies and people that share one address: the map keeps the true position and sets their marks side by side on screen ---------- */
const SHARE = (() => { const g = {}, o = {}; PLAY.forEach((p) => { const k = p.lng.toFixed(3) + "," + p.lat.toFixed(3); (g[k] = g[k] || []).push(p); }); Object.values(g).forEach((l) => { l.sort((a, b) => (a.t === "ppl") - (b.t === "ppl")); l.forEach((p, i) => { o[p.k] = [i, l.length]; }); }); return o; })();
let SPZ = -9;
function sharePos(p) {
  const s = SHARE[p.k]; if (!s || s[1] < 2 || s[0] === 0) return [p.lng, p.lat]; const z = map ? map.getZoom() : 1, r = 25 * Math.max(0, Math.min(1, (z - 3) / 2)); if (!r) return [p.lng, p.lat];
  const n = s[1] - 1, i = s[0] - 1, ring = Math.floor(i / 8), m = Math.min(8, n - ring * 8), a = 2 * Math.PI * (i % 8) / m + ring * 0.4, d = 360 / (512 * Math.pow(2, z)) * r * (1 + ring * 0.85);
  return [p.lng + Math.cos(a) * d, p.lat - Math.sin(a) * d * Math.cos(p.lat * Math.PI / 180)];
}
function playerFeatures() {
  SPZ = map ? map.getZoom() : 1; const vis = PLAY.filter((p) => !S.off[p.t] && !(S.bigOnly && p.sm && !STORY.f) && !(((S.topOnly && !STORY.f) || TOPSTEP) && !p.top));
  return FC(vis.map((p) => ptF(sharePos(p), { k: p.k, n: p.n, t: p.t, c: typeCol(p.t), fp: 0, pp: p.t === "ppl" ? 1 : 0 })));
}
function wireShare() { const f = (e) => { const z = map.getZoom(); if (z < 2.9 && SPZ < 2.9) return; if (Math.abs(z - SPZ) > (e.type === "zoomend" ? 0.02 : 0.45)) setPlayers(); }; map.on("zoom", f); map.on("zoomend", f); }
