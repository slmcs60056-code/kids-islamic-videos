"""Original music + effects + narration mix. usage: sound.py <workdir> -> mix.wav"""
import json,sys,numpy as np,soundfile as sf
W=sys.argv[1];R=44100;L=json.load(open(f'{W}/timeline.json'));T=L[-1]['next']+1.6;N=int(T*R);r=np.random.default_rng(4)
S={l['id']:l['start'] for l in L};D={l['id']:l['next']-l['start'] for l in L}
music=np.zeros(N);fx=np.zeros(N);vo=np.zeros(N)
def put(b,x,t,g=1):
    i=int(t*R)
    if i<0 or i>=N:return
    x=x[:N-i];b[i:i+len(x)]+=x*g
tt=lambda d:np.arange(int(d*R))/R
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=.9):
    t=tt(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(4+3*k))/k**1.4 for k in(1,2,3,4,5))*np.minimum(1,t/.004)
def bass(m,d=.5):
    t=tt(d);return np.sin(2*np.pi*hz(m)*t)*np.exp(-t*5)*np.minimum(1,t/.008)
def noise(d,lo,hi):
    n=int(d*R);X=np.fft.rfft(r.standard_normal(n));f=np.fft.rfftfreq(n,1/R);X[(f<lo)|(f>hi)]=0;x=np.fft.irfft(X,n);return x/np.abs(x).max()
# music: bouncy, 112 bpm, C-Am-F-G
b=60/112;chords=[(48,[60,64,67,72]),(45,[57,60,64,69]),(41,[60,65,69,72]),(43,[59,62,67,71])];pat=[0,2,1,3,2,1,3,2]
end=T-1.8;bar=0
while bar*4*b<end:
    ro,ch=chords[bar%4];t0=bar*4*b
    for i in range(8):
        sw=.06*b if i%2 else 0;put(music,pluck(ch[pat[i]]+(12 if bar%4>1 and i==7 else 0)),t0+i*b/2+sw,.16 if i%2 else .22)
    for i,o in((0,0),(1.5,0),(2,7),(3,0)):put(music,bass(ro+o),t0+i*b,.4)
    for i in(1,3):put(music,noise(.05,1500,6000)*np.exp(-tt(.05)*70),t0+i*b,.12)
    for i in range(8):put(music,noise(.03,6000,14000)*np.exp(-tt(.03)*150),t0+i*b/2,.05)
    bar+=1
for i,m in enumerate([60,64,67,72,76]):put(music,pluck(m,1.8),end+.04*i,.3)
# effects
def scratch(a,d):
    t=tt(d);x=noise(d,1800,7000)*(.35+.65*np.abs(np.sin(2*np.pi*4.5*t)))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.04);put(fx,x,a,.16)
for k,a,z in[('circle',.1,.92),('eyes',.03,.97),('cat',0,.4),('cat',.42,.7),('fish',.05,.92),('sea',.06,.85),('boat',.05,.75),('umbrella',.05,.9),('night',.05,.95),('end',.08,.62)]:scratch(S[k]+D[k]*a,D[k]*(z-a))
def sweep(f0,f1,d,g,at):
    t=tt(d);put(fx,np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*t/d)/R)*np.sin(np.pi*t/d)**.7,at,g)
sweep(420,950,.12,.3,S['cat']+D['cat']*.75);sweep(500,1100,.1,.25,S['ask']+D['ask']*.3)
t=tt(.9);put(fx,np.sin(2*np.pi*np.cumsum(75+18*np.sin(2*np.pi*3*t))/R)*(.6+.4*np.sign(np.sin(2*np.pi*17*t)))*np.sin(np.pi*t/.9),S['hungry']+D['hungry']*.25,.3)
def splash(at,g):put(fx,noise(1.1,300,5000)*np.exp(-tt(1.1)*4.5)*np.minimum(1,tt(1.1)/.03),at,g)
splash(S['wet']-.1,.35);splash(S['happy']+D['happy']*.5,.18);splash(S['happy']+D['happy']*.5+1,.28)
for i in range(7):sweep(350+r.random()*250,900,.07,.13,S['wet']+.3+i*.2)
a=S['rain']+D['rain']*.4;d=S['night']+.8-a;q=tt(d);put(fx,noise(d,900,9000)*np.minimum(1,q/.5)*np.minimum(1,(d-q)/.8),a,.11)
for i,m in enumerate([84,88,91,96]):put(fx,pluck(m,.9),S['night']+D['night']*(.5+.12*i),.13)
sweep(260,700,.9,.0,0);put(fx,noise(.9,200,2500)*np.sin(np.pi*tt(.9)/.9)**2,S['child']+D['child']*.35+.1,.2)
q=tt(.2);put(fx,np.sin(2*np.pi*95*q)*np.exp(-q*28),S['child']+D['child']*.35+1.05,.7)
for i,m in enumerate([72,76,79,84,88]):put(fx,pluck(m,1.2),S['book']+.55+i*.07,.2)
for l in L:
    x,sr=sf.read(f"{W}/v_{l['id']}.wav");n=int(len(x)*R/sr);put(vo,np.interp(np.arange(n)*sr/R,np.arange(len(x)),x),l['start'])
env=np.convolve(np.abs(vo),np.ones(6000)/6000,'same');duck=1-.55*np.clip(env/.04,0,1)
m=music*.3*duck+fx*.6*(1-.3*np.clip(env/.04,0,1))+vo*1.5
sf.write(f'{W}/mix.wav',np.tanh(m*.9)[:,None].repeat(2,1),R);print(T)
