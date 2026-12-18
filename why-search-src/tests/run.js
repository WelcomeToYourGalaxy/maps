/* node tests/run.js : runs the test questions against the library, the same way the page does. */
const fs = require("fs"), path = require("path");
const src = path.join(__dirname, "..");
const W = require(path.join(src, "search.js"));
const meta = JSON.parse(fs.readFileSync(path.join(src, "library/_meta.json")));
let sits = [];
for (const d of meta.domains) sits = sits.concat(JSON.parse(fs.readFileSync(path.join(src, "library", d.file))).situations);
const eng = W.build(sits, JSON.parse(fs.readFileSync(path.join(src, "countries.json"))));
const by = {}; sits.forEach(s => by[s.id] = s);
let fail = 0;
for (const t of JSON.parse(fs.readFileSync(path.join(__dirname, "questions.json")))) {
  const r = eng.match(t.q, 8), top = r.results[0] && r.results[0].id, c = r.context, probs = [];
  if (t.want === null) { if (top) probs.push("expected no match, got " + top); }
  else if (t.want && top !== t.want) probs.push("top is " + top + (top ? " (" + by[top].title + ")" : "") + ", wanted " + t.want + "; rank " + (r.results.findIndex(x => x.id === t.want) + 1));
  if (t.wantTitle && !(top && by[top].title.toLowerCase().includes(t.wantTitle.toLowerCase()))) probs.push("top is " + (top ? by[top].title : "none") + ", wanted title with: " + t.wantTitle);
  for (const k of ["country", "level", "branch"]) if (t[k] && c[k] !== t[k]) probs.push(k + " read as " + c[k] + ", wanted " + t[k]);
  if (probs.length) { fail++; console.log("FAIL  " + t.q + "\n      " + probs.join("\n      ")); } else console.log("ok    " + t.q);
}
console.log(fail ? fail + " failed" : "all passed");
process.exit(fail ? 1 : 0);
