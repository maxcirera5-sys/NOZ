"""Escenes 3D de NOZ. Ús: python escenes3d.py <treball> <sortida> <escena> [ample] [alt] [mostres] [fotograma_ini fotograma_fi]
Escenes: barra, kettlebell, pista, pluja, medalla, anim. Necessita Python 3.11 i bpy==4.2.0."""
import bpy, sys, math, random
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
W, OUT, ESC = sys.argv[1:4]
RX, RY, SPP = [int(v) for v in (sys.argv[4:7] + ['1080', '1350', '64'][len(sys.argv[4:7]):])]
F0, F1 = (int(sys.argv[7]), int(sys.argv[8])) if len(sys.argv) > 8 else (0, 0)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
lin = lambda h: tuple(((c/255+.055)/1.055)**2.4 if c/255 > .04045 else c/255/12.92 for c in bytes.fromhex(h)) + (1,)
LIMA, NEGRE, BLANC, GRIS = lin('BCFA00'), lin('080808'), lin('FFFFFF'), lin('E5E5E5')

def mitja(x):
    a = abs(x); h = .235 + .085*(1-math.cos(min(a/.72, 1)*math.pi))/2
    return h * (1-((a-.72)/.28)**2.5)**(1/2.5) if a > .72 else h

def textura(nom, pista=False):
    w, h = 3000, 1000; p = f'{OUT}/_{nom}_{ESC}_{F0}.png'
    logo = Image.open(f'{W}/logo_lima.png').convert('RGBA')
    if not pista:
        im = Image.new('RGB', (w, h), '#070707'); l = logo.resize((1230, int(1230*logo.height/logo.width)))
        im.paste(l, ((w-l.width)//2, (h-l.height)//2), l)
    else:
        from bpy import app
        X, Y = np.meshgrid(np.linspace(-1, 1, w), np.linspace(1/3, -1/3, h))
        xs = -np.cos(np.linspace(0, math.pi, 1100)); vora = np.array([[x, s*mitja(x)] for x in xs for s in (1, -1)])
        d = np.full(X.shape, 9.)
        from scipy.spatial import cKDTree
        d = cKDTree(vora).query(np.c_[X.ravel(), Y.ravel()], workers=4)[0].reshape(X.shape); a = np.full((h, w, 3), 17, np.uint8)
        for i in range(6): a[abs(d-(.008+i*.021)) < .0016] = 255
        a[d > .125] = (198, 255, 0)
        im = Image.fromarray(a); l = logo.resize((820, int(820*logo.height/logo.width)))
        im.paste(Image.new('RGB', l.size, '#0b0b0b'), ((w-l.width)//2, (h-l.height)//2), l)
    im.save(p); return bpy.data.images.load(p)

def mat(nom, col, rough=.5, metal=0, img=None, teixit=False, coat=0):
    m = bpy.data.materials.new(nom); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = col; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Specular IOR Level'].default_value = .5 if coat else .12
    if img:
        t = n.new('ShaderNodeTexImage'); t.image = img; l.new(t.outputs[0], b.inputs['Base Color'])
        l.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .22
    if teixit:
        uv = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (150, 50, 1)
        c = n.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value = 1; bu = n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .35; bu.inputs['Distance'].default_value = .004
        l.new(uv.outputs['UV'], mp.inputs[0]); l.new(mp.outputs[0], c.inputs[0]); l.new(c.outputs[1], bu.inputs['Height']); l.new(bu.outputs[0], b.inputs['Normal'])
    return m

def tira(f, material, gruix=.022, nu=140, nv=28):
    """Malla de la tira; f(x,y)->punt, amb x en [-1,1] i y en unitats de mitja llargada."""
    v, uv, fc = [], [], []
    for i in range(nu+1):
        x = -.9996*math.cos(math.pi*i/nu); h = mitja(x)
        for j in range(nv+1):
            y = h*(2*j/nv-1); v.append(f(x, y)); uv.append(((x+1)/2, y*1.5+.5))
    for i in range(nu):
        for j in range(nv):
            a = i*(nv+1)+j; fc.append((a, a+nv+1, a+nv+2, a+1))
    me = bpy.data.meshes.new('tira'); me.from_pydata(v, [], fc); u = me.uv_layers.new()
    for lp in me.loops: u.data[lp.index].uv = uv[lp.vertex_index]
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new('tira', me); sc.collection.objects.link(o); me.materials.append(material); me.materials.append(mat('vora', NEGRE, .7))
    s = o.modifiers.new('g', 'SOLIDIFY'); s.thickness = gruix; s.offset = 1; s.material_offset_rim = 1; s.use_even_offset = False
    return o

def prim(op, m, bisell=0, **k):
    getattr(bpy.ops.mesh, op)(**k); o = bpy.context.object; o.data.materials.append(m)
    if bisell:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bisell; b.segments = 5; b.limit_method = 'ANGLE'
    bpy.ops.object.shade_smooth(); return o

def fons(col, z=0, prof=4, r=2.2):
    """Ciclorama: terra i paret sense línia d'horitzó."""
    pf = [(-14, z)] + [(prof-r+r*math.sin(a), z+r-r*math.cos(a)) for a in [i*math.pi/2/24 for i in range(25)]] + [(prof, z+16)]
    v = [(x, y, zz) for y, zz in pf for x in (-20, 20)]; me = bpy.data.meshes.new('c')
    me.from_pydata(v, [], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(pf)-1)])
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new('c', me); sc.collection.objects.link(o); me.materials.append(mat('fons', col, .9)); return o

def llum(pos, cap, e, mida, col=(1, 1, 1)):
    d = bpy.data.lights.new('l', 'AREA'); d.energy = e; d.size = mida; d.color = col; o = bpy.data.objects.new('l', d); o.location = pos
    o.rotation_euler = (Vector(cap)-Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); return o

def camera(pos, cap, mm=60, dof=None, f=2.8):
    c = bpy.data.cameras.new('c'); c.lens = mm; o = bpy.data.objects.new('c', c); o.location = pos
    o.rotation_euler = (Vector(cap)-Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); sc.camera = o
    if dof: c.dof.use_dof = True; c.dof.focus_distance = dof; c.dof.aperture_fstop = f
    return o

def mon(e, col=(1, 1, 1)):
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (*col, 1); b.inputs[1].default_value = e

def corba(pts, gruix, m, tancada=False):
    c = bpy.data.curves.new('c', 'CURVE'); c.dimensions = '3D'; s = c.splines.new('NURBS'); s.points.add(len(pts)-1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_endpoint_u = True; s.order_u = 4; s.resolution_u = 24; c.bevel_depth = gruix; c.bevel_resolution = 10; c.use_fill_caps = True
    o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); c.materials.append(m); return o

def kettlebell(m):
    prim('primitive_uv_sphere_add', m, segments=96, ring_count=48, radius=1, location=(0, 0, .93)); a = bpy.context.object
    h = corba([(-.62, 0, 1.5), (-.72, 0, 1.95), (-.6, 0, 2.55), (0, 0, 2.62), (.6, 0, 2.55), (.72, 0, 1.95), (.62, 0, 1.5)], .17, m)
    bpy.context.view_layer.objects.active = h; h.select_set(True); a.select_set(False); bpy.ops.object.convert(target='MESH')
    a.select_set(True); bpy.context.view_layer.objects.active = a; bpy.ops.object.join()
    r = a.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = .022; r.use_smooth_shade = True
    s = a.modifiers.new('s', 'SMOOTH'); s.iterations = 14; s.factor = .5
    return a

def sobre_bola(x, y, k=1, L=.8, R=1.0, z=.93, t=0.):
    """k=0 plana davant de la bola, k=1 enganxada."""
    b0 = .18; px, py = x*L, y*L
    if k < .02: return Vector((px, -R, z+b0+py))
    r = R/k; a, b = px/r, py/r+b0*k
    return Vector((r*math.sin(a)*math.cos(b), -r*math.cos(a)*math.cos(b)+(r-R), z+r*math.sin(b)+b0*(1-k)))

T = None if ESC == 'pista' else mat('tira', NEGRE, .75, img=textura('tira'), teixit=True)
random.seed(8)
if ESC == 'barra':
    fons(LIMA); mon(.55)
    corb = lambda x: .62 - .34*x*x
    tira(lambda x, y: Vector((x*1.55, .02, corb(x)+.42+y*1.25)), T, .05)
    neg, bl = mat('n', NEGRE, .35, coat=.4), mat('b', BLANC, .4)
    for s in (-1, 1):
        ang = s*.36; ex = 1.42; z = corb(.92)+.42
        for d, r, g, m in ((0, .74, .15, neg), (.18, .74, .15, bl), (.35, .54, .12, neg), (.5, .2, .16, mat('l', LIMA, .3))):
            p = Vector((s*(ex+d*math.cos(ang*s)), .02, z-d*math.sin(ang*s)))
            prim('primitive_cylinder_add', m, .035, vertices=128, radius=r, depth=g, location=p, rotation=(0, math.pi/2+ang, 0))
    llum((-4, -4, 7), (0, 0, .5), 360, 2.2); llum((5, -5, 3), (0, 0, .5), 130, 4)
    camera((1.9, -9.2, 2.6), (0, 0, 1.25), 58 if RY/RX < 1.5 else 56*.74*1.0)
elif ESC in ('kettlebell', 'anim'):
    fons(LIMA); mon(.55); kb = kettlebell(mat('kb', LIMA, .42, coat=.25))
    llum((-4, -4, 6), (0, 0, 1), 360, 1.8); llum((5, -4, 3), (0, 0, 1), 120, 4)
    if ESC == 'kettlebell':
        tira(lambda x, y: sobre_bola(x, y), T, .03); camera((1.1, -9.5, 2.1), (0, 0, 1.75), 62)
    else: camera((.7, -9.5, 2.1), (0, 0, 1.6), 62)
elif ESC == 'pista':
    fons(GRIS, prof=60); mon(.35, (.85, .92, 1))
    m = mat('p', NEGRE, .8, img=textura('pista', True))
    tira(lambda x, y: Vector((x*5, y*5, .08)), m, .08)
    bl, ne, li = mat('b', BLANC, .4), mat('n', NEGRE, .4), mat('l', LIMA, .4)
    for x in (-2.6, -1.7, -.8, .8, 1.7, 2.6):          # tanques
        yb = -mitja(x/5)*5
        for i in range(5):
            y = yb+.095+i*.105
            prim('primitive_cube_add', bl if i % 2 else li, size=1, location=(x, y, .28), scale=(.022, .088, .035))
            for q in (-.036, .036): prim('primitive_cube_add', ne, size=1, location=(x, y+q, .18), scale=(.012, .01, .2))
    d = bpy.data.lights.new('s', 'SUN'); d.energy = 3.6; d.angle = .01; o = bpy.data.objects.new('s', d); o.rotation_euler = (math.radians(28), math.radians(52), 0); sc.collection.objects.link(o)
    camera((-9.5, -6.8, 7.2), (.1, -.1, 0), 62)
elif ESC == 'pluja':
    mon(1.0, lin('C6FF00')[:3]); llum((-5, -6, 8), (0, 0, 0), 900, 3)
    llocs = []
    while len(llocs) < 29:
        y = random.uniform(-3.5, 9); q = (y+10)*.36
        p = Vector((random.uniform(-q, q)*.95, y, random.uniform(-q, q)*1.2))
        if all((p-r).length > 1.45 for r in llocs) and not (y < 1.5 and p.xz.length < 1.7): llocs.append(p)
    for i, p in enumerate([Vector((0, -2.2, 0))]+llocs):
        k = random.uniform(-1.3, 1.6) if i else .9
        o = tira(lambda x, y: Vector((math.sin(x*k)/k, -(math.cos(x*k)-1)/k, y)), T, .02, 70, 14)
        o.location = p; o.rotation_euler = (random.uniform(-.8, .8), random.uniform(-3.1, 3.1), random.uniform(-.7, .7)) if i else (.1, -.28, .22)
    camera((0, -10, 0), (0, 0, 0), 50, 7.6, .35)
elif ESC == 'medalla':
    fons(GRIS, z=-6, prof=1.2, r=.8); mon(.6)
    k = .75; tira(lambda x, y: Vector((1.25*math.sin(x*k)/k, .25-1.25*math.cos(x*k)/k*.5, y*1.25)), T, .04)
    li = mat('l', LIMA, .75, teixit=False)
    for s in (-1, 1):
        a, b = Vector((0, -.33+s*.02, .62)), Vector((s*1.5, .3, 5.2)); n = 40; w = .23
        v = []
        for i in range(n+1):
            t = i/n; c = a.lerp(b, t)+Vector((0, -.12*math.sin(t*5+s), 0)); tw = .25*math.sin(t*4+s)
            for q in (-1, 1): v.append(c+Vector((q*w*math.cos(tw), q*w*math.sin(tw), -q*s*.07)))
        me = bpy.data.meshes.new('r'); me.from_pydata(v, [], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)])
        for p in me.polygons: p.use_smooth = True
        o = bpy.data.objects.new('r', me); sc.collection.objects.link(o); me.materials.append(li); g = o.modifiers.new('g', 'SOLIDIFY'); g.thickness = .025
    bpy.ops.mesh.primitive_torus_add(location=(0, -.36, .5), rotation=(math.pi/2, 0, 0), major_radius=.2, minor_radius=.035, major_segments=64); bpy.context.object.data.materials.append(mat('an', NEGRE, .25, .9)); bpy.ops.object.shade_smooth()
    llum((-4, -6, 5), (0, 0, 0), 420, 1.4); llum((5, -5, 0), (0, 0, 0), 120, 4)
    camera((.5, -10, .4), (0, 0, .75), 62)

