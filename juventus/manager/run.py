"""Run only inside a dedicated career or test directory. Keep original saves immutable."""

from pathlib import Path
import sys, os, shutil, json, argparse, hashlib, code
from decisions import (
    assess,
    select,
    record,
    roles as posts,
    code as role_code,
    job,
    attributes,
    tired,
    cover,
)

src = Path(__file__).resolve().parent
base = src.parents[1] / "crystal-palace"
sys.path.insert(0, str(base / "season6/manager"))
sys.path.insert(0, str(base / "tactics/sweeper"))
from policy import formation, intervention, verify


def launch(folder, source, save, week=1):
    global n, book, unavailable, absent_opponents, flags_seen, seen_menus
    seen_menus = set()
    folder = Path(folder).resolve()
    source = Path(source).resolve()
    save = Path(save).resolve()
    folder.mkdir(exist_ok=True, parents=True)
    os.chdir(folder)
    if not Path("private/six").exists():
        shutil.copytree(source, "private/six")
        shutil.copy(save, "private/six/Juve.1-0")
        Path("private/sixth").mkdir()
        shutil.copy(save, "private/sixth/initial.1-0")
        for d in ["data", "shots"]:
            Path("season7", d).mkdir(parents=True)
        book = dict(
            match=0, history={}, due={}, trials={}, week=week, known=[], reserved=0
        )
    else:
        book = json.loads(Path("private/status.json").read_text())
        if digest(Path("private/six/Juve.1-0")) != book["digest"]:
            raise RuntimeError("Unsettled game. Review the existing session.")
    unavailable = set()
    absent_opponents = set()
    flags_seen = {}
    exec(compile((src / "desktop.py").read_text(), "desktop.py", "exec"), globals())
    n = book["week"]
    key()
    roster()
    assert len({p["name"] for p in L}) == len(L)
    if not Path("private/status.json").exists():
        book["digest"] = digest(game)
        Path("private/status.json").write_text(json.dumps(book))
    snap("start")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def recruit():
    trials = [p for p in L if p["deal"] == "on trial"]
    count = min(40 - len(L), 11 - len(trials))
    if count > 0:
        rotation = [1, 2, 0, 12, 4, 3, 13, 8, 7, 5, 6, 9, 10, 11]
        offset = book.get("cursor", 0)
        requests = [rotation[(offset + i) % 14] for i in range(count)]
        before = len(L)
        intake(requests)
        assert len(L) == before + count
        book["cursor"] = (offset + count) % 14
        log("intake", requested=[posts[i] for i in requests], size=len(L))
    for p in L:
        if p["deal"] == "on trial":
            book["trials"].setdefault(p["name"], p.copy())


def reviews():
    return {
        p["name"]: assess(p, L, book["trials"][p["name"]])
        for p in L
        if p["deal"] == "on trial"
    }


def move_to_b():
    for youth in sorted(L, key=lambda p: p["deal"] == "on trial"):
        if not (youth["age"] < 18 and 15 <= youth["slot"] <= 20):
            continue
        swaps = [p for p in L if p["slot"] > 20 and p["age"] >= 18]
        if not swaps:
            log("reserve", blocked=youth["name"])
            continue
        other = swaps[0]
        point(youth["name"])
        step("era" + "d" * (other["slot"] - 21) + "e")
        back()
        roster()
        assert person(youth["name"])["slot"] > 20
        log("reserve", moved=youth["name"], replaced=other["name"])
    go(1)
    key("ra", "reserves")
    back()


