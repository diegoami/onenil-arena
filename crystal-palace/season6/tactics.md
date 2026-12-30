[Season index](README.md)

# Why Palace struggled to create chances

| Weeks | League games | Points | Goals | Attempts | On target |
| --- | --- | --- | --- | --- | --- |
| 01–12 | 5 | 2 | 2–6 | 9–26 | 4–18 |
| 13–22 | 6 | 3 | 2–11 | 14–44 | 6–28 |
| 23–32 | 5 | 2 | 6–12 | 18–22 | 15–19 |
| 33–46 | 7 | 2 | 2–17 | 19–47 | 10–36 |
| 47–56 | 7 | 4 | 6–11 | 33–43 | 22–25 |

Palace first. The five periods follow changes to the manager, not a random allocation of tactics. A fixture list that puts Manchester United and Blackburn together can make a policy look worse. The League Cup and FA Cup are excluded above.

## What we could see before kickoff

| Unit | Behind in league previews | Mean Palace minus opponent |
| --- | --- | --- |
| Keeper | 22 | -7.3 |
| Defence | 26 | -12.3 |
| Midfield | 25 | -9.6 |
| Attack | 29 | -12.8 |

[Unit comparisons and attempts](data/units.csv) · [Player bars](data/players.csv) · [Opponent previews](data/scouting.jsonl)

I rescored both sides’ visible cards on a common scale for this review. Each keeper gets stopping, one-on-one, handling and penalty stopping. Defenders get tackling, blocking, marking and jumping. Midfielders including wingers get short passing, crossing, dribbling and touch. Forwards get space, power, accuracy and heading accuracy. Each unit is an average. These are descriptive four-bar sums. They ignore formation interactions and personal instructions and differ from the position-specific scores used at selection.

Look at [Derby in the cup](18.md) between [Manchester United](17.md) and [Blackburn](19.md). The two league opponents allowed just one attempt between them. The 4-5-1 stranded our centre forward and even a return to two up front at [Spurs](21.md) generated nothing. In contrast we created eight attempts against Derby. Treating the cup wins as evidence the league attack was fixed would have been a mistake.

## Decisions and alternatives

| Situation | Seen | Tried | Still set at last check | Weeks tried |
| --- | --- | --- | --- | --- |
| Trap → half pitch | 32 | 20 | 5/20 | [01](01.md), [02](02.md), [05](05.md), [06](06.md), [07](07.md), [08](08.md), [09](09.md), [11](11.md), [13](13.md), [14](14.md), [16](16.md), [18](18.md), [19](19.md), [21](21.md), [42](42.md), [49](49.md), [50](50.md), [52](52.md), [55](55.md), [56](56.md) |
| Sag → short and push | 29 | 23 | 0/23 | [01](01.md), [05](05.md), [06](06.md), [09](09.md), [13](13.md), [14](14.md), [15](15.md), [16](16.md), [20](20.md), [21](21.md), [24](24.md), [25](25.md), [28](28.md), [30](30.md), [34](34.md), [35](35.md), [38](38.md), [42](42.md), [44](44.md), [50](50.md), [52](52.md), [55](55.md), [56](56.md) |
| Long → five backs | 26 | 0 | — |  |
| Man → two strikers | 18 | 4 | — | [08](08.md), [11](11.md), [23](23.md), [40](40.md) |
| Full pitch → long | 16 | 10 | 1/10 | [02](02.md), [03](03.md), [07](07.md), [17](17.md), [18](18.md), [26](26.md), [29](29.md), [36](36.md), [47](47.md), [54](54.md) |
| Stand ground → long or quick | 13 | 13 | 13/13 | [04](04.md), [08](08.md), [11](11.md), [17](17.md), [19](19.md), [23](23.md), [26](26.md), [32](32.md), [40](40.md), [45](45.md), [47](47.md), [49](49.md), [54](54.md) |
| Zone → two wide posts | 24 | 24 | — | [05](05.md), [06](06.md), [07](07.md), [09](09.md), [16](16.md), [17](17.md), [19](19.md), [24](24.md), [25](25.md), [26](26.md), [28](28.md), [30](30.md), [32](32.md), [34](34.md), [35](35.md), [36](36.md), [38](38.md), [45](45.md), [47](47.md), [49](49.md), [52](52.md), [54](54.md), [55](55.md), [56](56.md) |

