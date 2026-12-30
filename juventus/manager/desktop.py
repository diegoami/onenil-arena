"""Season six keyboard, scouting and watched-game routines adapted for the new runner."""

import os, subprocess, sys, json, shutil, re, time, traceback, csv, collections
from pathlib import Path
from PIL import Image

root = Path("season7")
shots = root / "shots"
data = root / "data"
cp = Path("private/sixth")
game = Path("private/six/Juve.1-0")
s = subprocess.Popen(
    [os.environ["CARGO_TARGET_DIR"] + "/release/bridgeI"],
    stdin=-1,
    stdout=-1,
    text=True,
)
n = 1


def key(seq="", shot=""):
    global state, z, screen
    s.stdin.write(seq + "\n")
    s.stdin.flush()
    state = s.stdout.readline().strip()
    if not state:
        raise Exception("stopped")
    screen = state.split('"')[1]
    z = Path("private/view.txt").read_text().splitlines()
    with open("private/sixkeys", "a") as f:
        print(n, len(seq) if seq.startswith(".") else seq, state[:90], file=f)
    if shot:
        snap(shot)


def snap(shot):
    p = shots / f"{n:02}-{shot}.png"
    while p.exists():
        p = p.with_stem(p.stem + "b")
    Image.frombytes("RGB", (720, 400), Path("private/view.rgb").read_bytes()).save(p)
    with open(data / "pages.jsonl", "a") as f:
        print(json.dumps(dict(frame=p.stem, lines=z)), file=f)
    return p.stem


def show(seq="", shot=""):
    key(seq, shot)
    print(state)
    print("\n".join(z))


def go(v, enter=True):
    assert screen == "Main", state
    j = (v - int(state.split("[")[1].split(",")[0])) % 17
    key("d" * j + ("e" if enter else ""))


def numeric(s):
    return int(re.sub("[^0-9-]", "", s) or "0")


def panel(z, n, stage):
    ret = []
    for i, s in enumerate(z):
        if not s.startswith("PLAYER|"):
            continue
        _, slot, name, bars, status = s.split("|")
        x = z[i : i + 26]
        b = bars.split(",")

        def attr(j):
            return x[j][13:29].split("■")[0].strip()

        info = dict(
            week=n,
            stage=stage,
            slot=int(slot),
            name=name,
            role=x[3][7:25].strip(),
            natural=x[3][34:52].strip(),
            age=numeric(x[2][22:25]),
            foot="left"
            if "left foot" in x[6]
            else "right"
            if "right foot" in x[6]
            else "?",
            fitness=attr(7),
            energy=attr(8),
            confidence=attr(6),
            availability=status,
            wage=numeric(x[4][46:52]),
            deal=x[11][18:31].strip(),
            remaining=numeric(x[12][18:25]),
            value=numeric(x[12][37:52]),
            games=numeric(x[20][16:21]),
            goals_or_conceded=numeric(x[20][22:27]),
            instructions=" / ".join(v[18:35].strip() for v in x[14:19]),
            flags=", ".join(
                t[38:-1].strip().rstrip("√").strip() for t in x[14:21] if "√" in t[37:]
            ),
            retiring="Retiring" in x[11],
            rating=x[23][9:30].split("■")[0].strip(),
        )
        info.update(
            zip(
                "stopping one_on_one handling kicking penalty_stopping tackling blocking marking clearing jumping short long crossing dribbling touch space power accuracy heading_power heading_accuracy penalties free_kicks".split(),
                b,
            )
        )
        ret.append(info)
    return ret


def money(z):
    a = z[26:51]
    return [numeric(a[j][:39]) for j in range(5, 20, 2)] + [
        numeric(a[j][39:]) for j in range(3, 20, 2)
    ]


def score(r):
    a, b = r[1][:20], r[3][:20]
    return (
        (numeric(a[16:]), numeric(b[16:]))
        if "JUVENTUS" in a
        else (numeric(b[16:]), numeric(a[16:]))
    )


def fmt(sc):
    return "–".join(map(str, sc)) if sc else ""


def skill(p):
    ks = list(p)[-22:]
    ix = {
        "goalkeeper": [0, 1, 2, 4],
        "sweeper": [5, 6, 8, 11],
        "centre back": [5, 6, 7, 9],
        "defensive midfield": [5, 7, 10, 11],
        "central midfield": [10, 11, 13, 14],
        "forward midfield": [10, 13, 14, 17],
        "centre forward": [15, 17, 18, 19],
        "striker": [13, 15, 16, 17],
    }.get(p["role"], [5, 7, 12, 13] if "back" in p["role"] else [10, 12, 13, 14])
    return sum(int(p[ks[j]]) for j in ix)


