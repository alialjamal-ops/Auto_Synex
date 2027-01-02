import glob,json,os,re,sys,hashlib
sys.path.insert(0,'/home/claude/ch')
from PIL import Image
from clips import CLIPS,seq
S=.72;ONLY=None;R='/home/claude/site/';OUT=R+'art/a/';os.makedirs(OUT,exist_ok=True);M={};tot=0
SL=();src=sys.argv[1] if len(sys.argv)>1 else '/home/claude/ch/f30'
for n in('de','code','media','prompt'):
    M[n]={}
    for c in CLIPS:
        F=sorted(glob.glob(f'{src}/{n}/{c}-*.png'));full=len(seq(n,c));st=2 if c in SL else 1;exp=len(range(0,full,st))
        if len(F)!=exp:print('ناقص',n,c,len(F),exp);continue
        I=[Image.open(f).convert('RGBA') for f in F];bb=[i.getchannel('A').point(lambda v:255 if v>5 else 0).getbbox() for i in I];bb=[b for b in bb if b];x0=max(0,min(b[0] for b in bb)-1);y0=max(0,min(b[1] for b in bb)-1);x1=min(I[0].width,max(b[2] for b in bb)+1);y1=min(I[0].height,max(b[3] for b in bb)+1);w,h=x1-x0+2,y1-y0+2
        C=max(1,min(4096//w,round((len(I)*h/w)**.5)));rows=-(-len(I)//C);A=Image.new('RGBA',(C*w,rows*h))
        for k,i in enumerate(I):A.paste(i.crop((x0,y0,x1,y1)),(k%C*w+1,k//C*h+1))
        p=f'{OUT}{n}-{c}.webp';A.save(p,'WEBP',quality=42,alpha_quality=46,method=4);tot+=os.path.getsize(p)
        z=[round(q['z']) for q in seq(n,c)][::st];s=I[0].width/454
        M[n][c]=dict(n=len(I),c=C,w=w,h=h,x=round((x0-1)/s-62,1),y=round((y0-1)/s-72,1),s=round(s,4),l=CLIPS[c][2],**({'e':9} if CLIPS[c][2] and c!='idle' else {}),v=hashlib.sha1(open(p,'rb').read()).hexdigest()[:6],**({'z':z} if any(abs(v)>3 for v in z) else {}))
    print(n,len(M[n]),{c:os.path.getsize(f'{OUT}{n}-{c}.webp')//1024 for c in M[n]})
print('الكل',tot//1024,'KB')
s=open('/home/claude/ch/player30.js').read();s=re.sub(r'/\*META\*/.*?/\*END\*/',lambda _:'/*META*/'+json.dumps(M,separators=(',',':'))+'/*END*/',s,flags=re.S);open(R+'chars.js','w').write(s)
# صور ثابتة للاحتياط
for n in M:
    if 'kind' not in M[n]:continue
    for f,c,k in(('idle','idle',0),('talk','talk',17),('happy','happy',32),('kind','kind',28)):
        m=M[n][c];A=Image.open(f'{OUT}{n}-{c}.webp').convert('RGBA');k=min(k,m['n']-1);i=A.crop((k%m['c']*m['w'],k//m['c']*m['h'],k%m['c']*m['w']+m['w'],k//m['c']*m['h']+m['h']));V=Image.new('RGBA',(round(330*m['s']),round(367*m['s'])));V.paste(i,(round(m['x']*m['s']),round(m['y']*m['s'])),i);V.save(f'{R}art/m-{n}-{f}.webp',quality=82,method=6)
