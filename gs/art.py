# flat topic illustrations, viewBox 0 0 400 400
BG=lambda a,b:f'<rect width="400" height="400" fill="{a}"/><rect y="200" width="400" height="200" fill="{b}" opacity=".55"/>'
def S(body,a,b): return f'<svg viewBox="0 0 400 400" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">{BG(a,b)}{body}</svg>'
ART={}
ART['gas']=S('''<circle cx="320" cy="80" r="38" fill="#ffd36b"/>
<rect x="0" y="290" width="400" height="110" fill="#6aa84f"/>
<g fill="#f4e3c3" stroke="#8a5a2b" stroke-width="4"><rect x="40" y="200" width="110" height="90"/><rect x="210" y="185" width="140" height="105"/></g>
<path d="M30 205 L95 150 L160 205Z" fill="#b5442c"/><path d="M200 190 L280 125 L360 190Z" fill="#b5442c"/>
<rect x="80" y="240" width="30" height="50" fill="#8a5a2b"/><rect x="265" y="235" width="34" height="55" fill="#8a5a2b"/>
<rect x="225" y="210" width="28" height="24" fill="#9fd3ef" stroke="#8a5a2b" stroke-width="3"/><rect x="310" y="210" width="28" height="24" fill="#9fd3ef" stroke="#8a5a2b" stroke-width="3"/>
<path d="M0 335 H400" stroke="#f2c230" stroke-width="16"/><path d="M0 335 H400" stroke="#d99a12" stroke-width="4" stroke-dasharray="20 14"/>
<path d="M120 335 V290 M330 335 V290" stroke="#f2c230" stroke-width="10"/>
<g transform="translate(200,372)"><rect x="-34" y="-8" width="68" height="16" rx="5" fill="#444"/></g>
<path d="M200 330 C185 312 192 300 200 288 C208 300 215 312 200 330Z" fill="#3d8bfd"/><path d="M200 326 C193 316 196 309 200 302 C204 309 207 316 200 326Z" fill="#bfe1ff"/>''','#bfe6ff','#eaf7ff')
ART['dholavira']=S('''<circle cx="300" cy="95" r="48" fill="#ffcf5a"/><circle cx="300" cy="95" r="70" fill="#ffcf5a" opacity=".25"/>
<rect x="0" y="270" width="400" height="130" fill="#e9c98f"/>
<g fill="#c99a5b" stroke="#8b6232" stroke-width="3">
<rect x="40" y="215" width="320" height="60"/><rect x="70" y="175" width="260" height="42"/><rect x="110" y="140" width="180" height="37"/></g>
<g stroke="#8b6232" stroke-width="2" opacity=".7"><path d="M40 235 H360 M40 255 H360 M70 195 H330 M110 158 H290"/>
<path d="M80 215 V275 M130 215 V275 M180 215 V275 M230 215 V275 M280 215 V275 M330 215 V275 M100 175 V215 M160 175 V215 M220 175 V215 M280 175 V215 M150 140 V175 M200 140 V175 M250 140 V175"/></g>
<rect x="170" y="290" width="60" height="70" fill="#5b8fb9" stroke="#3c6a8f" stroke-width="4"/><path d="M170 300 H230" stroke="#9cc6e6" stroke-width="3"/>
<g fill="#fff" opacity=".9" font-size="20"><text x="25" y="70">★</text><text x="60" y="45">★</text></g>''','#ffb36b','#ffe7c2')
ART['wushu']=S('''<circle cx="200" cy="170" r="110" fill="#fff" opacity=".12"/>
<path d="M150 40 L200 130 L250 40" fill="none" stroke="#2b59c3" stroke-width="34"/><path d="M150 40 L200 130 L250 40" fill="none" stroke="#e23b3b" stroke-width="12"/>
<circle cx="200" cy="200" r="84" fill="#f5c542" stroke="#c18f12" stroke-width="10"/><circle cx="200" cy="200" r="60" fill="none" stroke="#c18f12" stroke-width="4"/>
<path d="M200 160 l12 25 27 4 -20 19 5 27 -24-13 -24 13 5-27 -20-19 27-4z" fill="#fff6cc" stroke="#c18f12" stroke-width="3"/>
<g fill="#7a1010"><path d="M40 330 h70 l-10 40 h-50z"/><path d="M290 330 h70 l-10 40 h-50z"/></g>
<path d="M60 330 q15-60 35 0" fill="#e23b3b"/><path d="M310 330 q15-60 35 0" fill="#e23b3b"/>''','#7a1010','#c8352a')
ART['radio']=S('''<g fill="none" stroke="#ffd36b" stroke-width="8" stroke-linecap="round" opacity=".8"><path d="M300 90 q30 30 0 60"/><path d="M320 70 q50 50 0 100"/><path d="M100 90 q-30 30 0 60"/><path d="M80 70 q-50 50 0 100"/></g>
<rect x="70" y="170" width="260" height="170" rx="26" fill="#a0522d" stroke="#5c2e12" stroke-width="6"/>
<rect x="90" y="190" width="130" height="130" rx="16" fill="#f3e2c1"/><g fill="#a0522d">
<circle cx="120" cy="220" r="6"/><circle cx="150" cy="220" r="6"/><circle cx="180" cy="220" r="6"/><circle cx="120" cy="255" r="6"/><circle cx="150" cy="255" r="6"/><circle cx="180" cy="255" r="6"/><circle cx="120" cy="290" r="6"/><circle cx="150" cy="290" r="6"/><circle cx="180" cy="290" r="6"/></g>
<rect x="238" y="195" width="76" height="40" rx="6" fill="#ffe9a8" stroke="#5c2e12" stroke-width="3"/><path d="M250 215 H302" stroke="#c0392b" stroke-width="3"/>
<circle cx="258" cy="285" r="20" fill="#5c2e12"/><circle cx="300" cy="285" r="20" fill="#5c2e12"/>
<path d="M150 170 L230 100" stroke="#5c2e12" stroke-width="7"/><circle cx="232" cy="98" r="9" fill="#5c2e12"/>
<rect x="100" y="340" width="30" height="20" fill="#5c2e12"/><rect x="270" y="340" width="30" height="20" fill="#5c2e12"/>''','#1f3b73','#3f6fb5')
ART['conf']=S('''<rect x="0" y="0" width="400" height="400" fill="#f4efe6" opacity=".0"/>
<g transform="translate(200,95)"><rect x="-3" y="-60" width="6" height="100" fill="#666"/><rect x="3" y="-60" width="78" height="17" fill="#ff9933"/><rect x="3" y="-43" width="78" height="17" fill="#fff"/><rect x="3" y="-26" width="78" height="17" fill="#138808"/><circle cx="42" cy="-34.5" r="6" fill="none" stroke="#000080" stroke-width="2"/></g>
<ellipse cx="200" cy="270" rx="170" ry="70" fill="#7b4a2a"/><ellipse cx="200" cy="262" rx="160" ry="62" fill="#a8693c"/><ellipse cx="200" cy="262" rx="95" ry="32" fill="#2e7d5b"/>
<g fill="#24324f"><circle cx="70" cy="200" r="18"/><circle cx="140" cy="182" r="18"/><circle cx="200" cy="178" r="18"/><circle cx="260" cy="182" r="18"/><circle cx="330" cy="200" r="18"/></g>
<g fill="#24324f"><path d="M48 240 q22-30 44 0z"/><path d="M118 222 q22-30 44 0z"/><path d="M178 218 q22-30 44 0z"/><path d="M238 222 q22-30 44 0z"/><path d="M308 240 q22-30 44 0z"/></g>
<g fill="#fff"><rect x="55" y="250" width="34" height="14" rx="3"/><rect x="125" y="232" width="34" height="14" rx="3"/><rect x="185" y="228" width="34" height="14" rx="3"/><rect x="245" y="232" width="34" height="14" rx="3"/><rect x="312" y="250" width="34" height="14" rx="3"/></g>
<g fill="#fff" opacity=".9"><rect x="80" y="300" width="40" height="28" rx="3"/><rect x="180" y="312" width="40" height="28" rx="3"/><rect x="280" y="300" width="40" height="28" rx="3"/></g>''','#dfe8f5','#f7f2ea')
ART['island']=S('''<circle cx="290" cy="150" r="55" fill="#ffd36b"/><path d="M0 230 H400 V400 H0Z" fill="#1d8fc4"/>
<g stroke="#bfeaff" stroke-width="4" opacity=".7" fill="none"><path d="M30 260 q20-10 40 0 t40 0"/><path d="M230 280 q20-10 40 0 t40 0"/><path d="M120 320 q20-10 40 0 t40 0"/></g>
<path d="M-20 400 Q120 290 260 400Z" fill="#f2d39b"/>
<path d="M95 345 Q100 250 120 190" stroke="#7a4f22" stroke-width="12" fill="none"/>
<g fill="#2f9e44"><path d="M120 190 q-60-20-95 15 q50-10 95-15z"/><path d="M120 190 q55-30 95 5 q-50-10-95-5z"/><path d="M120 190 q-25-55 -75-55 q45 15 75 55z"/><path d="M120 190 q20-55 70-60 q-40 20-70 60z"/></g>
<g transform="translate(300,250)"><path d="M-45 0 H45 L30 22 H-30Z" fill="#c0392b"/><path d="M0 0 V-60" stroke="#5c2e12" stroke-width="4"/><path d="M2 -58 L40 -10 H2Z" fill="#fff"/></g>
<g fill="#fff" font-size="22" font-weight="700"><path d="M300 60 l6 12 13 2 -10 9 3 13 -12-6 -12 6 3-13 -10-9 13-2z" fill="#fff6c8"/></g>''','#ff8f6b','#ffd9a8')
ART['rail']=S('''<path d="M0 300 H400" stroke="#555" stroke-width="8"/><g stroke="#7a6a58" stroke-width="7">''' + ''.join(f'<path d="M{x} 300 V318"/>' for x in range(10,400,30)) + '''</g>
<path d="M0 320 H400" stroke="#555" stroke-width="6"/>
<path d="M20 290 H300 Q380 290 390 250 Q370 200 300 195 H20Z" fill="#f4f6fa" stroke="#1d3b6f" stroke-width="5"/>
<path d="M20 255 H360" stroke="#1d3b6f" stroke-width="10"/><path d="M20 268 H350" stroke="#e23b3b" stroke-width="5"/>
<path d="M300 200 Q355 205 372 238 H310Z" fill="#1d3b6f"/>
<g fill="#9fc6ea" stroke="#1d3b6f" stroke-width="3"><rect x="40" y="210" width="42" height="28" rx="5"/><rect x="100" y="210" width="42" height="28" rx="5"/><rect x="160" y="210" width="42" height="28" rx="5"/><rect x="220" y="210" width="42" height="28" rx="5"/></g>
<g stroke="#fff" stroke-width="5" opacity=".8" stroke-linecap="round"><path d="M10 120 H140"/><path d="M60 150 H220"/><path d="M30 180 H120"/></g>''','#9ad0ff','#e6f4ff')
ART['billiards']=S('''<rect x="30" y="80" width="340" height="250" rx="30" fill="#6b3a1e"/><rect x="55" y="105" width="290" height="200" rx="12" fill="#1f8a4c"/>
<g fill="#111"><circle cx="58" cy="108" r="14"/><circle cx="342" cy="108" r="14"/><circle cx="58" cy="302" r="14"/><circle cx="342" cy="302" r="14"/><circle cx="200" cy="104" r="12"/><circle cx="200" cy="306" r="12"/></g>
<circle cx="250" cy="200" r="16" fill="#fff"/><circle cx="246" cy="195" r="5" fill="#fff" opacity=".6"/>
<circle cx="150" cy="170" r="16" fill="#e23b3b"/><circle cx="150" cy="240" r="16" fill="#f6e7a8"/><circle cx="146" cy="235" r="3" fill="#c39a1f"/>
<path d="M270 205 L395 260" stroke="#e9c48a" stroke-width="10" stroke-linecap="round"/><path d="M350 240 L395 260" stroke="#2b1a0c" stroke-width="11" stroke-linecap="round"/>
<path d="M30 360 h340" stroke="#000" stroke-opacity=".15" stroke-width="10"/>''','#203040','#3c5a70')
ART['cricket']=S('''<circle cx="200" cy="200" r="150" fill="#fff" opacity=".08"/>
<g transform="rotate(-30 200 200)"><rect x="185" y="70" width="30" height="80" rx="8" fill="#2b2b2b"/><path d="M175 150 H225 V320 Q200 340 175 320Z" fill="#f0d29a" stroke="#a87a35" stroke-width="5"/><path d="M200 165 V315" stroke="#a87a35" stroke-width="3"/></g>
<g fill="#f5efe0" stroke="#9d8b66" stroke-width="3"><rect x="275" y="220" width="12" height="120" rx="4"/><rect x="300" y="220" width="12" height="120" rx="4"/><rect x="325" y="220" width="12" height="120" rx="4"/></g>
<rect x="270" y="212" width="72" height="8" rx="3" fill="#d8c79b"/>
<circle cx="110" cy="300" r="34" fill="#c0262d"/><path d="M85 280 Q110 300 85 322 M135 280 Q110 300 135 322" stroke="#fff" stroke-width="3" fill="none" stroke-dasharray="5 4"/>
<text x="70" y="120" font-family="Anek Gujarati" font-weight="800" font-size="90" fill="#ffd36b">૩૧</text>''','#0b5d3b','#13895a')
ART['cal']=S('''<rect x="70" y="70" width="260" height="270" rx="22" fill="#fff" stroke="#7a1010" stroke-width="6"/><rect x="70" y="70" width="260" height="80" rx="22" fill="#b3241c"/><rect x="70" y="120" width="260" height="30" fill="#b3241c"/>
<rect x="120" y="45" width="16" height="55" rx="8" fill="#5c0d0d"/><rect x="264" y="45" width="16" height="55" rx="8" fill="#5c0d0d"/>
<text x="200" y="130" text-anchor="middle" font-family="Anek Gujarati" font-weight="700" font-size="40" fill="#fff">ડિસેમ્બર</text>
<text x="200" y="300" text-anchor="middle" font-family="Anek Gujarati" font-weight="800" font-size="140" fill="#7a1010">૨૮</text>''','#ffe7a8','#fff5d6')
def _board():
    o=''
    for r in range(4):
        for c in range(8):
            if (r+c)%2: o+=f'<rect x="{40+c*40}" y="{240+r*40}" width="40" height="40" fill="#6b3f1d"/>'
            else: o+=f'<rect x="{40+c*40}" y="{240+r*40}" width="40" height="40" fill="#f0d9b5"/>'
    return o
