"""Print supplemental tables as CSV to stdout. No solver, network or external packages."""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / "data" / (name + ".json")).read_text(encoding="utf-8"))


def tables():
    timings = read("timing")
    g = defaultdict(lambda: defaultdict(dict))
    for r in timings:
        cell = g[r["fixture"], r["Q"], r["seed"]][r["method"]]
        assert r["rep"] not in cell and r["total_ns"] > 0
        cell[r["rep"]] = r["total_ns"]
    assert len(timings) == 320
    c1 = [["fixture","queries","seed","baseline","network_ms","baseline_ms","median_ratio","min_ratio","max_ratio"]]
    for n in ("two4","inner3","inner9"):
        for q in (1,16):
            for seed in (20261210,20261211):
                groups = g[n,q,seed]
                assert set(groups) == {"face","lp","warm_lp","warm_face","network"} | ({"closed"} if n=="two4" else set())
                assert all(set(v)==set(range(5)) for v in groups.values())
                best = min((k for k in groups if k!="network"),key=lambda k:median(groups[k].values()))
                pairs = [groups[best][i]/groups["network"][i] for i in range(5)]
                c1.append([n,q,seed,best,median(groups["network"].values())/1e6,median(groups[best].values())/1e6,
                           median(pairs),min(pairs),max(pairs)])
    field = read("prespecified")
    counts = Counter(tuple(r["missing"]) for r in field)
    assert len({r["seed"] for r in field})==len(field)==30 and len(counts)==14
    assert all(sum(m)==102 for m in counts)
    assert all({e["side"] for e in r["ends"]}=={"lower","upper"} and len(r["ends"])==2 and
               all(e["decision"]=="preserved" and e["cm"]==e["cj"] for e in r["ends"]) for r in field)
    c2 = [["high_missing","low_missing","masks"]]+[[*m,n] for m,n in sorted(counts.items())]
    cf=read("counterfactual")
    ix={(tuple(r["missing"]),r["side"]):r for r in cf}
    assert len(ix)==len(cf)==6
    c3=[["high_missing","low_missing","cj_lower","cj_upper","lower_shift","upper_shift"]]
    for j in range(3):
        m=(102-j,j)
        l,u=ix[m,"lower"],ix[m,"upper"]
        assert not l["preserved"] and u["preserved"] and l["cm"]<l["cj"] and u["cm"]==u["cj"]
        c3.append([*m,l["cj"],u["cj"],l["cj"]-l["cm"],u["cm"]-u["cj"]])
    return {"C1":c1,"C2":c2,"C3":c3}


if __name__=="__main__":
    if not __debug__: raise SystemExit("Run without -O.")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table",choices=["C1","C2","C3"])
    args=parser.parse_args()
    csv.writer(sys.stdout,lineterminator="\n").writerows(tables()[args.table])
