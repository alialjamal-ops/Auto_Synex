# أنيميشن كامل للشخصيات: جسم ثلاثي الأبعاد يتحرك، ووجه مرسوم على سطح الرأس
import sys,os,math,json
sys.argv=[sys.argv[0]]+sys.argv[1:];ARG=sys.argv[1:];sys.argv=['x','x','1','1']
src=open('/home/claude/ch/ch.py').read().split("CH={'de'")[0]
exec(src);exec(open('/home/claude/ch/models.py').read())
MASK={'de':1,'media':1}
import skia
from clips import CLIPS,DEF,seq
FN={'de':fox,'code':bot,'media':owl,'prompt':lamp}
INK={'de':0xff1d1420,'code':0xff5fe8cb,'media':0xff1a1626,'prompt':0xff5a1f12};BROW={'de':0xff7c3208,'code':0xff5fe8cb,'media':0xff3a1a0d,'prompt':0xffa34a2c}
cl=lambda v,a,b:min(b,max(a,v))
FX,FY,FW,FH,FS=20,30,290,250,3 # منطقة الوجه بوحدات الشخصية
def face(id,M_,P,path):
    sf=skia.Surface(FW*FS,FH*FS);g=sf.getCanvas();g.clear(0);g.scale(FS,FS);g.translate(-FX,-FY);G=id=='code';ink=INK[id];pt=lambda c,st=0,w=1:skia.Paint(Color=c,AntiAlias=True,Style=skia.Paint.kStroke_Style if st else skia.Paint.kFill_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
    el=lambda x,y,a,b:skia.Rect.MakeLTRB(x-a,y-b,x+a,y+b)
    if id=='de':
        q=skia.Path();q.moveTo(145,146);q.cubicTo(132,152,122,162,104,164);q.cubicTo(84,166,62,150,40,146);q.lineTo(30,300);q.lineTo(262,300);q.lineTo(250,146);q.cubicTo(228,150,206,166,186,164);q.cubicTo(168,162,158,152,145,146);q.close();g.drawPath(q,pt(0xfffff1df))
        for d in(-1,1):g.drawOval(el(145+d*34,86,8,5.5),pt(0xffffe2c0))
        q=skia.Path();q.moveTo(145,172);q.lineTo(145,180);g.drawPath(q,pt(0xff33201f,1,3.4))
    if id=='media':
        q=skia.Path();q.moveTo(160,96);q.cubicTo(146,58,84,58,72,108);q.cubicTo(66,150,104,190,160,196);q.cubicTo(216,190,254,150,248,108);q.cubicTo(236,58,174,58,160,96);q.close();g.drawPath(q,pt(0xffc7743a,1,9));g.drawPath(q,pt(0xffffecd2))
    if P['bl']>.05:
        for x,y in M_['blush']:
            r=20;a=int(255*cl(P['bl']*(.3 if G else .55),0,.85));p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,y),r,[a<<24|0xff6058,0x00ff6058]));g.drawCircle(x,y,r,p)
    EX,EY=M_['eye'][0]*P['es'],M_['eye'][1]*P['es'];ex,ey=EX,EY
    for i,(x0,y0) in enumerate(M_['eyes']):
        mz=1+.42*P['mg']*(i==1);ex,ey=EX*mz,EY*mz
        d=1 if i else -1;x=x0+P['gx']*ex*.28;y=y0+P['gy']*ey*.24;wk=P['wk'] if i else 0;op=(1-cl(P['b']+wk,0,1))*(1-cl(P['arc'],0,1))
        if P['spin']:
            q=skia.Path();
            for k in range(40):
                r=ex*1.05*k/40;a=k*.42+P['spin']*d;(q.moveTo if not k else q.lineTo)(x+r*math.cos(a),y+r*math.sin(a))
            g.drawPath(q,pt(ink,1,ex*.24));continue
        if op<.28:
            u=-1 if P['arc']>.5 or wk>.5 else .4;q=skia.Path();o=5 if u<0 else 0;q.moveTo(x-ex,y+o);q.quadTo(x,y+u*ey*.95,x+ex,y+o);g.drawPath(q,pt(ink,1,ex*.36));continue
        g.save();L_=-ey+2*ey*cl(P['lid'],0,.9);sl=P['sad']*ey*.66;l=max(0,sl) if d<0 else max(0,-sl);r=max(0,-sl) if d<0 else max(0,sl)
        if P['lid']>.02 or abs(P['sad'])>.05:
            q=skia.Path();q.moveTo(x-ex-5,y+L_+l);q.lineTo(x+ex+5,y+L_+r);q.lineTo(x+ex+5,y+ey+7);q.lineTo(x-ex-5,y+ey+7);q.close();g.clipPath(q,doAntiAlias=True)
        g.translate(x,y);g.scale(1,op)
        if G:g.drawOval(el(0,0,ex*1.35,ey*1.3),skia.Paint(AntiAlias=True,Color=0x555fe8cb,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,6)))
        if id in('de','media'):
            ir={'de':(0xff7ccf4a,0xff1f7a3a),'media':(0xffffc93c,0xffd9720a)}[id];gx,gy=P['gx']*ex*.10,P['gy']*ey*.10;rr=min(ex,ey)*(.80 if id=='de' else .74)
            g.drawOval(el(0,0,ex,ey),pt(0xffffffff));g.save();q=skia.Path();q.addOval(el(0,0,ex,ey));g.clipPath(q,doAntiAlias=True);g.translate(gx,gy+ey*.05)
            g.drawOval(el(0,0,rr,rr*1.12),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((0,rr*.5),rr*1.5,list(ir))));g.drawOval(el(0,0,rr,rr*1.12),pt(0x661a1020,1,2));g.drawOval(el(0,0,rr*.60,rr*.72),pt(0xff140d18))
            sh=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,-ey),(0,-ey*.2)],[0x552a1520,0x002a1520]));g.translate(-gx,-gy-ey*.05);g.drawOval(el(0,0,ex,ey),sh);w=pt(0xffffffff);g.drawOval(el(gx+rr*.36,gy-rr*.42,rr*.33,rr*.38),w);g.drawOval(el(gx-rr*.4,gy+rr*.5,rr*.17,rr*.17),w);g.restore()
            q=skia.Path();q.addArc(el(0,0,ex,ey),194,152);g.drawPath(q,pt(0xff2a1518,1,4.6 if id=='de' else 4));q=skia.Path()
            if id=='de':q.moveTo(d*ex*.93,-ey*.42);q.quadTo(d*ex*1.2,-ey*.5,d*ex*1.32,-ey*.78);g.drawPath(q,pt(0xff2a1518,1,4))
            if P['sad']>.6:g.drawOval(el(0,ey*.74,ex*.55,ey*.16),pt(0xddd6f0ff))
            g.restore()
            if P['lid']>.02 or abs(P['sad'])>.05:q=skia.Path();q.moveTo(x-ex*.95,y+L_+l);q.lineTo(x+ex*.95,y+L_+r);g.drawPath(q,pt(0xff2a1518,1,4))
            g.save();g.translate(x,y)
        cs=[0xffc9fff2,0xff5fe8cb] if G else [0xff8a3420,ink] if id=='prompt' else [0xff463e60,ink]
        if id in('code','prompt'):g.drawOval(el(0,0,ex,ey),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((-ex*.2,ey*.35),ey*1.1,cs)))
        w=pt(0xffffffff if id in('code','prompt') else 0);g.drawOval(el(ex*.32-P['gx']*2.4,-ey*.38-P['gy']*2,ex*.34,ey*.3),w);g.drawOval(el(-ex*.32-P['gx']*2,ey*.36-P['gy']*1.5,ex*.18,ey*.15),w)
        if P['sad']>.6 and id in('code','prompt'):g.drawOval(el(ex*.05,ey*.66,ex*.5,ey*.16),pt(0xccffffff))
        g.restore()
        if P['tear']>0:
            for k in(0,.5):
                u=(P['tear']+k)%1;tx=x+d*ex*.55;ty=y+ey*.8+u*44;s=.55+.6*min(1,u*3);g.save();g.translate(tx,ty);g.scale(s,s);q=skia.Path();q.moveTo(0,-13);q.quadTo(10,3,0,10);q.quadTo(-10,3,0,-13);p=pt(0xff62bdfb);p.setAlphaf(min(1,(1-u)*3));g.drawPath(q,p);g.drawOval(el(-2.4,3,2,3.4),pt(0xddffffff));g.restore()
    ex,ey=EX,EY;on=1 if id=='media' else cl(abs(P['ba'])*1.6+abs(P['bw'])/5-.25,0,1)
    if on>.04:
        for i,(x,y) in enumerate(M_['eyes']):
            d=1 if i else -1;w=ex/P['es']*(1.12 if id=='media' else 1.0);Y=y-M_['eye'][1]*(1.42 if id=='media' else 1.45)+P['bw'];q_=(P['ba']-(.2 if id=='media' else 0)*(1-abs(P['ba'])))*7;q=skia.Path();q.moveTo(x-d*w,Y-q_);q.quadTo(x+d*w*.1,Y-5-q_*.25,x+d*w,Y+q_*.75);p=pt(BROW[id],1,10 if id=='media' else 3.6 if id=='prompt' else 5.4);p.setAlphaf(on);g.drawPath(q,p)
    if id!='media':
        mx,my=M_['mouth'];f={'code':1.1,'prompt':.76,'de':1.0}[id];w=17*f*P['mw']*(1+.2*max(0,P['sm']));sm=P['sm'];o=cl(P['op'],0,1.15);dk=0xff5b1420;g.translate(mx,my)
        if P['ro']>.4:g.drawOval(el(0,4,7.5*f*(1+o*.45),(4+12*o)*f),pt(ink if G else dk))
        else:
            c0=sm*13*f;y0=-sm*3*f
            if o>.08:
                q=skia.Path();q.moveTo(-w,y0);q.quadTo(0,y0+max(-4,c0*.35),w,y0);q.quadTo(w*.74,y0+c0*.7+o*25*f,0,y0+c0*.75+o*27*f);q.quadTo(-w*.74,y0+c0*.7+o*25*f,-w,y0);q.close();g.save();g.clipPath(q,doAntiAlias=True);g.drawPaint(pt(ink if G else dk))
                if not G and o>.35 and sm>.3:g.drawRect(skia.Rect.MakeLTRB(-w*.62,y0-4,w*.62,y0+5.5*f+max(0,c0*.18)),pt(0xffffffff))
                g.drawOval(el(0,y0+c0*.7+o*27*f,w*.62,8*f+o*5),pt(0xffff7d86));g.restore()
                if not G:g.drawPath(q,pt(ink,1,3.4*f))
            else:q=skia.Path();q.moveTo(-w*.82,y0);q.quadTo(0,y0+c0*1.25,w*.82,y0);g.drawPath(q,pt(ink,1,(5 if G else 4.2)*f))
    sf.makeImageSnapshot().save(path,skia.kPNG)
