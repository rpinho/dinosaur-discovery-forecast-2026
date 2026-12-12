"""Richness estimators as frozen in FREEZE.txt: ACE, ACE-1 ("WD", Wang & Dodson 2006), Chao1."""
import numpy as np

K_RARE = 10


def _freq(a):
    a = np.asarray(a, dtype=int)
    a = a[a > 0]
    return a, {i: int((a == i).sum()) for i in range(1, K_RARE + 1)}


def ace_parts(a, k=K_RARE):
    a, f = _freq(a)
    rare = a[a <= k]
    s_rare, s_abund = len(rare), int((a > k).sum())
    n_rare = int(rare.sum())
    f1 = f[1]
    if n_rare == 0:
        return None
    C = 1 - f1 / n_rare
    if C <= 0:
        return None
    sii = sum(i * (i - 1) * f[i] for i in range(1, k + 1))
    g2 = max((s_rare / C) * sii / (n_rare * (n_rare - 1)) - 1, 0.0) if n_rare > 1 else 0.0
    return dict(s_rare=s_rare, s_abund=s_abund, n_rare=n_rare, f1=f1, C=C, sii=sii, g2=g2)


def ace(a, k=K_RARE):
    p = ace_parts(a, k)
    if p is None:
        return float("nan")
    return p["s_abund"] + p["s_rare"] / p["C"] + p["f1"] / p["C"] * p["g2"]


def ace1(a, k=K_RARE, form="chaolee"):
    """ACE-1: ACE with the bias-corrected CV of Chao & Lee (1992), as in R package SPECIES::ChaoLee1992 (D5).
    form="estimates": the EstimateS user-guide form, 1 + (1-C) sum / (n_rare - C), kept as a sensitivity."""
    p = ace_parts(a, k)
    if p is None:
        return float("nan")
    n, C = p["n_rare"], p["C"]
    if form == "chaolee":
        g2t = max(p["g2"] * (1 + (1 - C) * p["sii"] / ((n - 1) * C)), 0.0)
    else:
        g2t = max(p["g2"] * (1 + (1 - C) * p["sii"] / (n - C)), 0.0)
    return p["s_abund"] + p["s_rare"] / C + p["f1"] / C * g2t


def chao1(a):
    a, f = _freq(a)
    f1, f2 = f[1], f[2]
    return len(a) + f1 * (f1 - 1) / (2 * (f2 + 1))


def chao1_ci(a):
    """Chao (1987) log-normal 95% CI, bias-corrected variance."""
    a, f = _freq(a)
    s, f1, f2 = len(a), f[1], f[2]
    est = chao1(a)
    f0 = est - s
    var = (f1 * (f1 - 1) / (2 * (f2 + 1)) + f1 * (2 * f1 - 1) ** 2 / (4 * (f2 + 1) ** 2)
           + f1 ** 2 * f2 * (f1 - 1) ** 2 / (4 * (f2 + 1) ** 4))
    if f0 <= 0 or var <= 0:
        return est, s, est
    R = np.exp(1.96 * np.sqrt(np.log(1 + var / f0 ** 2)))
    return est, s + f0 / R, s + f0 * R


def bootstrap(a, B=200, seed=20061212):
    """Chao et al. (2014, iNEXT) bootstrap of the assemblage. Returns dict of (lo, hi) per estimator."""
    a, f = _freq(a)
    n = int(a.sum())
    f1, f2 = f[1], f[2]
    s = len(a)
    if f2 > 0:
        Chat = 1 - f1 / n * ((n - 1) * f1 / ((n - 1) * f1 + 2 * f2))
    else:
        Chat = 1 - f1 / n * ((n - 1) * (f1 - 1) / ((n - 1) * (f1 - 1) + 2))
    f0 = int(np.ceil(chao1(a) - s))
    pd = a / n
    lam = (1 - Chat) / np.sum(pd * (1 - pd) ** n) if f0 > 0 else 0.0
    p = pd * (1 - lam * (1 - pd) ** n)
    if f0 > 0:
        p = np.concatenate([p, np.full(f0, (1 - Chat) / f0)])
    p = np.clip(p, 0, None)
    p = p / p.sum()
    rng = np.random.default_rng(seed)
    out = {"WD": [], "ACE": [], "Chao1": []}
    for _ in range(B):
        x = rng.multinomial(n, p)
        x = x[x > 0]
        out["WD"].append(ace1(x))
        out["ACE"].append(ace(x))
        out["Chao1"].append(chao1(x))
    # D3: report both the percentile interval and the iNEXT-style est +- 1.96 SE interval (primary).
    return {k: dict(pct=(float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))),
                    se=float(np.nanstd(v, ddof=1))) for k, v in out.items()}
