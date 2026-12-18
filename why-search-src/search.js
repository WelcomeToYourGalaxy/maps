/* Why search: matching, all in the browser. No network, no AI.
   WhySearch.build(situations, countries) -> engine with parse(text) and match(text).
   Also loaded by node for tests (tests/run.js). */
(function (root) {
"use strict";

var STOP = ("why is are was were do does did the a an of in on at to for and or my our your their his her its it this that these those " +
  "there here so just really very me i we you they them he she us be been being has have had will would could should can may might " +
  "what whats who how when where which with from by about into near around up out off all some any many much more most lots lot " +
  "keep keeps kept get gets got getting going go goes suddenly always now new thing things stuff like im dont doesnt not no than then too also").split(" ");
var STOPSET = {}; STOP.forEach(function (w) { STOPSET[w] = 1; });

/* Words that mean the same thing for matching. First word is the form used. */
var SYN = [
  ["home", "house", "houses", "homes", "housing", "property", "properties", "residence"],
  ["buy", "buying", "bought", "buys", "purchase", "purchasing", "purchased", "acquire", "acquiring", "acquired", "snapping", "grabbing"],
  ["company", "companies", "corporation", "corporations", "corp", "firm", "firms", "business", "businesses", "corporate"],
  ["fund", "funds", "investor", "investors", "investment", "hedge", "wallstreet", "blackrock", "blackstone"],
  ["bribe", "bribes", "bribery", "bribing", "bribed", "payoff", "payoffs", "payola", "backhander", "backhanders"],
  ["kickback", "kickbacks"],
  ["official", "officials", "politician", "politicians", "politics", "lawmaker", "lawmakers", "councillor", "councilor", "councilman", "alderman"],
  ["stake", "stakes", "share", "shares", "stock", "stocks", "percent", "holding", "shareholding"],
  ["rent", "rents", "renting", "rental", "rentals", "landlord", "landlords", "tenant", "tenants"],
  ["shop", "shops", "store", "stores", "storefront", "storefronts"],
  ["police", "cops", "cop", "policing", "officer", "officers"],
  ["money", "cash", "payment", "payments", "paid", "pay", "paying", "pays"],
  ["corrupt", "corruption", "crooked", "dirty", "shady", "sketchy"],
  ["close", "closing", "closed", "closes", "closure", "shut", "shutting", "shutdown"],
  ["price", "prices", "pricing", "cost", "costs", "expensive"],
  ["neighborhood", "neighbourhood", "area", "street", "block", "town", "suburb", "estate"],
  ["contract", "contracts", "tender", "tenders", "deal", "deals"],
  ["gift", "gifts", "freebie", "freebies", "trip", "trips", "perks"]
];
var CANON = {};
SYN.forEach(function (g) { g.forEach(function (w) { CANON[w] = g[0]; }); });

function stem(w) {
  if (CANON[w]) return CANON[w];
  var s = w;
  if (s.length > 5 && /ing$/.test(s)) s = s.slice(0, -3);
  else if (s.length > 4 && /ied$/.test(s)) s = s.slice(0, -3) + "y";
  else if (s.length > 4 && /ed$/.test(s)) s = s.slice(0, -2);
  else if (s.length > 4 && /ies$/.test(s)) s = s.slice(0, -3) + "y";
  else if (s.length > 3 && /s$/.test(s) && !/ss$/.test(s)) s = s.slice(0, -1);
  if (s.length > 4 && /e$/.test(s)) s = s.slice(0, -1);
  return CANON[s] || s;
}
function norm(t) {
  return String(t).toLowerCase().replace(/[\u2018\u2019']/g, "").replace(/wall street/g, "wallstreet").replace(/[^a-z0-9\u00c0-\u024f]+/g, " ").trim();
}
function tokens(t) {
  var out = [], seen = {};
  norm(t).split(" ").forEach(function (w) {
    if (!w || STOPSET[w]) return;
    var s = stem(w);
    if (s.length < 2 || STOPSET[s] || seen[s]) return;
    seen[s] = 1; out.push(s);
  });
  return out;
}

/* ---------- reading country, level and branch from typed text ---------- */
var REGIONS = {
  USA: "alabama,alaska,arizona,arkansas,california,colorado,connecticut,delaware,florida,hawaii,idaho,illinois,indiana,iowa,kansas,kentucky,louisiana,maine,maryland,massachusetts,michigan,minnesota,mississippi,missouri,montana,nebraska,nevada,new hampshire,new jersey,new mexico,new york,north carolina,north dakota,ohio,oklahoma,oregon,pennsylvania,rhode island,south carolina,south dakota,tennessee,texas,utah,vermont,virginia,west virginia,wisconsin,wyoming,los angeles,chicago,houston,phoenix,philadelphia,dallas,atlanta,miami,seattle,boston,detroit,denver,las vegas,nyc",
  CAN: "ontario,quebec,british columbia,alberta,manitoba,saskatchewan,nova scotia,toronto,vancouver,montreal,calgary,ottawa",
  GBR: "london,manchester,birmingham,glasgow,edinburgh,cardiff,belfast,liverpool,leeds",
  AUS: "sydney,melbourne,brisbane,perth,adelaide,queensland,tasmania,new south wales",
  DEU: "berlin,munich,hamburg,frankfurt,bavaria,cologne",
  FRA: "paris,marseille,lyon",
  ESP: "madrid,barcelona,catalonia,valencia,seville",
  IRL: "dublin,cork,galway",
  NLD: "amsterdam,rotterdam,the hague",
  BEL: "brussels,antwerp",
  JPN: "tokyo,osaka,kyoto",
  BRA: "sao paulo,rio de janeiro,brasilia",
  ARG: "buenos aires",
  IND: "delhi,mumbai,bangalore,kolkata,chennai",
  MEX: "mexico city,guadalajara,monterrey",
  ZAF: "johannesburg,cape town,durban",
  NGA: "lagos,abuja",
  KEN: "nairobi",
  ITA: "rome,milan,naples,sicily",
  CHN: "beijing,shanghai,shenzhen",
  PHL: "manila"
};
var AMBIGUOUS = { georgia: 1, jersey: 1, chad: 1, us: 1, guinea: 1, dominica: 1, niger: 1 };

/* phrase -> [level, branch]; null leaves that one unset. Longest phrases are tried first. */
var GOV = [
  ["school board", "school-special district", "legislative"], ["school district", "school-special district", "executive"],
  ["superintendent", "school-special district", "executive"], ["water district", "school-special district", null],
  ["transit authority", "school-special district", null],
  ["city council", "city-municipal", "legislative"], ["town council", "city-municipal", "legislative"], ["council", "city-municipal", "legislative"],
  ["alderman", "city-municipal", "legislative"], ["councillor", "city-municipal", "legislative"], ["councilman", "city-municipal", "legislative"],
  ["mayor", "city-municipal", "executive"], ["city hall", "city-municipal", "executive"], ["city manager", "city-municipal", "executive"],
  ["county commissioner", "county-district", "executive"], ["county board", "county-district", "legislative"], ["sheriff", "county-district", "police-prosecution"],
  ["county", "county-district", null], ["district attorney", "county-district", "police-prosecution"],
  ["state legislature", "state-province", "legislative"], ["state senator", "state-province", "legislative"], ["state representative", "state-province", "legislative"],
  ["statehouse", "state-province", "legislative"], ["governor", "state-province", "executive"], ["attorney general", "state-province", "police-prosecution"],
  ["premier", "state-province", "executive"], ["province", "state-province", null], ["provincial", "state-province", null], ["state government", "state-province", null],
  ["congressman", "national", "legislative"], ["congresswoman", "national", "legislative"], ["congress", "national", "legislative"],
  ["senator", "national", "legislative"], ["senate", "national", "legislative"], ["parliament", "national", "legislative"],
  ["member of parliament", "national", "legislative"], ["lawmaker", null, "legislative"], ["legislature", null, "legislative"], ["legislator", null, "legislative"],
  ["president", "national", "executive"], ["prime minister", "national", "executive"], ["ministry", "national", "executive"], ["minister", "national", "executive"],
  ["white house", "national", "executive"], ["cabinet", "national", "executive"], ["federal", "national", null], ["national government", "national", null],
  ["supreme court", "national", "judicial"], ["judge", null, "judicial"], ["court", null, "judicial"], ["magistrate", null, "judicial"],
  ["regulator", null, "agency-regulator"], ["agency", null, "agency-regulator"], ["watchdog", null, "agency-regulator"], ["inspector", null, "agency-regulator"],
  ["police", null, "police-prosecution"], ["cops", null, "police-prosecution"], ["prosecutor", null, "police-prosecution"], ["detective", null, "police-prosecution"],
  ["army", "national", "military-intelligence"], ["military", "national", "military-intelligence"], ["navy", "national", "military-intelligence"],
  ["spy", "national", "military-intelligence"], ["spies", "national", "military-intelligence"], ["intelligence agency", "national", "military-intelligence"],
  ["cia", "national", "military-intelligence"], ["pentagon", "national", "military-intelligence"],
  ["united nations", "international", null], ["european union", "international", null], ["european parliament", "international", "legislative"],
  ["world bank", "international", null], ["imf", "international", null], ["foreign officials", "international", null], ["other countries", "international", null]
].sort(function (a, b) { return b[0].length - a[0].length; });

function build(situations, countries) {
  /* countries: { ISO3: [display name, alias, ...] } */
  var names = [];
  Object.keys(countries).forEach(function (iso) {
    countries[iso].forEach(function (n) { n = norm(n); if (n && !AMBIGUOUS[n]) names.push([n, iso]); });
  });
  Object.keys(REGIONS).forEach(function (iso) {
    REGIONS[iso].split(",").forEach(function (n) { names.push([n, iso]); });
  });
  names.sort(function (a, b) { return b[0].length - a[0].length; });

  function parse(text) {
    var raw = String(text || ""), t = " " + norm(raw) + " ", out = { country: null, level: null, branch: null, found: [] };
    if (/\b(US|U\.S\.|USA)\b/.test(raw)) { out.country = "USA"; out.found.push("US"); t = t.replace(/ (us|u s|usa) /g, " "); }
    for (var i = 0; i < names.length && !out.country; i++) {
      var k = t.indexOf(" " + names[i][0] + " ");
      if (k >= 0) { out.country = names[i][1]; out.found.push(names[i][0]); }
    }
    for (var j = 0; j < GOV.length; j++) {
      var g = GOV[j];
      if (t.indexOf(" " + g[0] + " ") < 0 && t.indexOf(" " + g[0] + "s ") < 0) continue;
      if (g[1] && !out.level) out.level = g[1];
      if (g[2] && !out.branch) out.branch = g[2];
      if (out.level && out.branch) break;
    }
    return out;
  }

  /* ---------- index ---------- */
  var df = {}, docs = [];
  situations.forEach(function (s) {
    var fields = [tokens(s.title)].concat((s.search_phrases || []).map(tokens));
    var vocab = {};
    fields.forEach(function (f) { f.forEach(function (w) { vocab[w] = 1; }); });
    var extra = tokens([s.plain_summary || "", (s.actors || []).join(" "), (s.reasons || []).map(function (r) { return r.short + " " + r.reason; }).join(" ")].join(" "));
    var wide = {}; extra.forEach(function (w) { wide[w] = 1; });
    Object.keys(vocab).forEach(function (w) { df[w] = (df[w] || 0) + 1; });
    docs.push({ s: s, fields: fields, vocab: vocab, wide: wide });
  });
  var N = docs.length;
  function w(t) { return Math.log(1 + N / (df[t] || 0.5)); }
  function wsum(list) { var x = 0; list.forEach(function (t) { x += w(t) * w(t); }); return Math.sqrt(x) || 1; }

  function match(text, limit) {
    var ctx = parse(text), strip = " " + norm(text) + " ";
    ctx.found.forEach(function (n) { strip = strip.replace(" " + n + " ", " "); });
    var q = tokens(strip);
    if (!q.length) return { context: ctx, results: [] };
    var qn = wsum(q), scored = [];
    docs.forEach(function (d) {
      var best = 0;
      d.fields.forEach(function (f, i) {
        if (!f.length) return;
        var dot = 0, set = {};
        f.forEach(function (t) { set[t] = 1; });
        q.forEach(function (t) { if (set[t]) dot += w(t) * w(t); });
        if (!dot) return;
        var sc = dot / (qn * wsum(f)) * (i === 0 ? 1.1 : 1);
        if (sc > best) best = sc;
      });
      var cov = 0, tot = 0;
      q.forEach(function (t) { var x = w(t); tot += x; if (d.vocab[t]) cov += x; else if (d.wide[t]) cov += x * 0.5; });
      var score = best * 0.65 + (cov / tot) * 0.35;
      if (d.s.status === "built") score *= 1.08;
      if (best > 0 || cov / tot >= 0.5) scored.push({ id: d.s.id, score: score });
    });
    scored.sort(function (a, b) { return b.score - a.score; });
    var top = scored.length ? scored[0].score : 0;
    var results = scored.filter(function (r) { return r.score >= 0.18 && r.score >= top * 0.45; }).slice(0, limit || 8);
    return { context: ctx, results: results };
  }
  return { parse: parse, match: match, tokens: tokens };
}

var api = { build: build, tokens: tokens };
if (typeof module !== "undefined" && module.exports) module.exports = api; else root.WhySearch = api;
})(typeof window !== "undefined" ? window : this);