VX,VY,VW,VH=-62,-72,454,454
def build(n,scale,samples):
    global SM;bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();LAY.clear();s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=samples;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.1;s.cycles.use_denoising=True;s.cycles.max_bounces=2;s.cycles.diffuse_bounces=1;s.cycles.glossy_bounces=1;s.cycles.transparent_max_bounces=4;s.cycles.use_light_tree=False;s.cycles.denoising_prefilter='FAST';s.cycles.caustics_reflective=False;s.render.use_persistent_data=True;s.render.film_transparent=True;s.render.resolution_x=int(VW*scale);s.render.resolution_y=int(VH*scale);s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.image_settings.compression=5;s.view_settings.view_transform='Standard';s.render.threads_mode='FIXED';s.render.threads=1
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=lin('#e4e9ff');b.inputs[1].default_value=.72
    def area(loc,sz,e,c):
        l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=sz;l.color=lin(c)[:3];o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,1.8))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((-3.2,-5,6),2.4,235,'#fff4e4');area((4.5,-3.5,2.5),3,75,'#dfe6ff');area((3.6,4,5),1.6,300,'#e6ecff');area((-3.8,4,3.5),1.6,170,'#ffe2c4')
    C=bpy.data.cameras.new('c');C.type='ORTHO';C.ortho_scale=VW/100;o=bpy.data.objects.new('c',C);s.collection.objects.link(o);o.location=P(VX+VW/2,VY+VH/2,-14);o.rotation_euler=(math.pi/2,0,0);s.camera=o
    J=FN[n]()
    # ذراع ثانية مرآة
    L('armR');A=LAY['arm'];
    for q in list(A):
        c=q.copy();c.data=q.data.copy();s.collection.objects.link(c);LAY['armR'].append(c)
    E={}
    def emp(k,p,par=None):
        e=bpy.data.objects.new(k,None);s.collection.objects.link(e);e.location=p;e['r']=tuple(p)
        if par:e.parent=E[par];e.location=p-Vector(E[par]['r'])
        E[k]=e;return e
    bx,by=J['base'];emp('root',P(bx,by));emp('fL',P(LAY_x(LAY['fL']),by),'root');emp('fR',P(LAY_x(LAY['fR']),by),'root');emp('hip',P(bx,by-30),'root')
    lamp_=n=='prompt';emp('head',P(*J['neck']) if not lamp_ else P(*J['flame']),'hip');emp('armL',P(*J['sh'][0]),'hip');emp('armR',P(*J['sh'][1]),'hip')
    for k in('tail','earL','earR','ant'):
        if k in J:emp(k,P(*J[k]),'hip' if k=='tail' else 'head')
    if 'jaw' in J:emp('jaw',P(160,140,-.7),'head')
    par={'body':'hip','fL':'fL','fR':'fR','tail':'tail','earL':'earL','earR':'earR','head':'head','ant':'ant','beak':'head','jaw':'jaw','flame':'head'};HD=[]
    for k,os_ in LAY.items():
        if k in('arm','armR'):continue
        e=E[par[k]]
        for o in os_:o.parent=e;o.location=o.location-Vector(e['r'])
    # وجه على سطح الرأس
    grips(n,J);props(n,J,E);globals()['CUR']=n
    img=bpy.data.images.new('f',FW*FS,FH*FS,alpha=True);tx=[]
    for o in LAY['flame' if lamp_ else 'head']:
        for i,sl in enumerate(o.material_slots):
            nm=sl.material.name
            if nm.split('.')[0]!={'de':'o','code':'s','media':'b','prompt':'f'}[n]:continue
            m=sl.material.copy();sl.material=m;t=m.node_tree;N=t.nodes;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');tc.object=E['head'];sp=N.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Object'],sp.inputs[0]);r=E['head']['r']
            def ma(op,a,v,c=None):
                z=N.new('ShaderNodeMath');z.operation=op
                for q,u in((0,a),(1,v),(2,c)):
                    if u is None:continue
                    if isinstance(u,(int,float)):z.inputs[q].default_value=u
                    else:t.links.new(u,z.inputs[q])
                return z.outputs[0]
            # x_local=(px-165)/100-rx ، z_local=(H-py)/100-rz
            u=ma('DIVIDE',ma('ADD',sp.outputs[0],r[0]+1.65-FX/100),FW/100);v=ma('SUBTRACT',1,ma('DIVIDE',ma('SUBTRACT',(H-FY)/100-r[2],sp.outputs[2]),FH/100));cb=N.new('ShaderNodeCombineXYZ');t.links.new(u,cb.inputs[0]);t.links.new(v,cb.inputs[1])
            im=N.new('ShaderNodeTexImage');im.extension='CLIP';im.interpolation='Cubic';t.links.new(cb.outputs[0],im.inputs[0]);tx.append(im);a=ma('MULTIPLY',im.outputs[1],ma('LESS_THAN',sp.outputs[1],-.12))
            mx=N.new('ShaderNodeMix');mx.data_type='RGBA';t.links.new(a,mx.inputs[0]);mx.inputs[6].default_value=b.inputs['Base Color'].default_value;t.links.new(im.outputs[0],mx.inputs[7]);t.links.new(mx.outputs[2],b.inputs['Base Color'])
            if n=='code':t.links.new(im.outputs[0],b.inputs['Emission Color']);t.links.new(ma('MULTIPLY',a,.85),b.inputs['Emission Strength'])
            elif lamp_:
                m2=N.new('ShaderNodeMix');m2.data_type='RGBA';t.links.new(a,m2.inputs[0]);m2.inputs[6].default_value=b.inputs['Emission Color'].default_value;t.links.new(im.outputs[0],m2.inputs[7]);t.links.new(m2.outputs[2],b.inputs['Emission Color'])
            else:t.links.new(ma('MULTIPLY',a,.10),b.inputs['Emission Strength']);t.links.new(im.outputs[0],b.inputs['Emission Color'])
    if lamp_:
        for o in LAY['flame']:
            for sl in o.material_slots:
                if sl.material.name.split('.')[0]!='f':continue
                t=sl.material.node_tree;N=t.nodes;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');tc.object=E['head'];sp=N.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Object'],sp.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.0;mr.inputs[2].default_value=1.8;t.links.new(sp.outputs[2],mr.inputs[0]);cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=lin('#ffc247');cr.color_ramp.elements[1].color=lin('#f0384f');z=cr.color_ramp.elements.new(.45);z.color=lin('#ff8a35');t.links.new(mr.outputs[0],cr.inputs[0])
                for nm in('Base Color','Emission Color'):
                    lk=b.inputs[nm].links
                    if lk and lk[0].from_node.type=='MIX':t.links.new(cr.outputs[0],lk[0].from_node.inputs[6])
                    else:t.links.new(cr.outputs[0],b.inputs[nm])
    # نقاط الذراع الأصلية
    for k in('arm','armR'):
        for o in LAY[k]:
            o['sc']=json.dumps(list(o.scale));o['rd']=json.dumps([q.radius for q in o.data.splines[0].points] if o.type=='CURVE' else [])
            o['p']=json.dumps([tuple(q.co)[:3] for q in o.data.splines[0].points] if o.type=='CURVE' else [tuple(o.location)])
    if 'tail' in LAY:
        for o in LAY['tail']:
            if o.type=='CURVE':o['p']=json.dumps([tuple(q.co)[:3] for q in o.data.splines[0].points])
            else:o['p']=json.dumps([tuple(o.location+Vector(E['tail']['r']))])
    return J,E,tx,s
