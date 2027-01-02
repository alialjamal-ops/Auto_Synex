# لقطات الأنيميشن. كل لقطة تبدأ وتنتهي بوضعية الوقوف نفسها كي تتصل ببعضها بلا قفزة
import math
FPS=30
pi=math.pi;s=math.sin;c=math.cos
DEF=dict(x=0,z=0,yaw=0,rp=0,rr=0,sq=0,bx=0,bz=0,bp=0,br=0,by=0,hx=0,hz=0,hf=0,hy=0,hp=0,hr=0,fl=0,
 aL=.14,eL=.12,wL=0,aR=.14,eR=.12,wR=0,hL=0,hR=0,dL=0,dR=0,gL='heart',gR='heart',fLx=0,fLy=0,fLz=0,fLp=0,fRx=0,fRy=0,fRz=0,fRp=0,ta=0,tb=0,tc=0,ear=0,earL=0,earR=0,ant=0,ant2=0,
 es=1,b=0,lid=0,arc=0,sad=0,ba=0,bw=0,sm=.55,op=0,ro=0,mw=1,bl=.55,gx=0,gy=0,wk=0,tear=0,spin=0,flip=0,hsR=1,mg=0,book=0,mag=0,pen=0,pw=0,pv=0,cup=0,cy=0)
def e(u):u=max(0,min(1,u));return u*u*(3-2*u)
def K(t,*k):
    if t<=k[0][0]:return k[0][1]
    for (a,x),(b,y) in zip(k,k[1:]):
        if t<=b:return x+(y-x)*e((t-a)/(b-a) if b>a else 1)
    return k[-1][1]
def blink(t,*at):return max([0]+[max(0,1-abs(t-a)/.11) for a in at])
def env(t,T,a=.22,b=.3):return e(t/a)*e((T-t)/b)
W2=2*pi
# قفزة: استعداد، انطلاق، طيران، هبوط
def hop(u,h,cr=14):
    if u<.2:q=s(u/.2*pi/2);return dict(bz=-cr*q,sq=.10*q,z=0)
    if u<.3:q=(u-.2)/.1;return dict(bz=-cr*(1-q),sq=.10-.2*q,z=h*.25*q)
    if u<.78:
        q=(u-.3)/.48;return dict(bz=0,sq=-.10*(1-q)**2,z=h*(.25*(1-q)+1.5*4*q*(1-q)*.6))
    q=(u-.78)/.22;return dict(bz=-cr*.9*s(q*pi),sq=.13*s(q*pi),z=0)
def mouth(t,k=1):
    a=abs(s(t*9.2))*.6+abs(s(t*14.7+.6))*.4;return max(0,a*.75-.05)*k
# ---------- الدورات ----------
def idle(t,T,i):
    u=t/T;look=K(t,(0,0),(1.0,0),(1.25,1),(2.0,1),(2.25,-.8),(2.9,-.8),(3.2,0),(T,0));br=s(u*W2*2)
    return dict(bz=-1.6+1.6*c(u*W2*2)-.0,sq=.012*(1-c(u*W2*2))/2,hy=.42*look,hr=.05*look+.02*s(u*W2),gx=.55*look,bx=3*s(u*W2),br=.02*s(u*W2),aL=.14+.04*(1-c(u*W2*2))/2,aR=.14+.04*(1-c(u*W2*2))/2,b=blink(t,.55,2.12,3.55),ear=-.12*abs(look),earL=-.25*max(0,s((t-1.4)*18))*(1.4<t<1.75),ta=.10*s(u*W2*2),tb=.22*s(u*W2*2-.6),hy2=0)
def talk(t,T,i):
    u=t/T;return dict(op=mouth(t)*1.0,sm=.6,hy=.22*s(u*W2),hr=.07*s(u*W2*2),hp=.05*s(u*W2*3),by=.12*s(u*W2),bz=-2-2*c(u*W2*3)+0,
     aR=.35+.75*max(0,s(u*W2))+.15*s(u*W2*3),eR=1.1+.35*s(u*W2*2),wR=-.5*max(0,s(u*W2))-.15,aL=.25+.6*max(0,-s(u*W2)),eL=1.0+.3*c(u*W2*2),wL=-.45*max(0,-s(u*W2))-.1,b=blink(t,.9,2.0),bw=-2*max(0,s(u*W2*2)),ba=.1,ear=-.15,ta=.12*s(u*W2*2),tb=.25*s(u*W2*2-.7),bl=.7)
