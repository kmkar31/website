# Critique, 2026-12-03 (cycle 251)

Method: ran `python3 tools/check.py . agents/shots` (all pages, phone/tablet/desktop, light/dark, plus stub-image passes at 320, 340, phone and desktop; no failures shown, only sandbox image-not-loaded notes) and `tools/focus_check.py` (OK). Viewed a selection of screenshots. Added probes: layout shift and LCP with delayed 1600x900 stub images (8 pages, 390 and 1366), Home at 861/900/1024, the hold-to-run stamp, and Projects without JS. Compared copy with the oldest commit in this clone (6481ce4, cycle 231; the clone goes no further back). Web fonts and Wix images are blocked, so type is judged in fallback fonts and nothing here judges photo quality or crops. The live site was not tested. Read critic.md, LOG.md (recent entries and searches) and user-critique.md (unchanged since 2026-10-22). Edited no site files.

## Sources consulted
Topics this cycle: image loading priority, alt text, portfolio case-study content, plain language.
- web.dev, Fetch Priority API: https://web.dev/articles/fetch-priority
- W3C WAI, Images Tutorial, tips: https://www.w3.org/WAI/tutorials/images/tips/
- NN/g, UX design portfolios (problem, role, process, results; hiring managers scan): https://nngroup.com/articles/ux-design-portfolios/
- NN/g, plain language for experts: https://www.nngroup.com/articles/plain-language-experts/

Not read: Google's robots.txt page (https://developers.google.com/crawling/docs/robots-txt/create-robots-txt; the permission request went unanswered). Nothing below relies on it.

## Scores
- **AI-tell: 3/10** (was 2; the change is a missed item, not a regression). The visual system reads authored: flat paper, ink rules, hard offset shadows, no gradients, glass, chips on photos, stat strip or card trio. The prose on two project pages does not (finding 2). Moved since last cycle: stamps no longer echo their rows (better).
- **Looks good: 7/10** (unchanged). Coherent in both themes, clean at 861 to 1366. Held back by thin ARGUS and snake pages, long undivided prose, and a disordered sysid page.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1, canonical, OG/Twitter, JSON-LD, sitemap, clear social card, honest ARGUS description. Held back by hotlinked media and weak alt text. Live indexing not verifiable.
- **UX: 7/10** (unchanged). Name, dates, resume and LinkedIn are on the first phone screen, and the Projects heading now shows there. Thin or hard-to-follow case studies and a late Experience section on About hold it.
- **Fun and personality: 7/10** (unchanged). The hold-to-run stamp, struck-through three weeks and 404 line are earned.

No axis is below 7. Findings 1 to 3 are Major on their own merits.

## Cycle 250 fixes
Verified: no overflow at 320/340 in the stub pass; quadrotor "stable" and 0.38 m/s restored; ARGUS and tethered descriptions say "aims to"; stamped row sentences no longer repeat the stamp; Home ledger follows the list on narrow screens; aerobraking problem is one paragraph; 404 sentence removed; About headings consistent. Side effects: finding 8 (tablet ledger) and part of finding 7 (quadrotor wording).