def LAY_x(a):
    v=[o.location.x if o.type=='MESH' else o.data.splines[0].points[0].co[0] for o in a];return sum(v)/len(v)*100+165
from mathutils import Euler,Matrix
def bend(o,g,ln,side,a,b,f,piv,w,dep,hs=1):
    # الطرف ينحني بالتدريج من الكتف إلى اليد
    ps=json.loads(o['p']);out=[]
    for x,y,z in ps:
        s=max(0,(piv[2]-z));u=x-piv[0]
        if hs>1 and s>.8*ln:s=ln+(s-ln)*hs;u*=hs
        N=14;px=pz=0;ds=s/N
        for i in range(N):
            t=(i+.5)*ds/ln;e=min(1,max(0,(t-.3)/.4));e=e*e*(3-2*e);th=a+b*e;px+=math.sin(th)*ds;pz-=math.cos(th)*ds
        t=s/ln;e=min(1,max(0,(t-.3)/.4));e=e*e*(3-2*e);th=a+b*e;px+=u*math.cos(th);pz+=u*math.sin(th)
        v=Vector((px,y-dep*min(1.2,t)/100,pz));v=Matrix.Rotation(f,3,'X')@v
        if w>.001: # اليد تصل إلى نقطة محددة: الذقن أو القلب
            q=min(1.25,t);H_=Vector((g[0]/100,-g[2]/100,g[1]/100));B_=Vector((H_.x*.5+.30,H_.y*.45,H_.z*.5-.26));z=B_*(2*q*(1-q))+H_*(q*q) if q<=1 else H_+(H_-B_).normalized()*(q-1)*ln;tn=(B_*(1-q)+(H_-B_)*q);an=math.atan2(tn.x,-tn.z);z=z+Vector((u*math.cos(an),y*.6,u*math.sin(an)));v=v.lerp(z,w);th=th*(1-w)+an*w
        v.x*=side;out.append((v,th))
    if o.type=='CURVE':
        for q,(v,_),p0,r0_ in zip(o.data.splines[0].points,out,ps,json.loads(o['rd'])):q.co=(*v,1);q.radius=r0_*(1+(hs-1)*max(0,min(1,((piv[2]-p0[2])/ln-.35)/.5))**1.5*(1 if len(LAY['arm'])>5 and o.name.startswith('t') and CUR=='media' else .35))
    else:
        z=o.scale.x if 0 else 1;b0=json.loads(o['sc']);z=1+(hs-1)*max(0,min(1,((piv[2]-ps[0][2])/ln-.35)/.5));z=.001 if CUR=='media' and hs>1 and (piv[2]-ps[0][2])/ln>.5 else z;o.scale=[k*z for k in b0];o.location=out[0][0]+(Vector((0,0,0)) if hs==1 else Vector((0,-.12*(hs-1),.12*(hs-1))));o.rotation_euler=(0,-out[0][1]*side,0)
