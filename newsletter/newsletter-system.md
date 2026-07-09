# Newsletter System — "How to AI" cloned

Full teardown of Ruben's newsletter, then the reusable issue template. His newsletter is the business's center of gravity: LinkedIn rents the audience, email owns it.

## Teardown: How to AI (ruben.substack.com)

**Positioning** — practical AI for non-technical people. Anti-positioning is explicit: *against* academic jargon, coding-heavy tutorials, and news-firehose newsletters. "A survival guide to AI, written like IKEA instructions."

**Promise** — "everything you need to leverage AI in 20 minutes per week." The promise is a *time budget*, not a topic. That's the clone-worthy move: subscribers buy relief from keeping up, not information.

**Scale** — ~300k weekly readers / 789k+ listed subscribers. Free 2x/week; paid tier exists (upgrade page) with pricing not publicly surfaced.

**Cadence** — promised 2/week, observed ~3/week (May–Jul 2026). Depth-over-daily is part of the positioning.

**Title anatomy** — observed archive, 12 consecutive issues:

| Title | Subtitle |
|---|---|
| How to set up Claude Cowork | Learn 80% of Claude Cowork in 20 minutes |
| AI will fail | Experts all agree |
| Claude + Linkedin | How to train Claude on your (best) Linkedin posts |
| Vibecoding | (for people who will never, ever code) |
| Claude replaced me | You don't need to read me anymore |
| Stop using your own Claude at work | (without getting fired) |
| being good at ai is (stupidly) simple | a survival guide to AI, written like IKEA instructions |
| Claude 101. | Don't read my 21 Claude guides. Only these 7 articles |
| AI is a slot machine | And you need to be an AI gambler |
| AGI by 2030 | So I asked him what happens to humans next |
| Stop learning Excel | I tried every single AI to make spreadsheets. This is the best way |
| You can't beat AI | AI gets 5x cheaper every single year. Do you? |

Pattern: **2–5 word title that provokes (fear, contrarianism, or a forbidden shortcut) + subtitle that either deflates it with specificity or raises the stakes.** Lowercase used deliberately for intimacy. Title formula bank:
- `[Tool] 101.` + "don't read everything, only X"
- `Stop [normal behavior]` + "here's the replacement"
- `[Dramatic claim about AI]` + expert/data subtitle
- `[Tool] + [Platform]` + "how to [outcome]"
- `[Confession/self-deprecation]` + twist

**Issue anatomy** (reconstructed from issues + about page):
1. Cold open — 2–4 short lines, same hook mechanics as LinkedIn posts.
2. Stakes — why this matters this week, one paragraph.
3. The walkthrough — numbered steps, one screenshot per step with arrows drawn on, each step doable same-day. This is the body; ~80% of the issue.
4. Recap box — checklist of what you now have.
5. One CTA — paid upgrade, EasyGen, or share. Never stacked.

**Growth loop** — every LinkedIn post CTA points at a free resource gated by email (Notion doc, guide, "Skills" pack) → welcome sequence → 2x/week issues → paid tier + product. Substack Notes and recommendations add platform-native discovery. The $1 tripwire era (2,700+ sales) shows the pattern: minimum-viable transaction converts audience → customer list.

## Clone: the issue template

File pattern: `creator-engine/newsletter/issues/YYYY-MM-DD-<slug>.md`

```markdown
# [2–5 word provocative title]
## [Subtitle: deflate with specificity or raise stakes]

[COLD OPEN — 3 lines max, hook mechanics from recipes/hooks.md]

[STAKES — one paragraph: what changed, why the reader's current
approach now costs them something]

### Step 1 — [verb phrase]
[2–4 sentences. One screenshot, arrows drawn on. Reader can do
this in the next 10 minutes.]
### Step 2 — [verb phrase]
...
### Step N (≤7)

**You now have:** [checklist recap, 3–5 items]

[ONE CTA — rotate weekly: subscribe / free asset / offer.
Never two CTAs in one issue.]
```

Rules carried over: written to one person, second-person throughout; every issue is a *workflow*, not an opinion; screenshots > prose; a reader who does the steps gets an artifact the same day.

## Taj's launch parameters (decided at G2, defaults below)

- **Platform**: Substack. Rationale: zero cost, Notes + recommendations = built-in discovery, his entire loop is proven there. Revisit beehiiv only if referral mechanics become the growth engine.
- **Cadence**: 1/week fixed (Tuesday), not 2/week — capacity honesty with three parallel ventures. A missed week is a red flag in the Friday review.
- **Name/promise**: decided at G2 with lane data (see PLAN.md). Lane A (generalist) clone: "practical AI in 20 min/week." Lane B (niche): "AI operations for clinicians/health founders — one workflow a week." The promise stays a time budget either way.
- **Lead magnet at launch**: one gated asset assembled from what already exists (e.g., "the exact agent workflow that writes my content" or PiaB clinician-facing AI starter kit). Must exist before issue #1 — every LinkedIn post CTA needs somewhere to send people.
- **Paid tier**: not before G3, and only with ≥500 subs and a warm-DM validation pass (monetization.md).

## Metrics that matter (logged Fridays in STATE.md)

Subs total, subs added, open rate, click rate on the single CTA, LinkedIn-post → sub conversion per post. His benchmark to beat at small scale: a post that sends >5 subs is a working funnel post — recipe-tag it and repeat it.
