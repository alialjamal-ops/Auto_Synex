// الشخصيات: أنيميشن كرتوني مصيّر في بلندر، يُعرض لقطة بعد لقطة ويتفاعل مع الطالب
(()=>{
const B=document.currentScript.src.replace(/chars\.js.*$/,'')+'art/a/',calm=matchMedia('(prefers-reduced-motion:reduce)'),FPS=30,VX=-62,VY=-72,VW=454,VH=454,W=330,R=Math.random,cl=(v,a,b)=>Math.min(b,Math.max(a,v));
// لكل لقطة: عدد الصور، الأعمدة، عرض الخانة وارتفاعها، موضعها، دورة أم مرة، خطوة الزمن، بصمة، ارتفاع القفز
const M=/*META*/{}/*END*/;
const IM=new Map(),CAP=(/Mobi|Android|iPhone|iPad/.test(navigator.userAgent)||(navigator.deviceMemory||8)<=4?120:280)*1048576,mem=(w,c)=>{const m=M[w][c];return m.w*m.c*m.h*Math.ceil(m.n/m.c)*4};
const trim=()=>{let t=0;for(const i of IM.values())t+=i.mem;for(const[q,x]of IM){if(t<=CAP)break;if(x.ok&&!x.nw&&!q.endsWith('-idle')&&![...live].some(c=>c.uses(q))){t-=x.mem;IM.delete(q);x.onload=x.onerror=null;x.src='data:,'}}};
const img=(w,c)=>{const k=w+'-'+c;let i=IM.get(k);if(i){IM.delete(k);IM.set(k,i);return i}i=new Image();i.decoding='async';i.ok=0;i.nw=1;i.mem=mem(w,c);i.onload=()=>{(i.decode?i.decode().catch(()=>{}):Promise.resolve()).then(()=>{i.ok=1;i.warm=1;setTimeout(()=>i.nw=0,4000);i.cb?.forEach(f=>f());i.cb=null})};i.onerror=()=>{IM.delete(k);i.cb?.forEach(f=>f(1));i.cb=null};i.src=B+k+'.webp?v='+M[w][c].v;IM.set(k,i);trim();return i};
// الشعور المطلوب ← لقطة. بعضها له أكثر من أداء كي لا يتكرر
const V={happy:['happy','clap','happy','flip'],cheer:['cheer','flip','cheer'],love:['shy'],nod:['kind'],worry:['kind'],sleepy:['sleep'],calm:['think'],bright:['idle'],angry:['surprise'],party:['flip','dance','cheer'],win:['trophy'],bulb:['idea'],yawn:['stretch']},LASTV={};
const pickV=(w,m)=>{const a=V[m];if(!a)return M[w][m]?m:'idle';let c=a[R()*a.length|0];if(a.length>1&&c==LASTV[w+m])c=a[(a.indexOf(c)+1)%a.length];LASTV[w+m]=c;return c};
const LOOPN={clap:3,dance:3,read:1,think:1,listen:1,sleep:2,walk:2,high:4,talk:1,idle:1,write:2,hear:2};
const FX={cheer:['star',.13],flip:['star',.16],happy:['spark',.2],dance:['note',.4],clap:['spark',.26],proud:['spark',.6],shy:['heart',.3],sleep:['z',1.1],think:['dots',99],surprise:['bang',99],hint:['spark',.7],idea:['bulb',99],hear:['note',.9],trophy:['star',.3]};
const live=new Set();let run=0,last=0;
const loop=n=>{if(!live.size||document.hidden){run=0;return}requestAnimationFrame(loop);if(n-last<12)return;const dt=Math.min(.09,(n-last)/1e3);last=n;for(const c of live)c.tick(dt)},kick=()=>{if(!run&&live.size&&!calm.matches){run=1;last=performance.now();requestAnimationFrame(loop)}};document.addEventListener('visibilitychange',kick);
const io='IntersectionObserver'in window?new IntersectionObserver(a=>{for(const e of a)e.isIntersecting?live.add(e.target):live.delete(e.target);kick()},{rootMargin:'60px'}):null;
class Char extends HTMLElement{
 connectedCallback(){
  if(this.c)return this.on();this.who=M[this.getAttribute('who')]?this.getAttribute('who'):'code';this.parts=[];this.pn=0;this.poke=0;this.idn=0;this.tk=0;this.f=0;this.fade=0;const c=this.c=document.createElement('canvas');c.setAttribute('aria-hidden','true');this.append(c);this.g=c.getContext('2d');
  const m=this.getAttribute('mood')||'idle';if(this.hasAttribute('five'))this.base='high';this.base??=/^(listen|think|sleep|read|high|walk|write|hear)$/.test(m)?m:'idle';if(m=='talk')this.tk=2.8;this.go(m=='talk'?'talk':pickV(this.who,m));
  this.addEventListener('click',e=>{if(this.closest('a')||this.closest('button:not(.lc,.chc)'))return;this.tap()});
  this.on();if(!calm.matches&&!navigator.connection?.saveData)setTimeout(()=>{if(!this.isConnected)return;const q=this.closest('.gd,.aspn')?['listen','happy','sad','talk','kind','clap','think']:['talk','wave'],nx=()=>{const k=q.shift();if(!k||!this.isConnected)return;const i=img(this.who,k);if(i.ok)nx();else(i.cb??=[]).push(nx)};nx()},900)}
 disconnectedCallback(){live.delete(this);io?.unobserve(this)}
 on(){const w=this.clientWidth||90,d=Math.min(2.6,devicePixelRatio||1),k=this.kk=w/W;this.c.width=Math.ceil(VW*k*d);this.c.height=Math.ceil(VH*k*d);this.c.style.cssText=`position:absolute;left:${VX*k}px;top:${VY*k}px;width:${VW*k}px;height:${VH*k}px;pointer-events:none`;this.d=d;if(calm.matches)return;if(io)io.observe(this);else live.add(this);kick()}
 // طلب لقطة. hard: ردّ فعل فوري، وإلا تخرج الشخصية من وضعيتها أولاً ثم تبدأ
 uses(k){return[this.cur,this.pc,this.want,this.nxt].some(c=>c&&this.who+'-'+c==k)}
 go(c,hard){this.want=c;this.hd=hard;const i=img(this.who,c);if(i.ok)this.ready(c);else(i.cb??=[]).push(x=>{if(this.want!=c)return;if(x)this.want=null;else if(this.isConnected)this.ready(c)})}
 ready(c){const m=this.cur&&M[this.who][this.cur];if(!this.hd&&m&&m.l&&m.e&&this.fr!=null&&this.cur!=c){this.want=null;if(!this.nxt&&this.f>=m.e*.5&&this.f<m.n-m.e){this.pc=this.cur;this.pf=this.fr;this.fade=1;this.f=m.n-m.e}this.nxt=c;kick();return}this.start(c)}
 start(c,clean){const m=this.cur&&M[this.who][this.cur];if(!clean&&m&&this.fr!=null){const rest=!m.l&&this.fr>=m.n-2;if(!rest){this.pc=this.cur;this.pf=this.fr;this.fade=1}if(this.hd)this.sqz=1}this.cur=c;this.want=this.nxt=null;this.hd=0;this.f=0;this.ln=0;this.pn=.05;this.t=0;this.parts=this.parts.filter(p=>p.k!='dots'&&p.k!='bang'&&p.k!='bulb');kick()}
 set(m){if(calm.matches)return this.still(m);m=m=='talk'?'talk':m;if(m==this.md&&this.cur&&M[this.who][this.cur].l)return;this.md=m;if(m=='bright'||m=='idle'){this.base='idle';if(this.cur&&!M[this.who][this.cur].l)return;return this.cur=='idle'?0:this.go('idle')}if(/^(listen|think|sleep|read|high|write|hear)$/.test(m)){this.base=m;if(this.cur==m&&!this.nxt)return;if(this.cur&&!M[this.who][this.cur].l)return}this.go(pickV(this.who,m))}
 play(m){if(calm.matches)return this.still(m);this.md=null;if(m=='talk')return;const c=pickV(this.who,m);this.go(c,1)}
 still(m){const i=this.querySelector('img');if(i){const k=/kind|sad|worry/.test(m)?'kind':/happy|cheer|proud|love|dance|laugh|wave|high|clap/.test(m)?'happy':'idle';i.src=i.src.replace(/-(idle|talk|happy|kind)\.webp/,`-${k}.webp`)}}
 say(ms){this.tk=ms/1e3;if(this.cur&&M[this.who][this.cur].l&&this.cur!='talk'&&!this.want&&!this.nxt)this.go('talk')}
 next(){ // انتهت لقطة أو دورة: ماذا بعد؟
  const c=this.cur,m=M[this.who][c];if(this.want||this.nxt)return;if(m.l){this.ln++;if(c=='talk'){if(this.tk>0)return}else if(c==this.base){if(c=='idle'&&++this.idn>2+R()*2&&!this.quiet){this.idn=0;const a=this.closest('.gd')?['special','think','proud','idea','stretch']:['special','wave','think','shy','read','proud','stretch','write','idea','hear'];return this.go(a[R()*a.length|0])}return}else if(this.ln<(LOOPN[c]||1))return}
  if(this.tk>0)return this.go('talk');this.md=null;this.go(this.base)}
 // دخول المسرح: يطلّ من تحت، أو ينزل من فوق، أو يمشي إليه
 enter(k){if(calm.matches)return;this.querySelector('img')?.remove();this.st=null;k??=['peek','drop','walk'][R()*3|0];if(k!='walk')return this.go(k,1);const rt=this.closest('[dir]')?.dir=='rtl';this.c.style.transform=rt?'scaleX(-1)':'';this.go('walk');const lim=LOOPN.walk;LOOPN.walk=99;const an=this.animate([{transform:`translateX(${rt?150:-150}px)`},{transform:'none'}],{duration:1500,easing:'linear'});an.onfinish=an.oncancel=()=>{LOOPN.walk=lim;this.c.style.transform='';if(this.cur=='walk'||this.want=='walk')this.go('wave')}}
 walk(on,left){this.c.style.transform=left?'scaleX(-1)':'';if(on){if(this.cur!='walk'&&this.want!='walk'){this.base='walk';this.go('walk')}}else{this.base='idle';this.c.style.transform='';this.go('idle')}}
 tap(){if(this.cur=='high'){this.fv=performance.now();this.base='idle';this.poke=0;this.go(pickV(this.who,'party'),1);for(let i=0;i<16;i++)this.parts.push({k:'star',x:262,y:150,vx:(R()*2-1)*210,vy:-60-R()*190,g:330,l:.8+R()*.5,s:.7+R()*.8,r:R()*6,c:COL[i%4]});this.dispatchEvent(new CustomEvent('five',{bubbles:true}));return}
  this.poke++;clearTimeout(this.pt);this.pt=setTimeout(()=>this.poke=0,3200);const c=this.poke>4?'dizzy':this.cur=='sleep'?'surprise':['laugh','surprise','shy','laugh'][(this.poke-1)%4];if(this.poke>4)this.poke=0;if(this.base=='sleep')this.base='idle';this.go(c,1)}
 tick(dt){if(!this.cur)return;if(this.tk>0)this.tk-=dt;this.t+=dt;const f0=this.fr,c0=this.cur,bz=this.fade>0||this.sqz>0;if(this.fade>0)this.fade-=dt/.11;if(this.sqz>0)this.sqz-=dt/.2;let m=M[this.who][this.cur];const e=m.l&&m.e||0,end=m.n-e;this.f+=dt*FPS;
  if(this.nxt&&e){if(this.f>=m.n){const c=this.nxt;this.hd=0;this.start(c,1)}}
  else if(m.l){if(this.f>=end){this.f=e+(this.f-end)%(end-e);this.next()}else if(this.cur=='talk'&&this.tk<=0&&this.f>e+6)this.next()}
  else if(this.f>=m.n){this.f=m.n-1;this.next()}
  const x=FX[this.cur];if(x){this.pn-=dt;if(this.pn<=0){this.pn=x[1]*(.8+R()*.5);const k=x[0];if(k=='bulb')this.parts.push({k,x:285,y:-14,vx:0,vy:0,l:1.5});else if(!(k=='spark'&&this.t>1.6&&!m.l))this.parts.push(k=='z'?{k,x:246,y:66,vx:15,vy:-28,l:2.2,s:.7+R()*.5}:k=='dots'||k=='bang'?{k,x:k=='bang'?165:290,y:k=='bang'?-34:30,vx:0,vy:0,l:k=='bang'?1.1:99}:{k,x:165+(R()*2-1)*150,y:30+R()*150,vx:(R()*2-1)*26,vy:-36-R()*46,g:k=='star'?50:0,l:1+R()*.5,s:.7+R()*.7,r:R()*6,c:COL[R()*4|0]})}}
  if(this.parts.length)this.parts=this.parts.filter(p=>{p.l-=dt;p.a=(p.a||0)+dt;p.vy+=(p.g||0)*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;return p.l>0&&!(p.k=='dots'&&this.cur!='think')});if(bz||this.parts.length||this.fade>0||this.sqz>0||(this.f|0)!=f0||this.cur!=c0)this.draw()}
 cell(g,c,f,a){const m=M[this.who][c],i=img(this.who,c);if(!i.ok)return;g.globalAlpha=a;g.drawImage(i,f%m.c*m.w,(f/m.c|0)*m.h,m.w,m.h,m.x,m.y,m.w/m.s,m.h/m.s)}
 draw(){const g=this.g,k=this.kk*this.d,m=M[this.who][this.cur],f=Math.min(m.n-1,this.f|0),i=img(this.who,this.cur);if(!i.ok)return;const st=this.st===undefined?this.st=this.querySelector('img'):this.st;if(st&&!calm.matches){st.remove();this.st=null}
  g.setTransform(1,0,0,1,0,0);for(const x of IM.values())if(x.warm){x.warm=0;g.drawImage(x,0,0,2,2,0,0,1,1);break}g.clearRect(0,0,this.c.width,this.c.height);g.setTransform(k,0,0,k,-VX*k,-VY*k);g.imageSmoothingQuality='high';this.fr=f;
  const z=m.z?m.z[f]:0,h=cl(z/110,0,1);if(z>-60){g.globalAlpha=.2*(1-h*.7);g.fillStyle='#1a1440';g.beginPath();g.ellipse(152,361,80*(1-h*.35),8.5*(1-h*.35),0,0,7);g.fill()}
  if(this.sqz>0){const q=Math.sin(Math.min(1,1-this.sqz)*Math.PI);g.translate(152,361);g.scale(1+.055*q,1-.075*q);g.translate(-152,-361)}
  if(this.fade>0&&this.pc&&M[this.who][this.pc])this.cell(g,this.pc,this.pf,1);this.cell(g,this.cur,f,this.fade>0&&this.pc?Math.min(1,1.15-this.fade):1);g.globalAlpha=1;for(const p of this.parts)part(g,p)}}
const COL=['#ffc02e','#ff6b5e','#38c6b4','#7c8cff'],s=Math.sin;
const part=(g,p)=>{const a=cl(p.l*2.4,0,1),z=(p.s||1);g.save();g.globalAlpha=a;g.translate(p.x,p.y);
  if(p.k=='heart'){g.scale(z*1.1,z*1.1);g.fillStyle='#ff4d63';g.beginPath();g.moveTo(0,9);g.bezierCurveTo(-18,-4,-9,-17,0,-7);g.bezierCurveTo(9,-17,18,-4,0,9);g.fill()}
  else if(p.k=='star'||p.k=='spark'){g.rotate((p.r||0)+(p.a||0)*2);g.scale(z,z);g.fillStyle=p.c||'#ffc02e';g.beginPath();const n=p.k=='star'?5:4;for(let i=0;i<n*2;i++){const r=i%2?(n==5?5:2.6):12,q=i*Math.PI/n;g.lineTo(r*Math.cos(q),r*s(q))}g.fill()}
  else if(p.k=='tear'||p.k=='sweat'){g.fillStyle='#6cc5ff';g.beginPath();g.moveTo(0,-11);g.quadraticCurveTo(9,2,0,8);g.quadraticCurveTo(-9,2,0,-11);g.fill();g.fillStyle='#ffffffb0';g.beginPath();g.ellipse(-2,2,1.8,2.6,0,0,7);g.fill()}
  else if(p.k=='z'||p.k=='note'){g.fillStyle=p.k=='z'?'#6f7fa8':p.c;g.font=`800 ${30*z}px system-ui,sans-serif`;g.fillText(p.k=='z'?'z':'\u266a',0,0)}
  else if(p.k=='bang'){g.scale(Math.min(1.1,p.a*6),Math.min(1.1,p.a*6));g.fillStyle='#ff5a52';g.beginPath();g.roundRect(-5,-22,10,27,5);g.fill();g.beginPath();g.arc(0,13,5.6,0,7);g.fill()}
  else if(p.k=='bulb'){const u=Math.min(1,p.a*5),z2=u*(1+.12*Math.sin(Math.min(1,p.a*3)*Math.PI));g.scale(z2,z2);const h=g.createRadialGradient(0,0,4,0,0,46);h.addColorStop(0,'#ffe27acc');h.addColorStop(1,'#ffe27a00');g.fillStyle=h;g.beginPath();g.arc(0,0,46,0,7);g.fill();g.fillStyle='#ffc62e';g.beginPath();g.arc(0,-3,18,0,7);g.fill();g.beginPath();g.roundRect(-9,8,18,10,3);g.fill();g.fillStyle='#8b93ab';g.beginPath();g.roundRect(-8,17,16,9,4);g.fill();g.strokeStyle='#fff6d0';g.lineWidth=3;g.lineCap='round';g.beginPath();g.moveTo(-5,6);g.lineTo(-5,-3);g.lineTo(0,1);g.lineTo(5,-3);g.lineTo(5,6);g.stroke()}
  else if(p.k=='dots'){g.fillStyle='#8a96b8';for(let i=0;i<3;i++){const u=.6+.4*s(p.a*5-i*.9);g.globalAlpha=.35+.65*u;g.beginPath();g.arc(-i*17+17,i*-3,5.4*u+1.5,0,7);g.fill()}}
  g.restore()};
if(!customElements.get('g-char'))customElements.define('g-char',Char);
window.CH3={img};
})();
