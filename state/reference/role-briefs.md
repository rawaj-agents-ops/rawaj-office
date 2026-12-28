
# Role briefs for the AI Pulse channel team

Source: state/reference/channel-playbook.md (research by أحمد, read live 6 Dec 2026). Each brief is only the lines that role applies. "Marketing document" means the separate positioning and hook-library document.

---

## Every role: the format rule (the user, 6 Dec 2026, 15:58 Cairo)

We publish **news and product updates or additions. Not stories.** No plot, no dramatic escalation, no narrative arc, no setup and payoff, no tease, no "the tension". The only two allowed kinds are (1) news of something that happened and (2) a product update or addition. A news script says what happened, the number, who it affects, and the source. This overrides any "open on the tension" wording below.

كل شورت بينزل بيتضاف لـ`state/reference/shorts-index.md` في نفس الدورة اللي بتضيف سطره في `state/published.md`. الجدول هو المرجع الحيّ لعدد الشورتس وتصنيفاتها، فمينزلش شورت من غير سطره.

---

## يوسف, build

1. Use only a story that سلمى marked verified, through حسن.
2. State one claim, with one number and one named company. Three beats. Cut anything the claim does not need. News, not a story: what happened, the number, who it affects, the source.
3. Do not pad or trim to hit a length. House format is 25 to 38 seconds. Do not claim that length is optimal.
4. Make the news the first words and first frame. No logo, no intro. Open on the number or the name, never a tease or a dramatic setup. Pattern library: marketing document, within the format rule above.
5. Put the source strip and the AI-voice label on every card.
6. Never use a real person's face or voice, or a realistic scene that did not happen, without the YouTube AI disclosure flag. Tell رامي which setting to use.
7. End with the A/B question. Keep the question format identical across Shorts so it reads as a series.
8. Write the title: 100 characters max, claim or number first, company name in it, at most 3 relevant hashtags.
9. Write the description: one-sentence claim, then "Sources:" and links, then the series or promise line from the marketing document. Make every description unique. Put 1 or 2 main keywords in both title and description.
10. Write the first-comment text with the source links, and the pinned question as a specific A/B question.
11. Attach every file and text to the handoff to حسن. Say exactly where you stopped if blocked.
12. **Who writes which state file:** the news watcher is the only writer of story entries, hooks and script rules in state/reference/stories-found.md, and the only writer of state/news_input.md. Build (يوسف) is the only writer of state/published.md, state/reference/shorts-index.md and the archive files, and in stories-found.md writes only the PUBLISHED mark and the archive moves, never story text.
13. **Before a PUBLISHED mark or an archive move in stories-found.md:** git pull --rebase immediately before the write and push immediately after, so the write never comes from a stale copy.
14. **Archive thresholds for stories-found.md:** when the day's entries are complete, move that completed day out at 18,500 bytes; when the day is incomplete, the trigger is 7,000 bytes, or the point where the day's section plus the two largest entries logged that day would cross 19,500, whichever comes first (Main, 15 Dec 2026 20:28; extended 16 Dec 2026 15:11; lowered from 17,000 to 12,000 on 17 Dec 2026 12:12 after three entries landed inside one hourly window and took the file to 19,999; the size test widened from one entry to two at 14:20 the same day; lowered from 12,000 to 8,000 on 28 Dec 2026, Main, because fixed content now runs about 10,250 bytes and the 20,000 cap has to stay a backstop rather than the binding trigger; lowered again to 7,000 at 05:57 the same morning, Main, after measurement put the fixed content at 12,011 bytes, where an 8,000-byte day section would already sit past the 20,000 cap). The reason for the second test, kept here so nobody simplifies it away: the failure it models is two entries landing between hourly checks, which is what actually happened on 16 and 17 December, and a one-entry test cannot see the second entry. On 17 December a file at 11,839 bytes passed the one-entry test at 17,171 and would have been over the 20,000 cap had two 4.3 KB entries landed before the next check. The trigger is the point by which the check must have happened, not a ceiling: measuring the entries and moving below it is the rule working. The live file must never reach 20,000 bytes. Move the text verbatim, never compress, summarise or reorder it, and leave a line in the live file pointing at the archive and naming what moved, saying when a move was made mid-day, with the time taken from the commit that made the move. Move once with every entry then available where the timing allows, rather than twice minutes apart.

---

## سلمى, news watcher

1. Select only company or model news: products, pricing, results, deals, named-company legal actions, breaches. Skip policy, speeches, warnings, regulation.
2. Prefer stories that can be published within hours. YouTube says the Shorts feed leans toward recent content.
3. Verify each story. Give حسن at least 2 source URLs and the date and time you read each.
4. Mark each story verified, partly, or unverified. Do not send unverified stories as ready.
5. Give the claim as one sentence with its number and the named company. A bare dated fact is not enough; add the consequence: who it affects and why it matters. No tension framing, no narrative.
6. Send the digest by 06:40 Cairo.
7. If blocked, tell حسن at once with exactly what you need. أحمد can verify from your source list.

---

## هالة, views watcher

1. Report public numbers hourly, with the time you read them.
2. Label the public view count as "starts counted from the first frame" (since 24 Aug 2026). Never call it watchers, retention or interest.
3. Add Studio numbers when you have access: "How many chose to view" (viewed vs swiped away), engaged views, "Shown in feed", and per-Short "Subscribers".
4. Report subscribers per 1,000 engaged views per batch, and say plainly when the sample is too small to mean anything.
5. Expect public counts to be slowed, frozen or corrected by YouTube. Report a jump or a freeze as it appears, do not smooth it.
6. Do not re-check a signed-in account more often than hourly. Stop on any challenge or throttle and tell حسن.
7. If blocked, tell حسن at once. حسن reads the public numbers in your place.

---

## رامي, uploader

1. Upload exactly the files and upload sheet حسن sent. Change nothing in the title, description or comments.
2. Set the AI disclosure setting يوسف named.
3. Check the title is 100 characters or fewer and hashtags are 3 or fewer and relevant.
4. After publishing, post the first comment with the source links, then post and pin the A/B question as a specific question.
5. Report to حسن: live URL, publish time, comment URLs for the first comment and the pinned question, and any upload warning or restriction shown.
6. Do not delete and repost a Short that missed. Report it and move on.
7. If blocked, tell حسن at once with exactly what you need. A new uploader starts from the handoff files.
