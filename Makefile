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

# Builds and previews the aiplam website. The aiplam repository must be cloned next to this one (../aiplam): its
# README.md, docs/ and SECURITY.md are the site's pages, as they are in that clone's checkout.

HUGO ?= hugo
THEME ?= ../arxila-org/sites/site-theme

.PHONY: build check serve serve-theme cards clean

# The site into public/, as CI builds it (any warning fails the build: a broken link, a missing anchor...).
build: check
	$(HUGO) --panicOnWarning --gc --cleanDestinationDir

# Every command of the home page must be in aiplam's README.md or docs/ (scripts/check-home.py).
check:
	python3 scripts/check-home.py

# A preview at http://localhost:1313, rebuilt on every change here or in ../aiplam.
serve:
	$(HUGO) server --panicOnWarning

# The same, with the theme from a local clone of arxila-org (THEME) instead of the version in go.mod, to work on both.
serve-theme:
	HUGO_MODULE_REPLACEMENTS="arxila.io/site-theme -> $(abspath $(THEME))" $(HUGO) server --panicOnWarning

# The link preview images (static/cards/), from scripts/cards.toml: drawn by Chrome or Chromium, with no window.
cards:
	python3 scripts/make-cards.py

clean:
	rm -rf public resources .hugo_build.lock
