// Hand-drawn explainer on a parchment page: typed title, source line, stage, word-by-word caption.
const W=1080,H=1920,FPS=30,cv=(w,h)=>{const k=document.createElement('canvas');k.width=w;k.height=h;return k};
let C0=cv(W,H),c=C0.getContext('2d');
const NAVY='#1d2748',CREAM='#faf5e6',GOLD='#b98d35',RED='#bb4a34',TEAL='#1c6d5f',OCH='#b5830f',SKIN='#f3cfa6',TC={r:RED,g:TEAL,o:OCH};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,t)=>a+(b-a)*t,ss=x=>{x=cl(x);return x*x*(3-2*x)},back=x=>{x=cl(x);const s=1.70158;return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const P2=d=>new Path2D(d),memo={};
function layer(k,fn){if(!memo[k]){const o=c,q=cv(W,H);c=q.getContext('2d');fn();c=o;memo[k]=q}return memo[k]}
// ink: fill + dark outline
function ink(p,fill,w=6,col=NAVY){if(fill){c.fillStyle=fill;c.fill(p)}if(w){c.strokeStyle=col;c.lineWidth=w;c.lineJoin=c.lineCap='round';c.stroke(p)}}
const rrect=(x,y,w,h,r)=>{const p=new Path2D();p.roundRect(x,y,w,h,r);return p},circ=(x,y,r,r2=r)=>{const p=new Path2D();p.ellipse(x,y,r,r2,0,0,7);return p};
function line(pts,w=6,col=NAVY){c.strokeStyle=col;c.lineWidth=w;c.lineJoin=c.lineCap='round';c.beginPath();pts.forEach(p=>c.lineTo(...p));c.stroke()}
function glow(x,y,r,col='255,214,110',a=.6){const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${col},${a})`);g.addColorStop(1,`rgba(${col},0)`);c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)}
const shadow=(x,y,w)=>{c.fillStyle='rgba(90,65,30,.2)';c.beginPath();c.ellipse(x,y,w,w*.11,0,0,7);c.fill()};
// put a drawing at x,y; pops in at time a, out at time b; slight hand-made wobble
let NOW=0;const POPS=new Set(); // start times, for the pop sounds
function pop(x,y,a,fn,o={}){const q=(NOW-a)/(o.d||.38);if(q<=0)return;POPS.add(a.toFixed(2));let k=back(q);if(o.out&&NOW>o.out)k=1-ss((NOW-o.out)/.25);if(k<=.01)return;c.save();c.translate(x,y);c.globalAlpha*=cl(q*3)*(o.al??1);const b=Math.floor(NOW*8);c.rotate((o.rot||0)+Math.sin(b*2.4+x)*.005);c.scale(k*(o.s||1),k*(o.s||1));fn();c.restore()}
function txt(s,x,y,size,col=NAVY,al='center',font='Patrick'){c.font=(font==='Garamond'?'italic ':'')+size+'px '+font;c.textAlign=al;c.fillStyle=col;c.fillText(s,x,y)}
function tag(s,o={}){c.font=(o.size||42)+'px Patrick';const w=c.measureText(s).width+52;ink(rrect(-w/2,-37,w,70,18),o.bg||NAVY,o.line?5:0,o.line||NAVY);txt(s,0,o.dy??13,o.size||42,o.col||CREAM)}
function prophet(){c.font='44px Patrick';const a='The Prophet',w=c.measureText(a).width;c.font='46px AmiriQuran';const b=c.measureText('ﷺ').width,W2=w+b+16;ink(rrect(-W2/2-32,-44,W2+64,88,18),NAVY,5,'#d9ab4a');txt(a,-W2/2,15,44,CREAM,'left');txt('ﷺ',W2/2-b,15,46,'#f3cf7c','left','AmiriQuran')}
function stamp(s,x,y,a,rot=-.09,size=64){const q=(NOW-a)/.22;if(q<=0)return;c.save();c.translate(x,y);c.rotate(rot);const k=mix(1.9,1,ss(q));c.scale(k,k);c.globalAlpha*=cl(q);c.font=size+'px Patrick';c.letterSpacing='3px';const w=c.measureText(s).width+66;ink(rrect(-w/2,-size*.8,w,size*1.55,10),'rgba(250,245,230,.94)',7,RED);ink(rrect(-w/2+11,-size*.8+11,w-22,size*1.55-22,6),null,3,RED);txt(s,0,size*.3,size,RED);c.letterSpacing='0px';c.restore()}
function cross(r,a,col=RED){const q=(NOW-a)/.35;c.globalAlpha*=.88;if(q>0)line([[-r,-r],[mix(-r,r,cl(q*2)),mix(-r,r,cl(q*2))]],24,col);if(q>.5)line([[r,-r],[mix(r,-r,cl(q*2-1)),mix(-r,r,cl(q*2-1))]],24,col)}
function tick(r,a,ok=true){const q=cl((NOW-a)/.3);if(q<=0)return;c.save();c.scale(back(q),back(q));ink(circ(0,0,r),ok?TEAL:RED,5);if(ok)line([[-r*.42,.02*r],[-r*.1,r*.36],[r*.46,-r*.34]],r*.2,CREAM);else{line([[-r*.35,-r*.35],[r*.35,r*.35]],r*.2,CREAM);line([[r*.35,-r*.35],[-r*.35,r*.35]],r*.2,CREAM)}c.restore()}
// framed picture
function panel(x,y,w,h,fn){c.save();c.save();c.clip(rrect(x,y,w,h,34));fn();c.restore();ink(rrect(x,y,w,h,34),null,8);c.restore()}
// typed text with coloured words
function parse(s){const o=[];s.split('\n').forEach((l,i)=>{const L=[];l.split(/(\{[rgo]:[^}]*\})/).forEach(q=>{const m=/^\{([rgo]):(.*)\}$/.exec(q);if(m)L.push([m[2],TC[m[1]]]);else if(q)L.push([q,NAVY])});o.push(L)});return o}
function title(card,t,al){if(!card.title)return;const L=parse(card.title),sz=60,lh=74;c.save();c.globalAlpha*=al;c.font=sz+'px Patrick';const ws=L.map(l=>l.reduce((s,q)=>s+c.measureText(q[0]).width,0)),w=Math.max(...ws)+92,h=L.length*lh+50,y0=172;
 c.shadowColor='rgba(90,60,20,.28)';c.shadowBlur=18;c.shadowOffsetY=7;ink(rrect(W/2-w/2,y0,w,h,20),CREAM,0);c.shadowColor='transparent';ink(rrect(W/2-w/2,y0,w,h,20),null,3.5,GOLD);ink(rrect(W/2-w/2+9,y0+9,w-18,h-18,13),null,1.6,GOLD);
 let n=card.name==='ask'?999:Math.floor((t-.12)*34);L.forEach((l,i)=>{let x=W/2-ws[i]/2;for(const[s,col]of l){const p=s.slice(0,Math.max(0,n));n-=s.length;txt(p,x,y0+76+i*lh,sz,col,'left');c.font=sz+'px Patrick';x+=c.measureText(s).width}});
 if(card.ref){c.globalAlpha*=ss((t-.7)/.5);txt(card.ref,W/2+Math.max(w/2,330)-14,y0+h+48,39,'#6d6144','right','Garamond')}c.restore()}
function caption(){const y=1385,h=148;c.fillStyle=CREAM;ink(rrect(105,y,870,h,28),CREAM,3.5,GOLD);let k=null;for(const cd of CARDS)for(const l of cd.lines)for(const q of l.chunks)if(NOW>=q[0][1]-.14)k=[q,l];if(!k)return;const[q]=k,end=q[q.length-1][2],nx=NOW>end+.75;const a=ss((NOW-q[0][1]+.14)/.14)*(nx?1-ss((NOW-end-.75)/.25):1);if(a<=0)return;c.save();c.globalAlpha=a;const f=w=>w==='ﷺ'?'50px AmiriQuran':'54px Patrick',ms=q.map(w=>{c.font=f(w[0]);return c.measureText(w[0]).width}),sp=15,tot=ms.reduce((s,m)=>s+m+sp,-sp);let x=W/2-tot/2;
 q.forEach((w,i)=>{const on=NOW>=w[1]-.04&&NOW<w[2]+(i===q.length-1?.12:-.04),past=NOW>=w[1]-.04;if(on){c.fillStyle='#f3d98d';c.fill(rrect(x-9,y+37,ms[i]+18,74,12))}c.font=f(w[0]);c.textAlign='left';c.fillStyle=past?NAVY:'#b9ab8a';c.fillText(w[0],x,y+93);x+=ms[i]+sp});c.restore()}
function page(){c.fillStyle='#ecdfc0';c.fillRect(0,0,W,H);let g=c.createRadialGradient(W/2,860,120,W/2,900,1250);g.addColorStop(0,'#fbf0d2');g.addColorStop(.5,'#eee0c1');g.addColorStop(1,'#c3b18a');c.fillStyle=g;c.fillRect(0,0,W,H);const r=rng(4);for(let i=0;i<2600;i++){c.fillStyle=`rgba(${r()<.5?'120,90,40':'255,250,230'},${r()*.07})`;c.fillRect(r()*W,r()*H,1+r()*3,1+r()*3)}
 c.strokeStyle='rgba(160,125,60,.13)';c.lineWidth=2.4;for(let j=0;j<14;j++)for(let i=0;i<8;i++){const x=110+i*145+(j%2)*0,y=60+j*145;c.save();c.translate(x-20,y);for(const a of[0,Math.PI/4]){c.save();c.rotate(a);c.strokeRect(-25,-25,50,50);c.restore()}c.translate(72,72);c.rotate(Math.PI/4);c.beginPath();c.moveTo(-15,0);c.lineTo(15,0);c.moveTo(0,-15);c.lineTo(0,15);c.stroke();c.restore()}
 ink(P2('M74,74 H410 C470,74 480,44 540,42 C600,44 610,74 670,74 H1006 Q1044,74 1044,112 V1846 Q1044,1884 1006,1884 H74 Q36,1884 36,1846 V112 Q36,74 74,74Z'),null,3.5,GOLD);ink(P2('M76,90 H1004 Q1028,90 1028,116 V1842 Q1028,1868 1004,1868 H76 Q52,1868 52,1842 V116 Q52,90 76,90Z'),null,1.3,'rgba(185,141,53,.55)');
 const star=(x,y,q,col=GOLD)=>{c.fillStyle=col;c.save();c.translate(x,y);for(const a of[0,Math.PI/4]){c.save();c.rotate(a);c.fillRect(-q,-q,2*q,2*q);c.restore()}c.restore()};star(540,42,8);for(const[x,y]of[[36,1884],[1044,1884]])star(x,y,7);
 for(const[x,y,sx,sy]of[[60,98,1,1],[1020,98,-1,1],[60,1860,1,-1],[1020,1860,-1,-1]]){c.save();c.translate(x,y);c.scale(sx,sy);ink(P2('M6,70 Q8,8 70,6'),null,2,GOLD);ink(P2('M10,10 Q46,14 46,46 Q14,46 10,10Z'),'rgba(217,171,74,.55)',2,GOLD);star(60,60,5);c.restore()}
 // vine, hanging lantern
 ink(P2('M44,150 C120,96 190,140 262,104'),null,4,'#6f8a55');[[84,122,-1],[120,121,.6],[156,122,-1],[194,122,.6],[228,115,-1]].forEach(([x,y,a])=>{c.save();c.translate(x,y);c.rotate(a);ink(P2('M0,0 Q16,-16 44,0 Q16,14 0,0Z'),'#a3b985',2.4,'#6f8a55');c.restore()});
 line([[190,1602],[890,1602]],2.4,GOLD);for(const x of[190,540,890])star(x,1602,6);for(const x of[430,650]){ink(P2(`M${x-28},1624 V1580 Q${x-28},1552 ${x},1540 Q${x+28},1552 ${x+28},1580 V1624`),'rgba(245,232,200,.8)',3,GOLD);line([[x,1542],[x,1566]],2,GOLD);ink(P2(`M${x},1566 Q${x+12},1584 ${x},1592 Q${x-12},1584 ${x},1566Z`),'#e9b64a',2,GOLD)}}
function dust(){for(let i=0;i<16;i++){const r=rng(i+50),x=80+r()*920+Math.sin(NOW*.5+i)*14,y=((1300-NOW*(6+r()*10)+r()*1000)%900+900)%900+440;c.fillStyle=`rgba(205,150,50,${.25+.3*Math.sin(NOW*1.4+i)})`;c.save();c.translate(x,y);const q=2+r()*4;for(const a of[0,.78]){c.save();c.rotate(a);c.fillRect(-q,-q,2*q,2*q);c.restore()}c.restore()}}
let CUR=null;const nrm=w=>w.toLowerCase().replace(/[^a-z]/g,'');
// time of a spoken word in the current card: say(line index, word, nth)
function say(i,w,n=0){let k=0;for(const q of CUR.lines[i].chunks.flat())if(nrm(q[0])===w&&k++===n)return q[1];throw Error(CUR.name+' line '+i+' has no word '+w)}
const A={};
function frame(n){NOW=n/FPS;c=C0.getContext('2d');c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;let i=0;CARDS.forEach((k,j)=>{if(NOW>=k.start)i=j});CUR=CARDS[i];const next=CARDS[i+1]?.start??END+9,t=NOW-CUR.start;
 c.drawImage(layer('page',page),0,0);if(CUR.name!=='ayah')dust(); // no specks near Arabic letters: a dot can change a word
 const last=CUR.name==='last';if(!last)caption();
 if(last){c.globalAlpha=ss(t/.6);c.fillStyle='#f3e8cb';c.fillRect(0,0,W,H);c.globalAlpha=1}
 const out=last?1:1-ss((NOW-next+.2)/.2);c.save();c.globalAlpha=out;A[CUR.name]?.(t,next-CUR.start);c.restore();title(CUR,t,out*(i?ss(t/.15):1));
 return C0.toDataURL('image/jpeg',.93).split(',')[1]}