def listen(t,T,i):
    u=t/T;return dict(hr=.16+.03*s(u*W2),hy=-.12,hp=.06,hf=-5,bp=.05,es=1.06,sm=.45,ear=-.35,b=blink(t,.7,2.1),bz=-1.5+1.5*c(u*W2*2),ta=.08*s(u*W2*2),tb=.18*s(u*W2*2-.6),aL=.18,aR=.18,ba=.12,bw=-2)
def think(t,T,i):
    u=t/T;tap=max(0,s(u*W2*4));return dict(hR=1,gR='chin',hL=.9,gL='belly',hr=-.16+.05*s(u*W2),hy=.3+.12*s(u*W2),hp=-.10,gx=.5+.3*s(u*W2),gy=-.85,sm=-.05+.1*s(u*W2),mw=.6,ba=.1,bw=-3-2*s(u*W2),wk=0,b=blink(t,1.3,2.7),fRp=.32*tap,bz=-1+c(u*W2*2),ear=-.1+.15*s(u*W2),earR=.25*s(u*W2*2),ta=.06*s(u*W2),tb=.3*s(u*W2),ant=.22*s(u*W2*2))
def dance(t,T,i):
    u=t/T;b=s(u*W2*2);h=abs(s(u*W2*2));sp=0
    return dict(bx=13*b,br=.16*b,bz=-9*(1-h),sq=.05*(1-h),hr=-.22*b,hy=.25*b,hx=3*b,fLz=14*max(0,b),fRz=14*max(0,-b),fLp=-.3*max(0,b),fRp=-.3*max(0,-b),yaw=.35*s(u*W2),aL=1.5+.9*b,eL=1.1-.5*b,aR=1.5-.9*b,eR=1.1+.5*b,arc=1 if u%.5<.36 else 0,sm=1,op=.5+.25*h,bl=1,ta=.3*b,tb=.5*s(u*W2*2-.8),ear=-.2,ant=.4*b,z=0)
def walk(t,T,i):
    a=t/T*W2;return dict(yaw=.8,fLy=-26*s(a),fRy=26*s(a),fLz=13*max(0,c(a)),fRz=13*max(0,-c(a)),fLp=-.45*s(a),fRp=.45*s(a),bz=4*abs(c(a))-3,br=.06*s(a),by=.18*s(a),hy=-.35-.1*s(a),hr=.05*s(a*2),wL=.75*s(a),wR=-.75*s(a),aL=.2,aR=.2,eL=.3,eR=.3,sm=.8,bl=.7,ta=.16*s(a),tb=.4*s(a-.8),ear=.12*abs(c(a)),ant=.2*s(a*2),b=0)
def cry(t,T,i):
    u=t/T;j=s(u*W2*6);return dict(bz=-10+1.4*j,sq=.05,bp=.14,hp=.26,hr=.07*s(u*W2),hz=-3+1.2*j,aL=.05,aR=.05,eL=-.15,eR=-.15,wL=-.12,wR=-.12,sad=1,ba=1,bw=-3,lid=.22,gy=.7,sm=-1,mw=.8+.08*j,ear=.95,ta=.28,tb=.2,tear=(t/T*3)%1 or .001,bl=.35,ant=.8,fl=-.12)
def sleep(t,T,i):
    u=t/T;q=(1-c(u*W2))/2;return dict(bz=-7-3*q,hp=.22+.10*q,hr=.14,hz=-2-3*q,lid=0,b=1,sm=.1,mw=.7,ro=1 if q>.55 else 0,op=.12*q,ear=.5,aL=.06,aR=.06,ta=.25,tb=.35,ant=.6,bl=.6,sq=.02+.02*q)
# ---------- لقطات تُعرض مرة ----------
def wave(t,T,i):
    v=env(t,T,.3,.35);h=hop(min(1,t/.6),16,7) if t<.6 else dict(bz=0,sq=0,z=0);w=s((t-.3)*13)
    return dict(h,aR=.14+v*1.62,eR=.12+v*(.65+.6*w),dR=45*v,hr=-.13*v,hy=.12*v,br=-.07*v,bx=-3*v,sm=.55+.45*v,op=.55*v*(t<T-.5),arc=1 if .75<t<1.15 else 0,bl=.55+.4*v,ear=-.3*v,ta=.25*s(t*9)*v,tb=.35*s(t*9-.8)*v,b=0,aL=.14+.25*v,ant=.3*w*v)
