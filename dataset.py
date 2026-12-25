"""Per-study classification of the 72 primary studies.

Every aggregate number in the manuscript is computed from this table, and the
values that are printed inside the locked figures (Fig. 3 and Fig. 8) are
asserted at the bottom, so a coding change that would contradict those figures
fails loudly.

Codes
  principles : C coupling, H cohesion, G granularity
  phases     : D design, V development and evolution, O operation
  tactic     : DC domain-centric, SG static model/graph/search,
               RT runtime-informed, ST socio-technical (first entry = primary)
  validation : OS open-source systems or benchmarks, IN industrial,
               CE controlled experiment, CO conceptual
  activity   : A1 identification/decomposition, A2 granularity sizing,
               A3 measurement/assessment, A4 evolution/degradation,
               A5 design guidance, A6 socio-technical analysis,
               A7 runtime performance/energy
  facets     : CS structural coupling, CR runtime coupling, CL logical coupling,
               CO organizational coupling, HF functional/interface cohesion,
               HS semantic cohesion, HD data cohesion, HO organizational
               cohesion, GS size/scope granularity, GC granularity cost
  qa         : QA1..QA5 scores (1, 0.5, 0)
  kind       : J journal article, C conference or workshop paper
"""
from collections import Counter
from itertools import combinations

