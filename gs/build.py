import base64,asyncio,os,sys,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from art import ART
# usage: python3 build.py content.py THEME photos_dir out_dir
_sp=importlib.util.spec_from_file_location('content',sys.argv[1]);_c=importlib.util.module_from_spec(_sp);_sp.loader.exec_module(_c)
DATE,DAY,N,TODAY,Q=_c.DATE,_c.DAY,_c.N,_c.TODAY,_c.Q
TH=int(sys.argv[2]) if len(sys.argv)>2 else 0
PH=(sys.argv[3] if len(sys.argv)>3 else HERE+'/photos').rstrip('/')+'/'
OUT=(sys.argv[4] if len(sys.argv)>4 else HERE+'/out').rstrip('/')
LY=(int(sys.argv[5]) if len(sys.argv)>5 else TH)%7  # layout 0-6: ફોટા/કાર્ડની ગોઠવણી
os.makedirs(OUT,exist_ok=True)
THEMES=[
 dict(name='કાળો-સોનેરી',c1='#3a2208',c2='#120c06',c3='#070504',ray='rgba(255,190,60,.07)',acc='#ffc94a',accd='#8a3a05',acc2='#f08a1c',ink='#1a0d02',soft='#ffe2a6',soft2='#c9b48a',tile='#1c140c',line='#4a3416',line2='#ead9b8',paper='#f7f0e2',dark='#0d0a07',hot='#b3410f',glow='rgba(255,140,30,.4)'),
 dict(name='નેવી-કેસરી',c1='#16356b',c2='#0a1a38',c3='#050c1c',ray='rgba(120,170,255,.07)',acc='#ffb347',accd='#7a3300',acc2='#ff7b29',ink='#1b1000',soft='#dbe7ff',soft2='#a9b9da',tile='#0f2148',line='#2c4a86',line2='#cfdaf0',paper='#eef3fb',dark='#0a1630',hot='#c2410c',glow='rgba(255,140,40,.4)'),
 dict(name='મરુન-ક્રીમ',c1='#5a1020',c2='#2a0710',c3='#150307',ray='rgba(255,200,170,.07)',acc='#ffd59a',accd='#5a1020',acc2='#e8664a',ink='#2a0710',soft='#ffe9d6',soft2='#d9b3a3',tile='#3a0b16',line='#7a2a3a',line2='#f0d6c8',paper='#fbf1e8',dark='#2a0710',hot='#a3162d',glow='rgba(255,120,90,.4)'),
 dict(name='લીલો-સોનેરી',c1='#0f4a34',c2='#062619',c3='#03140d',ray='rgba(170,255,200,.07)',acc='#f5d061',accd='#3d2b00',acc2='#2fbf71',ink='#062619',soft='#e2f6e9',soft2='#a8cdb6',tile='#0b3424',line='#1f6a4b',line2='#cfe7d8',paper='#eef7f1',dark='#062619',hot='#0f7a4a',glow='rgba(240,200,80,.35)'),
 dict(name='જાંબલી-ગુલાબી',c1='#3d1766',c2='#1d0a36',c3='#0e041c',ray='rgba(220,170,255,.07)',acc='#ffc2e2',accd='#5c0f45',acc2='#ff5fa2',ink='#1d0a36',soft='#efe2ff',soft2='#c3add9',tile='#2a1050',line='#5a2f8a',line2='#e3d6f3',paper='#f6f0fc',dark='#1d0a36',hot='#b0157a',glow='rgba(255,95,162,.4)'),
 dict(name='ટીલ-કોરલ',c1='#0b5563',c2='#052c33',c3='#02171b',ray='rgba(150,240,255,.07)',acc='#ffcf8a',accd='#6b2410',acc2='#ff6f59',ink='#052c33',soft='#dff7fa',soft2='#a3cdd3',tile='#073f49',line='#1d7584',line2='#cdeaee',paper='#eef8f9',dark='#052c33',hot='#d1452e',glow='rgba(255,111,89,.4)'),
 dict(name='ચારકોલ-લાલ',c1='#3a3a3a',c2='#1c1c1c',c3='#0d0d0d',ray='rgba(255,255,255,.05)',acc='#ffd84d',accd='#7a0000',acc2='#e63946',ink='#111',soft='#f1f1f1',soft2='#b9b9b9',tile='#262626',line='#4a4a4a',line2='#e2e2e2',paper='#f4f4f2',dark='#151515',hot='#c1121f',glow='rgba(230,57,70,.4)'),
]
T=THEMES[TH%len(THEMES)]
FF=next((p for p in ['/home/claude/lg/fonts/AnekGujarati.ttf',os.path.expanduser('~/.fonts/AnekGujarati-Bold.ttf')] if os.path.exists(p)),None)
FONTCSS=("@font-face{font-family:'Anek Gujarati';src:url('file://"+FF+"');font-weight:100 900}") if FF and FF.startswith('/home/claude/lg') else ''
ROOT=FONTCSS+':root{'+''.join(f'--{k}:{v};' for k,v in T.items() if k!='name')+'}'
def vis(k):
    p=PH+k+'.jpg'
    if os.path.exists(p):
        op={"radio":"20% 50%","island":"50% 50%"}.get(k,"50% 50%")
        return f'<img class="ph" style="object-position:{op}" src="data:image/jpeg;base64,{base64.b64encode(open(p,"rb").read()).decode()}">'
    if k[:3]=='cal' and k[3:].isdigit(): return ART['cal'].replace('>૨૮<','>'+k[3:]+'<').replace('>ડિસેમ્બર<','>'+DATE.split()[1]+'<')  # cal30 = કેલેન્ડરમાં 30 તારીખ
    return ART.get(k) or ART["conf"]