def happy(t,T,i):
    if t<.95:
        h=hop(t/.95,62,20);u=e((t-.24)/.5);return dict(h,yaw=W2*u,aL=K(t,(0,.14),(.19,-.1),(.4,1.95),(.8,1.8),(.95,1.4)),aR=K(t,(0,.14),(.19,-.1),(.4,1.95),(.8,1.8),(.95,1.4)),eL=.55,eR=.55,dL=30,dR=30,wL=K(t,(0,0),(.19,.6),(.4,0)),wR=K(t,(0,0),(.19,.6),(.4,0)),fLz=6 if .3<t<.75 else 0,fRz=0,fLp=.4*(.3<t<.75),fRp=.4*(.3<t<.75),arc=1 if t>.12 else 0,sm=1,op=.75*e(t/.2),bl=1,ear=-.4,ta=.3,tb=.4*s(t*8))
    u=(t-.95)/(T-.95);v=1-e((u-.6)/.4);p=s(min(1,(t-.95)/.7)*pi*2);return dict(bz=-5*abs(p),aL=.14,hL=v,gL='belly',aR=.14+v*(1.25+.45*abs(p)),eR=.12+v*(1.1),dR=45*v,hr=.10*s(t*7)*v,hy=0,arc=1 if u<.62 else 0,sm=.55+.45*v,op=.6*v*(u<.7),bl=.6+.4*v,ta=.28*s(t*12)*v,tb=.4*s(t*12-.8)*v,ear=-.3*v)
def cheer(t,T,i):
    u=t/T;q=(t%.8)/.8;h=hop(q,46,16);n=int(t/.8);v=env(t,T,.3,.3);d=1 if n%2 else -1
    return dict(h,yaw=.35*d*s(q*pi)*v,aL=.14+v*(1.75+.25*s(t*15)),aR=.14+v*(1.75-.25*s(t*15)),eL=.12+v*(.55+.35*s(t*11)),eR=.12+v*(.55-.35*s(t*11)),dL=30*v,dR=30*v,hr=.12*d*s(q*pi)*v,arc=1 if .1<t<T-.25 else 0,sm=1,op=.85*v,bl=1,ear=-.4*v,ta=.35*s(t*14)*v,tb=.5*s(t*14-.8)*v,fLp=.4*(.3<q<.75),fRp=.4*(.3<q<.75),ant=.4*s(t*11)*v,fl=.08*v)
def sad(t,T,i):
    v=e(t/.45)*(1-e((t-(T-.45))/.45));sh=s(max(0,t-.7)*8)*v*(t<T-.6);nod=max(0,s((t-1.0)*6)) if t>1 else 0
    return dict(z=0,sq=-.05*s(min(1,t/.2)*pi)+.05*v,bz=-11*v,bp=.13*v,hp=.27*v,hz=-3*v,hr=.07*v,hy=.17*sh,aL=.14-.1*v,aR=.14-.1*v,eL=.12-.3*v,eR=.12-.3*v,wL=-.15*v,wR=-.15*v,sad=v,ba=v,bw=-3*v,lid=.2*v,gy=.75*v,gx=-.2*v,sm=.55-1.5*v,mw=1-.2*v,ear=.95*v,ta=.28*v,tb=.2*v,tear=0 if t<.55 or t>T-.5 else ((t-.55)/1.15)%1+.001,ro=0,b=blink(t,.62,1.7),bl=.45,ant=.8*v,fl=-.12*v)
def kind(t,T,i):
    v=env(t,T,.35,.35);n=s((t-.5)*7)*(t>.5)*(t<1.6);w=e((t-1.45)/.3)*(1-e((t-(T-.35))/.35))
    return dict(hp=.08*v+.10*max(0,n)*v,hr=-.14*v,hy=-.10*v,bp=.05*v,sm=.55+.35*v,ba=.45*v,bw=-2*v,sad=.12*v,bl=.55+.35*v,hL=v,gL='heart',aR=.14+w*1.5,eR=.12+w*(.7+.4*s(t*12)),dR=45*w,arc=1 if 1.7<t<2.3 else 0,op=.35*w,ear=.1*v,ta=.18*s(t*6)*v,tb=.3*s(t*6-.7)*v,b=blink(t,.75),bz=-3*max(0,n)*v)
