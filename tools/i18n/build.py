#!/usr/bin/env python3
"""يبني النسخة الإنجليزية من الملفات العربية (المصدر هو العربي دائماً).
التشغيل من جذر المستودع:  python3 tools/i18n/build.py
المخرجات: index.html و {code,media,prompt}/index.html و *.en.js و *.en.json
كورس الألمانية عربي دائماً. أي نص عربي جديد بلا ترجمة يوقف البناء ويُطبع: أضفه إلى ui.json أو ملف الكورس."""
import json,re,os,sys
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..','..','');sys.path.insert(0,H)
from ext import segs,AR
from patch import PATCH
J=lambda n:json.load(open(os.path.join(H,n+'.json')))
UI=J('ui');CS={**J('code'),**J('media'),**J('prompt')};miss={}
def ui(f,s,html):
    L=segs(s,html);out=[];p=0
    for a,b in L:
        t=s[a:b];v=UI.get(t,CS.get(t))
        if v is None: miss.setdefault(f,[]).append(t);v=t
        if not html:
            # أي علامة اقتباس حول المقطع تُهرَّب
            q=quote(s,a)
            v=re.sub(r'(?<!\\)'+re.escape(q),'\\\\'+q,v) if q else v
        out+=[s[p:a],v];p=b
    return''.join(out)+s[p:]
_c={}
def quote(s,a):
    from ext import strings
    k=id(s)
    if k not in _c: _c.clear();_c[k]=strings(s)
    for x,y in _c[k]:
        if x<=a<=y: return s[x-1] if s[x-1] in '\'"`' else '`'
    return ''
WJ='\u2060' # علامة خفية تسبق الكود كي يعرفه المحرّك في النسخة الإنجليزية
def code(v): return WJ+v if isinstance(v,str) and not AR.search(v) and re.search('[A-Za-z0-9]',v) else v
def mark(s):
    k=s.get('k')
    if k in('c',None) and 'o' in s: s['o']=[code(x) for x in s['o']]
    if k=='o': s['l']=[code(x) for x in s['l']]
    if k=='m': s['p']=[[code(x) for x in p] for p in s['p']]
    if k=='t': s['r']=[[code(x) for x in r] for r in s['r']]
    if k=='x' and 'h' in s: s['h']=code(s['h'])
def walk(o,f):
    if isinstance(o,str):
        if not AR.search(o): return o
        v=CS.get(o)
        if v is None: miss.setdefault(f,[]).append(o);return o
        return v
    if isinstance(o,list): return[walk(x,f) for x in o]
    if isinstance(o,dict): return{k:walk(v,f) for k,v in o.items()}
    return o
def patch(f,s):
    for a,b in PATCH.get(f,[]):
        if a not in s: sys.exit(f'patch not found in {f}: {a[:80]}')
        s=s.replace(a,b)
    return s
rd=lambda f:open(R+f,encoding='utf8').read()
def wr(f,s): open(R+f,'w',encoding='utf8').write(s)
JS=['hub.js','home.js','assist.js','engine.js','path.js','quest.js','flow.js','scene.js','cert.js','code/cfg.js','media/cfg.js','prompt/cfg.js']
for f in JS: wr(f[:-3]+'.en.js','// ملف مولّد: عدّل '+f+' ثم شغّل tools/i18n/build.py\n'+patch(f,ui(f,rd(f),False)))
SW='<script>try{if(localStorage.getItem("glang")=="ar")location.replace("ar.html"+location.search+location.hash)}catch(e){}</script>'
for f in['ar.html','code/ar.html','media/ar.html','prompt/ar.html']:
    s=rd(f);s=re.sub(r'<a class="lang".*?</a>','<a class="lang" data-lang="ar" href="ar.html" hreflang="ar" lang="ar" aria-label="التبديل إلى العربية"><i></i><span>العربية</span></a>',s)
    k='\x00L\x00';sw=re.search(r'<a class="lang".*?</a>',s)[0];s=s.replace(sw,k);s=ui(f,s,True)
    s=re.sub(r'((?:content|aria-label|alt|placeholder|title)=")([^"]*[\u0600-\u06ff][^"]*)"',lambda m:m[0],s).replace(k,sw)
    s=s.replace('lang="ar" dir="rtl"','lang="en" dir="ltr"',1).replace('<meta charset="utf-8">','<meta charset="utf-8">'+SW,1)
    s=re.sub(r'(src="(?:\.\./)?(?:hub|home|assist|engine|path|quest|flow|scene|cert|cfg))(?:\.en)?\.js(?:\?v=\w+)?"',r'\1.en.js"',s).replace('readex-pro-arabic-wght','readex-pro-latin-wght')
    wr(f.replace('ar.html','index.html'),patch(f,s))
for c in('code','media','prompt'):
    for n in('lessons','cases','deep','projects','std','bank','scenes'):
        d=json.load(open(f'{R}{c}/{n}.json'))
        if c=='code' and n=='lessons': [mark(x) for l in d for x in l['s']]
        if c=='code' and n=='cases': [mark(x) for v in d.values() for x in v['q']]
        if c=='code' and n=='bank':
            for x in d: x['o']=[code(v) for v in x['o']]
        d=walk(d,f'{c}/{n}')
        if c=='prompt' and n=='lessons':
            for l in d:
                for x in l['s']:
                    if x['k']=='f': x['r']=[[{'Border':'Limits','Objective':'Goal'}.get(a,a),b] for a,b in x['r']]
        wr(f'{c}/{n}.en.json',json.dumps(d,ensure_ascii=False,separators=(',',':')))
if miss:
    n=0
    for f,L in miss.items():
        print('##',f)
        for t in dict.fromkeys(L): print(t);n+=1
    sys.exit(f'{n} نصاً بلا ترجمة')
print('تم البناء')
