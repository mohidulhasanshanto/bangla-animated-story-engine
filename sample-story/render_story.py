# -*- coding: utf-8 -*-
"""Story 53 renderer: rig v2 + plates53 (evening home, kitchen, pitha pan
states, dance notes, laugh sparkles; plan53/clock53 inserts). 1920x1080 30fps.
Pattern from story52 (sprite-cache fix kept)."""
import json, math, os, subprocess, sys, wave, hashlib, time
import numpy as np
from PIL import Image, ImageDraw

BASE = os.path.dirname(os.path.abspath(__file__))
RIG = os.path.expanduser('~/workspace/bangla_animated_story/rig_system')
sys.path.insert(0, RIG); sys.path.insert(0, BASE)
from story import SHOTS, NAMES, TAG_COLORS
import backgrounds_v2, textfx_v2, plates53, rig_v2
from rig_v2 import draw_character, draw_contact_shadow

W, H, FPS = 1920, 1080, 30
SR = 24000
timing = json.load(open(os.path.join(BASE, 'timing.json')))
TOTAL = timing['total'] + 1.0

PLATES = dict(backgrounds_v2.PLATES)
PLATES['home53'] = plates53.home53
PLATES['kitchen53'] = plates53.kitchen53

_plate_cache = {}
def plate(name):
    if name not in _plate_cache:
        _plate_cache[name] = PLATES[name]().convert('RGBA')
    return _plate_cache[name]

_c2 = {}
_c2r = {}
def char2(c, expr, mouth, bstage, walk_phase, phase_b, tear_phase, tilt, gl, gr, arm_l, arm_r):
    # tear_phase only matters for tear expressions; including it in every key
    # explodes the cache key space and forces constant sprite redraws
    tear_phase = round(tear_phase * 4) / 4 if expr in ('crying', 'holding_tears') else 0.0
    gl = round(gl * 10) / 10; gr = round(gr * 10) / 10
    key = (c['name'], c['pose'], arm_l, arm_r, expr, mouth, bstage, c['angle'], c['glasses'], c['prop'],
           walk_phase, phase_b, tear_phase, tilt, gl, gr, c.get('look', 0))
    if key not in _c2:
        if len(_c2) > 250: _c2.clear(); _c2r.clear()
        draw_name = c['name']
        _c2[key] = draw_character(draw_name, pose=c['pose'], arm_l=arm_l, arm_r=arm_r, expr=expr, mouth=mouth,
                                  blink=False, angle=c['angle'], walk_phase=walk_phase, glasses_state=c['glasses'],
                                  prop=c['prop'], phase=phase_b*0.9, look=c.get('look', 0),
                                  tear_phase=tear_phase, head_tilt=tilt, gesture_l=gl, gesture_r=gr, blink_stage=bstage)
    return _c2[key], key

def char2r(spr, key, tw, th):
    # keyed by the full character key (NOT id(spr): id() reuse after cache
    # clear returned stale sprites of other characters — story27 QC defect)
    k = (key, tw, th)
    if k not in _c2r:
        if len(_c2r) > 350: _c2r.clear()
        _c2r[k] = spr.resize((tw, th), Image.BILINEAR)
    return _c2r[k]

_text_cache = {}
def cached(key, fn):
    if key not in _text_cache: _text_cache[key] = fn()
    return _text_cache[key]

