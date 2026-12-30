"""python sound.py narration48.wav timing.js pops.json|- out.wav mood     Voice with quiet sound effects. No music.
mood: fire | birds | none | bee | desert | fly | cave | women | lunch | jinn | crow"""
import json, os, re, sys
js = open(sys.argv[2]).read(); get = lambda k: json.loads(re.search(rf"const {k}=(.*);", js)[1])
END = get("END"); os.environ["FILM_SECONDS"] = str(round(END*30)/30); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from synth import *
import synth, soundfile as sf
CARDS, mood = get("CARDS"), sys.argv[5]; at = {c["name"]: c["start"] for c in CARDS}; nx = {c["name"]: (CARDS[i+1]["start"] if i+1 < len(CARDS) else END) for i, c in enumerate(CARDS)}
n = lambda w: re.sub('[^a-z]', '', w.lower())
def say(card, w, k=0): return [q[1] for l in next(c for c in CARDS if c["name"] == card)["lines"] for ch in l["chunks"] for q in ch if n(q[0]) == w][k]
def popp(f): t = tt(.09); return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*42)*np.minimum(1, t/.003)
def tap(): t = tt(.03); return band(len(t), 1800, 6500)*np.exp(-t*190)
def thud(): t = tt(.35); return np.sin(2*np.pi*(80*t+3*(1-np.exp(-t*40))))*np.exp(-t*14)+.35*band(len(t), 300, 3000)*np.exp(-t*60)
def drop(): t = tt(.09); f = rng.uniform(500, 1200); return np.sin(2*np.pi*(f*t+f*4*t*t))*np.sin(np.pi*t/t[-1])*np.exp(-t*14)
def bed(a, b, x, g, up=.4, pan=0): i = int(a*SR); m = min(len(x), int((b-a)*SR), N-i); e = np.minimum(1, np.minimum(np.arange(m), np.arange(m)[::-1])/(up*SR)); fx[i:i+m, 0] += x[:m]*e*g*(1-pan); fx[i:i+m, 1] += x[:m]*e*g*(1+pan)
def fire(a, b, g=.03):
    m = int((b-a)*SR); bed(a, b, band(m, 60, 420)*(1+.35*np.sin(2*np.pi*.7*np.arange(m)/SR)), g)
    for t in np.sort(rng.uniform(a, b, int((b-a)*11))): add(fx, t, tap(), g*rng.uniform(.4, 2.2), rng.uniform(-.6, .6))
def buzz(a, b, g=.03, f0=225):
    m = int((b-a)*SR); t = np.arange(m)/SR; f = f0*(1+.03*np.sin(2*np.pi*1.3*t)+.015*np.sin(2*np.pi*4.1*t)); p = 2*np.pi*np.cumsum(f)/SR; bed(a, b, sum(np.sin(h*p+h)/h**1.3 for h in range(1, 9))*(.8+.2*np.sin(2*np.pi*2.2*t)), g)
for c in CARDS[:-1]:
    if c["start"] > 0: swoosh(c["start"]-.1, .45, 500, 3500, .022, .3, -.3)
    for i, ch in enumerate(re.sub(r"\{\w:|\}|\n", "", "" if c["name"] == "ask" else c["title"])):
        if ch != ' ' and i % 2 == 0: add(fx, c["start"]+.12+i/34, tap(), .016*rng.uniform(.6, 1), .1)
if sys.argv[3] != '-':
    last = -9
    for j, t in enumerate(json.load(open(sys.argv[3]))):
        if 0 < t < END and t-last > .1: add(fx, t-.02, popp(380+40*(j % 4)), .055, .2*(-1)**j); last = t
    swoosh(at["send"]+.5, 2.1, 700, 3000, .02, -.5, .5); add(fx, at["last"]+1.2, bell(81, 2.5), .045)
if mood == 'fire':
    fire(0, nx["hook"], .03); fire(at["burn"], nx["words"], .026); fire(at["ayah"], at["ayah"]+1.5, .02); fire(at["obey"], say("obey", "obeyed"), .026); fire(at["us"], nx["us"], .012); add(fx, say("burn", "burn"), thud(), .32)
    for i, m in enumerate((76, 81, 88)): add(fx, say("obey", "obeyed")+.1+i*.13, bell(m, 2.2), .035)
