#!/usr/bin/env python3
"""Render animated HTML reel re-timed to a voiceover.
python3 render_vo.py page.html out.mp4 total_secs mood seed "v0:a0,v1:a1,..."  (video-time:anim-time knots)"""
import sys, subprocess, os, numpy as np
from playwright.sync_api import sync_playwright
html, out, secs, mood, seed, knots = sys.argv[1], os.path.abspath(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
kv = [tuple(map(float, k.split(':'))) for k in knots.split(',')]
V = np.array([a for a, b in kv]); A = np.array([b for a, b in kv])
amap = lambda t: float(np.interp(t, V, A))
FPS = 30; n = int(secs * FPS); K = '/home/claude/lg'; tmp = '/tmp/anim_vo_v.mp4'
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto('file://' + os.path.abspath(html)); pg.wait_for_timeout(800)
    for i in range(n):
        t = amap(i / FPS)
        pg.evaluate(f"(()=>{{document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t*1000}}});window.render&&window.render({t})}})()")
        ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
    b.close()
ff.stdin.close(); ff.wait()
mus = '/tmp/anim_vo_m.wav'
subprocess.run([sys.executable, '-I', f'{K}/gen_music.py', mood, f'{secs:.2f}', mus, seed], check=True)
cues = [v for v, a in kv[1:-1]]
inputs = ['-i', tmp, '-i', mus]; filt = ['[1:a]volume=0.6[m]']; mix = ['[m]']
for j, ts in enumerate(cues):
    inputs += ['-i', f'{K}/music/sfx_whoosh.wav']; ms = int(ts * 1000)
    filt.append(f'[{j+2}:a]volume=0.35,adelay={ms}|{ms}[s{j}]'); mix.append(f'[s{j}]')
filt.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0,alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', ';'.join(filt), '-map', '0:v', '-map', '[a]',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-t', f'{secs:.2f}', '-movflags', '+faststart', out], check=True)
print('ok', out)