The count uses actual opposing settings at kickoff. Our plan was made against the earlier team preview. Tries are matching visible settings even when two cues pointed in the same direction. Only the four instruction tests have a comparable final observation. The last check can hide an intermediate change. Wide posts count wingers and wide midfielders, a proxy for an overload. Two strikers counts proposed role changes where the predicted map benefited, not every natural two-striker team.

1. **Who covers a runner?** The solver assigns unique players while reserving the forwards. Automatic can tie up a finisher. One marker would release more players but leave creators free. Zone avoids tracking an attacker out of position. We favoured broad marking throughout. That provides no causal comparison against zone. At Blackburn, reassigning Rush after he scored twice was too late. Repeated requests logged for the same player should count only when a new pairing was actually submitted.
2. **Where does the extra player come from?** The first version protected defenders by slot and missed Townsley at two. From [week 13](13.md) I checked the actual role and allowed Pitcher forward only against a side without a left winger and with adequate crossing. At [Wednesday](15.md) he stayed back in the first league win. [Personal setting checks](data/positions.csv) show what survived. It was possible to create ten attempts without the overlap.
3. **How high should we compete?** Early on, a full press or stand ground favoured long release, and we limited pursuit against the trap. From [week 23](23.md) we challenged zonal teams and advanced short-passing sides higher and tried our own trap behind pressure or against direct passes. Attempts improved initially. [Liverpool in the cup](25.md) was a defensible defeat, six on target after none in the first meeting. The high line also left us exposed. At [Newcastle](40.md) we allowed ten on target. I left this policy in place too long.
4. **Can we protect the centre while getting closer to the ball?** For the final seven league games, stand ground and a safer line replaced the trap. We restored half pitch against the trap, stopped overlapping and tried harder tackling, subject to personal locks. [United](47.md) was the first home league win. Five of our six attempts came before half-time. A passing change at the break based on a drought after an early lead was questionable even in victory.

## Did the game accept the changes?

| Check | Agreement |
| --- | --- |
| [Opening request to panel](data/assignments.csv) | 420 of 420 observed, 0 unknown |
| Opening request to first live check | 409 of 410 observed, 10 unknown |
| [Live repair to reopened panel](data/repairs.csv) | 58 of 64 observed, 0 unknown |
| Repair to next check | 37 of 41 observed, 23 unknown |
| [Switch to next check](data/switches.csv) | 56 of 56 observed, 9 unknown |

This includes explicit Protect zone. No later panel means unknown. A named mark still showing does not establish that the defender reached his opponent. We found 131 sampled drought warnings, sometimes more than one per spell. Commentary is incomplete, and a missed shot can cause a needless change. The normal substitution rule now resists large skill downgrades within one goal, but an injury or missed opportunity still needs independent attention.

Before a large experiment, automate the remaining contract, market, injury and retirement exceptions and prove an uninterrupted career. Then compare independent careers against the [previous policy](https://github.com/diegoami/onenil-arena/blob/main/crystal-palace/season5/policy.md). Vary marking first, then passing, formation and live responses separately. Hold recruitment rules and starting conditions constant, count failed interventions and compare league points, shot margins, injuries and minutes proxies across careers. One promoted season cannot isolate a tactical effect.

## The missed checks

The [repair ledger](data/repairs.csv) contains six immediate mismatches. Five came from the same mistake in [week 34](34.md). The manager tried to give Thomas back to O’Neill, whose post-match panel showed injury. The panel kept saying Protect zone. Repeating the same request consumed opportunities to transfer the duty to someone else. The sixth came in [the win at Blackburn](49.md). Pitcher still showed Le Saux when asked for Wilcox. A result-only review would have missed it. At [Leeds](52.md) Kanerva also showed Protect zone at first live inspection after the opening Steed request.

The [position log](data/positions.csv) separately checks Pitcher and Townsley. Their first readable movement instructions agreed with the setup. Distinguish position from marking. An explicit stay-back order is no guarantee of a successful individual assignment.