def roster():
    global L, Z
    assert screen == "Main"
    key("7")
    Z = subprocess.check_output(
        [os.environ["CARGO_TARGET_DIR"] + "/release/cardsI", str(game.resolve())],
        cwd=os.environ["ONENIL_ROOT"] + "/.cache/One-Nil96",
        text=True,
    ).splitlines()
    L = panel(Z, n, "pre")


def note(action, reason):
    with open(data / "notes.jsonl", "a") as f:
        print(json.dumps(dict(week=n, action=action, reason=reason)), file=f)


def person(k):

    return next(p for p in L if p["name"] == k or p["name"][2:] == k)


def back():
    for _ in range(6):
        if screen == "Main":
            return
        key("x")


def step(seq):
    for ch in seq:
        key(ch)


def point(k):
    roster()
    i = person(k)["slot"]
    go(1)
    key(("r" if i > 20 else "") + "a" + "d" * ((i - 1) % 20))
    if "Age" not in z[1]:
        key("i")
    if person(k)["name"] not in z[1]:
        key("a")
        for _ in range(19):
            if person(k)["name"] in z[1]:
                break
            key("d")
    assert person(k)["name"] in z[1]


def menu(k, j):
    point(k)
    key("sa" + "d" * (j - 1) + "e", k.replace(" ", ""))


def scan():
    out = []
    for i in range(400):
        key("a" if not i else "d")
        if "Age" not in z[1]:
            break
        k = [
            z[1][2:18].strip(),
            numeric(z[1][21:25]),
            z[2][7:25].strip(),
            numeric(z[11][36:53]),
            numeric(z[3][46:52]),
            z[22][9:31].strip(" ■"),
            z[1][31:53].strip(" -"),
        ]
        if k in out:
            break
        out.append(k)
    return out


def markets():
    global lists
    go(3)
    key("a")
    if "Age" not in z[1]:
        key("i")
    lists = {}
    for side in ["domestic", "foreign"]:
        if side == "foreign":
            key("ra")
        snap(side)
        lists[side] = scan()
    with open(data / "market.jsonl", "a") as f:
        print(json.dumps(dict(week=n, **lists)), file=f)
    key("x")


def targets():
    print(
        [
            (i, *x[:4])
            for v in lists.values()
            for i, x in enumerate(v)
            if x[1] < 22 and x[3] < 400000
        ]
    )


def filters(indices):
    for i in indices:
        key("a" + "d" * i + "e")
    key("z" + "u" * 8, "filters")


def search():
    global found
    key("e", "found")
    if "Age" not in z[1]:
        return
    found = scan()
    with open(data / "scout.jsonl", "a") as f:
        print(json.dumps(dict(week=n, results=found)), file=f)
    print(
        len(found),
        [
            (i, x[0], x[1], x[2], x[3], x[5])
            for i, x in enumerate(found)
            if x[1] <= 21 and x[3] < 335001
        ][:18],
    )


def inspect(i):
    key("a" + "d" * i, "player" + str(i))
    key("i", "skill" + str(i))
    im = Image.frombytes("RGB", (720, 400), Path("private/view.rgb").read_bytes())
    print(
        i,
        found[i][:5],
        [
            sum(im.getpixel((9 * j + 1, 16 * r + 1))[0] > 50 for j in range(21, 53))
            for r in range(6, 16)
        ],
    )
    key("i")


def intake(seq):
    go(1)
    for i in seq:
        key("ha" + "d" * i + "eade")
    snap("intake")
    key("x")
    roster()


def slots():
    return [x[59:72].strip() for x in z[1:12] + z[13:16]]


