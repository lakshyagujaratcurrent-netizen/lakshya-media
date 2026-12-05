#!/usr/bin/env python3
"""Original (self-made, copyright-free) background music for Lakshya Gujarat reels.
Usage: python3 gen_music.py <mood> <seconds> <out.wav> [seed]
moods: quiz (tense, timer feel), energetic (CA / challenge), calm (mnemonic / tips),
       bright (language / true-false), news (current affairs), focus (maths / reasoning)"""
import sys, wave, numpy as np
mood, secs, outp = sys.argv[1], float(sys.argv[2]), sys.argv[3]
seed = int(sys.argv[4]) if len(sys.argv) > 4 else abs(hash(outp)) % 10000
rng = np.random.default_rng(seed); SR = 44100
N = lambda m: 440 * 2 ** ((m - 69) / 12)
PRESETS = {  # bpm range, key root, progression (scale degrees as chord roots w/ quality), drums, arp
 'quiz':      dict(bpm=(118, 128), prog=[[0,'m'],[5,'M'],[3,'M'],[7,'M']], drums='four', arp=16, pad=.05, bass=8),
 'energetic': dict(bpm=(120, 128), prog=[[0,'M'],[7,'M'],[9,'m'],[5,'M']], drums='four', arp=8, pad=.04, bass=8),
 'calm':      dict(bpm=(84, 92),   prog=[[0,'M'],[9,'m'],[5,'M'],[7,'M']], drums='soft', arp=8, pad=.06, bass=2),
 'bright':    dict(bpm=(104, 112), prog=[[0,'M'],[5,'M'],[7,'M'],[5,'M']], drums='pop',  arp=8, pad=.045, bass=4),
 'news':      dict(bpm=(108, 116), prog=[[0,'m'],[8,'M'],[3,'M'],[10,'M']], drums='pop', arp=16, pad=.045, bass=8),
 'focus':     dict(bpm=(96, 104),  prog=[[0,'m'],[3,'M'],[10,'M'],[5,'m']], drums='soft', arp=16, pad=.05, bass=4),
}
P = PRESETS.get(mood, PRESETS['energetic'])
bpm = rng.uniform(*P['bpm']); beat = 60 / bpm
key = int(rng.choice([45, 47, 48, 50, 52, 53, 55]))  # varies daily
L = int(SR * secs) + SR; out = np.zeros((L, 2))
def add(sig, start, gain=1.0, pan=0.0):
    s = int(start * SR)
    if s >= L: return
    e = min(L, s + len(sig)); seg = sig[:e - s] * gain
    out[s:e, 0] += seg * (1 - pan); out[s:e, 1] += seg * (1 + pan)
def env(n, a=.005, d=.3):
    x = np.arange(n) / SR; return np.minimum(1, x / a) * np.exp(-x / d)
def kick():
    n = int(.35 * SR); x = np.arange(n) / SR; f = 50 + 90 * np.exp(-x * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 9)
def noise(n, dec): w = rng.standard_normal(n); w = np.diff(np.concatenate([[0], w])); return w * np.exp(-np.arange(n) / SR * dec)
def tone(f, dur, kind='saw', a=.01, d=.5):
    n = int(dur * SR); x = np.arange(n) / SR
    if kind == 'saw': s = sum(np.sin(2 * np.pi * f * k * x) / k for k in range(1, 7))
    elif kind == 'pluck': s = np.sin(2*np.pi*f*x) + .4*np.sin(4*np.pi*f*x) + .2*np.sin(6*np.pi*f*x)
    elif kind == 'bell': s = np.sin(2*np.pi*f*x) + .3*np.sin(2*np.pi*f*2.76*x)
    else: s = np.sin(2 * np.pi * f * x)
    return s * env(n, a, d)
def chord(root, q):
    third = 3 if q == 'm' else 4; return [root, root + third, root + 7]
bar_len = 4 * beat; bars = int(np.ceil(secs / bar_len)) + 1
arp_kind = rng.choice(['pluck', 'bell']); arp_pat = rng.permutation([0, 1, 2, 1])
for bar in range(bars):
    b0 = bar * bar_len; deg, q = P['prog'][bar % 4]; ch = [key + deg + c for c in chord(0, q)]
    intro = bar == 0
    for k in range(4):
        t0 = b0 + k * beat
        if P['drums'] in ('four', 'pop') and not intro: add(kick(), t0, .85 if P['drums'] == 'four' or k in (0, 2) else 0)
        if P['drums'] == 'soft' and k in (0, 2) and not intro: add(kick(), t0, .45)
        add(noise(int(.05 * SR), 60), t0 + beat / 2, .25, .3)
        if k in (1, 3) and not intro and P['drums'] != 'soft': add(noise(int(.2 * SR), 18), t0, .3, -.2)
    if not intro:
        step = bar_len / P['bass']
        for k in range(P['bass']): add(tone(N(ch[0] - 12), step * .9, 'sine', .005, .2 if P['bass'] > 2 else .9), b0 + k * step, .55)
    for m in ch: add(tone(N(m), bar_len, 'saw', .3, 1.8), b0, P['pad'], rng.uniform(-.4, .4))
    step = bar_len / P['arp']; seq = [ch[i] + 12 for i in arp_pat]
    for k in range(P['arp']): add(tone(N(seq[k % 4]), step, arp_kind, .002, .14), b0 + k * step, .1, .35 if k % 2 else -.35)
out = out[:int(SR * secs)]; out = out / (np.max(np.abs(out)) + 1e-9) * .8
fi = int(.3 * SR); fo = int(1.5 * SR)
out[:fi] *= np.linspace(0, 1, fi)[:, None]; out[-fo:] *= np.linspace(1, 0, fo)[:, None]
a = (np.clip(out, -1, 1) * 32767).astype('<i2')
with wave.open(outp, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())
print(f'{outp}: mood={mood} bpm={bpm:.0f} key={key} seed={seed} {secs}s')

