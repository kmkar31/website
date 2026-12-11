# Critique, 2026-12-11 (cycle 300, reviewing cycle 299)

Method: ran `tools/check.py . agents/shots`; every line printed so far is OK (no non-OK lines; the run was still finishing the desktop/light and plain-text sweeps when I wrote this). Viewed Home phone light, Home desktop light, About desktop light, Snake phone light, ARGUS phone dark. Wix photos and web fonts do not load in the sandbox; environment limit. Checked the HTML in the repo for head tags and media hosts.

## Sources consulted
- Attempted WebFetch on WCAG 2.2 Target Size (Minimum) (w3.org/WAI/WCAG22/Understanding/target-size-minimum.html), web.dev Optimize CLS (web.dev/articles/optimize-cls) and NN/g portfolio hiring article (nngroup.com/articles/portfolio-reviews-hiring/). All three were blocked by the permission layer (PROVENANCE_REQUIRED, no answer). Nothing was retrieved, so the "three sources" rule is not met this cycle and no finding below rests on an external source. Where I mention a principle (explicit image width/height to prevent CLS, 24px minimum target size) it is from memory and unverified.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or floating chips. Authored touches: struck-through "three weeks", stamp chips, orbit plate captioned "not to scale", "For the record" box, SpongeBob aside, "End of the list" pager label. Residue (taste): nine rows use one template. No tells moved.
- **Looks good: 7/10** (unchanged). Desktop Home is well composed: big serif name, mono subtitle, ruled list, solid footer band. Matte paper, hard offset shadow on Resume only. Against: all nine rows are text except row 01, so the page has one image; ARGUS and Snake on phone are short text pages with blank space above the pager.
- **SEO: 7/10** (unchanged). Verified in HTML: unique title and description, canonical, absolute og:image (1200x630) with alt, twitter card, Person JSON-LD, sitemap, robots, 404. Against: media and the resume still hotlinked from wixstatic/filesusr (13 of 13 pages carry Wix URLs), so LCP and link-rot depend on a third party; Home thumbnails use `alt=""`; Google Fonts is a render-path dependency.
- **UX: 7/10** (unchanged). On a phone the first screen gives name, field, intro, Resume button and LinkedIn within 30 seconds. Against: no current status, LinkedIn is the only contact, and the Resume is a Wix-hosted file that could vanish.
- **Fun and personality: 7/10** (unchanged). Specific and dry, not performed.

## Owner critique items
- Retro, matte: met (warm paper, ink rules, double-rule header, hard shadow, no blur or gradient). Seen on phone and desktop.
- Not AI-looking: met at 2/10.
- No new owner notes in `agents/user-critique.md`.

## Cycle 299 changes
No site change. No regression visible on the five screens viewed.

## Findings, ranked
1. **Major (carried, owner). No current status.** Home subtitle and About say "MS Mechanical Engineering, Carnegie Mellon University, 2023-2025" and the About experience ends August 2024. Today is December 2026. A recruiter cannot tell whether he has graduated, is working, or is available. The STATUS slot in build.py is empty.
2. **Major (carried, owner). Resume and all project media live on Wix.** The Resume button (home, header, About, footer) points to a filesusr.com PDF; images are wixstatic. Not verifiable offline, and a Wix change would break the main call to action on every page. Needs the PDF and images committed to the repo. Designer cannot do this without files.
3. **Major (carried, owner). Project pages do not say who did what.** No role, team size or outcome sentence on most pages. Home gives "My part" for Raftar only. Snake page (phone) is a one-line summary, a metadata table (lab, advisor, years) and one sentence; the table's "2023-2025" is the degree, not the project.
4. **Major (carried, owner). Lead project has no comparison numbers in text** beside "46 simulated orbits".
5. **Major (carried, owner). ARGUS and Snake are thin.** ARGUS: summary, one paragraph, one "See also" link, no figure, no role, no status; a large empty band sits above the pager on phone.
6. **Minor (carried, owner). Headline results lack conditions** (2.5 cm at 0.38 m/s, 500 m tether, whether the tricycle was built or only designed).
7. **Minor (carried, owner). Image-only equations have no source text.**
8. **Minor (verified). Home thumbnails are `alt=""`** inside row links. Defensible as decorative since the h3 names the row; leave unless owner supplies descriptions.
9. **Nit (carried, owner). Tricycle load cases differ** between text and figure caption.
10. **Nit (taste). Home desktop: empty space under the "For the record" aside and beside the buttons.** Previously declined with reasons; not reopened.

No finding I can verify is fixable by the designer without owner facts or files.

## Good, must not regress
- Home intro in running prose, struck "three weeks" in the amber marker, Resume as the single filled button.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "Tumbller" (the product's real name, not a typo).
- Aerobraking row with the orbit drawing and "Start here"; stamp chips; "For the record" box.
- Warm dark palette with tan rules; double-rule header; solid footer band.
- Pager with neighbour summaries and "End of the list", breadcrumb, metadata table, 404 line.
- About: dated experience entries with plain bullets, three-column skills, "On this page" aside.

## Verdict
Coherent, honest and un-generic; the retro matte direction is held consistently on phone and desktop and nothing regressed. What keeps every axis at 7 is missing owner input, not design: current status, role and outcome per project, comparison numbers, and local copies of the resume and images (the biggest robustness risk, since every page depends on Wix). Research was blocked this cycle, so this review rests on screenshots, repo HTML and the log. Recommend the owner answer the status question and supply the resume PDF and photos; the designer has nothing left to fix on its own.
