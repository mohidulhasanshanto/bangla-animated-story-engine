# -*- coding: utf-8 -*-
"""Rig v2 — additive detail over approved v1 look (same characters/proportions/style).
v1 (rig.py) stays untouched; v2 adds: hair/clothing/ear/shoe detail, cheek shading,
watery/holding-tears eyes, animated falling tears, head micro-tilt, arm gesture easing,
walk bob + arm swing, contact-shadow helper. Face structure identical to v1.
Coordinates: character box 520x760 units (drawn at SS=2 supersample, caller downscales)."""
import math
from PIL import Image, ImageDraw

SS = 2
OUTLINE = (58, 40, 30, 255)
SKIN = (246, 201, 160, 255)
SKIN_D = (232, 178, 132, 255)

def _d(img):
    return ImageDraw.Draw(img)

def _blend(fg, bg):
    """Pre-blend fg RGBA over opaque bg -> opaque RGBA. ImageDraw on RGBA
    replaces pixels (incl. alpha) instead of blending, so semi-transparent
    fills must be pre-blended or the background shows through the sprite."""
    a = fg[3] / 255.0
    return (int(fg[0]*a + bg[0]*(1-a)), int(fg[1]*a + bg[1]*(1-a)),
            int(fg[2]*a + bg[2]*(1-a)), 255)

def _rr(d, box, r, **kw):
    d.rounded_rectangle([c*SS for c in box], radius=r*SS, **kw)

def _el(d, box, **kw):
    d.ellipse([c*SS for c in box], **kw)

def _poly(d, pts, **kw):
    d.polygon([(x*SS, y*SS) for x, y in pts], **kw)

def _line(d, pts, w=4, **kw):
    d.line([(x*SS, y*SS) for x, y in pts], width=int(w*SS), **kw)

def _arc(d, box, a0, a1, w=4, **kw):
    d.arc([c*SS for c in box], a0, a1, width=int(w*SS), **kw)

# ---------------- face parts ----------------
def draw_mouth(d, cx, cy, kind, w=46):
    """6 mouth shapes. kind: closed, slight, open, round, teeth, tremble, smile, sad"""
    if kind == 'closed':
        _line(d, [(cx-w*0.32, cy), (cx+w*0.32, cy)], 4, fill=OUTLINE)
    elif kind == 'smile':
        _arc(d, [cx-w*0.36, cy-w*0.28, cx+w*0.36, cy+w*0.30], 15, 165, 4, fill=OUTLINE)
    elif kind == 'sad':
        _arc(d, [cx-w*0.32, cy-w*0.05, cx+w*0.32, cy+w*0.42], 195, 345, 4, fill=OUTLINE)
    elif kind == 'slight':
        _el(d, [cx-w*0.20, cy-4, cx+w*0.20, cy+10], fill=(120, 52, 44, 255), outline=OUTLINE, width=int(3*SS))
    elif kind == 'open':
        _el(d, [cx-w*0.26, cy-6, cx+w*0.26, cy+26], fill=(120, 52, 44, 255), outline=OUTLINE, width=int(3*SS))
        _el(d, [cx-w*0.16, cy+10, cx+w*0.16, cy+24], fill=(196, 96, 88, 255))
    elif kind == 'round':
        _el(d, [cx-11, cy-6, cx+11, cy+16], fill=(120, 52, 44, 255), outline=OUTLINE, width=int(3*SS))
    elif kind == 'teeth':
        _rr(d, [cx-w*0.30, cy-4, cx+w*0.30, cy+14], 6, fill=(255, 255, 255, 255), outline=OUTLINE, width=int(3*SS))
        _line(d, [(cx-w*0.30, cy+5), (cx+w*0.30, cy+5)], 2, fill=OUTLINE)
    elif kind == 'tremble':
        pts = [(cx-w*0.3+i*6, cy+ (3 if i % 2 else -3)) for i in range(9)]
        _line(d, pts, 4, fill=OUTLINE)

