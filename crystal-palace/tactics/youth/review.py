"""Recheck the original four role bars on the last recorded pre-decision card."""
import csv
from pathlib import Path

data = Path(__file__).resolve().parents[2] / 'season6/data'


def rows(name):
    with (data / name).open() as f:
        return list(csv.DictReader(f))


def score(card):
    role = card['role']
    fields = {
        'goalkeeper': 'stopping one_on_one handling penalty_stopping',
        'sweeper': 'tackling blocking clearing long',
        'centre back': 'tackling blocking marking jumping',
        'defensive midfield': 'tackling marking short long',
        'central midfield': 'short long dribbling touch',
        'forward midfield': 'short dribbling touch accuracy',
        'centre forward': 'space accuracy heading_power heading_accuracy',
        'striker': 'dribbling space power accuracy',
    }.get(role, 'tackling marking crossing dribbling' if 'back' in role
          else 'short crossing dribbling touch')
    return sum(int(card[k]) for k in fields.split())


def review():
    cards = {(p['week'], p['name']): p for p in rows('players.csv')
             if p['stage'] == 'pre' and p['deal'] == 'on trial'}
    for trial in rows('trials.csv'):
        name = trial['name']
        first = cards[trial['entry'], name]
        last = cards[trial['decision'], name]
        assert score(first) == int(trial['entry_cells']), name
        threshold = 39 - 3 * (17 - int(trial['age']))
        if int(trial['entry']) >= 23 and trial['role'] in ('centre forward', 'goalkeeper', 'left back'):
            threshold -= 2
        yield dict(name=name, role=trial['role'], age=trial['age'], week=trial['decision'],
                   entry=score(first), latest=score(last), old_cutoff=threshold,
                   shortfall=threshold-score(last), outcome=trial['outcome'])


if __name__ == '__main__':
    records = sorted(review(), key=lambda p: p['shortfall'])
    with Path(__file__).with_name('review.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=records[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)
