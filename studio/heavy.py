"""How close is a spoken "Allah" to the Arabic one? Its L is heavy and its vowels are open and deep (low F2), not the thin English "alla".
Targets measured from reciters (Husary, Minshawy) saying 112:2. score(sound, rate): 0 is a match, above about 3 is not."""
import numpy as np
SPELL=['Uhllawh','Ullawh','Ullaahh','Uhllaaah','Ullaah','Ullawwh'];GOAL=((680,1080),(660,1030))
def lpc(x,o=12):
    r=np.correlate(x,x,'full')[len(x)-1:len(x)+o];a=np.zeros(o+1);a[0]=1;e=r[0]+1e-9
    for i in range(1,o+1): k=-(r[i]+a[1:i]@r[i-1:0:-1])/e;b=a.copy();b[1:i]+=k*a[i-1:0:-1];b[i]=k;a=b;e*=1-k*k
    return a
def track(x,sr):
    f=10000;x=np.interp(np.arange(0,len(x),sr/f),np.arange(len(x)),np.convolve(x,np.hanning(9)/np.hanning(9).sum(),'same') if sr>30000 else x);x=np.append(x[0],x[1:]-.95*x[:-1]);n=300;out=[];I=range(0,len(x)-n,100);E=[np.sqrt((x[i:i+n]**2).mean()) for i in I];m=max(E)
    for e,i in zip(E,I):
        z=np.roots(lpc(x[i:i+n]*np.hamming(n)));z=z[z.imag>0];q=sorted(a for a,b in zip(np.angle(z)*f/6.2832,-np.log(abs(z))*f/3.1416) if 200<a<3500 and b<500);out.append(q[:2] if len(q)>1 and e>.12*m else (np.nan,np.nan))
    return np.array(out)
def score(x,sr):
    t=track(x,sr);n=len(t)
    if n<20: return 99.,n*10
    # the open vowels only: a frame counts when its first resonance is high (mouth open)
    o=t[(t[:,0]>560)&(t[:,1]<1700)]
    if len(o)<14: return 50.,n*10
    a,b=np.median(o[:max(4,len(o)//3)],0),np.median(o[len(o)//3:],0);return float(sum(((q[0]-g[0])/120)**2+((q[1]-g[1])/120)**2 for q,g in zip((a,b),GOAL)))+max(0,(26-len(o))/8),n*10
