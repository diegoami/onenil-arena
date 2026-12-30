"""Generate aggregate tables from match boards and F7 pairings."""

from journal import *

nav = "[Season](README.md) · [Club](club.md) · [Tactics](tactics.md) · [Evidence](method.md)"
url = "https://github.com/diegoami/onenil-arena"
main = url + "/blob/main/juventus"
lg = [m for m in weeksumm if m["competition"].startswith("League match")]
comp = [m for m in weeksumm if not m["competition"].startswith("Friendly")]


def brief(group):
    scores = [list(map(int, m["score"].split("–"))) for m in group]
    return [
        len(group),
        sum(x > y for x, y in scores),
        sum(x == y for x, y in scores),
        sum(x < y for x, y in scores),
        sum(x for x, y in scores),
        sum(y for x, y in scores),
        sum(x == 0 for x, y in scores),
        sum(y == 0 for x, y in scores),
    ] + [
        sum(m[k] for m in group)
        for k in ["shots", "against", "on_target", "opponent_on_target"]
    ]


def selection(m):
    return logs["appearances"][m["week"]][-1]


goals = Counter()
youth = Counter()
ys = Counter()
for m in comp:
    w = m["week"]
    before = {p["name"]: p for p in squads[w]}
    for p in post[w]:
        k = p["name"]
        if k not in before:
            continue
        if k in selection(m)["appeared"] and before[k]["age"] < 18:
            youth[k] += 1
            if k in selection(m)["starts"]:
                ys[k] += 1
        if p["role"] != "goalkeeper" and k in selection(m)["appeared"]:
            delta = int(p["goals_or_conceded"]) - int(before[k]["goals_or_conceded"])
            if delta > 0:
                goals[k] += delta
groups = {"League": lg, "First 15": lg[:15], "Last 15": lg[15:]}
for venue in ["home", "away"]:
    groups[venue] = [m for m in lg if F[m["week"] - 1]["venue"] == venue]
for shape in ["3-5-2", "3-4-3", "4-4-2", "4-3-3"]:
    groups[shape] = [m for m in lg if m["shape"] == shape]
for a, b in [(1, 7), (8, 12), (13, 16), (17, 24), (25, 33), (34, 58)]:
    groups[f"Weeks {a}–{b}"] = [m for m in lg if a <= m["week"] <= b]
totals = {
    k: sum(c[k] for c in C) for k in C[0] if k not in ["opening", "closing", "week"]
}
assert not any(c["unexplained"] for c in C)
print("Goals", goals, "Young", youth, ys)
print("Money", totals, C[-1]["closing"])
print(
    "Trials",
    sum(len(q["requested"]) for q in read("intake")),
    Counter(q["outcome"].split()[0] for q in trialrows),
    Counter(len(q) for q in squads.values()),
)
print(
    "Changes",
    sum(apps.values()) - sum(starts.values()),
    starts.most_common(11),
    len(pages),
)
for label, v in groups.items():
    print(label, brief(v))
