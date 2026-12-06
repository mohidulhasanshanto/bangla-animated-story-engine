# 🎬 Bangla Animated Story Engine

A complete **code-driven 2D animation pipeline** that produces full-length Bengali moral-story videos — script to final MP4 — using Python, Pillow and FFmpeg. Built and used in production for the YouTube channel **[অদৃশ্য কাব্য (Odrishyo Kabbo)](https://www.youtube.com/@OdrishyoKabbo)**, publishing **2 new stories every day**.

![Sample output](docs/sample-output.jpg)

## ✨ What it does

- **Code-drawn puppet characters** — every character is drawn procedurally with Pillow vector shapes (heads, expressions, arms, clothing), so characters look identical in every frame of every story. No image-generation drift, ever.
- **Envelope lip-sync** — mouth movement is driven by the voiceover audio envelope, so speech and lips stay in sync line by line.
- **Bengali text done right** — subtitles, scene badges and story inserts (letters, bills, diary pages) are pre-rendered as PNGs with Pillow + RAQM complex-text layout, so Bengali conjuncts and vowel signs shape correctly.
- **Layered scene plates** — homes, kitchens, markets, hospitals, rivers and more are composed from reusable background layers with props and inserts.
- **Selective music cues** — background music is placed only at emotional beats, mixed 28 dB under the voice.
- **Broadcast-grade audio** — two-pass FFmpeg loudnorm to ≈ −14.9 LUFS, true-peak ≤ −1.5 dBTP, with an automated end-card silence gate (mean **and** max volume ≈ −91 dB).
- **Full QC** — frame montages are generated from the exact final file and reviewed before anything is published.

## 🧩 Repository layout

| Folder | Contents |
|---|---|
| `engine/` | The reusable animation engine: `rig_v2.py` (character rig & expressions), `backgrounds_v2.py` (scene layers), `textfx_v2.py` (Bengali text rendering) |
| `sample-story/` | A complete production story ("মায়ের হাসি" — Mother's Smile): script, renderer, voice builder, music builder, assembler |
| `docs/` | Sample output frames and a production thumbnail |

## 🛠️ How a story is built

1. `story.py` — the script: scenes, dialogue lines, speakers, expressions, inserts
2. `build_vo.py` — generates per-line voiceover and measures timing
3. `render_story.py` — renders every frame: characters, backgrounds, props, lip-sync, subtitles
4. `build_music53.py` — places selective music cues under the voice
5. `assemble.py` — mixes audio, loudnorms, appends the channel end-card, exports the final MP4

## 📺 In production

- **50+ stories published/scheduled** across YouTube, Facebook and Instagram
- 1920×1080, 30 fps, ~2.5 minutes per story
- Every story: original script, Bengali voiceover, synced subtitles, custom thumbnail

![Production thumbnail](docs/sample-thumbnail.png)

## 👤 Author

**Mohidul Hasan Shanto** — AI Video Creator & Founder, **MHS Studio** (Sylhet, Bangladesh)

- YouTube: [অদৃশ্য কাব্য](https://www.youtube.com/@OdrishyoKabbo) · [MHS Visual](https://www.youtube.com/@mhsvisual) · [JigglePop Toons](https://www.youtube.com/@JigglePopToons)
- Fiverr: [hasan_shanto312](https://www.fiverr.com/hasan_shanto312)

*I build custom 2D cartoon animation videos for kids' channels, story channels and brands — from script to final delivery.*
