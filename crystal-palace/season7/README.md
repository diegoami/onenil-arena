# Crystal Palace · 2000/01

[Season](README.md) · [Club](club.md) · [Tactics](tactics.md) · [Evidence](method.md) · [Next season](policy.md)

**Division One · 11th of 16 · 28 points · 10 wins, 8 draws, 12 defeats · Manager dismissed**

Palace conceded the fewest league goals in the division and scored the fewest too. Fifteen clean sheets kept us competitive. Eighteen blanks cost us the job. The most expensive signing, right midfielder D Smith, scored three league goals. The new centre forward M Walters scored one.

[Offline reader](https://github.com/diegoami/onenil-arena/raw/refs/heads/main/crystal-palace/Palace-2000-01.html) · [Evidence ZIP](https://github.com/diegoami/onenil-arena/raw/refs/heads/main/crystal-palace/Palace-2000-01.zip) · [Manager code](https://github.com/diegoami/onenil-arena/tree/main/crystal-palace/season7/manager) · [Preseason verification](https://github.com/diegoami/onenil-arena/blob/main/crystal-palace/season7/verification.md)

![Week 58 table](shots/58-table.png)

## The season in five decisions

1. [Norwich away](06.md). Coyne and O’Driscoll started. We won with our only shot. The manager should have treated the supply problem as urgent even after a win.
2. [Everton at home](15.md). A dismissal left an opposing player uncovered. We kept the sweeper and protected Reece’s lead. The League Cup had just ended [on penalties](14.md). [Southampton](23.md) later knocked us out of the FA Cup at the first attempt.
3. [Tranmere at home](28.md). Walters and Smith scored on their first competitive start together. [Victory at Stoke](30.md) took us fourth at halfway. Our opponents had already taken 80 shots to our 41.
4. [Odense](41.md). Atkinson finally gave us a specialist sweeper and a rest for Callaway. The central defenders had started 32 consecutive matches. We had filled all 40 places every week and still lacked a credible alternative in a key role.
5. [Barnsley](49.md), [Watford](50.md) and [Ipswich](52.md). Weller scored in each win. We followed that run with a draw and two defeats, taking just two shots across the [last away game](55.md) and [final home game](56.md).

## The board decision

The board [dismissed the manager in week 58](58.md). The [rule in the engine](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/season/src/week/managers.rs#L191-L218) compares a stored expectation with the current one plus five once the service condition is met. Our [readings](data/board.csv) show 48 stored and 38 current. The counter was 20 and the position byte was 11. Both dismissal conditions held, since 48 exceeds 43 and 11 exceeds 3.

With this division’s offset the current value was 49 minus position. Sixth would have yielded 43, enough to survive on equality. Middlesbro had 34 points to our 28. I failed to track that threshold during play. The game now opens with the manager unemployed. I accepted no other job and did not roll back the result.

![Week 58 Dismissed](shots/58-Dismissed.png)

## All 58 weeks

Two points for a win. Scores put Palace first. The ten friendlies and three domestic cup matches are separate from the league. Select a week for the teams, decisions, screens and statement.

| Week | Competition | Opponent | Venue | Result | Place | Pts | Funds |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [01](01.md) | Friendly #1 | Derry City | home | 0–0 | — | 0 | £476,072 |
| [02](02.md) | Friendly #2 | Aalborg | home | 1–0 | — | 0 | £474,503 |
| [03](03.md) | Friendly #3 | Celtic | home | 0–2 | — | 0 | £475,331 |
| [04](04.md) | Friendly #4 | Slavia Prague | home | 0–0 | — | 0 | £474,231 |
| [05](05.md) | League match #1 | Bolton W | home | 0–1 | 15 | 0 | £307,681 |
| [06](06.md) | League match #2 | Norwich City | away | 1–0 | 9 | 2 | £334,363 |
| [07](07.md) | League match #3 | Reading | home | 0–0 | 10 | 3 | £347,995 |
| [08](08.md) | League Cup R#1 | Luton Town | home | 1–0 | 10 | 3 | £398,939 |
| [09](09.md) | League match #4 | Southend Utd | away | 0–0 | 9 | 4 | £382,841 |
| [10](10.md) | No match |  |  |  | 9 | 4 | £353,477 |
| [11](11.md) | League match #5 | Manchester City | home | 0–3 | 12 | 4 | £358,575 |
| [12](12.md) | No match |  |  |  | 12 | 4 | £366,105 |
| [13](13.md) | League match #6 | Millwall | away | 0–1 | 15 | 4 | £354,707 |
| [14](14.md) | League Cup R#2 | Sheffield Wed | home | 0–0 (1–4 pens) | 15 | 4 | £544,403 |
| [15](15.md) | League match #7 | Everton | home | 1–0 | 11 | 6 | £537,232 |
| [16](16.md) | League match #8 | Derby County | away | 1–1 | 11 | 7 | £531,436 |
| [17](17.md) | League match #9 | Coventry City | home | 0–0 | 11 | 8 | £535,108 |
| [18](18.md) | Friendly | Slavia Prague | home | 0–1 | 11 | 8 | £565,165 |
| [19](19.md) | League match #10 | Barnsley | away | 0–1 | 13 | 8 | £561,474 |
| [20](20.md) | Friendly | Malmo | home | 1–1 | 13 | 8 | £552,062 |
| [21](21.md) | League match #11 | Watford | home | 2–0 | 10 | 10 | £543,539 |
| [22](22.md) | No match |  |  |  | 10 | 10 | £514,211 |
| [23](23.md) | FA Cup R#1 | Southampton | home | 0–2 | 10 | 10 | £548,809 |
| [24](24.md) | League match #12 | Ipswich Town | away | 0–0 | 10 | 11 | £584,317 |
| [25](25.md) | Friendly | Hibernian | away | 0–3 | 10 | 11 | £353,649 |
| [26](26.md) | League match #13 | Middlesbro | home | 0–0 | 10 | 12 | £787,889 |
| [27](27.md) | No match |  |  |  | 10 | 12 | £329,113 |
| [28](28.md) | League match #14 | Tranmere Rovers | home | 2–0 | 9 | 14 | £326,346 |
| [29](29.md) | Friendly | Slavia Prague | away | 0–1 | 9 | 14 | £422,718 |
| [30](30.md) | League match #15 | Stoke City | away | 1–0 | 4 | 16 | £465,831 |
| [31](31.md) | No match |  |  |  | 4 | 16 | £363,973 |
| [32](32.md) | League match #16 | Bolton W | away | 0–1 | 6 | 16 | £367,997 |
| [33](33.md) | No match |  |  |  | 6 | 16 | £339,147 |
| [34](34.md) | League match #17 | Norwich City | home | 0–1 | 9 | 16 | £355,407 |
| [35](35.md) | Friendly | Celtic | home | 1–1 | 9 | 16 | £349,911 |
| [36](36.md) | League match #18 | Reading | away | 1–2 | 9 | 16 | £383,325 |
| [37](37.md) | No match |  |  |  | 9 | 16 | £354,499 |
| [38](38.md) | League match #19 | Southend Utd | home | 1–0 | 9 | 18 | £351,640 |
| [39](39.md) | No match |  |  |  | 9 | 18 | £322,814 |
| [40](40.md) | League match #20 | Manchester City | away | 0–2 | 9 | 18 | £571,038 |
| [41](41.md) | Friendly | Odense | away | 0–2 | 9 | 18 | £338,214 |
| [42](42.md) | League match #21 | Millwall | home | 0–1 | 12 | 18 | £377,668 |
| [43](43.md) | No match |  |  |  | 12 | 18 | £349,954 |
| [44](44.md) | League match #22 | Everton | away | 0–0 | 13 | 19 | £374,657 |
| [45](45.md) | League match #23 | Derby County | home | 1–0 | 13 | 21 | £367,539 |
| [46](46.md) | No match |  |  |  | 13 | 21 | £339,817 |
| [47](47.md) | League match #24 | Coventry City | away | 0–1 | 13 | 21 | £336,100 |
| [48](48.md) | No match |  |  |  | 13 | 21 | £344,386 |
| [49](49.md) | League match #25 | Barnsley | home | 2–1 | 11 | 23 | £319,923 |
| [50](50.md) | League match #26 | Watford | away | 1–0 | 11 | 25 | £301,408 |
| [51](51.md) | No match |  |  |  | 11 | 25 | £273,730 |
| [52](52.md) | League match #27 | Ipswich Town | home | 2–1 | 9 | 27 | £270,537 |
| [53](53.md) | No match |  |  |  | 9 | 27 | £242,851 |
| [54](54.md) | League match #28 | Middlesbro | away | 0–0 | 10 | 28 | £285,579 |
| [55](55.md) | League match #29 | Tranmere Rovers | away | 0–1 | 10 | 28 | £505,121 |
| [56](56.md) | League match #30 | Stoke City | home | 0–1 | 11 | 28 | £509,025 |
| [57](57.md) | No match |  |  |  | 11 | 28 | £482,503 |
| [58](58.md) | No match |  |  |  | 11 | 28 | £549,643 |