if mood == 'birds':
    for k in ("hook", "out", "hadith", "notice", "part", "mean", "fly", "send", "last"): flock(at[k]+.2, nx[k]-.2, 1, max(2, int((nx[k]-at[k])*1.1)), .022)
    for t in (at["out"]+.5, say("notice", "not"), at["part"]+.2, say("out", "comes")-.4):
        for j in range(9): add(fx, t+j*.11, flap(), .035, -.4+j*.1)
if mood == 'bee':
    ln = say("flower", "lands"); flock(.2, END-2, 0, int(END*.35), .009)
    buzz(at["flower"], ln+.5, .05); buzz(at["fly"], nx["fly"], .042); buzz(at["comb"], nx["comb"], .014, 190); buzz(say("fan", "beat")-.2, say("fan", "thick"), .05, 240); buzz(at["spoon"], nx["spoon"], .016); buzz(at["quran"], at["quran"]+3, .026)
    for t in (say("hook", "stomachs"), say("hook", "not"), say("flower", "water"), say("tank", "honey"), say("tank", "valve"), say("tank", "own"), say("enzyme", "enzymes"), say("enzyme", "sugar"), say("comb", "six"), say("fan", "beat"), say("spoon", "twelfth")): add(fx, t-.05, popp(420), .06)
    for a, b in ((say("flower", "sips"), nx["flower"]), (at["tank"]+1, say("tank", "valve")), (at["enzyme"], nx["enzyme"])):
        for t in np.arange(a, b, .16): add(fx, t+rng.uniform(0, .1), drop(), .03*rng.uniform(.4, 1), rng.uniform(-.4, .4))
    add(fx, say("comb", "drop")+.1, drop(), .12); add(fx, say("spoon", "twelfth"), drop(), .14); add(fx, say("spoon", "twelfth")+.05, bell(93, 1.2), .03)
    for i, m in enumerate((76, 81, 88)): add(fx, say("fan", "honey")+i*.12, bell(m, 2.2), .04)
if mood == 'desert':
    def wind(a, b, g):                                            # soft gusts
        m = int((b-a)*SR); t = np.arange(m)/SR; bed(a, b, band(m, 180, 700)*(.6+.4*np.sin(2*np.pi*.23*t+1))+.35*band(m, 900, 2600)*(.5+.5*np.sin(2*np.pi*.31*t)), g, .8)
    def snap(): t = tt(.12); return np.sin(2*np.pi*(150*t+2*(1-np.exp(-t*60))))*np.exp(-t*34)+.4*band(len(t), 900, 5000)*np.exp(-t*90)
    def step(): t = tt(.22); return band(len(t), 250, 2600)*np.minimum(1, t/.02)*np.exp(-t*16)
    def gulp(): t = tt(.16); return np.sin(2*np.pi*(210*t+900*t*t))*np.sin(np.pi*t/t[-1])
    wind(0, END, .016); wind(at["eyes"], say("eyes", "third"), .06); wind(at["quran"], END, .012)
    for i, t in enumerate(np.linspace(.15, 2.5, 22)): add(fx, t, snap(), .1*rng.uniform(.6, 1), .5-i/22)
    swoosh(.1, 2.4, 300, 2200, .025, .6, -.6); swoosh(say("feet", "soft"), 1.5, 150, 900, .06, 0, 0); add(fx, say("feet", "sink"), thud(), .22); swoosh(say("feet", "so")-.1, .6, 300, 2500, .035, 0, 0)
    for k in (0, .12): add(fx, say("feet", "wide")+k, popp(300), .09); add(fx, say("feet", "wide")+k, thud(), .16)
    for i in range(8): add(fx, say("feet", "now")+.1+i*.36, step(), .035, .2*(-1)**i)
    for t in (say("hump", "hump"), say("hump", "fat")): swoosh(t-.1, .7, 200, 1400, .045, 0, 0); add(fx, t+.35, popp(230), .1)
    for t in (say("hump", "it", 1), say("hump", "fuel"), say("eyes", "rows"), say("eyes", "lashes"), say("eyes", "third"), say("nose", "fold"), say("nose", "catch"), say("drink", "hundred")-.4, say("blood", "oval"), say("blood", "twice")): add(fx, t-.05, popp(420), .06)
    for t in (say("eyes", "third"), say("eyes", "wipes")+.2): swoosh(t, .7, 1200, 5200, .04, -.4, .4)
    add(fx, say("eyes", "shut"), thud(), .22)
    for i in range(3): swoosh(say("nose", "breathes")-.4+i*1.0, .8, 500, 2400, .05, 0, -.5)
    for t in np.arange(say("nose", "catch")-.2, nx["nose"], .13): add(fx, t+rng.uniform(0, .08), drop(), .035*rng.uniform(.4, 1), rng.uniform(-.4, .4))
    for t in np.arange(at["drink"]+.3, nx["blood"]-.4, .5): add(fx, t, gulp(), .05 if t < nx["drink"] else .022); add(fx, t+.2, drop(), .05 if t < nx["drink"] else .02, -.3)
    for i in range(7): add(fx, say("blood", "burst")+.08+i*.07, popp(260+60*i), .1, -.4+i*.13)
    swoosh(say("reveal", "camel")-.95, 1.3, 400, 3800, .05, .6, -.6)
    for i, m in enumerate((69, 76, 81, 88)): add(fx, say("reveal", "allah")+.05+i*.12, bell(m, 2.6), .035)
    for i in range(int((END-at["quran"]-.5)/.42)): add(fx, at["quran"]+.2+i*.42, step(), .02, .3*(-1)**i)