def laugh(t,T,i):
    v=env(t,T,.25,.35);j=abs(s(t*13));return dict(bz=-3*v*j,sq=.045*v*j,hp=-.20*v+.04*j*v,hr=.10*s(t*4)*v,bp=-.07*v,hL=v,gL='belly',hR=v,gR='belly',arc=1 if .18<t<T-.25 else 0,sm=1,op=v*(.65+.3*j),bl=.55+.6*v,ear=-.2*v+.12*j*v,ta=.2*s(t*13)*v,tb=.3*s(t*13-.8)*v,ant=.35*s(t*13)*v,tear=0)
def surprise(t,T,i):
    v=e(t/.12)*(1-e((t-(T-.4))/.4));h=hop(min(1,t/.55),30,8) if t<.55 else dict(bz=0,sq=0,z=0)
    return dict(h,aL=.14+1.25*v,aR=.14+1.25*v,eL=.12+.75*v,eR=.12+.75*v,es=1+.24*v,ro=1 if v>.45 else 0,op=.75*v,bw=-9*v,hp=-.14*v,bp=-.06*v,ear=-.6*v,ta=.4*v,tb=-.6*v,hf=8*v,b=blink(t,.85,1.05),bl=.6,ant=-.5*v)
def proud(t,T,i):
    v=env(t,T,.35,.35);n=max(0,s((t-.6)*6))*(t>.6)*(t<1.7);return dict(bp=-.13*v,hp=-.12*v+.12*n,aL=.14+.95*v,eL=.12-1.75*v,aR=.14+.95*v,eR=.12-1.75*v,wL=-.05,wR=-.05,bz=3*v,sq=-.035*v,hr=-.08*v,hy=.18*v,arc=1 if .5<t<1.7 else 0,sm=.55+.45*v,ba=.1*v,bl=.6+.4*v,ear=-.25*v,ta=.2*s(t*7)*v,tb=.35*s(t*7-.7)*v,wk=1 if 1.75<t<2.05 else 0)
def point(t,T,i):
    v=env(t,T,.3,.35);j=s(t*9)*.10*(t>.5)*(t<T-.5);return dict(aR=.14+2.0*v+j,eR=.12+.25*v,dR=40*v,hr=.12*v,hy=.25*v,hp=-.14*v,gx=.5*v,gy=-.7*v,sm=.55+.3*v,op=.4*v*(t<1),br=.05*v,bx=3*v,bw=-3*v,ear=-.25*v,ta=.15*s(t*6)*v,tb=.25*s(t*6-.7)*v,hL=v,gL='belly',b=blink(t,1.25))
def shy(t,T,i):
    v=env(t,T,.35,.4);return dict(yaw=-.28*v,hy=-.22*v,hp=.14*v,hr=.12*v+.03*s(t*8)*v,hL=v,hR=v,gL='chin',gR='chin',br=.05*s(t*6)*v,bl=.55+.95*v,sm=.55+.4*v,mw=1-.25*v,arc=1 if .7<t<1.6 else 0,gx=-.6*v,gy=.5*v,fLp=.25*max(0,s(t*8))*v,ear=.3*v,ta=.2*s(t*5)*v,tb=.5*v)
def dizzy(t,T,i):
    v=env(t,T,.3,.4);a=t*7;return dict(yaw=.0,rr=.10*s(a)*v,rp=.05*c(a)*v,hr=.25*s(a-.6)*v,hp=.12*c(a-.6)*v,bx=8*s(a)*v,aL=.14+.9*v+.4*s(a)*v,aR=.14+.9*v-.4*s(a)*v,eL=.6*v,eR=.6*v,spin=a*1.4 if .2<t<T-.35 else 0,sm=.55-.6*v,op=.3*v,mw=.9,ear=.4*v,ta=.3*s(a)*v,tb=.5*s(a-1)*v,ant=.6*s(a)*v)
