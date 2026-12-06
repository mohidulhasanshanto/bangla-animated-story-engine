# -*- coding: utf-8 -*-
"""Story 53 layers/inserts: warm evening home with wall clock (home53),
village kitchen with chula + shelves (kitchen53). Front layers: pitha pan
states (batter/burnt/served) + flour mess + smoke curls, animated dance
music notes (S6), laugh sparkles + joy tears (S7).
Inserts: plan53 (three plans to make mother laugh), clock53 (ten minutes).
Bengali text PIL+RAQM."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.expanduser('~/workspace/bangla_animated_story/rig_system'))
import textfx_v2

W, H = 1920, 1080
OL = (58, 40, 30)
WOOD = (120, 84, 54)
WOOD_D = (100, 70, 44)
WALL = (238, 222, 188)
WALL_D = (216, 196, 158)

def _text(d, xy, s, size, fill, bold=True, anchor_center_x=None, serif=False):
    path = textfx_v2.SERIF_B if serif else (textfx_v2.SANS_B if bold else textfx_v2.SANS)
    fnt = textfx_v2.font(path, size)
    w, h, ox, oy = textfx_v2.text_size(s, fnt)
    x, y = xy
    if anchor_center_x is not None:
        x = anchor_center_x - w // 2
    d.text((x - ox, y - oy), s, font=fnt, fill=fill)
    return w, h

def _fit_size(s, max_w, start, serif=True):
    path = textfx_v2.SERIF_B if serif else textfx_v2.SANS_B
    size = start
    while size > 18:
        w, _, _, _ = textfx_v2.text_size(s, textfx_v2.font(path, size))
        if w <= max_w:
            return size
        size -= 2
    return size

def _clock_face(d, cx, cy, r, hour_ang=-60, min_ang=60, highlight=False):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(250, 248, 240), outline=OL, width=7)
    if highlight:
        # ten-minute arc (from 12 to 2) in green
        d.pieslice([cx-r+10, cy-r+10, cx+r-10, cy+r-10], 270, 330, fill=(120, 205, 140))
    for ang in range(0, 360, 30):
        x1 = cx + (r-16)*math.sin(math.radians(ang)); y1 = cy - (r-16)*math.cos(math.radians(ang))
        x2 = cx + (r-6)*math.sin(math.radians(ang)); y2 = cy - (r-6)*math.cos(math.radians(ang))
        d.line([(x1, y1), (x2, y2)], fill=(120, 110, 95), width=5)
    hx = cx + (r*0.52)*math.sin(math.radians(hour_ang)); hy = cy - (r*0.52)*math.cos(math.radians(hour_ang))
    mx = cx + (r*0.78)*math.sin(math.radians(min_ang)); my = cy - (r*0.78)*math.cos(math.radians(min_ang))
    d.line([(cx, cy), (hx, hy)], fill=OL, width=9)
    d.line([(cx, cy), (mx, my)], fill=(205, 60, 70), width=6)
    d.ellipse([cx-10, cy-10, cx+10, cy+10], fill=OL)

def home53():
    img = Image.new('RGB', (W, H), WALL)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 680, W, H], fill=(150, 112, 78))
    for yy in range(740, H, 62):
        d.line([(0, yy), (W, yy)], fill=(128, 94, 64), width=3)
    d.rectangle([0, 668, W, 690], fill=(128, 94, 64), outline=OL, width=4)
    for xx in range(0, W, 240):
        d.line([(xx, 0), (xx, 668)], fill=WALL_D, width=2)
    # window with evening sky
    d.rectangle([1300, 110, 1760, 520], fill=(250, 170, 90), outline=OL, width=8)
    d.ellipse([1560, 320, 1680, 440], fill=(252, 214, 110), outline=OL, width=4)
    d.line([(1530, 110), (1530, 520)], fill=OL, width=6)
    d.line([(1300, 315), (1760, 315)], fill=OL, width=6)
    for sx in (1294, 1726):
        d.polygon([(sx, 100), (sx+40, 100), (sx+30, 400), (sx+8, 400)], fill=(190, 90, 80), outline=OL, width=4)
    # door left
    d.rectangle([110, 170, 400, 670], fill=(110, 78, 52), outline=OL, width=8)
    d.rectangle([145, 220, 365, 390], outline=(80, 56, 36), width=5)
    d.rectangle([145, 425, 365, 600], outline=(80, 56, 36), width=5)
    d.ellipse([352, 408, 380, 436], fill=(210, 175, 95), outline=OL, width=4)
    # wall clock (evening ~7:10) — clear of the son's head zone (x 620-640)
    _clock_face(d, 830, 215, 85, hour_ang=215, min_ang=60)
    # family photo frame (abstract, no text)
    d.rectangle([920, 150, 1180, 380], fill=(250, 246, 236), outline=(120, 84, 54), width=10)
    d.ellipse([990, 210, 1050, 270], fill=(240, 200, 160), outline=OL, width=3)
    d.ellipse([1070, 200, 1140, 270], fill=(240, 200, 160), outline=OL, width=3)
    d.polygon([(975, 340), (1005, 285), (1035, 340)], fill=(26, 150, 150), outline=OL, width=3)
    d.polygon([(1060, 340), (1105, 280), (1150, 340)], fill=(150, 40, 60), outline=OL, width=3)
    d.ellipse([1020, 300, 1060, 340], fill=(245, 180, 40), outline=OL, width=3)
    # dining table center-left with covered dishes
    d.rectangle([430, 800, 1010, 838], fill=WOOD, outline=OL, width=6)
    for lx in (470, 940):
        d.rectangle([lx, 838, lx+30, 1015], fill=WOOD_D, outline=OL, width=4)
    for cx in (560, 720, 880):
        d.ellipse([cx-62, 760, cx+62, 806], fill=(200, 205, 215), outline=OL, width=5)
        d.ellipse([cx-14, 748, cx+14, 768], fill=(160, 165, 178), outline=OL, width=3)
    # sewing basket right
    d.polygon([(1600, 900), (1780, 900), (1756, 1000), (1624, 1000)], fill=(198, 152, 86), outline=OL, width=5)
    d.ellipse([1640, 862, 1700, 910], fill=(205, 60, 80), outline=OL, width=4)
    d.ellipse([1690, 856, 1752, 908], fill=(60, 140, 90), outline=OL, width=4)
    d.arc([1620, 830, 1760, 930], 180, 360, fill=OL, width=5)
    # floor mat
    d.polygon([(620, 1080), (1320, 1080), (1240, 930), (700, 930)], fill=(180, 90, 70), outline=OL, width=5)
    d.polygon([(660, 1080), (1280, 1080), (1210, 960), (730, 960)], outline=(240, 200, 150), width=4)
    # warm evening glow
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(gl)
    gd.ellipse([1100, 60, 1920, 620], fill=(255, 200, 120, 40))
    return Image.alpha_composite(img.convert('RGBA'), gl).convert('RGB')

def kitchen53():
    img = Image.new('RGB', (W, H), (232, 216, 184))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 700, W, H], fill=(140, 104, 72))
    for yy in range(760, H, 62):
        d.line([(0, yy), (W, yy)], fill=(120, 88, 58), width=3)
    d.rectangle([0, 688, W, 708], fill=(120, 88, 58), outline=OL, width=4)
    # window left with evening light
    d.rectangle([120, 110, 520, 460], fill=(250, 180, 100), outline=OL, width=8)
    d.ellipse([340, 260, 450, 370], fill=(252, 214, 110), outline=OL, width=4)
    d.line([(320, 110), (320, 460)], fill=OL, width=6)
    d.line([(120, 285), (520, 285)], fill=OL, width=6)
    d.polygon([(114, 100), (154, 100), (144, 380), (122, 380)], fill=(190, 90, 80), outline=OL, width=4)
    d.polygon([(526, 100), (486, 100), (496, 380), (518, 380)], fill=(190, 90, 80), outline=OL, width=4)
    # shelves with jars (right)
    for sy in (200, 330):
        d.rectangle([1180, sy+90, 1820, sy+112], fill=WOOD, outline=OL, width=5)
        for i, col in enumerate([(220, 150, 60), (200, 80, 70), (120, 190, 90), (245, 210, 80), (150, 120, 200), (230, 120, 90)]):
            jx = 1230 + i*100
            d.rounded_rectangle([jx, sy, jx+72, sy+92], 8, fill=col, outline=OL, width=4)
            d.rectangle([jx+8, sy-14, jx+64, sy+2], fill=(90, 70, 50), outline=OL, width=3)
    # hanging utensils
    d.line([(1180, 520), (1820, 520)], fill=OL, width=6)
    for i, ux in enumerate((1260, 1400, 1540, 1680)):
        d.line([(ux, 520), (ux, 570)], fill=OL, width=5)
        if i % 2 == 0:
            d.ellipse([ux-26, 570, ux+26, 630], fill=(190, 196, 206), outline=OL, width=4)
        else:
            d.rounded_rectangle([ux-10, 570, ux+10, 640], 6, fill=WOOD, outline=OL, width=4)
    # chula (clay stove) center-left
    d.polygon([(760, 1015), (800, 820), (1120, 820), (1160, 1015)], fill=(178, 120, 84), outline=OL, width=7)
    d.rectangle([790, 800, 1130, 838], fill=(150, 98, 66), outline=OL, width=5)
    d.ellipse([880, 900, 1040, 990], fill=(70, 44, 30), outline=OL, width=6)
    d.polygon([(910, 980), (960, 910), (1010, 980)], fill=(245, 150, 60), outline=(200, 90, 40), width=3)
    d.polygon([(935, 980), (962, 935), (990, 980)], fill=(252, 210, 90))
    # side table with bowls + gur pot
    d.rectangle([1300, 810, 1820, 846], fill=WOOD, outline=OL, width=6)
    for lx in (1340, 1760):
        d.rectangle([lx, 846, lx+30, 1015], fill=WOOD_D, outline=OL, width=4)
    d.ellipse([1400, 762, 1520, 814], fill=(200, 80, 70), outline=OL, width=5)
    d.ellipse([1418, 750, 1502, 778], fill=(252, 248, 240), outline=OL, width=3)
    d.rounded_rectangle([1580, 744, 1680, 814], 10, fill=(160, 100, 50), outline=OL, width=5)
    d.ellipse([1596, 730, 1664, 756], fill=(120, 70, 36), outline=OL, width=3)
    # water bucket
    d.polygon([(120, 930), (260, 930), (244, 1030), (136, 1030)], fill=(90, 130, 170), outline=OL, width=5)
    d.arc([130, 900, 250, 960], 180, 360, fill=OL, width=4)
    # warm glow over chula
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(gl)
    gd.ellipse([640, 640, 1300, 1080], fill=(255, 180, 90, 44))
    return Image.alpha_composite(img.convert('RGBA'), gl).convert('RGB')

def _pitha(d, placed, state, t):
    # pan sits on chula top (790..1130, 800); pitha drawn in/near pan
    cx, cy = 960, 796
    # pan
    d.ellipse([cx-150, cy-26, cx+150, cy+30], fill=(52, 52, 60, 255), outline=OL+(255,), width=6)
    d.line([(cx+148, cy), (cx+260, cy-16)], fill=(52, 52, 60, 255), width=16)
    d.ellipse([cx-130, cy-18, cx+130, cy+20], fill=(70, 70, 80, 255))
    if state == 'batter':
        # pale batter blob, slightly lopsided + flour mess around
        d.ellipse([cx-96, cy-30, cx+84, cy+16], fill=(252, 246, 230, 255), outline=OL+(255,), width=4)
        d.ellipse([cx-30, cy-40, cx+30, cy-18], fill=(252, 246, 230, 255), outline=OL+(255,), width=3)
        d.ellipse([cx-12, cy-16, cx+18, cy-2], fill=(200, 130, 50, 255))
        rng = random.Random(53)
        for _ in range(16):
            fx = cx + rng.randint(-300, 320); fy = 840 + rng.randint(-30, 120)
            r = rng.randint(8, 26)
            d.ellipse([fx-r, fy-r//2, fx+r, fy+r//2], fill=(255, 252, 246, 200))
        # flour on son's nose/cheek area (near his face)
        if 'son' in placed:
            x, top, th, tw = placed['son']
            hx, hy = x, top + int(th*0.13)
            d.ellipse([hx-16, hy+6, hx+16, hy+34], fill=(255, 252, 246, 235))
            d.ellipse([hx-52, hy+22, hx-26, hy+44], fill=(255, 252, 246, 200))
            d.ellipse([hx+28, hy+20, hx+54, hy+42], fill=(255, 252, 246, 200))
    elif state == 'burnt':
        # burnt funny-shaped pitha + smoke curls (animated)
        d.polygon([(cx-110, cy+8), (cx-70, cy-34), (cx-10, cy-22), (cx+50, cy-40), (cx+110, cy-6), (cx+70, cy+14), (cx-60, cy+16)],
                  fill=(70, 46, 30, 255), outline=OL+(255,), width=4)
        d.ellipse([cx-60, cy-18, cx-6, cy+4], fill=(46, 30, 20, 255))
        d.ellipse([cx+30, cy-22, cx+80, cy-2], fill=(96, 64, 38, 255))
        for i in range(3):
            ph = (t*0.7 + i*0.33) % 1.0
            sx = cx - 60 + i*60 + int(14*math.sin(t*2.2 + i))
            sy = cy - 60 - int(ph*150)
            r = int(14 + ph*30)
            a = int(190*(1-ph))
            d.ellipse([sx-r, sy-r, sx+r, sy+r], fill=(200, 200, 205, a))
    else:  # served — pitha on plate on side table
        px, py = 1560, 800
        d.ellipse([px-150, py-16, px+150, py+26], fill=(250, 248, 240, 255), outline=OL+(255,), width=5)
        d.polygon([(px-110, py+6), (px-70, py-34), (px-10, py-22), (px+50, py-40), (px+110, py-6), (px+70, py+12), (px-60, py+14)],
                  fill=(120, 76, 42, 255), outline=OL+(255,), width=4)
        d.ellipse([px-60, py-18, px-6, py+4], fill=(70, 46, 30, 255))
        d.ellipse([px+30, py-22, px+80, py-2], fill=(160, 104, 56, 255))
        # little steam wisps
        for i in range(2):
            ph = (t*0.8 + i*0.5) % 1.0
            sx = px - 30 + i*60 + int(10*math.sin(t*2.6 + i*2))
            sy = py - 60 - int(ph*80)
            r = int(9 + ph*16)
            a = int(170*(1-ph))
            d.ellipse([sx-r, sy-r, sx+r, sy+r], fill=(255, 255, 255, a))

def _dance_notes(d, placed, t):
    if 'son' not in placed:
        return
    x, top, th, tw = placed['son']
    cols = [(255, 214, 80), (255, 130, 160), (130, 220, 255), (170, 255, 170)]
    for i in range(5):
        ph = (t*0.55 + i*0.21) % 1.0
        nx = x - 260 + i*130 + int(18*math.sin(t*3 + i*1.7))
        ny = top + int(th*0.30) - int(ph*260)
        a = int(240*(1-ph*0.6))
        col = cols[i % 4] + (a,)
        # music note: stem + head + flag
        d.line([(nx+16, ny-52), (nx+16, ny+8)], fill=col, width=7)
        d.ellipse([nx-14, ny-6, nx+18, ny+16], fill=col)
        d.polygon([(nx+16, ny-52), (nx+42, ny-40), (nx+16, ny-28)], fill=col)
    # motion arcs around the dancing son
    for k, rr in enumerate((300, 360)):
        a0 = int((t*140 + k*70) % 360)
        d.arc([x-rr, top+int(th*0.18), x+rr, top+int(th*0.18)+rr*2], a0, a0+70, fill=(255, 220, 120, 160), width=6)

def _laugh(d, placed, t):
    if 'mother' not in placed:
        return
    x, top, th, tw = placed['mother']
    hx, hy = x, top + int(th*0.13)
    # joy tears at both eyes (animated drips)
    for s in (-1, 1):
        ex = hx + s*int(tw*0.13)
        ph = (t*1.1 + (0.5 if s > 0 else 0.0)) % 1.0
        dy = int(ph*54)
        a = int(230*(1-ph*0.5))
        d.ellipse([ex-9, hy+16+dy, ex+9, hy+44+dy], fill=(150, 205, 245, a), outline=OL+(a,), width=2)
    # sparkles around mother
    rng = random.Random(7)
    for i in range(7):
        ph = (t*0.9 + i*0.17) % 1.0
        sx = hx - 280 + (i*97) % 560
        sy = hy - 130 + (i*53) % 240
        r = int(10 + 12*math.sin(ph*math.pi))
        a = int(230*math.sin(ph*math.pi))
        col = (255, 220, 110, a)
        d.line([(sx-r, sy), (sx+r, sy)], fill=col, width=5)
        d.line([(sx, sy-r), (sx, sy+r)], fill=col, width=5)
        d.line([(sx-r*0.7, sy-r*0.7), (sx+r*0.7, sy+r*0.7)], fill=col, width=4)
        d.line([(sx-r*0.7, sy+r*0.7), (sx+r*0.7, sy-r*0.7)], fill=col, width=4)

def draw_front53(frame, placed, shot, shot_idx=0, li=0, sp=None, t=0.0, ln=None):
    d = ImageDraw.Draw(frame, 'RGBA')
    ln = ln or {}
    if shot.get('pitha53'):
        _pitha(d, placed, ln.get('pitha_state') or 'batter', t)
    if shot.get('dance53'):
        _dance_notes(d, placed, t)
    if shot.get('laugh53'):
        _laugh(d, placed, t)
    return frame

def _insert_base(title):
    img = Image.new('RGB', (W, H), (26, 30, 38))
    d = ImageDraw.Draw(img)
    for r, c in [(720, (36, 44, 56)), (560, (46, 56, 70)), (400, (58, 70, 86))]:
        d.ellipse([960 - r, 540 - r, 960 + r, 540 + r], fill=c)
    _text(d, (0, 44), title, 62, (255, 240, 200), anchor_center_x=960, serif=True)
    return img, d

def plan53_insert():
    img, d = _insert_base('মায়ের হাসির পরিকল্পনা')
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(gl)
    gd.ellipse([380, 140, 1540, 920], fill=(255, 205, 120, 50))
    img = Image.alpha_composite(img.convert('RGBA'), gl).convert('RGB')
    d = ImageDraw.Draw(img, 'RGBA')
    d.rounded_rectangle([430, 200, 1490, 830], 18, fill=(252, 248, 236, 255), outline=OL+(255,), width=7)
    d.rectangle([430, 200, 1490, 318], fill=(205, 90, 60, 255), outline=OL+(255,), width=5)
    sz = _fit_size('আজ মাকে হাসাবোই!', 760, 84, serif=True)
    _text(d, (0, 226), 'আজ মাকে হাসাবোই!', sz, (255, 240, 200), anchor_center_x=960, serif=True)
    rows = [('১', 'মায়ের প্রিয় পিঠা বানাবো'), ('২', 'ছোটবেলার মজার গল্প'), ('৩', 'রান্নাঘরে মজার নাচ')]
    for i, (num, txt) in enumerate(rows):
        y = 368 + i*110
        d.ellipse([540, y, 632, y+92], fill=(230, 140, 50, 255), outline=OL+(255,), width=5)
        szn = _fit_size(num, 70, 64, serif=False)
        _text(d, (0, y+12), num, szn, (255, 255, 255), anchor_center_x=586)
        szt = _fit_size(txt, 730, 70, serif=True)
        _text(d, (680, y+8), txt, szt, (90, 60, 40), serif=True)
    szs = _fit_size('— রফিক', 300, 56, serif=False)
    _text(d, (0, 692), '— রফিক', szs, (120, 80, 60), anchor_center_x=960)
    sz4 = _fit_size('মায়ের হাসির জন্য', 760, 54, serif=False)
    _text(d, (0, 756), 'মায়ের হাসির জন্য', sz4, (205, 90, 60), anchor_center_x=960)
    return img.convert('RGB')

def clock53_insert():
    img, d = _insert_base('দশ মিনিটের নিয়ম')
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(gl)
    gd.ellipse([380, 140, 1540, 920], fill=(255, 215, 120, 50))
    img = Image.alpha_composite(img.convert('RGBA'), gl).convert('RGB')
    d = ImageDraw.Draw(img, 'RGBA')
    d.rounded_rectangle([430, 200, 1490, 830], 18, fill=(252, 248, 236, 255), outline=OL+(255,), width=7)
    d.rectangle([430, 200, 1490, 318], fill=(40, 120, 80, 255), outline=OL+(255,), width=5)
    sz = _fit_size('প্রতিদিন দশ মিনিট', 760, 84, serif=True)
    _text(d, (0, 226), 'প্রতিদিন দশ মিনিট', sz, (255, 240, 200), anchor_center_x=960, serif=True)
    # clock with highlighted ten-minute arc, minute hand at 2 (ten minutes)
    _clock_face(d, 700, 560, 165, hour_ang=215, min_ang=60, highlight=True)
    sz2 = _fit_size('মায়ের হাসির জন্য', 460, 64, serif=True)
    _text(d, (0, 420), 'মায়ের হাসির জন্য', sz2, (60, 100, 60), anchor_center_x=1190, serif=True)
    sz3 = _fit_size('গল্প, মজা আর হাসি', 460, 54, serif=False)
    _text(d, (0, 510), 'গল্প, মজা আর হাসি', sz3, (100, 90, 70), anchor_center_x=1190)
    sz4 = _fit_size('— রফিক', 300, 52, serif=False)
    _text(d, (0, 600), '— রফিক', sz4, (120, 80, 60), anchor_center_x=1190)
    sz5 = _fit_size('মায়ের হাসিই ঘরের সম্পদ', 760, 52, serif=False)
    _text(d, (0, 756), 'মায়ের হাসিই ঘরের সম্পদ', sz5, (40, 120, 70), anchor_center_x=960)
    return img.convert('RGB')