if mood == 'fly':                                                 # soft buzzing whenever the fly is on the wing
    buzz(say("hook", "fly")-.8, say("hook", "toy")-.1, .03, 205); buzz(say("hook", "real")-.3, nx["hook"], .02, 205); buzz(say("mars", "challenge")-.1, nx["mars"], .024, 205); buzz(say("inside", "wings")-.1, nx["inside"], .03, 205)
    buzz(say("steal", "takes")-1.7, nx["steal"], .02, 205); buzz(say("sugar", "gone")-.1, nx["sugar"], .034, 215); buzz(at["us"], say("us", "ask")-.1, .008, 205); buzz(at["last"]+.2, at["last"]+2.4, .016, 205)
    add(fx, say("hook", "toy")+.2, thud(), .2); add(fx, say("steal", "back"), thud(), .3); add(fx, say("sugar", "chew"), tap(), .12)
    for t in np.arange(say("sugar", "drips"), say("sugar", "drinks")+.8, .17): add(fx, t+rng.uniform(0, .08), drop(), .05*rng.uniform(.4, 1), rng.uniform(-.3, .3))
    for k in ("asks", "asked"): add(fx, say("weak", k), thud(), .2)
    for i, m in enumerate((69, 76, 81, 88)): add(fx, say("us", "allah")+.05+i*.12, bell(m, 2.6), .03)
if mood == 'cave':                                                # night air in the cave, slow drops, a sleeping dog
    def air(a, b, g): m = int((b-a)*SR); t = np.arange(m)/SR; bed(a, b, band(m, 90, 420)*(.7+.3*np.sin(2*np.pi*.17*t)), g, .8)
    air(0, nx["wake"], .022); air(at["both"], END, .016)
    for t in np.arange(1, nx["wake"], 1.9): add(fx, t+rng.uniform(0, .8), drop(), .05*rng.uniform(.4, 1), rng.uniform(-.6, .6))
    add(fx, say("hook", "nine"), thud(), .3); add(fx, say("hook", "nine", 1), bell(76, 2), .03)
    for i in range(9): add(fx, say("who", "left")+i*.28, tap(), .05, -.4+i*.09)
    flock(at["sun"]+.2, nx["sun"], 0, 5, .02)
    for a, b in ((say("sleep", "centuries")-.6, say("sleep", "centuries")+.7), (say("nine", "count"), say("nine", "sun")+.4), (say("nine", "count", 1), say("nine", "moon")+.5)):
        for t in np.arange(a, b, .09): add(fx, t, tick(1300), .035)
    for i, m in enumerate((76, 81, 88)): add(fx, say("nine", "nine")+.05+i*.13, bell(m, 2.4), .035)
    for i, m in enumerate((69, 76, 81)): add(fx, say("us", "care")+.05+i*.13, bell(m, 2.6), .03)
