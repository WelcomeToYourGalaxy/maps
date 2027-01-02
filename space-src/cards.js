/* ---------- the cards: one layout for every body, person, company, spaceport and country ---------- */
// the short facts run on in one line under the name
const facts = (l) => { l = l.filter((x) => x && x[1] !== "" && x[1] != null); return l.length ? '<div class="fl">' + l.map((x) => '<span>' + (x[0] ? esc(x[0]) + ' ' : '') + x[1] + '</span>').join("") + '</div>' : ""; };
// a list: the name, and what it is to this body straight after it
const sect = (t, rows) => rows.length ? '<section><h4>' + esc(t) + '</h4><div class="rows">' + rows.join("") + '</div></section>' : "";
const prow = (k, how) => { const p = PBY[k]; return p ? '<a href="#" class="rw" data-pl="' + k + '"><b><i class="sw dot' + (p.t === "ppl" ? " pr" : "") + '" style="background:' + typeCol(p.t) + '"></i>' + esc(p.n) + '</b><span>' + esc(how || "") + '</span></a>' : ""; };
const ctyA = (c) => CTY[c] ? '<a href="#" data-cty="' + esc(c) + '">' + esc(c) + '</a>' : esc(c || "");
const placeA = (t, c) => (t && t !== c ? esc(t) + ", " : "") + ctyA(c);   // town, country
const PRECN = { b: "Dot at the building or site", s: "Dot on its street", t: "Dot in the town, address not confirmed", c: "Only the country is known, dot at the capital" };
const foot = (src, prec) => '<footer><span>' + src + '</span>' + (prec ? '<span>' + esc(prec) + '</span>' : '') + '</footer>';
const cardHtml = (kick, col, title, body, cls) => '<article class="cd' + (cls ? " " + cls : "") + '"><div class="ck">' + (col ? '<i class="sw dot" style="background:' + col + '"></i>' : '') + esc(kick) + '</div><h3>' + esc(title) + '</h3>' + body + '</article>';
const upc = (s) => s ? s.charAt(0).toUpperCase() + s.slice(1) : "";
const stop = (s) => s ? s + (/[.!?]$/.test(s) ? "" : ".") : "";
function monCard(k) {   // the money and contracts lines on a body's card
  const l = MONOF[k] || []; return sect("Money and contracts", l.map(([s, r]) => '<a class="rw" href="' + esc(r[3]) + '" target="_blank" rel="noopener"><b>' + esc(r[2]) + '</b><span>' + esc(r[1] ? upc(r[1]) : s) + '</span></a>'));
}
function openPlayer(k, fly) {
  const p = PBY[k]; if (!p) return; const t = TYPES[TYPE_I[p.t]], owns = p.links || [], by = OWNED_BY[p.k] || [], ppl = PLAY.filter((q) => q.org === p.k), lb = Object.keys(LBOD).find((b) => LBOD[b].k === p.k);
  let h = p.role ? facts(((o, a) => p.role.includes(o) ? [["", a + esc(p.role) + '</a>'], ["since", esc(p.y || "")]] : [["", esc(p.role)], ["", a + esc(PBY[p.org].n) + '</a>'], ["since", esc(p.y || "")]])(PBY[p.org].n.replace(/ \(.*/, ""), '<a href="#" data-pl="' + p.org + '">')) : facts([["", placeA(p.city, p.c)]]);
  if (p.d) h += '<p>' + p.d + '</p>';
  h += sect("Pays, owns or controls", owns.map((x) => prow(x[0], upc(x[1])))) + sect("Paid, owned or controlled by", by.map((x) => prow(x[0], upc(x[1])))) + sect("People", ppl.map((q) => prow(q.k, q.role))) + monCard(p.k);
  if (lb) h += sect("Space laws it is tied to", LBOD[lb].laws.map((i) => '<a href="#" class="rw" data-lw="' + i + '"><b>' + esc(LAWS[i].n) + '</b><span>' + esc((LAWS[i].why && upc(LAWS[i].why[lb])) || String(LAWS[i].y)) + '</span></a>'));
  h += foot('Source: <a href="' + esc(p.url) + '" target="_blank" rel="noopener">' + esc(host(p.url)) + '</a>' + (p.role ? ", checked December 2026" : ""), p.role ? "Placed at the body" : PRECN[p.prec]);
  show(cardHtml(p.role ? "Person" : t[1], p.role ? "" : typeCol(p.t), p.n, h), ["p", k]);
  map.getSource("plinks").setData(FC(owns.map(([k2]) => lineF(arcPts([p.lng, p.lat], [PBY[k2].lng, PBY[k2].lat], 0.12))).concat(by.map(([k2]) => lineF(arcPts([PBY[k2].lng, PBY[k2].lat], [p.lng, p.lat], 0.12))))));
  map.setFilter("players-hi", ["in", ["get", "k"], ["literal", [p.k]]]);
  if (fly) { const q = sharePos(p); snap(q, p.role ? 15.6 : p.prec === "t" ? 9.5 : 12.5, $("#det")); }
}
const OSRC = { J: "Jane\u2019s Space Systems and Industry 2010\u20132011", W: "Wikidata", N: "New Space Tracker", P: "Space Atlas", X: "SpaceNexus", B: "Space Bandits", I: "the members of the International Astronautical Federation", L: "the small launcher list of NewSpace Index", U: "the spending records of the United States government", A: "",
  T: "NASA\u2019s record of its technology projects (TechPort)", E: "the European Union\u2019s record of its research projects (CORDIS)", F: "Factories in Space", dI: "the Italian Space Agency\u2019s catalogue", dC: "the Canadian Space Agency\u2019s directory", dZ: "the Czech space catalogue", dW: "the Western Australian space directory", dL: "the Luxembourg Space Agency\u2019s directory", dH: "the brochure of Space Innovation, Switzerland", dU: "the members of UKspace", dN: "the members of the Indian Space Association", dS: "the members of SpaceNed", dD: "the German Aerospace Center\u2019s book of space organisations", dO: "the Austrian guide to space industry and research", dV: "the Slovenian space catalogue", dG: "New Space Economy", dA: "the members of the Space Industry Association of Australia" };
function openOrg(i, fly) {   // the card of one of the small dots
  const p = D.pts[i]; if (!p) return; const g = TYPES[p[6]], lk = p[10] ? '<a href="' + esc(p[10]) + '" target="_blank" rel="noopener">' + esc(host(p[10])) + '</a>' : "";
  show(cardHtml(g[1], orgCol(p[6]), p[2], facts([["", placeA(p[8], p[5])], ["founded", p[7] ? String(p[7]) : ""]]) + (p[4] ? '<p>' + esc(stop(upc(p[4]))) + '</p>' : '') +
    foot((OSRC[p[9]] ? "Listed in " + OSRC[p[9]] + (lk ? " \u00b7 " + lk : "") : "Source: " + lk) + (p[9] === "J" ? "<br>Names and owners may have changed since that directory was printed." : ""), PRECN[p[11]])), ["o", i]);
  if (fly) snap([p[0], p[1]], p[11] === "c" ? 5 : p[11] === "t" ? 9.5 : 12.5, $("#det"));
}
function openPort(i, fly) {
  const p = PORTS[i]; if (!p) return; const nx = portNext(p), yr = (p.dates || "").replace(/-/g, "\u2013").replace(/\u2013$/, "\u2013 today");
  show(cardHtml("Spaceport", portSw(p.st), p.n, facts([["", ctyA(p.c)], ["", p.tot > 0 && p.st < 2 ? "" : esc(PST[p.st])], p.tot > 0 ? ["", p.tot.toLocaleString("en") + " launches to orbit, " + p.s20.toLocaleString("en") + " of them since 2020"] : ["", "Nothing has reached orbit from here"], p.tot > 0 ? ["", ""] : ["used", esc(yr)]]) +
    (p.note ? '<p>' + esc(stop(p.note)) + '</p>' : '') +
    (nx.length ? '<section><h4>Launches listed from here: ' + nx.length + '</h4><div class="lzs">' + nx.slice(0, 60).map((r) => lzHtml(r, true)).join("") + (nx.length > 60 ? '<div class="desc">and ' + (nx.length - 60) + ' more. Search for the site in the launch box to see them all.</div>' : '') + '</div></section>' : '') +
    foot("Listed by " + p.src.map((s) => '<a href="' + PURL[s] + '" target="_blank" rel="noopener">' + esc(PSRC[s]) + '</a>').join(", "), "")), ["s", i]);
  if (fly) snap([p.lng, p.lat], 11, $("#det"));
}
const ordN = (n) => n + (n % 100 > 10 && n % 100 < 14 ? "th" : ["th", "st", "nd", "rd"][n % 10] || "th");
const SERA = (k, t) => '<a href="' + esc(SER[k].src) + '" target="_blank" rel="noopener" title="' + esc(SER[k].srcname) + '">' + t + '</a>';
function ctyText(iso) {   // what the three sets of figures say about a country, in sentences
  const o = [], a = SER.teams.v[iso], b = SER.budget.v[iso], t = SER.ost.v[iso], tp = SER.teams.tip[iso];
  if (b) { const r = 1 + Object.values(SER.budget.v).filter((x) => x[0] > b[0]).length, n = Object.keys(SER.budget.v).length;
    o.push("Its government " + SERA("budget", "spent " + (b[0] >= 1000 ? (b[0] / 1000).toFixed(1).replace(/\.0$/, "") + " billion" : b[0].toLocaleString("en")+ " million") + " dollars on space in 2025") + ", " + (r === 1 ? "the most" : "the " + ordN(r) + " most") + " of the " + n + " governments with a published figure."); }
  if (a) o.push("It has " + SERA("teams", a[0] ? "joined the Moon base planned by China and Russia" : "signed up to the Moon programme led by the United States, Artemis") + (tp ? ", and has also signed up to Artemis" : "") + ".");
  if (t) o.push(SERA("ost", t[0] ? "It signed the Outer Space Treaty of 1967 and is not yet bound by it" : "It is bound by the Outer Space Treaty of 1967") + ".");
  return o.length ? "<p>" + o.join(" ") + "</p>" : "";
}
function openCountry(name, fly) {
  const c = CTY[name]; if (!c) return;
  const own = c.players.map((k) => PBY[k]), sm = D.pts.map((p, i) => [p, i]).filter((x) => x[0][5] === name), sp = PORTS.filter((p) => p.c === name), lw = LAWS.filter((x) => x.n.startsWith(name + ":") || x.n.startsWith(name + " and "));
  const g = {}, put = (ti, n, h) => (g[ti] = g[ti] || []).push([n, h]), num = (n, a, b) => n ? n.toLocaleString("en") + " " + (n === 1 ? a : b) : "";
  own.forEach((p) => put(TYPE_I[p.t], p.n, prow(p.k, p.role || "").replace(/<i class="sw[^>]*><\/i>/, ""))); sm.forEach(([p, i]) => put(p[6], p[2], '<a href="#" class="rw" data-og="' + i + '"><b>' + esc(p[2]) + '</b></a>'));
  const orgs = TYPES.map((t, i) => [t, i]).filter(([t, i]) => g[i]).map(([t, i]) => '<section><h4><i class="sw dot' + (t[0] === "ppl" ? " pr" : "") + '" style="background:' + typeCol(t[0]) + '"></i>' + esc(t[1]) + ' <em>' + g[i].length + '</em></h4><div class="rows">' + g[i].sort((a, b) => a[0].localeCompare(b[0])).map((x) => x[1]).join("") + '</div></section>').join("");
  const row = (a, n, x) => '<a href="#" class="rw" ' + a + '><b>' + esc(n) + '</b><span>' + esc(x) + '</span></a>';
  show(cardHtml(c.r ? RBY[c.r].n : "Country", "", name, facts([["", num(own.filter((p) => !p.role).length + sm.length, "organisation", "organisations")], ["", num(sp.length, "spaceport", "spaceports")], ["", num(lw.length, "space law", "space laws")]]) + ctyText(c.iso) +
    (sp.length ? '<section><h4>Spaceports <em>' + sp.length + '</em></h4><div class="rows">' + sp.map((p) => row('data-sp="' + p.i + '"', p.n, PST[p.st])).join("") + '</div></section>' : "") +
    (lw.length ? '<section><h4>Space laws <em>' + lw.length + '</em></h4><div class="rows">' + lw.map((x) => row('data-lw="' + x.i + '"', x.n.replace(name + ": ", ""), String(x.y))).join("") + '</div></section>' : "") + (orgs ? '<div class="c2">' + orgs + '</div>' : ""), "cw"), ["c", name]);
  map.getSource("plinks").setData(FC([]));
  if (fly && D.cen[c.iso]) snap(D.cen[c.iso], Math.min(4.2, Math.max(3.2, map.getZoom())), $("#det"));
}
/* ---------- several marks at one place: the card lists them all, so that none is hidden under another ---------- */
function stackAt(fs, pt) {   // the organisations and people drawn at the same place as the one under the pointer
  const f = fs[0]; if (!f || (f.layer.id !== "players" && f.layer.id !== "schools")) return [];
  const a = f.geometry.coordinates, lat = Math.cos(a[1] * Math.PI / 180), seen = {}, out = [];
  fs.forEach((g) => { if (g.layer.id !== "players" && g.layer.id !== "schools") return; const c = g.geometry.coordinates, m = Math.hypot((c[0] - a[0]) * lat, c[1] - a[1]) * 111000, s = map.project(c);
    if (m > 90 || Math.hypot(s.x - pt.x, s.y - pt.y) > 9) return; const k = g.layer.id === "players" ? "p:" + g.properties.k : "o:" + g.properties.i; if (!seen[k]) { seen[k] = 1; out.push(k); } });
  return out.filter((k) => { const p = k[0] === "p" ? PBY[k.slice(2)] : null; return !(p && p.org && seen["p:" + p.org]); });   // a person is on the card of the body, so the body alone is listed
}
const itemOf = (k) => { const v = k.slice(2); if (k[0] === "p") { const p = PBY[v]; return [p.n, p.role || TYPES[TYPE_I[p.t]][1], typeCol(p.t), 'data-pl="' + v + '"', p.prec, p.city, p.t === "ppl"]; } const p = D.pts[+v]; return [p[2], TYPES[p[6]][1], orgCol(p[6]), 'data-og="' + v + '"', p[11], p[8] || p[5]]; };
const stackTip = (l) => '<b>' + l.length + ' organisations here</b><br><span class="mute">' + l.slice(0, 5).map((k) => esc(itemOf(k)[0])).join("<br>") + (l.length > 5 ? '<br>and ' + (l.length - 5) + ' more' : '') + '<br>Click for the list.</span>';
function openList(key) {
  const l = String(key).split("|").filter(Boolean).map(itemOf).sort((a, b) => a[0].localeCompare(b[0])), nt = l.filter((x) => x[4] === "t").length, nc = l.filter((x) => x[4] === "c").length, tw = (l.find((x) => x[4] !== "c") || l[0])[5];
  show(cardHtml("At this place", "", tw, facts([["", l.length + " organisations"]]) + (nt + nc > 1 ? '<p>' + (nc ? nc + (nc === 1 ? " is" : " are") + " known only by country and " + (nc === 1 ? "stands" : "stand") + " at the capital. " : "") + (nt ? "No street address was confirmed for " + (nt === l.length ? "these" : nt + " of them") + ", so they share the centre of the town." : "") + '</p>' : '') +
    '<div class="rows">' + l.map((x) => '<a href="#" class="rw" ' + x[3] + '><b><i class="sw dot' + (x[6] ? " pr" : "") + '" style="background:' + x[2] + '"></i>' + esc(x[0]) + '</b><span>' + esc(x[1]) + '</span></a>').join("") + '</div>'), ["l", key]);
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
/* ---------- bodies and people that share one address: each has one fixed position on the ground, a few steps from the others, which never changes with the zoom ---------- */
const SPOT = (() => { const g = {}, o = {}; PLAY.forEach((p) => { const k = p.lng.toFixed(3) + "," + p.lat.toFixed(3); (g[k] = g[k] || []).push(p); });
  Object.values(g).forEach((l) => { l.sort((a, b) => (a.t === "ppl") - (b.t === "ppl")); const q = l[0]; l.forEach((p, i) => { if (!i) { o[p.k] = [p.lng, p.lat]; return; }
    const n = l.length - 1, a = 2 * Math.PI * (i - 1) / n - Math.PI / 2, d = 32 / 111320; o[p.k] = [q.lng + Math.cos(a) * d / Math.cos(q.lat * Math.PI / 180), q.lat - Math.sin(a) * d]; }); }); return o; })();   // 32 metres
const sharePos = (p) => SPOT[p.k] || [p.lng, p.lat];
function playerFeatures() {
  const vis = PLAY.filter((p) => !S.off[p.t] && !(S.bigOnly && p.sm && !STORY.f) && !(((S.topOnly && !STORY.f) || TOPSTEP) && !p.top)), on = new Set(vis.map((p) => p.k));
  // a person beside a body that is drawn is a small ring at low zoom and full size close up; pp 2 marks a person whose body is hidden
  return FC(vis.map((p) => ptF(sharePos(p), { k: p.k, n: p.n, t: p.t, c: typeCol(p.t), fp: 0, pp: p.t === "ppl" ? (on.has(p.org) ? 1 : 2) : 0 })));
}
