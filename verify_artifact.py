"""Check release bytes, reconstruct Tables C1-C3, and reconcile Figure 3. No solver."""
import csv
import hashlib
import io
from collections import Counter
from fractions import Fraction
from tables import ROOT, read, tables


def check(ok, why):
    if not ok:
        raise ValueError(why)


def records(name):
    with (ROOT / "figure3" / name).open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    check(__debug__, "Run without -O: archived consistency checks require assertions.")
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf8").splitlines():
        expected, name = line.split("  ", 1)
        path = (ROOT / name).resolve()
        check(ROOT in path.parents, "Invalid manifest path")
        check(hashlib.sha256(path.read_bytes()).hexdigest() == expected, name)
    for key, rows in tables().items():
        buf = io.StringIO()
        csv.writer(buf, lineterminator="\n").writerows(rows)
        check(buf.getvalue().encode() == (ROOT / "tables" / (key + ".csv")).read_bytes(), key)

    a, b, c = (records(n) for n in ("A_masks.csv", "B_legal_tables.csv", "C_summary.csv"))
    observed = {r["seed"]: r for r in read("prespecified")}
    check(len(a) == len(observed) == 30 and {int(r["mask_id"]) for r in a} == set(observed), "mask IDs")
    bounds = read("tail_bounds")
    caps = [[Fraction(x) for x in side] for side in bounds["capacities"]]
    check(Fraction(bounds["global_slack"]) > 0 and len(caps) == 2 and all(len(v) == 2 for v in caps), "tail assumptions")
    cf = {(tuple(r["missing"]), r["side"]): r["preserved"] for r in read("counterfactual")}
    check([int(r["j"]) for r in b] == list(range(103)), "legal range")
    def counts(r):
        m = tuple(int(r["missing_"+s+"_brightness"]) for s in ("high","low"))
        check(r["count_table_id"] == "H%d-L%d" % m, "table ID")
        return m
    def flags(r):
        return tuple(int(r[s+"_preserved"]) for s in ("lower","upper"))
    for r in a:
        obs = observed[int(r["mask_id"])]
        ends = {e["side"]: e["decision"] == "preserved" for e in obs["ends"]}
        check(counts(r) == tuple(obs["missing"]) and flags(r) == (ends["lower"], ends["upper"]), "mask record")
    for r in b:
        j = int(r["j"]); m = counts(r)
        check(m == (102-j,j), "legal table")
        check(flags(r) == tuple(all(n <= cap for n,cap in zip(m,side)) for side in caps), "analytic classification")
        measured = all((m,s) in cf for s in ("lower","upper"))
        check(measured == (j < 3) == bool(int(r["cf_run"])), "boundary source")
        check(r["status_source"] == ("cf_server_and_analytic" if measured else "analytic_tail_capacity"), "status source")
        if measured:
            check(flags(r) == (cf[m,"lower"], cf[m,"upper"]), "boundary LP decision")
    by_name = {r["experiment"]: r for r in c}
    check(len(c) == len(by_name) == 2, "summary groups")
    for name, rows in (("vizwiz_prespecified_masks",a),("all_legal_tables",b)):
        totals = Counter(map(flags, rows)); summary = by_name[name]
        check(len(rows) == int(summary["denominator"]), "denominator")
        for pair, label in [((1,1),"both_preserved"),((0,1),"lower_excluded_upper_preserved"),
                            ((1,0),"lower_preserved_upper_excluded"),((0,0),"both_excluded")]:
            check(totals[pair] == int(summary[label]), label)
    print("OK: manifest, Tables C1-C3 and Figure 3 (30 masks; 103 legal tables; 3 counterfactual LP tables).")


if __name__ == "__main__":
    main()
