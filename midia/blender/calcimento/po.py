# Pó em partículas: nuvem de pontos atualizada a cada quadro (handler) e instanciada como esferas por Geometry Nodes.
# Funciona no render local (frame_set + render) e no PC.
import numpy as np

def mat_po(nome='po', cor=(0.78, 0.74, 0.66), emis=0.0):
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = 0.9
    if emis: b.inputs['Emission Color'].default_value = (*cor, 1); b.inputs['Emission Strength'].default_value = emis
    return m

def nuvem(nome, n, raio, m, subdiv=1):
    """Objeto de pontos com GN que instancia esferas de raio 'raio' em cada ponto (atributo 'esc' escala opcional)."""
    me = bpy.data.meshes.new(nome); me.vertices.add(n); me.update()
    o = bpy.data.objects.new(nome, me); link(o)
    ng = bpy.data.node_groups.new(nome + '_gn', 'GeometryNodeTree')
    try:
        ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
        ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    except Exception:
        ng.inputs.new('NodeSocketGeometry', 'Geometry'); ng.outputs.new('NodeSocketGeometry', 'Geometry')
    N = ng.nodes; L = ng.links
    gi = N.new('NodeGroupInput'); go = N.new('NodeGroupOutput')
    m2p = N.new('GeometryNodeMeshToPoints')
    ico = N.new('GeometryNodeMeshIcoSphere'); ico.inputs['Radius'].default_value = raio; ico.inputs['Subdivisions'].default_value = subdiv
    inst = N.new('GeometryNodeInstanceOnPoints')
    att = N.new('GeometryNodeInputNamedAttribute'); att.data_type = 'FLOAT'; att.inputs['Name'].default_value = 'esc'
    sm = N.new('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value = m
    L.new(gi.outputs[0], m2p.inputs['Mesh']); L.new(m2p.outputs['Points'], inst.inputs['Points'])
    L.new(ico.outputs['Mesh'], inst.inputs['Instance']); L.new(att.outputs['Attribute'], inst.inputs['Scale'])
    L.new(inst.outputs['Instances'], sm.inputs['Geometry']); L.new(sm.outputs['Geometry'], go.inputs[0])
    mod = o.modifiers.new('gn', 'NODES'); mod.node_group = ng
    a = me.attributes.new('esc', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.ones(n, dtype=np.float32))
    return o

def atualizar(o, pos, esc=None):
    me = o.data
    me.vertices.foreach_set('co', pos.astype(np.float32).ravel())
    if esc is not None: me.attributes['esc'].data.foreach_set('value', esc.astype(np.float32))
    me.update()

class Caminho:
    """Polilinha 3D parametrizada por comprimento de arco; devolve ponto e base ortonormal (t, n1, n2)."""
    def __init__(self, pts):
        self.p = np.array(pts, dtype=float); d = np.diff(self.p, axis=0); self.l = np.linalg.norm(d, axis=1)
        self.s = np.concatenate([[0], np.cumsum(self.l)]); self.L = self.s[-1]; self.t = d / self.l[:, None]
    def em(self, s):
        s = np.clip(s, 0, self.L - 1e-6); i = np.searchsorted(self.s, s, side='right') - 1; i = np.clip(i, 0, len(self.l) - 1)
        u = (s - self.s[i]) / self.l[i]
        p = self.p[i] + (self.p[i + 1] - self.p[i]) * u[:, None]; t = self.t[i]
        ref = np.where(np.abs(t[:, 2:3]) > 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 0, 1.0]]))
        n1 = np.cross(t, ref); n1 /= np.linalg.norm(n1, axis=1)[:, None]; n2 = np.cross(t, n1)
        return p, t, n1, n2

def escoamento_duto(caminho, n, R, v_max, seed=1):
    """Partículas num duto com perfil turbulento u/U = (1 - r/R)^(1/7). Devolve função f(tempo)->posições."""
    rng = np.random.default_rng(seed)
    r = R * 0.92 * np.sqrt(rng.random(n)); th = rng.random(n) * 2 * np.pi; s0 = rng.random(n) * caminho.L
    u = v_max * np.clip(1 - r / R, 0.0, 1.0) ** (1 / 7)
    wob = rng.random(n) * 2 * np.pi
    def f(t):
        s = (s0 + u * t) % caminho.L
        p, tt, n1, n2 = caminho.em(s)
        rr = r * (1 + 0.04 * np.sin(t * 7 + wob)); a = th + 0.3 * np.sin(t * 2 + wob)
        return p + n1 * (rr * np.cos(a))[:, None] + n2 * (rr * np.sin(a))[:, None]
    return f
