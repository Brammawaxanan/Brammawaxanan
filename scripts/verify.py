"""Validate local README references and the standalone assets used on GitHub."""
import json
import re
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
readme = (ROOT/'README.md').read_text()
links = re.findall(r'(?:src|srcset)="([^"]+)"|\]\(([^)]+)\)', readme)
for src, href in links:
    target = src or href
    if target.startswith('#'):
        headings = re.findall(r'^## (.+)$',readme,re.M)
        anchors = re.findall(r'<a name="([^"]+)"', readme)
        assert target[1:] in anchors + [h.lower().replace(' ','-') for h in headings], target
    elif ':' not in target:
        assert (ROOT/target).is_file(),target
for path in ROOT.glob('assets/**/*.svg'):
    root = ET.parse(path).getroot()
    ids = {el.get('id') for el in root.iter() if el.get('id')}
    assert root.get('viewBox') and root.find('{*}title') is not None,path
    for el in root.iter():
        assert el.tag.split('}')[-1] not in {'script','foreignObject','image'},path
        for value in el.attrib.values():
            for ref in re.findall(r'url\(#([^)]+)\)',value):
                assert ref in ids,(path,ref)
s = json.loads((ROOT/'data/activity.json').read_text())
assert len(s['daily_contributions']) == 84
assert (date.fromisoformat(s['through'])-date.fromisoformat(s['since'])).days == 83
for variant in ['hero','hero-mobile']:
    hero = (ROOT/f'assets/profile/{variant}.svg').read_text()
    assert s['through'] in hero and 'prefers-reduced-motion' in hero
print(f"Verified {len(links)} README references, all SVGs and the 84-day snapshot.")
