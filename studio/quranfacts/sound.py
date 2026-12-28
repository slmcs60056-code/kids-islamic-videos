"""python sound.py out.wav   Deep soft hits, rising swells, whooshes and tiny ticks. Made from sine waves and noise; no music, no samples."""
import sys,json,os,numpy as np,soundfile as sf
R=48000;T=57;n=R*T;g=np.random.default_rng(7);o=np.zeros((n+R*6,2));D=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/data.json'))
def put(t,x,a,pan=0.):
    i=int(t*R);x=x[:max(0,len(o)-i)];o[i:i+len(x),0]+=x*a*np.sqrt((1-pan)/2);o[i:i+len(x),1]+=x*a*np.sqrt((1+pan)/2)
def boom(t,f=38.,a=1.):
    s=np.arange(R*4)/R;x=np.sin(2*np.pi*(f*s+f*.9*(1-np.exp(-s*16))/16))*np.exp(-s*1.05)*(1-np.exp(-s*300))*np.minimum(1,(4-s)/1.2);put(t,x+.35*np.sin(2*np.pi*2*f*s)*np.exp(-s*2.6),.62*a)
    for k,(m,v) in enumerate(((15,.030),(21.2,.022),(29.4,.016),(37.7,.012),(50.3,.008),(63,.005))):   # faint shimmer above the hit
        for d in(-.7,.7): put(t,np.sin(2*np.pi*(f*m+d)*s+k)*np.exp(-s*(.8+.13*k))*(1-np.exp(-s*60))*np.minimum(1,(4-s)/1.2),v*a*1.5,d*.8)
    c=g.standard_normal(R//3);put(t,np.convolve(c,np.hanning(40)/20,'same')*np.exp(-np.arange(R//3)/R*22),.05*a)
def sweep(t,d,cf,env,a,wd=.45,pan=0.):
    """noise whose colour follows cf(p), loudness env(p), p from 0 to 1"""
    m=int(d*R);N=2048;h=512;fr=np.maximum(np.fft.rfftfreq(N,1/R),20)
    for q in(-.6,.6):
        x=np.zeros(m+N);w=np.hanning(N)
        for i in range(0,m,h):
            p=i/m;x[i:i+N]+=w*np.fft.irfft(np.fft.rfft(g.standard_normal(N)*w)*np.exp(-.5*(np.log(fr/cf(p))/wd)**2))*env(p)
        x/=abs(x).max()+1e-9;put(t,x,a*1.45,q)
rise=lambda t0,t1,a=.16:sweep(t0,t1-t0,lambda p:180*(28**p),lambda p:p**2.2*min(1,(1-p)*25),a)
whoosh=lambda t,a=.13,f=1300:sweep(t-.35,.95,lambda p:f*(.5+1.6*np.sin(np.pi*p)),lambda p:np.sin(np.pi*p)**2.4,a,.7)
breath=lambda t,d,a=.09:sweep(t,d,lambda p:350+900*np.sin(np.pi*p),lambda p:np.sin(np.pi*p)**2,a,.6)
def tick(t,a,f=None):
    f=f or g.uniform(2300,5200);s=np.arange(int(.05*R))/R;put(t,np.sin(2*np.pi*f*s)*np.exp(-s*110)*(1-np.exp(-s*3000)),a,g.uniform(-.7,.7))
def ticks(ts,a,cap=34):
    last=-1
    for t in sorted(ts):
        if t-last>1/cap: tick(t,a*g.uniform(.5,1));last=t
hs=lambda i:(np.sin(i*127.1+11.7)*43758.5453)%1
hit=lambda i,a,b:a+(i//79+hs(i)*.8)/79*(b-a)
boom(.05,42);ticks(g.uniform(.6,3.9,110),.022);breath(.2,3.6,.05)
whoosh(4.5);tick(5.4,.05,3100);ticks(np.linspace(5.7,7.8,60)+g.uniform(0,.03,60),.02)
whoosh(9.0);rise(10.0,13.75);ticks([hit(i,9.9,12.7)+.72 for i in D['first']+D['b']],.035);boom(13.8)
for t in(14.7,16):tick(t,.06,2600)
whoosh(18.7);rise(19.4,23.35,.19);ticks([hit(i,19.4,22.5)+.72 for i,_ in D['allah']],.034,40);boom(23.4,38,1.05)
whoosh(27.3);ticks([hit(i,28.8,30.2) for i in D['muj']],.05);rise(29.6,31.85,.15);ticks(30.6+np.arange(22)*.05,.03);boom(31.9);breath(33.2,2.6,.1);breath(36.4,2.4,.06)
whoosh(40.3);ticks([hit(i,41.4,43.4) for i in D['ask']],.06);ticks([hit(i,41.4,43.4)+.95 for i in D['ask']],.04);breath(43.2,2.6,.05)
whoosh(46.4,.1);rise(45.6,47.05,.09);boom(47.1,38,1.1);breath(48.5,3.2,.1);boom(50.1,42,.35)
rise(52.6,54.45,.15);boom(54.5,42,.95);ticks(g.uniform(54.6,55.9,26),.022)
s=np.arange(len(o))/R                                                     # a barely audible hush of air under everything
for c in(0,1):o[:,c]+=np.convolve(g.standard_normal(len(o)),np.hanning(400)/200,'same')*.02*(1+.4*np.sin(2*np.pi*s/9+c))
L=int(1.8*R);ir=g.standard_normal((L,2))*np.exp(-np.arange(L)/R*3.4)[:,None];ir[:int(.02*R)]=0;M=len(o)+L          # room
for c in(0,1):
    k=np.fft.irfft(np.fft.rfft(o[:,c],M)*np.fft.rfft(np.convolve(ir[:,c],np.hanning(12)/6,'same'),M),M)[:len(o)];lo=np.convolve(k,np.ones(300)/300,'same');k-=lo;o[:,c]+=k*.011
o=o[:n];o[-R:]*=np.linspace(1,0,R)[:,None];o=np.tanh(o*1.9);sf.write(sys.argv[1],(o/abs(o).max()*.89).astype('f4'),R)
