#!/usr/bin/env python3
"""Lakshya Gujarat reel builder. python3 -I reel.py spec.json out.mp4
spec = {"date":"4 ડિસેમ્બર 2026","mood":"quiz","seed":20261204,
 "slides":[{"kind":"hook","title":"...","sub":"...","dur":2.5},
           {"kind":"card","num":"1","title":"...","body":"...","gk":"...","dur":5},
           {"kind":"question","q":"...","opts":["A ...","B ...","C ...","D ..."],"timer":3},
           {"kind":"answer","q":"...","ans":"...","exp":"...","dur":4},
           {"kind":"outro","dur":3.5}]}"""
import json, os, sys, subprocess, shutil, html
K = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(sys.argv[1], encoding='utf-8')); out = os.path.abspath(sys.argv[2])
W, H = 1080, 1920; e = html.escape
T = os.path.join(K, 'reel_tmp'); shutil.rmtree(T, ignore_errors=True); os.makedirs(T)
FONT = os.path.join(K, 'fonts', 'AnekGujarati.ttf')
CSS = f"""@font-face{{font-family:AG;src:url('file://{FONT}');font-weight:100 900;font-stretch:75% 125%}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;font-family:AG;background:radial-gradient(circle at 50% 30%,#0a7a80,#015e63 55%,#013b3f);color:#fff;position:relative;overflow:hidden}}
.top{{display:flex;align-items:center;gap:24px;padding:70px 60px 20px}}.top img{{width:140px;height:140px}}
.top h1{{font-size:66px;font-weight:800;line-height:1}}.top p{{font-size:32px;color:#edd239;font-weight:700;margin-top:8px}}
.date{{margin:6px 60px;display:inline-block;background:#edd239;color:#014448;font-size:40px;font-weight:800;padding:6px 34px;border-radius:40px}}
.card{{position:absolute;left:56px;right:56px;top:500px;background:#fff;color:#14292a;border-radius:36px;padding:70px 50px 50px;border-left:22px solid #edd239}}
.num{{position:absolute;top:-56px;left:40px;min-width:112px;height:112px;padding:0 20px;border-radius:56px;background:#edd239;color:#014448;font-size:58px;font-weight:800;display:flex;align-items:center;justify-content:center;border:8px solid #015e63}}
.card h2{{font-size:64px;font-weight:800;color:#015e63;line-height:1.15}}
.card .b{{font-size:50px;line-height:1.4;margin-top:22px;font-weight:500}}
.gk{{margin-top:30px;background:#fff6d6;border-radius:22px;padding:22px 26px;font-size:42px;color:#a3540a;font-weight:700;line-height:1.3}}
.opt{{margin-top:22px;border:4px solid #015e63;border-radius:24px;padding:18px 26px;font-size:48px;font-weight:600}}
.opt.ok{{background:#1f9d55;border-color:#1f9d55;color:#fff}}
.timer{{position:absolute;left:50%;transform:translateX(-50%);bottom:300px;width:190px;height:190px;border-radius:50%;background:#edd239;color:#014448;font-size:120px;font-weight:800;display:flex;align-items:center;justify-content:center;border:10px solid #fff}}
.big{{position:absolute;left:60px;right:60px;top:540px;text-align:center}}
.big h2{{font-size:104px;font-weight:800;line-height:1.12}}.big h3{{font-size:60px;color:#edd239;font-weight:800;margin-top:44px;line-height:1.25}}
.big p{{font-size:46px;margin-top:40px;font-weight:500;line-height:1.5}}
.ft{{position:absolute;bottom:0;left:0;right:0;background:#013b3f;border-top:8px solid #edd239;padding:28px 30px 64px;text-align:center;font-size:34px;font-weight:600;line-height:1.5}}.ft b{{color:#edd239}}"""
FT = ("<div class='ft'>📲 Telegram &amp; 📸 Instagram: <b>@lakshyagujarat</b><br>▶️ YouTube: <b>@LakshyaGujarat-w4w</b> &nbsp;|&nbsp; 👍 <b>fb.com/lakshya.gujarat</b></div>")
HEAD = (f"<div class='top'><img src='file://{K}/logo.png'><div><h1>Lakshya Gujarat</h1><p>GPSC • UPSC • Talati • GSSSB</p></div></div>"
        f"<div class='date'>{e(spec.get('date',''))}</div>")
