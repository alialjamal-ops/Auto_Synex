# يضيف بصمة المحتوى لروابط التنسيق والسكربتات ويجدّد نسخة sw.js. شغّله قبل كل نشر، بعد tools/i18n/build.py
import re,os,glob,hashlib
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h=lambda p:hashlib.sha1(open(p,'rb').read()).hexdigest()[:8]
for f in glob.glob(R+'/*.html')+glob.glob(R+'/*/*.html'):
    s=open(f,encoding='utf8').read();d=os.path.dirname(f)
    def g(m):
        p=os.path.normpath(os.path.join(d,m[2]))
        if not os.path.exists(p): raise SystemExit(f'{f}: {m[2]} غير موجود')
        return f'{m[1]}{m[2]}?v={h(p)}"'
    n=re.sub(r'((?:src|href)=")((?!https?:|#|data:)[^"?#]+\.(?:css|js|svg|webmanifest))(?:\?v=\w+)?"',g,s)
    if n!=s: open(f,'w',encoding='utf8').write(n)
s=open(R+'/sw.js').read();core=re.findall(r"['\"]([^'\"]+)['\"]",re.search(r'CORE=\[([^\]]*)\]',s)[1])
a=hashlib.sha1(re.sub(r"V='[^']*'",'',s).encode())
for c in core:
    p=os.path.join(R,c if c not in('./','') else 'index.html')
    if not os.path.isfile(p): raise SystemExit('ناقص: '+c)
    a.update(open(p,'rb').read())
open(R+'/sw.js','w').write(re.sub(r"V='[^']*'",f"V='genius-{a.hexdigest()[:10]}'",s,count=1))
print('تم الختم')
