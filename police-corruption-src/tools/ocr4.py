# Second pass for the photographed book spreads: full resolution, turned upright, each page of the spread read on its own.
import subprocess, sys, os, re
from PIL import Image, ImageOps
a, b, PDF, TAG = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
os.chdir('/home/claude/work/bk')
W = lambda t: len(re.findall(r'\b(the|and|was|of|his|in|to)\b', t))
for i in range(a, b + 1):
    out = TAG + '%03d.txt' % i
    if os.path.exists(out) and os.path.getsize(out) > 0: continue
    pre = TAG + 'x%03d' % i
    subprocess.run(['pdfimages', '-j', '-f', str(i), '-l', str(i), PDF, pre], capture_output=True)
    fs = [f for f in os.listdir('.') if f.startswith(pre + '-')]
    if not fs: open(out, 'w').write('NOIMG'); continue
    im = ImageOps.autocontrast(Image.open(fs[0]).convert('L'), cutoff=1); best = ''
    for rot in ((270, 90) if im.height > im.width else (180, 0)):
        r = im.rotate(rot, expand=True); w, h = r.size; txt = ''
        for k, box in enumerate((((0, 0, int(w * .46), h), (int(w * .43), 0, w, h)) if im.height > im.width else ((0, 0, int(w * .52), h), (int(w * .48), 0, w, h)))):
            f = pre + '_%d.png' % k; r.crop(box).save(f)
            txt += subprocess.run(['tesseract', f, '-', '--psm', '4', '-l', 'eng'], capture_output=True, text=True).stdout + '\n=====PAGE=====\n'
            os.remove(f)
        if W(txt) > W(best): best = txt
        if W(txt) > 80: break
    open(out, 'w').write(best or 'EMPTY')
    for f in fs:
        try: os.remove(f)
        except OSError: pass
