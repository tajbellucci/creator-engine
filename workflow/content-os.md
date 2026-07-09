# Content OS — the cloned workflow, adapted

Ruben's production system reconstructed end-to-end, then mapped onto Taj's existing agent infrastructure. His system assumes one human + EasyGen. Ours replaces EasyGen with Claude Code + skills, which is strictly more capable.

## 1. The daily loop (60 minutes, non-negotiable)

Ruben's own budget, kept verbatim because it is the load-bearing habit:

| Block | Time | What happens |
|---|---|---|
| Draft | 20 min | Tomorrow's post: pick recipe → run /creator-post → taste-pass the best variant |
| Engage | 30 min | 15 min replying to every comment on today's post (first 60 min after posting matter most in 2026); 15 min commenting on 5–10 large accounts in-niche |
| Network | 10 min | DMs + 5–10 connection requests to commenters/ICP |

Rules from his data:
- Post daily, or at minimum Mon–Fri (he does 5/week). A missed day is logged in STATE.md — the streak is the metric.
- Post window: 8:00–10:00 in the *audience's* morning. Taj's audience decision (G0) sets the clock: Pakistan clinicians → PKT morning; global AI audience → US-East morning.
- Reply to every comment in hour 1. 2026 algorithm weighs first-60-minute engagement heavily.
- Never post and ghost; never post twice a day (cannibalizes reach).

## 2. The weekly loop (Friday, 30 min — same rhythm as /piab review)

1. Pull the week's numbers into STATE.md metrics table: impressions, engagement rate, follows gained, profile views, newsletter subs, DM conversations started.
2. Update the **recipe leaderboard** in recipes/RECIPES.md — engagement per recipe, per hook type.
3. Flag anomalies (any post >2x or <0.5x baseline) → one-line diagnosis each.
4. Check epistemic-map sensors (strategy/epistemic-map.md §sensors) and kill/pivot criteria.
5. Draft next week's 5 post slots (topic + recipe pairing only, not full drafts).

## 3. The Master Context file

Ruben loads a "Master Context" before any AI drafting: tone + goals + 3 best examples. Ours lives at `creator-engine/master-context.md` (created at G0):

```
# Master Context — Taj
## Voice
[3–5 rules extracted from Taj's best writing — G0 task, use /creator-post calibration mode]
## Goals
[current gate + funnel target]
## Best 3 posts so far
[verbatim, updated at each Friday review as better ones ship]
## Never
[banned: corporate tone, hashtag walls, engagement bait phrasing, unverifiable claims]
```

Every drafting agent reads this file first. It is the difference between "generic AI output" (Ruben's listed failure mode) and voice.

## 4. The meta-workflow: recipe extraction from any creator

This is Ruben's own published pipeline ([Claude + LinkedIn](https://ruben.substack.com/p/claude-linkedin)), which we run pointed at him and, later, at any creator worth mining:

1. **Scrape**: Apify LinkedIn-posts scraper on target profile → CSV (posts + engagement). ~$2–5. ⚠️ ToS/account-risk check first — see epistemic-map KU-8. Fallback: manual capture of top 20 posts (slower, zero risk).
2. **Analyze**: feed CSV to Claude — "decision-ready report on what's actually working": engagement per post, outliers vs baseline, format/angle/hook breakdown → report + SOP.
3. **Recipe-ize**: convert SOP into recipe cards in recipes/RECIPES.md (structure-level patterns only, never text).
4. **Skill-ify**: recipes are wired into /creator-post so drafting always starts from a proven skeleton.
5. **Re-run quarterly**: recipes decay as the algorithm moves; the pipeline is the durable asset, not any single recipe.

Status: steps 2–4 already seeded from public research (12 recipes live). Step 1 against his full archive is a G1 upgrade, pending the ToS check.

## 5. Drafting pipeline (maps to existing house infra)

Ruben: research → Google Docs → EasyGen rewrite → taste pass.
Ours, using the content-desk pattern (writer agents + fresh-context checker):

1. **Slot**: weekly plan names topic + recipe.
2. **Draft**: /creator-post generates 3 variants from the recipe skeleton + 10 hooks (Ruben generates ~100 hook variations; 10 is the useful density at our volume — taste sharpens with reps, which is his actual point).
3. **Grade**: fresh-context checker scores against master-context.md voice rules + the 2026 checklist (recipes/RECIPES.md §checklist). Fail → one redraft cycle max, then human.
4. **Taste pass**: Taj edits the winner — the human 20%. Never ship unedited AI output (his failure mode #4).
5. **Land**: `creator-engine/posts/ready/YYYY-MM-DD-<slug>.md`, buffer ≥ 3 posts deep at all times. Buffer empty = red flag in Friday review.

## 6. Visuals

His rules: image occupies 80% of screen → always attach one; scrappy unbranded 1080×1350 beats designed; 2026 addendum — single static image now *underperforms text by 30%*, so default to (a) text-only with strong whitespace rhythm, (b) multi-image carousel / PDF document for how-tos (6.6% ER, his "24 slides" pattern), or (c) native video ≥ screen-recorded demo (2–3x initial distribution). Screenshot-with-arrows (his newsletter aesthetic) works as carousel slides and costs minutes.

## 7. Division of labor

| Role | Who |
|---|---|
| Topic selection, taste pass, comments/DMs (trust) | Taj — cannot be delegated |
| Drafts, hooks, grading, metrics tables, recipe updates | Claude agents |
| Scrape + analysis re-runs | Claude, quarterly |

Trap this table exists to prevent: automating the engagement blocks. Ruben's growth is 50% comment-section labor. Automate drafting, never relationships.
