"""Effects for the inked cartoons, made from scratch: no music, and nothing at all under the verses.
A film's sound.py sets FILM to its folder, imports this, adds its effects and calls save()."""
import sys,os,json,re
H=os.environ['FILM'];os.environ["FILM_SECONDS"]=str(json.load(open(H+'/data.json'))['end']);sys.path.insert(0,H+'/..')
from synth import *
import soundfile as sf
D=json.load(open(H+'/data.json'))
n=lambda w:re.sub('[^a-z]','',w.lower())
K={}
for l in D['lines']: K.setdefault(l['k'],[l['s']-.22,0]);K[l['k']][1]=l['e']
O=list(K)
for i,k in enumerate(O): K[k][1]=K[O[i+1]][0] if i+1<len(O) else D['end']
K['hook'][0]=0;a=lambda k:K[k][0];z=lambda k:K[k][1]
def w(k,x,o=0): return [q[1] for l in D['lines'] if l['k']==k and not l['ar'] for q in l['w'] if n(q[0])==x][o]
def popp(f=420): t=tt(.09);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*42)*np.minimum(1,t/.003)
def tap(): t=tt(.03);return band(len(t),1800,6500)*np.exp(-t*190)
def thud(f=70,d=.4): t=tt(d);return np.sin(2*np.pi*(f*t+3*(1-np.exp(-t*40))))*np.exp(-t*11)+.3*band(len(t),200,2200)*np.exp(-t*50)
def hoof(): t=tt(.12);return np.sin(2*np.pi*(115*t+2*(1-np.exp(-t*70))))*np.exp(-t*42)+.4*band(len(t),500,2600)*np.exp(-t*80)
def knock(): t=tt(.08);return np.sin(2*np.pi*310*t)*np.exp(-t*70)+.4*band(len(t),900,3500)*np.exp(-t*120)
def call(): t=tt(.26);return np.sin(2*np.pi*(980*t+900*t*t)+2*np.sin(2*np.pi*38*t))*np.sin(np.pi*t/t[-1])**2
def bed(s,e,x,g,up=.5):
    i=int(s*SR);m=min(len(x),int((e-s)*SR),N-i);v=np.minimum(1,np.minimum(np.arange(m),np.arange(m)[::-1])/(up*SR));fx[i:i+m]+=(x[:m]*v*g)[:,None]
def wind(s,e,g): m=int((e-s)*SR);t=np.arange(m)/SR;bed(s,e,band(m,180,800)*(.65+.35*np.sin(2*np.pi*.19*t))+.25*band(m,900,2600)*(.5+.5*np.sin(2*np.pi*.27*t)),g)
def feet(s,e,g,r=26):
    for t in np.sort(rng.uniform(s,e,int((e-s)*r))): add(fx,t,tap(),g*rng.uniform(.3,1),rng.uniform(-.7,.7))
def crickets(s,e,g):
    for t in np.arange(s+.3,e-.6,.85):
        for j in range(4): q=tt(.045);add(fx,t+j*.062+rng.uniform(0,.01),np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/q[-1]),g,.6*(-1)**int(t))
def march(s,e,g,r=9):
    for t in np.sort(rng.uniform(s,e,int((e-s)*r))): add(fx,t,hoof(),g*rng.uniform(.4,1),rng.uniform(-.7,.7))
def chime(t,ns=(76,81,88),g=.034):
    for i,m in enumerate(ns): add(fx,t+i*.12,bell(m,2.4),g)
def save():
    gate=np.ones(N)
    for l in D['lines']:
        if l['ar'] and l['k']!='surah': gate*=np.interp(T,[l['s']-.5,l['s']-.12,l['e']+.1,l['e']+.5],[1,0,0,1])
    v,r=sf.read(sys.argv[1]);v=np.interp(np.arange(int(len(v)*SR/r))*r/SR,np.arange(len(v)),v) if r!=SR else v;v=v[:N] if len(v)>=N else np.pad(v,(0,N-len(v)))
    g=reverb(fx,.7,.1)*gate[:,None];on=v[abs(v)>.02*abs(v).max()];v=v*10**(-17/20)/np.sqrt((on**2).mean());x=1.3*(v[:,None]+g);x=np.where(abs(x)>.7,np.sign(x)*(.7+.2*np.tanh((abs(x)-.7)/.2)),x);assert np.isfinite(x).all();sf.write(sys.argv[2],x,SR)
    print('peak',round(abs(x).max(),2),'effects under voice dB',round(20*np.log10(np.sqrt((g**2).mean())/np.sqrt((v[abs(v)>.02]**2).mean())),1))
