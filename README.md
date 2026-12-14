# aiplam-site

Source of the [aiplam](https://github.com/arxila/aiplam) website, <https://aiplam.arxila.io>.

**This repository holds no documentation.** The site presents the documentation of the aiplam repository (its
`README.md`, `docs/` and `testdata/README.md`; links to `SECURITY.md` lead to GitHub), as it is at aiplam's latest
release, with the Arxila site theme (`arxila.io/site-theme`, in [arxila/arxila-org](https://github.com/arxila/arxila-org/tree/main/sites/site-theme)).
Every fact on the site comes from the aiplam repository, so that this repository could be removed one day without
losing anything. What is here is presentation only:

- [`hugo.toml`](hugo.toml): which files of aiplam are pages, their URLs, the menus, the site's parameters;
- [`content/_index.md`](content/_index.md): the home page, the one page of the site that is not a file of aiplam.
  Its wording is its own, but its facts are aiplam's, and every command on it must be in aiplam's `README.md` or
  `docs/`: [`scripts/check-home.py`](scripts/check-home.py) checks it (`make check`, run by `make build` and by both
  repositories' CI);
- `static/`: the images of link previews (`static/cards/`, made by [`scripts/make-cards.py`](scripts/make-cards.py)
  from [`scripts/cards.toml`](scripts/cards.toml): `make cards` after a recipe's output or title changes; every line
  a card shows must be in its page). The logo and the icons are aiplam's artwork (`artwork/` in aiplam), mounted by
  `hugo.toml`;
- [`go.mod`](go.mod) and `go.sum`: the theme's version;
- [`.github/workflows/pages.yml`](.github/workflows/pages.yml): the build and deployment.

A change to the documentation is made in the aiplam repository, never here.

## Building locally

It needs [Hugo](https://gohugo.io) (0.172 or later) and Go (1.25 or later, to fetch the theme), and a clone of aiplam
next to this repository: `../aiplam`. The site shows that clone as it is checked out, uncommitted changes included,
which makes it the way to preview documentation changes.

```bash
make serve        # a preview at http://localhost:1313, rebuilt on every change here or in ../aiplam
make build        # the site into public/, failing on any warning (a broken link, a missing anchor), as CI does
make serve-theme  # the preview, with the theme from a clone of arxila-org next to this repository (../arxila-org)
make check        # every command of the home page is in aiplam's README.md or docs/
make cards        # the link preview images, drawn by Chrome or Chromium (CHROME=<its executable>)
```

Links in the pages are checked by the theme: a link to a page or an anchor that does not exist, or to a file that is
not in the repository, fails the build, naming the page and the link.

## Updating the theme

```bash
hugo mod get -u arxila.io/site-theme
```

## How it is published

The `Build and deploy site` workflow ([`pages.yml`](.github/workflows/pages.yml)) checks out this repository and
aiplam at the tag of its latest release (or at the ref it is given), builds the site and deploys it to GitHub Pages.
It runs on demand: in this repository's **Actions** tab, select **Build and deploy site** → **Run workflow** (or
`gh workflow run pages.yml -R arxila/aiplam-site`, with `-f aiplam_ref=<tag or branch>` for another ref). The header
shows the version presented when it is a release tag (`vX.Y.Z`), and none for a branch. aiplam's `RELEASING.md` runs
it after each release.

## License

[Apache License 2.0](LICENSE.txt).