GRIP={'de':dict(chin=(-22,26,86),heart=(-34,-26,72),belly=(-30,-50,70)),'code':dict(chin=(-34,30,72),heart=(-42,-24,62),belly=(-40,-44,62)),'media':dict(chin=(-46,22,96),heart=(-50,-34,78),belly=(-46,-62,78)),'prompt':dict(chin=(-38,-30,104),heart=(-48,-46,104),belly=(-30,-52,104))}
def grips(n,J):
    g=GRIP[n];cx=J['neck'][0];w=abs(J['sh'][1][0]-cx);ex,ey=J['eyes'][1];D={'de':1,'code':1,'media':1,'prompt':1.2}[n]
    g['clap']=(-(w-10),{'de':-8,'code':-6,'media':-22,'prompt':-26}[n],98*D);g['book']=(-(w-34),{'de':-26,'code':-24,'media':-44,'prompt':-44}[n],100*D);g['pen']=({'de':-44,'code':-46,'media':-60,'prompt':-60}[n],{'de':-30,'code':-28,'media':-48,'prompt':-48}[n],116*D);g['ear']=(ex+{'de':40,'code':66,'media':60,'prompt':46}[n]-J['sh'][1][0],J['sh'][1][1]-ey-{'de':8,'code':0,'media':8,'prompt':-6}[n],{'de':66,'code':86,'media':92,'prompt':96}[n])
    for q_,o_ in(('cupL',0),('cupR',0)):g[q_]=(-(w-30),{'de':-22,'code':-20,'media':-38,'prompt':-72}[n],104*D)
    g['mag']=(ex+40-J['sh'][1][0],J['sh'][1][1]-ey-66,128)
