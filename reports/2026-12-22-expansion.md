# AI policy discovery across smaller Wikimedia projects — December 2026

**Partial working notes for human review.** Batches 1–6 of the [December expansion](2026-12-22-discovery-scope.md) reached **150 of 700 additional sites**. This report covers observations on 22 December UTC. It tracks discrepancies with the [Meta catalogue](https://meta.wikimedia.org/w/index.php?oldid=31435557). There is no accepted complete baseline for measuring changes to local rules.

**Priorities for review**

1. Correct the Belarusian edition and target for the existing speedy-deletion entry.
2. Consider adding the Bengali biography policy’s image provision and the Banjar notability guideline’s AI section. Both predate this search.
3. Check the status of Persian Wiktionary and German Wikiversity guidance. Assess the four Wikipedia drafts or proposals and the Czech Wikiversity discussion separately from adopted rules.

## Catalogue correction

[Meta revision 31435557, Wikipedia table](https://meta.wikimedia.org/w/index.php?oldid=31435557#Wikipedia) labels a row “Belarusian Wikipedia” and uses the `be:` prefix for both the project and its speedy-deletion rule. The [linked title on be.wikipedia.org](https://be.wikipedia.org/wiki/Вікіпэдыя:Крытэры_хуткага_выдаленьня) returned missing in mainspace. The same title resolves in projectspace on **Belarusian Wikipedia in the Taraškievica orthography** (`be-tarask`, database `be_x_oldwiki`).

The [local rule, § А12](https://be-tarask.wikipedia.org/w/index.php?oldid=2657842#А12._Неякасныя_старонкі,_згенэраваныя_ШІ) covers clearly LLM-generated, unreviewed low-quality pages that would fail reasonable human review. The page carries the local [rule template](https://be-tarask.wikipedia.org/wiki/Шаблён:Правіла) and [rules category](https://be-tarask.wikipedia.org/wiki/Катэгорыя:Вікіпэдыя:Правілы). The [13 January implementation diff](https://be-tarask.wikipedia.org/w/index.php?oldid=2566240&diff=2652082) added А12. The parent links to [Q4664109](https://www.wikidata.org/wiki/Q4664109).

**Review action.** Correct the edition label and both interwiki prefixes to `be-tarask:`, keeping the section anchor. Count this as a misdirected existing entry. No conclusion follows about equivalent rules on the other Belarusian edition.

## Provisions missing from the catalogue

**Bengali Wikipedia.** The policy on [জীবিত ব্যক্তির জীবনী § চিত্র](https://bn.wikipedia.org/w/index.php?oldid=8982377#চিত্র) says AI-generated images should not be used to depict living people (“ব্যবহার করা উচিত নয়”). It allows a possible exception after discussion for a particular AI-edited image that is itself notable or uncontroversial. Preserve the distinction between generated and edited images when reviewing for the [images and media table](https://meta.wikimedia.org/w/index.php?oldid=31435557#Images_and_media).

The page uses the [`{{policy}}` banner](https://bn.wikipedia.org/w/index.php?oldid=8532854) and links to [Q4663389](https://www.wikidata.org/wiki/Q4663389). The shortcut `WP:AIIMGBLP` resolves to the image section. The wording appears in the [18 April 2025 edit](https://bn.wikipedia.org/w/index.php?oldid=8118268&diff=8118719) and persists through the checked revisions to 2 June 2026. This establishes when the text appeared. A separate consensus date was not established.

**Banjar Wikipedia.** [Parukunan Artikal Layak § Artikal nang diulah AI](https://bjn.wikipedia.org/w/index.php?oldid=114582#Artikal_nang_diulah_AI) embeds guidance in the notability page ([Q4657574](https://www.wikidata.org/wiki/Q4657574)). Under [AI generatif](https://bjn.wikipedia.org/w/index.php?oldid=114582#AI_generatif), copying and pasting generated articles is prohibited (“kada dibulihakan”). Mass-produced articles may be deleted or redirected. Assistance drafting paragraphs is allowed with individual review and style checks. [Mamakai juhutan matan AI](https://bjn.wikipedia.org/w/index.php?oldid=114582#Mamakai_juhutan_matan_AI) allows searching for sources with AI and requires checking them.

The [guideline banner](https://bjn.wikipedia.org/w/index.php?oldid=114656) resolves from `{{pedoman subkategori}}`. The AI text was already in the [9 October creation revision](https://bjn.wikipedia.org/w/index.php?oldid=114561#artikal_nang_diulah_AI). The [two subsequent edits](https://bjn.wikipedia.org/w/index.php?oldid=114561&diff=114582) changed a template and heading case. No separate adoption date was verified. Review for the Wikipedia table. The [translation paragraph](https://bjn.wikipedia.org/w/index.php?oldid=114582#Malih_basa_mamakai_AI) names Indonesian Wikipedia (“Wikipidia basa Indunisia”). Confirm its local applicability before summarising it.

## Project guidance with uncertain status

**Persian Wiktionary.** On 16 December 2026, the [style guide edit](https://fa.wiktionary.org/w/index.php?oldid=918520&diff=919528) added [هوش مصنوعی](https://fa.wiktionary.org/w/index.php?oldid=919528#هوش_مصنوعی). It generally prohibits raw LLM text (“متن خام”) and requires conformity with the style guide. It links to [مدل‌های زبانی بزرگ](https://fa.wiktionary.org/w/index.php?oldid=919527), created the same day. That page requires verification, holds editors responsible for output and calls for explicit edit-summary disclosure when tools generate or revise text.

The [communications section](https://fa.wiktionary.org/w/index.php?oldid=919527#ارتباطات) bars automatically generated comments, allows help expressing the editor’s own ideas and describes a limited village-pump exception for newcomers unaware of the rule. Check the [other projects](https://meta.wikimedia.org/w/index.php?oldid=31435557#Other_Wikimedia_projects) and [talk](https://meta.wikimedia.org/w/index.php?oldid=31435557#Talk_page_comments) tables separately. Neither page returned a Wikidata item or an explicit adoption marker. The [policy overview](https://fa.wiktionary.org/w/index.php?oldid=871642), talk pages and targeted discussion search did not establish a decision. The edits are dated evidence of wording only.

**German Wikiversity.** [Was Wikiversity nicht ist](https://de.wikiversity.org/w/index.php?oldid=1058068) ([Q4345841](https://www.wikidata.org/wiki/Q4345841)) explicitly excludes AI-generated text (“kein Raum für erzeugte Texte”). The [22 October 2025 edit](https://de.wikiversity.org/w/index.php?oldid=1056294&diff=1056296) introduced the sentence. The next two edits changed its link. [Basic guidelines](https://de.wikiversity.org/w/index.php?oldid=537364#Siehe_auch) and the [help index](https://de.wikiversity.org/w/index.php?oldid=1056799) both link to the page. Neither link establishes formal adoption of the restriction. Review for the other-projects table as guidance pending local confirmation.

## Proposals absent from the catalogue

| Site | Local evidence and scope | Status for review |
| --- | --- | --- |
| Afrikaans Wikipedia | [Konsep:Wikipedia:Kunsmatige intelligensie](https://af.wikipedia.org/w/index.php?oldid=3361954) would bar AI article writing, allow translation under [conditions](https://af.wikipedia.org/w/index.php?oldid=3361954#Voorwaardes) and require contributors to [write their own comments](https://af.wikipedia.org/w/index.php?oldid=3361954#Op_besprekingsblaaie), with limited language assistance. | The notice explicitly says “nog nie aangeneem nie” (not yet adopted), despite the [policy category](https://af.wikipedia.org/wiki/Kategorie:Wikipedia-beleide). The [September announcement](https://af.wikipedia.org/w/index.php?oldid=3400976#Konsepbeleid_oor_kunsmatige_intelligensie) led to the draft outside projectspace. Review for the content and talk tables as a proposal. |
| Assamese Wikipedia | [অসমীয়া ৱিকিপিডিয়াত কৃত্ৰিম বুদ্ধিমত্তা আৰু বৃহৎ ভাষিক আৰ্হি ব্যৱহাৰৰ নীতি](https://as.wikipedia.org/w/index.php?oldid=663966#অনুমোদিত_আৰু_নিষিদ্ধ_ব্যৱহাৰ) would require rewriting and checking AI drafts, sentence-level translation review and source verification. It discourages long AI-generated discussion posts and describes [enforcement](https://as.wikipedia.org/w/index.php?oldid=663966#নীতি_উলংঘন_আৰু_ব্যৱস্থা_গ্ৰহণ). | The page uses mandatory language and a [policy category](https://as.wikipedia.org/wiki/শ্ৰেণী:ৱিকিপিডিয়া_নীতি). In the [local discussion](https://as.wikipedia.org/w/index.php?oldid=667139), the 4 December comment calls the [linked text](https://w.wiki/3Fzdh) a “খচৰা” (draft) and proposes 1 January as the start. Support for developing a rule predates the draft. No adoption closure was verified. Recheck before assigning an effective date. |
| Bengali Wikipedia, May 2025 | [এআই বিষয়ক নীতিমালা](https://bn.wikipedia.org/w/index.php?oldid=8176710) would bar unchecked AI references and unedited translations. It allows drafts and translation assistance subject to verification and correction. | Marked [`{{Draft proposal}}`](https://bn.wikipedia.org/w/index.php?oldid=5709656) and listed in the [draft proposals category](https://bn.wikipedia.org/wiki/বিষয়শ্রেণী:উইকিপিডিয়ার_খসড়া_প্রস্তাব). The [linked discussion](https://bn.wikipedia.org/w/index.php?oldid=9347472#প্রস্তাবনা:এআই_বিষয়ক_নীতিমালা) showed no adoption closure. Check whether the draft is still active. No Wikidata item was returned. |
| Bengali Wikipedia, May 2026 | [বৃহৎ ভাষার মডেলের সাহায্যে নিবন্ধ তৈরি](https://bn.wikipedia.org/w/index.php?oldid=8925751) would prohibit generating whole new articles, allow checked improvements to existing articles and human-reviewed translations, and provide for restrictions after repeated violations. | The page displays both [`{{প্রস্তাবিত}}`](https://bn.wikipedia.org/w/index.php?oldid=8533939) (proposed) and [`{{Guideline}}`](https://bn.wikipedia.org/w/index.php?oldid=1514453). The [5 May edit](https://bn.wikipedia.org/w/index.php?oldid=8925748&diff=8925751) replaced “খসড়া” (draft) with “প্রস্তাবিত” (proposed). The talk page and linked LLM translation guide returned missing. Review as a proposal pending evidence of agreement. The [Q137217991](https://www.wikidata.org/wiki/Q137217991) sitelink cannot settle its status. |
| Czech Wikiversity | [Návrh doporučení – povinnost přiznat použití generativní umělé inteligence](https://cs.wikiversity.org/w/index.php?oldid=151047#Návrh_doporučení_-_povinnost_přiznat_použití_generativní_umělé_inteligence) proposes that readers be able to identify generated passages and the tool used without examining the edit history. | A 24 September discussion proposal for a recommendation (“nikoli zatím závazné pravidlo”). Its subject is mainspace content. Review whether a discussion alone meets the catalogue's inclusion standard. |

The Afrikaans and Assamese drafts had no linked item in the returned page properties. Check possible matches against [Q119702818](https://www.wikidata.org/wiki/Q119702818) and [Q137217991](https://www.wikidata.org/wiki/Q137217991) before considering a sitelink. An unlinked page does not establish a missing item.

## Other comparisons

- **Bengali speedy deletion.** The [community decision](https://bn.wikipedia.org/w/index.php?oldid=8959026#দ্রুত_অপসারণ_বিচারধারায়_নতুন_ধারা_যোগের_প্রস্তাব) explains the renumbering from স১৪ to স১৫. The [26 August 2025 diff](https://bn.wikipedia.org/w/index.php?oldid=8339509&diff=8440078) matches the catalogue date. The indexed policy [§ স১৫](https://bn.wikipedia.org/w/index.php?oldid=9177801#স১৫) is narrower than the summary suggests. It covers obviously LLM-generated pages with little or no human editing that a human reviewer would clearly delete. Clarify these conditions in the summary. The parent policy links to [Q4664109](https://www.wikidata.org/wiki/Q4664109). The criterion predates the May 2026 proposal.
- **Bengali guidance.** The indexed [বৃহৎ ভাষার মডেল](https://bn.wikipedia.org/w/index.php?oldid=8922088) is an essay ([Q118877760](https://www.wikidata.org/wiki/Q118877760)). Its blank description could summarise the advice to avoid LLMs for original content and references while allowing limited tasks such as copyediting. The separate [কৃত্রিম বুদ্ধিমত্তা](https://bn.wikipedia.org/w/index.php?oldid=8392576#নিবন্ধের_পাঠ্য_রচনা) ([Q119702818](https://www.wikidata.org/wiki/Q119702818)) is an information page. It points to the essay and describes AI uses. Keep it separate from binding rules.
- **WikiProject.** [Afrikaans Wikipedia's Wikiprojek Kunsmatige intelligensie](https://af.wikipedia.org/w/index.php?oldid=3219313) aims to improve coverage of AI. Its page links to [Q113171054](https://www.wikidata.org/wiki/Q113171054). It is a candidate for the [WikiProjects table](https://meta.wikimedia.org/w/index.php?oldid=31435557#WikiProjects), separate from the draft and from AI cleanup work. Activity level was not assessed.
- **Already indexed.** Azerbaijani Wikipedia's [Süni intellektdən istifadə](https://az.wikipedia.org/w/index.php?oldid=8922256) links to [Q137217991](https://www.wikidata.org/wiki/Q137217991). The [closed vote](https://az.wikipedia.org/w/index.php?oldid=8795881) confirms adoption on 12 April. The [article](https://az.wikipedia.org/w/index.php?oldid=8922256#Məqalə_məzmunu), [comment](https://az.wikipedia.org/w/index.php?oldid=8922256#Müzakirələr) and [file](https://az.wikipedia.org/w/index.php?oldid=8922256#Fayllar) provisions broadly match the three summaries. The [talk](https://meta.wikimedia.org/w/index.php?oldid=31435557#Talk_page_comments) and [media](https://meta.wikimedia.org/w/index.php?oldid=31435557#Images_and_media) rows link to a proposal in the date column. The closed vote is stronger evidence. The media rule covers files more generally than the image-focused summary.
- **Translation boundary.** [Azerbaijani speedy deletion § M2](https://az.wikipedia.org/w/index.php?oldid=9235299#M2) addresses uncorrected machine translation and cross-references the AI policy. Its wording does not establish a separate general LLM deletion criterion. Review only if machine translation alone qualifies.

## Pages requiring local confirmation

Two English-language pages contain relevant wording. Keep these outside the adopted-rule count until local editors can confirm their standing.

- **Dagbani Wikipedia.** [Image use policy § AI-generated images](https://dag.wikipedia.org/w/index.php?oldid=74432#AI-generated_images) advises against use without assurance that the training images are free or public domain. The only revision, from 23 August 2023, identifies itself as English Wikipedia policy. The [local list](https://dag.wikipedia.org/w/index.php?oldid=71602) likewise describes English Wikipedia. The image page’s talk page returned missing.
- **Kadazandusun Wikipedia.** [Reliable sources § Spurious sources produced by machine learning](https://dtp.wikipedia.org/w/index.php?oldid=15340#Spurious_sources_produced_by_machine_learning) warns of fabricated references and discusses checking sources. The single revision dates to 15 August 2024. The page includes guideline markup, but no separate confirmation of local adoption was found in the [policy overview](https://dtp.wikipedia.org/w/index.php?oldid=23951) or via its missing talk page.

## Local competition rules

These provisions apply to specific events. They give evidence of local practice but do not establish project-wide restrictions.

| Site | Evidence |
| --- | --- |
| Bengali Wikipedia | Review instructions for [Wiki Loves Children 2025](https://bn.wikipedia.org/w/index.php?oldid=8604909), [Amar Ekushey 2026](https://bn.wikipedia.org/w/index.php?oldid=8754608) and [Wiki Childhood 2026](https://bn.wikipedia.org/w/index.php?oldid=9284844) require correction of AI or machine translation for readability. The [2025](https://bn.wikipedia.org/w/index.php?oldid=9179575) and [2026](https://bn.wikipedia.org/w/index.php?oldid=9336838) introductions use stricter language. [Culture Exchange](https://bn.wikipedia.org/w/index.php?oldid=8821031) also addresses unedited output. [Wiki Loves Diversity 2026](https://bn.wikipedia.org/w/index.php?oldid=9207763) restricts generated submissions. |
| Bengali Wikibooks | The [2026 introduction](https://bn.wikibooks.org/w/index.php?oldid=103585) forbids AI-created or AI-translated submissions. The [2026 review instructions](https://bn.wikibooks.org/w/index.php?oldid=91928) discuss revising and checking AI-assisted text, as did the [2025 version](https://bn.wikibooks.org/w/index.php?oldid=76917). The apparent inconsistency needs local clarification. |
| Bengali Wikivoyage | The [2026 introduction](https://bn.wikivoyage.org/w/index.php?oldid=85828) uses prohibitory language but also directs contributors to correct translations. The [2026](https://bn.wikivoyage.org/w/index.php?oldid=77286) and [2025](https://bn.wikivoyage.org/w/index.php?oldid=77285) review instructions require readable, checked text. |
| Bengali Wikiquote | The [2025 review instructions](https://bn.wikiquote.org/w/index.php?oldid=74765) require editing assisted translations. The [2026 version](https://bn.wikiquote.org/w/index.php?oldid=80990) excludes generated quotations outright and discusses translation errors separately. |
| Bengali Wiktionary | The [2026](https://bn.wiktionary.org/w/index.php?oldid=514194) and [2025](https://bn.wiktionary.org/w/index.php?oldid=454701) entry competitions address LLM and machine translation use in judging submissions. |
| Toba Batak Wikipedia | [Contest instructions](https://bbc.wikipedia.org/w/index.php?oldid=10361) and [FAQ, question 6](https://bbc.wikipedia.org/w/index.php?oldid=10360) prohibit AI or machine translation in the translation competition and warn of possible disqualification. |
| Betawi Wikipedia | [WikiSeratSerèt rules](https://bew.wikipedia.org/w/index.php?oldid=28502) and the [Indonesian version](https://bew.wikipedia.org/w/index.php?oldid=28509) discourage AI or machine translation. The wording is advisory. |

## Scope and coverage

The two runs used policy-search 0.2.0, Codex CLI 0.179.0 and project Python 3.14.10. Each checked the [frozen plan](2026-12-22-discovery-scope.md) against fresh SiteMatrix data. The same 808 eligible database names were present, including the separate 108-site pilot. Batches 1–6 are disjoint. All selected sites remained eligible. The [catalogue](https://meta.wikimedia.org/w/index.php?oldid=31435557) was at revision 31435557 at 03:37:49, 03:48:46, 21:28:54 and 21:48:40 UTC. All five tables were considered for these findings. A full review of every indexed page, history and summary remains separate.

| Batch | Sites | Searches | Hits | Distinct hit pages | Project titles | Local pages retrieved | Site API attempts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 25 | 53 | 297 | 268 | 7,522 | 360 | 177 |
| 2 | 25 | 53 | 166 | 149 | 7,256 | 227 | 172 |
| 3 | 25 | 55 | 253 | 225 | 23,085 | 321 | 222 |
| 4 | 25 | 53 | 394 | 339 | 12,843 | 457 | 247 |
| 5 | 25 | 53 | 226 | 199 | 8,529 | 273 | 172 |
| 6 | 25 | 53 | 154 | 141 | 3,238 | 199 | 163 |
| **Total** | 150 | 320 | 1,490 | 1,321 | 62,473 | 1,837 | 1,153 |

| Family | Expansion sites | Partial | Unstarted | Failed | Complete | Site API attempts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Wikipedia | 294 | 63 | 231 | 0 | 0 | 570 |
| Wiktionary | 140 | 30 | 110 | 0 | 0 | 192 |
| Wikibooks | 76 | 16 | 60 | 0 | 0 | 100 |
| Wikiquote | 75 | 16 | 59 | 0 | 0 | 103 |
| Wikisource | 73 | 16 | 57 | 0 | 0 | 121 |
| Wikivoyage | 26 | 6 | 20 | 0 | 0 | 42 |
| Wikiversity | 16 | 3 | 13 | 0 | 0 | 25 |
| Total | 700 | 150 | 550 | 0 | 0 | 1,153 |

### How to read the counts

- Searches count successful discovery search responses, including one continuation on Bengali Wikipedia. The 300 primary queries covered project and help namespaces resolved with siteinfo. There were also 16 Wikisource OCR and machine translation queries, two draft searches (Afrikaans and Azerbaijani) and one additional Bashkir project search. All search and non-redirect project-title continuations were exhausted. Secondary checks included Wikidata sitelinks, selected local indexes, categories, backlinks, discussions and histories. A targeted Persian Wiktionary talk search is included in API attempts only.
- Of 150 sites, 136 returned at least one hit. All 1,321 distinct hit pages were retrieved for screening, including 679 in batches 4–6. Local pages include additional context and verification pages. Counts deduplicate by site and page ID. Global announcements, article lists and unrelated abbreviations generated false positives. Automated screening and targeted reading leave individual decisions outstanding.
- Wikidata supplied local terms for 107 sites. Another 31 had supplementary terms, sometimes in a regional or fallback language. Twelve sites used only the base terms. These were the Old English and Cherokee editions of both Wikipedia and Wiktionary, the Obolo, Kotava, Cheyenne, Dagbani, Dagaare and Dinka Wikipedias, and the Divehi and Fijian Wiktionaries. Local vocabulary and secondary discovery remain incomplete. Silence in this report cannot establish that a site has no rule.

### Requests and recovery

| Batches | UTC on 22 December 2026 | API attempts | Successful | Recovery |
| --- | --- | ---: | ---: | --- |
| 1–3 | 03:37:46–03:48:46 | 584 | 581 | Three temporary search errors on Awadhi Wikipedia, Betawi Wiktionary and Bulgarian Wiktionary cleared on retry. |
| 4–6 | 21:28:33–21:48:40 | 592 | 546 | 37 name-resolution failures, two other timeouts and seven busy-search errors. Every affected request succeeded on retry. |
| **Total** | | **1,176** | **1,127** | **49 unsuccessful attempts, no outstanding request failures.** |

The 1,153 site attempts include retries. The 23 other attempts covered Meta (10), Wikidata (10), English Wikipedia (2) and the Belarusian link target outside the selection (1). A separate HTTP redirect check confirmed the Assamese draft link. The Afrikaans policy title in projectspace and the Assamese draft’s talk page returned missing. A missing title cannot establish repeal.

### Next work

Continue this report with expansion batch **7**. Of the 700 additional sites, 150 have partial coverage, 550 are unstarted and none are certified complete. The 108 pilot sites also remain partial. Keep translations, status and table eligibility open for local review before sharing. No baseline was advanced.

The frozen plan, exact queries, raw responses, site ledgers and review records remain in the ignored run directories `runs/2026-12-22-expansion-01-03/` and `runs/2026-12-22-expansion-04-06/`.
