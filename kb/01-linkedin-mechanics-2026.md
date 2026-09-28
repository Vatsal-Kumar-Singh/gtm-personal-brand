# LinkedIn mechanics — what actually moves a post (2026)

Platform facts, with confidence attached. Where sources disagree, the
disagreement is recorded rather than resolved — see §6. Claim ratings live in
`internal/claim-register.md`.

> **Read this caveat first.** The best-sourced benchmark data on the internet
> (Socialinsider, 1.3M posts) is collected from **16,645 business pages**, not
> personal profiles. Your entire play is a personal profile, where reach
> mechanics differ. Treat format benchmarks as *directional for personal
> profiles, reliable for pages*. This caveat is load-bearing and most blog posts
> quoting these numbers omit it.

---

## 1. Personal profile beats company page

Personal profiles generate roughly **5× the engagement of company pages**, and
organic reach overall is down ~50% YoY. 🟡 vendor-reported, directionally
consistent across many sources.

Consequence: your personal account *is* the distribution channel. Do not build a
company page for the agency before the personal profile works. The page will
inherit nothing.

## 2. Hashtags do not distribute anything any more

LinkedIn retired hashtag following in 2024. Posts with **no hashtags outperform
posts with them by 5–10%**, and **10+ hashtags carries a 30–50% visibility
penalty**. 🟡

What replaced them is **Topic Authority**: the platform reads the full copy and
builds a topic fingerprint for the account. Distribution follows the fingerprint.

Consequences, and these are the actionable ones:

- **The subject word must be in the copy**, early, in plain text. Not in an
  image, not in a hashtag, not implied.
- **A narrow, repeated subject compounds.** Posting across scattered topics
  dilutes the fingerprint and every post on the account travels worse. This is
  the distribution argument for the five-pillar discipline in `00-positioning.md`
  — not just an editorial preference.
- Hashtags: **0–3, restating the subject already in the copy.** Never `#AI`,
  `#Innovation`, `#DigitalTransformation` — category labels, not topics.

## 3. The first 60–90 minutes decide the post

Early engagement velocity triggers expansion to 2nd/3rd-degree. Posts under
~500 impressions in the first hour rarely recover. 🟡

The algorithm weights, in rough descending order: **dwell time**, **saves**,
**comments** (worth materially more than likes), **reshares with commentary**,
then likes. Comments in the first 90 minutes matter more than comments later.

Practical: be at your desk for 45 minutes after posting. Reply to every comment
with something that adds a fact — replies are comments too, and a reply that
says "thanks!" adds no dwell time.

## 4. Format hierarchy

Socialinsider, 1.3M posts / 16,645 business pages, Jan 2024 – Dec 2025. ✅ for
pages, 🟠 as a proxy for personal profiles.

| Format | Engagement rate | YoY | Posts/month (avg) |
|---|---|---|---|
| Native document (carousel PDF) | **7.00%** | +14% | 2 |
| Multi-image | 6.45% | — | 1 |
| Video | 6.00% | +7% | 4 |
| Image | 5.30% | +9% | 7 |
| Text | 4.50% | +12% | 1 |
| Poll | 4.20% | — | 1 |
| Link | 3.25% | — | 4 |
| **Overall average** | **5.20%** | +8% | — |

Two things to read out of that table beyond the ranking:

- **Documents are the highest-performing and second-least-published format.**
  2 posts/month average against 7 for images. That is an arbitrage, and it is
  the one you are best equipped to exploit — you already own a renderer.
- **Links are last, at 3.25%.** External links are reportedly penalised ~60% 🔴.
  Put links in the first comment, or omit them and let people ask.

## 5. Where the sources contradict each other

Recorded, not resolved. Do not let a confident blog post talk you out of noticing
these.

**Documents vs text for reach.** Socialinsider has documents top by engagement
rate (7.00% vs 4.50%). Other 2026 sources claim carousels reach 2–3× further
than text; *others still* claim native text posts averaged 28% higher reach and
34% better engagement than carousels. These cannot all be true. Likely causes:
engagement *rate* vs absolute *reach* are different metrics, and page data vs
personal-profile data behave differently.
**Working assumption:** documents win on dwell and saves; text wins on raw
reach for a small account with no audience yet. Test it yourself — §7.

**"Text-only converts best for consultants."** Several inbound-consulting
sources insist text-only is the highest-converting format for DMs, even where
carousels win on engagement. Plausible and unmeasured. 🟠 Treat as a hypothesis:
engagement and conversion are not the same objective, and you care about DMs.

**"AI-generated posts get 45% fewer interactions."** 🔴 Widely repeated, no
traceable methodology, and no stated definition of "AI-generated." Do not repeat
this number publicly. The underlying advice — do not publish unedited model
output — stands on its own without a fake statistic.

**"20 comments/day → 200–500 followers/month."** 🔴 Vendor claim. The mechanism
(your comments surface to the author's followers) is real; the conversion rate
is not evidenced.

## 6. Posting cadence

Consistency beats volume, and 3–4 posts/week is the consensus floor at which
growth becomes visible in 2–3 months, with month one the slowest. 🟡

For a working full-time job, the sustainable shape is **3 posts/week + daily
commenting**, not 5 posts/week and burnout in three weeks. See
`03-content-system.md` for the weekly operating loop.

## 7. Measure it yourself — the only trustworthy source

Every number above is someone else's account. Your own data beats all of it
within about eight weeks. Log every post in the tracker
(`kb/05-tool-stack-free.md` §6) with: format, pillar, hook, posting time,
impressions at 1h / 24h / 7d, comments, saves, profile views, DMs.

The metric that matters is **not impressions**. It is:

1. **DMs and inbound** — the actual objective
2. **Profile views** — intent to evaluate you
3. **Saves** — the strongest content-quality signal LinkedIn gives you
4. Comments, then impressions, last

A 900-impression post that produced two DMs from GTM leads beat a
20,000-impression post that produced none. Record it that way or you will
optimise for the wrong thing within a month.

## Sources

- Socialinsider, LinkedIn Organic Benchmarks 2026 — https://www.socialinsider.io/social-media-benchmarks/linkedin
- Grow with Ghost, format comparison 2026 — https://www.growwithghost.io/blog/linkedin-post-formats-ranked-text-vs-carousel-vs-video-vs-polls-2026/
- Windmill Growth, formats that drive revenue — https://windmillgrowth.com/blogseo/linkedin-content-formats-that-drive-revenue-2026
- DSMN8, algorithm guide 2026 — https://dsmn8.com/blog/the-social-media-managers-guide-to-the-linkedin-algorithm-in-2026/
- Oktopost, carousel best practice — https://www.oktopost.com/blog/linkedin-carousel-pdf-best-practices/
