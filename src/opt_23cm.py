"""Optymalizacja yagi na 23 cm (1296 MHz), rozkład elementów w stylu DL6WU, kilka parametrów."""
import numpy as np, json, sys
from scipy.optimize import minimize
from mom import build, solve, C0

A = 0.00399
LAM = C0 / 1296e6
SEG = 0.009
X0, XMAX = 0.075, 0.985
F = [1280e6, 1290e6, 1300e6]
# przyrosty odstępów DL6WU (w λ) od D1 do kolejnych direktorów
INC = [0.18, 0.215, 0.25, 0.28, 0.30, 0.315, 0.33, 0.345, 0.36, 0.375, 0.385, 0.39, 0.395, 0.40, 0.40]


def geometry(p, n):
    LR, LDE, sR, s1, sc, L1, k, kc = p
    nd = n - 2
    d = [sR, s1] + [INC[i] * sc for i in range(nd - 1)]
    x = X0 + np.concatenate([[0], np.cumsum(d)]) * LAM
    i = np.arange(1, nd + 1)
    Ld = (L1 - k * np.log(i) - kc * (i - 1) / 10) * LAM
    return x, np.concatenate([[LR * LAM, LDE * LAM], Ld])


def evaluate(x, L, freqs=F, seg=SEG):
    g = build(x, L, A, seg)
    out = []
    for f in freqs:
        Z, gain, _ = solve(g, f, 1)
        gf = 10 * np.log10(gain(0))
        rear = max(gain(q) for q in np.radians(np.arange(120, 241, 10)))
        # najwyższy listek boczny w płaszczyźnie H poza wiązką główną
        side = max(gain(q) for q in np.radians(np.arange(40, 120, 5)))
        out.append((f, Z, gf, gf - 10 * np.log10(rear), gf - 10 * np.log10(side)))
    return out


def cost(p, n):
    x, L = geometry(p, n)
    pen = max(0, x[-1] - XMAX) * 2000
    dx = np.diff(x)
    pen += np.sum(np.maximum(0, 0.021 - dx)) * 2000       # uchwyty 16 mm + luz
    pen += max(0, 0.030 - dx[0]) * 2000                  # obudowa gamma po stronie reflektora
    if pen > 5:
        return 50 + pen
    r = evaluate(x, L)
    if any(not np.isfinite(o[2]) or not np.isfinite(o[3]) for o in r):
        return 100.0
    g = min(o[2] for o in r); fb = min(o[3] for o in r)
    pen += max(0, 18 - fb) * 0.3
    for o in r:
        pen += max(0, 15 - o[1].real) * 0.1 + max(0, abs(o[1].imag) - 12) * 0.02
    return -g + pen


if __name__ == '__main__':
    n = int(sys.argv[1])
    p0 = [0.475, 0.455, 0.20, 0.09, 0.95, 0.395, 0.02, 0.0]
    best = None
    for start in (p0,):
        r = minimize(cost, start, args=(n,), method='Nelder-Mead',
                     options=dict(maxiter=350, xatol=1e-4, fatol=1e-3, adaptive=True))
        if best is None or r.fun < best.fun:
            best = r
    x, L = geometry(best.x, n)
    json.dump(dict(x=list(x), L=list(L), p=list(best.x)), open(f'opt_23cm_{n}.json', 'w'), indent=1)
    print('cost', best.fun)
    for o in evaluate(x, L, [1240e6, 1260e6, 1270e6, 1280e6, 1290e6, 1296e6, 1300e6]):
        print(f"{o[0]/1e6:.0f} MHz Z={o[1]:.1f} G={o[2]:.2f} dBi F/B={o[3]:.1f} SLL={o[4]:.1f}")
    for xi, Li in zip(x, L):
        print(f"x={xi*1000:.1f} L={Li*1000:.1f}")
    print('suma', L.sum())
