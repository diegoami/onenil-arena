"""Generate the season journal from on-screen observations and save panels."""

from ledger import *
from collections import Counter
import os

out = live / "season7"


def join(xs):
    return ", ".join(map(str, xs)) or "—"


def table(head, rows):
    return (
        "| "
        + " | ".join(head)
        + " |\n| "
        + " | ".join(["---"] * len(head))
        + " |\n"
        + "".join(
            "| "
            + " | ".join(str(x).replace("|", "/").replace("\n", " ") for x in row)
            + " |\n"
            for row in rows
        )
    )


def links(h):
    return " · ".join(
        f"[{frame[3:]}](shots/{frame}.png)"
        for frame in pages
        if frame.startswith(h + "-")
    )


def img(h, tag):
    name = h + "-" + tag
    return f"![Week {h} {tag}](shots/{name}.png)" if name in pages else ""


def save(file, sections):
    (out / file).write_text("\n\n".join(x for x in sections if x).strip() + "\n")


def ledger(label):
    return ("−" if int(label) < 0 else "") + f"£{abs(int(label)):,}"


def role(x):
    return dict(
        zip("GSCbBDÇmMFwW¢$", "GK SW CB LB RB DM CM LM RM FM LW RW CF ST".split())
    ).get(x, x)


def details(row):
    return " / ".join(str(k) for k in row)


