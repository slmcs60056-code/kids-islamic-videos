// The ridge kit: a 3D landscape made only of white lines on black, with typewriter titles. A film.js that starts with "// kit: ridge" is drawn with it.
// The film supplies height(r,ang,x,y,t), lit(t) (which rings glow), cam(t) and draw(t).
const W=1080,H=1920,BG='#0b0909',INK='#f1ede4',DIM='#8f8a82',GOLD='#e6bd62',TAU=6.28318;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const c=cv.getContext('2d');
const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x,ss=x=>{x=cl(x);return x*x*(3-2*x)},eo=x=>1-Math.pow(1-cl(x),3),lerp=(a,b,p)=>a+(b-a)*p,win=(t,a,b,i=.3,o=.25)=>ss((t-a)/i)*(1-ss((t-b+o)/o));
const hash=(i,j=0)=>{const s=Math.sin(i*127.1+j*311.7+11.7)*43758.5453;return s-Math.floor(s)},vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),u=ss(x-i),v=ss(y-j);return lerp(lerp(hash(i,j),hash(i+1,j),u),lerp(hash(i,j+1),hash(i+1,j+1),u),v)};
let D,S={},ORD=[];const LN=(k,i)=>D.lines.filter(l=>l.k===k)[i],LS=(k,i=0)=>LN(k,i).s,LE=(k,i=0)=>LN(k,i).e,nw=w=>w.toLowerCase().replace(/[^a-z0-9]/g,''),w_=(k,w,o=0)=>{const q=D.lines.filter(l=>l.k===k).flatMap(l=>l.w).filter(q=>nw(q[0])===w)[o];if(!q)throw Error(k+' '+w);return q[1]};
const on=(t,k,o=.25)=>win(t,S[k][0]-.12,S[k][1],.25,o);
// camera: [yaw, pitch, distance, look x, look y, look z, screen y of the target]
let CM;const setCam=a=>{const[y,p,d,tx,ty,tz,sy]=a;CM={cy:Math.cos(y),sy:Math.sin(y),cp:Math.cos(p),sp:Math.sin(p),d,tx,ty,tz,oy:sy}};
const P=(x,y,z)=>{x-=CM.tx;y-=CM.ty;z-=CM.tz;const a=x*CM.cy-y*CM.sy,b=x*CM.sy+y*CM.cy,dep=b*CM.cp-z*CM.sp+CM.d,up=b*CM.sp+z*CM.cp,f=1500/Math.max(.12,dep);return[540+a*f,CM.oy-up*f,dep]};
const NX=96,NY=118,X1=1.42,Y1=1.32;
// one half of the land (side -1 or 1), folded about the middle line by angle f
function half(side,f,t,al){const cf=Math.cos(f),sf=Math.sin(f),G=lit(t),rows=[];
  for(let j=0;j<=NY;j++){const y=lerp(Y1,-Y1,j/NY),pts=[],lt=[];for(let i=0;i<=NX;i++){const x0=X1*i/NX,r=Math.hypot(x0,y),z0=height(r,Math.atan2(y,x0*side),x0*side,y,t),x=(x0*cf-z0*sf)*side,z=x0*sf+z0*cf;pts.push(P(x,y,z));lt.push(glowAt(G,r,side))}rows.push({pts,lt,d:pts[0][2]+pts[NX][2]+pts[NX>>1][2]})}
  const seq=rows.map((_,i)=>i);if(rows[0].d<rows[NY].d)seq.reverse();const st=seq[1]-seq[0];
  seq.forEach((j,n)=>{const q=rows[j];if(n+1<seq.length){const b=rows[j+st];c.beginPath();q.pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));for(let i=NX;i>=0;i--)c.lineTo(b.pts[i][0],b.pts[i][1]+1.5);c.closePath();c.globalAlpha=al;c.fillStyle=BG;c.fill()}
    line(q,al)})}
function line(q,al){c.strokeStyle=INK;c.lineJoin='round';const f=cl(2.6/(q.d/3),.5,1.5);c.globalAlpha=al*BASE*cl(f,.5,1);c.lineWidth=1.5*f;c.beginPath();q.pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke();
  let s=-1;for(let i=0;i<=NX+1;i++){const v=i<=NX&&q.lt[i]>.06;if(v&&s<0)s=i;if(!v&&s>=0){let m=0;c.beginPath();for(let k=s;k<i;k++){const p=q.pts[k];m=Math.max(m,q.lt[k]);k>s?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1])}c.globalAlpha=al*m;c.lineWidth=3.1*f;c.stroke();s=-1}}c.globalAlpha=1}
