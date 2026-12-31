"""Render the measured tables from the engine's Markdown roadmap."""
import argparse
from progress import fetch, parse, badge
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
home = (public / 'index.html').read_text(encoding='utf8')
header = home.split('<main')[0].replace('src="gallery.js"', 'src="roadmap.js"')
header = header.replace('class="road"', 'class="road" aria-current="page"')
header = re.sub('<title>.*?</title>', '<title>OpenBHD | Roadmap</title>', header)
header = header.replace('</head>', '<link rel="stylesheet" href="roadmap.css"></head>')
header = re.sub(r'<meta name="description".*?>', '<meta name="description" content="Track OpenBHD test coverage and compare mission behaviour across Black Hawk Down and Team Sabre.">', header)
footer = home[home.index('<footer'):]
parts = [header, f"""
<main id="content">
<section class="hero"><div class="wrap overview">
<div><small>Engine development</small><h1>Roadmap</h1>
<p>We compare the 64-bit client against the original 32-bit game. Each mission lists the next test and any rules the engine skips.</p></div>
<div class="summary"><small>Roadmap progress</small><strong>{score:.1f}%</strong>
<p>Average of {len(checks)} checks, weighted equally. This measures test coverage and milestones. It cannot predict the remaining work.</p></div>
</div></section>
<section class="paper"><div class="wrap report">
<h2>Test coverage</h2><div class="metrics">"""]
for name, count, pct in checks:
    parts.append(f'<div><strong>{name}</strong><span>{count}</span>'
                 f'<progress value="{pct}" max="100" aria-label="{name}">{pct}%</progress></div>')
parts.append(f"""</div>
<h2 id="campaigns">Mission checks</h2>
<p>Choose a mission to see what needs testing next. BMS measures the event rules the engine can read. WAC counts the script blocks it skips. A mission can still stall with every rule loaded.</p>
<p>Testing a mission? Start with its next check and <a href="docs.html#contribute">report the first difference</a> you see.</p>
<div id="filters" hidden>
<label>Campaign<select id="campaign"><option value="">All maps</option>
<option value="BH">Black Hawk Down</option><option value="TS">Team Sabre</option></select></label>
<label>Mission<input id="search" type="search" placeholder="Name or ID"></label>
<output aria-live="polite">{len(missions)} maps</output></div>
<div class="missions">""")
for code, title, percent, skipped, disabled, note in missions:
    parts.append(f"""<details id="{code}">
<summary><b>{code}</b><strong>{title}</strong><span>{percent} BMS</span></summary>
<p>{note}</p><p>BMS rules skipped: {skipped} &nbsp; WAC blocks disabled: {disabled}</p>
</details>""")
parts.append(f"""</div>
<p><a href="https://github.com/OpenBHD/OpenBHD/blob/{commit or 'master'}/TODO.md">Engineering checklist at {commit[:8] if commit else 'master'}</a></p>
</div></section></main>""")
(public / 'roadmap.html').write_text('\n'.join(parts + [footer]), encoding='utf8')
(public / 'progress.svg').write_text(badge(score), encoding='utf8')
