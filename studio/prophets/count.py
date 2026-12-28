"""Counts for the prophets film. Run in the folder that holds q/m.txt (Quranic Arabic Corpus) and q/quran-uthmani.json (Tanzil)."""
import json,re,collections as C,unicodedata as u,sys
N=lambda s:u.normalize('NFC',s)
U=json.load(open('q/quran-uthmani.json'))['data']['surahs'];L=[(s['number'],a['numberInSurah']) for s in U for a in s['ayahs']];ix={v:i for i,v in enumerate(L)};ar={(s['number'],a['numberInSurah']):a['text'] for s in U for a in s['ayahs']}
P=C.defaultdict(C.Counter);sk=lambda t:re.sub('[^ء-ي ]','',N(t).replace('ٱ','ا').replace('ـ','').replace('ى','ي'))
for l in open('q/m.txt',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)==4 and 'PN' in p[3].split('|'): s,a,*_=map(int,p[0].split(':'));P[N(re.search(r'LEM:([^|]*)',p[3])[1])][(s,a)]+=1
names=['آدَم','إِدْرِيس','نُوح','هُود','صالِح','إِبْراهِيم','لُوط','إِسْماعِيل','إِسْحاق','يَعْقُوب','يُوسُف','أَيُّوب','شُعَيْب','مُوسَى','هارُون','KIFL','داوُد','سُلَيْمان','إِلْياس','الْيَسَع','يُونُس','زَكَرِيّا','يَحْيَى','عِيسَى','مُحَمَّد']
first=[]
for n in names:   # Hud: the same word means Jews in 2:111, so his first verse is given
    v={'KIFL':(21,85),'هُود':(7,65)}.get(n) or min(P[N(n)]);first.append(ix[v]);print(n,v,sum(P[N(n)].values()),'| '+ar[v][:0])
print('kifl',[v for v in ar if 'الكفل' in sk(ar[v])])
nab=[v for v in L if re.search('ي[ا]?ايها النبي|يأيها النبي',sk(ar[v]))];ras=[v for v in L if re.search('ي[ا]?ايها الرسول|يأيها الرسول',sk(ar[v]))]
print('O Prophet',len(nab),nab,'O Messenger',len(ras),ras,'O Muhammad',[v for v in L if re.search('(^| )يا? ?محمد',sk(ar[v]))])
S=lambda n:[[ix[v],c] for v,c in sorted(P[N(n)].items())]
json.dump(dict(first=first,musa=S('مُوسَى'),muh=S('مُحَمَّد'),nab=[[ix[v],1] for v in nab],ras=[[ix[v],1] for v in ras],raise_=ix[(94,4)]),open(sys.argv[1],'w'))
