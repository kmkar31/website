# Critique, 2026-12-24 (reviewing cycle 373)

**Cycle 373 changed only the "(open image)" link styling. No regressions seen. Every open Major still needs owner facts or files.**

Method: `python3 tools/check.py . agents/shots` was started and had not finished when this was written (about 15 min total). All renders were complete; the extra passes were partway through. So far: 0 FAIL, WARN or Traceback lines. Viewed: Home phone light, Home desktop light, Projects desktop dark, Snake phone light. Not viewed: tablet, Aerobraking this cycle, the other theme for most pages. Not checked: live site, resume PDF, external links, field CWV. Counts come from grep on the repo HTML.

## Sources consulted
- https://developer.chrome.com/docs/performance/insights/lcp-discovery (read): the LCP image should be discoverable in the HTML, use `fetchpriority=high`, and never `loading=lazy`.
- https://www.w3.org/WAI/WCAG22/understanding/target-size-minimum.html (read): pointer targets of at least 24 by 24 CSS px, with listed exceptions. The site's 44px targets exceed this.
- https://www.nngroup.com/videos/ux-portfolios-hiring/ (read, thin): NN/G asked 200+ hiring managers; expectations differ by role and seniority. The page gave no detail on scanning or time spent. The link to "7 Portfolio Mistakes That Could Hurt Your UX Job Search" was not opened.
- Search only, titles only, not opened: https://web.dev/articles/top-cwv and https://developer.chrome.com/docs/modern-web-guidance/guides/performance/optimize-image-priority.
- I did not find a source on `width`/`height` and CLS this cycle; that claim in finding 5 rests on general knowledge.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradients, glass, glow, stat strip or card trio. Authored and specific: the struck "three weeks" on a highlighter band, ink stamps ("Landed at 0.38 m/s", "Tested in a 50 gal tub"), the "not to scale" caption, the SpongeBob naming note, the plain "To get in touch, message me on LinkedIn." Residue: the Projects page's filter-pill row is a standard pattern (plain and ruled, not carded). The "For the record" side box on Home desktop is a mild resume-template echo.
- **Looks good: 7/10.** Home desktop is calm: big serif name, mono credentials line, ruled project index, solid ink footer. Dark Projects keeps the paper-and-ink feel and the stamps hold contrast. Against: only rows 01 to 03 and 05 carry a stamp, and only row 01 has a figure, so rows 04 and 06 to 09 read as bare text and the list loses rhythm after the third entry. On Home desktop the right rail is empty below "For the record" for about 300px. The Snake phone page is a title, three sentences and a link, then about 500px of empty paper before the pager (see 4).
- **SEO: 7/10.** Distinct title and description, canonical, OG and Twitter tags with an absolute og:image (1200x630) and alt, Person JSON-LD, sitemap, robots, 404, one h1 per page. Against: 50 `<img>` tags lack `width`/`height` (CLS risk) and 159 `static.wixstatic` references remain; the project pages carry no CreativeWork or Article JSON-LD (grep count 0 on Aerobraking); equation figures are image-only, so their content is indexable only through alt text.
- **UX: 7/10.** In 30 seconds on a phone: name, degree, lede, Resume and LinkedIn are all on the first screen; the aerobraking project is flagged "Start here"; project pages have breadcrumbs and Previous/Next with a one-line teaser. Against: the only contact route is LinkedIn (no email by design), the Resume PDF is hotlinked to filesusr.com, and no page says whether he is seeking work, which is what a recruiter wants.
- **Fun and personality: 7/10.** The strikethrough on "three weeks", the SpongeBob aside and the stamps carry character, with a slight skew on some stamps. Against: nothing beyond Home and Hasselhoff has a tactile or witty moment; most project pages are sober.

## Owner critique (`agents/user-critique.md`)
- Retro matte theme: met. Flat paper surfaces, hard offset shadow only on the Resume button and stamps, double rules, no blur or gradient. Do not drift.
- Must not look AI-generated: met (score 2). The remaining residue is listed above.

