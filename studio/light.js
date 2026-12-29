// The dots of light kit (glows, words that arrive one by one, Arabic written by light, beams). A film.js that starts with "// kit: light" is drawn with it.
const W=1080,H=1920,GOLD='#e3bd62',BLUE='#8fb0f0',INK='#e8eef8',DIM='#93a3bf',N=6236,K=79;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const c=cv.getContext('2d');
const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x,ss=x=>{x=cl(x);return x*x*(3-2*x)},eo=x=>1-Math.pow(1-cl(x),3),lerp=(a,b,x)=>a+(b-a)*x,win=(t,a,b,i=.6,o=.6)=>ss((t-a)/i)*(1-ss((t-b+o)/o));
const hash=i=>{let x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const spr=(r,g,b)=>{const s=document.createElement('canvas');s.width=s.height=128;const q=s.getContext('2d'),d=q.createRadialGradient(64,64,0,64,64,64);d.addColorStop(0,`rgba(255,255,255,1)`);d.addColorStop(.1,`rgba(${r},${g},${b},.85)`);d.addColorStop(.3,`rgba(${r},${g},${b},.25)`);d.addColorStop(1,`rgba(${r},${g},${b},0)`);q.fillStyle=d;q.fillRect(0,0,128,128);return s};
const SG=spr(255,205,110),SB=spr(140,180,255),SW=spr(205,222,255);
const glow=(s,x,y,r,a)=>{if(a<=.004)return;c.globalAlpha=cl(a);c.globalCompositeOperation='lighter';c.drawImage(s,x-r,y-r,2*r,2*r);c.globalCompositeOperation='source-over';c.globalAlpha=1};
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
// ---- films with a narrator (tell.py): scene times, lit captions, stars
let D,S={},ORD=[];const nw=w=>w.toLowerCase().replace(/[^a-z0-9]/g,''),LN=(k,i)=>D.lines.filter(l=>l.k===k)[i],w_=(k,w,o=0)=>{const q=D.lines.filter(l=>l.k===k).flatMap(l=>l.w).filter(q=>nw(q[0])===w)[o];if(!q)throw Error(k+' '+w);return q[1]};
const on=(t,a,b=a,i=.45,o=.45)=>win(t,S[a][0]-.1,S[b][1]+.12,i,o);
const TAU=6.28318,arc=(x,y,r,a0,a1,col,w,al)=>{if(al<=0||r<=0)return;c.globalAlpha=cl(al);c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.shadowColor=col;c.shadowBlur=14;c.beginPath();c.arc(x,y,r,a0,a1);c.stroke();c.shadowBlur=0;c.globalAlpha=1};
const ch=(s,x,y,size,col,al,blur=18,f='Amiri')=>{if(al<=0)return;c.globalAlpha=cl(al);c.font=`${size}px ${f}`;c.textAlign='center';c.textBaseline='alphabetic';c.fillStyle=col;c.shadowColor=col;c.shadowBlur=blur;c.fillText(s,x,y);c.shadowBlur=0;c.globalAlpha=1;c.textAlign='left'};
function stars(t){for(let i=0;i<420;i++){const x=hash(i+1)*W,y=(hash(i+901)*H+t*(3+5*hash(i+33)))%H,a=(.1+.32*hash(i+55))*(.65+.35*Math.sin(t*(.5+hash(i))+i)),r=.8+1.5*hash(i+77);c.globalAlpha=a*ss(t/1+.4);c.fillStyle='#9db9ea';c.fillRect(x-r,y-r,2*r,2*r)}c.globalAlpha=1}
// the spoken words, lit one by one
function caption(t){let L=null;for(const l of D.lines)if(t>=l.s-.12)L=l;if(!L||L.ar)return;const nx=D.lines[D.lines.indexOf(L)+1],end=Math.min(L.e+.55,nx?nx.s-.1:1e9),al=ss((t-L.s+.12)/.22)*(1-ss((t-end+.18)/.18));if(al<=0)return;c.font='46px SrcSerif';c.textAlign='left';c.textBaseline='alphabetic';const sp=13,wd=L.w.map(q=>c.measureText(q[0]).width),rows=[];const tot=wd.reduce((a,b)=>a+b+sp,0),n=Math.ceil(tot/860),lim=Math.min(900,tot/n+130);let r=[],s=0;wd.forEach((v,i)=>{if(s+v>lim&&r.length){rows.push([r,s]);r=[];s=0}r.push(i);s+=v+sp});rows.push([r,s]);
  rows.forEach(([ix,sw],k)=>{let x=540-(sw-sp)/2;ix.forEach(i=>{const q=L.w[i],p=ss((t-q[1]+.06)/.16),now=t>=q[1]-.05&&t<q[2]+.05;c.globalAlpha=al*lerp(.28,1,p);c.fillStyle=now?GOLD:INK;c.shadowColor=GOLD;c.shadowBlur=now?20:0;c.fillText(q[0],x,1462+k*62);c.shadowBlur=0;x+=wd[i]+sp})});c.globalAlpha=1}
const ref=(s,y,t,at,al)=>text(s,540,y,22,{f:'u',t,at,col:GOLD,al,ls:4,gap:.03});
async function init(d){document.body.style.margin=0;document.body.append(cv);D=d;for(const l of d.lines){if(!S[l.k]){S[l.k]=[l.s,l.e];ORD.push(l.k)}S[l.k][1]=l.e}ORD.forEach((k,i)=>{if(ORD[i+1])S[k][1]=Math.max(S[k][1],S[ORD[i+1]][0]-.12)});await Promise.all([...document.fonts].map(f=>f.load()))}
