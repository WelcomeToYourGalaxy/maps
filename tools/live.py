#!/usr/bin/env python3
"""Keeps the files that update automatically out of the repository's history.

Why: every automatic update that is committed stays in the repository for
good, even after the next update replaces it. A file of 2 MB that updates
daily adds about 700 MB a year. This script stores each job's latest output
as one file attached to the release "live-data" instead (release files are
not counted in the repository's size, and replacing one leaves nothing
behind). The site is then put together by .github/workflows/pages.yml:
the repository's files, with the latest outputs laid over them, so every
address on the site stays the same.

It switches itself on. While the repository's Pages setting is "Deploy from
a branch", `pull` reports mode=legacy and the jobs commit as they always
did. Once the setting is "GitHub Actions", `pull` reports mode=release and
the jobs call `push` instead of committing.

  live.py mode                     print release or legacy
  live.py pull NAME PATH...        (in a job, before its script) lay the
                                   latest outputs under PATH... over the
                                   checkout; writes mode=... to GITHUB_OUTPUT
  live.py push NAME PATH...        (after the script) store what differs
                                   from the repository under PATH... and
                                   ask for the site to be rebuilt
  live.py overlay                  (in pages.yml) lay every job's latest
                                   outputs over a full checkout

Rules, the same in pull and overlay:
- A stored file replaces the repository's copy only if that copy is still
  the one the job started from. If someone has since committed a new
  version by hand, the hand-made one is used until the job next runs.
- When two jobs have stored the same path, the one stored last is used.
- A file a job deleted from a folder it owns is removed, on the same terms.

Needs the `gh` command and GH_TOKEN (the workflow's own token is enough:
contents write; pages read; actions write to ask for the rebuild).
"""
import hashlib, io, json, os, subprocess, sys, tarfile, tempfile, time

TAG = "live-data"
PREFIX = "live-"
SUFFIX = ".tar.gz"
MANIFEST = ".live-manifest.json"
PAGES_WORKFLOW = "pages.yml"
SKIP_DIRS = {".git", "__pycache__", "node_modules"}


def log(*a):
    print("[live]", *a, flush=True)


def repo():
    r = os.environ.get("GITHUB_REPOSITORY")
    if not r:
        sys.exit("GITHUB_REPOSITORY is not set")
    return r


def gh(*args, check=True, tries=3):
    """Run gh; returns (code, stdout, stderr). Retries anything but a 404."""
    last = None
    for i in range(tries):
        p = subprocess.run(["gh", *args], capture_output=True, text=True)
        last = p
        if p.returncode == 0:
            return 0, p.stdout, p.stderr
        blob = (p.stdout + p.stderr).lower()
        if "404" in blob or "not found" in blob:
            return 404, p.stdout, p.stderr
        if i < tries - 1:
            time.sleep(4 * (i + 1))
    if check:
        sys.exit("gh %s failed: %s" % (" ".join(args[:3]), (last.stderr or last.stdout).strip()[:400]))
    return last.returncode, last.stdout, last.stderr


def mode():
    m = os.environ.get("LIVE_MODE")
    if m in ("release", "legacy"):
        return m
    code, out, _ = gh("api", "repos/%s/pages" % repo(), "--jq", ".build_type", check=False)
    return "release" if code == 0 and out.strip() == "workflow" else "legacy"


def set_output(k, v):
    f = os.environ.get("GITHUB_OUTPUT")
    if f:
        with open(f, "a") as fh:
            fh.write("%s=%s\n" % (k, v))


# ---------- git side

def head_tree(paths=None):
    """{path: blob sha} for HEAD, under the given paths (all when None)."""
    cmd = ["git", "ls-tree", "-r", "-z", "HEAD"]
    if paths:
        cmd += ["--"] + list(paths)
    p = subprocess.run(cmd, capture_output=True)
    if p.returncode != 0:
        sys.exit("git ls-tree failed: " + p.stderr.decode()[:300])
    out = {}
    for rec in p.stdout.split(b"\0"):
        if not rec:
            continue
        meta, name = rec.split(b"\t", 1)
        mode_, typ, sha = meta.split()
        if typ == b"blob":
            out[name.decode("utf8", "surrogateescape")] = sha.decode()
    return out


def is_sparse():
    p = subprocess.run(["git", "config", "--get", "core.sparseCheckout"], capture_output=True, text=True)
    return p.stdout.strip().lower() == "true"


