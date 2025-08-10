# AstroDaily — Jekyll Starter (Automated)

This is a ready-to-run starter kit for an **Astrophysics Facts & News Daily** website.
It uses **Jekyll** + **GitHub Pages** for hosting and **GitHub Actions** for automation.

## What you get
- A minimal Jekyll site (dark-themed layout).
- `fetcher.py` — Python script to gather:
  - RSS news (configurable)
  - NASA APOD images (requires NASA_API_KEY)
  - Unsplash / Pixabay (optional)
- GitHub Actions workflow that runs `fetcher.py` daily and commits new posts.
- Instructions to deploy on GitHub Pages.

## Quick setup (summary)
1. Create a **new public GitHub repository** and push the contents of this starter.
2. In the repo, go to **Settings → Pages** and set Pages to deploy from `gh-pages` branch (the workflow will push there).
3. In GitHub repo **Settings → Secrets**, add:
   - `NASA_API_KEY` (get from https://api.nasa.gov — free)
   - `UNSPLASH_ACCESS_KEY` (optional)
4. Enable Actions and wait — the workflow `auto_update.yml` runs daily. You can trigger it manually via GitHub Actions UI.
5. Customize site content in `_config.yml`, `_data/feeds.yml` (feeds to monitor), and `_pages/` content.

See full instructions in `SETUP.md`.

