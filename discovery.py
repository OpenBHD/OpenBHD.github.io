"""Publish the same player guides for search engines and text readers."""
from pathlib import Path
import re
from xml.etree import ElementTree as ET

ORIGIN = 'https://openbhd.github.io/'
PAGES = ('', 'editor.html', 'docs.html', 'roadmap.html', 'privacy.html')


def markdown(path):
    text = path.read_text(encoding='utf8')
    text = re.sub(r' \{#[a-z0-9-]+\}$', '', text, flags=re.M)
    return re.sub(r'\]\((?!https://|mailto:)([^) ]+)', lambda m:
                  '](' + ORIGIN + (('docs.html' if path.stem == 'manual' else 'privacy.html')
                                   if m[1].startswith('#') else '') + m[1], text)


def publish(public: Path, score, metrics, missions, notes):
    sitemap = ET.Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for path in PAGES:
        ET.SubElement(ET.SubElement(sitemap, 'url'), 'loc').text = ORIGIN + path
    ET.indent(sitemap)
    ET.ElementTree(sitemap).write(public / 'sitemap.xml', encoding='utf-8', xml_declaration=True)
    (public / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {ORIGIN}sitemap.xml\n', encoding='utf8')

    index = f"""# OpenBHD

> A community-built 64-bit engine for Delta Force: Black Hawk Down and Team Sabre. Players need their own game files. OpenBHD has no stable release yet.

## Player guides

- [Home]({ORIGIN}): Features, platforms and screenshots.
- [Mission editor]({ORIGIN}editor.html): Windows and Linux downloads, setup and screenshots.
- [Field manual]({ORIGIN}docs.html): Downloads, controls, LAN games and the editor.
- [Roadmap]({ORIGIN}roadmap.html): Test coverage and campaign progress. The score is not a completion estimate.
- [Mods]({ORIGIN}#mods): OpenBHD Weapons is for the original Team Sabre game.
- [Privacy]({ORIGIN}privacy.html): Local data, networking and optional crash reports.

## Source and tools

- [Game client](https://github.com/OpenBHD/OpenBHD)
- [Desktop mission editor](https://github.com/OpenBHD/OpenBHD-Editor)
- [Launcher](https://github.com/OpenBHD/OpenBHD-Launcher)
- [Dedicated server](https://github.com/OpenBHD/OpenBHD-Server)
- [Renderer](https://github.com/OpenBHD/OpenBHD-Renderer)
- [Weapons](https://github.com/OpenBHD/OpenBHD-Weapons)

## Optional

- [Full manual, roadmap and privacy policy]({ORIGIN}llms-full.txt)
"""
    (public / 'llms.txt').write_text(index, encoding='utf8')
    docs = public.parent / 'docs'
    full = [index, markdown(docs / 'manual.md'), '# Roadmap',
            f'Average across {len(metrics)} checks: {score:.1f}%']
    full.extend(f'- {label}: {count} ({pct}%)' for label, count, pct in metrics)
    if notes:
        full.append('## Gameplay checks')
        full.extend(f'- **{label}**. {detail}' for label, detail in notes)
    full.append('## Mission checks\n\nEvent coverage measures which rules load. Missions can still stall.')
    full.extend(f'- {code} {title}: {pct} of events loaded, {missing} events and {disabled} script blocks skipped.'
                for code, title, pct, missing, disabled, _ in missions)
    full.append(markdown(docs / 'privacy.md'))
    (public / 'llms-full.txt').write_text('\n'.join(full), encoding='utf8')
