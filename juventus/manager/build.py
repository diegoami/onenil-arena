"""Build the desktop adapter in a private workspace with the installed engine."""

import os, shutil, subprocess, json
from pathlib import Path

src = Path(__file__).resolve().parent
engine = Path(os.environ["ONENIL_ROOT"]).resolve()
build = src.parent / "private"
bins = build / "src/bin"
bins.mkdir(exist_ok=True, parents=True)
for path in src.glob("*.rs"):
    shutil.copy(path, bins)
manifest = '[package]\nname="juve"\nversion="0.1.0"\nedition="2021"\n[dependencies]\n'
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
subprocess.run(
    ["cargo", "build", "--release", "--manifest-path", str(build / "Cargo.toml")],
    check=True,
)
