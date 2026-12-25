"""Recompute the numbers reported in the article from data/classification.csv.

Usage (from the repository root):  python3 scripts/analyze.py
Needs only the Python standard library. Writes one CSV per analysis to results/
and prints a summary. All percentages refer to the 72 primary studies.
"""
import csv
import os
import statistics as st
from collections import Counter
from itertools import combinations

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(ROOT, "data", "classification.csv"), encoding="utf-8")))
pubs = {r["id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "data", "primary_studies.csv"), encoding="utf-8"))}
N = len(rows)
assert N == 72, N
os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)


def pct(n, d=N):
    return round(100.0 * n / d, 1)


def write(name, header, body):
    with open(os.path.join(ROOT, "results", name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(body)


def freq(name, label, counter, order=None):
    keys = order or [k for k, _ in counter.most_common()]
    body = [[k, counter[k], pct(counter[k])] for k in keys]
    write(name, [label, "studies", "percent_of_72"], body)
    print(f"\n{label}")
    for k, n, p in body:
        print(f"  {k:<28}{n:>3}  {p:>5}%")


# Overview
freq("by_year.csv", "Year", Counter(r["year"] for r in rows), sorted({r["year"] for r in rows}))
freq("by_type.csv", "Publication type", Counter(pubs[r["id"]]["type"] for r in rows))
freq("by_publisher.csv", "Publisher", Counter(pubs[r["id"]]["publisher"] for r in rows))
period = lambda y: "2016-2019" if y <= 2019 else ("2020-2022" if y <= 2022 else "2023-2026")
freq("by_period.csv", "Period", Counter(period(int(r["year"])) for r in rows), ["2016-2019", "2020-2022", "2023-2026"])

# RQ1: principles and lifecycle phases
PR = [("coupling", "Coupling"), ("cohesion", "Cohesion"), ("granularity", "Granularity")]
PHS = [("design", "Design"), ("evolution", "Development and evolution"), ("operation", "Operation")]
freq("rq1_principles.csv", "Principle", Counter({n: sum(int(r[c]) for r in rows) for c, n in PR}), [n for _, n in PR])
freq("rq1_phases.csv", "Lifecycle phase", Counter({n: sum(int(r[c]) for r in rows) for c, n in PHS}), [n for _, n in PHS])
nprin = Counter(sum(int(r[c]) for c, _ in PR) for r in rows)
freq("rq1_number_of_principles.csv", "Principles per study", Counter({str(k): v for k, v in nprin.items()}), ["1", "2", "3"])
pair = Counter()
for (a, an), (b, bn) in combinations(PR, 2):
    pair[f"{an} and {bn}"] = sum(1 for r in rows if int(r[a]) and int(r[b]))
freq("rq1_principle_pairs.csv", "Principle pair (studies addressing both)", pair)
freq("rq1_principle_combinations.csv", "Exact combination of principles (C coupling, H cohesion, G granularity)",
     Counter(r["principles"] for r in rows), ["C", "H", "G", "CH", "CG", "HG", "CHG"])
write("rq1_phase_by_principle.csv", ["phase"] + [n for _, n in PR],
      [[pn] + [sum(1 for r in rows if int(r[p]) and int(r[c])) for c, _ in PR] for p, pn in PHS])

# RQ2: tactics and validation
TAC = ["DC", "SG", "RT", "ST"]
VAL = ["OS", "IN", "CE", "CO"]
has = lambda r, t: t in (r["tactic_primary"], r["tactic_secondary"])
freq("rq2_tactic_family.csv", "Tactic family (primary or secondary, as reported in the article)",
     Counter({t: sum(1 for r in rows if has(r, t)) for t in TAC}), TAC)
freq("rq2_tactic_primary.csv", "Tactic family (primary only)", Counter(r["tactic_primary"] for r in rows), TAC)
freq("rq2_validation.csv", "Validation setting", Counter(r["validation"] for r in rows), VAL)
write("rq2_tactic_by_validation.csv", ["tactic_family"] + VAL,
      [[t] + [sum(1 for r in rows if has(r, t) and r["validation"] == v) for v in VAL] for t in TAC])

# RQ3: engineering activities
freq("rq3_activity.csv", "Engineering activity", Counter(r["activity"] for r in rows), [f"A{i}" for i in range(1, 8)])

# RQ4: metric facets
fac = Counter(f for r in rows for f in r["metric_facets"].split(";") if f)
fac["(no quantitative metric)"] = sum(1 for r in rows if not r["metric_facets"])
freq("rq4_metric_facets.csv", "Metric facet", fac)

# Quality appraisal
freq("quality_tiers.csv", "Quality tier", Counter(r["tier"] for r in rows), ["High", "Medium", "Low"])
body = []
for c in ["qa1", "qa2", "qa3", "qa4", "qa5", "q"]:
    v = [float(r[c]) for r in rows]
    body.append([c.upper(), round(st.mean(v), 2), round(st.stdev(v), 2)])
write("quality_criteria.csv", ["criterion", "mean", "sample_sd"], body)
print("\nQuality criteria (mean, SD)")
for c, m, s in body:
    print(f"  {c:<5}{m:>6.2f}{s:>6.2f}")
print(f"\nResults written to results/ for {N} studies.")
