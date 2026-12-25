# Review protocol

This document records the protocol of the systematic mapping study as it was applied and as the article reports it. The protocol was not registered in a public registry.

## 1. Study type and guidelines

The study is a systematic mapping study. It follows the guidelines of Petersen, Vakkalanka, and Kuzniarz (2015) and the procedures for searching, selecting, and appraising studies of Kitchenham and Charters (2007). The selection process is reported with the PRISMA 2020 flow diagram.

The process has five steps: definition of the research questions, search, study selection, development of the classification scheme, and data extraction with mapping. In addition, every study is appraised for quality. Mapping studies do not require such an appraisal. It is included because RQ2 asks how the tactics are validated.

## 2. Goal and research questions

The goal is to classify and quantify the research on coupling, cohesion, and granularity in microservice architectures along the lifecycle.

| ID | Question |
|---|---|
| RQ1 (principles and lifecycle) | Which of the three principles do the primary studies address, in which lifecycle phases, and how has this coverage developed over time? |
| RQ2 (tactics and validation) | Which families of tactics and modeling solutions are used to realize the principles, and in which settings are they validated? |
| RQ3 (engineering activities) | Which engineering activities do the studies support? |
| RQ4 (metrics and trade-offs) | Which facets of the principles are quantified, with which metrics, and which trade-offs among the principles are reported? |

RQ1 to RQ3 are answered with frequency and cross-tabulation analyses. RQ4 combines a classification of metrics with a thematic summary of the reported trade-offs.

## 3. Sources and search

Five digital libraries were searched: IEEE Xplore, ACM Digital Library, SpringerLink, ScienceDirect, and Wiley Online Library. The database searches were run in 2024 and cover publications from 2016 onward. The results were compared against Scopus.

The search string and its adaptation to each library are in `SEARCH_STRINGS.md`.

One iteration of backward and forward snowballing complemented the database search. Backward snowballing inspected the reference lists of the studies that had passed full-text assessment. Forward snowballing followed their citations in Google Scholar and Scopus.

## 4. Update of the study set

Because the database searches date from 2024, the set was extended while the manuscript was revised, with July 2026 as the cut-off. The update considered three kinds of study: further publications from 2025 and 2026, studies that the included studies and the related reviews cite repeatedly but that were missing from the set, and later, more complete versions of included studies.

The update added 13 studies (`data/update_added.csv`). The studies already in the set were re-examined against the same criteria, and 13 of them were removed (`data/update_removed.csv`). The number of primary studies therefore stayed at 72.

One of the added studies is co-authored by two of the authors of the mapping study (S69). It was included and classified according to the same criteria as every other study.

## 5. Inclusion and exclusion criteria

A study is included when it meets all four inclusion criteria.

| Code | Inclusion criterion |
|---|---|
| I1 | The study deals with microservice architectures, whether newly built or migrated from a monolith |
| I2 | The study defines, measures, or evaluates coupling, cohesion, or granularity explicitly, and does not merely mention them |
| I3 | The study proposes or evaluates a method, metric, model, or tool, or reports empirical findings on the principles |
| I4 | The study is peer-reviewed and written in English |

Conceptual proposals without empirical evaluation satisfy I3. Their weaker evidence is reflected in the quality appraisal and is not a reason for exclusion.

A study is excluded when one exclusion criterion applies.

| Code | Exclusion criterion |
|---|---|
| E1 | The study addresses only monolithic or classical service-oriented systems |
| E2 | Microservices appear only as background or application context |
| E3 | The study is a secondary study, an abstract, a poster, a tutorial, a magazine column, or grey literature |
| E4 | A later and more complete version of the same work is available. Only the latest version is kept |

## 6. Selection procedure

Selection proceeds in four stages: title screening, abstract screening, full-text retrieval, and full-text assessment against all criteria. Two authors screened the database and snowballing records independently at each stage, and a third author resolved disagreements. The 13 studies of the update were assessed on their full texts and are counted as passing the first two stages.

| Stage | Assessed | Excluded | Retained | Cohen's kappa |
|---|---|---|---|---|
| 1. Title screening | 3,295 | 2,961 | 334 | 0.81 |
| 2. Abstract screening | 334 | 208 | 126 | 0.87 |
| 3. Full-text retrieval | 126 | 37 | 89 | |
| 4. Full-text assessment | 89 | 17 | 72 | 0.84 |

