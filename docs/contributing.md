# Editing the website

For branch targets, reviews and release policy, see [CONTRIBUTING.md](../CONTRIBUTING.md).

Use Python 3.12 or newer. No package installation is needed.

```sh
python3 build.py
python3 check.py
python3 -m http.server 8000
```

Open `http://localhost:8000/design-system.html` for component examples. `check.py` runs helper tests, checks reproducible generated output, basic HTML nesting, one H1 per generated page, local files and local anchors. It builds in a temporary directory, leaving your working files alone. It does not validate external websites or replace visual/accessibility review.

## Where to edit

- `build.py`: navigation, shared template, inner-page content and page registration.
- `components.py`: organization cards, resource cards and panels.
- `home.py`: homepage content.
- `brand.py`: official brand reference content.
- `css/style.css`: shared styles and tokens.
- Root HTML files: generated output; regenerate and include them with source changes.

## Add an organization

Import helpers from `components` (already imported by `build.py`). In a page's `f"""` content string, insert:

```python
{organization_card(
    'Dynamical Systems Group', 'Industry sponsor',
    'Industry sponsor of OpenMBEE.',
    'https://www.dynamicalsystemsgroup.com/',
    heading_level=3, metadata=True,
)}
```

Place cards inside `.partners` for a vertical directory or `.sponsors` for a responsive two-column grid. Choose heading level based on the parent section: H2 below the page H1, H3 below an H2, H4 below an H3. The relationship label is factual content, not a styling choice. Omit `website` when there is no verified destination. Enable `metadata` for Organization name, description and URL properties.

## Add a resource

Inside a `.resources` container in a page's f-string:

```python
{resource_card('Brand guidelines', 'Official artwork and usage rules.',
               'brand.html', 'View guidelines')}
```

All values are plain text and escaped. Cards have one destination; do not add nested links.

## Add a panel

```python
{panel('Community resources', '<p>Repository-authored explanatory content.</p>')}
```

Use `.duo` around two related panels. `featured=True` applies the existing cyan emphasis. `content_html` and organization `body_html` are explicitly trusted HTML authored in the repository. Never pass external/user-provided strings to them; escape those values or use the plain-text fields instead. Optional richer organization content can go in `body_html`; it is placed after the plain-text description and before the final website link.

## Add a page

Add an entry to `PAGES` in `build.py`:

```python
"example.html": inner("Example", f"""
<p class="lead-dark">A short introduction.</p>
<h2>Resources</h2>
<div class="resources">
{resource_card('Brand guidelines', 'Official artwork.', 'brand.html', 'View guidelines')}
</div>
""", "A concise page description."),
```

Use default reading width for prose; pass `wide=True` for directories or paired panels. The homepage retains its own template. Add a navigation entry to `NAV` only when the page belongs in the public menu. Helper braces require an f-string; literal CSS/JS braces inside one must be doubled. Keep substantial trusted markup in named constants if a call becomes difficult to read.

## Before opening a PR

Run `python3 build.py`, `python3 check.py`, and `git diff --check`. Include source, generated output and relevant documentation. Preview affected pages at desktop and narrow mobile widths, with long names and zoom. Check keyboard focus, menu opening/closing and short-height dropdown scrolling. Record exact results and skipped checks. See [design rules](design-system.md) and [validation record](validation.md).
