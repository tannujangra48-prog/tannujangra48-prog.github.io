# Tannu Jangra - Data Analyst Portfolio

The portfolio is built with Flask for local development and exported as a static site for GitHub Pages. GitHub Pages does not run Flask.

## Local preview

Install dependencies and run the Flask app:

```powershell
python -m pip install -r requirements.txt
python app.py
```

## GitHub Pages

The `github-pages` branch deploys through `.github/workflows/pages.yml`. The workflow runs `build_static.py`, which exports `index.html` and the project preview assets to `dist/`.

The published project site URL is:

https://tannujangra48-prog.github.io/taniyajangra.io/
