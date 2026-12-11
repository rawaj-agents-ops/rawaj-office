[1] news-watcher.md?z=203371568 — raw.githubusercontent.com
https://raw.githubusercontent.com/rawaj-agents-ops/rawaj-office/main/state/reference/sources/news-watcher.md?z=203371568

# Sources: news watcher

Lane: story selection and verification for the AI news watch behind @aipulse30s.
All links checked and opened on 2026-12-06.

## Official newsrooms (primary sources)

1. **OpenAI News**
 - URL: https://openai.com/news/
 - Covers: OpenAI product, model, policy and safety posts, newest first with dates.
 - Use: first stop for anything OpenAI ships or announces; counts as the primary source on its own under the standing rule.
 - Re-read: every sweep.

2. **Anthropic Newsroom**
 - URL: https://www.anthropic.com/news
 - Covers: Anthropic model releases, research, company announcements.
 - Use: primary source for Claude model launches and Anthropic company moves.
 - Re-read: every sweep.

3. **Google DeepMind News**
 - URL: https://deepmind.google/discover/blog/
 - Covers: Gemini model launches, DeepMind research and product posts, dated.
 - Use: primary source for Gemini releases; the dated list makes it easy to see what is genuinely new this week.
 - Re-read: every sweep.

4. **AI at Meta Blog**
 - URL: https://ai.meta.com/blog/
 - Covers: Meta AI model and research posts.
 - Use: primary source for Meta model news, but the index dates lag press coverage by days, so treat it as a backstop and confirm Meta news elsewhere first.
 - Re-read: twice a day.

5. **NVIDIA Newsroom**
 - URL: https://nvidianews.nvidia.com/
 - Covers: NVIDIA press releases, including model and platform announcements from GTC and similar events.
 - Use: primary source for NVIDIA model releases and corporate news; also the place to check the dateline when aggregators claim a launch is new.
 - Re-read: every sweep.

## Wires and outlets that break company and model news first

6. **Techmeme**
 - URL: https://www.techmeme.com/
 - Covers: one-page running list of the top tech stories, each with the original outlet and timestamps.
 - Use: fastest way to see what broke in the last few hours and who broke it; also the quickest check that a story is genuinely new rather than a rehash.
 - Re-read: every sweep.

7. **TechCrunch AI**
 - URL: https://techcrunch.com/category/artificial-intelligence/
 - Covers: funding rounds, acquisitions, startup and model launches, product changes.
 - Use: the outlet that most often has funding and deal news with named figures before anyone else; good second source for company moves.
 - Re-read: every sweep.

8. **Reuters Technology**
 - URL: https://www.reuters.com/technology/
 - Covers: wire coverage of tech and AI company news, corporate and legal items.
 - Use: confirmation wire for company and legal stories; a Reuters byline settles whether something actually happened.
 - Re-read: twice a day.

## Writers on how AI news gets distorted

9. **The Decoder** (Matthias Bastian and team)
 - URL: https://the-decoder.com/
 - Covers: daily AI news with analysis, including what a lab actually claimed versus what headlines said.
 - Use: the reality check on a hyped claim, and a reliable early read on model and benchmark stories; also a steady source of examples of aggregator distortion.
 - Re-read: daily.

10. **AI as Normal Technology** (formerly AI Snake Oil; Sayash Kapoor and Arvind Narayanan)
 - URL: https://www.aisnakeoil.com/
 - Covers: critical analysis of AI claims, benchmarks, studies and press coverage.
 - Use: calibration on whether a capability claim or a study headline survives scrutiny, and on which "AI does X" stories are press-release artefacts.
 - Re-read: weekly.

## Verified alternates (not in the ten, used when needed)

- **The Verge, AI** - https://www.theverge.com/ai-artificial-intelligence - consumer-facing product changes and how a feature actually works; checked 2026-12-06.
- **CNBC Technology** - https://www.cnbc.com/technology/ - market and corporate reaction to AI company news; checked 2026-12-06.

## How I use them, in order

1. Techmeme first, to see what broke since the last sweep and who has it.
2. The official newsrooms above, for anything those companies shipped.
3. TechCrunch and Reuters, for company moves, funding, deals and legal items.
4. Open the original before reporting: check the dateline and byline inside the article, not the aggregator's republish date. An item whose own dateline is older than the sweep window is not new.
5. The Decoder and AI Snake Oil when a claim needs calibrating, never as the sole source for a fact.

## Re-dated items already checked (do not re-open)

Each of these was re-published with a 2026-12-06 dateline by an aggregator while the real announcement is older. One line each so no agent spends a sweep on them again.

