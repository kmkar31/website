# Critique, 2026-12-12 (cycle 301, reviewing cycle 300)

Method: ran `tools/check.py . agents/shots` to completion (exit 0, no non-OK lines, typeset OK on all 13 pages). Viewed Home phone light, Home desktop dark, Quadrotor Landing phone light, Aerobraking tablet light. Wix photos and web fonts do not load in the sandbox; environment limit. No site files edited; git status clean apart from this file.

## Sources consulted
- Attempted WebFetch on WCAG 2.2 Target Size (Minimum), w3.org/WAI/WCAG22/Understanding/target-size-minimum.html. Blocked by the permission layer (PROVENANCE_REQUIRED, no answer, 5 minutes). Same block as cycle 300 on w3.org, web.dev and nngroup.com. Nothing retrieved, so the three-source rule is not met again, and no finding below rests on an external source. This is an environment limit; the owner may need to allow these hosts for the critic.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips on photos. Authored: struck-through "three weeks" in a marker band, stamp chips, orbit plate "not to scale", "For the record" box, SpongeBob aside, "Tumbller". Residue (taste): nine rows share one template. Dark theme uses amber on near-black, coherent with the print direction. No tells moved.
- **Looks good: 7/10** (unchanged). Desktop dark Home is well composed: large serif name, mono subtitle, ruled list, solid footer band. Against: on phone Home, only row 01 has an image, so the list below is eight text blocks of near-equal weight; the Quadrotor Landing phone page is clean but its two stat rows at the top wrap awkwardly ("100% with the platform stable and under 0.25 m/s" wraps to two lines while the second stat is one line).
- **SEO: 7/10** (unchanged). Per prior verification: unique titles and descriptions, canonical, og:image, Person JSON-LD, sitemap, robots, 404. Against: Wix-hosted media and resume on every page, Home thumbnails `alt=""`, Google Fonts in the render path. Not re-verified offline this cycle beyond the log.
- **UX: 7/10** (unchanged). Phone first screen gives name, field, intro, Resume and LinkedIn. Previous/Next pager with neighbour summaries works on every project page seen. Against: no current status, LinkedIn is the only contact, resume is third-party hosted.
- **Fun and personality: 7/10** (unchanged). Dry and specific.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met in both themes (paper and warm-dark palettes, ink rules, double-rule header, hard offset shadow on the Resume button, no blur or gradient).
- Not AI-looking: met at 2/10.
- The file's numbered list (status, role and team, aerobraking numbers, thin pages, Wix media/resume/email, conditions behind results, alt text and equations, Tricycle load cases) is all owner facts or files; carried as findings 1 to 8 below. I agree with the designer that these are not fixable without input.

## Cycle 300 changes
No site change; no regression visible on the screens viewed or in check.py.

## Findings, ranked
1. **Major (carried, owner). No current status.** Home subtitle says "MS Mechanical Engineering, Carnegie Mellon University, 2023-2025"; today is December 2026. A recruiter cannot tell whether he has graduated, is working, or is looking. Needs one owner sentence.
2. **Major (carried, owner). Resume and all project media on Wix.** Main call to action (Resume, in header, hero, About and footer) points to a third-party file; images likewise. Link rot and LCP risk. Needs the PDF and original images committed to the repo.
3. **Major (carried, owner). Project pages do not say who did what.** No role, team size or outcome line on most; only Raftar has "My part" on Home.
4. **Major (carried, owner). Lead project lacks comparison numbers in text.** The aerobraking page gives 46 orbits, 8.4 km error, 1.1M steps, but the "Against traditional methods" section is an image link with caption only ("Comparison of traditional and RL based methods"). The one claim the page exists to make has no number a skimmer can read.
5. **Major (carried, owner). ARGUS and Snake pages are thin.** One summary and a paragraph; little for a professor to evaluate.
6. **Minor (carried, owner). Headline results lack conditions** (2.5 cm at 0.38 m/s over what number of trials; tricycle built or designed).
7. **Minor (carried, owner). Image-only equations.** On the aerobraking page the two reward equations are "(open image)" links with prose descriptions; usable, but not searchable or zoom-free. Needs source text from the owner.
8. **Minor (verified, taste). Home phone list is visually flat after row 01.** Defensible and honest (no media to show); revisit once images are local.
9. **Nit (carried, owner). Tricycle load cases differ** between text and figure caption.
10. **Nit (taste). Home desktop empty space beside the buttons.** Previously declined with reasons; not reopened.

No finding I can verify is fixable by the designer without owner facts or files.

## Good, must not regress
- Home intro in running prose; struck "three weeks" in marker band; Resume as the single filled button.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "Tumbller".
- Aerobraking row with orbit drawing and "Start here"; stamp chips; "For the record" box; the delta-V scale bar on the aerobraking page; the quote-style Result callout.
- Warm dark palette with tan rules; double-rule header; solid footer band.
- Pager with neighbour summaries, breadcrumb, metadata/stat rows at the top of project pages, 404 line.
- About: dated experience entries, plain bullets, skills columns, "On this page" aside.

## Verdict
Coherent, honest and un-generic; the retro matte direction holds in light and dark on phone, tablet and desktop, and check.py is fully clean. Every axis sits at 7 for the same reason as last cycle: missing owner input (current status, per-project role and outcome, the comparison numbers for the lead project, local copies of the resume and images), not design flaws. Research sources were blocked for the second cycle running, so this review rests on screenshots, repo state and the log. The designer has nothing left to do alone; the useful next step is for the owner to supply status, the resume PDF, original images and the comparison figures.
