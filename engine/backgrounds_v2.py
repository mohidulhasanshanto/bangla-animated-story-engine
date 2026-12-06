# -*- coding: utf-8 -*-
"""Background plates v2 — additive richness over v1 (same composition/palette):
sky gradients, clouds, wood grain, wall shading, curtains, floor planks, foliage
clusters, shop goods detail, foreground props. v1 plates unchanged."""
from PIL import Image, ImageDraw

W, H = 1920, 1080
OL = (58, 40, 30)

def _base(top, bottom):
    img = Image.new('RGB', (W, H), top)
    d = ImageDraw.Draw(img)
    d.rectangle([0, H*0.62, W, H], fill=bottom)
    return img, d

def _sky_gradient(img, top, bottom, horizon=None):
    """Vertical gradient for sky region (0..horizon)."""
    horizon = horizon or int(H*0.62)
    d = ImageDraw.Draw(img)
    for y in range(horizon):
        f = y / max(1, horizon)
        c = tuple(int(top[i] + (bottom[i]-top[i])*f) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)

def _cloud(d, x, y, s=1.0):
    for dx, dy, r in [(0, 0, 46), (52, -14, 56), (110, 0, 44), (56, 14, 50)]:
        d.ellipse([x+(dx-r)*s, y+(dy-r*0.6)*s, x+(dx+r)*s, y+(dy+r*0.6)*s], fill=(252, 252, 250))