_K='<g transform="translate({x},{y})" fill="{f}" stroke="{s}" stroke-width="3"><rect x="-6" y="-120" width="12" height="36" rx="3"/><rect x="-18" y="-108" width="36" height="12" rx="3"/><path d="M-28 -80 Q0 -100 28 -80 L20 -20 L-20 -20 Z"/><rect x="-34" y="-22" width="68" height="14" rx="5"/><rect x="-40" y="-8" width="80" height="16" rx="6"/></g>'
_P='<g transform="translate({x},{y})" fill="{f}" stroke="{s}" stroke-width="3"><circle cx="0" cy="-62" r="16"/><path d="M-14 -48 L14 -48 L22 -18 L-22 -18 Z"/><rect x="-30" y="-20" width="60" height="12" rx="5"/><rect x="-34" y="-8" width="68" height="14" rx="6"/></g>'
ART['chess']=S(_board()+'<rect x="40" y="240" width="320" height="160" fill="none" stroke="#3b220e" stroke-width="6"/>'
 +_K.format(x=150,y=280,f='#f7f1e3',s='#3b220e')+_K.format(x=260,y=260,f='#1d1d1d',s='#d9b36a')+_P.format(x=330,y=300,f='#f7f1e3',s='#3b220e')+_P.format(x=80,y=320,f='#1d1d1d',s='#d9b36a'),'#2a3f5f','#1b2b44')