def special(t,T,i):
    v=env(t,T,.3,.35)
    if i=='de': # يلحق ذيله
        u=e((t-.25)/(T-.6));q=(t*3.2)%1;return dict(yaw=-W2*2*u,z=5*abs(s(t*10))*v,hr=-.18*v,hy=-.45*v,hp=.08*v,aL=.14+.7*v,aR=.14+.7*v,wL=-.8*v,wR=-.8*v,fLy=-10*s(t*16)*v,fRy=10*s(t*16)*v,sm=.9,op=.55*v,ta=.1*v,tb=.15*v,ear=.25*v,bl=.8)
    if i=='code': # رأسه يدور كاملاً ثم يستغرب
        u=e((t-.35)/1.1);return dict(hy=W2*u,hz=K(t,(0,0),(.35,12),(1.45,12),(1.7,0)),bz=-5*v*(t<.4),aL=.14+1.2*v,aR=.14+1.2*v,eL=.12+1.2*v,eR=.12+1.2*v,sm=.55+.2*v,es=1+.18*v*(t>1.4),ro=1 if 1.5<t<2.0 else 0,op=.4*(1.5<t<2.0),ant=.8*s(t*14)*v,bw=-4*v*(t>1.4))
    if i=='media': # ينفش ريشه ويلف رأسه كالبومة
        return dict(hy=K(t,(0,0),(.4,-2.2),(1.0,-2.2),(1.6,0)),sq=.05*s(t*34)*(1.6<t<2.1),br=.05*s(t*34)*(1.6<t<2.1),aL=.14+1.15*v*(t>1.4)*e((t-1.4)/.2)+.3*s(t*30)*(1.6<t<2.1),aR=.14+1.15*v*e((t-1.4)/.2)-.3*s(t*30)*(1.6<t<2.1),bz=2*v,b=blink(t,.2,2.2),sm=.6)
    return dict(rr=.22*s(t*5.2)*v,hr=-.3*s(t*5.2-.9)*v,fl=.16*abs(s(t*5.2))*v,aL=.14+1.4*v,aR=.14+1.4*v,eL=.5*s(t*5.2)*v,eR=-.5*s(t*5.2)*v,arc=1 if .5<t<1.8 else 0,op=.5*v,sm=.95,bl=.9,z=3*abs(s(t*5.2))*v)
def clap(t,T,i):
    u=t/T;q=abs(s(u*W2*2));return dict(hL=1-.42*q,hR=1-.42*q,gL='clap',gR='clap',aL=.9,aR=.9,eL=.5,eR=.5,dL=60,dR=60,bz=-5*(1-q),sq=.03*(1-q),hr=.09*s(u*W2),hy=.10*s(u*W2),hp=-.05,arc=1 if u<.75 else 0,sm=1,op=.45+.25*q,bl=.95,ear=-.25,ta=.18*s(u*W2*2),tb=.35*s(u*W2*2-.7),bx=4*s(u*W2),ant=.2*s(u*W2*2))
def read(t,T,i):
    u=t/T;l=(u*2)%1;turn=e((u-.44)/.05)*(1-e((u-.53)/.05));return dict(book=1,hL=1,hR=1,gL='book',gR='book',hp=.20-.04*turn,hy=.16*(l*2-1)*(l<.9),gx=(l*1.5-.75) if l<.86 else .55-1.3*(l-.86)/.14,gy=.95,lid=.04,sad=.22,b=blink(t,1.55),sm=.45+.3*(u>.55)*(u<.85),bz=-2+1.5*c(u*W2*2),hr=.04*s(u*W2),ear=-.1,earL=-.3*max(0,s((t-1.9)*18))*(1.9<t<2.25),ta=.08*s(u*W2*2),tb=.2*s(u*W2*2-.6),bw=-4*(u>.55)*(u<.8),ba=.38,fRp=.25*max(0,s(u*W2*4))*(u>.5))
def hint(t,T,i):
    v=env(t,T,.4,.35);k=s(t*3.2);return dict(mag=1 if .16<t<T-.16 else 0,mg=e((t-.3)/.25)*(1-e((t-(T-.42))/.2)),hR=v,gR='mag',hL=v,gL='belly',bp=.10*v,bx=9*k*v,br=.05*k*v,hy=.05*k*v,hp=.05*v,sm=.5+.3*v,op=.3*(1.0<t<1.5),mw=.85,bw=-5*v,ba=.3*v,b=blink(t,1.25),ear=-.3*v,ta=.12*s(t*6)*v,tb=.3*s(t*6-.7)*v)
