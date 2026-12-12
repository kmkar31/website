# Critique, 2026-12-12 (cycle 305, reviewing cycle 304)

**No new actionable findings. Cycle 304's two fixes hold and I found no regression. Everything below is carried and needs owner facts, files or decisions.**

Method: ran `python3 tools/check.py . agents/shots` to completion (exit 0; no non-OK lines). Measured Home and Projects with a 16:9 stand-in at 320, 390, 621, 700, 819, 820, 979, 980, 1366, 667x375 and 844x390: no horizontal overflow. Looked at Home (phone light, tablet dark, desktop light, stand-in desktop, 621px and 320px), Projects (phone dark, 621px), About (desktop light, phone dark), Aerobraking, Snake, Tricycle and Sysid (phone, stand-ins), ARGUS (desktop, stand-in), Hasselhoff (tablet), Raftar (phone), Quadrotor (desktop dark), Tethered (desktop), the focused row at 700px, the landscape first screen at 667x375, and the Home social card. Other screenshots were not opened. Wix images and web fonts do not load here (the image host is refused by the sandbox proxy), so photo quality, real aspect ratios and final type were not judged. External links were not checked. No site files edited.

## Sources consulted (the fetch service returned stored copies)
- W3C, Understanding 1.3.2 Meaningful Sequence: https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence.html
- web.dev, Optimize Cumulative Layout Shift: https://web.dev/articles/optimize-cls
- web.dev, Fetch Priority API: https://web.dev/articles/fetch-priority
- Not read: NN/g on portfolios (https://nngroup.com/articles/ux-design-portfolios/). The fetch service's limit for that site refused it twice, so nothing here rests on it.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", stamp chips, "not to scale" drawings, "For the record", the hold-to-run 99-second stamp. Residue (taste): nine rows and most project pages share one template. No tells moved.
- **Looks good: 7/10** (unchanged). Ruled rows, serif and mono pairing and a warm dark theme hold at every width viewed; the narrow-tablet list is now sound. Against: ARGUS is one picture and little text, and Snake's three photos sit there uncaptioned.
- **SEO: 7/10** (unchanged). One h1, unique titles and descriptions, social cards, sitemap. Against: Wix-hosted images with hash filenames, generic alt texts, no host-root robots.txt or favicon.
- **UX: 7/10** (unchanged; the list fix removes one fault, the larger gaps remain). Name, field, Resume and LinkedIn are easy to find, and project pages have a pager. Against: no current status, LinkedIn-only contact, third-party resume.
- **Fun and personality: 7/10** (unchanged). Dry and specific; the Hasselhoff stamp is still the best touch.

No axis is below 7.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met in light and dark. Flat surfaces, hard offset shadow, double rules, no gloss.
- Not AI-looking: met at 2/10.

## Cycle 304 changes, verified
- Narrow-tablet list: row summaries are 445px at 621px (was 181px) and 643px of column at 819px, capped by the text measure. At 820px they are 380px. The focus ring wraps the whole row.
- Row 01 on narrow tablets: the picture takes its own shape on the grid-paper plate; no white bars with the 16:9 stand-in. The image now shows after the text while coming first in the markup. It is decorative (empty alt), so the meaning does not depend on the order (W3C 1.3.2, above). No finding.

## Findings, ranked (all carried, all owner)
1. **Major. No current status.** Home, all widths: the subtitle ends "2023–2025" and it is December 2026. A recruiter cannot tell whether he is working or looking. Needs one sentence.
2. **Major. Resume and project media are on Wix.** The main button and every photo depend on a third-party host (link rot, load time). The project figures also carry no `width`/`height`, so text can shift as they load (web.dev CLS, above); real dimensions come with local copies. Needs the PDF and originals committed.
3. **Major. Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role or team size. The Hasselhoff code link is under another account (`scott-wade`).
4. **Major. The lead project's comparison has no text numbers.** Aerobraking, "Against traditional methods" rests on one image.
5. **Major. ARGUS and Snake pages are thin.** ARGUS has a summary and one sentence of substance; Snake has no method or outcome.
6. **Minor. Six photos have placeholder alt text and no caption** (Snake 3, Raftar 2, ARGUS 1), so no visitor learns what they show. Needs one line per photo.
7. **Minor. Headline results lack conditions** (how many landings behind 100% and 2.5 cm; whether the tricycle was built).
8. **Minor (owner action). robots.txt and the K favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.
9. **Minor. Equations are images only** (Aerobraking reward, Sysid model). Needs source text.
10. **Minor. Reuse rights for borrowed pictures** on the Tethered page (IEEE Spectrum, CubeSatShop): credited, but permission is not recorded.
11. **Nit. Tricycle load cases** differ between text and figure caption (carried; not re-verified, the figure does not load here).

## Good, must not regress
- Home intro in running prose, the marker band on "three weeks to 15 minutes", Resume as the only filled button, the two result links on phone.
- List layout at all three ranges: phone, two columns on narrow tablets, three columns from 820px.
- Raftar role sentence near the top.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Hasselhoff stamp and ruled tables; delta-V scale; quadrotor top-view drawing.
- Pager with neighbour summaries, breadcrumb, facts rows, print stylesheet.
- Warm dark palette, double-rule header, solid footer band.

## Verdict
The site is coherent, plain and recognisably one person's, and the retro matte direction holds. The last layout fault is fixed and nothing I looked at gives the designer new work. What limits it now is missing owner input: current status, his role on each project, the comparison figures, a local resume and images, captions and alt text. Further design cycles without that input are unlikely to improve it.
