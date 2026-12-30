# Who actually played for Palace in 1999/00?

[Match ledger](matches.csv) · [Player ledger](players.csv) · [Reproduce with Python](audit.py) · [Season report](../../season6/README.md)

**Five players started every competitive match. Nine others were eligible for all 37 and never played.** The top eleven by starts accounted for 381 of 407 places (93.6%). The available pool varied between 26 and 30 after excluding unavailable, listed and trial players. Headcount alone cannot tell us whether a reserve was an adequate tactical replacement.

| Changes since previous competitive XI | Occurrences |
| --- | ---: |
| None | 22 |
| One | 11 |
| Two | 3 |

Of the 17 outgoing starts, 13 players were still eligible and four were outside the pool. Eligibility does not establish a deliberate rest. There were 13 substitute appearances in 13 matches. Nobody came on in the other 24.

Gordon, Pitcher, Kanerva, Martyn and Salako started all 37. Vincent spent all 37 in B. Mulville made the bench once and stayed in B for the other 36. Neither played. Jackson spent all 37 in A outside the matchday 14. O’Driscoll had 23 eligible fixtures after signing, 17 bench selections and six entries, with zero starts.

Robert was under 18. He spent 26 competitive weeks in A outside the 14, then entered in only three of his 11 bench selections. That left 34 competitive fixtures without an appearance or the B-list development opportunity. Pick spent 36 in B and started once. See [development mechanics](../../season6/audit.md).

## Which decisions reached the game?

| Policy | Execution evidence |
| --- | --- |
| Opponent scouting and marking | [Match routine](../../season6/manager/coach.py#L356-L373) calls scouting, selection, switches and setup. [Observed assignments](../../season6/data/marks.jsonl) show the opening personal instructions. |
| Youth intake and retention | [Recruitment](../../season6/manager/coach.py#L33-L38) draws trials and shortlists on entry with the old sum. [Settlement](../../season6/manager/play.py#L159-L161) consults that set. The [later profiles](../youth/profiles.py) read historical CSV files only. No live expiry reassessment is connected. |
| Rotation | [Selection](../../season6/manager/coach.py#L69-L101) factors in severe fatigue, some youth bonuses and specific named players, including Pick and Donovan in week 56. It excludes trialists, requires an exact current role and has no consecutive-start history. [Planned substitutions](../../season6/manager/coach.py#L268-L280) wait until 32 or fewer clock units remain in competitive games and block another planned request once used. |
| Free sweeper and 5-4-1 | [Pilot](../sweeper/pilot.py) uses a named XI on a copy and stops before kickoff. The emergency decision function runs in [tests](../sweeper/test_policy.py) only. The [season runner](../../season6/manager/run.py#L28) loads the older coach. |

The later proposals have no competitive record yet. Season seven has not started. Before a live run, verify the expiry review actually changes the contract prompt, confirm a reserve can displace an available regular, check the selected XI and the entrants, and exercise the sweeper recovery path. Keep a reason for repeated starts, especially when a fit deputy is available. Review every unused under-18 in A before confirming the lists.

## Counting rules

From the [fixtures](../../season6/data/fixtures.csv) take 30 league and seven cup matches in order. Skip friendlies and empty weeks. Cross-check all eleven opening cards with the [pre-match roster](../../season6/data/players.csv). Count an appearance when the player's competitive games counter increases between the pre and post snapshots. Check that all starters registered and that each substitute was on the bench. Positions 12–14 count as bench, 15–20 as other A and 21–40 as B. Player ledger location counts include only eligible weeks. No estimate of minutes or credit for an unfulfilled request.
