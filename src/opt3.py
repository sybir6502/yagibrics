import numpy as np, json, sys
from scipy.optimize import minimize
import opt
opt.BOOM_START = float(sys.argv[1]); opt.BOOM_END = 0.985
from opt import unpack, evaluate
N = int(sys.argv[2]); opt.N = N
F = [431e6, 435e6, 439e6]
d = json.load(open('design2.json'))
x, L = np.array(d['x']), np.array(d['L'])
if N == 5:   # usuń D3
    x = np.delete(x, 4); L = np.delete(L, 4)
x = opt.BOOM_START + (x - x[0]) * min(1, (0.975 - opt.BOOM_START) / (x[-1] - x[0]))
p0 = np.concatenate([L, np.diff(x)])
def cost(p):
    x, L = unpack(p); pen = 0
    if x[-1] > opt.BOOM_END: pen += (x[-1]-opt.BOOM_END)*1000
    if L.sum() > 1.86: pen += (L.sum()-1.86)*500
    if np.any(np.diff(x) < 0.05): pen += 10
    r = evaluate(p, seg=0.012, freqs=F)
    g = min(o[2] for o in r); fb = min(o[3] for o in r)
    pen += max(0, 20-fb)*0.3
    for o in r:
        pen += max(0, 24-o[1].real)*0.08 + max(0, abs(o[1].imag)-10)*0.03
    return -g + pen
res = minimize(cost, p0, method='Nelder-Mead', options=dict(maxiter=900, xatol=1e-4, fatol=1e-4, adaptive=True))
x, L = unpack(res.x)
json.dump(dict(x=list(x), L=list(L)), open(f'design3_{N}.json','w'), indent=1)
for o in evaluate(res.x, seg=0.010, freqs=[430e6,432e6,435e6,438e6,440e6]):
    print(f"{o[0]/1e6:.0f} MHz Z={o[1]:.1f} G={o[2]:.2f} F/B={o[3]:.1f}")
for xi, Li in zip(x, L): print(f"x={xi*1000:.1f} L={Li*1000:.1f}")
print('suma', L.sum())
