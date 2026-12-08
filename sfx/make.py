"""Bruitages de QuantumShapes, fabriqués par modélisation physique (numpy/scipy).
Matières : bois (marimba, wood-block), carton (thump), papier (froissement, déchirure,
page), métal (pièce, clochette), ruban adhésif. Chaque son passe dans une petite
pièce (réverbération courte) pour sonner « enregistré dans un atelier »."""
import numpy as np, os, subprocess
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100
rng = np.random.default_rng(7)
OUT = os.path.join(os.path.dirname(__file__), 'out'); os.makedirs(OUT, exist_ok=True)

def t(d): return np.arange(int(d * SR)) / SR
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def noise(d): return rng.standard_normal(int(d * SR))
def env(d, a=0.002, dec=0.1):
    tt = t(d); e = np.exp(-tt / dec); n = max(1, int(a * SR)); e[:n] *= np.linspace(0, 1, n); return e
def pad(x, d):
    n = int(d * SR); return np.pad(x, (0, max(0, n - len(x))))[:max(n, len(x))]
def mix(*parts):
    n = max(len(p) for p in parts); o = np.zeros(n)
    for p in parts: o[:len(p)] += p
    return o
def at(x, s):  # décale de s secondes
    return np.concatenate([np.zeros(int(s * SR)), x])

def modal(f0, ratios, amps, decays, d, detune=0.004):
    tt = t(d); o = np.zeros_like(tt)
    for r, a, dc in zip(ratios, amps, decays):
        f = f0 * r * (1 + rng.uniform(-detune, detune))
        o += a * np.sin(2 * np.pi * f * tt + rng.uniform(0, 6.28)) * np.exp(-tt / dc)
    fo = min(len(o), int(.03 * SR)); o[-fo:] *= np.linspace(1, 0, fo) ** 2
    return o

def mallet(d=0.01, lo=800, hi=6000):
    return bp(noise(d), lo, hi) * env(d, 0.0003, d / 3)

# ---------- instruments ----------
def marimba(f, d=0.9, hard=1.0):
    body = modal(f, [1, 3.98, 9.2, 15.4], [1, .35, .12, .05], [.45, .12, .04, .02], d)
    return body + .25 * hard * pad(mallet(.012, 1500, 7000), d)
def kalimba(f, d=1.2):
    body = modal(f, [1, 5.93, 13.0], [1, .25, .08], [.7, .08, .03], d, .002)
    return body + .15 * pad(mallet(.008, 2500, 9000), d)
def glock(f, d=1.6):
    return modal(f, [1, 2.76, 5.40, 8.93], [1, .5, .25, .12], [1.1, .4, .18, .08], d, .001) + .1 * pad(mallet(.005, 4000, 12000), d)
def woodblock(f, d=0.18):
    return modal(f, [1, 1.58, 2.52, 3.9], [1, .5, .3, .15], [.035, .022, .014, .008], d) + .4 * pad(mallet(.006, 1000, 8000), d)
def thump(f=95, d=0.25, bright=1.0):  # carton qu'on pose
    tt = t(d)
    body = np.sin(2 * np.pi * (f * (1 + .6 * np.exp(-tt / .015))) * tt) * np.exp(-tt / .055)
    box = bp(noise(d), 180, 520) * env(d, .001, .04)
    slap = bp(noise(d), 1200, 5000) * env(d, .0005, .008) * bright
    return body + .7 * box + .35 * slap
def rustle(d=0.3, grains=14, lo=2500, hi=9000, rough=1.0):
    o = np.zeros(int(d * SR))
    for _ in range(grains):
        g = bp(noise(.02), lo, hi) * env(.02, .001, .006) * rng.uniform(.3, 1) * rough
        s = int(rng.uniform(0, d - .025) * SR); o[s:s + len(g)] += g
    return o * np.hanning(len(o)) ** .3
def tear(d=0.28):
    n = noise(d); am = np.abs(lp(rng.standard_normal(len(n)), 60)); am /= am.max()
    o = bp(n, 1800, 7000) * (am ** 2) * np.linspace(1, .4, len(n))
    return o + .3 * rustle(d, 20, 3000, 10000)
def page(d=0.22):  # page qu'on tourne
    n = noise(d); tt = t(d); o = np.zeros_like(n); seg = 256
    for i in range(0, len(n) - seg, seg):
        fc = 600 + 3500 * (i / len(n)); o[i:i + seg] = bp(n[i:i + seg] if i == 0 else n[i - seg:i + seg], fc, fc * 2.2)[-seg:]
    return o * np.sin(np.pi * tt / d) ** 1.5 * .9
def whoosh(d=0.35, up=True):
    n = noise(d); o = np.zeros_like(n); seg = 512; N = len(n)
    for i in range(0, N, seg):
        p = i / N; p = p if up else 1 - p; fc = 300 + 2200 * p
        blk = n[max(0, i - seg):i + seg]; o[i:i + seg] = bp(blk, fc, fc * 1.8)[-len(o[i:i + seg]):]
    return o * np.sin(np.pi * t(d) / d) ** 2
def coin(f=2300, d=0.6):
    return modal(f, [1, 2.32, 4.25, 6.63, 9.38], [1, .7, .5, .3, .15], [.35, .22, .15, .09, .05], d, .002) + .3 * pad(mallet(.004, 4000, 14000), d)
def click(f=2600, d=0.03):
    return woodblock(f, d)
def tape(d=0.3):  # ruban adhésif qu'on tire
    n = bp(noise(d), 900, 4500); crack = (rng.random(len(n)) < .004) * rng.uniform(.5, 1, len(n))
    crack = bp(crack.astype(float), 2000, 9000) * 6
    return (n * .5 + crack) * np.sin(np.pi * t(d) / d) ** .6
