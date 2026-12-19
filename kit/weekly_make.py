import json, subprocess, sys, os
from PIL import Image
D = sys.argv[3] if len(sys.argv) > 3 else os.path.dirname(os.path.abspath(__file__))  # folder with AnekGujarati.ttf, logo.png, tg_qr.png
spec = json.load(open(sys.argv[1], encoding='utf-8'))
OUT = os.path.abspath(sys.argv[2]); os.makedirs(OUT, exist_ok=True)

CSS = """
@font-face{font-family:A;src:url(file://%s/AnekGujarati.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:A;overflow:hidden;background:#0b2a5b;color:#0b2a5b}
.gold{color:#e3b04b}
.page{position:absolute;inset:0;background:radial-gradient(circle at 80%% 10%%,#163f80 0,#0b2a5b 55%%,#071c3f 100%%)}
.pat{position:absolute;inset:0;opacity:.07;background-image:repeating-linear-gradient(45deg,#e3b04b 0 2px,transparent 2px 26px)}
.top{position:absolute;left:40px;right:40px;top:34px;display:flex;align-items:center;gap:18px}
.top img{width:92px;height:92px;border-radius:50%%;border:3px solid #e3b04b}
.brand{font-size:44px;font-weight:800;color:#e3b04b;letter-spacing:1px;line-height:1}
.sub{font-size:24px;color:#fff;opacity:.9;font-weight:600}
.pg{margin-left:auto;width:78px;height:78px;border-radius:50%%;background:#e3b04b;color:#0b2a5b;font-size:40px;font-weight:800;display:flex;align-items:center;justify-content:center;border:4px solid #fff}
.card{position:absolute;left:36px;right:36px;top:150px;bottom:104px;background:#fffdf7;border-radius:30px;border:5px solid #e3b04b;padding:26px 34px;display:flex;flex-direction:column;justify-content:space-evenly;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.q{font-size:var(--fs,33px);line-height:1.38;font-weight:600;padding-left:46px;position:relative}
.q .n{position:absolute;left:0;top:2px;width:36px;height:36px;border-radius:9px;background:#0b2a5b;color:#e3b04b;font-size:20px;font-weight:800;display:flex;align-items:center;justify-content:center}
.q .a{color:#c0262d;font-weight:800}
.foot{position:absolute;left:36px;right:36px;bottom:24px;height:62px;border-radius:18px;background:#e3b04b;color:#0b2a5b;display:flex;align-items:center;justify-content:center;gap:26px;font-size:25px;font-weight:800}
"""

FOOT = "<div class='foot'><span>📲 t.me/LakshayGujrat</span><span>📸 @lakshya_gujarat</span><span>▶️ @Lakshya_Gujarat</span></div>"

def head(pg=None):
    p = f"<div class='pg'>{pg}</div>" if pg else ""
    return f"<div class='top'><img src='file://{D}/logo.png'><div><div class='brand'>LAKSHYA GUJARAT</div><div class='sub'>સાપ્તાહિક કરંટ અફેર્સ • {spec['month']} • WEEK {spec['week']}</div></div>{p}</div>"

def shot(html, name):
    hp = os.path.join(OUT, name + '.html')
    open(hp, 'w', encoding='utf-8').write(f"<html><head><meta charset='utf-8'><style>{CSS % D}</style></head><body>{html}</body></html>")
    png = hp[:-5] + '.png'
    subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    f'--screenshot={png}', '--window-size=1080,1350', '--virtual-time-budget=3000', 'file://' + hp],
                   capture_output=True)
    Image.open(png).convert('RGB').save(os.path.join(OUT, name + '.jpg'), quality=90)
    os.remove(png); os.remove(hp)

