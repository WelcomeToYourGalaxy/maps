"""Download every chamber and every specialised body from IPU Parline (api.data.ipu.org) into RAW/.
    python3 -I fetch_parline.py RAW_DIR
Licence of the data: CC BY-NC-SA 4.0, Inter-Parliamentary Union."""
import json, sys, time, urllib.request
RAW = sys.argv[1]
def get(url):
    r = urllib.request.Request(url, headers={'Accept': 'application/json', 'User-Agent': 'WelcomeToYourGalaxy-maps/1.0'})
    return json.load(urllib.request.urlopen(r, timeout=240))
for kind in ['chambers', 'specialized_bodies', 'parliaments']:
    out, off = [], 1
    while True:
        for attempt in range(4):
            try:
                d = get('https://api.data.ipu.org/v1/%s?page%%5Bsize%%5D=100&page%%5Bnumber%%5D=%d' % (kind, off)); break
            except Exception as e:
                if attempt == 3: raise      # a half-read list must not be built into a map
                time.sleep(10 * (attempt + 1))
        out += d['data']; off += 1
        print(kind, len(out), d.get('meta', {}).get('total'))
        if not d['data'] or len(out) >= d['meta'].get('total', 0): break
        time.sleep(1)
    json.dump({'meta': d.get('meta') if out else None, 'data': out}, open('%s/parline_%s.json' % (RAW, kind), 'w'))
