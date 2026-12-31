# Lighthouse CI

Install Node.js 24.24 or later and Chrome. From the website root, run

```sh
python3 -B build_docs.py
python3 -B build_roadmap.py
python3 -B check.py public
cd tools/lighthouse
npm ci --ignore-scripts --no-audit --no-fund
npm test
python3 summary.py
```

Set `CHROME_PATH` to your Chromium executable if Chrome is unavailable.
The test serves the built site locally and runs Lighthouse three times per indexable page using mobile settings. The noindex error page is excluded.
Open the HTML files in `reports` for individual findings. No reports go to a public Lighthouse server.

Performance must reach a median of at least 98. Accessibility, best practices and SEO must score 100 on every run.
GitHub Actions keeps reports for seven days and shows the median scores on the workflow summary.
