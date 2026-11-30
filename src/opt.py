import numpy as np, json, time
from scipy.optimize import differential_evolution, minimize
from mom import build, solve, C0

A = 0.00399          # promień elementu (rurka 7,98 mm)
BOOM_START = 0.020   # pozycja reflektora od tyłu bomu
BOOM_END = 0.975     # maksymalna pozycja ostatniego direktora
FREQS = [430e6, 435e6, 440e6]
N = 6
SEG = 0.016


def unpack(p):
    L = np.array(p[:N])
    sp = np.array(p[N:])
    x = BOOM_START + np.concatenate([[0], np.cumsum(sp)])
    return x, L


def evaluate(p, seg=SEG, freqs=FREQS):
    x, L = unpack(p)
    g = build(x, L, A, seg)
    out = []
    for f in freqs:
        Z, gain, _ = solve(g, f, 1)
        gf = 10 * np.log10(gain(0))
        rear = max(gain(phi) for phi in np.radians(np.arange(120, 241, 10)))
        fb = gf - 10 * np.log10(rear)
        fb180 = gf - 10 * np.log10(gain(np.pi))
        out.append((f, Z, gf, fb, fb180))
    return out


def cost(p):
    x, L = unpack(p)
    if x[-1] > BOOM_END:
        return 100 + (x[-1] - BOOM_END) * 1000
    pen = 0
    tot = L.sum()
    if tot > 1.86:
        pen += (tot - 1.86) * 500
    r = evaluate(p)
    gmin = min(o[2] for o in r)
    fbmin = min(o[3] for o in r)
    Z = r[1][1]
    pen += max(0, 20 - fbmin) * 0.25
    pen += max(0, abs(Z.imag) - 5) * 0.03
    pen += max(0, 18 - Z.real) * 0.15
    # płaskość impedancji w paśmie
    for o in (r[0], r[2]):
        pen += max(0, abs(o[1] - Z) - 15) * 0.02
    return -gmin + pen


if __name__ == '__main__':
    bounds = [(0.32, 0.345), (0.30, 0.33)] + [(0.27, 0.315)] * 4 + \
             [(0.10, 0.22), (0.04, 0.12)] + [(0.10, 0.28)] * 3
    t = time.time()
    res = differential_evolution(cost, bounds, maxiter=45, popsize=8, seed=3,
                                 tol=1e-6, polish=False, workers=2, updating='deferred')
    print('DE', res.fun, time.time() - t)
    res2 = minimize(cost, res.x, method='Nelder-Mead',
                    options=dict(maxiter=600, xatol=1e-4, fatol=1e-4))
    p = res2.x
    print('NM', res2.fun)
    x, L = unpack(p)
    json.dump(dict(x=list(x), L=list(L)), open('design.json', 'w'), indent=1)
    for o in evaluate(p, seg=0.010, freqs=[430e6, 432e6, 435e6, 438e6, 440e6]):
        print(f"{o[0]/1e6:.0f} MHz Z={o[1]:.1f} G={o[2]:.2f} dBi F/B(sektor)={o[3]:.1f} F/B180={o[4]:.1f}")
    for xi, Li in zip(x, L):
        print(f"x={xi*1000:.0f} mm  L={Li*1000:.0f} mm")
    print('suma', L.sum())
