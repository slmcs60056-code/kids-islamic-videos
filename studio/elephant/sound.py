"""python sound.py narration.wav out.wav"""
import os,sys
H=os.environ["FILM"]=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+"/..")
from inksound import *

def trumpet(d=1.1):
    t=tt(d);p=2*np.pi*np.cumsum(330+260*np.sin(np.pi*np.minimum(1,t/d*1.15))**.7+16*np.sin(2*np.pi*27*t))/SR
    return (sum(np.sin(h*p+h)/h for h in range(1,8))*.5+.25*band(len(t),700,3000))*np.minimum(1,t/.06)*np.minimum(1,(d-t)/.35)
def ln(k,i): return [l for l in D['lines'] if l['k']==k][i]['s']
def stomps(s,e,g,gap=.46):
    for i,t in enumerate(np.arange(s,e-.1,gap)): add(fx,t,thud(48,.5),g*(1 if i%2 else .75),.15*(-1)**i)
def flutter(s,e,g,r=14):
    for t in np.sort(rng.uniform(s,e,int((e-s)*r))): add(fx,t,flap(),g*rng.uniform(.4,1),rng.uniform(-.7,.7))
wind(0,a('verse')-.05,.014);wind(a('birds'),a('verse5')-.05,.016);wind(a('year'),D['end'],.01)
for k in O[1:]: swoosh(a(k)-.12,.42,500,3400,.026,.4,-.4)
for k in O:
    if k in('verse','verse5','send'): continue
    for i in range(0,18,2): add(fx,a(k)+.17+i/34,tap(),.018*rng.uniform(.6,1),.1)
add(fx,.35,trumpet(1.0),.03);s=w('hook','kaaba')-.2;swoosh(s-.1,.8,300,2600,.045,-.4,.4);stomps(s+.2,z('hook'),.24);march(s,z('hook'),.03,10)
flutter(a('hook2'),z('hook2'),.035);flock(a('hook2')+.2,z('hook2')-.2,1,5,.018)
s=ln('abraha',1)
for i in range(6): add(fx,s+.1+i*.27,knock(),.1,.3*(-1)**i)
march(a('march'),z('march'),.06,14);stomps(a('march')+.2,ln('march',2)-.2,.2);s=w('march','aur')-.15;stomps(s+.2,z('march'),.42,.9);add(fx,s+1.0,trumpet(1.4),.055)
march(a('camels'),z('camels'),.05,9)
for t in np.arange(a('camels')+.5,z('camels'),1.1): add(fx,t,bell(88,.5),.016,rng.uniform(-.5,.5))
s=ln('ask',2);swoosh(s-.05,.5,300,2000,.05,0,0);add(fx,s+.3,popp(360),.06)
crickets(a('rabb'),z('rabb'),.008);chime(ln('rabb',2),(69,76,81),.022)
feet(a('empty'),ln('empty',1),.03,16);wind(ln('empty',1)-.3,z('empty'),.05)
s=a('sit')+1;b=w('sit','baith')-.1;stomps(s,b-.4,.34,.5);add(fx,b+.45,thud(42,.9),.7);add(fx,b+.5,thud(70),.3);swoosh(b,.6,900,160,.05,0,0)
s=ln('turn',1);b=w('turn','baith')-.1;stomps(a('turn')+.1,s,.28,.42);stomps(s+.1,b-.3,.28,.5);add(fx,b+.4,thud(42,.9),.62);[add(fx,b+.7+i*.2,popp(340-40*i),.05) for i in range(3)]
wind(a('sky'),z('sky'),.03);flutter(a('sky')+.6,z('sky')-.4,.05,26);bed(a('sky'),z('sky'),band(int(6*SR),40,110),.04)
flutter(a('birds'),z('birds'),.05,26);flock(a('birds')+.2,z('birds')-.2,1,5,.02);flutter(a('stones'),z('stones'),.035)
for t in np.sort(rng.uniform(a('stones')+.2,z('stones')-.1,26)): q=tt(.22);add(fx,t,np.sin(2*np.pi*(1500*q-2200*q*q))*np.sin(np.pi*q/q[-1])**2,.02,rng.uniform(-.7,.7));add(fx,t+.2,tap(),.06*rng.uniform(.4,1),rng.uniform(-.6,.6))
for i in range(3): add(fx,a('small')+.25+i*.17,knock(),.08,.2*i-.2)
s=ln('small',1);swoosh(s-.1,1.2,1400,220,.06,0,0);wind(s,z('small'),.045);stomps(s+.8,z('small'),.09)
stomps(a('year')+.4,z('year'),.12,.42);flutter(a('year'),z('year'),.02,8)
crickets(a('born'),z('born')-.2,.01);chime(w('born','nabi')-.1,(69,76,81,85,88),.03)
s=w('lesson','allah');chime(s,(69,76,81),.024);s=ln('help',0);flutter(s+.1,s+2,.05,12);flock(s+1.6,z('help'),1,3,.02);flock(a('send'),D['end']-1,1,4,.016)
add(fx,a('send')+.5,popp(420),.07);chime(z('send')-2.4,(81,88),.026)
save()
