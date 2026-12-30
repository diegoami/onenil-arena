"""Reconcile the archived weekly checkpoints with the observed desktops."""

from pathlib import Path
import collections, json, os, re, subprocess, csv, hashlib

root = Path(__file__).resolve().parents[1]
src = root / "manager"
live = root / "private/live"
cp = live / "private/sixth"
data = live / "season7/data"
shots = live / "season7/shots"


def read(label):
    path = data / (label + ".jsonl")
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]


def group(k):
    t = collections.defaultdict(list)
    for p in read(k):
        t[p["week"]].append(p)
    return t


def export(label, rows):
    if not rows:
        return
    with (data / (label + ".csv")).open("w", newline="") as f:
        out = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


M = []


def load(file):
    save = live / "private/six/Juve.95" if file == "Juve.95" else cp / (file + ".1-0")
    h = digest(save)
    M.append(dict(checkpoint=file, sha256=h))
    view = cp / (h + ".txt")
    if not view.exists():
        view.write_bytes(
            subprocess.check_output(
                [os.environ["CARGO_TARGET_DIR"] + "/release/cardsI", str(save)],
                cwd=os.environ["ONENIL_ROOT"] + "/.cache/One-Nil96",
            )
        )
    return view.read_text().splitlines()


functions = (src / "desktop.py").read_text()
exec(functions[functions.index("def numeric(") : functions.index("def skill(")])
weeks = read("week")
pages = {p["frame"]: p["lines"] for p in read("pages")}
previous = load("initial")
F = []
C = []
players = []
squads = {}
post = {}
league = [0] * 5
archive = live / "private/six/Juve.95"
closed = (cp / "ready.1-0").exists()
if closed:
    assert len(weeks) == 57 and archive.exists()
    weeks.append(dict(week=58))
for w in weeks:
    n = w["week"]
    h = f"{n:02}"
    z = load("pre" + h)
    after = load(h if n < 58 else "Juve.95")
    squads[n] = panel(z, n, "pre")
    post[n] = panel(after, n, "post")
    players.extend(squads[n] + post[n])
    if n < 58:
        assert len(post[n]) == len(w["squad"])
    opening = int(previous[0].split()[1])
    closing = int(after[0].split()[1])
    row = dict(week=n, opening=opening)
    v = money(after)
    row.update(
        zip(
            "gate prize tv radio sold sponsorship directors income players bonuses staff ground bought contracts interest sundries expenses".split(),
            v,
        )
    )
    row.update(closing=closing, unexplained=closing - opening - v[7] + v[-1])
    C.append(row)
    previous = after
    opponent = z[13][2:17].strip(" -")
    comp = z[21][1:18].strip() if opponent else "No match"
    result = fmt(score(pages[h + "-Result"])) if h + "-Result" in pages else ""
    half = fmt(score(pages[h + "-Interval"])) if h + "-Interval" in pages else ""
    if h + "-shootout" in pages:
        result = fmt(score(pages[h + "-shootout"])) + " (" + result + " pens)"
    rank, points = (
        int(after[0].split()[3]),
        int(re.search("points: (\\d+)", after[0])[1]),
    )
    if comp.startswith("League match") and result:
        g, b = map(int, result.split("–"))
        league = [a + d for a, d in zip(league, [g > b, g == b, g < b, g, b])]
        assert points == league[0] * 2 + league[1], (n, points, league)
    F.append(
        dict(
            week=n,
            competition=comp,
            opponent=opponent,
            venue=z[22][7:18].strip() if opponent else "",
            shape=pages[h + "-openXI"][1][45:55].strip(" │") if opponent else "",
            half=half,
            result=result,
            rank=rank,
            points=points,
            funds=closing,
            report=h + ".md",
        )
    )
for label, rows in [
    ("fixtures", F),
    ("players", players),
    ("cash", C),
    ("manifest", M),
]:
    export(label, rows)
if __name__ == "__main__":
    print(league, F[-1], [(r["week"], r["unexplained"]) for r in C if r["unexplained"]])
files = [cp / "initial.1-0"] + [cp / f"pre{i:02}.1-0" for i in range(1, len(F) + 1)]
states = subprocess.check_output(
    [os.environ["CARGO_TARGET_DIR"] + "/release/boardJ", *files],
    cwd=os.environ["ONENIL_ROOT"] + "/.cache/One-Nil96",
    text=True,
)
board = []
for f, line in zip(files, states.splitlines()):
    row = dict(
        checkpoint=f.name,
        **{a: int(b) for a, b in (s.split("=") for s in line.split()[-6:])},
    )
    board.append(row)
assert len(board) == len(files)
export("board", board)

if closed:
    shut = load("58")
    assert shut == load("ready") and int(shut[0].split()[1]) == C[-1]["closing"]
    assert len(M) == 119
    export("manifest", M)