def plan(lines, opp, style="wide"):
    # Prioritize the most dangerous players, then find the least costly distinct assignments.
    ours = load_side(lines)
    theirs = load_side(opp)
    available = [
        i
        for i, v in ours.items()
        if 2 <= v <= 11 and target(lines, i) not in unavailable and target(lines, i)
    ]
    priority = [
        j
        for j, v in theirs.items()
        if v >= 3 and target(opp, j) not in absent_opponents and target(opp, j)
    ]
    priority.sort(
        key=lambda j: (
            -(
                55 * (theirs[j] >= 12)
                + 25 * (theirs[j] >= 9)
                + opposition.get(target(opp, j), {}).get("value", 45)
                + 20 * (target(opp, j) in threats)
            )
        )
    )
    if style == "one":
        priority = priority[:1]
    preferred = {
        3: [8, 11],
        4: [7, 10],
        5: [9, 6],
        6: [6, 5],
        7: [8, 4],
        8: [7, 3],
        9: [5, 6],
        10: [4, 8],
        11: [3, 7],
        12: [2, 5],
        13: [2, 5],
    }

    def cost(i, j):
        p = person(target(lines, i))
        v = ours[i]
        u = theirs[j]
        return (
            (
                0
                if v == preferred[u][0]
                else 5
                if v in preferred[u]
                else 12
                if v in (2, 3, 4, 5) and u >= 9
                else 22
            )
            + max(
                0,
                opposition.get(target(opp, j), {"bars": [13] * 22})["bars"][15]
                - int(p["marking"]),
            )
            + 6 * ("previous y/c" in p["flags"])
        )

    @functools.lru_cache(None)
    def solve(k, left):
        if k == len(priority) or not left:
            return (0, ())
        return min(
            (cost(i, priority[k]) + rest, ((i, priority[k]),) + path)
            for i in left
            for rest, path in [solve(k + 1, tuple(x for x in left if x != i))]
        )

    total, path = solve(0, tuple(available))
    return dict(path), total, priority[len(path) :]


def assign(stage, opp, override=True):
    global lastmap
    mine = z[:]
    mapping, cost, gaps = plan(mine, opp)
    before = panels()
    actual = []
    if len(before) != 11:
        return
    note(
        stage + " mark " + str(mapping),
        "Mirror lanes and protect the outlets. "
        + (
            "Leave slots " + str(gaps) + " free before sacrificing outlets."
            if gaps
            else "All priority targets covered."
        )
        + " Automatic can tie up forwards, a lone marker leaves multiple outlets.",
    )
    step("s")
    for i in range(2, 12):
        if mine[i][73] == "S":
            continue
        goal = target(opp, mapping[i])[2:] if i in mapping else "Protect zone"
        step("a" + "d" * (i - 1) + "tadddd")
        for j in range(14):
            if z[17][18:31].strip() == goal and z[17][34] == "P":
                break
            key("e")
        if i in (3, 10):
            snap(stage + "mark")
        actual.append([i, goal, z[17][18:35]])
        # Slot two may be a CB after sorting. Never infer the post from its index.
        role = mine[i][73]
        if override and role in "CbB":
            overlap = (
                allow_overlap
                and role == "B"
                and "w" not in [r[73] for r in opp[1:12]]
                and int(person(target(mine, i))["crossing"]) >= 10
            )
            requested = "push forward" if overlap else "stay back"
            if requested not in z[13] or z[13][34] != "P":
                key("a")
                for j in range(3):
                    if requested in z[13] and z[13][34] == "P":
                        break
                    key("e")
                snap("post")
                note(
                    "Set " + target(mine, i) + " to " + requested,
                    (
                        "Right overlap, no opposing left winger."
                        if overlap
                        else "Protect central cover or exposed lane."
                    )
                    + " Read back "
                    + z[13][18:35],
                )
        key("x")
    key("x")
    after = panels()
    log("marks", stage=stage, before=before, requests=actual, after=after, gaps=gaps)
    lastmap = after
    snap(stage + "XI")
    print("checks", sum(x[1] == x[2][:13].strip() for x in actual), len(actual))


