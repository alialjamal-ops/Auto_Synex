import bpy,sys,math
from mathutils import Vector as V
w=sys.argv[1];S=float(sys.argv[2]);N=int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def rgb(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return[*(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c),1]
M={}
def mat(h,r=.38,m=0,e=0):
    k=(h,r,m,e)
    if k not in M:
        a=bpy.data.materials.new(h);a.use_nodes=True;b=a.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=rgb(h);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Coat Weight'].default_value=0 if r>.8 else .12
        if e:b.inputs['Emission Color'].default_value=rgb(h);b.inputs['Emission Strength'].default_value=e
        M[k]=a
    return M[k]
def fin(o,c,**k):
    o.data.materials.append(mat(c,**k))
    for p in o.data.polygons:p.use_smooth=True
    return o
def box(x,y,z,a,b,c,col,r=.12,rot=(0,0,0),**k):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot);o=bpy.context.object;o.scale=(a,b,c);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);m=o.modifiers.new('b','BEVEL');m.width=min(r,a*.49,b*.49,c*.49);m.segments=6;return fin(o,col,**k)
def ball(x,y,z,r,col,**k):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=48,ring_count=24);return fin(bpy.context.object,col,**k)
def cyl(x,y,z,r,h,col,rot=(0,0,0),**k):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=(x,y,z),rotation=rot,vertices=64);o=bpy.context.object;m=o.modifiers.new('b','BEVEL');m.width=min(.05,h*.3);m.segments=4;m.limit_method='ANGLE';return fin(o,col,**k)
def tube(p,r,col,**k):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=8;c.use_fill_caps=True;s=c.splines.new('POLY');s.points.add(len(p)-1)
    for q,a in zip(s.points,p):q.co=(*a,1)
    o=bpy.data.objects.new('t',c);sc.collection.objects.link(o);o.data.materials.append(mat(col,**k));return o
def text(t,x,y,z,s,col,rot=(math.pi/2,0,0)):
    c=bpy.data.curves.new('x','FONT');c.body=t;c.size=s;c.extrude=.03;c.bevel_depth=.008;c.align_x='CENTER';c.align_y='CENTER';o=bpy.data.objects.new('x',c);o.location=(x,y,z);o.rotation_euler=rot;sc.collection.objects.link(o);o.data.materials.append(mat(col));return o
def prism(pts,y,d,col,r=.05,**k):
    me=bpy.data.meshes.new('p');n=len(pts);me.from_pydata([(a,y-d/2,b) for a,b in pts]+[(a,y+d/2,b) for a,b in pts],[],[list(range(n)),[*range(2*n-1,n-1,-1)]]+[[i,i+n,(i+1)%n+n,(i+1)%n] for i in range(n)]);o=bpy.data.objects.new('p',me);sc.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent();bpy.ops.object.mode_set(mode='OBJECT');m=o.modifiers.new('b','BEVEL');m.width=r;m.segments=4;m.limit_method='ANGLE';o.data.materials.append(mat(col,**k));return o
WH,NV,AM='#f7f8fd','#141a36','#f5a524'
if w=='cs':
    bg='#2b57ee';BL='#7d98f8'
    P={'8':(-.9,3.55),'4':(-2.2,2.35),'12':(.4,2.35),'2':(-2.85,1.1),'6':(-1.55,1.1),'10':(-.25,1.1),'15':(1.05,1.1)};hot={'8','12','10'}
    for a,b in(('8','4'),('8','12'),('4','2'),('4','6'),('12','10'),('12','15')):
        h=a in hot and b in hot;tube([(P[a][0],0,P[a][1]),(P[b][0],0,P[b][1])],.075 if h else .05,AM if h else BL)
    for k,(x,z) in P.items():
        ball(x,0,z,.47,AM if k in hot else WH);text(k,x,-.5,z,.46,NV)
    box(-.9,.1,.2,5.2,1.3,.22,NV,.1)
    for i,(h,c) in enumerate([(.7,WH),(1.25,BL),(1.8,WH),(2.5,AM)]):box(2.35+i*.72,-.5,h/2+.06,.56,.56,h,c,.12)
    for i,c in enumerate([NV,WH,BL]):box(3.3+.05*(i%2),1.1,2.75+0*i,.01,.01,.01,c)
else:
    bg='#0f7350';GR='#7fe0b8';RD='#ee5a52'
    prism([(-2.7,.05),(.9,.05),(.9,2.3),(-2.7,2.3)],.3,2.2,WH,.08);prism([(-3.15,2.2),(1.35,2.2),(-.9,3.95)],.3,2.7,RD,.12)
    box(-1.9,-.83,.85,.85,.1,1.6,NV,.1);ball(-1.62,-.92,.85,.07,AM,m=.6);box(-.1,-.83,1.35,1.05,.1,.95,AM,.1);box(-.1,-.9,1.35,.07,.08,.95,WH,.02);box(-.1,-.9,1.35,1.05,.08,.07,WH,.02);box(-.9,.3,.02,4.7,3.4,.12,GR,.06)
    r=(0,0,.35)
    box(2.75,-.7,.95,1.9,.16,1.3,AM,.1,(math.radians(-8),0,-.32))
    o=tube([(1.93,-.55,1.5),(2.73,-.86,.92),(3.6,-1.05,1.48)],.05,NV)
    prism([(1.75,2.75),(4.0,2.75),(4.0,4.05),(1.75,4.05)],.2,.32,GR,.14);prism([(2.1,2.85),(2.65,2.85),(2.05,2.4)],.2,.3,GR,.05)
    for i in range(3):ball(2.35+i*.52,-.05,3.4,.15,WH)
    ball(-3.55,-.6,2.6,.52,RD);bpy.ops.mesh.primitive_cone_add(radius1=.0,radius2=.47,depth=1.25,location=(-3.55,-.6,1.72),vertices=64);fin(bpy.context.object,RD);ball(-3.55,-1.02,2.66,.24,WH);cyl(-3.55,-.6,.05,.55,.08,NV)
    for i in range(3):cyl(.9+.1*(i%2),-1.7,.1+i*.16,.36,.14,AM,m=.85)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,0));fin(bpy.context.object,bg,**{'r':.95});bpy.ops.mesh.primitive_plane_add(size=80,location=(0,11,0),rotation=(math.pi/2,0,0));fin(bpy.context.object,bg,**{'r':.95})
W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);W.node_tree.nodes['Background'].inputs[1].default_value=.75
def area(p,s,e,t=(0,0,1.5)):
    l=bpy.data.lights.new('l','AREA');l.size=s;l.energy=e;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
area((-5,-7,9),5,1150);area((7,-5,5),4,330);area((0,6,8),5,300)
c=bpy.data.cameras.new('c');c.lens=52;o=bpy.data.objects.new('c',c);o.location=(4.2,-14.2,5.6) if w=='cs' else (-3.2,-14.2,5.0);t=V((.75,0,1.85)) if w=='cs' else V((.2,0,1.95));o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);sc.camera=o
sc.render.engine='CYCLES';sc.cycles.samples=N;sc.cycles.use_denoising=True;sc.render.resolution_x=1140;sc.render.resolution_y=760;sc.render.resolution_percentage=int(S*100);sc.view_settings.view_transform='Standard';sc.render.filepath=f'/tmp/cov-{w}.png';bpy.ops.render.render(write_still=True)
