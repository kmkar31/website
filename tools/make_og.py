#!/usr/bin/env python3
"""Renders the social cards (1200x630) from the built pages; no remote assets.

assets/og.png is the site card, assets/touch-icon.png the home-screen icon. assets/og-<slug>.png is one per project: its title, the
line drawing from its page or CARD_ONLY (or its one-line summary and facts where there is no drawing) and the name.
Run after build/build.py."""
import base64, glob, html, os, re
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ASSETS = os.path.join(ROOT, "assets")
# same geometry as _orbits() in build/build.py: planet at a focus, one shared periapsis, shrinking apoapsis
ORBITS = '<circle cx="140" cy="100" r="30" fill="#efe7d6"/><circle cx="140" cy="100" r="42" stroke-dasharray="6 6" stroke-width="3"/>' + "".join(
    f'<ellipse cx="{102+a:g}" cy="100" rx="{a:g}" ry="{(38*(2*a-38))**.5:.1f}"{" stroke=\'#9c3a22\'" if a == 139 else ""}/>' for a in (139, 109, 81.5, 59))
FRAME = """<body style="margin:0;position:relative;width:1200px;height:630px;background:#efe7d6;color:#2b2118;font-family:'DM Serif Display',Georgia,serif;box-sizing:border-box;padding:%s;border-top:14px double #2b2118;border-bottom:14px double #2b2118">"""
SITE_CARD = FRAME % "70px 80px" + """
<div style="font:600 26px monospace;letter-spacing:.08em;color:#9c3a22">PORTFOLIO</div>
<div style="font-size:110px;line-height:1.05;margin-top:36px">Karthik Karumanchi</div>
<div style="font-size:44px;margin-top:30px">Control of robots and spacecraft</div>
<div style="font:26px monospace;margin-top:32px;color:#5b4e40">MS Mechanical Engineering, Carnegie Mellon University, 2023&ndash;2025</div><div style="position:absolute;right:60px;bottom:24px;width:218px;border:3px solid #2b2118;background:#f6f0e2;box-shadow:6px 6px 0 #2b2118"><svg viewBox="70 -14 340 228" width="218" height="100" style="display:block" fill="none" stroke="#2b2118" stroke-width="4">%s</svg><div style="font:600 11px monospace;letter-spacing:.04em;color:#5b4e40;border-top:3px solid #2b2118;padding:6px 10px">AEROBRAKING &middot; NOT TO SCALE</div></div></body>""" % ORBITS
PLATE_CSS = """<style>.plate svg{display:block;width:100%;height:100%;fill:none;stroke:#2b2118;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;font:600 14px monospace}
.plate text{fill:#2b2118;stroke:none}.plate .paper{fill:#f7f1e3}.plate .thick{stroke-width:5}.plate .dash{stroke-dasharray:6 6;stroke-width:1.5}.plate .acc{stroke:#9c3a22}.plate .fill{fill:#2b2118}</style>"""
# drawings that live only on the card, not on the page (CARD_DRAWINGS in build/build.py)
CARD_ONLY = {"argus-mission": '<svg viewBox="0 0 480 200"><path d="M-60 330A360 360 0 0 1 540 330" class="paper"/><path d="M20 114A470 470 0 0 1 460 114" class="dash"/><rect x="228" y="46" width="24" height="26" class="paper"/><path d="M234 72L190 172.5M246 72L290 172.5" class="dash"/><path d="M190 172.5A360 360 0 0 1 290 172.5" class="acc thick"/><text x="262" y="42">satellite</text><text x="12" y="50">low Earth orbit</text><text x="292" y="130">pictures</text><text x="240" y="193" text-anchor="middle">Earth</text></svg>'}
NOTES = {"quadrotor-landing": "TOP VIEW OF THE TEST"}

# a ruled strip for a card with neither drawing nor facts: symbols and tests as listed on the page
STRIPS = {"quadrotor-sysid": [("t", "hover test"), ("roll", "rotation test"), ("pitch", "rotation test"), ("yaw", "rotation test")]}

# facts stated in a page's prose rather than in a facts list, stamped on its card
CARD_FACTS = {"raftar-formula-racing": [("Team", "40+ students")]}

