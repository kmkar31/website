# Critique, 2026-12-03 (cycle 250)

Method: ran `python3 tools/check.py . agents/shots` (all pages, phone/tablet/desktop, light/dark, plus the placeholder-image pass; no failures reported, only sandbox image-not-loaded notes) and `tools/focus_check.py` (OK). Viewed a selection of the screenshots across phone, tablet and desktop in both themes, with and without stubbed images, plus og.png. Added probes at 320, 340 and 360 px (including rebuilds of commits 3d3dc74 and 5b7accb for comparison), compared copy against git history, and checked titles, descriptions, headings and JSON-LD in the HTML. External hosts (Wix, LinkedIn, CMU, the live site) are unreachable from the sandbox; web fonts are blocked in these runs, so type is judged in fallback fonts; grey placeholders say nothing about photo quality or crops. Read critic.md, LOG.md (recent entries and searches) and user-critique.md (unchanged since 2026-10-22). Edited no site files.

## Sources consulted
Fetched and read through WebFetch (topics: reflow, grid track sizing, objective web writing):
- WebAIM, Reflow (WCAG 1.4.10 at 320 CSS px / 400% zoom): https://webaim.org/techniques/reflow/
- MDN, grid-template-columns (a bare `fr` has an automatic minimum; first 100k characters read): https://developer.mozilla.org/en/docs/Web/CSS/grid-template-columns
- NN/g, How Users Read on the Web (scanning, objective language, credibility): https://www.nngroup.com/alertbox/9710a

Not read: the W3C Understanding Reflow page and Google's "Control your snippets" page (permission request went unanswered), and Google's 2017 snippets blog post (body did not come through). Nothing below relies on them.

## Scores
- **AI-tell: 2/10** (unchanged). Flat paper, ink rules, hard offset shadows; no gradients, glass, chips on photos, stat strip or card trio. Tells moved: down slightly on About (the broken "these algorithms" sentence and the label-like research sentence are fixed) and on quadrotor-landing (note-to-editor ledger gone). Slightly up: stamps on Home now mostly echo the sentence beside them (finding 5), which makes them look like a component applied by rule.
- **Looks good: 7/10** (unchanged). Coherent type and rules in both themes; Home now shows hardware slots on every row. Held back by thin ARGUS and snake pages, long undivided prose on aerobraking, and overflow at narrow widths.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1, canonical, OG/Twitter, JSON-LD, sitemap, robots, refreshed social card, better internal links. Held back by an overclaiming ARGUS description (finding 3), hotlinked media and weak alt text. Indexing and Core Web Vitals on the live site not verifiable.
- **UX: 7/10** (unchanged). Strong at 390 px: name, dates, resume and LinkedIn are on the first screen. But Home and Projects scroll sideways below 360 px, and no project is on the first phone screen.
- **Fun and personality: 7/10** (unchanged). The 99 s hold-to-run stamp, the struck-through three weeks and the 404 line are earned.

No axis is below 7. Findings 1 to 3 are Major on their own merits.

## Cycle 249 fixes
Verified in renders or HTML: About sentence and link; Home thumbnails and lead slot with drawing fallback; aerobraking fact order and labels; quadrotor ledger replaced by prose; aerobraking body drawing removed; "Drawing" labels without sheet numbers; in-text links; new og.png; desktop thumbs top-aligned; styled 404. Regression: Home now inherits the Projects overflow (finding 1).

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed.
2. Must not look AI-generated: met (2/10). Finding 5 is the only thing drifting toward mechanical.

## Ranked findings

