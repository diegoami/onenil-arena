"""Reproduce the two-sided marking comparisons from pre-kickoff panel readings."""
import csv
import json
from collections import Counter
import sys
from pathlib import Path
sys.dont_write_bytecode = True
root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from review import automatic, data, roles, symbols, load_side, name

pages = {x['frame']:x['lines'] for x in map(json.loads,(data/'pages.jsonl').read_text().splitlines())}
with (root/'panels.csv').open() as f:
    readings = list(csv.DictReader(f))
assert len(readings) == 43*3*20
trials = {'CF':('CF','ST'), 'ST':('ST','ST'), 'CC':('CF','CF')}
rows = []
different = Counter()
for h in sorted({x['week'] for x in readings}):
    screens = {s:pages[h+'-'+k] for s,k in [('Palace','team'),('opponent','opponent')]}
    b = screens['opponent']
    flags = [x[34:54].strip() for x in b[15:23]]
    for trial,front in trials.items():
        teams = {s:{int(x['slot']):x for x in readings if (x['week'],x['trial'],x['side'])==(h,trial,s)} for s in screens}
        marks = {}
        for s,other in [('Palace','opponent'), ('opponent','Palace')]:
            team,opp = teams[s],teams[other]
            initial = load_side(screens[s])
            if s=='Palace':
                assert (initial[10],initial[11])==(12,13)
                initial.update({10:roles.index(front[0]),11:roles.index(front[1])})
            assert {i:roles.index(x['role']) for i,x in team.items()}==initial
            predicted = automatic(initial,{i:roles.index(x['role']) for i,x in opp.items()}) if 'man to man' in screens[s][22] else {}
            marks[s] = {}
            for i,x in team.items():
                assert name(screens[s],i)==x['player']
                if i in predicted:
                    y = opp[predicted[i]]
                    assert (x['mark'],x['target_role'])==(y['player'][2:],symbols[roles.index(y['role'])]), (h,trial,x,y)
                    marks[s][i] = predicted[i]
                else:
                    assert x['mark'] in ('','zonal','Protect zone'), (h,trial,x)
                if s=='opponent' and trial=='CF':
                    for k,flag in zip(('positioning','tempo','passing','tackling'),flags):
                        if x[k].removesuffix('P').strip()!=flag:
                            different[k]+=1
        if trial=='CF':
            baseline = marks
        def changes(s):
            return sum(marks[s].get(i)!=baseline[s].get(i) for i in range(2,12))
        def names(s,indices):
            return ' / '.join(teams[s][i]['player'] for i in sorted(indices))
        def outlets(m):
            return {i for i,x in teams['Palace'].items() if roles.index(x['role'])>=5 and i not in m['opponent'].values()}
        rows.append(dict(week=h,opponent=b[0][22:37].strip(' -'),shape=b[1][45:53].strip(),
                        **dict(zip(('position','tempo','passing','aggression','defence','protection','offside','marking'),flags)),
                        front='+'.join(front),opponent_changes=changes('opponent'),palace_changes=changes('Palace'),
                        freed=names('Palace',outlets(marks)-outlets(baseline)),
                        newly_marked=names('Palace',outlets(baseline)-outlets(marks))))
assert len(rows)==129
with (root/'comparison.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
print('Individual instructions differing from the opposition team panel',different)
for pair in trials.values():
    group=[r for r in rows if r['front']=='+'.join(pair)]
    print(pair,Counter(r['opponent_changes'] for r in group),Counter(r['palace_changes'] for r in group),
          Counter(r['freed'] for r in group),Counter(r['newly_marked'] for r in group))
split = Counter((list(load_side(pages[r['week']+'-opponent']).values()).count(2),
                 bool(r['opponent_changes'])) for r in rows
                if r['front']=='ST+ST' and r['marking']=='man to man')
assert split=={(1,True):13,(2,False):10}
print('Opposing CB count and assignments changed',split)
