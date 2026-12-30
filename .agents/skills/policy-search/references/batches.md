# Wider AI policy discovery

Keep [indexed-page and summary checks](ai-policy-search.md) independent of the discovery batch. For an index-only run, skip broad discovery. For discovery only, report any outstanding index checks.

## Start a cycle

1. Record the cycle ID, UTC date, approved scope, reviewer, search routes and resource limit. Save the complete public SiteMatrix response including specials and flags in `runs/<cycle>/sitematrix.json`. Save the pinned Meta catalogue as `catalogue.json` (Action API formatversion 2, one page, one revision, main slot content and revision ID). Follow the repository's request rules. Retain source timestamps and recipe version.
2. Include all open public language editions and the pilot's six special sites — Commons, Wikidata, Wikispecies, Meta, multilingual Wikisource and Beta Wikiversity. Exclude closed and private sites, Incubator, Wikifunctions, Abstract Wikipedia and other special sites. Review exclusions and new families before freezing the list. Check public out-of-scope indexed targets separately in the index review.
3. Match sites by SiteMatrix database name. Use the [Good content-page ranking](../../../../reports/2026-11-03-search-scope-comparison.md) to describe size or repeat the earlier sample. Missing, malformed or changing ranks must never silently remove or duplicate a site. Outside the pilot does not necessarily mean small.
4. Start with sites outside the previous selection. Keep previously selected sites in a separate list with unfinished work open. Without a saved selection, include every eligible site in the new queue and disclose the missing history. Use a stable order within each family and spread each family across batches. Start with up to 25 sites per batch, adjustable before freezing. A batch can span several sessions.

## Offline preparation

From the repository root, substitute the cycle and previous scope paths. Omit `--previous-scope` for a fresh cycle. For the catalogue checklist alone, use `--index-only` instead of the discovery options. Only `catalogue.json` is needed in this mode. Use a new output path each time.

```sh
.venv/bin/python plan.py runs/CYCLE --previous-scope runs/PREVIOUS/scope.json --batch-size 25 > runs/CYCLE/plan.json
```

The [planner](../../../../plan.py) makes no requests. The previous selection uses a JSON object with a `sites` array of objects containing `dbname`, as in the December pilot. The planner emits ordered `expansion` and `previously_selected` batches, site metadata, exclusions and any missing prior IDs. Number batches from 1 within each list. Check totals and disjoint membership before using the plan.

The catalogue list is a **starting checklist** of literal links by source line and heading. It includes navigation, supporting links and possible false positives. It cannot expand templates, resolve aliases or guarantee complete parsing. Reconcile every row and link against the rendered revision, add omitted targets and record dispositions. Keep repeated occurrences. Do not treat link counts as page counts or a generated plan as evidence of review.

## Pause and resume

- Freeze the plan for this cycle. Record the cycle ID, list, batch number, site ID and route on each checkpoint under `runs/`. Preserve the exact query, namespace, complete continuation object, result file, request counts, outstanding candidates and last reviewed revisions. Save after each response and review decision. Keep raw data out of reports.
- Set a time or request budget for each session, leaving room for verification and reporting. Resume unfinished work first. Stop cleanly before the limit, even mid-batch. Keep failed sites in a retry list so they cannot block all later sites. Follow rate limits. No weekly schedule or fixed throughput is assumed.
- Recheck eligibility and the relevant Meta revision on resumption. Record new sites, closures and moves separately without renumbering frozen batches. Queue additions for a supplement or the next cycle. Do not contact newly private or closed sites. Keep their original allocation visible.
- Resume only a matching query with its saved continuation. If the token or checkpoint is missing or invalid, restart the affected route and deduplicate by identity. Reconcile prior evidence before crediting any completed work. Preserve ignored checkpoints before retiring a worktree.
- Keep one state per site for the cycle. Unstarted, partial, failed and complete must sum to the frozen eligible count. Completion requires all agreed routes, local vocabulary, exhausted continuations, candidate decisions and catalogue comparisons. Record limitations and unusable routes. Count retries as requests, never additional sites. A single indexed-page check cannot complete site discovery.
- Update a dated note directly in `reports/` with the [coverage breakdown](evidence-and-change-reporting.md#coverage-across-batches), observation dates and next unfinished work. A rolling sweep describes a time interval. Never combine different cutoffs into an apparent point-in-time baseline.
