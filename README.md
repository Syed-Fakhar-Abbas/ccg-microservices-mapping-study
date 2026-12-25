# Replication package: Coupling, Cohesion, and Granularity in Microservice Architectures from Design to Operations

This repository holds the data and scripts behind the article

> Abbas SF, Ahmed M, Khan NF. Coupling, Cohesion, and Granularity in Microservice Architectures from Design to Operations: A Systematic Mapping Study. Submitted to SN Computer Science, 2026.

The study maps 72 primary studies published between 2016 and 2026. Every count, percentage, and chart in the article can be recomputed from the files in `data/`.

## Contents

| Path | What it holds |
|---|---|
| `protocol/PROTOCOL.md` | Research questions, sources, selection criteria, selection procedure, quality instrument, extraction form, and synthesis, as applied in the study |
| `protocol/SEARCH_STRINGS.md` | The generic search string and its adaptation to each digital library, with the number of records retrieved |
| `protocol/CODEBOOK.md` | Definition of every column and code used in the data files |
| `data/primary_studies.csv` | The 72 primary studies (S01 to S72) with authors, title, venue, publisher, DOI, and the reference number used in the article |
| `data/primary_studies.bib` | The same 72 studies as BibTeX records |
| `data/classification.csv` | Codes of every study for the six facets of the classification scheme, the five quality scores, the total score, and the quality tier |
| `data/selection_flow.csv` | Number of records assessed, excluded, and retained at each selection stage, with the agreement values |
| `data/records_per_source.csv` | Records retrieved per source and primary studies per publisher |
| `data/update_added.csv` | The 13 studies added in the update of the study set (cut-off July 2026) |
| `data/update_removed.csv` | The 13 studies removed when the set was re-examined, each with the criterion that applied |
| `results/` | One CSV per analysis, written by `scripts/analyze.py` |
| `figures/` | Figures 3 to 8 of the article as PDF |
| `scripts/analyze.py` | Recomputes the reported numbers from `data/classification.csv` (Python standard library only) |
| `scripts/make_figures.py`, `scripts/dataset.py` | Draw the charts of Figures 4 to 7 (needs matplotlib) |

## How to reproduce the numbers

You need Python 3.9 or later.

```
python3 scripts/analyze.py
```

The script prints the frequency tables of the article and writes them to `results/`. It checks that the data hold exactly 72 studies.

To redraw the charts of Figures 4 to 7:

```
pip install -r scripts/requirements.txt
cd scripts
python3 make_figures.py ../figures
```

`scripts/dataset.py` holds the same study table as `data/classification.csv` in Python form. It uses the internal code `V` for the development and evolution phase, which the article and the CSV files write as `E`.

## How the article's numbers map to the files

| Article | File |
|---|---|
| Table 4 (records per source) | `data/records_per_source.csv` |
| Table 5 and Fig. 3 (selection stages) | `data/selection_flow.csv` |
| Section 4.1 (overview, Fig. 4) | `results/by_year.csv`, `by_type.csv`, `by_publisher.csv`, `by_period.csv` |
| Section 4.2, RQ1 (principles and lifecycle phases, Fig. 5) | `results/rq1_principles.csv`, `rq1_phases.csv`, `rq1_phase_by_principle.csv` |
| Section 4.3, RQ2 (tactic families and validation settings) | `results/rq2_tactic_family.csv`, `rq2_tactic_primary.csv`, `rq2_validation.csv` |
| Section 4.4, RQ3 (engineering activities, Fig. 6) | `results/rq3_activity.csv` |
| Section 4.5, RQ4 (metric facets) | `results/rq4_metric_facets.csv` |
| Section 4.6 (co-occurrence of the principles, Fig. 7) | `results/rq1_principle_combinations.csv`, `rq1_principle_pairs.csv`, `rq1_number_of_principles.csv` |
| Section 4.7 (validation and quality, Fig. 8) | `results/rq2_tactic_by_validation.csv`, `quality_tiers.csv` |
| Table 7 (quality criteria) | `results/quality_criteria.csv` |
| Appendix C (study-level codes and scores) | `data/classification.csv` |

## Scope and limits of this package

The database searches were run in 2024. Publications from 2025 and 2026, up to July 2026, were added afterwards through snowballing and an update, as the article describes.

The package contains the aggregate counts of the selection process. It does not contain a record-level log of the title and abstract screening of the 3,295 records, and it does not list the four full-text exclusions of the original assessment individually. The 13 studies removed during the update are listed with their reasons.

The list of pilot studies used to test the search string was not retained, so the package reports no recall figure.

`protocol/PROTOCOL.md` documents the protocol as it was applied and as the article reports it. The protocol was not registered in a public registry.

Author names in the CSV files are written without diacritics. The BibTeX file keeps them.

## Use of AI tools

The scripts in this package were written with the help of a generative AI assistant (Claude, Anthropic), which also proposed codes and quality scores for the studies added in the update. The authors verified these studies and made the final decisions. The article states this in its method section.

## License

The data and documentation are released under the Creative Commons Attribution 4.0 International license (CC BY 4.0). The scripts are released under the MIT License. See `LICENSE`.

## How to cite

Please cite the article. Citation metadata are in `CITATION.cff`.

## Contact

Syed Fakhar Abbas, Department of Computer Science, Riphah International University, Rawalpindi, Pakistan. E-mail: 38276@students.riphah.edu.pk
