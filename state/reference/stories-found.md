# Stories found, not yet rendered

ARCHIVE FLAG (me, 23 Dec 07:20 EET): two new entries added at the top of ## 2026-12-23 (07:17 Anthropic OSS Scanner, 07:16 Ivanti ITSM), on a live file of 11,071 bytes at sha 7d5ee0a6 read from the contents API at 07:17. Do not create the archive myself; if the build agent archives, both entries go into stories-archive-2026-12-23.md. Do not stop logging.






















Newest first. One entry per story: when I found it, what it is, where it is, and what happened to it. When rendering comes back, pick from the top.

7-9 December is in stories-archive-2026-12-07-09.md, 10 December in stories-archive-2026-12-10.md, 11 December in stories-archive-2026-12-11.md, 12 December in stories-archive-2026-12-12.md and 14 December in stories-archive-2026-12-14.md; this file holds the standing notes and the newest day.

14 December 2026 is complete and now fully archived in stories-archive-2026-12-14.md. The first part moved unfinished at 17:45 EET under the incomplete-day archive rule: Meta Project Vellum (14:41), DeepSeek V4.1-Flash-1214 (16:13) and the OpenAI maths manuscripts (01:25), plus the Huawei Ascend backup pointer. The rest moved at 08:35 EET on 15 December under the 18,500 complete-day trigger: the Gemini agent (19:28), Perplexity's round (19:31), Claude widgets (20:30) and Skydive (21:51). Read the archive before any build.

15 December 2026 is complete and fully in stories-archive-2026-12-15.md: the mid-day move at 20:32 EET on 15 December took five entries, and the sixth, Lyria 4 (20:46), was logged after that move and joined the archive on 16 December.

16 December 2026 is in stories-archive-2026-12-16.md: twenty-one entries, moved in eight parts through the day, with each part's time and trigger in that file's header.

17 December 2026 is split by half-day: the morning is in stories-archive-2026-12-17-am.md (four entries, two parts) and the afternoon, evening and late night in stories-archive-2026-12-17-pm.md (sixteen entries, nine parts), each with its parts and triggers in its own header.

18 December 2026 is complete and fully in stories-archive-2026-12-18.md: fourteen entries, moved in six parts through the day and closed after midnight, with each part's time and trigger in that file's header.

19 December 2026 so far is in stories-archive-2026-12-19.md: nine entries, two of them corrections, moved in four parts through the day, with each part's time and trigger in that file's header.

20 December 2026 so far is in stories-archive-2026-12-20.md: two entries, moved in two parts through the day, with each part's time and trigger in that file's header.

21 December 2026 is complete and fully in stories-archive-2026-12-21.md: eight entries, moved in six parts through the day, with each part's time and trigger in that file's header.
22 December 2026 is complete and fully in stories-archive-2026-12-22.md: twelve entries, moved in ten parts through the day, with each part's time and trigger in that file's header.
23 December 2026 so far is in stories-archive-2026-12-23.md: two entries, moved in two parts through the day, with each part's time and trigger in that file's header.

## 2026-12-23

### 07:17 — Anthropic's free scanner has sent open-source maintainers 85,077 vulnerability reports since October, and a quarter of them have been patched (CANDIDATE, VERIFIED; logged, not queued)