def b64(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
LOGO=b64(HERE+'/logo_gold.png')
FOOT='''<div class="foot"><span>📸 Instagram <b>@gyansarthi_official</b></span><span>✈️ Telegram <b>t.me/gyansarthiofficial</b></span><span>📱 App: <b>Gyan Sarthi</b> (Play Store)</span></div>'''
CSS='''@page{size:1080px 1350px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Anek Gujarati';-webkit-print-color-adjust:exact}
.pg{width:1080px;height:1350px;position:relative;overflow:hidden;page-break-after:always}
.foot{position:absolute;left:0;right:0;bottom:0;height:64px;background:var(--dark);color:var(--soft);display:flex;justify-content:center;gap:30px;align-items:center;font-size:21px;border-top:3px solid var(--acc2)}
.foot b{color:var(--acc);font-weight:600}
/* cover */
.cv{background:radial-gradient(circle at 50% 18%,var(--c1) 0,var(--c2) 55%,var(--c3) 100%);color:#fff}
.rays{position:absolute;left:50%;top:230px;width:1600px;height:1600px;margin-left:-800px;margin-top:-800px;background:repeating-conic-gradient(var(--ray) 0 6deg,transparent 6deg 15deg);border-radius:50%}
.cv .logo{position:absolute;top:40px;left:50%;transform:translateX(-50%);width:330px}
.cv h1{position:absolute;top:305px;width:100%;text-align:center;font-weight:800;font-size:92px;line-height:1;color:var(--acc);text-shadow:0 4px 0 var(--accd),0 0 40px var(--glow)}
.cv .sub{position:absolute;top:410px;width:100%;text-align:center;font-size:30px;color:var(--soft);letter-spacing:1px}
.dp{position:absolute;top:462px;left:50%;transform:translateX(-50%);background:linear-gradient(90deg,var(--acc),var(--acc2));color:var(--ink);font-weight:700;font-size:36px;padding:8px 40px 4px;border-radius:40px;white-space:nowrap;box-shadow:0 6px 24px var(--glow)}
.grid{position:absolute;top:548px;left:60px;right:60px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px 26px}
.tile{position:relative;background:var(--tile);border:2px solid var(--line);border-radius:22px;overflow:hidden;height:200px}
.tile svg{width:100%;height:140px;display:block}
.tile .lb{height:62px;display:flex;align-items:center;justify-content:center;font-size:25px;font-weight:600;color:var(--soft);padding-top:4px}
.tile .nn{position:absolute;top:10px;left:10px;width:42px;height:42px;border-radius:50%;background:var(--acc2);color:var(--ink);font-weight:800;font-size:25px;display:flex;align-items:center;justify-content:center;padding-top:3px;border:2px solid var(--c2)}
.tile .ct{position:absolute;top:12px;right:10px;font-size:17px;font-weight:600;padding:3px 10px 0;border-radius:12px;color:#fff}
.more{position:absolute;bottom:78px;width:100%;text-align:center;font-size:26px;color:var(--soft2)}
.more b{color:var(--acc)}
/* inner */
.in{background:var(--paper)}
.hd{height:112px;background:var(--dark);display:flex;align-items:center;padding:0 40px;gap:22px;border-bottom:5px solid var(--acc2)}
.hd img{height:84px}
.hd .t{flex:1;color:var(--acc);font-size:38px;font-weight:700;line-height:1.05;padding-top:6px}
.hd .t small{display:block;color:var(--soft2);font-size:22px;font-weight:500}
.hd .pn{color:var(--ink);background:var(--acc);font-weight:700;font-size:24px;padding:6px 18px 2px;border-radius:30px}
.cards{position:absolute;top:140px;left:40px;right:40px;bottom:92px;display:flex;flex-direction:column;gap:26px}
.card{flex:1;background:#fff;border-radius:26px;box-shadow:0 8px 26px rgba(60,35,5,.12);display:flex;overflow:hidden;position:relative}
.card.r{flex-direction:row-reverse}
.pic{width:380px;flex:none;position:relative}
.pic svg{width:100%;height:100%;display:block}
img.ph{width:100%;height:100%;object-fit:cover;display:block}
.tile img.ph{height:140px}
.cr{position:absolute;right:44px;bottom:70px;font-size:16px;color:var(--soft2)}
.cv .cr{color:var(--soft2);bottom:70px}
.pic .nb{position:absolute;bottom:16px;left:16px;width:72px;height:72px;border-radius:50%;background:var(--dark);border:4px solid var(--acc);color:var(--acc);font-size:40px;font-weight:800;display:flex;align-items:center;justify-content:center;padding-top:5px}
.card.r .pic .nb{left:auto;right:16px}
.tx{flex:1;padding:26px 30px 22px;display:flex;flex-direction:column}
.chip{align-self:flex-start;color:#fff;font-size:23px;font-weight:600;padding:4px 16px 1px;border-radius:20px;margin-bottom:10px}
.tx h2{font-size:40px;line-height:1.22;font-weight:700;color:#15110c;margin-bottom:12px}
.tx ul{list-style:none;flex:1}
.tx li{font-size:30px;line-height:1.4;color:#2b2722;padding-left:26px;position:relative;margin-bottom:8px}
.tx li:before{content:'';position:absolute;left:2px;top:15px;width:11px;height:11px;border-radius:3px;background:var(--acc2);transform:rotate(45deg)}
.tx li b{color:var(--hot)}
.st{background:var(--dark);color:var(--soft);font-size:25px;line-height:1.3;padding:11px 16px 7px;border-radius:14px}
.st span{color:var(--acc);font-weight:700}
.hist{flex:1;background:var(--dark);border-radius:26px;display:flex;overflow:hidden;color:#fff}
.hist .pic{width:300px}
.hist .tx h2{color:var(--acc)}
.hist .row{display:flex;gap:18px;align-items:flex-start;margin-bottom:16px}
.hist .yr{flex:none;background:var(--acc);color:var(--ink);font-weight:800;font-size:26px;padding:4px 14px 0;border-radius:10px}
.hist .ev{font-size:28px;line-height:1.35;color:var(--soft)}
.hist .ev b{color:var(--acc)}
/* quiz */
.qz .box{position:absolute;top:140px;left:40px;right:40px;bottom:250px;display:flex;flex-direction:column;justify-content:space-between;background:#fff;border-radius:26px;padding:26px 34px;box-shadow:0 8px 26px rgba(60,35,5,.12)}
.qz h2{font-size:40px;color:var(--hot);margin-bottom:10px}
.qz .q{display:flex;gap:18px;padding:10px 0;border-bottom:2px dashed var(--line2);font-size:31px;line-height:1.35;color:#15110c}
.qz .q:last-child{border:0}
.qz .q i{flex:none;font-style:normal;width:50px;height:50px;border-radius:50%;background:var(--dark);color:var(--acc);font-weight:800;display:flex;align-items:center;justify-content:center;padding-top:4px}
.ans{position:absolute;left:40px;right:40px;bottom:92px;background:var(--dark);border-radius:22px;padding:18px 28px 12px;color:var(--soft);font-size:26px;line-height:1.5}
.ans b{color:var(--acc)}
'''
# ---- દરરોજ અલગ ગોઠવણી (layout 0-6) ----
LNAME=['ક્લાસિક બાજુમાં ફોટો','ઉપર ફોટો પટ્ટી','પોલરોઇડ ફોટો','ફોટા પર લખાણ','ગોળ ફોટો','ત્રાંસો કટ','ફ્રેમ અને ષટ્કોણ']
BASE2='''.tile .v{height:140px;overflow:hidden}.tile .v img.ph,.tile .v svg{height:100%}
.pic .v{width:100%;height:100%;overflow:hidden}.pic .v svg,.pic .v img.ph{width:100%;height:100%}
.tx{overflow:hidden}.qs{display:flex;flex-direction:column;justify-content:space-between;flex:1}
'''
LCSS=[
# 0 ક્લાસિક
'',
# 1 ઉપર ફોટો પટ્ટી
'''.L1 .rays{background:radial-gradient(var(--ray) 3px,transparent 4px) 0 0/34px 34px;border-radius:0}
.L1 .card,.L1 .card.r{flex-direction:column;border-top:8px solid var(--acc2)}
.L1 .card .pic{width:100%;height:200px}.L1 .card .pic .nb,.L1 .card.r .pic .nb{top:14px;bottom:auto;left:20px;right:auto;width:64px;height:64px;font-size:34px}
.L1 .tx{padding:16px 30px 18px}
.L1 .tile{background:transparent;border:0;height:205px;text-align:center}
.L1 .tile .v{width:142px;height:142px;border-radius:50%;margin:0 auto;border:5px solid var(--acc);box-shadow:0 0 22px var(--glow)}
.L1 .tile .nn{left:34px}.L1 .tile .ct{display:none}.L1 .tile .lb{height:58px}
''',
# 2 પોલરોઇડ
'''.L2 .rays{background:repeating-linear-gradient(45deg,var(--ray) 0 18px,transparent 18px 46px);border-radius:0}
.L2 .in{background:var(--paper) linear-gradient(var(--line2) 1px,transparent 1px) 0 0/100% 46px}
.L2 .card{background:#fffdf8;border:3px dashed var(--line2);box-shadow:none}
.L2 .card .pic{width:340px;margin:26px 0 26px 26px;background:#fff;padding:12px 12px 46px;box-shadow:0 8px 20px rgba(0,0,0,.28);transform:rotate(-3deg)}
.L2 .card.r .pic{margin:26px 26px 26px 0;transform:rotate(3deg)}
.L2 .card .pic:before{content:'';position:absolute;top:-14px;left:50%;width:120px;height:32px;margin-left:-60px;background:rgba(255,214,110,.8);transform:rotate(-4deg);z-index:2}
.L2 .card .pic .nb{bottom:-6px;left:-6px;width:62px;height:62px;font-size:34px}.L2 .card.r .pic .nb{right:-6px;left:auto}
.L2 .tile{background:#fff;border:0;border-radius:4px;padding:10px 10px 0;transform:rotate(-2.5deg);box-shadow:0 8px 18px rgba(0,0,0,.45)}
.L2 .tile:nth-child(even){transform:rotate(2.5deg)}.L2 .tile .v{height:128px}.L2 .tile .lb{color:#222}
.L2 .tile .nn{top:18px;left:18px}.L2 .tile .ct{top:18px;right:18px}
''',
# 3 ફોટા પર લખાણ
'''.L3 .rays{opacity:.5}
.L3 .card{display:block;background:#111}.L3 .card .pic{position:absolute;inset:0;width:auto}
.L3 .card .pic:after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,6,4,.93) 0,rgba(8,6,4,.82) 58%,rgba(8,6,4,.25) 100%)}
.L3 .card.r .pic:after{background:linear-gradient(270deg,rgba(8,6,4,.93) 0,rgba(8,6,4,.82) 58%,rgba(8,6,4,.25) 100%)}
.L3 .tx{position:relative;z-index:1;height:100%;width:74%}.L3 .card.r .tx{margin-left:26%}
.L3 .tx h2{color:#fff}.L3 .tx li{color:#ece6dc}.L3 .tx li b{color:var(--acc)}
.L3 .st{background:rgba(255,255,255,.1);border:2px solid var(--acc)}
.L3 .card .pic .nb{z-index:2;left:auto;right:18px;bottom:18px}.L3 .card.r .pic .nb{right:auto;left:18px}
.L3 .grid{grid-auto-rows:150px}.L3 .tile{height:auto}.L3 .tile:first-child{grid-column:span 2;grid-row:span 2}
.L3 .tile .v{position:absolute;inset:0;height:auto}
.L3 .tile .lb{position:absolute;left:0;right:0;bottom:0;height:auto;padding:30px 10px 8px;background:linear-gradient(transparent,rgba(0,0,0,.9));color:#fff}
.L3 .tile:first-child .lb{font-size:36px}
''',
# 4 ગોળ ફોટો
'''.L4 .rays{background:repeating-radial-gradient(circle,var(--ray) 0 14px,transparent 14px 40px)}
.L4 .card{border-left:14px solid var(--acc2)}.L4 .card.r{border-left:0;border-right:14px solid var(--acc2)}
.L4 .card .pic{width:330px;background:var(--dark);display:flex;align-items:center;justify-content:center}
.L4 .card .pic .v{width:262px;height:262px;border-radius:50%;border:7px solid var(--acc);box-shadow:0 0 0 9px var(--acc2)}
.L4 .card .pic .nb,.L4 .card.r .pic .nb{top:16px;left:16px;bottom:auto;right:auto;width:62px;height:62px;font-size:34px}
.L4 .grid{grid-template-columns:1fr;gap:8px}
.L4 .tile{height:66px;display:flex;align-items:center;border-radius:40px;padding:0 8px}
.L4 .tile .nn{position:static;flex:none;margin-right:10px}
.L4 .tile .v{width:96px;height:52px;border-radius:26px;flex:none}
.L4 .tile .lb{flex:1;height:auto;justify-content:flex-start;padding-left:22px;font-size:29px}
.L4 .tile .ct{position:static;order:5;font-size:19px;margin-right:8px}
''',
# 5 ત્રાંસો કટ
'''.L5 .rays{background:repeating-conic-gradient(var(--ray) 0 20deg,transparent 20deg 40deg)}
.L5 .card{border-radius:10px;border:3px solid var(--dark)}
.L5 .card .pic{clip-path:polygon(0 0,100% 0,80% 100%,0 100%)}.L5 .card.r .pic{clip-path:polygon(20% 0,100% 0,100% 100%,0 100%)}
.L5 .card .pic .nb{border-radius:12px}.L5 .chip{border-radius:4px}
.L5 .tx h2{border-bottom:4px solid var(--acc2);padding-bottom:6px}
.L5 .tile{border-radius:0;border:0;border-left:8px solid var(--acc2)}
.L5 .tile .v{clip-path:polygon(0 0,100% 0,100% 78%,0 100%)}.L5 .tile .nn{border-radius:8px}
''',
# 6 ફ્રેમ અને ષટ્કોણ
'''.L6 .rays{background:conic-gradient(from 0deg,var(--ray),transparent,var(--ray),transparent,var(--ray))}
.L6 .in{background:radial-gradient(circle at 15% 8%,var(--soft) 0,var(--paper) 55%)}
.L6 .card{border-radius:44px 10px 44px 10px;border:4px solid var(--acc2)}
.L6 .card .pic{width:390px;padding:18px}.L6 .card .pic .v{border-radius:30px}
.L6 .card .pic .nb{border-radius:18px;transform:rotate(-8deg);left:30px;bottom:30px}.L6 .card.r .pic .nb{right:30px}
.L6 .tile{background:transparent;border:0;text-align:center}
.L6 .tile .v{height:146px;clip-path:polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%)}
.L6 .tile .lb{height:54px}.L6 .tile .nn{left:14px;top:0}.L6 .tile .ct{top:0;right:0}
''']
# ઇતિહાસ પાનાની 3 ગોઠવણી
HCSS=['',
'''.hist .pic{display:none}.hist .tx{padding:30px 40px}.hist .row{border-left:4px solid var(--acc);padding-left:24px;margin-left:10px;position:relative;margin-bottom:0;padding-bottom:16px}
.hist .row:before{content:'';position:absolute;left:-13px;top:6px;width:22px;height:22px;border-radius:50%;background:var(--acc2);border:3px solid var(--dark)}''',
'''.hist{flex-direction:row-reverse}.hist .pic{width:260px;border-left:6px solid var(--acc)}.hist .row{background:rgba(255,255,255,.06);border-radius:12px;padding:8px 10px 2px;margin-bottom:10px}''']
# ક્વિઝ પાનાની 3 ગોઠવણી
QCSS=['',
'''.qz .qs{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;justify-content:stretch}
.qz .q{flex-direction:column;gap:8px;border:2px solid var(--line2);border-radius:18px;padding:12px 14px;font-size:27px;overflow:hidden;background:var(--paper)}
.qz .q:last-child{border:2px solid var(--line2)}''',
'''.qz .qs{display:grid;grid-template-columns:1fr 1fr;gap:10px 24px}
.qz .q{font-size:28px;overflow:hidden;border-bottom:2px dashed var(--line2)}.qz .q:last-child{grid-column:span 2}''']
# લખાણ ન સમાય તો અક્ષર આપોઆપ નાના
FIT='''<script>
function fit(el){for(let k=0;k<16&&el.scrollHeight>el.clientHeight+1;k++){el.querySelectorAll('h2,li,.st,.chip,.ev,.yr,.q>div').forEach(c=>{const f=parseFloat(getComputedStyle(c).fontSize);c.style.fontSize=(f*0.95)+'px'});}}
document.querySelectorAll('.tx,.qz .q,.qz .box,.hist').forEach(fit);
</script>'''

def tile(i,n):
    return f'<div class="tile"><div class="nn">{"૧૨૩૪૫૬૭૮૯"[i]}</div><div class="ct" style="background:{n["c"]}">{n["cat"].split(" ")[0]}</div><div class="v">{vis(n["art"])}</div><div class="lb">{n["thumb"]}</div></div>'
def cover():
    return f'''<div class="pg cv"><div class="rays"></div><img class="logo" src="{LOGO}">
<h1>દૈનિક કરંટ અફેર્સ</h1><div class="sub">{" • ".join(dict.fromkeys(n["cat"].split(" ")[0] for n in N))}</div><div class="dp">{DATE} • {DAY}</div>
<div class="grid">{''.join(tile(i,n) for i,n in enumerate(N))}</div>
<div class="more"><b>૯ સમાચાર</b> &nbsp;|&nbsp; <b>આજની તારીખે ઇતિહાસ</b> &nbsp;|&nbsp; છેલ્લે <b>૯ પ્રશ્નની ટેસ્ટ</b></div><div class="cr">ફોટા: commons.wikimedia.org</div>{FOOT}</div>'''
def hd(p,T=7): return f'<div class="hd"><img src="{LOGO}"><div class="t">દૈનિક કરંટ અફેર્સ<small>{DATE}</small></div><div class="pn">{"૧૨૩૪૫૬૭૮૯"[p-1]}/{"૧૨૩૪૫૬૭૮૯"[T-1]}</div></div>'
def card(i,n,r):
    lis=''.join(f'<li>{x}</li>' for x in n['b'])
    return f'''<div class="card{' r' if r else ''}"><div class="pic"><div class="v">{vis(n['art'])}</div><div class="nb">{"૧૨૩૪૫૬૭૮૯"[i]}</div></div>
<div class="tx"><div class="chip" style="background:{n['c']}">{n['cat']}</div><h2>{n['h']}</h2><ul>{lis}</ul><div class="st"><span>📌 સ્ટેટિક GK:</span> {n['s']}</div></div></div>'''
def inner(p,items,extra=''):
    return f'<div class="pg in">{hd(p)}<div class="cards">{"".join(card(i,N[i],k%2==1) for k,i in enumerate(items))}{extra}</div><div class="cr">ફોટા: commons.wikimedia.org</div>{FOOT}</div>'
def hist():
    rows=''.join(f'<div class="row"><div class="yr">{y}</div><div class="ev">{e}</div></div>' for y,e in TODAY)
    return f'<div class="hist r"><div class="pic">{ART["cal"].replace(">૨૮<",">"+DATE.split()[0]+"<").replace(">ડિસેમ્બર<",">"+DATE.split()[1]+"<")}</div><div class="tx"><h2>આજની તારીખે ઇતિહાસમાં</h2>{rows}</div></div>'
def quiz(p):
    qs=''.join(f'<div class="q"><i>{"૧૨૩૪૫૬૭૮૯"[k]}</i><div>{q}</div></div>' for k,(q,a) in enumerate(Q))
    an=' &nbsp;•&nbsp; '.join(f'<b>{"૧૨૩૪૫૬૭૮૯"[k]}.</b> {a}' for k,(q,a) in enumerate(Q))
    return f'<div class="pg in qz">{hd(p)}<div class="box"><h2>✍️ આજના સમાચાર પરથી ૯ પ્રશ્ન</h2><div class="qs">{qs}</div></div><div class="ans"><b>જવાબ:</b> {an}</div>{FOOT}</div>'
html=f'<html><head><meta charset="utf-8"><style>{ROOT}{CSS}{BASE2}{LCSS[LY]}{HCSS[LY%3]}{QCSS[(LY+1)%3]}</style></head><body class="L{LY}">'+cover()+inner(2,[0,1])+inner(3,[2,3])+inner(4,[4,5])+inner(5,[6,7])+inner(6,[8],hist())+quiz(7)+'</body></html>'
html=html.replace('</body>',FIT+'</body>')
html=html.translate(str.maketrans('૦૧૨૩૪૫૬૭૮૯','0123456789'))
open(OUT+'/ca.html','w').write(html)
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if os.path.exists('/usr/bin/google-chrome') else {}))
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        await pg.goto('file://'+OUT+'/ca.html');await pg.wait_for_timeout(800)
        els=await pg.query_selector_all('.pg')
        for k,e in enumerate(els):
            await e.screenshot(path=f'{OUT}/p{k+1}.png')
        await b.close()
asyncio.run(main())
from PIL import Image
ims=[Image.open(f'{OUT}/p{k}.png').convert('RGB') for k in range(1,8)]
for k,im in enumerate(ims): im.save(f'{OUT}/p{k+1}.jpg',quality=92)
ims[0].save(OUT+'/all.pdf',save_all=True,append_images=ims[1:],resolution=150)
print('theme',T['name'],'| layout',LY,LNAME[LY])
