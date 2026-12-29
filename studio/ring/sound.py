"""python sound.py narration.wav out.wav   deep soft hits, swells and ticks under the narrator; silence under the Arabic"""
import sys,json,os,re
H=os.path.dirname(os.path.abspath(__file__));D=json.load(open(H+"/data.json"));os.environ["FILM_SECONDS"]=str(D["end"]);sys.path.insert(0,H+"/..")
import lightsound as X
from lightsound import *
def ln(k,i=0): return [l for l in D["lines"] if l["k"]==k][i]
def w(k,x,o=0): return [q[1] for l in D["lines"] if l["k"]==k for q in l["w"] if re.sub("[^a-z0-9]","",q[0].lower())==x][o]
a=lambda k:ln(k)["s"]
boom(.05,42,.8);ticks(.27+np.arange(9)*.13,.05,60);boom(w("hook","circle"),38,.8);breath(3.2,3,.05)
whoosh(a("orbit"));breath(8.8,3.2,.07)
whoosh(a("back"));t=ln("back")["e"];ticks(t-.2+np.arange(7)*.19,.08,60);boom(w("back","same"),42,.6);sweep(w("back","circle")-1.2,1.6,lambda p:400+1500*p,lambda p:np.sin(np.pi*p)**2,.1,.5);boom(w("back","circle"),38,.7)
whoosh(a("kabbir"));t=ln("kabbir",1)["e"]+.12;ticks(t+np.arange(7)*.19,.08,60);boom(w("kabbir","same"),42,.7)
whoosh(a("middle"));t0=a("middle")+.3;t1=w("middle","286")+.6;ticks(t0+np.arange(0,286,4)/286*(t1-t0),.03,40);m=w("middle","143");rise(m-1,m+.85,.1);boom(m+.9,38,.8);breath(w("middle","middle")-.3,2,.06)
whoosh(a("letters"));ticks(a("letters")+.15+np.arange(28)*.045,.045,60);f=w("letters","only");boom(f+.15,42,.45);boom(f+.55,42,.45);ticks(w("letters","every")+np.arange(28)*.022,.04,60)
whoosh(a("kursi"),.09);boom(w("kursi","greatest"),36,.9);t=ln("kursi",2)["s"]-.5;ticks(t+.12+np.arange(9)*.13,.07,60);sweep(t,1.5,lambda p:350+1200*p,lambda p:np.sin(np.pi*p)**2,.08,.5)
for k in "1234":
    x,y=ln("p"+k),ln("p"+k,1);tick(x["s"]+.05,.08,2500+150*int(k));tick(y["s"]+.05,.08,2500+150*int(k));sweep(y["s"]+.3,1.1,lambda p:600+1300*p,lambda p:np.sin(np.pi*p)**2,.06,.5);boom(y["s"]+1.2,42,.4)
rise(a("p5")-.2,a("p5")+1.55,.13);boom(a("p5")+1.6,34,1)
whoosh(a("stand"),.09)
for i in (0,1):
    t=w("stand","four",i)+.15;ticks(t+.2*np.arange(1,5),.09,60);boom(t+.9,42,.45)
whoosh(a("ummi"),.07);breath(a("ummi")+.6,4,.07);ticks(a("ummi")+1+g.uniform(0,3.6,40),.018)
boom(a("reflect")+.4,38,.8);breath(a("reflect")+1,2.6,.06)
whoosh(a("guard"),.08);t=w("guard","guard");ticks(t-.18+np.arange(9)*.13,.05,60);boom(t+.9,38,.8);breath(a("send"),4,.06);boom(w("send","every"),42,.4)
save(sys.argv[2]);fx,_=sf.read(sys.argv[2]);v,sr=sf.read(sys.argv[1]);n=len(fx);v=np.interp(np.arange(n)/R,np.arange(len(v))/sr,v,right=0)
s=np.arange(n)/R;e=np.ones(n)
for l in D["lines"]:
    lo,k,q=(l["s"]-.05,0.,.35) if l["ar"] else (l["s"],.62,.18)
    e=np.minimum(e,1-(1-k)*np.clip(np.minimum((s-lo+q)/q,(l["e"]+.1+q-s)/q),0,1))
rms=lambda z:np.sqrt((z**2).mean());fx=fx*e[:,None];fx*=rms(v)*10**(-9/20)/rms(fx);mix=fx+v[:,None];mix=np.tanh(mix/abs(mix).max()*1.9);sf.write(sys.argv[2],(mix/abs(mix).max()*.9).astype("f4"),R);print("effects",round(20*np.log10(rms(fx)/rms(v)),1),"dB under the voice")
