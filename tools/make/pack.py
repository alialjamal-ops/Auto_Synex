import json,re,os,hashlib
from PIL import Image
R='/home/claude/site/';S=1.6;meta={}
for i in('de','code','media','prompt'):
    m=json.load(open(f'o/{i}.json'));ly=[l for l in m.pop('layers') if l!='glass'];P=[]
    for l in ly:
        im=Image.open(f'o/{i}-{l}.png').convert('RGBA');k=330*S/im.width;im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
        b=im.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox();b=(max(0,b[0]-2),max(0,b[1]-2),min(im.width,b[2]+2),min(im.height,b[3]+2));P.append((l,im.crop(b),b))
    P.sort(key=lambda p:-p[1].height);Wd=max(1060,max(p[1].width for p in P)+4);x=y=h=0;at={};pl=[]
    for l,c,b in P:
        if x+c.width>Wd: x=0;y+=h+3;h=0
        pl.append((c,x,y));at[l]=[x,y,c.width,c.height,round(b[0]/S,1),round(b[1]/S,1)];x+=c.width+3;h=max(h,c.height)
    A=Image.new('RGBA',(max(px+c.width for c,px,_ in pl),y+h))
    for c,px,py in pl:A.paste(c,(px,py))
    f=R+f'art/ch-{i}.webp';A.save(f,'WEBP',quality=88,method=6,alpha_quality=90)
    m['a']=at;m['s']=S;m['v']=hashlib.sha1(open(f,'rb').read()).hexdigest()[:6];meta[i]=m;print(i,A.size,os.path.getsize(f)//1024,'KB')
s=open(R+'chars.js').read();s=re.sub(r'/\*META\*/.*?/\*END\*/',lambda _:'/*META*/'+json.dumps(meta,separators=(',',':'))+'/*END*/',s,flags=re.S);open(R+'chars.js','w').write(s)
