"""Start the supervised manager from a fresh career or resume at a settled week."""

from pathlib import Path
import code, sys
import run as runner

base = Path(__file__).resolve().parents[1]
folder = Path(sys.argv[1]).resolve()
source = base / "private/base"
runner.launch(folder, source, source / "Juve.1-0")
try:
    for name in ["campaign", "four", "market"]:
        exec((runner.src / (name + ".py")).read_text(), runner.__dict__)
    code.interact(
        "Use cycle(last_week) and review any decision prompt before resuming.",
        local=runner.__dict__,
    )
finally:
    runner.s.terminate()
    runner.s.wait()
