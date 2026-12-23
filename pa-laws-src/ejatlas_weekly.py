#!/usr/bin/env python3
"""
EJAtlas cases inside or touching a protected area, for the "Conflicts
recorded inside and beside protected areas" row of invasion-of-nonhumans.html.

Once a week (.github/workflows/pa-ejatlas.yml), with no person or AI:

1. Reads every case on the Global Environmental Justice Atlas's public map
   (https://ejatlas.org/api/v1/conflicts/?format=geojson, the file EJAtlas's
   own map reads).
2. Tests each case's point against the World Database on Protected Areas
   (public release, UNEP-WCMC and IUCN, Protected Planet): inside an area's
   boundary, or within 1 km of it (measured on the globe, WGS84). Areas the
   database gives only as a point are tested for "within 1 km" of that point.
   Only cases that are new, have moved, or were tested against an older
   monthly release are tested; when none are, the database is not downloaded.
3. Writes pa-laws/ejatlas_pa.json: for each case inside or within 1 km, the
   protected areas it falls in or beside (id, name, designation, IUCN
   category, protected area or OECM, distance). Nothing else of EJAtlas's is
   kept: the map reads the cases' names, kinds and case sheets from EJAtlas
   live, so the repository holds no copy of the atlas.
   pa-laws/ejatlas_state.json keeps where each case stood when last tested
   and the day it was first seen here.

The database's terms do not allow passing on its shapes; only an area's id,
name, designation and IUCN category are kept (as in culprits-tiles-more's
mines and oil and gas rows, whose helper lib/nhwdpa.py this uses).

  python3 pa-laws-src/ejatlas_weekly.py pa-laws
  EJATLAS_RETEST=1 tests every case again.
"""
import datetime, gc, json, os, pathlib, sys, tempfile, time, urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "lib"))
import nhcommon as nh  # noqa: E402
import nhwdpa  # noqa: E402

FEED = "https://ejatlas.org/api/v1/conflicts/?format=geojson"
NEAR_KM = 1.0
REACH = 0.1        # degrees searched around each case before measuring (1 km is under 0.06 degrees up to 80 degrees north or south)
MAX_AREAS = 12     # areas listed per case; the count of the rest is kept
WANT = ("pa_id", "pa_name", "pa_desig", "pa_iucn", "pa_def")


def today():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")


def get_feed():
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(FEED, headers=nh.UA)
            with urllib.request.urlopen(req, timeout=300) as r:
                d = json.loads(r.read().decode("utf-8"))
            feats = d.get("features") or []
            if len(feats) < 1000:
                raise RuntimeError(f"the feed returned only {len(feats)} cases")
            return feats
        except Exception as e:
            last = e
            time.sleep(30 * (attempt + 1))
    raise RuntimeError(f"EJAtlas feed failed: {last}")


def load(path, default):
    try:
        return json.loads(pathlib.Path(path).read_text())
    except Exception:
        return default


def clean(v):
    if v is None:
        return None
    try:
        if v != v:
            return None
    except Exception:
        pass
    s = str(v).strip()
    return s.removesuffix(".0") if s else None


def test(cases, work, log=print):
    """cases: [(id, lon, lat)]. Streams the database batch by batch, holding
    no outlines beyond each batch. Returns ({id: [[pa_id, name, desig, iucn,
    pa_or_oecm, km, "point" or ""], ...]}, file name, layers read)."""
    import numpy as np
    import shapely
    from pyproj import Geod
    geod = Geod(ellps="WGS84")
    ids = [c[0] for c in cases]
    pts = shapely.points(np.array([[c[1], c[2]] for c in cases], float))
    tree = shapely.STRtree(pts)
    found = {}   # case index -> {pa_id: row}
    stats = {"batches": 0, "pairs": 0}

    def add(ci, row):
        d = found.setdefault(int(ci), {})
        k = row[0] or f"{row[1]}|{row[2]}"
        if k not in d or row[5] < d[k][5]:
            d[k] = row

    def each(kind, df):
        geoms = np.asarray(df.geometry.values)
        try:
            gi, pi = tree.query(geoms, predicate="dwithin", distance=REACH)
        except Exception:
            geoms = shapely.make_valid(geoms)
            gi, pi = tree.query(geoms, predicate="dwithin", distance=REACH)
        stats["batches"] += 1
        if not len(gi):
            return
        stats["pairs"] += len(gi)
        cols = {k: df[k].values if k in df.columns else [None] * len(df) for k in WANT}
        ok = ~shapely.is_empty(geoms[gi]) & ~shapely.is_missing(geoms[gi])
        gi, pi = gi[ok], pi[ok]
        G, Pt = geoms[gi], pts[pi]
        km = np.full(len(gi), np.inf)
        if kind == "poly":
            try:
                ins = shapely.intersects(G, Pt)
            except Exception:
                G = shapely.make_valid(G)
                ins = shapely.intersects(G, Pt)
            km[ins] = 0.0
        rest = np.where(km != 0)[0]
        if len(rest):
            try:
                ln = shapely.shortest_line(Pt[rest], G[rest])
            except Exception:
                G = shapely.make_valid(G)
                ln = shapely.shortest_line(Pt[rest], G[rest])
            xy = shapely.get_coordinates(ln).reshape(-1, 2, 2)
            km[rest] = np.asarray(geod.inv(xy[:, 0, 0], xy[:, 0, 1], xy[:, 1, 0], xy[:, 1, 1])[2]) / 1000
        for j in np.where(km <= NEAR_KM)[0]:
            a, b = gi[j], pi[j]
            add(b, [clean(cols["pa_id"][a]), clean(cols["pa_name"][a]), clean(cols["pa_desig"][a]), clean(cols["pa_iucn"][a]),
                    clean(cols["pa_def"][a]), round(float(km[j]), 3), "point" if kind == "point" else ""])

    u, tried = nhwdpa.url()
    if not u:
        raise RuntimeError("no WDPA download found at Protected Planet; tried " + "; ".join(tried[:10]))
    z = nh.download(u, pathlib.Path(work) / u.rsplit("/", 1)[-1], "WDPA")
    _, _, used = nhwdpa.read(z, work, WANT, each=each)
    log(f"ejatlas: {stats['batches']} batches read, {stats['pairs']:,} case and area pairs measured")
    if os.environ.get("EJATLAS_KEEP_WDPA") != "1":
        pathlib.Path(z).unlink(missing_ok=True)
    gc.collect()
    out = {}
    for ci, d in found.items():
        rows = sorted(d.values(), key=lambda r: (r[5], str(r[1] or "")))
        out[str(ids[ci])] = rows
    return out, u.rsplit("/", 1)[-1], used