def settings():
    t = tactics(scout)
    direct = n < 17 and "stand" in t[5] and ("full" in t[4] or n >= 13)
    desired = [
        "push forward",
        "pass quickly" if direct or n >= 8 else "keep the ball",
        "long passes" if direct else "short passes",
        "go in hard" if n == 17 else "avoid injury",
        "half pitch"
        if n >= 34 or n < 25 and ("trap" in t[6] or "quickly" in t[1])
        else "full pitch",
        "stand ground" if "keep" in t[1] else "sag back to box",
        "offside trap"
        if n >= 34 or 8 <= n <= 12 or 17 <= n <= 24 or n >= 25 and "long" not in t[2]
        else "play safe",
        "man to man" if n >= 8 else "zonal",
    ]
    key("t")
    for j, value in enumerate(desired):
        if tactics(z)[j] != value:
            key("a" + "d" * j + "e")
    assert tactics(z) == desired
    snap("settings")
    log("switches", them=t, ours=desired)
    key("x")


def position(name, role, send):
    names = slots()
    idx = names.index(name)
    current = z[idx + 1][73]
    if current == role:
        return
    assert current != "G" and role != "G"
    send("sa" + "d" * idx)
    assert name in z[1]
    if role == "S":
        send("tadddd")
        for _ in range(15):
            if "Protect zone" in z[17] and z[17][34] == "P":
                break
            send("e")
        assert "Protect zone" in z[17] and z[17][34] == "P"
        send("x")
    delta = symbols.index(role) - symbols.index(current)
    send(("b" if delta > 0 else "v") * abs(delta) + "x")
    assert z[slots().index(name) + 1][73] == role, (name, role, z[1:12])
    log("roles", player=name, was=current, now=role)


def change_post(name, r):
    orig = role_code[person(name)["role"]]
    if orig == r:
        return
    assert "G" not in (orig, r)
    point(name)
    delta = symbols.index(r) - symbols.index(orig)
    step(("j" if delta > 0 else "k") * abs(delta))
    back()
    roster()
    assert role_code[person(name)["role"]] == r, (name, person(name))
    log("roles", player=name, was=orig, now=r)


def prepare():
    global \
        friendly, \
        shape, \
        xi, \
        reserves, \
        allow_overlap, \
        opp, \
        starting, \
        entered, \
        pre, \
        offers, \
        plans, \
        standby
    roster()
    for name, r in book.pop("restore", {}).items():
        if any(p["name"] == name for p in L):
            change_post(name, r)
    unavailable.clear()
    absent_opponents.clear()
    global offer_costs
    offers = set()
    offer_costs = {}
    standby = None
    entered = set()
    starting = []
    if book["known"]:
        for p in L:
            if p["name"] not in book["known"] and p["deal"] == "contracted":
                book["due"][p["name"]] = book["match"] + 2
    else:
        for p in L:
            if p["age"] < 18:
                book["due"][p["name"]] = book["match"] + 1
    recruit()
    pre = L[:]
    log(
        "depth",
        first_team=sum(p["slot"] <= 20 for p in L),
        reserves=sum(p["slot"] > 20 for p in L),
        players=[
            dict(
                name=p["name"],
                role=p["role"],
                age=p["age"],
                deal=p["deal"],
                energy=p["energy"],
                fitness=p["fitness"],
                available=p["availability"],
            )
            for p in L
        ],
        due=book["due"],
    )
    if not Z[13][2:17].strip(" -"):
        go(15)
        if "√" in z[7]:
            key("ae", "unwatch")
        back()
        move_to_b()
        return False
    go(15)
    if "√" not in z[7]:
        key("ae", "watch")
    back()
    assert scanclub()
    friendly = "Friendly" in Z[21]
    shape = "352" if sum(r[73] in "¢$wW" for r in scout[1:12]) >= 3 else "343"
    if n >= 13:
        shape = (
            "433"
            if friendly
            or 18 <= n <= 24
            or sum(r[73] in "¢$wW" for r in scout[1:12]) < 2
            else "442"
        )
    if n >= 34:
        shape = "352" if not friendly else "433"
    allow_overlap = n >= 38 and "w" not in [r[73] for r in scout[1:12]]
    xi, reserves, reason = select(L, book, shape, friendly, reviews())
    plans = [
        (next(k for k, v in xi.items() if v == "¢"), reserves[2]),
        (next(k for k, v in xi.items() if v == "G"), reserves[1]),
    ]
    if "$" in xi.values() and person(reserves[2])["role"] == "striker":
        plans[0] = (next(k for k, v in xi.items() if v == "$"), reserves[2])
    anchor = next(k for k, v in xi.items() if v == "C")
    plans.insert(1, (anchor, reserves[0]))
    log(
        "selection",
        shape=shape,
        slots=reason,
        bench=reserves,
        planned=plans,
        due=book["due"],
    )
    lineup(list(xi) + reserves)
    move_to_b()
    book["restore"] = {p["name"]: role_code[p["role"]] for p in L if p["slot"] <= 14}
    for name, r in xi.items():
        change_post(name, r)
    settings()
    pre = L[:]
    start()
    assert screen == "TeamScreen", state
    for name, r in xi.items():
        position(name, r, step)
    step("uue")
    opp = z[:]
    snap("opponent")
    log("opponents", cards=panels(), settings=tactics(opp))
    step("edd")
    if 13 <= n < 34:
        assign("open", opp)
        gaps = plan(z, opp)[2]
    else:
        snap("openXI")
        log("marks", after=panels(), gaps=[])
        gaps = []
    assert ("man to man" if n >= 8 else "zonal") in z[22]
    assert "-".join(shape) in z[1]
    starting = slots()[:11]
    assert set(starting) == set(xi)
    log("verified", phase="kickoff", xi=starting, shape=shape, gaps=gaps)
    reset_match()
    return True


