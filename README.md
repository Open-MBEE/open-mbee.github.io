# OpenMBEE website (GitHub Pages)

Static site, no framework or build tooling needed to host it. Editing and verification require Python 3.12 or newer (standard library only).

## Contribution workflow

Use work branches targeting `develop`, then release through `develop` → `main`.
See [CONTRIBUTING.md](CONTRIBUTING.md) and the administrator
[branch migration and protection setup](docs/branch-workflow.md). The current
deployment uses `master` until that migration is completed.

## Deploy
1. Copy these files to the root of the Pages repo (for example `Open-MBEE/open-mbee.github.io`, branch `master`), or to a new repo.
2. Repo Settings → Pages → Deploy from a branch → select the branch and `/ (root)`.
3. Custom domain: add a `CNAME` file containing the hostname (the current site's CNAME file is 16 bytes, which matches `www.openmbee.org`; confirm before overwriting it) and set the domain in Pages settings.

## Edit
- The menu and inner-page content live in `build.py`; the homepage lives in `home.py` and brand-page content in `brand.py`. After editing, run `python3 build.py` to regenerate the `.html` files (standard library only).
- External web links open in a new tab with `rel="noopener"`; internal links and same-page anchors stay in the current tab.
- Styles: `css/style.css`. Menu behavior: `js/site.js`.

## Website design system

Preserve the existing OpenMBEE appearance using the [website design system](docs/design-system.md).
The generated [component reference](design-system.html) shows the shared panels, organization cards, actions and resource links.
Official brand rules come from [Open-MBEE/branding](https://github.com/Open-MBEE/branding); website styles and tokens live in `css/style.css`.

Follow the [contributor guide](docs/contributing.md) for copyable page and component examples.
Run `python3 build.py`, `python3 check.py`, and `git diff --check` after edits. The same offline checks run in GitHub Actions. To preview locally, run
`python3 -m http.server 8000` and open `http://localhost:8000/design-system.html`.
Check affected pages on narrow screens and with keyboard navigation before publishing.

## Sponsor tiers

Sponsor content and role groupings live in `build.py` under `sponsors.html`. The 2027 workshop tiers are Foundation ($10,000), Steward ($7,500), Champion ($5,000), Advocate ($2,500), and Friend ($500 and over). Cognition is featured as the Foundation headline/program sponsor; Caltech CTME is the host sponsor; NumFOCUS is the fiscal sponsor. Planetary Utilities and Dynamical Systems Group are contributing sponsors for time and code, and Sensmetry/Syside supplies development licenses.

## Brand guidelines page

`brand.html` is an HTML conversion of the OpenMBEE brand guidelines PDF (content lives in `brand.py`).
Logo artwork is in `brand/` (SVG extracted from the PDF's vector art, plus PNG exports and `openmbee-brand-assets.zip`).
It appears under Community > Brand Guidelines. The ABeeZee typeface is loaded from Google Fonts across the site through `FONT_LINKS` in `build.py`.
To self-host it, add the licensed font files and an `@font-face` rule, then update `FONT_LINKS`.

## Licensing

The site states the OpenMBEE license preference: Apache 2.0 for code and CC BY 4.0 for media and content, with recommended marking on `licenses.html` (footer bar, `licenses.html`, home hero chip). Edit `build.py` to change the CC version or wording.

## Additional brand graphics

`graphics.py` generates the OpenSysML badge, OpenSysML DocGen Language lockup and OpenMBEE 2027 Workshop badge
(dark and light versions, SVG) into `brand/`; PNG exports come from `rsvg-convert -w 1400`. Lettering is outlined from Inter
because ABeeZee was not available when they were drawn: point `FONT_DIR`/`FONTS` at ABeeZee and re-run for exact brand lettering.

## Awards and Fellows

Community navigation links to `awards.html` and the independent lifelong
`fellows.html` directory. `awards-2027.html` holds pending 2027 announcements;
`awards-history.html` is the past-year archive placeholder. Edit these pages in
`build.py` and regenerate with `python3 build.py`. Add only verified recipient
records; keep placeholders until announcements are approved.
