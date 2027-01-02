import sys;sys.path.insert(0,'/home/claude/r3')
import bpy,math,json
from mathutils import Vector
from lib import lin
W,H=330,367;S=float(sys.argv[2]) if len(sys.argv)>2 else 2.0;SM=int(sys.argv[3]) if len(sys.argv)>3 else 40
PX=W*2  # مساحة أوسع حول الشخصية لكل طبقة
def P(x,y,d=0):return Vector(((x-165)/100,d,(H-y)/100))
M={}
def mat(n,h,r=.45,m=0,e=0,sheen=0,tr=0,al=1):
    x=bpy.data.materials.new(n);x.use_nodes=True;b=x.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=lin(h);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Coat Weight'].default_value=.2
    if e:b.inputs['Emission Color'].default_value=lin(h);b.inputs['Emission Strength'].default_value=e
    if sheen:b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Coat Weight'].default_value=0
    if tr:b.inputs['Transmission Weight'].default_value=tr;b.inputs['IOR'].default_value=1.12
    if al<1:b.inputs['Alpha'].default_value=al
    M[n]=x
LAY={};cur=None
def L(n):
    global cur;cur=n;LAY.setdefault(n,[])
def add(o,m,sub=0,bev=0,smooth=True):
    o.data.materials.append(M[m])
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=8;b.limit_method='ANGLE'
    if sub:s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=sub
    if smooth and o.type=='MESH':
        for p in o.data.polygons:p.use_smooth=True
    LAY[cur].append(o);return o
def sph(x,y,rx,ry,rd,m,d=0,rot=0,tilt=0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,location=P(x,y,d/100),rotation=(tilt,rot,0));o=bpy.context.object;o.scale=(rx/100,rd/100,ry/100);return add(o,m)
def tube(pts,r,m,taper=None,cap=1):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r/100;c.bevel_resolution=10;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(pts)-1);s.use_endpoint_u=True;s.order_u=min(4,len(pts));c.resolution_u=24
    for i,p in enumerate(pts):s.points[i].co=(*P(p[0],p[1],(p[2] if len(p)>2 else 0)/100),1);s.points[i].radius=taper[i] if taper else 1
    o=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(o);o.data.materials.append(M[m]);LAY[cur].append(o)
    for i in(0,-1):
        q=r*(taper[i] if taper else 1);p=pts[i]
        if q>.8 and cap:sph(p[0],p[1],q,q,q,m,p[2] if len(p)>2 else 0)
    return o
def lathe(cx,prof,m,rot=0,tilt=0,piv=None,d=0,sub=1):
    n=72;v=[];f=[]
    cy=piv if piv is not None else prof[0][1]
    for r,y in prof:
        for k in range(n):
            a=2*math.pi*k/n;v.append((r/100*math.cos(a),r/100*math.sin(a),(cy-y)/100))
    for i in range(len(prof)-1):
        for k in range(n):f.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    me=bpy.data.meshes.new('l');me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('l',me);bpy.context.scene.collection.objects.link(o);o.location=P(cx,cy,d/100);o.rotation_euler=(tilt,rot,0);return add(o,m,sub)
