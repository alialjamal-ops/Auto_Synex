// ملف مولّد: عدّل home.js ثم شغّل tools/i18n/build.py
// الصفحة الرئيسية: لوحات الكورسات، والدرس التجريبي، والطريق إلى الشهادة
(()=>{
const D=document,$=(s,e=D)=>e.querySelector(s),$$=(s,e=D)=>[...e.querySelectorAll(s)],still=matchMedia('(prefers-reduced-motion:reduce)').matches,G=window.gsap;
// ---------- اللوحات ----------
const doors=$('#doors');let open='';
const pick=k=>{open=k;$$('.dr',doors).forEach(a=>a.classList.toggle('on',a.dataset.course==k))};
const init=()=>{const d=$$('.dr',doors);if(!d.length||$('.dr.on',doors))return;const m=/^(\w+)\//.exec($('#go').getAttribute('href'));pick(open||(m?m[1]:'de'))};
new MutationObserver(init).observe(doors,{childList:true});init();
let tm;doors.addEventListener('pointerover',e=>{if(e.pointerType!='mouse')return;const a=e.target.closest('.dr');clearTimeout(tm);if(a&&!a.classList.contains('on'))tm=setTimeout(()=>pick(a.dataset.course),90)});
doors.addEventListener('pointerleave',()=>clearTimeout(tm));doors.addEventListener('focusin',e=>{const a=e.target.closest('.dr');if(a&&a.matches(':focus-visible'))pick(a.dataset.course)});
// ---------- درس تجريبي ----------
const Q={de:{t:'German',q:'Listen to the phrase. What does it mean?',x:'<button class="hear" id="hear"><img src="img/o/speaker.webp" alt=""><bdi lang="de">Guten Morgen!</bdi></button>',a:['Good evening','Good morning','Goodbye'],r:1,w:'<bdi lang="de">Morgen</bdi> means "morning", and <bdi lang="de">Guten Morgen</bdi> is the morning greeting.'},
code:{t:'Programming',q:'How many times does this code print Hi?',x:'<pre>for i in range(3):\n    print("Hi")</pre>',a:['Three times','Twice','Four times'],r:0,w:'<bdi>range(3)</bdi> gives 0, then 1, then 2, so the loop runs three times.'},
media:{t:'Media buying',q:'You spent $100 on an ad and it brought $300 in sales. What is the return on ad spend (ROAS)?',x:'',a:['200','0.33','3'],r:2,w:'Sales ÷ spend: 300 ÷ 100 = 3. That is not profit yet, because the product cost has not been counted.'},
prompt:{t:'Prompting',q:'Which request gets you an ad closer to what you want?',x:'',a:['Write me the best ad in the world about a café','Write a two-line ad for a café, for university students, in a playful tone','Write a beautiful and very special ad for a café'],r:1,w:'This request sets the length, the audience and the tone. Words like "best" and "beautiful" pin nothing down.'}};
const box=$('#q'),tabs=$('#tt');let au;
tabs.innerHTML=Object.keys(Q).map(k=>`<button role="tab" id="t-${k}" data-course="${k}" data-k="${k}" aria-controls="q">${AS.face('idle',46,k)}<span>${Q[k].t}</span></button>`).join('');
const show=(k,mv)=>{const q=Q[k];au?.pause();$$('button',tabs).forEach(b=>{const s=b.dataset.k==k;b.setAttribute('aria-selected',s);b.tabIndex=s?0:-1});box.dataset.course=k;box.setAttribute('aria-labelledby','t-'+k);
 box.innerHTML=`<h3>${q.q}</h3>${q.x}<div class="an">${q.a.map((a,i)=>`<button data-i="${i}">${a}</button>`).join('')}</div><div class="wy" aria-live="polite"></div>`;
 if(mv&&G&&!still)G.from(box.children,{y:26,opacity:0,duration:.5,stagger:.06,ease:'power3.out',clearProps:'all'})};
tabs.onclick=e=>{const b=e.target.closest('button');if(b)show(b.dataset.k,1)};
tabs.onkeydown=e=>{const d={ArrowLeft:1,ArrowDown:1,ArrowRight:-1,ArrowUp:-1}[e.key];if(!d)return;e.preventDefault();const b=$$('button',tabs),n=b[(b.indexOf(D.activeElement)+d+b.length)%b.length];show(n.dataset.k,1);n.focus()};
box.onclick=e=>{const h=e.target.closest('#hear');if(h){au??=new Audio('lib/gm.mp3');au.currentTime=0;h.classList.add('pl');au.onended=au.onpause=()=>h.classList.remove('pl');au.play().catch(()=>h.classList.remove('pl'));return}
 const b=e.target.closest('.an button');if(!b||b.disabled)return;const k=box.dataset.course,q=Q[k],ok=+b.dataset.i==q.r,all=$$('.an button',box);all.forEach((x,i)=>{x.disabled=true;if(i==q.r)x.classList.add('rt')});if(!ok)b.classList.add('wr');
 $('.wy',box).innerHTML=`${AS.face(ok?'happy':'kind',78,k)}<p><b>${ok?'Correct!':'Not this one.'}</b> ${q.w}</p><a class="btn pri" href="${k}/index.html">Start this course</a>`;
 if(!still){if(ok&&window.MO){const r=b.getBoundingClientRect();MO.burst(r.left+r.width/2,r.top+r.height/2,18,120)}else if(!ok)b.animate([0,-9,8,-6,4,0].map(v=>({transform:`translateX(${v}px)`})),{duration:420});if(G)G.from($('.wy',box).children,{y:20,opacity:0,duration:.45,stagger:.07,ease:'power3.out'})}};
show('de');
// ---------- الشهادة تميل مع المؤشر ----------
if(!still)$('#cert').addEventListener('pointermove',e=>{if(e.pointerType!='mouse')return;const c=$('#cv');if(!c)return;const r=c.parentElement.getBoundingClientRect();c.style.setProperty('--cy',Math.max(-1,Math.min(1,(e.clientX-r.left)/r.width*2-1))*9+'deg');c.style.setProperty('--cx',-Math.max(-1,Math.min(1,(e.clientY-r.top)/r.height*2-1))*7+'deg')},{passive:true});
// ---------- الطريق ----------
const jr=$('#jr'),st=$('.jst',jr),sv=$('.jrd',jr),P=$$('.jp',st),fx=$('.jf',st);fx.innerHTML=AS.face('idle',innerWidth<861?76:100,'de');
const ps=$$('path',sv);let L=0,at=[];
const build=()=>{const w=st.clientWidth,h=st.clientHeight,v=innerWidth<861,c=P.map(p=>[p.offsetLeft,p.offsetTop]),rt=D.documentElement.dir=='rtl',ed=v?(innerWidth-w)/2+40:Math.max(80,(innerWidth-w)/2+40),a=[rt?w+ed:-ed,c[0][1]+(v?0:30)],all=[a,...c];
 const d=all.map((p,i)=>{if(!i)return`M${p}`;const o=all[i-1],m=v?(o[1]+p[1])/2:(o[0]+p[0])/2;return v?`C${o[0]},${m} ${p[0]},${m} ${p}`:`C${m},${o[1]} ${m},${p[1]} ${p}`}).join('');
 sv.setAttribute('viewBox',`0 0 ${w} ${h}`);ps.forEach(p=>p.setAttribute('d',d));L=ps[1].getTotalLength();
 at=c.map(p=>{let a=0,z=L;for(let i=0;i<22;i++){const m=(a+z)/2,q=ps[1].getPointAtLength(m);(v?q.y<p[1]:rt?q.x>p[0]:q.x<p[0])?a=m:z=m}return a/L})};
const draw=u=>{const l=L*u,q=ps[1].getPointAtLength(l);[1,2].forEach(i=>{ps[i].style.strokeDasharray=`${l} ${L+99}`;ps[i].style.opacity=l<2?0:''});const w=fx.offsetWidth;fx.style.transform=`translate(${q.x-w/2}px,${q.y-w*1.02}px)`;const c=fx.firstElementChild,dx=q.x-(fx.lx??q.x);if(Math.abs(dx)>.4||Math.abs(q.y-(fx.ly??q.y))>.4){c?.walk?.(1,dx<0);clearTimeout(fx.wt);fx.wt=setTimeout(()=>c?.walk?.(0),260)}fx.lx=q.x;fx.ly=q.y};
build();draw(1);
if(still||!G){addEventListener('resize',()=>{build();draw(1)});return}
G.registerPlugin(ScrollTrigger);ScrollTrigger.config({ignoreMobileResize:true});
if(window.Lenis&&matchMedia('(pointer:fine)').matches){const l=new Lenis({lerp:.12,anchors:true});l.on('scroll',ScrollTrigger.update);G.ticker.add(t=>l.raf(t*1000));G.ticker.lagSmoothing(0)}
// البطل يبتعد بهدوء حين تنزل
G.to('.hp .wl',{yPercent:12,ease:'none',scrollTrigger:{trigger:'#hr',start:'top top',end:'bottom top',scrub:true}});
const mm=G.matchMedia(),road=pin=>{const o={u:0};let on=P.map(()=>null);draw(0);P.forEach(p=>G.set(p.children,{opacity:.28}));
 const lit=()=>P.forEach((p,i)=>{const y=o.u>=at[i]-.012;if(y===on[i])return;const f=on[i]===null&&!y;on[i]=y;if(f)return;G.to(p.children,{opacity:y?1:.28,duration:.35,overwrite:'auto'});G.fromTo(p.children[0],{scale:y?.7:1},{scale:1,duration:.7,ease:y?'back.out(2.6)':'none'})});
 G.to(o,{u:1,ease:'none',onUpdate(){draw(o.u);lit()},scrollTrigger:pin?{trigger:jr,start:'top top',end:'+=170%',pin:true,scrub:.6,anticipatePin:1,onRefreshInit:build,onRefresh:()=>{draw(o.u);lit()}}:{trigger:st,start:'top 62%',end:'bottom 72%',scrub:.4,onRefreshInit:build,onRefresh:()=>{draw(o.u);lit()}}});
 return()=>{P.forEach(p=>G.set(p.children,{clearProps:'all'}))}};
mm.add('(min-width:861px) and (min-height:640px)',()=>road(1));mm.add('(max-width:860px),(max-height:639px)',()=>road(0));
// دخول الأقسام مرة واحدة
$$('.try .l>*,.q,.crt>*,.jin>h2').forEach(e=>G.from(e,{y:44,opacity:0,duration:.8,ease:'power3.out',clearProps:'all',scrollTrigger:{trigger:e,start:'top 88%',once:true}}));
document.fonts?.ready.then(()=>ScrollTrigger.refresh());addEventListener('load',()=>ScrollTrigger.refresh());
})();