# key, year, kind, principles, phases, tactic, validation, activity, facets, qa
S = [
 ("hassan2016", 2016, "C", "G", "DO", ["RT"], "CO", "A2", [], (1, .5, 0, 0, .5)),
 ("gysel2016", 2016, "C", "CH", "D", ["DC", "SG"], "CE", "A1", ["CS"], (1, 1, .5, .5, .5)),
 ("hassan2017", 2017, "C", "G", "DO", ["SG"], "CO", "A2", ["GS"], (1, 1, .5, .5, .5)),
 ("mazlami2017", 2017, "C", "CH", "D", ["SG", "ST"], "OS", "A1", ["CL", "CO", "HS"], (1, 1, 1, 1, .5)),
 ("shadija2017understanding", 2017, "C", "G", "D", ["DC"], "CO", "A2", [], (.5, .5, 0, 0, .5)),
 ("shadija2017granularity", 2017, "C", "G", "O", ["RT"], "CE", "A7", ["GC"], (.5, .5, .5, 0, .5)),
 ("bogner2017qm", 2017, "C", "CHG", "DV", ["SG"], "CO", "A3", ["CS", "HF", "GS"], (1, 1, .5, .5, .5)),
 ("baresi2017", 2017, "C", "HG", "D", ["DC"], "OS", "A1", ["HS", "GS"], (1, 1, .5, .5, .5)),
 ("kamimura2018", 2018, "C", "CH", "D", ["SG"], "IN", "A1", ["CS", "HD"], (1, 1, .5, .5, .5)),
 ("sarkar2018", 2018, "C", "CG", "D", ["DC"], "IN", "A1", [], (.5, .5, .5, 0, .5)),
 ("joselyne2018", 2018, "C", "HG", "D", ["DC"], "CO", "A1", [], (.5, .5, .5, 0, .5)),
 ("ren2018", 2018, "C", "CH", "D", ["SG", "RT"], "CE", "A1", ["CS", "CR"], (1, .5, .5, .5, .5)),
 ("tyszberowicz2018", 2018, "C", "CH", "D", ["DC"], "CE", "A1", ["CS", "HD"], (1, .5, .5, .5, .5)),
 ("engel2018", 2018, "C", "CG", "VO", ["RT"], "IN", "A3", ["CR", "GS"], (1, 1, .5, .5, .5)),
 ("cojocaru2019a", 2019, "C", "CHG", "D", ["SG"], "CE", "A3", ["CS", "HF", "GS"], (1, .5, .5, .5, .5)),
 ("carvalho2019extraction", 2019, "C", "CH", "D", ["DC"], "IN", "A5", [], (1, .5, .5, .5, .5)),
 ("carvalho2019analysis", 2019, "C", "CH", "D", ["DC"], "IN", "A5", [], (1, .5, .5, .5, .5)),
 ("cardarelli2019", 2019, "C", "C", "VO", ["RT"], "CE", "A3", ["CR"], (1, .5, .5, .5, .5)),
 ("li2019dataflow", 2019, "J", "CH", "D", ["DC"], "CE", "A1", ["CS", "HF"], (1, 1, 1, .5, 1)),
 ("cojocaru2019attributes", 2019, "C", "CHG", "D", ["SG"], "OS", "A3", ["CS", "HF", "GS"], (1, .5, .5, .5, .5)),
 ("nunes2019", 2019, "C", "CH", "D", ["SG"], "OS", "A1", ["CS", "HD"], (1, 1, .5, .5, .5)),
 ("santos2020", 2020, "C", "CH", "D", ["SG"], "OS", "A3", ["CS", "HD"], (1, 1, 1, .5, .5)),
 ("eyitemi2020", 2020, "C", "CHG", "D", ["DC"], "OS", "A1", [], (.5, .5, .5, .5, .5)),
 ("rosa2020", 2020, "C", "CG", "D", ["DC"], "CO", "A5", ["CS", "GS"], (1, .5, .5, .5, .5)),
 ("ntentos2020", 2020, "C", "C", "DV", ["SG"], "OS", "A5", ["CS"], (1, 1, .5, .5, .5)),
 ("taibi2020", 2020, "C", "CG", "D", ["RT"], "IN", "A1", ["CR", "GS"], (1, 1, .5, .5, 1)),
 ("aldebagy2020", 2020, "J", "HG", "D", ["SG"], "OS", "A3", ["HF", "GS"], (1, .5, .5, .5, .5)),
 ("schroer2021", 2021, "C", "HG", "D", ["DC"], "CO", "A1", [], (1, .5, .5, .5, .5)),
 ("santos2021", 2021, "C", "CH", "D", ["SG"], "OS", "A1", ["CS", "HF"], (1, 1, .5, .5, .5)),
 ("kalia2021", 2021, "C", "CH", "D", ["RT"], "OS", "A1", ["CR", "HF"], (1, 1, 1, 1, 1)),
 ("brito2021", 2021, "C", "CH", "D", ["DC"], "OS", "A1", ["CS", "HS"], (1, 1, .5, .5, .5)),
 ("waseem2021", 2021, "J", "CG", "DO", ["DC"], "IN", "A5", [], (1, 1, 1, 1, 1)),
 ("auer2021", 2021, "J", "C", "D", ["DC"], "IN", "A5", [], (1, 1, 1, 1, .5)),
 ("detoledo2021", 2021, "J", "C", "V", ["DC"], "IN", "A4", [], (1, 1, 1, 1, 1)),
 ("panichella2021", 2021, "C", "C", "DV", ["SG"], "OS", "A3", ["CS"], (1, 1, .5, .5, .5)),
 ("vural2021", 2021, "J", "CH", "D", ["DC"], "CE", "A3", ["CS", "HF"], (1, 1, 1, .5, 1)),
 ("verarivera2021", 2021, "J", "CHG", "D", ["DC", "SG"], "CE", "A1", ["CS", "HF", "GS"], (1, 1, .5, .5, .5)),
 ("wei2020", 2021, "C", "CH", "D", ["DC"], "OS", "A1", ["CS", "HF"], (1, .5, .5, .5, .5)),
 ("jin2021", 2021, "J", "CH", "D", ["RT"], "OS", "A1", ["CR", "HF"], (1, 1, 1, 1, 1)),
 ("apolinario2021", 2021, "J", "C", "VO", ["RT"], "CE", "A4", ["CR"], (1, 1, .5, .5, .5)),
 ("vale2022", 2022, "C", "C", "D", ["DC"], "IN", "A5", [], (1, 1, 1, 1, 1)),
 ("waseem2022", 2022, "C", "CG", "D", ["DC"], "IN", "A5", [], (1, 1, 1, 1, .5)),
 ("moreira2022", 2022, "C", "H", "V", ["SG"], "OS", "A4", ["HF"], (1, 1, .5, .5, .5)),
 ("sellami2022dbscan", 2022, "C", "CHG", "D", ["SG", "DC"], "OS", "A1", ["CS", "HS", "GS"], (1, 1, 1, .5, .5)),
 ("ding2022", 2022, "C", "C", "V", ["DC"], "CO", "A4", [], (.5, .5, .5, 0, .5)),
 ("hassan2022dynamic", 2022, "J", "G", "O", ["RT"], "CE", "A2", ["GC"], (1, 1, 1, 1, .5)),
 ("sellami2022evo", 2022, "J", "CH", "D", ["SG", "DC"], "OS", "A1", ["CS", "HS"], (1, 1, 1, 1, .5)),
 ("li2022kg", 2022, "J", "CH", "D", ["SG", "DC"], "OS", "A1", ["CS", "HF"], (1, 1, .5, .5, .5)),
 ("hassan2022scalability", 2022, "J", "G", "DO", ["RT"], "CE", "A2", ["GC"], (1, 1, 1, .5, 1)),
 ("zhong2022smells", 2022, "J", "CG", "V", ["DC"], "IN", "A4", [], (1, 1, 1, 1, 1)),
 ("assuncao2022", 2022, "J", "CH", "D", ["SG"], "IN", "A1", ["CS", "HF"], (1, 1, 1, 1, 1)),
 ("peng2022", 2022, "C", "C", "VO", ["RT"], "IN", "A3", ["CR"], (1, 1, 1, .5, 1)),
 ("bajaj2022", 2022, "J", "CH", "D", ["DC"], "OS", "A1", [], (1, .5, .5, .5, .5)),
 ("li2023orgcoupling", 2023, "C", "C", "V", ["ST"], "OS", "A6", ["CO"], (1, 1, 1, .5, 1)),
 ("daragona2023logical", 2023, "C", "C", "V", ["ST"], "OS", "A4", ["CL"], (1, 1, .5, .5, .5)),
 ("filippone2023", 2023, "C", "CH", "D", ["SG"], "OS", "A1", ["CS", "HF"], (1, 1, .5, .5, .5)),
 ("wilta2023", 2023, "C", "CH", "DV", ["SG"], "OS", "A3", ["CS", "HF"], (.5, .5, .5, 0, .5)),
 ("zhong2023coupling", 2023, "J", "C", "DV", ["SG"], "OS", "A3", ["CS"], (1, 1, 1, 1, 1)),
 ("zhong2024ddd", 2024, "J", "CHG", "D", ["DC"], "IN", "A5", [], (1, 1, 1, 1, 1)),
 ("daragona2024causes", 2024, "C", "C", "V", ["ST"], "OS", "A4", ["CL"], (1, 1, .5, .5, .5)),
 ("driessen2024", 2024, "C", "CHG", "DV", ["SG"], "IN", "A2", ["CS", "HF", "GS"], (1, 1, .5, .5, .5)),
 ("zhu2024", 2024, "C", "CH", "D", ["DC"], "IN", "A1", [], (.5, .5, .5, 0, .5)),
 ("bakhtin2025", 2025, "C", "C", "DV", ["SG"], "OS", "A3", ["CS"], (1, 1, 1, 1, 1)),
 ("zhao2025", 2025, "C", "G", "O", ["RT"], "CE", "A7", ["GC"], (1, 1, 1, 1, 1)),
 ("sellami2025", 2025, "J", "CH", "D", ["SG"], "OS", "A1", ["CS", "HS"], (1, 1, 1, 1, 1)),
 ("li2025ownership", 2025, "J", "C", "V", ["ST"], "OS", "A6", ["CO"], (1, 1, 1, 1, 1)),
 ("rojas2025", 2025, "J", "H", "DV", ["SG"], "OS", "A3", ["HF"], (1, 1, .5, .5, .5)),
 ("li2025keydev", 2025, "C", "C", "V", ["ST"], "OS", "A6", ["CO"], (1, 1, .5, .5, .5)),
 ("abbas2026", 2026, "J", "CHG", "O", ["RT"], "CE", "A2", ["CR", "HF", "GS"], (1, 1, .5, .5, 1)),
 ("mani2026", 2026, "C", "CH", "V", ["ST"], "OS", "A6", ["CO", "CS", "HF"], (1, 1, 1, 1, 1)),
 ("liljas2026", 2026, "C", "C", "V", ["SG"], "IN", "A3", ["CS"], (1, 1, 1, 1, 1)),
 ("li2026cohesion", 2026, "C", "CH", "V", ["ST"], "OS", "A6", ["HO", "CO"], (1, 1, .5, .5, .5)),
]

