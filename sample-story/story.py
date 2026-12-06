# -*- coding: utf-8 -*-
"""Story 53: মায়ের হাসি — shot list with dialogue.
Cast: son=রফিক, mother=মা.
Voices: narrator casper; son casper; mother isabella.
Plates: home53 (evening interior with wall clock), kitchen53 (chula kitchen)
— plates53.
Front layers (plates53.draw_front53): pitha pan states (batter/burnt/served),
flour mess, smoke curls, dance music notes (animated with t), laugh sparkles.
Inserts: plan53 (today I will make mother laugh — three plans),
clock53 (every day ten minutes)."""

NAMES = {'son': 'রফিক', 'mother': 'মা', 'narrator': ''}

TAG_COLORS = {'রফিক': (190, 230, 255, 255), 'মা': (255, 214, 224, 255)}

def C(name, x, scale=1.0, pose='stand', arm_l='down', arm_r='down', expr='neutral', angle='front', glasses=None, prop=None, flip=False, seat=None, look=0, floor_sit=False, hold_item=False, raise_=0.0):
    return dict(name=name, x=x, scale=scale, pose=pose, arm_l=arm_l, arm_r=arm_r, expr=expr, angle=angle, glasses=glasses, prop=prop, flip=flip, seat=seat, look=look, floor_sit=floor_sit, hold_item=hold_item, raise_=raise_)

