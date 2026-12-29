"""Narration: Kokoro (Apache-2.0) stock voice. usage: voice.py <workdir> [en]  -> v_<id>.wav + timeline.json"""
import json,sys,os,numpy as np,onnxruntime as ort,soundfile as sf,espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path());EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer.backend import EspeakBackend
W=sys.argv[1];here=os.path.dirname(os.path.abspath(__file__));EN='en' in sys.argv[2:];VOICE='af_heart' if EN else 'hf_alpha';SPEED=.88 if EN else .93;GAP=.2
be=EspeakBackend('en-us' if EN else 'hi',preserve_punctuation=True,with_stress=True,language_switch='remove-flags')
vocab=json.load(open(f'{W}/k/tokenizer.json'))['model']['vocab']
voice=np.fromfile(f'{W}/k/{VOICE}.bin',dtype=np.float32).reshape(-1,1,256)
s=ort.InferenceSession(f'{W}/k/model.onnx')
L=json.load(open(f'{here}/script{'.en' if EN else ''}.json'));t=.25
for l in L:
    ph=l.get('ph') or be.phonemize([l['say' if EN else 'hi'].replace('।','.')],strip=True)[0]
    for a,b in {'t͡ʃ':'ʧ','d͡ʒ':'ʤ','tʃ':'ʧ','dʒ':'ʤ','...':'…'}.items(): ph=ph.replace(a,b)
    if EN:
        for a,b in [('eɪ','A'),('aɪ','I'),('aʊ','W'),('oʊ','O'),('ɔɪ','Y'),('ɜːɹ','ɜɹ'),('ɜː','ɜɹ'),('ɚ','əɹ'),('əl','ᵊl'),('ɐ','ə'),('r','ɹ'),('ː','')]: ph=ph.replace(a,b)
    miss=[c for c in ph if c not in vocab]; ids=[vocab[c] for c in ph if c in vocab]
    a=s.run(None,{'input_ids':np.array([[0,*ids,0]],dtype=np.int64),'style':voice[len(ids)],'speed':np.array([l.get('speed',SPEED)],dtype=np.float32)})[0].ravel()
    k=np.where(abs(a)>.012)[0];a=a[max(0,k[0]-500):k[-1]+1900];a[-900:]*=np.linspace(1,0,900)
    a*=.115/np.sqrt(np.mean(a[abs(a)>.02]**2))
    sf.write(f'{W}/v_{l["id"]}.wav',a,24000)
    l['start']=round(t,3);t+=max(len(a)/24000+GAP,l.get('min',0));l['next']=round(t,3);print(l['id'],round(len(a)/24000,2),ph,miss)
json.dump(L,open(f'{W}/timeline.json','w'),ensure_ascii=False);print('end',t)
