# Search strings

## Generic string

```
("microservice*" OR "micro-service*") AND ("coupl*" OR "cohes*" OR "granular*" OR "modular*") AND ("design" OR "architect*" OR "metric*" OR "measur*" OR "quality" OR "maint*")
```

The string combines the architectural style, a disjunction of the principles, and the context of use. The disjunction favors recall over precision, because many primary studies examine only one of the three principles. The string therefore also returns papers that name loose coupling or high cohesion as general properties of microservices without examining them. Criterion I2 removes these during screening.

The database searches were run in 2024 and cover publications from 2016 onward.

## Adaptation per library

| Library | Fields and query | Records |
|---|---|---|
| IEEE Xplore | All metadata: `(microservice* OR micro-service*) AND (coupl* OR cohes* OR granular* OR modular*) AND (design OR architect* OR metric* OR quality)` | 1,533 |
| ACM Digital Library | Title, abstract, keywords: `(microservice* OR "micro-service*") AND (coupl* OR cohes* OR granular* OR modular*) AND (design OR architect* OR metric* OR measur* OR quality)` | 458 |
| SpringerLink | Discipline Computer Science, subdiscipline Software Engineering; title, abstract, keywords: `(microservice* OR micro-service*) AND (coupling OR cohesion OR granularity OR modularity) AND ("software architecture" OR metric OR maintainability OR quality)` | 69 |
| ScienceDirect | Title, abstract, keywords: `("microservice" OR "microservices") AND ("coupling" OR "cohesion" OR "granularity" OR "modularity") AND ("architecture" OR "metric" OR "quality")` | 1,136 |
| Wiley Online Library | Title, abstract, keywords: `(microservice* OR micro-service*) AND (coupl* OR cohes* OR granular* OR modular*) AND (architect* OR metric* OR design OR quality)` | 62 |
| Snowballing | One iteration of backward and forward snowballing from the studies that passed full-text assessment; forward citations from Google Scholar and Scopus | 24 |
| Update | Publications from 2025 and 2026 up to July 2026, frequently cited studies missing from the set, and later versions of included studies | 13 |
| Total | | 3,295 |

## Check of the search string

Before the search, the string was piloted against a set of studies known in advance to be relevant, in the manner of a quasi-gold standard. The set covered structural, logical, and organizational coupling, cohesion, domain-driven modularity, and granularity. Early versions of the string joined the three principles with a conjunction and missed most of these studies, which led to the disjunctive form. The final string retrieved all but one of them, and snowballing found the remaining study. The list of pilot studies was not retained, so no recall figure is reported.
