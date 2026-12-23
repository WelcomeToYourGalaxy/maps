"""
The three helpers nhwdpa.py needs (copied from culprits-tiles-more's
scripts/lib/nhcommon.py, which holds many more): a User-Agent, installing a
package, and downloading a file once.
"""
import os, pathlib, subprocess, sys, time, urllib.request

UA = {"User-Agent": "WelcomeToYourGalaxy maps build (welcometoyourgalaxy@gmail.com)"}


def pip(*pkgs):
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", *pkgs], check=True)


def download(url, path, label="", timeout=3600):
    path = pathlib.Path(path)
    if path.exists() and path.stat().st_size > 0:
        return path
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".part")
    print(f"{label or path.name}: downloading {url}", flush=True)
    t0, got = time.time(), 0
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r, open(tmp, "wb") as f:
        while True:
            b = r.read(1 << 22)
            if not b:
                break
            f.write(b)
            got += len(b)
    os.replace(tmp, path)
    print(f"{label or path.name}: {got / 1e6:.1f} MB in {time.time() - t0:.0f} s", flush=True)
    return path
