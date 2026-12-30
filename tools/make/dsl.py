import json,subprocess,re
R='/home/claude/site/';AR=re.compile('[\u0600-\u06ff]')
class Course:
    def __init__(s,c):
        s.c=c;s.L=json.load(open(f'{R}{c}/lessons.json'));s.Z=json.load(open(f'{R}{c}/deep.json'));s.T=json.load(open(f'{R}tools/i18n/{c}.json'));s.track={l['track']['id']:l['track'] for l in s.L};s.bank=[];s.new=[]
    def t(s,x):
        if isinstance(x,tuple):
            a,e=x;assert not AR.search(e),e

            if AR.search(a):s.T.setdefault(a,e)
            return a
        assert not AR.search(str(x)),('بلا ترجمة',x);return x
    def lesson(s,tr,id,after,title,goal,steps,z):
        s.L=[l for l in s.L if l['id']!=id];i=[l['id'] for l in s.L].index(after)
        st=[s.step(x) for x in steps];s.L.insert(i+1,{'track':s.track[tr],'id':id,'t':s.t(title),'g':s.t(goal),'s':st});s.Z[id]=[s.t(x) for x in z];s.new.append(id)
    def step(s,x):
        k=x[0];t=s.t
        if k=='i':return{'k':'i','x':t(x[1]),'ic':x[2],**({'ph':[x[3][0],t(x[3][1])]} if len(x)>3 else {})}
        if k=='c':return{'k':'c','q':t(x[1]),'o':[t(o) for o in x[2]],'e':t(x[3])}
        if k=='w':return{'k':'w','q':t(x[1]),'a':x[2],'e':t(x[3])}
        if k=='t':return{'k':'t','r':[[t(c) for c in r] for r in x[1]]}
        if k=='o':return{'k':'o','t':t(x[1]),'l':[t(c) for c in x[2]]}
        if k=='m':return{'k':'m','p':[[t(a),t(b)] for a,b in x[1]]}
        if k=='f':return{'k':'f','q':t(x[1]),'r':[[t(a),t(b)] for a,b in x[2]],'sol':t(x[3])}
        if k=='py':
            o={'k':'code','lang':'py','t':t(x[1]),'c':x[2].strip('\n'),'run':1};p=subprocess.run(['python3','-c',o['c']],capture_output=True,text=True,timeout=20,cwd='/tmp',input=(x[3] if len(x)>3 else ''));assert p.returncode==0,(x[1],p.stderr);o['out']=p.stdout.rstrip('\n');o['in']=x[3] if len(x)>3 else '';return o
        if k=='code':return{'k':'code','lang':x[1],'t':t(x[2]),'c':t(x[3]) if isinstance(x[3],tuple) else x[3].strip('\n')}
        if k=='v':return{'k':'v','v':x[1],'t':t(x[2]),'d':[[i[0],t(i[1]),t(i[2]),*i[3:]] for i in x[3]],**({'g':x[4]} if len(x)>4 else {})}
        if k=='x':
            r=lambda c:subprocess.run(['python3','-c',c],capture_output=True,text=True,timeout=20);p=r(x[4]);assert p.returncode==0,p.stderr;assert r(x[2]).stdout!=p.stdout
            return{'k':'x','q':t(x[1]),'lang':'py','st':x[2],'h':t(x[3]) if isinstance(x[3],tuple) and x[3][0]!=x[3][1] else (x[3][0] if isinstance(x[3],tuple) else x[3]),'sol':x[4],'out':p.stdout.rstrip('\n')}
        raise Exception(k)
    def vis(s,id,at,typ,title,items):
        l=next(l for l in s.L if l['id']==id);l['s']=[x for x in l['s'] if x['k']!='v'];l['s'].insert(at,s.step(('v',typ,title,items)))
    def q(s,dom,q,o,e,code=None):
        b={'d':dom,'q':s.t(q),'o':[s.t(x) for x in o],'e':s.t(e)};assert len(set(b['o']))==len(o)
        if code:b['c']=code.strip('\n')
        s.bank.append(b)
    def save(s):
        J=lambda p,o,**k:open(p,'w').write(json.dumps(o,ensure_ascii=False,**k))
        J(f'{R}{s.c}/lessons.json',s.L,separators=(',',':'));J(f'{R}{s.c}/deep.json',s.Z,separators=(',',':'));J(f'{R}tools/i18n/{s.c}.json',s.T,indent=0);J(f'{R}{s.c}/bank.json',s.bank,separators=(',',':'));print(s.c,len(s.L),'دروس،',len(s.bank),'سؤال بنك')
