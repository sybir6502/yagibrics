import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def section(ax, shape, plane, val, res=0.08, title=''):
    lo, hi = shape.lo - 1, shape.hi + 1
    idx = {'x': 0, 'y': 1, 'z': 2}[plane]
    o = [i for i in range(3) if i != idx]
    u = np.arange(lo[o[0]], hi[o[0]], res); v = np.arange(lo[o[1]], hi[o[1]], res)
    U, V = np.meshgrid(u, v)
    P = np.zeros(U.shape + (3,)); P[..., idx] = val; P[..., o[0]] = U; P[..., o[1]] = V
    d = shape.f(P)
    ax.contourf(U, V, d, levels=[-100, 0], colors=['#d9822b'])
    ax.contour(U, V, d, levels=[0], colors='k', linewidths=0.6)
    ax.set_aspect('equal'); ax.grid(True, lw=0.3)
    ax.set_xlabel('xyz'[o[0]] + ' [mm]'); ax.set_ylabel('xyz'[o[1]] + ' [mm]')
    ax.set_title(title or f'przekrój {plane}={val}')


def sheet(shape, cuts, out, ncol=3):
    n = len(cuts); nr = (n + ncol - 1) // ncol
    fig, axs = plt.subplots(nr, ncol, figsize=(5 * ncol, 4.5 * nr))
    axs = np.atleast_1d(axs).ravel()
    for ax, c in zip(axs, cuts):
        section(ax, shape, *c)
    for ax in axs[n:]:
        ax.axis('off')
    plt.tight_layout(); plt.savefig(out, dpi=75)