def main():
    outdir = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "pa-laws")
    outdir.mkdir(parents=True, exist_ok=True)
    f_pa, f_state = outdir / "ejatlas_pa.json", outdir / "ejatlas_state.json"
    old = load(f_pa, {})
    state = load(f_state, {"tested": {}, "seen": {}, "wdpa": None})
    feats = get_feed()
    now = today()
    cases = {}
    for f in feats:
        p, g = f.get("properties") or {}, f.get("geometry") or {}
        c = g.get("coordinates") or []
        if p.get("id") is None or g.get("type") != "Point" or len(c) < 2:
            continue
        try:
            x, y = float(c[0]), float(c[1])
        except (TypeError, ValueError):
            continue
        if not (-180 <= x <= 180 and -90 <= y <= 90):
            continue
        cases[str(p["id"])] = (round(x, 6), round(y, 6))
    print(f"ejatlas: {len(feats):,} cases in the feed, {len(cases):,} with a usable point", flush=True)

    seen = {k: v for k, v in state.get("seen", {}).items() if k in cases}
    first_run = not seen
    for k in cases:
        seen.setdefault(k, "before " + now if first_run else now)

    try:
        current, _ = nhwdpa.url()
        current = current.rsplit("/", 1)[-1] if current else None
    except Exception:
        current = None
    tested = state.get("tested", {})
    retest_all = os.environ.get("EJATLAS_RETEST") == "1" or (current and current != state.get("wdpa"))
    todo = [k for k, xy in cases.items() if retest_all or tested.get(k) != list(xy)]
    matches = {k: v for k, v in (old.get("cases") or {}).items() if k in cases and k not in todo}
    print(f"ejatlas: {len(todo):,} cases to test against {current or 'the database'}"
          f"{' (new monthly release or asked: every case)' if retest_all else ''}", flush=True)

    err, wdpa, used = None, state.get("wdpa"), []
    if todo:
        work = pathlib.Path(os.environ.get("EJATLAS_WORK") or os.environ.get("RUNNER_TEMP") or tempfile.mkdtemp()) / "ejatlas"
        work.mkdir(parents=True, exist_ok=True)
        try:
            got, wdpa, used = test([(k, *cases[k]) for k in todo], work, log=lambda t: print(t, flush=True))
            matches.update(got)
            for k in todo:
                tested[k] = list(cases[k])
        except Exception as e:
            err = str(e)[:800]
            print(f"ejatlas: testing failed, last week's results kept: {err}", flush=True)
    tested = {k: v for k, v in tested.items() if k in cases}

    out = {}
    for k in sorted(matches, key=lambda s: int(s) if s.isdigit() else 0):
        rows = matches[k]
        if not rows:
            continue
        out[k] = rows[:MAX_AREAS] + ([["+", len(rows) - MAX_AREAS]] if len(rows) > MAX_AREAS else [])
    inside = sum(1 for r in out.values() if any(x[0] != "+" and x[5] == 0 for x in r))
    meta = {
        "made": now,
        "feed": FEED,
        "wdpa": wdpa,
        "near_km": NEAR_KM,
        "cases_in_feed": len(feats),
        "cases_read": len(cases),
        "kept": len(out),
        "inside": inside,
        "within_1km_only": len(out) - inside,
        "untested": len([k for k in cases if tested.get(k) != list(cases[k])]),
        "new_this_run": [k for k in out if seen.get(k) == now],
        "error": err,
        "source": "Global Environmental Justice Atlas (ejatlas.org), CC BY-NC-SA 3.0; protected areas: UNEP-WCMC and IUCN, Protected Planet, World Database on Protected Areas",
        "cases": out,
        "seen": {k: seen[k] for k in out},
    }
    f_pa.write_text(json.dumps(meta, ensure_ascii=False, separators=(",", ":")))
    f_state.write_text(json.dumps({"wdpa": wdpa, "made": now, "tested": tested, "seen": seen, "layers_read": used},
                                  ensure_ascii=False, separators=(",", ":")))
    print(f"ejatlas: {len(out):,} cases inside or within {NEAR_KM:g} km of a protected area ({inside:,} inside); "
          f"{meta['untested']:,} not yet tested", flush=True)
    if err and not old:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