def high(t,T,i):
    u=t/T;q=(1-c(u*W2*2))/2;return dict(aR=1.95,eR=.35+.12*s(u*W2*2),dR=70,hsR=1.95+.12*q,hL=1,gL='belly',hr=-.12,hy=.10,hp=-.05,bz=-4+5*q,sq=.02*(1-q),br=.05,bx=-5,arc=1 if .55<u<.8 else 0,sm=1,op=.5,bl=.9,bw=-3,ear=-.35,ta=.2*s(u*W2*2),tb=.4*s(u*W2*2-.7),fLp=-.0,b=0)
def flip(t,T,i):
    u=t/1.15
    if u<1:
        h=hop(u,86,24);q=e((u-.27)/.5);k=1 if .25<u<.8 else 0;return dict(h,flip=-W2*q,aL=K(u,(0,.14),(.18,-.3),(.32,2.2),(.5,.9),(.8,1.6)),aR=K(u,(0,.14),(.18,-.3),(.32,2.2),(.5,.9),(.8,1.6)),eL=.5,eR=.5,fLp=.7*k,fRp=.7*k,fLz=16*k,fRz=16*k,arc=1 if u<.24 or u>.8 else 0,sm=1,op=.7,bl=1,ear=-.3,tb=.5*s(t*9),ta=.1)
    v=1-e((t-(T-.35))/.35);return dict(bz=-9*(1-e((t-1.15)/.2))*0,aL=.14+1.75*v,aR=.14+1.75*v,eL=.12+.3*v,eR=.12+.3*v,dL=30*v,dR=30*v,arc=1 if t<T-.4 else 0,sm=.55+.45*v,op=.75*v,bl=.6+.4*v,bp=-.08*v,ear=-.3*v,ta=.2*s(t*12)*v,tb=.4*s(t*12-.8)*v)
def drop(t,T,i):
    if t<.42:q=t/.42;return dict(z=450*(1-q*q),sq=-.12*q,aL=2.1,aR=2.1,eL=.5,eR=.5,es=1.12,ro=1,op=.6,bw=-6,ear=-.6,tb=-.7,ant=0,fLp=.4,fRp=.4)
    q=(t-.42);d=math.exp(-q*5.5)*c(q*17);return dict(z=0,bz=-24*max(0,d),sq=.20*d,aL=.14+.9*max(0,d),aR=.14+.9*max(0,d),arc=1 if .75<t<1.25 else 0,sm=.9,op=.35*(t>.6)*(t<T-.3),bl=.8,ear=.4*d,ta=.3*d,tb=.4*d,b=1 if t<.55 else 0)
def peek(t,T,i):
    y=-150 if i=='prompt' else -196;z=K(t,(0,-400),(.45,y),(1.55,y),(1.68,y-26),(1.95,26),(2.12,0));k=1 if t<1.6 else 0;return dict(z=z,sq=K(t,(1.55,0),(1.68,.06),(1.85,-.09),(2.1,.09),(2.35,0)),yaw=0,hy=K(t,(0,0),(.55,0),(.75,-.55),(1.0,-.55),(1.2,.55),(1.5,.55),(1.65,0)),gx=K(t,(0,0),(.55,0),(.7,-.8),(1.0,-.8),(1.15,.8),(1.5,.8),(1.65,0)),b=blink(t,.5,1.07),es=1+.08*k,sm=.7,op=.6 if t>1.75 and t<T-.3 else 0,arc=1 if 2.0<t<2.4 else 0,aL=K(t,(1.6,.14),(1.85,2.0),(2.2,1.2),(2.5,.14)),aR=K(t,(1.6,.14),(1.85,2.0),(2.2,1.2),(2.5,.14)),ear=-.3,ta=.15*s(t*8),tb=.3*s(t*8-.7),bl=.7)
