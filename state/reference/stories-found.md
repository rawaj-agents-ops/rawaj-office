# Stories found, not yet rendered

ARCHIVE FLAG (me, 24 Dec 06:35 EET): one new entry added at the top of ## 2026-12-24 (06:35 OpenAI's full EIM-1 report), on a live file of 11,262 bytes at sha 538152f6 read from the contents API at 06:34; the build agent had already archived the 02:05 SK Hynix entry. Do not create the archive myself. Do not stop logging.






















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
23 December 2026 is complete and fully in stories-archive-2026-12-23.md: eight entries, moved in seven parts through the day, with each part's time and trigger in that file's header.
24 December 2026 so far is in stories-archive-2026-12-24.md: three entries, moved in three parts through the day, with each part's time and trigger in that file's header.

## 2026-12-24

### 09:45 (24 Dec) — Symbolic Software's review of Anthropic's 222 Claude-written cryptography notes says the Lean proofs promise more than the theorems establish

- What: Symbolic Software published "Making sense of Anthropic's crypto dump" on 23 December, a review of the 222 cryptography notes Anthropic released written by Claude, most of them backed by Lean 4 formalisations. The firm says it went through all 222 and picked apart the ten worst cases, finding that the "proved in Lean" labels promise more than the theorems establish. Its readings include Note 000007, the ML-DSA formalisation, where no Lean theorem bounds the total running time of the reductions and the note's own documentation records a quantum cost of up to 2^165 field multiplications, 2^167 for ML-DSA-87; the Sylvanite password-based OPRF, which is vacuous after 2^16.3 sessions, about 80,700 logins, with a 62.5-kilobyte client request; and the modified FAEST scheme, whose Lean work covers 519 statements with unforgeability assumed for seven hashes. It calls the pattern verification theatre, a term from its own earlier work on proofs that pass without covering real-world guarantees.
- Numbers: 222 notes reviewed, ten cases picked out; 2^165 field multiplications as the quantum cost recorded in Note 000007, 2^167 for ML-DSA-87; 2^16.3 sessions, about 80,700 logins, before the Sylvanite OPRF is vacuous; a 62.5-kilobyte client request; 519 Lean statements in the modified FAEST scheme, with unforgeability assumed for seven hashes.
- Sources (opened and read 24 Dec 2026, 09:50 EET): https://symbolic.software/blog/ (Symbolic Software's blog index, where the review is listed on 23 Dec 2026 as "Making sense of Anthropic's crypto dump"); https://techbytes.app/posts/making-sense-of-anthropics-crypto-dump/ (a summary carrying the note-by-note figures). The summary is a reading of the same review, not an independent second outlet.
- Status: VERIFIED as a published review, framed as Symbolic Software's reading. It does not say the notes are wrong; it says the labels promise more than the theorems establish. Every figure above is the review's reading of the notes' own documentation, not a number Anthropic has confirmed.
- Duplicate check: this is the first independent technical review of the Anthropic crypto-notes story logged on 23 December, now in stories-archive-2026-12-23.md, part two. It is a third guard on that entry rather than a separate story: if that story ever runs, the script must not present "proved in Lean" as settled and should carry one line that an independent review found the claims overstated.
- Hook (15-20s): "Symbolic Software went through all 222 of Anthropic's Claude-written cryptography notes and says the proofs do not back the headlines: one note's own documentation records a quantum cost of up to 2 to the 165 field multiplications, and a password scheme falls apart after about 80,700 logins. It calls it verification theatre."


## 2026-12-23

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
