# Who picks up the spare full-back?

[**Experiment · How to free a player by changing somebody else’s role**](counters/README.md)

[Manager plan](../journal/policy.md) · [43 lineups](coverage.csv) · [430 panel readings](readings.csv) · [Forecast script](review.py)

**Check the assignments before confirming the team.** With automatic man-to-man on, both Palace forwards got marking jobs in 42 of 43 starting lineups. In 37 at least one opponent other than a keeper, sweeper or centre-back went without a named marker. The forecast matched the game’s pre-match panels in all 430 outfield slots. This establishes how assignments work. We have no controlled win-rate estimate.

## QPR, week 5 of 1997/98

[Original match](../season4/05.md) · [Opposition](screens/opponent.png) · [Revised XI](screens/shape.png) · [Team after edits](screens/confirmed.png)

I opened a separate copy of the pre-match checkpoint. The original XI had a sweeper and two forwards, leaving seven potential markers for eight targets. Shaw could not take a man. Both forwards tracked centre-backs, Brevett was free and Gordon had to cover Ferdinand. Clicking either player column below opens the relevant live panel.

| Original automatic assignment | Revised personal instruction |
| --- | --- |
| [Shaw, sweeper, no target](screens/before2.png) | [Kanerva CB → Gallen ST](screens/check2.png) |
| [Patterson → Gallen](screens/before3.png) | [Patterson CB → Ferdinand CF](screens/check3.png) |
| [Gordon → Ferdinand](screens/before4.png) | [Gordon LB → Head RW](screens/check4.png) |
| [Pitcher → Sinclair](screens/before5.png) | [Pitcher RB → Sinclair LW](screens/check5.png) |
| [Southgate → Head](screens/before6.png) | [Southgate DM → Sapsord CM](screens/check6.png) |
| [Preece → Sapsord](screens/before7.png) | [Preece LM → Brevett RB](screens/check7.png) |
| [Newman → Horne](screens/before8.png) | [Jackson RM → Lowe LB](screens/check8.png) |
| [Salako → Lowe](screens/before9.png) | [Newman FM → Horne DM](screens/check9.png) |
| [Armstrong → Ready](screens/before10.png) | [Armstrong CF → Protect zone](screens/check10.png) |
| [Weller → Yates](screens/before11.png) | [Weller ST → Protect zone](screens/check11.png) |

![Jackson assigned to Lowe](screens/check8.png)

Both lineups read 4-4-2. I exchanged Shaw for Kanerva and Salako for Jackson, then checked the reshuffled slots. The second exchange demonstrates the RM pairing but costs an outstanding winger. **For a competitive selection I would try Kanerva alone first** and leave Salako on Lowe. If Salako must also stay free, use a genuine extra midfielder or deliberately leave the quieter full-back unassigned. Both swaps change outfield cover. Check that the bench still covers injuries and offers an attacking change.

### How to set it

From the match team screen use Space, select the player, press T and choose the fifth row, Mark. Enter cycles the target. On a fresh automatic assignment the first press gave personal Protect zone. Further presses visited available opponents in squad order. The cycle can return to automatic. Check the name and personal P flag. Protect zone leaves the player without a fixed opponent, though he can still defend locally. The ordinary management screen has only four rows.

For the example above I swapped slots 2 and 13, then 9 and 12 on the original team sheet, exited to let the lineup sort, and reopened it. From fresh automatic rows the Enter counts for slots 2–11 were 11, 10, 9, 8, 7, 5, 4, 6, 1, 1. These counts apply only to this fixture. I closed the squad, reopened it and checked all ten. The screenshots are those second readings. No kickoff, result replay or career save occurred.

## Decide the formation from the opponents

1. Count available opposition outfielders except CB and SW. Count our outfielders except SW and the attacking outlets we want to protect. Eight targets and seven markers means a tactical choice. A 4-4-2 with two CBs or a 3-5-2 without a sweeper can supply eight. For nine consider one striker, retaining enough players to handle the opposing front line.
2. Start with CBs on CF/ST, full-backs on opposite wingers and a defensive midfielder on the advanced central threat. For the opposing LB the game tries RW, RM, ST, FM in that order. For RB it tries LW, LM, ST, FM. A natural RM on LB preserves the winger when both play. The order is a selection preference, with no demonstrated matching-role bonus.
3. Prioritise threats who find space well. Compare the visible Marking bar, fitness and cards before assigning a defender. The watched movement routine compares target skill 16 to marker skill 8 and can introduce a positional error when the target is superior. Match condition also matters. Treat displayed bars as a guide.
4. Explicitly protect the forwards and lock high-risk pairs. Recheck all ten rows because every change can redistribute automatic jobs. Remove duplicate targets and check again after a substitution, reshuffle, dismissal or changed opponent. If chasing a goal, freeing a winger may be worth leaving a conservative full-back without a fixed shadow.

## Counters worth testing in watched play

