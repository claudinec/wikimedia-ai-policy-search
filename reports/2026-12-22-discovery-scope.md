# Wider discovery — 22 December 2026

**Planning note for review.** The [12 December pilot](2026-12-12-ai-policy-index-pilot.md#scope-and-coverage) selected 108 sites, all partially searched. Replaying its saved [SiteMatrix](https://meta.wikimedia.org/wiki/Special:SiteMatrix) snapshot with the [wider scope](../.agents/skills/policy-search/references/batches.md) gives **700 additional sites**, including **294 Wikipedias**. These figures describe the December snapshot. No new discovery requests were made and no policy changes, catalogue gaps or baseline decisions follow from this exercise.

| Family | Eligible | Selected in pilot | Outside pilot |
| --- | ---: | ---: | ---: |
| Wikipedia | 348 | 54 | 294 |
| Wiktionary | 173 | 33 | 140 |
| Wikibooks | 77 | 1 | 76 |
| Wikiquote | 77 | 2 | 75 |
| Wikisource | 83 | 10 | 73 |
| Wikivoyage | 28 | 2 | 26 |
| Wikiversity | 18 | 2 | 16 |
| Wikinews | 0 | 0 | 0 |
| Commons, Meta, Wikidata and Wikispecies | 4 | 4 | 0 |
| **Total** | **808** | **108** | **700** |

Of 949 language-edition records, 147 were closed. Of 124 special records, this proposal includes the six pilot specials, counting multilingual Wikisource and Beta Wikiversity with their families. The other 118 specials remain outside discovery. Of 1,073 records, 808 were assigned once and 265 excluded. The prior selection matched by database name with no missing IDs. This scope does not cover every public special-purpose wiki.

The [offline planner](../plan.py) split the additional sites into 28 mixed-family batches of 25. It kept the pilot sites in five separate batches for outstanding work, including 43 search continuations. Batch size is adjustable. Refresh SiteMatrix before starting an actual cycle. A batch is a unit of work with no promised completion time. Review indexed pages across all sites independently of this rotation.