def _wood_grain(d, x0, y0, x1, y1, n=5):
    for i in range(n):
        yy = y0 + (y1-y0)*(i+0.5)/n
        d.line([(x0+8, yy), ((x0+x1)//2, yy+4), (x1-8, yy-2)], fill=(0, 0, 0), width=1)

def _foliage(d, cx, cy, r):
    greens = [(90, 165, 85), (110, 185, 100), (78, 150, 74), (126, 198, 110)]
    for i, (dx, dy, rr) in enumerate([(0, 0, r), (-r*0.55, r*0.25, r*0.7), (r*0.55, r*0.2, r*0.72), (-r*0.2, -r*0.4, r*0.62), (r*0.3, -r*0.35, r*0.58)]):
        d.ellipse([cx+dx-rr, cy+dy-rr*0.85, cx+dx+rr, cy+dy+rr*0.85], fill=greens[i % 4], outline=OL, width=4)

def home_interior(night=False):
    wall = (196, 170, 140) if not night else (120, 108, 96)
    floor = (150, 112, 78) if not night else (96, 74, 54)
    img, d = _base(wall, floor)
    # v2: wall shading bands + tin lines with nail dots
    shade = (186, 160, 130) if not night else (112, 100, 88)
    d.rectangle([0, 0, W, 60], fill=shade)
    d.rectangle([0, H*0.62-46, W, H*0.62], fill=shade)
    for x in range(0, W, 120):
        d.line([(x, 0), (x, H*0.62)], fill=(0, 0, 0), width=1)
        for yy in (90, 330, 560):
            d.ellipse([x+56, yy, x+64, yy+8], fill=(90, 70, 50))
    # v2: floor plank lines
    for i, yy in enumerate(range(int(H*0.62)+40, H, 64)):
        d.line([(0, yy), (W, yy)], fill=(0, 0, 0), width=2)
        for xx in range((i % 2)*160, W, 320):
            d.line([(xx, yy-40), (xx, yy)], fill=(0, 0, 0), width=2)
    # window
    wx, wy = 1380, 120
    d.rectangle([wx, wy, wx+360, wy+420], fill=(70, 120, 160) if not night else (30, 44, 74), outline=OL, width=8)
    for i in range(1, 4):
        d.line([(wx+i*90, wy), (wx+i*90, wy+420)], fill=OL, width=5)
    # v2: curtains with fold lines
    for sxx in (wx-6, wx+322):
        d.polygon([(sxx, wy-14), (sxx+46, wy-14), (sxx+34, wy+300), (sxx+10, wy+300)], fill=(186, 84, 70), outline=OL, width=4)
        for fx in (12, 24, 36):
            d.line([(sxx+fx, wy), (sxx+fx-4, wy+290)], fill=(150, 62, 52), width=3)
    d.line([(wx-20, wy-16), (wx+380, wy-16)], fill=(90, 64, 40), width=8)
    if not night:
        d.ellipse([wx+230, wy+40, wx+320, wy+130], fill=(250, 220, 120))
        d.rectangle([wx+60, wy+330, wx+84, wy+420], fill=(110, 78, 52))
        d.ellipse([wx+10, wy+230, wx+170, wy+360], fill=(110, 170, 100), outline=OL, width=4)
    # door left
    d.rectangle([120, 180, 420, 670], fill=(110, 78, 52), outline=OL, width=8)
    _wood_grain(d, 130, 200, 410, 650, 7)
    d.rectangle([160, 230, 380, 380], outline=(80, 56, 36), width=5)
    d.rectangle([160, 430, 380, 600], outline=(80, 56, 36), width=5)
    d.ellipse([370, 410, 400, 440], fill=(200, 170, 90), outline=OL, width=4)
    # v2 foreground props: stool + bucket + plant pot
    d.rectangle([1640, 900, 1800, 930], fill=(120, 84, 54), outline=OL, width=5)
    d.rectangle([1660, 930, 1686, 1020], fill=(100, 70, 44), outline=OL, width=4)
    d.rectangle([1754, 930, 1780, 1020], fill=(100, 70, 44), outline=OL, width=4)
    d.polygon([(90, 960), (190, 960), (176, 1050), (104, 1050)], fill=(90, 130, 170), outline=OL, width=5)
    d.arc([100, 930, 180, 985], 180, 360, fill=OL, width=4)
    d.polygon([(1820, 990), (1900, 990), (1886, 1060), (1834, 1060)], fill=(170, 90, 60), outline=OL, width=4)
    for dx, dy in [(-18, -34), (0, -48), (18, -34)]:
        d.ellipse([1860+dx-16, 990+dy, 1860+dx+16, 990+dy+30], fill=(90, 165, 85), outline=OL, width=3)
    # bed
    d.rectangle([80, 720, 620, 800], fill=(90, 140, 170), outline=OL, width=6)
    d.rectangle([80, 780, 620, 860], fill=(70, 100, 130), outline=OL, width=6)
    d.rectangle([110, 690, 260, 740], fill=(245, 240, 230), outline=OL, width=5)
    # table + hurricane
    d.rectangle([1150, 760, 1560, 800], fill=(120, 84, 54), outline=OL, width=6)
    d.rectangle([1200, 800, 1240, 980], fill=(100, 70, 44), outline=OL, width=5)
    d.rectangle([1470, 800, 1510, 980], fill=(100, 70, 44), outline=OL, width=5)
    hx, hy = 1330, 640
    d.rectangle([hx, hy+60, hx+70, hy+120], fill=(60, 60, 66), outline=OL, width=5)
    d.ellipse([hx+12, hy+10, hx+58, hy+70], fill=(255, 200, 90) if night else (220, 220, 210), outline=OL, width=4)
    # wall calendar (no readable text)
    d.rectangle([700, 150, 900, 360], fill=(250, 248, 240), outline=OL, width=5)
    d.rectangle([700, 150, 900, 200], fill=(200, 70, 60))
    for r in range(4):
        for c in range(5):
            d.rectangle([720+c*36, 220+r*32, 744+c*36, 240+r*32], fill=(190, 190, 190))
    # floor mat
    d.polygon([(600, 1080), (1350, 1080), (1250, 900), (700, 900)], fill=(180, 90, 70), outline=OL, width=5)
    return img

def yard():
    img, d = _base((150, 205, 235), (140, 190, 110))
    _sky_gradient(img, (120, 190, 232), (190, 226, 246))
    d = ImageDraw.Draw(img)
    _cloud(d, 240, 110, 1.0); _cloud(d, 900, 70, 0.8); _cloud(d, 1450, 300, 0.7)
    d.ellipse([1560, 60, 1740, 240], fill=(250, 225, 130), outline=OL, width=5)
    # house
    d.rectangle([180, 380, 900, 680], fill=(210, 185, 150), outline=OL, width=7)
    d.polygon([(140, 390), (540, 220), (940, 390)], fill=(160, 90, 60), outline=OL, width=7)
    d.rectangle([460, 480, 620, 680], fill=(110, 78, 52), outline=OL, width=6)
    d.rectangle([240, 470, 380, 590], fill=(70, 120, 160), outline=OL, width=6)
    # tree
    d.rectangle([1500, 420, 1570, 700], fill=(110, 78, 52), outline=OL, width=6)
    _wood_grain(d, 1506, 440, 1564, 690, 4)
    _foliage(d, 1540, 320, 200)
    # path
    d.polygon([(500, 1080), (900, 1080), (700, 680), (560, 680)], fill=(205, 180, 140), outline=OL, width=5)
    # fence
    for x in range(1000, 1900, 90):
        d.rectangle([x, 600, x+16, 700], fill=(150, 110, 70), outline=OL, width=3)
    d.rectangle([1000, 630, 1900, 650], fill=(150, 110, 70))
    return img

def tailor_shop():
    img, d = _base((205, 180, 145), (150, 115, 80))
    # fabric shelves
    cols = [(200, 80, 70), (70, 140, 200), (240, 190, 70), (110, 180, 110), (180, 110, 190), (240, 240, 235)]
    for r in range(3):
        y = 120 + r*150
        d.rectangle([80, y+96, 760, y+112], fill=(120, 84, 54), outline=OL, width=4)
        for c in range(6):
            x = 100 + c*110
            d.rectangle([x, y, x+86, y+96], fill=cols[(r*2+c) % 6], outline=OL, width=4)
            d.ellipse([x+8, y+8, x+78, y+30], fill=(255, 255, 255), outline=OL, width=3)
    # sewing machine table center-right
    d.rectangle([1000, 700, 1700, 750], fill=(120, 84, 54), outline=OL, width=6)
    d.rectangle([1060, 750, 1100, 1000], fill=(100, 70, 44), outline=OL, width=5)
    d.rectangle([1600, 750, 1640, 1000], fill=(100, 70, 44), outline=OL, width=5)
    d.rectangle([1180, 590, 1500, 700], fill=(60, 62, 70), outline=OL, width=6)
    d.rectangle([1420, 540, 1500, 600], fill=(60, 62, 70), outline=OL, width=5)
    d.ellipse([1230, 610, 1310, 690], fill=(190, 195, 205), outline=OL, width=5)
    d.polygon([(1150, 700), (1560, 700), (1500, 760), (1210, 760)], fill=(120, 170, 220), outline=OL, width=4)
    # hanging shirt
    d.polygon([(1650, 200), (1750, 170), (1850, 200), (1880, 300), (1820, 320), (1820, 470), (1680, 470), (1680, 320), (1620, 300)], fill=(240, 240, 235), outline=OL, width=5)
    d.line([(1750, 170), (1750, 110)], fill=OL, width=5)
    # v2 shop goods: thread spools row, measuring tape, scissors, cloth stack
    for i, col in enumerate([(200, 70, 60), (70, 140, 200), (240, 190, 70), (110, 180, 110), (180, 110, 190)]):
        x = 1080 + i*56
        d.rectangle([x, 648, x+34, 700], fill=col, outline=OL, width=3)
        d.rectangle([x-3, 640, x+37, 650], fill=(220, 205, 180), outline=OL, width=3)
    d.polygon([(880, 560), (912, 560), (906, 760), (886, 760)], fill=(250, 220, 120), outline=OL, width=3)
    for yy in range(580, 750, 24):
        d.line([(888, yy), (904, yy)], fill=OL, width=2)
    d.ellipse([1560, 640, 1592, 668], outline=(160, 165, 175), width=5)
    d.ellipse([1596, 640, 1628, 668], outline=(160, 165, 175), width=5)
    d.line([(1576, 652), (1628, 610)], fill=(160, 165, 175), width=5)
    d.line([(1612, 652), (1572, 612)], fill=(160, 165, 175), width=5)
    for i, col in enumerate([(120, 170, 220), (240, 190, 70), (200, 80, 70)]):
        d.rectangle([150, 830-i*34, 420, 862-i*34], fill=col, outline=OL, width=4)
    _wood_grain(d, 1010, 706, 1690, 744, 2)
    return img

def glasses_shop():
    img, d = _base((215, 200, 175), (160, 130, 95))
    # display wall of glasses
    d.rectangle([120, 100, 1100, 560], fill=(245, 242, 235), outline=OL, width=6)
    fr = [(40, 40, 46), (150, 60, 50), (50, 90, 160), (90, 90, 90)]
    for r in range(3):
        for c in range(4):
            x, y = 190 + c*230, 160 + r*140
            col = fr[(r+c) % 4]
            d.rounded_rectangle([x, y, x+70, y+44], 10, outline=col, width=6)
            d.rounded_rectangle([x+90, y, x+160, y+44], 10, outline=col, width=6)
            d.line([(x+70, y+16), (x+90, y+16)], fill=col, width=5)
    # counter
    d.rectangle([700, 720, 1850, 800], fill=(120, 84, 54), outline=OL, width=6)
    d.rectangle([700, 800, 1850, 1010], fill=(100, 70, 44), outline=OL, width=6)
    d.rectangle([1250, 640, 1420, 720], fill=(90, 50, 40), outline=OL, width=5)  # case
    return img

def road():
    img, d = _base((150, 205, 235), (150, 195, 115))
    _sky_gradient(img, (120, 190, 232), (196, 228, 246))
    d = ImageDraw.Draw(img)
    _cloud(d, 700, 100, 0.9); _cloud(d, 1300, 160, 0.75)
    d.ellipse([120, 50, 300, 230], fill=(250, 225, 130), outline=OL, width=5)
    # fields
    d.rectangle([0, 560, 1920, 700], fill=(170, 205, 110))
    for x in range(40, 1920, 90):
        d.line([(x, 700), (x+20, 600)], fill=(120, 165, 80), width=5)
    # road
    d.polygon([(0, 1080), (1920, 1080), (1250, 700), (650, 700)], fill=(170, 155, 135), outline=OL, width=5)
    d.line([(960, 720), (960, 1060)], fill=(240, 240, 230), width=8)
    # trees
    for tx in (200, 1600):
        d.rectangle([tx, 380, tx+50, 620], fill=(110, 78, 52), outline=OL, width=5)
        _foliage(d, tx+25, 290, 150)
    # distant houses
    d.rectangle([1050, 480, 1250, 600], fill=(210, 185, 150), outline=OL, width=5)
    d.polygon([(1030, 485), (1150, 410), (1270, 485)], fill=(160, 90, 60), outline=OL, width=5)
    return img

def office():
    img, d = _base((205, 215, 225), (150, 140, 125))
    d.rectangle([1200, 80, 1800, 480], fill=(150, 195, 230), outline=OL, width=7)
    for i in range(1, 4):
        d.line([(1200+i*150, 80), (1200+i*150, 480)], fill=OL, width=5)
    d.rectangle([80, 120, 520, 420], fill=(250, 248, 240), outline=OL, width=6)
    d.rectangle([110, 150, 490, 190], fill=(70, 130, 180))
    for r in range(4):
        d.rectangle([110, 220+r*45, 490-r*40, 238+r*45], fill=(190, 195, 200))
    # desk
    d.rectangle([500, 720, 1500, 780], fill=(120, 90, 60), outline=OL, width=6)
    d.rectangle([560, 780, 620, 1000], fill=(100, 74, 48), outline=OL, width=5)
    d.rectangle([1380, 780, 1440, 1000], fill=(100, 74, 48), outline=OL, width=5)
    d.rectangle([880, 560, 1150, 720], fill=(50, 54, 64), outline=OL, width=6)
    d.rectangle([900, 580, 1130, 680], fill=(150, 200, 235))
    d.rectangle([640, 660, 820, 720], fill=(245, 242, 235), outline=OL, width=4)
    return img

def mosque_ext():
    img, d = _base((155, 205, 235), (165, 195, 130))
    d.rectangle([520, 300, 1400, 700], fill=(240, 238, 230), outline=OL, width=7)
    d.pieslice([760, 60, 1160, 460], 180, 360, fill=(90, 165, 120), outline=OL, width=7)
    d.rectangle([300, 180, 380, 700], fill=(240, 238, 230), outline=OL, width=6)
    d.polygon([(280, 190), (340, 90), (400, 190)], fill=(90, 165, 120), outline=OL, width=6)
    d.rectangle([1540, 180, 1620, 700], fill=(240, 238, 230), outline=OL, width=6)
    d.polygon([(1520, 190), (1580, 90), (1640, 190)], fill=(90, 165, 120), outline=OL, width=6)
    for x in (620, 820, 1020, 1220):
        d.pieslice([x, 400, x+110, 560], 180, 360, fill=(70, 120, 160), outline=OL, width=5)
        d.rectangle([x, 480, x+110, 640], fill=(70, 120, 160), outline=OL, width=5)
    d.rectangle([900, 520, 1020, 700], fill=(110, 78, 52), outline=OL, width=6)
    d.polygon([(760, 1080), (1160, 1080), (1030, 700), (890, 700)], fill=(205, 185, 150), outline=OL, width=5)
    return img

def market():
    img, d = _base((160, 210, 238), (175, 150, 110))
    stalls = [(80, (200, 80, 70)), (700, (70, 140, 200)), (1320, (240, 190, 70))]
    for x, col in stalls:
        d.polygon([(x, 300), (x+280, 220), (x+560, 300), (x+560, 340), (x, 340)], fill=col, outline=OL, width=6)
        d.rectangle([x+30, 340, x+70, 700], fill=(120, 84, 54), outline=OL, width=5)
        d.rectangle([x+490, 340, x+530, 700], fill=(120, 84, 54), outline=OL, width=5)
        d.rectangle([x+20, 620, x+540, 700], fill=(140, 100, 64), outline=OL, width=5)
        for c in range(5):
            d.ellipse([x+60+c*95, 570, x+130+c*95, 630], fill=[(240, 150, 60), (200, 70, 60), (120, 190, 90), (245, 210, 80), (230, 120, 90)][c], outline=OL, width=4)
    return img

PLATES = {
    'home_day': lambda: home_interior(False),
    'home_night': lambda: home_interior(True),
    'yard': yard, 'tailor_shop': tailor_shop, 'glasses_shop': glasses_shop,
    'road': road, 'office': office, 'mosque_ext': mosque_ext, 'market': market,
}

if __name__ == '__main__':
    import os
    out = '/home/hatch/workspace/bangla_animated_story/rig_system/v2_proof/plates_v2'
    os.makedirs(out, exist_ok=True)
    for k, f in PLATES.items():
        f().save(f'{out}/{k}.png')
    print('plates done')
