# Codebook

This file defines the columns and codes of the data files. The codes are those of the classification scheme in the article (Table 6) and of its Appendix C.

## data/primary_studies.csv

| Column | Meaning |
|---|---|
| `id` | Study identifier, S01 to S72, in chronological order |
| `ref_no_in_article` | Number of the study in the reference list of the article |
| `authors`, `year`, `title`, `venue` | Bibliographic data of the published version |
| `type` | `journal`, or `conference or workshop` |
| `publisher` | Publisher of the final version: IEEE, ACM, Springer, Elsevier, Wiley, or Other (SciTePress, River Publishers) |
| `doi`, `url` | Digital object identifier and its resolver link |

## data/classification.csv

| Column | Meaning |
|---|---|
| `id`, `year` | As above |
| `principles` | Principles the study defines, measures, or evaluates: C coupling, H cohesion, G granularity. Several codes are possible |
| `coupling`, `cohesion`, `granularity` | The same information as 0 or 1 |
| `phases` | Lifecycle phases: D design, E development and evolution, O operation. Several codes are possible |
| `design`, `evolution`, `operation` | The same information as 0 or 1 |
| `tactic_primary`, `tactic_secondary` | Tactic family. One primary family and, where a study combines two, one secondary family |
| `validation` | Setting of the main evaluation. One code |
| `activity` | Primary engineering activity. One code |
| `metric_facets` | Facets for which the study defines or applies a quantitative metric, separated by semicolons. Empty when the study is qualitative |
| `qa1` to `qa5` | Quality scores: 1 met, 0.5 partly met, 0 not met |
| `q` | Total quality score, 0 to 5 |
| `tier` | High (Q of 4.0 or more), Medium (Q from 2.5 to 3.5), Low (Q of 2.0 or less) |

## Lifecycle phases

| Code | Phase | Coding rule |
|---|---|---|
| D | Design | Decisions and analyses before or while the architecture is built, including decomposition of a legacy system |
| E | Development and evolution | Analyses of code changes, version history, and maintenance |
| O | Operation | Analyses of deployed and running systems |

## Tactic families

| Code | Family | Covers |
|---|---|---|
| DC | Domain-centric | Domain models, requirements, bounded contexts, patterns, and practitioner guidance |
| SG | Static model, graph, and search-based | Analysis of code, models, or dependency graphs, including clustering and optimization |
| RT | Runtime-informed | Execution traces, monitoring data, performance measurements, or adaptation at run time |
| ST | Socio-technical | Version history and contributor data |

## Validation settings

| Code | Setting |
|---|---|
| OS | Open-source systems or benchmarks |
| IN | Industrial systems or practitioners |
| CE | Controlled experiment or laboratory evaluation on purpose-built systems |
| CO | Conceptual, with no more than an illustrative example |

## Engineering activities

| Code | Activity |
|---|---|
| A1 | Service identification and decomposition |
| A2 | Granularity sizing and adaptation |
| A3 | Measurement and assessment |
| A4 | Evolution and degradation analysis |
| A5 | Design guidance and decision support |
| A6 | Socio-technical analysis |
| A7 | Runtime performance and energy evaluation |

## Metric facets

| Code | Principle | Facet | What it captures |
|---|---|---|---|
| CS | Coupling | Structural | Calls, messages, shared libraries, and shared data stores between services |
| CL | Coupling | Logical | Services that change together without a call dependency |
| CO | Coupling | Organizational | Developers who contribute to several services |
| CR | Coupling | Runtime | Call frequency, chain depth, and latency propagation |
| HF | Cohesion | Functional | Relatedness of the operations and interfaces of a service |
| HS | Cohesion | Semantic | Shared vocabulary and domain concepts |
| HD | Cohesion | Communicational | Shared access to data entities |
| HO | Cohesion | Organizational | Concentration of contributor activity in a service |
| GS | Granularity | Size and scope | Functionality, operations, and entities held by a service |
| GC | Granularity | Cost | Performance, scalability, and energy consequences of sizing |

The scheme also defines deployment coupling (coordinated releases and contract versioning). No primary study measures it, so it has no code in the data.

Note that `CO` in the column `validation` means conceptual, and `CO` in the column `metric_facets` means organizational coupling.

## Quality criteria

| Code | Criterion |
|---|---|
| QA1 | Are the aims of the study stated clearly? |
| QA2 | Is the research design appropriate and are the constructs defined? |
| QA3 | Are data collection and subject systems described and adequate? |
| QA4 | Is the analysis rigorous and are threats to validity discussed? |
| QA5 | Are the findings and trade-offs reported clearly? |

## Selection criteria used in data/update_removed.csv

| Code | Criterion |
|---|---|
| I1 | The study deals with microservice architectures, newly built or migrated from a monolith |
| I2 | The study defines, measures, or evaluates coupling, cohesion, or granularity explicitly and does not merely mention them |
| I3 | The study proposes or evaluates a method, metric, model, or tool, or reports empirical findings on the principles |
| I4 | The study is peer-reviewed and written in English |
| E1 | The study addresses only monolithic or classical service-oriented systems |
| E2 | Microservices appear only as background or application context |
| E3 | The study is a secondary study, an abstract, a poster, a tutorial, a magazine column, or grey literature |
| E4 | A later and more complete version of the same work is available; only the latest version is kept |
