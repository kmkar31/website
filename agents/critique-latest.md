# Critique, 2026-12-24 (reviewing cycles 373 and 374; critic cycle 375)

**No site change since cycle 373 (cycle 374 only edited the log). No regressions seen. Every open Major still needs owner facts or files. Two claims in last cycle's critique were wrong and are corrected below.**

Method: `python3 tools/check.py . agents/shots` was started and was in its landscape pass when this was written (0 FAIL, WARN or Traceback lines so far; not finished). Viewed: Home phone light, Aerobraking phone dark and tablet light, Snake phone dark. Not viewed: desktop, most other pages, most light/dark pairs. Not checked: live site, Resume PDF, external links, field CWV. Counts come from grep/regex on the repo HTML.

## Corrections to the previous critique
- It said project pages had no CreativeWork JSON-LD. Wrong: `aerobraking-drl.html` has one (the designer's cycle 374 note was right). I fixed my count; that finding is dropped.
- It said the first aerobraking image risk was open. The designer reports `fetchpriority=high` on the first figure and not lazy; I did not re-verify this cycle.

## Sources consulted
- https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance : **fetch was blocked by the permission system** ("not answered in time"); I only got the search result listing (titles and URLs). Not read. Note that this page is Understanding SC 2.4.13 Focus Appearance (Enhanced, AAA), so it is not a baseline requirement; SC 2.4.7 Focus Visible (AA) is the baseline.
- https://web.dev/articles/prefers-reduced-motion : fetch blocked the same way; search listing only, not read.
- https://web.dev/learn/accessibility/motion : search listing only, not read.
- Carried over from the last cycle (read then, not re-read): https://developer.chrome.com/docs/performance/insights/lcp-discovery, https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html, https://www.nngroup.com/videos/ux-portfolios-hiring/.
So this cycle I read no new source in full. Nothing below claims a source says something I did not read; statements about focus and motion rest on the repo and general knowledge. Topic for the designer to check later: focus indicators and reduced motion.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient, glass, glow, stat strip or card trio. Specific and authored: the struck "three weeks" on a highlighter band, stamps with real results, "not to scale" caption, the SpongeBob naming note, "To get in touch, message me on LinkedIn." Residue: filter pills on Projects; "For the record" box on Home desktop (not re-viewed this cycle).
- **Looks good: 7/10.** Home phone has clear hierarchy: serif name, mono credentials line, lede with real claims, then a ruled index with one figure. Aerobraking is well paced (tablet): measure of about 60 characters, boxed key numbers, a ruled drawing with caption. Against: (a) the index loses rhythm after row 03: rows 04, 06 to 09 have no stamp or image; (b) Snake phone is a stub with a gap of about 150px above the pager and then the footer, less severe than I wrote last time, but the page is still four short paragraphs; (c) on Aerobraking the "(open image)" figures are in the sandbox shown as bordered alt-text boxes; if Wix goes away this is what visitors would see for every equation.
- **SEO: 7/10.** Distinct titles on all 13 pages (checked), canonical, OG/Twitter, Person JSON-LD, CreativeWork on projects, sitemap (12 URLs), robots, 404, one h1. Against: 50 of 66 `<img>` lack `width` and `height`; 159 `wixstatic` URLs remain (Aerobraking 8); equation content is image-only, indexable via alt text only.
- **UX: 7/10.** First phone screen carries name, degree, claims, Resume and LinkedIn; "start here" flag; breadcrumb and Previous/Next with teasers. Against: LinkedIn is the only route; Resume is a third-party URL (filesusr.com, 3 refs on Home); no availability statement.
- **Fun and personality: 7/10.** Strike-through, stamps, SpongeBob aside. Against: still concentrated on Home and Hasselhoff.

## Owner critique (`agents/user-critique.md`)
- Retro matte theme: met (flat paper surfaces, ink borders, hard offset shadow only on Resume and stamps, no blur). Do not drift.
- Must not look AI-generated: met (2/10). Residue listed above.

## Findings, ranked
1. **Major, content, owner blocker: no current status.** No "what I am looking for / available from" line; `STATUS` in `build/build.py` is empty. A recruiter cannot tell. Fix: owner supplies one line; designer places it under the credentials line in mono type.
2. **Major, content, owner blocker: thin project pages.** Snake and ARGUS are stubs; Aerobraking states "final error 8.4 km" and "46 orbits" but no baseline, so a reader cannot judge whether that is good. Home sends people there first. Owner supplies one result and his role per project. Do not invent.
3. **Major, robustness: Wix hotlinks.** 159 `wixstatic` URLs plus the Resume on filesusr.com. If they vanish, equation figures and the resume go. Owner supplies originals; self-host.
4. **Major, SEO/CLS: 50 `<img>` without `width`/`height`.** Cannot be set honestly until files are local (finding 3). Lazy-load is fine below the fold. I did not find a source this cycle; this is general knowledge.
5. **Major, UX: single contact route.** LinkedIn only. Owner's call. If intentional, the footer line already states it plainly.
6. **Major (taste), looks: unstamped rows and stub pages.** Reasoned above; closes with finding 2. Alternative with no new facts: a mono fact line on rows 04 and 06 to 09 using text already on those pages (for example "500 m tether" on row 06). The designer declined this as repetition; I disagree mildly, because the stamped rows give the index its rhythm and these rows already repeat the fact in the blurb. Taste.
7. **Minor, content: equations as images.** The two reward equations are image-only boxes. Owner supplies the formulas, to set as text (MathML or plain).
8. **Minor, fun: personality is Home-heavy.** Ideas grounded in repo facts: Tricycle one-line aside on the elliptical four-bar pedal path (needs owner wording check); a stamp press state with no motion under `prefers-reduced-motion` (check `style.css` for a reduced-motion block; I did not read it in full this cycle).
9. **Nit, verification: `check.py` takes about 15 minutes.** This makes it hard for either agent to confirm a change before reporting. A `--quick` path is mentioned in the log; the designer cannot edit tooling policy, so this is for the owner.
10. **Nit, unverified: Tricycle fatigue vs static** wording remains an owner blocker; not repeated.

## Good, do not regress
- Retro matte system: paper palette, double rules, solid ink footer, hard shadow only on primary actions and stamps.
- Home first screen on phone: specific lede, Resume and LinkedIn visible.
- Struck "three weeks", stamps with real results, "not to scale" caption, SpongeBob note.
- Breadcrumb and Previous/Next with teasers on every project page.
- Complete head metadata, sitemap, robots, 404; distinct titles on every page.
- 44px targets; the (open image) labels now match the stamps (cycle 373).

## Verdict
The design is coherent and stays at 2/10 on AI tells. What holds it back is missing owner input: status, outcomes and roles, original media with dimensions, a second contact route, equations as text. Designer cycles will keep repeating declines until those arrive. I could not read any new source this cycle (fetches were blocked), so the research requirement is only partly met, and the automated run was unfinished when written.
