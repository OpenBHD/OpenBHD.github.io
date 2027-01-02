"""Render the measured tables from the engine's Markdown roadmap."""
import argparse
from discovery import publish
from html import escape
from progress import fetch, parse, badge, gameplay
from pathlib import Path
import re

root = Path(__file__).resolve().parent
public = root / 'public'
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument('--local', type=Path, help='Use a local engine TODO.md for offline previews')
args = cli.parse_args()
source, commit = (args.local.read_text(encoding='utf8'), None) if args.local else fetch()
checks, missions = parse(source)
score = sum(c[2] for c in checks) / len(checks)
print(f"Roadmap {commit or 'local'}  {len(checks)} checks  {len(missions)} maps  {score:.1f}%")
home = (root / 'docs/home.html').read_text(encoding='utf8')
home = home.replace('PROGRESS_VALUE', f'{score:.1f}')
(public / 'index.html').write_text(home, encoding='utf8')
labels = {
    'Maps loaded': 'Maps that open',
    'Editor BMS and WAC round trips': 'Mission and script file checks in the original editor',
    'Native LAN opening tests, 90 ticks with two, three and four players': 'Co-op mission starts with 2, 3 and 4 players',
    'Native co-op automated completions by roster size': 'Co-op finishes in automated tests',
    'Campaign Co-op start markers read': 'Co-op starting positions found',
    'Opening checkpoints exchanged between Linux x64 and Windows x64 under Wine': 'Opening saves shared between Linux and Windows under Wine',
    'BMS rules accepted': 'Mission events that load',
    'WAC blocks enabled': 'Mission scripts that load',
    'Campaign missions completed by the automated player': 'Solo missions finished in automated tests',
    'Full campaign missions verified against retail from start to finish': 'Missions matched to the original from start to finish',
}
checks = [(labels.get(name, name), count, pct) for name, count, pct in checks]
notes = gameplay(source)
publish(public, score, checks, missions, notes)
header = home.split('<main')[0].replace('src="gallery.js"', 'src="roadmap.js"')
header = header.replace('href="https://openbhd.github.io/"', 'href="https://openbhd.github.io/roadmap.html"')
header = header.replace('class="road"', 'class="road" aria-current="page"')
header = re.sub('<title>.*?</title>', '<title>OpenBHD | Roadmap</title>', header)
header = header.replace('</head>', '<link rel="stylesheet" href="roadmap.css"></head>')
header = re.sub(r'<meta name="description".*?>', '<meta name="description" content="Track OpenBHD test coverage and compare mission behaviour across Black Hawk Down and Team Sabre.">', header)
footer = home[home.index('<footer'):]
parts = [header, f"""
<main id="content">
<section class="hero"><div class="wrap overview">
<div><small>Engine development</small><h1>Roadmap</h1>
<p>We compare the 64-bit client against the original 32-bit game. See which maps open, how far co-op testing has gone and where objectives can still get stuck.</p></div>
<div class="summary"><small>Roadmap progress</small><strong>{score:.1f}%</strong>
<p>This is the average of {len(checks)} checks below. A map can load even when you can’t finish the mission.</p></div>
</div></section>
<section class="paper"><div class="wrap report">
<h2>Test coverage</h2><div class="metrics">"""]
for name, count, pct in checks:
    parts.append(f'<div><strong>{name}</strong><span>{count}</span>'
                 f'<progress value="{pct}" max="100" aria-label="{name}">{pct}%</progress></div>')
parts.append('</div>')
if notes:
    parts.append('<h2 id="gameplay">Gameplay checks</h2><div class="gameplay">')
    for label, detail in notes:
        parts.append(f'<p><strong>{escape(label)}.</strong> {escape(detail)}</p>')
    parts.append('</div>')
parts.append(f"""<h2 id="campaigns">Mission checks</h2>
<p>Choose a mission to see how many events load. These include objectives, orders and reinforcements. Even at 100%, the timing or outcome can differ from the original.</p>
<p>If you get stuck, <a href="docs.html#contribute">report the first difference</a> you see.</p>
<div id="filters" hidden>
<label>Campaign<select id="campaign"><option value="">All maps</option>
<option value="BH">Black Hawk Down</option><option value="TS">Team Sabre</option></select></label>
<label>Mission<input id="search" type="search" placeholder="Name or ID"></label>
<output aria-live="polite">{len(missions)} maps</output></div>
<div class="missions">""")
for code, title, percent, skipped, disabled, note in missions:
    parts.append(f"""<details id="{code}">
<summary><b>{code}</b><strong>{title}</strong><span>{percent} events loaded</span></summary>
<p>Events skipped: {skipped}. Script blocks skipped: {disabled}.</p>
</details>""")
parts.append(f"""</div>
<p><a href="https://github.com/OpenBHD/OpenBHD/blob/{commit or 'master'}/TODO.md">Full checklist on GitHub</a></p>
</div></section></main>""")
(public / 'roadmap.html').write_text('\n'.join(parts + [footer]), encoding='utf8')
(public / 'progress.svg').write_text(badge(score), encoding='utf8')