ART['factory']=S('''<rect x="60" y="120" width="34" height="140" fill="#5b5f66"/><rect x="120" y="90" width="34" height="170" fill="#4a4e55"/>
<circle cx="80" cy="100" r="18" fill="#d9dde3" opacity=".8"/><circle cx="100" cy="78" r="14" fill="#d9dde3" opacity=".6"/><circle cx="140" cy="70" r="18" fill="#d9dde3" opacity=".8"/><circle cx="162" cy="48" r="13" fill="#d9dde3" opacity=".6"/>
<path d="M40 380 L40 250 L130 200 L130 250 L220 200 L220 250 L310 200 L310 250 L360 250 L360 380 Z" fill="#7a2e1f"/>
<rect x="70" y="290" width="40" height="30" fill="#ffd36b"/><rect x="150" y="290" width="40" height="30" fill="#ffd36b"/><rect x="230" y="290" width="40" height="30" fill="#ffd36b"/><rect x="300" y="290" width="40" height="30" fill="#ffd36b"/>
<rect x="175" y="335" width="50" height="45" fill="#3a1610"/>
<path d="M300 90 l12 -4 4 -12 12 0 4 12 12 4 -6 11 6 11 -12 4 -4 12 -12 0 -4 -12 -12 -4 6 -11 z" fill="#e8a33d"/><circle cx="322" cy="101" r="9" fill="#2a3f5f"/>''','#2a3f5f','#9fb3c8')

