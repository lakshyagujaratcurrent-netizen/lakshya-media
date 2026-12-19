#!/usr/bin/env python3
# Lakshya Gujarat kit setup: python3 -I setup_lg.py  -> builds /home/claude/lg (fonts, logo, template, music, reel)
import os, subprocess, sys, wave, numpy as np, shutil
K = '/home/claude/lg'; os.makedirs(K + '/fonts', exist_ok=True); os.makedirs(K + '/music', exist_ok=True)
F = K + '/fonts/AnekGujarati.ttf'
if not os.path.exists(F):
    g = '/tmp/gf'; shutil.rmtree(g, ignore_errors=True)
    subprocess.run(['git', 'clone', '--depth', '1', '--filter=blob:none', '--sparse', 'https://github.com/google/fonts.git', g], check=True)
    subprocess.run(['git', 'sparse-checkout', 'set', 'ofl/anekgujarati'], cwd=g, check=True)
    src = [f for f in os.listdir(g + '/ofl/anekgujarati') if f.endswith('.ttf')][0]
    shutil.copy(g + '/ofl/anekgujarati/' + src, F)
os.makedirs(os.path.expanduser('~/.fonts'), exist_ok=True); shutil.copy(F, os.path.expanduser('~/.fonts/AnekGujarati.ttf'))
subprocess.run(['fc-cache', '-f'], capture_output=True)
ICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100.0 93.1"><path fill-rule="evenodd" fill="#015e63" d="M49.0 46.9 L48.1 46.7 L48.2 45.7 L58.4 31.0 L62.9 26.1 L68.5 20.6 L70.0 18.7 L70.1 18.3 L69.4 18.3 L67.0 19.6 L60.6 25.9 L53.6 34.6 L47.3 43.8 L46.5 44.4 L46.3 43.5 L46.9 39.3 L47.4 37.0 L48.9 32.2 L51.5 27.6 L56.1 21.9 L59.6 18.5 L63.5 15.3 L67.5 12.4 L71.3 10.2 L77.5 7.6 L85.3 5.4 L86.4 5.6 L86.7 6.2 L86.6 7.0 L84.4 11.6 L81.2 17.4 L77.1 23.6 L75.6 25.1 L71.5 26.8 L71.8 27.3 L73.4 27.7 L73.9 28.0 L73.9 28.7 L73.2 30.0 L71.7 31.1 L67.8 31.8 L67.3 32.1 L67.5 32.6 L70.0 33.4 L70.4 34.0 L68.7 36.5 L66.6 39.0 L63.9 41.2 L59.9 43.5 L54.1 45.7 L49.0 46.9ZM50.4 87.5 L42.1 84.8 L34.5 83.5 L29.1 82.9 L24.9 82.8 L20.7 82.9 L15.0 83.5 L6.9 84.7 L6.2 84.6 L5.8 84.2 L5.5 83.0 L5.5 78.0 L5.9 74.8 L9.9 56.2 L13.4 37.5 L13.8 36.4 L14.6 35.5 L19.3 34.0 L25.0 33.0 L32.2 32.9 L36.6 33.5 L41.5 34.7 L44.9 36.3 L45.3 36.9 L45.4 37.5 L45.0 38.9 L44.2 39.2 L40.1 37.7 L37.1 37.0 L31.5 36.3 L27.9 36.2 L21.0 37.1 L18.5 37.8 L17.3 38.5 L16.9 39.4 L16.0 43.4 L14.4 52.1 L9.7 74.8 L9.9 75.6 L10.4 75.7 L19.4 74.4 L28.7 74.1 L38.2 74.9 L42.4 75.8 L47.3 77.3 L47.9 77.3 L48.3 76.2 L48.3 52.4 L47.9 49.8 L48.6 48.9 L50.2 48.6 L51.0 48.8 L51.3 49.6 L51.3 76.9 L51.4 77.5 L52.0 77.7 L58.1 75.7 L61.8 75.0 L65.5 74.5 L70.5 74.2 L80.7 74.5 L86.4 75.3 L89.9 76.1 L90.5 76.0 L90.6 75.5 L90.1 74.3 L84.2 43.1 L83.3 39.3 L82.6 38.4 L80.3 37.5 L76.5 36.7 L72.2 36.2 L71.7 35.9 L71.6 35.5 L72.9 33.3 L74.1 32.9 L82.7 34.6 L85.3 35.4 L86.4 36.3 L94.2 75.8 L94.4 79.9 L94.3 83.2 L94.0 84.2 L93.5 84.6 L92.9 84.7 L85.1 83.5 L80.0 83.0 L75.9 82.8 L71.0 83.0 L59.6 84.5 L56.4 85.3 L50.4 87.5ZM39.4 50.6 L38.3 50.6 L32.3 49.4 L23.2 49.1 L21.7 48.5 L21.3 47.9 L21.3 47.2 L21.9 46.3 L24.2 45.8 L29.3 45.9 L34.5 46.4 L38.7 47.5 L39.9 48.1 L40.3 48.8 L40.4 49.7 L40.1 50.3 L39.4 50.6ZM60.9 50.9 L59.8 50.8 L59.0 50.2 L58.7 49.4 L59.1 48.6 L60.3 47.8 L64.5 46.7 L68.1 46.2 L75.5 46.0 L77.1 46.3 L77.9 47.3 L77.5 48.4 L76.2 49.1 L68.0 49.4 L60.9 50.9ZM44.4 55.6 L43.8 55.5 L43.5 55.0 L44.0 53.4 L44.0 51.8 L44.8 50.4 L45.7 49.9 L46.0 50.3 L46.5 51.9 L46.4 53.5 L45.7 54.8 L44.4 55.6ZM41.6 59.2 L35.3 57.6 L31.9 57.2 L26.9 57.0 L20.8 57.1 L19.8 56.5 L19.5 55.5 L19.9 54.8 L20.7 54.3 L24.7 53.7 L27.4 53.7 L33.6 54.2 L39.6 55.5 L42.5 56.6 L43.1 57.3 L43.2 58.0 L42.6 58.8 L41.6 59.2ZM58.0 59.2 L56.9 59.2 L56.1 58.7 L55.8 57.8 L56.1 56.9 L57.1 56.3 L61.0 55.1 L66.5 54.2 L74.4 53.8 L78.9 54.3 L79.7 54.7 L80.1 55.5 L79.7 56.6 L78.7 57.2 L73.9 57.0 L67.7 57.2 L64.5 57.6 L58.0 59.2ZM41.9 66.5 L30.9 64.5 L23.5 64.5 L20.1 64.8 L18.6 64.2 L18.3 63.2 L18.6 62.6 L19.6 62.0 L22.6 61.5 L30.8 61.5 L35.4 62.0 L38.0 62.5 L42.4 63.9 L43.1 64.6 L43.2 65.3 L42.7 66.1 L41.9 66.5ZM58.4 66.6 L57.1 66.6 L56.2 65.9 L56.1 64.8 L56.7 64.0 L57.7 63.5 L64.7 62.0 L69.9 61.5 L78.5 61.6 L80.2 62.0 L80.9 63.0 L80.8 63.6 L80.4 64.2 L79.1 64.6 L68.9 64.6 L58.4 66.6Z"/></svg>'
open(K + '/icon.svg', 'w').write(ICON)
FF = "@font-face{font-family:AG;src:url('file://%s');font-weight:100 900;font-stretch:75%% 125%%}" % F
def shot(html, png, w, h, transparent=False):
    p = png[:-4] + '.html'; open(p, 'w', encoding='utf-8').write(html)
    a = ['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', f'--screenshot={png}', f'--window-size={w},{h}']
    if transparent: a.append('--default-background-color=00000000')
    subprocess.run(a + [p], check=True, capture_output=True)
