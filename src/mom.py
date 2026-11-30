"""Prosty solver MoM (Galerkin, baza trójkątna, jądro zredukowane)
dla układu równoległych, prostych drutów (elementy yagi wzdłuż osi z,
rozstawione wzdłuż osi x)."""
import numpy as np

C0 = 299792458.0
MU0 = 4e-7 * np.pi
EPS0 = 1 / (MU0 * C0**2)
ETA = np.sqrt(MU0 / EPS0)

GX, GW = np.polynomial.legendre.leggauss(10)


def build(xpos, lengths, radius, seg_len=0.012):
    """Zwraca punkty kwadratury i macierze baz."""
    pts_x, pts_z, pts_w, wire_id = [], [], [], []
    basis = []  # (wire, z_left, z_mid, z_right)
    for w, (x, L) in enumerate(zip(xpos, lengths)):
        n = max(8, int(np.ceil(L / seg_len)))
        if n % 2:
            n += 1
        nodes = np.linspace(-L / 2, L / 2, n + 1)
        for s in range(n):
            a, b = nodes[s], nodes[s + 1]
            z = (a + b) / 2 + (b - a) / 2 * GX
            pts_x += [x] * len(z)
            pts_z += list(z)
            pts_w += list((b - a) / 2 * GW)
            wire_id += [w] * len(z)
        for i in range(1, n):
            basis.append((w, nodes[i - 1], nodes[i], nodes[i + 1]))
    px = np.array(pts_x); pz = np.array(pts_z); pw = np.array(pts_w)
    wid = np.array(wire_id)
    nb = len(basis)
    T = np.zeros((nb, len(pz))); D = np.zeros((nb, len(pz)))
    for m, (w, zl, zm, zr) in enumerate(basis):
        on = wid == w
        up = on & (pz >= zl) & (pz < zm)
        dn = on & (pz >= zm) & (pz <= zr)
        T[m, up] = (pz[up] - zl) / (zm - zl)
        D[m, up] = 1 / (zm - zl)
        T[m, dn] = (zr - pz[dn]) / (zr - zm)
        D[m, dn] = -1 / (zr - zm)
    return dict(px=px, pz=pz, pw=pw, wid=wid, basis=basis, T=T, D=D, a=radius)


def solve(geom, f, feed_wire):
    k = 2 * np.pi * f / C0
    w = 2 * np.pi * f
    px, pz, pw, a = geom['px'], geom['pz'], geom['pw'], geom['a']
    dx = px[:, None] - px[None, :]
    rho2 = np.where(dx == 0, a * a, dx * dx)
    R = np.sqrt((pz[:, None] - pz[None, :])**2 + rho2)
    G = np.exp(-1j * k * R) / (4 * np.pi * R)
    TW = geom['T'] * pw; DW = geom['D'] * pw
    Z = 1j * w * MU0 * (TW @ G @ TW.T) + (1 / (1j * w * EPS0)) * (DW @ G @ DW.T)
    V = np.zeros(len(geom['basis']), complex)
    # baza w środku elementu zasilanego
    for m, (wi, zl, zm, zr) in enumerate(geom['basis']):
        if wi == feed_wire and abs(zm) < 1e-9:
            V[m] = 1.0; feed = m
    I = np.linalg.solve(Z, V)
    Zin = 1 / I[feed]
    # prąd w punktach kwadratury
    Ip = geom['T'].T @ I
    def field(phi):  # theta = 90 deg, płaszczyzna H (dla elementów pionowych)
        return np.sum(Ip * pw * np.exp(1j * k * px * np.cos(phi)))
    Pin = 0.5 * np.real(V[feed] * np.conj(I[feed]))
    def gain(phi):
        N = field(phi)
        U = ETA * k**2 * abs(N)**2 / (32 * np.pi**2)
        return 4 * np.pi * U / Pin
    return Zin, gain, I


if __name__ == '__main__':
    f = 435e6
    lam = C0 / f
    for L in [0.48 * lam, 0.5 * lam]:
        g = build([0.0], [L], 0.0005)
        Zin, gain, _ = solve(g, f, 0)
        print(f"dipol L={L/lam:.3f} lam  Zin={Zin:.1f}  G={10*np.log10(gain(0)):.2f} dBi")
