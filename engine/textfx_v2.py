# -*- coding: utf-8 -*-
"""Typography v2 — additive polish over v1: subtitle drop shadow, per-character
name-tag colors, badge icon dot. RAQM rendering unchanged. v1 stays untouched."""
from PIL import Image, ImageDraw, ImageFont

SANS_B = '/usr/share/fonts/truetype/noto/NotoSansBengali-Bold.ttf'
SANS = '/usr/share/fonts/truetype/noto/NotoSansBengali-Regular.ttf'
SERIF_B = '/usr/share/fonts/truetype/noto/NotoSerifBengali-Bold.ttf'

def font(path, size):
    return ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)

def text_size(text, fnt):
    scratch = Image.new('RGBA', (2000, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(scratch)
    d.text((10, 10), text, font=fnt, fill=(0, 0, 0, 255))
    bb = scratch.getbbox()
    return (bb[2]-bb[0], bb[3]-bb[1], bb[0]-10, bb[1]-10)

def badge(text):
    """Top-left scene badge (green pill, white text) like reference. v2: icon dot."""
    fnt = font(SANS_B, 40)
    w, h, ox, oy = text_size(text, fnt)
    img = Image.new('RGBA', (w+62, h+40), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([4, 6, w+58, h+36], 16, fill=(40, 30, 20, 110))  # soft shadow
    d.rounded_rectangle([0, 0, w+54, h+32], 16, fill=(245, 245, 240, 245), outline=(58, 40, 30, 255), width=4)
    d.rounded_rectangle([8, 8, 26, h+24], 8, fill=(70, 160, 90, 255))
    cy = (h+32)//2
    d.ellipse([11, cy-7, 23, cy+5], fill=(255, 255, 255, 255))  # icon dot
    d.ellipse([15, cy-3, 19, cy+1], fill=(70, 160, 90, 255))
    d.text((36-ox, 16-oy), text, font=fnt, fill=(40, 34, 28, 255))
    return img

# v2: consistent per-character name-tag colors (keyed by display name)
NAME_COLORS = {
    'আব্বা': (250, 205, 60, 255),      # gold (v1 default, father)
    'আম্মা': (246, 170, 190, 255),    # soft pink
    'সুমন': (140, 210, 240, 255),     # sky
    'দোকানদার': (160, 220, 150, 255), # green
}
DEFAULT_TAG = (250, 205, 60, 255)

def name_tag(text, color=None):
    fnt = font(SANS_B, 30)
    w, h, ox, oy = text_size(text, fnt)
    img = Image.new('RGBA', (w+40, h+26), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    col = color or NAME_COLORS.get(text, DEFAULT_TAG)
    d.rounded_rectangle([3, 5, w+37, h+23], 12, fill=(40, 30, 20, 110))  # shadow
    d.rounded_rectangle([0, 0, w+34, h+20], 12, fill=col, outline=(58, 40, 30, 255), width=3)
    d.text((18-ox, 10-oy), text, font=fnt, fill=(40, 34, 28, 255))
    return img

def subtitle(text, highlight=()):
    """Bottom subtitle pill: black bg, white text, gold highlight words."""
    fnt = font(SANS_B, 52)
    words = text.split(' ')
    widths = []
    total = 0
    for wd in words:
        w, h, ox, oy = text_size(wd, fnt)
        widths.append((w, ox, oy))
        total += w + 14
    total -= 14
    h = 66
    img = Image.new('RGBA', (total+72, h+38), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([5, 8, total+67, h+36], 26, fill=(0, 0, 0, 120))  # v2 drop shadow
    d.rounded_rectangle([0, 0, total+62, h+28], 26, fill=(22, 20, 20, 238))
    x = 32
    for i, wd in enumerate(words):
        w, ox, oy = widths[i]
        col = (250, 205, 60, 255) if wd.strip('।,!?') in highlight else (255, 255, 255, 255)
        d.text((x-ox, 14-oy), wd, font=fnt, fill=col)
        x += w + 14
    return img

def notebook_insert(lines, title='হিসাবের খাতা'):
    """Full-frame legible notebook page insert."""
    img = Image.new('RGB', (1920, 1080), (120, 100, 80))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([360, 90, 1560, 990], 18, fill=(252, 248, 236), outline=(58, 40, 30), width=6)
    d.rectangle([360, 90, 420, 990], fill=(200, 70, 60))
    tf = font(SERIF_B, 54)
    w, h, ox, oy = text_size(title, tf)
    d.text((960-w//2-ox, 140-oy), title, font=tf, fill=(60, 50, 40))
    d.line([(460, 230), (1480, 230)], fill=(150, 140, 120), width=3)
    fnt = font(SANS, 46)
    y = 280
    for ln in lines:
        for r in range(1):
            d.line([(460, y+58), (1480, y+58)], fill=(205, 200, 185), width=2)
        w, h, ox, oy = text_size(ln, fnt)
        d.text((480-ox, y-oy), ln, font=fnt, fill=(50, 60, 110))
        y += 86
    return img

def money_insert(amount_text):
    img = Image.new('RGB', (1920, 1080), (110, 95, 75))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([560, 340, 1360, 740], 16, fill=(170, 205, 160), outline=(58, 40, 30), width=6)
    d.ellipse([860, 420, 1060, 640], outline=(90, 140, 90), width=6)
    fnt = font(SANS_B, 64)
    w, h, ox, oy = text_size(amount_text, fnt)
    d.text((960-w//2-ox, 500-oy), amount_text, font=fnt, fill=(40, 80, 40))
    return img

def sari_insert():
    """Close-up of a folded new sari (green, gold border) on a table."""
    img = Image.new('RGB', (1920, 1080), (140, 105, 80))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 720, 1920, 1080], fill=(120, 88, 66))
    # folded stack
    d.rounded_rectangle([480, 300, 1440, 760], 22, fill=(20, 140, 90), outline=(58, 40, 30), width=6)
    d.rounded_rectangle([480, 300, 1440, 430], 22, fill=(28, 158, 102), outline=(58, 40, 30), width=5)
    d.line([(480, 640), (1440, 640)], fill=(230, 190, 90), width=16)
    d.line([(480, 680), (1440, 680)], fill=(230, 190, 90), width=8)
    for i in range(8):
        for j in range(2):
            cx = 580 + i*110; cy = 490 + j*70
            d.ellipse([cx-12, cy-12, cx+12, cy+12], fill=(250, 240, 190))
            d.ellipse([cx-5, cy-5, cx+5, cy+5], fill=(230, 190, 90))
    # price tag
    d.rounded_rectangle([1180, 250, 1440, 340], 10, fill=(252, 248, 236), outline=(58, 40, 30), width=5)
    fnt = font(SANS_B, 44)
    w, h, ox, oy = text_size('নতুন শাড়ি', fnt)
    d.text((1310-w//2-ox, 272-oy), 'নতুন শাড়ি', font=fnt, fill=(60, 50, 40))
    return img

def tinbox_insert():
    """Close-up of an open, empty tin savings box."""
    img = Image.new('RGB', (1920, 1080), (130, 100, 78))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 760, 1920, 1080], fill=(112, 84, 62))
    # open lid behind
    d.polygon([(560, 470), (640, 260), (1360, 260), (1360, 470)], fill=(170, 188, 200), outline=(58, 40, 30), width=6)
    # box body
    d.rounded_rectangle([560, 470, 1360, 800], 14, fill=(150, 170, 185), outline=(58, 40, 30), width=6)
    # empty dark interior
    d.rounded_rectangle([600, 500, 1320, 620], 10, fill=(70, 78, 86), outline=(58, 40, 30), width=4)
    d.line([(560, 640), (1360, 640)], fill=(58, 40, 30), width=4)
    # one lone coin at the bottom
    d.ellipse([920, 660, 1000, 720], fill=(220, 200, 130), outline=(58, 40, 30), width=4)
    return img

def glasses_insert(new=True):
    """Close-up of glasses (broken or new) on cloth."""
    img = Image.new('RGB', (1920, 1080), (200, 90, 80))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 700, 1920, 1080], fill=(170, 70, 62))
    fr = (40, 40, 46)
    for cx in (700, 1220):
        d.rounded_rectangle([cx-190, 380, cx+190, 640], 50, outline=fr, width=18)
        d.ellipse([cx-160, 410, cx+160, 610], fill=(190, 225, 245))
    d.line([(890, 470), (1030, 470)], fill=fr, width=16)
    d.line([(510, 470), (300, 420)], fill=fr, width=14)
    d.line([(1410, 470), (1620, 420)], fill=fr, width=14)
    if not new:
        d.line([(1080, 410), (1200, 520), (1340, 440)], fill=(250, 250, 250), width=8)
        d.line([(1150, 400), (1240, 620)], fill=(250, 250, 250), width=8)
        d.rounded_rectangle([930, 440, 990, 500], 8, fill=(240, 230, 180), outline=(58, 40, 30), width=4)
    return img