def draw_eye(d, cx, cy, kind, look=0, tear_phase=0.0):
    """kind: open, half, closed, happy, cry, watery. tear_phase 0..1 animates falling drops."""
    if kind == 'closed' or kind == 'happy':
        if kind == 'happy':
            _arc(d, [cx-16, cy-6, cx+16, cy+14], 180, 360, 4, fill=OUTLINE)
        else:
            _arc(d, [cx-16, cy-8, cx+16, cy+10], 20, 160, 4, fill=OUTLINE)
        return
    h = 13 if kind in ('open', 'cry', 'watery') else 7
    _el(d, [cx-15, cy-h, cx+15, cy+h], fill=(255, 255, 255, 255), outline=OUTLINE, width=int(3*SS))
    _el(d, [cx-6+look, cy-6, cx+6+look, cy+7], fill=(40, 30, 26, 255))
    _el(d, [cx-2+look, cy-4, cx+2+look, cy], fill=(255, 255, 255, 255))
    if kind == 'watery':
        # glossy tear film: bright lower rim + extra highlight, no falling drop yet
        _arc(d, [cx-13, cy+2, cx+13, cy+13], 15, 165, 4, fill=(120, 190, 235, 255))
        _el(d, [cx+3+look, cy-8, cx+7+look, cy-4], fill=(255, 255, 255, 255))
        _el(d, [cx-9, cy+12, cx-3, cy+19], fill=_blend((150, 205, 240, 200), SKIN))
    if kind == 'cry':
        # animated: drop forms at rim, slides down cheek, fades (tear_phase cycles 0..1)
        drop = (tear_phase % 1.0)
        dy = int(drop * 46)
        fade = 230 if drop < 0.75 else int(230 * (1 - (drop - 0.75) / 0.25))
        _el(d, [cx-12, cy+13, cx-4, cy+22], fill=_blend((120, 190, 235, 200), SKIN))
        _el(d, [cx+4, cy+13, cx+12, cy+22], fill=_blend((120, 190, 235, 200), SKIN))
        _el(d, [cx-11, cy+20+dy, cx-3, cy+34+dy], fill=_blend((110, 185, 238, fade), SKIN))
        _el(d, [cx+3, cy+20+dy, cx+11, cy+34+dy], fill=_blend((110, 185, 238, fade), SKIN))

def draw_brow(d, cx, cy, kind, side=1):
    if kind == 'normal':
        _arc(d, [cx-18, cy-8, cx+18, cy+8], 190, 350, 5, fill=OUTLINE)
    elif kind == 'raised':
        _arc(d, [cx-18, cy-14, cx+18, cy+2], 190, 350, 5, fill=OUTLINE)
    elif kind == 'sad':  # inner end up
        _line(d, [(cx-17*side, cy-7), (cx+15*side, cy+3)], 5, fill=OUTLINE)
    elif kind == 'angry':  # inner end down
        _line(d, [(cx-17*side, cy+3), (cx+15*side, cy-7)], 5, fill=OUTLINE)

EXPR = {
    'neutral':   ('normal', 'open', 'closed'),
    'happy':     ('normal', 'open', 'smile'),
    'laugh':     ('raised', 'happy', 'teeth'),
    'sad':       ('sad', 'open', 'sad'),
    'crying':    ('sad', 'cry', 'tremble'),
    'surprised': ('raised', 'open', 'round'),
    'angry':     ('angry', 'open', 'teeth'),
    'tired':     ('normal', 'half', 'closed'),
    'worried':   ('sad', 'open', 'slight'),
    'holding_tears': ('sad', 'watery', 'tremble'),
    'proud':     ('normal', 'open', 'smile'),
    'relieved':  ('raised', 'happy', 'smile'),
}

