"""Build season seven desktop adapters."""

import os, shutil, subprocess, sys, code, json
from pathlib import Path

src = Path(__file__).resolve().parent
engine = Path(os.environ["ONENIL_ROOT"]).resolve()
os.environ["ONENIL_ROOT"] = str(engine)
build = Path("private/build").resolve()
os.environ["CARGO_TARGET_DIR"] = str(
    Path(os.getenv("CARGO_TARGET_DIR", build / "target")).resolve()
)
bins = build / "src/bin"
bins.mkdir(exist_ok=True, parents=True)
for path in [src / "board.rs", src / "bridge7.rs", src.parents[1] / "season6/manager/cards5.rs"]:
    shutil.copy(path, bins)
manifest = '[package]\nname="pal"\nversion="0.1.0"\nedition="2021"\n[dependencies]\n'
for name, folder in [
    ("desktop", "desktop/faithful"),
    ("campaign", "campaign"),
    ("season", "season"),
]:
    manifest += (
        "onenil-"
        + name
        + "={path="
        + json.dumps(str(engine / folder))
        + (',features=["software"]' if name == "desktop" else "")
        + "}\n"
    )
(build / "Cargo.toml").write_text(manifest)
shutil.copy(src.parents[1] / "season6/manager/Cargo.lock", build)
subprocess.run(
    ["cargo", "build", "--release", "--manifest-path", str(build / "Cargo.toml")],
    check=True,
)
if sys.argv[1:] == ["--build"]:
    sys.exit()
