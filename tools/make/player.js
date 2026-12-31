// الشخصيات: أنيميشن كرتوني مصيّر في بلندر، يُعرض لقطة بعد لقطة ويتفاعل مع الطالب
(()=>{
const B=document.currentScript.src.replace(/chars\.js.*$/,'')+'art/a/',calm=matchMedia('(prefers-reduced-motion:reduce)'),FPS=15,VX=-62,VY=-72,VW=454,VH=454,W=330,R=Math.random,cl=(v,a,b)=>Math.min(b,Math.max(a,v));
// لكل لقطة: عدد الصور، الأعمدة، عرض الخانة وارتفاعها، موضعها، دورة أم مرة، خطوة الزمن، بصمة، ارتفاع القفز
const M=/*META*/{}/*END*/;
const IM=new Map(),img=(w,c)=>{const k=w+'-'+c;let i=IM.get(k);if(i){IM.delete(k);IM.set(k,i);return i}i=new Image();i.decoding='async';i.ok=0;i.onload=()=>{(i.decode?i.decode().catch(()=>{}):Promise.resolve()).then(()=>{i.ok=1;i.cb?.forEach(f=>f());i.cb=null})};i.src=B+k+'.webp?v='+M[w][c].v;IM.set(k,i);if(IM.size>22)for(const[q,x]of IM){if(x.ok&&!x.use){IM.delete(q);break}}return i};
// الشعور المطلوب ← لقطة. بعضها له أكثر من أداء كي لا يتكرر
const V={happy:['happy','clap','happy','flip'],cheer:['cheer','flip','cheer'],love:['shy'],nod:['kind'],worry:['kind'],sleepy:['sleep'],calm:['think'],bright:['idle'],angry:['surprise'],party:['flip','dance','cheer']},LASTV={};
const pickV=(w,m)=>{const a=V[m];if(!a)return M[w][m]?m:'idle';let c=a[R()*a.length|0];if(a.length>1&&c==LASTV[w+m])c=a[(a.indexOf(c)+1)%a.length];LASTV[w+m]=c;return c};
const LOOPN={clap:3,dance:3,read:1,think:1,listen:1,sleep:2,walk:2,high:6,talk:1,idle:1};
const FX={cheer:['star',.13],flip:['star',.16],happy:['spark',.2],dance:['note',.4],clap:['spark',.26],proud:['spark',.6],shy:['heart',.3],sleep:['z',1.1],think:['dots',99],surprise:['bang',99],hint:['spark',.7]};
const live=new Set();let run=0,last=0;
const loop=n=>{if(!live.size||document.hidden){run=0;return}requestAnimationFrame(loop);if(n-last<24)return;const dt=Math.min(.09,(n-last)/1e3);last=n;for(const c of live)c.tick(dt)},kick=()=>{if(!run&&live.size&&!calm.matches){run=1;last=performance.now();requestAnimationFrame(loop)}};document.addEventListener('visibilitychange',kick);
const io='IntersectionObserver'in window?new IntersectionObserver(a=>{for(const e of a)e.isIntersecting?live.add(e.target):live.delete(e.target);kick()},{rootMargin:'60px'}):null;
class Char extends HTMLElement{
 connectedCallback(){
  if(this.c)return this.on();this.who=M[this.getAttribute('who')]?this.getAttribute('who'):'code';this.parts=[];this.pn=0;this.poke=0;this.idn=0;this.tk=0;this.f=0;this.fade=0;const c=this.c=document.createElement('canvas');c.setAttribute('aria-hidden','true');this.append(c);this.g=c.getContext('2d');
  const m=this.getAttribute('mood')||'idle';this.base??=/^(listen|think|sleep|read|high|walk)$/.test(m)?m:'idle';if(m=='talk')this.tk=2.8;this.go(m=='talk'?'talk':pickV(this.who,m));
  this.addEventListener('click',e=>{if(this.closest('a')||this.closest('button:not(.lc,.chc)'))return;this.tap()});
  this.on();if(!calm.matches)setTimeout(()=>this.isConnected&&(this.closest('.gd,.aspn')?['talk','wave','happy','kind','sad','think','listen']:['talk','wave']).forEach(k=>img(this.who,k)),900)}
 disconnectedCallback(){live.delete(this);io?.unobserve(this)}
 on(){const w=this.clientWidth||90,d=Math.min(2.6,devicePixelRatio||1),k=this.kk=w/W;this.c.width=Math.ceil(VW*k*d);this.c.height=Math.ceil(VH*k*d);this.c.style.cssText=`position:absolute;left:${VX*k}px;top:${VY*k}px;width:${VW*k}px;height:${VH*k}px;pointer-events:none`;this.d=d;if(calm.matches)return;if(io)io.observe(this);else live.add(this);kick()}
 // طلب لقطة: تبدأ حين تجهز صورها
 go(c){this.want=c;this.wt=0;const i=img(this.who,c);if(i.ok)this.start(c);else(i.cb??=[]).push(()=>{if(this.want==c&&this.isConnected)this.start(c)})}
 start(c){if(this.cur&&this.fr!=null){this.pc=this.cur;this.pf=this.fr;this.fade=1}this.cur=c;this.want=null;this.f=0;this.ln=0;this.pn=.05;this.t=0;this.parts=this.parts.filter(p=>p.k!='dots'&&p.k!='bang');kick()}
 set(m){if(calm.matches)return this.still(m);m=m=='talk'?'talk':m;if(m==this.md&&this.cur&&M[this.who][this.cur].l)return;this.md=m;if(m=='bright'||m=='idle'){this.base='idle';if(this.cur&&!M[this.who][this.cur].l)return;return this.cur=='idle'?0:this.go('idle')}if(/^(listen|think|sleep|read|high)$/.test(m))this.base=m;this.go(pickV(this.who,m))}
 play(m){if(calm.matches)return this.still(m);this.md=null;if(m=='talk')return;const c=pickV(this.who,m);this.go(c)}
 still(m){const i=this.querySelector('img');if(i){const k=/kind|sad|worry/.test(m)?'kind':/happy|cheer|proud|love|dance|laugh|wave|high|clap/.test(m)?'happy':'idle';i.src=i.src.replace(/-(idle|talk|happy|kind)\.webp/,`-${k}.webp`)}}
 say(ms){this.tk=ms/1e3;if(this.cur&&M[this.who][this.cur].l&&this.cur!='talk'&&!this.want)this.go('talk')}
 next(){ // انتهت لقطة أو دورة: ماذا بعد؟
  const c=this.cur,m=M[this.who][c];if(this.want)return;if(m.l){this.ln++;if(c=='talk'){if(this.tk>0)return}else if(c==this.base){if(c=='idle'&&++this.idn>2+R()*2&&!this.quiet){this.idn=0;const a=this.closest('.gd')?['special','think','proud']:['special','wave','think','shy','read','proud'];return this.go(a[R()*a.length|0])}return}else if(this.ln<(LOOPN[c]||1))return}
  if(this.tk>0)return this.go('talk');this.md=null;this.go(this.base)}
 // دخول المسرح: يطلّ من تحت، أو ينزل من فوق، أو يمشي إليه
 enter(k){if(calm.matches)return;k??=['peek','drop','walk'][R()*3|0];if(k!='walk')return this.go(k);const rt=this.closest('[dir]')?.dir=='rtl';this.c.style.transform=rt?'scaleX(-1)':'';this.go('walk');const lim=LOOPN.walk;LOOPN.walk=99;const an=this.animate([{transform:`translateX(${rt?150:-150}px)`},{transform:'none'}],{duration:1500,easing:'linear'});an.onfinish=an.oncancel=()=>{LOOPN.walk=lim;this.c.style.transform='';if(this.cur=='walk'||this.want=='walk')this.go('wave')}}
 walk(on,left){this.c.style.transform=left?'scaleX(-1)':'';if(on){if(this.cur!='walk'&&this.want!='walk'){this.base='walk';this.go('walk')}}else{this.base='idle';this.c.style.transform='';this.go('idle')}}
 tap(){if(this.cur=='high'){this.base='idle';this.poke=0;this.go(pickV(this.who,'party'));for(let i=0;i<16;i++)this.parts.push({k:'star',x:262,y:150,vx:(R()*2-1)*210,vy:-60-R()*190,g:330,l:.8+R()*.5,s:.7+R()*.8,r:R()*6,c:COL[i%4]});this.dispatchEvent(new CustomEvent('five',{bubbles:true}));return}
  this.poke++;clearTimeout(this.pt);this.pt=setTimeout(()=>this.poke=0,3200);const c=this.poke>4?'dizzy':this.cur=='sleep'?'surprise':['laugh','surprise','shy','laugh'][(this.poke-1)%4];if(this.poke>4)this.poke=0;if(this.base=='sleep')this.base='idle';this.go(c)}
 tick(dt){if(!this.cur)return;if(this.tk>0)this.tk-=dt;this.t+=dt;if(this.fade>0)this.fade-=dt/.13;const m=M[this.who][this.cur];this.f+=dt*FPS/m.st;if(this.f>=m.n){if(m.l)this.f%=m.n;else this.f=m.n-1;this.next()}else if(m.l&&this.cur=='talk'&&this.tk<=0&&this.f>m.n*.9)this.next();
  const x=FX[this.cur];if(x){this.pn-=dt;if(this.pn<=0){this.pn=x[1]*(.8+R()*.5);const k=x[0];if(!(k=='spark'&&this.t>1.6&&!m.l))this.parts.push(k=='z'?{k,x:246,y:66,vx:15,vy:-28,l:2.2,s:.7+R()*.5}:k=='dots'||k=='bang'?{k,x:k=='bang'?165:290,y:k=='bang'?-34:30,vx:0,vy:0,l:k=='bang'?1.1:99}:{k,x:165+(R()*2-1)*150,y:30+R()*150,vx:(R()*2-1)*26,vy:-36-R()*46,g:k=='star'?50:0,l:1+R()*.5,s:.7+R()*.7,r:R()*6,c:COL[R()*4|0]})}}
  if(this.parts.length)this.parts=this.parts.filter(p=>{p.l-=dt;p.a=(p.a||0)+dt;p.vy+=(p.g||0)*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;return p.l>0&&!(p.k=='dots'&&this.cur!='think')});this.draw()}
 cell(g,c,f,a){const m=M[this.who][c],i=img(this.who,c);if(!i.ok)return;g.globalAlpha=a;g.drawImage(i,f%m.c*m.w,(f/m.c|0)*m.h,m.w,m.h,m.x,m.y,m.w/m.s,m.h/m.s)}
 draw(){const g=this.g,k=this.kk*this.d,m=M[this.who][this.cur],f=Math.min(m.n-1,this.f|0),i=img(this.who,this.cur);if(!i.ok)return;const st=this.st===undefined?this.st=this.querySelector('img'):this.st;if(st&&!calm.matches){st.remove();this.st=null}
  g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,this.c.width,this.c.height);g.setTransform(k,0,0,k,-VX*k,-VY*k);g.imageSmoothingQuality='high';this.fr=f;
  const z=m.z?m.z[f]:0,h=cl(z/110,0,1);if(z>-60){g.globalAlpha=.2*(1-h*.7);g.fillStyle='#1a1440';g.beginPath();g.ellipse(152,361,80*(1-h*.35),8.5*(1-h*.35),0,0,7);g.fill()}
  // اللقطات البطيئة تُمزج بين صورتين لتبدو ناعمة
  if(this.fade>0&&this.pc)this.cell(g,this.pc,this.pf,1);const a=this.fade>0&&this.pc?1-this.fade:1;this.cell(g,this.cur,f,a);if(m.st>1){const q=this.f-f;if(q>.08&&(m.l||f<m.n-1))this.cell(g,this.cur,(f+1)%m.n,a*q)}g.globalAlpha=1;for(const p of this.parts)part(g,p)}}
const COL=['#ffc02e','#ff6b5e','#38c6b4','#7c8cff'],s=Math.sin;
