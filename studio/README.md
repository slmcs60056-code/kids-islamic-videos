# Studio: how the reels are made

- `engine.js`, `props.js`, `render.js`: the hand-drawn parchment style (from the black cat video). Each story has its own `voice.py` (script), `film.js` (drawings) and `timing.js` (word times, generated).
- `bee/`: the 3D style, made with three.js (`scene.js`, `render.js`).
- `narrator.py`, `talk.py`: storyteller voice (Kokoro) with a time for every word. `sound.py`, `synth.py`: quiet effects, no music. `make.sh`: sound, encode, loudness.

Steps for one story:
1. `python <name>/voice.py <work>` from a folder that holds `model/` (kokoro-onnx v1.0 files) and `asr/` (sherpa-onnx zipformer gigaspeech). Copy `<work>/timing.js` into `<name>/`.
2. `node render.js <name> <frames>`, or `node bee/render.js <three package> bee/timing.js <frames>`.
3. `bash make.sh <name> fire|birds|none|bee <work> <frames> out.mp4`.

House rules: prophets, their families, companions and angels are never drawn or voiced; no recitation recordings (copyright claims) and no AI recitation; every source is shown on screen.
Quran text: Tanzil Uthmani. Fonts: Patrick Hand, EB Garamond, Amiri Quran, Poppins (SIL Open Font Licence).

## Quran facts (dots of light, no narrator)
`count.py` makes the counts (`data.json`) from the Quranic Arabic Corpus and Tanzil text, saved in `q/`. Then `node studio/quranfacts/render.js <frames dir>`, `python studio/quranfacts/sound.py <out.wav>`, and join the two with ffmpeg at 30 fps.

## The camel (3D)
`camel/model.js` sculpts the camel (bones, muscles, hump, skin), `camel/scene.js` is the film. `bash studio/camel/render.sh <three package dir> <frames dir>`, then `make.sh camel desert <work dir> <frames dir> <out.mp4>`.

`prophets/` is a second film in the dots of light style: `FILM=prophets node studio/quranfacts/render.js <frames dir>`, then `python studio/prophets/sound.py <out.wav>`. Shared sounds are in `lightsound.py`.

`ant/` is an inked cartoon with word by word captions, in English and Arabic (one Supertonic 3 voice): `tell.py ant` records and checks `lines.py` and writes `data.json`, `FILM=ant node studio/quranfacts/render.js <frames dir>` draws it, `ant/sound.py` makes the effects.

`elephant/` is the same cartoon style in Hindi/Urdu with Roman Urdu captions. Shared parts: `ink.js` (drawing and captions), `inksound.py` (effects), `tell.py` (one narrator for English, Arabic and Hindi/Urdu; each film's script is its `lines.py`).

`ring/` (Ayatul Kursi) is the dots of light style with the `tell.py` narrator. It uses the shared kit `light.js`: `tell.py ring`, `FILM=ring node studio/quranfacts/render.js <frames dir>`, `python studio/ring/sound.py <narration.wav> <mix.wav>`.

`zikr/` is the same light style in Urdu, made with the same steps as `ring/`. Avoid Urdu words that start with "z" in `lines.py`: the narrator says them as "j".

`journey/` is the sketch style: cream paper, numbered steps, drawings that draw themselves (`sketch.js`; a film starts with `// kit: sketch`). Its `lines.py` sets `VOICE` and `PACE` for a slower narrator. Steps are the same as for `elephant/`. Font: Noto Serif (SIL Open Font Licence).

`ocean/` uses the `light` kit. `heavy.py` checks how "Allah" is said: `tell.py` records many takes of those lines and keeps the one closest to Arabic reciters.

`yusuf/` uses `ridge.js`: a 3D land drawn only with white lines, which can fold (`// kit: ridge`). Its narrator is a Kokoro voice named in `lines.py`; words in `{..}` are exact phonemes, used for Arabic names. Font: Space Mono (SIL Open Font Licence).

`fly/` and `cave/` are parchment stories like `birds/` (moods `fly` and `cave`; `women/`, `lunch/`, `jinn/` and `crow/` are others, each with a mood of the same name in `sound.py`). `node cover.js <name> <out.jpg>` makes the still cover for the page grid; each `film.js` has its own `COVER`.
