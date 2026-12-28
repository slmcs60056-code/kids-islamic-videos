// "The whole Quran at once": every dot is a verse. frame(t) draws one moment and depends on t only.
const W=1080,H=1920,GOLD='#e3bd62',BLUE='#8fb0f0',INK='#e8eef8',DIM='#93a3bf',N=6236,K=79,END=57;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const c=cv.getContext('2d');
const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x,ss=x=>{x=cl(x);return x*x*(3-2*x)},eo=x=>1-Math.pow(1-cl(x),3),lerp=(a,b,x)=>a+(b-a)*x,win=(t,a,b,i=.6,o=.6)=>ss((t-a)/i)*(1-ss((t-b+o)/o));
const hash=i=>{let x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const spr=(r,g,b)=>{const s=document.createElement('canvas');s.width=s.height=128;const q=s.getContext('2d'),d=q.createRadialGradient(64,64,0,64,64,64);d.addColorStop(0,`rgba(255,255,255,1)`);d.addColorStop(.1,`rgba(${r},${g},${b},.85)`);d.addColorStop(.3,`rgba(${r},${g},${b},.25)`);d.addColorStop(1,`rgba(${r},${g},${b},0)`);q.fillStyle=d;q.fillRect(0,0,128,128);return s};
const SG=spr(255,205,110),SB=spr(140,180,255),SW=spr(205,222,255);
const glow=(s,x,y,r,a)=>{if(a<=.004)return;c.globalAlpha=cl(a);c.globalCompositeOperation='lighter';c.drawImage(s,x-r,y-r,2*r,2*r);c.globalCompositeOperation='source-over';c.globalAlpha=1};
const sceneAt=[0,4.4,9,18.6,27.2,40.2,53.4];
// where the block of verses sits: [top, size]
const cam=t=>{const P=[[0,600,660],[8.6,600,660],[9.4,690,780],[13,690,780],[14,690,660],[18.2,690,660],[19.2,690,780],[23,690,780],[24,690,660],[27,690,660],[28,620,720],[40,620,720],[41,760,660],[46.2,760,660],[47,870,600],[60,870,600]];let i=0;while(i<P.length-2&&t>=P[i+1][0])i++;const f=ss((t-P[i][0])/(P[i+1][0]-P[i][0]));return{y:lerp(P[i][1],P[i+1][1],f),z:lerp(P[i][2],P[i+1][2],f)}};
let G;const pos=i=>{const q=G.z/K;return[540+G.z/2-(i%K+.5)*q,G.y+(Math.floor(i/K)+.5)*q]};
const scan=(t,a,b)=>cl((t-a)/(b-a));                                   // 0..1 down the block
const hit=(i,a,b)=>a+(Math.floor(i/K)+hash(i)*.8)/K*(b-a);            // when the line of light reaches a verse
const beam=(p,col,al)=>{if(al<=0)return;const y=G.y+p*G.z,x0=540-G.z/2-60,w=G.z+120;c.save();c.globalAlpha=al;c.globalCompositeOperation='lighter';
  let g=c.createLinearGradient(0,y-46,0,y+46);const [r,q,b]=col;g.addColorStop(0,`rgba(${r},${q},${b},0)`);g.addColorStop(.5,`rgba(${r},${q},${b},.5)`);g.addColorStop(1,`rgba(${r},${q},${b},0)`);c.fillStyle=g;c.fillRect(x0,y-46,w,92);
  g=c.createLinearGradient(x0,0,x0+w,0);g.addColorStop(0,`rgba(${r},${q},${b},0)`);g.addColorStop(.5,'rgba(255,255,255,1)');g.addColorStop(1,`rgba(${r},${q},${b},0)`);c.fillStyle=g;c.fillRect(x0,y-1.5,w,3);c.restore();glow(col[0]>200?SG:SW,540+Math.sin(p*17)*G.z*.45,y,46,al)};
const F={d:'Marcellus',s:'SrcSerif',i:'SerifItalic',u:'Inter',a:'Amiri'};
// words that arrive one after another; {g:gold} {b:blue}
function text(str,x,y,size,o={}){const{f='s',t=9,at=0,col=INK,al=1,gap=.09,lh=1.35,ls=0}=o;if(al<=0)return;c.font=`${size}px ${F[f]}`;c.letterSpacing=ls+'px';c.textAlign='left';c.textBaseline='alphabetic';let n=0;
  str.split('\n').forEach((L,k)=>{const ws=[];let cur=col;L.split(/(\{[gb]:|\})/).forEach(p=>{if(p=='{g:')cur=GOLD;else if(p=='{b:')cur=BLUE;else if(p=='}')cur=col;else if(p)ws.push([p,cur])});
    const tw=ws.reduce((s,w)=>s+c.measureText(w[0]).width,0);let X=x-(tw-ls)/2;ws.forEach(([p,cc])=>p.split(/(?<= )/).forEach(w=>{const a=ss((t-at-n*gap)/.55);n++;if(a>0){c.globalAlpha=a*al;c.fillStyle=cc;if(cc!=col||f=='d'){c.shadowColor=cc;c.shadowBlur=cc!=col?22:12}c.fillText(w,X,y+k*size*lh+(1-a)*12);c.shadowBlur=0}X+=c.measureText(w).width}))});c.globalAlpha=1;c.letterSpacing='0px'}
// Arabic written from right to left by a soft edge of light
const off=document.createElement('canvas');off.width=W;off.height=330;const oc=off.getContext('2d');
function arabic(rows,y,size,o={}){const{t=9,at=0,dur=1.6,al=1,lh=1.75,x=540}=o;if(al<=0)return;let tot=0;const M=rows.map(r=>{oc.font=`${size}px Amiri`;const w=r.map(q=>oc.measureText(q[0]).width),g=size*.24,s=w.reduce((a,b)=>a+b,0)+g*(w.length-1);tot+=s;return{r,w,g,s}});let done=0;
  M.forEach((m,k)=>{const a=at+done/tot*dur,d=m.s/tot*dur;done+=m.s;const p=(t-a)/d;if(p<=0)return;oc.clearRect(0,0,W,330);oc.font=`${size}px Amiri`;oc.direction='rtl';oc.textAlign='right';let X=x+m.s/2;m.r.forEach((q,j)=>{oc.fillStyle=q[1]||INK;oc.shadowColor=q[1]||INK;oc.shadowBlur=q[1]?26:8;oc.fillText(q[0],X,210);X-=m.w[j]+m.g});oc.shadowBlur=0;
    const e=x+m.s/2+40-(m.s+200)*cl(p);if(p<1){oc.globalCompositeOperation='destination-in';const g=oc.createLinearGradient(e,0,e+120,0);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'#000');oc.fillStyle=g;oc.fillRect(0,0,W,330);oc.globalCompositeOperation='source-over'}
    const Y=y+k*size*lh;c.globalAlpha=al;c.drawImage(off,0,Y-210);c.globalAlpha=1;if(p<1)glow(SG,e+60,Y-size*.3,90,.5*al*Math.sin(Math.PI*cl(p)))})}