def live_cards():
    flags_seen.clear()
    for retry in range(3):
        names = slots()[:11]
        rows = readlive()
        if [c[0] for c in rows] == names:
            break
        flags_seen.clear()
    else:
        raise RuntimeError((names, rows))
    return rows, flags_seen.copy()


def enforce(other, reason):
    """Use only the current board. Never credit an attempted edit as verified."""
    assert ("man to man" if n >= 8 else "zonal") in z[22]
    log(
        "verified",
        phase=reason,
        left=remaining(),
        xi=slots()[:11],
        free=[],
        gaps=[],
        changes=[],
        unconfirmed=[],
        settings=tactics(z),
        absent=sorted(unavailable),
    )
    snap("verified")


def exchange(pair):
    oldname, newname = pair
    seq = slots()
    assert oldname in seq[:11] and newname in seq[11:]
    i, j = seq.index(oldname), seq.index(newname)
    press("sa" + "d" * i)
    assert oldname in z[1]
    result = "blocked"
    snap("changeMenu")
    if "MAKE SUB" in z[-1]:
        press("e" + "d" * (j - i) + "e")
        snap("exchange")
        result = "attempted"
    elif "REQUEST SUB" in z[-1]:
        press("e")
        snap("request")
        result = "requested"
    press("x")
    if "formation" not in z[1] and "Screen " in state:
        key("." * 500)
    if newname in slots()[:11] and oldname not in slots()[:11]:
        result = "confirmed"
        entered.add(newname)
        used.add(newname)
    log("changes", left=remaining(), out=oldname, incoming=newname, status=result)
    return result


