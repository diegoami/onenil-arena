"""Juventus decisions adapted from Palace using only displayed cards, opponent roles and prior selections."""

import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[2] / "crystal-palace" / "tactics/youth")
)
from profiles import jobs

roles = (
    "goalkeeper",
    "sweeper",
    "centre back",
    "left back",
    "right back",
    "defensive midfield",
    "central midfield",
    "left midfield",
    "right midfield",
    "forward midfield",
    "left winger",
    "right winger",
    "centre forward",
    "striker",
)
codes = "GSCbBDÇmMFwW¢$"
code = dict(zip(roles, codes))
job = dict(
    zip(
        codes,
        [
            "shot stopper",
            "free sweeper",
            "central marker",
            "wide marker",
            "wide marker",
            "screen",
            "supplier",
            "wide marker",
            "wide marker",
            "supplier",
            "wide outlet",
            "wide outlet",
            "aerial outlet",
            "runner",
        ],
    )
)
# The first pair is the action we need. Other bars settle comparisons separately.
skills = {k: v[1].split() for k, v in jobs.items()}
skills["aerial outlet"] = "jumping heading_accuracy heading_power space touch".split()
skills["runner"] = "space accuracy touch dribbling power".split()
skills["supplier"] = "short touch long space dribbling".split()
skills["free sweeper"] = "clearing blocking tackling jumping short long".split()
skills["wide outlet"] = "crossing dribbling space touch short".split()
skills["shot stopper"] = "stopping handling one_on_one kicking penalty_stopping".split()
tired = {
    "nearly dead",
    "exhausted",
    "can just walk",
    "can hardly run",
    "very tired",
    "can barely walk",
    "knackered",
    "done in",
    "can't play",
}
cover = {
    "G": "G",
    "S": "SCD",
    "C": "CDSbB",
    "b": "bmC",
    "B": "BMC",
    "D": "DÇC",
    "m": "mwÇb",
    "M": "MWÇB",
    "Ç": "ÇFD",
    "F": "FÇD",
    "¢": "¢$F",
    "$": "$¢F",
}


def profile(p, task):
    return {f: int(p[f]) for f in skills[task]}


def attributes(p, task):
    vals = list(profile(p, task).values())
    return (min(vals[:2]), *vals)


def jobs_for(p):
    for task, (positions, _) in jobs.items():
        if p["role"] in positions.split(","):
            yield task


def assess(p, squad, first):
    """Compare actions with a named deputy, never add unrelated attributes."""
    comparisons = []
    for task in jobs_for(p):
        rivals = sorted(
            (
                q
                for q in squad
                if q["name"] != p["name"]
                and q["deal"] not in ("listed", "on trial")
                and task in jobs_for(q)
            ),
            key=lambda q: attributes(q, task),
            reverse=True,
        )
        deputy = rivals[min(1, len(rivals) - 1)] if rivals else None
        now = profile(p, task)
        prior = profile(first, task)
        other = profile(deputy, task) if deputy else dict.fromkeys(now, 0)
        edges = [f for f in now if now[f] >= other[f] and now[f] > 0]
        gains = [f for f in now if now[f] > prior[f]]
        needs = skills[task][:2]
        gap = min(now, key=lambda f: now[f] - other[f])
        # A specialist must have a usable partner skill. For a younger player
        # allow evidence of progress in that skill or an edge in a supporting one.
        edge = any(f in edges for f in needs)
        complementary = all(f in edges for f in needs)
        improving = any(f in gains for f in needs)
        route = "review only"
        if all(now[f] > 0 for f in needs):
            if complementary:
                route = "matches deputy on both core actions"
            elif edge and (len(edges) > 1 or improving or p["age"] <= 16):
                route = "specialist with development opportunity"
            elif p["age"] <= 16 and improving and edges:
                route = "improving core action and supporting strength"
        peers = peer_check(p, task, now)
        if peers["frontier"] and route == "review only":
            route = "distinctive pair among same-age or younger trials"
        comparisons.append(
            dict(
                task=task,
                peers=peers,
                rivals=[q["name"] for q in rivals[:2]],
                deputy=deputy["name"] if deputy else None,
                benchmark=other,
                entry=prior,
                latest=now,
                edges=edges,
                gains=gains,
                limitation=gap if now[gap] < other[gap] else None,
                route=route,
            )
        )
    return dict(
        name=p["name"],
        age=p["age"],
        role=p["role"],
        foot=p["foot"],
        comparisons=comparisons,
        credible=any(c["route"] != "review only" for c in comparisons),
    )


