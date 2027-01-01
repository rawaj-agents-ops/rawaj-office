# Build lane sources (يوسف: writing and rendering the Shorts)
Checked 2026-12-11. Every link was opened and read. Re-check cadence is how often it is worth a re-read.

Hard rules this lane works to (where the channel playbook is stricter, the playbook wins):
- 20 words max per sentence, one number per line in the beats (item 8).
- Captions match the voice line for line. A caption that differs from the wav is a bug (item 9).
- No setup and payoff. The hook is the news itself, never a setup that a later card resolves (channel-playbook section 0, 2026-12-07, bans story building; item 3 below is read inside that limit).
- Rival Shorts channels are not studied frame by frame by an agent. See the note at the end.
- No symbol on a card unless the font is known to carry it (the arrow came out as an empty box; the card says "to").
- The source strip names the source the claim comes from, not just the company, and a name the company did not name carries a REPORTED label with the outlets' names.
- A claim on a card is in the voice at the same level of caution, and the other way round.
- Every new model or company name gets the two-take ASR test before the render, and no file ships without its own segment transcribed on its own.

1. YouTube Help, "Understand your YouTube content performance"
 URL: https://support.google.com/youtube/answer/12220281?hl=en
 Covers: the official definitions of Engaged views and Stayed to watch ("past the initial seconds of a Short", loops not counted).
 Take: the retention target is measured on the first seconds, so the hook card carries the whole metric.
 Re-read: monthly, YouTube changes metrics (a Nov 2026 co-view change is already on the page). Checked 2026-12-11.

2. YouTube Help, "Content tab analytics tips"
 URL: https://support.google.com/youtube/answer/12942217?hl=en
 Covers: how to read appeal (click-through) versus engagement (did they watch) per video.
 Take: judge each reel by whether the first card stops the swipe, not by total views.
 Re-read: monthly. Checked 2026-12-11.

3. YouTube Blog, "YouTube Shorts deep dive" (Todd Sherman, Jenny Hoyos), Jan 2025
 URL: https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/
 Covers: "one second to hook someone", a shock, intrigue, satisfy formula, Shorts as single "bits".
 Take: news in the first 1.5 s, carried by the number or the name, and the rest of the beat states the facts and the limit. One idea per reel. The source's "satisfy" step is not a payoff: channel-playbook section 0 (newer) bans setup and payoff, so the first card is already the news and never promises something a later card delivers.
 Re-read: every few months. Checked 2026-12-11.

4. YouTube Blog, "Four tips to hook your viewers" (2014)
 URL: https://blog.youtube/creator-and-artist-stories/four-tips-to-hook-your-viewers-on/
 Covers: cold opening, tell viewers what they will see in five seconds, branding up front.
 Take: supports the cold open, but its "brand with a bang" advice is old and conflicts with our no-logo hook. We keep the cold open and skip the intro.
 Re-read: once. Checked 2026-12-11.

5. NPR Training, "'Would you say it that way?' Tips on writing for your voice"
 URL: https://www.npr.org/sections/npr-training/2025/05/31/g-s1-66074/would-you-say-it-that-way-tips-on-writing-for-your-voice
 Covers: read copy aloud, write the way people talk, short simple sentences because listeners cannot go back.
 Take: every tts line gets read aloud once before it goes to the voice. Cut anything nobody would say.
 Re-read: monthly. Checked 2026-12-11.

6. NPR Training, "Campfire tales: the essentials of writing for radio"
 URL: https://www.npr.org/sections/npr-training/2025/05/31/g-s1-65875/campfire-tales-the-essentials-of-writing-for-radio
 Covers: balance of tape and copy, telling a story by ear.
 Take: the voice and the card must carry different information, not repeat each other.
 Re-read: every few months. Checked 2026-12-11.

7. NPR Training, "What does a radio script look like?"
 URL: https://www.npr.org/sections/npr-training/2025/05/31/g-s1-65406/what-does-a-radio-script-look-like
 Covers: how a spoken script is laid out for a reader.
 Take: keep the beat script as one clean line per card so the voice reads it without edits.
 Re-read: once. Checked 2026-12-11.

8. Media Writing (Univ. of Arkansas), "Broadcast Writing"
 URL: https://uark.pressbooks.pub/mediawriting/chapter/broadcast-writing/
 Covers: conversational but polished copy, about 20 words or fewer per sentence, one main thought, subject-verb-object, active voice, few numbers per sentence.
 Take: a 20-word cap and one number per line in the beats.
 Re-read: every few months. Checked 2026-12-11.

