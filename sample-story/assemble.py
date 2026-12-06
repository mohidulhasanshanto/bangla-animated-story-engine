# -*- coding: utf-8 -*-
"""Assemble story 53 final: raw story video + official end-card (concat filter,
explicit -map) + selective mix; two-pass loudnorm I=-14.9 TP=-1.5 (pure gain trim,
no alimiter — alimiter auto-levels and overshoots).
NOTE: intermediates are always regenerated (story37 stale-reuse bug)."""
import json, os, subprocess, sys

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, 'render', 'story53_raw.mp4')
MIX = os.path.join(BASE, 'render', 'mix_selective.wav')
ENDCARD = os.path.expanduser('~/workspace/bangla_animated_story/odrishyo_kabbo/endcard/endcard_segment_official.mp4')
OUT = os.path.join(BASE, '053-mayer-hashi-final.mp4')
TMP = os.path.join(BASE, 'render', 'assembled_pre_norm.mp4')
NORM = os.path.join(BASE, 'render', 'normed.mp4')

def run(cmd):
    print(' '.join(cmd[:8]), '...', flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-2000:]); sys.exit(1)
    return r

def parse_loudnorm(stderr):
    i = stderr.rfind('{')
    j = stderr.find('}', i)
    return json.loads(stderr[i:j+1])

# 0) delete stale intermediates (story37 lesson)
for p in (TMP, NORM):
    if os.path.exists(p):
        os.remove(p)

# 1) concat video (story raw + end-card) with mix audio
run(['ffmpeg', '-y', '-v', 'error', '-i', RAW, '-i', ENDCARD, '-i', MIX,
     '-filter_complex', '[0:v][1:v]concat=n=2:v=1:a=0[v]',
     '-map', '[v]', '-map', '2:a',
     '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30',
     '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', TMP])

# 2) loudnorm pass 1 (measure)
r = subprocess.run(['ffmpeg', '-i', TMP, '-map', '0:a', '-af',
                    'loudnorm=I=-14.9:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                   capture_output=True, text=True)
m = parse_loudnorm(r.stderr)
print('measured:', {k: m[k] for k in ('input_i', 'input_tp', 'input_lra', 'input_thresh', 'target_offset')})

# 3) loudnorm pass 2 (measured, dynamic, TP headroom -2.2) — NO alimiter
af = (f"loudnorm=I=-14.9:TP=-2.2:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
      f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=false")
run(['ffmpeg', '-y', '-v', 'error', '-i', TMP, '-map', '0:v', '-map', '0:a',
     '-c:v', 'copy', '-af', af, '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', NORM])

def measure(p):
    r = subprocess.run(['ffmpeg', '-i', p, '-map', '0:a', '-af',
                        'loudnorm=I=-14.9:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True)
    return parse_loudnorm(r.stderr)

m2 = measure(NORM)
print('normed:', {k: m2[k] for k in ('input_i', 'input_tp')})
# pure gain trim: hit -14.9 LUFS, never push TP above -1.5
gain = min(-14.9 - float(m2['input_i']), -1.5 - float(m2['input_tp']))
print(f'gain trim {gain:.2f} dB')
run(['ffmpeg', '-y', '-v', 'error', '-i', NORM, '-map', '0:v', '-map', '0:a',
     '-c:v', 'copy', '-af', f'volume={gain:.2f}dB', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', OUT])

# 4) verify loudness of final
m3 = measure(OUT)
print('FINAL loudness:', {k: m3[k] for k in ('input_i', 'input_tp', 'input_lra')})
d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size', '-of', 'csv=p=0', OUT],
                   capture_output=True, text=True).stdout.strip()
print('FINAL:', OUT, d)
