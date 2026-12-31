"""Render the measured tables from the engine's Markdown roadmap."""
from html import escape
from pathlib import Path
import re

root = Path(__file__).resolve().parent
public = root / 'public'
source = (root / 'docs/roadmap.md').read_text(encoding='utf8')
home = (public / 'index.html').read_text(encoding='utf8')
header = home.split('<main')[0].replace('src="gallery.js"', 'src="roadmap.js"')
header = header.replace('class="road"', 'class="road" aria-current="page"')
header = re.sub('<title>.*?</title>', '<title>OpenBHD | Roadmap</title>', header)
header = header.replace('</head>', '<link rel="stylesheet" href="roadmap.css"></head>')
header = re.sub(r'<meta name="description".*?>', '<meta name="description" content="Track OpenBHD test coverage and compare mission behaviour across Black Hawk Down and Team Sabre.">', header)
footer = home[home.index('<footer'):]
checks, missions = [], []
for line in source.splitlines():
    if not line.startswith('|'):
        continue
    fields = [escape(v.strip()) for v in line.strip('|').split('|')]
    if len(fields) == 3 and fields[2].endswith('%'):
        name, count, pct = fields
        checks.append((name, count, float(pct[:-1])))
    if re.fullmatch(r'(BH|TS)\d{2}', fields[0]):
        missions.append(fields)
if len(checks) != 10 or len({row[0] for row in missions}) != 28:
    raise ValueError('Expected all ten checks and 28 maps')
score = sum(c[2] for c in checks) / len(checks)
parts = [header, f"""
<main id="content">
<section class="hero"><div class="wrap overview">
<div><small>Engine development</small><h1>Roadmap</h1>
<p>We compare the 64-bit client against the original 32-bit game. All maps load. Full mission comparisons are still underway.</p></div>
<div class="summary"><small>Roadmap progress</small><strong>{score:.1f}%</strong>
<p>Average of ten checks, weighted equally. This measures test coverage and milestones. It cannot predict the remaining work.</p></div>
</div></section>
<section class="paper"><div class="wrap report">
<h2>Test coverage</h2><div class="metrics">"""]
for name, count, pct in checks:
    parts.append(f'<div><strong>{name}</strong><span>{count}</span>'
                 f'<progress value="{pct}" max="100" aria-label="{name}">{pct}%</progress></div>')
parts.append("""</div>
<h2 id="campaigns">Mission checks</h2>
<p>Choose a mission to see what needs testing next. BMS measures the event rules the engine can read. WAC counts the script blocks it skips. A mission can still stall with every rule loaded.</p>
<div id="filters" hidden>
<label>Campaign<select id="campaign"><option value="">All maps</option>
<option value="BH">Black Hawk Down</option><option value="TS">Team Sabre</option></select></label>
<label>Mission<input id="search" type="search" placeholder="Name or ID"></label>
<output aria-live="polite">28 maps</output></div>
<div class="missions">""")
for code, title, percent, skipped, disabled, note in missions:
    parts.append(f"""<details id="{code}">
<summary><b>{code}</b><strong>{title}</strong><span>{percent} BMS</span></summary>
<p>{note}</p><p>BMS rules skipped: {skipped} &nbsp; WAC blocks disabled: {disabled}</p>
</details>""")
parts.append("""</div>
<p><a href="https://github.com/OpenBHD/OpenBHD/blob/master/TODO.md">Full engineering checklist</a></p>
</div></section></main>""")
(public / 'roadmap.html').write_text('\n'.join(parts + [footer]), encoding='utf8')
