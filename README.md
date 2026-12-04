# sinaayyy.github.io

Personal academic website of Yanis Bardes: **<https://sinaayyy.github.io>**

<p align="center"><a href="https://sinaayyy.github.io"><img src="images/og-card.png" alt="Yanis Bardes, PhD candidate in AI, Université Paris-Saclay and Alten Labs" width="760"></a></p>

## How it is built

- **Jekyll on GitHub Pages.** Every push to `master` rebuilds the site.
- **Content** in Markdown: `_publications/`, `_portfolio/`, `_talks/`, `_teaching/`, and the CV in `_pages/cv.md`. News items are in `_data/news.yml`.
- **Home page**: `_pages/about.html` with the layout `_layouts/home.html`. Publications and projects are drawn by `_includes/pub-card.html` and `_includes/project-card.html`.
- **Styles**: the theme's SCSS, plus `assets/css/custom.css` for everything specific to this site.
- **Images**: paper figures in `images/pubs/`, project visuals in `images/portfolio/`, logos in `images/logos/`.

## Tools

The `tools/` folder is not published. It holds the scripts that generate two of the visuals:

```bash
python tools/make_graph_svg.py images/portfolio/obsidian-reporter.svg   # animated report graph
python tools/make_og_card.py images/og-card.png                         # link preview card
```

`tools/preview_home.py` builds a local preview of the home page, and `tools/crop_figure.py` crops a figure out of a PDF.

## Credits

The theme is based on [Academic Pages](https://github.com/academicpages/academicpages.github.io), a fork of [Minimal Mistakes](https://mademistakes.com/work/minimal-mistakes-jekyll-theme/), both under the MIT licence (see `LICENSE`).