const word=(ar,nm,en,x,col,t,at,al)=>{arabic([[[ar,col]]],365,84,{t,at,dur:.7,al,x});text(nm,x,438,22,{f:'u',t,at:at+.4,col,al,ls:5});if(en)text(en,x,478,30,{f:'i',t,at:at+.5,col:DIM,al})};
// rolling number
function num(v,x,y,size,col,al,dg){if(al<=0)return;c.save();c.font=`${size}px Marcellus`;c.textAlign='center';c.textBaseline='alphabetic';const cw=size*.6,sep=dg>3?size*.24:0,w=dg*cw+sep;c.beginPath();c.rect(x-w,y-size*.86,2*w,size*1.02);c.clip();c.fillStyle=col;c.shadowColor=col;c.shadowBlur=26;
  for(let d=0;d<dg;d++){const u=Math.pow(10,d),q=v/u,f=d?cl((v%u-(u-1))):v%1,b=Math.floor(q+1e-6),r=ss(f);const X=x+w/2-(d+.5)*cw-(d>2?sep:0);[[b,0],[b+1,1]].forEach(([n,j])=>{const a=al*(n>0||d==0?1:.22)*(j?r:1-r);if(a>.01){c.globalAlpha=a;c.fillText(String(n%10),X,y+(j?1-r:-r)*size*.8)}})}
  if(dg>3&&v>=1000){c.globalAlpha=al;c.fillText(',',x+w/2-3*cw-sep/2,y)}c.restore()}
