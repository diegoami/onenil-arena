# Crystal Palace · Season seven manager verification

**2000/01 · Division One · Before the first friendly**

[Manager](manager/run.py) · [Decision rules](manager/decisions.py) · [Desktop scenarios](manager/integration.py) · [Evidence](verification) · [Previous rotation audit](../tactics/rotation/README.md) · [Club plan](../journal/policy.md)

The new runner reached kickoff against Derry City with a full squad and eight individual assignments. It stopped before Play. The actual career remains at the [1999/00 handover](../season6/58.md). All matches below used discarded copies of earlier checkpoints. No results, signings or changes from this rehearsal count towards the career.

## Five desktop checks

| Scenario | What the manager did | Evidence |
| --- | --- | --- |
| Derry City, current handover | Hired eight trialists for 40 occupied places. Moved Robert and Terry to B. Selected 5-4-1, Townsley free behind the four and O’Neill as reserve sweeper. Both opposing full-backs covered. | [Depth](verification/derry/depth.jsonl) · [B list](verification/derry/01-reserves.png) · [Moves](verification/derry/reserve.jsonl) · [Marks](verification/derry/marks.jsonl) |
| Southampton then Port Vale, 1999/00 | Opened in 5-3-2. Confirmed Mullen for Robert, A Patterson for Martyn and Baker for Townsley. Closed the process, restored the checkpoint and selected a 5-4-1 with five different starters. | [Changes](verification/friendly/changes.jsonl) · [Selection reasons](verification/friendly/selection.jsonl) · [Next XI](verification/friendly/02-openXI.png) |
| Derby County, 1999/00 League Cup | Robert started. Mullen entered. Verified both through competitive game counters. Read all nine expiring skill panels, offered three deals and checked the settled roster. | [Games](verification/expiry/appearances.jsonl) · [Expiry decisions](verification/expiry/expiry.jsonl) · [Bids](verification/expiry/offer.jsonl) · [Contracts](verification/expiry/contract.jsonl) |
| Sweeper injury scenario | Requested Townsley for Baker. Patterson covered until the game offered the change. Verified Townsley at sweeper and Patterson back at centre-back. | [Request and confirmation](verification/injury/changes.jsonl) · [Position changes](verification/injury/roles.jsonl) · [Readbacks](verification/injury/verified.jsonl) |
| Sweeper dismissal scenario | Removed Baker from consideration. Cleared Patterson’s old mark, moved him to sweeper and dropped O’Neill into defence. Made no substitution. One opposing player remained free. | [Response](verification/dismissal/actions.jsonl) · [Marking and gap](verification/dismissal/verified.jsonl) |

The two emergency tests supplied a simulated status to the manager while the Derby game was running. The game still had eleven players. The manager used the real keyboard interface for the changes. The tests verify decisions, commands and readbacks. They cannot establish that the game will expose identical controls after a genuine injury or red card. The unmodified season still needs that observation.

![Derry City rehearsal, Palace in 5-4-1](verification/derry/01-openXI.png)

![Townsley’s instructions](verification/derry/01-free.png)

## Which decisions run now?

**Recruitment.** The runner fills permitted vacancies, rotates requests across positions and stores each entry card. On the actual wage prompt it opens the skills view again. Each possible job has two core actions and supporting attributes. The comparison records strengths, limitations, changes and named alternatives. The choice of actions is a coaching judgement. There is no four-bar total or fixed age bonus for youth offers.

A comparison with existing deputies alone found no candidates across the 207 previous trials. The added test asks whether any equally young or younger former trialist matched both core actions and beat at least one. A distinctive pair of nonzero skills can justify a chance. Nineteen passed at least one route in a retrospective check, including Harrington and Saddler. This uses the same cohort for comparison and evaluation. It measures the policy’s selectivity only. It cannot predict future success.

**A decision that changed.** In the original season Palace passed on 17-year-old goalkeeper Brockwell. In the rehearsal his stopping and handling were both 8, behind A Patterson’s 10 and 9. None of the twelve other keepers in the comparison matched both and beat one. The manager offered £132 per week and verified acceptance. Mills signed for £198 and Donovan for £200 in this test. [Brockwell’s prompt](verification/expiry/18-expiry.png) · [Skill panel](verification/expiry/18-skills.png) · [Historical trials](../season6/data/trials.csv)

**Capacity and money.** Listed players still occupy places. The manager protects three rotating trial slots, allows up to £400 weekly per youth, reserves £240,000 for operations and initially sets aside £85,000 for outstanding charges. It budgets for other offers in the same round. These are adjustable club policies. The runner scans both transfer lists and searches every fourth week. Bids, senior renewals, sales, staff and unfamiliar prompts remain supervised. Check commitments at the desk before authorising spending.

**Playing time.** History records actual entries, starts, consecutive starts, energy and fitness. New senior signings enter the opportunity queue within two fixtures and retained trialists within four. These are targets. Injuries, competition for a place and suitable roles can delay a start. The manager reviews overdue cases every four matches. It considers rest after four consecutive starts in competitive selection, sooner in friendlies. It returns surplus under-18s to B when an adult can swap. Trialists can play in friendlies. A substitute request remains uncredited until both names change on the board. The Southampton to Port Vale changes include a formation change as well as rotation.

**Tactics.** The opponent determines whether seven or eight markers are needed. The manager reserves a sweeper, goalkeeper and attacking replacement. It checks the team setting, sweeper, personal orders and targets at kickoff and at watched reviews. Passing, pressing and attacking intent can change while chasing. A coverage gap is recorded separately from an unverified command. In the dismissal rehearsal seven markers covered eight eligible opponents as far as possible. During testing a converted centre-back retained his old mark. The runner now explicitly clears it before moving him back.

## Running and reviewing

Use Python 3 with Pillow, Rust and the [pinned game checkout and game assets](../season6/method.md). Set ONENIL_ROOT to the game checkout and CARGO_TARGET_DIR to an absolute writable build directory. Run from crystal-palace. The Rust [keyboard bridge](manager/bridge7.rs) adds the squad position keys. The [desktop routines](manager/desktop.py) use the archived panel reader and pairing helpers. The runner also imports the [role definitions](../tactics/youth/profiles.py) and [sweeper checks](../tactics/sweeper/policy.py).

```sh
python -B -m unittest discover -s season7/manager -v
python -B season7/manager/build.py
python -B season7/manager/integration.py
python -B season7/manager/run.py
```

The first command uses public evidence only. The desktop suite requires the private Palace directory in private/six and the ready, 00 and 17 checkpoints in private/sixth. It rewrites scenario evidence. Results and offered wages can vary. The last command opens the supervised desk in private/seven. Its default advances zero weeks. Use advance() in that session for one week, desk() to inspect a stop and finish() after resolving a settlement prompt. Keep the process open if an exception needs attention. Automatic resume is supported at settled checkpoints only. Keep assertions enabled.

The saved handover SHA-256 before and after the suite was `32821c5acf0c9863f3417742e69e5f0f78865dc593a818122d9273519f2e50a8`. No save files are in the public evidence.