def props(n,J,E):
    # كتاب بلون الكورس، وعدسة مكبّرة
    LAY['book']=[];LAY['mag']=[];LAY['pen']=[];LAY['cup']=[];L('book');c={'de':'#c4161c','code':'#2b57ee','media':'#0f7350','prompt':'#6a35c9'}[n];mat('bk',c,.4);mat('pg','#fffaf0',.6);mat('gd','#ffc233',.25,.6);cx=J['neck'][0];y={'de':258,'code':256,'media':260,'prompt':282}[n];d=-104 if n!='prompt' else -122
    for a in(-1,1):
        o=box(cx+a*24,y,48,60,5,'bk',3,d+4);o.rotation_euler=(-.18,0,a*.30);o=box(cx+a*23,y-3,44,58,8,'pg',2,d+11);o.rotation_euler=(-.18,0,a*.30)
    box(cx,y,7,60,7,'bk',3,d-4).rotation_euler=(-.18,0,0);o=tor(cx+26,y,9,2.6,'gd',d-6,(math.pi/2-.18,0,.3))
    L('mag');mat('ln','#cfefff',.05,al=.22);mat('hn','#3a2430',.4);ex,ey=J['eyes'][1];dd=-128;tor(ex,ey,34,5,'gd',dd,(math.pi/2,0,0))
    bpy.ops.mesh.primitive_cylinder_add(radius=.33,depth=.02,location=globals()['P'](ex,ey,dd/100),rotation=(math.pi/2,0,0),vertices=64);add(bpy.context.object,'ln');tube([(ex+24,ey+25,dd),(ex+48,ey+72,dd)],7,'hn')
    L('pen');mat('pc','#ffb81f',.35);mat('pw','#ffe3bd',.6);mat('pt','#2a2230',.4);mat('pe','#ff6b7a',.5);px=J['sh'][1][0]+GRIP[n]['pen'][0];py=J['sh'][1][1]-GRIP[n]['pen'][1];pd=-GRIP[n]['pen'][2]-10;globals()['PEN']=(px,py)
    tube([(px-7,py+17,pd+4),(px+18,py-36,pd-10)],4.4,'pc');tube([(px-7,py+17,pd+4),(px-11,py+25,pd+6)],4.4,'pw',[1,.2]);sph(px-11.5,py+26,1.7,1.7,1.7,'pt',pd+6);tube([(px+18,py-36,pd-10),(px+21,py-42,pd-11)],4.8,'pe')
    L('cup');mat('cg','#ffc42e',.16,.75);mat('cb','#5a3a24',.5);y=y+(4 if n!='prompt' else 40);cd=-116 if n!='prompt' else -134
    def cu(prof,m):
        o=lathe(cx,prof,m);o.location.y+=cd/100;return o
    k0=len(LAY['cup']);cu([(1,y-20),(4,y-18),(7,y-6),(20,y-20),(25,y-36),(26,y-50),(28,y-52),(24,y-50),(1,y-44)],'cg');cu([(1,y-20),(6,y-14),(5,y-4),(14,y+2),(1,y+3)],'cg');cu([(1,y+2),(18,y+2),(20,y+14),(1,y+14)],'cb')
    for a in(-1,1):tor(cx+a*27,y-37,11,2.7,'cg',cd,(math.pi/2,0,0))
    sph(cx,y-36,9,9,3,'pe' if 0 else 'cb',cd-25) if 0 else None
    for k,p in(('book','hip'),('mag','head'),('pen','hip'),('cup','hip')):
        for o in LAY[k]:o.parent=E[p];o.location=o.location-Vector(E[p]['r'])