const ring=(x,y,t,at,al=1)=>[0,.22].forEach(d=>{const p=(t-at-d)/2.2;if(p<=0||p>=1)return;c.globalAlpha=(1-p)*.5*al;c.strokeStyle='#bcd0f5';c.lineWidth=2;c.beginPath();c.arc(x,y,eo(p)*820,0,7);c.stroke();c.globalAlpha=1});
// light flying from a verse to a target
function fly(i,x1,y1,t,a,col){const d=.75,p=(t-a)/d;if(p<=0||p>=1)return;const[x0,y0]=pos(i),bx=lerp(x0,x1,.35)+(x0<540?-1:1)*(60+90*hash(i+5)),by=lerp(y0,y1,.6);const P=q=>{q=cl(q);q=q*q*(1.6-.6*q);const u=1-q;return[u*u*x0+2*u*q*bx+q*q*x1,u*u*y0+2*u*q*by+q*q*y1]};
  c.globalCompositeOperation='lighter';c.strokeStyle=col==GOLD?'#ffe3a6':'#cfe0ff';c.lineCap='round';let a0=P(p);for(let j=1;j<7;j++){const b=P(p-j*.03);c.globalAlpha=(1-j/7)*.6*Math.sin(Math.PI*cl(p+.08));c.lineWidth=3.4-j*.4;c.beginPath();c.moveTo(...a0);c.lineTo(...b);c.stroke();a0=b}c.globalAlpha=1;c.globalCompositeOperation='source-over';const h=P(p);glow(col==GOLD?SG:SB,h[0],h[1],15,.9*Math.sin(Math.PI*cl(p+.1)))}
const counter=(L,t,a,b)=>{let v=0;for(const[i,n]of L){const h=hit(i,a,b)+.72;v+=n*cl((t-h)/.12)}return v};
const src=(L,sz,t,a,b,al,s,fl=26)=>{for(const[i]of L){const h=hit(i,a,b);if(t<h)continue;const[x,y]=pos(i),f=Math.exp(-(t-h)*2.6);glow(s,x,y,sz+fl*f,al*(.75+.25*Math.sin(t*2+i)))}};
let bg,noise;function back(t){if(!bg){bg=document.createElement('canvas');bg.width=W;bg.height=H;const q=bg.getContext('2d');q.fillStyle='#030a16';q.fillRect(0,0,W,H);const g=q.createRadialGradient(540,900,0,540,900,1050);g.addColorStop(0,'#0a2145');g.addColorStop(.45,'#06142b');g.addColorStop(1,'#030a16');q.fillStyle=g;q.fillRect(0,0,W,H);
    const d=q.getImageData(0,0,W,H);for(let i=0;i<d.data.length;i+=4){const n=(hash(i*.37)-.5)*7;d.data[i]+=n;d.data[i+1]+=n;d.data[i+2]+=n}q.putImageData(d,0,0)}c.drawImage(bg,0,0)}
