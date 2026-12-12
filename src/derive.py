"""Raw PBDB JSON -> the author-free derived tables the analysis reads (data/derived/). Usage: python src/derive.py [rawdir] [outdir]"""
import json, os, re, sys
import pandas as pd
RAW = sys.argv[1] if len(sys.argv) > 1 else "data/raw"
OUT = sys.argv[2] if len(sys.argv) > 2 else "data/derived"
os.makedirs(OUT, exist_ok=True)
L = lambda f: json.load(open(os.path.join(RAW, f)))["records"]
sub = {k: {r["oid"] for r in L(f"taxa_{k}_subtree.json")} for k in ("avialae", "aves", "silesauridae")}
t = pd.DataFrame(L("taxa_dinosauria_genus.json"))
def year(att):
    m = re.search(r"(1[789]\d\d|20\d\d)", str(att))
    return int(m.group(1)) if m else None
g = pd.DataFrame({"oid": t["oid"], "nam": t["nam"], "rnk": t["rnk"], "year": t["att"].map(year).astype("Int64"),
                  "tdf": t.get("tdf", pd.Series(index=t.index)).fillna(""), "flg": t.get("flg", pd.Series(index=t.index)).fillna("")})
for k, s in sub.items():
    g[f"in_{k}"] = g["oid"].isin(s)
g.to_csv(os.path.join(OUT, "taxa_genera.csv"), index=False)
o = pd.DataFrame(L("occs_dinosauria_genus.json"))
d = pd.DataFrame({"oid": o["oid"], "genus": o["gnl"].fillna(o["tna"].str.split().str[0]), "pby": o["pby"], "cid": o["cid"], "rid": o["rid"]})
d.to_csv(os.path.join(OUT, "occurrences.csv"), index=False)
print(len(g), len(d))
