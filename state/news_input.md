# Rawaj Studio: daily news input

DATE: 2026-12-10

Suggested lead (from the office, not the founder): ITEM 1 (d70) at 08:30, then ITEM 2, then ITEM 3 at 13:00. ITEM 4 (FLUX 3.1 Video) has no slot yet; Main picks where it goes.

ITEM 1
headline: OpenAI gives every ChatGPT Dot its own email address, and it can send without showing you a draft
what happened: OpenAI shipped Dotmail, an email address for each ChatGPT Dot. A personal dot gets name@dotmail.com; on a workspace the address looks like name@acme.dotmail.com. A dot keeps one address that cannot be changed, it can read what arrives, reply to you and to anyone on the To or Cc line, and send without showing you a draft first. OpenAI says the address is live on ChatGPT Pro and Business, "coming soon" on Plus, and off by default on Enterprise during the admin preview, and that each dot has a sending limit.
source URL: https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email
published: 2026-12-08
confirmed / unclear: VERIFIED on the primary-source rule only. The only document is OpenAI's own Help Center article, marked "Updated: 16 hours ago" when I read it on 9 Dec 17:54, on the openai.com domain; no second outlet was opened for it, so credit OpenAI and frame the sending behaviour as OpenAI's own description. Say "shipped" for the address, and keep the plan tiers exactly as OpenAI lists them. Held one day by Main's decision: the Google minis story (d69) ran at 17:45 on 9 Dec, and a second email-for-agents story two hours later would have looked like a repeat. No "New:" prefix.
Short: not published yet (scheduled 08:30 on 10 Dec as d70).

