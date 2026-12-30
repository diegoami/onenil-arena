[Season](README.md) · [Club](club.md) · [Tactics](tactics.md) · [Evidence](method.md) · [Next season](policy.md)

# What the manager actually did

[Preseason checks](https://github.com/diegoami/onenil-arena/blob/main/crystal-palace/season7/verification.md) · [Manager source](https://github.com/diegoami/onenil-arena/tree/main/crystal-palace/season7/manager) · [Raw logs](https://github.com/diegoami/onenil-arena/tree/main/crystal-palace/season7/data)

This was a supervised run of the One-Nil game. I used the manager through a live Python console, reviewed bids, contract interruptions and tactical changes, then resumed the same session. I played each Palace fixture once. The five preseason tests used disposable copies. Their results are excluded.

The runner sends keyboard commands and reads back the desktop. The bridge batches rendering while the match advances. Commentary samples became less frequent from week five. A sample can miss a goal or capture text before the score catches up. The full-time board determines the result, with a separate pre-shootout reading in week 14. Statistics are reordered with Palace first. Clocks count down. A live review describes that moment, with no guarantee of continuous coverage between checks.

The original selection ran through week 13. I switched to the creative selection in week 14 and the finishing bench option in week 38. The supervised loop in campaign.py handles routine weeks. Transfers, exceptions and these changes of policy needed intervention. Running the default entry point alone will not reproduce those decisions. The first scouting filter toggled inherited settings and returned older candidates. From week five the manager read the ticks before changing them. The scout returns and the actual bids are separate records.

The archive contains 3,518 game frames, 43 Palace fixtures and 410 in-play checks. The weekly pages link the frames in capture order. The JSON Lines files preserve screen text, player cards, decisions and readbacks. The offline reader embeds the screenshots and linked CSV tables. The ZIP also includes the raw logs and source.

Each competitive appearance requires the games counter to advance from the pre-match to the settled player card. Friendly appearances use the XI and confirmed entries. A player can bring prior appearances or goals from another club. Never add up the end-of-year card totals as Palace production. A B slot records placement only. The game does not supply a B-team match log here.

| Record | What to check |
| --- | --- |
| [fixtures](data/fixtures.csv) | Week, venue, half-time, result and closing desk |
| [matches](data/matches.csv) | Attempts, substitutions and XI changes |
| [assignments](data/assignments.csv) | Opening assignments and instructions |
| [reviews](data/reviews.csv) | Live marking changes, missing players and tactical readbacks |
| [rotation](data/rotation.csv) | Competitive starts and entries, friendlies separately |
| [trials](data/trials.csv) | Role comparisons at expiry |
| [players](data/players.csv) | Pre and post player cards |
| [cash](data/cash.csv) | Closing balance less opening balance and net flow |
| [board](data/board.csv) | Values used in the dismissal test |
| [manifest](data/manifest.csv) | SHA-256 of opening, 58 pairs, season archive and handover |


Opening save `32821c5acf0c9863f3417742e69e5f0f78865dc593a818122d9273519f2e50a8`

Handover save `e2ae0789c4e5012f6b7e40d11f07b889eedb7a5ec53364e1dc1ddd970c06911b`

Week 58 uses Palace.01 for the final club panel and statement. The separate 58 and ready files are the same clubless save, verified by reloading and saving again. The runner stopped recording ordinary week rows at 57. Saves are backed up privately. The public evidence excludes the game installation and career binaries.
