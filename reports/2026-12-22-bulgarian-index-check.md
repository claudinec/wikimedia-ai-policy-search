# Bulgarian Wikipedia — December pilot regression check

**Partial working notes for human review, 22 December 2026.** This check covers two indexed pages on one wiki at the [12 December pilot](2026-12-12-ai-policy-index-pilot.md) cutoff. It compares the local texts with [Meta revision 31388122](https://meta.wikimedia.org/w/index.php?oldid=31388122#Wikipedia). It establishes no new policy adoption and makes no claim about subsequent edits or current catalogue coverage.

## Why the pilot missed the pages

Bulgarian Wikipedia was ranked 79 in the pilot snapshot. The saved search returned 50 of 77 hits. The two indexed parents were results 1 and 28. The pilot's lead filter skipped titles found anywhere in the catalogue text. The request log records site metadata, the search and just one Bulgarian page retrieval, for the [assistant instructions subpage](https://bg.wikipedia.org/w/index.php?oldid=13110159) at result 14. Neither parent was retrieved. Fetching another page of hits alone would not fix that filter.

## Expected review decisions

Both local change logs date the relevant changes to 10 December. The revisions available at the pilot cutoff are dated 11 December. The following are changes in guidance and possible catalogue corrections, outside the adopted-rule count.

| Local page and evidence | What changed | Comparison with Meta |
| --- | --- | --- |
| Уикипедия:Използване на изкуствен интелект · [before](https://bg.wikipedia.org/w/index.php?oldid=13097067) · [at cutoff](https://bg.wikipedia.org/w/index.php?oldid=13111117#TL;DR) · [diff](https://bg.wikipedia.org/w/index.php?oldid=13097067&diff=13111117) | The practical essay generally rules out generating article text and talk messages, subject to exceptions. It also bars a pace or volume that obstructs independent checking or replies. | The essay label remains plausible. The content summary describes responsible use but omits these limits. Flag the description and review the absence of a Bulgarian entry under [Talk page comments](https://meta.wikimedia.org/w/index.php?oldid=31388122#Talk_page_comments), taking the essay's status into account. |
| Уикипедия:Асистенти с изкуствен интелект · [before](https://bg.wikipedia.org/w/index.php?oldid=13095579) · [at cutoff](https://bg.wikipedia.org/w/index.php?oldid=13111116) · [diff](https://bg.wikipedia.org/w/index.php?oldid=13095579&diff=13111116) | The opening notice limits use to substantially experienced editors, bars paid editing through assistants and requires a positive community assessment in doubtful cases. | The draft row describes human supervision but omits these restrictions. Flag the summary. Keep local formal status open for review. The earlier version already prohibited autonomous agents in general. |

## Reproduction and limits

Pin the two parent page IDs, `890419` and `910752`, to the last revision at or before 9 December 12:00 UTC and 12 December 07:40:31 UTC. Compare the opening guidance and the local change logs. Even with discovery disabled, expect two parent checks, two summary flags and one potential thematic omission. Neither parent is a missing page. Review the Bulgarian readings and table eligibility before sharing.

Run `2026-12-22-bg-check` used policy-search 0.1.0, Codex CLI 0.179.0 and Python 3.14.10. Four boundary revisions were retained from five anonymous API responses after an initial local DNS failure. One request was repeated because the first check misread continuation to older revisions as a missing result. These are endpoint comparisons only. Intervening revisions, formal adoption proceedings and the rest of the catalogue were not audited. No complete baseline was advanced.
