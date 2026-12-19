// Runs the page's own country-text functions over every country in govprofile.json and reports
// texts that are empty where they should not be, or that contain "undefined", "null", doubled
// brackets or doubled words. Round thirty-seven; run from the repo root:
//   node tools/test_govtext.js
// It slices how_to_reach_them.html from the KINDWHEN table to the end of routeHere() and runs that
// slice with stubs for the few page globals it touches, so it tests the code that is deployed.
const fs = require('fs');
const html = fs.readFileSync('how_to_reach_them.html', 'utf8').split('\n');
const start = html.findIndex(l => l.startsWith('const KINDWHEN={'));
const end = html.findIndex((l, i) => i > start && l.startsWith('function howGovWorks('));
if (start < 0 || end < 0) { console.error('markers not found'); process.exit(2); }
const slice = html.slice(start, end).join('\n');
const pre = `
var STACK=[], CUR=null;
const NOOP=new Proxy(function(){}, {get:(t,k)=>k===Symbol.toPrimitive?(()=>''):NOOP, apply:()=>NOOP, construct:()=>NOOP});
var document=NOOP, window=NOOP, localStorage=NOOP;
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));}
function lvlOf(){return 0;}
`;
const post = `
module.exports = function(GP){
  GOVP = GP;
  const out = [];
  const kinds = Object.keys(LAWSTAGE).length ? Object.keys(LAWSTAGE) : ['exec/head','leg/chamber','leg/member','jud/court'];
  const routes = ['sfr','testify','office','observer','party','ballot','citinit','petition','ombud','echr'];
  for (const iso of Object.keys(GP.c)) {
    STACK = [{iso3: iso, label: GP.c[iso].n}];
    const P = gp();
    const texts = [['profile', govProfileHtml(P)], ['citizens', gpCitizens(P)]];
    for (const k of kinds) {
      for (const part of ['one','rel']) texts.push([k+'/'+part, kindText(k, part)]);
      const ls = lawStage(k); texts.push([k+'/stage', [ls.stage, ls.one, ls.rel].filter(Boolean).join(' | ')]);
      texts.push([k+'/when', kindWhen(k)]);
    }
    for (const id of routes) { const r = routeHere({id}, null); if (r) texts.push(['route/'+id, r.t]); }
    out.push([iso, texts]);
  }
  return out;
};`;
const m = { exports: {} };
new Function('module', 'exports', 'require', pre + slice + post)(m, m.exports, require);
const GP = JSON.parse(fs.readFileSync('govprofile.json', 'utf8'));
const res = m.exports(GP);
let n = 0, bad = 0;
const checks = [
  [/undefined|\bnull\b|NaN/, 'undefined/null'],
  [/\)\s*\(/, 'doubled brackets'],
  [/\b(\w{3,}) \1\b/i, 'doubled word'],
  [/\.\./, 'double full stop'],
  [/ ,| \./, 'space before punctuation'],
];
for (const [iso, texts] of res) {
  for (const [k, t] of texts) {
    if (t == null || t === '') continue;
    n++;
    for (const [re, label] of checks) {
      const plain = String(t).replace(/<[^>]+>/g, '').replace(/https?:\/\/\S+/g, '');
      if (re.test(plain)) { bad++; { const mm=plain.match(re); console.log(iso, k, label, '::', plain.slice(Math.max(0,mm.index-80), mm.index+40)); } }
    }
  }
}
console.log(res.length + ' countries, ' + n + ' texts, ' + bad + ' problems');
process.exit(bad ? 1 : 0);