def box(x,y,w,h,dp,m,bev,d=0,rot=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=P(x,y,d/100),rotation=(0,rot,0));o=bpy.context.object;o.scale=(w/100,dp/100,h/100);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return add(o,m,0,bev/100)
def fox():
    mat('o','#f0701c',.62,sheen=.25);mat('c','#fff3e4',.7,sheen=.2);mat('k','#2a1a1c',.5);mat('g','#12804a',.6);mat('y','#f7b21b',.5);mat('r','#d8212b',.55);mat('b','#17151d',.55);mat('n','#1d1214',.25)
    L('tail');tube([(178,322,30),(235,322,42),(288,285,48),(300,225,48),(282,170,46),(252,138,44)],30,'o',[.45,.85,1.15,1.2,1.0,.5]);tube([(291,190,46),(284,170,45),(268,152,44),(250,138,43)],30,'c',[1.06,1.02,.8,.42])
    L('earL');tube([(98,100,6),(84,62,6),(74,22,6)],26,'o',[1.05,.75,.12]);tube([(98,92,-8),(87,62,-10),(80,38,-8)],16,'k',[1,.7,.1])
    L('earR');tube([(200,100,6),(214,62,6),(224,22,6)],26,'o',[1.05,.75,.12]);tube([(200,92,-8),(211,62,-10),(218,38,-8)],16,'k',[1,.7,.1])
    L('body');sph(143,285,69,76,56,'o');sph(143,296,44,54,20,'c',-42);sph(109,349,30,16,38,'k',-14);sph(179,349,30,16,38,'k',-14)
    for y,r,m in((222,49,'b'),(233,52,'r'),(245,52,'y')):
        bpy.ops.mesh.primitive_torus_add(major_radius=r/100,minor_radius=.088,major_segments=80,minor_segments=24,location=P(143,y),rotation=(.12,0,0));add(bpy.context.object,m).scale=(1,.86,1)
    tube([(158,240,-56),(162,262,-62),(163,284,-60)],8,'r',[1,1.05,.95]);tube([(172,240,-52),(177,262,-58),(178,280,-56)],8,'y',[1,1.05,.95]);tube([(147,240,-56),(150,256,-61),(152,272,-60)],7,'b',[1,1.05,.95])
    L('arm');tube([(165,40,0),(163,75,-3),(165,112,-6)],14,'o',[.95,1.05,.95]);sph(165,120,18,18,17,'k',-6)
    L('head');sph(145,143,97,72,76,'o');sph(90,172,43,34,40,'c',-36);sph(200,172,43,34,40,'c',-36);sph(145,182,38,28,40,'c',-44);sph(146,162,14,10,9,'n',-84)
    lathe(147,[(1,28),(52,30),(58,36),(63,62),(66,74)],'g',.05,-.13,70);lathe(147,[(64,59),(66.5,60),(68.5,72),(66,74)],'y',.05,-.13,70,sub=0);lathe(147,[(60,70),(86,76),(92,80),(86,83),(58,78)],'g',.05,-.13,70)
    tube([(203,68,-28),(222,40,-30),(236,6,-30)],8,'r',[.35,1,.05]);tube([(208,68,-32),(230,42,-34),(242,16,-34)],6,'c',[.3,.9,.05])
    return dict(neck=[145,212],sh=[[92,238],[194,238]],arm=[165,40],tail=[190,320],earL=[98,92],earR=[200,92],eyes=[[108,140],[184,140]],eye=[13,17],mouth=[146,189],blush=[[78,174],[213,174]],base=[143,362],hand=[165,120])
def bot():
    mat('w','#f4f5fb',.28);mat('s','#141b38',.18);mat('t','#19c6bb',.3);mat('m','#a9b4d6',.3,.35);mat('q','#ffdc9c',.35,0,.55)
    L('ant');tube([(156,62),(156,40),(156,22)],5,'m');sph(156,17,16,16,16,'q')
    L('body');box(157,267,120,108,84,'w',30);box(162,268,74,52,10,'s',9,-42);sph(126,346,30,18,34,'t',-8);sph(188,346,30,18,34,'t',-8);tube([(130,318),(130,336)],11,'m');tube([(184,318),(184,336)],11,'m');tube([(157,205),(157,222)],21,'m')
    tube([(140,256,-50),(153,267,-50),(140,279,-50)],3.4,'t');tube([(166,281,-50),(186,281,-50)],3.4,'q')
    L('arm');tube([(165,40,0),(162,75,-3),(165,112,-6)],9,'m');sph(165,121,20,20,19,'t',-6);sph(165,40,13,13,13,'t')
    L('head');box(159,132,212,146,104,'w',42);box(159,136,178,104,12,'s',14,-50);sph(46,132,16,34,34,'t');sph(272,132,16,34,34,'t');sph(38,132,9,17,17,'m');sph(280,132,9,17,17,'m')
    return dict(neck=[157,212],sh=[[98,240],[216,240]],arm=[165,40],ant=[156,60],eyes=[[125,126],[206,126]],eye=[16,20],mouth=[166,164],blush=[[96,158],[232,158]],base=[157,362],hand=[165,121])
