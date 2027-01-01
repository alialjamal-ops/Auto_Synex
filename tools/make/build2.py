import json,re,os,sys,math,copy
sys.path.insert(0,'/home/claude/g2')
from PIL import Image
from de2 import T
S='/home/claude/site/de/';FL='/home/claude/g/node_modules/@lobehub/fluent-emoji-3d/assets/'
L=json.load(open(S+'data/lessons.json'));DP=json.load(open(S+'data/deep.json'));old=[l for l in L if l['id'] not in {t['id'] for t in T}]
have={v['de'] for l in old for v in l['v']}
def emo(e):
    for k in('-'.join('%x'%ord(ch) for ch in e),'-'.join('%x'%ord(ch) for ch in e if ch!='\ufe0f')):
        for x in('.webp','.png'):
            if os.path.exists(FL+k+x):return Image.open(FL+k+x).convert('RGBA').resize((120,120),Image.LANCZOS)
miss=[];dup=[];new=[]
two=lambda s:[x.strip() for x in s.rsplit(' = ',1)]
for t in T:
    v=[];ims=[]
    for i,r in enumerate(t['v'].strip().split('\n')):
        de,pl,ar,em=r.split('|');im=emo(em)
        if im is None:miss.append((t['id'],de,em));im=Image.new('RGBA',(120,120))
        if de in have:dup.append((t['id'],de))
        have.add(de);v.append({'de':de,'pl':pl,'ar':ar,'p':i});ims.append(im)
    rows=math.ceil(len(ims)/6);sh=Image.new('RGBA',(768,rows*128))
    for k,im in enumerate(ims):sh.paste(im,(k%6*128+4,k//6*128+4),im)
    sh.save(S+f"img/{t['id']}.webp",quality=88,method=6)
    b=[{'k':'t','r':x} if k=='t' else {'k':k,'x':x} for k,x in t['b']]
    for r in t['e'].strip().split('\n'):de,ar=two(r);b.append({'k':'e','de':de,'ar':ar})
    d=[]
    for r in t['d'].strip().split('\n'):de,ar=two(r[2:]);d.append({'s':r[0],'de':de,'ar':ar})
    n=[]
    for r in t['n'].split(';'):
        de,ar=two(r);g=de[0]=='*';n.append({'de':de.lstrip('*'),'ar':ar,**({'g':1} if g else {})})
    q=lambda a:[{'t':'c','q':x,'o':o,'e':e} for x,o,e in a]
    for x,o,e in t['q']+t['dq']:assert len(set(o))==3,(t['id'],x)
    new.append(dict(id=t['id'],lv=t['lv'],de=t['de'],ar=t['ar'],goal=t['goal'],v=v,g=[{'h':t['h'],'b':b}],d=d,q=q(t['q']),dq=q(t['dq']),dt=t['dt'],rows=rows,n=n,nv=1));DP[t['id']]=t['z']
print('رموز ناقصة',miss);print('مكرر',dup)
O=[]
for lv in('A0','A1','A2','B1','B2'):O+=[l for l in old if l['lv']==lv]+[l for l in new if l['lv']==lv]
if not miss and not dup:
    J=lambda f,o:json.dump(o,open(S+'data/'+f,'w'),ensure_ascii=False,separators=(',',':'));J('lessons.json',O);J('deep.json',DP);print('تم',len(O),sum(len(l['v']) for l in O))