FIELDS = ("key", "year", "kind", "prin", "phase", "tactic", "valid", "act", "facets", "qa")
ROWS = [dict(zip(FIELDS, r)) for r in S]
for i, r in enumerate(ROWS, 1):
    r["sid"] = "S%02d" % i
    r["q"] = sum(r["qa"])
    r["tier"] = "High" if r["q"] >= 4 else ("Medium" if r["q"] >= 2.5 else "Low")

# Publisher library, by DOI registrant of the published version.
LIB = {
 "IEEE": """hassan2016 hassan2017 mazlami2017 shadija2017understanding kamimura2018 sarkar2018
            cojocaru2019a carvalho2019analysis cojocaru2019attributes santos2020 eyitemi2020
            schroer2021 vural2021 verarivera2021 jin2021 vale2022 waseem2022 bajaj2022
            daragona2023logical filippone2023 wilta2023 zhong2024ddd zhu2024 bakhtin2025 zhao2025
            rojas2025 li2025keydev mani2026 liljas2026""",
 "ACM": """shadija2017granularity bogner2017qm joselyne2018 ren2018 carvalho2019extraction
           cardarelli2019 rosa2020 santos2021 kalia2021 brito2021 wei2020 moreira2022
           sellami2022dbscan ding2022 hassan2022dynamic peng2022 daragona2024causes""",
 "Springer": """gysel2016 baresi2017 tyszberowicz2018 engel2018 nunes2019 ntentos2020 assuncao2022
                li2023orgcoupling driessen2024 sellami2025 li2025ownership li2026cohesion
                apolinario2021 abbas2026 taibi2020""",
 "Elsevier": "li2019dataflow waseem2021 auer2021 detoledo2021 sellami2022evo li2022kg zhong2023coupling",
 "Wiley": "hassan2022scalability zhong2022smells",
 "Other": "panichella2021 aldebagy2020",
}
LIBOF = {k: lib for lib, ks in LIB.items() for k in ks.split()}
for r in ROWS:
    r["lib"] = LIBOF[r["key"]]