Measured and fine: layout shift with delayed stubs was 0 to 0.053 on all probed pages (stub ratio only, not the real images); the project lead images carry `fetchpriority="high"` and are not lazy, in line with [web.dev](https://web.dev/articles/fetch-priority); the stamp keeps a constant width while counting.

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed.
2. Must not look AI-generated: met visually. Not fully met in the writing on the tricycle and sysid pages (finding 2).

## Ranked findings

1. **Major (accuracy, credibility; owner must confirm). The pad comparison looks self-contradictory.** quadrotor-landing, "The small pad gave 50% more error tolerance and 30% less platform instability than the large one." Read plainly, the small pad is better on both counts, and a smaller pad giving *more* room for landing error is physically surprising (my inference). The older copy (6481ce4) read "offered a 50% greater tolerance for error **but** caused 30% lower platform instability": the "but" signals a trade-off between two numbers, so one of "greater" or "lower" is probably wrong. The de-duplication edits dropped the "but", which hides the problem. A professor will catch this. Fix: ask the owner. Until answered, do not flip either number; cut the 50% tolerance clause and keep "The small pad caused 30% less platform instability than the large one."

2. **Major (AI-tell, plain language; owner note 2). Two project pages read like generated text.** assistive-tricycle: "it was determined that the pedaling mechanism design was of utmost importance", "Utilizing", "To mitigate this issue", "Moreover, it was discovered", "Subsequently". quadrotor-sysid: "To address these challenges", "To mitigate these issues", "This is where a system model becomes crucial", three "However,", and a primer explaining that "behind me" and "to my left" are a local frame. Whoever wrote it, this is the most template-like register on the site, and it contrasts with the plain voice of Home, Raftar and Hasselhoff. Experts also prefer short plain text ([NN/g](https://www.nngroup.com/articles/plain-language-experts/)). LOG.md earlier declined collapsing the sysid Background as taste; I reopen it under the owner's rule. Fix, meaning preserved, no new facts: delete the frame-of-reference paragraph; cut the sysid Background to the grey-box explanation; on the tricycle, "The pedaling mechanism mattered most", "Indian anthropometric data and user studies gave the maximum knee force and range of motion", delete "Moreover, it was discovered that" and "Subsequently".

3. **Major (honesty). The tethered page says the satellites are being launched.** tethered-nanosatellite: "We do so **by launching** a 3U-1U CubeSat system", directly after "This project aims to demonstrate", with no launch, date or flight result anywhere on the site. Cycle 250 fixed this overclaim in the description and row but not in the body. Fix: "The design is a 3U-1U CubeSat system connected by a thin aluminum tether 500 m long." Owner: also say whether libration damping ("was damped") was shown in simulation; do not assume.

4. **Minor (information architecture). The sysid page shows results before it says what they are.** quadrotor-sysid, all viewports. The lead is two plots captioned "Results of the Ct and Croll identification tests", using symbols the page has not introduced; the objective follows, then the model figure that defines them, then the Pitch/Yaw results. The generic "signal / t" drawing sits among real data and adds nothing the sentence above it does not say, with a y axis labelled only "signal". Hiring readers want problem, process, then result ([NN/g](https://nngroup.com/articles/ux-design-portfolios/)). Fix: lead with the symbolic model figure (or no lead), keep the two result rows together after the test description, then the final model; remove the drawing.

5. **Major (content; owner). Row 02, snake robots, still has no method or result.** It asks how to coordinate hyper-redundant robots cheaply and never answers; three photos have no captions. This is the CMU research the Home paragraph leads with. NN/g lists role, process and results as the core of a case study ([source](https://nngroup.com/articles/ux-design-portfolios/)). Needs owner text: his part, the gait or compliance method, one observed outcome.

6. **Major (robustness, performance, accessibility; owner). Media and resume are still hotlinked from Wix.** Home pulls originals for 96 px thumbnails; images lack intrinsic dimensions; alt such as "second view", "third view" and "team figure" does not convey the image's purpose ([W3C WAI](https://www.w3.org/WAI/tutorials/images/tips/)). Needs local files and resume.pdf.

7. **Minor (copy; partly cycle 250). Quadrotor wording.** (a) "...while the platform was stable and moving slower than 0.25 m/s. At its highest speed of 0.38 m/s, the drone completed": "its" now points at the drone. Write "At the platform's top speed of 0.38 m/s". (b) The pager teaser on ARGUS and Raftar, "Landing success: 100% (small pad, stable, under 0.25 m/s)", is a spec line that wraps awkwardly. Keep the full condition in the fact strip and use a plain teaser from existing copy, e.g. "Landing a drone on a robot driving in a circle".

8. **Minor (IA; cycle 250 side effect). The "For the record" ledger is buried on tablet and links nowhere.** index.html at 820: it now sits after all nine rows, just above the footer, although the width has room for it under the intro. It is also the only mention of internships on Home and has no link. Fix: between 621 and 860 px place it under the intro (grid-row order; it has no focusable content today, but keep reading order sensible), and link "Internships" to about.html#experience.

9. **Minor (UX, scanning). Experience comes last on About.** about.html at 390: the 11-item skills list comes first; Education starts about 1.5 screens down and Experience (Seagate, the strongest evidence) more than two screens down. Fix: order Experience, Education, Skills, and update the "On this page" list to match.

10. **Minor (internal linking; owner to confirm). Pin-puller thread is invisible.** Home ledger "Pin-puller for a 3U CubeSat, 2022", the York bullet on About and the tethered page's "pin-puller mechanism" are never connected. If they are the same work (not stated anywhere; confirm first), linking them turns a ledger line into a story and gives the tethered page his role. If not, do nothing.

11. **Minor (content; owner).** Current status or availability; his role in ARGUS and aerobraking; baseline for 46 orbits; units for the aerobraking action list; support for Raftar's "one-fifth the weight of a Ferrari"; a fitted value or validation error on sysid as text.

12. **Nit (fun). The 99-second clock ends on nothing.** hasselhoff-submarine: holding to the end shows "0 seconds" until release. Optional payoff using the page's own behaviour: at 0, show "Sub resurfaces" (the page says it resurfaces after a landing, so word it carefully, e.g. "Time's up"). No new motion.

13. **Nit (UX, phone). The first Projects row still has a four-line meta stack** (01, stamp, Start here, tags) while other rows put number and tags on one line. Put "01" and "Start here" on one line.

14. **Nit (consistency).** Hasselhoff uses title case ("User Experience", "Source Code"); the rest of the site uses sentence case.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; dark theme in the same language.
- Name-first hero with dates; struck-through three-weeks highlight.
- No horizontal overflow from 320 px up in the automated passes; focus_check OK.
- Low measured layout shift; lead images prioritised.
- "Aims to" wording on ARGUS and tethered descriptions; quadrotor condition and top speed.
- Hold-to-run stamp with hint; "Module count is illustrative"; Hasselhoff's "not yet been tested in a large body of water".
- Home and Projects thumbnails with drawing or text fallback; Previous/Next; styled 404; social card.

## Verdict
The site meets the owner's visual direction and the cycle 250 fixes hold. The remaining problems a careful reader would notice are in the words: a pad comparison that appears to contradict itself, a sentence that implies a satellite launch, and two pages whose stiff connective prose sounds generated next to the plain voice elsewhere. Those three can be handled now without inventing anything, as can the sysid page order and the small ordering fixes on About and Home. The larger gains (snake method and result, local media, resume, status) still wait on the owner.
