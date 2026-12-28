import json,collections as C,re,unicodedata as u
N=lambda s:u.normalize('NFC',s)
U=json.load(open('q/quran-uthmani.json'))['data']['surahs']
L=[(s['number'],a['numberInSurah']) for s in U for a in s['ayahs']];ix={v:i for i,v in enumerate(L)};n={s['number']:len(s['ayahs']) for s in U}
R=[]
for l in open('q/m.txt',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)==4: R.append((*map(int,p[0].split(':')),p[1],p[3]))
T=N('اللَّه');lem=lambda m:N((re.search(r'LEM:([^|]*)',m) or [0,''])[1])
A=[r for r in R if lem(r[5])==T]; print(len(A)); V=C.Counter((r[0],r[1]) for r in A); print('verses',len(V),len(V)/6236)
print('incl allahumma',len(set(V)|{(r[0],r[1]) for r in R if lem(r[5])==N('اللَّهُمَّ')}))
for s in n:
    h=sum((s,i) in V for i in range(1,n[s]+1))
    if h/n[s]>.8: print('surah',s,h,n[s])
print('surah 58 total',sum(V[(58,i)] for i in range(1,23)))
bare=lambda t:re.sub('[^ء-ي]','',t.replace('ٱ','ا').replace('ـ',''))
W=C.OrderedDict()
for r in R: W.setdefault(r[:3],['',0]); W[r[:3]][0]+=r[4]
K=list(W); ask=[]
for i,k in enumerate(K):
    w=bare(W[k][0])
    if re.fullmatch('[وف]?يس[ءأئ]?لونك',w):
        nx=[bare(W[q][0]) for q in K[i+1:i+26]]; j=next((m for m,x in enumerate(nx) if x in('قل','فقل')),None); ask.append((k,j)); print(k,W[k][0],'qul after',j)
print('sa-alaka',[(k,W[k][0]) for k in K if re.fullmatch('[وف]?س[اأء]?لك',bare(W[k][0]))])
qs=sorted({k[:2] for k,j in ask if j is not None and k[:2]!=(79,42)}); print(len(ask),len(qs),qs)
json.dump(dict(allah=[[ix[v],c] for v,c in sorted(V.items())],first=[ix[(s,1)] for s in n],b=[ix[(s,1)] for s in n if s!=9]+[ix[(27,30)]],t9=ix[(9,1)],n27=ix[(27,30)],muj=[ix[(58,i)] for i in range(1,23)],ask=[ix[v] for v in qs],near=ix[(2,186)]),open('data.json','w'))
