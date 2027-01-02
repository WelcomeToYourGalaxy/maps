/* ---------- the On the map box: the launch sites, then every organisation and person in one list of kinds, then the laws ---------- */
const orgCol = (i) => typeCol(TYPES[i][0]);   // D.pts keep the number of their kind in TYPES
function schCol() { const m = ["match", ["get", "g"]]; TYPES.forEach((t, i) => { if (i) m.push(i, orgCol(i)); }); m.push(orgCol(0)); return m; }
function ptgSet() { const f = ["!", ["in", ["get", "g"], ["literal", TYPES.map((t, i) => i).filter((i) => S.off[TYPES[i][0]])]]]; ["schools", "school-lab"].forEach((l) => { if (map.getLayer(l)) map.setFilter(l, f); }); }
const orgTip = (n, k, where) => '<b>' + esc(n) + '</b><br><span class="mute">' + esc(k) + (where ? '<br>' + esc(where) : '') + '<br>Click for more.</span>';
function schoolHtml(p) { return orgTip(p.n || "Unnamed", TYPES[p.g][1], [p.h, p.c].filter(Boolean).join(", ")); }
function playHtml(k) { const p = PBY[k]; return orgTip(p.n, p.role || TYPES[TYPE_I[p.t]][1], p.role ? PBY[p.org].n : [p.city, p.c].filter((x, i, l) => x && l.indexOf(x) === i).join(", ")); }
function orgMark(sel) { const g = map.getSource("lawhi"), p = sel && sel[0] === "o" ? D.pts[sel[1]] : null; if (g) g.setData(FC(p ? [ptF([p[0], p[1]], { n: "" })] : [])); }
function buildLeg() {
  const cnt = {}, pc = [0, 0, 0, 0], num = (n) => '<span class="n" style="margin-left:auto">' + n.toLocaleString("en") + '</span>'; PLAY.forEach((p) => { cnt[p.t] = (cnt[p.t] || 0) + 1; }); D.pts.forEach((p) => { const t = TYPES[p[6]][0]; cnt[t] = (cnt[t] || 0) + 1; }); PORTS.forEach((p) => pc[p.st]++);
  const lay = (k, sw, t, n) => '<label class="chk"><input type="checkbox" data-lay="' + k + '"' + (S[k] ? " checked" : "") + '>' + sw + t + ' ' + num(n) + '</label>';
  const sub = (k, t, n, d) => '<label class="chk sub2"><input type="checkbox" data-lay="' + k + '"' + (S[k] ? " checked" : "") + '>' + t + ' ' + num(n) + '</label><div class="desc ind">' + d + '</div>';
  let h = lay("ports", '<span class="sw pad" style="background:' + portSw(0) + '"></span>', "Every spaceport in the world", PORTS.length) +
    '<div class="desc">' + PST.map((g, i) => '<span style="display:flex;align-items:center"><i class="sw pad' + (i === 2 ? ' o' : '') + '" style="background:' + (i === 2 ? 'var(--accent-hi)' : portSw(i)) + '"></i>' + esc(g) + num(pc[i]) + '</span>').join("") + 'Every launch site on the public record, used or not. Click one for the launches booked from there.</div>' +
    lay("ba", '<span class="sw dot" style="background:transparent;border:1.5px solid var(--accent-hi)"></span>', "Where rockets leave from", D.ba.total) +
    '<div class="desc">A ring around each spaceport that has put something into orbit, bigger for more launches since 1957. Hover for the count.</div>' +
    '<label class="chk sub2"><input type="checkbox" id="portOnly"' + (S.portOnly ? " checked" : "") + '>Show only the spaceports</label><div class="desc ind">Hides every other point, ring and line.</div>' +
    lay("players", '<span class="sw dot" style="background:' + P.fam[0] + '"></span>', "Organisations and people", PLAY.length + D.pts.length);
  D.fam.forEach((f, i) => { const ks = TYPES.filter((t) => t[3] === i), on = ks.some((t) => !S.off[t[0]]), n = ks.reduce((a, t) => a + (cnt[t[0]] || 0), 0);
    h += '<button type="button" class="fam' + (on ? " on" : "") + '" data-fam="' + i + '" aria-pressed="' + on + '"><i class="sw dot' + (i === 5 ? ' pr' : '') + '" style="--rc:' + P.fam[i] + '"></i>' + esc(f) + num(n) + '</button>' +
      (ks.length > 1 ? '<div class="fchips">' + ks.map((t) => '<span class="fc' + (S.off[t[0]] ? "" : " on") + '" data-t="' + t[0] + '" data-tip="' + esc(t[2]) + '">' + esc(t[1]) + '<span class="n">' + (cnt[t[0]] || 0) + '</span></span>').join("") + '</div>' : ''); });
  h += '<div class="desc">Click a heading or a kind to hide or show it. Double-click a kind to show only that one. A larger dot marks a body with a main part in the industry. People are rings beside the body they lead or work for.</div>' +
    sub("bigOnly", "Show only the largest bodies and people", PLAY.filter((p) => !p.sm).length, "Hides the small dots, and the smaller agencies, firms and sites among the large ones.") +
    sub("topOnly", "Show only the bodies with the most weight", PLAY.filter((p) => p.top).length, "The agencies with the largest budgets, the companies that build the rockets and landers, and the people at the head of each.") +
    lay("laws", '<span class="sw dmd" style="background:' + lawCol() + '"></span>', "Space laws", LAWS.length) +
    '<div class="desc">A diamond at each place where a space law was made or a case decided, bigger where there were more. Click one to read. The <i>Space law</i> button lists them all.</div>';
  $("#legBody").innerHTML = h; visLay();
  $("#portOnly").addEventListener("change", (e) => { setPortOnly(e.target.checked); if (e.target.checked && !STORY.f) wholeWorld(); });
  $$("#legBody [data-lay]").forEach((c) => c.addEventListener("change", () => layTick(c.dataset.lay, c.checked)));
  const redo = () => { setPlayers(); ptgSet(); const b = $("#legBody"), y = b.scrollTop, bx = $("#legBox").scrollTop; buildLeg(); b.scrollTop = y; $("#legBox").scrollTop = bx; };
  $$("#legBody .fam").forEach((b) => b.addEventListener("click", () => { const ks = TYPES.filter((t) => t[3] === +b.dataset.fam), on = ks.some((t) => !S.off[t[0]]); ks.forEach((t) => { S.off[t[0]] = on; }); tip(null); redo(); }));
  $$("#legBody .fc").forEach((el) => { let tmr = null; const k = el.dataset.t;
    el.addEventListener("click", () => { clearTimeout(tmr); tmr = setTimeout(() => { S.off[k] = !S.off[k]; redo(); }, 220); });
    el.addEventListener("dblclick", () => { clearTimeout(tmr); const only = TYPES.every((t) => t[0] === k ? !S.off[t[0]] : S.off[t[0]]); TYPES.forEach((t) => { S.off[t[0]] = only ? false : t[0] !== k; }); redo(); });
    el.addEventListener("mouseenter", (e) => tip('<span class="mute">' + esc(el.dataset.tip) + '</span>', e.clientX, e.clientY)); el.addEventListener("mouseleave", () => tip(null)); });
}