1. **Major (accessibility, mobile; partly a cycle 249 regression). Sideways scrolling below 360 px.** Measured with placeholder images: index.html and projects.html overflow by 39 px at 320 and 19 px at 340; hasselhoff-submarine.html by 16 px at 320. No overflow at 360. 320 CSS px is the WCAG 1.4.10 reflow width, equal to 400% zoom on a 1280 px window ([WebAIM](https://webaim.org/techniques/reflow/)). Home was clean at 320 in 3d3dc74 and 5b7accb and gained the bug with its thumbnails; Projects and Hasselhoff had it already. Causes: (a) `.tags .stamp{width:max-content}` keeps "Podium, Formula Bharat 2023" on one line despite the `white-space:normal` override, and the `80px 1fr` track will not shrink below it, because a bare `fr` has an automatic minimum ([MDN](https://developer.mozilla.org/en/docs/Web/CSS/grid-template-columns)); (b) `.project figure.narrow img{max-width:320px}` overrides the 100% cap. I tested this injected CSS and all three pages went to 0: `.tags .stamp{width:fit-content}`, `minmax(0,1fr)` for the `.row` and `.row.has-thumb` text tracks at phone widths, and `max-width:min(320px,100%)` on the narrow figure. Add a 320 px viewport to tools/check.py's stub pass; the blocked-image pass cannot see it because the thumbnails drop.

2. **Major (accuracy, credibility; regression from the de-duplication cycles). The quadrotor result lost its condition and its speed.** quadrotor-landing. The original copy (commit d08721f) says 100% success "as long as the Tumbller is stable and moving slower than 0.25 m/s", and 5.6 s / 2.5 cm "at its highest speed of 0.38 m/s". Now "stable" appears nowhere as a condition (removed in 404d87a), the body says "every landing on it succeeded below 0.25 m/s", which is broader than the source, and the fact strip says "At top speed: 5.6 s, 2.5 cm error" with no speed. 0.38 m/s survives only in the drawing caption. A professor sees "100% under 0.25", "0.38" and "top speed" with nothing connecting them. Fix, using only original wording: restore "when the platform is stable" in the body (and ideally the fact and meta description), and write "At 0.38 m/s (top speed)". Restore the sentence that this run was "a successful landing", singular.

3. **Major (SEO, honesty). ARGUS promises more in search than on the page.** argus-mission meta description, og:description and JSON-LD (build.py line 44): "A nanosatellite that **finds** its own position in low Earth orbit from images of the Earth, avoiding GPS export limits and costly ground stations." The visible page correctly says the mission "**aims to**". A shared link or search result states an achievement the page does not claim. Exaggeration costs credibility ([NN/g](https://www.nngroup.com/alertbox/9710a)). Fix: "A nanosatellite mission that aims to find its own position in low Earth orbit from images of the Earth..." Check tethered-nanosatellite the same way: its page says the project "aims to demonstrate", its description says the tether "uses Earth's magnetic field to drag debris out".

4. **Minor (UX, first impression). No project on the first phone screen.** index.html at 390x844: the "Projects" heading starts at 871 px and the lead image at 940 px; the screen is name, two paragraphs, actions and the "For the record" ledger. Most of the ledger (toolbox, internships, a pin-puller) is weaker evidence than the aerobraking row it pushes down. Recruiters scan ([NN/g](https://www.nngroup.com/alertbox/9710a)). Fix on phone only: move the ledger below the project list, or below the first row. Desktop is fine, keep it beside the intro.

5. **Minor (hierarchy, repetition). Three of four stamps repeat the sentence next to them.** Home and Projects: "target reached in 46 orbits" beside "46 ORBITS TO TARGET"; "99 seconds to land" beside "TIME ALLOWED: 99 S"; "500 m tether" beside "500 M OF TETHER". On the aerobraking row at phone width the meta stacks four lines (01, stamp, Start here, tags). A stamp should add something. Fix: cut the number from the row sentence and let the stamp carry it, or drop the stamp where the sentence has it. Raftar's podium stamp already works because its sentence does not say it.

6. **Minor (content, scannability). Aerobraking, now the lead, opens by saying itself twice.** The two paragraphs under "The problem" re-explain the manoeuvre that the lead image caption has just described, and the first ends in "The method here trains a PPO agent...", repeating the lede. About 200 words stand between the facts and anything the author did. With Wix unavailable the page is now entirely text (desktop-light render). NN/g advises one idea per paragraph and far fewer words ([source](https://www.nngroup.com/alertbox/9710a)). Fix: merge into one short problem paragraph with no new claims; keep the Result statement.

7. **Minor (visual; conditional, owner or designer should eyeball live). Home lead image may sit in white bars, glaring in dark theme.** The slot forces 4:3 with `object-fit:contain` on `#fff`. With a 16:9 stub there are white bands above and below (probe at 1366 dark and stub-index-phone). The true aspect is unknown here. Safe fix: let the image keep its own ratio (`aspect-ratio:auto`) once loaded, reserving 4:3 only as a minimum, or use the paper card colour if the diagram is transparent (also unverified).

8. **Major (robustness, performance; owner). Media and resume are still hotlinked from Wix.** Home requests the originals to draw 80 to 96 px thumbnails; most images lack intrinsic dimensions; per-page social images and good alt text ("second view", "team figure") are not possible without the files. Needs local media and resume.pdf. If files stay on Wix for now, resized URLs are worth testing from a machine that can reach it.

9. **Major (content; owner). The snake page, row 02, still has no method or result.** It poses a question about computationally inexpensive coordination and never answers it. No captions on the three photos.

10. **Minor (content; owner).** Current status or availability; his role in ARGUS and aerobraking; baseline for 46 orbits; units for the aerobraking action list "A = [-1.0 ... 1.0]" (no unit is given anywhere on the page); support for the Raftar "one-fifth the weight of a Ferrari" line.

11. **Nit (navigation). Pager teasers are often the least interesting fact.** "Lab: CMU Biorobotics Lab", "Thrusters: 4 BLDC", "Unknowns: 4 coefficients". Taste: allow a per-project teaser drawn from existing copy, for example the 99-second limit for Hasselhoff.

12. **Nit (copy). 404 says "Back to the index." as plain text** directly above a button labelled "Back home". Delete the sentence and keep "This page failed to land on the target."

13. **Nit (visual, taste). About section headings are inconsistent in effect:** "Education" and "Experience" sit over a heavy ink rule (from the first timeline item), "Skills & tools" over nothing. Give all three the same treatment.

14. **Nit (UX; owner constraint).** LinkedIn is the only contact route and the phone header has no contact link.

## Fun, if the designer wants one idea
Optional. The Hasselhoff pager teaser could carry the existing 99-second fact ("You get 99 seconds"). No new motion.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; dark theme in the same language.
- Name-first hero with dates; struck-through three-weeks highlight.
- Home and Projects thumbnails with drawing or text fallback when images fail.
- Real media leading project pages; broken-image handling; centred phone lightbox.
- Aerobraking Result opening with one plain sentence; fact order and the "Training terminal error" label.
- Hold-to-run 99 s stamp with hint; honest "Module count is illustrative" caption; Hasselhoff's plain "not yet been tested in a large body of water".
- Skip link, Previous/Next, styled 404, refreshed og.png, no horizontal overflow at 360 px and up in the automated pass.

## Verdict
Cycle 249 cleared most of the previous list, and the site is a credible, authored-looking portfolio that meets both owner notes. This pass looked below 390 px and back at the original copy, and found three real faults the usual checks miss: Home, Projects and Hasselhoff scroll sideways at 320 px, the quadrotor result has drifted from its source by losing "stable" and the top speed, and the ARGUS search description claims success where the page claims an aim. All three are small, need no owner input and should be done first. Findings 4 to 7 and the nits are optional polish. What matters beyond that (snake results, status, local media, resume) still waits on the owner.