r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = RX, RY; r.image_settings.file_format = 'PNG'
c = sc.cycles; c.samples = SPP; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 5; c.use_adaptive_sampling = True; c.adaptive_threshold = .03
sc.view_settings.view_transform = 'Standard'; r.use_persistent_data = True
if len(sys.argv) > 9: r.threads_mode = 'FIXED'; r.threads = int(sys.argv[9])
if ESC != 'anim':
    r.filepath = f'{OUT}/{ESC}_{RX}x{RY}.png'; bpy.ops.render.render(write_still=True)
else:
    for fr in range(F0, F1):
        t = fr/24; imp = 1.0                       # impacte al segon 1
        u = min(t/imp, 1); e = u*u
        k = 0 if t < imp-.04 else min((t-imp+.04)/.14, 1); k = 1-(1-k)**2
        dist = 5.4*(1-e); gir = (1-u)*7.5
        def f(x, y):
            p = sobre_bola(x, y, k); cx = Vector((0, -1, 1.11)); q = p-cx
            q = Vector((q.x*math.cos(gir)-q.z*math.sin(gir), q.y, q.x*math.sin(gir)+q.z*math.cos(gir)))
            return cx+q+Vector((-.1*(1-e), -dist, .45*(1-e)))
        o = tira(f, T, .03); d = max(t-imp, 0)
        z = .11*math.exp(-4.5*d)*math.sin(d*22) if d else 0
        for ob in (kb, o): ob.scale = (1+z*.6, 1+z*.6, 1-z)
        r.filepath = f'{OUT}/f/{fr:03d}.png'; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(o)
