import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


def load(fn):
    d = np.fromfile(fn, dtype=[('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')], offset=84)
    return d['v'], d['n']


def draw(ax, fn, elev, azim, color=(0.95, 0.6, 0.2)):
    v, n = load(fn)
    light = np.array([0.4, -0.5, 0.8]); light /= np.linalg.norm(light)
    sh = np.clip(n @ light, 0, 1) * 0.7 + 0.3
    cols = np.array(color)[None, :] * sh[:, None]
    pc = Poly3DCollection(v, facecolors=cols, edgecolors='none')
    ax.add_collection3d(pc)
    lo, hi = v.reshape(-1, 3).min(0), v.reshape(-1, 3).max(0)
    c = (lo + hi) / 2; r = (hi - lo).max() / 2
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
    ax.view_init(elev, azim); ax.set_box_aspect((1, 1, 1))
    ax.set_xlabel('x'); ax.set_ylabel('y'); ax.set_zlabel('z')


if __name__ == '__main__':
    fn, out = sys.argv[1], sys.argv[2]
    views = [(25, -60), (25, 120), (-30, -60), (90, -90)]
    fig = plt.figure(figsize=(12, 10))
    for i, (e, a) in enumerate(views):
        ax = fig.add_subplot(2, 2, i + 1, projection='3d'); draw(ax, fn, e, a)
        ax.set_title(f'elev {e} azim {a}')
    plt.tight_layout(); plt.savefig(out, dpi=80)
