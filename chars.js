// الشخصيات الحية: أجزاء مصيّرة ثلاثية الأبعاد، ووجه يُرسم لحظة بلحظة
(()=>{
const B=document.currentScript.src.replace(/chars\.js.*$/,'')+'art/ch-',calm=matchMedia('(prefers-reduced-motion:reduce)'),W=330,H=367,MX=62,MT=70,MB=14,cl=(v,a,b)=>Math.min(b,Math.max(a,v)),R=Math.random;
const META=/*META*/{"de":{"neck":[145,212],"sh":[[92,238],[194,238]],"arm":[165,40],"tail":[190,320],"earL":[98,92],"earR":[200,92],"eyes":[[108,140],[184,140]],"eye":[13,17],"mouth":[146,189],"blush":[[78,174],[213,174]],"base":[143,362],"hand":[165,120],"a":{"tail":[0,0,267,352,163.1,121.2],"head":[270,0,318,340,45.6,4.4],"body":[591,0,226,257,72.5,206.2],"arm":[820,0,62,183,145.6,25.0],"earL":[885,0,96,179,66.9,16.9],"earR":[0,355,96,178,171.2,17.5]},"s":1.6,"v":"d77178"},"code":{"neck":[157,212],"sh":[[98,240],[216,240]],"arm":[165,40],"ant":[156,60],"eyes":[[125,126],[206,126]],"eye":[16,20],"mouth":[166,164],"blush":[[96,158],[232,158]],"base":[157,362],"hand":[165,121],"a":{"body":[0,0,200,293,94.4,182.5],"head":[203,0,421,239,27.5,57.5],"arm":[627,0,70,187,143.1,25.6],"ant":[700,0,57,110,138.1,0.0]},"s":1.6,"v":"bea51b"},"media":{"neck":[158,196],"sh":[[93,226],[221,226]],"arm":[165,40],"beak":[165,112],"jaw":[165,130],"eyes":[[126,118],[204,118]],"eye":[17,19],"mouth":[165,150],"blush":[[102,148],[238,148]],"base":[157,356],"hand":[165,140],"a":{"head":[0,0,376,326,42.5,1.9],"body":[379,0,245,269,80.6,188.1],"arm":[627,0,73,200,141.9,28.8],"beak":[703,0,60,96,146.2,99.4],"jaw":[766,0,40,69,152.5,119.4]},"s":1.6,"v":"018189"},"prompt":{"neck":[157,330],"sh":[[80,240],[234,240]],"arm":[165,40],"flame":[157,318],"eyes":[[147,232],[194,232]],"eye":[11,13],"mouth":[171,257],"blush":[[129,249],[213,249]],"base":[157,356],"hand":[165,112],"a":{"body":[0,0,296,552,64.4,11.9],"flame":[299,0,211,319,91.2,124.4],"arm":[513,0,46,151,150.6,32.5]},"s":1.6,"v":"68dc8c"}}/*END*/;
const IM={},img=id=>IM[id]??=(()=>{const i=new Image();i.decoding='async';i.src=B+id+'.webp'+(META[id].v?'?v='+META[id].v:'');return i})();
const INK={de:'#1d1420',code:'#7df5dc',media:'#1a1626',prompt:'#5a1f12'},BROW={de:'#7c3208',media:'#3a1a0d',prompt:'#a34a2c'};
// ---------- المشاعر ----------
const Z={hx:0,hy:0,hr:0,br:0,by:0,sq:0,al:.06,ar:.06,sl:1,sr:1,fr:0,gx:0,gy:0,lid:0,arc:0,low:0,sad:0,es:1,bw:0,ba:0,sm:.5,op:0,ro:0,mw:1,bl:.55,ear:0,tail:.35,glow:0};
const s=Math.sin,hop=(t,T,h)=>{const p=(t%T)/T;return p<.12?{by:0,sq:.09*s(p/.12*Math.PI)}:p<.82?{by:-h*s((p-.12)/.7*Math.PI),sq:-.05*s((p-.12)/.7*Math.PI)}:{by:0,sq:.11*s((p-.82)/.18*Math.PI)}};
// كل شعور دالة في الزمن، فلا توجد لقطة ثابتة
const MOOD={
idle:(t,c)=>({br:.012*s(t*.9),hr:.03*s(t*.55+c.k),al:.06+.03*s(t*1.1),ar:.06+.03*s(t*1.1+1)}),
bright:(t,c)=>({br:.02*s(t*1.5),hr:.05*s(t*1.1+c.k),sm:.9,bl:.8,ear:-.15,tail:1.2,al:.12+.07*s(t*2.2),ar:.12+.07*s(t*2.2+2)}),
listen:t=>({hr:.09+.015*s(t),es:1.07,sm:.45,ear:-.3,hx:2,tail:.5}),
talk:(t,c)=>({hr:.045*s(t*1.7),hy:1.5*s(t*3.1),sm:.65,ear:-.1,tail:.8,ar:c.tk?1.15+.35*s(t*2.6):.12,al:c.tk?.25+.18*s(t*1.9+2):.08}),
happy:t=>t<1.5?{...hop(t,.75,34),arc:1,sm:1,op:.55,al:2.35+.2*s(t*14),ar:2.35-.2*s(t*14),bl:1,ear:-.35,tail:3}:{arc:.9*(s(t*.8)>-.2),sm:1,op:.1,bl:.95,al:.2+.1*s(t*3),ar:.2-.1*s(t*3),hr:.05*s(t*2),tail:2},
cheer:t=>({...hop(t,.82,42),arc:t%3.3<2.5?1:0,sm:1,op:.75,al:2.45+.35*s(t*9),ar:2.45+.35*s(t*9+1.4),bl:1,ear:-.4,tail:4,hr:.09*s(t*3.8),br:.05*s(t*3.8),glow:1}),
dance:t=>({by:-6*Math.abs(s(t*5)),br:.09*s(t*5),hr:-.11*s(t*5),al:1.2+.9*s(t*5),ar:1.2-.9*s(t*5),arc:1,sm:1,op:.35,bl:1,tail:4,ear:-.2}),
proud:t=>({hy:-5,hr:-.05,by:-2-1.5*s(t*2),sq:-.035,al:.62,ar:.62,sl:.72,sr:.72,arc:t%4<2.6?.0:1,sm:1,bl:.9,lid:.12,ear:-.25,tail:1.4}),
sad:t=>({hy:9,hr:.05+.02*s(t*.8),by:0,sq:.045,al:.01,ar:.01,gy:.8,gx:-.2,lid:.24,sad:1,bw:-3,ba:1,sm:-.85,mw:.75,bl:.25,ear:.85,tail:.1,glow:-.6}),
worry:t=>({hr:.05*s(t*1.3),lid:.05,sad:.55,ba:.75,bw:-4,sm:-.28,mw:.7,al:.3,ar:.3,sl:.8,sr:.8,ear:.45,tail:.2,es:1.04}),
// مواساة ثم تشجيع: يتأثر أولاً، ثم يبتسم ويمد يده
kind:t=>t<1?{hy:5,hr:.06,sad:.8,ba:.9,bw:-3,sm:-.5,mw:.8,ear:.6,tail:.1,al:.05,ar:.05}:t<3.2?{hr:-.09+.03*s(t*3),hy:2*Math.abs(s(t*4)),sm:.85,sad:.18,ba:.35,ar:1.32+.12*s(t*5),al:.12,bl:.8,ear:.05,tail:1}:{hr:-.05+.03*s(t*1.2),sm:.7,ba:.15,ar:.2,al:.1,bl:.7,tail:.8},
think:(t,c)=>({hr:-.1+.02*s(t*1.1),gx:.75*s(t*.45)+.25,gy:-.85,sm:.05,mw:.55,ba:.1,bw:-3-2*s(t*1.3),ar:-2.42+.05*s(t*3),sr:c.id=='media'?.5:c.id=='prompt'?.95:.62,fr:1,al:.12,ear:-.12+.1*s(t*2),tail:.25}),
surprise:t=>({...(t<.6?hop(t,.6,22):{}),es:1.22,ro:1,op:.7,bw:-9,al:1.05+.1*s(t*18)*Math.max(0,1-t),ar:1.05,ear:-.6,sm:0,tail:2}),
laugh:t=>({arc:1,sm:1,op:.62+.25*s(t*17),by:-3*Math.abs(s(t*12)),hr:.07*s(t*5),br:.02*s(t*12),al:.35,ar:-2,sr:.55,fr:0,bl:1.1,tail:3,ear:-.1}),
wave:t=>({ar:2.35+.38*s(t*10),al:.12,hr:.08,sm:.95,op:.32,bl:.85,ear:-.25,tail:2,br:.02}),
love:t=>({arc:1,sm:1,al:-1.05,ar:-1.05,sl:.62,sr:.62,hr:.09*s(t*2.4),bl:1.25,tail:2.6,br:.04*s(t*2.4)}),
sleepy:t=>{const y=t%9;return y>6.6&&y<8.4?{ro:1,op:.95*s((y-6.6)/1.8*Math.PI),lid:.95,hy:-4,hr:-.06,ar:-2.35,sr:.6,fr:1}:{lid:.72+.2*s(t*.9),hy:6+4*s(t*.9),hr:.08,sm:.15,mw:.7,ear:.45,tail:.05,bw:2}},
point:t=>({ar:.06,al:1.55+.05*s(t*4),hr:.06,gx:-1,sm:.8,ear:-.2,tail:1}),
nod:t=>({hy:6*Math.abs(s(t*5))*(t<1.9),sm:.8,arc:t<1.9?.8:0,tail:1.2}),
shy:t=>({hr:.1,hy:4,gx:.7,gy:.6,sm:.8,bl:1.5,al:-.9,ar:-.9,sl:.6,sr:.6,tail:1.5}),
dizzy:t=>({hr:.16*s(t*4),br:.05*s(t*4),es:.85,sm:-.1,op:.25,al:.7+.3*s(t*5),ar:.7-.3*s(t*5),ear:.4,wob:1}),
angry:t=>({ba:-1,bw:4,lid:.14,sad:-.8,sm:-.45,al:.7,ar:.7,sl:.7,sr:.7,ear:.3,tail:.6})};
const DUR={cheer:[7,'bright'],happy:[4.2,'bright'],laugh:[2.6,'bright'],wave:[2.4,'bright'],love:[3.6,'bright'],surprise:[1.8,'idle'],nod:[2,'bright'],dance:[6,'bright'],dizzy:[3,'worry'],shy:[2.6,'bright'],proud:[5,'bright'],sad:[3.4,'kind'],angry:[2,'idle']};
const FX={cheer:['star',.16],love:['heart',.32],sad:['tear',1.5],worry:['sweat',1.9],think:['dots',9],sleepy:['z',1.2],surprise:['bang',9],dizzy:['swirl',.5],happy:['spark',.28,1.4],dance:['note',.5],proud:['spark',.8]};
// ---------- الحلقة ----------
const live=new Set();let run=0,last=0,mx=null,my=null,mt=0,foc=null;
addEventListener('pointermove',e=>{mx=e.clientX;my=e.clientY;mt=performance.now()},{passive:true});addEventListener('pointerdown',e=>{mx=e.clientX;my=e.clientY;mt=performance.now()},{passive:true});
const loop=n=>{if(!live.size||document.hidden){run=0;return}requestAnimationFrame(loop);if(n-last<21)return;const dt=Math.min(.05,(n-last)/1e3);last=n;for(const c of live)c.tick(dt,n)},kick=()=>{if(!run&&live.size&&!calm.matches){run=1;last=performance.now();requestAnimationFrame(loop)}};
document.addEventListener('visibilitychange',kick);
const io='IntersectionObserver'in window?new IntersectionObserver(a=>{for(const e of a){if(e.isIntersecting)live.add(e.target);else live.delete(e.target)}kick()},{rootMargin:'40px'}):null;
class Char extends HTMLElement{
 connectedCallback(){if(this.c)return this.on();this.id_=this.getAttribute('who')||'code';this.id=this.id||'';this.who=this.id_;this.k=R()*9;this.t=0;this.P={...Z};this.V={};this.parts=[];this.pn=0;this.bk=1+R()*3;this.sx=this.sy=0;this.ns=1;this.poke=0;if(this.getAttribute('mood')=='talk')this.tk=2.6;const c=this.c=document.createElement('canvas');c.setAttribute('aria-hidden','true');this.append(c);this.g=c.getContext('2d');this.set(this.getAttribute('mood')||'idle',1);
  if(this.hasAttribute('poke'))this.addEventListener('click',()=>this.tap());
  const i=img(this.who);if(i.complete&&i.naturalWidth)this.on();else i.addEventListener('load',()=>this.isConnected&&this.on(),{once:true})}
 disconnectedCallback(){live.delete(this);io?.unobserve(this)}
 on(){const w=this.clientWidth||90,d=Math.min(2.5,devicePixelRatio||1),k=this.kk=w/W;this.c.width=Math.ceil((W+MX*2)*k*d);this.c.height=Math.ceil((H+MT+MB)*k*d);this.c.style.cssText=`position:absolute;left:${-MX*k}px;top:${-MT*k}px;width:${(W+MX*2)*k}px;height:${(H+MT+MB)*k}px;pointer-events:none`;this.d=d;this.settle();if(calm.matches)return;if(io)io.observe(this);else live.add(this);kick()}
 settle(){const m=(MOOD[this.mood]||MOOD.idle)(this.mood=='kind'?2:this.mood=='happy'?2:.4,{id:this.who,k:this.k,tk:0});this.P={...Z,...m};this.draw()}
 set(m,now){if(!MOOD[m])m='idle';if(m==this.mood&&!now)return;this.mood=m;this.t=0;this.pn=0;this.once=DUR[m]||null;if(calm.matches&&this.kk)this.settle()}
 // شعور عابر ثم رجوع
 play(m,ms,then){this.set(m,1);this.once=[ms/1e3,then||this.base||'idle']}
 say(ms){this.tk=ms/1e3}
 tap(){this.poke++;clearTimeout(this.pt);this.pt=setTimeout(()=>this.poke=0,2600);this.play(this.poke>4?'dizzy':this.poke>2?'laugh':['wave','laugh','shy','surprise'][R()*4|0],this.poke>4?2600:1700);this.dispatchEvent(new CustomEvent('poke',{detail:this.poke}))}
 tick(dt,n){this.t+=dt;if(this.once&&this.t>this.once[0]){const x=this.once[1];this.set(x,1)}if(this.tk>0)this.tk-=dt;const t=this.t,q={...Z,...MOOD[this.mood](t,{id:this.who,k:this.k,tk:this.tk>0})},P=this.P,V=this.V;
  // النظر: المؤشر، أو ما يشير إليه الدرس، أو نظرات عفوية
  if(!('gx'in MOOD[this.mood](t,{id:this.who,k:0}))){const r=this.getBoundingClientRect(),X=r.left+r.width/2,Y=r.top+r.height*.36;let tx,ty;const f=foc?.isConnected?foc.getBoundingClientRect():null;if(f&&f.width){tx=f.left+f.width/2;ty=f.top+f.height/2}else if(mx!=null&&n-mt<2600){tx=mx;ty=my}if(tx!=null){const a=tx-X,b=ty-Y,l=Math.hypot(a,b)||1,m=Math.min(1,l/170);q.gx=a/l*m;q.gy=b/l*m}else{this.ns-=dt;if(this.ns<0){this.ns=.8+R()*2.6;const c=R()<.45;this.sx=c?0:R()*1.6-.8;this.sy=c?0:R()*1-.45}q.gx=this.sx;q.gy=this.sy}}
  // رمش
  this.bk-=dt;let bl=0;if(this.bk<0){const p=-this.bk/.17;if(p>=1)this.bk=R()<.16?.12:1.6+R()*3.4;else bl=s(p*Math.PI)}
  if(this.tk>0&&!q.ro){const e=Math.abs(s(t*11+this.k))*.55+Math.abs(s(t*17.3))*.35;q.op=Math.max(q.op*.4,e*.8);q.sm=Math.max(q.sm,.25)}
  // نوابض: لا انتقال مفاجئ بين المشاعر
  for(const k in Z){const f=k=='by'||k=='sq'?[620,38]:k=='op'?[700,46]:k=='gx'||k=='gy'?[420,38]:k=='al'||k=='ar'||k=='hr'?[190,17]:[170,22],v=V[k]||0,a=(q[k]-P[k])*f[0]-v*f[1],nv=v+a*dt;V[k]=nv;P[k]+=nv*dt}
  this.b=bl;this.wob=q.wob;this.fx(dt,t);this.draw()}
 fx(dt,t){const f=FX[this.mood];if(f&&(!f[2]||t<f[2])){this.pn-=dt;if(this.pn<=0){this.pn=f[1]*(.8+R()*.5);const m=META[this.who],k=f[0],e=m.eyes[R()*2|0];
   this.parts.push(k=='tear'?{k,x:e[0]+4,y:e[1]+16,vx:0,vy:30,g:60,l:1.1}:k=='sweat'?{k,x:m.eyes[1][0]+46,y:m.eyes[1][1]-34,vx:6,vy:26,g:20,l:1.1}:k=='z'?{k,x:248,y:70,vx:14,vy:-26,l:2.2,s:.7+R()*.5}:k=='dots'||k=='bang'?{k,x:k=='bang'?165:276,y:k=='bang'?-26:34,vx:0,vy:0,l:k=='bang'?1.3:99}:k=='swirl'?{k:'star',x:165+90*s(t*5),y:18+16*Math.cos(t*5),vx:0,vy:0,l:.5,s:.7}:{k,x:165+(R()*2-1)*150,y:40+R()*150,vx:(R()*2-1)*24,vy:-34-R()*46,g:k=='star'?46:0,l:1+R()*.6,s:.7+R()*.7,r:R()*6,c:['#ffc02e','#ff6b5e','#38c6b4','#7c8cff'][R()*4|0]})}}
  this.parts=this.parts.filter(p=>{p.l-=dt;p.a=(p.a||0)+dt;p.vy+=(p.g||0)*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;return p.l>0&&!((p.k=='dots'||p.k=='bang')&&FX[this.mood]?.[0]!=p.k)})}
 draw(){const st=this.st===undefined?this.st=this.querySelector('img'):this.st;const g=this.g,I=img(this.who),M=META[this.who],P=this.P,k=this.kk*this.d;if(!I.naturalWidth||!k)return;if(st){st.remove();this.st=null}g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,this.c.width,this.c.height);g.setTransform(k,0,0,k,MX*k,MT*k);g.imageSmoothingQuality='high';
  const bx=M.base[0],byy=M.base[1],lay=n=>{const a=M.a[n];if(a)g.drawImage(I,a[0],a[1],a[2],a[3],a[4],a[5],a[2]/M.s,a[3]/M.s)},t=performance.now()/1e3+this.k,br=calm.matches?0:s(t*2.1)*.009;
  // ظل
  g.save();const h=cl(-P.by/60,0,1);g.globalAlpha=.2*(1-h*.55);g.fillStyle='#1a1440';g.beginPath();g.ellipse(bx,byy+1,82*(1-h*.3),9*(1-h*.3),0,0,7);g.fill();g.restore();
  g.save();g.translate(bx,byy+P.by);g.rotate(P.br);g.scale(1+P.sq*.7+br*.5,1-P.sq-br);g.translate(-bx,-byy);
  const rot=(p,a,f)=>{g.save();g.translate(p[0],p[1]);g.rotate(a);g.translate(-p[0],-p[1]);f();g.restore()},arm=(i,a,sc)=>{g.save();g.translate(M.sh[i][0],M.sh[i][1]);if(i)g.scale(-1,1);g.rotate(a);const w=.86+.14*sc;g.scale(w,sc);g.translate(-M.arm[0],-M.arm[1]);lay('arm');g.restore()};
  if(M.tail)rot(M.tail,.07*s(t*(1.4+P.tail*2.4))*cl(P.tail,.3,2.2)+(P.ear>.3?.16:0),()=>lay('tail'));
  if(M.flame){const f=P.glow,z=1+.018*s(t*7)+.012*s(t*11.3)+f*.03;const gr=g.createRadialGradient(157,225,20,157,225,165+f*30);gr.addColorStop(0,`rgba(255,190,110,${cl(.42+f*.3,.1,.8)})`);gr.addColorStop(1,'rgba(255,190,110,0)');g.fillStyle=gr;g.fillRect(-60,20,440,420);g.save();g.translate(M.flame[0],M.flame[1]);g.transform(1,0,.02*s(t*2.3)+P.hr*.3,1,0,0);g.scale(1/z+f*.03,z);g.translate(-M.flame[0],-M.flame[1]);g.globalAlpha=cl(1+f*.35,.72,1);lay('flame');g.restore()}
  const back=M.flame?0:P.al>1.9||P.ar>1.9;if(back){if(P.al>1.9)arm(0,P.al,P.sl);if(P.ar>1.9)arm(1,P.ar,P.sr)}
  if(M.flame){this.face(g,M,P);g.save();g.globalAlpha=.3;const q=g.createLinearGradient(82,0,232,0);q.addColorStop(0,'#fff');q.addColorStop(.16,'#fff0');q.addColorStop(.86,'#fff0');q.addColorStop(1,'#fff');g.fillStyle=q;g.beginPath();g.moveTo(82,146);g.quadraticCurveTo(62,235,82,304);g.lineTo(232,304);g.quadraticCurveTo(252,235,232,146);g.fill();g.restore();g.save();g.globalAlpha=.55;g.strokeStyle='#fff';g.lineWidth=7;g.lineCap='round';g.beginPath();g.moveTo(94,168);g.quadraticCurveTo(83,210,87,246);g.stroke();g.restore()}
  lay('body');if(!(back&&P.al>1.9))arm(0,P.al,P.sl);const fr=P.fr>.5||P.ar<-1.2;if(!fr&&!(back&&P.ar>1.9))arm(1,P.ar,P.sr);
  if(!M.flame){g.save();g.translate(P.hx,P.hy);rot(M.neck,P.hr,()=>{const sx=P.gx*2.4,sy=P.gy*1.6;if(M.ant)rot(M.ant,-P.hr*1.4+.05*s(t*3)-this.V.by*.0004,()=>lay('ant'));for(const e of['earL','earR'])if(M[e]){const d=e=='earL'?-1:1;g.save();g.translate(-sx*.6,0);rot(M[e],d*(P.ear*.55+(s(t*1.7+d)>.985?.12:0)),()=>lay(e));g.restore()}g.save();g.translate(sx*.35,sy*.35);lay('head');g.translate(sx*1.25,sy*1.25);this.face(g,M,P);g.restore()});g.restore()}
  if(fr)arm(1,P.ar,P.sr);g.restore();this.parts.forEach(p=>this.part(g,p))}
 face(g,M,P){const id=this.who,c=INK[id],b=this.b||0,G=id=='code';g.save();g.lineCap=g.lineJoin='round';
  if(P.bl>.05)for(const[x,y]of M.blush){const q=g.createRadialGradient(x,y,1,x,y,G?20:17);q.addColorStop(0,`rgba(255,96,88,${cl(P.bl*(G?.28:.5),0,.8)})`);q.addColorStop(1,'rgba(255,96,88,0)');g.fillStyle=q;g.fillRect(x-22,y-22,44,44)}
  M.eyes.forEach(([x0,y0],i)=>{const d=i?1:-1,rx=M.eye[0]*P.es,ry=M.eye[1]*P.es,x=x0+P.gx*M.eye[0]*.26+(this.wob?3*Math.cos(this.t*9+i*3):0),y=y0+P.gy*M.eye[1]*.2+(this.wob?3*s(this.t*9+i*3):0),A=cl(P.arc,0,1),op=(1-A)*(1-b);
   if(op<.3){g.strokeStyle=c;g.lineWidth=M.eye[0]*.34;g.beginPath();const u=A>.5?-1:.35;g.moveTo(x-rx,y+(A>.5?5:0));g.quadraticCurveTo(x,y+u*ry*.95+(A>.5?0:2),x+rx,y+(A>.5?5:0));g.stroke();return}
   g.save();g.beginPath();const L=-ry+2*ry*cl(P.lid,0,.9),sl=P.sad*ry*.62;g.moveTo(x-rx-4,y+L+(d<0?sl:-Math.max(0,-sl)*0+(-sl<0?0:0))-(d<0&&sl<0?0:0));g.lineTo(x-rx-4,y+L+(d<0?Math.max(0,sl):Math.max(0,-sl)));g.lineTo(x+rx+4,y+L+(d<0?Math.max(0,-sl):Math.max(0,sl)));g.lineTo(x+rx+4,y+ry+6);g.lineTo(x-rx-4,y+ry+6);g.closePath();if(P.lid>.02||Math.abs(P.sad)>.05)g.clip();
   g.translate(x,y);g.scale(1,op);g.beginPath();g.ellipse(0,0,rx,ry,0,0,7);const q=g.createRadialGradient(-rx*.2,-ry*.3,1,0,0,ry*1.1);if(G){q.addColorStop(0,'#c9fff2');q.addColorStop(1,'#5fe8cb')}else{q.addColorStop(0,id=='prompt'?'#8a3420':'#3a3350');q.addColorStop(.6,c);q.addColorStop(1,c)}g.fillStyle=q;if(G){g.shadowColor='#5fe8cb';g.shadowBlur=14*this.kk}g.fill();g.shadowBlur=0;g.fillStyle='#fff';g.globalAlpha=G?.85:1;g.beginPath();g.ellipse(rx*.3-P.gx*2.4,-ry*.38-P.gy*2,rx*.32,ry*.28,.3,0,7);g.fill();g.beginPath();g.ellipse(-rx*.32-P.gx*2,ry*.34-P.gy*1.5,rx*.17,ry*.14,0,0,7);g.fill();if(P.sad>.6||P.bl>1.1){g.globalAlpha*=.8;g.beginPath();g.ellipse(rx*.05,ry*.62,rx*.42,ry*.13,0,0,7);g.fill()}g.restore()});
  if(BROW[id]||G){g.strokeStyle=G?'#5fe8cb':BROW[id];const on=id=='media'?1:cl(Math.abs(P.ba)*1.6+Math.abs(P.bw)/5-.25,0,1);if(on>.04){g.globalAlpha=on;g.lineWidth=id=='media'?10:id=='prompt'?3.4:5;M.eyes.forEach(([x,y],i)=>{const d=i?1:-1,w=M.eye[0]*(id=='media'?1.45:1.02),Y=y-M.eye[1]*(id=='media'?1.62:1.5)+P.bw,q=(P.ba-(id=='media'?.42:0)*(1-Math.abs(P.ba)))*7;g.beginPath();g.moveTo(x-d*w,Y-q);g.quadraticCurveTo(x+d*w*.1,Y-5-q*.25,x+d*w,Y+q*.75);g.stroke()});g.globalAlpha=1}}
  const[mx0,my0]=M.mouth;
  if(id=='media'){const o=cl(P.op,0,1)*13+(P.ro?3:0);const a=M.a.jaw,bk=M.a.beak,I=img(id);if(o>1){g.fillStyle='#8f1f2c';g.beginPath();g.ellipse(mx0,my0-14+o*.5,9,6+o*.5,0,0,7);g.fill()}g.save();g.translate(0,o-5);g.drawImage(I,a[0],a[1],a[2],a[3],a[4],a[5],a[2]/M.s,a[3]/M.s);g.restore();g.drawImage(I,bk[0],bk[1],bk[2],bk[3],bk[4],bk[5]-o*.12,bk[2]/M.s,bk[3]/M.s);g.restore();return}
  const f=(id=='code'?1.05:id=='prompt'?.72:.95),w=17*f*P.mw*(1+.18*Math.max(0,P.sm)),sm=P.sm,o=cl(P.op,0,1.1);g.translate(mx0+P.gx*1.5,my0);g.strokeStyle=c;g.lineWidth=(G?5:4)*f;
  if(P.ro>.5){g.fillStyle=G?'#5fe8cb':'#5b1420';g.beginPath();g.ellipse(0,3,7*f*(1+o*.4),(5+11*o)*f,0,0,7);g.fill();g.restore();return}
  const c0=sm*13*f,y0=-sm*3*f;if(o>.09){g.beginPath();g.moveTo(-w,y0);g.quadraticCurveTo(0,y0+Math.max(-4,c0*.35),w,y0);g.quadraticCurveTo(w*.72,y0+c0*.7+o*25*f,0,y0+c0*.75+o*26*f);g.quadraticCurveTo(-w*.72,y0+c0*.7+o*25*f,-w,y0);g.closePath();g.fillStyle=G?'#5fe8cb':'#5b1420';g.fill();g.save();g.clip();g.fillStyle='#ff7d86';g.beginPath();g.ellipse(0,y0+c0*.7+o*25*f,w*.62,8*f+o*5,0,0,7);g.fill();g.restore();if(!G)g.stroke()}else{g.beginPath();g.moveTo(-w*.82,y0);g.quadraticCurveTo(0,y0+c0*1.25,w*.82,y0);g.stroke()}g.restore()}
 part(g,p){const a=cl(p.l*2.4,0,1),z=(p.s||1);g.save();g.globalAlpha=a;g.translate(p.x,p.y);
  if(p.k=='heart'){g.scale(z*1.1,z*1.1);g.fillStyle='#ff4d63';g.beginPath();g.moveTo(0,9);g.bezierCurveTo(-18,-4,-9,-17,0,-7);g.bezierCurveTo(9,-17,18,-4,0,9);g.fill()}
  else if(p.k=='star'||p.k=='spark'){g.rotate((p.r||0)+(p.a||0)*2);g.scale(z,z);g.fillStyle=p.c||'#ffc02e';g.beginPath();const n=p.k=='star'?5:4;for(let i=0;i<n*2;i++){const r=i%2?(n==5?5:2.6):12,q=i*Math.PI/n;g.lineTo(r*Math.cos(q),r*s(q))}g.fill()}
  else if(p.k=='tear'||p.k=='sweat'){g.fillStyle='#6cc5ff';g.beginPath();g.moveTo(0,-11);g.quadraticCurveTo(9,2,0,8);g.quadraticCurveTo(-9,2,0,-11);g.fill();g.fillStyle='#ffffffb0';g.beginPath();g.ellipse(-2,2,1.8,2.6,0,0,7);g.fill()}
  else if(p.k=='z'||p.k=='note'){g.fillStyle=p.k=='z'?'#6f7fa8':p.c;g.font=`800 ${30*z}px system-ui,sans-serif`;g.fillText(p.k=='z'?'z':'♪',0,0)}
  else if(p.k=='bang'){g.scale(Math.min(1.1,p.a*6),Math.min(1.1,p.a*6));g.fillStyle='#ff5a52';g.beginPath();g.roundRect(-5,-22,10,27,5);g.fill();g.beginPath();g.arc(0,13,5.6,0,7);g.fill()}
  else if(p.k=='dots'){g.fillStyle='#8a96b8';for(let i=0;i<3;i++){const u=.6+.4*s(p.a*5-i*.9);g.globalAlpha=.35+.65*u;g.beginPath();g.arc(-i*17+17,i*-3,5.4*u+1.5,0,7);g.fill()}}
  g.restore()}}
if(!customElements.get('g-char'))customElements.define('g-char',Char);
window.CH3={moods:Object.keys(MOOD),look:e=>{foc=e||null},all:f=>document.querySelectorAll('g-char').forEach(f)};
})();
