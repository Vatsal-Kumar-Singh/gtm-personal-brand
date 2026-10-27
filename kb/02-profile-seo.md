# Profile SEO — the asset every post drives traffic to

Content earns the click. The profile converts it or wastes it. Fix this first;
it is a one-afternoon job and it compounds under every post you ever publish.

## 1. Why the headline is the whole game

The headline is indexed at roughly **5× the weight of any other profile field**,
and the first **~45 characters** are what surface in LinkedIn search results,
Google results, comment bylines and notifications. 🟡 (consistent across many
sources; LinkedIn does not publish weights)

Every comment you leave shows your name and headline. If you are commenting 15
times a day, the headline is your highest-impression asset on the platform — it
gets seen far more than any post.

**Rule: the exact phrase recruiters type must be inside the first 45 characters.**
That phrase is `GTM Engineer`.

## 2. Headline drafts

Three variants for different objectives. Character counts of the first segment
are marked. LinkedIn allows 220 characters.

**A — Job-seeking, keyword-maximal** *(recommended to start)*
```
GTM Engineer | Clay · n8n · Python — I build outbound data pipelines you can measure
```
First 45 chars: `GTM Engineer | Clay · n8n · Python — I build ` ✓ keyword front-loaded,
two of the three highest-frequency tool keywords visible before truncation.

**B — Contract/agency-seeking, outcome-led**
```
GTM Engineer — I make your ICP list provably correct | Clay · n8n · Python · signal engineering
```
Leads with the wedge. Weaker on tool keywords above the fold, stronger on
differentiation. Use once you have inbound and want to filter it.

**C — Proof-led**
```
GTM Engineer | Built an ICP classifier at 0.97 precision on a labeled holdout | Clay · n8n · Python
```
Highest-stopping-power for peers, and the number does the arguing. Slightly
riskier: it invites "prove it," which is fine, because you can.

Do not write "aspiring." It is the single most costly word available to you
here — it removes you from every recruiter search for `GTM Engineer` while
adding nothing a hiring manager wanted to know. You have shipped the work; the
title describes the work, not the tenure.

## 3. The keyword set

Taken from what the postings actually filter on — 3,342 postings analysed. The
percentage is the share of GTM engineer postings naming that tool. ✅

| Keyword | % of postings | Place it in |
|---|---|---|
| **Clay** | 69% | Headline, About, Skills, ≥1 Experience bullet |
| CRM (HubSpot / Salesforce) | 55% | About, Skills |
| Outbound sequencing | 45% | About, Experience |
| **Apollo** | ~40% | Skills, Experience (you have shipped against Apollo exports) |
| HubSpot | 35% | Skills |
| **Python / SQL** | 30% | Headline, Skills, Experience |
| Instantly / Smartlead | ~25% | Skills |
| API integration | 25% | About, Experience |
| **n8n / Make / Zapier** | 20% | Headline, Skills, Experience |

Plus the role and concept keywords recruiters search that are not tools:
`GTM Engineer`, `Go-to-Market Engineer`, `RevOps`, `data enrichment`,
`lead scoring`, `ICP`, `signal-based prospecting`, `outbound automation`,
`web scraping`, `Playwright`, `LLM evaluation`, `sales engineering`.

**Honesty gate:** only claim a tool you could be interviewed on tomorrow. Clay
is in 69% of postings and it is the one keyword you cannot fake — if your
hands-on Clay hours are thin, that is the highest-ROI weekend of your year, and
"I rebuilt my Python classifier as a Clay table and here is where Clay won and
where it lost" is a post nobody else can write. See `internal/open-questions.md`.

## 4. About section — 2,600 characters of indexable copy

Structure that works, in order:

1. **Line 1–2 is a hook** — only ~2 lines show before "see more," same as a post.
   Open with the wedge, not your biography.
2. **What you build**, in plain nouns a hiring manager searches for.
3. **Proof with numbers** — three specific outcomes, each with a figure.
4. **How you work** — deterministic-first, measured, cost-capped. This is the
   differentiator and it belongs in prose, not as a buzzword list.
5. **Stack**, as a scannable line. This is the keyword block.
6. **What you want** — one line, explicit. Full-time GTM engineering roles and
   selective contract work.
7. **How to reach you** — email in plain text.

Rules: written in first person, no third-person "Vatsal is a…", no
"passionate about," no paragraph longer than three lines on mobile. A draft
lives in `drafts/profile-about.md`.

## 5. The rest of the profile, ranked by payoff

- **Featured section** — the highest-converting real estate on the page and the
  most commonly left empty. Pin: the Goodera repo/README, one carousel, one
  teardown post. This is where a hiring manager decides. Do it before anything below.
- **Skills** — order matters; pin Clay, Python, n8n, data enrichment, RevOps to
  the top three shown. Endorsements are near-worthless; the keyword indexing is not.
- **Experience bullets** — each one gets a number and a tool name. "Built X that
  did Y, measured at Z." Recently-updated sections rank above stale ones 🟡, so
  editing your profile is itself a small ranking action.
- **Banner image** — free real estate stating the wedge in six words. Render it
  with your own engine.
- **Custom URL** — `linkedin.com/in/vatsalkumarsingh` or similar. Takes 30 seconds.
- **Open to work** (recruiters-only visibility) — on. It is invisible to your
  network and it puts you in the recruiter-filtered pool.
- **Creator tools / newsletter** — see `03-content-system.md` §6. Not yet.

## 6. Sources