# يكتب في دفتره: القلم يتحرك على السطر ثم يعود
def write(t,T,i):
    u=t/T;l=(u*2)%1;ln=int(u*2);x=(l/.8 if l<.8 else 1-e((l-.8)/.2))
    return dict(book=1,pen=1,hL=1,gL='book',hR=1,gR='pen',pw=-13+26*x+1.2*s(t*26),pv=ln*7-3+1.8*s(t*34)*(l<.8),hp=.19,hy=-.07+.16*x,hr=.07+.03*s(u*W2),gx=-.35+.8*x,gy=.9,lid=0 if i=='code' else .05,sad=.05 if i=='code' else .18,sm=.35+.25*(u>.5),b=blink(t,1.1),bz=-2+1.2*c(u*W2*2),br=.015*s(u*W2),aL=.5,aR=.5,eL=.6,eR=.6,ta=.10*s(u*W2),tb=.22*s(u*W2-.8),ear=-.08,ba=.1)
# يضع يده خلف أذنه ويتمايل مع الصوت
def hear(t,T,i):
    u=t/T;k=s(u*W2);n=abs(s(u*W2*2));return dict(hR=1,gR='ear',hL=.9,gL='belly',hr=.20+.05*k,hy=-.16,hp=.05+.05*n,hf=-7,bp=.08,br=.035*k,bx=-4*k,bz=-2.5*n,es=1.05,sm=.7,op=0,arc=1 if .5<u<.82 else 0,bl=.7,ear=-.38,ta=.16*k,tb=.30*s(u*W2-.8),ba=.15,bw=-2,ant=.15*k,fl=.05*k)
# يحتضن كأساً لامعة بفخر
def trophy(t,T,i):
    v=env(t,T,.35,.32);h=hop(min(1,t/.7),34,12) if t<.7 else dict(bz=-3*abs(s((t-.7)*6.5))*v,sq=.02*abs(s((t-.7)*6.5))*v,z=0)
    return dict(h,cup=1 if .16<t<T-.24 else 0,cy=K(t,(0,46),(.4,-8),(.6,0),(T-.4,0),(T,60)),hL=v,hR=v,gL='cupL',gR='cupR',aL=.14+.5*v,aR=.14+.5*v,eL=.12+.6*v,eR=.12+.6*v,hr=.10*s(t*4.4)*v,hp=-.07*v+.12*K(t,(0,0),(.9,0),(1.2,1),(1.5,1),(1.8,0),(T,0)),arc=1 if 1.0<t<T-.35 else 0,es=1+.12*v,sm=.55+.45*v,op=.55*v*(t<T-.5),bl=.55+.45*v,ear=-.25*v,ta=.3*s(t*9)*v,tb=.45*s(t*9-.8)*v,bp=-.05*v)
# يتمطّى ويتثاءب ثم ينفض النعاس
def stretch(t,T,i):
    v=K(t,(0,0),(.55,1),(1.55,1),(1.95,0),(T,0));k=s(max(0,t-1.95)*30)*(1.95<t<2.4)*(1-e((t-2.1)/.3))
    return dict(aL=.14+2.25*v,aR=.14+2.25*v,eL=.12+.35*v,eR=.12-.35*v,dL=20*v,dR=20*v,bp=-.10*v,hp=-.20*v,hr=.14*s(t*2.4)*v+.10*k,br=.06*s(t*2.4)*v,sq=-.07*v,bz=4*v,b=v if t<1.75 else 0,ro=1 if .55<t<1.6 else 0,op=.95*v,sm=.55-.3*v,mw=1+.2*v,bl=.55+.2*v,ear=.35*v-.3*k,ta=.3*v+.3*k,tb=.35*v-.4*k,ant=.4*v+.5*k,fl=.14*v,hy=.16*k)
# خطرت له فكرة: إصبع إلى الأعلى
def idea(t,T,i):
    v=env(t,T,.22,.35);h=hop(min(1,max(0,t-.1)/.55),26,9) if t<.65 else dict(bz=0,sq=0,z=0)
    return dict(h,aR=.14+2.35*v,eR=.12+.18*v,dR=40*v,hL=v,gL='belly',hr=-.10*v,hy=.10*v,hp=-.10*v+.10*max(0,s((t-.8)*8))*(.8<t<1.5),es=1+.14*v,gy=-.35*v,gx=.25*v,sm=.55+.45*v,op=.6*v*(t<1.25),bw=-6*v,ear=-.5*v,ta=.25*s(t*10)*v,tb=.4*s(t*10-.8)*v,bl=.6+.3*v,arc=1 if 1.15<t<T-.3 else 0,ant=-.3*v,fl=.12*v)
