"""python sound.py out.wav"""
import sys,json,os
os.environ["FILM_SECONDS"]="57";H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+"/..")
from lightsound import *
D=json.load(open(H+"/data.json"))
boom(.05,42);ticks(g.uniform(.6,3.9,110),.022);breath(.2,3.6,.05)
whoosh(4.5);tick(5.4,.05,3100);ticks(np.linspace(5.7,7.8,60)+g.uniform(0,.03,60),.02)
whoosh(9.0);rise(10.0,13.75);ticks([hit(i,9.9,12.7)+.72 for i in D['first']+D['b']],.035);boom(13.8)
for t in(14.7,16):tick(t,.06,2600)
whoosh(18.7);rise(19.4,23.35,.19);ticks([hit(i,19.4,22.5)+.72 for i,_ in D['allah']],.034,40);boom(23.4,38,1.05)
whoosh(27.3);ticks([hit(i,28.8,30.2) for i in D['muj']],.05);rise(29.6,31.85,.15);ticks(30.6+np.arange(22)*.05,.03);boom(31.9);breath(33.2,2.6,.1);breath(36.4,2.4,.06)
whoosh(40.3);ticks([hit(i,41.4,43.4) for i in D['ask']],.06);ticks([hit(i,41.4,43.4)+.95 for i in D['ask']],.04);breath(43.2,2.6,.05)
whoosh(46.4,.1);rise(45.6,47.05,.09);boom(47.1,38,1.1);breath(48.5,3.2,.1);boom(50.1,42,.35)
rise(52.6,54.45,.15);boom(54.5,42,.95);ticks(g.uniform(54.6,55.9,26),.022)
save(sys.argv[1])