| Opponent | First decision | What the source supports | What to watch |
| --- | --- | --- | --- |
| Stand ground, especially with full pitch | Keep pass quickly and test long passing on one accurate distributor with a runner ahead | Quick adds a route to an earlier passing decision. Long changes receiver selection toward more distant teammates. A non-keeper behind halfway can already choose the far search under short passing. | Count retained forward passes, turnovers and resulting shots before extending the change. |
| Offside trap | Test half pitch separately from changes to the attack | Half pitch limits defensive pursuit. The opposition trap changes their movement. I found no direct cancellation between them. | Count offsides separately from chances conceded after a turnover. If runners keep getting caught, try a less advanced individual positioning instruction. |
| Sag back to box | Try short combinations with an advanced midfielder and one wide outlet | Defence and protection jointly set movement thresholds. Half pitch plus sag has different thresholds from full pitch plus stand ground. | Check whether possession reaches the box or produces only sideways passes. |
| Two wingers and overlapping full-backs | Try full pitch with four distinct flank assignments | Full pitch removes a half-pitch restriction on following a target. A named mark alone does not ensure the defender follows every run. | Watch for a full-back vacating the central channel or an opponent arriving free. |
| A weak or booked marker against a strong runner | Switch the marker or use local protection | Zonal players can acquire a temporary nearby target. A fixed target can pull a defender away. | Check separation, fouls and space behind the marker. |

Prefer custom man-to-man as the first watched setup when coverage is feasible. A universal advantage over zonal remains unproven. The strongest immediate improvement is to stop assigning both strikers to low-priority opponents by accident.

## What Palace actually tested

Of 43 matches, 36 began with man-to-man and seven with zonal. In 30 of those 36 man-to-man lineups the automatic scheme missed a priority target. Across all 43, 33 lacked one eligible marker under the two-free-forwards policy, even counting wingers as potential markers. The other ten had enough bodies, but automatic pairing covered all priority targets in only six. These counts concern explicit assignments, not whether an opponent was ever challenged.

We faced stand ground 17 times. All 43 Palace team screens showed pass quickly and short passes. Of 37 opponents using the trap we used half pitch 12 times and full pitch 25 times. These fixtures offer no clean test of either counter. Only the opening friendly used Watch. In short play, the direct chances compare midfield with midfield, attack with defence, then attack with the keeper. Roles and formation change the contributions. The calculation does not directly compare marking schemes or passing switches. Aggression can still affect incidents.

**Next test.** Use watched fixtures, keep the same display view and log the opposing eight rows, both XIs, overrides and assignments. Compare quick/short with quick/long against stand ground first. Vary tempo separately. For the trap test hold protection and passing constant. For the marking test compare automatic, custom and zonal against similar shapes. Record opportunities as well as successes, score state and personnel changes. Separate intervals interrupted by a sending-off or injury. Never replay a career result to improve it.

## Verification and source trail

Run `python3 crystal-palace/tactics/review.py` from the arena root. It reads the published team and opponent screens, assumes all starting outfielders available and no personal locks, and predicts automatic man-to-man even for the seven zonal starts. For validation I opened copies of all 43 private checkpoints with the faithful desktop Application, switched zonal starts to man-to-man, checked opponent names against the original screens and read each Mark row through keyboard actions. The CSV compares displayed surnames or empty targets. These are pre-kickoff control checks. Only the QPR example changed personnel. No private inputs are published.

- [Automatic assignment](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/season/src/week/marking.rs#L60) and [role priorities](https://github.com/diegoami/onenil-archaeology/blob/f5008f6e58033045028a877e65dfa330e2786219/static/1-0-exe/data/ds_2864_01.hex) at 09B0 + 14 × pass + target role.
- [Personal cycle](https://github.com/diegoami/onenil-archaeology/blob/f5008f6e58033045028a877e65dfa330e2786219/findings/F283.md) and [desktop match control](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/engine/src/watched_compiled/action_graph.rs#L70824).
- [Movement and marking](https://github.com/diegoami/onenil-archaeology/blob/f5008f6e58033045028a877e65dfa330e2786219/findings/F264.md#L16), [skill order](https://github.com/diegoami/onenil-archaeology/blob/f5008f6e58033045028a877e65dfa330e2786219/findings/F215.md), [receiver search](https://github.com/diegoami/onenil-archaeology/blob/f5008f6e58033045028a877e65dfa330e2786219/findings/F265.md#L16), [passing decision](https://github.com/diegoami/onenil-archaeology/blob/f5008f6e58033045028a877e65dfa330e2786219/findings/F272.md#L19) and [observed switch effects](https://github.com/diegoami/onenil-archaeology/blob/f5008f6e58033045028a877e65dfa330e2786219/findings/F647.md).
- [Short play](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/season/src/week/short_step.rs#L350) and [three contests](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/season/src/week/headless.rs#L62).

Font credit [VileR](https://int10h.org/oldschool-pc-fonts/) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