CLIPS={'idle':(idle,4.0,1),'talk':(talk,2.4,1),'listen':(listen,2.8,1),'think':(think,3.0,1),'dance':(dance,1.6,1),'walk':(walk,.8,1),'clap':(clap,1.2,1),'read':(read,3.2,1),'high':(high,1.6,1),'sleep':(sleep,2.6,1),
 'wave':(wave,1.9,0),'happy':(happy,2.1,0),'cheer':(cheer,2.4,0),'sad':(sad,2.8,0),'kind':(kind,2.6,0),'laugh':(laugh,1.9,0),'surprise':(surprise,1.6,0),'proud':(proud,2.3,0),'point':(point,2.1,0),'shy':(shy,2.2,0),'dizzy':(dizzy,2.2,0),'special':(special,2.4,0),'hint':(hint,2.4,0),'flip':(flip,1.9,0),'drop':(drop,1.6,0),'peek':(peek,2.6,0),
 'write':(write,2.4,1),'hear':(hear,2.0,1),'trophy':(trophy,2.6,0),'stretch':(stretch,2.8,0),'idea':(idea,1.9,0)}
# مطاطية: الذيل والأذنان والهوائي والذراعان تتأخر عن الجسم ثم تلحقه
SPR=dict(ta=(90,9),tb=(60,6.5),ear=(150,13),earL=(200,16),earR=(200,16),ant=(170,7),aL=(420,30),aR=(420,30),eL=(330,25),eR=(330,25),hL=(260,27),hR=(260,27),dL=(300,30),dR=(300,30),wL=(300,26),wR=(300,26),hr=(330,28),hp=(330,28),bl=(80,18),sm=(300,30),bw=(300,30),ba=(300,30),sad=(260,30),lid=(260,30),gx=(420,38),gy=(420,38),es=(500,34))
EDGE=9;DISC=('gL','gR','ro','arc','spin','tear','cup')
def seq(i,name):
    r=_seq(i,name)
    if not CLIPS[name][2] or name=='idle':return r
    rest=_seq(i,'idle')[0];n=len(r);m=EDGE
    def mixp(a,w):
        o={k:(rest[k]*(1-w)+a[k]*w if isinstance(a[k],(int,float)) and k not in DISC else a[k]) for k in a};o['book']=1 if a['book'] and w>.45 else 0;o['pen']=1 if a['pen'] and w>.7 else 0;o['ro']=a['ro'] if w>.6 else 0;o['arc']=a['arc'] if w>.55 else 0;o['tear']=0;return o
    return [mixp(r[(n-m+j)%n],e((j+1)/(m+1))) for j in range(m)]+r+[mixp(r[j%n],1-e((j+1)/(m+1))) for j in range(m)]
def _seq(i,name):
    f,T,loop=CLIPS[name];dt=1/120;n=round(T*FPS);I=lambda t:{**DEF,**f(t%T if loop else min(max(t,0),T),T,i)}
    rest={**DEF,**idle(0,4.0,i)};S={k:(I(0)[k] if loop or name in('drop','peek') else rest[k]) for k in SPR};V={k:0 for k in SPR};out=[];warm=3*T if loop else 0;t=0;pz=None;N=round((warm+T)/dt)
    for q in range(N):
        t=q*dt;p=I(t)
        # القصور الذاتي: حركة الجسم تهزّ الأطراف
        z=p['z']+p['bz'];vz=0 if pz is None else (z-pz)/dt;pz=z
        tg=dict(p);tg['ear']+=cl(cl(vz,-260,260)*.0011,-.5,.5);tg['tb']+=cl(-cl(vz,-260,260)*.0012,-.5,.5);tg['ant']+=p['br']*1.2
        if q%4==0 and t>=warm-1e-9:out.append({**p,**S})
        for k,(a,d) in SPR.items():
            for _ in(0,):V[k]+=((tg[k]-S[k])*a-V[k]*d)*dt;S[k]+=V[k]*dt
    if not loop: # عودة ناعمة إلى الوقوف
        m=12
        for j in range(m):
            w=e((j+1)/m);r=out[-m+j]
            for k in S:r[k]=r[k]*(1-w)+rest[k]*w
    return out[:n]
cl=lambda v,a,b:min(b,max(a,v))
