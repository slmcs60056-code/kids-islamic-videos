"""Deep soft hits, rising swells, whooshes and tiny ticks for the films made of light. Sine waves and noise only: no music, no samples.
Set FILM_SECONDS before importing; call save(path) at the end."""
import os,numpy as np,soundfile as sf
R=48000;T=int(os.environ["FILM_SECONDS"]);n=R*T;g=np.random.default_rng(7);o=np.zeros((n+R*6,2))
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
def save(path):
    global o
    s=np.arange(len(o))/R                                                     # a barely audible hush of air under everything
    for c in(0,1):o[:,c]+=np.convolve(g.standard_normal(len(o)),np.hanning(400)/200,'same')*.02*(1+.4*np.sin(2*np.pi*s/9+c))
    L=int(1.8*R);ir=g.standard_normal((L,2))*np.exp(-np.arange(L)/R*3.4)[:,None];ir[:int(.02*R)]=0;M=len(o)+L          # room
    for c in(0,1):
        k=np.fft.irfft(np.fft.rfft(o[:,c],M)*np.fft.rfft(np.convolve(ir[:,c],np.hanning(12)/6,'same'),M),M)[:len(o)];lo=np.convolve(k,np.ones(300)/300,'same');k-=lo;o[:,c]+=k*.011
    o=o[:n];o[-R:]*=np.linspace(1,0,R)[:,None];o=np.tanh(o*1.9);sf.write(path,(o/abs(o).max()*.89).astype('f4'),R)
def mix(narration,path,D):
    """effects under the narrator: softer while they speak, silent under the Arabic"""
    save(path);fx,_=sf.read(path);v,sr=sf.read(narration);n=len(fx);v=np.interp(np.arange(n)/R,np.arange(len(v))/sr,v,right=0);s=np.arange(n)/R;e=np.ones(n)
    for l in D["lines"]:
        lo,k,q=(l["s"]-.05,0.,.35) if l["ar"] else (l["s"],.62,.18);e=np.minimum(e,1-(1-k)*np.clip(np.minimum((s-lo+q)/q,(l["e"]+.1+q-s)/q),0,1))
    rms=lambda z:np.sqrt((z**2).mean());fx=fx*e[:,None];fx*=rms(v)*10**(-9/20)/rms(fx);m=fx+v[:,None];m=np.tanh(m/abs(m).max()*1.9);sf.write(path,(m/abs(m).max()*.9).astype("f4"),R)