THEMES = {  # spec["theme"]: visual variety so reels do not look the same every day
 'teal': '',
 'navy': "body{background:radial-gradient(circle at 50% 25%,#1d3b6e,#0b1a33 60%,#060d1c)}.card{border-left-color:#ff8a3d}.num,.date,.timer{background:#ff8a3d;color:#fff}.big h3,.top p,.ft b{color:#ffb347}.ft{background:#081327;border-top-color:#ff8a3d}",
 'paper': "body{background:#f3e7c9;color:#3b2a14}body:before{content:'';position:absolute;inset:26px;border:6px double #8a5a2b;border-radius:18px}.top h1,.big h2{color:#5a3412}.top p,.big h3{color:#a0522d}.big p{color:#3b2a14}.card{background:#fffaf0;border-left-color:#8a5a2b;box-shadow:0 6px 0 #d9c49a}.card h2{color:#7a3e12}.num,.date,.timer{background:#8a5a2b;color:#fff4dc;border-color:#f3e7c9}.gk{background:#f6ead0;color:#7a3e12}.opt{border-color:#8a5a2b}.ft{color:#fff;background:#5a3412;border-top-color:#d4a017}.ft b{color:#ffd77a}",
 'chalk': "body{background:radial-gradient(circle at 50% 30%,#2f5d45,#1e3d2d 70%);color:#f4f4ea}.card{background:#f9f7ef;border-left-color:#f2c94c}.num,.date,.timer{background:#f2c94c;color:#1e3d2d}.big h3,.top p{color:#f2c94c}.ft{background:#16301f;border-top-color:#f2c94c}.ft b{color:#f2c94c}",
 'glass': "body{background:linear-gradient(160deg,#e8f4ff,#cfe6ff 45%,#eaf2ff);color:#0d2347}.top h1,.big h2{color:#0d2347}.top p,.big h3{color:#2563eb}.big p{color:#1e3a6e}.card{background:rgba(255,255,255,.75);border:3px solid rgba(255,255,255,.9);border-left:22px solid #2563eb;box-shadow:0 18px 40px rgba(37,99,235,.18)}.card h2{color:#0d2347}.num,.date,.timer{background:#2563eb;color:#fff;border-color:#e8f4ff}.gk{background:#e6f0ff;color:#1d4ed8}.opt{border-color:#2563eb}.ft{color:#fff;background:#0d2347;border-top-color:#60a5fa}.ft b{color:#93c5fd}",
}
CSS += THEMES.get(spec.get('theme', 'teal'), '')
def page(b): return f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{HEAD}{b}{FT}</body></html>"
frames = []  # (html, dur, sfx)
for s in spec['slides']:
    k = s['kind']
    if k == 'hook':
        frames.append((page(f"<div class='big'><h2>{e(s['title'])}</h2><h3>{e(s.get('sub',''))}</h3></div>"), s.get('dur', 2.5), 'whoosh'))
    elif k == 'card':
        gk = f"<div class='gk'>📌 {e(s['gk'])}</div>" if s.get('gk') else ''
        frames.append((page(f"<div class='card'><div class='num'>{e(str(s.get('num','')))}</div><h2>{e(s['title'])}</h2><div class='b'>{e(s.get('body',''))}</div>{gk}</div>"), s.get('dur', 5), 'whoosh'))
    elif k == 'question':
        opts = ''.join(f"<div class='opt'>{e(o)}</div>" for o in s['opts'])
        base = f"<div class='card'><div class='num'>❓</div><h2>{e(s['q'])}</h2>{opts}</div>"
        frames.append((page(base), s.get('read', 2.5), 'whoosh'))
        for t in range(int(s.get('timer', 3)), 0, -1):
            frames.append((page(base + f"<div class='timer'>{t}</div>"), 1.0, 'tick'))
    elif k == 'answer':
        opts = ''.join(f"<div class='opt{' ok' if o == s['ans'] else ''}'>{e(o)}{' ✅' if o == s['ans'] else ''}</div>" for o in s.get('opts', [s['ans']]))
        exp = f"<div class='gk'>💡 {e(s['exp'])}</div>" if s.get('exp') else ''
        frames.append((page(f"<div class='card'><div class='num'>✅</div><h2>{e(s['q'])}</h2>{opts}{exp}</div>"), s.get('dur', 4), 'ding'))
    elif k == 'outro':
        frames.append((page("<div class='big'><h2>ફોલો કરો 🙏</h2><h3>જવાબ કોમેન્ટમાં લખો 👇<br>સેવ કરો • શેર કરો</h3><p>રોજ નવું કરંટ અફેર્સ, ક્વિઝ<br>અને ભરતી અપડેટ</p></div>"), s.get('dur', 3.5), 'whoosh'))
clips, t0, cues = [], 0.0, []
for i, (h, d, sfx) in enumerate(frames):
    hp, pp, cp = (os.path.join(T, f'{i:03d}.{x}') for x in ('html', 'png', 'mp4'))
    open(hp, 'w', encoding='utf-8').write(h)
    subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    f'--screenshot={pp}', f'--window-size={W},{H}', hp], check=True, capture_output=True)
    fade = ',fade=t=in:st=0:d=0.25' if sfx != 'tick' else ''
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-t', f'{d}', '-i', pp, '-vf', f'fps=30,format=yuv420p{fade}',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', cp], check=True)
    clips.append(cp); cues.append((t0, sfx)); t0 += d
total = t0
lst = os.path.join(T, 'list.txt'); open(lst, 'w').write(''.join(f"file '{c}'\n" for c in clips))
vid = os.path.join(T, 'v.mp4'); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid], check=True)
mus = os.path.join(T, 'm.wav')
subprocess.run([sys.executable, '-I', os.path.join(K, 'gen_music.py'), spec.get('mood', 'energetic'), f'{total:.2f}', mus, str(spec.get('seed', 1))], check=True)
inputs = ['-i', vid, '-i', mus]; filt = ['[1:a]volume=0.55[m]']; mix = ['[m]']
for j, (ts, sfx) in enumerate(cues):
    inputs += ['-i', os.path.join(K, 'music', f'sfx_{sfx}.wav')]; ms = int(ts * 1000)
    filt.append(f'[{j+2}:a]volume={0.5 if sfx != "whoosh" else 0.35},adelay={ms}|{ms}[s{j}]'); mix.append(f'[s{j}]')
filt.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0,alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', ';'.join(filt), '-map', '0:v', '-map', '[a]',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-t', f'{total:.2f}', '-movflags', '+faststart', out], check=True)
print('ok', out, f'{total:.1f}s')

