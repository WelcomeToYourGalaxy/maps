/* ---------- reading the story aloud, with the voices built into the reader's browser ---------- */
const RD = { on: false, sex: "f", tok: 0 };
const RD_F = /female|samantha|victoria|karen|moira|tessa|fiona|susan|hazel|zira|jenny|aria|sonia|libby|serena|allison|ava\b|kate|catherine|emma|amy|joanna|salli|kendra|kimberly|ivy|google us english|google uk english female|michelle|natasha|clara|veena|sara/i;
const RD_M = /\bmale\b|daniel|alex\b|fred|david|mark\b|george|guy\b|ryan|tom\b|oliver|aaron|arthur|james|brian|matthew|joey|justin|russell|thomas|google uk english male|gordon|rishi|lee\b|christopher|eric\b|roger|william/i;
function rdVoice() {
  const all = speechSynthesis.getVoices(), en = all.filter((v) => /^en/i.test(v.lang)), pool = en.length ? en : all;
  const want = RD.sex === "f" ? RD_F : RD_M, not = RD.sex === "f" ? RD_M : RD_F;
  return pool.find((v) => want.test(v.name) && !(RD.sex === "f" && /\bmale\b/i.test(v.name) && !/female/i.test(v.name))) || pool.find((v) => !not.test(v.name)) || pool[0] || null;
}
function rdPlain(h) { const t = document.createElement("div"); t.innerHTML = String(h || "").replace(/<br\s*\/?>/gi, " "); return t.textContent.replace(/×/g, "close button").replace(/\s+/g, " ").trim(); }
function rdEssay() {
  const sel = S.sel; if (!sel || sel[0] !== "m" || !$("#det").classList.contains("open")) return null;
  return MBY[sel[1]] || null;
}
function rdText() {
  const m = rdEssay();
  if (m) return "Reference library. " + m.title + ". " + (m.scale ? "The evidence: " + m.scale + ". " : "") + rdPlain(m.summary) + (m.why && $("#det details.why[open]") ? " What the evidence does not show, and the other side. " + rdPlain(m.why) : "");
  const f = STORY.f; if (!f) return "";
  if (TL.phase === "intro" || TL.seg < 0) return "Chapter " + (f.i + 1) + ". " + f.title + ". " + rdPlain(f.sum) + (f.steps.length && f.bridge ? " " + rdPlain(f.bridge) : "");
  const s = STORY.steps[TL.seg]; return s ? rdPlain(s.cap) + ". " + rdPlain(s.t) : "";
}
function rdNext() {
  if (rdEssay()) { rdStop(); return; }
  const f = STORY.f; if (!RD.on || !f) return;
  if (TL.phase === "intro" || TL.seg < 0) { if (f.steps.length) { hideChap(); showStep(0); return; } }
  else if (TL.seg + 1 < STORY.steps.length) { showStep(TL.seg + 1); return; }
  const nx = FLOWS[f.i + 1]; if (nx) openFlow(nx.id, true, false); else rdStop();
}
function rdSpeak() {
  if (!RD.on) return; const txt = rdText(); if (!txt) return;
  if (TL.playing) pauseTL();
  const tok = ++RD.tok; speechSynthesis.cancel();
  const parts = txt.replace(/([.!?]["')\]]?)\s+(?=[A-Z"'(])/g, "$1\u0001").split("\u0001").filter((x) => x.trim()); const v = rdVoice(); let i = 0;
  const say = () => {
    if (tok !== RD.tok || !RD.on) return;
    if (i >= parts.length) { setTimeout(() => { if (tok === RD.tok) rdNext(); }, 700); return; }
    const u = new SpeechSynthesisUtterance(parts[i++].trim()); if (v) { u.voice = v; u.lang = v.lang; }
    u.rate = Math.max(0.8, Math.min(1.4, 0.98 * (STORY.speed || 1)));
    if (v && !(RD.sex === "f" ? RD_F : RD_M).test(v.name)) u.pitch = RD.sex === "f" ? 1.2 : 0.75;
    u.onend = say; u.onerror = (e) => { if (e.error !== "interrupted" && e.error !== "canceled") say(); };
    speechSynthesis.speak(u);
  };
  setTimeout(say, 350);
}
function rdStop() { RD.on = false; RD.tok++; try { speechSynthesis.cancel(); } catch (e) {} const b = $("#rdBtn"); if (b) { b.classList.remove("on"); b.innerHTML = "&#128266;&nbsp; Read aloud"; } }
function wireRD() {
  if (!("speechSynthesis" in window)) { $("#rd").classList.add("none"); return; }
  try { speechSynthesis.getVoices(); speechSynthesis.onvoiceschanged = () => {}; } catch (e) {}
  $("#rdBtn").addEventListener("click", () => {
    if (RD.on) { rdStop(); return; }
    RD.on = true; $("#rdBtn").classList.add("on"); $("#rdBtn").innerHTML = "&#9632;&nbsp; Stop reading";
    if (rdEssay()) rdSpeak(); else if (!STORY.f) openFlow(FLOWS[0].id, true, false); else rdSpeak();
  });
  $$("#rd [data-rd]").forEach((b) => b.addEventListener("click", () => { RD.sex = b.dataset.rd; $$("#rd [data-rd]").forEach((x) => x.classList.toggle("on", x === b)); if (RD.on) rdSpeak(); }));
  window.addEventListener("beforeunload", () => { try { speechSynthesis.cancel(); } catch (e) {} });
}
