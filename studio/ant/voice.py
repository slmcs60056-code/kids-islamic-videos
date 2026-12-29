"""One narrator (Supertonic 3, voice 9) for English and Arabic. python voice.py <out dir> <models dir>, run where asr/ is.
Each line is recorded a few times; the take that the listening model understands best is kept. Writes narration.wav and data.json."""
import sys,os,re,json,glob,pickle,hashlib,difflib,subprocess,numpy as np,soundfile as sf,sherpa_onnx as so
from multiprocessing import Pool
OUT,M=sys.argv[1],sys.argv[2];SR=44100;H=os.path.dirname(os.path.abspath(__file__))
# (scene, language, caption, pause after, spoken form if different)
L=[('hook','en','Why would Allah put the words of an ant in the Quran?',.45,'Why would Allah put the words of an ant in the Quraan?'),
('surah','en','There is even a whole chapter named after the ants.',.25),('surah','ar','سُورَةُ النَّمْلِ',.5,'سُورَةُ النَّمْل.','سورة النمل.'),
('army','en','Prophet Sulayman, peace be upon him, was marching with a huge army.',.3,'Prophet Sulaymaan, peace be upon him, was marching with a huge army.'),('army','en','Jinn, people, and birds.',.4),
('valley','en','Then they reached a valley of ants.',.3),('valley','en','And one ant called out.',.45,'And one ant, called out.','And one ant called out.','And one aunt called out.'),('valley','en','Listen.',.7),
('verse','ar','قَالَتْ نَمْلَةٌ يَا أَيُّهَا النَّمْلُ ادْخُلُوا مَسَاكِنَكُمْ',.45,'قَالَتْ نَمْلَةٌ يا أيها النمل ادخلوا مساكنكم.'),('verse','ar','لَا يَحْطِمَنَّكُمْ سُلَيْمَانُ وَجُنُودُهُ',.45,'لَا يَحْطِمَنَّكُمْ سُلَيْمَانُ وَجُنُودُهْ.','لَا يَحْطِمَنَّكُمْ سُلَيْمَانُ وَجُنُودُهُ'),('verse','ar','وَهُمْ لَا يَشْعُرُونَ',1.0,'وَهُمْ لَا يَشْعُرُونْ.'),
('mean1','en','An ant said, "O ants, enter your dwellings,',.2),('mean2','en','that you not be crushed by Solomon and his soldiers,',.2),('mean3','en','while they perceive not."',.7),
('first','en','Look at what she did.',.3),('first','en','She saw the danger first.',.3),('warn','en',"But she didn't just run and save herself.",.3),('warn','en','She warned everyone.',.55),
('excuse','en','And look at how she said it.',.3),('excuse','en','"While they perceive not."',.35),('excuse','en',"She didn't call them cruel. She said they wouldn't even know.",.6),
('scent','en','Today we know that ants really do warn each other.',.3),('scent','en','They release a scent, and the alarm spreads through the colony.',.35),
('knock','en','Some even knock on the walls of the nest,',.15),('knock','en','and the others feel it through their legs.',.5),
('lift','en','And that tiny body can lift many times its own weight.',.3),('lift','en','Imagine lifting a camel over your head.',.6),
('smile','en','So what did Sulayman do?',.3,'So what did Sulaymaan do?'),('smile','en','A king with armies heard one tiny ant.',.35),('smile','en','And he smiled.',.45),('smile','en','Then he turned to Allah, and said:',.6),
('dua','ar','رَبِّ أَوْزِعْنِي أَنْ أَشْكُرَ نِعْمَتَكَ',.8),('dua','en','"My Lord, enable me to be grateful for Your favor."',.7),
('nest','en','Prophet Muhammad, peace be upon him, told us about another prophet.',.3),('nest','en','An ant bit him, and he had the whole nest burned.',.4),('nation','en','Allah revealed to him:',.3,'Allaah revealed to him:'),('nation','en','"One ant bit you, and you destroyed one of the nations that glorify Allah."',.8),
('tasbih','en','A nation. Under your feet, right now, they are glorifying Allah.',.7),
('why','en','So why put the words of an ant in the Quran?',.4,'So why put the words of an ant in the Quraan?'),('small','en','Because no voice is too small for Allah to hear.',.5,'Because no voice is too small for Allaah to hear.'),('you','en','If He heard her, He hears you too.',.8),
('send','en','Send this to someone who feels small today.',2.6)]
EQ={'koran':'quran','kuran':'quran','favour':'favor','sora':'surah','sura':'surah','sorah':'surah','gin':'jinn','sulaiman':'sulayman','soleiman':'sulayman'}
def norm(w): w=re.sub('[^a-z]','',w.lower());return EQ.get(w,w)
def arn(s): return re.sub('[^ء-ي]','',re.sub('[أإآٱ]','ا',s).replace('ى','ي').replace('ة','ه'))
def init():
    global T,R,W
    d=glob.glob(M+'/sherpa-onnx-supertonic-3*/')[0];g=lambda n:(glob.glob(d+n) or [''])[0]
    T=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=g('duration*.onnx'),text_encoder=g('text_enc*.onnx'),vector_estimator=g('vector*.onnx'),vocoder=g('vocoder*.onnx'),tts_json=g('tts.json'),unicode_indexer=g('unicode*'),voice_style=g('voice*')),num_threads=1)))
    d=glob.glob('asr/*/')[0];q=lambda n:sorted(glob.glob(d+n+'*.onnx'),key=lambda f:'int8' in f)[0]
    R=so.OfflineRecognizer.from_transducer(q('encoder'),q('decoder'),q('joiner'),d+'tokens.txt',num_threads=1)
    w=M+'/sherpa-onnx-whisper-small/small-';W=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='ar',num_threads=1)
