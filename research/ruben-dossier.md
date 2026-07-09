# Ruben Hassid — Research Dossier

Compiled 2026-07-06 from live web research. Every claim cited. This is the ground truth the rest of creator-engine builds on.

## Who he is

- French, 29, based in Tel Aviv. Ex-ghostwriter who managed freelancer teams. Discovered ChatGPT on Nov 30, 2022 and rebuilt his career around it. Mission line: "Master AI before it masters you." ([Substack about page](https://ruben.substack.com/about))
- Main LinkedIn account: ~770k–891k followers (sources vary by date; his own post header showed 891,651 in late 2025). Grew from 8,000 pre-ChatGPT in ~3 years. ([1,000,000 retrospective](https://ruben.substack.com/p/1000000))
- Runs 5 LinkedIn profiles totaling ~1.56M followers. Added 344,258 followers to the main account in 2025 alone (~1,000/day).
- Claims ~120M people reached organically in 2 years. Ranked #2 LinkedIn creator globally in April 2023. ([Netinfluencer interview](https://www.netinfluencer.com/ruben-hassid-easygen-ai-meets-linkedin/), [ProductivityStacks interview](https://productivitystacks.com/easygen-founder-ruben-hassid/))

## The business (content is the funnel, not the product)

Revenue stack, in the order he built it:

1. **$1 tripwire era (2023)** — "+1600 prompt library" for $1, 2,700+ sales, gated access to his GPT-4 course + weekly videos. Low price = mass qualification, email capture. (Verbatim post, see recipe R8.)
2. **EasyGen (SaaS)** — LinkedIn post generator, positioned as "a full-time ghostwriter for $2 a day." $33k MRR at month 5 ([Starter Story](https://www.starterstory.com/easy-gen-breakdown)); reported ~$396k/yr average. Deliberately has no scheduler and no "best time to post" analytics — he believes those undermine authentic engagement.
3. **Newsletter "How to AI"** — free 2x/week + paid tier. ~300k weekly readers; Substack shows 789k+ subscribers. Newsletter is both product (paid tier) and moat (owned audience off-platform).
4. **Keynotes + partnerships** — AI keynote speaker; Synthesia case study (personal avatar, 60M+ video views) shows he monetizes as a distribution partner for AI companies. ([Synthesia case study](https://www.synthesia.io/case-studies/ruben-hassid))

Key structural insight: **LinkedIn posts are top-of-funnel for owned email; email is top-of-funnel for product.** He advises delaying monetization until audience exists (Amazon/Uber analogy) — note this contradicts Taj's monetize-day-1 instinct; resolved in strategy/monetization.md.

## His numbers on what works (his own retrospective data)

From the [1,000,000 milestone teardown](https://ruben.substack.com/p/1000000):

- Hook = first 2 lines, ~55 characters each. Win or die there. He also frames it as "1.2 seconds to live."
- Images occupy 80% of the screen → visual matters more than text. Scrappy, unbranded 1080x1350 images outperform polished/branded design.
- Daily posting for 3 years, zero misses, tracked on a Notion calendar. Consistency is his stated #1 non-negotiable.
- Expected implementation rate: 0.1% of audience acts on any post. Volume is the business model.
- **What failed for him:** personal achievement posts (8k impressions, 46 followers), branded professional media, inconsistent posting, generic AI output without human taste.

Third-party analytics ([ViralBrain breakdown](https://www.viralbrain.ai/heroes/ruben-hassid-shpn4v7r)):

- 5 posts/week, best days Mon–Tue, 08:00–10:00 Asia/Jerusalem.
- ~250 words average, numbered listicles with bolded headers, micro-paragraphs, arrow logic (→ / ↳), checkbox rhythm (☑).
- Contrarian hooks outperform everything: avg 1,700 engagement vs 1,554 for bold statements.
- Numbered lists = 45% of all posts, 1,622 avg engagement.
- Tone: "pragmatic, urgent, hyper-efficient, semi-formal, second-person."
- Uniqueness score 0.85/10 — i.e., **his format is highly replicable by design.** He is a system, not a stylist.

## His actual production workflow (documented by him)

Daily time budget (his own words): "☑ 20 min: prepare your daily post. ☑ 30 min: comment on your post and others'. ☑ 10 min: answer DMs and send new connections." Total: 60 min/day.

Drafting stack: research first → Google Docs draft → AI rewrite (EasyGen/Claude) → human taste pass. "AI does 80%, human does the critical 20% — ideation, research, final curation." Maintains a **Master Context file**: tone + goals + 3 best-work examples, loaded before any AI drafting. Generates ~100 hook variations per post, picks by taste. ([ProductivityStacks](https://productivitystacks.com/easygen-founder-ruben-hassid/), search-surfaced posts)

**His meta-workflow for copying any creator (published in his own newsletter, [Claude + LinkedIn](https://ruben.substack.com/p/claude-linkedin)):**

1. Apify LinkedIn-posts scraper on target profile (~$2–5, free $5 credits) → CSV of posts + engagement.
2. Upload to Claude: "I need a decision-ready report on what's actually working" — formats, angles, hooks, outliers vs baseline → written report + SOP.
3. `/skill-creator` on the report+SOP → a "[name]-viral" skill that asks clarifying questions, generates 5+ angle/hook variations, full caption, visual recommendation.
4. For a single viral post: screenshot it, prompt "create a skill to capture the recipe that made it viral: the format, the hook, the entire caption."
5. Invoke skill weekly, pick from options, never copy output directly.

He literally teaches the copy-a-creator pipeline we are building — pointed at him. creator-engine/workflow/content-os.md operationalizes this.

## His stated principles

1. "Kill your ego." 2. "It's not about you. It's about them" — 80% of content answers "how can you help me?" 3. Consistency beats sporadic quality. 4. One platform mastered beats many platforms done poorly ("99.9% of the population is good just posting on one platform"). 5. Utility over personalization — people want to relate to you *so you are useful to them*.

## Verbatim material bank (for recipe extraction)

- Full 2023 funnel post: "You want to be better? Study the best. That's how smart people use ChatGPT today: ✓ They program ChatGPT on best examples. ✓ They fine-tune it until perfection. ✓ They now have a dream assistant. … 24 slides to scroll until mastering it... ...before it starts mastering you. → Steal my +1600 prompt library ← I charge $1, today. … Already 2700+ sales. And counting." (1,263 reactions, 381 comments)
- Hook, tool-reframe: "Most people use Claude like a better version of Google. They are wasting 90% of the power."
- Hook, behavior-reframe: "Instead of watching Netflix tonight" / "How to duplicate yourself in a weekend"
- Hook, credibility-flex + routine: "I have 733,914 followers on LinkedIn. I spend less time here than most people with 500:"
- Named techniques (his): **Stolen Thought** — say what the reader secretly thinks ("You know your LinkedIn posts are boring. So does everyone scrolling past them."); **Absurd Reframe** — mundane made dramatic ("Your LinkedIn hook has 1.2 seconds to live. Most die instantly.")
- Comment-section CTAs: "Most people won't read this. Every week, I spend an entire day writing one piece of content…" / "Sharing is caring ❤️ Press the button 'repost'. I will create better content."

## Newsletter "How to AI" — headline facts

Positioning: practical AI for non-technical people, "everything you need in 20 min/week," step-by-step with screenshots and arrows, "written like IKEA instructions." Cadence ~2–3/week. Title pattern: 2–5 word provocative title + deflating/specific subtitle (e.g., "Claude 101." / "Don't read my 21 Claude guides. Only these 7 articles"). Topics 2026: overwhelmingly Claude-focused. Full teardown: newsletter/newsletter-system.md.

## 2026 platform reality (why verbatim copying his 2023 curve fails)

- LinkedIn organic reach **down ~60% since 2024** ([Yepads](https://yepads.com/linkedin-algorithm-changes-2026-why-linkedin-reach-is-dropping/), [GrowLeads](https://growleads.io/blog/linkedin-algorithm-2026-text-vs-video-reach/)).
- Algorithm moved **relationship graph → interest graph**: reach now driven by topical consistency + demonstrated expertise, not network size. Topic-hopping dilutes reach. ([Hootsuite](https://blog.hootsuite.com/linkedin-algorithm/), [Sprout Social](https://sproutsocial.com/insights/linkedin-algorithm/))
- Format shifts: single-image posts **underperform text-only by 30%**; multi-image carousels ~6.6% engagement; native video gets 2–3x initial distribution of text ([ContentDrips](https://contentdrips.com/blog/2026/06/how-linkedin-algorithm-works-2026/)).
- First 60 minutes of engagement decide reach; company pages dead (~1.6% reach) — personal profile is the asset.
- Implication: Ruben grew on a 2022–2024 wave that no longer exists at that slope. The **system** transfers; the **growth rate** does not. Base-rate every projection down. See strategy/epistemic-map.md.