BADGE = f"""<html><head><meta charset='utf-8'><style>{FF}html,body{{margin:0;background:transparent}}</style></head><body>
<svg width='800' height='800' viewBox='0 0 1600 1600' xmlns='http://www.w3.org/2000/svg'><defs><path id='t' d='M 220 800 A 580 580 0 0 1 1380 800'/></defs>
<circle cx='800' cy='800' r='790' fill='#015e63'/><circle cx='800' cy='800' r='760' fill='none' stroke='#edd239' stroke-width='14'/>
<circle cx='800' cy='800' r='470' fill='none' stroke='#edd239' stroke-width='14'/><circle cx='800' cy='800' r='450' fill='#fff'/>
<image href='file://{K}/icon.svg' x='500' y='470' width='600' height='600'/>
<text font-family='AG' font-weight='800' font-size='150' fill='#fff' letter-spacing='12'><textPath href='#t' startOffset='50%' text-anchor='middle'>LAKSHYA GUJARAT</textPath></text>
<text x='800' y='1415' font-family='AG' font-weight='700' font-size='100' fill='#edd239' text-anchor='middle'>સ્પર્ધાત્મક પરીક્ષાઓ</text>
<circle cx='200' cy='900' r='22' fill='#edd239'/><circle cx='1400' cy='900' r='22' fill='#edd239'/></svg></body></html>"""
shot(BADGE, K + '/logo.png', 800, 800, True)
# Mahesh's own logo (19 Dec 2026): always use it when present
_U = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logo_user.png')
for _c in (_U, '/home/claude/lakshya-media/kit/logo_user.png'):
    if os.path.exists(_c): shutil.copy(_c, K + '/logo.png'); break
