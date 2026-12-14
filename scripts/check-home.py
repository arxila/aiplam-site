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

"""Checks that every command line shown on the home page (content/_index.md, its code blocks other than Mermaid) is
also in a code block of aiplam's README.md or docs/, so that the home page cannot drift from aiplam's documentation:
the home page is the site's one page that is not a file of aiplam (see README.md). Comments at the end of a line
(two spaces or more, then '#') are not compared.

Usage: python3 scripts/check-home.py [<aiplam checkout>]     (default: ../aiplam, next to this repository)
"""

import pathlib
import re
import sys

FENCE = re.compile(r"^```(\S*)\n(.*?)^```$", re.M | re.S)
COMMENT = re.compile(r"\s{2,}#.*$")


def command_lines(text):
    """The lines of the code blocks of a Markdown text, but Mermaid's, without end-of-line comments."""
    for lang, body in FENCE.findall(text):
        if lang == "mermaid":
            continue
        for line in body.splitlines():
            line = COMMENT.sub("", line).rstrip()
            if line:
                yield line


def main():
    site = pathlib.Path(__file__).resolve().parent.parent
    aiplam = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else site.parent / "aiplam"
    sources = [aiplam / "README.md", *sorted((aiplam / "docs").rglob("*.md"))]
    if not sources[0].is_file():
        sys.exit(f"aiplam's README.md not found in {aiplam}: clone aiplam next to this repository, or give its folder")
    known = set()
    for source in sources:
        known.update(command_lines(source.read_text(encoding="utf-8")))
    home = site / "content" / "_index.md"
    missing = [line for line in command_lines(home.read_text(encoding="utf-8")) if line not in known]
    for line in missing:
        print(f"{home.relative_to(site)}: not in aiplam's README.md or docs/: {line}", file=sys.stderr)
    if missing:
        sys.exit(1)
    print(f"Every command of the home page is in aiplam's documentation ({aiplam}).")


main()
