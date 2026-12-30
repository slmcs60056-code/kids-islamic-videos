"""Storyteller voice (Kokoro) and listening checks (sherpa zipformer). Needs model/ and asr/ in the current folder."""
import glob, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import sherpa_onnx, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from heavy import score as heavy
SR = 24000
k = Kokoro('model/kokoro-v1.0.onnx', 'model/voices-v1.0.bin')
d = glob.glob('asr/*/')[0]; q = lambda n: sorted(glob.glob(d+n+'*.onnx'), key=lambda f: 'int8' in f)[0]
R = sherpa_onnx.OfflineRecognizer.from_transducer(q('encoder'), q('decoder'), q('joiner'), d+'tokens.txt', num_threads=1)
def hear(x):
    s = R.create_stream(); x = np.concatenate([np.zeros(4000), np.interp(np.arange(0, len(x), 1.5), np.arange(len(x)), x), np.zeros(4000)])
    s.accept_waveform(16000, x.astype('f4')); R.decode_stream(s); return s.result
def blend(**w): return sum(k.get_voice_style(n)*g for n, g in w.items())
ALLAH = ("ɑlˈɑː", "ʌlˈɑː", "ɑlːˈɑː", "ʌlˈɑːh", "əlˈɑː")   # heavy, Arabic sound first (compared with reciters)
def say(s, sp, voice, lang, allah):
    ph = k.tokenizer.phonemize(s, lang).replace("ˈælə", allah).replace("ˈalə", allah)
    if "Allah" in s: assert allah in ph, ph
    a, _ = k.create(ph, voice=voice, speed=sp, lang=lang, is_phonemes=True)
    i = np.where(abs(a) > .02*abs(a).max())[0]; a = a[max(0, i[0]-600):i[-1]+2600]
    a = a/np.sqrt((a[abs(a) > .02*abs(a).max()]**2).mean())*.08
    a[:240] *= np.linspace(0, 1, 240); a[-1800:] *= np.linspace(1, 0, 1800); return a
def clear(a, need):
    """in how many of 6 listening conditions is every 'Allah' recognised"""
    g = np.random.default_rng(1); hits = 0
    for lead in (1200, 6000):
        x = np.concatenate([np.zeros(lead), a, np.zeros(2400)]); n = np.convolve(g.standard_normal(len(x)), np.hanning(24)/12, 'same')
        for lv in (0, .005, .01): hits += hear(x+n/n.std()*lv).text.lower().count("allah") >= need
    return hits
def speak(s, sp, db, voice, lang, deeper):
    if "Allah" not in s: return say(s, sp, voice, lang, ALLAH[0])
    best = None                                                   # several takes: clear to a listener, and closest to how reciters say it
    for al in ALLAH:
        for f in (1., .96, .92):
            a = say(s, sp*f, voice, lang, al); g = max(near(a)) if s.count("Allah") == len(near(a)) else 99
            if best and g >= best[0]: continue
            h = clear(a, s.count("Allah"))
            if h >= 5 or not best: best = (g if h >= 5 else 98, h, al, a)
    print("  Allah: distance from reciters", round(best[0], 1), "clear in", best[1], "of 6", best[2]); return best[3]
def near(a):
    """distance of every "Allah" from the reciters (heavy.py), found by listening"""
    r = hear(a); W = []; a = a.astype(float)
    for tok, t in zip(r.tokens, r.timestamps):
        if tok[0] in ' \u2581' or not W: W.append([tok.strip(' \u2581').lower(), max(0, t-.25)])
        else: W[-1][0] += tok.lower()
    e = [w[1] for w in W[1:]]+[len(a)/SR]
    return [min(heavy(a[int(max(0, t+d)*SR):int((max(b, t+.4)+.12)*SR)], SR)[0] for d in (-.12, -.05, 0)) for (w, t), b in zip(W, e) if 'allah' in w] or [99]
