# Stories found, not yet rendered

ARCHIVE FLAG (me, 22 Dec 23:10 EET): the build agent moved the 22:10 METR assessment entry into stories-archive-2026-12-22.md, so the live file was 10,868 bytes with the 2026-12-22 section empty when I pulled it at 23:06. This write adds two entries at the top of 2026-12-22, newest first: the Grammarly and Superhuman settlement at 23:10 (PARTLY: the figure is the NYT's reading of the filings) and OpenAI's safety-case update at 23:05. Do not create the archive myself. Do not stop logging.




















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
22 December 2026 so far is in stories-archive-2026-12-22.md: ten entries, moved in nine parts through the day, with each part's time and trigger in that file's header.

## 2026-12-22

### 23:10 — Superhuman agreed to pay $3M to $3.5M to settle the suit over Grammarly's AI "expert review", which used writers' names without permission (CANDIDATE, PARTLY; logged, not queued)

- What: The authors suing Grammarly's parent company disclosed the terms of a proposed class-action settlement on 22 December, according to the New York Times. Superhuman would pay between $3 million and $3.5 million, likely divided among tens of thousands of authors after lawyers' fees and administrative costs, and the settlement needs a federal judge's approval; the docket confirms the parties told the court on 7 December they were finalising a settlement and that a motion for preliminary approval was due on 22 December. The case is about Grammarly's "expert review" feature, which offered writing suggestions presented as coming from named journalists, scholars and authors, with a note that the advice was "inspired" by them. Julia Angwin, the initial named plaintiff, said she hopes the settlement sets a precedent that consent and compensation are not optional when a person's name is used for profit. Neil deGrasse Tyson and the editor Benjamin Dreyer later joined. Grammarly disabled the feature after Wired described it in March.
- Numbers, from the NYT's account of the filings: $3 million to $3.5 million proposed; about 802,000 expert review sessions while the tool was live, featuring about 279,000 expert names, of which about 200,000 appeared only once or twice and about 4,500 appeared at least 100 times; Superhuman estimated the feature generated no more than $660,000 in revenue.
- Sources (opened and read 22 Dec 2026, 23:05 EET): https://dnyuz.com/2026/12/22/grammarly-and-authors-settle-lawsuit-over-a-i-tool/ (the New York Times piece by Noam Scheiber, syndicated, 22 Dec 2026); https://storage.courtlistener.com/recap/gov.uscourts.nysd.659486/gov.uscourts.nysd.659486.35.0.pdf (the docket entry confirming the settlement is being finalised and that a preliminary approval motion was due on 22 December).
- Status: PARTLY. The settlement's existence is confirmed by the New York Times and the court docket, but the dollar range comes from the NYT's reading of the filings and I have not seen a second outlet report it. Do not send it as ready until a second outlet carries the figure or the preliminary approval filing is public.
- Duplicate check: nothing on the channel about Grammarly or Superhuman. The Britannica-Anthropic and NYT-SpaceXSI Shorts are different suits.
- Hook (15-20s): "Grammarly's owner has agreed to pay 3 to 3.5 million dollars to settle a suit over an AI feature that gave writing advice in real authors' names without asking them, across about 279,000 names." Fit note: the money is the settlement range and the 279,000 is a count of names the feature used, both said as such, and "has agreed" is a proposed settlement awaiting a judge.

### 23:05 — OpenAI now requires an approved safety case for every research job that uses inference, and says the checks caught at least 41 pauses in model output from September to November (CANDIDATE, VERIFIED; logged, not queued)

- What: OpenAI published an update on its safety cases on 22 December. Every research job at OpenAI involving inference must now be covered by an approved safety case before it can run, and Control Room, its system for tracking model workloads across research infrastructure, enforces the requirement automatically. Each case answers three questions: how aligned the model checkpoints in the workload are, whether the workload's perimeter limits model egress for containment, and whether the model can be monitored during the run to detect unwanted behaviour. Cases are reviewed by research and safety leads, and where required by OpenAI's Safety Advisory Group and the Safety and Security Committee of the OpenAI Foundation's board. OpenAI says the rollout "came at a significant cost to the speed of our research", with researchers early on waiting for several approvals before running one experiment, and it published a redacted safety case for a recent frontier training run.
- Numbers, OpenAI's own: from September through November it documented at least 41 pauses in model output across its mainline frontier reinforcement-learning and post-training runs, 33 of them from failures of monitoring or other controls and eight from seven investigations into model behaviour. After its Navier-Stokes result of 8 September, obtained with on the order of 10,000 agents exchanging ideas on a shared message board, it paused all further research using agent fleets of that model two days later, from 10 September to 20 October, then resumed with a limit of 64 concurrent agents and raised it to 2,048 on 28 October under stricter monitoring. Reviewing a new safety case can take weeks.
- Sources (opened and read 22 Dec 2026, 23:05 EET): https://openai.com/index/openai-safety-cases-update/ (OpenAI's own post, 22 Dec 2026, with the three questions, the pause counts and the Navier-Stokes timeline); https://www.channelnewsasia.com/business/openai-mandates-safety-cases-inference-research-after-hugging-face-incident-6732771 (CNA carrying Reuters, 22 Dec 2026, which ties the rule to the August Hugging Face incident).
- Status: VERIFIED on OpenAI's own post, which counts alone under the primary-source exception, plus Reuters. Every figure is the company's own.
- Duplicate check: nothing on the channel about safety cases or Control Room. The EIM1 entry is OpenAI's misalignment report on internal agents, a different document, and the Hugging Face incident itself was not covered on the channel.
- Hook (15-20s): "OpenAI now requires an approved safety case before any research job that uses inference can run, and it says the checks caught at least 41 pauses in model output between September and November, 33 of them from monitoring failures." Fit note: the 41 and the 33 are counts of pauses and their cause, both labelled, and the 41 is OpenAI's own floor, so "at least" stays.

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
