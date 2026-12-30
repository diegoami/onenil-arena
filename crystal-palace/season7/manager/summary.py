"""Season totals from the weekly ledger. Run after the final save."""
from journal import *
competitive=[m for m in weeksumm if not m['competition'].startswith('Friendly')]
league_games=[m for m in competitive if m['competition'].startswith('League match')]
def breakdown(group):
    scores=[list(map(int,m['score'].split('–'))) for m in group]
    return [len(group),sum(x>y for x,y in scores),sum(x==y for x,y in scores),sum(x<y for x,y in scores),sum(x for x,y in scores),sum(y for x,y in scores),sum(x==0 for x,y in scores),sum(y==0 for x,y in scores)]+[sum(m[k]for m in group) for k in ['shots','against','on_target','opponent_on_target']]
def played(n,k):
    app=logs['appearances'][n][-1]
    return [p for p in squads[n] if p['name'] in app[k]]
youth=Counter(p['name']for m in competitive for p in played(m['week'],'appeared')if p['age']<18)
understarts=Counter(p['name']for m in competitive for p in played(m['week'],'starts')if p['age']<18)
def toggle(m):
    return logs['switches'][m['week']][-1]
groups={'League':league_games,'First 15':league_games[:15],'Last 15':league_games[15:]}
for venue in ['home','away']:
    groups[venue]=[m for m in league_games if F[m['week']-1]['venue']==venue]
for shape in ['5-3-2','5-4-1']:
    groups[shape]=[m for m in league_games if m['shape']==shape]
for name in ['offside trap','stand ground','zonal','man to man']:
    groups['Facing '+name]=[m for m in league_games if name in toggle(m)['them']]
for title,group in groups.items():print(title,breakdown(group))
print('starts',sum(starts.values()),starts.most_common(11),sum(v for k,v in starts.most_common(11)),sum(apps.values())-sum(starts.values()),Counter(m['changes']for m in competitive),len(starts),len(apps))
print('u18',youth,understarts)
print('totals',dict((k,sum(c[k]for c in C))for k in C[0] if k not in ['opening','closing','week']))
print('trials',sum(len(q['requested'])for q in read('intake')),Counter(q['outcome']for q in trialrows),Counter(len(q)for q in squads.values()),len(read('reserve')),len(read('market')),len(read('scout')))
print('checks',Counter(q['gaps']for q in timeline),sum(q['edited']for q in timeline),sum(q['unconfirmed']for q in timeline),Counter(q['free']for q in timeline),sum(m['gaps_at_start']for m in weeksumm))
print('marks',Counter((q['role'],q['mark'])for q in assignment if q['role'] in ['SW','CF','ST']),Counter(q['role']for q in assignment if q['mark'].endswith(')')))
for key in ['offside trap','stand ground']:
    print(key,Counter(tuple(toggle(m)['ours'][1:5])for m in league_games if key in toggle(m)['them']))