def lineup(names):
    roster()
    wanted = [person(x)["name"] for x in names]
    assert len(set(wanted)) == 14
    for retry in range(5):
        go(1)
        key("a")

        def move(slot):
            key(
                ("r" if (slot > 20) != ("RESERVES" in z[0]) else "")
                + "a"
                + "d" * ((slot - 1) % 20)
            )

        for startslot, end in [(1, 11), (12, 14)]:
            for k in wanted[startslot - 1 : end]:
                key("a" if "FIRST TEAM" in z[0] else "ra")
                current = slots()
                if k in current[startslot - 1 : end]:
                    continue
                dest = next(
                    j
                    for j in range(startslot, end + 1)
                    if current[j - 1] not in wanted[startslot - 1 : end]
                )
                old = person(k)["slot"]
                if k in current:
                    old = current.index(k) + 1
                move(old)
                if "Age" not in z[1]:
                    key("i")
                if k not in z[1]:
                    break
                key("e")
                move(dest)
                key("e")
            else:
                continue
            break
        key("a" if "FIRST TEAM" in z[0] else "ra")
        snap("XI")
        key("ra", "B")
        key("x")
        roster()
        if {p["name"] for p in L if p["slot"] <= 11} == set(wanted[:11]) and {
            p["name"] for p in L if 12 <= p["slot"] <= 14
        } == set(wanted[11:]):
            return
    raise Exception("XI")


def start():
    global ht, ft, played
    go(0, False)
    roster()
    snap("desk")
    dest = cp / f"pre{n:02}.1-0"
    assert not dest.exists()
    shutil.copy(game, dest)
    ht = ft = None
    played = bool(Z[13][2:17].strip(" -"))
    key("e")


def ask():
    return state.split('"')[3] if screen == "Asked" else screen


sys.dont_write_bytecode = True
sys.path.insert(0, str(root / "manager"))
from pairing import automatic, load_side, roles, symbols
import functools


def log(file, **values):
    with (data / (file + ".jsonl")).open("a") as f:
        print(json.dumps(dict(week=n, **values), ensure_ascii=False), file=f)


def tactics(lines):
    return [x[34:54].strip() for x in lines[15:23]]


def scanclub():
    global opposition, scout, weak, threats
    go(2)
    scout = z[:]
    snap("preview")
    print("scout", scout[0][22:37], Z[13][2:17])
    if scout[0][22:37] != Z[13][2:17]:
        back()
        return False
    key("sa")
    if "Age" not in z[1]:
        key("i")
    opposition = {}
    for i in range(1, 15):
        if i > 1:
            key("d")
        card = z[:]
        name = card[1][2:18].strip()
        key("i")
        im = Image.frombytes("RGB", (720, 400), Path("private/view.rgb").read_bytes())
        bars = [
            sum(im.getpixel((9 * j + 1, 16 * r + 1))[0] > 50 for j in range(21, 53))
            for r in range(1, 23)
        ]
        if i in (2, 10):
            snap("bars")
        key("i")
        if i in (4, 11):
            snap("card")
        role = card[2][7:25].strip()
        val = sum(
            bars[j]
            for j in (
                [0, 1, 2, 4]
                if i == 1
                else [5, 6, 7, 9]
                if "back" in role or role == "sweeper"
                else [10, 12, 13, 14]
                if "midfield" in role or "winger" in role
                else [15, 16, 17, 19]
            )
        )
        opposition[name] = dict(
            slot=i,
            role=role,
            energy=card[7][13:29].split("■")[0].strip(),
            foot=card[5][37:51].strip(),
            bars=bars,
            value=val,
            details=card[13:21],
        )
    back()
    threats = sorted(
        [
            k
            for k, p in opposition.items()
            if 5 <= p["slot"] <= 11 and "back" not in p["role"]
        ],
        key=lambda k: -opposition[k]["value"],
    )[:2]
    weak = min(
        [
            k
            for k, p in opposition.items()
            if p["role"] in ["left back", "right back"] and p["slot"] <= 11
        ],
        key=lambda k: opposition[k]["value"],
        default=None,
    )
    log(
        "scouting",
        team=scout[0][22:37],
        cards=opposition,
        threats=threats,
        weak=weak,
        settings=tactics(scout),
    )
    return True


def staff():
    for role in ["assistant", "physio", "scout"]:
        key("a")
        best = []
        for j in range(450):
            row = [z[i][59:76].strip(" │") for i in [4, 8, 10, 14, 16]]
            if row in best:
                break
            best.append(row)
            if "Juventus" in z[10]:
                snap(role)
                print(role, j, row)
            key("d")
        print(best[:1])
        key("i")
        with (data / "staff.jsonl").open("a") as f:
            print(json.dumps(dict(week=n, role=role, options=best)), file=f)
    back()


def target(lines, j):
    return lines[j][59:72].strip()


