// ملف مولّد: عدّل flow.js ثم شغّل tools/i18n/build.py
// السلاسة: انتقال بين الصفحات والأسئلة، والعودة إلى المكان نفسه، ومتابعة الدرس من حيث توقّف، ولوحة المفاتيح
(()=>{
const D=document,calm=matchMedia('(prefers-reduced-motion:reduce)').matches,rtl=()=>D.documentElement.dir=='rtl'?1:-1;
try{history.scrollRestoration='manual'}catch{}
const pos={};let cur=location.hash,back=1,vt=null;
addEventListener('click',e=>{const a=e.target.closest?.('a[href^="#"]');if(a)back=!!a.closest('.gt')},true);
// صفحة إلى صفحة. render ترسم وتصعد إلى الأعلى، ثم نعيد المكان إن كانت عودة
const nav=render=>{const to=location.hash,y=scrollY;if(to!=cur&&!D.body.classList.contains('fs'))pos[cur]=y;const bk=back&&pos[to]!=null;cur=to;back=1;const go=()=>{render();if(bk)scrollTo(0,pos[to])};
 if(calm||!D.startViewTransition||D.hidden)return go();D.documentElement.dataset.nv=bk?'b':'f';try{vt?.skipTransition()}catch{}const t=vt=D.startViewTransition(go);t.ready.catch(()=>{});t.finished.catch(()=>{}).then(()=>{if(vt==t)vt=null});t.updateCallbackDone.catch(e=>{console.error(e)})};
// سؤال إلى سؤال: القديم يخرج بينما يدخل الجديد
const swap=box=>{if(calm||!box?.firstElementChild||D.hidden)return;const r=box.getBoundingClientRect(),g=box.cloneNode(true),old=[...box.querySelectorAll('canvas')];
 [...g.querySelectorAll('canvas')].forEach((c,i)=>{const o=old[i];if(o?.width)try{c.width=o.width;c.height=o.height;c.getContext('2d').drawImage(o,0,0)}catch{}});
 g.querySelectorAll('g-char').forEach(x=>{const d=D.createElement('div');d.className=x.className;d.style.cssText=x.style.cssText+';position:relative;display:inline-block;aspect-ratio:330/367';d.append(...x.childNodes);x.replaceWith(d)});
 g.removeAttribute('id');g.querySelectorAll('[id]').forEach(x=>x.removeAttribute('id'));g.querySelectorAll('video,audio,iframe').forEach(x=>x.remove());g.classList.remove('in');g.classList.add('gho');g.setAttribute('aria-hidden','true');g.inert=true;
 g.style.cssText=`position:fixed;left:${r.left}px;top:${r.top}px;width:${r.width}px;height:${r.height}px;margin:0;z-index:3;pointer-events:none;overflow:visible`;D.body.append(g);
 const end=()=>g.remove();g.animate([{opacity:1,transform:'none'},{opacity:0,transform:`translateX(${30*rtl()}px) scale(.985)`}],{duration:170,easing:'cubic-bezier(.4,0,1,1)',fill:'forwards'}).onfinish=end;setTimeout(end,400)};
// متابعة الدرس
const K=()=>'gres-'+(D.documentElement.dataset.course||'')+(D.documentElement.lang=='en'?'-en':'');
const keep={set:o=>{try{localStorage.setItem(K(),JSON.stringify({...o,at:Date.now()}))}catch{}},clear:()=>{try{localStorage.removeItem(K())}catch{}},
 get:(id,seed)=>{let o;try{o=JSON.parse(localStorage.getItem(K())||'null')}catch{}if(!o||o.id!=id||Date.now()-o.at>1728e5||!(o.n>0)||!Array.isArray(o.Q)||o.n>=o.Q.length)return null;
  // العناصر المتطابقة ترجع كائناً واحداً، لأن التصحيح يقارن بينها
  const m=new Map(),w=(v,top)=>{if(!v||typeof v!='object')return v;const k=JSON.stringify(v);if(!top&&m.has(k))return m.get(k);if(!Object.isFrozen(v))for(const q in v)v[q]=w(v[q]);if(!top)m.set(k,v);return v};if(seed)w(seed,1);o.Q=o.Q.map(q=>w(q,1));return o}};
const chip=(gt,fn)=>{const b=D.createElement('button');b.type='button';b.className='rsm';b.textContent='Start over';b.onclick=()=>{keep.clear();fn()};gt.after(b);return b};
// الأرقام تختار، والإدخال يتابع
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey||/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)||!D.body.classList.contains('fs'))return;const k=+e.key;if(k>0&&k<7){const b=D.querySelectorAll('#gs .opts button, .sop .opts button')[k-1];if(b&&!b.disabled){e.preventDefault();b.click()}}else if(e.key=='Enter'&&(e.target==D.body||e.target.disabled)){const g=D.querySelector('#gn');if(g&&!g.disabled){e.preventDefault();g.click()}}});
window.FL={nav,swap,keep,chip,pre:u=>{if(u){const i=new Image();i.decoding='async';i.src=u}}};
})();