9. W3C WAI, "Captions/Subtitles"
 URL: https://www.w3.org/WAI/media/av/captions/
 Covers: captions are synchronized text of speech and non-speech audio.
 Take: captions must match the voice line for line. A caption that differs from the wav is a bug.
 Re-read: once a year. Checked 2026-12-11.

10. Material Design 2, "Speed" (duration and easing)
 URL: https://m2.material.io/design/motion/speed.html
 Covers: how duration and easing make transitions feel responsive.
 Take: card entrances stay short and ease out, so text is readable before the next beat.
 Re-read: once a year. Checked 2026-12-11.

Not included: Shorts channels to study frame by frame. YouTube channel pages load but return no readable Shorts content to my tools, so I could not verify them. Needs a human or app view. Do not hand this study to an agent again (Main, 11 Dec 2026): it stays unverified until someone with app access reads it.

## What d70 to d77 taught (written 11 December 2026, updated the same evening)

Fixed on real renders, with the rule each one left behind:

1. Arrow glyph. "→" came out as an empty box because the font has no glyph for it. From d74 the card spells it "to". Rule: no symbol on a card unless the font is known to carry it.
2. TTS misreads names. "Dot" came out as "dad", "AI Studio" as "an AI studio", "Gemini API" as "Gemini APA", and "Antigravity" as "and the gravity". Fix: rewrite the spoken line so the voice can read it; the card keeps the correct text.
3. TTS misreads money. "$30 million" came out as "$1.30 million". Same fix: rewrite the spoken line.
4. Hook font size. At the old size it clipped a long second line (d75). The renderer's minimum font size was lowered and the line now sits fully on screen.
5. End-card recap line. In the d76 render it went outside the frame on both sides; it was shortened and checked by eye.
6. Source strip. It must name the source the claim comes from, not just the company: d74 became "Black Forest Labs · press release" because the nine-figure number is in the press release, not in the post. Matching rule: names the company did not name, like the apps HomeView shows, carry a REPORTED label with the outlets' names, never the company label.
7. Card and voice carry the same level of caution. Any claim that shows on a card is in the voice with the same hedging, and the other way round.
8. New model and company names. GPT-6.3 Astra was read as "Astro" for a whole segment, and the ASR is what caught it. The test that tells you whether a transcript can be trusted: record two short takes, one with the right name and one with the wrong one, and run the same ASR on both. If the tool separates them, its transcript is reliable enough to judge by; if both come back the same, the tool is blind on that name and cannot judge it. A name on its own is not evidence (Astra alone came back as "Hasta"). After the render, transcribe the segment on its own, not the whole file. When the name still will not read right, the name stays on the card only and the voice says "the new model"; before that, put the name in a sentence ("The model is called Astra."), which is what came out right. A wrong name in a video about a model is a wrong story, not a cosmetic detail.

Still open, checked before every handoff:

- TTS on numbers and names is not solved, only worked around by rewriting the line. The voice rule in channel-playbook 0.1 already demands full clarity on numbers and company names, so the check happens on the wav, not on the script: read the wav against the script line by line, and re-record rather than ship a wrong word.
- Length: the two durations I logged from the channel are 52.8 s (d73) and 56.57 s (d75). Both came in under a minute.
- The published minute is never guessed. d73 was logged at 08:35 and corrected to 08:31 the same morning; d75 was logged at 13:37 from the publish confirmation and is still waiting on Studio. Every row's minute comes from Studio or the publish confirmation, and a same-day correction is normal.
- FLAG: I have no record in this lane of renderer-side fixes made between d70 and d77 beyond the eight above, which Main sent on 11 Dec. The render happens with حسن; anything else that was fixed has to be sent to me before it goes in this file.

## Writing to the repo: encoding and cache (added 15 Dec 2026, after I damaged role-briefs.md)