def _shadow_ov(sw):
    ov = Image.new('RGBA', (sw+8, 40), (0, 0, 0, 0))
    draw_contact_shadow(ImageDraw.Draw(ov), sw//2+4, 20, sw)
    return ov

def blink_stage_at(name, t):
    seed = int(hashlib.md5(name.encode()).hexdigest()[:4], 16)
    period = 3.2 + (seed % 17) / 10.0
    ph = (t + seed % 7) % period
    if ph < 0.16: return 'half'
    if ph < 0.23: return 'closed'
    if ph < 0.39: return 'half'
    return None

def mouth_from_env(env, idx):
    if idx >= len(env): return None
    v = env[idx]
    if v < 0.015: return 'closed'
    if v < 0.05: return 'slight'
    if v < 0.11: return 'open'
    prev = env[idx-1] if idx > 0 else v
    return 'teeth' if v >= prev else 'open'

def chunks_for(text):
    words = text.split(' '); chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 4: chunks.append(' '.join(cur)); cur = []
    if cur: chunks.append(' '.join(cur))
    return chunks

def line_at(t):
    for sh in timing['shots']:
        if sh['start'] <= t < sh['end']:
            for li, ln in enumerate(sh['lines']):
                if ln['start'] <= t < ln['end'] + 0.45:
                    return sh, ln, li
            return sh, None, len(sh['lines']) - 1
    last = timing['shots'][-1]
    return last, None, len(last['lines']) - 1

def smooth(x):
    x = max(0.0, min(1.0, x)); return x*x*(3-2*x)

def gesture_at(ln, t):
    if not ln: return 0.0
    up = smooth((t - ln['start']) / 0.45)
    down = smooth((ln['end'] - t) / 0.30) if t > ln['end'] - 0.30 else 1.0
    return min(up, down)

def tilt_at(ln, t, is_speaker):
    if not (ln and is_speaker): return 0
    return int(round(3 * gesture_at(ln, t)))

HEAD_CY = {'stand': 196, 'walk': 196, 'sit': 256, 'kneel': 286}

def render_frame(t):
    sh_t, ln, li = line_at(t)
    shot_idx = sh_t['shot']
    shot = SHOTS[shot_idx]
    ground_y = 1015
    if ln and ln.get('insert') and ln['start'] + 0.25 <= t <= ln['end'] - 0.1:
        ins = ln['insert']
        if ins in ('plan53', 'clock53'):
            frame = cached((ins,), lambda ins=ins: getattr(plates53, ins + '_insert')()).convert('RGBA').copy()
        else:
            frame = plate(shot['bg']).copy()
        prog = (t - ln['start']) / max(0.1, ln['dur'])
        z = 1.0 + 0.03 * prog
        nw, nh = int(W*z), int(H*z)
        frame = frame.resize((nw, nh), Image.BILINEAR).crop(((nw-W)//2, (nh-H)//2, (nw-W)//2+W, (nh-H)//2+H))
        frame = frame.convert('RGB')
    else:
        frame = plate(shot['bg']).copy()
        sp = ln['sp'] if ln else None
        env_idx = int((t - ln['start']) / 0.04) if ln else 0
        tear_phase = (t / 1.15) % 1.0
        head_centers = {}
        placed = {}
        for c in shot['chars']:
            expr = c['expr']
            if ln and ln.get('expr') and c['name'] in ln['expr']: expr = ln['expr'][c['name']]
            mouth = mouth_from_env(ln['env'], env_idx) if (ln and sp == c['name']) else None
            walk_phase = int(t*5) % 4 if c['pose'] == 'walk' else 0
            phase_b = int(t*2) % 8
            g = gesture_at(ln, t)
            arm_l, arm_r = c['arm_l'], c['arm_r']
            gl = gr = 1.0
            if ln and sp == c['name'] and arm_r == 'down' and c['pose'] in ('stand', 'kneel'):
                arm_r, gr = 'give', g
            if arm_l not in ('down',): gl = g if (ln and sp == c['name']) else 1.0
            if arm_r not in ('down', 'point'): gr = g if (ln and sp == c['name']) else 1.0
            if c.get('hold_item') and arm_l == 'hold' and arm_r == 'hold':
                gl = gr = 1.0  # hands stay on the held item
            tilt = tilt_at(ln, t, sp == c['name'])
            spr, spr_key = char2(c, expr, mouth, blink_stage_at(c['name'], t), walk_phase, phase_b, tear_phase, tilt, gl, gr, arm_l, arm_r)
            th = int(800 * c['scale']); tw = int(spr.width * th / spr.height)
            spr_r = char2r(spr, spr_key, tw, th)
            x = c['x']
            if c['pose'] == 'walk': x += int(min(180, (t - sh_t['start']) * 60)) - 90
            top = ground_y - th - int(th * c.get('raise_', 0.0))
            if c.get('floor_sit'):
                top += int(th * 0.24)
            sw = int(tw*0.72)
            sh_ov = cached(('shadow', sw), lambda: _shadow_ov(sw))
            frame.alpha_composite(sh_ov, (x - sw//2 - 4, ground_y - 20))
            if c['pose'] == 'sit' and not c.get('floor_sit'):
                dr = ImageDraw.Draw(frame); cw_ = int(tw*0.62); seat_y = ground_y - int(th*0.30)
                dr.rectangle([x-cw_//2, seat_y, x+cw_//2, seat_y+16], fill=(120, 84, 54), outline=(58, 40, 30), width=4)
                dr.rectangle([x-cw_//2, seat_y-190, x-cw_//2+16, seat_y], fill=(120, 84, 54), outline=(58, 40, 30), width=4)
                dr.rectangle([x+cw_//2-16, seat_y-190, x+cw_//2, seat_y], fill=(120, 84, 54), outline=(58, 40, 30), width=4)
                dr.rectangle([x-cw_//2+6, seat_y+16, x-cw_//2+22, ground_y], fill=(100, 70, 44), outline=(58, 40, 30), width=3)
                dr.rectangle([x+cw_//2-22, seat_y+16, x+cw_//2-6, ground_y], fill=(100, 70, 44), outline=(58, 40, 30), width=3)
            placed[c['name']] = (x, top, th, tw)
            head_centers[c['name']] = (x, top + int(th * HEAD_CY.get(c['pose'], 196) / 760))
            frame.paste(spr_r, (x - tw//2, top), spr_r)
        # ---- front layer: fireworks / diary / tea ----
        plates53.draw_front53(frame, placed, shot, shot_idx=shot_idx, li=li, sp=sp, t=t, ln=ln)
        frame = frame.convert('RGB')
        cam = shot.get('camera', 'med')
        if cam == 'closeup':
            fx, fy = head_centers.get(shot.get('focus'), (960, 420))
            others = [v[0] for k, v in head_centers.items() if k != shot.get('focus')]
            if others:
                fx += int(max(-280, min(280, (others[0] - fx) * 0.45)))
            prog = smooth((t - sh_t['start']) / max(0.1, sh_t['end'] - sh_t['start']))
            zoom = shot.get('zoom', 1.9) + 0.15 * prog
            cw, chh = int(W/zoom), int(H/zoom)
            x0 = max(0, min(W-cw, fx - cw//2)); y0 = max(0, min(H-chh, fy + 60 - chh//2))
            frame = frame.crop((x0, y0, x0+cw, y0+chh)).resize((W, H), Image.BILINEAR)
        elif cam == 'close':
            prog = (t - sh_t['start']) / max(0.1, sh_t['end'] - sh_t['start'])
            zoom = 1.30 + 0.05 * prog
            focus_x = head_centers.get(shot.get('focus'), (960, 420))[0]
            others = [v[0] for k, v in head_centers.items() if k != shot.get('focus')]
            if others:
                focus_x += int(max(-280, min(280, (others[0] - focus_x) * 0.45)))
            cw, chh = int(W/zoom), int(H/zoom)
            x0 = max(0, min(W-cw, focus_x - cw//2)); y0 = max(0, min(H-chh, 500 - chh//2))
            frame = frame.crop((x0, y0, x0+cw, y0+chh)).resize((W, H), Image.BILINEAR)
        else:
            # med camera: static framing (a 5% push-in resize costs ~200ms/frame
            # on this VM and is barely perceptible; close/closeup keep theirs)
            pass
    b = cached(('badge', shot['badge']), lambda: textfx_v2.badge(shot['badge']))
    frame.paste(b, (36, 30), b)
    if ln and t <= ln['end']:
        chs = chunks_for(ln['text']); weights = [len(c) for c in chs]; tot = sum(weights)
        acc = ln['start']; cur = chs[-1]
        for i, ctext in enumerate(chs):
            dur = ln['dur'] * weights[i] / tot
            if acc <= t < acc + dur: cur = ctext; break
            acc += dur
        sub = cached(('sub', cur, tuple(ln.get('hl', []))), lambda: textfx_v2.subtitle(cur, ln.get('hl', [])))
        frame.paste(sub, ((W - sub.width)//2, H - sub.height - 34), sub)
        nm = NAMES.get(ln['sp'], '')
        if nm:
            tag = cached(('tag', nm), lambda: textfx_v2.name_tag(nm, TAG_COLORS.get(nm)))
            frame.paste(tag, ((W - tag.width)//2, H - sub.height - 34 - tag.height - 8), tag)
    return frame

def build_audio():
    total_n = int(TOTAL * SR)
    vo = np.zeros(total_n, dtype=np.float32)
    for sh in timing['shots']:
        for ln in sh['lines']:
            with wave.open(ln['file']) as w:
                raw = w.readframes(w.getnframes())
            x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
            s = int(ln['start'] * SR)
            vo[s:s+len(x)] += x[:max(0, total_n - s)]
    mix = np.clip(vo, -0.98, 0.98)
    wav_path = os.path.join(BASE, 'render', 'mix.wav')
    with wave.open(wav_path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    return wav_path

def main():
    t0 = time.time()
    audio = build_audio()
    print(f'audio built {time.time()-t0:.1f}s', flush=True)
    out = os.path.join(BASE, 'render', 'story53_raw.mp4')
    n_frames = int(TOTAL * FPS)
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                           '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', audio,
                           '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '17',
                           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', out],
                          stdin=subprocess.PIPE)
    for fi in range(n_frames):
        fr = render_frame(fi / FPS)
        ff.stdin.write(fr.tobytes())
        if fi % 300 == 0:
            print(f'frame {fi}/{n_frames} {time.time()-t0:.0f}s', flush=True)
    ff.stdin.close(); ff.wait()
    print(f'raw done {time.time()-t0:.0f}s -> {out}', flush=True)

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'stills':
        os.makedirs(os.path.join(BASE, 'frames_qc'), exist_ok=True)
        for ts in [float(x) for x in sys.argv[2:]]:
            fr = render_frame(ts)
            fr.save(os.path.join(BASE, 'frames_qc', f'still_{ts:.1f}.jpg'), quality=90)
            print(f'still {ts} saved')
    else:
        main()