def record(book, starters, played, squad):
    book["match"] += 1
    for p in squad:
        name = p["name"]
        h = book["history"].setdefault(name, {})
        h.update(
            streak=h.get("streak", 0) + 1 if name in starters else 0,
            starts=h.get("starts", 0) + int(name in starters),
            apps=h.get("apps", 0) + int(name in played),
            last=book["match"] if name in played else h.get("last", 0),
            energy=p["energy"],
            fitness=p["fitness"],
        )
        if name in played:
            book["due"].pop(name, None)


def select(pool, book, shape, friendly, reviews):
    """Assign one player per job, scheduling rest and a bounded development start."""
    fields = "GSCCmMÇF¢$" + ("D" if shape == "352" else "$")
    unused = [
        p
        for p in pool
        if p["availability"] == "ok"
        and (p["deal"] != "on trial" or (friendly and reviews[p["name"]]["credible"]))
    ]
    chosen, decisions = {}, []
    history = book["history"]
    due = book["due"]

    def h(p):
        return history.get(p["name"], {})

    def eligible(p, r):
        return code[p["role"]] in cover[r]

    def order(p, r):
        return (
            p["energy"] not in tired,
            p["deal"] != "listed",
            code[p["role"]] == r,
            p["deal"] != "on trial",
            attributes(p, job[r]),
            p["name"],
        )

    def best(options, r):
        return max(options, key=lambda p: order(p, r))

    # Preserve the three centre backs where a natural sweeper can start.
    changes = 0
    opportunity = False
    # Reserve one compatible berth for the most overdue player. Prefer a
    # natural post, then an adjacent job actually present in this formation.
    routes = {
        "F": "ÇD",
        "¢": "¢",
        "$": "$¢",
        "w": "m",
        "W": "M",
        "Ç": "ÇD",
        "m": "m",
        "M": "M",
        "G": "G",
        "C": "C",
        "S": "S",
        "D": "D",
        "b": "b",
        "B": "B",
    }
    scheduled = None
    for p in sorted(
        unused,
        key=lambda q: (
            due.get(q["name"], 9999),
            h(q).get("apps", 0),
            h(q).get("last", 0),
            q["age"],
        ),
    ):
        if p["energy"] in tired or p["deal"] == "listed":
            continue
        if p["name"] not in due or (
            not friendly and due[p["name"]] > book["match"] + 1
        ):
            continue
        natural = code[p["role"]]
        berth = next(
            (x for x in routes[natural] if x in fields and eligible(p, x)), None
        )
        if berth and (berth not in "SC" or p["deal"] != "on trial"):
            scheduled = (p, berth)
            break
    for r in fields:
        options = [p for p in unused if eligible(p, r)]
        if (
            scheduled
            and scheduled[1] != r
            and scheduled[0] in options
            and len(options) > 1
        ):
            options.remove(scheduled[0])
        if not options:
            options = [
                p for p in unused if code[p["role"]] != "G" and p["deal"] != "on trial"
            ] or unused[:]
        if r == "S":
            natural = [
                p
                for p in options
                if p["role"] == "sweeper" and p["deal"] == "contracted"
            ]
            central = [p for p in options if p["role"] == "centre back"]
            options = natural or (central if len(central) >= 3 else options)
        if r == "C" and any(
            code[p["role"]] == "C" and p["deal"] != "on trial" for p in options
        ):
            options = [
                p for p in options if code[p["role"]] == "C" and p["deal"] != "on trial"
            ]
        starter = best(options, r)
        reason = "best available fit for job"
        if r == "S" and not natural and len(central) >= 3:
            starter = min(
                central,
                key=lambda p: (
                    p["energy"] in tired,
                    int(p["marking"]),
                    -int(p["clearing"]),
                ),
            )
            reason = "preserve stronger central markers"
        alternatives = [
            p
            for p in options
            if p != starter
            and p["energy"] not in tired
            and p["deal"] != "listed"
            and code[p["role"]] == r
            and (r not in "SC" or p["deal"] != "on trial")
        ]
        if scheduled and scheduled[1] == r and scheduled[0] in options:
            starter = scheduled[0]
            opportunity = True
            reason = "scheduled development or signing debut"
            changes += 1
        elif r != "S" and changes < (5 if friendly else 2):
            candidates = [
                p
                for p in alternatives
                if (
                    p["name"] in due
                    and (friendly or due[p["name"]] <= book["match"] + 1)
                )
                or (friendly and p["deal"] == "on trial")
            ]
            if candidates and not opportunity:
                starter = min(
                    candidates,
                    key=lambda p: (
                        due.get(p["name"], book["match"] + 1),
                        h(p).get("apps", 0),
                        p["age"],
                    ),
                )
                reason = "scheduled development or signing debut"
                opportunity = True
                changes += 1
            elif alternatives and h(starter).get("streak", 0) >= (1 if friendly else 4):
                fresh = [p for p in alternatives if not h(p).get("streak", 0)]
                if fresh and (r != "C" or len(options) > fields.count("C")):
                    starter = best(fresh, r)
                    reason = "rest consecutive starter"
                    changes += 1
        chosen[starter["name"]] = r
        decisions.append(
            dict(
                role=r,
                chosen=starter["name"],
                reason=reason,
                options=[
                    dict(
                        name=p["name"],
                        energy=p["energy"],
                        fitness=p["fitness"],
                        past=h(p).copy(),
                        skills=profile(p, job[r]),
                    )
                    for p in options
                ],
            )
        )
        unused.remove(starter)
    bench = []
    for r in ["C", "G", "¢"]:
        options = [p for p in unused if eligible(p, r) and p["deal"] != "on trial"]
        if not options:
            options = [p for p in unused if (code[p["role"]] == "G") == (r == "G")]
        if r == "¢":
            pick = min(
                options,
                key=lambda p: (
                    p["energy"] in tired,
                    due.get(p["name"], 9999),
                    h(p).get("last", 0),
                    -int(p["accuracy"]),
                ),
            )
        else:
            pick = best(options, r)
        bench.append(pick["name"])
        unused.remove(pick)
    return chosen, bench, decisions


def previous_trials():
    import csv

    folder = Path(__file__).resolve().parents[2] / "crystal-palace" / "season6/data"
    with (folder / "players.csv").open() as f:
        last = {
            (p["week"], p["name"]): p
            for p in csv.DictReader(f)
            if p["stage"] == "pre" and p["deal"] == "on trial"
        }
    with (folder / "trials.csv").open() as f:
        return [last[t["decision"], t["name"]] for t in csv.DictReader(f)]


cohort = previous_trials()


def peer_check(p, task, now):
    """Can any equally young or younger former trialist match both core actions
    and beat at least one? Retain the identity of that comparison for review."""
    peers = [
        q
        for q in cohort
        if int(q["age"]) <= int(p["age"])
        and task in jobs_for(q)
        and q["name"] != p["name"]
    ]
    a, b = skills[task][:2]
    ahead = [
        q["name"]
        for q in peers
        if int(q[a]) >= now[a]
        and int(q[b]) >= now[b]
        and (int(q[a]) > now[a] or int(q[b]) > now[b])
    ]
    return dict(
        compared=len(peers),
        better_on_pair=ahead,
        frontier=bool(peers and not ahead and now[a] and now[b]),
    )