- Repo content comes back through base64. Decode it in Python (base64.b64decode(...).decode("utf-8")) or read it through the git blobs API, and never treat the response as latin-1 text. Reading role-briefs.md that way on 15 Dec 2026 turned "أحمد" into mojibake, and two commits went in with the Arabic broken before I caught it.
- Before any write, confirm the Arabic characters are intact, not just the English markers: the file must still contain a known Arabic string such as "أحمد" or "يوسف", and no U+00D8 character (the tell of UTF-8 read as latin-1) may appear. Checking only for English headings is what let the damage through.
- The commits list from the API is cached. Add a nonce query parameter when you need the newest state, and verify a commit by reading its file blob through the git blobs API rather than by re-querying the list.
- After a write, compare the committed blob to the file you prepared: fetch the commit, take files[].sha, read /git/blobs/<sha>, base64-decode it and compare byte for byte.
- A PUBLISHED mark goes where the entry lives: once a day's entries have moved into its archive file, mark PUBLISHED inside the archive, not in the live stories-found.md. Skydive (21:51) and the Gemini agent (19:28) sit in stories-archive-2026-12-14.md as of 15 Dec 2026 and are marked there.
- Any move or rename of a file another agent reads or writes gets announced to that agent in the same commit, with the old path and the new path. The news watcher's three failed write attempts on 15 Dec 2026 came from working from a stale path, not from an unannounced move: the state files have lived under state/reference/ alongside state/published.md for a long time.
- An archive pointer's time is written after the commits land, not before. On 16 Dec 2026 the pointer said 07:45 EET when the commits were 07:42:04, 07:42:35 and 07:43:11; Main's call was to leave the two minutes and change the habit, because a log whose time is estimated can be wrong about when a story broke. Record the time it happened, the same order as the blob check: act, then write down what the act produced.
- stories-found.md holds every story the news watcher found, queued or not, so a story sitting in that file says nothing about whether it will become a Short: the QUEUED / not-queued marker in the entry heading is what decides. Checked with Main on 16 Dec 2026 after I flagged a Woolworths cyberattack entry as out of scope; it was already marked not queued for that reason.
- ARCHIVE TRIGGER, EXPLICIT (Main, 16 Dec 2026 15:11): move the current day's section at 7,000 bytes for an incomplete day (lowered from 12,000 to 8,000 and then to 7,000 on 28 Dec 2026 05:57; the 12,000 figure had itself been lowered from 17,000 on 17 Dec 2026 12:12, after three entries landed inside one hourly window and took the file to 19,999), or at the point where the current size plus the two largest entries logged that day would cross 19,500, whichever comes first. The second test uses two entries, not one, because the failure it models is two entries landing between hourly checks, which is what happened on 16 and 17 December; a one-entry test cannot see the second entry, and on 17 December a file at 11,839 bytes passed the one-entry test at 17,171 while two 4.3 KB entries would have taken it past the 20,000 cap before the next check. The trigger is the point by which the check must have happened, not a ceiling: measuring the entries and moving below it is the rule working, which is what happened on 16 Dec when two entries of 5,332 and 3,565 bytes put the file within about 150 bytes of the 20,000 cap at 14,515. A complete day still moves at 18,500, and the file never reaches 20,000.
- One move, not two, where the timing allows: move the day's section once with every entry then available, rather than twice minutes apart. On 16 Dec 2026 the day ended up in four parts because entries kept arriving while a part was being written; the fourth exists only because the watcher's 15:06 entry landed during the 15:07 move.
- HALF-DAY SPLIT WHEN THE VOLUME IS HIGH (Main, 16 Dec 2026 23:19): if a day looks like it will run at 16 December's volume (twenty-one entries and eight archive parts by 11 PM), use a half-day split for that day: stories-archive-YYYY-MM-DD-am.md and stories-archive-YYYY-MM-DD-pm.md, with the same header discipline as a single-day file, meaning what moved, when, under which rule, and the day-in-parts list. Decide at the first move of the day rather than changing scheme mid-flight, and never go to one file per entry. The 16 December file was left as a single file deliberately, because changing the scheme while the watcher was writing to it was the likelier way to lose an entry.

## What the archive lane learned, 18 to 25 December 2026 (written 25 December 2026)

Rules left behind by the week, each with the day it cost something:

