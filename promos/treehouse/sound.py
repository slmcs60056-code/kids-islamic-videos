"""Mix: supplied voiceover + original music + effects. usage: sound.py <workdir> <voiceover.wav 44.1k mono> -> mix.wav"""
import sys,numpy as np,soundfile as sf
W,VO=sys.argv[1:3];R=44100;T=60.0;N=int(T*R);r=np.random.default_rng(7)
music=np.zeros(N);fx=np.zeros(N)
def put(b,x,t,g=1):
    i=int(t*R)
    if 0<=i<N:x=x[:N-i];b[i:i+len(x)]+=x*g
tt=lambda d:np.arange(int(d*R))/R
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=.9,dec=4):
    t=tt(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(dec+3*k))/k**1.5 for k in(1,2,3,4))*np.minimum(1,t/.004)
def bass(m,d=.45):
    t=tt(d);return (np.sin(2*np.pi*hz(m)*t)+.25*np.sin(4*np.pi*hz(m)*t))*np.exp(-t*5.5)*np.minimum(1,t/.008)
def noise(d,lo,hi):
    n=int(d*R);X=np.fft.rfft(r.standard_normal(n));f=np.fft.rfftfreq(n,1/R);X[(f<lo)|(f>hi)]=0;x=np.fft.irfft(X,n);return x/np.abs(x).max()
# music: marimba-like, 104 bpm, D major; thins out for the dark room
b=60/104;ch=[(50,[62,66,69,74]),(47,[59,62,66,71]),(43,[59,62,67,71]),(45,[61,64,69,73])]
mel=[2,None,3,2,None,1,2,None, 3,None,2,1,None,0,1,None];bar=0
while bar*4*b<57.6:
    t0=bar*4*b;ro,c=ch[bar%4];dark=26.6<t0+b<30.4
    for i in range(8):
        k=mel[(bar%2)*8+i];s=.05*b*(i%2)
        if k is not None and not dark:put(music,pluck(c[k]+12*(bar%8>5),.8,6),t0+i*b/2+s,.24)
        if i%2:put(music,pluck(c[(i//2)%3],.4,9),t0+i*b/2+s,.13)
    for i,q in((0,0),(1.5,0),(2,7),(3.5,0)):put(music,bass(ro-(12 if ro>47 else 0)+q+(0 if ro<=47 else 12)),t0+i*b,.36)
    if not dark:
        for i in(1,3):put(music,noise(.06,1200,5000)*np.exp(-tt(.06)*60),t0+i*b,.13)
        for i in range(8):put(music,noise(.03,6000,14000)*np.exp(-tt(.03)*160),t0+i*b/2,.04)
    bar+=1
for i,m in enumerate([62,66,69,74,78]):put(music,pluck(m,1.6),58.95+.045*i,.32)
# effects
def thud(t,g=.5,f=90):q=tt(.25);put(fx,np.sin(2*np.pi*(f*q-60*q*q))*np.exp(-q*22)+.35*noise(.25,300,2500)*np.exp(-q*45),t,g)
def knock(t,g=.35,f=420):q=tt(.12);put(fx,(np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*2.3*q))*np.exp(-q*48),t,g)
def sweep(a,z,d,g,at):q=tt(d);put(fx,np.sin(2*np.pi*np.cumsum(a+(z-a)*q/d)/R)*np.sin(np.pi*q/d)**.7,at,g)
def whoosh(t,d=.4,g=.2):put(fx,noise(d,300,3500)*np.sin(np.pi*tt(d)/d)**2,t,g)
def bell(t,m,g=.15):put(fx,pluck(m,1.1),t,g)
def scr(a,z):d=z-a;q=tt(d);put(fx,noise(d,1800,7000)*(.35+.65*np.abs(np.sin(2*np.pi*4.5*q)))*np.minimum(1,q/.03)*np.minimum(1,(d-q)/.04),a,.17)
thud(.6);knock(.62);knock(2.0,.3,900);knock(2.06,.2,1300)
for i in range(6):knock(5.5+i*.2,.13,700+60*i)
for i in range(4):sweep(1500,2300,.05,.08,6.85+i*.07)
sweep(400,1200,.25,.2,7.25);knock(7.95,.25,1100);sweep(900,200,.55,.15,8.45);thud(9.05,.6)
for i in range(4):thud(10.38+i*.24,.45,80)
for i in range(9):knock(11.6+i*.105,.3,360+25*i)
whoosh(15.65);thud(16.0,.35,140)
for i in range(4):knock(16.2+i*.17,.2,500+50*i)
for t in(17.02,17.83,18.3,18.55):thud(t,.35,170)
for i in range(5):knock(18.55+i*.17,.32,480+50*i)
d=6.5;q=tt(d);put(fx,noise(d,700,9000)*np.minimum(1,q/.4)*np.minimum(1,(d-q)/.9),20.1,.12)
put(fx,noise(1.4,40,220)*np.exp(-tt(1.4)*2.2),20.15,.45)
for i in range(9):sweep(300+r.random()*200,800,.08,.1,20.9+i*.13)
for i in range(2):sweep(900,620,.09,.22,21.95+i*.15)
put(fx,noise(.9,300,5000)*np.exp(-tt(.9)*4),21.6,.22)
thud(23.7,.45);thud(24.3,.55);thud(24.55,.55);whoosh(25.0,.3)
for i in range(9):sweep(500+r.random()*500,1200,.05,.11,25.7+i*.11)
knock(29.3,.4,1800);scr(30.75,31.5);thud(32.0,.35);[bell(31.6+i*.07,m) for i,m in enumerate([74,78,81,86])]
whoosh(33.72);thud(34.05,.4);sweep(500,1300,.55,.13,34.15)
for i in range(7):bell(36.1+i*.06,[74,78,81,86][i%4]+(12 if i>3 else 0),.1)
for i in range(6):knock(38.3+i*.04,.1,2300+100*i)
knock(39.0,.35,1500);knock(39.22,.45,2100)
for i in range(6):knock(39.95+i*.16,.12,300)
for t in(43.95,45.7):sweep(240,170,.17,.4,t);sweep(200,130,.24,.4,t+.19)
whoosh(48.3,.4,.22);[bell(48.5+i*.06,m,.17) for i,m in enumerate([74,78,81,86,90])]
scr(50.0,51.25);sweep(500,1100,.1,.28,51.45);scr(52.3,53.1)
whoosh(53.4,.3);[bell(53.6+i*.06,m,.17) for i,m in enumerate([78,81,86,90])];sweep(600,1100,.1,.2,54.95)
for i in range(9):put(fx,noise(.05,2000,8000)*np.exp(-tt(.05)*60),57.5+i*.14,.2)
v,sr=sf.read(VO);assert sr==R;vo=np.zeros(N);vo[:min(N,len(v))]=v[:N];vo*=.115/np.sqrt(np.mean(vo[abs(vo)>.02]**2))
env=np.clip(np.convolve(abs(vo),np.ones(9000)/9000,'same')/.04,0,1)
m=music*.27*(1-.5*env)+fx*.55*(1-.35*env)+vo*1.5
m[-int(.25*R):]*=np.linspace(1,0,int(.25*R));sf.write(f'{W}/mix.wav',np.tanh(m*.9)[:,None].repeat(2,1),R)
