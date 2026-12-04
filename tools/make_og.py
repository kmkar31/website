#!/usr/bin/env python3
"""Renders assets/og.png (1200x630 social card) from plain text; no remote assets."""
import os
from playwright.sync_api import sync_playwright
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "og.png")
# same geometry as _orbits() in build/build.py: planet at a focus, one shared periapsis, shrinking apoapsis
ORBITS = '<circle cx="140" cy="100" r="30" fill="#efe7d6"/><circle cx="140" cy="100" r="42" stroke-dasharray="6 6" stroke-width="3"/>' + "".join(
    f'<ellipse cx="{102+a:g}" cy="100" rx="{a:g}" ry="{(38*(2*a-38))**.5:.1f}"{" stroke=\'#9c3a22\'" if a == 139 else ""}/>' for a in (139, 109, 81.5, 59))
HTML = """<body style="margin:0;width:1200px;height:630px;background:#efe7d6;color:#2b2118;font-family:Georgia,'Times New Roman',serif;box-sizing:border-box;padding:70px 80px;border-top:14px double #2b2118;border-bottom:14px double #2b2118">
<div style="font:600 26px monospace;letter-spacing:.08em;color:#9c3a22">PORTFOLIO</div>
<div style="font-size:110px;line-height:1.05;margin-top:50px">Karthik Karumanchi</div>
<div style="font-size:44px;margin-top:30px">Control of robots and spacecraft</div>
<div style="font:26px monospace;margin-top:40px;color:#5b4e40">MS Mechanical Engineering, Carnegie Mellon University, 2023&ndash;2025</div><div style="position:absolute;right:60px;bottom:28px;width:230px;border:3px solid #2b2118;background:#f6f0e2;box-shadow:6px 6px 0 #2b2118"><svg viewBox="70 -14 340 228" width="230" height="106" style="display:block" fill="none" stroke="#2b2118" stroke-width="4">%s</svg><div style="font:600 11px monospace;letter-spacing:.04em;color:#5b4e40;border-top:3px solid #2b2118;padding:6px 10px">AEROBRAKING &middot; NOT TO SCALE</div></div></body>""" % ORBITS
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.set_content('<meta charset="utf-8">' + HTML); pg.screenshot(path=OUT); b.close()
