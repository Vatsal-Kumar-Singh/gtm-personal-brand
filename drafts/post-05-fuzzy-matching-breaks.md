# Post 5 — where the fuzzy matching breaks


**Marathon check:** none · an engineering post about identity-resolution thresholds in a matching script. It touches no framework in the deck, and recording that is the point of the check.

**Figure check:** none · kb/10 §6. The two-floors structure is already the
shape of the argument and a figure would compete with it.

**Why this and not the calendar's row 5.** Originally because post 4's caption
promised *"next post is where this breaks"* — but that line was cut before
publishing, so the promise no longer exists and the choice has to stand on its
own. It does: this is the direct continuation of post 4's strongest slide
(identity resolution), it is archetype 4, the highest-trust one, and every number
in it is ✅ rather than 🟠, which is rare on this account.

**The reversible part.** Week 5's plan puts Wed 14 (the bulk file) *before*
Thu 15 (fuzzy matching). With the promise gone, that order is equally defensible
and swapping the two costs nothing — neither post depends on the other.

**Artefact:** `MUF Database Builder/FDD Parser/Code/2_ai_match.py`, read directly
2026-09-23. Every number below is configuration or a documented comment, so it
is ✅ rather than 🟠 — anyone can open the file.

**Confidentiality:** Asset 3 is 🟠 amber. The source comment illustrates the
threshold problem with a real operator name and two real QSR brands. Neither
appears here. The shapes are described generically.

---

## FINAL — ship this one

One fuzzy-match threshold. Wrong in both directions.

I had it too loose for company names and too tight for people's, which I only worked out after it had quietly done both.

The job was collapsing 54,615 franchise records into real operators. Same person, four brands, four spellings of their name.

I was running two different comparisons without noticing, and they don't sit on the same scale.

Inside one brand you're comparing companies, and the same operator's entity turns up as a longer version of itself. The trading name, then the trading name with a principal's name tacked on. Those come out in the 90s. Put the floor at 60 and you merge two real companies that share one word.

Across brands you're comparing people. Mike and Michael, or Bill and William. Same human, and I watched the score fall into the 60s. Put the floor at 82 and you never merge them at all.

So there are two floors. 82 inside a brand, 60 across brands. Above 96 it merges without asking, and everything in between goes to an LLM to rule on name variants and geography.

Worth being precise about what the model is allowed to do there. The thresholds are a rubric and I wrote them. It rules inside the band I drew and it doesn't get to move the band, which is the same rule I'd apply to an ICP or to anything else that scores people: I don't let the thing doing the judging also decide what good looks like.

The algorithm had to split too. Token set ratio inside a brand, because one name sits inside the other. Token sort ratio across brands, because people write their names in different orders.

Now the part I got wrong on purpose, which I'd rather say than have someone find.

Comparing every cross-brand pair is 1.33 billion comparisons. The code only compares inside the same state, which takes it to about 25 million. About fifty times faster.

It also means an operator running one brand in one state and another brand in a different state never gets matched. I know. I chose it. There's a comment in the source admitting it.

I'd call that the honest version of "we deduplicated the list."

What is the trade-off in your pipeline that you know about and have never written down?

#GTMEngineering

---

## Notes

**Why this is the strongest post in the queue so far.** `kb/03` §1 calls the
failure post the highest-trust archetype and the one competitors structurally
cannot write, because they never measured and so never found out. This one goes
further than a failure: it is a *deliberate* wrong answer, quantified, with the
reason. Nobody posts that.

**The one-line test.** Could a GTM engineer with no measurement discipline have
written this? No — you only learn that one threshold breaks in both directions
by running it and watching both failure modes happen.

**Every number is ✅, not 🟠.** Unusual for this account. 82, 60, 96, 1.33
billion, ~25 million and the two algorithm names are all configuration or source
comments, not measured outcomes. They are assertable precisely because anyone can
open `2_ai_match.py` and check.

**What is deliberately not here.** The source comment names a real operator and
two real QSR brands to illustrate the subset-match problem. Asset 3 is amber, so
neither appears. "The trading name plus a principal's name tacked on" carries the
same point with no client data in it.

**This corrected post 4.** Slide 7 said *"Below 60%, reject"*, which is the
README's simplification and only true cross-brand. The code has two floors. The
slide and the claim register are both fixed.

**Figure:** none. `byline` §6 — plain is a legitimate outcome, and the two-floors
structure is already the shape of the argument. Nothing gets logged in the
register's *In use so far* table.
