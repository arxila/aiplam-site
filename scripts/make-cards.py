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

"""Makes the link preview images (static/cards/, 1200 x 630 pixels) that the theme puts in each page's Open Graph and
Twitter card tags: one per recipe of aiplam's cookbook (static/cards/cookbook/<name>.png, for /cookbook/<name>/),
and the site's general one (static/cards/aiplam.png, params.card), for every other page. Each shows a title, a few
lines of aiplam's real output, and the logo.

What each card shows is in scripts/cards.toml. The lines must be in the page's code blocks, in that order ('[...]'
marks lines left out), so that a card never shows what aiplam's documentation does not: the script fails otherwise.
A recipe's title is its page's heading.

Each card is an HTML page drawn by Chrome, without a window, into a PNG. The PNGs are committed: building the site
needs none of this. Run it after a recipe's output or title changes, or after the logo changes (make cards).

Usage: python3 scripts/make-cards.py [<aiplam checkout>]     (default: ../aiplam, next to this repository)
       CHROME=<path to Chrome or Chromium> overrides where Chrome is looked for.
"""

import html
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib

WIDTH, HEIGHT = 1200, 630
FENCE = re.compile(r"^```(\S*)\n(.*?)^```$", re.M | re.S)

TEMPLATE = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
  html, body {{ margin: 0; width: {width}px; height: {height}px; overflow: hidden; }}
  body {{
    box-sizing: border-box; padding: 44px 64px; display: flex; flex-direction: column; gap: 22px;
    background: #1F2B3D; color: #F6EFE4;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  }}
  header {{ display: flex; align-items: center; gap: 18px; }}
  header svg {{ width: 64px; height: 64px; flex: none; }}
  .name {{ font-size: 34px; font-weight: 700; }}
  .kind {{ font-size: 24px; color: #A9B3C2; margin-left: 4px; }}
  h1 {{ margin: 0; font-size: {title_size}px; line-height: 1.15; font-weight: 700; }}
  .terminal {{
    flex: 1; min-height: 0; display: flex; flex-direction: column; overflow: hidden; border-radius: 14px;
    background: #0E1116; border: 1px solid #3A3F47;
  }}
  .bar {{ flex: none; display: flex; gap: 10px; align-items: center; height: 34px; padding: 0 16px; background: #2A2E35; }}
  .bar i {{ width: 14px; height: 14px; border-radius: 50%; background: #FF5F57; }}
  .bar i:nth-child(2) {{ background: #FEBC2E; }}
  .bar i:nth-child(3) {{ background: #28C840; }}
  pre {{
    margin: 0; flex: 1; min-height: 0; overflow: hidden; padding: 18px 26px; color: #F6EFE4;
    font: 19px/1.45 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    white-space: pre-wrap; overflow-wrap: anywhere;
  }}
  .cmd {{ color: #F29A2E; }}
  .gap {{ color: #7F8A9B; }}
  footer {{ font-size: 22px; color: #A9B3C2; }}
</style></head>
<body>
  <header>{logo}<span class="name">aiplam</span><span class="kind">{kind}</span></header>
  <h1>{title}</h1>
  <div class="terminal"><div class="bar"><i></i><i></i><i></i></div><pre>{lines}</pre></div>
  <footer>{url}</footer>
</body></html>
"""


def find_chrome():
    candidates = [
        os.environ.get("CHROME", ""),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        shutil.which("google-chrome") or "",
        shutil.which("chromium") or "",
        shutil.which("chromium-browser") or "",
    ]
    for candidate in candidates:
        if candidate and os.path.isfile(candidate) and os.access(candidate, os.X_OK):
            return candidate
    sys.exit("Chrome or Chromium not found: set CHROME to its executable")


def code_lines(text):
    """The lines of a Markdown text's code blocks, in order."""
    lines = []
    for _, body in FENCE.findall(text):
        lines.extend(body.splitlines())
    return lines


def check_lines(card, page_text):
    """Fails unless the card's lines are in the page's code blocks, in order ('[...]' skips lines)."""
    page = code_lines(page_text)
    position = 0
    for line in card["lines"]:
        if line == "[...]":
            continue
        try:
            position = page.index(line, position) + 1
        except ValueError:
            sys.exit(f"card {card['image']}: not in {card['page']}'s code blocks (in this order): {line}")


def render_lines(lines):
    out = []
    for line in lines:
        text = html.escape(line)
        if line == "[...]":
            text = f'<span class="gap">{text}</span>'
        elif line.startswith("$ "):
            text = f'<span class="cmd">{text}</span>'
        out.append(text)
    return "\n".join(out)


def main():
    site = pathlib.Path(__file__).resolve().parent.parent
    aiplam = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else site.parent / "aiplam"
    config = tomllib.loads((site / "scripts" / "cards.toml").read_text(encoding="utf-8"))
    logo = (aiplam / "artwork" / "logo-20261213" / "svg" / "aiplam-logo.svg").read_text(encoding="utf-8")
    logo = re.sub(r"<title>.*?</title>", "", logo)
    chrome = find_chrome()
    cards = config["card"]
    for card in cards:
        page_text = (aiplam / card["page"]).read_text(encoding="utf-8")
        check_lines(card, page_text)
        if "title" not in card:
            card["title"] = re.search(r"^# (.+)$", page_text, re.M).group(1)

    with tempfile.TemporaryDirectory() as work:
        for card in cards:
            title = card["title"]
            document = TEMPLATE.format(
                width=WIDTH, height=HEIGHT, logo=logo, kind=html.escape(card["kind"]),
                title=html.escape(title), title_size=52 if len(title) <= 40 else 44,
                lines=render_lines(card["lines"]), url=html.escape(card["url"]))
            page = pathlib.Path(work) / "card.html"
            page.write_text(document, encoding="utf-8")
            image = site / "static" / card["image"]
            image.parent.mkdir(parents=True, exist_ok=True)
            # A profile of its own, in the temporary folder: the user's Chrome profile is never read or changed.
            subprocess.run(
                [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                 "--no-default-browser-check", f"--user-data-dir={work}/profile", "--force-device-scale-factor=1",
                 f"--window-size={WIDTH},{HEIGHT}", f"--screenshot={image}", page.as_uri()],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"static/{card['image']}: {title}")


main()