ART['bat']=ART['cricket'].replace('<text x="70" y="120" font-family="Anek Gujarati" font-weight="800" font-size="90" fill="#ffd36b">૩૧</text>','<path d="M90 60 l10 24 26 2 -20 17 7 25 -23 -14 -23 14 7 -25 -20 -17 26 -2z" fill="#ffd36b"/>')
ART['court']=S('''<path d="M60 150 L200 80 L340 150 Z" fill="#f4efe6" stroke="#8a6d3b" stroke-width="5"/>
<rect x="60" y="150" width="280" height="18" fill="#e6dcc8"/>
<g fill="#f7f2e8" stroke="#a88a55" stroke-width="3">''' + ''.join(f'<rect x="{x}" y="172" width="26" height="140" rx="4"/>' for x in (80,130,187,244,294)) + '''</g>
<rect x="45" y="312" width="310" height="20" fill="#e6dcc8"/><rect x="30" y="332" width="340" height="20" fill="#d6c9ad"/>
<g transform="translate(200,118)" stroke="#8a6d3b" stroke-width="3"><path d="M-30 0 H30 M0 -14 V12" fill="none"/><path d="M-30 0 l-10 18 h20z M30 0 l-10 18 h20z" fill="#d9a441"/></g>''','#2f4a6b','#8aa2bd')
ART['vote']=S('''<rect x="95" y="190" width="210" height="150" rx="10" fill="#1f4e8c"/><rect x="95" y="190" width="210" height="34" rx="8" fill="#163a6a"/>
<rect x="160" y="200" width="80" height="10" rx="4" fill="#0b1f3a"/>
<g transform="rotate(-8 200 150)"><rect x="150" y="90" width="100" height="120" rx="6" fill="#fff" stroke="#c9c9c9" stroke-width="3"/>
<path d="M170 120 h60 M170 145 h60 M170 170 h40" stroke="#9aa5b1" stroke-width="6" stroke-linecap="round"/><path d="M214 170 l8 10 18 -22" stroke="#138808" stroke-width="7" fill="none" stroke-linecap="round"/></g>
<g fill="#fff" opacity=".9"><rect x="120" y="250" width="160" height="8" rx="4"/><rect x="120" y="272" width="120" height="8" rx="4"/></g>
<circle cx="70" cy="90" r="26" fill="#ff9933"/><circle cx="330" cy="90" r="26" fill="#138808"/>''','#dfe8f5','#f7f2ea')
ART['flower']=S('''<g transform="translate(200 190)">'''+''.join(f'<ellipse cx="0" cy="-62" rx="34" ry="62" fill="#e8457a" transform="rotate({a})"/>' for a in range(0,360,45))+'''<circle r="38" fill="#ffc53d"/></g>
<path d="M200 250 Q190 320 200 380" stroke="#2f7d32" stroke-width="12" fill="none"/><ellipse cx="160" cy="320" rx="40" ry="16" fill="#3a9b3e" transform="rotate(-25 160 320)"/><ellipse cx="240" cy="340" rx="40" ry="16" fill="#3a9b3e" transform="rotate(25 240 340)"/>''','#d8f3dc','#fff0f5')
ART['bus']=S('''<rect x="50" y="120" width="300" height="170" rx="26" fill="#c2410c"/><rect x="50" y="250" width="300" height="20" fill="#7c2d12"/>
'''+''.join(f'<rect x="{x}" y="145" width="52" height="60" rx="8" fill="#e0f2fe"/>' for x in (72,136,200,264))+'''<rect x="50" y="215" width="300" height="12" fill="#fde68a"/>
<circle cx="115" cy="295" r="30" fill="#1f2937"/><circle cx="115" cy="295" r="12" fill="#9ca3af"/><circle cx="290" cy="295" r="30" fill="#1f2937"/><circle cx="290" cy="295" r="12" fill="#9ca3af"/>
<rect x="30" y="330" width="340" height="10" rx="5" fill="#6b7280"/>''','#dbeafe','#f8fafc')
ART['archery']=S(''.join(f'<circle cx="200" cy="200" r="{r}" fill="{c}"/>' for r,c in ((150,'#fff'),(120,'#111827'),(90,'#2563eb'),(60,'#dc2626'),(30,'#facc15')))+'''
<line x1="200" y1="200" x2="350" y2="60" stroke="#78350f" stroke-width="8"/><path d="M350 60 l-6 30 l-24 -24 z" fill="#78350f"/><path d="M200 200 l22 -8 l-8 22 z" fill="#374151"/>''','#dcfce7','#f0fdf4')
