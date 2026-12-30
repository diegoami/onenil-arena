"""Audit competitive rotation from the recorded kickoff panels and game counts."""
from collections import Counter, defaultdict
from pathlib import Path
import csv, json

here = Path(__file__).resolve().parent
data = here.parents[1] / 'season6/data'


def read(name):
    with (data/name).open() as f:
        return list(csv.DictReader(f))


def write(name, rows):
    with (here/name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


cards = defaultdict(dict)
for p in read('players.csv'):
    cards[int(p['week']),p['stage']][p['name']] = p
opening = {m['week']: {p['name'] for p in m['after']}
           for m in map(json.loads,(data/'marks.jsonl').read_text().splitlines())
           if m['stage']=='open'}
starts, subs, available, streak, longest = [Counter() for _ in range(5)]
locations = defaultdict(Counter)
previous = set()
matches = []
for f in read('fixtures.csv'):
    if f['competition'].startswith(('Friendly','No match')):
        continue
    week = int(f['week'])
    before, after = cards[week,'pre'], cards[week,'post']
    xi = opening[week]
    assert len(xi)==11 and xi=={k for k,p in before.items() if int(p['slot'])<=11},week
    pool = {k for k,p in before.items() if p['availability']=='ok' and p['deal'] not in ('listed','on trial')}
    played = {k for k in before.keys() & after.keys() if int(after[k]['games'])>int(before[k]['games'])}
    assert xi <= played and played <= pool, (week,xi-played,played-pool)
    assert all(k in after for k in before if int(before[k]['slot'])<=14)
    starts.update(xi)
    available.update(pool)
    for k in pool:
        slot = int(before[k]['slot'])
        locations[k]['xi' if slot<=11 else 'bench' if slot<=14 else 'other_a' if slot<=20 else 'b'] += 1
    subs.update(played-xi)
    for k in xi:
        streak[k] = streak[k]+1 if k in previous else 1
        longest[k] = max(longest[k],streak[k])
    def names(group):
        return ' | '.join(sorted(group))
    matches.append(dict(week=week,competition=f['competition'],opponent=f['opponent'],
                        pool=len(pool),changes=len(xi-previous) if previous else '',
                        out_eligible=names((previous-xi)&pool),out_other=names(previous-xi-pool),
                        starters=names(xi),entered=names(played-xi)))
    previous = xi

write('matches.csv',matches)
write('players.csv',[dict(name=k,eligible=available[k],starts=starts[k],sub_appearances=subs[k],
                          bench=locations[k]['bench'],other_a=locations[k]['other_a'],
                          b=locations[k]['b'],longest_run=longest[k]) for k in sorted(available,key=lambda k:(-starts[k],k))])
assert sum(starts.values())==11*len(matches)
assert all(locations[k]['xi']==starts[k] and subs[k]<=locations[k]['bench'] for k in available)
print(len(matches),Counter(m['changes'] for m in matches),Counter(m['pool'] for m in matches))
print(sum(subs.values()),len(starts),len(starts+subs),sum(v for k,v in starts.most_common(11)))
for col in ['out_eligible','out_other','entered']:
    print(col,Counter(len(m[col].split(' | ')) if m[col] else 0 for m in matches))
