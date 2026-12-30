"""Drive real desktop scenarios on discarded copies. Never start the new season."""

import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import run as r

base = r.base
here = r.src.parent / "verification"
source = base / "private/six"
snapshots = base / "private/sixth"
handover = "32821c5acf0c9863f3417742e69e5f0f78865dc593a818122d9273519f2e50a8"


def rows(label):
    return [
        json.loads(line)
        for line in (r.data / (label + ".jsonl")).read_text().splitlines()
    ]


def capture(case):
    dest = here / case
    dest.mkdir(parents=True, exist_ok=True)
    for old in dest.iterdir():
        if old.suffix in (".png", ".jsonl"):
            old.unlink()
    for f in r.data.glob("*.jsonl"):
        if f.stem in (
            "actions",
            "changes",
            "appearances",
            "verified",
            "intake",
            "roles",
            "contract",
            "depth",
            "selection",
            "offer",
            "expiry",
            "reserve",
            "switches",
            "marks",
            "emergency",
        ):
            shutil.copy(f, dest)
    for f in r.shots.glob("*.png"):
        if f.stem.split("-")[1].rstrip("b") in (
            "free",
            "openXI",
            "verified",
            "exchange",
            "reserves",
            "expiry",
            "skills",
            "Result",
            "intake",
            "opponent",
        ):
            shutil.copy(f, dest)


def emergency(case):
    """Inject only a status observation. All manager decisions and UI edits stay real."""

    class Observed(Exception):
        pass

    original = r.live_cards
    control = r.bench

    def status():
        cards, flags = original()
        if "Crystal Palace" in r.z[0] and anchor in r.slots()[:11]:
            flags[anchor] = case
        return cards, flags

    def stop_after_check(reason):
        control(reason)
        if case == "dismissal" or reserve in r.entered:
            raise Observed()

    assert r.prepare()
    anchor = r.starting[1]
    reserve = r.reserves[0]
    r.live_cards = status
    r.bench = stop_after_check
    try:
        r.key("e")
        r.watch()
    except Observed:
        checks = rows("verified")
        assert checks[-1]["free"] != [anchor]
        if case == "injury":
            assert checks[-1]["free"] == [reserve]
        else:
            assert not r.entered and rows("actions")[0]["action"] == "reposition"
    else:
        raise AssertionError("No verified intervention")
    finally:
        r.live_cards = original
        r.bench = control


def scenario(case):
    snapshot = {
        "derry": "ready",
        "friendly": "00",
        "expiry": "17",
        "injury": "17",
        "dismissal": "17",
    }[case]
    start = snapshots / (snapshot + ".1-0")
    before = r.digest(start)
    assert r.digest(source / "Palace.1-0") == handover
    cwd = Path.cwd()
    with tempfile.TemporaryDirectory() as work:
        try:
            print("Testing", case, flush=True)
            r.launch(work, source, start, 18 if snapshot == "17" else 1)
            if case == "derry":
                assert before == handover
                assert r.prepare()
                assert (
                    len(r.L) == 40
                    and r.shape == "541"
                    and not rows("verified")[0]["gaps"]
                )
                assert not [p for p in r.L if p["age"] < 18 and 15 <= p["slot"] <= 20]
                assert (
                    r.screen == "TeamScreen" and not (r.data / "events.jsonl").exists()
                )
            elif case in ("injury", "dismissal"):
                emergency(case)
            else:
                r.advance()
                app = rows("appearances")[0]
                assert set(app["entries"]) == {
                    q["incoming"] for q in rows("changes") if q["status"] == "confirmed"
                }
                assert app["entries"]
                if case == "expiry":
                    assert len(rows("expiry")) == 9
                    assert app["evidence"] == "games counter"
                    assert any(q["accepted"] for q in rows("contract"))
                    assert any(q["reason"] != "offer" for q in rows("expiry"))
                    assert all(
                        q["name"] in r.book["due"]
                        for q in rows("contract")
                        if q["accepted"]
                    )
                else:
                    assert len(app["entries"]) >= 2
                    assert r.shape == "532"
                    # Close the process and resume from the settled checkpoint.
                    r.s.terminate()
                    r.s.wait()
                    r.launch(work, source, start)
                    assert r.book["match"] == 1 and r.n == 2
                    assert r.prepare()
                    assert any(
                        d["reason"] == "rest consecutive starter"
                        for d in rows("selection")[-1]["slots"]
                    )
                    assert set(r.starting) != set(app["starts"])
            assert all(not q.get("unconfirmed") for q in rows("verified"))
            capture(case)
        except Exception:
            print(r.state, *r.z, sep="\n")
            raise
        finally:
            r.s.terminate()
            r.s.wait()
            os.chdir(cwd)
            assert (
                r.digest(start) == before
                and r.digest(source / "Palace.1-0") == handover
            )
    print("PASS", case, flush=True)


if __name__ == "__main__":
    for name in sys.argv[1:] or ["derry", "friendly", "expiry", "dismissal", "injury"]:
        scenario(name)