def decide_change(active, bench_roles, flags, left, subs):
    if not subs:
        return "hold", None
    for name, status in flags.items():
        if status == "injury" and name in slots()[:11]:
            role = z[slots().index(name) + 1][73]
            replacements = [
                k for k in bench_roles if (bench_roles[k] == "G") == (role == "G")
            ]
            if replacements:
                return "injury", (name, replacements[0])
    if pending and pending[0] in active and pending[1] in bench_roles:
        return "pending", pending
    for pair in plans:
        outgoing, incoming = pair
        if outgoing not in active or incoming not in bench_roles:
            continue
        if (
            active[outgoing] == "C"
            and not friendly
            and (left > 18 or old[0] <= old[1] or person(incoming)["age"] < 18)
        ):
            continue
        if active[outgoing] == "S" and (
            bench_roles[incoming] != "S"
            or left > 23
            or (
                not friendly
                and old[0] <= old[1]
                and person(outgoing)["energy"] not in tired
            )
        ):
            continue
        if active[outgoing] == "G" and not friendly:
            continue
        if (
            left <= (68 if friendly else 49 if n >= 38 and old[0] < old[1] else 34)
            and left > 4
        ):
            if active[outgoing] == "G" and left > 35:
                continue
            return "plan", pair
    return "hold", None


def bench(reason):
    global pending, stops, opp, standby
    stops += 1
    nav(0)
    press("e")
    opp = z[:]
    _, their_flags = live_cards()
    absent_opponents.clear()
    absent_opponents.update(their_flags)
    press("e")
    nav(2)
    cards, flags = live_cards()
    unavailable.clear()
    unavailable.update(flags)
    left = remaining()
    seq = slots()
    active = {k: z[i][73] for i, k in enumerate(seq[:11], 1) if k and k not in flags}
    reserve = {
        k: z[i][73]
        for i, k in enumerate(seq[11:], 13)
        if k and k not in used and k not in starting
    }
    subs = numeric(z[9][:20])
    action, pick = decide_change(active, reserve, flags, left, subs)
    if standby and standby[0] in flags and standby[1] in reserve and "Notice" in reason:
        action, pick = "cover arrives", standby[:2]
    log(
        "actions",
        left=left,
        reason=reason,
        action=action,
        pick=pick,
        flags=flags,
        active=active,
        bench=reserve,
        subs=subs,
    )
    if action == "pending" and "Notice" not in reason:
        action = "hold"
    if action != "hold":
        outgoing, incoming = pick
        former = z[seq.index(outgoing) + 1][73]
        result = exchange(pick)
        if result == "confirmed":
            pending = None
            if former != "G":
                position(incoming, former, press)
        else:
            pending = pick if result == "requested" else None
    now = tactics(z)
    edits = []
    if old[0] > old[1] and left < (12 if n >= 38 else 28) and now[0] == "push forward":
        edits.append(0)
    if old[0] < old[1] or left <= 49 and not old[0]:
        if now[0] != "push forward":
            edits.append(0)
        if not flipped:
            edits.append(2)
            flipped.add(2)
        if left < 23 and now[4] == "half pitch":
            edits.append(4)
    if edits:
        nav(3)
        press("e")
        for j in edits:
            press("a" + "d" * j + "e")
        press("x")
        nav(2)
        assert all(tactics(z)[j] != now[j] for j in edits)
    enforce(opp, reason)
    nav(2)
    settle("e")