if mood == 'women':                                               # evening air, a broom, a rocking cradle, soft bells
    def air(a, b, g): m = int((b-a)*SR); t = np.arange(m)/SR; bed(a, b, band(m, 120, 520)*(.7+.3*np.sin(2*np.pi*.17*t)), g, .8)
    def hush(): t = tt(.42); return band(len(t), 1500, 6500)*np.sin(np.pi*t/t[-1])**2
    air(0, nx["before"], .02); air(at["heard"], nx["heard"], .014); air(say("sweep", "grave")-.6, nx["sweep"], .02); add(fx, say("before", "buried")+.2, thud(), .3)
    if 'ask' in at: add(fx, .05, thud(), .22); swoosh(say('ask', 'explain')-.25, .7, 400, 3800, .05, .4, -.6); add(fx, say('ask', 'explain'), bell(81, 2), .03)
    for i in range(12): add(fx, say("hook", "knee")+i*.13, tick(700+60*i), .03, -.4+i*.06)
    for i, t in enumerate(np.arange(at["sweep"]+.3, say("sweep", "gone")-.3, .785)): add(fx, t, hush(), .05, .3*(-1)**i)
    for t in (say("fatimah", "walked")-.4,): swoosh(t, 1.1, 200, 1300, .035, -.6, -.2)
    for i, t in enumerate(np.arange(say("cry", "baby"), nx["cry"]-.6, .35)): add(fx, t, tick(300 if i % 2 else 360), .04, .5)
    for i in range(3): add(fx, say("mother", "mother", i), bell(76+[0, 2, 4][i], 2), .035)
    add(fx, say("mother", "father"), bell(72, 2), .03)
    for k, w in (("hook", "climb"), ("heard", "allah"), ("heard", "quran"), ("fatimah", "seat"), ("sweep", "prayed"), ("best", "women"), ("us", "daughter")):
        for i, m in enumerate((69, 76, 81)): add(fx, say(k, w)+.05+i*.13, bell(m, 2.4), .026)
    flock(at["best"]+.2, nx["best"], 0, 5, .018)
if mood in ('lunch', 'jinn', 'crow'):
    def air(a, b, g, lo=110, hi=480): m = int((b-a)*SR); t = np.arange(m)/SR; bed(a, b, band(m, lo, hi)*(.7+.3*np.sin(2*np.pi*.19*t)), g, .8)
    def chord(t, g=.028, ms=(69, 76, 81)):
        for i, m in enumerate(ms): add(fx, t+.05+i*.13, bell(m, 2.4), g)
    def caw(f=1.): t = tt(.3); p = 2*np.pi*np.cumsum(f*(470+90*np.sin(np.pi*t/.3)))/SR; return (np.sign(np.sin(p))*.5+np.sin(2*p))*(.6+.4*np.sin(2*np.pi*68*t))*np.sin(np.pi*t/.3)**.6
    def clack(): t = tt(.07); return np.sin(2*np.pi*rng.uniform(900, 1700)*t)*np.exp(-t*70)
    add(fx, .05, thud(), .2)
