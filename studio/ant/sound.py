"""python sound.py narration.wav out.wav    Voice with quiet effects made from scratch. No music, and nothing at all under the verses."""
import sys,os,json,re
H=os.path.dirname(os.path.abspath(__file__));os.environ["FILM_SECONDS"]=str(json.load(open(H+'/data.json'))['end']);sys.path.insert(0,H+'/..')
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
wind(0,a('verse')-.05,.014);wind(a('mean1'),a('dua')-.05,.013);wind(a('nest'),D['end'],.011)
for k in O[1:]: swoosh(a(k)-.12,.42,500,3400,.026,.4,-.4)
TITLE={k:18 for k in O if k not in('verse','dua','send')}
for k in TITLE:
    for i in range(0,18,2): add(fx,a(k)+.17+i/34,tap(),.018*rng.uniform(.6,1),.1)
feet(a('surah'),z('surah')-1.6,.016);t=w('hook','ant')+.5;swoosh(t-.1,.8,300,2600,.045,-.4,.4);add(fx,t+.35,popp(360),.09)
march(a('army'),z('army'),.09,15);bed(a('army'),z('army'),band(int(9*SR),40,130),.035)
for t in np.arange(w('army','birds'),z('army')+.1,.12): add(fx,t,flap(),.03,rng.uniform(-.6,.6))
A=w('valley','one')-.25;feet(a('valley'),A,.02,34);march(a('valley'),A,.03,12);bed(a('valley'),A,band(int(9*SR),35,90),.05)
for i in range(4): add(fx,A+.55+i*.36,call(),.05,.2)
feet(a('mean1'),z('mean1'),.026,40);[add(fx,a('mean1')+.9+i*.5,call(),.03,-.3) for i in range(3)]
s=w('mean2','crushed');swoosh(s-.75,.75,1800,240,.075,0,0);add(fx,s,thud(52,.7),.62);add(fx,s+.02,thud(80),.3);feet(a('mean2'),z('mean2'),.018)
for i in range(int((z('mean3')-a('mean3'))/.18)): add(fx,a('mean3')+.1+i*.18+(i%4==3)*.04,hoof(),.11 if i%4==0 else .07,.4*(-1)**i)
add(fx,a('first')+.3,popp(360),.05);s=w('first','she',1)-.15;swoosh(s-.1,.7,300,2400,.05,0,0);march(s+.2,z('first'),.05,12);add(fx,s+1.7,popp(300),.04)
s=w('warn','she',1)-.12;feet(a('warn'),s-.5,.03,20);[add(fx,s+.05+i*.32,call(),.055,-.3+.1*i) for i in range(4)];feet(s+.4,z('warn'),.03,52)
s=w('excuse','she',1)-.12
for i in range(int((z('excuse')-s)/.26)): add(fx,s+i*.26,hoof(),.06,.3*(-1)**i)
s=w('scent','scent')-.1;swoosh(s,2.2,400,1800,.055,0,0);feet(s+.8,z('scent'),.022,34)
for i in range(11): add(fx,s+.9+i*.09*(1+.6*(i%2)),popp(380+30*i),.045,.5*(-1)**i)
for i in range(int((z('knock')-a('knock')-.4)/.333)):
    if i%6<4: add(fx,a('knock')+.42+i*.333,knock(),.13,-.1)
s=w('lift','imagine')-.15;feet(a('lift'),s,.02,16);swoosh(s-.05,.5,250,1900,.06,0,0);add(fx,s+.35,thud(95),.2)
for i in range(6): add(fx,s+.8+i*.42,popp(620+60*(i%3)),.035,.4*(-1)**i)
march(a('smile'),a('smile')+1.1,.05,12);chime(w('smile','smiled')-.05)
s=w('nest','burned')-.4
for t in np.sort(rng.uniform(s,z('nest'),34)): add(fx,t,tap(),.05*rng.uniform(.3,1.6),rng.uniform(-.5,.5))
bed(s,z('nest')+.4,band(int(5*SR),60,420),.03);crickets(a('nation'),z('tasbih'),.012);crickets(a('small'),D['end'],.011)
chime(w('nation','nations'),(81,85,88),.022);s=w('tasbih','they')-.2
for i in range(6): add(fx,s+i*.22,bell((76,81,83,85,88,93)[i],2.2),.02,.5*(-1)**i)
add(fx,w('why','ant'),popp(360),.04);swoosh(a('small'),2.8,2600,260,.06,.3,-.3);chime(w('you','you')-.1,(69,76,81,88),.03)
add(fx,a('send')+.5,popp(420),.07);chime(w('send','today')+.5,(81,88),.026)
gate=np.ones(N)
for l in D['lines']:
    if l['ar'] and l['k']!='surah': gate*=np.interp(T,[l['s']-.5,l['s']-.12,l['e']+.1,l['e']+.5],[1,0,0,1])
v,r=sf.read(sys.argv[1]);v=np.interp(np.arange(int(len(v)*SR/r))*r/SR,np.arange(len(v)),v) if r!=SR else v;v=v[:N] if len(v)>=N else np.pad(v,(0,N-len(v)))
g=reverb(fx,.7,.1)*gate[:,None];on=v[abs(v)>.02*abs(v).max()];v=v*10**(-17/20)/np.sqrt((on**2).mean());x=1.3*(v[:,None]+g);x=np.where(abs(x)>.7,np.sign(x)*(.7+.2*np.tanh((abs(x)-.7)/.2)),x);assert np.isfinite(x).all();sf.write(sys.argv[2],x,SR)
print('peak',round(abs(x).max(),2),'effects under voice dB',round(20*np.log10(np.sqrt((g**2).mean())/np.sqrt((v[abs(v)>.02]**2).mean())),1))