- LinkedIn, Key LinkedIn Keywords for Your Industry — https://www.linkedin.com/top-content/marketing/keyword-research-for-seo/key-linkedin-keywords-for-your-industry/
- GTME Pulse, GTM Engineer Job Market 2026 (3,342 postings) — https://gtmepulse.com/insights/job-market-2026/
- LinkedInRank, LinkedIn SEO Checklist 2026 — https://linkedinrank.com/blogs/linkedin-seo-checklist-2026
- Melanie Goodman, LinkedIn SEO 2026 — https://melaniegoodmanlinkedinconsultant.substack.com/p/linkedin-seo-strategy-2026


## Live headline — recorded 2026-10-23, and two flags

**Current:**

> Growing B2B Companies with SEO/AEO/GEO, Linkedin, Outbound Email by
> Automating Revenue Generation. $300K+ in Pipeline generated across Product
> and SaaS companies.

**Previous:**

> Forward Deployed FullStack GTM Engineer : Content + Outbound + Linkedin +
> CRM + Automation = Revenue Generation

Changed immediately before post 12, which is one of the four simultaneous
interventions logged in `internal/post-performance.md`. The new one is better
copy — outcome-led, specific, and it carries a number, where the old one was
identity-led and ended on an equation nobody reads.

### Flag 1 — the number is stronger than the register allows

`internal/claim-register.md` on this exact figure:

- *"Say **close to $300K**, never **$300K**."* The headline says **$300K+**,
  which is stronger again — "+" asserts a floor where the register records an
  approximation that could sit under.
- The ~$300K is the **franchise/outbound** motion. The headline attributes it
  to *"Product and SaaS companies"*, which is a different market description
  from the work it came from.
- The register also holds a separate **$255K GEO** line and says the two
  *"may both be cited, but never summed into a single headline figure without
  saying which is which."* If the $300K+ is the two added together, that is the
  exact thing the register forbids. If it is not, the market wording still does
  not match the motion.

This is the most-read sentence on the account — every profile click from every
post and every comment lands on it. A number that cannot be defended there is
worth more damage than one in a post.

**Defensible rewrites, same strength, no register conflict:**

> Growing B2B companies with SEO/AEO/GEO, LinkedIn and outbound email by
> automating revenue generation. Close to $300K in pipeline from cold outbound
> alone.

or, if both motions are wanted:

> …Close to $300K in pipeline from cold outbound, plus $255K intent-qualified
> via GEO.

### Flag 2 — "GTM Engineer" is gone from the headline

The old headline led with it. The new one does not contain the phrase at all,
while the content cluster, the hashtag (#GTMEngineering) and this entire repo
are built on it.

Headline and posts are both topic signals and they now disagree. `kb/11` and
the 2026 research both put topic consistency at the centre of distribution, so
this split is worth closing deliberately in one direction or the other:

- **Keep GTM Engineer as the identity** → work the phrase back into the
  headline, since it is what the hashtag and every post reinforce.
- **Move to the SEO/AEO/GEO + outbound framing** → then the content calendar
  should re-cut toward that cluster, and #GTMEngineering is the wrong tag.

Either is coherent. Running both is the scatter the Interest Graph punishes.

### For drafting

Posts should echo the headline's vocabulary, because the classifier reads both
and the headline is the stable half. Current live terms worth recurring in copy:
**SEO, AEO, GEO, LinkedIn, outbound email, pipeline, automation, B2B.**


## Headline v3, proposed 2026-10-27 — one fix left

> Growing B2B Companies with SEO/AEO/GEO, Linkedin, Outbound Email by
> Automating Revenue Generation. $500K+ in Pipeline generated across Product
> and SaaS companies. Forward Deployed Full-Stack GTM Engineer

203 characters, inside LinkedIn's 220. **"GTM Engineer" is back**, which closes
the topic split flagged against v2 — headline, hashtag and content cluster now
agree again.

### Still open: $500K+ is the sum the register forbids

The register carries two separate motions:

- **~$300K** pipeline from cold **outbound** (franchise motion) — *"say close
  to $300K, never $300K"*
- **$255K** intent-qualified pipeline via **GEO**, $50K converted to SQL

300 + 255 = 555. The register's own instruction on these two: *"they may both
be cited, but never summed into a single headline figure without saying which
is which."* A single "$500K+" is that sum, and the "+" asserts a floor on top
of two numbers the register already marks as soft.

It is also attributed to *"Product and SaaS companies"*, where the larger half
came from a franchise/QSR motion.

This is the most-scrutinised sentence on the account. A buyer who asks "where
did the $500K come from?" should get an answer that matches the headline
exactly, and right now it would need unpicking into two motions and two
markets.

### Second issue: GTM Engineer sits outside the search window

Only the **first ~45 characters surface in LinkedIn search** (🟡, consistent
across LinkedIn-SEO sources). The window currently reads:

> `Growing B2B Companies with SEO/AEO/GEO, Linke`

"Forward Deployed Full-Stack GTM Engineer" sits at character ~165 and does
almost no search work there. If it is the identity — and the hashtag, the
cluster and this repo all say it is — it belongs at the front.

### Proposed v4

> Forward Deployed Full-Stack GTM Engineer | Growing B2B companies with
> SEO/AEO/GEO, LinkedIn and outbound email. Close to $300K pipeline from
> outbound, $255K via GEO.

165 characters. GTM Engineer inside the search window, both motions cited and
separated exactly as the register requires, no sum, no asserted floor, and the
market claim dropped rather than mis-stated. Same strength — two real numbers
read as more credible than one rounded one.

