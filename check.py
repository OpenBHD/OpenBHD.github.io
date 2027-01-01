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

# The same four editor views should be reachable without JavaScript.
for page in ('index.html', 'docs.html'):
    html = (root / page).read_text(encoding='utf-8')
    assert html.count('src="editor-gallery.js"') == 1
    assert html.count('<dialog class="viewer"') == 1
    for view in ('editor', 'editor-classic', 'navigation', 'editor-playtest'):
        path = f'manual/{view}.webp'
        assert f'href="{path}"' in html, (page, path)
        assert re.search(fr'<img [^>]*src="{re.escape(path)}" alt="[^"]+"', html), (page, path)
        image = (root / path).read_bytes()
        assert image[8:12] == b'WEBP' and len(image) < 600_000, path

for page in ('index.html', 'docs.html', 'privacy.html', 'roadmap.html'):
    html = (root / page).read_text(encoding='utf-8')
    mark = 'icons/book-open.svg' if page == 'docs.html' else 'mark.svg'
    assert f'<a class="brand" href="./" aria-label="OpenBHD home"><img src="{mark}"' in html, page
    assert 'mailto:openbhd@fastmail.com' in html, page

# The same build publishes player pages and machine-readable guides.
from xml.etree import ElementTree

base = 'https://openbhd.github.io/'
pages = {'', 'docs.html', 'editor.html', 'roadmap.html', 'privacy.html'}
urls = ElementTree.parse(root / 'sitemap.xml').findall('.//{*}loc')
assert sorted(node.text for node in urls) == sorted(base + name for name in pages)
assert 'Sitemap: ' + base + 'sitemap.xml' in (root / 'robots.txt').read_text()
for name in pages:
    html = (root / (name or 'index.html')).read_text(encoding='utf8')
    assert f'<link rel="canonical" href="{base}{name}">' in html
    assert 'OpenBHD-Forums' not in html
    assert 'href="editor.html"' in html
editor = (root / 'editor.html').read_text(encoding='utf8')
assets = re.findall(r'href="https://github.com/OpenBHD/OpenBHD-Editor/releases/download/v([0-9.]+)/([^"]+)"', editor)
assert len({version for version, _ in assets}) == 1
assert sorted(name for _, name in assets) == sorted([
    'OpenBHD-Editor-Setup-x64.exe', 'OpenBHD-Editor-Windows-x64.zip',
    'OpenBHD-Editor-x86_64.AppImage', 'org.openbhd.Editor.flatpak',
    'OpenBHD-Editor-Linux-x64.zip', 'SHA256SUMS'])
assert editor.count('data-preview') == 10
assert 'aria-current="page" href="editor.html"' in editor
home = (root / 'index.html').read_text(encoding='utf8')
assert home.index('id="features"') < home.index('id="mods"') < home.index('Before you play')
score = re.search(r'<progress value="([0-9]+\.[0-9])" max="100"', home)[1]
assert f'<strong>{score}%</strong>' in (root / 'roadmap.html').read_text(encoding='utf8')
summary = (root / 'llms.txt').read_text(encoding='utf8')
full = (root / 'llms-full.txt').read_text(encoding='utf8')
assert full.startswith(summary) and base + 'llms-full.txt' in summary
assert all(title in full for title in ('# Field manual', '# Privacy policy', '# Roadmap', score + '%'))
assert len(re.findall(r'^- (?:BH|TS)\d{2} ', full, re.M)) == 28
for path, fragment in re.findall(r'\]\(https://openbhd\.github\.io/([^# )]*)(?:#([^ )]+))?', full):
    assert (root / (path or 'index.html')).is_file(), path
    assert not fragment or fragment in ids[path or 'index.html'], fragment