def blob_sha(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def under(path, roots):
    for r in roots:
        r = r.strip("/")
        if r in ("", "."):
            return True
        if path == r or path.startswith(r + "/"):
            return True
    return False


def safe(path):
    return bool(path) and not path.startswith("/") and ".." not in path.split("/") and not path.startswith(".git/")


def walk(roots):
    for r in roots:
        r = r.rstrip("/") or "."
        if os.path.isfile(r) and not os.path.islink(r):
            yield os.path.normpath(r).replace(os.sep, "/")
        elif os.path.isdir(r):
            for d, dirs, files in os.walk(r):
                dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
                for f in files:
                    p = os.path.join(d, f)
                    if os.path.islink(p) or f == MANIFEST:
                        continue
                    yield os.path.normpath(p).replace(os.sep, "/")


# ---------- the store

def list_assets():
    """Newest stored file per job: {name: (asset name, stamp)}. {} if none yet."""
    code, out, err = gh("api", "repos/%s/releases/tags/%s" % (repo(), TAG))
    if code == 404:
        return {}, []
    best, every = {}, []
    for a in json.loads(out).get("assets", []):
        n = a["name"]
        if not (n.startswith(PREFIX) and n.endswith(SUFFIX)) or a.get("state", "uploaded") != "uploaded":
            continue
        core = n[len(PREFIX):-len(SUFFIX)]
        name, _, stamp = core.rpartition("-")
        if not name or not stamp.isdigit():
            continue
        every.append((name, int(stamp), n))
        if name not in best or int(stamp) > best[name][1]:
            best[name] = (n, int(stamp))
    return best, every


def fetch_bundle(asset, into):
    code, out, err = gh("release", "download", TAG, "-R", repo(), "-p", asset, "-D", into, "--clobber")
    if code != 0:
        sys.exit("could not download %s: %s" % (asset, err.strip()[:300]))
    return os.path.join(into, asset)


def read_bundle(path):
    tf = tarfile.open(path, "r:gz")
    man = json.load(tf.extractfile(MANIFEST))
    return tf, man


def collect(roots, tmp):
    """Every job's stored entries under roots: best (newest) entry per path."""
    best, _ = list_assets()
    files, deleted, tars = {}, {}, {}
    for name, (asset, stamp) in sorted(best.items()):
        tf, man = read_bundle(fetch_bundle(asset, tmp))
        tars[name] = tf
        for p, e in man.get("files", {}).items():
            if safe(p) and under(p, roots) and (p not in files or e["t"] > files[p]["t"]):
                files[p] = dict(e, job=name)
        for p, e in man.get("deleted", {}).items():
            if safe(p) and under(p, roots) and (p not in deleted or e["t"] > deleted[p]["t"]):
                deleted[p] = dict(e, job=name)
    return files, deleted, tars


def apply(roots, allow_delete):
    """Lay stored outputs over the working tree. Returns {path: entry} applied."""
    head = head_tree()
    applied, skipped, removed = {}, 0, 0
    with tempfile.TemporaryDirectory() as tmp:
        files, deleted, tars = collect(roots, tmp)
        for p, e in sorted(files.items()):
            d = deleted.get(p)
            if d and d["t"] > e["t"]:
                continue
            if head.get(p) != e.get("base"):
                skipped += 1          # committed by hand since the job last ran
                continue
            data = tars[e["job"]].extractfile(p).read()
            if hashlib.sha256(data).hexdigest() != e["sha256"]:
                sys.exit("stored copy of %s is damaged" % p)
            os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
            with open(p, "wb") as fh:
                fh.write(data)
            applied[p] = {"sha256": e["sha256"], "t": e["t"], "job": e["job"]}
        for p, d in sorted(deleted.items()):
            f = files.get(p)
            if f and f["t"] >= d["t"]:
                continue
            if head.get(p) != d.get("base"):
                continue
            if allow_delete and os.path.isfile(p):
                os.remove(p)
                removed += 1
            applied[p] = {"deleted": True, "t": d["t"], "job": d["job"]}
    log("laid over the checkout: %d files, %d removed, %d left as committed by hand" % (
        sum(1 for v in applied.values() if not v.get("deleted")), removed, skipped))
    return applied


def state_path(name):
    return os.path.join(os.environ.get("RUNNER_TEMP") or tempfile.gettempdir(), "live-state-%s.json" % name)


def cmd_pull(name, roots):
    m = mode()
    set_output("mode", m)
    log("mode:", m)
    if m != "release":
        return
    applied = apply(roots, allow_delete=not is_sparse())
    with open(state_path(name), "w") as fh:
        json.dump(applied, fh)


def cmd_push(name, roots):
    if mode() != "release":
        log("legacy mode: nothing to store (the job commits instead)")
        return
    try:
        with open(state_path(name)) as fh:
            state = json.load(fh)
    except FileNotFoundError:
        sys.exit("push without pull: run `live.py pull %s ...` before the job's script" % name)
    head = head_tree()
    now = int(time.time())
    files, blobs = {}, {}
    for p in walk(roots):
        with open(p, "rb") as fh:
            data = fh.read()
        if head.get(p) == blob_sha(data):
            continue                                  # same as the repository
        sha = hashlib.sha256(data).hexdigest()
        st = state.get(p)
        if st and st.get("sha256") == sha:
            if st["job"] != name:
                continue                              # another job's, untouched
            t = st["t"]
        else:
            t = now
        files[p] = {"base": head.get(p), "sha256": sha, "t": t}
        blobs[p] = data
    deleted = {}
    if not is_sparse():
        dir_roots = [r for r in roots if os.path.isdir(r.rstrip("/") or ".")]
        for p in head:
            if dir_roots and under(p, dir_roots) and not os.path.exists(p):
                st = state.get(p)
                if st and st.get("deleted") and st["job"] != name:
                    continue
                deleted[p] = {"base": head[p], "t": st["t"] if st and st.get("deleted") else now}
    mine_before = {p: v for p, v in state.items() if v.get("job") == name}
    same = (set(mine_before) == set(files) | set(deleted)
            and all(mine_before[p].get("sha256") == files[p]["sha256"] for p in files)
            and all(mine_before[p].get("deleted") for p in deleted))
    if same:
        log("nothing changed; nothing stored")
        set_output("stored", "false")
        return
    man = {"job": name, "made": now, "commit": os.environ.get("GITHUB_SHA", ""), "files": files, "deleted": deleted}
    tmp = tempfile.mkdtemp()
    asset = "%s%s-%d%s" % (PREFIX, name, now, SUFFIX)
    out = os.path.join(tmp, asset)
    with tarfile.open(out, "w:gz", compresslevel=6) as tf:
        def add(n, data):
            ti = tarfile.TarInfo(n)
            ti.size = len(data)
            ti.mtime = now
            tf.addfile(ti, io.BytesIO(data))
        add(MANIFEST, json.dumps(man, separators=(",", ":")).encode())
        for p in sorted(blobs):
            add(p, blobs[p])
    code, _, _ = gh("release", "view", TAG, "-R", repo(), "--json", "tagName")
    if code == 404:
        c, o, e = gh("release", "create", TAG, "-R", repo(), "--latest=false", "--title", "Live data",
                     "--notes", "Latest output of the jobs that update automatically. Managed by tools/live.py; "
                     "the site is assembled from these by the Pages workflow. Do not delete.", check=False)
        if c != 0 and "already" not in (o + e).lower():
            sys.exit("could not create the release: " + e.strip()[:300])
    gh("release", "upload", TAG, out, "-R", repo())
    log("stored %s: %d files, %d removals, %.1f MB" % (asset, len(files), len(deleted), os.path.getsize(out) / 1e6))
    # older copies of this job's output go only once the new one is up
    _, every = list_assets()
    for n, stamp, an in every:
        if n == name and stamp < now:
            gh("release", "delete-asset", TAG, an, "-R", repo(), "-y", check=False, tries=1)
    set_output("stored", "true")
    c, o, e = gh("workflow", "run", PAGES_WORKFLOW, "-R", repo(), "--ref",
                 os.environ.get("GITHUB_REF_NAME", "main"), check=False, tries=2)
    log("site rebuild requested" if c == 0 else "could not request a rebuild (the daily one will pick it up): " + e.strip()[:200])


def cmd_overlay():
    apply(["."], allow_delete=True)
    total = 0
    for d, dirs, fs in os.walk("."):
        dirs[:] = [x for x in dirs if x != ".git"]
        total += sum(os.path.getsize(os.path.join(d, f)) for f in fs if not os.path.islink(os.path.join(d, f)))
    log("site files: %.0f MB" % (total / 1e6))
    summ = os.environ.get("GITHUB_STEP_SUMMARY")
    if summ:
        with open(summ, "a") as fh:
            fh.write("Site files: %.0f MB\n" % (total / 1e6))


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    c = argv[1]
    if c == "mode":
        print(mode())
    elif c == "pull" and len(argv) >= 4:
        cmd_pull(argv[2], argv[3:])
    elif c == "push" and len(argv) >= 4:
        cmd_push(argv[2], argv[3:])
    elif c == "overlay":
        cmd_overlay()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