def owl():
    mat('b','#7a3d1c',.62,sheen=.25);mat('d','#4c2414',.62,sheen=.2);mat('c','#fdebd8',.7,sheen=.2);mat('y','#f5a21d',.35);mat('p','#e93450',.35);mat('k','#1b1c26',.3);mat('gr','#22b573',.35);mat('a','#ffa63a',.35)
    L('body');sph(157,268,75,78,58,'b');sph(158,276,51,60,26,'c',-38)
    for x,h,m in((146-8,24,'p'),(164,16,'a'),(189,66,'gr')):box(x,303-h/2,14,h,10,m,4,-64)
    for cx in(125,190):
        for dx in(-9,0,9):tube([(cx,338,-10),(cx+dx*.8,346,-26),(cx+dx*1.4,350,-38)],6.5,'y',[.7,1,.75])
    L('arm')
    for k,(dx,l,m) in enumerate(((-15,92,'d'),(-6,104,'d'),(4,108,'d'),(14,98,'b'))):tube([(165+dx*.4,40,-k*3),(165+dx,40+l*.55,-4-k*3),(165+dx*.7,40+l,-2-k*3)],12,m,[.8,1.05,.35])
    L('head');sph(160,115,88,89,74,'b');sph(120,126,39,47,28,'c',-50);sph(206,126,39,47,28,'c',-50);tube([(160,30),(160,12),(161,4)],8,'d',[1,.7,.1])
    tube([(62,106),(66,52),(110,14),(160,9),(210,14),(254,52),(258,106)],7,'k');sph(62,114,15,31,30,'p');sph(258,114,15,31,30,'p');sph(52,114,8,19,19,'k');sph(268,114,8,19,19,'k');tube([(262,140,-20),(264,170,-40),(244,178,-60),(222,178,-72)],3.6,'k');sph(220,178,9,9,9,'k',-74)
    L('beak');tube([(165,108,-80),(165,120,-98),(165,134,-98),(165,148,-92),(165,156,-88)],17,'y',[.4,1.1,1,.45,.1])
    L('jaw');tube([(165,132,-80),(165,146,-88),(165,157,-84)],12,'a',[.9,.95,.3])
    return dict(neck=[158,196],sh=[[93,226],[221,226]],arm=[165,40],beak=[165,112],jaw=[165,130],eyes=[[126,118],[204,118]],eye=[17,19],mouth=[165,150],blush=[[102,148],[238,148]],base=[157,356],hand=[165,140])
def lamp():
    mat('g','#e8a41a',.22,.75);mat('f','#ff9f7f',.6,0,.55);mat('i','#ffd79a',.6,0,.75);mat('gl','#fff2dc',.06,tr=.0,al=.16)
    L('flame');lathe(157,[(1,126),(16,150),(42,190),(60,232),(66,268),(62,300),(48,318),(1,322)],'f');lathe(163,[(1,252),(16,262),(26,284),(27,306),(20,318),(1,320)],'i',d=-46)
    L('body');lathe(157,[(82,140),(86,146),(78,150)],'g');lathe(157,[(1,72),(12,72),(22,84),(48,108),(84,134),(92,140),(86,143),(1,138)],'g')
    bpy.ops.mesh.primitive_torus_add(major_radius=.27,minor_radius=.052,major_segments=64,minor_segments=20,location=P(157,46),rotation=(math.pi/2,0,0));add(bpy.context.object,'g')
    lathe(157,[(1,302),(74,304),(86,312),(86,326),(76,332),(1,332)],'g');sph(128,344,22,11,22,'g',-6);sph(188,344,22,11,22,'g',-6)
    for a in(-1,1):tube([(157+a*78,146),(157+a*87,200),(157+a*88,240),(157+a*78,302)],5.5,'g')
    L('arm');tube([(165,40,0),(158,72,-3),(165,106,-6)],6,'g');sph(165,112,13,13,13,'g',-6)
    return dict(neck=[157,330],sh=[[80,240],[234,240]],arm=[165,40],flame=[157,318],eyes=[[147,232],[194,232]],eye=[11,13],mouth=[171,257],blush=[[129,249],[213,249]],base=[157,356],hand=[165,112])
CH={'de':fox,'code':bot,'media':owl,'prompt':lamp}
def run(n):
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();LAY.clear();s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=SM;s.cycles.use_denoising=True;s.cycles.max_bounces=6;s.render.film_transparent=True;s.render.resolution_x=int(W*S);s.render.resolution_y=int(H*S);s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.render.threads_mode='AUTO'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=lin('#e4e9ff');w.node_tree.nodes['Background'].inputs[1].default_value=.62
    def area(loc,sz,e,c='#ffffff'):
        l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=sz;l.color=lin(c)[:3];o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,1.8))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((-3.2,-5,6),2.6,215,'#fff6ea');area((4.5,-3,2.5),3,55,'#dfe6ff');area((1.5,5,6),2.5,230,'#cfd8ff')
    C=bpy.data.cameras.new('c');C.type='ORTHO';C.ortho_scale=max(W,H)/100;o=bpy.data.objects.new('c',C);s.collection.objects.link(o);o.location=P(165,H/2,-12);o.rotation_euler=(math.pi/2,0,0);s.camera=o
    R=CH[n]()
    for k in LAY:
        for q,os_ in LAY.items():
            for ob in os_:
                ob.hide_render=not(q==k or (k=='body' and q=='head' and n!='prompt'));ob.visible_camera=q==k
        s.render.filepath=f'/home/claude/ch/o/{n}-{k}.png';bpy.ops.render.render(write_still=True)
    json.dump(dict(R,layers=list(LAY)),open(f'/home/claude/ch/o/{n}.json','w'))
for n in sys.argv[1].split(','):run(n)