# ---------------- character specs ----------------
CAST = {
    'father': dict(skin=SKIN, hair='tupi', beard='grey', glasses=True,
                   top=(250, 244, 224, 255), top_d=(232, 222, 196, 255),
                   bottom=(70, 130, 110, 255), bottom_style='lungi', scale=1.0, gamcha=True),
    'son':    dict(skin=SKIN, hair='short', beard=None, glasses=False,
                   top=(26, 150, 150, 255), top_d=(20, 122, 122, 255),
                   bottom=(52, 64, 92, 255), bottom_style='pants', scale=1.0),
    'son_young': dict(skin=SKIN, hair='short', beard=None, glasses=False,
                   top=(245, 180, 40, 255), top_d=(222, 158, 28, 255),
                   bottom=(52, 64, 92, 255), bottom_style='pants', scale=0.82),
    'mother': dict(skin=SKIN, hair='hijab', beard=None, glasses=False,
                   top=(150, 40, 60, 255), top_d=(126, 32, 50, 255),
                   bottom=(150, 40, 60, 255), bottom_style='sari', scale=0.97),
    'shopkeeper': dict(skin=(232, 178, 132, 255), hair='short', beard='dark', glasses=False,
                   top=(90, 140, 80, 255), top_d=(74, 118, 66, 255),
                   bottom=(70, 90, 130, 255), bottom_style='lungi', scale=1.0),
    'extra1': dict(skin=SKIN_D, hair='tupi', beard='dark', glasses=False,
                   top=(200, 200, 210, 255), top_d=(176, 176, 190, 255),
                   bottom=(90, 120, 90, 255), bottom_style='lungi', scale=0.98),
    'extra2': dict(skin=SKIN, hair='short', beard=None, glasses=False,
                   top=(180, 90, 60, 255), top_d=(156, 74, 48, 255),
                   bottom=(60, 70, 100, 255), bottom_style='pants', scale=0.95),
    'daughter': dict(skin=SKIN, hair='braid', beard=None, glasses=False,
                   top=(150, 70, 160, 255), top_d=(128, 56, 138, 255),
                   bottom=(240, 236, 226, 255), bottom_style='salwar', scale=0.97,
                   dupatta=(250, 205, 60, 255)),
    'daughter_young': dict(skin=SKIN, hair='braid', beard=None, glasses=False,
                   top=(245, 245, 248, 255), top_d=(222, 222, 230, 255),
                   bottom=(245, 245, 248, 255), bottom_style='salwar', scale=0.82,
                   dupatta=(26, 150, 150, 255)),
    'mother_new': dict(skin=SKIN, hair='hijab', beard=None, glasses=False,
                   top=(20, 140, 90, 255), top_d=(16, 118, 76, 255),
                   bottom=(20, 140, 90, 255), bottom_style='sari', scale=0.97),
}

def draw_glasses(d, cx, cy, broken=False, eye_dx=52):
    fr = (40, 40, 46, 255)
    for s in (-1, 1):
        ex = cx + s*eye_dx
        _rr(d, [ex-30, cy-20, ex+30, cy+22], 10, outline=fr, width=int(5*SS))
    _line(d, [(cx-eye_dx+30, cy-6), (cx+eye_dx-30, cy-6)], 5, fill=fr)
    if broken:
        ex = cx + eye_dx
        _line(d, [(ex-24, cy-14), (ex+2, cy+2), (ex+22, cy-8)], 3, fill=(240, 240, 240, 255))
        _line(d, [(ex-6, cy-16), (ex+4, cy+14)], 3, fill=(240, 240, 240, 255))
        # tape on bridge
        _rr(d, [cx-8, cy-12, cx+8, cy+2], 2, fill=(240, 230, 180, 255), outline=OUTLINE, width=int(2*SS))

