[Season](README.md) · [Club](club.md) · [Tactics](tactics.md) · [Evidence](method.md)

# How to audit Juventus

[Source](https://github.com/diegoami/onenil-arena/tree/main/juventus/manager) · [Raw logs](https://github.com/diegoami/onenil-arena/tree/main/juventus/season1/data) · [Issue 2](https://github.com/diegoami/onenil-arena/issues/2)

I ran the faithful One-Nil game under supervision. The installed 1994/95 database is ENGL-95. The game places 16 European clubs in a Super League. Inter Milan had no league position or league schedule in this database. I checked the initial calendar before choosing Juventus. I played no matches with Inter. The Crystal Palace saves were never used.

The opening game used the [new game builder](https://github.com/diegoami/onenil/blob/4da0cabc0139ad730ce10902107ced9426cc96e0/season/src/new_game.rs) with club 30, manager A Codex and clock inputs 14:37 and 11:19. The adapter loads that save in the software desktop. It sends keyboard inputs and reads the displayed cards, statistics, prompts and result boards. F7 creates checkpoints. The separate card reader obtains player details, skill bars, eligibility, the league row and the cash statement from those files.

I ran groups of weeks and took over for negotiations, exceptions and changes of policy. The manager source reflects the last version. Earlier weekly decisions are preserved in the logs. The script alone cannot replay a supervised career. No Juventus fixture was replayed for a different score.

![Week 01 start](shots/01-start.png)

The 2,744 captured screens are listed in observation order at the foot of the weekly pages. Each kickoff has an opposing team, selection and individual instructions. The 348 in-play checks record the team settings after intervention. Individual targets shown in the opening table apply at kickoff. There is no continuous verification of every matchup.

Clocks show time remaining. Commentary is sampled. The change log distinguishes a request from an exchange. Competitive appearances are checked against the change in each player’s games counter. Friendlies use confirmed entrants. Goal credits below use changes on outfield cards, so own goals or departing players can cause differences. The result board is authoritative. The final club statement comes from the game’s saved season archive.

The reader embeds week pages, images and CSV downloads. The ZIP includes the raw JSON Lines logs. The manager and the Palace comparison routines it imports are available together in the repository. Career saves and original game files stay private.

| Evidence | Contents |
| --- | --- |
| [fixtures](data/fixtures.csv) | All weeks and closing funds |
| [matches](data/matches.csv) | Attempts, shape and substitutions |
| [assignments](data/assignments.csv) | Kickoff roles, marking and personal instructions |
| [reviews](data/reviews.csv) | Live settings and availability |
| [rotation](data/rotation.csv) | Competitive starts and substitute entries |
| [players](data/players.csv) | Paired squad panels |
| [trials](data/trials.csv) | Comparisons and decisions at expiry |
| [cash](data/cash.csv) | Receipts, costs and residuals |
| [board](data/board.csv) | Stored and current expectations |
| [manifest](data/manifest.csv) | SHA-256 of private checkpoints |


Initial save `d2e752f2a39b457047de69b1e53dd2a144b76aa67871357eec0cbb1988d70e01`

Verified handover `6439edad4b5d9c0ab5e07bcac2dfe3405d0e18993504e14d049fb49e354d2355`

Game UI rendered using [VileR’s PxPlus IBM VGA 8x16](https://int10h.org/oldschool-pc-fonts/) under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
