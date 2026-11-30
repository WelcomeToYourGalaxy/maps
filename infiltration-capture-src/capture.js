/* ---------- Planted, bought or captured: moved here from the Wars, Militaries and Weapons map ----------
   Officials, lawmakers, judges and companies found working for, paid by or tied to someone else, each at its place, read from the same files that map read. */
(function () {
  const TILES = "https://welcometoyourgalaxy.github.io/culprits-tiles-more/capture";
  const TIERS = [["Convicted, or found by a court", "#7a1f3d"], ["Found by an official inquiry", "#c23a52"], ["Named in opened secret-police or spy-service files", "#9a4fb0"], ["Admitted by the person, or by the side that paid or ran them", "#e08aa6"],
    ["Held office and worked for a spy service or secret police (Wikidata)", "#1e6fa8"], ["Documented ties, funding, or laws written for them", "#3fa9c2"], ["Settled bribery charges with a regulator (often without admitting or denying)", "#8fb8ff"], ["Charged or alleged, not proven", "#f4f1ea"]];
  const LAYERS = [
    { id: "cases", file: "cases", col: "#7a1f3d", size: "6 MB", title: "Planted, bought or captured: each case at its place", sub: "Each case coloured by what proves it, from court convictions to charges that are not proven. A person is placed at the constituency or office they held; an organisation at its seat.", tiers: true },
    { id: "fara", file: "fara", col: "#6a7f9a", size: "33 MB", title: "Foreign governments, parties and companies paying someone in the US to lobby for them (FARA)", sub: "Every foreign principal registered under the US Foreign Agents Registration Act since 1942, at the capital of its country. A registration is legal and public: it records a paid tie, not a crime." },
    { id: "debar", file: "debarments", col: "#8a6a72", size: "7 MB", title: "Firms barred by the World Bank, African Development Bank and EBRD", sub: "Firms and people barred from these banks' projects for fraud, corruption, collusion or coercion. The bank's own finding, not a court ruling." },
    { id: "uksanc", file: "uk_sanctions", col: "#7d6a8a", size: "22 MB", title: "People and companies on the UK government's sanctions list", sub: "A government's decision under its sanctions programmes, not a court ruling." },
    { id: "ipn", file: "ipn_watched", col: "#6a8a86", size: "16 MB", title: "Polish office holders the communist secret police watched or tried to recruit (IPN)", sub: "People in IPN's catalogue whose records show surveillance, internment or an attempt to recruit, and none showing they collaborated." }
  ];
  const BYC = /*BYC*/{}/*BYC*/;
  const SHADES = [{ id: "capn", field: "cases", title: "Cases found in each country, all years" }, { id: "capshare", field: "lawmakers found per 100 seats today", title: "Lawmakers found, per 100 seats in today's legislature" }];
  const RAMP = ["#e9d3d8", "#c99aa6", "#a66578", "#86354f", "#5e1f33"];
  const E = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const http = (s) => /^https?:\/\//.test(String(s || ""));
  const M = () => (typeof map !== "undefined" ? map : null);
  const state = {}, data = {};
  function card(p, L) {
    const links = [["Wikipedia", p.Wikipedia], ["Wikidata", p.Wikidata], ["SEC release", p["SEC release"]], ["Justice Department list", p["DOJ list"]], ["IPN entry", p["IPN entry"]]].filter((x) => http(x[1])).map((x) => '<a href="' + E(x[1]) + '" target="_blank" rel="noopener">' + x[0] + "</a>").join(" &middot; ");
    const skip = { name: 1, summary: 1, part: 1, group: 1, branch: 1, note: 1, "placed at": 1, source: 1, "working for or tied to": 1, Wikipedia: 1, Wikidata: 1, "how it was sorted": 1 };
    const rows = Object.keys(p).filter((k) => !skip[k] && p[k] !== "" && p[k] != null && k[0] !== "_").map((k) => "<tr><td>" + E(k) + "</td><td>" + (http(p[k]) ? '<a href="' + E(p[k]) + '" target="_blank" rel="noopener">link</a>' : E(String(p[k]).slice(0, 900))) + "</td></tr>").join("");
    const col = (TIERS.find((t) => t[0] === p.group) || [0, L.col])[1];
    return '<div class="hp"><div class="hp-k">Planted, bought or captured</div><h3>' + E(p.name) + '</h3><p class="cap-tier"><i style="background:' + col + '"></i>' + E(p.group || "") + "</p>" +
      (p["working for or tied to"] ? '<p class="cap-kv">Working for or tied to: ' + E(p["working for or tied to"]) + "</p>" : "") + (p.summary ? "<p>" + E(p.summary) + "</p>" : "") + (p.note ? '<p class="cap-kv">' + E(p.note) + "</p>" : "") +
      (p["placed at"] ? '<p class="cap-kv">Placed at ' + E(p["placed at"]) + ".</p>" : "") + (links ? "<p>" + links + "</p>" : "") + (rows ? '<details class="cap-more"><summary>Every field in the record</summary><table>' + rows + "</table></details>" : "") +
      '<p class="cap-kv">Source: ' + E(p.source || "") + "</p></div>";
  }
  function open(html) { if (typeof show === "function") { try { show(html, ["x", 0]); return; } catch (e) { /* fall through to a popup */ } } }
  function toggle(L, on, el) {
    const m = M(); if (!m) return; const lid = "cap-" + L.id;
    if (!on) { if (m.getLayer(lid)) m.setLayoutProperty(lid, "visibility", "none"); return; }
    if (state[L.id] === 2) { m.setLayoutProperty(lid, "visibility", "visible"); return; } if (state[L.id] === 1) return; state[L.id] = 1;
    el.textContent = " reading " + L.size + "…";
    fetch(TILES + "/" + L.file + ".geojson").then((r) => r.json()).then((gj) => {
      gj.features.forEach((f, i) => { f.properties._i = i; }); data[L.id] = gj.features;
      m.addSource(lid, { type: "geojson", data: { type: "FeatureCollection", features: gj.features.map((f) => ({ type: "Feature", geometry: f.geometry, properties: { _i: f.properties._i, g: f.properties.group, n: f.properties.name } })) } });
      const colour = L.tiers ? ["match", ["get", "g"]].concat([].concat.apply([], TIERS)).concat([L.col]) : L.col;
      m.addLayer({ id: lid, type: "circle", source: lid, paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 2.4, 6, 5], "circle-color": colour, "circle-opacity": 0.9, "circle-stroke-width": 0.6, "circle-stroke-color": "rgba(0,0,0,.55)" } });
      if (typeof IDS !== "undefined") IDS.push(lid);
      m.on("click", lid, (ev) => { const f = ev.features[0]; open(card(data[L.id][f.properties._i].properties, L)); });
      m.on("mouseenter", lid, () => { m.getCanvas().style.cursor = "pointer"; }); m.on("mouseleave", lid, () => { m.getCanvas().style.cursor = ""; });
      state[L.id] = 2; el.textContent = " " + gj.features.length.toLocaleString("en") + " on the map";
    }).catch(() => { state[L.id] = 0; el.textContent = " could not be read"; });
  }
  let bounds = null;
  function shade(Sx, on, el) {
    const m = M(); if (!m) return;
    SHADES.forEach((o) => { if (m.getLayer("cap-" + o.id)) m.setLayoutProperty("cap-" + o.id, "visibility", on && o === Sx ? "visible" : "none"); });
    if (!on || m.getLayer("cap-" + Sx.id)) return;
    const draw = () => {
      const vals = Object.keys(BYC).map((k) => Number(BYC[k][Sx.field])).filter((v) => v > 0).sort((a, b) => a - b), q = (f) => vals[Math.min(vals.length - 1, Math.floor(f * vals.length))], cuts = [q(0.2), q(0.4), q(0.6), q(0.8)];
      const fs = bounds.features.filter((f) => BYC[f.id] && Number(BYC[f.id][Sx.field]) > 0).map((f) => { const v = Number(BYC[f.id][Sx.field]); return { type: "Feature", geometry: f.geometry, properties: { iso: f.id, c: RAMP[cuts.filter((c) => v > c).length] } }; });
      m.addSource("cap-" + Sx.id, { type: "geojson", data: { type: "FeatureCollection", features: fs } });
      m.addLayer({ id: "cap-" + Sx.id, type: "fill", source: "cap-" + Sx.id, paint: { "fill-color": ["get", "c"], "fill-opacity": 0.55 } });
      m.on("click", "cap-" + Sx.id, (ev) => { const c = BYC[ev.features[0].properties.iso]; if (!c) return; open('<div class="hp"><div class="hp-k">Planted, bought or captured: cases found</div><h3>' + E(c.country) + '</h3><table class="cap-t">' + Object.keys(c).filter((k) => k !== "country").map((k) => "<tr><td>" + E(k) + "</td><td>" + E(c[k]) + "</td></tr>").join("") + '</table><p class="cap-kv">All years and every tier of proof together. Many cases may mean open archives and working courts, not more capture; few may mean nobody has been able to look.</p></div>'); });
      el.textContent = " " + fs.length + " countries shaded";
    };
    if (bounds) return draw(); el.textContent = " reading…";
    fetch(typeof BOUND_URL !== "undefined" ? BOUND_URL : "https://welcometoyourgalaxy.github.io/culprits/data/boundaries.geojson").then((r) => r.json()).then((j) => { bounds = j; draw(); }).catch(() => { el.textContent = " could not be read"; });
  }
  function ui() {
    const host = document.getElementById("trBody"); if (!host || document.getElementById("capSec")) return;
    const d = document.createElement("div"); d.id = "capSec";
    d.innerHTML = '<div class="psec">Planted, bought or captured</div><p class="cap-note">Lawmakers, judges, rulers, officials and companies found working for, paid by or tied to someone else. Every tier of proof is shown and marked. A map of cases found, not a count of every official. Each layer is read when ticked.</p>' +
      LAYERS.map((L) => '<label class="cap-row" title="' + E(L.sub) + '"><input type="checkbox" data-cap="' + L.id + '"><span><i style="background:' + L.col + '"></i>' + E(L.title) + '<small id="capst-' + L.id + '"></small></span></label>').join("") +
      SHADES.map((o) => '<label class="cap-row"><input type="checkbox" data-capshade="' + o.id + '"><span>' + E(o.title) + '<small id="capst-' + o.id + '"></small></span></label>').join("") +
      '<div class="cap-key">' + TIERS.map((t) => '<div><i style="background:' + t[1] + '"></i>' + E(t[0]) + "</div>").join("") + "</div>";
    host.appendChild(d);
    d.querySelectorAll("[data-cap]").forEach((c) => c.addEventListener("change", () => toggle(LAYERS.find((L) => L.id === c.dataset.cap), c.checked, document.getElementById("capst-" + c.dataset.cap))));
    d.querySelectorAll("[data-capshade]").forEach((c) => c.addEventListener("change", () => { d.querySelectorAll("[data-capshade]").forEach((o) => { if (o !== c) o.checked = false; }); shade(SHADES.find((o) => o.id === c.dataset.capshade), c.checked, document.getElementById("capst-" + c.dataset.capshade)); }));
  }
  const st = document.createElement("style");
  st.textContent = "#capSec .cap-note{font-size:11.6px;line-height:1.45;color:var(--mute,#aaa);margin:2px 0 6px}#capSec .cap-row{display:flex;gap:6px;align-items:flex-start;font-size:12.2px;line-height:1.35;margin:4px 0;cursor:pointer}#capSec .cap-row input{margin-top:2px}#capSec .cap-row i,#capSec .cap-key i,.cap-tier i{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px}#capSec small{display:block;color:var(--mute,#aaa);font-size:10.8px}#capSec .cap-key{margin-top:8px;font-size:10.8px;line-height:1.5;color:var(--mute,#aaa)}.cap-tier{font-size:12.4px;margin:2px 0 8px}.cap-kv{font-size:12px;color:var(--mute,#aaa);line-height:1.5}.cap-more{margin:8px 0}.cap-more summary{cursor:pointer;font-size:12px}.cap-more table,.cap-t{border-collapse:collapse;font-size:11.6px;margin-top:6px;width:100%}.cap-more td,.cap-t td{border-top:1px solid var(--line,rgba(255,255,255,.14));padding:3px 6px 3px 0;vertical-align:top;word-break:break-word}.cap-more td:first-child,.cap-t td:first-child{color:var(--mute,#aaa);width:38%}";
  document.head.appendChild(st);
  const again = () => { ui(); };
  if (typeof buildTr === "function") { const old = buildTr; try { buildTr = function () { old.apply(this, arguments); again(); }; } catch (e) { /* a const: fall back to watching the panel */ } }
  const host = document.getElementById("trBody"); if (host) new MutationObserver(again).observe(host, { childList: true });
  setTimeout(again, 0); setTimeout(again, 1500);
})();
