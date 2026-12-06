# -*- coding: utf-8 -*-
"""Story 53 selective scoring: 5 cues at emotional beats (music RMS under
dialogue = VO RMS -28dB, raised-cosine fades, non-cue pauses silent).
Tone: the quiet smile, the plan, pitha comedy, the real laughter,
the daily ten minutes.
Mix covers story + 6.5s official end-card; resolve ends at story end -0.4s."""
import json, os, sys, wave
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser('~/workspace/bangla_animated_story/pilot_babar_choshma'))
from music import note, SR

timing = json.load(open(os.path.join(BASE, 'timing.json')))
STORY = timing['total'] + 1.0
TOTAL = STORY + 6.5
N = int(TOTAL * SR)

def L(si, li):
    return timing['shots'][si]['lines'][li]

vo = np.zeros(N, dtype=np.float32)
for sh in timing['shots']:
    for ln in sh['lines']:
        with wave.open(ln['file']) as w:
            raw = w.readframes(w.getnframes())
        x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
        s = int(ln['start'] * SR)
        vo[s:s+len(x)] += x[:max(0, N - s)]
vo = np.clip(vo, -0.98, 0.98)

dlg = np.zeros(N, bool)
for sh in timing['shots']:
    for ln in sh['lines']:
        dlg[int(ln['start']*SR):int((ln['start']+ln['dur'])*SR)] = True

def place(track, seg, t0):
    s = int(t0 * SR)
    e = min(len(track), s + len(seg))
    if e > s:
        track[s:e] += seg[:e-s]

def raised_cosine_env(n, fade_in, fade_out):
    env = np.ones(n, dtype=np.float32)
    fi, fo = int(fade_in*SR), int(fade_out*SR)
    if fi > 0:
        env[:fi] *= 0.5 - 0.5*np.cos(np.linspace(0, np.pi, fi))
    if fo > 0:
        env[-fo:] *= 0.5 + 0.5*np.cos(np.linspace(0, np.pi, fo))
    return env

def gain_curve(n, points):
    ts = np.array([p[0] for p in points], dtype=np.float64)
    gs = np.array([p[1] for p in points], dtype=np.float64)
    t = np.arange(n) / SR
    g = np.interp(t, ts, gs)
    k = max(1, int(0.4*SR))
    g = np.convolve(g, np.ones(k)/k, mode='same')
    return g.astype(np.float32)

Am = [220.0, 261.63, 329.63]
F  = [174.61, 220.0, 261.63]
C  = [261.63, 329.63, 392.0]
G  = [196.0, 246.94, 293.66]
FLUTE = {id(Am): 440.0, id(F): 523.25, id(C): 659.25, id(G): 587.33}

def arpeggio(track, t0, chord, kind='piano', vol=0.16, step=0.55, dur=1.7, root_pad=0.0):
    for i, f in enumerate(chord):
        place(track, note(f*2, dur, kind, vol), t0 + i*step)
    if root_pad > 0:
        place(track, note(chord[0], step*len(chord)+1.5, 'flute', root_pad), t0)

def auto_seq(track, t0, dur, chords, step=4.0):
    t = 0.3
    i = 0
    while t < dur - 1.0:
        chord = chords[i % len(chords)]
        arpeggio(track, t0 + t, chord, vol=0.14, root_pad=0.045)
        if i % 2 == 0:
            place(track, note(FLUTE[id(chord)], 2.1, 'flute', 0.07), t0 + t + 1.6)
        t += step
        i += 1

def swell_gain(t0, t1, peak_at=None):
    mid = peak_at if peak_at is not None else t0 + (t1 - t0) * 0.5
    return [(t0, 0.0), (t0 + 1.3, 0.9), (mid, 1.0), (t1 - 2.0, 0.75), (t1, 0.0)]

cues = []
# Cue 1: The quiet smile noticed (somber-warm). 0 -> S1 end
t1 = timing['shots'][0]['end'] + 0.3
tr = np.zeros(N, dtype=np.float32)
auto_seq(tr, 0.0, t1, [Am, F, Am, G], step=5.0)
cues.append(('Cue 1 Quiet smile', 0.0, t1, tr, swell_gain(0.0, t1, peak_at=L(0, 5)['start']), 1.2, 1.5))