def draw_head(d, spec, cx, cy, expr='neutral', mouth=None, blink=False, angle='front', glasses_state=None, look=0,
              tear_phase=0.0, tilt=0, blink_stage=None):
    """Head centered at cx,cy. Head w=216,h=236. tilt: px micro-tilt (feature shift, emphasis).
    blink_stage: None|'half'|'closed' overrides blink for smooth 2-frame blink."""
    brow_k, eye_k, mouth_k = EXPR[expr]
    if mouth: mouth_k = mouth
    if blink: eye_k = 'closed'
    if blink_stage == 'half': eye_k = 'half'
    elif blink_stage == 'closed': eye_k = 'closed'
    hw, hh = 108, 118
    shift = 0
    if angle == 'three_quarter': shift = 16
    if angle == 'side': shift = 34
    shift += int(tilt * 0.6)
    cy_f = cy + int(tilt)  # features ride the tilt; skull/hair stay put (subtle)
    # ears + inner-ear detail (v2)
    if angle == 'front':
        _el(d, [cx-hw-12, cy-6, cx-hw+16, cy+34], fill=spec['skin'], outline=OUTLINE, width=int(4*SS))
        _el(d, [cx+hw-16, cy-6, cx+hw+12, cy+34], fill=spec['skin'], outline=OUTLINE, width=int(4*SS))
        _arc(d, [cx-hw-4, cy+4, cx-hw+10, cy+24], 300, 120, 3, fill=(196, 140, 100, 255))
        _arc(d, [cx+hw-10, cy+4, cx+hw+4, cy+24], 60, 240, 3, fill=(196, 140, 100, 255))
    # face
    _rr(d, [cx-hw, cy-hh, cx+hw, cy+hh], 84, fill=spec['skin'], outline=OUTLINE, width=int(5*SS))
    # v2: soft cheek shading (subtle warm ellipses, stronger on proud/happy)
    cheek_a = 52 if expr in ('proud', 'happy', 'laugh', 'relieved') else 28
    _el(d, [cx-hw+16, cy+26, cx-hw+62, cy+58], fill=_blend((245, 162, 132, cheek_a), spec['skin']))
    _el(d, [cx+hw-62, cy+26, cx+hw-16, cy+58], fill=_blend((245, 162, 132, cheek_a), spec['skin']))
    # beard: rounded, hugging jaw; mouth sits on skin window above beard bottom
    if spec.get('beard'):
        bc = (205, 205, 205, 255) if spec['beard'] == 'grey' else (70, 52, 40, 255)
        _el(d, [cx-hw+14, cy+18, cx+hw-14, cy+hh+16], fill=bc, outline=OUTLINE, width=int(4*SS))
        # v2: beard strand texture
        strand = _blend((170, 170, 170, 160), bc) if spec['beard'] == 'grey' else _blend((46, 34, 26, 160), bc)
        for i in range(-3, 4):
            _arc(d, [cx+i*22-14, cy+52, cx+i*22+14, cy+hh+8], 20, 160, 2, fill=strand)
        _rr(d, [cx-32, cy+38, cx+32, cy+84], 16, fill=spec['skin'])  # mouth window
    # hair / tupi / hijab
    if spec['hair'] == 'tupi':
        _poly(d, [(cx-hw+6, cy-hh+52), (cx-hw+26, cy-hh+2), (cx+hw-26, cy-hh+2), (cx+hw-6, cy-hh+52)], fill=(248, 248, 246, 255), outline=OUTLINE, width=int(5*SS))
        _line(d, [(cx-hw+6, cy-hh+52), (cx+hw-6, cy-hh+52)], 4, fill=OUTLINE)
        # v2: tupi stitch pattern (diamond dots row)
        for i in range(-4, 5):
            px = cx + i*20
            _poly(d, [(px, cy-hh+30), (px+6, cy-hh+38), (px, cy-hh+46), (px-6, cy-hh+38)], fill=(190, 200, 210, 255))
    elif spec['hair'] == 'short':
        _poly(d, [(cx-hw+4, cy-hh+58), (cx-hw+10, cy-hh+8), (cx, cy-hh-4), (cx+hw-10, cy-hh+8), (cx+hw-4, cy-hh+58), (cx+hw-40, cy-hh+34), (cx, cy-hh+44), (cx-hw+40, cy-hh+34)], fill=(36, 28, 24, 255), outline=OUTLINE, width=int(4*SS))
        # v2: hair strand lines
        for i, sx in enumerate((-52, -26, 0, 26, 52)):
            _arc(d, [cx+sx-16, cy-hh+2+i%2*4, cx+sx+16, cy-hh+36], 200, 340, 3, fill=_blend((86, 66, 50, 200), (36, 28, 24, 255)))
    elif spec['hair'] == 'braid':
        hc = (36, 28, 24, 255)
        # long hair mass behind face sides
        _rr(d, [cx-hw-14, cy-hh+6, cx-hw+34, cy+hh+96], 26, fill=hc, outline=OUTLINE, width=int(4*SS))
        _rr(d, [cx+hw-34, cy-hh+6, cx+hw+14, cy+hh+96], 26, fill=hc, outline=OUTLINE, width=int(4*SS))
        # top cap with center parting
        _poly(d, [(cx-hw+2, cy-hh+64), (cx-hw+8, cy-hh+8), (cx, cy-hh-4), (cx+hw-8, cy-hh+8), (cx+hw-2, cy-hh+64), (cx+hw-44, cy-hh+40), (cx, cy-hh+52), (cx-hw+44, cy-hh+40)], fill=hc, outline=OUTLINE, width=int(4*SS))
        _line(d, [(cx, cy-hh-2), (cx, cy-hh+50)], 3, fill=(90, 70, 58, 255))
        # braid over left shoulder: stacked beads
        bx = cx - hw - 6
        for i in range(6):
            by = cy + hh + 70 + i*30
            _el(d, [bx-17, by-17, bx+17, by+17], fill=hc, outline=OUTLINE, width=int(3*SS))
        _el(d, [bx-9, cy+hh+70+6*30-8, bx+9, cy+hh+70+6*30+10], fill=(200, 60, 90, 255), outline=OUTLINE, width=int(3*SS))
    elif spec['hair'] == 'hijab':
        _rr(d, [cx-hw-16, cy-hh-10, cx+hw+16, cy+hh+66], 70, fill=(248, 246, 240, 255), outline=OUTLINE, width=int(5*SS))
        _rr(d, [cx-hw+18, cy-hh+22, cx+hw-18, cy+hh+2], 54, fill=spec['skin'], outline=OUTLINE, width=int(4*SS))
        # v2: hijab fold lines
        _arc(d, [cx-hw+30, cy-hh+2, cx+hw-30, cy-hh+44], 200, 340, 3, fill=_blend((206, 200, 186, 220), (248, 246, 240, 255)))
        _line(d, [(cx-hw+2, cy+40), (cx-hw+8, cy+hh+40)], 3, fill=_blend((206, 200, 186, 220), (248, 246, 240, 255)))
        _line(d, [(cx+hw-2, cy+40), (cx+hw-8, cy+hh+40)], 3, fill=_blend((206, 200, 186, 220), (248, 246, 240, 255)))
        shift = 0
    # nose
    _line(d, [(cx+shift+2, cy_f+16), (cx+shift-4, cy_f+34), (cx+shift+6, cy_f+38)], 3, fill=(196, 140, 100, 255))
    eye_y = cy_f - 8
    if angle == 'side':
        draw_eye(d, cx+shift+18, eye_y, eye_k, look, tear_phase)
        draw_brow(d, cx+shift+18, eye_y-26, brow_k, 1)
        draw_mouth(d, cx+shift+26, cy_f+58, mouth_k, 40)
    else:
        dx = 52 if angle == 'front' else 46
        draw_eye(d, cx+shift-dx, eye_y, eye_k, look, tear_phase)
        draw_eye(d, cx+shift+dx, eye_y, eye_k, look, tear_phase)
        draw_brow(d, cx+shift-dx, eye_y-28, brow_k, -1)
        draw_brow(d, cx+shift+dx, eye_y-28, brow_k, 1)
        draw_mouth(d, cx+shift, cy_f+62, mouth_k, 52)
    if glasses_state:
        draw_glasses(d, cx+shift, eye_y, broken=(glasses_state == 'broken'), eye_dx=(52 if angle == 'front' else 46))

