import base64
from decimal import Decimal
from unittest import TestCase, mock
from xml.etree import ElementTree

import progress


def sample():
    rows = ['## Progress', '| Check | Verified | Progress |', '| --- | --- | --- |']
    rows += [f'| Check {n} | 1 of 2 | 50.0% |' for n in range(10)]
    rows += ['## Campaigns', '| ID | Mission | BMS accepted | BMS skipped | WAC disabled | Next check |',
             '| --- | --- | --- | --- | --- | --- |']
    rows += [f'| {code} | Name | 12.5% | 1 | 0 | Check <script> & "entities" |'
             for code in sorted(progress.MAPS)]
    return '\n'.join(rows)


class ProgressTests(TestCase):
    def test_render(self):
        checks, missions = progress.parse(sample())
        self.assertEqual(len(missions), 28)
        self.assertEqual(missions[0][-1], 'Check &lt;script&gt; &amp; &quot;entities&quot;')
        score = sum(row[-1] for row in checks) / len(checks)
        self.assertEqual(score, Decimal('50'))
        self.assertIn('50.0%', ElementTree.fromstring(progress.badge(score)).attrib['aria-label'])

    def test_gameplay(self):
        source = sample() + '\n## Gameplay checks\n- **Sound**. Test the ending.\n## Other\n- Ignore'
        self.assertEqual(progress.gameplay(source), [('Sound', 'Test the ending.')])
        self.assertEqual(progress.gameplay(sample()), [])
        self.assertEqual(progress.parse(source), progress.parse(sample()))
        with self.assertRaises(ValueError):
            progress.gameplay('## Gameplay checks\n- Missing label')

    def test_invalid(self):
        for before, after in [('BH01', 'TS01'), ('50.0%', '40.0%'), ('1 of 2', '1 of 0'),
                              ('Check 1', 'Check 0'), ('12.5%', '101.0%'), ('| 1 | 0 |', '| -1 | 0 |')]:
            with self.subTest(after=after), self.assertRaises(ValueError):
                progress.parse(sample().replace(before, after, 1))

    @mock.patch('progress.github')
    def test_pinned_fetch(self, get):
        sha = 'a' * 40
        data = sample().encode()
        get.side_effect = [[{'sha': sha}], dict(type='file', path='TODO.md', encoding='base64',
                           content=base64.b64encode(data).decode(), size=len(data))]
        self.assertEqual(progress.fetch(), (sample(), sha))
        get.assert_called_with('contents/TODO.md?ref=' + sha)

    @mock.patch('progress.github')
    def test_untrusted_ref(self, get):
        get.return_value = [{'sha': 'master&path=other'}]
        with self.assertRaises(ValueError):
            progress.fetch()
        get.assert_called_once()