let BASE=.4;const land=(f,t,al=1)=>{if(al<=0)return;half(-1,0,t,al);half(1,f,t,al)};
// titles: words arrive one by one, like type
const FT={b:'MonoB',r:'MonoR',a:'Amiri'};
function T(str,y,size,t,at,{out=1e9,f='b',col=INK,x=540,lh=1.18,ls=0,gap=.07,al=1,align=0}={}){const o=al*(1-ss((t-out)/.2));if(o<=0||t<at)return;c.font=`${size}px ${FT[f]}`;c.letterSpacing=ls+'px';c.textAlign='left';c.textBaseline='alphabetic';let n=0;str.split('\n').forEach((l,k)=>{const w=c.measureText(l).width-ls;let X=align<0?x:align>0?x-w:x-w/2;l.split(/(?<= )/).forEach(q=>{const p=ss((t-at-n++*gap)/.22);if(p>0){c.globalAlpha=o*p;c.fillStyle=col;c.fillText(q,X,y+k*size*lh)}X+=c.measureText(q).width})});c.letterSpacing='0px';c.globalAlpha=1}
// Arabic, word by word from the right; words marked 1 stay bright and get a line under them
function AR(rows,y,size,t,at,dur,{out=1e9,lh=1.7,al=1}={}){const o=al*(1-ss((t-out)/.2));if(o<=0||t<at)return;c.font=`${size}px Amiri`;c.textAlign='right';c.textBaseline='alphabetic';const N=rows.flat().length;let n=0;c.direction='rtl';rows.forEach((r,k)=>{const g=size*.24,wd=r.map(q=>c.measureText(q[0]).width),tw=wd.reduce((a,b)=>a+b,0)+g*(r.length-1);let X=540+tw/2;r.forEach((q,i)=>{const p=ss((t-at-n++/N*dur)/.35),h=ss((t-at-dur-.2)/.4);if(p>0){c.globalAlpha=o*p*(q[1]?1:lerp(1,.55,h));c.fillStyle=INK;c.fillText(q[0],X,y+k*size*lh);if(q[1]&&h>0){c.globalAlpha=o*h;c.fillRect(X-wd[i]*h,y+k*size*lh+size*.5,wd[i]*h,4)}}X-=wd[i]+g})});c.direction='ltr';c.globalAlpha=1}
const link=(x0,y0,p,t,at,{out=1e9,col=INK,al=1}={})=>{const q=ss((t-at)/.4),o=al*(1-ss((t-out)/.2));if(q<=0||o<=0)return;c.globalAlpha=.8*o;c.strokeStyle=col;c.lineWidth=2.2;c.beginPath();c.moveTo(x0,y0);c.lineTo(lerp(x0,p[0],q),lerp(y0,p[1],q));c.stroke();c.globalAlpha=1};
const spot=(x,y,r,a,rgb='255,250,235')=>{if(a<=0)return;const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(255,255,255,${a})`);g.addColorStop(.12,`rgba(${rgb},${a*.8})`);g.addColorStop(.4,`rgba(${rgb},${a*.18})`);g.addColorStop(1,`rgba(${rgb},0)`);c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)};
const path3=(K,t)=>{if(t<=K[0][0])return K[0].slice(1);for(let i=1;i<K.length;i++)if(t<K[i][0]){const p=ss((t-K[i-1][0])/(K[i][0]-K[i-1][0]));return K[i].slice(1).map((v,j)=>lerp(K[i-1][j+1],v,p))}return K[K.length-1].slice(1)};
function frame(t){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.fillStyle=BG;c.fillRect(0,0,W,H);draw(t);const q=ss((t-D.end+.7)/.6);if(q>0){c.globalAlpha=q;c.fillStyle=BG;c.fillRect(0,0,W,H);c.globalAlpha=1}}
async function init(d){document.body.style.margin=0;document.body.append(cv);D=d;for(const l of d.lines)if(!S[l.k]){S[l.k]=[l.s];ORD.push(l.k)}ORD.forEach((k,i)=>S[k][1]=i+1<ORD.length?S[ORD[i+1]][0]-.05:d.end+1);await Promise.all([...document.fonts].map(f=>f.load()));setup()}