let D,near;const Z=x=>x.map(i=>[i,1]);let FIRST,BIS;
function dots(t){const form=t<4.6,out=win(t,-1,55,.1,1.6),dim=1-.55*win(t,29.6,40.6,1,1)-.35*win(t,46.4,60,1.2,.1);const q=G.z/K,r=q*.2;const gather=t>53.4;
  for(let i=0;i<N;i++){let[x,y]=pos(i);const row=Math.floor(i/K);let a=.34+.1*Math.sin(t*1.3+i*.7)*hash(i),R=r;
    if(form){const at=.2+row/K*2.3+hash(i)*.45,p=eo((t-at)/1.1),an=hash(i+9)*6.283,ds=420+700*hash(i+3);if(p<1){x+=Math.cos(an+(1-p)*.9)*ds*(1-p);y+=Math.sin(an+(1-p)*.9)*ds*(1-p)+120*(1-p)}a=lerp(.25,a,p)+1.0*Math.exp(-Math.pow((t-at-1)/.3,2))*.75;R=r*(1+.5*(1-p))}
    if(t>40.8&&t<60){const[nx,ny]=pos(near),d=Math.hypot(x-nx,y-ny),w=(t-47.1)*330;if(w>0&&w<1500)a+=.75*Math.exp(-Math.pow((d-w)/46,2))*Math.exp(-(t-47.1)*.35);const w2=(t-50.1)*330;if(w2>0)a+=.6*Math.exp(-Math.pow((d-w2)/46,2))}
    if(gather){const p=ss((t-53.4-hash(i)*.5)/1.1);x=lerp(x,540,p)+Math.sin(p*3.1)*(hash(i+2)-.5)*320;y=lerp(y,900,p)+Math.sin(p*3.1)*(hash(i+4)-.5)*320;a=(a+.3)*(1-p*p)}
    a*=dim*out;if(a<.01)continue;c.globalAlpha=cl(a);c.fillStyle=a>.6?'#dfeaff':'#7fa2dd';c.fillRect(x-R,y-R,2*R,2*R)}c.globalAlpha=1;
  const g=c.createRadialGradient(540,G.y+G.z/2,0,540,G.y+G.z/2,G.z*.8);g.addColorStop(0,`rgba(40,95,190,${.13*dim*out*ss(t/3)})`);g.addColorStop(1,'rgba(40,95,190,0)');c.globalCompositeOperation='lighter';c.fillStyle=g;c.fillRect(0,0,W,H);c.globalCompositeOperation='source-over'}
