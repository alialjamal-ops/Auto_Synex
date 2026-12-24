window.CFG={key:'pc1',id:'code',mono:true,db:true,
hello:'لا تحتاج أي خبرة. سنكتب أول برنامج معاً، والخطأ مسموح دائماً.',
hero:(nx,n,esc)=>`<div class="chero"><div class="w"><div><h1>من أول أمر<br>إلى مبرمج يفهم ما وراء الكود</h1><p>البروتوكولات، بايثون، جافا، المواقع، قواعد البيانات، التطبيقات، الأمن السيبراني، والذكاء الاصطناعي.</p><a class="btn pri" href="#l-${nx.id}">${n?'أكمل: '+esc(nx.t):'ابدأ من الصفر'}</a></div><div class="win3"><div class="eh"><i></i><i></i><i></i><span>main.py</span></div><pre dir="ltr" id="ty"></pre></div></div></div>`,
after:($,hl)=>{$('#ty').innerHTML=hl('name = "أنت"\nskills = ["protocols", "python",\n          "java", "web", "ai"]\n\nfor s in skills:\n    learn(s)\n\nprint(f"{name}: ready!")','py')},
tiles:[['#lab','keyboard','مختبر الكود','اكتب وشغّل Python وJavaScript وSQL وHTML'],['#projects','trophy','المشاريع العملية','عشرة مشاريع لملف أعمالك'],['#rev','brain','مراجعة ذكية','أخطاؤك أولاً'],['#cards','card','بطاقات المصطلحات','راجع في دقيقتين'],['#ref','books','المرجع','ابحث في كل الجداول والأمثلة']],
ref:['المرجع والبروتوكولات','كل شرح وجدول ومثال في مكان واحد','ابحث: DNS أو 443 أو for']};