TPL = f"""<html><head><meta charset='utf-8'><style>{FF}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1240px;height:1754px;font-family:AG;background:#eef5f4;color:#14292a;position:relative}}
.hd{{background:#015e63;color:#fff;padding:20px 50px 18px;display:flex;align-items:center;gap:34px;border-bottom:10px solid #edd239}}
.hd img{{width:150px;height:150px}}.hd .tx{{flex:1}}.hd h1{{font-size:82px;font-weight:800;line-height:1}}
.hd .ln{{height:4px;background:#edd239;margin:12px 0 10px;width:540px}}.hd h2{{font-size:50px;font-weight:700;color:#edd239;line-height:1.1}}
.hd .ex{{font-size:28px;font-weight:500;margin-top:4px}}
.dt{{text-align:center;margin:16px 0 4px}}.dt span{{background:#edd239;color:#014448;font-size:38px;font-weight:700;padding:4px 40px;border-radius:40px}}
.wrap{{padding:12px 44px 0}}
.it{{display:flex;gap:18px;background:#fff;border-left:12px solid #015e63;border-radius:14px;padding:8px 20px;margin-bottom:9px;box-shadow:0 2px 6px rgba(0,60,60,.15)}}
.n{{flex:0 0 56px;height:56px;margin-top:4px;border-radius:50%;background:#edd239;color:#014448;font-size:32px;font-weight:700;display:flex;align-items:center;justify-content:center}}
.t{{font-size:29px;line-height:1.28;font-weight:400}}.t b{{color:#015e63;font-weight:700}}
.t i{{display:block;font-style:normal;font-size:25px;font-weight:500;color:#a3540a;margin-top:0}}
.ft{{position:absolute;bottom:0;width:1240px;background:#015e63;color:#fff;text-align:center;font-size:28px;font-weight:500;padding:12px 18px;line-height:1.45;border-top:10px solid #edd239;white-space:nowrap}}.ft b{{color:#edd239}}
</style></head><body>
<div class='hd'><img src='file://{K}/logo.png'><div class='tx'><h1>Lakshya Gujarat</h1><div class='ln'></div><h2>દૈનિક કરંટ અફેર્સ</h2><div class='ex'>સ્પર્ધાત્મક પરીક્ષાઓ • GPSC, UPSC, Talati</div></div></div>
<div class='dt'><span>%%DATE%%</span></div>
<div class='wrap'>%%ITEMS%%</div>
<div class='ft'>📲 Telegram &amp; 📸 Instagram: <b>@lakshyagujarat</b> &nbsp;|&nbsp; ▶️ YouTube: <b>@LakshyaGujarat-w4w</b><br>👍 Facebook: <b>facebook.com/lakshya.gujarat</b> &nbsp;|&nbsp; ✉️ <b>lakshyagujaratcurrent@gmail.com</b></div>
</body></html>"""
open(K + '/template.html', 'w', encoding='utf-8').write(TPL)
SR = 44100
def wav(name, arr):
    a = (np.clip(arr, -1, 1) * 32767).astype('<i2')
    with wave.open(name, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())
def tone(f, dur, a=.002, d=.3):
    n = int(dur * SR); x = np.arange(n) / SR; return np.sin(2 * np.pi * f * x) * np.minimum(1, x / a) * np.exp(-x / d)
tk = np.zeros(SR); s = tone(1800, .04, .001, .01); tk[:len(s)] += s; wav(K + '/music/sfx_tick.wav', np.stack([tk, tk], 1) * .6)
dg = sum(tone(f, 1.2, .002, .5) * g for f, g in ((1318.5, 1), (1975.5, .5), (2637, .25))); dg = dg / np.max(np.abs(dg)) * .7
wav(K + '/music/sfx_ding.wav', np.stack([dg, dg], 1))
n = int(.4 * SR); w_ = np.random.default_rng(3).standard_normal(n) * np.sin(np.linspace(0, np.pi, n)) ** 2 * .3
wav(K + '/music/sfx_whoosh.wav', np.stack([w_, w_], 1))
POSTER = r"""#!/usr/bin/env python3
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
"""
open(K + '/poster.py', 'w', encoding='utf-8').write(POSTER)
_P = '/home/claude/lakshya-media/kit/poster.py'
if os.path.exists(_P): shutil.copy(_P, K + '/poster.py')  # newer poster (with carousel)
print('Lakshya Gujarat kit ready at', K)

