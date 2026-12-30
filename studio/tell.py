"""One narrator (Supertonic 3, voice 9) for English, Arabic and Hindi/Urdu. python tell.py <film folder> <out dir> <models dir>, run where asr/ is.
Each film keeps its script in lines.py; Hindi/Urdu lines are (scene, "hi", Roman caption, pause, Urdu text to check against, Devanagari to speak).
Each line is recorded a few times; the take that the listening model understands best is kept. Writes narration.wav and data.json."""
import sys,os,re,json,glob,pickle,hashlib,difflib,subprocess,numpy as np,soundfile as sf,sherpa_onnx as so
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import heavy
FILM,OUT,M=sys.argv[1:4];SR=44100;H=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,H+'/'+FILM);import lines as LS;from lines import L;SID=getattr(LS,'VOICE',9);PACE=getattr(LS,'PACE',{})   # a film can choose another voice and speed
EQ={'koran':'quran','kuran':'quran','favour':'favor','sora':'surah','sura':'surah','sorah':'surah','gin':'jinn','sulaiman':'sulayman','soleiman':'sulayman'}
def norm(w): w=re.sub('[^a-z]','',w.lower());return EQ.get(w,w)
def arn(s): return re.sub('[^ء-ي]','',re.sub('[أإآٱ]','ا',s).replace('ى','ي').replace('ة','ه'))
def urn(s): return re.sub('[^ء-ۿ]','',re.sub('[\u064b-\u0670۔،؟]','',s).replace('ك','ک').replace('ي','ی').replace('ں','ن').replace('ئ','ی').replace('ۂ','ہ').replace('ھ','ہ').replace('ة','ہ').replace('أ','ا').replace('آ','ا'))
syl=lambda w:9 if w=='ﷺ' else len(re.findall('[aeiou]+',w.lower()))+.25*len(w)/3+(.7 if w[-1] in ',.?!:' else 0)
KO=isinstance(SID,str)   # (lines with exact phonemes are said a little slower)
# a voice given by name is a Kokoro voice (model/ beside asr/); its {..} are exact phonemes
def kokoro(say,speed):
    p=' '.join(z[1:-1] if z[0]=='{' else T.tokenizer.phonemize(z.strip(),'en-us') for z in re.findall(r'\{[^}]*\}|[^{}]+',say) if z.strip());p=re.sub(r' +([,.?!])',r'\1',p)
    x,r=T.create(p,voice=SID,speed=speed,is_phonemes=True);return np.interp(np.arange(int(len(x)*SR/r))*r/SR,np.arange(len(x)),x)
def init():
    global T,R,W,U
    d=glob.glob(M+'/sherpa-onnx-supertonic-3*/')[0];g=lambda n:(glob.glob(d+n) or [''])[0]
    if KO: from kokoro_onnx import Kokoro;T=Kokoro(glob.glob('model/*.onnx')[0],glob.glob('model/*voices*')[0])
    else: T=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=g('duration*.onnx'),text_encoder=g('text_enc*.onnx'),vector_estimator=g('vector*.onnx'),vocoder=g('vocoder*.onnx'),tts_json=g('tts.json'),unicode_indexer=g('unicode*'),voice_style=g('voice*')),num_threads=1)))
    d=glob.glob('asr/*/')[0];q=lambda n:sorted(glob.glob(d+n+'*.onnx'),key=lambda f:'int8' in f)[0]
    R=so.OfflineRecognizer.from_transducer(q('encoder'),q('decoder'),q('joiner'),d+'tokens.txt',num_threads=1)
    w=M+'/sherpa-onnx-whisper-small/small-';W=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='ar',num_threads=1)
    w=M+'/sherpa-onnx-whisper-turbo/turbo-';U=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='ur',num_threads=1) if any(l[1]=='hi' for l in L) else None
def hear(m,x):
    s=m.create_stream();m is U and s.set_option('max_tokens_per_second','30');x=np.concatenate([np.zeros(11025),x,np.zeros(11025)]);y=np.interp(np.arange(0,len(x),SR/16000),np.arange(len(x)),np.convolve(x,np.hanning(5)/np.hanning(5).sum(),'same'));s.accept_waveform(16000,y.astype('f4'));m.decode_stream(s);return s.result
