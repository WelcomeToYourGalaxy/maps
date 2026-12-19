function openGroup(i) {
  const d = D.ba.pts[i]; if (!d) return;
  const nt = d[5] >= 0 ? (D.gnotes || [])[d[5]] : null;
  let h = '<div class="hp-k">Named criminal group</div><h3>' + esc(d[3]) + '</h3><div class="hp-sub">' + esc(d[4]) + '</div>';
  if (nt) h += '<div class="hp-h">' + esc(nt.t) + (nt.w ? ' · ' + esc(nt.w) : '') + '</div><div class="hp-desc">' + esc(nt.d) + '</div>' + (nt.c ? '<div class="hp-src">' + esc(nt.c) + '</div>' : '');
  h += '<div class="desc">A group appears on this map because an official body or a research institute has named it. That is not evidence about any one person.</div>';
  show('<div class="hp">' + h + '</div>', ["g", i]);
}
function openRoute(i) {
  const r = (D.rnotes || [])[i]; if (!r) return;
  let h = '<div class="hp-k">Trafficking route</div><h3>' + esc(r.n) + '</h3>';
  if (r.d) h += '<div class="hp-desc">' + esc(r.d) + '</div>';
  if (r.c) h += '<div class="hp-src">' + esc(r.c) + '</div>';
  show('<div class="hp">' + h + '</div>', ["r", i]);
}