# Cue 2: The plan (hope rising). S2
c2a = L(1, 0)['start'] - 0.4
c2b = timing['shots'][1]['end'] + 0.3
tr = np.zeros(N, dtype=np.float32)
auto_seq(tr, c2a, c2b - c2a, [F, Am, F, C], step=4.6)
cues.append(('Cue 2 The plan', c2a, c2b, tr, swell_gain(c2a, c2b, peak_at=L(1, 3)['start']), 1.2, 1.5))

# Cue 3: Pitha comedy (light and warm). S3 -> S4
c3a = L(2, 0)['start'] - 0.4
c3b = timing['shots'][3]['end'] + 0.3
tr = np.zeros(N, dtype=np.float32)
auto_seq(tr, c3a, c3b - c3a, [C, F, C, G], step=4.4)
cues.append(('Cue 3 Pitha comedy', c3a, c3b, tr, swell_gain(c3a, c3b, peak_at=L(3, 3)['start']), 1.3, 1.5))

# Cue 4: Story, dance and the real laughter (emotional peak). S5 -> S7
c4a = L(4, 0)['start'] - 0.4
c4b = timing['shots'][6]['end'] + 0.3
tr = np.zeros(N, dtype=np.float32)
auto_seq(tr, c4a, c4b - c4a, [F, C, F, C], step=4.4)
cues.append(('Cue 4 Mothers laughter', c4a, c4b, tr,
             swell_gain(c4a, c4b, peak_at=L(6, 2)['start']), 1.3, 1.5))

# Cue 5: Ten minutes resolve. S8 start -> story end - 0.4s
c5a = L(7, 0)['start'] - 0.6
c5b = STORY - 0.4
tr = np.zeros(N, dtype=np.float32)
auto_seq(tr, c5a, c5b - c5a, [C, F, C, G], step=4.6)
cues.append(('Cue 5 Ten minutes resolve', c5a, c5b, tr,
             [(c5a, 0.0), (c5a + 1.4, 0.9), (L(7, 2)['start'], 1.0), (c5b - 4.5, 0.6), (c5b, 0.0)], 1.3, 1.5))

vo_act = vo[dlg]; vo_act = vo_act[np.abs(vo_act) > 0.003]
vo_rms_db = 20*np.log10(np.sqrt(np.mean(vo_act**2)))
target_db = vo_rms_db - 28.0
print(f'VO active RMS {vo_rms_db:.1f} dBFS -> music-under-dialogue target {target_db:.1f} dBFS')

music = np.zeros(N, dtype=np.float32)
cue_map = []
for name, t0, t1, tr, pts, fi, fo in cues:
    seg = tr[int(t0*SR):int(t1*SR)].copy()
    seg *= raised_cosine_env(len(seg), fi, fo)
    seg *= gain_curve(len(seg), [(p[0]-t0, p[1]) for p in pts])
    full = np.zeros(N, dtype=np.float32)
    full[int(t0*SR):int(t0*SR)+len(seg)] = seg
    m = full[dlg]; m = m[np.abs(m) > 1e-5]
    rms_db = 20*np.log10(np.sqrt(np.mean(m**2))) if len(m) else -99
    scale = 10**((target_db - rms_db)/20)
    seg *= scale
    music[int(t0*SR):int(t0*SR)+len(seg)] += seg
    cue_map.append((name, round(t0, 2), round(t1, 2)))
    print(f'{name}: {t0:.2f}-{t1:.2f}s raw dlg-RMS {rms_db:.1f} dB -> scale {scale:.3f}')

mix = np.clip(vo + music, -0.98, 0.98)
mix_path = os.path.join(BASE, 'render', 'mix_selective.wav')
with wave.open(mix_path, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix*32767).astype(np.int16).tobytes())
print('mix written, peak', float(np.max(np.abs(mix))), 'dur', TOTAL)
json.dump({'cues': cue_map, 'vo_rms_db': float(vo_rms_db), 'target_db': float(target_db),
           'story_dur': STORY, 'total_dur': TOTAL},
          open(os.path.join(BASE, 'render', 'cue_map.json'), 'w'), indent=1)
