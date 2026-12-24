# CONTEXT: Taj's social media work (read this first)

This file keeps every Claude in step: Claude chat (the "Social media" project), Claude Code, and the social-media channel in Claude Duet. Read it before you draft or post anything. After any post, decision or new rule, update it and commit.

Last updated: 24 Dec 2026 (Karachi time).

Note: this repo is public. Keep phone numbers, addresses, family, health, private money figures, other people's emails and account or post ids out of it.

## Who the content is for

- Taj Magsi shares "AI bites and funded opportunities" on LinkedIn and X.
- Content lane, his words: "open for all... I must share the opportunities for global south rather than the global north." Also: "anyone in the Middle East can apply that as well... my one positioning that I share for Global South."
- So an opportunity post is only for programmes open to everyone, that people in the Global South and the Middle East can apply to from home. Skip programmes tied to one country or city.

## How he wants posts

- Style: "Opportunity Breakdown" (R13). Full recipe: `recipes/r13-opportunity-breakdown.md`.
- LinkedIn shape (from his 10 Dec MBZUAI post): bold hook, bold headings, the programme's link in the post, then these closing lines:
  - "Send it to a friend..." line
  - "♻ Repost to help someone find this."
  - "Follow @Taj Magsi for AI bites and funded opportunities."
- No profile link in the follow line. Buffer can't tag his own profile, so he edits the live LinkedIn post to make "@Taj Magsi" a real tag.
- Bold only on LinkedIn, never on X.
- X is a free account: every post in a thread stays under 280 characters.
- Captions short, easy for him, written to spread ("viral"). Plain words, no em dashes.
- Check every fact on the programme's own page and say what the page doesn't state.
- Drafts first, in an editable doc he can change. Nothing is posted without his yes.

## Image style

- 24 Dec: he disliked the screenshot card for Stipendium Hungaricum and wanted a viral one showing the money. New money card (black, big yellow amount, short tags, deadline bar, same footer) is in `social-posts/stipendium-hungaricum/` in the Duet files. Use it as an option next to the screenshot style.

- A screenshot of the programme's own page, hero header only (nothing below it), in a plain browser frame: three dots, no URL bar, no tag, no menu icon. The page fills the card.
- Footer: "<Programme> · <deadline>" and "Taj Magsi".
- Sizes: LinkedIn 1080x1350, X 1600x900.
- Don't reuse other creators' images. Free stock sites can't be downloaded from cloud sessions.

## Posting setup

- Buffer, organisation "My Organization", has LinkedIn (Taj Magsi) and X (BellucciTaj). Facebook and Instagram aren't on Buffer; he posts those himself.
- Buffer's timezone is unset, so always give times with +05:00 (Karachi).
- Buffer file uploads are blocked from cloud sessions. Workaround he chose: upload the image to his Google Drive, set "anyone with the link" to reader, then give Buffer `https://drive.google.com/uc?export=download&id=FILE_ID`.

## Positioning (options he picks from, never the only version)

- Current LinkedIn headline (his pick, 12 Dec): "Build a startup with AI in days. Scale it with AI employees. I did it, so can you | AI Builder | AI Workflows & Enablement | Speaker | Founder, Vertical Guild | Co-founder, DilKiBaat | National award winner 🏆"
- Full kit: `social-posts/positioning/linkedin-kit.md` (About, experience, bios for X, Instagram and Facebook).
- His rules: no "solo", no team size, no exact DilKiBaat numbers in public text ("thousands of conversations", "more than a hundred sessions"), no follower counts, no Launch Lab for now, "applied psychology" only in the About, award said as "National award winner 🏆" with P@SHA named in the About.
- Two more positioning variants (AI enablement; AI + psychology + business) are kept out of this public repo because they hold exact figures. The AI + psychology + business one is in the opp-hub repo at `profile/positioning.md`.

## Posting log

| Date (Karachi) | Programme | Where | Status |
|---|---|---|---|
| 12 Dec 2026 | Astera Residency ("Why not you?" version) | LinkedIn + X thread | Posted |
| 13 Dec 2026, 5:46 PM | Thiel Fellowship (R13) | LinkedIn + 5-post X thread | Posted; he adds the @ tag on LinkedIn |
| 14 Dec 2026 | KAUST research internship (VSRP) | X 9 AM, LinkedIn 5 PM | Scheduled on Buffer for that day |
| 15 Dec 2026, 1:25 AM | BlueDot Frontier AI Governance | LinkedIn + 3-post X thread | Posted; he adds the @ tag on LinkedIn |
| 11 Dec 2026 | Claude Corps fellowship | none | Parked: US only |
| 13 Dec 2026 | InnoFounder Hamburg | none | Parked: Hamburg only |
| 16 Dec 2026 | Gates Cambridge | LinkedIn + 5-post X thread | Posted; he adds the @ tag on LinkedIn |
| 24 Dec 2026, 4:24 PM | Stipendium Hungaricum v2 (hero screenshot card) | LinkedIn + 5-post X thread | Replaced; he deletes these live posts himself |
| 24 Dec 2026, 4:38 PM | Stipendium Hungaricum v3 ("Hungary will pay you to study in Europe", money card) | LinkedIn + 5-post X thread | Posted; he adds the @ tag on LinkedIn |

Drafts for all of these are in `social-posts/drafts/`. Images are in the Claude Duet channel's files.

## Open items

- He still adds the "@Taj Magsi" tag on the live LinkedIn posts for Thiel and BlueDot.
- `STATE.md` and `PLAN.md` are from July and out of date. This file is the current state.

## How to keep this in sync

1. Pull before you start.
2. After any post, decision or new rule, update the log or rules here and commit with a short message.
3. Push, so Claude chat, Claude Code and Claude Duet all read the same file.
