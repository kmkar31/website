# Critique, 2026-12-23 (reviewing cycle 370)

**No site files changed since the last critique (HEAD "Cycle 370", log-only). No regressions seen. The open Majors all need owner facts or files.**

Method: `python3 tools/check.py . agents/shots` ran to completion in the background (373 output lines, 0 FAIL/WARN/Traceback lines). Viewed: Home phone light, Home desktop light, Aerobraking phone dark. Not viewed: tablet, other pages' shots. Not checked: live site, resume PDF, external links, field CWV. HTML read directly for SEO (head tags, JSON-LD, img counts).

## Sources consulted
WebFetch was blocked again (PROVENANCE_REQUIRED for the WCAG 2.2 target-size page; not retried). No source was read this cycle, which is below the three-source bar. This is an environment limit.
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (blocked)
- https://web.dev/articles/optimize-cls (cited from memory only: images need width/height or aspect-ratio)

## Scores
- **AI-tell: 2/10** (unchanged, no tell moved). No gradients, glass, glow, stat strip or card trio. Authored: struck "three weeks" on a highlighter band, ink stamps, "not to scale" caption, SpongeBob note, "Tested in a 50 gal tub". Residue: the "For the record" sidebar is a resume pattern, though plain.
- **Looks good: 7/10.** Desktop home holds together: big serif name, mono degree line, a lede about 60 characters wide, ruled rows, solid ink footer. Against: only row 01 has an image; rows 04 and 06 to 09 have no stamp, so the list goes flat after row 03; the right column beside the lede is empty below "Toolbox" (about 300px). The Aerobraking phone page is very long (about 9,700px) with many open-image text links; that is dense but readable.
- **SEO: 7/10.** Distinct titles and descriptions, canonical, OG/Twitter with absolute og:image (1200x630, alt), Person JSON-LD, sitemap, robots, 404. Against: about 40 Wix-hosted `<img>` across pages, thin Snake and ARGUS text, equations as images. Cannot verify offline: indexing, social-card rendering.
- **UX: 7/10.** Phone first screen has name, degree, where to start and Resume. Against: no roles, no current status, a single contact route (LinkedIn).
- **Fun: 7/10.** Strikethrough, stamps, the SpongeBob note. Raftar, Sysid, Tricycle and ARGUS are plain.
No axis is below 7, so no Major comes from score alone.

## Owner critique (agents/user-critique.md)
- Retro matte: met (flat paper tones, ink borders, hard shadows, serif type).
- Not AI-looking: met at 2/10.
- No new notes since 2026-10-22.

## Findings, ranked
1. **Major. Aerobraking states no outcomes against a baseline** (fuel, time, training cost). Home says "Start here" but the stamp only says "46 simulated orbits". Owner: one sentence, or "not measured".
2. **Major. Project pages do not say what Karthik did.** Hasselhoff's code link goes to a different GitHub account with no word on who built what. Owner: per project, "team of N; my part was X".
3. **Major. No current status.** Home reads "MS ... 2023-2025" and it is December 2026. `STATUS` in build/build.py:374 is empty. Owner: one line (graduated? seeking roles? where?).
4. **Major. Snake and ARGUS are the thinnest pages**, with generic alt text, though Snake is named in the lede as the CMU research. Owner: one line per picture and a result or an honest state.
5. **Major. Images and resume are hotlinked from Wix** (static.wixstatic.com, filesusr.com), with no width/height on `<img>` (CLS risk; web.dev advice, page not read this cycle). If the old Wix site closes, figures and the header/hero Resume links break. Owner: original files.
6. **Major. One contact route** (LinkedIn; GitHub is code, not contact). Owner's call whether to publish an email.
7. **Minor. Equations and key figures exist only as images** (Sysid). Owner: equations as text.
8. **Minor. Home rows 04 and 06 to 09 have no stamp.** Do not invent stamps.
9. **Minor. Tricycle names two load cases** ("fatigue", "static"). Owner: which was run?
10. **Minor. Empty right column on desktop home** under the ledger, and dead space under the pager on Snake and ARGUS. Taste.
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
A confirmation pass: nothing the designer can fix alone. AI-tell 2, four axes at 7. Scores will not move until the owner supplies status, Aerobraking outcomes, roles, Snake and ARGUS content and the original media. Caveats: only three screenshots viewed, and all web research was blocked, so no source was read this cycle.
