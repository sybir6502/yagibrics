"""Optymalizacja yagi na 2 m (144-146 MHz) dla bomu 1000 mm z rękojeścią."""
import numpy as np, json, sys
from scipy.optimize import differential_evolution, minimize
from mom import build, solve

A = 0.00399
F = [144e6, 145e6, 146e6]
SEG = 0.025
X0, XMAX = 0.075, 0.985


def evaluate(x, L, seg=SEG, freqs=F, feed=None):
    g = build(x, L, A, seg)
    out = []
    for f in freqs:
        Z, gain, _ = solve(g, f, feed)
        gf = 10 * np.log10(gain(0))
        rear = max(gain(p) for p in np.radians(np.arange(120, 241, 10)))
        out.append((f, Z, gf, gf - 10 * np.log10(rear)))
    return out


def make(variant):
    if variant == '3el':     # R, DE, D
        feed = 1
        def unpack(p):
            x = X0 + np.array([0, p[3], p[3] + p[4]]); return x, np.array(p[:3])
        bounds = [(0.98, 1.08), (0.92, 1.0), (0.86, 0.97), (0.15, 0.50), (0.15, 0.50)]
        maxlen = [None, None, None]
    else:                    # DE, D (bez reflektora; oba elementy z rurek 1 m)
        feed = 0
        def unpack(p):
            x = X0 + np.array([0, p[2]]); return x, np.array(p[:2])
        bounds = [(0.90, 1.0), (0.85, 0.99), (0.12, 0.50)]
    def cost(p, seg=SEG):
        x, L = unpack(p)
        pen = max(0, x[-1] - XMAX) * 1000
        r = evaluate(x, L, seg, F, feed)
        g = min(o[2] for o in r); fb = min(o[3] for o in r)
        pen += max(0, (18 if variant == '3el' else 10) - fb) * 0.3
        for o in r:
            pen += max(0, 20 - o[1].real) * 0.08 + max(0, abs(o[1].imag) - 10) * 0.02
        return -g + pen
    return unpack, bounds, cost, feed


if __name__ == '__main__':
    v = sys.argv[1]
    unpack, bounds, cost, feed = make(v)
    res = differential_evolution(cost, bounds, maxiter=30, popsize=8, seed=1, polish=False, tol=1e-6)
    res = minimize(cost, res.x, method='Nelder-Mead', options=dict(maxiter=400, xatol=1e-4, fatol=1e-4))
    x, L = unpack(res.x)
    json.dump(dict(x=list(x), L=list(L), feed=feed), open(f'opt_2m_{v}.json', 'w'), indent=1)
    for o in evaluate(x, L, 0.015, [144e6, 144.5e6, 145e6, 145.5e6, 146e6], feed):
        print(f"{o[0]/1e6:.1f} MHz Z={o[1]:.1f} G={o[2]:.2f} dBi F/B={o[3]:.1f}")
    for xi, Li in zip(x, L):
        print(f"x={xi*1000:.0f} L={Li*1000:.0f}")
