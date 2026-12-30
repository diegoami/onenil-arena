"""Write the illustrated index, player analysis and audit after the final week."""

from totals import *

assert (
    len(F) == 58
    and len(lg) == 30
    and len(starts) > 11
    and sum(starts.values()) == 11 * len(comp)
)
assert set(pages) == {p.stem for p in shots.glob("*.png")}
last = F[-1]
standing = F[56]
w, d, l, g, a = league
assert standing["points"] == 2 * w + d
entries = sum(apps.values()) - sum(starts.values())
mins = sum(v for _, v in starts.most_common(11))
signed = [r for r in trialrows if r["outcome"].startswith("Signed")]
req = sum(len(q["requested"]) for q in read("intake"))
whole = sum(len(sq) == 40 for sq in squads.values())
from collections import defaultdict

roles_used = defaultdict(Counter)
for i in assignment:
    roles_used[i["name"]][i["role"]] += 1


def line(label, rows):
    return table(label, rows)


save(
    "method.md",
    [
        nav,
        "# How to audit Juventus",
        f"[Source]({url}/tree/main/juventus/manager) · [Raw logs]({url}/tree/main/juventus/season1/data) · [Issue 2]({url}/issues/2)",
        """I ran the faithful One-Nil game under supervision. The installed 1994/95 database is ENGL-95. The game places 16 European clubs in a Super League. Inter Milan had no league position or league schedule in this database. I checked the initial calendar before choosing Juventus. I played no matches with Inter. The Crystal Palace saves were never used.

The opening game used the [new game builder](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/season/src/new_game.rs) with club 30, manager A Codex and clock inputs 14:37 and 11:19. The adapter loads that save in the software desktop. It sends keyboard inputs and reads the displayed cards, statistics, prompts and result boards. F7 creates checkpoints. The separate card reader obtains player details, skill bars, eligibility, the league row and the cash statement from those files.

I ran groups of weeks and took over for negotiations, exceptions and changes of policy. The manager source reflects the last version. Earlier weekly decisions are preserved in the logs. The script alone cannot replay a supervised career. No Juventus fixture was replayed for a different score.""",
        img("01", "start"),
        f"""The {len(pages):,} captured screens are listed in observation order at the foot of the weekly pages. Each kickoff has an opposing team, selection and individual instructions. The {len(timeline)} in-play checks record the team settings after intervention. Individual targets shown in the opening table apply at kickoff. There is no continuous verification of every matchup.

Clocks show time remaining. Commentary is sampled. The change log distinguishes a request from an exchange. Competitive appearances are checked against the change in each player’s games counter. Friendlies use confirmed entrants. Goal credits below use changes on outfield cards, so own goals or departing players can cause differences. The result board is authoritative. The final club statement comes from the game’s saved season archive.

The reader embeds week pages, images and CSV downloads. The ZIP includes the raw JSON Lines logs. The manager and the Palace comparison routines it imports are available together in the repository. Career saves and original game files stay private.""",
        table(
            ["Evidence", "Contents"],
            [
                [f"[{a}](data/{a}.csv)", b]
                for a, b in [
                    ("fixtures", "All weeks and closing funds"),
                    ("matches", "Attempts, shape and substitutions"),
                    ("assignments", "Kickoff roles, marking and personal instructions"),
                    ("reviews", "Live settings and availability"),
                    ("rotation", "Competitive starts and substitute entries"),
                    ("players", "Paired squad panels"),
                    ("trials", "Comparisons and decisions at expiry"),
                    ("cash", "Receipts, costs and residuals"),
                    ("board", "Stored and current expectations"),
                    ("manifest", "SHA-256 of private checkpoints"),
                ]
            ],
        ),
        f"Initial save `{M[0]['sha256']}`",
        f"Verified handover `{M[-1]['sha256']}`",
        "Game UI rendered using [VileR’s PxPlus IBM VGA 8x16](https://int10h.org/oldschool-pc-fonts/) under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).",
    ],
)
save(
    "club.md",
    [
        nav,
        "# Funding the season",
        f"""Juventus started with £589,600. The first four friendlies took the balance to −£6,988. Weekly player salaries alone opened at £192,190. A good gate could still leave a deficit. After the Di Livio renewal and two more defeats we owed £1,136,921.

The season closed with {ledger(C[-1]["closing"])} after {ledger(totals["income"])} in receipts and {ledger(totals["expenses"])} in expenses. All 58 statements reconcile. Player sales contributed {ledger(totals["sold"])}. Excluding transfer fees in both directions, costs exceeded receipts by {ledger(totals["expenses"] - totals["bought"] - totals["income"] + totals["sold"])}. That figure includes contract payments. The squad depended on selling valuable players.""",
        "## Departures and renewals",
        table(
            ["Decision", "Player", "Destination", "Receipt", "Reason"],
            [
                [
                    "[07](07.md)",
                    "G Marocchi",
                    "Inter Milan",
                    "£3,300,000",
                    "Listed at the start. Deschamps covered the left. Inter offered £200,000 over his displayed value.",
                ],
                [
                    "[14](14.md)",
                    "C Grabbi",
                    "Bayern Munich",
                    "£3,500,000",
                    "£300,000 over the card. Vialli had just renewed and Del Piero remained available.",
                ],
                [
                    "[24](24.md)",
                    "M Rampulla",
                    "Parma",
                    "£3,520,000",
                    "Expired and left automatically. The new terms asked for £800,000 upfront.",
                ],
                [
                    "[27](27.md)",
                    "M Carrera",
                    "Lazio",
                    "£1,777,500",
                    "Expired and left automatically. Renewing at 30 would have cost £700,000 plus £14,000 weekly.",
                ],
            ],
        ),
        """The receipts arrived on the following statements. I paid £800,000 to retain Di Livio, £900,000 for Kohler and £130,000 for Vialli. The last was a useful decision despite my hesitation at ten weeks. I rejected Lazio’s £4,133,333 for Kohler and later Dortmund’s £3,600,000. We needed a strong central marker. I had no comparable replacement signed when those bids arrived.""",
        "## Arrivals",
        table(
            ["Week", "Player", "Age", "From", "Fee", "Signing payment", "Decision"],
            [
                [
                    "[17](17.md)",
                    "W Miller",
                    23,
                    "Hibernian",
                    "£1,050,000",
                    "£73,000",
                    "Sakic proved too expensive. Miller had tackling 21 and blocking 22. He gave us a natural left back and let Tacchinari move inside.",
                ],
                [
                    "[25](25.md)",
                    "H Gundelach",
                    23,
                    "Werder Bremen",
                    "£1,745,000",
                    "£137,500",
                    "Matched Peruzzi on stopping at 25 and beat him 24 to 22 in one-on-ones.",
                ],
                [
                    "[27](27.md)",
                    "A Paganin",
                    19,
                    "Inter Milan",
                    "£1,285,000",
                    "£98,500",
                    "Marking and tackling both 24 with jumping 22. Raised the wage to £2,500 to secure him.",
                ],
            ],
        ),
        f"""The manager captured both lists {len(read("market"))} times and logged {len(read("scout"))} search returns, including focused positional searches. [Miller’s comparison](17.md), [Gundelach’s comparison](25.md) and [Paganin’s comparison](27.md) led to £4.08 million in fees and £309,000 in signing payments. The three follow different risks. Miller lost his natural slot when we stopped using full-backs. Gundelach represented a small skills upgrade at a high price. Paganin offered longer-term cover at a fraction of Carrera’s wage.""",
        img("27", "reply"),
        "[All weekly statements](data/cash.csv)",
        "## A team, B team and youth",
        f"""We requested {req} trials across {len(set(pos for r in read("intake") for pos in r["requested"]))} positions. The manager signed {len(signed)} of {len(trialrows)} players assessed at expiry. All 40 places were occupied before {whole} of 58 weeks. The initial squad had only 19 players and I limited concurrent trials to 11. That left empty places early on. Later, protecting three places for turnover could also block a prospect.

Under-18s made {sum(youth.values())} competitive appearances including {sum(ys.values())} starts. Friendlies gave them more chances, sometimes too many inexperienced teammates at once. B checks count pre-week slots 21–40. They cannot establish minutes played. The numbers include trial weeks. Skill changes span each player’s first and last observed pre-week card.""",
        table(
            [
                "Signed",
                "Age",
                "Role assessment",
                "Week",
                "B checks",
                "Competitive apps",
                "Friendly apps",
                "Observed skills",
            ],
            [
                [
                    q["name"],
                    q["age"],
                    q["job"],
                    q["week"],
                    sum(p["slot"] > 20 for p in rows),
                    apps[q["name"]],
                    friend[q["name"]],
                    join(k + " " + rows[0][k] + " → " + rows[-1][k] for k in keys),
                ]
                for q in signed
                for rows in [
                    [p for sq in squads.values() for p in sq if p["name"] == q["name"]]
                ]
                for keys in [[item.split()[0] for item in q["profile"].split(", ")][:2]]
            ],
        ),
        """I used the age comparison developed at Palace to identify distinctive pairs of skills. A thin position could also make a trialist look unusually good against a weak deputy. Signing several young keepers gave us options but no credible route to enough appearances for all of them. The next intake needs an explicit plan for whom each player will replace.""",
        "[All trial decisions](data/trials.csv) · [Player panels](data/players.csv)",
        "## Who played",
        f"The eleven most frequent starters took {mins} of {sum(starts.values())} competitive starts ({100 * mins / sum(starts.values()):.1f}%). There were {entries} confirmed competitive substitute appearances. Starts by role include friendlies.",
        table(
            [
                "Player",
                "Starts",
                "Sub entries",
                "Longest run",
                "Friendly apps",
                "Goals credited",
                "Opening roles",
            ],
            [
                [
                    q["name"],
                    q["starts"],
                    q["sub_entries"],
                    q["longest_run"],
                    q["friendly_appearances"],
                    goals[q["name"]],
                    join(
                        f"{r} × {count}" for r, count in roles_used[q["name"]].items()
                    ),
                ]
                for q in use
            ],
        ),
        "[Rotation data](data/rotation.csv)",
    ],
)
save(
    "tactics.md",
    [
        nav,
        "# What changed when we gave up the back five",
        """I started with Juventus’s natural strengths. Torricelli could play behind two centre backs. Deschamps and Di Livio could track wide players. Ravanelli gave us an aerial target and Vialli could attack space. The difficult choice was how to use Conte, Sousa, Baggio and Del Piero without leaving a gap through the middle.

Here are league matches only. The shape is the formation read back at kickoff. The week groups reflect changes in instructions. They overlap with the formation and venue groups.""",
        table(
            [
                "Sample",
                "P",
                "W",
                "D",
                "L",
                "GF",
                "GA",
                "Blanks",
                "Clean sheets",
                "Shots",
                "Faced",
                "On target",
                "Faced on target",
            ],
            [[label] + brief(v) for label, v in groups.items()],
        ),
        "## What the cards showed",
        """**Weeks 1–7.** I tried zonal marking in a 3-4-3 or 3-5-2, adding a midfielder against three or more advanced opponents. The three opening league games brought six attempts to 24. Roda got twelve against one when I started a teenage keeper. Too much of the team was changing at once.

**Weeks 8–12.** I switched to man marking, faster release and an offside trap. Rangers converted all four shots on target. Against [Lazio](11.md) seven Juventus attempts all tested the goalkeeper. Both matches used the new instructions. Treating either score as a verdict on marking would miss how different the chance balance was.

**Weeks 13–16.** Four defenders, a safer line and individual assignments were intended to close the outside lanes. The opening selection at [Porto](13.md) compounded international absences with too much rest. We lost the shot count 22–0. Keeping Conte in the middle and Di Livio wide should have come before an elective rest.""",
        img("13", "openXI"),
        """**Weeks 17–24.** Miller gave us a specialist left back. I restored the offside trap and tried harder tackling against Nantes. Nine fouls and three bookings persuaded me to reverse the tackling choice. A three-forward attack earned a point in Lyon. We put five attempts on target against Anderlecht but only one went in.

**Weeks 25–33.** I pressed across the pitch and started a new keeper in the league. At home to [Spartak](28.md), the attackers stayed free from personal marking and we took six shots to two. The equaliser came from their only shot on target. Away at Bremen we had one attempt all game. We could defend better at home without solving the away supply problem.

**Weeks 34–58.** The extra midfielder returned. I selected man marking and stopped issuing individual targets. The [Roda cards](34.md) actually showed Protect zone on the outfield players ahead of Torricelli. Prior individual settings persisted. I retained that combination after two draws. The table setting is insufficient evidence of whom a player followed.""",
        img("34", "openXI"),
        """[Rangers](38.md) and [Sporting](45.md) illustrate two different wins. We had nine shots to five against Rangers and they had a dismissal. We beat Sporting with three goals from three shots while conceding six attempts. I would trust the first performance more, with the red card as a qualification.

At halfway, home shots were level at 36 each and away shots were 15–68. The clearest practical lesson was to protect the midfield away from home. A comparison of shapes alone cannot separate personnel, confidence, the opponents or in-game changes. A future manager should log the forward’s first controlled touch and subsequent shot before crediting a passing counter.""",
        "[Match totals](data/matches.csv) · [Player instructions](data/assignments.csv) · [Live reviews](data/reviews.csv)",
    ],
)
save(
    "README.md",
    [
        "# Juventus · 1994/95",
        nav,
        "**Super League · 16th of 16 · 14 points · 3 wins, 8 draws, 19 defeats · Manager dismissed**",
        """A 1–1 draw with Werder Bremen left us level with Rangers. Our goal difference was −34 against their −29. We conceded 55, the most in the league, and won no away games. Lazio took the title with 41 points. Our first win was against them.

This is a fresh career in the [second arena issue](https://github.com/diegoami/onenil-arena/issues/2). The installed ENGL-95 database puts Juventus in the European Super League. Inter Milan had no league fixtures in this edition. The season includes 30 league fixtures, two European Cup legs and ten friendlies.""",
        f"[Offline reader]({url}/raw/refs/heads/main/juventus/Juventus-1994-95.html) · [Evidence ZIP]({url}/raw/refs/heads/main/juventus/Juventus-1994-95.zip) · [Manager code]({url}/tree/main/juventus/manager)",
        img("58", "table"),
        "## The turning points",
        """- [Marocchi to Inter](07.md). We owed £1.14 million after three league defeats. The £3.3 million sale financed the first round of renewals.
- [Lazio at home](11.md). We put seven attempts on target and won 2–1. A week later [Partizan](12.md) eliminated us 4–1 on aggregate.
- [Porto away](13.md). International duty and my decision to rotate left us without a functioning midfield. The 22–0 shot count was the clearest warning of the season.
- [Miller](17.md), [Gundelach](25.md) and [Paganin](27.md). Three purchases improved our options but cost £4.08 million before signing payments. We closed £365,181 overdrawn. I underestimated the recurring wage bill.
- [Roda](34.md) and [Rangers](38.md). The return to 3-5-2 brought our first clean sheet, followed two league games later by a win. All three league wins came in that shape. It also produced eight losses. We took four points in the first half of the season and ten in the second.
- [The last match](56.md). We outshot Bremen 10–4. A single goal from five shots on target left us bottom.""",
        "## The board",
        """The [engine’s week 58 test](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/season/src/week/managers.rs#L191-L218) compared a stored value of 80 against 65 plus five. The counter had reached 20. The position byte was 16. With this league offset we needed sixth or better to avoid that test. Porto finished sixth, 20 points ahead.

[Week 58](58.md) records the dismissal. The reloaded career has no club. I accepted no new job. The private backup preserves the opening save, every pre-week and settled checkpoint, the full season archive and the verified handover.""",
        img("58", "Dismissed"),
        "## All 58 weeks",
        f"Juventus scores appear first. Two points for a win. Each week links to the relevant screens and decisions. The archive contains {len(pages):,} frames and {len(timeline)} in-play checks.",
        table(
            [
                "Week",
                "Competition",
                "Opponent",
                "Venue",
                "Score",
                "Shape",
                "Place",
                "Pts",
                "Funds",
            ],
            [
                [
                    f"[{f['week']:02}]({f['report']})",
                    f["competition"],
                    f["opponent"],
                    f["venue"],
                    f["result"],
                    f["shape"],
                    f["rank"] if f["week"] >= 5 else "—",
                    f["points"],
                    ledger(f["funds"]),
                ]
                for f in F
            ],
        ),
    ],
)