SHOTS = [
    # ---- S1 the quiet smile noticed (evening home) ----
    dict(badge='মায়ের নীরব হাসি', bg='home53', camera='med', chars=[
        C('son', 620, 1.0, 'stand', 'down', 'down', 'tired'),
        C('mother', 1280, 1.0, 'stand', 'down', 'down', 'happy')],
        lines=[
            dict(sp='narrator', voice='narrator', text='রফিক প্রতিদিন রাতে ক্লান্ত হয়ে বাড়ি ফিরতো।', expr={'son': 'tired', 'mother': 'happy'}, hl=['ক্লান্ত হয়ে']),
            dict(sp='mother', voice='mother', text='এসেছিস বাবা? খেয়ে নে আগে।', expr={'mother': 'happy', 'son': 'tired'}, hl=['খেয়ে নে']),
            dict(sp='son', voice='son', text='মা, তুমি খেয়েছো তো?', expr={'son': 'worried', 'mother': 'happy'}, hl=['তুমি খেয়েছো']),
            dict(sp='mother', voice='mother', text='আমি ঠিক আছি বাবা, তুই খা।', expr={'mother': 'happy', 'son': 'worried'}, hl=['ঠিক আছি']),
            dict(sp='narrator', voice='narrator', text='মা শুধু নীরবে একটু হাসলেন।', expr={'son': 'sad', 'mother': 'happy'}, hl=['নীরবে একটু']),
            dict(sp='son', voice='son', text='মা শেষ কবে প্রাণ খুলে হেসেছিলেন?', expr={'son': 'sad', 'mother': 'happy'}, hl=['প্রাণ খুলে']),
        ]),
    # ---- S2 the plan (insert plan53) ----
    dict(badge='মনে পড়লো', bg='home53', camera='med', chars=[
        C('son', 760, 1.0, 'stand', 'down', 'give', 'sad')],
        lines=[
            dict(sp='narrator', voice='narrator', text='রফিক মনে করার চেষ্টা করলো অনেকক্ষণ।', expr={'son': 'sad'}, hl=['মনে করার']),
            dict(sp='son', voice='son', text='মনে পড়ছে না, কতদিন হলো!', expr={'son': 'holding_tears'}, hl=['মনে পড়ছে না']),
            dict(sp='narrator', voice='narrator', text='মা সারাদিন শুধু সবার যত্ন নেন।', expr={'son': 'sad'}, hl=['সবার যত্ন']),
            dict(sp='son', voice='son', text='আজ মাকে হাসাবোই, যেভাবেই হোক!', expr={'son': 'proud'}, insert='plan53', hl=['হাসাবোই']),
            dict(sp='son', voice='son', text='মায়ের প্রিয় পিঠা বানাবো নিজে।', expr={'son': 'proud'}, hl=['পিঠা বানাবো']),
            dict(sp='narrator', voice='narrator', text='রফিক সোজা রান্নাঘরে ঢুকে গেলো।', expr={'son': 'happy'}, hl=['রান্নাঘরে ঢুকে']),
        ]),
    # ---- S3 pitha making (kitchen, batter state) ----
    dict(badge='পিঠা বানানো', bg='kitchen53', camera='med', pitha53=True, chars=[
        C('son', 790, 1.0, 'stand', 'hold', 'hold', 'proud', hold_item=True),
        C('mother', 1400, 1.0, 'stand', 'down', 'down', 'surprised')],
        lines=[
            dict(sp='narrator', voice='narrator', text='রফিক চালের গুঁড়া আর গুড় নিলো।', expr={'son': 'proud', 'mother': 'surprised'}, pitha_state='batter', hl=['গুঁড়া আর গুড়']),
            dict(sp='mother', voice='mother', text='বাবা, তুই রান্নাঘরে কী করিস?', expr={'mother': 'surprised', 'son': 'proud'}, pitha_state='batter', hl=['কী করিস']),
            dict(sp='son', voice='son', text='মা, আজ তোমার জন্য পিঠা বানাই!', expr={'son': 'happy', 'mother': 'surprised'}, pitha_state='batter', hl=['পিঠা বানাই']),
            dict(sp='narrator', voice='narrator', text='ময়দা ছড়িয়ে পড়লো সারা গায়ে।', expr={'son': 'surprised', 'mother': 'happy'}, pitha_state='batter', hl=['ছড়িয়ে পড়লো']),
            dict(sp='mother', voice='mother', text='দেখ দেখ, নাকেও ময়দা লেগেছে!', expr={'mother': 'happy', 'son': 'surprised'}, pitha_state='batter', hl=['নাকেও ময়দা']),
            dict(sp='son', voice='son', text='এটা তো শুরুর মজা, মা!', expr={'son': 'happy', 'mother': 'happy'}, pitha_state='batter', hl=['শুরুর মজা']),
        ]),
    # ---- S4 the burnt pitha (kitchen, burnt -> served) ----
    dict(badge='পোড়া পিঠা', bg='kitchen53', camera='med', pitha53=True, chars=[
        C('son', 790, 1.0, 'stand', 'hold', 'hold', 'surprised', hold_item=True),
        C('mother', 1400, 1.0, 'stand', 'down', 'give', 'happy')],
        lines=[
            dict(sp='narrator', voice='narrator', text='হঠাৎ চুলা থেকে ধোঁয়া উঠতে লাগলো।', expr={'son': 'surprised', 'mother': 'surprised'}, pitha_state='burnt', hl=['ধোঁয়া উঠতে']),
            dict(sp='son', voice='son', text='আরে, পিঠাটা পুড়ে গেলো!', expr={'son': 'surprised', 'mother': 'happy'}, pitha_state='burnt', hl=['পুড়ে গেলো']),
            dict(sp='narrator', voice='narrator', text='পিঠাটা হলো মজার আকারের, একদিকে কালো।', expr={'son': 'sad', 'mother': 'happy'}, pitha_state='served', hl=['মজার আকারের']),
            dict(sp='mother', voice='mother', text='এটা পিঠা না মাছ, বাবা?', expr={'mother': 'happy', 'son': 'surprised'}, pitha_state='served', hl=['পিঠা না মাছ']),
            dict(sp='son', voice='son', text='মা, একটু খেয়ে দেখো তো!', expr={'son': 'happy', 'mother': 'happy'}, pitha_state='served', hl=['খেয়ে দেখো']),
            dict(sp='narrator', voice='narrator', text='মায়ের মুখে হাসি বড় হতে লাগলো।', expr={'son': 'happy', 'mother': 'happy'}, pitha_state='served', hl=['হাসি বড়']),
        ]),
    # ---- S5 the silly childhood story (kitchen) ----
    dict(badge='ছোটবেলার গল্প', bg='kitchen53', camera='med', pitha53=True, chars=[
        C('son', 800, 1.0, 'stand', 'up', 'wave', 'happy'),
        C('mother', 1400, 1.0, 'stand', 'down', 'down', 'happy')],
        lines=[
            dict(sp='son', voice='son', text='মনে আছে মা, ছোটবেলার সেই কাণ্ড?', expr={'son': 'happy', 'mother': 'happy'}, pitha_state='served', hl=['সেই কাণ্ড']),
            dict(sp='narrator', voice='narrator', text='রফিক ছোটবেলার মজার গল্প বলতে লাগলো।', expr={'son': 'happy', 'mother': 'happy'}, pitha_state='served', hl=['মজার গল্প']),
            dict(sp='son', voice='son', text='ঘুড়ি ধরতে গিয়ে পুকুরে পড়েছিলাম!', expr={'son': 'laugh', 'mother': 'happy'}, pitha_state='served', hl=['পুকুরে পড়েছিলাম']),
            dict(sp='mother', voice='mother', text='আর কাদা মেখে বাড়ি ফিরেছিলি!', expr={'mother': 'laugh', 'son': 'laugh'}, pitha_state='served', hl=['কাদা মেখে']),
            dict(sp='son', voice='son', text='তুমি তখন হাসতে হাসতে কেঁদেছিলে!', expr={'son': 'laugh', 'mother': 'laugh'}, pitha_state='served', hl=['হাসতে হাসতে']),
            dict(sp='narrator', voice='narrator', text='মা এবার শব্দ করে হাসতে শুরু করলেন।', expr={'son': 'happy', 'mother': 'laugh'}, pitha_state='served', hl=['শব্দ করে']),
        ]),
    # ---- S6 the clumsy dance (kitchen, music notes) ----
    dict(badge='মজার নাচ', bg='kitchen53', camera='med', pitha53=True, dance53=True, chars=[
        C('son', 800, 1.0, 'walk', 'up', 'wave', 'laugh'),
        C('mother', 1400, 1.0, 'stand', 'down', 'give', 'laugh')],
        lines=[
            dict(sp='narrator', voice='narrator', text='রফিক রান্নাঘরেই নাচতে শুরু করলো।', expr={'son': 'laugh', 'mother': 'laugh'}, pitha_state='served', dance_state='dance', hl=['নাচতে শুরু']),
            dict(sp='son', voice='son', text='দেখো মা, আমার মজার নাচ!', expr={'son': 'laugh', 'mother': 'laugh'}, pitha_state='served', dance_state='dance', hl=['মজার নাচ']),
            dict(sp='narrator', voice='narrator', text='হাত-পা ছুড়ে সে অদ্ভুত নাচ নাচলো।', expr={'son': 'laugh', 'mother': 'laugh'}, pitha_state='served', dance_state='dance', hl=['অদ্ভুত নাচ']),
            dict(sp='mother', voice='mother', text='থাম বাবা, পেট ব্যথা করছে!', expr={'mother': 'laugh', 'son': 'laugh'}, pitha_state='served', dance_state='dance', hl=['পেট ব্যথা']),
            dict(sp='son', voice='son', text='আরেকটু নাচি, মা হাসছে তো!', expr={'son': 'laugh', 'mother': 'laugh'}, pitha_state='served', dance_state='dance', hl=['মা হাসছে']),
        ]),
    # ---- S7 mother's real laughter (kitchen, laugh sparkles) ----
    dict(badge='মায়ের হাসি', bg='kitchen53', camera='med', pitha53=True, laugh53=True, chars=[
        C('son', 800, 1.0, 'stand', 'down', 'give', 'happy'),
        C('mother', 1320, 1.0, 'stand', 'down', 'give', 'laugh')],
        lines=[
            dict(sp='narrator', voice='narrator', text='মা প্রাণ খুলে হাসতে লাগলেন।', expr={'son': 'happy', 'mother': 'laugh'}, pitha_state='served', laugh_state='laugh', hl=['প্রাণ খুলে']),
            dict(sp='narrator', voice='narrator', text='হাসতে হাসতে মায়ের চোখে পানি এলো।', expr={'son': 'holding_tears', 'mother': 'laugh'}, pitha_state='served', laugh_state='laugh', hl=['চোখে পানি']),
            dict(sp='mother', voice='mother', text='তোর এই হাসিটাই আমার ওষুধ।', expr={'mother': 'laugh', 'son': 'holding_tears'}, pitha_state='served', laugh_state='laugh', hl=['আমার ওষুধ']),
            dict(sp='son', voice='son', text='মা, তোমার হাসি কত সুন্দর!', expr={'son': 'happy', 'mother': 'laugh'}, pitha_state='served', laugh_state='laugh', hl=['কত সুন্দর']),
            dict(sp='mother', voice='mother', text='কতদিন পর এমন হাসলাম, বাবা!', expr={'mother': 'happy', 'son': 'happy'}, pitha_state='served', laugh_state='laugh', hl=['কতদিন পর']),
            dict(sp='narrator', voice='narrator', text='ঘরটা যেন আলোয় ভরে গেলো।', expr={'son': 'happy', 'mother': 'happy'}, pitha_state='served', laugh_state='laugh', hl=['আলোয় ভরে']),
        ]),
    # ---- S8 the daily ten minutes (home, insert clock53, moral + CTA) ----
    dict(badge='দশ মিনিট', bg='home53', camera='med', chars=[
        C('son', 640, 1.0, 'stand', 'down', 'give', 'proud'),
        C('mother', 1300, 1.0, 'stand', 'down', 'down', 'happy')],
        lines=[
            dict(sp='narrator', voice='narrator', text='সেদিন থেকে রফিক একটা নিয়ম করলো।', expr={'son': 'proud', 'mother': 'happy'}, hl=['একটা নিয়ম']),
            dict(sp='son', voice='son', text='প্রতিদিন দশ মিনিট মায়ের হাসির জন্য।', expr={'son': 'proud', 'mother': 'happy'}, insert='clock53', hl=['দশ মিনিট']),
            dict(sp='narrator', voice='narrator', text='মায়ের হাসিই ঘরের আসল সম্পদ।', expr={'son': 'happy', 'mother': 'happy'}, hl=['আসল সম্পদ']),
            dict(sp='mother', voice='mother', text='আমার ছেলে আমার হাসি ফিরিয়ে দিলো।', expr={'mother': 'happy', 'son': 'happy'}, hl=['হাসি ফিরিয়ে']),
            dict(sp='narrator', voice='narrator', text='আপনি শেষ কবে মাকে হাসিয়েছেন?', expr={'son': 'happy', 'mother': 'happy'}, hl=['মাকে হাসিয়েছেন']),
            dict(sp='narrator', voice='narrator', text='কমেন্টে জানান, গল্পটা শেয়ার করুন।', expr={'son': 'happy', 'mother': 'happy'}, hl=['কমেন্টে জানান']),
        ]),
]
