[Season](README.md) · [Mechanics](audit.md) · [Match evidence](tactics.md)

# How to read and run this season

This is one continuous Crystal Palace career. The [checkpoint manifest](data/manifest.csv) starts at the [previous ready save](https://github.com/diegoami/onenil-arena/blob/main/crystal-palace/season5/data/manifest.csv). Its SHA-256 is 90749920e5e8eed7397aa5920326c5bf208daf76bfffc9636317cf73d5c9f092. Numbered saves follow settlement, pre files precede Play, ready is the handover. The binary saves are private. No match was retried. There are no independent-career trials in these results.

## What was running

[One-Nil revision](https://github.com/diegoami/onenil/tree/4da0cabc0139ad730ce10902107ced9426cc96e0) · [Desktop bridge](manager/bridge6.rs) · [Panel reader](manager/cards5.rs) · [Keyboard actions](manager/play.py) · [Coach](manager/coach.py) · [Marking forecast](manager/pairing.py) · [Launcher](manager/run.py) · [Cargo lock](manager/Cargo.lock)

The Rust bridge runs the desktop Application with its software renderer, passes keys to the normal controls and advances the watched clock with ticks. The PNGs are the resulting VGA frames at 720 × 400. The separate reader loads an F7 save, prints the public desk and statement, renders both lists through the player panels and checks eligibility. No hidden attributes, random state or advance simulation enter selection. Compare the [Southampton desk](shots/01-desk.png), [XI](shots/01-XI.png), [kickoff](shots/01-team.png) and [cross-check](data/parity.csv). The check compares the left 53 columns of the desk before Play with the independently loaded pre-match save. The two readers share the game's rendering code. Rows 1–24 agree. The last line has the desktop’s transient Game saved message in place of the runner’s shortcut hint.

For a separate run use an empty working directory with Python 3.11+, Pillow, Rust and the pinned One-Nil checkout. Set ONENIL_ROOT to that checkout with your own working .cache/One-Nil96 and .cache/T51-font installs. Run the following from the empty directory with the path to this manager and a copy of the week-zero Palace save directory. The launcher creates separate output and will stop if its season directory exists.

```
python /path/to/manager/run.py --build
python /path/to/manager/run.py /path/to/starting-save-directory
```

The launcher runs the latest rules through week 12 and opens a Python console. Use report_state() to inspect the screen and advance(28) or another end week to continue. At unknown offers or rollover use key("y") or key("n") only after reading the question. Use finish() to return through settlement and checkpoint before advancing. Never call play again when a match is open. Resume watch() from a running pitch. On the bench inspect z, cur() and slots() before nav(2) and settle("e"). For a manual market review use markets(), then go(4), filters(), with the desired indices supplied as a list, search(), inspect(index) and back(). The event stream can differ. The shortlist and bid helpers read the visible results and submit increasing offers to a fixed ceiling. The exact player bids and late career choices here belong to this save.

This was a supervised autonomous run. I operated the same controls for the initial review, exceptions, bidding, individual judgements and rollover. The published coach incorporates changes made during play. It will not reproduce the early policy verbatim or solve every unexpected dialogue. In particular a forced change can invalidate navigation, and a team screen can return to play during inspection. These were handled from the live state. The earlier [tactical audit](https://github.com/diegoami/onenil-arena/blob/main/crystal-palace/tactics/README.md) and [role experiment](https://github.com/diegoami/onenil-arena/blob/main/crystal-palace/tactics/counters/README.md) give the source basis for the preference table.

Run [the evidence checks](manager/verify.py) with Python and Pillow from the extracted archive to verify weekly cash and points, all PNGs and the marking comparisons.

## Evidence conventions

* Week links show the state at selection, interval, final board and settlement. The closing player column is the desk after play. Substitutions can reorder everyone. Blank weeks still include accounts, trials and any offers. Weekly decision files contain contemporaneous notes and a separate review. Some original observations are corrected in the review above them.
* [Scout](data/scouting.jsonl) gives the fourteen preview cards. The first eleven are compared by slot with the actual board. A player can move or disappear. The [opponent panels](data/opponents.jsonl) show personal indicators at setup where read. Opponent bench changes are available in [live checks](data/checks.jsonl). Availability beyond visible flags is unknown.
* [Selection](data/candidates.jsonl) uses working posts. The letters after 442 indicate alternative personnel groups. The solver ranks creators and forwards first, excludes central defenders and sweepers as targets, then minimizes lane, role, marking and booking costs across distinct markers. A gap means lower priority after available players were exhausted. Sweeper and attacking outlets normally stay free. A forced mismatch may still be cheaper than losing an attacker. Compare [opening requests](data/marks.jsonl) and [stops](data/stops.jsonl). Edit indices in the raw log start at zero. Managers’ notes count rows from one.
* [Statistics](data/stats.jsonl) and [stoppages](data/stops.jsonl) use remaining time. Zero can include a shootout. A sampled commentary gap can exaggerate a drought. The event and screen text streams are in the ZIP as data/events.jsonl and data/pages.jsonl. Repeated suffixes on frame names mean later captures in the same week. The report distinguishes holds, submitted requests, reply text and later observations. No later observation means persistence is unknown.
* Game display labels and prices can change with confidence, age, club and role. A cell is a filled segment of the visible bar. Our scores are heuristics. The youth table uses competitive counter differences and a friendly estimate from the opening and closing XIs. A substitute removed later may be missed. Goals in the keeper column mean conceded.
