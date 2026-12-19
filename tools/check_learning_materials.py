"""Offline checks for lessons, supplementary videos, datasets and rendered plots."""
import json
import re
from xml.etree import ElementTree
from check_course import modules

pages = charts = sources = 0
for mod in modules:
    code = mod.name[:3]
    records = json.loads((mod / 'references/software-videos.json').read_text())
    assert records['module'] == code
    reviewed = {row['url'] for row in records['videos']
                if row.get('status', '').startswith('publisher_') and row.get('reviewed_on')}
    assert len(reviewed) >= 2, code
    main = (mod / 'lessons/README.md').read_text()
    assert len(set(re.findall(r'https://online.stat.psu.edu/stat\d+/Lesson\d+', main))) >= 3, code
    assert all(url in main for url in reviewed), code
    for guide in [*mod.glob('spss/*.md'), *mod.glob('prism/*.md')]:
        assert '[نیاز به تأیید با نرم‌افزار]' in guide.read_text(), guide
    assert (mod / 'exercises/figure.md').is_file(), code
    assert (mod / 'solutions/figure.md').is_file(), code
    inventory = (mod / 'data/SOURCES.md').read_text()
    for data in mod.glob('data/*.csv'):
        assert any(data.name in line and ('ساختگی' in line or 'واقعی با منبع' in line)
                   for line in inventory.splitlines()), data
        sources += 1
    for page in mod.glob('lessons/*.md'):
        text = page.read_text()
        assert re.search(r'شکل [۰-۹]+', text) and re.search(r'!\[[^\]]+\]\(\.\./figures/[^)]+\.png\)', text), page
        pages += 1
    for script in mod.glob('figures/*.py'):
        prefix = 'paired-' if script.stem == 'paired' else script.stem
        files = list(script.parent.glob(prefix+'*.png'))
        assert files and script.name in (mod/'RUNS.md').read_text(), script
        for png in files:
            assert png.read_bytes().startswith(b'\x89PNG\r\n\x1a\n'), png
            assert ElementTree.parse(png.with_suffix('.svg')).getroot().tag.endswith('svg')
            charts += 1
print(len(modules), 'modules,', pages, 'lesson pages,', charts, 'PNG/SVG pairs,', sources, 'CSV files')
