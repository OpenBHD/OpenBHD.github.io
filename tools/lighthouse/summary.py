"""Write the median mobile score for each category to the Actions summary."""
import json
from pathlib import Path
from statistics import median
from urllib.parse import urlsplit


pages = {}
for report in json.loads(Path(__file__).with_name("reports").joinpath("manifest.json").read_text()):
    path = urlsplit(report["url"]).path
    pages.setdefault(path, []).append(report["summary"])

print("### Lighthouse mobile medians")
print("| Page | Performance | Accessibility | Best practices | SEO |")
print("| --- | ---: | ---: | ---: | ---: |")
for page, runs in sorted(pages.items()):
    categories = ("performance", "accessibility", "best-practices", "seo")
    scores = [str(round(100 * median(run[key] for run in runs))) for key in categories]
    print("|", " | ".join([page, *scores]), "|")
