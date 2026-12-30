# Crystal Palace · A free sweeper with man-to-man marking

**2000/01 Division One · Preseason rehearsal · No kickoff**

Against [Derry City](541/01-opponent.png), start **5-4-1**. Their two centre-backs leave eight opponents to cover. In 5-3-2 we can cover seven without asking a striker or the sweeper to mark. Replacing O’Driscoll with Fletcher lets us cover both flanks and all three forwards. The price is losing a runner alongside Armstrong. Watch whether he receives the ball with support.

| Check | 5-3-2 default | 5-4-1 selected |
| --- | --- | --- |
| Team setting and shape | [Board](532/01-openXI.png) | [Board](541/01-openXI.png) |
| Free player behind the four | [Townsley](532/01-sweeper.png) | [Townsley](541/01-sweeper.png) |
| Opponents marked | [7 of 8](532/marks.jsonl) | [8 of 8](541/marks.jsonl) |
| Full-back outside the plan | [H Szatmari](532/verification.jsonl) | [None](541/verification.jsonl) |
| Free scoring outlets | Armstrong and O’Driscoll | Armstrong |

![Palace with the extra midfielder and Baker on the bench](541/01-openXI.png)
![Townsley has a personal stay back instruction and a blank Mark row](541/01-sweeper.png)

## Where the extra midfielder helps

Kanerva takes Smyth and Callaway takes Coyle in both shapes. In 5-3-2 Gordon must come inside for McCourt. That pulls Forrai onto McKeever and leaves Szatmari free. In 5-4-1 O’Neill takes McCourt, Fletcher takes McGuiness and Gordon returns to McKeever. Pitcher stays with Carlyle. Forrai and Jackson can now take the opposite full-backs, Szatmari and McLoughlin. Armstrong’s personal Protect zone keeps him out of the automatic pairings. Nine verified personal rows include the free forwards. They do not mean nine opponents marked.

## Match rules

1. Keep **man-to-man and one unassigned sweeper** together at every score. Start 5-3-2 with two centre-backs and two full-backs ahead of the sweeper. Add a fourth midfielder for an eighth target or a serious mismatch. Exclude the opposing keeper, centre-backs and sweeper. Match lanes, marking against movement, fitness and cards. Give priority to goal threats. Record any excess target explicitly. Use a forward only as a last resort for an immediate danger and record the lost outlet.
2. On injury, request fit sweeper cover at the first opportunity. Check the actual entrant. On dismissal or with no changes left, move a healthy defender back immediately. Restore the four in front by withdrawing a midfielder and, if needed, a forward into midfield. Play short after a red. Recount targets and record the uncovered lane. Never remove the sweeper to chase. Change distribution, pressure, runs or the second striker instead.
3. Reopen both boards after substitutions, role changes, cards and injuries. Verify identities after sorting, one S, blank Mark, stay back, team man-to-man and individual targets. If the screen prevents a repair, record elapsed exposure and stop for review at the next control point. Never credit a request as a completed change.
4. Test quick release and longer passing against stand ground, half pitch against the trap and shorter support if Armstrong is isolated. Vary one instruction at a time where possible. Record the score, clock, reason, intended effect and next observable passage. Every four league games compare chances and shots on target for and against, wide entries, unmarked runners, offsides, time without cover and failed changes. Split by opponent, shape, venue, score state and dismissals. A promotion race in Division One cannot isolate the effect of this change against last season’s Premier League results.

## Buying cover

The [handover squad](../../season6/data/ready.csv) gives Townsley 54 visible cells for tackling, blocking, clearing and long passing combined. Baker has 43. He appears on the bench but is listed at zero weeks. Kanerva scores 57 and is the emergency conversion, at the cost of our strongest starting centre-back. Assess Baker’s terms immediately. Before committing the competitive squad seek a second dependable sweeper or a centre-back who frees Kanerva. Compare both lists and a targeted search, prefer developing players and reserve veteran deals for immediate cover. Cycle defensive trials through the B team and give the best candidates first-team minutes alongside experienced defenders. Protect the £85,000 pending charges and operating reserve in the [club plan](../../journal/policy.md).

## Evidence and limits

The [game’s marking routine](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/season/src/week/marking.rs#L1-L9) clears a slot-two sweeper and excludes sweepers from automatic marker selection. It can still target opposing sweepers and centre-backs. [Sorting](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/season/src/week/lineup_sort.rs#L1-L5) reruns marking and moves unavailable players to the end. [Substitutions](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/season/src/week/substitute.rs#L264) can trigger that sort. Never assume the second name is still the sweeper.

[Rehearsal](pilot.py) · [Decision rules](policy.py) · [Tests](test_policy.py) · [5-3-2 evidence](532) · [5-4-1 evidence](541)

With the [season six tools](../../season6/method.md) built and the private handover installed, run `python pilot.py 532` and `python pilot.py auto` here. Each uses a fresh temporary copy, changes Townsley’s position on the team screen and exits before Play. The pilot uses a named Palace squad for this fixture. Run `python -B -m unittest -v` without saves to check both recorded boards, failed settings and emergency decisions. Injury and dismissal responses are decision tests only. Live execution and sustained coverage remain to be verified. Neither rehearsal measures goals prevented.
