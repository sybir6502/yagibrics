import numpy as np, json
from scipy.optimize import minimize
import opt_2m
from opt_2m import make, evaluate
unpack, bounds, cost0, feed = make('3el')
def cost(p):
    x, L = unpack(p)
    return cost0(p) + max(0, L.max() - 0.998) * 300
d = json.load(open('opt_2m_3el.json'))
x, L = np.array(d['x']), np.array(d['L'])
p0 = list(np.minimum(L, 0.995)) + list(np.diff(x))
res = minimize(cost, p0, method='Nelder-Mead', options=dict(maxiter=500, xatol=1e-4, fatol=1e-4))
x, L = unpack(res.x)
json.dump(dict(x=list(x), L=list(L), feed=feed), open('opt_2m_3el.json', 'w'), indent=1)
for o in evaluate(x, L, 0.015, [144e6, 144.5e6, 145e6, 145.5e6, 146e6], feed):
    print(f"{o[0]/1e6:.1f} MHz Z={o[1]:.1f} G={o[2]:.2f} dBi F/B={o[3]:.1f}")
for xi, Li in zip(x, L): print(f"x={xi*1000:.1f} L={Li*1000:.1f}")