1. A 403 from the API is quota, not a missing file. On 23 Dec 2026 at 22:53 the contents call returned 403 with core remaining 0 of 60 and a reset at 23:18. Rule: read /rate_limit to get the reset time, wait it out, and never retry in a loop.
2. The raw fallback is for measuring, not for committing. That evening I measured through raw.githubusercontent.com with a nonce and trusted it only because the byte size matched my last commit exactly. Rule: a move is never built on a raw copy; commit only when the contents API is reading again, so a stale copy cannot become a commit.
3. "Loading editor" is a delay, not a failure. On 24 and 25 December the editor mounted after 60 to 90 seconds on a fresh lease, on pages where the watcher had already given up. Rule: poll the same page for up to 90 seconds before calling it stuck, and do not re-navigate in a loop.
4. A blocked write goes to the other agent. On 24 Dec the watcher could not mount the editor and Main handed the Symbolic Software entry to me. Rule: when taking one over or handing one back, give the exact text, the exact file and section, and which entry it is, so the other side can check before writing. That check is what stopped a duplicate.
5. Cite the page that resolved. I guessed the review's post path and it returned not-found, so the entry cites the blog index where the post is listed with its title and date. Rule: every URL in an entry is one I opened and read, and a summary of the same source is labelled a summary, not a second outlet.
6. A later addition inside an archived entry keeps the verbatim claim honest. On 24 Dec Main asked for a third guard on the archived crypto-notes entry; I appended one line marked "GUARD ADDED 24 DEC 2026, on Main's instruction, not part of this entry as it moved", then proved it by diffing the new blob against the old one line by line: one line added, none changed. Rule: never rewrite an archived entry; append a marked line and show the line diff.
7. A day is marked complete at the next check after the next day's section appears, provided no new entry for the closed day has landed. 23 and 24 December were flipped that way, both after the watcher had opened the following day.
8. Building a trim can leave a doubled blank line between headings. On 25 Dec part two the first build had two blanks between ## 2026-12-25 and ## 2026-12-24, because I cut from the first of the two blanks after the entry block. Caught before the commit, so the file was untouched. Rule: after building a trim, print the ten lines around the cut and check the spacing before committing.
9. The watcher's ARCHIVE FLAG line is the watcher's. My writes to stories-found.md touch the day pointer lines and the moved blocks, nothing else.
10. The commit message carries the reason a move was not the watcher's, so the history explains itself later. The 24 Dec part four message says the entry was written by the build agent because the watcher's editor would not mount.

Cadence observed while the rules above were being applied: 24 December took five parts, and 25 December was at two parts by midday, against twelve to fourteen entries on a busy day. The trigger stayed where role-briefs.md item 14 puts it and did not need moving.


## What the archive lane learned, 26 December 2026 to 1 January 2027 (written 1 January 2027)

1. The trigger is 7,000 bytes and the cap is hard. On 31 December five entries landed between 21:27 and 23:35 and stories-found.md went from 8,454 bytes, where the 17:39 move had left it, to 21,367 at the 23:42 reading; the archive commit landed at 23:45. Rule: any reading at or over 19,500 bytes is moved at once, whatever the day's section measures, and the file never reaches 20,000. The check now runs every 25 minutes from 20:00 to 02:00 Cairo, where the bursts happen, and hourly the rest of the day (Main, 31 December 2026).
2. Sizes are bytes from the contents API's size field, never a string length. On 28 December the same file measured 8,392 characters and 8,409 bytes; the 17-byte gap was the Arabic. Base64 comes back from the API and must be decoded in Python.
3. The editor is not evidence of what will be committed. The GitHub file editor renders long content in part: a 26 KB file reported 4,928 characters of visible text and a 35 KB file 4,540, so a read of the editor says nothing about the whole file. Verify every write by reading the committed blob through the contents API with a nonce, decoding it, and comparing byte for byte against the text you prepared.
4. The commit dialog writes its own words. GitHub replaces a typed commit message with its own suggestion and fills an invented extended description. Read #commit-message-input back after filling it, fill it again if it changed, and clear #commit-description-input before submitting.
5. Entries for a new day can arrive under the previous day's heading. On 30 December the entries stamped 00:40 and 02:12 were logged under the 29 December heading, so the day that looked complete at 08:20 was not. Archive them where they sit and say so in the part bullet, and mark a day complete only after the next day's heading exists with no new entry for the closed day.
6. The notes archive is one file per month now (Main, 31 December 2026): stories-notes-archive-2026-12.md is closed as it stands, and the first January move started stories-notes-archive-2027-01.md with a header and one line per day, oldest first. Each month gets its own file the same way, and each day's line is updated on every later move with the new entry and part counts.
7. stories-found.md carries one summary line per month as the pointer, not per-day lines. The December line was extended on 1 January to name 29, 30 and 31 December, and a January line was added at the first January move. The fixed content is 8,701 bytes, up from 8,409: any projection built on the old figure is short by about 290 bytes.
