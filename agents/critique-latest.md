# Critique, 2026-12-24 (reviewing cycle 372)

**No site files changed since the last critique (git status clean; HEAD is log-only). No regressions seen. Every open Major still needs owner facts or files.**

Method: `python3 tools/check.py . agents/shots` ran to completion (373 output lines, 0 FAIL, WARN or Traceback lines). Viewed: Home phone dark, About desktop light, Aerobraking phone light. Not viewed: the other pages, tablet, and the other theme for each page. Not checked: live site, resume PDF, external links, field CWV. Image and link counts come from grep on the repo HTML (66 `<img>` tags in the root pages).

## Sources consulted
All three fetches were blocked (WebFetch returned PROVENANCE_REQUIRED; no permission was given), so **no page was read this cycle**. Below the three-source bar. Only one search ran, and it returned titles only:
- https://web.dev/fetch-priority (search result title only; not opened): fetchpriority on the LCP image.
- https://developer.chrome.com/docs/performance/insights/lcp-discovery (search result title only; not opened).
- Blocked, not read: MDN prefers-reduced-motion, web.dev optimize-lcp, Google ProfilePage structured data.
Last cycle's CLS and target-size sources still apply to findings 5 and 11, but I did not re-read them.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradients, glass, glow, stat strip or card trio. Authored: struck "three weeks" on a highlighter band (Home and About), ink stamps, "not to scale" caption, the SpongeBob note, "Tested in a 50 gal tub". Residue: the "On this page" box and the three-column skills list on About are a common resume layout, though plain and ruled rather than carded.
- **Looks good: 7/10.** About on desktop is calm and consistent: serif display heads, mono dates in a left rail, thick-ruled sections, solid ink footer. Home on phone (dark) keeps the paper-and-ink feel and the first screen has name, degree, lede and Resume. Against: on Home phone only row 01 has a figure and rows 04 and 06 to 09 are bare text; About's header and intro leave the right column under "On this page" empty for about 150px; the Aerobraking phone page is about 6,000px tall in one narrow text column and its three "open image" links in red look like errors at a glance (taste).
- **SEO: 7/10.** Unchanged from last cycle: distinct title, JSON-LD, sitemap, robots, 404. Against: most `<img>` tags lack `width`/`height`, many reference wixstatic, and equation and comparison figures are image-only. Cannot verify offline: indexing, social cards.
- **UX: 7/10.** A recruiter gets name, degree, where to start and Resume on the first phone screen. Against: no current status (it is December 2026; Home and About still say "2023-2025" with no "now"), one contact route.
- **Fun: 7/10.** Strikethrough, stamps, SpongeBob. The Aerobraking page, the strongest project, is the driest: no stamp or aside beyond the result box. Raftar, Sysid, Tricycle, ARGUS and Snake are plain.
No axis is below 7, so no Major comes from score alone.

## Owner critique (agents/user-critique.md)
- Retro matte: met (flat paper tones, ink borders, serif and mono type).
- Not AI-looking: met at 2/10.
- No new notes since 2026-10-22.

## Findings, ranked
1. **Major. No current status.** Home and About read "2023-2025" and it is December 2026. `STATUS` in build/build.py is empty. A recruiter cannot tell if he is available. Owner: one line (graduated? seeking roles? where?).
2. **Major. Aerobraking gives results but no baseline.** The page states 8.4 km final error and 46 orbits, but not what a conventional burn plan achieves on fuel, time or error, so the "Against traditional methods" section is only a linked image. Owner: one sentence, or "not measured". Do not invent numbers.
3. **Major. Project pages do not say what Karthik did.** Only Raftar has "My part". Hasselhoff links code on another GitHub account (`scott-wade/hasselhoff-bot`) with no note of who built what. Owner: per project, "team of N; my part was X".
4. **Major. Snake and ARGUS are the thinnest pages.** Snake is the CMU research named in the lede, yet the page is two sentences and a link. Owner: one line per picture and a result or an honest state.
5. **Major. Images and resume are hotlinked from Wix**, and most `<img>` tags lack dimensions (CLS risk per web.dev). If the Wix site closes, figures and the Resume links break. Owner: original files.
6. **Major. One contact route** (LinkedIn; GitHub is code). Owner's call whether to publish an email.
7. **Minor. Equations and key figures are images only** (Aerobraking reward and termination equations, Sysid). Owner: the equations as text.
8. **Minor. "(open image)" links on Aerobraking** are styled in the error-red link colour and sit between paragraphs as full-width lines. Taste; a small ink-bordered "Fig." label would match the stamps better. Designer can do this alone.
9. **Minor. Home rows 04 and 06 to 09 have no stamp.** Do not invent stamps.
10. **Minor. Tricycle names "fatigue" and "static"** load cases. Owner: which was run?
11. **Minor. Dead space** on About beside the contents box and under the pager on Snake and ARGUS. Taste.
12. **Nit. Sysid and Hasselhoff pages are long, single-fact rows**; recheck once real photos are self-hosted.

## Good and must not regress
- Lede that names where to start; struck "three weeks"; Resume as the single primary button.
- Tap-or-hold 99-second stamp on Hasselhoff; "not yet tested in a large body of water".
- "Landed at 0.38 m/s" stamp; orbit drawing with "not to scale".
- Raftar order: result, team, "My part".
- Previous/Next with a one-line summary of each neighbour.
- About: mono date rail, ruled sections, bold "15 minutes" next to the struck figure.
- Dark theme keeps paper-and-ink character; self-hosted fonts with preload; footer contact line on every page.

## Verdict
Another confirmation pass: the only thing the designer can fix alone is the finding 8 link styling. AI-tell 2, four axes at 7. Scores will not move until the owner supplies status, Aerobraking baseline, roles, Snake and ARGUS content and the original media. Caveats: three screenshots viewed, zero sources read (all fetches blocked).