## Findings, ranked
1. **Major, content, owner blocker: no current status line.** Home has no "graduated MS 2025, looking for X" statement, and `STATUS` in `build/build.py` is empty. A recruiter cannot tell if he is available, or for what roles. Evidence: Home phone first screen. Source: hiring-manager expectations differ by role, per NN/G above. Fix: owner gives one line, and the designer adds it under the credentials line in plain mono type.
2. **Major, content, owner blocker: thin and unsupported project pages.** Snake (title, three sentences, one link) and ARGUS are close to stubs, and Aerobraking has no stated baseline or numbers for its outcome. Home advertises Aerobraking as the one to start with, so its outcome claim has to hold up. Fix: owner supplies facts, such as one result per project and his own role in team projects. Do not invent.
3. **Major, robustness/performance: media is hotlinked from Wix.** 159 wixstatic references plus the Resume PDF on filesusr.com. If Wix drops them, equation figures and the resume vanish. Fix: owner supplies the original files, which get self-hosted with `width`/`height`.
4. **Major, looks: dead space on stub pages.** On Snake phone the footer is pinned and about 500px of bare paper sits between the link and the pager. Earlier cycles called this taste; I still read it as unfinished-looking, though it closes with finding 2. Taste.
5. **Major, SEO/CLS: 50 `<img>` without `width`/`height`.** Layout shifts when images load, and Aerobraking is a 6,000px phone page with 8 images. Add dimensions once files are self-hosted (finding 3). Lazy-load is on 6 images there; make sure the first visible one is not lazy (LCP source above).
6. **Major, UX: second contact route.** Only LinkedIn. If a message goes unread, there is no other path. Owner's call; at least say it plainly in the footer if that is the intent.
7. **Minor, SEO: no structured data on project pages.** Add CreativeWork with `author`, `dateCreated` only where the date is known. Needs no new facts.
8. **Minor, content: rows 04 and 06 to 09 have no stamp.** Stamps need a real result; none should be invented. Alternative with no new facts: a short mono line of an existing fact (for example "500 m tether" for row 06, "30 drives" is already used elsewhere).
9. **Minor, looks: empty right rail on Home desktop under "For the record".** About 300px blank beside the rows. Taste; the first project row's figure could sit there.
10. **Minor, fun: personality is concentrated on Home.** Ideas from facts already in the repo: a press state on stamps, a one-line aside on Tricycle about the elliptical four-bar path, and a "99 seconds" countdown flourish on Hasselhoff only if it does not move under reduced motion.
11. **Nit, UX: the Tricycle (fatigue versus static) and equations-as-text items stay owner blockers.** Unchanged from the last cycle and not repeated in detail.
12. **Nit, a11y: the new "open image" labels.** I did not re-measure them this cycle; cycle 373 reports 44px+ targets and no overflow. Confirm the check.py results when the run ends.

## Good, do not regress
- Retro matte system: paper palette, double rules, solid ink footer, hard offset shadow only on primary actions and stamps.
- Home first screen on phone: name, degree line, plain lede with specific claims, Resume and LinkedIn visible.
- The struck "three weeks" highlighter, stamps with real results, the "not to scale" caption, the SpongeBob note.
- Breadcrumb plus Previous/Next pager with one-line teasers on every project page.
- Complete head metadata (canonical, OG with absolute image and alt, Twitter card, theme-color per scheme), sitemap, robots, 404.
- Local fonts with preload; 44px targets (WCAG 2.5.8 asks 24px).

## Verdict
The design is committed and coherent: a printed-index look with a real voice, and the AI-tell score stays at 2. What holds the site back is no longer design. It is missing facts and files: a status line, outcomes for Aerobraking, Snake and ARGUS, roles per project, self-hosted media with dimensions, and a second way to reach him. Further designer cycles will mostly repeat declines until the owner supplies those; the one useful no-new-facts work is JSON-LD on project pages (7) and a fun touch or two (10). This critique is partial on automated checks (still running at the time of writing) and on viewed screenshots.
