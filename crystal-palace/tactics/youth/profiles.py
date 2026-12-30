"""Show individual attributes and same-week competition. No composite score."""
from review import rows
from pathlib import Path
import csv

jobs = {
    'shot stopper': ('goalkeeper', 'stopping one_on_one handling kicking penalty_stopping'),
    'free sweeper': ('sweeper,centre back', 'blocking clearing tackling jumping short long'),
    'central marker': ('centre back,sweeper,defensive midfield', 'marking tackling blocking jumping clearing'),
    'wide marker': ('left back,right back,left midfield,right midfield', 'marking tackling blocking crossing short'),
    'screen': ('defensive midfield,central midfield', 'marking tackling blocking short long'),
    'supplier': ('central midfield,forward midfield,defensive midfield', 'touch short long space dribbling'),
    'wide outlet': ('left winger,right winger,left midfield,right midfield,left back,right back', 'crossing dribbling space touch short'),
    'aerial outlet': ('centre forward,striker', 'space touch jumping heading_power heading_accuracy'),
    'runner': ('centre forward,striker,forward midfield,left winger,right winger', 'space touch dribbling power accuracy'),
}


def compare(trial, cards):
    first = cards[trial['entry']][trial['name']]
    week = cards[trial['decision']]
    player = week[trial['name']]
    for job, (positions, fields) in jobs.items():
        roles = positions.split(',')
        if player['role'] not in roles:
            continue
        def profile(p):
            return ' / '.join(str(p[k]) for k in fields.split())
        peers = [p for p in week.values() if p['role'] in roles and p['deal'] != 'on trial']
        for peer in peers or [None]:
            yield [trial['decision'], player['name'], player['age'], player['role'], player['foot'],
                   job, fields.replace(' ', ' / '), profile(first), profile(player),
                   *([peer[k] for k in ('name','age','role','foot','availability','deal')] +
                     [profile(peer)] if peer else [''] * 7)]


if __name__ == '__main__':
    cards = {}
    for p in rows('players.csv'):
        if p['stage'] == 'pre':
            week = cards.setdefault(p['week'], {})
            assert p['name'] not in week
            week[p['name']] = p
    with Path(__file__).with_name('profiles.csv').open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow('week name age role foot job attributes entry latest rival rival_age rival_role rival_foot available deal rival_profile'.split())
        for trial in rows('trials.csv'):
            comparisons = list(compare(trial, cards))
            assert comparisons, trial
            out.writerows(comparisons)
