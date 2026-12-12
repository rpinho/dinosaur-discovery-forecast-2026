"""C0 synthetic code check (FREEZE.txt), extended after referee R1 to ACE-1, sigma 0 and a worked example with gamma^2 > 0."""
import json, sys, numpy as np
sys.path.insert(0, 'src')
from estimators import ace, ace1, chao1, ace_parts
out = {}
# worked example with gamma^2 > 0, checked by hand:
# S_rare 10, n_rare 17, C = 11/17, sum i(i-1)f_i = 22, g2 = (10/C)*22/(17*16) - 1 = 0.25,
# ACE = 1 + 10/C + (6/C)*0.25 = 18.7727; ACE-1 g2t = 0.25*(1 + (6/17)*22/(16*11/17)) = 0.4375, ACE-1 = 20.5114
x = np.array([1] * 6 + [2] * 2 + [3, 4, 20])
out["worked_example"] = dict(g2=ace_parts(x)["g2"], ACE=ace(x), ACE1=ace1(x), Chao1=chao1(x),
                             PASS=bool(abs(ace(x) - 18.7727) < 1e-3 and abs(ace1(x) - 20.5114) < 1e-3 and chao1(x) == 16.0))
rng = np.random.default_rng(1)
S = 2000
for sig in (0.0, 1.5, 2.5):
    for n in (3000, 15000):
        r = {"WD": [], "ACE": [], "Chao1": [], "Sobs": []}
        for _ in range(50):
            w = rng.lognormal(0, sig, S); p = w / w.sum()
            xx = rng.multinomial(n, p); xx = xx[xx > 0]
            r["WD"].append(ace1(xx)); r["ACE"].append(ace(xx)); r["Chao1"].append(chao1(xx)); r["Sobs"].append(len(xx))
        out[f"sigma{sig}_n{n}"] = {k: float(np.median(v)) for k, v in r.items()}
out["PASS_frozen_bar"] = all(abs(out[f"sigma{s}_n15000"][e] / S - 1) <= 0.2 for s in (1.5, 2.5) for e in ("Chao1", "ACE"))
json.dump(out, open('results/control_c0.json', 'w'), indent=1); print(json.dumps(out, indent=1))
