"""Storyteller voice (Kokoro) and listening checks (sherpa zipformer). Needs model/ and asr/ in the current folder."""
import glob, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import sherpa_onnx
SR = 24000
k = Kokoro('model/kokoro-v1.0.onnx', 'model/voices-v1.0.bin')
d = glob.glob('asr/*/')[0]; q = lambda n: sorted(glob.glob(d+n+'*.onnx'), key=lambda f: 'int8' in f)[0]
R = sherpa_onnx.OfflineRecognizer.from_transducer(q('encoder'), q('decoder'), q('joiner'), d+'tokens.txt', num_threads=1)
def hear(x):
    s = R.create_stream(); x = np.concatenate([np.zeros(4000), np.interp(np.arange(0, len(x), 1.5), np.arange(len(x)), x), np.zeros(4000)])
    s.accept_waveform(16000, x.astype('f4')); R.decode_stream(s); return s.result
def blend(**w): return sum(k.get_voice_style(n)*g for n, g in w.items())
ALLAH = ("əlˈɑː", "ʌlˈɑːh", "ɑlˈɑː", "ˌælˈɑːh", "ɐlˈɑːh", "əlˈɑːh", "ælˈɑː", "ʌlˈɑː")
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
    best = (-1,)
    for al in ALLAH:
        a = say(s, sp, voice, lang, al); h = clear(a, s.count("Allah"))
        if h > best[0]: best = (h, al, a)
        if h == 6: break
    print("  Allah clear in", best[0], "of 6", best[1]); return best[2]
