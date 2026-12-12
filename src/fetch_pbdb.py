"""Re-fetch the PBDB API snapshots used here and verify them against data/raw/SHA256SUMS.txt.
Usage: python src/fetch_pbdb.py [outdir]. PBDB keeps changing; a hash mismatch means PBDB has been edited
since 2026-12-12, not that anything is wrong with your download."""
import hashlib, os, sys, urllib.request
B = "https://paleobiodb.org/data1.2"
Q = {
    "taxa_dinosauria_genus.json": "/taxa/list.json?base_name=Dinosauria&rank=genus&taxon_status=all&show=attr,class,parent,crmod,app",
    "taxa_avialae_subtree.json": "/taxa/list.json?base_name=Avialae&taxon_status=all",
    "taxa_aves_subtree.json": "/taxa/list.json?base_name=Aves&taxon_status=all",
    "taxa_silesauridae_subtree.json": "/taxa/list.json?base_name=Silesauridae&taxon_status=all",
    "occs_dinosauria_genus.json": "/occs/list.json?base_name=Dinosauria&taxon_reso=genus&show=refattr,class,crmod",
}
out = sys.argv[1] if len(sys.argv) > 1 else "data/raw"
os.makedirs(out, exist_ok=True)
sums = {}
here = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "SHA256SUMS.txt")
for line in open(here):
    h, f = line.split()
    sums[f] = h
ok = True
for f, q in Q.items():
    req = urllib.request.Request(B + q, headers={"User-Agent": "open-science-dino-forecast"})
    data = urllib.request.urlopen(req, timeout=300).read()
    open(os.path.join(out, f), "wb").write(data)
    h = hashlib.sha256(data).hexdigest()
    match = h == sums.get(f)
    ok &= match
    print(f"{f}: {'matches the 2026-12-12 snapshot' if match else 'DIFFERS from the 2026-12-12 snapshot (PBDB edited since)'}")
sys.exit(0 if ok else 3)