The agreement values refer to the screening of the database and snowballing records.

At stage 3, 37 records dropped out because the full text could not be obtained or because the record was a preliminary version of a later, more complete paper.

At stage 4, 17 papers were excluded. Four of these exclusions date from the original assessment and 13 from the re-examination during the update. Nine papers mention the three principles without defining, measuring, or evaluating any of them (I2). Five are not primary research in the sense of E3. Three are earlier versions of work that is included in its later form (E4).

## 7. Classification scheme

The scheme was developed by keywording. Two authors read the abstracts, and where necessary the full texts, of ten pilot studies, noted the concepts that described each study's contribution, and grouped them into categories. The scheme was then applied to the remaining studies and refined when a study did not fit.

The scheme has six facets: principle, lifecycle phase, tactic family, validation setting, engineering activity, and metric facet. `CODEBOOK.md` defines the categories and the coding rules.

## 8. Quality appraisal

Every study is appraised with five criteria adapted from Dybå and Dingsøyr (2008) and Kitchenham and Charters (2007).

| ID | Criterion |
|---|---|
| QA1 | Are the aims of the study stated clearly? |
| QA2 | Is the research design appropriate and are the constructs defined? |
| QA3 | Are data collection and subject systems described and adequate? |
| QA4 | Is the analysis rigorous and are threats to validity discussed? |
| QA5 | Are the findings and trade-offs reported clearly? |

Each criterion is scored 1 (met), 0.5 (partly met), or 0 (not met). The total score Q lies between 0 and 5. The scores are grouped into three tiers: high (Q of 4.0 or more), medium (Q from 2.5 to 3.5), and low (Q of 2.0 or less). Low-scoring studies stay in the map.

Two authors scored the studies of the original selection independently, with a weighted kappa of 0.84, and resolved differences by discussion. The studies added in the update were scored with the same criteria.

## 9. Data extraction

| ID | Field | Values | Used for |
|---|---|---|---|
| DE1 | Bibliographic data | Authors, title, year, venue, publication type, publisher | Overview |
| DE2 | Principle | Coupling, cohesion, granularity | RQ1 |
| DE3 | Lifecycle phase | Design, development and evolution, operation | RQ1 |
| DE4 | Tactic family | Domain-centric; static model, graph, and search-based; runtime-informed; socio-technical | RQ2 |
| DE5 | Validation setting | Open-source, industrial, controlled experiment, conceptual; subject systems | RQ2 |
| DE6 | Engineering activity | A1 to A7 | RQ3 |
| DE7 | Metric facet and metrics | Facets of the metric taxonomy; names and definitions of the metrics | RQ4 |
| DE8 | Trade-offs | Passages that report a tension between principles or with a quality attribute | RQ4 |
| DE9 | Quality scores | QA1 to QA5 and total score Q | Validation and quality analysis |

Two authors extracted the data, and the third author audited a sample of the forms.

## 10. Synthesis

For RQ1 to RQ3 and the first part of RQ4, the studies are counted per category and the facets are cross-tabulated. Several facets allow more than one code per study, so some percentages add up to more than 100%. All percentages refer to the 72 primary studies.

For the trade-offs in RQ4, the study follows the steps of thematic synthesis (Cruzes and Dybå, 2011). Passages that describe a tension between principles, or between a principle and a quality attribute, are coded, and the codes are grouped into themes.

## 11. Use of AI tools

During the revision, the authors used a generative AI assistant (Claude, Anthropic). It helped to restructure and edit the text, compared bibliographic records with the publishers' records, wrote the scripts in this package, and checked the consistency of the reported numbers. In the update, it suggested candidate studies and proposed their codes and quality scores. The authors verified the suggested studies and made the final decisions on inclusion, classification, and quality scores.

## References

Cruzes DS, Dybå T (2011) Recommended steps for thematic synthesis in software engineering. ESEM 2011.

Dybå T, Dingsøyr T (2008) Empirical studies of agile software development: A systematic review. Information and Software Technology 50(9-10).

Kitchenham B, Charters S (2007) Guidelines for performing systematic literature reviews in software engineering. EBSE Technical Report.

Page MJ et al. (2021) The PRISMA 2020 statement: An updated guideline for reporting systematic reviews. BMJ 372:n71.

Petersen K, Vakkalanka S, Kuzniarz L (2015) Guidelines for conducting systematic mapping studies in software engineering: An update. Information and Software Technology 64.