def take(i,seed):
    _,lang,cap,_,*sp=L[i];sp=sp[1:] if lang=='hi' else sp;q=so.GenerationConfig();q.sid=0 if KO else SID;q.num_steps=(10,12,14)[seed%3];q.speed={**dict(en=.95,ar=.85,hi=.93),**PACE}[lang]+.02*(seed%4);q.extra={'lang':lang};say=sp[seed%len(sp)] if sp else cap
    if god(i): say=re.sub('All(aa|a)h',heavy.SPELL[seed%len(heavy.SPELL)],say);q.num_steps=12+seed//6
    x=kokoro(say,q.speed*(.86 if '{' in say else 1)) if KO else np.array(T.generate(say,q).samples)
    k=np.where(abs(x)>.02*abs(x).max())[0];x=x[max(0,k[0]-1300):k[-1]+4500].copy();x/=np.sqrt((x[abs(x)>.02*abs(x).max()]**2).mean())/.08;x[:400]*=np.linspace(0,1,400);x[-2500:]*=np.linspace(1,0,2500);return x
god=lambda i:not KO and L[i][1]=='en' and 'Allah' in L[i][2]   # these lines get many takes, and the most Arabic "Allah" wins
def job(i):
    _,lang,cap,*_=L[i];best=None;key='takes/'+hashlib.md5((repr(L[i])+(f'{SID}{PACE}' if SID!=9 or PACE else '')+('heavy' if god(i) else '')).encode()).hexdigest()
    if os.path.exists(key): return (i,)+pickle.load(open(key,'rb'))
    for seed in range(24 if god(i) else 8 if lang=='ar' else 4):
        x=take(i,seed)
        if lang=='ar': h=hear(W,x).text;st=None;sc=np.mean([difflib.SequenceMatcher(None,arn(z),arn(cap)).ratio() for z in(h,hear(W,x+.002*np.random.default_rng(1).standard_normal(len(x))).text)])
        elif lang=='hi': h=hear(U,x).text;st=None;sc=difflib.SequenceMatcher(None,urn(h),urn(L[i][4])).ratio()
        else:
            r=hear(R,x);h=r.text.lower();ws=cap.split();HH=[]
            for tok,t in zip(r.tokens,r.timestamps):
                if tok[0] in ' ▁' or not HH: HH.append([norm(tok),max(0,t-.25)])
                else: HH[-1][0]+=norm(tok)
            sm=difflib.SequenceMatcher(None,[norm(w) for w in ws],[z[0] for z in HH],False);sc=sm.ratio();st=[None]*len(ws);st[0]=0.
            for a,b,n in sm.get_matching_blocks():
                for q in range(n): st[a+q]=HH[b+q][1] if a+q else 0.
        if god(i):   # must be heard as "allah"; then rank by how it sounds
            j=[norm(w) for w in ws].index('allah');z=st[j];q=next((v for v in st[j+1:] if v is not None),None) if j+1<len(ws) else len(x)/SR-.1
            dist=99. if z is None or q is None else heavy.score(x[int(max(0,z-.02)*SR):int((q+.02)*SR)],SR)[0];sc=round(sc,2)-dist/60
        if best is None or sc>best[0]+.001: best=(sc,h,x,st)
        if not god(i) and sc>(.96 if lang=='hi' else .985): break
    sc,h,x,st=best;ws=cap.split();end=len(x)/SR-.1;cum=np.cumsum([0]+[syl(w) if lang=='hi' else len(w)+2 for w in ws]).astype(float)
    if st is None: full=cum/cum[-1]*end
    else: kn=[j for j,s in enumerate(st) if s is not None]+[len(ws)];full=np.interp(cum,cum[kn],np.maximum.accumulate([s for s in st if s is not None]+[end]))
    o=(round(float(sc),2),h,x,[[w,float(full[j]),float(full[j+1])] for j,w in enumerate(ws)]);pickle.dump(o,open(key,'wb'));return (i,)+o
if __name__=='__main__':
    os.makedirs('takes',exist_ok=True)
    with Pool(4,init) as p: res=sorted(p.imap_unordered(job,range(len(L))),key=lambda r:r[0])
    t=.25;parts=[np.zeros(int(t*SR))];D=[]
    for i,sc,h,x,ws in res:
        if god(i): print('Allah',sc,L[i][2],'|',h)
        if sc<.985 or L[i][1]!='en': print(sc,L[i][2],'|',h)
        D.append(dict(k=L[i][0],ar=L[i][1]=='ar',s=round(t,3),e=round(t+len(x)/SR,3),w=[[w,round(t+a,3),round(t+b,3)] for w,a,b in ws]));g=int(L[i][3]*SR);parts+=[x,np.zeros(g)];t+=(len(x)+g)/SR
    n=int(np.ceil(t));sf.write(OUT+'/narration.wav',np.concatenate(parts).astype('f4'),SR);json.dump(dict(end=n,lines=D),open(H+'/'+FILM+'/data.json','w'),ensure_ascii=False);print('seconds',n)