def hear(m,x):
    s=m.create_stream();x=np.concatenate([np.zeros(11025),x,np.zeros(11025)]);y=np.interp(np.arange(0,len(x),SR/16000),np.arange(len(x)),np.convolve(x,np.hanning(5)/np.hanning(5).sum(),'same'));s.accept_waveform(16000,y.astype('f4'));m.decode_stream(s);return s.result
def take(i,seed):
    _,lang,cap,_,*sp=L[i];q=so.GenerationConfig();q.sid=9;q.num_steps=(10,12,14)[seed%3];q.speed=(.95 if lang=='en' else .85)+.02*(seed%4);q.extra={'lang':lang};a=T.generate(sp[seed%len(sp)] if sp else cap,q);x=np.array(a.samples)
    k=np.where(abs(x)>.02*abs(x).max())[0];x=x[max(0,k[0]-1300):k[-1]+4500].copy();x/=np.sqrt((x[abs(x)>.02*abs(x).max()]**2).mean())/.08;x[:400]*=np.linspace(0,1,400);x[-2500:]*=np.linspace(1,0,2500);return x
def job(i):
    _,lang,cap,*_=L[i];best=None;key='takes/'+hashlib.md5(repr(L[i]).encode()).hexdigest()
    if os.path.exists(key): return (i,)+pickle.load(open(key,'rb'))
    for seed in range(8 if lang=='ar' else 5):
        x=take(i,seed)
        if lang=='ar': h=hear(W,x).text;st=None;sc=np.mean([difflib.SequenceMatcher(None,arn(z),arn(cap)).ratio() for z in(h,hear(W,x+.002*np.random.default_rng(1).standard_normal(len(x))).text)])
        else:
            r=hear(R,x);h=r.text.lower();ws=cap.split();HH=[]
            for tok,t in zip(r.tokens,r.timestamps):
                if tok[0] in ' ▁' or not HH: HH.append([norm(tok),max(0,t-.25)])
                else: HH[-1][0]+=norm(tok)
            sm=difflib.SequenceMatcher(None,[norm(w) for w in ws],[z[0] for z in HH],False);sc=sm.ratio();st=[None]*len(ws);st[0]=0.
            for a,b,n in sm.get_matching_blocks():
                for q in range(n): st[a+q]=HH[b+q][1] if a+q else 0.
        if best is None or sc>best[0]+.001: best=(sc,h,x,st)
        if sc>.985: break
    sc,h,x,st=best;ws=cap.split();end=len(x)/SR-.1;cum=np.cumsum([0]+[len(w)+2 for w in ws]).astype(float)
    if st is None: full=cum/cum[-1]*end
    else: kn=[j for j,s in enumerate(st) if s is not None]+[len(ws)];full=np.interp(cum,cum[kn],np.maximum.accumulate([s for s in st if s is not None]+[end]))
    o=(round(float(sc),2),h,x,[[w,float(full[j]),float(full[j+1])] for j,w in enumerate(ws)]);pickle.dump(o,open(key,'wb'));return (i,)+o
if __name__=='__main__':
    os.makedirs('takes',exist_ok=True)
    with Pool(4,init) as p: res=sorted(p.imap_unordered(job,range(len(L))),key=lambda r:r[0])
    t=.25;parts=[np.zeros(int(t*SR))];D=[]
    for i,sc,h,x,ws in res:
        if sc<.985 or L[i][1]=='ar': print(sc,L[i][2],'|',h)
        D.append(dict(k=L[i][0],ar=L[i][1]=='ar',s=round(t,3),e=round(t+len(x)/SR,3),w=[[w,round(t+a,3),round(t+b,3)] for w,a,b in ws]));g=int(L[i][3]*SR);parts+=[x,np.zeros(g)];t+=(len(x)+g)/SR
    n=int(np.ceil(t));sf.write(OUT+'/narration.wav',np.concatenate(parts).astype('f4'),SR);json.dump(dict(end=n,lines=D),open(H+'/data.json','w'),ensure_ascii=False);print('seconds',n)