const mark=(i,label,t,at,al,below)=>{const[x,y]=pos(i),p=ss((t-at)/.6)*al;if(p<=0)return;glow(SG,x,y,44+8*Math.sin(t*3),p);c.globalAlpha=p;c.strokeStyle=GOLD;c.lineWidth=2;c.beginPath();c.arc(x,y,13+5*Math.sin(t*3),0,7);c.stroke();c.globalAlpha=1;if(label)text(label,cl(x,220,860),y+(below?50:-34),22,{f:'u',t,at,col:GOLD,al,ls:3})};
function frame(t){G=cam(t);c.globalAlpha=1;back(t);dots(t);
  {const a=win(t,-1,4.5,.1,.6);text('What if you could see\nthe whole Quran at once?',540,400,66,{f:'d',t,at:.15,al:a,gap:.17})}
  {const a=win(t,4.4,8.9);text('Every light is one verse.\n{g:6,236} in all.',540,410,50,{t,at:4.6,al:a});mark(0,'AL-FATIHAH 1:1',t,5.4,a);if(t>5.6&&t<9.4)for(let j=0;j<150;j++){const i=Math.floor(hash(j+700)*N),h=5.7+i/N*2.1,q=t-h;if(q>0)glow(SG,...pos(i),6+20*Math.exp(-q*3),a*(.45+.55*Math.exp(-q*2)))}}
  {// 1 surahs = bismillahs
   const A=9.9,B=12.7,a=win(t,9,18.5,.5,.6),X=290,Y=790;if(a>0){word('سُورَة','SURAHS','chapters of the Quran',X,GOLD,t,9.2,a);word('بِسْمِ ٱللَّهِ','BISMILLAH','“In the name of Allah…”',Y,BLUE,t,9.5,a);
    const b=win(t,A-.2,B+.3,.3,.3),far=ss((t-13.5)/.7),x1=lerp(X,360,far),x2=lerp(Y,720,far);src(FIRST,9,t,A,B,a*(1-.55*ss((t-14.6)/.8)),SW);beam(scan(t,A,B),[140,180,255],b);
    num(counter(FIRST,t,A,B),x1,608,112,GOLD,a*ss((t-9.6)/.5),3);num(counter(BIS,t,A,B),x2,608,112,BLUE,a*ss((t-9.6)/.5),3);text('=',540,600,90,{f:'d',t,at:13.7,al:a});
    if(t<14)for(const[i]of FIRST){fly(i,x1,575,t,hit(i,A,B),GOLD)}if(t<14)for(const[i]of BIS)fly(i,x2,575,t,hit(i,A,B)+.02,BLUE);ring(540,570,t,13.8,a);
    mark(D.t9,'9:1',t,14.7,a);mark(D.n27,'27:30',t,16,a);const yb=G.y+G.z+84;text('One surah opens {g:without} it.',540,yb,40,{t,at:14.7,al:a});text('Another holds it {g:twice}.',540,yb+58,40,{t,at:16,al:a})}}
  {// 2 His name
   const A=19.4,B=22.5,a=win(t,18.6,27.1,.5,.6);if(a>0){word('ٱللَّه','ALLAH','His name in the Quran',540,GOLD,t,18.8,a);src(D.allah,8,t,A,B,a,SW,3);beam(scan(t,A,B),[140,180,255],win(t,A-.2,B+.3,.3,.3));if(t<24)for(const[i]of D.allah)if(hash(i+31)<.2)fly(i,540,580,t,hit(i,A,B),i%2?GOLD:BLUE);
    glow(SG,540,575,190,.35*win(t,A+.5,B+1.4,.6,.6)*a);num(counter(D.allah,t,A,B),540,618,124,GOLD,a*ss((t-19.1)/.5),4);ring(540,580,t,23.4,a);const yb=G.y+G.z+84;text('In {g:1,821} verses.',540,yb,42,{t,at:24.1,al:a});text('More than one in every four.',540,yb+60,42,{t,at:24.8,al:a})}}
  {// 3 Al-Mujadila
   const a1=win(t,27.2,31.6,.5,.5),a=win(t,27.2,40,.5,.7),A=28.8,B=30.2;if(a>0){text('But in only one surah\nis His name in {g:every single verse}.',540,400,50,{t,at:27.5,al:a1});
    const p0=ss((t-33.3)/1),cx=540,cy=lerp(960,395,p0),R=lerp(230,112,p0);beam(scan(t,A,B),[255,205,110],win(t,A-.2,B+.2,.3,.3)*(t<B+.2?1:0));
    D.muj.forEach((i,j)=>{const h=hit(i,A,B),[x,y]=pos(i),p=ss((t-30.5-j*.03)/1.1),an=-Math.PI/2-j/22*6.2832-(1-p)*1.2-t*.03;if(t<h)return;glow(SG,lerp(x,cx+Math.cos(an)*R,p),lerp(y,cy+Math.sin(an)*R,p),lerp(16,lerp(34,22,p0),p)+26*Math.exp(-(t-h)*3),a)});
    const cr=ss((t-31.9)/.6)*a;if(cr>0){c.globalAlpha=cr*.6;c.strokeStyle=GOLD;c.lineWidth=2;c.beginPath();c.arc(cx,cy,R,0,7);c.stroke();c.globalAlpha=1;glow(SG,cx,cy,R*1.9,.22*cr)}
    text('22 / 22',cx,cy+lerp(26,16,p0),lerp(76,44,p0),{f:'d',t,at:31.8,col:GOLD,al:a});text('SURAH AL-MUJADILA  58',cx,cy+R+70,24,{f:'u',t,at:32,col:GOLD,al:a,ls:4});ring(540,960,t,31.9,a);
    arabic([[['قَدْ',],['سَمِعَ',GOLD],['ٱللَّهُ',GOLD],['قَوْلَ'],['ٱلَّتِى'],['تُجَٰدِلُكَ']],[['فِى'],['زَوْجِهَا'],['وَتَشْتَكِىٓ',BLUE],['إِلَى'],['ٱللَّهِ']]],735,70,{t,at:34.2,dur:2.2,al:a});
    text('Certainly has {g:Allah heard} the speech of the one\nwho argues with you concerning her husband\nand {b:directs her complaint} to Allah',540,968,38,{f:'i',t,at:35,al:a,gap:.07});text('AL-MUJADILA 58:1',540,1130,22,{f:'u',t,at:36.4,col:GOLD,al:a,ls:4});text('It opens with one woman’s pain. {g:He heard her.}',540,1235,42,{t,at:36.9,al:a})}}
  {// 4 they ask, say, I am near
   const a=win(t,40.2,46.3,.5,.7),A=41.4,B=43.4,L=Z(D.ask);if(a>0){word('يَسْـَٔلُونَكَ','THEY ASK YOU','questions to the Prophet ﷺ',290,GOLD,t,40.5,a);word('قُلْ','“SAY…”','the answer He sent',790,BLUE,t,40.9,a);src(L,13,t,A,B,a,SG);beam(scan(t,A,B),[140,180,255],win(t,A-.2,B+.2,.3,.3));
    L.forEach(([i])=>{fly(i,290,560,t,hit(i,A,B),GOLD);fly(i,790,560,t,hit(i,A,B)+.25,BLUE)});text('In {g:12 verses} they ask him a question,\nand Allah tells him: {b:“Say…”}',540,600,44,{t,at:42.6,al:a})}
   const b=win(t,46.2,53.6,.5,.7);if(b>0){text('But when they ask about {g:Him}…',540,420,54,{t,at:46.3,al:b*(1-ss((t-48.5)/.5))});mark(near,'',t,46.7,b);const[nx,ny]=pos(near);glow(SG,nx,ny,150*ss((t-46.7)/1),.8*b);ring(nx,ny,t,47.1,b);
    arabic([[['وَإِذَا'],['سَأَلَكَ'],['عِبَادِى',BLUE],['عَنِّى']],[['فَإِنِّى',GOLD],['قَرِيبٌ',GOLD]]],370,88,{t,at:48.8,dur:1.8,al:b,lh:1.55});text('And when {b:My servants} ask you concerning Me,\nindeed {g:I am near}.',540,612,42,{f:'i',t,at:49.4,al:b});text('AL-BAQARAH 2:186',540,722,22,{f:'u',t,at:50.6,col:GOLD,al:b,ls:4});
    const yb=G.y+G.z+76;text('No “Say.” He answers us {g:Himself}.',540,yb,44,{t,at:51,al:b});text('Counts: Quranic Arabic Corpus, Hafs text.  English: Saheeh International.',540,yb+62,22,{f:'u',t,at:51,col:DIM,al:b*.8,gap:.01})}}
  if(t>54.2){const p=eo((t-54.5)/1.4),a=1-ss((t-56.6)/.4),x=540,y=820,R=120;ring(x,y,t,54.5);glow(SG,x,y,lerp(60,330,p),.4*a*ss((t-54.3)/.3));c.save();c.globalAlpha=a;c.strokeStyle=GOLD;c.shadowColor=GOLD;c.shadowBlur=24;c.lineWidth=7;[0,1].forEach(k=>{c.save();c.translate(x,y);c.rotate(k*Math.PI/4+(1-p)*.7);c.setLineDash([R*8*p,R*8]);c.strokeRect(-R*.86,-R*.86,R*1.72,R*1.72);c.restore()});c.setLineDash([]);c.lineWidth=3;c.beginPath();c.arc(x,y,R*.76,-1.57,-1.57+6.29*p);c.stroke();c.restore();
    arabic([[['ٱقْرَأْ']]],846,62,{t,at:55,dur:.5,al:a});text('READ IT TODAY',540,1040,54,{f:'d',t,at:55.1,al:a,ls:8,gap:.12});text('IT WAS SENT FOR YOU',540,1100,22,{f:'u',t,at:55.5,col:GOLD,al:a,ls:5})}
}
async function init(d){document.body.style.margin=0;document.body.append(cv);D=d;near=d.near;FIRST=Z(d.first);BIS=Z(d.b);await Promise.all([...document.fonts].map(f=>f.load()))}
