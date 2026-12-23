# Charudatta Korde — Portfolio

[View the portfolio](https://charudatta10.github.io/portfolio/) ·
[Download the CV](https://charudatta10.github.io/portfolio/assets/CharudattaKorde.pdf)

I hold a Ph.D. in VLSI and Reconfigurable Computing from the National Institute
of Technology Goa. My doctoral research explored how to run generative
adversarial networks efficiently on FPGA-based edge devices. The portfolio
collects my research papers, teaching experience and software projects.

## Explore the portfolio

| Interest | Start here |
| --- | --- |
| FPGA and edge AI | [Research overview](https://charudatta10.github.io/portfolio/#research) and [publications](https://charudatta10.github.io/portfolio/#publications) |
| Software | [Project gallery](https://charudatta10.github.io/portfolio/#projects) and [AEDA sample report](https://charudatta10.github.io/AEDA/report.html) |
| Academic background | [Education and teaching](https://charudatta10.github.io/portfolio/#about) and [contact details](https://charudatta10.github.io/portfolio/#contact) |

## Selected work

- [MFDFA-enhanced GAN](https://doi.org/10.1109/ACCESS.2026.3677066) — hardware design for synthetic image generation, *IEEE Access* (2026).
- [Evolutionary GAN with wavelet-based discrimination](https://doi.org/10.1109/ACCESS.2025.3642041) — hardware acceleration for image generation, *IEEE Access* (2025).
- [Devanagari recognition](https://github.com/charudatta10/devanagari-handwriting-recognizer) — MATLAB preprocessing examples from my undergraduate work.

## Maintaining the site

Edit `index.html` for the biography, education timeline, publications, and
project links. The downloadable CV is `assets/CharudattaKorde.pdf`. To preview
locally, run `python -m http.server 8000` and open `http://localhost:8000/`.
There is no frontend build step.

With Chrome and uv installed, run `uv run --no-project --with playwright==1.66.1 python test_site.py` to check local assets, navigation and layout at 360, 768 and 1440 pixels.

On pushes to `main`, `.github/workflows/pages.yml` publishes `index.html`,
`assets/`, `robots.txt` and `sitemap.xml` to GitHub Pages. The
[previous MkDocs portfolio](https://github.com/charudatta10/portfolio/tree/b0379dceb7a981ecb7a01ea68f8f3b07331a926c/_archive/personal-portfolio)
is available in Git history.

Site content and design © Charudatta Korde. Third-party trademarks belong to
their respective owners.
