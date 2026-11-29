# Critique, 2026-11-29 (current tree, re-run)

Method: ran `python3 tools/check.py . agents/shots` (rc=0, zero FAIL; only sandbox image-not-loaded notes). Viewed index phone-light, index desktop-light and snake-robots phone-dark. Read LOG.md (tail), user-critique.md (unchanged: retro matte, not AI-looking) and the prior critique. Edited no site files. `git status` is clean, so nothing changed since the last critique. Wix images and Google Fonts are blocked in the sandbox, so serif fonts render as fallbacks and photos are absent (environment limit).

## Sources consulted
Research was blocked again. WebFetch of these URLs returned "permission not answered" and was not retried:
- https://web.dev/articles/optimize-cls
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- https://web.dev/articles/font-best-practices

No source text was read, so no finding rests on an external source. This misses the three-source minimum in agents/critic.md because of the environment.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stats strip or card trio. Ruled list, "For the record" ledger, struck-through "three weeks to 15 minutes", stamps, Fig. 1 plates. Residual (taste): nine project pages share one skeleton. Tells moved: none.
- Looks good: 8/10, unchanged (viewed). Coherent paper-and-ink system in both themes; clear hierarchy; the hero name, rule and ledger read well. Weak: desktop Home right column is ragged (rows 01 to 03, 08, 09 carry no stamp; row 06 stacks a stamp and "Start here"). Fonts were fallbacks, so type pairing is unjudged.
- SEO: 7/10, unchanged. Unique titles, canonical, absolute og:image, JSON-LD, sitemap, robots, 404 all present. Weak: one shared OG card; about.html title is long; images unsized; robots.txt sits under a project-site subpath (host limit).
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 3). Contact, resume and next/previous are findable.
- Fun and personality: 7/10, unchanged. Good touches (99 s stamp, struck-through highlight, "Sheet N of 9", NTS caption). No new moment.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met (viewed; flat fills, hard offset shadows, grain, ink rules).
2. Must not look AI-generated: met, AI-tell 2. No new notes in the file.

## Regression check
No site file changed. Screenshots show no overflow, breakage or contrast problem. None found.

## Ranked findings
1. Major (UX, credibility). Home subhead says "MS Mechanical Engineering, Carnegie Mellon University" with no dates or status; About says 2023 to 2025 and today is 2026-11-29. A recruiter cannot tell whether he has graduated or is available. The ledger has no Status row. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads Home, while "Start here" sits on row 06 (aerobraking), about three phone screens down. Owner picks the lead.
3. Major (content). Snake is the lead project and the thinnest page: on phone (viewed) it is a question, a two-row Lab/Advisor ledger, a schematic that says "module count is illustrative", one paragraph and a link. No method, result or number, while the blurb says "I implemented". Owner must supply what he did and what happened.
4. Major (robustness, performance). About 55 Wix hotlinks (wixstatic and filesusr) across 13 pages, including the resume PDF; img tags sampled lack width and height. Risks: CLS, link rot, outage, and a dead Resume link if the Wix site is closed. Needs local copies from the owner; do not guess dimensions.
5. Major (credibility). Aerobraking's "46 orbits to target" has no baseline and its Method reads in third person, so his contribution is unclear. Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (consistency, performance). Footer says "one stylesheet, no framework" and names the fonts; they load from Google Fonts (third-party, render-blocking CSS). Self-host WOFF2 with `font-display: swap` once files exist.
7. Minor (UX). On phone the header carries only Home, About, Projects and the theme toggle; Resume and LinkedIn appear in the hero and footer only. Acceptable because the hero has both links above the fold, but on project pages (viewed, snake) contact is reachable only at the footer. A "Contact" item in the phone header would shorten the path. Taste/trade-off: header space.
8. Minor (UX). Aerobraking is very long on phone with no "My part" summary near the top. Add after finding 5.
9. Minor (visual, taste). Desktop Home right column ragged (see Scores). Previously declined; noted only.
10. Minor (SEO). Shared OG card for every page; sitemap submission in Search Console is an owner action.
11. Minor (content). Tricycle page voice is passive with no subheads. Owner call.
12. Nit (content). Quadrotor-sysid leads with theory rather than the fitted result. Owner fact.
13. Nit (UX). Footer contact line is LinkedIn only though GitHub and Resume are linked beside it. Owner constraint.
14. Nit (process). Findings 1 to 5 have repeated for 20+ cycles; the loop is blocked on owner input and web research is blocked. Further cycles add nothing until the owner supplies the facts and files.

## Good, must not regress
- Ruled-list Home with "For the record" ledger; no card trio, no stats strip.
- Struck-through "three weeks to 15 minutes", 99 s stamp, "Fig. 1" plates, "Sheet N of 9 · NTS" captions.
- Flat paper tones, ink borders, hard offset shadows in both themes; no blur or gradient.
- Per-page titles, descriptions, canonical, OG, JSON-LD, sitemap, robots, 404.
- Next and "More on" links, sticky header, skip link, reduced-motion block, visible focus outline.
- About page: dated ledger of education and internships with real numbers.

## Verdict
The design is finished as far as the repo's own material allows: retro, matte, authored-looking and technically clean. UX stays at 6 because of content only the owner can supply: current status and dates, one chosen lead project with a real method and result for the snake work, first-person attribution and a baseline for aerobraking, and local copies of the resume, images and fonts. Until those arrive, more design cycles will return this list. Pause the loop or send the owner the questions. External research was blocked, so nothing here is backed by a read source.
