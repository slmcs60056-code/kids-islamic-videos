"""python sound.py narration.wav out.wav   the sea closing over, deep pressure, and light coming back; no music, no spoken Arabic"""
import sys,json,os,re
H=os.path.dirname(os.path.abspath(__file__));D=json.load(open(H+"/data.json"));os.environ["FILM_SECONDS"]=str(D["end"]);sys.path.insert(0,H+"/..")
from lightsound import *
def s(k,i=0): return [l for l in D["lines"] if l["k"]==k][i]["s"]
def w(k,x,o=0): return [q[1] for l in D["lines"] if l["k"]==k for q in l["w"] if re.sub("[^a-z0-9]","",q[0].lower())==x][o]
swell=lambda t,d,f,a:sweep(t,d,lambda p:f*(.7+.6*np.sin(np.pi*p)),lambda p:np.sin(np.pi*p)**1.3,a,.8)
def ping(t,f=880,a=.05,d=2.2): x=np.arange(int(R*d))/R;put(t,np.sin(2*np.pi*f*x)*np.exp(-x*2.6)*(1-np.exp(-x*200))*np.minimum(1,(d-x)/.4),a)
def bubbles(t0,t1,a,r=7):
    for t in np.sort(g.uniform(t0,t1,int((t1-t0)*r))): x=np.arange(int(.07*R))/R;f=g.uniform(380,900);put(t,np.sin(2*np.pi*(f*x+f*3*x*x))*np.exp(-x*50)*np.minimum(1,x/.004),a*g.uniform(.3,1),g.uniform(-.5,.5))
swell(0,3,700,.05);sweep(w("hook","place"),2.8,lambda p:1400*(.06**p),lambda p:np.sin(np.pi*p),.1);boom(w("hook","see"),34,1);breath(s("hook",2),3,.05)
swell(s("dive")-.4,1.4,900,.12);sweep(s("dive")+.75,1.7,lambda p:3800*(.05**p),lambda p:np.minimum(1,p*14)*(1-p)**1.2,.34,.9);boom(s("dive")+1,46,.7);bubbles(s("dive")+1.1,s("dim")+1.5,.05)
[ping(s("red")+.55+i*.32,740*2**(-i*3/12),.035,1) for i in range(4)];boom(w("red","black"),40,.5)
ping(w("dim","200"),660,.05);boom(w("dim","gone"),36,.5);sweep(s("black")-.2,2.8,lambda p:300*(.25**p),lambda p:p**1.4*min(1,(1-p)*20),.2);boom(w("black","1000")+.6,30,1.1);ping(s("black",1)+.7,520,.045,3)
boom(s("verse"),36,.5);breath(s("verse",1),2,.06)
for i,f in((2,420),(3,650),(4,1300)): swell(s("verse",i)-.1,1.5,f,.11)
[boom(s("verse",5)+.25+i*.32,46-4*i,.3) for i in range(4)];sweep(s("verse",6)+.9,1.6,lambda p:900*(.1**p),lambda p:np.sin(np.pi*p),.07)
whoosh(s("inner")+.7,.08);swell(s("inner",1)-.2,3.6,170,.24);boom(s("inner",1)+.8,32,.8);ticks(s("inner",2)+np.arange(12)*.05,.05,60);boom(w("inner","200"),36,.6);swell(s("inner",3),2.4,900,.05)
for i in range(4):   # old timbers creaking
    x=np.arange(int(.5*R))/R;put(s("ship")+.5+i*1.15,np.sign(np.sin(2*np.pi*(62+9*i)*x+6*np.sin(5*x)))*np.sin(2*np.pi*430*x)*np.sin(np.pi*x/.5)**2,.012,.3*(-1)**i)
swell(s("ship"),3,500,.08);boom(w("ship","stopped"),34,.8);ping(s("ship",1)+.1,740,.04,1.6);sweep(s("ship",2)-.1,1.4,lambda p:400+1500*p,lambda p:np.sin(np.pi*p)**2,.09,.5);boom(s("ship",2)+1.25,38,.9)
boom(s("heart"),34,.5);swell(s("heart",1)-.3,2.6,240,.12)
[ping(s("glow")+.1+i*.36,[523,659,784,988,1175][i],.03,2) for i in range(5)];bubbles(s("glow"),s("glow",1),.025,5);sweep(s("glow",1),1,lambda p:900*(.1**p),lambda p:np.sin(np.pi*p),.1);boom(w("glow","cannot"),30,.8);breath(s("glow",2),3.4,.05)
rise(s("name",1)-1.3,s("name",1)+.02,.13);boom(s("name",1),42,1);[ping(s("name",1)+.05+i*.09,f,.028,3) for i,f in enumerate((523,784,1046,1568))];breath(s("name",1)+1.6,1.8,.05)
rise(s("dua",1)-1.2,s("dua",1)+1.3,.08);boom(s("dua",1)+1.4,42,.6);[ping(s("dua",1)+1.3+i*.12,f,.024,3) for i,f in enumerate((392,523,784,1046))];ticks(g.uniform(s("dua",1)+1,D["end"]-.8,24),.012);breath(s("dua",1)+1.8,2.4,.06)
mix(sys.argv[1],sys.argv[2],D)
