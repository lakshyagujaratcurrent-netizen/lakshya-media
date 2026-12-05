#!/usr/bin/env python3
# python3 -I poster.py spec.json out.jpg ; spec={"date":"4 ડિસેમ્બર 2026","items":[["શીર્ષક:","હકીકત","સ્ટેટિક GK"],...]}
import json, sys, html as H, subprocess
from PIL import Image
K = '/home/claude/lg'; sp = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2]
g = '0123456789'; gn = lambda k: str(k)
it = ''.join(f"<div class='it'><div class='n'>{gn(i+1)}</div><div class='t'><b>{H.escape(a)}</b> {H.escape(b)}<i>📌 {H.escape(c)}</i></div></div>" for i, (a, b, c) in enumerate(sp['items']))
h = open(K + '/template.html', encoding='utf-8').read().replace('%%DATE%%', H.escape(sp['date'])).replace('%%ITEMS%%', it)
p = out[:-4] + '.html'; open(p, 'w', encoding='utf-8').write(h); png = out[:-4] + '.png'
subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', f'--screenshot={png}', '--window-size=1240,1754', p], check=True, capture_output=True)
Image.open(png).convert('RGB').save(out, quality=92); print('ok', out)
# ---- Instagram carousel (1080x1350): cover + 2 items per slide + full poster ----
import os, datetime
FF = "@font-face{font-family:AG;src:url('file://%s/fonts/AnekGujarati.ttf');font-weight:100 900}" % K
CSS = FF + """*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1350px;font-family:AG;background:#eef5f4;color:#14292a;position:relative;overflow:hidden}
.hd{background:#015e63;color:#fff;padding:26px 44px;display:flex;align-items:center;gap:24px;border-bottom:10px solid #edd239}.hd img{width:110px;height:110px}
.hd h1{font-size:58px;font-weight:800;line-height:1}.hd p{font-size:30px;color:#edd239;font-weight:700;margin-top:6px}
.pg{position:absolute;top:50px;right:40px;background:#edd239;color:#014448;font-size:30px;font-weight:800;padding:4px 22px;border-radius:30px}
.ft{position:absolute;bottom:0;left:0;right:0;background:#015e63;color:#fff;text-align:center;font-size:30px;font-weight:600;padding:18px;border-top:8px solid #edd239}.ft b{color:#edd239}
.cv{position:absolute;top:150px;bottom:80px;left:0;right:0;padding:36px 56px;display:flex;flex-direction:column;justify-content:center}.cv .dt{align-self:flex-start}.cv .dt{display:inline-block;background:#edd239;color:#014448;font-size:40px;font-weight:800;padding:6px 34px;border-radius:40px}
.cv h2{font-size:112px;font-weight:900;color:#015e63;line-height:1.08;margin:30px 0 14px}.cv h3{font-size:46px;font-weight:700;color:#a3540a;margin-bottom:22px}
.cv li{font-size:44px;font-weight:600;list-style:none;margin:10px 0;padding-left:44px;position:relative;line-height:1.25}.cv li:before{content:'✓';position:absolute;left:0;color:#1f9d55;font-weight:900}
.sw{position:absolute;bottom:105px;right:56px;font-size:44px;font-weight:800;color:#015e63}
.wr{position:absolute;top:150px;bottom:80px;left:0;right:0;display:flex;flex-direction:column;justify-content:space-evenly}.it{margin:0 44px;background:#fff;border-left:16px solid #015e63;border-radius:22px;padding:30px 34px;box-shadow:0 3px 10px rgba(0,60,60,.15)}
.it .n{display:inline-flex;width:72px;height:72px;border-radius:50%;background:#edd239;color:#014448;font-size:40px;font-weight:800;align-items:center;justify-content:center;margin-bottom:10px}
.it h4{font-size:54px;font-weight:800;color:#015e63;line-height:1.15}.it .b{font-size:44px;line-height:1.35;margin-top:8px;font-weight:500}
.it i{display:block;font-style:normal;font-size:37px;color:#a3540a;font-weight:700;margin-top:12px;line-height:1.3}"""
HEAD = "<div class='hd'><img src='file://%s/logo.png'><div><h1>Lakshya Gujarat</h1><p>દૈનિક કરંટ અફેર્સ</p></div></div>" % K
FT = "<div class='ft'>Save કરો 📌 &nbsp;|&nbsp; Telegram: <b>t.me/lakshyagujarat</b></div>"
def shot(body, path):
    hp = path[:-4] + '.html'; pp = path[:-4] + '.png'
    open(hp, 'w', encoding='utf-8').write(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>")
    subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', f'--screenshot={pp}', '--window-size=1080,1350', hp], check=True, capture_output=True)
    Image.open(pp).convert('RGB').save(path, quality=90); os.remove(pp); os.remove(hp)
items = sp['items']; groups = [items[i:i+2] for i in range(0, len(items), 2)][:8]
total = len(groups) + 2
d = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(hours=5, minutes=30)
R = '/home/claude/lakshya-media'
od = os.environ.get('CAROUSEL_DIR') or (f"{R}/posts/{d:%Y-%m-%d}" if os.path.isdir(R) else os.path.dirname(os.path.abspath(out)))
os.makedirs(od, exist_ok=True)
for f in os.listdir(od):
    if f.startswith('carousel_'): os.remove(os.path.join(od, f))
lis = ''.join(f"<li>{H.escape(a.rstrip(':'))}</li>" for a, b, c in items[:10])
shot(HEAD + f"<div class='pg'>1/{total}</div><div class='cv'><span class='dt'>{H.escape(sp['date'])}</span><h2>આજના {len(items)} મુદ્દા</h2><h3>GPSC • GSSSB • તલાટી • પોલીસ માટે</h3><ul>{lis}</ul></div><div class='sw'>સ્વાઇપ કરો 👉</div>" + FT, f"{od}/carousel_01.jpg")
n = 0
for gi, g2 in enumerate(groups):
    body = ''
    for a, b, c in g2:
        n += 1; body += f"<div class='it'><div class='n'>{n}</div><h4>{H.escape(a.rstrip(':'))}</h4><div class='b'>{H.escape(b)}</div><i>📌 {H.escape(c)}</i></div>"
    shot(HEAD + f"<div class='pg'>{gi+2}/{total}</div><div class='wr'>" + body + "</div>" + FT, f"{od}/carousel_{gi+2:02d}.jpg")
im = Image.open(out).convert('RGB'); im = im.resize((int(im.width * 1350 / im.height), 1350), Image.LANCZOS)
cv = Image.new('RGB', (1080, 1350), (1, 94, 99)); cv.paste(im, ((1080 - im.width) // 2, 0)); cv.save(f"{od}/carousel_{total:02d}.jpg", quality=90)
print('carousel', total, 'slides ->', od)