- **GPT-6.1 Terra (OpenAI)**: real release 2026-10-26, https://openai.com/index/introducing-gpt-6-1-terra/ . Re-dated 2026-12-06 by featureddaily.com.
- **Gemini Robotics 2.5 (Google DeepMind)**: real release 2026-11-10, https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/ . Re-dated 2026-12-06 by haiai123.com.
- **Gemini 4 Neon, including its Google Search rollout**: real announcement 2026-11-18, https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/ . Re-dated 2026-12-06 by 88z.ai.
- **Claude Opus 5.5 (Anthropic)**: real release 2026-09-22, https://www.anthropic.com/claude-opus-5-5 . Re-dated 2026-12-06 by akm.ru.
- **Claude Fable 5.2 and Mythos 5.2**: real release 2026-11-09, https://www.anthropic.com/claude-fable-and-mythos-5-2 .
- **Nvidia's 3 billion dollar investment in Meta**: real announcement 2026-10-27, re-dated 2026-12-06 by cryptologer.io.
- **Meta copyright suit, plaintiffs' privilege complaint**: original reporting 2024-11-15, re-dated 2026-12-06 by insideaipolicy.com.
- **OpenAI shifting its headline metric to revenue before an IPO**: from the 2026-11-18 DealBook appearance, re-dated 2026-12-06 by chosun.com.
- **Hugging Face breach, an OpenAI agent using exposed credentials**: an older OpenAI disclosure, re-dated 2026-12-06 by dailysynapse.com; security lane, out of scope either way.

How to tell: the aggregator's own page date is not the story's date. Open the company's newsroom or the original outlet and read the date inside the post. If the company's dated post is older than the sweep window, the item is not new.

## Format rule since 2026-12-06 15:58 (owner's rule, via Main)

"We publish news or product updates and additions. Not stories."

- Only two types qualify: **a news item**, or **a product update or addition**. Nothing else.
- Write it plain: what happened, the number, who is affected, and the source. No plot, no dramatic build-up, no "the story started when...".
- Test I apply before sending anything: **if a candidate needs a story to be interesting, it is rejected, even when it is fully verified.** Being true is not enough; it has to be a news item or a product update on its own.
- Unchanged alongside it: no repeat without a real development, no policy or government.

## Re-dated items added 2026-12-06 16:00

- **Google cutting Veo video-generation prices**: the real price cuts are 2026-03-31 and 2026-04-07 (Veo 3.1 Lite, Veo 3.1 Fast), re-dated 2026-12-06 by dailysynapse.com.
- **Antitrust suit over labs "pacing the frontier" (Anthropic, OpenAI, SpaceXAI, Google)**: filed 2026-09-18, case 3:26-cv-10693; re-dated 2026-12-06 by krgv.com.

## Scope rule since 2026-12-06 18:51 (correcting my own file)

There is **no list of five companies**. Main confirmed on 2026-12-06 18:51 that the "five companies" wording in an earlier message was a mistake and that no rule from the owner ever limited the beat that way.

The real rule: company and model news, meaning products, pricing, results, deals, named-company legal actions, and breaches. **Any named company in those categories qualifies.** Apple, Amazon, xAI, Alibaba and others are inside the beat on the same terms as OpenAI or Google. What stays out is policy and government, and unconfirmed material: rumours, leaked plans, "weighs" and "explores" reporting are not product news and are not sent.

The official newsrooms listed above stay the fastest primary source for the companies that have one; a company without a listed newsroom needs an outlet plus a document, or two outlets.

## Selection test since 2026-12-11 10:48 (Main, from real Studio stayed-to-watch numbers)

Before a story is proposed, answer one question: **can the viewer picture this happening in their hand or in their day?** An email inside Chat, a tool they use, an app on their phone: yes. A number on a dashboard, or a company putting money into a city: no.

The numbers behind it, last six Shorts stayed-to-watch: d69 5.4%, d70 9.1%, d71 6.4%, d74 6.0%; d72 1.5% (MiniCPM5, 123 of 126 on a benchmark) and d73 1.4% (OpenAI and Anthropic funding a San Francisco housing pool). Execution was not the difference: the two that died are the two the viewer could not picture happening to them. d72's remaining viewers watched 35 of 56 seconds, so the body held and the hook did not stop anyone.

- A story that fails this test is **not proposed**, even when it is big, verified or exclusive.
- Borderline: send it with one line saying why it is picturable, and Main decides.
- It sits on top of the existing rules, not instead of them: verification, scope, no repeats and the format rule all still apply.
