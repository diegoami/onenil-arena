"""Public checks. Run from any directory after extracting the season evidence."""
from pathlib import Path
import csv, json
from PIL import Image

root = Path(__file__).resolve().parents[1]
def rows(name):
    with (root / 'data' / (name + '.csv')).open(encoding='utf-8') as stream:
        return list(csv.DictReader(stream))

cash = rows('cash')
fixtures = rows('fixtures')
assert len(cash) == len(fixtures) == 58
points = goals = conceded = 0
balance = 273447
for n, (r, f) in enumerate(zip(cash, fixtures), 1):
    assert int(r['week']) == int(f['week']) == n
    assert int(r['opening']) == balance
    balance += int(r['income']) - int(r['expenses'])
    assert int(f['funds']) == int(r['closing']) == balance
    if f['competition'].startswith('League match'):
        x, y = map(int, f['result'].split('–'))
        goals += x
        conceded += y
        points += 2 if x > y else int(x == y)
    if n < 58:
        assert int(f['points']) == points
assert (points, goals, conceded, balance) == (45, 48, 18, 481352)
assert len(rows('ready')) == 31 and len(rows('trials')) == 227
for key, goal, observed in [('assignments','goal','first_live'),('repairs','goal','next_view'),('switches','after','next_view')]:
    entries = rows(key)
    known = [r for r in entries if r[observed] != 'unknown']
    print(key, len(entries), 'observed', len(known), 'matched', sum(r[observed] == r[goal] for r in known))
screens = set()
with (root/'data/pages.jsonl').open(encoding='utf-8') as stream:
    for row in map(json.loads, stream):
        assert row['frame'] not in screens
        screens.add(row['frame'])
        with Image.open(root/'shots'/(row['frame']+'.png')) as im:
            assert im.size == (720,400)
            im.verify()
assert len(screens) == len(list((root/'shots').glob('*.png'))) == 3011
print('Verified all weeks and screens')