def drawer(d=0.4):
    n = lp(noise(d), 700) * (0.6 + .4 * np.sin(2 * np.pi * 23 * t(d))) * np.sin(np.pi * t(d) / d) ** .8
    return mix(n, at(thump(110, .2, .5), d - .08))

def room(x, wet=.16, size=.2):
    ir = noise(size) * np.exp(-t(size) / (size / 5)); ir = lp(ir, 5000); ir /= np.sqrt(np.sum(ir ** 2))
    return x + wet * fftconvolve(x, ir)[:len(x) + 0]
def finish(x, name, peak=.85, wet=.16):
    x = np.concatenate([x, np.zeros(int(.25 * SR))]); x = room(x, wet); x = hp(x, 40)
    x = x / (np.max(np.abs(x)) + 1e-9) * peak
    # coupe le silence de fin
    idx = np.where(np.abs(x) > 1e-3)[0]; x = x[:idx[-1] + 200] if len(idx) else x
    fo = min(len(x), int(.02 * SR)); x[-fo:] *= np.linspace(1, 0, fo)
    wav = os.path.join(OUT, name + '.wav'); import wave
    with wave.open(wav, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-ac', '1', '-b:a', '80k', os.path.join(OUT, name + '.mp3')], check=True)

def seq(notes, fn, step, d=None):  # notes en Hz, jouées à la suite
    parts = [at(fn(f), i * step) for i, f in enumerate(notes)]; return mix(*parts)

N = lambda m: 440 * 2 ** ((m - 69) / 12)  # note MIDI -> Hz
S = {}
S['deliver'] = mix(woodblock(N(84), .12) * .9, .3 * kalimba(N(96), .6))
S['place'] = thump(95, .25)
S['place_belt'] = mix(thump(140, .16, 1.4) * .8, .2 * click(3200))
S['place_q'] = mix(thump(95, .2) * .7, .35 * glock(N(91), .6))
S['fail'] = mix(woodblock(N(50), .15), at(woodblock(N(47), .2), .11))
S['delete'] = mix(tear(.16) * .9, .5 * thump(70, .12, .3))
S['erase_zone'] = mix(tear(.32), at(rustle(.3, 20, 1500, 8000), .05), .4 * thump(60, .3, .2))
S['drop_tool'] = click(1800, .05)
S['belt_cancel'] = mix(rustle(.15, 6, 1500, 6000), thump(80, .15, .2) * .6)
S['tick'] = click(3400, .03) * .7
S['belt_done'] = mix(tape(.12) * .6, at(click(2400, .04), .02))
S['belt_done2'] = click(3000, .04)
S['speed'] = mix(*[at(click(2200 + 300 * i, .03), i * .028) for i in range(3)])
S['rotate'] = mix(click(2800, .03), at(click(2300, .03), .035))
S['pick'] = mix(click(2000, .05), .3 * rustle(.05, 3))
S['assign'] = mix(thump(170, .12, 1.2) * .6, at(click(2900, .04), .01))
S['flip'] = page(.18)
S['upgrade'] = mix(seq([N(67), N(71), N(74), N(79)], lambda f: marimba(f, .7), .075), at(coin(1800, .5) * .4, .28))
S['clip'] = tape(.25)
S['move'] = mix(whoosh(.3, True) * .8, .3 * rustle(.2, 6))
S['stamp'] = mix(thump(75, .25, 1.6), at(rustle(.08, 4, 3000, 9000), .01) * .6)
S['paste'] = mix(thump(90, .25), at(thump(120, .2), .06) * .7, at(thump(105, .2), .12) * .5)
S['order'] = mix(seq([N(76), N(79), N(84)], kalimba, .07), at(coin(2600, .5) * .5, .2))
S['achieve'] = mix(seq([N(79), N(84), N(88), N(91)], glock, .09), at(rustle(.4, 18, 3000, 9000) * .25, .1))
S['levelup'] = mix(seq([N(60), N(64), N(67), N(72), N(76)], lambda f: marimba(f, 1.0), .085), at(seq([N(84), N(88)], glock, .1) * .45, .42), at(rustle(.6, 30, 2500, 9000) * .3, .3))
S['reroll'] = mix(rustle(.25, 12, 2000, 8000), at(page(.15) * .6, .05))
S['buy'] = mix(coin(2400, .6), at(coin(3100, .5) * .7, .08), at(glock(N(88), .8) * .4, .15))
S['drawer'] = drawer(.38)
S['switch'] = mix(click(1500, .04), at(click(2600, .03), .03))
S['send'] = mix(drawer(.3) * .6, at(seq([N(72), N(79)], kalimba, .07) * .5, .15))
S['dump'] = mix(rustle(.4, 24, 1200, 7000), at(thump(65, .3, .3), .05))
S['recipe'] = mix(page(.22), at(click(2600, .03) * .4, .18))
S['step'] = seq([N(79), N(86)], kalimba, .08)
S['refuse'] = mix(woodblock(N(43), .2), at(woodblock(N(42), .25), .13))
S['unlock'] = mix(drawer(.35) * .7, at(seq([N(60), N(67), N(72), N(76), N(79)], lambda f: marimba(f, 1.0), .08), .25), at(glock(N(91), 1.2) * .35, .65))
S['emblem'] = mix(click(1700, .04), .3 * rustle(.04, 2, 3000, 8000))
S['home'] = mix(whoosh(.4, False) * .9, .3 * at(thump(110, .15, .4), .3))
gains = {}
for k, x in S.items():
    finish(x, k, wet=.22 if k in ('levelup', 'achieve', 'upgrade', 'unlock', 'order', 'buy', 'step') else .14)
print(len(S), 'sons')
