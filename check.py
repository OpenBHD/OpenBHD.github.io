"""Check navigation, section identifiers and assets in the generated site."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import sys
import re

root = Path(sys.argv[1])
ids = {}
links = []


class Check(HTMLParser):
    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if 'id' in data:
            assert data['id'] not in ids[page], data
            ids[page].add(data['id'])
        if tag == 'img':
            assert data.get('alt') is not None
        for key in ('src', 'href'):
            if key in data:
                target = urlsplit(data[key])
                if target.scheme:
                    assert target.scheme == 'https' or data[key] == 'mailto:openbhd@fastmail.com'
                    continue
                links.append((target.path.lstrip("/") or page, target.fragment))


for path in root.glob('*.html'):
    page = path.name
    ids[page] = set()
    Check().feed(path.read_text(encoding='utf8'))
for target, fragment in links:
    assert (root / target).exists(), target
    assert not fragment or fragment in ids[target], fragment
print(len(links), 'local references checked')

# The gallery changes the full-size link after the initial page load.
codes = re.findall(r"\['((?:BH|TS)\d{2})',", (root / 'gallery.js').read_text())
assert len(set(codes)) == len(codes) >= 4
for code in codes:
    image = (root / (code + '.webp')).read_bytes()
    assert image[:4] == b'RIFF' and image[8:12] == b'WEBP' and len(image) < 600_000, code
    compact = (root / 'compact' / (code + '.webp')).read_bytes()
    assert compact[8:12] == b'WEBP' and len(compact) < len(image), code

for page in ('index.html', 'docs.html', 'privacy.html', 'roadmap.html'):
    html = (root / page).read_text(encoding='utf-8')
    mark = 'icons/book-open.svg' if page == 'docs.html' else 'mark.svg'
    assert f'<a class="brand" href="./"><img src="{mark}"' in html, page
    assert 'mailto:openbhd@fastmail.com' in html, page
