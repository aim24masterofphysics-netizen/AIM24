# Setup Instructions — Detailed

## 1) Push to GitHub
- Create a **new public repo** on GitHub (e.g., `astrodaily`).
- Locally: `git init`, `git add .`, `git commit -m "Init AstroDaily"`, `git branch -M main`, `git remote add origin <your-repo-url>`, `git push -u origin main`.

## 2) GitHub Pages & Branch
This starter uses the `gh-pages` branch for site publishing. The Actions workflow will build and push to `gh-pages`.
- No extra configuration is needed after the workflow runs, but you can set GitHub Pages in Settings to use `gh-pages` if required.

## 3) Add API keys (GitHub Secrets)
In your repo, go to **Settings → Secrets and variables → Actions → New repository secret** and add:
- `NASA_API_KEY` — required for NASA APOD. Get one at https://api.nasa.gov.
- `UNSPLASH_ACCESS_KEY` — optional for extra wallpapers.

## 4) Customize feeds
Open `_data/feeds.yml` and add or remove RSS feed URLs of news sources you trust. The fetcher will poll those feeds.

## 5) Manual run & debugging
- You can run the fetcher locally: `python3 fetcher.py`
- Dependencies: `pip install -r requirements.txt` (feedparser, requests, python-frontmatter, PyYAML)

## 6) Tweak site
- Edit `_config.yml` to change title, description, theme colors.
- Add author info in `_data/author.yml`.
- Add long-form posts under `_posts/` or `_deep/` folder.

