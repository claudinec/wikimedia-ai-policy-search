# AI policy-index pilot rerun — 12 December 2026

**Partial working notes for human review.** Keyword discovery ran on all 108 selected sites. The recheck found two standalone guideline omissions, in Chinese and Persian Wikipedia, and a Japanese guideline still marked as a proposal. All ten catalogue additions annotated in the November report are present.

This December discovery pass and recheck uses the [annotated 3 November pilot](2026-11-03-ai-policy-index-pilot.md) and [GitHub issue #1](https://github.com/claudinec/wikimedia-ai-policy-search/issues/1) as the comparison record. The review window begins on 3 November. The November report is a reviewed record of selected findings. A complete inventory baseline has yet to be established.

The [Meta catalogue](https://meta.wikimedia.org/w/index.php?oldid=31388122) returned revision 31388122 at both retrieval and recheck on 12 December. The source revision is dated 11 December 2026 at 14:55 UTC. The comparison checks its Wikipedia, sister-project, talk-page, media and WikiProject sections.

## Local rule changes since the November comparison

| Project | Change | Before, decision and current evidence |
| --- | --- | --- |
| Chinese Wikipedia | The community formalised presumptive removal as a guideline on 4 November. The older revision used an English-Wikipedia guideline banner. The local decision and new local guideline banner establish adoption. The index still omits it. | [30 October revision 95335102](https://zh.wikipedia.org/w/index.php?oldid=95335102) · [4 November decision](https://zh.wikipedia.org/w/index.php?oldid=95398613#引入「人工智能生成内容的推定移除」（Presumptive_removal_of_AI-generated_content）) · [implementation diff 95398622](https://zh.wikipedia.org/w/index.php?diff=95398622&oldid=95335102) · [current revision 95964599](https://zh.wikipedia.org/w/index.php?oldid=95964599). |
| Hungarian Wikipedia | The general AI proposal passed the vote and the local page was formalised on 11 November. It restricts AI-generated text, images, sources and comments, with listed exceptions. Its `{{Irányelv}}` banner and policy category agree with the current catalogue, which uses the 6 November vote closing date. | [Proposal revision 29460170](https://hu.wikipedia.org/w/index.php?oldid=29460170) · [closed vote](https://hu.wikipedia.org/w/index.php?oldid=29484967) · [formalisation diff](https://hu.wikipedia.org/w/index.php?diff=prev&oldid=29484403) · [current revision 29494161](https://hu.wikipedia.org/w/index.php?oldid=29494161) · [policy category](https://hu.wikipedia.org/wiki/Kateg%C3%B3ria:Wikip%C3%A9dia-ir%C3%A1nyelvek). |
| Chinese Wikipedia | The LLM-assisted translation proposal became a guideline on 15 November. Its current text requires review by an editor who understands both languages before publication. The new status is already indexed. | [1 November revision 95364719](https://zh.wikipedia.org/w/index.php?oldid=95364719) · [closed discussion](https://zh.wikipedia.org/w/index.php?oldid=95608114) · [current revision 95803626](https://zh.wikipedia.org/w/index.php?oldid=95803626). |
| Persian Wikipedia | A standalone presumptive-removal page appeared on 3 December carrying the local deletion-guideline banner. The page history dates its first version. A separate adoption discussion remains unverified. The index omits the page. | [First revision 45122553](https://fa.wikipedia.org/w/index.php?oldid=45122553) · [current revision 45122606](https://fa.wikipedia.org/w/index.php?oldid=45122606) · [deletion-guidelines category](https://fa.wikipedia.org/wiki/رده:رهنمودهای_حذف_ویکی‌پدیا). |
| English Wikipedia | The community promoted the existing article-writing guideline to policy on 5 December. The closure concerns formal status and the catalogue records the promotion. The current policy bars using LLMs to “generate or rewrite article content”, with narrow copyediting and translation exceptions. | [1 December guideline revision 1389063595](https://en.wikipedia.org/w/index.php?oldid=1389063595) · [closed RfC](https://en.wikipedia.org/w/index.php?oldid=1389769025) · [current policy revision 1390322948](https://en.wikipedia.org/w/index.php?oldid=1390322948). |
| Japanese Wikipedia | The existing guideline moved from *大規模言語モデルの利用* to *生成AIの利用*. The December revision applies the verification rule to generative AI text and sources, explicitly addresses comments and requests, and excludes images and video from this guideline’s scope. The discussion records the 7 December implementation. The catalogue still points to the old title and says “Proposal”. | [30 October guideline revision 111581214](https://ja.wikipedia.org/w/index.php?oldid=111581214) · [move and revision discussion](https://ja.wikipedia.org/w/index.php?oldid=112058205) · [current revision 112058104](https://ja.wikipedia.org/w/index.php?oldid=112058104). |

## Catalogue omissions

### Chinese Wikipedia — 人工智能生成內容的推定移除

The standalone guideline permits bulk reversion of edits by contributors who meet specified conditions for AI misuse. It also provides a proposed-deletion process for articles for which the contributor is the only substantial contributor. The operative wording includes “可能會被批量回退，而無需逐一審查”. The local page has the [`{{Guideline}}` banner](https://zh.wikipedia.org/wiki/Template:Guideline) and is in the [content-guidelines category](https://zh.wikipedia.org/wiki/Category:維基百科內容指引). The Meta index lists the Chinese G21 and G22 speedy-deletion provisions and the Arabic and English presumptive-removal pages. The Chinese presumptive-removal guideline is a separate local page and procedure. The page already has a sitelink on [Q141152678](https://www.wikidata.org/wiki/Q141152678). [Local revision 95964599, requirements](https://zh.wikipedia.org/w/index.php?oldid=95964599#要求).

### Persian Wikipedia — حذف محتوای تولیدشده با هوش مصنوعی بدون بررسی موردی

The local deletion guideline allows reversion or proposed deletion without case-by-case review when its listed conditions are met. Another editor can reverse the removal by taking responsibility for checking the content and its sources. The criteria begin “برای حذف محتوای تولیدشده با هوش مصنوعی بدون بررسی موردی، رعایت شرایط زیر الزامی است”. The local page uses [`{{رهنمود ویکی‌پدیا}}`](https://fa.wikipedia.org/wiki/الگو:رهنمود_ویکی‌پدیا) and is categorised under deletion guidelines. The indexed Persian article-writing, translation and speedy-deletion pages cover different rules. The page already has a sitelink on [Q141152678](https://www.wikidata.org/wiki/Q141152678). [Local revision 45122606, conditions](https://fa.wikipedia.org/w/index.php?oldid=45122606#شرایط).

### Discussion and media provisions on pages already indexed

| Project | Omitted or incomplete coverage in the thematic tables | Local evidence |
| --- | --- | --- |
| Indonesian Wikipedia | The general entry now correctly says “Policy”. It does not cover the ban on using generative AI to formulate arguments or opinions on discussion pages. The media provision also restricts creating or modifying images and video for upload or use, with a narrow illustration exception. | [Ketentuan and Pengecualian, revision 29506395](https://id.wikipedia.org/w/index.php?oldid=29506395#Ketentuan). [`{{kebijakan}}`](https://id.wikipedia.org/wiki/Templat:Kebijakan) and [policy category](https://id.wikipedia.org/wiki/Kategori:Kebijakan_Wikipedia). Wording includes “membuat argumentasi atau berpendapat”. Existing sitelink on [Q119702818](https://www.wikidata.org/wiki/Q119702818). |
| Norwegian Bokmål Wikipedia | The general row covers article writing. Under “Andre sider enn artikkelsider”, the guideline expressly extends the same rules to article and project discussions, user drafts, help and other project pages. | [Andre sider enn artikkelsider, revision 26062180](https://no.wikipedia.org/w/index.php?oldid=26062180#Andre_sider_enn_artikkelsider). [`{{Retningslinje}}`](https://no.wikipedia.org/wiki/Mal:Retningslinje) and [guidelines category](https://no.wikipedia.org/wiki/Kategori:Retningslinjer_på_Wikipedia). “Reglene ovenfor gjelder også for Wikipedias og artiklenes diskusjonssider”. Existing sitelink on [Q119702818](https://www.wikidata.org/wiki/Q119702818). |
| Portuguese Wikipedia | The general row covers publishing and reviewing LLM output. The recommendation also requires editors to compose discussion messages in their own words, forbids simulated participation, and bars AI-generated or modified multimedia that could be mistaken for real documentation. It permits checked technical graphics. | [Revision 73196230](https://pt.wikipedia.org/w/index.php?oldid=73196230). [`{{recomendação}}`](https://pt.wikipedia.org/wiki/Predefinição:Recomendação), [recommendations category](https://pt.wikipedia.org/wiki/Categoria:!Recomendações) and [closed discussion](https://pt.wikipedia.org/w/index.php?oldid=73196250). “com suas próprias palavras”. Existing sitelink on [Q119702818](https://www.wikidata.org/wiki/Q119702818). |

The Japanese guideline also expressly covers comments on talk pages and in requests. Its wording includes “ノートや各種依頼でのコメント”. The Meta discussion table has no corresponding row. Existing sitelink on [Q137217991](https://www.wikidata.org/wiki/Q137217991). [Revision 112058104](https://ja.wikipedia.org/w/index.php?oldid=112058104).

### Catalogue status corrections

- **Japanese Wikipedia, stale title and status.** The listed proposal title redirects to the adopted guideline. Update the existing row to the current title and guideline status. The operative requirement is “検証せずにそのまま投稿しないでください”. The local guideline banner and category establish its status. [Current revision](https://ja.wikipedia.org/w/index.php?oldid=112058104) · [`{{Guideline}}`](https://ja.wikipedia.org/wiki/Template:Guideline) · [behavioural-guideline category](https://ja.wikipedia.org/wiki/Category:利用者の行動についてのガイドライン).

- **Portuguese Wikipedia, continuing.** The separate *Grandes modelos de linguagem* entry still says “Essay”. The page is unchanged at revision 73268669 and uses the [`{{Informativo aprovado}}` banner](https://pt.wikipedia.org/wiki/Predefinição:Informativo_aprovado) and [information-page category](https://pt.wikipedia.org/wiki/Categoria:!Artigos_informativos). Its existing sitelink is on [Q118877760](https://www.wikidata.org/wiki/Q118877760). [Local revision](https://pt.wikipedia.org/w/index.php?oldid=73268669).
- **English Wiktionary, status still unresolved.** The page is now listed and the index signals “Proposal” alongside “Policy”. The local text still claims consensus and uses [`{{policy-TT}}`](https://en.wiktionary.org/wiki/Template:policy-TT). The linked vote is still unstarted. Use the more specific local designation “policy think tank” in the catalogue and continue to treat formal adoption as unconfirmed. [Local revision 95497957](https://en.wiktionary.org/w/index.php?oldid=95497957) · [vote revision 92155613](https://en.wiktionary.org/w/index.php?oldid=92155613).

## Proposals and other guidance

- **Danish Wikipedia, proposal missing from the index.** *Wikipedia:Ai-genereret tekst* proposes a ban on generating or rewriting article text, with defined uses for proofreading, translation and formatting. It opens with “Dette er et udkast til en politik for Wikipedia. Den er ikke vedtaget.” The explicit draft notice and the discussion take precedence over the policy template and category. No Wikidata item appeared in the page properties. [Draft revision 12409424](https://da.wikipedia.org/w/index.php?oldid=12409424) · [discussion revision 12414094](https://da.wikipedia.org/w/index.php?oldid=12414094).
- **Hebrew Wikipedia, explanatory guidance.** *כללים הנוגעים לשימוש בבינה מלאכותית* is a separate page from the indexed Hebrew AI proposal. It applies existing rules to AI-assisted editing and discusses when bot approval, human verification and source checking are needed. The introduction expressly says “הדף אינו קובע מדיניות חדשה”. No Wikidata item appeared in the page properties. [Guidance revision 44372997](https://he.wikipedia.org/w/index.php?oldid=44372997) · [separate draft revision 44372521](https://he.wikipedia.org/w/index.php?oldid=44372521).
- **English Wikipedia, information page.** *Identifying LLM unblock requests* advises administrators on evaluating AI-assisted unblock requests and describes the response to obviously machine-written requests. Review for inclusion if the catalogue expands to informational guidance on administrative processes. Existing sitelink on [Q141803535](https://www.wikidata.org/wiki/Q141803535). [Local revision 1385570289](https://en.wikipedia.org/w/index.php?oldid=1385570289) · [`{{info page}}`](https://en.wikipedia.org/wiki/Template:Info_page).
- **French Wikisource, draft guidance.** The unlisted page describes itself as an “ébauche” and collects community discussion about AI uses. The retrieved page supplied no formal adoption marker or Wikidata sitelink. [Local revision 14796052](https://fr.wikisource.org/w/index.php?oldid=14796052).

## November outcomes confirmed

All ten items annotated as added are present in the compared December catalogue revision. The [original additions](https://meta.wikimedia.org/w/index.php?diff=31278082) and [follow-up Meta diff from issue #1](https://meta.wikimedia.org/wiki/Special:Diff/31278082/31286979) document the catalogue edits.

| November finding | December match |
| --- | --- |
| Norwegian Bokmål AI guideline | General [AI guideline](https://no.wikipedia.org/w/index.php?oldid=26062180#Hovedregel) listed. |
| Japanese speedy deletion G11 | [G11](https://ja.wikipedia.org/w/index.php?oldid=112014049#全般11) listed under its equivalent anchor `#全般11`. |
| Portuguese AI recommendation | [Recommendation](https://pt.wikipedia.org/w/index.php?oldid=73196230) listed. |
| Chinese minimum-consensus guideline | Listed as provisional principles under the [current title](https://zh.wikipedia.org/w/index.php?oldid=95955125). The broader draft has its own row. |
| Arabic general AI proposal | [Proposal](https://ar.wikipedia.org/w/index.php?oldid=76950630) listed and still uses its proposal banner. |
| Hungarian general AI proposal | Listed in the article and discussion tables as policy. The local guideline was formalised in November. |
| English Wikiquote AI draft | [Draft](https://en.wikiquote.org/w/index.php?oldid=4036998#Text_generation) listed as a proposal. Its local banner still identifies it as a policy draft. |
| Spanish AI discussion convention | [Convention](https://es.wikipedia.org/w/index.php?oldid=175850486) listed in the discussion table. |
| Wikidata LLM essay | [Essay](https://www.wikidata.org/w/index.php?oldid=2508634919) listed under Other Wikimedia projects. |
| English Wiktionary AI page | [Page](https://en.wiktionary.org/w/index.php?oldid=95497957) listed. See the status note above. |

The Commons in-image labelling proposal was closed with 24 supports and 40 opposes, or 38% support, and was not approved. This confirms the [issue #1 follow-up](https://github.com/claudinec/wikimedia-ai-policy-search/issues/1#issuecomment-7300032988). The separately retrieved Commons Project scope policy remains at the November pilot's revision. [RfC outcome](https://commons.wikimedia.org/w/index.php?oldid=1309056163#Final_policy_text) · [Project scope revision 1294063480](https://commons.wikimedia.org/w/index.php?oldid=1294063480).

The Wikidata generative-media RfC still has the same revision and remains an unlisted discussion lead. The Spanish identifiable-person imagery vote remains in preparation. [Wikidata RfC revision 2479522033](https://www.wikidata.org/w/index.php?oldid=2479522033) · [Spanish vote revision 175161986](https://es.wikipedia.org/w/index.php?oldid=175161986).

## Scope and coverage

The [Wikistats top 100 by Good content-page count](https://wikistats.wmcloud.org/wikimedias_html.php?s=good_desc&th=0&lines=100) and [SiteMatrix](https://meta.wikimedia.org/wiki/Special:SiteMatrix) were refreshed for this run. The ranking snapshot contains site updates from 11–12 December. Rank 2 has a malformed name and link in the aggregate table. Its Good, total-page and edit counts uniquely match Wikidata in the [named special-project table](https://wikistats.wmcloud.org/display.php?t=wx). SiteMatrix marks Russian Wikinews, rank 25, closed. The 99 eligible ranked projects and [nine named exceptions](2026-11-03-search-scope-comparison.md#current-scope--agreed-3-november-2026) yield 108 sites. Incubator, Wikifunctions, Abstract Wikipedia and closed or private wikis are excluded.

| Family | Selected | Keyword search attempted | Partial | Complete |
| --- | ---: | ---: | ---: | ---: |
| Commons | 1 | 1 | 1 | 0 |
| Meta | 1 | 1 | 1 | 0 |
| Wikibooks | 1 | 1 | 1 | 0 |
| Wikidata | 1 | 1 | 1 | 0 |
| Wikipedia | 54 | 54 | 54 | 0 |
| Wikiquote | 2 | 2 | 2 | 0 |
| Wikisource | 10 | 10 | 10 | 0 |
| Wikispecies | 1 | 1 | 1 | 0 |
| Wikiversity | 2 | 2 | 2 | 0 |
| Wikivoyage | 2 | 2 | 2 | 0 |
| Wiktionary | 33 | 33 | 33 | 0 |
| **Total** | **108** | **108** | **108** | **0** |

The run resolved project-space and help namespaces via siteinfo, then searched both with English tool and topic terms and local vocabulary where prepared. It also searched Meta mainspace and ran ten Wikisource OCR or machine-translation queries. In total, **118 searches returned 2,683 hits**, including repeats, with **43 outstanding continuations**. Sixteen non-English, non-multilingual sites used the base terms without additions in the local language. The November raw checkpoints were unavailable in the active worktree, so the December searches used fresh offsets. Local discussion links, status categories and Wikidata sitelinks were checked for selected pages. Local indexes, backlinks and candidate hits were not reviewed systematically across the scope.

The follow-up retrieved 71 distinct current local candidate or context pages, including 30 prior leads and context pages. The logged collection and verification made 271 successful API requests, with zero HTTP or API failures and zero retries, between 07:38:41 and 07:42:56 UTC on 12 December. The preflight SiteMatrix and Wikistats downloads failed at local DNS and succeeded with network access. The multilingual Wikisource check initially hit a collector error for its bare domain and succeeded after the domain check was corrected. The successful SiteMatrix download and the two Wikistats downloads are counted separately.

Run ID `2026-12-12-ai-policy-index-pilot`. The run used [policy-search 0.1.0](../.agents/skills/policy-search/SKILL.md), Codex CLI 0.177.3 and project Python 3.14.10, with up to two concurrent anonymous requests. The site ledger, exact queries, continuation tokens, request log and raw source revisions are in ignored `runs/2026-12-12-ai-policy-index-pilot/`. Coverage remains partial across all families. No complete baseline was advanced.