def panels():
    first = z[:]
    step("sa")
    if "Age" not in z[1]:
        key("i")
    cards = []
    for i in range(1, 12):
        if i > 1:
            key("d")
        if target(first, i) != z[1][2:18].strip():
            break
        cards.append(
            dict(
                name=target(first, i),
                mark=z[17][18:34].strip(),
                personal=z[17][34] == "P",
                settings=[v[18:35].strip() for v in z[13:17]],
                condition=z[7][13:29].split("■")[0].strip(),
                flags=[v[37:53] for v in z[13:21] if "√" in v],
            )
        )
    key("x")
    return cards


def press(seq):
    for c in seq:
        key(c)
        if screen == "Watched":
            for _ in range(10):
                key("." * 120)
                if "Screen " in state or "Order " in state:
                    break
                time.sleep(0.002)
            key("." * 100)


def settle(c):
    key(c)
    for _ in range(6):
        time.sleep(0.003)
        key("." * 60)
        if "Screen " in state or "Selection " in state or screen != "Watched":
            break


def cur():
    im = Image.frombytes("RGB", (720, 400), Path("private/view.rgb").read_bytes())
    v = [im.getpixel((13, 16 * j + 2))[0] for j in [12, 14, 16, 18]]
    return v.index(max(v))


def nav(j):
    assert "formation" in z[1], (state, z[0], z[1])
    k = cur()
    press(("d" if j > k else "u") * abs(j - k))
    assert cur() == j


def remaining():
    v = state.split("|")[-1].split()[0]
    return int(v) if v.isdigit() else 0


def readlive():
    press("sa")
    if "Age" not in z[1]:
        press("i")
    cards = []
    for i in range(1, 12):
        if i > 1:
            press("d")
        if any(
            "√" in row[37:]
            and any(t in row[37:] for t in ("injured", "sent off", "substituted"))
            for row in z[13:21]
        ):
            flags_seen[z[1][2:18].strip()] = (
                "dismissal"
                if any("sent off" in row and "√" in row[37:] for row in z[13:21])
                else "injury"
            )
        cards.append(
            [
                z[1][2:18].strip(),
                z[17][18:31].strip(),
                z[7][13:29].split("■")[0].strip(),
                z[13][18:35],
                z[14][18:35],
                z[15][18:35],
                z[16][18:35],
                z[17][34],
            ]
        )
    press("x")
    return cards


def stats(tag):
    frame = snap(tag)
    home = "JUVENTUS" in z[1]
    r = {}
    for i, k in enumerate(
        [
            "corners",
            "free",
            "penalties",
            "shots",
            "onTarget",
            "saves",
            "fouls",
            "bookings",
            "red",
        ],
        8,
    ):
        pair = [numeric(z[i][34:38]), numeric(z[i][54:58])]
        r[k] = pair if home else pair[::-1]
    log("stats", frame=frame, left=remaining(), score=score(z), **r)
    return r


def reset_match():
    global \
        used, \
        flipped, \
        old, \
        pending, \
        stops, \
        original, \
        seen, \
        thresholds, \
        last_event, \
        lastchance, \
        scorers
    used = set()
    flipped = set()
    old = (0, 0)
    pending = None
    stops = 0
    original = slots()[:11]
    seen = set()
    thresholds = [58, 34, 17]
    last_event = ""
    lastchance = 91
    scorers = collections.Counter()


