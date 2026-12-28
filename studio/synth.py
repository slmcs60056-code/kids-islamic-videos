"""Instruments, effects and mixing shared by episode scores. Set FILM_SECONDS before importing."""
import os, subprocess, wave
import numpy as np
K = 1.0
SR, D = 48000, float(os.environ['FILM_SECONDS'])
N = int(SR*D); T = np.arange(N)/SR; rng = np.random.default_rng(7)

def env(*p): return np.interp(T/K, *zip(*p))
def tt(d): return np.arange(int(d*SR))/SR
def add(buf, t, x, g=1., pan=0.):
    i = int(t*K*SR)
    if i < 0 or i >= N: return
    x = x[:N-i]; a = (pan+1)*np.pi/4
    buf[i:i+len(x), 0] += x*g*np.cos(a)*1.414; buf[i:i+len(x), 1] += x*g*np.sin(a)*1.414
def band(n, lo, hi):
    f = np.fft.rfftfreq(n, 1/SR)
    x = np.fft.irfft(np.fft.rfft(rng.normal(size=n))*np.exp(-(f/hi)**2)*(1-np.exp(-(f/lo)**2)), n)
    return x/np.sqrt((x**2).mean())
def reverb(x, secs, wet):
    n = int(secs*SR); m = 1 << (N+n).bit_length(); out = np.empty_like(x)
    for c in (0, 1):
        ir = band(n, 150, 5000)*np.exp(-6.9*np.arange(n)/n); ir /= np.sqrt((ir**2).sum())
        out[:, c] = np.fft.irfft(np.fft.rfft(x[:, c], m)*np.fft.rfft(ir, m), m)[:N]
    return x+wet*out
def smooth(x, k, _="same"):
    m = 1 << (len(x)+len(k)).bit_length(); y = np.fft.irfft(np.fft.rfft(x.astype(float), m)*np.fft.rfft(k, m), m)
    return y[len(k)//2:len(k)//2+len(x)]
hz = lambda m: 440*2**((m-69)/12)

def pluck(m, d=2.4, bright=.5):
    """Oud-like plucked string (Karplus-Strong, one period at a time)."""
    p = int(SR/hz(m)); b = rng.uniform(-1, 1, p)
    for _ in range(int(6-5*bright)): b = (b+np.roll(b, 1))/2
    b -= np.roll(b, p//5); b -= b.mean(); out = []
    for _ in range(int(d*SR/p)+1): out.append(b); b = .997*(.5*b+.5*np.roll(b, 1))
    x = np.concatenate(out)[:int(d*SR)]; x = x/np.abs(x).max()
    x[:96] *= np.linspace(0, 1, 96); x[-4800:] *= np.linspace(1, 0, 4800); return x
def drum(low=True):
    """Frame drum: deep centre stroke or light rim stroke."""
    t = tt(.7 if low else .25)
    if low: return np.sin(2*np.pi*(74*t+1.6*(1-np.exp(-t*30))))*np.exp(-t*7)+.18*band(len(t), 200, 1800)*np.exp(-t*45)
    return .35*band(len(t), 900, 5000)*np.exp(-t*38)+.35*np.sin(2*np.pi*310*t)*np.exp(-t*30)
def pad(notes, a, b, up, down):
    t = tt(b-a+down); x = np.zeros((len(t), 2))
    for m in notes:
        for c in (0, 1):
            for det in (-.05, .04):
                f = hz(m+det*(1 if c else -1)); ph = rng.uniform(0, 6.28)
                for h, g in ((1, 1), (2, .32), (3, .13), (4, .05)):
                    x[:, c] += g*np.sin(2*np.pi*f*h*t+ph*h+.6*np.sin(2*np.pi*.19*t+ph))
    e = np.minimum(1, t/up)*np.clip((t[-1]-t)/down, 0, 1); e = e*e*(3-2*e)
    return x*e[:, None]/(len(notes)*2)
def bell(m, d=2.5):
    t = tt(d); return sum(g*np.sin(2*np.pi*hz(m)*r*t)*np.exp(-t*k) for r, g, k in ((1, 1, 2), (2.0, .4, 3), (3.01, .2, 5)))*np.minimum(1, t/.004)

mus = np.zeros((N, 2)); fx = np.zeros((N, 2))
def P(notes, a, b, g, up=1., down=1.):
    x = pad(notes, a*K, b*K, up*K, down*K); i = int(a*K*SR); x = x[:N-i]; mus[i:i+len(x)] += x*g
def line(t0, seq, g=.3, oct=0):
    for k, (dt, m) in enumerate(seq): add(mus, t0+dt, pluck(m+oct), g*rng.uniform(.85, 1.1), .25*np.sin(k*1.7))
def swoosh(t, d, lo, hi, g, a=-.7, b=.7):
    t *= K; d *= K; n = int(d*SR); q = np.linspace(0, 1, n); x = band(n, lo, hi)*np.sin(np.pi*q**.7)**2; i = int(t*SR); x = x[:N-i]; th = (np.linspace(a, b, n)[:len(x)]+1)*np.pi/4
    fx[i:i+len(x), 0] += g*x*np.cos(th); fx[i:i+len(x), 1] += g*x*np.sin(th)
def tick(f): t = tt(.03); return np.sin(2*np.pi*f*t)*np.exp(-t*220)+.3*band(len(t), 2000, 8000)*np.exp(-t*260)
def flap(): t = tt(.13); return band(len(t), 200, 1400)*np.sin(np.pi*t/.13)**2
def chirp(): 
    d = rng.uniform(.06, .13); t = tt(d); f0 = rng.uniform(2300, 3600); return np.sin(2*np.pi*(f0*t+rng.uniform(-3500, 5000)*t*t))*np.sin(np.pi*t/d)**2
def flock(a, b, n, m, g):
    for _ in range(n):
        t = rng.uniform(a, b); p = rng.uniform(-.9, .9); r = rng.uniform(.11, .16); v = rng.uniform(.3, 1)
        for j in range(rng.integers(3, 7)): add(fx, t+j*r, flap(), g*v, p)
    for _ in range(m):
        t = rng.uniform(a, b); p = rng.uniform(-.9, .9); v = rng.uniform(.2, 1)
        for j in range(rng.integers(1, 5)): add(fx, t+j*.14, chirp(), g*.55*v, p)
