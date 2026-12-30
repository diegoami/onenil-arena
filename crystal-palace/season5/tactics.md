[Season index](README.md)

# How the opponent affected our decisions

| Situation | Seen | Tried | Still set at last check | Weeks tried |
| --- | --- | --- | --- | --- |
| Trap → half pitch | 38 | 38 | 23/38 | [01](01.md), [03](03.md), [04](04.md), [05](05.md), [06](06.md), [07](07.md), [08](08.md), [09](09.md), [11](11.md), [13](13.md), [14](14.md), [15](15.md), [16](16.md), [17](17.md), [20](20.md), [21](21.md), [23](23.md), [24](24.md), [26](26.md), [28](28.md), [29](29.md), [30](30.md), [32](32.md), [34](34.md), [35](35.md), [36](36.md), [38](38.md), [40](40.md), [41](41.md), [42](42.md), [44](44.md), [45](45.md), [47](47.md), [50](50.md), [52](52.md), [54](54.md), [55](55.md), [56](56.md) |
| Full pitch → long | 12 | 11 | 5/11 | [01](01.md), [03](03.md), [11](11.md), [17](17.md), [21](21.md), [24](24.md), [25](25.md), [40](40.md), [47](47.md), [50](50.md), [52](52.md) |
| Sag → short and push | 26 | 15 | 0/15 | [04](04.md), [06](06.md), [13](13.md), [14](14.md), [15](15.md), [19](19.md), [20](20.md), [26](26.md), [34](34.md), [35](35.md), [41](41.md), [42](42.md), [44](44.md), [49](49.md), [54](54.md) |
| Long → five backs | 21 | 19 | — | [01](01.md), [03](03.md), [06](06.md), [11](11.md), [13](13.md), [14](14.md), [17](17.md), [19](19.md), [20](20.md), [21](21.md), [25](25.md), [29](29.md), [34](34.md), [40](40.md), [42](42.md), [47](47.md), [49](49.md), [50](50.md), [52](52.md) |
| Man → two strikers | 32 | 13 | — | [05](05.md), [07](07.md), [08](08.md), [09](09.md), [16](16.md), [23](23.md), [28](28.md), [30](30.md), [32](32.md), [36](36.md), [38](38.md), [45](45.md), [56](56.md) |
| Stand ground → long or quick | 16 | 16 | 16/16 | [02](02.md), [05](05.md), [07](07.md), [08](08.md), [09](09.md), [16](16.md), [23](23.md), [28](28.md), [29](29.md), [30](30.md), [32](32.md), [36](36.md), [38](38.md), [45](45.md), [55](55.md), [56](56.md) |
| Zone → two wide posts | 10 | 6 | — | [04](04.md), [15](15.md), [26](26.md), [35](35.md), [44](44.md), [54](54.md) |

These are overlapping opportunities across all fixtures, including friendlies. The denominator is the actual kickoff board. The coach prepared against the desk preview. A trial means the relevant settings were visible, even if a different cue led to the same decision. The first four rows with a switch test use the last accessible bench as a second observation. A setting could change and come back. Shape and role tests have no equivalent persistence count. Wide posts are a rough indicator of width, not proof of an overload. The two-striker count uses logged attempts. A missing situation had no recorded opportunity.

The conflict that mattered most was full pressure with a deep defensive line. I chose early release over a patient approach there. With room in front and no full press I preferred shorter passes and pushed runners up. Against a trap I started with half-pitch pursuit. It changes where Palace chase, with no evidence of directly switching off the trap. If behind late I was prepared to press higher. Personal P flags can override a team switch. Look at [Bolton](01.md) for a failed opening and [Barnsley](09.md) for a case with apparently better service.

## Coverage in practice

| Test | Agreement |
| --- | --- |
| [Requested mark to immediate panel](data/assignments.csv) | 399 of 399 observed, 0 unknown |
| Requested mark to first live check | 397 of 397 observed, 2 unknown |
| [Live repair to reopened panel](data/repairs.csv) | 52 of 52 observed, 0 unknown |
| Repair to next check | 30 of 30 observed, 22 unknown |
| [Switch response to next inspection](data/switches.csv) | 60 of 60 observed, 6 unknown |

This includes explicit Protect zone instructions. Matching text cannot show whether a defender stayed close enough in play. Where a player or later check is absent the corresponding observation is unknown. Of 66 edited rows, 66 changed displayed text immediately.

Automatic marking is cheap to apply but may attach a forward. A single danger man leaves too much of the next pass free. Full zone avoids pursuing an opponent out of position. This run chose broad custom coverage, so it cannot rank the four alternatives by performance. The deliberate gap against Bolton left Crouch without a marker. A sweeper released to pick him up would also sacrifice cover. For the next manager, price a free holding midfielder’s passing and shooting before automatically leaving him alone.

## Three ideas specific to the game

1. **Change the opponent's assignments through our own post.** Compute its likely automatic map twice, changing a centre forward to striker. Use the second if the uncovered role scores outweigh the cost. There were 13 requests. Inspect the second opponent panels. A position can persist into the next week, which is why the manager restores it before selecting. A newly free player may still receive very little service.
2. **Rebuild the map after a re-sort.** Player names matter more than slot numbers after a swap. At [Ipswich](23.md) Myers needed French and Gordon needed Johnson. At [Brentford](29.md) a change in shape forced four repairs. Check the opposing bench even when no more Palace changes are intended. There were 0 logged repeat-scorer swaps. That rule needs better scorer identification before relying on it.
3. **Request early, verify twice.** A request and a substitution opportunity are different states. At Bolton we waited through a change in score. Select a like-for-like replacement in advance, keep injury cover, reopen the squad and check who actually entered. At Brentford the more useful action was to move to one striker. A blanket insistence on matching posts misses opportunities for minutes.

There were 62 drought warnings, potentially several for a single spell. The clock uses sampled commentary and can miss a shot. The coach also lacks a reliable response to a second long drought after the one permitted passing reversal. Booked rival full-backs, keeper weakness, fatigue and actual aerial matchups deserve explicit reranking. We recorded more card data than we used. Set pieces, neutral finals and shorthanded formations need dedicated tests. No separate training scheduler was found.

## What to test next

First require an uninterrupted season including departures, injury-only stops and rollover. Run independent careers from equivalent starting conditions, preserving every result. Start with the [existing baseline](https://github.com/diegoami/onenil-arena/tree/main/crystal-palace/season4). Compare auto against broad, one and zone while holding selection fixed. Then vary release and pass length within stand-ground and full-pressure strata. Separately test shape, then live interventions. Predefine league points, shot and on-target margins, conceded chances, unavailable weeks and youth appearances. Record failed changes as well as successes. Report career-level uncertainty and comparable opposition, with friendly and cup results separate. This season supplies no causal win-rate estimate.
