"""python sound.py narration.wav out.wav"""
import os,sys
H=os.environ["FILM"]=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+"/..")
from inksound import *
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
save()