def watch():
    global ht, ft, old, last_event, lastchance
    event = ""
    for j in range(16000):
        if "Order " in state:
            penalty_order()
            continue
        if screen == "MatchSelection" or "Selection " in state:
            snap("duty")
            log(
                "duties",
                task=z[1].strip(),
                left=remaining(),
                choice="confirm highlighted captain"
                if "CAPTAIN" in z[1]
                else "keep existing",
            )
            settle("e" if "CAPTAIN" in z[1] else "x")
            continue
        if screen != "Watched":
            if screen == "TeamScreen":
                raise RuntimeError("Unverified team screen")
            finish()
            return
        if "Notice " in state:
            snap("notice")
            event = "Notice " + z[-1].strip()
            settle("e")
            continue
        if "Screen " in state:
            key("." * 240)
            if "formation" in z[1]:
                bench(event or "Game stop")
                event = ""
                continue
            key("." * 100)
            continue
        if "Statistics(" in state:
            if "Shots" not in z[11]:
                key("." * 50)
                continue
            if ht is None and remaining() > 0:
                ht = score(z)
                snap("Interval")
            stats("statistics")
            settle("s")
            continue
        if "Result " in state or '"Result"' in state:
            if "JUVENTUS" in z[1] + z[3]:
                ft = score(z)
                snap("Result")
                settle("x")
                continue
        if "SUBSTITUTION" in z[-1]:
            snap("replacement")
            event = z[-1].strip()
            settle("s")
            continue
        if "R-result" not in z[-1]:
            if "press any key" in z[-1]:
                snap("message")
                settle("s")
                continue
            key("." * 30)
            continue
        left = remaining()
        sc = score(z)
        if sc != old:
            if sc[1] > old[1] and "GOAL" in z[3]:
                scorer = z[3].split("by ")[-1].strip(" │")
                scorers[scorer] += 1
            event = "Score " + fmt(sc)
            old = sc
            snap("goal")
        current = z[3][41:78].strip()
        if current != last_event:
            last_event = current
            if any(
                x in current.lower()
                for x in ("shot from", "header from", "volley from", "goal **** by")
            ) and any(x[2:] in current for x in original if x):
                lastchance = left
            if current:
                log("events", left=left, score=old, text=current)
            if any(x in current for x in ["BOOKED", "INJURED", "SENT OFF"]):
                event = current
        if thresholds and left <= thresholds[0]:
            thresholds.pop(0)
            event = event or "Scheduled review"
        if (
            event
            and left > 0
            and (stops < 16 or "INJUR" in event.upper() or "SENT OFF" in event.upper())
        ):
            snap("pitch")
            settle("e")
            continue
        key("." * 10500)
    raise RuntimeError(state)


def penalty_order():
    for _ in range(10):
        if "PENALTY SHOOT" in z[-1]:
            break
        key("." * 240)
    assert "PENALTY SHOOT" in z[-1]
    snap("penalties")
    order = sorted(range(11), key=lambda j: -int(person(slots()[j])["penalties"]))
    note(
        "Shootout order",
        "Descending penalty bars from current XI. " + str([slots()[j] for j in order]),
    )
    for j in order:
        if "Order " not in state:
            break
        press("a" + "d" * j + "e")
    snap("shootout")


def shortlist(posts, ceiling, age=22):
    """Score only the displayed bars, using the same four columns as selection."""
    for i, v in enumerate(found):
        if v[1] > age or v[3] > ceiling or v[2] not in posts:
            continue
        key("a" + "d" * i)
        key("i")
        im = Image.frombytes("RGB", (720, 400), Path("private/view.rgb").read_bytes())
        bars = [
            sum(im.getpixel((9 * j + 1, 16 * r + 1))[0] > 50 for j in range(21, 53))
            for r in range(1, 23)
        ]
        quality = skill(dict(role=v[2], **{str(k): a for k, a in enumerate(bars)}))
        if quality >= 46:
            snap("candidate" + str(i))
        log(
            "shortlist",
            index=i,
            name=v[0],
            age=v[1],
            role=v[2],
            price=v[3],
            wage=v[4],
            bars=bars,
            cells=quality,
        )
        if quality >= 46:
            print(i, v[:5], quality)
        key("i")


def bid(index, ceiling):
    price = found[index][3]
    assert price <= ceiling
    key("a" + "d" * index + "e", "target")
    if "ESC-GIVE" not in z[-1]:
        return
    while True:
        key("e", "bid")
        if "REFUSED" not in z[-1] or price + 10000 > ceiling:
            break
        steps = min(max(1, price // 70000), (ceiling - price) // 10000)
        key("p" * steps)
        price += 10000 * steps
    print(price, z[9], z[15], z[-1])


def listbars(side):
    go(3)
    key("ra" if side == "foreign" else "a")
    if "Age" not in z[1]:
        key("i")
    for j, x in enumerate(lists[side]):
        if j:
            key("d")
        if x[3] > 500000 or 24 <= x[1] <= 29:
            continue
        assert x[0] in z[1]
        key("i")
        im = Image.frombytes("RGB", (720, 400), Path("private/view.rgb").read_bytes())
        bars = [
            sum(im.getpixel((9 * j + 1, 16 * r + 1))[0] > 50 for j in range(21, 53))
            for r in range(1, 23)
        ]
        quality = skill(dict(role=x[2], **{str(k): a for k, a in enumerate(bars)}))
        if quality >= 70:
            snap(side + str(j))
        log(
            "listed",
            source=side,
            index=j,
            name=x[0],
            age=x[1],
            role=x[2],
            price=x[3],
            wage=x[4],
            bars=bars,
            cells=quality,
        )
        key("i")
    back()