ITEM 2
headline: Anthropic opens a Claude Explore page where your coworkers' shared artifacts show up
what happened: Anthropic launched Explore, a page in Claude on web and desktop, in beta from 9 Dec, that collects the artifacts people share inside a company so colleagues can find them instead of hunting through chats. Anyone can browse the public Explore page, and a shared artifact can be copied with "Make your own" to start from someone else's tool. Team and Enterprise organisations get their own page for internal artifacts; it is off by default on Enterprise, and the public page is not available in the EU or UK. Anthropic says Klaviyo has made more than 7,000 artifacts this year.
source URL: https://claude.com/resources/articles/explore-artifacts
also: https://techcrunch.com/2026/12/09/claudes-new-explore-page-will-let-you-find-artifacts-created-by-your-colleagues/
also: https://9to5mac.com/2026/12/09/anthropic-launches-explore-for-sharing-claude-tools-at-work/
published: 2026-12-09
confirmed / unclear: VERIFIED (Anthropic's own article plus TechCrunch and 9to5Mac). Say "beta". The region limits, the default-off state on Enterprise and the 7,000 Klaviyo artifacts are Anthropic's own; attribute the artifact count to the company. Held by Main's decision on 9 Dec: it is the morning's second story, after Dotmail, so the two do not bury each other. No "New:" prefix.
Short: not published yet (scheduled after ITEM 1 on 10 Dec).

ITEM 3
headline: ModelBest's 15B on-device model takes official gold at China's national maths olympiad
what happened: ModelBest (面壁智能) and the OpenBMB community open-sourced MiniCPM5-15B-A2.5B in early December, and on 9 Dec announced that it sat the AI test of the 2026 Chinese Mathematical Olympiad (CMO) finals and earned official gold-medal certification under the standard applied to student contestants. It worked under the same format as the humans: 4.5 hours a day, no human help, fully offline with no network, and a knowledge cutoff earlier than the contest, so the answers were its own reasoning. The Chinese Mathematical Society's test briefing, as the company quotes it, says full marks on the first five problems and 18 on the last, and that on one problem it proved a stronger result than the question asked for.
numbers: 123 out of 126 at CMO 2026, official gold, second only to the single perfect-scoring human contestant and above every other human in the contest. On IMO 2026 it scored 32 out of 42 in the company's own self-evaluation, above the 29-point gold line, with four full solutions; that one is a self-test, not an official result. The model is 15B total parameters with 2.5B active per inference (sparse MoE), Apache 2.0, about 30 tokens per second on an iPhone 18 Pro Max using roughly 3 GB of memory, and a 524,288-token context. The company published its IMO evaluation code, the six proofs and 20,876 intermediate records.
source URL: https://www.globenewswire.com/news-release/2026/12/09/3418146/0/en/modelbest-s-minicpm5-15b-a2-5b-earns-official-gold-medal-certification-at-china-s-national-math-olympiad-becoming-the-first-on-device-model-to-reach-gold-level-at-both-imo-and-cmo.html
also: https://finance.sina.com.cn/tech/roll/2026-12-09/doc-inkcpiam2756233.shtml
published: 2026-12-09
confirmed / unclear: VERIFIED on one outlet plus the company document (Sina TechWeb reporting from ModelBest's own account, plus the release itself). Attribute the CMO certification, the expert-briefing wording and the iPhone speed figure to ModelBest: the certification is specific and checkable but the phrasing is the company's. The IMO number is a self-evaluation, so say "self-tested", never "won an IMO gold". The launch itself was 3 to 4 Dec, so the story is the medal, not the release. Chosen by Main at 07:05 on 10 Dec as the day's third story ahead of FLUX 3.1 Video. No "New:" prefix.
Short: not published yet (scheduled 13:00 on 10 Dec).

ITEM 4
headline: Black Forest Labs ships FLUX 3.1 Video: images, clips and audio in one request, and every render comes with sound
what happened: Black Forest Labs made FLUX 3.1 Video generally available on 9 Dec 2026 through the BFL API, and it can be tried in FLUX Studio. One request can combine one to eight references in total (images, video clips and audio), and every render now includes synchronized audio. Outputs are MP4 at 24 frames per second with whole-second durations from 5 to 20 seconds or an automatic duration, in four resolution bands from HD to 4K UHD across eight aspect ratios. The same endpoint also does text-to-video, animates a single start frame and edits existing clips, picking the task from its inputs; a start frame cannot be combined with references. Fast and quality modes both cover every workflow and resolution. References are not billed, partial output seconds round up, and audio is included at no extra charge.
numbers: BFL reports that at the quality setting it debuted at No. 1 on both of Design Arena's video boards on 9 Dec 2026, with 1,338 Elo on Multi-Image to Video and 1,400 Elo on Multimodal to Video. BFL's stated generation time is 28.1 seconds for a 5-second 720p video from two reference images, which it puts at more than 2.4 times faster than the average model. API list rates per output second: reference-to-video or editing at $0.13 HD, $0.23 FHD, $0.30 2K and $0.44 4K on quality, and $0.11, $0.21, $0.28 and $0.42 on fast; text or image-to-video at $0.12, $0.22, $0.28 and $0.41 on quality, and $0.10, $0.20, $0.26 and $0.39 on fast. Launch discounts of 50% run from 9 to 23 Dec 2026, then 25% from 23 Dec to 6 Jan 2027.
source URL: https://bfl.ai/blog/flux-3-1-video
also: https://www.unite.ai/black-forest-labs-adds-flux-3-1-video-for-multi-input-clip-creation/
published: 2026-12-09
confirmed / unclear: VERIFIED as a release (BFL's own launch post plus Unite.AI). COMPANY-STATED on every number: the leaderboard placements, both Elo scores, the 28.1 seconds and the 2.4x are BFL's own report of Design Arena and its own release notes, and the per-second rates are its own list prices. I did not open Design Arena's boards or the BFL pricing page, so the card says "BFL says" and the No. 1 never becomes a fact. BFL also lists limits: very long videos, prompts with many references and some cinematic or action-heavy scenes are harder, and it recommends one short shot at a time with one to three multimodal references. One correction to the digest wording: it said "1 to 8 images", the source says one to eight references in total across images, clips and audio. Not scheduled yet.
Short: not scheduled (Main picks the slot).

Reserve from the 10 Dec digest, not queued as ITEMs and not opened by me: Broadcom's Q4 earnings with AI chip revenue of $22.3 billion, up 245% (a strong number, but an earnings story); and SkyAudio from Kunlun Skywork, audio, speech and music in one model, API in beta with no weights released. Both would need opening and checking before they become ITEMs.

---
## CLOSED, do not use
- California statewide OpenAI agreement: ChatGPT Enterprise, 50% usage discount, no monthly fee. Was d48. Closed 2026-12-07.
- Investor sues Larry Ellison and other Oracle leaders for about $2 billion. Was d49. Closed 2026-12-07.
- OpenAI claims its AI model refuted the smooth 4D Poincare conjecture: six papers, Nature carried it on 5 December, no outside verification. Was d50, published 2026-12-07 as _J0SQTHjxMo. Closed 2026-12-08.
- China's Moore Threads delivered 20,000 MTT S5000 GPUs to one AI training cluster: Bloomberg via Techmeme, customer unnamed. Was d51, published 2026-12-07 as Fj3NzxXNKxc. Closed 2026-12-08.
- Alibaba launches HappyWan, a video model that generates 45 seconds in one pass: 70 references per request, API from 0.3 yuan per second. Was d58, published 2026-12-08 as Na2UJ-3B3yg. Closed 2026-12-10.
- Anthropic mathematician claims Claude-aided results on the abc conjecture: 41 Lean files, proofs withheld. Was d59, published 2026-12-08 as WX4zXGRuI0c. Closed 2026-12-10.
- Suno plans a human-authored badge and Liner Notes, and backs YouTube's AI demonetization: announced, nothing live. Was d60, published 2026-12-08 as hpWv2_Hf8CY. Closed 2026-12-10.
- Samsung buys Modexus Solutions for $14.5 billion in cash, its largest acquisition ever: $267.35 per share, closes mid-2027. Was d66, published 2026-12-09 as 1auYRvuUp0s. Closed 2026-12-10.
- Niantic Spatial launches Vega, turning photos and drone footage into 3D maps machines can use: 15x faster reconstruction, company's own numbers. Was d67, published 2026-12-09 as EU30clDn1Ak. Closed 2026-12-10.
- A PhD student's single Claude prompt turned up a dwarf planet candidate in under five hours: candidate only, MIT preprint not peer reviewed. Was d68, published 2026-12-09 as E7aleSahvTc. Closed 2026-12-10.