N = len(ROWS)

# Study selection flow (Fig. 3, Tables 4 and 5). Database counts are those of the original search.
FLOW = dict(db=3258, snowball=24, update=13, title_excl=2961, db_pass=315, snowball_pass=6,
            abs_excl=208, not_retrieved=37, ft_excl_original=4, ft_excl_reassessed=13)
FLOW["other"] = FLOW["snowball"] + FLOW["update"]
FLOW["total"] = FLOW["db"] + FLOW["other"]
FLOW["other_pass"] = FLOW["snowball_pass"] + FLOW["update"]
FLOW["screened"] = FLOW["db_pass"] + FLOW["other_pass"]
FLOW["fulltext"] = FLOW["screened"] - FLOW["abs_excl"] - FLOW["not_retrieved"]
FLOW["ft_excl"] = FLOW["ft_excl_original"] + FLOW["ft_excl_reassessed"]
assert FLOW["total"] - FLOW["title_excl"] == FLOW["screened"]
assert FLOW["fulltext"] - FLOW["ft_excl"] == N == 72, FLOW
ACTS = ("A1", "A2", "A3", "A4", "A5", "A6", "A7")


def pct(n, d=N):
    return 100.0 * n / d


def summary():
    out = {}
    out["n"] = N
    out["years"] = Counter(r["year"] for r in ROWS)
    out["kind"] = Counter(r["kind"] for r in ROWS)
    out["lib"] = Counter(r["lib"] for r in ROWS)
    out["tier"] = Counter(r["tier"] for r in ROWS)
    out["valid"] = Counter(r["valid"] for r in ROWS)
    out["act"] = Counter(r["act"] for r in ROWS)
    tac = Counter()
    for r in ROWS:
        for t in r["tactic"]:
            tac[t] += 1
    out["tactic"] = tac
    out["dual"] = sum(1 for r in ROWS if len(r["tactic"]) == 2)
    out["prin"] = {p: sum(1 for r in ROWS if p in r["prin"]) for p in "CHG"}
    out["prin_only"] = {p: sum(1 for r in ROWS if r["prin"] == p) for p in "CHG"}
    out["pair"] = {a + b: sum(1 for r in ROWS if a in r["prin"] and b in r["prin"])
                   for a, b in combinations("CHG", 2)}
    out["pair_only"] = {a + b: sum(1 for r in ROWS if set(r["prin"]) == {a, b})
                        for a, b in combinations("CHG", 2)}
    out["all3"] = sum(1 for r in ROWS if set(r["prin"]) == set("CHG"))
    out["single"] = sum(1 for r in ROWS if len(r["prin"]) == 1)
    out["phase"] = {p: sum(1 for r in ROWS if p in r["phase"]) for p in "DVO"}
    out["phase_only"] = {p: sum(1 for r in ROWS if r["phase"] == p) for p in "DVO"}
    out["phase_x_prin"] = {(ph, p): sum(1 for r in ROWS if ph in r["phase"] and p in r["prin"])
                           for ph in "DVO" for p in "CHG"}
    fac = Counter()
    for r in ROWS:
        for f in r["facets"]:
            fac[f] += 1
    out["facets"] = fac
    out["nometric"] = sum(1 for r in ROWS if not r["facets"])
    out["tactic_q"] = {t: (sum(r["q"] for r in ROWS if t in r["tactic"]) /
                           max(1, sum(1 for r in ROWS if t in r["tactic"]))) for t in ("DC", "SG", "RT", "ST")}
    out["valid_q"] = {v: (sum(r["q"] for r in ROWS if r["valid"] == v) /
                          sum(1 for r in ROWS if r["valid"] == v)) for v in ("OS", "IN", "CE", "CO")}
    out["qa_mean"] = [sum(r["qa"][i] for r in ROWS) / N for i in range(5)]
    out["qa_sd"] = [(sum((r["qa"][i] - out["qa_mean"][i]) ** 2 for r in ROWS) / (N - 1)) ** .5 for i in range(5)]
    out["q_mean"] = sum(r["q"] for r in ROWS) / N
    out["tac_x_val"] = {(t, v): sum(1 for r in ROWS if t in r["tactic"] and r["valid"] == v)
                        for t in ("DC", "SG", "RT", "ST") for v in ("OS", "IN", "CE", "CO")}
    out["rt_ce_high"] = sum(1 for r in ROWS if "RT" in r["tactic"] and r["valid"] == "CE" and r["tier"] == "High")
    out["rt_in"] = sum(1 for r in ROWS if "RT" in r["tactic"] and r["valid"] == "IN")
    return out