print('frames',len(pages),len(list(shots.glob('*.png'))))
if len(F)<58 or not (cp/'ready.1-0').exists():raise SystemExit
assert len(F)==58 and len(league_games)==30 and all(not c['unexplained']for c in C)
assert len(M)==119 and sum(starts.values())==11*len(competitive)
assert set(pages)=={p.stem for p in shots.glob('*.png')}
b='https://github.com/diegoami/onenil-arena'
url=b+'/blob/main/crystal-palace/season7'
nav='[Season](README.md) · [Club](club.md) · [Tactics](tactics.md) · [Evidence](method.md) · [Next season](policy.md)'
save('method.md',[nav,'# What the manager actually did',
f'[Preseason checks]({url}/verification.md) · [Manager source]({b}/tree/main/crystal-palace/season7/manager) · [Raw logs]({b}/tree/main/crystal-palace/season7/data)',
"""This was a supervised run of the One-Nil game. I used the manager through a live Python console, reviewed bids, contract interruptions and tactical changes, then resumed the same session. I played each Palace fixture once. The five preseason tests used disposable copies. Their results are excluded.

The runner sends keyboard commands and reads back the desktop. The bridge batches rendering while the match advances. Commentary samples became less frequent from week five. A sample can miss a goal or capture text before the score catches up. The full-time board determines the result, with a separate pre-shootout reading in week 14. Statistics are reordered with Palace first. Clocks count down. A live review describes that moment, with no guarantee of continuous coverage between checks.

The original selection ran through week 13. I switched to the creative selection in week 14 and the finishing bench option in week 38. The supervised loop in campaign.py handles routine weeks. Transfers, exceptions and these changes of policy needed intervention. Running the default entry point alone will not reproduce those decisions. The first scouting filter toggled inherited settings and returned older candidates. From week five the manager read the ticks before changing them. The scout returns and the actual bids are separate records.""",
f"""The archive contains {len(pages):,} game frames, {len(weeksumm)} Palace fixtures and {len(timeline)} in-play checks. The weekly pages link the frames in capture order. The JSON Lines files preserve screen text, player cards, decisions and readbacks. The offline reader embeds the screenshots and linked CSV tables. The ZIP also includes the raw logs and source.

Each competitive appearance requires the games counter to advance from the pre-match to the settled player card. Friendly appearances use the XI and confirmed entries. A player can bring prior appearances or goals from another club. Never add up the end-of-year card totals as Palace production. A B slot records placement only. The game does not supply a B-team match log here.""",
table(['Record','What to check'],[[f'[{a}](data/{a}.csv)',c]for a,c in [('fixtures','Week, venue, half-time, result and closing desk'),('matches','Attempts, substitutions and XI changes'),('assignments','Opening assignments and instructions'),('reviews','Live marking changes, missing players and tactical readbacks'),('rotation','Competitive starts and entries, friendlies separately'),('trials','Role comparisons at expiry'),('players','Pre and post player cards'),('cash','Closing balance less opening balance and net flow'),('board','Values used in the dismissal test'),('manifest','SHA-256 of opening, 58 pairs, season archive and handover')]]),
f"Opening save `{M[0]['sha256']}`","Handover save `"+M[-1]['sha256']+"`","Week 58 uses Palace.01 for the final club panel and statement. The separate 58 and ready files are the same clubless save, verified by reloading and saving again. The runner stopped recording ordinary week rows at 57. Saves are backed up privately. The public evidence excludes the game installation and career binaries."])
save('README.md', ['# Crystal Palace · 2000/01',nav,
'**Division One · 11th of 16 · 28 points · 10 wins, 8 draws, 12 defeats · Manager dismissed**',
"""Palace conceded the fewest league goals in the division and scored the fewest too. Fifteen clean sheets kept us competitive. Eighteen blanks cost us the job. The most expensive signing, right midfielder D Smith, scored three league goals. The new centre forward M Walters scored one.

[Offline reader]("""+b+"""/raw/refs/heads/main/crystal-palace/Palace-2000-01.html) · [Evidence ZIP]("""+b+"""/raw/refs/heads/main/crystal-palace/Palace-2000-01.zip) · [Manager code]("""+b+"""/tree/main/crystal-palace/season7/manager) · [Preseason verification]("""+url+"""/verification.md)""",
img('58','table'),
'## The season in five decisions',
"""1. [Norwich away](06.md). Coyne and O’Driscoll started. We won with our only shot. The manager should have treated the supply problem as urgent even after a win.
2. [Everton at home](15.md). A dismissal left an opposing player uncovered. We kept the sweeper and protected Reece’s lead. The League Cup had just ended [on penalties](14.md). [Southampton](23.md) later knocked us out of the FA Cup at the first attempt.
3. [Tranmere at home](28.md). Walters and Smith scored on their first competitive start together. [Victory at Stoke](30.md) took us fourth at halfway. Our opponents had already taken 80 shots to our 41.
4. [Odense](41.md). Atkinson finally gave us a specialist sweeper and a rest for Callaway. The central defenders had started 32 consecutive matches. We had filled all 40 places every week and still lacked a credible alternative in a key role.
5. [Barnsley](49.md), [Watford](50.md) and [Ipswich](52.md). Weller scored in each win. We followed that run with a draw and two defeats, taking just two shots across the [last away game](55.md) and [final home game](56.md).""",
'## The board decision',
"""The board [dismissed the manager in week 58](58.md). The [rule in the engine](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/season/src/week/managers.rs#L191-L218) compares a stored expectation with the current one plus five once the service condition is met. Our [readings](data/board.csv) show 48 stored and 38 current. The counter was 20 and the position byte was 11. Both dismissal conditions held, since 48 exceeds 43 and 11 exceeds 3.

With this division’s offset the current value was 49 minus position. Sixth would have yielded 43, enough to survive on equality. Middlesbro had 34 points to our 28. I failed to track that threshold during play. The game now opens with the manager unemployed. I accepted no other job and did not roll back the result.""",
img('58','Dismissed'),
'## All 58 weeks',
'Two points for a win. Scores put Palace first. The ten friendlies and three domestic cup matches are separate from the league. Select a week for the teams, decisions, screens and statement.',
table(['Week','Competition','Opponent','Venue','Result','Place','Pts','Funds'],[[f"[{f['week']:02}]({f['report']})",f['competition'],f['opponent'],f['venue'],f['result'],f['rank'] if f['week']>=5 else '—',f['points'],ledger(f['funds'])]for f in F])])
save('tactics.md',[nav,'# A free sweeper and too few chances',
"""The default 5-3-2 became 5-4-1 when we needed an eighth marker. Opponents demanded that extra midfielder in 24 league games. In all 43 fixtures the starting sweeper was free and the forwards had no named opponent. The game displayed Protect zone for the forwards. Man-to-man was the team setting. We recorded 329 individual assignments at kickoff and no priority gaps.""",
img('01','openXI'),
"""[Derry City](01.md) shows the geometry. Townsley stayed free. Kanerva and Callaway took the two strikers. Mills tracked the centre forward, Pick took the attacking midfielder and our wide midfielders tracked the opposite full-backs. A move in one lane could require several changes. At 21 left against Derry, a substitution triggered three edits.

Across 410 live inspections the manager recorded 41 marking edits and no unconfirmed edits. Each inspection found a free sweeper. Five checks showed an unmarked priority slot, all against [Everton](15.md) after Newman’s red. Preserving cover and a free forward meant living with that gap. These are sampled checks. An injury between checks could still leave a gap.""",
'## What the counters showed',
table(['League sample','P','W','D','L','GF','GA','Blanks','Clean sheets','Shots','Faced','On target','Faced on target'],[[title]+breakdown(group)for title,group in groups.items()]),
"""Against all 12 stand-ground opponents we opened with quick release and long passes. Ten goals look promising until you see the 15–30 deficit in shots on target. [Barnsley away](19.md) yielded no attempt on target. The team won six of those 12 games, but we have no untreated stand-ground games to isolate either instruction.

All 28 opponents using the offside trap faced half-pitch pressure at kickoff. In 24 of those cases quick and long were also on. The two remaining league opponents are too few to settle the counter. Team switches can coexist with individual overrides. The [opening cards](data/assignments.csv) and [live settings](data/reviews.csv) let you check both.

Our own team marking stayed constant. Four opponents opened zonally. We conceded nothing against them but scored just once. The figures cannot establish that man marking beats zonal, or that adding a fifth defender caused the low goals against.""",
'## Where I would change the decision',
"""Against Reading [away](36.md) we lost 2–1 despite six shots to five and four on target apiece. Keeping a supplier behind the striker was defensible. Against Ipswich [at home](52.md) we won 2–1 with only two shots. The result concealed how little service the front line received.

Away opponents outshot us 93–44. In the first half of the season the overall attempt deficit was 39. In the second it fell to 16, yet we conceded five more goals and scored the same eight. The changes improved the observed balance of attempts without delivering enough goals. Venue, opponent, score state and personnel changed together.

My next adjustment would keep the free sweeper, release the full-back facing an empty wing and check whether a forward actually receives a pass. If the opponent adds width, restore the assignment before pushing again. Give Weller an earlier opportunity when the starter has no service and record chances before and after the change.""",
img('55','Result'),'[Opening and final statistics](data/matches.csv) · [Every assignment](data/assignments.csv) · [Checks during play](data/reviews.csv)'])
save('club.md',[nav,'# Who played and where the money went',
'## Filling the squad',
"""All 58 pre-week checks found 20 A and 20 B places occupied. After the last expiries the archived club had 38 players, including four still on trial and two listed. Full occupancy overstated usable depth. We made 149 trial requests across all 14 positions, 10 or 11 per position. Of 145 expiry assessments, four earned deals. That is a 2.8% conversion rate. All four passed through the comparison with equally young or younger trialists. The direct comparison with senior deputies still did little for recruitment.

[First reserve list](shots/01-reserves.png) · [Every expiry comparison](data/trials.csv) · [Player cards](data/players.csv)""",
table(['Week','Signed','Age','Task','Profile at decision','Weekly'],[[q['week'],q['name'],q['age'],q['job'],q['profile'],q['outcome'][7:]]for q in trialrows if q['outcome'].startswith('Signed')]),
"""We logged ten explicit moves to B. Routine team selection also changes the two lists. The count below uses every pre-week panel, including blank weeks and trials. It measures opportunities for development. It cannot establish how many reserve minutes a player received.""",
table(['Player','B checks / present','Competitive starts','Sub entries','Friendly apps','Selected changes from first to last pre-week card'],[[k,f"{sum(int(q['slot'])>20 for q in rows)} / {len(rows)}",starts[k],apps[k]-starts[k],friend[k],join(f"{a} {rows[0][a]} → {rows[-1][a]}" for a in ('marking','tackling','short','touch','accuracy','space') if rows[0][a]!=rows[-1][a])]for k in ['R Mills','V Robert','M Donovan','A Houghton','R Hill','F Crossey','K Parsons']for rows in [[p for sq in squads.values()for p in sq if p['name']==k]]]),
"""Crossey improved from 8 to 11 in marking and 9 to 12 in tackling with two friendlies and no competitive appearance. Hill had two competitive entries without a visible gain in these six attributes. The comparison cannot separate age, coaching, B placement and match exposure. I should have given Crossey a competitive opportunity beside an experienced marker. Mills spent 15 competitive fixtures unused in A. Bench selection often displaced a B opportunity.

The dismissal ended my control before I could decide senior contracts for the three 17-year-olds. Their final profiles favoured Mills as a screen and Robert as a mobile finisher. Parsons had a harder path behind Newman and Donovan.""",
'## Rotation',
"""Thirty players appeared competitively and 27 started. The leading eleven took 274 of 363 starts (75.5%), down from 381 of 407 (93.6%). Just one of 32 consecutive competitive lineups was unchanged, down from 22 unchanged transitions last season. Substitute appearances rose from 13 to 42 and under-18 appearances from 10 to 25, including six starts. The comparison spans different divisions and fixture lists. Sales and injuries also change an XI.

Townsley started all 43 games including friendlies. Pitcher started 31 of 33 competitive games. We kept changing the attack while relying heavily on the defenders. In [week 41](41.md) Atkinson relieved Callaway, ten league games from the end.""",
table(['Player','Starts','Entries','Longest run','Friendlies'],[[q[k]for k in ['name','starts','sub_entries','longest_run','friendly_appearances']]for q in use]),
'[Rotation ledger](data/rotation.csv) · [Changes by match](data/matches.csv)',
'## Transfer decisions',
"""The manager captured both domestic and foreign lists 21 times over 17 weeks, with 21 search returns. Repeated visits can contain the same players. Search helped us pursue specialist roles after the listed options fell short. All four purchases came from domestic clubs.""",
table(['Week','Arrival','From','Age','Fee','Signing','Competitive starts','Decision'],[
['[05](05.md)','S Coyne','Portsmouth',23,'£166,000','£17,200',7,'Handling 14 and stopping 13. A successor to Martyn after the failed approach for Ostenstad.'],
['[25](25.md)','M Walters','Millwall',21,'£210,000','£19,000',15,'Natural centre forward after Reeves proved too expensive. One goal was too little to justify so many starts.'],
['[27](27.md)','D Smith','Bolton W',19,'£400,000','£30,000',14,'Marking and crossing both 14. Three goals and a long-term right-sided option.'],
['[41](41.md)','D Atkinson','Sheffield Utd',22,'£215,000','£19,000',10,'Blocking and clearing 14, marking 9. Play him free and leave the marking to the centre backs.']]),
table(['Credited','Departure','Destination','Receipt'],[[f'[{w}]({w}.md)',name,club,ledger(C[int(w)-1]['sold'])]for w,name,club in [('14','A Baker','Brighton'),('26','C Armstrong','Lugano'),('29','G Jones','Chester City'),('40','J Salako','Millwall'),('55','N Martyn','Tranmere Rovers'),('58','E Barrett','Leyton Orient')]]),
"""Jones was a deliberate sale behind Forrai and Reece. The expired deals and compulsory departures gave us much less control. Letting Baker go before finding another specialist prolonged Callaway’s workload. I turned down £600,000 for Townsley after two central targets proved unavailable. His workload shows why a sale was risky.

The harder decision was [Brondby’s £1,166,666 for O’Neill](13.md), against an £810,000 valuation. He played 32 competitive games. I had no immediate equivalent and kept him. A better process would have priced a replacement screen and an attacking upgrade together before the offer arrived. I renewed Vernon for three years despite zero appearances. I declined an extension for Gostic for much the same reason later.""",
'## Cash reconciliation',
"""Opening funds of £563,366 plus £3,151,960 income less £3,165,683 costs left £549,643. All 58 statements reconcile. Receipts of £1,242,000 exceeded fees of £991,000 by £251,000. Signing payments on those four deals took £85,200. The rest of the £262,400 contract line included £85,000 carried from last season, £73,000 for Gordon and £19,200 after Jackson and Vernon.

The balance fell to £242,851 in week 53. Martyn and Barrett subsequently brought in £323,500. The healthy closing figure depends heavily on those late departures. I would budget from confirmed receipts only.""",
img('58','Statement'),'[Every weekly cash flow](data/cash.csv)'])
save('policy.md',[nav,'# Lessons for the next appointment',
"""The verified career is at week zero with no club. A new appointment is a separate decision. These changes are proposals for the next manager.

1. **Check the board first.** Record the stored expectation, division offset and safe position after the opening review. Show the points deficit to safety at every four-match review. In this season the line was sixth. Fourth at halfway gave little margin.
2. **Track supply by role.** Separate a striker who misses chances from one who never gets a pass. Log receptions, attempts and shots on target before and after each tactical change. When the lone forward is isolated, let the unopposed full-back advance and bring the stronger finisher on earlier. Keep the sweeper free.
3. **Rotate the central unit.** Select a credible replacement for each of the three central jobs before committing to a sale. Schedule a friendly start for the deputy while two established defenders remain. A full roster alone did nothing to rest Townsley.
4. **Give youth a route.** Continue rotating trial requests across positions. Review young specialists against age peers, including those with one exceptional skill and a teachable weakness. Record the role and next opportunity before offering terms. Send unused teenagers back to B and check their next card. Review every rejection where no comparable youngster is available.
5. **Price a sale before the bid.** Keep domestic, foreign and search alternatives for each valuable starter. Compare replacement fee, signing cost and weekly wages with the bid. Renew only where there is a credible role. Review training and staff against the same shortcomings. The season seven logs establish staff scouting but do not demonstrate a training intervention that solved the supply problem.""",
'[Final desk](58.md) · [Board readings](data/board.csv) · [Trial reviews](data/trials.csv)'])
