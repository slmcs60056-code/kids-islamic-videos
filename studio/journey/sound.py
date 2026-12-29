"""python sound.py narration.wav out.wav   a soft chime for each number, pencil strokes, quiet effects; no music, silence under the Arabic"""
import os,sys
H=os.environ["FILM"]=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+"/..")
from inksound import *
L=lambda k,i:[l for l in D['lines'] if l['k']==k][i]['s']
def pencil(t,d=.7,g=.03,pan=0.):
    m=int(d*SR);s=np.arange(m)/SR;x=band(m,2200,7000)*(.35+.65*abs(np.sin(2*np.pi*(4.2*s+.5*np.sin(5*s)))))*np.minimum(1,np.minimum(s,s[::-1])/.05);add(fx,t,x,g*.45,pan)
def low(t,d,f=62,g=.1): s=tt(d);add(fx,t,(np.sin(2*np.pi*f*s)+.4*np.sin(2*np.pi*2*f*s+.4*np.sin(9*s))+.5*band(len(s),120,520))*np.sin(np.pi*s/s[-1])**.7,g)
wind(0,D['end'],.006)
for i in range(1,13): chime(a(f's{i}')+.12,(76,83),.03);pencil(a(f's{i}')+.12,.5,.02);pencil(L(f's{i}',1)+.35,1.1,.024,-.3);pencil(L(f's{i}',1)+.9,.6,.022,.3)
pencil(.3,1.2,.028);[add(fx,.75+i*.2,popp(420+25*i),.035,-.4+.07*i) for i in range(12)];swoosh(3,1.1,300,1600,.03,0,0)
t=L('s1',3);swoosh(t,2.6,300,1900,.03,-.3,.2);chime(L('s1',4),(81,88),.02)
t=L('s2',2);[add(fx,t+i*.32,thud(95,.2),.13*(1-i*.1),.1+.1*i) for i in range(7)]
for i in(4,5,6): add(fx,L('s2',i),popp(330),.05);pencil(L('s2',i),.4,.022)
pencil(L('s3',2),.9,.028,-.5);pencil(L('s3',3),.9,.028,.5);add(fx,L('s3',4)+.82,thud(70),.28)
for i in(2,3): t=L('s4',i)+.2;low(t,1.7,58+8*(i==3),.13);[add(fx,t+.5+j*.07,thud(80 if i==2 else 130,.2),.12 if i==2 else .05,-.5+.25*j) for j in range(5)]
march(L('s5',1)+.3,L('s5',2)+.5,.03,12);feet(L('s5',3)+.6,L('s5',3)+2.6,.03,40);swoosh(L('s5',4),1.4,1500,300,.035,0,0)
pencil(L('s6',2),1.7,.032);swoosh(L('s6',3)+.4,1.1,300,1700,.03,.2,-.4);chime(L('s6',3)+2.9,(81,88),.02)
t=L('s7',2)+1.7;add(fx,t+1.05,popp(620),.07,-.4);low(t+1.1,1.1,70,.05);
m=int(8*SR);bed(L('s8',1),z('s8'),band(m*2,350,1500)*(.5+.3*np.sin(2*np.pi*.5*np.arange(m*2)/SR)),.012)
[add(fx,L('s8',2)+i*.31,popp(700+130*(i%4)),.03,.4*(-1)**i) for i in range(4)];[add(fx,L('s8',3)+1+i*.05,bell(88+(i%3)*3,1),.007,-.6+.08*i) for i in range(16)]
for q in np.sort(rng.uniform(a('s9')+.8,z('s9')-.2,75)): add(fx,q,tap(),.035*rng.uniform(.3,1.5),rng.uniform(-.7,.7))
bed(a('s9')+.6,z('s9'),band(int(10*SR),60,380),.022);[swoosh(L('s9',2)+.45+o,.35,900,4200,.05,-.7,.7) for o in(0,.5,1)];[swoosh(L('s9',3)+.1+o,1,500,1800,.035,-.7,.7) for o in(0,.35,.7)];pencil(L('s9',4)+.2,2,.012,.4)
t=L('s10',2)-.2;low(t,1.3,66,.06);swoosh(t,1.4,250,1500,.04,0,0);chime(t+.8,(76,81,88),.03)
pencil(L('s11',2),.8,.028);pencil(L('s11',3),1.1,.028)
t=L('s12',2);swoosh(t-.2,2.2,250,2000,.035,0,0);chime(t+.2,(76,81,85,88),.03)
pencil(a('mercy')+.2,.9,.025);t=L('mercy',2);[add(fx,q,popp(900*rng.uniform(.8,1.3)),.013,rng.uniform(-.7,.7)) for q in np.sort(rng.uniform(t,z('mercy')-.7,16))]
pencil(a('send')+.1,1.2,.026);swoosh(a('send')+.6,1.3,250,1500,.03,0,0);chime(a('send')+3.2,(76,81,88),.028)
save()
