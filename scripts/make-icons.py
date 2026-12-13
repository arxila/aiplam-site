#!/usr/bin/env python3
#
# =========================================================================
#
#   Copyright (c) 2026 Arxila OSS (https://arxila.io)
#
#   Licensed under the Apache License, Version 2.0 (the "License");
#   you may not use this file except in compliance with the License.
#   You may obtain a copy of the License at
#
#       http://www.apache.org/licenses/LICENSE-2.0
#
#   Unless required by applicable law or agreed to in writing, software
#   distributed under the License is distributed on an "AS IS" BASIS,
#   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
#   implied. See the License for the specific language governing
#   permissions and limitations under the License.
#
# =========================================================================
#

"""Makes the site's icons (static/icons/) from aiplam's logo (../aiplam/docs/images/), as Arxila's own icons are made
from its symbol: the logo on a rounded navy tile for browsers (favicon.svg, and favicon.ico with 16 and 32 pixels),
and on a square navy tile for the home screens of phones (apple-touch-icon.png, 256 pixels). The icons up to 32
pixels use the small version of the logo, made to be read at those sizes.

Run it again after the logo changes. It needs macOS (sips renders the SVG files)."""

import os
import re
import struct
import subprocess
import sys
import tempfile

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGOS = os.path.join(SITE, "..", "aiplam", "docs", "images")
ICONS = os.path.join(SITE, "static", "icons")
NAVY = "#1F2B3D"


def on_tile(logo_file, rounded):
    """The logo, on a navy tile with the margins of Arxila's (arxila-symbol-tile.svg in arxila-org's artwork)."""
    with open(logo_file, encoding="utf-8") as f:
        svg = f.read()
    inner = re.search(r"<title>[^<]*</title>(.*)</svg>", svg, re.S).group(1).strip()
    radius = ' rx="56"' if rounded else ""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 260" width="260" height="260" role="img" '
            f'aria-label="aiplam"><title>aiplam</title><rect width="260" height="260"{radius} fill="{NAVY}"/>'
            f'<g transform="translate(32 32) scale(0.98)">{inner}</g></svg>\n')


def png(svg, size, folder):
    """The SVG rendered as a PNG file of size × size pixels, by sips."""
    source = os.path.join(folder, "icon.svg")
    target = os.path.join(folder, f"icon-{size}.png")
    with open(source, "w", encoding="utf-8") as f:
        f.write(svg)
    subprocess.run(["sips", "-s", "format", "png", "-z", str(size), str(size), source, "--out", target],
                   check=True, stdout=subprocess.DEVNULL)
    with open(target, "rb") as f:
        return f.read()


def ico(images):
    """An ICO file holding PNG images (sizes and bytes): every browser reads them since Windows Vista."""
    header = struct.pack("<HHH", 0, 1, len(images))
    offset = len(header) + 16 * len(images)
    entries, data = b"", b""
    for size, image in images:
        entries += struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, len(image), offset + len(data))
        data += image
    return header + entries + data


def main():
    if sys.platform != "darwin":
        sys.exit("make-icons.py needs macOS (sips)")
    os.makedirs(ICONS, exist_ok=True)
    small = on_tile(os.path.join(LOGOS, "aiplam-logo-small.svg"), rounded=True)
    full = on_tile(os.path.join(LOGOS, "aiplam-logo.svg"), rounded=False)
    with open(os.path.join(ICONS, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(small)
    with tempfile.TemporaryDirectory() as folder:
        with open(os.path.join(ICONS, "favicon.ico"), "wb") as f:
            f.write(ico([(16, png(small, 16, folder)), (32, png(small, 32, folder))]))
        with open(os.path.join(ICONS, "apple-touch-icon.png"), "wb") as f:
            f.write(png(full, 256, folder))
    print("static/icons/: favicon.svg, favicon.ico, apple-touch-icon.png")


if __name__ == "__main__":
    main()