def pose(n,J,E,tx,P_,fp):
    for k in('book','mag','pen','cup'):
        for o in LAY[k]:
            o.hide_render=not P_[k]
            if k in('pen','cup'):
                if 'l0' not in o:o['l0']=tuple(o.location)
                o.location=Vector(o['l0'])+(Vector((P_['pw']/100,0,-P_['pv']/100)) if k=='pen' else Vector((0,0,-P_['cy']/100)))
    b0=GRIP[n].setdefault('pen0',GRIP[n]['pen']);GRIP[n]['pen']=(b0[0]+P_['pw'],b0[1]-P_['pv'],b0[2])
    r=E['root'];r0=Vector(r['r']);r.location=r0+Vector((P_['x']/100,0,P_['z']/100));r.rotation_euler=(P_['rp']+P_['flip'],P_['rr'],P_['yaw']);r.location+=Vector((0,1.7*math.sin(P_['flip']),1.7*(1-math.cos(P_['flip']))));sq=P_['sq'];r.scale=(1+sq*.55,1+sq*.55,1-sq)
    h=E['hip'];h.location=Vector(h['r'])-r0+Vector((P_['bx']/100,0,P_['bz']/100));h.rotation_euler=(P_['bp'],P_['br'],P_['by'])
    q=E['head'];q.location=Vector(q['r'])-Vector(h['r'])+Vector((P_['hx']/100,P_['hf']/100,P_['hz']/100*(.3 if n=='prompt' else 1)));q.rotation_euler=(P_['hp']*(.35 if n=='prompt' else 1),P_['hr'],P_['hy'])
    if n=='prompt':q.scale=(1-.35*P_['fl'],1-.35*P_['fl'],1+P_['fl'])
    for k in('L','R'):
        e=E['f'+k];e.location=Vector(e['r'])-r0+Vector((P_['f'+k+'x']/100,P_['f'+k+'y']/100,P_['f'+k+'z']/100));e.rotation_euler=(P_['f'+k+'p'],0,0)
        sd=-1 if k=='L' else 1;ln=max(.5,(J['hand'][1]-J['arm'][1])/100);pv=globals()['P'](*J['arm'])
        for o in LAY['arm' if k=='L' else 'armR']:o.parent=E['arm'+k];bend(o,GRIP[n][P_['g'+k]],ln,sd,P_['a'+k],P_['e'+k],P_['w'+k],pv,P_['h'+k],P_['d'+k],P_['hsR'] if k=='R' else 1)
    if 'ant' in E:E['ant'].rotation_euler=(P_['ant2'],P_['ant'],0)
    for k in('earL','earR'):
        if k in E:sd=-1 if k=='earL' else 1;E[k].rotation_euler=(P_['ear']*.25,sd*P_['ear']*.95+P_[k],0)
    if 'jaw' in E:E['jaw'].rotation_euler=(P_['op']*.55,0,0);E['jaw'].location=Vector(E['jaw']['r'])-Vector(q['r'])+Vector((0,0,-.05-P_['op']*.07))
    if 'tail' in E:
        pv=Vector(E['tail']['r'])
        for o in LAY['tail']:
            ps=json.loads(o['p']);out=[]
            for v in ps:
                v=Vector(v)-pv;s=min(1,v.length/2.0);m=Matrix.Rotation(P_['ta']+P_['tb']*s*s,3,'Y')@Matrix.Rotation(P_['tc']*s,3,'Z');out.append(m@v)
            if o.type=='CURVE':
                for z,v in zip(o.data.splines[0].points,out):z.co=(*v,1)
                o.location=(0,0,0)
            else:o.location=out[0]
    face(n,J,P_,fp);im=bpy.data.images.load(fp,check_existing=False)
    old=tx[0].image
    for t in tx:t.image=im
    if old:bpy.data.images.remove(old)
if __name__=='__main__':
    n,scale,smp=ARG[0],float(ARG[1]),int(ARG[2]);only=ARG[3].split(',') if len(ARG)>3 and ARG[3]!='all' else list(CLIPS);step=int(ARG[4]) if len(ARG)>4 else 1;out=ARG[5] if len(ARG)>5 else '/home/claude/ch/f'
    J,E,tx,s=build(n,scale,smp)
    for c in only:
        fr=seq(n,c);os.makedirs(f'{out}/{n}',exist_ok=True)
        for i in range(0,len(fr),step):
            fp=f'{out}/{n}/{c}-{i:03d}.png'
            if os.path.exists(fp):continue
            pose(n,J,E,tx,fr[i],f'/tmp/face-{n}-{os.getpid()}-{i}.png');s.render.filepath=fp;bpy.ops.render.render(write_still=True);os.remove(f'/tmp/face-{n}-{os.getpid()}-{i}.png')
    json.dump({k:len(seq(n,k)) for k in CLIPS},open(f'{out}/{n}/n.json','w'))
