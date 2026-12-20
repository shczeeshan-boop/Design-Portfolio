# Source of the live site (zeeshandesign.space)

The page served from `portfolio-site/index.html` is built from these files:

- `src5.html` – the page template (layout, styles, scripts, footer game)
- `build5.py` – fills the template with content from `portfolio-site/content/*.json`, `_base/` (case-study text) and `cs_specs.py`
- `build_prod.py` – production build: writes `index.html` plus the images and videos in `assets/`
- `a2/`, `a3/` – images, fonts and videos used by the page

The scripts use absolute paths from the workspace where they were written; adjust the paths at the top of `build5.py` before running them elsewhere.

The previous version of the site lives in the `portfolio-classic` repository and is served at portfolio.zeeshandesign.space.
