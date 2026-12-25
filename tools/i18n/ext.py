# يستخرج مقاطع النص العربي من ملفات الواجهة: كل قطعة ثابتة بين علامات التنصيص أو وسوم HTML أو ${}
import re,sys
AR=re.compile(r'[\u0600-\u06ff]')
def strings(s):
    """يعيد (بداية، نهاية) لكل جزء ثابت من سلسلة نصية في JS (مع القوالب المتداخلة)"""
    out=[];i=0;n=len(s);stack=[]  # stack: '`' depth markers
    def tmpl(i):
        st=i
        while i<n:
            c=s[i]
            if c=='\\': i+=2;continue
            if c=='`': out.append((st,i));return i+1
            if c=='$' and s[i+1:i+2]=='{':
                out.append((st,i));i=code(i+2);st=i;continue
            i+=1
        return i
    def code(i,top=False):
        d=0;prev=''
        while i<n:
            c=s[i]
            if c in '"\'':
                st=i+1;j=st
                while j<n and s[j]!=c:
                    if s[j]=='\\': j+=1
                    j+=1
                out.append((st,j));i=j+1;prev='s';continue
            if c=='`': i=tmpl(i+1);prev='s';continue
            if c=='/' and s[i+1]=='/': 
                i=s.find('\n',i); 
                if i<0:return n
                continue
            if c=='/' and s[i+1]=='*': i=s.find('*/',i)+2;continue
            if c=='/' and (prev=='' or prev in '(,=:[!&|?{};\n+>' ):
                j=i+1;cl=0
                while j<n:
                    if s[j]=='\\': j+=2;continue
                    if s[j]=='[':cl=1
                    elif s[j]==']':cl=0
                    elif s[j]=='/' and not cl:break
                    elif s[j]=='\n':break
                    j+=1
                i=j+1;prev='r';continue
            if c=='{':d+=1
            if c=='}':
                if d==0 and not top:return i+1
                d-=1
            if not c.isspace():prev=c
            i+=1
        return i
    code(0,True);return out
def segs(s,html=False):
    R=[]
    if html:
        spans=[];p=0
        for m in re.finditer(r'<(script|style)\b[^>]*>.*?</\1>|<!--.*?-->',s,re.S):
            spans.append((p,m.start()));p=m.end()
        spans.append((p,len(s)))
    else: spans=strings(s)
    for a,b in spans:
        for m in re.finditer(r'[^<>"\n]+',s[a:b]):
            t=m.group()
            if AR.search(t):
                l=len(t)-len(t.lstrip());r=len(t.rstrip())
                R.append((a+m.start()+l,a+m.start()+r))
    return R
if __name__=='__main__':
    root='/home/claude/site/';seen={}
    for f in sys.argv[1:]:
        s=open(root+f).read();G=segs(s,f.endswith('html'))
        print('##',f,len(G))
        for a,b in G:
            t=s[a:b]
            if t in seen: continue
            seen[t]=1;print(t)
