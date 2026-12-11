"""Recompute VizWiz decisions from published aggregates; never read target labels."""
import json
import sys
from pathlib import Path
from tables import ROOT, read

sys.path.insert(0,str(ROOT/"benchmark"))
from field_core import method


def main():
    if not __debug__: raise RuntimeError("Run without -O.")
    cal=read("calibration")
    observed=read("prespecified")
    cf=read("counterfactual")
    tables=[tuple(r["missing"]) for r in observed+cf]
    decisions,_=method({"hist":cal["hist"],"layers":cal["layers"]},
                       tuple(cal["sizes"]),cal["k"],dict(enumerate(tables)))
    for r in observed:
        for i,e in enumerate(r["ends"]):
            assert e["side"]==("lower","upper")[i]
            same,base=decisions[tuple(r["missing"])][i]
            assert same==(e["decision"]=="preserved") and abs(base-e["cm"])<1e-8
    for r in cf:
        same,base=decisions[tuple(r["missing"])][("lower","upper").index(r["side"])]
        assert same==r["preserved"] and abs(base-r["cm"])<1e-8
    print("Matched 60 prespecified and 6 counterfactual endpoint decisions; "
          "repeated count tables were solved once. New CJ values are not computed by this check.")


if __name__=="__main__":
    main()
