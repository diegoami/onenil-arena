"""Public-data regression checks. No executable, save files or network required."""

import csv
from collections import defaultdict
import json
from pathlib import Path
import unittest

from decisions import assess, record, select
import run

here = Path(__file__).resolve().parents[1]


def read(case, kind):
    return [
        json.loads(row)
        for row in (here / "verification" / case / (kind + ".jsonl"))
        .read_text()
        .splitlines()
    ]


def cards():
    with (here.parent / "season6/data/ready.csv").open() as f:
        return [dict(p, age=int(p["age"])) for p in csv.DictReader(f)]


class Decisions(unittest.TestCase):
    def test_trial_reassessment(self):
        data = here.parent / "season6/data"
        weeks = defaultdict(dict)
        with (data / "players.csv").open() as f:
            for p in csv.DictReader(f):
                if p["stage"] == "pre":
                    weeks[p["week"]][p["name"]] = dict(p, age=int(p["age"]))
        names = []
        with (data / "trials.csv").open() as f:
            trials = list(csv.DictReader(f))
        self.assertEqual(len(trials), 207)
        for t in trials:
            week = weeks[t["decision"]]
            who = t["name"]
            entry = weeks[t["entry"]][who]
            r = assess(week[who], week.values(), entry)
            if r["credible"]:
                names.append(who)
            if who == "J Saddler":
                self.assertIn("heading_power", r["comparisons"][0]["gains"])
        self.assertEqual(len(names), 19)
        self.assertTrue(
            {"J Saddler", "R Harrington", "M Donovan", "R Mills"} <= set(names)
        )

    def test_competitive_rest_and_debut(self):
        squad = cards()
        book = dict(match=0, history={}, due={})
        original, bench, _ = select(squad, book, "541", False, {})
        for i in range(4):
            record(book, original, original, squad)
        new, _, decisions = select(squad, book, "541", False, {})
        self.assertNotEqual(set(original), set(new))
        self.assertTrue(
            any(r["reason"] == "rest consecutive starter" for r in decisions)
        )
        recruit = next(p for p in squad if p["name"] == "P O'Driscoll")
        recruit["energy"] = "fit"
        book["due"][recruit["name"]] = 5
        xi, _, _ = select(squad, book, "541", False, {})
        self.assertIn(recruit["name"], xi)
        record(book, xi, xi, squad)
        self.assertFalse(book["due"])

    def test_emergencies(self):
        run.old = (0, 2)
        run.z = [" " * 73 + "G", " " * 73 + "G", " " * 73 + "S"]
        run.slots = lambda: ["GK", "injured"]
        run.pending = None
        run.plans = []
        active = {"GK": "G", "CB": "C"}
        reserve = {"sub": "S"}
        for event, subs in [("dismissal", 2), ("injury", 0)]:
            self.assertEqual(
                run.decide_change(active, reserve, {"injured": event}, 10, subs),
                ("reposition", "CB"),
            )
        self.assertEqual(
            run.decide_change(active, reserve, {"injured": "injury"}, 10, 1),
            ("replace injured player", "sub"),
        )


class Evidence(unittest.TestCase):
    def test_verified(self):
        for case in ("friendly", "expiry", "injury", "dismissal", "derry"):
            checks = read(case, "verified")
            self.assertTrue(checks)
            for q in checks:
                if q["phase"] == "kickoff":
                    self.assertEqual(len(set(q["xi"])), 11)
                    continue
                self.assertEqual(q["settings"][-1], "man to man")
                self.assertFalse(q["unconfirmed"])
                (name,) = q["free"]
                player = next(row for row in q["cards"] if row[0] == name)
                self.assertIn(player[1], ("", "Protect zone"))
                self.assertIn("stay back", player[3])
        self.assertEqual(read("derry", "intake")[0]["size"], 40)
        self.assertEqual(read("derry", "verified")[0]["gaps"], [])
        self.assertEqual(len(read("friendly", "appearances")[0]["entries"]), 3)
        self.assertEqual(read("expiry", "appearances")[0]["evidence"], "games counter")
        self.assertEqual(len(read("expiry", "expiry")), 9)
        self.assertTrue(read("expiry", "contract"))
        for p in read("expiry", "contract"):
            self.assertIn(
                p["name"],
                {
                    q["review"]["name"]
                    for q in read("expiry", "expiry")
                    if q["reason"] == "offer"
                },
            )
        self.assertFalse((here / "verification/derry/appearances.jsonl").exists())