# ---- cover
tiles = ''.join(f"<div class='t'><div class='e'>{e}</div><div class='l'>{l}</div></div>" for e, l in spec['tiles'])
cover = f"""<div class='page'><div class='pat'></div>
<style>
.ctop{{position:absolute;top:48px;left:0;right:0;text-align:center}}
.ctop img{{width:150px;height:150px;border-radius:50%;border:5px solid #e3b04b;box-shadow:0 0 0 10px rgba(227,176,75,.18)}}
.cb{{font-size:40px;color:#e3b04b;font-weight:800;letter-spacing:3px;margin-top:10px}}
.title{{position:absolute;top:300px;left:60px;right:60px;background:#fffdf7;border-radius:28px;border:6px solid #e3b04b;text-align:center;padding:18px 10px 14px}}
.title .t1{{font-size:92px;font-weight:800;line-height:1;color:#0b2a5b}}
.title .t1 span{{color:#c0262d}}
.title .t2{{font-size:34px;font-weight:700;color:#0b2a5b;margin-top:8px}}
.row{{position:absolute;top:545px;left:60px;right:60px;display:flex;gap:22px}}
.wk{{background:#e3b04b;color:#0b2a5b;border-radius:60px;padding:8px 30px;font-size:54px;font-weight:800;display:flex;align-items:center;gap:12px}}
.wk b{{background:#0b2a5b;color:#e3b04b;border-radius:50%;width:84px;height:84px;display:flex;align-items:center;justify-content:center}}
.dt{{flex:1;background:#fff;border-radius:24px;text-align:center;padding:8px 6px;border:4px solid #e3b04b}}
.dt .m{{font-size:40px;font-weight:800;color:#0b2a5b;line-height:1.1}}
.dt .r{{font-size:27px;font-weight:700;color:#c0262d}}
.grid{{position:absolute;top:705px;left:60px;right:60px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}}
.t{{background:rgba(255,255,255,.08);border:3px solid rgba(227,176,75,.75);border-radius:22px;height:200px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}}
.t .e{{font-size:70px;line-height:1}}
.t .l{{font-size:27px;color:#fff;font-weight:700;text-align:center;padding:0 8px;line-height:1.2}}
.ex{{position:absolute;top:1160px;left:60px;right:60px;display:flex;justify-content:space-between;color:#fff;font-size:30px;font-weight:700}}
.ex span{{color:#e3b04b}}
.sw{{position:absolute;top:1212px;left:60px;right:60px;text-align:center;color:#fff;font-size:26px;opacity:.9}}
</style>
<div class='ctop'><img src='file://{D}/logo.png'><div class='cb'>LAKSHYA GUJARAT</div></div>
<div class='title'><div class='t1'>WEEKLY <span>CURRENT</span></div><div class='t2'>સાપ્તાહિક કરંટ અફેર્સ • {spec['count']} પ્રશ્ન-જવાબ</div></div>
<div class='row'><div class='wk'><b>{spec['week']}</b>WEEK</div><div class='dt'><div class='m'>{spec['month_en']}</div><div class='r'>{spec['range']}</div></div></div>
<div class='grid'>{tiles}</div>
<div class='ex'><div>સ્ત્રોત: <span>{spec['source']}</span></div><div><span>GPSC • GSSSB • પોલીસ • તલાટી</span></div></div>
<div class='sw'>સ્વાઇપ કરો 👉 અને Save કરો</div>
{FOOT}</div>"""
shot(cover, '00_cover')

# ---- question slides
qs = spec['qa']; per = spec.get('per', 10); n = 0
for s in range(0, len(qs), per):
    n += 1
    items = ''.join(f"<div class='q'><div class='n'>{s+i+1}</div>{q} - <span class='a'>{a}</span></div>" for i, (q, a) in enumerate(qs[s:s+per]))
    fs = 36 if per<=10 else 31
    shot(f"<div class='page' style='--fs:{fs}px'><div class='pat'></div>{head(n)}<div class='card'>{items}</div>{FOOT}</div>", f"{n:02d}_qa")

# ---- last slide
last = f"""<div class='page'><div class='pat'></div>
<style>
.lc{{position:absolute;top:60px;left:0;right:0;text-align:center;color:#fff}}
.lc img{{width:210px;height:210px;border-radius:50%;border:6px solid #e3b04b}}
.lc .b{{font-size:64px;font-weight:800;color:#e3b04b;margin-top:14px}}
.lc .s{{font-size:34px;font-weight:600}}
.qr{{position:absolute;top:470px;left:330px;width:420px;background:#fff;border-radius:26px;border:6px solid #e3b04b;padding:14px;text-align:center}}
.qr img{{width:380px}}
.qr div{{font-size:27px;font-weight:800;color:#0b2a5b}}
.ids{{position:absolute;top:960px;left:120px;right:120px;display:flex;flex-direction:column;gap:16px}}
.ids div{{background:rgba(255,255,255,.1);border:3px solid #e3b04b;border-radius:18px;color:#fff;font-size:36px;font-weight:700;padding:10px 26px}}
.ids b{{color:#e3b04b}}
</style>
<div class='lc'><img src='file://{D}/logo.png'><div class='b'>LAKSHYA GUJARAT</div><div class='s'>દર અઠવાડિયે નવું કરંટ અફેર્સ, PDF અને ક્વિઝ માટે જોડાઓ</div></div>
<div class='qr'><img src='file://{D}/tg_qr.png'><div>સ્કેન કરો, Telegram માં જોડાઓ</div></div>
<div class='ids'><div>📲 Telegram: <b>t.me/LakshayGujrat</b></div><div>📸 Instagram: <b>@lakshya_gujarat</b></div><div>▶️ YouTube: <b>@Lakshya_Gujarat</b></div></div>
</div>"""
shot(last, '99_follow')
print('ok')