if mood == 'lunch':
    air(at['town'], nx['donkey'], .022)
    for a, b in ((.25, say('ask', 'hundred')+.3), (say('sleep', 'died')+.3, say('sleep', 'back')-.4)):
        for i, t in enumerate(np.arange(a, b, .11)): add(fx, t, tick(1100 if i % 2 else 1450), .035)
    chord(say('sleep', 'back')); add(fx, say('howlong', 'hundred')-.3, thud(), .3); chord(say('food', 'not')); add(fx, say('donkey', 'bones'), thud(), .28)
    for i in range(16): add(fx, say('donkey', 'bones')-.2+i*.05, clack(), .03, rng.uniform(-.5, .5))
    r = say('ayah', 'raise')
    for i in range(20): add(fx, r-.2+i*.085, clack(), .035, rng.uniform(-.6, .6))
    for i, t in enumerate(np.arange(at['same'], nx['same']-.3, .5)): add(fx, t, tick(900 if i % 2 else 1200), .03)
    chord(say('know', 'allah')); chord(say('us', 'back', 1), ms=(72, 76, 79, 84))
if mood == 'jinn':
    for a, b, g in ((say('ask', 'jinn')-.3, nx['ask'], .03), (say('both', 'jinn'), nx['both'], .026), (at['story'], nx['answer'], .018)): air(a, b, g, 200, 900)
    for i in range(31): add(fx, .25+i*(say('ask', 'thirty')-.05)/31, popp(300+16*i), .03, -.5+i/31); add(fx, say('surah', 'keeps')-.5+i*.075, popp(300+16*i), .028, -.5+i/31)
    chord(say('ask', 'better')); add(fx, say('both', 'both'), thud(), .22); chord(say('answer', 'lord')); chord(say('answer', 'praise'), ms=(72, 76, 79, 84)); chord(say('why', 'forget'))
if mood == 'crow':
    for t in (.12, .55, say('ayah', 'crow')-.7, say('ayah', 'crow')-.25, say('sci', 'crows')-.1, say('sci', 'gather')+.4, say('sci', 'gather')+.95, at['last']+.7): add(fx, t, caw(rng.uniform(.9, 1.12)), .03, rng.uniform(-.4, .4))
    for a, b in ((.4, say('ask', 'quran')-.3), (say('ayah', 'digging'), nx['ayah']-.8)):
        for t in np.arange(a, b, .31): add(fx, t, flap(), .055, .2)
    fire(say('envy', 'envy'), nx['envy'], .03); air(at['dark'], nx['dark'], .03); add(fx, say('dark', 'killed'), thud(), .34); chord(say('calm', 'not')); add(fx, say('two', 'accepted'), bell(81, 2.2), .035)
    m = int((nx['regret']-at['regret'])*SR); bed(at['regret'], nx['regret'], band(m, 1200, 6000), .012, .6); add(fx, say('regret', 'regret'), thud(), .24)
    for i in range(9): add(fx, say('sci', 'gather')-.4+i*.13, flap(), .035, -.4+i*.1)
    chord(say('do', 'allah'), ms=(72, 76, 79, 84)); flock(at['do'], nx['do'], 0, 4, .016)
v = sf.read(sys.argv[1])[0]; v = v[:N] if len(v) >= N else np.pad(v, (0, N-len(v)))
AY = get("AYAH"); gate = np.ones(N)                               # quieter effects while the verse is read
spans = [(a, b) for a, b, *_ in AY] or ([(say("quran", "from")-.3, say("quran", "people")+.8)] if "quran" in at and mood == 'bee' else [(say("quran", "do")-.2, nx["quran"]-1.2)] if mood == 'desert' else [])
for a, b in spans: gate *= np.interp(T, [a-.6, a-.1, b+.1, b+.6], [1, .0, .0, 1])
fxg = reverb(fx, .7, .1)*gate[:, None]
on = v[np.abs(v) > .02*np.abs(v).max()]; v = v*10**(-17/20)/np.sqrt((on**2).mean()); x = v[:, None]+fxg; x = x*1.3
x = np.where(np.abs(x) > .7, np.sign(x)*(.7+.22*np.tanh((np.abs(x)-.7)/.22)), x); assert np.isfinite(x).all(); sf.write(sys.argv[4], x, SR)
m = np.abs(v) > .02; print("peak", round(np.abs(x).max(), 2), "effects vs voice dB", round(20*np.log10(np.sqrt((fxg**2).mean())/np.sqrt((v[m]**2).mean())), 1))
