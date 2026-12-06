# -*- coding: utf-8 -*-
"""Build per-line VO with local avocado TTS (Bengali) + timing JSON + envelopes. Story 53."""
import json, os, subprocess, sys, wave
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
from story import SHOTS

VO_DIR = os.path.join(BASE, 'vo')
os.makedirs(VO_DIR, exist_ok=True)
LINE_PAUSE = 0.25
SHOT_TAIL = 0.3

VOICE_MAP = {
    'narrator': ('avocado_v2:casper', 100),
    'son': ('avocado_v2:casper', 100),
    'mother': ('avocado_v2:isabella', 100),
}

def probe_dur(p):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                         capture_output=True, text=True)
    return float(out.stdout.strip())

def synth_line(text, voice_key, out_mp3):
    voice, speed = VOICE_MAP[voice_key]
    import time
    last = None
    for attempt in range(8):
        r = subprocess.run(['/opt/hatch/bin/tts', 'speak', '--text-stdin', '--voice', voice,
                            '--language', 'bn', '--speed', str(speed), '--output', out_mp3],
                           input=text, capture_output=True, text=True, timeout=180)
        if r.returncode == 0 and os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 1000:
            return
        last = r
        print(f'  tts retry {attempt+1} for {text[:24]}', flush=True)
        time.sleep(6)
    raise RuntimeError(f'tts failed: {last.stdout[-300:]} {last.stderr[-300:]}')

def to_wav(mp3, wav):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', mp3, '-ar', '24000', '-ac', '1', wav], check=True)

def envelope(wav_path, hop_ms=40):
    with wave.open(wav_path) as w:
        n = w.getnframes(); sr = w.getframerate()
        raw = w.readframes(n)
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    hop = int(sr * hop_ms / 1000)
    env = []
    for i in range(0, len(x), hop):
        seg = x[i:i+hop]
        env.append(float(np.sqrt(np.mean(seg**2))) if len(seg) else 0.0)
    return env

def main():
    timing = []
    t = 0.0
    for si, shot in enumerate(SHOTS):
        shot_start = t
        lines_out = []
        for li, line in enumerate(shot['lines']):
            mp3 = os.path.join(VO_DIR, f's{si}_l{li}.mp3')
            wav = os.path.join(VO_DIR, f's{si}_l{li}.wav')
            if not os.path.exists(wav):
                synth_line(line['text'], line['voice'], mp3)
                to_wav(mp3, wav)
            d = probe_dur(wav)
            env = envelope(wav)
            lines_out.append(dict(file=wav, sp=line['sp'], text=line['text'], dur=d,
                                  start=t, end=t+d, env=env, expr=line.get('expr', {}),
                                  hl=line.get('hl', []), insert=line.get('insert'),
                                  insert_lines=line.get('insert_lines'), insert_tag=line.get('insert_tag'),
                                  pitha_state=line.get('pitha_state'), dance_state=line.get('dance_state'),
                                  laugh_state=line.get('laugh_state')))
            print(f'shot {si} line {li}: {d:.2f}s {line["text"][:28]}', flush=True)
            t += d + LINE_PAUSE
        shot_end = t - LINE_PAUSE + SHOT_TAIL
        timing.append(dict(shot=si, start=shot_start, end=shot_end, lines=lines_out))
        t = shot_end
    json.dump(dict(total=t, shots=timing), open(os.path.join(BASE, 'timing.json'), 'w'), ensure_ascii=False)
    print(f'TOTAL {t:.1f}s')

if __name__ == '__main__':
    main()