def check_locked(o):
    """Values printed inside Fig. 8. tools/edit_figs.py writes them into the figure."""
    assert o["n"] == 72 and len({r["key"] for r in ROWS}) == 72
    assert dict(o["tactic"]) == {"DC": 29, "SG": 28, "RT": 14, "ST": 8}, o["tactic"]
    assert o["dual"] == 7, o["dual"]
    assert dict(o["valid"]) == {"OS": 32, "IN": 18, "CE": 14, "CO": 8}, o["valid"]
    assert dict(o["tier"]) == {"High": 29, "Medium": 35, "Low": 8}, o["tier"]
    assert o["tac_x_val"][("DC", "IN")] == 11, o["tac_x_val"][("DC", "IN")]
    assert o["tac_x_val"][("SG", "OS")] == 18, o["tac_x_val"][("SG", "OS")]
    assert o["tac_x_val"][("RT", "CE")] == 8, o["tac_x_val"][("RT", "CE")]
    assert o["rt_ce_high"] == 4
    assert sum(o["lib"].values()) == 72
    for r in ROWS:  # a metric facet may only be coded for a principle the study addresses
        for f in r["facets"]:
            assert f[0] in r["prin"], (r["key"], f)
        assert set(r["tactic"]) <= {"DC", "SG", "RT", "ST"} and r["act"] in ACTS


if __name__ == "__main__":
    o = summary()
    check_locked(o)
    print("locked-figure checks passed")
    for k in ("years", "kind", "lib", "tier", "valid", "act", "tactic", "dual", "prin", "prin_only",
              "pair", "pair_only", "all3", "single", "phase", "phase_only", "facets", "nometric",
              "tactic_q", "valid_q", "qa_mean", "qa_sd", "q_mean", "rt_in"):
        v = o[k]
        print(k, "=", dict(sorted(v.items())) if hasattr(v, "items") else v)
    print("phase_x_prin")
    for ph in "DVO":
        print("  ", ph, [o["phase_x_prin"][(ph, p)] for p in "CHG"])
    print("tac_x_val")
    for t in ("DC", "SG", "RT", "ST"):
        print("  ", t, [o["tac_x_val"][(t, v)] for v in ("OS", "IN", "CE", "CO")])
