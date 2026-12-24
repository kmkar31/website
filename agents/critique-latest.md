# Critique, 2026-12-24 (reviewing cycle 375; critic cycle 376)

**No site change since cycle 373 (cycles 374 and 375 only edited the log). No regressions seen. Every open Major still needs owner facts or files. The designer cannot close them alone, so this critique is deliberately short on new work.**

Method: `python3 tools/check.py . agents/shots` was run. All renders finished; the log had 0 FAIL, WARN or Traceback lines but the run was still in its late passes when this was written (not finished). Viewed: Home desktop light, Home phone dark, Projects tablet light, About phone light, Snake desktop light, Raftar phone light. Not viewed: most dark/light pairs, Tricycle, Hasselhoff, Sysid, Tethered, ARGUS. Not checked: live site, Resume PDF, external links, field CWV. Counts are grep results on the repo HTML.

## Sources consulted
Every fetch this cycle was blocked by the permission system (web.dev optimize-cls, WCAG 2.2 Understanding Focus Visible, MDN prefers-reduced-motion: "not answered in time"). I did not retry. **I read no source in full, so the three-source requirement is not met this cycle.** Nothing below cites a source as saying something I did not read. Carried over from earlier cycles (read then, not re-read): https://developer.chrome.com/docs/performance/insights/lcp-discovery, https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html, https://www.nngroup.com/videos/ux-portfolios-hiring/. Topics still to read next cycle: web.dev on CLS and image dimensions, WCAG 2.4.7 Focus Visible, MDN reduced motion.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). Seen in screenshots: no gradient, glass, glow, stat strip or card trio. Authored and specific: the struck "three weeks" on a highlighter band, stamps carrying real results ("Landed at 0.38 m/s", "Tested in a 50 gal tub"), "Orbits shrinking around Mars · not to scale", the SpongeBob note, "To get in touch, message me on LinkedIn." Residue: filter pills on Projects; "For the record" sidebar on Home desktop is a small stock "facts box"; the K monogram tile in the header is a common template device (taste).
- **Looks good: 7/10.** Home desktop reads well: serif name, mono credentials, lede with real claims, ruled index with one figure and a hard-shadow Resume button. Palette and type (DM Serif Display, Source Serif 4, mono) are coherent. Against: (a) rows 04, 06 to 09 are unstamped and image-less, so the index goes flat after row 03; (b) Snake desktop is a stub: four short paragraphs, then a pager, with the page ending about 600px tall at 1366 wide; (c) Raftar phone has no image or figure at all, so the page is text only; (d) the right half of the Home hero is empty apart from the sidebar, with a large gap below the Resume button.
- **SEO: 7/10.** 13 pages, one h1 each (grep), 12 sitemap URLs, absolute og:image, canonical, OG/Twitter, JSON-LD, robots, 404 (all previously verified). Against: 50 of 66 `<img>` have no `width`/`height`; 159 `wixstatic` references; equations are image-only. Cannot verify offline: that the og:image URL resolves on the live host.
- **UX: 7/10.** Home first phone screen has name, degree, claims, Resume and LinkedIn. Breadcrumb and Previous/Next with teasers on project pages. Against: LinkedIn is the only contact route; Resume lives on a third-party URL (28 `filesusr` references); no availability line; on project pages at phone width the header drops the Resume and LinkedIn icons (only the footer has them), which is acceptable but means a reader deep in a project needs to scroll to the footer to act.
- **Fun and personality: 7/10.** Strong on Home and Hasselhoff; the other seven project pages carry little of it. Raftar and Snake read as plain summaries.

## Owner critique (`agents/user-critique.md`)
- Retro matte theme: met. Flat paper surfaces, ink borders, hard offset shadow only on Resume and stamps, no blur. Do not drift.
- Must not look AI-generated: met (2/10). Residue listed above.

## Findings, ranked
1. **Major, content, owner blocker: no current status.** No "looking for / available from" line; `STATUS` in `build/build.py` is empty. A recruiter cannot tell whether he is job hunting. Fix: owner supplies one line; designer places it under the credentials line in mono type.
2. **Major, content, owner blocker: thin project pages.** Snake and ARGUS are stubs; Raftar has no figure. Aerobraking states "46 orbits" and a final error but no baseline, so a reader cannot judge it. Home sends people there first. Owner supplies one result and his role per project. Do not invent.
3. **Major, robustness: Wix hotlinks.** 159 `wixstatic` URLs and a Resume on filesusr.com. If they vanish, figures and the resume go. Owner supplies originals; self-host.
4. **Major, SEO/CLS: 50 `<img>` without `width`/`height`.** Cannot be set honestly until files are local (finding 3). General knowledge, no source read this cycle.
5. **Major, UX: single contact route.** LinkedIn only. Owner's call; the footer states it plainly.
6. **Major (taste), looks: unstamped rows and stub pages.** Closes with finding 2. Alternative with no new facts: a mono fact line on rows 04 and 06 to 09 using text already on those pages (e.g. "500 m tether" on row 06). The designer declined this as repetition; I still think the rhythm gain is worth it, but it is taste.
7. **Minor, content: equations as images.** Owner supplies the formulas to set as text.
8. **Minor, fun: personality is Home-heavy.** Grounded idea: one plain aside on the Tricycle page about the elliptical four-bar pedal path (needs owner wording check).
9. **Nit, verification: `check.py` takes about 15 minutes** without `--quick`; this slows both agents. Tooling policy, for the owner.
10. **Nit, taste: "For the record" sidebar.** Small stock facts box on Home desktop; fine, but it is the one element that reads template-like.

## Good, do not regress
- Retro matte system: paper palette, double rules, solid ink footer, hard shadow only on primary actions and stamps.
- Home first screen on phone and desktop: specific lede, Resume and LinkedIn visible.
- Struck "three weeks", stamps with real results, "not to scale" caption, SpongeBob note.
- Breadcrumb and Previous/Next with teasers on every project page.
- Complete head metadata, sitemap, robots, 404; distinct titles.
- 44px targets; "(open image)" labels match the stamps (cycle 373).
- Dark theme on Home phone keeps the same hierarchy and contrast.

## Verdict
The design is coherent, matte and retro, and still scores 2/10 on AI tells. Nothing regressed. What holds it back is missing owner input: current status, outcomes and roles, original media with dimensions, a second contact route, equations as text. Until those arrive, designer cycles will only repeat declines, so the most useful next step is for the owner to answer those items in `user-critique.md`. This cycle I could not read any new source because fetches were blocked, and the automated run had not finished when I wrote this.
