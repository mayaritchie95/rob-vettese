# Weekly Blog Automation: Rob Vettese

This is the same setup as Christian Sorrell's site: GitHub Actions writes one post a week with the Claude API, saves it to the repo as "blog-bot", and Vercel publishes it automatically.

## How it works
- `.github/workflows/weekly-blog.yml` runs every **Tuesday at 14:23 UTC** (9:23 a.m. Toronto in winter). Christian's runs Thursdays, so the two never post on the same day.
- `_build/weekly_post.py` picks the next unused topic from `_build/topics.txt`, has Claude write the post in Rob's voice using only his real bio facts, then checks it:
  - only safe HTML
  - 500–1,600 words
  - at least 3 sections
  - no guarantees or "best/#1" claims
  - not a repeat of an earlier title

  If a check fails, nothing is published and GitHub emails the repo owner.
- `_build/render.py` rebuilds `blog/index.html`, every post page and `sitemap.xml` from `blog/posts.json`.
- `.vercelignore` keeps `_build`, `.github` and `posts.json` off the public site.

## One-time setup
1. **GitHub:** create a private repo (for example `robvettese-site`) and upload everything in this folder, including the hidden `.github` folder and `.vercelignore`.
2. **API key:** use Maya's Anthropic key (the same one behind `SELL_WITH_SORRELL_BLOGS`), or create a new one in the same Anthropic Console account. In the repo, go to **Settings → Secrets and variables → Actions → New repository secret**, name it `ROB_VETTESE_BLOGS` (same pattern as `SELL_WITH_SORRELL_BLOGS` on Christian's repo), and paste the key.
3. **Vercel:** create a new project from the repo. Framework preset: **Other**. No build command, and the output directory is the repo root. Add Rob's domain under **Settings → Domains**.
4. **Domain:** in `_build/config.json`, change `https://www.robvettese.com` to Rob's real domain. Do the same in `index.html`, `robots.txt` and `sitemap.xml`.
5. **Test:** go to **Actions → Weekly blog post → Run workflow**. A new post should appear in the repo and on the site within a few minutes.

## Day to day
- **Change or add topics:** edit `_build/topics.txt`, one line per topic: `Category | Topic`.
- **Edit or remove a post:** change it in `blog/posts.json`, then run `python _build/render.py`.
- **Keeping it running:** GitHub pauses scheduled jobs after 60 days without repo activity, but each weekly post counts as activity.
- **Review:** each post is published automatically. Each one is advertising under RECO's rules, so someone should skim it the week it goes live.

## Inner pages

`_build/pages.py` builds every inner page (buying, selling, investing, about, testimonials,
contact, tools, area pages and the MLS® search pages) from `_build/content_pages.py`.
The homepage is the source for styles, the header, the footer and the mobile call bar,
so after changing any of those on the homepage, run `python _build/pages.py`.

Reviews live in `assets/js/site.js` (one list used by the homepage carousel and the
testimonials page).

Forms: set `FORM_ENDPOINT` at the top of `assets/js/site.js` to a Formspree form URL to
receive submissions by email. Until then, forms open a pre-filled email to Rob.