def _smoothstep(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)

def draw_arm(d, spec, sx, sy, pose, side=1, phase=0.0, gesture=1.0):
    """Arm from shoulder sx,sy. side: -1 left, +1 right (viewer).
    gesture 0..1: eased blend from 'down' into the target pose (v2 motion polish)."""
    sleeve = spec['top']; skin = spec['skin']
    w = 30
    _target_pose = pose
    if pose == 'down':
        ex, ey = sx + side*10, sy + 118
        hx, hy = ex + side*4, ey + 52
    elif pose == 'up':
        ex, ey = sx + side*44, sy - 52
        hx, hy = ex + side*14, ey - 56
    elif pose == 'point':
        ex, ey = sx + side*56, sy + 16
        hx, hy = ex + side*52, ey - 6
    elif pose == 'hold':
        ex, ey = sx + side*30, sy + 84
        hx, hy = sx - side*52, sy + 128
    elif pose == 'give':
        ex, ey = sx + side*62, sy + 30
        hx, hy = ex + side*58, ey + 6
    elif pose == 'phone':
        ex, ey = sx + side*40, sy + 66
        hx, hy = sx + side*6, sy - 96
    elif pose == 'sew':
        ex, ey = sx + side*26, sy + 78
        hx, hy = sx - side*38 + (6*math.sin(phase) if side > 0 else 0), sy + 122 + (5*math.cos(phase) if side > 0 else 0)
    elif pose == 'wave':
        ex, ey = sx + side*40, sy - 44
        hx, hy = ex + side*10 + 8*math.sin(phase), ey - 52
    else:
        ex, ey = sx + side*10, sy + 118; hx, hy = ex, ey + 52
    if _target_pose != 'down' and gesture < 1.0:
        g = _smoothstep(gesture)
        ex0, ey0 = sx + side*10, sy + 118
        hx0, hy0 = ex0 + side*4, ey0 + 52
        ex, ey = ex0 + (ex-ex0)*g, ey0 + (ey-ey0)*g
        hx, hy = hx0 + (hx-hx0)*g, hy0 + (hy-hy0)*g
    _line(d, [(sx, sy), (ex, ey)], w, fill=sleeve)
    _line(d, [(sx, sy), (ex, ey)], w, fill=None)
    d.line([(sx*SS, sy*SS), (ex*SS, ey*SS)], fill=OUTLINE, width=int((w+8)*SS))
    d.line([(sx*SS, sy*SS), (ex*SS, ey*SS)], fill=sleeve, width=int(w*SS))
    d.line([(ex*SS, ey*SS), (hx*SS, hy*SS)], fill=OUTLINE, width=int(24*SS))
    d.line([(ex*SS, ey*SS), (hx*SS, hy*SS)], fill=skin, width=int(17*SS))
    _el(d, [hx-15, hy-15, hx+15, hy+15], fill=skin, outline=OUTLINE, width=int(4*SS))
    # v2: sleeve cuff band at elbow
    _el(d, [ex-17, ey-17, ex+17, ey+17], outline=spec['top_d'], width=int(5*SS))
    return hx, hy