names = "scouting selection switches verified actions notes changes review marks appearances stats expiry offer contract reserve events intake market scout roles".split()
logs = {k: group(k) for k in names}
weeksumm = []
past = set()
starts = Counter()
apps = Counter()
benches = Counter()
unused = Counter()
streak = Counter()
longest = Counter()
friend = Counter()
trialrows = []
assignment = []
timeline = []
reviewrows = []
notesfile = src / "observations.json"
observations = json.loads(notesfile.read_text()) if notesfile.exists() else {}
for f, c in zip(F, C):
    n = f["week"]
    h = f"{n:02}"
    d = {k: v[n] for k, v in logs.items()}
    opponent = f["opponent"]
    comp = f["competition"]
    items = [
        " · ".join(
            ([f"[← {n - 1:02}]({n - 1:02}.md)"] if n > 1 else [])
            + ["[Season](README.md)", "[Squad](club.md)", "[Match review](tactics.md)"]
            + ([f"[{n + 1:02} →]({n + 1:02}.md)"] if n < len(F) else [])
        ),
        f"# Week {h} · "
        + (
            f"{opponent} ({f['venue']}) · {f['result']}"
            if opponent
            else "Club business"
        ),
        f"{comp} · "
        + (f"Half-time {f['half']} · {f['shape']} · " if opponent else "")
        + f"Closing balance {ledger(f['funds'])}",
        observations.get(str(n), ""),
    ]
    if opponent:
        app = d["appearances"][-1]
        stat = d["stats"][-1]
        team = d["selection"][-1]
        marks = d["marks"][-1]
        sc = d["scouting"][-1]
        xi = app["starts"]
        present = app["appeared"]
        opening = pages[h + "-openXI"]
        opp = pages[h + "-opponent"]
        livechecks = [v for v in d["verified"] if v["phase"] != "kickoff"]
        changes = ""
        if comp.startswith("Friendly"):
            friend.update(present)
        else:
            starters = set(xi)
            if past:
                changes = len(starters - past)
            starts.update(xi)
            apps.update(present)
            benches.update(team["bench"])
            for k in xi:
                streak[k] = streak[k] + 1 if k in past else 1
                longest[k] = max(longest[k], streak[k])
            past = starters
            unused.update(
                p["name"]
                for p in squads[n]
                if p["age"] < 18 and p["slot"] <= 20 and p["name"] not in present
            )
        shots_for, shots_against = stat["shots"]
        attempts = details(stat["shots"])
        on = details(stat["onTarget"])
        summaries = dict(
            week=n,
            competition=comp,
            opponent=opponent,
            shape=f["shape"],
            score=f["result"],
            shots=shots_for,
            against=shots_against,
            on_target=stat["onTarget"][0],
            opponent_on_target=stat["onTarget"][1],
            changes=changes,
            entered=join(app["entries"]),
            checks=len(livechecks),
            gaps_at_start=len(marks["gaps"]),
        )
        weeksumm.append(summaries)
        items.extend(
            [
                img(h, "Result"),
                table(
                    [
                        "Juventus first",
                        "Shots",
                        "On target",
                        "Corners",
                        "Saves",
                        "Reds",
                    ],
                    [
                        [
                            "Final totals",
                            attempts,
                            on,
                            details(stat["corners"]),
                            details(stat["saves"]),
                            details(stat["red"]),
                        ]
                    ],
                ),
                "The game adds shootout kicks to its final display. See the [score before penalties](shots/"
                + h
                + "-shootout.png)."
                if "pens" in f["result"]
                else "",
                "### Before kickoff",
                f"Scouted threats included {join(sc['threats'])}. "
                + (
                    f"The weaker full-back by the scout comparison was {sc['weak']}."
                    if sc["weak"]
                    else "No full-back comparison available."
                ),
                table(
                    [
                        "Side",
                        "Movement",
                        "Possession",
                        "Passing",
                        "Aggression",
                        "Pressure",
                        "Protection",
                        "Line",
                        "Marking",
                    ],
                    [
                        [opponent] + d["switches"][-1]["them"],
                        ["Juventus"] + d["switches"][-1]["ours"],
                    ],
                ),
                img(h, "opponent"),
                img(h, "openXI"),
            ]
        )
        rows = []
        for i, k in enumerate(xi, 1):
            postname = role(opening[i][73])
            card = marks["after"][i - 1]
            assert card["name"] == k
            mark = card["mark"].strip()
            desc = next((x for x in team["slots"] if x["chosen"] == k), {})
            target = next(
                (
                    x
                    for x in opp[1:12]
                    if mark[:13].strip() == x[61:72].strip() and mark.strip()
                ),
                None,
            )
            label = (
                (target[59:72].strip() + " (" + role(target[73]) + ")")
                if target
                else mark or "Free"
            )
            rows.append([postname, k, card["condition"], label, desc.get("reason", "")])
            assignment.append(
                dict(
                    week=n,
                    role=postname,
                    name=k,
                    mark=label,
                    personal=card["personal"],
                    instructions=details(card["settings"]),
                )
            )
        items.extend(
            [
                table(["Post", "Player", "Energy", "Assignment", "Selection"], rows),
                f"Bench · {join(team['bench'])}. Planned options · {join(a + ' for ' + b for b, a in team['planned'])}.",
                "### During play",
            ]
        )
        trace = []
        for v in livechecks:
            trace.append(
                [
                    v["left"],
                    " ".join(v["phase"].split()),
                    join(v["absent"]),
                    details(v["settings"][:3]),
                    details(v["settings"][4:]),
                ]
            )
            timeline.append(
                dict(
                    week=n,
                    clock=v["left"],
                    reason=v["phase"],
                    free=join(v["free"]),
                    absent=join(v["absent"]),
                    gaps=join(v["gaps"]),
                    edited=len(v["changes"]),
                    unconfirmed=len(v["unconfirmed"]),
                    tactics=details(v["settings"]),
                )
            )
        items.append(
            table(
                [
                    "Clock left",
                    "Review",
                    "Unavailable",
                    "Movement and distribution",
                    "Defensive settings",
                ],
                trace,
            )
        )
        if d["changes"]:
            items.append(
                table(
                    ["Clock left", "Off", "On", "Outcome"],
                    [
                        [q["left"], q["out"], q["incoming"], q["status"]]
                        for q in d["changes"]
                    ],
                )
            )
        items.append(
            f"Confirmed entrants · {join(app['entries'])}. Evidence from {app['evidence']}."
        )
        events = [
            q
            for q in d["events"]
            if "GOAL ****" in q["text"]
            or "BOOKED" in q["text"]
            or "INJURED" in q["text"]
            or "SENT OFF" in q["text"]
        ]
        if events:
            items.append(
                table(
                    ["Clock remaining", "Sampled commentary"],
                    [[q["left"], q["text"]] for q in events],
                )
            )
        items.extend([img(h, stat["frame"][3:])])
    items.append("### Club decisions")
    for q in d["notes"]:
        if q["action"]:
            items.append("**" + q["action"] + "**<br>\n" + q["reason"])
    if d["market"]:
        m = d["market"][-1]
        items.append(
            f"Reviewed {len(m['domestic'])} domestic and {len(m['foreign'])} foreign listings. Scout return counts · {join(len(s['results']) for s in d['scout'])}."
        )
    if d["reserve"]:
        items.append(
            "Moved to B · " + join(q.get("moved", "blocked") for q in d["reserve"])
        )
    if d["intake"]:
        items.append("Requested trials · " + join(d["intake"][0]["requested"]))
    if d["review"]:
        q = d["review"][-1]
        items.append(
            "**Four-match review**<br>\nWaiting beyond target · "
            + join(q["overdue"])
            + "<br>\nConsecutive starts · "
            + join(k + " × " + str(v) for k, v in q["streaks"].items())
        )
    if d["expiry"]:
        ts = []
        for v in d["expiry"]:
            r = v["review"]
            k = r["name"]
            candidates = r["comparisons"]
            job = next(
                (x for x in candidates if x["route"] != "review only"), candidates[0]
            )
            deal = next(
                (a for a in d["contract"] if a["name"] == k and a["accepted"]), None
            )
            result = (
                "Signed " + ledger(deal["wage"])
                if deal
                else ("Unsuccessful" if v["reason"] == "offer" else v["reason"])
            )
            trialrows.append(
                dict(
                    week=n,
                    name=k,
                    role=r["role"],
                    age=r["age"],
                    job=job["task"],
                    comparison=job["deputy"],
                    profile=join(f"{a} {b}" for a, b in job["latest"].items()),
                    improved=join(job["gains"]),
                    reason=job["route"],
                    outcome=result,
                )
            )
            ts.append(
                [
                    k,
                    r["age"],
                    job["task"],
                    job["deputy"],
                    job["limitation"] or "—",
                    result,
                ]
            )
        items.append(
            table(
                [
                    "Expiry",
                    "Age",
                    "Job",
                    "Compared with",
                    "Largest deficit",
                    "Decision",
                ],
                ts,
            )
        )
    pre = squads[n]
    after = post[n]
    items.append(
        table(
            ["Squad", "A", "B", "Trials", "Total"],
            [
                [
                    label,
                    sum(p["slot"] <= 20 for p in sq),
                    sum(p["slot"] > 20 for p in sq),
                    sum(p["deal"] == "on trial" for p in sq),
                    len(sq),
                ]
                for label, sq in [("Before", pre), ("After", after)]
            ],
        )
    )
    items.append(
        table(
            ["Opening", "Income", "Costs", "Closing", "Unexplained"],
            [
                [
                    ledger(c[k])
                    for k in ["opening", "income", "expenses", "closing", "unexplained"]
                ]
            ],
        )
    )
    items.extend([img(h, "Statement"), "### Screens in observation order", links(h)])
    save(f["report"], items)
export("matches", weeksumm)
export("trials", trialrows)
export("assignments", assignment)
export("reviews", timeline)
use = [
    dict(
        name=k,
        starts=starts[k],
        sub_entries=apps[k] - starts[k],
        appearances=apps[k],
        bench=benches[k],
        longest_run=longest[k],
        friendly_appearances=friend[k],
        unused_u18_in_A=unused[k],
    )
    for k in sorted(
        set(starts) | set(apps) | set(friend) | set(benches) | set(unused),
        key=lambda p: (-starts[p], p),
    )
]
export("rotation", use)
print(len(F), league, len(weeksumm), len(trialrows), len(timeline))