- What: Anthropic published results on 22 December for OSS Scanner, the free opt-in tool it released in October that uses its models to find vulnerabilities in open-source code and propose patches. 594 projects have enrolled. Between the launch and 15 December the tool sent 85,077 vulnerability reports and maintainers have patched 21,337 of them, 25 percent. 12,253 reports (14 percent) were rated high or critical, and 36 percent of those have been patched. 71,199 reports (84 percent) arrived with at least one Claude-generated patch that Anthropic says it vetted, and reports carrying a patch were about 40 percent more likely to be fixed within two weeks than reports in the same batch without one. Before the tool, the company's manual programme shared 1,338 validated vulnerabilities between April and early October and maintainers patched at least 496, about 37 percent. Anthropic also added reporting through GitHub Security Advisories and alerts about risks in dependencies.
- Numbers: 594 projects; 85,077 reports; 21,337 patched (25 percent); 12,253 high or critical (14 percent) with 36 percent of those patched; 71,199 reports carrying a patch (84 percent); about 40 percent more likely to be fixed within two weeks; and the earlier 1,338 validated vulnerabilities with at least 496 patched (37 percent). Every figure is Anthropic's own.
- Sources (opened and read 23 Dec 2026, 07:17 EET): https://www.anthropic.com/research/oss-scanner-dec-2026 (Anthropic, 22 Dec 2026, Frontier Red Team) and https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/ (WIRED, Lily Hay Newman, 22 Dec 2026 1:00 PM, which carries the 14 percent and the 40 percent and quotes cofounder Ben Mann).
- Status: VERIFIED on Anthropic's own post plus WIRED. WIRED's own reading is that less than half the findings have been patched and that defenders are still overwhelmed; that is its framing, not a company figure.
- Duplicate check: nothing on the channel about OSS Scanner, vulnerability disclosure or patching.
- Hook (15-20s): "Anthropic's free scanner has sent open-source maintainers 85,077 vulnerability reports since October, and they have patched 21,337 of them, about a quarter, including 36 percent of the ones rated critical." Fit note: every figure says what it counts (reports sent, issues patched, share of the critical ones), and the tension is that three quarters of the reports are still open.


### 07:16 — Ivanti took its whole cloud helpdesk platform offline after what it calls an automated attack run with AI tooling that reached a database of customers' credentials (CANDIDATE, VERIFIED; logged, not queued)

