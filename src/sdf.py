"""Minimalny CSG oparty o funkcje odległości (SDF) + marching cubes -> STL."""
import numpy as np
from skimage.measure import marching_cubes


class S:
    def __init__(self, f, lo, hi):
        self.f, self.lo, self.hi = f, np.array(lo, float), np.array(hi, float)

    def __or__(self, o):
        return S(lambda p: np.minimum(self.f(p), o.f(p)),
                 np.minimum(self.lo, o.lo), np.maximum(self.hi, o.hi))

    def __sub__(self, o):
        return S(lambda p: np.maximum(self.f(p), -o.f(p)), self.lo, self.hi)

    def __and__(self, o):
        return S(lambda p: np.maximum(self.f(p), o.f(p)),
                 np.maximum(self.lo, o.lo), np.minimum(self.hi, o.hi))


def box(x0, x1, y0, y1, z0, z1):
    c = np.array([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
    h = np.array([(x1 - x0) / 2, (y1 - y0) / 2, (z1 - z0) / 2])

    def f(p):
        q = np.abs(p - c) - h
        return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0)
    return S(f, c - h, c + h)


def cyl(axis, center, r, a0, a1):
    """walec wzdłuż osi 'x'|'y'|'z'; center = współrzędne w dwóch pozostałych osiach"""
    ax = 'xyz'.index(axis)
    oth = [i for i in range(3) if i != ax]

    def f(p):
        d = np.sqrt((p[..., oth[0]] - center[0])**2 + (p[..., oth[1]] - center[1])**2) - r
        m = (a0 + a1) / 2; h = (a1 - a0) / 2
        e = np.abs(p[..., ax] - m) - h
        return np.minimum(np.maximum(d, e), 0) + np.sqrt(np.maximum(d, 0)**2 + np.maximum(e, 0)**2)
    lo = [0, 0, 0]; hi = [0, 0, 0]
    lo[ax], hi[ax] = a0, a1
    for k, i in enumerate(oth):
        lo[i], hi[i] = center[k] - r, center[k] + r
    return S(f, lo, hi)


def poly2d_sdf(P, u, v):
    """SDF wielokąta (lista wierzchołków) w płaszczyźnie (u,v)."""
    P = np.asarray(P, float)
    d = np.full(u.shape, np.inf); s = np.ones(u.shape)
    n = len(P)
    for i in range(n):
        a = P[i]; b = P[i - 1]
        e = b - a
        wx = u - a[0]; wy = v - a[1]
        t = np.clip((wx * e[0] + wy * e[1]) / (e @ e), 0, 1)
        dx = wx - e[0] * t; dy = wy - e[1] * t
        d = np.minimum(d, dx * dx + dy * dy)
        c1 = v >= a[1]; c2 = v < b[1]; c3 = e[0] * wy > e[1] * wx
        flip = (c1 & c2 & c3) | (~c1 & ~c2 & ~c3)
        s = np.where(flip, -s, s)
    return s * np.sqrt(d)


def extrude(axis, P, a0, a1):
    """Wyciągnięcie wielokąta P (współrzędne w pozostałych dwóch osiach, w kolejności rosnącej) wzdłuż osi."""
    ax = 'xyz'.index(axis)
    oth = [i for i in range(3) if i != ax]
    P = np.asarray(P, float)

    def f(p):
        d = poly2d_sdf(P, p[..., oth[0]], p[..., oth[1]])
        m = (a0 + a1) / 2; h = (a1 - a0) / 2
        e = np.abs(p[..., ax] - m) - h
        return np.minimum(np.maximum(d, e), 0) + np.sqrt(np.maximum(d, 0)**2 + np.maximum(e, 0)**2)
    lo = [0, 0, 0]; hi = [0, 0, 0]
    lo[ax], hi[ax] = a0, a1
    for k, i in enumerate(oth):
        lo[i], hi[i] = P[:, k].min(), P[:, k].max()
    return S(f, lo, hi)


def hexagon(af):
    """wierzchołki sześciokąta o rozmiarze pod klucz af"""
    r = af / np.sqrt(3)
    return [(r * np.cos(np.radians(a)), r * np.sin(np.radians(a))) for a in range(0, 360, 60)]


def to_stl(shape, fname, res=0.12, pad=1.0):
    lo = shape.lo - pad; hi = shape.hi + pad
    n = np.ceil((hi - lo) / res).astype(int) + 1
    xs, ys, zs = [np.linspace(lo[i], lo[i] + (n[i] - 1) * res, n[i]) for i in range(3)]
    vol = np.empty(n, np.float32)
    for i in range(0, n[0], 16):
        X, Y, Z = np.meshgrid(xs[i:i + 16], ys, zs, indexing='ij')
        vol[i:i + 16] = shape.f(np.stack([X, Y, Z], -1))
    verts, faces, _, _ = marching_cubes(vol, 0.0, spacing=(res, res, res))
    verts += lo
    write_stl(fname, verts, faces)
    return verts, faces


def write_stl(fname, v, f):
    tri = v[f]
    nrm = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    ln = np.linalg.norm(nrm, axis=1, keepdims=True); ln[ln == 0] = 1
    nrm /= ln
    data = np.zeros(len(f), dtype=[('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')])
    data['n'] = nrm; data['v'] = tri
    with open(fname, 'wb') as fh:
        fh.write(b'binary STL'.ljust(80, b' '))
        fh.write(np.uint32(len(f)).tobytes())
        fh.write(data.tobytes())


def revolve_z(rfunc, z0, z1, rmax):
    """bryła obrotowa wokół osi z o promieniu r(z) (przybliżona SDF), z0..z1"""
    def f(p):
        d = np.sqrt(p[..., 0]**2 + p[..., 1]**2) - rfunc(p[..., 2])
        e = np.abs(p[..., 2] - (z0 + z1) / 2) - (z1 - z0) / 2
        return np.minimum(np.maximum(d, e), 0) + np.sqrt(np.maximum(d, 0)**2 + np.maximum(e, 0)**2)
    return S(f, [-rmax, -rmax, z0], [rmax, rmax, z1])
