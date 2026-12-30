"""python sound.py narration.wav out.wav   deep hits for each step (falling, then climbing), swells for the fold and the rise; no music"""
import sys,json,os,re
H=os.path.dirname(os.path.abspath(__file__));D=json.load(open(H+"/data.json"));os.environ["FILM_SECONDS"]=str(D["end"]);sys.path.insert(0,H+"/..")
from lightsound import *
def s(k,i=0): return [l for l in D["lines"] if l["k"]==k][i]["s"]
def w(k,x,o=0): return [q[1] for l in D["lines"] if l["k"]==k for q in l["w"] if re.sub("[^a-z0-9]","",q[0].lower())==x][o]
arc=lambda p:np.sin(np.pi*p)**1.6
def clack(t,n,a=.045,gap=.07): ticks(t+np.arange(n)*gap,a,60)          # typewriter ticks as titles arrive
boom(.05,36,1);clack(.05,5);sweep(.2,3.6,lambda p:220+260*p,arc,.09,.7);whoosh(s("hook",1),.08);clack(s("hook",1),5)
rise(s("title")-.5,s("title")+.2,.08);boom(s("title")+.2,34,1.1);clack(s("title"),3);sweep(s("title",1)+.1,1.6,lambda p:1200*(.2**p),arc,.09,.6)
for i in range(5): boom(s("fall",i),[58,52,46,40,34][i],.7+.07*i);clack(s("fall",i)+.02,2+i%2);sweep(s("fall",i),.9,lambda p,i=i:(900-130*i)*(.35**p),arc,.07,.6)
sweep(s("deep")-.2,2.4,lambda p:300*(.4**p),arc,.16,.8);boom(w("deep","king"),28,1.2);clack(w("deep","king"),4)
whoosh(s("rise")+.1,.09);clack(s("rise"),5);sweep(s("rise")+.8,2.2,lambda p:160*(5**p),arc,.08,.6)
for i in range(1,6): boom(s("rise",i),[0,34,40,46,52,58][i],.65+.06*i);clack(s("rise",i),4);sweep(s("rise",i),.8,lambda p,i=i:(300+120*i)*(2.4**p),arc,.06,.6)
sweep(s("fold")+.4,2.6,lambda p:140*(7**p),arc,.2,.8);boom(s("fold")+2.75,32,1.2);clack(s("fold",1),5);boom(s("fold",2),42,.6)
for k in("m1","m2"):
    for i in(0,2): whoosh(s(k,i)+.1,.08);boom(s(k,i)+.3,44 if i else 36,.55);clack(s(k,i),4);ticks(s(k,i+1)+np.linspace(0,1.5,9),.03)
whoosh(s("shirt"),.07);sweep(s("shirt")+.4,1.9,lambda p:700+900*p,arc,.06,.4);boom(w("shirt","shirt"),38,.7)
for i in(1,2,3): sweep(s("shirt",i)-.35,1.2,lambda p,i=i:(500+250*i)*(1+p),arc,.07,.45);boom(s("shirt",i)+.05,[0,32,38,46][i],.75);clack(s("shirt",i),3)
whoosh(s("mid"),.08);boom(s("mid")+.2,36,.7);t=s("mid",1)+.4;ticks(t+2*(1-(1-np.arange(56)/56)**(1/3)),.05,60);boom(t+2,34,.9);breath(s("mid",2),1.3,.05)
rise(s("mid",3)-.7,s("mid",3)+.9,.14);boom(s("mid",3)+.9,30,1.3);sweep(s("mid",3),2.6,lambda p:130*(8**p),arc,.14,.8);breath(s("mid",4),1.7,.05)
boom(s("end"),32,.6);clack(s("end")+.1,4);t=w("end","not")-.5;boom(t,40,.7);clack(t,5);sweep(s("end",1)+.1,2.2,lambda p:150*(6**p),arc,.18,.8);boom(s("end",1)+1.9,34,1.2)
clack(s("end",2)+.2,4);boom(s("end",2)+.2,42,.5);boom(s("end",3),34,1);breath(s("end",3)+.6,2,.05)
mix(sys.argv[1],sys.argv[2],D)