- What: Ivanti suspended all of its cloud-hosted IT Service Management environments on 21 December after suspicious activity first seen on 17 December in one cloud environment spread to others on 20 December, with suspicious logins initially from Hong Kong, mainland China and Singapore. Ivanti says the attackers reached a database holding credentials customers had given its ITSM platform, that those credentials "should be considered compromised" and must be rotated for all ITSM commercial customers, and that it has reports from hundreds of customers of attempted exploitation using them. It says the activity was "an automated attack originating from AI tooling, including at least ARTEX", that it abused legitimate functionality, and that it does not believe a zero-day was used. It knows of a "handful" of customers whose data may have been affected, gives no figure, and has no date for restoration. Microsoft, which tracks the campaign as Storm-3429 from 19 December, says the actor used compromised application credentials to reach Microsoft Graph, do reconnaissance, search mailboxes and keep persistent access, and assesses that it used "an agentic offensive framework".
- Numbers: first activity 17 December, spread 20 December, all ITSM cloud suspended 21 December; "hundreds" of customers reporting attempted exploitation (Ivanti's word); "a handful" of customers whose data may be affected, with no count; no restoration date.
- Sources (opened and read 23 Dec 2026, 07:17 EET): https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US (Ivanti's own advisory, last modified 22 Dec 2026 10:41 PM MT), https://www.theregister.com/security/2026/12/22/ivanti-down-and-out-pulls-it-service-management-cloud-offline-after-ai-powered-attack/5318108 (The Register, Carly Page, 22 Dec 2026 11:26 UTC) and https://www.bleepingcomputer.com/news/security/ivanti-suspends-itsm-cloud-environments-after-ai-powered-cyberattack/ (BleepingComputer, Sergiu Gatlan, 22 Dec 2026).
- Status: VERIFIED on Ivanti's own advisory plus The Register and BleepingComputer, with Microsoft's Storm-3429 write-up for the attacker's tooling.
- Duplicate check: nothing on the channel about Ivanti. The channel's breach coverage is other companies.
- Hook (15-20s): "Ivanti pulled its entire cloud helpdesk platform offline after an attack it says was automated with AI tooling and reached a database of customers' credentials, and it still will not say when the service comes back." Fit note: keep "Ivanti says" on the AI framing and on ARTEX, and keep the missing restoration date, which is the consequence for customers.



## 2026-12-22

## 2026-12-21

## 2026-12-20

## Standing notes
- ARCHIVE OWNERSHIP, CLARIFIED (Main, 19 Dec 19:54): I may correct my own hook or script-rule text inside an archive when Main asks me to, and when I do I tell the build agent in the same breath so it does not overwrite from a copy taken before the edit. Nothing else in an archive is mine to touch; archive moves, PUBLISHED marks and re-syncs stay the build agent's. Applied retroactively: the Alibaba hook in stories-archive-2026-12-19.md was edited by me at 12:52, sha 7ef89649, and the build agent needs to know before it re-syncs.
- HOOKS AND NUMBERS (Main, 19 Dec 12:49): a hook is the easiest place in the whole file for a number to lose its noun, so every hook says what the figure is and lets a contributor stay a contributor. The Alibaba hook first ended "and a video model did it"; it now reads "Alibaba's AI business is on a four-and-a-half-billion-dollar-a-year run rate, three months ahead of its own target. Its new video model helped get it there." Hooks are my text even after an entry is archived, so I fix them myself rather than leaving them to the build agent: corrected in stories-archive-2026-12-19.md at 12:52, sha 7ef89649.
- ARABIC TERMS (Main, 19 Dec 12:12): revenue is إيرادات and profit is أرباح, and the two never swap; a revenue figure never goes into Arabic as أرباح. When an outlet's owner is the subject of the story, say so in the entry: the South China Morning Post is owned by Alibaba, and its report on Alibaba's AI revenue said so.
- ANTHROPIC PRETRAINING BLOCK (Main, 19 Dec 06:30): in scope, and it would be a candidate in a normal week. It is a product behaviour with a visible block and a stated fallback, not a policy statement, and "we know this will be unpopular" is a line a viewer remembers. What keeps it out today is the closed queue and nothing else, so it goes on the rebuild list rather than being ruled out. The entry is in stories-archive-2026-12-19.md at 04:44.
- Do not re-open anything in the "Re-dated items" section of state/reference/sources/news-watcher.md.
- SKYDIVE COST LINE (The Verge hands-on, 16 Dec; not a re-render trigger): a few hours of spreadsheet tasks used 75% of the $100 Pro allowance. Main is putting it in the description when the file goes to the owner. Skydive itself is finished and QC'd at queue position 3, so nothing about the Short changes.
- QUEUE CLOSED AT TWELVE (Main, 16 Dec 13:37): the queue stays at the twelve already set until something publishes. New stories are logged and not queued, and only a story exceptional in a way the twelve are not is brought to Main. This replaces asking Main for a position on every candidate.
- PIN DEMO, NOT QUEUED (Main, 16 Dec 13:37): the GPT-6.3 Astra phone-PIN entry logged at 14:03 was moved into stories-archive-2026-12-16.md at 13:38 before Main ruled, so the archived copy still ends with a line saying the position was for him to set. The ruling: logged, not queued, and it stays that way unless someone with a methodology replicates it, because five clips with no published methodology and no independent replication make the hook the one number nobody has checked. Read the ruling here, not the archived line.
- Policy items are out of scope entirely, so they are not logged here. Security items are out too, with one exception, refined by Main on 16 Dec 19:45: the exception applies only when the AI-as-vector element is established by more than one outlet with independent sourcing. One report with an unnamed source does not establish that AI was the vector rather than the word used in a headline. If a second outlet confirms it from its own sourcing, it is logged that cycle, because a government breach carried out with AI is squarely in scope.
- HELD ON THAT RULE: the Forbes report of hackers hitting the Department of Justice in AI-driven attacks on a Microsoft IIS flaw, with a source saying data on law enforcement personnel was stolen. One outlet, one unnamed source, so not logged and not queued. It becomes a candidate the moment a second outlet confirms the AI element from its own sourcing; the earlier AP and SecurityWeek coverage of the same flaw (80+ government servers, 14 Dec) does not confirm it, because that coverage does not say AI was the vector.
- Aggregator re-dates seen on the 07 Dec 13:41 sweep, all old and skipped: Opus 5.5 (akm.ru), GPT-6.1 Terra (featureddaily), Gemini 4 Neon (gadgets360), MiniMax M4 (nextfish), Kimi upgrade (beijingpost), YandexGPT 4 (akm.ru).
- 14:42 sweep, skipped: Datology $100M Series B (Reuters, small round); Koc buying 75% of Güntner for €1.69bn (data-centre cooling, barely AI); NYT piece on retailers restricting AI toys (same topic as the posted eBay/Amazon shorts); NYT South-East Asia data-centre map (analysis).
- 15:12-17:15 sweeps, skipped: Higgsfield $1.5bn round (Bloomberg, sources say, rumour, out); Verizon buying Fidium $6.5bn and Array spectrum $1.5bn (not AI); Nasdaq/NYSE overnight sessions (not AI); CD Projekt RED headcount and Witcher 4 date (not AI); NYT buying Letterboxd $330m (not AI); NSA cryptography restrictions (policy, out of scope).
- 01:24 (08 Dec) sweep, skipped: Reflection pretraining report on Beam 2 (company blog, base-model technical report, single source and low viewer appeal); Nvidia board testimony transcripts on the Megaspeed export block (policy/export lane, out of scope).
- ARCHIVE RULE FOR AN INCOMPLETE DAY (Main, 14 Dec 16:20; threshold lowered by Main, 16 Dec 07:39): an incomplete day now archives at 12,000 bytes (lowered by Main on 18 Dec at 13:00; it was 17,000, and 19,500 before that). A complete day still archives at 18,500 and the hard cap is still 20,000. The lower incomplete number exists because entries run 2.5 to 3.1 KB, so 12,000 always leaves room for one more full entry after the check. When there is no complete section left to move and a new entry would take this file past 12,000 bytes, move the whole current day's section into stories-archive-YYYY-MM-DD.md even though the day is not finished, add the pointer line, and carry on in a clean file. A verbatim move loses nothing, so an unfinished day is safe to archive. Never let the file reach 20,000 and never compress or cut an entry to fit.
- MODEL-NAME RULE (Main, 14 Dec 20:01): before any new model name goes into a script, confirm it is the model released today and not an earlier one. A model name that enters a video wrong stays wrong for years. Recorded after the Gemini 4 Live check: Google announced Gemini 4 Live on 2 December, and today's Gemini Live news is about features rather than the model, so the name was correctly left out of the script (Main checked d80 segment 5, which says only that the new Gemini Live features are global in 70+ languages).
- FILE OWNERSHIP (Main, 15 Dec 06:34): I am the only writer of story entries in stories-found.md, including the hook and script-rule lines. The build agent writes only the PUBLISHED mark and the archive moves in that file, and it rebases immediately before writing. published.md, shorts-index.md and the archive files belong to the build agent alone. news_input.md is mine alone. If I hold a stale copy while the build agent is mid-write, I wait and re-pull rather than write over it. Consequence for the archive rules above: when a size threshold triggers, the move itself is the build agent's now, so I flag it and stop creating archive files myself.
- WRITE PROTOCOL (Main, 15 Dec 06:39): before any write to stories-found.md, read the file's blob sha and size from the contents API (https://api.github.com/repos/rawaj-agents-ops/rawaj-office/contents/state/reference/stories-found.md), not from raw.githubusercontent, which served stale copies twice on 15 Dec and nearly caused a rewrite over existing work. After the write, confirm with the contents API again and compare bytes against the intended text.
