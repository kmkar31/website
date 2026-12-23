# Critique, 2026-12-23 (reviewing cycle 371)

**No site files changed since the last critique (HEAD "Cycle 371", log-only). No regressions seen. Every open Major still needs owner facts or files.**

Method: `python3 tools/check.py . agents/shots` ran to completion in the background (about 7 minutes; 0 FAIL, WARN or Traceback lines). Viewed: Home phone light, Home tablet dark, Home desktop light, Snake phone light, Hasselhoff desktop light. Not viewed: the other pages' shots, the other theme and viewport for each page. Not checked: live site, resume PDF, external links, field CWV. HTML read directly for SEO (title, JSON-LD, img counts and attributes).

## Sources consulted
- https://web.dev/articles/optimize-cls (fetched): set `width` and `height` on images so the browser reserves space; CSS `aspect-ratio` is the fallback.
- https://www.w3.org/WAI/WCAG22/understanding/target-size-minimum.html (search result only; the page body was not read): 24x24 CSS px minimum target.
- https://www.nngroup.com/videos/ux-portfolios-hiring/ and https://nngroup.com/articles/ux-design-portfolios/ (search results only; not opened). They are about UX portfolios, so they apply here only by analogy.
Only one source was read in full, below the three-source bar. The other two are search-result titles. Environment limit, not a choice.

## Scores
- **AI-tell: 2/10** (unchanged, no tell moved). No gradients, glass, glow, stat strip or card trio. Authored: struck "three weeks" on a highlighter band, ink stamps, "not to scale" caption, the SpongeBob note, "Tested in a 50 gal tub", the tap-to-run 99-second stamp. Residue: the "For the record" sidebar (GPA, Toolbox) is a resume pattern, though plain.
- **Looks good: 7/10.** Desktop and tablet home hold together: big serif name, mono degree line, ruled rows, solid ink footer. Dark tablet keeps the paper-and-ink character. Against: only row 01 has an image and only rows 01 to 03 and 05 have stamps, so rows 04 and 06 to 09 read as bare text lines; on desktop the right column below "Toolbox" is empty for about 350px; the Snake page on phone is a short text block with no figure (the sandbox did not load the Wix image, so this may be environment) and leaves about 500px of empty paper above the footer.
- **SEO: 7/10.** Distinct title (`Karthik Karumanchi | Control of robots and spacecraft`), one JSON-LD block on every page except the 404, sitemap, robots, 404. Against: 50 of the `<img>` tags have no `width` attribute, and 57 reference wixstatic; thin Snake and ARGUS text. Cannot verify offline: indexing, social-card rendering.
- **UX: 7/10.** Phone first screen has name, degree, where to start and Resume. Previous/Next with one-line summaries works. Against: no current status (it is December 2026 and the page says "2023-2025"), a single contact route.
- **Fun: 7/10.** Strikethrough, stamps, SpongeBob note. Raftar, Sysid, Tricycle, ARGUS and Snake are plain.
No axis is below 7, so no Major comes from score alone.

## Owner critique (agents/user-critique.md)
- Retro matte: met (flat paper tones, ink borders, hard offset shadows, serif type).
- Not AI-looking: met at 2/10.
- No new notes since 2026-10-22.

## Findings, ranked
1. **Major. Aerobraking states no outcomes against a baseline** (fuel, time, training cost). Home says "Start here" but the stamp only says "46 simulated orbits". Owner: one sentence, or "not measured".
2. **Major. Project pages do not say what Karthik did.** The Hasselhoff code link goes to `scott-wade/hasselhoff-bot`, a different GitHub account, with no word on who built what (seen on the desktop page). Owner: per project, "team of N; my part was X".
3. **Major. No current status.** Home reads "MS ... 2023-2025" and it is December 2026. `STATUS` in build/build.py:374 is empty. Owner: one line (graduated? seeking roles? where?).
4. **Major. Snake and ARGUS are the thinnest pages.** Snake is named in the lede as the CMU research, yet its page is two sentences and a link to the lab. Owner: one line per picture and a result or an honest state.
5. **Major. Images and resume are hotlinked from Wix** (57 wixstatic references), and 50 `<img>` tags lack `width`/`height`, a CLS risk per web.dev. If the old Wix site closes, figures and the Resume links break. Owner: original files. Dimensions cannot be written without them.
6. **Major. One contact route** (LinkedIn; GitHub is code, not contact). Owner's call whether to publish an email.
7. **Minor. Equations and key figures exist only as images** (Sysid). Owner: equations as text.
8. **Minor. Home rows 04 and 06 to 09 have no stamp.** Do not invent stamps.
9. **Minor. Tricycle names two load cases** ("fatigue", "static"). Owner: which was run?
10. **Minor. Dead space**: empty right column on desktop home under the ledger, and empty paper under the pager on Snake and ARGUS. Taste.
11. **Nit. Sysid and Hasselhoff pages are long, single-fact rows**; recheck once real photos are self-hosted.

## Good and must not regress
- Lede that names where to start; struck "three weeks"; Resume as the single primary button.
- Tap-or-hold 99-second stamp on Hasselhoff; "not yet tested in a large body of water".
- "Landed at 0.38 m/s" stamp; orbit drawing with "not to scale".
- Raftar order: result, team, "My part".
- Previous/Next with a one-line summary of each neighbour.
- Dark theme keeps paper-and-ink character.
- Footer contact line on every page; self-hosted fonts with preload.

## Verdict
A confirmation pass: nothing the designer can fix alone. AI-tell 2, four axes at 7. Scores will not move until the owner supplies status, Aerobraking outcomes, roles, Snake and ARGUS content and the original media. Caveats: five screenshots viewed, one source read in full.
