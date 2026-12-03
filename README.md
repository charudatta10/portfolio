# Charudatta Korde — Portfolio

[View the portfolio](https://charudatta10.github.io/portfolio/) ·
[Download the CV](https://charudatta10.github.io/portfolio/assets/CharudattaKorde.pdf)

I hold a Ph.D. in VLSI and Reconfigurable Computing from the National Institute
of Technology Goa. My doctoral research explored how to run generative
adversarial networks efficiently on FPGA-based edge devices. The portfolio
collects my research papers, teaching experience and software projects.

## Maintaining the site

Edit `index.html` for the biography, education timeline, publications, and
project links. The downloadable CV is `assets/CharudattaKorde.pdf`. To preview
locally, run `python -m http.server 8000` and open `http://localhost:8000/`.
There is no frontend build step.

On pushes to `main`, `.github/workflows/pages.yml` publishes `index.html`,
`assets/`, `robots.txt` and `sitemap.xml` to GitHub Pages. The older MkDocs
portfolio remains in [`_archive/personal-portfolio/`](_archive/personal-portfolio/)
for reference and is excluded from publication.

Site content and design © Charudatta Korde. Third-party trademarks belong to
their respective owners.
