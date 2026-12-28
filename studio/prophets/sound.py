"""python sound.py out.wav"""
import sys,json,os
os.environ["FILM_SECONDS"]="69";H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+"/..")
from lightsound import *
D=json.load(open(H+"/data.json"))
boom(.05,42);ticks(g.uniform(.6,4.1,110),.022);breath(.2,3.6,.05);boom(2.9,38,.45)
whoosh(4.9);ticks([hit(i,5.5,7.7) for i in D["first"]],.06);breath(7.7,2.2,.08);ticks(8.95+np.arange(25)*.055,.045,60);rise(8.9,10.55,.13);boom(10.6)
whoosh(15.1);rise(16.3,20.05,.17);ticks([hit(i,16.2,19.1)+.72 for i,_ in D["musa"]],.034,40)
for i,_ in D["muh"]: tick(hit(i,16.2,19.1)+.72,.11,2600)
boom(20.1);tick(21.4,.05,2900)
whoosh(23.3)
for j in range(8): tick(25+j*.8,.06,2500+j*130);boom(25.05+j*.8,42,.2);sweep(24.8+j*.8,.9,lambda p:900+1500*p,lambda p:np.sin(np.pi*p)**2,.045,.5)
whoosh(33.8,.09);rise(34.5,37.35,.13);boom(37.4,34,1.15)
whoosh(39.5);rise(40.6,43.75,.16);ticks([hit(i,40.4,42.9)+.72 for k in("nab","ras") for i,_ in D[k]],.075);boom(43.8);tick(44.1,.05,2600)
whoosh(46.9,.1);boom(47.8,38,1.05);breath(47.9,2.4,.09);boom(49.6,42,.35);boom(51.4,42,.3);breath(50.6,3,.06)
whoosh(54.9,.08);breath(55.7,2.2,.06);breath(57.7,1.6,.05);ticks([59.8+4.2*hs(j+77)**.6 for j in range(0,900,5)],.026,40);rise(59.6,62.35,.12);boom(62.4,38,1.1);breath(62.6,2.4,.08)
rise(64.3,66.05,.14);boom(66.1,42,.95);ticks(g.uniform(66.2,67.5,26),.022)
save(sys.argv[1])
