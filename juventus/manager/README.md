# Juventus manager

The runner uses the One-Nil game and the user’s own assets. The season report is [here](../season1/README.md). Run from the juventus folder with Python, Pillow, Rust and Cargo. Keep the rest of the repository for the shared player profiles, historical trial cohort and marking helpers. Use the engine checkout with its software font and private game library already installed.

```sh
export ONENIL_ROOT=/absolute/path/to/onenil
export CARGO_TARGET_DIR="$PWD/private/target"
python -B manager/build.py
mkdir -p private/base
cp "$ONENIL_ROOT/.cache/One-Nil96/ENGL-95.DAT" private/base/
base="$PWD/private/base"
(cd "$ONENIL_ROOT/.cache/One-Nil96" && "$CARGO_TARGET_DIR/release/kick" "$base/Juve.1-0")
python -B manager/console.py private/live
```

The builder refuses to overwrite an existing initial save. Use a new directory per run. In the console, `cycle(1)` manages the first week. Pause on unfamiliar prompts, inspect `state` and `z`, record reasons through `note(action, reason)` and use the keyboard controls in desktop.py. Call `finish()` to settle the week after responding to a prompt. Only resume a stopped process at a settled week. The console is for Juventus and uses its named squad priorities.

The campaign was played interactively. The source reflects revisions made during the run, including positions, transfer targets, selection order and how frequently to rotate. Consult the saved selection and switch logs for the choices actually made. The manager reuses internal folder names from the Palace runner inside its own private sandbox. The public season1 folder contains this career’s evidence only.

The audit scripts target this completed run. ledger.py reads the private saves with cardsI and boardJ. journal.py renders weekly Markdown. totals.py aggregates competitive games. report.py writes the index and supporting reports. offline.py uses Python Markdown and Pillow to package the public season1 folder. archive.py builds the separate private backup.