def decide_trial():
    name = z[1][2:18].strip()
    first = book["trials"][name]
    p = person(name).copy()
    wage = numeric(z[8][57:])
    assert wage > 0 and p["deal"] == "on trial", (name, wage, z)
    snap("expiry")
    key("i", "skills")
    assert "PLAYER SKILLS" in z[0], z[:4]
    im = Image.frombytes("RGB", (720, 400), Path("private/view.rgb").read_bytes())
    for i, attr in enumerate(list(p)[-22:], 1):
        p[attr] = sum(
            im.getpixel((9 * j + 1, 16 * i + 1))[0] > 50 for j in range(21, 53)
        )
    key("i")
    assert name in z[1] and ask() == "Trial"
    p["role"] = first["role"]
    rivals = [
        {**q, "role": posts[symbols.index(book["restore"][q["name"]])]}
        if q["name"] in book.get("restore", {})
        else q
        for q in L
    ]
    review = assess(p, rivals, first)
    permanent = sum(q["deal"] != "on trial" for q in L) + len(offers)
    cash = (
        int(Z[0].split()[1])
        - book["reserved"]
        - 240000
        - 58 * sum(offer_costs.values())
    )
    max_wage = min(400, max(0, cash // (58 * max(1, 37 - permanent))))
    reason = (
        "no credible role yet"
        if not review["credible"]
        else "protect three rotating places"
        if permanent >= 37
        else "unaffordable wage"
        if wage > max_wage
        else "offer"
    )
    log("expiry", review=review, wage=wage, ceiling=max_wage, reason=reason)
    if reason != "offer":
        key("x")
        return
    for attempt in range(6):
        assert name in z[1]
        log("offer", name=name, wage=wage)
        key("e")
        if ask() != "Trial" or name not in z[1]:
            offers.add(name)
            offer_costs[name] = wage
            return
        if "enough" not in z[-1]:
            raise RuntimeError(z[-1])
        key("s")
        key("r")
        wage = numeric(z[8][57:])
        if not 0 < wage <= max_wage:
            break
    key("x")


def commit_week():
    global n
    assert "Week played" in state
    roster()
    post = {p["name"]: p for p in L}
    if starting:
        observed = {
            p["name"]
            for p in pre
            if p["name"] in post and post[p["name"]]["games"] > p["games"]
        }
        actual = (set(starting) | entered) if friendly else observed
        if not friendly and not (set(starting) | entered) <= actual:
            raise RuntimeError(("Appearance mismatch", starting, entered, observed))
        record(book, starting, actual, L)
        log(
            "appearances",
            starts=starting,
            appeared=sorted(actual),
            entries=sorted(entered),
            evidence="kickoff and verified exchanges" if friendly else "games counter",
            score=ft,
        )
    for name in sorted(offers):
        accepted = name in post and post[name]["deal"] != "on trial"
        log(
            "contract",
            name=name,
            accepted=accepted,
            wage=post[name]["wage"] if accepted else None,
        )
        if accepted:
            book["due"][name] = book["match"] + 4
    book["due"] = {k: v for k, v in book["due"].items() if k in post}
    book["trials"] = {
        k: p
        for k, p in book["trials"].items()
        if k in post and post[k]["deal"] == "on trial"
    }
    book["known"] = [p["name"] for p in pre if p["deal"] != "on trial"] + sorted(offers)
    log("week", squad=L, due=book["due"], history=book["history"], cash=Z[0].split()[1])
    if starting and book["match"] % 4 == 0:
        log(
            "review",
            match=book["match"],
            overdue=[k for k, v in book["due"].items() if v <= book["match"]],
            unused=[
                k for k, v in book["history"].items() if not v["apps"] and k in post
            ],
            streaks={
                k: h["streak"] for k, h in book["history"].items() if h["streak"] >= 4
            },
        )
    if n == 1 and "Statement" in seen_menus:
        book["reserved"] = 0
    dest = cp / f"{n:02}.1-0"
    assert not dest.exists()
    shutil.copy(game, dest)
    n += 1
    book.update(week=n, digest=digest(game))
    path = Path("private/status.json")
    path.with_suffix(".tmp").write_text(json.dumps(book))
    path.with_suffix(".tmp").replace(path)


def finish():
    for _ in range(90):
        if screen == "Main":
            commit_week()
            return
        a = ask()
        seen_menus.add(a)
        if a == "Trial":
            decide_trial()
            continue
        snap(a)
        if a in [
            "CupDraw",
            "WeekNews",
            "Honours",
            "Promoted",
            "Relegated",
            "ContractTold",
            "ContractOver",
            "YouthSigned",
            "MonthAward",
        ]:
            key("s")
        elif a in ["Statement", "FriendlyNotice", "JobAnnouncement"]:
            key("x")
        elif a == "Job":
            key("n")
        else:
            raise RuntimeError("Club decision needs review " + state)