def project_card(title, summary, svg, slug, facts):
    size = 64 if len(title) > 34 else 80
    head = FRAME % "40px 80px" + f"""<div style="font:600 24px monospace;letter-spacing:.08em;color:#9c3a22">KARTHIK KARUMANCHI &middot; PROJECT</div>
<div style="font-size:{size}px;line-height:1.08;margin-top:22px;max-width:1040px;text-wrap:balance">{html.escape(title)}</div>"""
    if not svg:
        # the page's own facts (not the degree years), stamped along the foot of the card
        stamps = "".join(f'<div style="border:4px double #9c3a22;color:#9c3a22;padding:10px 18px;max-width:600px"><div style="font:600 17px monospace;letter-spacing:.08em;text-transform:uppercase">{html.escape(k)}</div><div style="font-size:36px;line-height:1.2;margin-top:4px">{html.escape(v)}</div></div>' for k, v in facts if not v.startswith(("2019", "2023")))
        if slug in STRIPS:
            cells = "".join(f'<div style="flex:1;padding:14px 22px;{"border-left:3px solid #2b2118;" if n else ""}"><div style="font-size:64px;line-height:1.1">C<sub style="font-size:34px">{k}</sub></div><div style="font:600 18px monospace;letter-spacing:.05em;text-transform:uppercase;color:#5b4e40;margin-top:12px">{v}</div></div>' for n, (k, v) in enumerate(STRIPS[slug]))
            stamps = f'<div style="flex:1;display:flex;border:3px solid #2b2118;background:#f7f1e3;box-shadow:8px 8px 0 #2b2118">{cells}</div>'
        return head + f'<div class="sum" style="font-family:\'Source Serif 4\',serif;font-size:32px;line-height:1.4;margin-top:30px;max-width:1040px;color:#5b4e40;border-top:3px solid #2b2118;padding-top:22px">{html.escape(summary)}</div><div class="foot" style="position:absolute;left:80px;right:80px;bottom:48px;display:flex;gap:28px;align-items:stretch">{stamps}</div></body>'
    note = NOTES.get(slug, "DRAWING &middot; NOT TO SCALE")
    return PLATE_CSS + head + f"""<div class="plate" style="position:absolute;left:80px;right:80px;bottom:30px;height:312px;border:3px solid #2b2118;background:#f7f1e3;box-shadow:8px 8px 0 #2b2118;display:flex;flex-direction:column">
<div style="flex:1;min-height:0;padding:12px 20px">{svg}</div><div style="font:600 17px monospace;letter-spacing:.05em;color:#5b4e40;border-top:3px solid #2b2118;background:#efe7d6;padding:8px 16px">{note}</div></div></body>"""

def face(name, family, style="normal"):
    # the site's own fonts, inlined: set_content has no base URL to load them from
    with open(os.path.join(ASSETS, "fonts", name + ".woff2"), "rb") as f: data = base64.b64encode(f.read()).decode()
    return f'@font-face{{font-family:"{family}";font-style:{style};src:url(data:font/woff2;base64,{data}) format("woff2")}}'
FACES = "<style>" + face("dm-serif-display-latin-400-normal", "DM Serif Display") + face("source-serif-4-latin-400-normal", "Source Serif 4") + "</style>"

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    def shot(markup, name):
        pg.set_content('<!doctype html><meta charset="utf-8">' + FACES + markup); pg.evaluate("document.fonts.ready.then(() => 1)"); 
        assert pg.evaluate("(() => { const a = document.querySelector('.sum'), b = document.querySelector('.foot'); return !a || a.getBoundingClientRect().bottom + 8 < b.getBoundingClientRect().top })()"), name + ": summary runs into the foot of the card"
        pg.screenshot(path=os.path.join(ASSETS, name))
    shot(SITE_CARD, "og.png")
    # home-screen and bookmark icon: the header's K mark, inset so rounded corners do not cut the ink border
    pg.set_viewport_size({"width": 180, "height": 180})
    shot("""<body style="margin:0;width:180px;height:180px;background:#d9a441;display:grid;place-items:center"><div style="width:136px;height:136px;border:8px solid #2b2118;display:grid;place-items:center;font:108px/1 'DM Serif Display',serif;color:#2b2118">K</div></body>""", "touch-icon.png")
    pg.set_viewport_size({"width": 1200, "height": 630})
    for f in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
        src = open(f).read()
        if 'class="proj-hero"' not in src: continue
        slug = os.path.basename(f)[:-5]
        title = html.unescape(re.search(r"<h1>(.*?)</h1>", src).group(1)).replace("­", "")
        summary = html.unescape(re.search(r'<p class="tldr">(.*?)</p>', src).group(1))
        m = re.search(r'<figure class="plate[^"]*">(<svg.*?</svg>)', src, re.S)
        facts = [(html.unescape(k), html.unescape(v)) for k, v in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", re.sub(r"</?span[^>]*>", "", "".join(re.findall(r'<dl class="facts">(.*?)</dl>', src, re.S))))]
        facts = facts or CARD_FACTS.get(slug, [])
        if len(facts) > 3: facts = [x for x in facts if x[0] != "Team"]  # four stamps squeeze each other
        shot(project_card(title, summary, m.group(1) if m else CARD_ONLY.get(slug, ""), slug, facts), f"og-{slug}.png")
    b.close()
