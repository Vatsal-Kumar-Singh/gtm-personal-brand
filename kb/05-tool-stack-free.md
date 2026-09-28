# The free stack

Constraint: **$0/month.** Everything below is either permanently free, or you
already own it. Where a popular tool is *not* actually free, it says so — the
blog posts recommending them mostly do not.

## 1. The recommendation, short

| Job | Use | Cost |
|---|---|---|
| Writing / drafting | Claude Code + the skills in this repo | owned |
| Creatives | **your own renderer** (`linkedin-content-engine`) | owned |
| Creatives, one-off | Canva free | $0 |
| Scheduling | LinkedIn native scheduler | $0 |
| Analytics | LinkedIn native + your own Google Sheet | $0 |
| Formatting / preview | AuthoredUp free web tools | $0 |
| Automation | n8n self-hosted | $0 |
| Idea capture | `drafts/queue.md` in this repo | $0 |

## 2. Creatives — you already own the best tool available to you

`D:\PBX Code\linkedin-content-engine` renders LinkedIn creatives from HTML/CSS
templates via Playwright, with Inter and Poppins bundled, a design system, a
design-critic pass, and **byte-identical deterministic output seeded from the
post id**. Nothing on the free market does that. Canva cannot be version
controlled, diffed, or regenerated identically.

This matters twice over:

- It removes the main reason people skip the highest-performing format
  (documents, 7.00%, second-least-published — the arbitrage in
  `01-linkedin-mechanics-2026.md` section 4).
- **The renderer is itself a post.** "I built a deterministic carousel renderer
  so my creatives are reproducible" is on-wedge and nobody else can post it.

What it needs before it can serve this account: a personal brand config
(`engine/config/brand.yaml`) distinct from the client one, and a 4:5 1080x1350
carousel template. That is the highest-ROI build in this whole project — see
`internal/open-questions.md` section 2.

Fallbacks, genuinely free: **Canva** free tier (templates, exports PDF),
**Figma** free tier (better control, slower), **PostNitro / aiCarousels** free
tiers (fast, usually watermarked — the watermark is off-brand, avoid).

## 3. Scheduling

**LinkedIn's own scheduler is free, unlimited, and schedules up to 3 months
ahead.** It is the right answer. Third-party schedulers add queue management you
do not need at 3 posts/week, and posting through the API has a persistent
folk-belief cost in reach that is unproven but not worth testing while small.

If you later want a queue: **Buffer free** (10 queued posts per channel) or
**n8n self-hosted** driving the LinkedIn API.

Caveat: scheduled posts still need you present for the first 45 minutes. Schedule
for times you will actually be at a keyboard, not for a theoretically optimal hour.

## 4. Analytics — and what is not free

- **LinkedIn native analytics** — free: impressions, engagement, follower growth,
  profile views, search appearances, and the demographics of who saw a post.
  Sufficient for the first six months.
- **AuthoredUp** — **not free.** $19.95/mo, 14-day trial, no permanent free tier.
  Its free *web tools* at `authoredup.com/tools` (post formatter, preview) are
  genuinely free and useful — use those, skip the subscription.
- **Shield** — paid, no free tier.
- **Taplio free tools** — headline generator, post formatter, viral post finder,
  basic analytics. Free, no subscription. Useful for the viral-post finder as
  competitive research; ignore its AI writer, which produces exactly the
  homogenised output your wedge is positioned against.

There is **no worthwhile free LinkedIn analytics product in 2026.** Native plus
your own tracker beats every free tier on the market, because the metrics you
care about (DMs, inbound quality) are not in any of them anyway.

## 5. Writing

Claude Code, plus the three skills in `.claude/skills/`. The skills exist so the
voice, the evidence discipline and the pre-ship checks are applied every time
rather than remembered sometimes.

**The rule that protects the wedge:** never publish unedited model output. Not
for the folk-statistic reason (see `01-linkedin-mechanics-2026.md` section 5 —
that number is unsourced), but because your entire position is that you measure
things other people assert. Homogenised prose reads as someone who does not.
Draft with the model; the specifics, the caveats and the numbers are yours.

## 6. The tracker — build this in week one

A Google Sheet. One row per post. Columns:

```
date | archetype | pillar | format | hook (first line) | post time
impressions_1h | impressions_24h | impressions_7d
comments | saves | reposts
profile_views_that_day | DMs_received | DM_quality (peer/buyer/recruiter/spam)
notes
```

`impressions_1h` and `saves` are the two most diagnostic columns and the two
that no free tool will keep for you. `DMs_received` is the objective. Review
monthly: which archetype, which hook shape, which posting hour.

By week eight this sheet outranks every benchmark in
`01-linkedin-mechanics-2026.md`, because it is measured on your account instead
of 16,645 business pages.

## Sources
- AuthoredUp pricing 2026 — https://voicemoat.com/blog/authoredup-pricing-2026-breakdown
- AuthoredUp, free LinkedIn scheduling tools — https://authoredup.com/blog/free-linkedin-scheduling-tool
- Taplio, LinkedIn tools 2026 — https://taplio.com/blog/linkedin-tools
- ConnectSafely, free carousel generators 2026 — https://connectsafely.ai/articles/best-linkedin-carousel-generators-free-ai-tools-2026
