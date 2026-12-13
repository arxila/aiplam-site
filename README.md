# aiplam-site

Source of the [aiplam](https://github.com/arxila/aiplam) website, <https://aiplam.arxila.io>.

**This repository holds no documentation.** The site presents the documentation of the aiplam repository (its
`README.md`, `docs/`, `SECURITY.md` and `testdata/README.md`), as it is at aiplam's latest release, with the Arxila
site theme (`arxila.io/site-theme`, in [arxila/arxila-org](https://github.com/arxila/arxila-org/tree/main/sites/site-theme)).
Every fact on the site comes from the aiplam repository, so that this repository could be removed one day without
losing anything. What is here is presentation only:

- [`hugo.toml`](hugo.toml): which files of aiplam are pages, their URLs, the menus, the site's parameters;
- [`content/_index.md`](content/_index.md): the home page, the one page of the site that is not a file of aiplam;
- `static/`: the icons (`static/icons/`, made from aiplam's logo by [`scripts/make-icons.py`](scripts/make-icons.py):
  `make icons` after the logo changes), and the images of link previews (`static/cards/`);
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
make icons        # the icons, from aiplam's logo (macOS)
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
`gh workflow run pages.yml -R arxila/aiplam-site`, with `-f aiplam_ref=<tag or branch>` for another ref).

## License

[Apache License 2.0](LICENSE.txt).
