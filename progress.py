"""Read only the two measured tables in OpenBHD's TODO.md. Never execute upstream files."""
import base64
from decimal import Decimal
from html import escape
import json
import os
import re
from urllib.request import HTTPRedirectHandler, Request, build_opener

ENGINE = 'https://api.github.com/repos/OpenBHD/OpenBHD/'
MAPS = set('BH00 BH01 BH02 BH03 BH04 BH06 BH08 BH10 BH11 BH13 BH14 BH15 BH16 BH17 BH18 BH19 BH20'.split())
MAPS.update(f'TS{i:02}' for i in range(1, 12))
LIMIT = 256 * 1024


class NoRedirects(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def github(endpoint):
    headers = {'Accept': 'application/vnd.github+json'}
    if token := os.environ.get('GH_TOKEN'):
        headers['Authorization'] = f'Bearer {token}'
    request = Request(ENGINE + endpoint, headers=headers)
    with build_opener(NoRedirects).open(request, timeout=25) as reply:
        payload = reply.read(2 * LIMIT + 1)
    if len(payload) > 2 * LIMIT:
        raise ValueError('Oversized response from GitHub')
    return json.loads(payload)


def fetch():
    # Resolve the last change to TODO.md once, then fetch by its immutable commit.
    commit = github('commits?sha=master&path=TODO.md&per_page=1')[0]['sha']
    if not re.fullmatch('[0-9a-f]{40}', commit):
        raise ValueError('Invalid engine commit')
    asset = github('contents/TODO.md?ref=' + commit)
    if (asset['type'], asset['path'], asset['encoding']) != ('file', 'TODO.md', 'base64'):
        raise ValueError('Expected an ordinary TODO.md file')
    blob = base64.b64decode(asset['content'].replace('\n', ''), validate=True)
    if len(blob) != asset['size'] or len(blob) > LIMIT:
        raise ValueError('Unexpected roadmap size')
    return blob.decode('utf8'), commit


def table(source, section, columns):
    lines = source.split('## ' + section + '\n', 1)[1].split('\n## ', 1)[0].splitlines()
    rows = [[v.strip() for v in line[1:-1].split('|')] for line in lines
            if line.startswith('|') and line.endswith('|')]
    if not rows or rows[0] != columns or any(len(r) != len(columns) or not all(r) for r in rows):
        raise ValueError(f'Invalid {section} table')
    return rows[2:]


def percent(text):
    if not re.fullmatch(r'\d{1,3}\.\d%', text) or Decimal(text[:-1]) > 100:
        raise ValueError('Invalid percentage')
    return Decimal(text[:-1])


def parse(source):
    checks = []
    for name, count, value in table(source, 'Progress', ['Check', 'Verified', 'Progress']):
        if not re.fullmatch(r'\d{1,3}(?:,\d{3})* of \d{1,3}(?:,\d{3})*', count):
            raise ValueError('Invalid progress count')
        done, total = map(int, count.replace(',', '').split(' of '))
        if not total or done > total or abs(percent(value) - Decimal(done * 100) / total) > Decimal('.05'):
            raise ValueError(f'Count and percentage disagree for {name}')
        checks.append((escape(name), count, percent(value)))
    if len(checks) < 10 or len({name for name, _, _ in checks}) != len(checks):
        raise ValueError('Missing or duplicate progress checks')
    missions = table(source, 'Campaigns',
                     ['ID', 'Mission', 'BMS accepted', 'BMS skipped', 'WAC disabled', 'Next check'])
    if len(missions) != len(MAPS) or {row[0] for row in missions} != MAPS:
        raise ValueError('Expected one row per map')
    for row in missions:
        percent(row[2])
        if not all(re.fullmatch('[0-9]+', n) for n in row[3:5]):
            raise ValueError('Invalid mission counts')
    return checks, [[escape(v) for v in row] for row in missions]


def gameplay(source):
    """Read plain text only. Keep these notes out of the progress average."""
    _, heading, rest = source.partition('## Gameplay checks\n')
    if not heading:
        return []
    notes = []
    for line in rest.split('\n## ', 1)[0].splitlines():
        if not line.startswith('- '):
            continue
        match = re.fullmatch(r'- \*\*([^*]{1,60})\*\*\. (.{1,600})', line)
        if not match:
            raise ValueError('Expected a gameplay check with a bold label and a sentence')
        notes.append(match.groups())
    if not notes:
        raise ValueError('Empty gameplay checks')
    return notes


def badge(score):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="148" height="22" role="img"
 aria-label="Roadmap progress {score:.1f}%">
<title>Roadmap progress {score:.1f}%</title>
<rect width="148" height="22" rx="3" fill="#30352b"/>
<path fill="#ffbc45" d="M94 0h51q3 0 3 3v16q0 3-3 3H94z"/>
<g font-family="Verdana,Arial,sans-serif" font-size="12" text-anchor="middle">
<text x="47" y="15" fill="white">Roadmap</text>
<text x="121" y="15" fill="#171a16" font-weight="bold">{score:.1f}%</text>
</g></svg>
'''
