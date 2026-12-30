"""Recompute the automatic marking forecast from public kickoff screens. Python 3."""
import csv, json
from pathlib import Path
from collections import Counter
here = Path(__file__).resolve().parent
data = here.parent/'season4/data'
symbols = 'GSCbBDÇmMFwW¢$'
roles = 'GK SW CB LB RB DM CM LM RM FM LW RW CF ST'.split()
# Marker preferences by target role, in four passes. See README for the table source.
prefs = [(), (9,13,12,11), (12,13,9,10), (11,8,13,9), (10,7,13,9),
         (6,9,7,8), (5,6,8,7), (4,8,11,5), (3,7,10,5), (2,5,4,3),
         (4,2,5,8), (3,2,5,7), (2,3,4,5), (2,4,3,5)]
def automatic(own, opp):
    pairs = {}
    for band in ((12,13),(9,10,11),(5,6,7,8),(1,),(2,3,4)):
        for rank in range(4):
            for j in range(11,1,-1):
                if opp[j] not in band or j in pairs.values():
                    continue
                for i in range(2,12):
                    if i not in pairs and own[i] == prefs[opp[j]][rank]:
                        pairs[i] = j
                        break
    return pairs

def load_side(lines):
    assert lines[1][73]=='G'
    return {i:symbols.index(lines[i][73]) for i in range(2,12)}

def name(lines,i):
    return lines[i][59:72].strip()

def review():
    pages = {p['frame']:p['lines'] for p in map(json.loads,(data/'pages.jsonl').read_text().splitlines())}
    rows = []
    with (here/'readings.csv').open() as panel:
        observed = {(row['week'],int(row['slot'])): row for row in csv.DictReader(panel)}
    assert len(observed)==430
    with (data/'fixtures.csv').open() as f:
        for fix in csv.DictReader(f):
            if not fix['opponent']:
                continue
            h = fix['week'].zfill(2)
            a,b = (pages[h+'-'+side] for side in ('team','opponent'))
            own,opp = map(load_side,(a,b))
            pairs = automatic(own,opp)
            for i in range(2,12):
                reading = observed[h,i]
                assert reading['marker']==name(a,i)
                target = name(b,pairs[i])[2:] if i in pairs else ''
                assert reading['display']==target or (not target and reading['display']=='Protect zone'), (h,i)
            if h=='05':
                assert pairs=={3:11,4:10,5:8,6:9,7:7,8:6,9:4,10:3,11:2}
            wanted = [j for j in opp if opp[j]>=3]
            free = [j for j in wanted if j not in pairs.values()]
            spare = sum(2<=v<=11 for v in own.values())
            rows.append(dict(week=h,opponent=fix['opponent'],mode='watch' if h=='01' else 'board',
                marking=a[22][34:54].strip(),defence=a[19][34:54].strip(),
                their_protection=b[20][34:54].strip(),their_offside=b[21][34:54].strip(),
                targets=len(wanted),available=spare,shortfall=max(0,len(wanted)-spare),
                unpaired=len(free),unpaired_names=' / '.join(name(b,j) for j in free),
                forwards_used=sum(own[i]>=12 for i in pairs),
                forecast=' / '.join(f'{name(a,i)} ({roles[own[i]]}) → {name(b,j)} ({roles[opp[j]]})' for i,j in sorted(pairs.items()))))
    with (here/'coverage.csv').open('w',newline='') as f:
        w=csv.DictWriter(f, fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for k in ('marking','their_protection','their_offside','shortfall','unpaired','forwards_used'):
        print(k,Counter(r[k] for r in rows))
    print(Counter((r['their_offside'],r['defence']) for r in rows))
    print(Counter((r['marking'],bool(r['unpaired']),bool(r['forwards_used'])) for r in rows))
if __name__=='__main__':
    review()