def draw_contact_shadow(d, cx, ground_y, w=300):
    """Soft ellipse shadow under a character (frame coords, PIL ImageDraw on RGBA overlay)."""
    d.ellipse([cx-w//2, ground_y-16, cx+w//2, ground_y+16], fill=(40, 30, 20, 70))

def draw_character(name, pose='stand', arm_l='down', arm_r='down', expr='neutral', mouth=None,
                   blink=False, angle='front', walk_phase=0, glasses_state=None, prop=None, phase=0.0, look=0,
                   tear_phase=0.0, head_tilt=0, gesture_l=1.0, gesture_r=1.0, blink_stage=None):
    """Returns RGBA image 520x760 (at SS). Ground line at y=740."""
    spec = CAST[name]
    W, H = 520, 760
    img = Image.new('RGBA', (W*SS, H*SS), (0, 0, 0, 0))
    d = _d(img)
    cx = 260
    ground = 740
    breathe = 3*math.sin(phase)
    if pose == 'stand' or pose == 'walk':
        bob = 0
        if pose == 'walk':
            bob = -5 if (walk_phase % 4) in (0, 2) else 2  # v2: walk bob
        hip_y = 500 + breathe + bob
        head_cy = 196 + breathe + bob
        # legs
        if pose == 'walk':
            ph = walk_phase % 4
            offs = [(-26, 0, 26, -14), (-8, -10, 10, 0), (26, -14, -26, 0), (8, 0, -10, -10)][ph]
            for i, s in enumerate((-1, 1)):
                fx = cx + s*38 + offs[i*2]; fy = ground + offs[i*2+1]
                _poly(d, [(cx+s*44-20, hip_y), (cx+s*44+20, hip_y), (fx+16, fy-16), (fx-16, fy-16)], fill=spec['bottom'], outline=OUTLINE, width=int(4*SS))
                _el(d, [fx-20, fy-14, fx+22, fy+2], fill=(70, 48, 32, 255), outline=OUTLINE, width=int(3*SS))
                _line(d, [(fx-20, fy-3), (fx+22, fy-3)], 3, fill=(40, 28, 18, 255))  # v2 shoe sole
        else:
            for s in (-1, 1):
                _poly(d, [(cx+s*44-22, hip_y), (cx+s*44+22, hip_y), (cx+s*40+18, ground-14), (cx+s*40-18, ground-14)], fill=spec['bottom'], outline=OUTLINE, width=int(4*SS))
                _el(d, [cx+s*40-22, ground-14, cx+s*40+24, ground+2], fill=(70, 48, 32, 255), outline=OUTLINE, width=int(3*SS))
                _line(d, [(cx+s*40-22, ground-3), (cx+s*40+24, ground-3)], 3, fill=(40, 28, 18, 255))  # v2 shoe sole
                _line(d, [(cx+s*40-10, ground-11), (cx+s*40+12, ground-11)], 2, fill=(120, 92, 60, 255))  # v2 shoe strap
        if spec['bottom_style'] == 'lungi':
            _poly(d, [(cx-92, hip_y-6), (cx+92, hip_y-6), (cx+84, hip_y+96), (cx-84, hip_y+96)], fill=spec['bottom'], outline=OUTLINE, width=int(4*SS))
            for i in range(-2, 3):
                _line(d, [(cx+i*32, hip_y+2), (cx+i*30, hip_y+92)], 3, fill=_blend((0, 0, 0, 60), spec['bottom']))
            for j in range(3):  # v2: lungi checks (horizontal bands)
                _line(d, [(cx-88, hip_y+22+j*26), (cx+88, hip_y+22+j*26)], 3, fill=_blend((0, 0, 0, 50), spec['bottom']))
        if spec['bottom_style'] == 'sari':
            _poly(d, [(cx-96, hip_y-30), (cx+96, hip_y-30), (cx+88, ground-6), (cx-88, ground-6)], fill=spec['bottom'], outline=OUTLINE, width=int(4*SS))
            _line(d, [(cx-88, ground-26), (cx+88, ground-26)], 6, fill=(230, 190, 90, 255))
            _line(d, [(cx-88, ground-38), (cx+88, ground-38)], 3, fill=(230, 190, 90, 255))  # v2 border double line
            for i in range(-3, 4):  # v2: sari border motif dots
                _el(d, [cx+i*24-4, ground-56, cx+i*24+4, ground-48], fill=(230, 190, 90, 255))
    elif pose == 'sit':
        hip_y = 560; head_cy = 256 + breathe
        for s in (-1, 1):
            # thigh angled forward (hip -> knee out+down), shin vertical (knee -> foot)
            _poly(d, [(cx+s*40-20, hip_y), (cx+s*40+20, hip_y), (cx+s*78+16, hip_y+58), (cx+s*78-16, hip_y+58)], fill=spec['bottom'], outline=OUTLINE, width=int(4*SS))
            _poly(d, [(cx+s*78-15, hip_y+56), (cx+s*78+15, hip_y+56), (cx+s*80+14, ground-14), (cx+s*80-14, ground-14)], fill=spec['bottom'], outline=OUTLINE, width=int(4*SS))
            _el(d, [cx+s*80-22, ground-14, cx+s*80+24, ground+2], fill=(70, 48, 32, 255), outline=OUTLINE, width=int(3*SS))
        if spec['bottom_style'] == 'lungi':
            _poly(d, [(cx-94, hip_y-8), (cx+94, hip_y-8), (cx+86, hip_y+70), (cx-86, hip_y+70)], fill=spec['bottom'], outline=OUTLINE, width=int(4*SS))
    elif pose == 'kneel':
        hip_y = 590; head_cy = 286 + breathe
        for s in (-1, 1):  # folded legs: horizontal shin on ground + foot
            _rr(d, [cx+s*46-52, ground-34, cx+s*46+52, ground-2], 14, fill=spec['bottom'], outline=OUTLINE, width=int(4*SS))
        _poly(d, [(cx-84, hip_y), (cx+84, hip_y), (cx+78, ground-26), (cx-78, ground-26)], fill=spec['bottom'], outline=OUTLINE, width=int(4*SS))
    else:
        hip_y = 500; head_cy = 196
    # torso
    sh_y = head_cy + 108
    _poly(d, [(cx-96, sh_y), (cx+96, sh_y), (cx+88, hip_y+8), (cx-88, hip_y+8)], fill=spec['top'], outline=OUTLINE, width=int(5*SS))
    _poly(d, [(cx+40, sh_y+4), (cx+96, sh_y), (cx+88, hip_y+8), (cx+40, hip_y+8)], fill=spec['top_d'])
    _line(d, [(cx, sh_y+6), (cx, hip_y)], 3, fill=_blend((0, 0, 0, 70), spec['top']))
    # v2: panjabi/shirt collar band + buttons (not for sari/dupatta tops)
    if spec['bottom_style'] in ('lungi', 'pants'):
        _poly(d, [(cx-30, sh_y+2), (cx+30, sh_y+2), (cx, sh_y+34)], fill=spec['top_d'], outline=OUTLINE, width=int(3*SS))
        for i in range(3):
            _el(d, [cx-5, sh_y+44+i*26, cx+5, sh_y+54+i*26], fill=(58, 40, 30, 255))
        _line(d, [(cx-88, hip_y-4), (cx+88, hip_y-4)], 3, fill=_blend((0, 0, 0, 60), spec['top']))  # hem stitch line
    if spec.get('gamcha'):
        _poly(d, [(cx-96, sh_y+6), (cx-58, sh_y+6), (cx-66, sh_y+110), (cx-92, sh_y+110)], fill=(200, 60, 50, 255), outline=OUTLINE, width=int(3*SS))
    if spec['bottom_style'] == 'sari':
        _poly(d, [(cx-96, sh_y+40), (cx+96, sh_y+10), (cx+96, sh_y+44), (cx-96, sh_y+74)], fill=(230, 190, 90, 255), outline=OUTLINE, width=int(3*SS))
    if spec.get('dupatta'):
        _poly(d, [(cx-96, sh_y+52), (cx+96, sh_y+18), (cx+96, sh_y+48), (cx-96, sh_y+82)], fill=spec['dupatta'], outline=OUTLINE, width=int(3*SS))
    # back arm (left) then head then front arm (right)
    # v2: walk arm swing — down arms swing opposite the legs
    swing_l = swing_r = 0.0
    if pose == 'walk':
        swing = (14 if (walk_phase % 4) in (0, 1) else -14)
        swing_l, swing_r = swing, -swing
    hl = draw_arm(d, spec, cx-92+swing_l*0.4, sh_y+16, arm_l, -1, phase, gesture_l)
    draw_head(d, spec, cx, head_cy, expr, mouth, blink, angle, glasses_state, look,
              tear_phase=tear_phase, tilt=head_tilt, blink_stage=blink_stage)
    hr = draw_arm(d, spec, cx+92+swing_r*0.4, sh_y+16, arm_r, 1, phase, gesture_r)
    # props in hands
    if prop == 'glasses_case':
        hx, hy = hr
        _rr(d, [hx-34, hy-14, hx+34, hy+16], 8, fill=(90, 50, 40, 255), outline=OUTLINE, width=int(4*SS))
    elif prop == 'book':
        hx, hy = hl
        _rr(d, [hx-10, hy-44, hx+44, hy+16], 4, fill=(200, 60, 50, 255), outline=OUTLINE, width=int(4*SS))
    elif prop == 'money':
        hx, hy = hr
        _rr(d, [hx-8, hy-26, hx+40, hy+6], 3, fill=(150, 200, 150, 255), outline=OUTLINE, width=int(3*SS))
    elif prop == 'tinbox':
        hx, hy = hl
        _rr(d, [hx-42, hy-20, hx+42, hy+22], 6, fill=(150, 170, 185, 255), outline=OUTLINE, width=int(4*SS))
        _line(d, [(hx-42, hy-6), (hx+42, hy-6)], 3, fill=OUTLINE)
    elif prop == 'phone':
        hx, hy = hr
        _rr(d, [hx-12, hy-30, hx+14, hy+14], 4, fill=(40, 40, 50, 255), outline=OUTLINE, width=int(3*SS))
    elif prop == 'sari_gift':
        hx, hy = hr
        _rr(d, [hx-52, hy-30, hx+52, hy+26], 10, fill=(20, 140, 90, 255), outline=OUTLINE, width=int(4*SS))
        _line(d, [(hx-52, hy+12), (hx+52, hy+12)], 6, fill=(230, 190, 90, 255))
        _line(d, [(hx-52, hy-14), (hx+52, hy-14)], 3, fill=(230, 190, 90, 255))
        for i in range(-1, 2):
            _el(d, [hx+i*30-5, hy-8, hx+i*30+5, hy+2], fill=(250, 240, 190, 255))
    elif prop == 'cloth':
        hx, hy = hr
        _poly(d, [(cx-70, sh_y+150), (cx+70, sh_y+150), (cx+58, sh_y+210), (cx-58, sh_y+210)], fill=(120, 170, 220, 255), outline=OUTLINE, width=int(4*SS))
    sc = spec['scale']
    if sc != 1.0:
        img = img.resize((int(W*SS*sc), int(H*SS*sc)), Image.LANCZOS)
    return img

if __name__ == '__main__':
    # part sheet for QC
    sheet = Image.new('RGB', (1600, 1100), (240, 238, 230))
    tests = [
        ('father', dict(expr='neutral', glasses_state='ok')),
        ('father', dict(expr='crying', glasses_state='broken')),
        ('son', dict(expr='happy')),
        ('son_young', dict(expr='worried')),
        ('mother', dict(expr='sad')),
        ('shopkeeper', dict(expr='neutral', arm_r='give')),
        ('father', dict(expr='tired', pose='sit', arm_l='sew', arm_r='sew', prop='cloth', glasses_state='broken')),
        ('son', dict(expr='surprised', pose='kneel')),
    ]
    for i, (nm, kw) in enumerate(tests):
        im = draw_character(nm, **kw)
        im.thumbnail((380, 540))
        sheet.paste(im, (20 + (i % 4)*400, 20 + (i//4)*560), im)
    sheet.save('/home/hatch/workspace/bangla_animated_story/rig_system/v2_proof/parts_sheet_v2.png')
    print('sheet saved')
