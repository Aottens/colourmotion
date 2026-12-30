"""The GitHub social previews of CMVERSE and CMGRIP (1280 x 640): the lockup on paper, centred at 60 % of the width,
clear space included.

The same layout as CMDMX's own (`subprojects/website/brand/make-images.sh` in Aottens/CMDMX). Needs the lockups from
wordmark.py; macOS (qlmanage, sips).
"""
import os
import re
import struct
import subprocess
import tempfile

from gen import OUT, PAPER

W, H = 1280, 640

for app in ("cmverse", "cmgrip"):
    with open(os.path.join(OUT, f"lockup-{app}.svg")) as f:
        src = f.read()
    vx, vy, vw, vh = map(float, re.search(r'viewBox="([^"]+)"', src).group(1).split())
    inner = re.search(r"<svg[^>]*>(.*)</svg>", src, re.S).group(1)
    s = 0.6 * W / vw
    with tempfile.TemporaryDirectory() as tmp:
        svg = os.path.join(tmp, "social.svg")
        with open(svg, "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {W}">'
                    f'<rect width="{W}" height="{W}" fill="{PAPER}"/><g transform="translate({(W - vw * s) / 2:.3f} '
                    f'{(W - vh * s) / 2:.3f}) scale({s:.5f}) translate({-vx} {-vy})">{inner}</g></svg>')
        subprocess.run(["qlmanage", "-t", "-s", str(W), "-o", tmp, svg], check=True, capture_output=True)
        # Quick Look only renders squares; sips cuts the middle out
        subprocess.run(["sips", "-c", str(H), str(W), svg + ".png"], check=True, capture_output=True)
        with open(svg + ".png", "rb") as f:
            png = f.read()
    # self-check: the size GitHub asks for, under its 1 MB limit
    assert struct.unpack(">II", png[16:24]) == (W, H), struct.unpack(">II", png[16:24])
    assert len(png) < 1_000_000, len(png)
    with open(os.path.join(OUT, f"{app}-social-preview.png"), "wb") as f:
        f.write(png)
