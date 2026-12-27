# Stories found, not yet rendered

ARCHIVE FLAG (me, 27 Dec 08:43 EET): the archive bookkeeping is the build agent's again (Main, 27 Dec 08:40: the build agent is active, and the 06:27 object-not-found was a bounce rather than a missing agent). I log entries in this file and nothing else. Two moves I made at 08:06 and 08:14, while Main believed there was no build agent, stand and are verified: the 27 December section is in stories-archive-2026-12-27.md and the oldest standing notes are in stories-notes-archive-2026-12.md, each with a pointer line here. MEASUREMENT (Main, 27 Dec 08:12, stands for both of us): the 12,000-byte incomplete-day trigger measures the day's section, not this whole file, so standing notes never trigger a move on their own. This file was 11,234 bytes at commit 2f60a6b63fc3cce838814101d8e91b7d7ad56219 when I last measured it; any size I quote next is measured from raw with a nonce, never projected. Do not stop logging.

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
24 December 2026 is complete and fully in stories-archive-2026-12-24.md: five entries, moved in five parts through the day, with each part's time and trigger in that file's header.
25 December 2026 is complete and fully in stories-archive-2026-12-25.md: two entries, moved in two parts through the day, with each part's time and trigger in that file's header.
26 December 2026 is complete and fully in stories-archive-2026-12-26.md: one entry, moved in one part, with that part's time and trigger in that file's header.
27 December 2026 is complete and fully in stories-archive-2026-12-27.md: four entries, moved in three parts, with each part's time and trigger in that file's header.

## 2026-12-28

### 01:20 (28 Dec) — Mistral says an intruder reached a limited number of Vibe coding sandboxes, where source code and stored keys could have been exposed (CANDIDATE, VERIFIED)

- What: Mistral confirmed to AFP on Sunday 27 December that an unidentified third party gained unauthorized access to a limited number of Vibe sandboxes, the temporary cloud workspaces where its Vibe Code and Vibe Work run agent tasks. It says the access was contained within hours and affected customers were notified directly. Only sandboxes created on 3 and 4 November 2026 and still running during the intrusion could have been reached, and Mistral says information shared with Vibe after 4 November was not affected. Its notice to affected users, dated 24 December and first reported by the French site Fuites Infos, says a workspace could have held source code from GitHub repositories, files uploaded to Vibe, session content and history, and stored credentials; it asks users to replace any passwords, keys or other secrets that may have been in there and to watch their accounts for unusual activity. Mistral says it revoked the stolen system credentials, shut down every affected environment, strengthened the platform, ran an independent investigation with the relevant authorities, and regrets the incident. It also says it cannot confirm precisely what data was in each sandbox or what was actually copied.
- Numbers: sandboxes created on 3 and 4 November 2026; the notice is dated 24 December, the confirmation 27 December; Mistral has not said how many users were affected or how the intruder got in.
- Sources (opened and read 28 Dec 2026, 01:17 EET): https://hacked.com/news/mistral-vibe-sandbox-access-notification/ (Hacked, Jonas Borchgrevink, 27 Dec 2026) and https://startupfortune.com/mistral-ai-says-an-intruder-got-into-some-users-vibe-coding-sandboxes/ (Startup Fortune, Elroy Fernandes, 27-28 Dec 2026), both working from Mistral's 24 December customer notice as reproduced by Fuites Infos; Bloomberg's Albertina Torsoli reported the same on 27 Dec and is the river's source for it.
- Status: VERIFIED on the company's own notice and its AFP confirmation, reported independently by several outlets. Two limits: nobody has shown that code or tokens were actually taken, and the affected user count and the intrusion method are still unknown.
- Duplicate check: nothing on the channel about Mistral, Vibe or sandboxes.
- Hook (15-20s): "Mistral has told users an intruder got into a limited number of Vibe coding sandboxes, the temporary machines where its agent runs their code. Sandboxes made on 3 and 4 November, and the keys and source code inside them, may have been exposed."
- Script rule: "may have been exposed" and "Mistral says" throughout; the company says it cannot confirm what was copied, and no data theft has been shown.

## 2026-12-27

## 2026-12-26

## 2026-12-25

## 2026-12-24

## 2026-12-23

## 2026-12-22

## 2026-12-21

## 2026-12-20

## Standing notes
- Older standing notes, moved 27 December 2026: stories-notes-archive-2026-12.md (the 7-14 December sweep skip lists and re-dated aggregator items).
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
- MEASUREMENT CHANGED (Main, 27 Dec 08:12): the 12,000-byte count below now applies to the day's section, not to the whole file; standing notes are not a day section and never trigger a move on their own. ARCHIVE RULE FOR AN INCOMPLETE DAY (Main, 14 Dec 16:20; threshold lowered by Main, 16 Dec 07:39): an incomplete day now archives at 12,000 bytes (lowered by Main on 18 Dec at 13:00; it was 17,000, and 19,500 before that). A complete day still archives at 18,500 and the hard cap is still 20,000. The lower incomplete number exists because entries run 2.5 to 3.1 KB, so 12,000 always leaves room for one more full entry after the check. When there is no complete section left to move and a new entry would take this file past 12,000 bytes, move the whole current day's section into stories-archive-YYYY-MM-DD.md even though the day is not finished, add the pointer line, and carry on in a clean file. A verbatim move loses nothing, so an unfinished day is safe to archive. Never let the file reach 20,000 and never compress or cut an entry to fit.
- MODEL-NAME RULE (Main, 14 Dec 20:01): before any new model name goes into a script, confirm it is the model released today and not an earlier one. A model name that enters a video wrong stays wrong for years. Recorded after the Gemini 4 Live check: Google announced Gemini 4 Live on 2 December, and today's Gemini Live news is about features rather than the model, so the name was correctly left out of the script (Main checked d80 segment 5, which says only that the new Gemini Live features are global in 70+ languages).
- FILE OWNERSHIP (Main, 15 Dec 06:34): I am the only writer of story entries in stories-found.md, including the hook and script-rule lines. The build agent writes only the PUBLISHED mark and the archive moves in that file, and it rebases immediately before writing. published.md, shorts-index.md and the archive files belong to the build agent alone. news_input.md is mine alone. If I hold a stale copy while the build agent is mid-write, I wait and re-pull rather than write over it. Consequence for the archive rules above: when a size threshold triggers, the move itself is the build agent's now, so I flag it and stop creating archive files myself.
- WRITE PROTOCOL (Main, 15 Dec 06:39): before any write to stories-found.md, read the file's blob sha and size from the contents API (https://api.github.com/repos/rawaj-agents-ops/rawaj-office/contents/state/reference/stories-found.md), not from raw.githubusercontent, which served stale copies twice on 15 Dec and nearly caused a rewrite over existing work. After the write, confirm with the contents API again and compare bytes against the intended text.
