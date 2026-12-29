"""python sound.py narration.wav out.wav   soft hits, ticks for the beads, waves; silence under the Arabic"""
import sys,json,os,re
H=os.path.dirname(os.path.abspath(__file__));D=json.load(open(H+"/data.json"));os.environ["FILM_SECONDS"]=str(D["end"]);sys.path.insert(0,H+"/..")
from lightsound import *
def ln(k,i=0): return [l for l in D["lines"] if l["k"]==k][i]
def w(k,x,o=0): return [q[1] for l in D["lines"] if l["k"]==k for q in l["w"] if re.sub("[^a-z]","",q[0].lower())==x][o]
a=lambda k:ln(k)["s"]
boom(.05,42,.7);breath(.4,2.4,.07);tick(2.72,.08,2600);tick(2.98,.08,3000);h=w("hook","bhaari")-.55;sweep(h,1.1,lambda p:900-600*p,lambda p:np.sin(np.pi*p)**2,.09,.5);boom(h+.55,36,1);breath(w("hook","pyaare")-.4,2.2,.07)
whoosh(a("nabi"),.07);boom(a("nabi")+.6,42,.5)
for k in ("one","two"): whoosh(a(k),.08);boom(ln(k,2)["s"]-.1,42,.4);breath(ln(k,2)["s"],2.2,.05)
whoosh(a("sath"),.08)
for i in (1,2): e=ln("sath",i)["e"];tick(e+.3,.07,2500);tick(e+2.4,.09,3100)
whoosh(a("sau"),.08);s0=w("sau","sau")-.1;ticks(np.linspace(s0,ln("sau",1)["s"]-.3,14),.07,60)
j=a("jhaag");boom(w("jhaag","maaf")-.2,40,.6)
for i in range(4): sweep(j-.3+i*1.15,2.3,lambda p:380+500*np.sin(np.pi*p),lambda p:np.sin(np.pi*p)**1.6,.1,.75)
f=w("jhaag","samundar");ticks(f+g.uniform(0,2.4,60),.022);rise(f,f+1.9,.06)
e=ln("dil",1)["s"];boom(e-.1,38,.5);breath(e+.4,3.6,.06)
whoosh(a("end"),.08);ticks(a("end")+.2+np.linspace(0,2.4,40),.05,60);boom(a("end")+2.6,38,.7);breath(a("end")+3,3,.05)
mix(sys.argv[1],sys.argv[2],D)
