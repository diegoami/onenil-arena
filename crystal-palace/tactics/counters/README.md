# How to free a player by changing somebody else’s role

[Manager plan](../../journal/policy.md) · [Automatic marking](../README.md) · [All comparisons](comparison.csv) · [Player panels](panels.csv) · [Verification](check.py)

**Before changing formation, check who the opposition has assigned to your best creator.** Against Newcastle, changing Armstrong from centre-forward to striker pulled Hottiger off Newman. Against Sheffield Wednesday the same instruction cost Salako his freedom.

## A controlled pre-match experiment

At each of the 43 Palace fixtures from 1997/98 I opened three isolated copies of the pre-match checkpoint. I kept all 22 starters, their slots, the displayed formation and both teams’ tactical switches fixed. The original front pair was a centre-forward in slot 10 and a striker in slot 11. I changed one position at a time through the match squad screen. I read both sides’ ten outfield panels after returning to the team screen. No fixture was kicked off or saved.

| Opposing setup | Fixtures | Different opponent assignments with two strikers | With two centre-forwards |
| --- | ---: | ---: | ---: |
| Man-to-man, one CB | 13 | 13 | 0 |
| Man-to-man, two CBs | 10 | 0 | 0 |
| Zonal | 20 | 0 | 0 |

All 13 one-CB opponents also had a sweeper and both full-backs. This is a result for these lineups. Repeated opponents and ten distinct man-to-man role patterns limit generalisation. Zonal players can still defend locally. The table counts changed **named targets**, excluding changes to the symbol beside the same name.

### Why the change works

The [pairing routine](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/season/src/week/marking.rs#L95) processes CF and ST together, scanning backwards. Each gets a chance at a CB before fallback assignments. Slot 11 claims the sole CB. The unpaired CF then prefers LB, while an unpaired ST prefers RB. This changes which full-back is available for the next band of targets. With two CBs both forwards get one immediately. Switching only slot 11 to CF leaves slot 10 as a CF, so the fallback side stays the same here.

| Week 11, Newcastle | [CF + ST](11-CF-team.png) | [ST + ST](11-ST-team.png) | [CF + CF](11-CC-team.png) |
| --- | --- | --- | --- |
| Beresford, LB | [Armstrong](11-CF-4.png) | [Salako](11-ST-4.png) | [Armstrong](11-CC-4.png) |
| Hottiger, RB | [Newman](11-CF-5.png) | [Armstrong](11-ST-5.png) | [Newman](11-CC-5.png) |
| Clark, LM | [Salako](11-CF-7.png) | [Lynch](11-ST-7.png) | [Salako](11-CC-7.png) |

Newman had no fixed marker in the middle column. This happened against Ipswich, Newcastle three times and Honved away. At home to Honved it was Vernon who lost his marker. Across all 43 fixtures, the two-striker switch freed a midfielder or winger six times, newly marked one twice and did neither in 35. Other assignments could still change.

### When to keep the original pair

In week 30, Sheffield Wednesday had a defensive midfielder on Newman. Switching to two strikers took [Atherton off Preece](30-CF-5.png) and [onto Armstrong](30-ST-5.png). That left [Ingesson, originally on Armstrong](30-CF-4.png), [free to pick up Salako](30-ST-4.png). Newman still had a marker. The same happened in week 56. Keep CF + ST if the priority is an unassigned Salako. Against Manchester City in week 16, both Newman and Salako already lacked fixed markers. Switching bought no further coverage advantage.

**Check your own assignments too.** Two strikers changed Palace’s named targets in 11 fixtures. Two centre-forwards changed them in 16, even though no opponent changed targets. Recheck personal locks, coverage and the forward’s suitability for the new role. A changed assignment alone says nothing about shooting, movement or results.

## Another counter hidden by the team screen

Across 430 opposing outfield starters in the original configurations, 72 had positioning different from their team setting, 38 had different tackling and 13 had different tempo. None differed on passing distance. These counts overlap. Newcastle in week 11 showed keep the ball and go in hard, but Tomka passed quickly and Clark avoided injury. Target the actual player in the channel. Avoid treating every defender as aggressive just because the club is.

## Next watched tests

| Hypothesis | Comparison | Primary observation |
| --- | --- | --- |
| A freed creator receives more useful possession | CF + ST versus ST + ST in comparable one-CB lineups, separating cases where the marker actually moves | Creator receptions followed by a shot in the same possession, per ten team possessions |
| Quick and long have a combined effect against stand ground | Cross quick/keep with short/long. Compare the difference in the long-pass effect under each tempo against stand ground and sag separately. | Retained forward entries and immediate losses per attempted entry |
| Half pitch specifically helps against the trap | Cross half/full with opposing trap/safe. Hold protection constant and log changes to the opposing line. | Offsides per attacking move and shots conceded after turnovers |
| Selective marking beats blanket coverage | Full custom coverage versus freeing one marker by leaving a weak distributor alone | Time the spare defender spends covering threats, and attacks initiated by the unmarked man |

Preselect the comparison before kickoff. Use fresh watched fixtures, record role suitability, personal overrides and actual assignments, and keep the viewing mode fixed. Track score, cards, substitutions and opponent changes. Count only events visible in the evidence and flag missing observations. Report repeated opponents separately from independent careers. The assignment effect is supported here. The performance effects remain untested.

## Reproduction

Run `python3 crystal-palace/tactics/counters/check.py` from the arena root. It checks all 2,580 recorded outfield panels against the original team sheets and the independent role forecast, then rebuilds the comparison CSV. The input labels CF, ST and CC denote the original mixed pair, two strikers and two centre-forwards respectively. The comparison uses explicit pairs. The shape column is the opponent’s formation. The skill and performance effects of playing out of position are outside this test.

For a desktop check on a copy, open the match team screen, Space, slot 10, lowercase r once, Escape. For the other variant begin from the original and use Shift+R once on slot 11. Verify the resulting symbols and names. On the opposing team screen use Space and Insert if needed for Details, then inspect Mark on each player. Screens here are live captures of the faithful desktop at One-Nil 4da0cab. Original game data and saves remain private.

Font credit [VileR](https://int10h.org/oldschool-pc-fonts/) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
