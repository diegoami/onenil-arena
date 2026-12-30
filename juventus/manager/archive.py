"""Private career archive. Never stage the result in git."""

from pathlib import Path
import hashlib, zipfile

p = Path("private/live/private")
out = Path("private/Juventus-1995-saves.zip")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in (p / "six").glob("Juve.*"):
        z.write(f, "Play/" + f.name)
    for f in (p / "sixth").glob("*.1-0"):
        z.write(f, "checkpoints/" + f.name)
    z.write(p / "status.json", "runner-at-last-club-week.json")
    z.writestr(
        "README.txt",
        "One-Nil 1994/95 Juventus. Use your own ENGL-95 league and game files with Play/Juve.1-0. Juve.95 holds the full season. Each pre file precedes that week and the numbered files are settled saves. The initial file precedes week one. The final state is preserved without replays.",
    )
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    assert z.read("Play/Juve.1-0") == z.read("checkpoints/ready.1-0")
    print(
        len(z.namelist()), out.stat().st_size, hashlib.md5(out.read_bytes()).hexdigest()
    )
