#!/usr/bin/env python3
"""Run the existing 33GOD marketing guards against this checkout, not its old home."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys


def main() -> int:
    repo = Path(__file__).resolve().parents[1]
    platform = Path(os.environ.get("GOD_SOURCE_ROOT", Path.home() / "code" / "33GOD")) / "33god-platform"
    guard = platform / "tests" / "test_overnight_site.py"
    if not guard.is_file():
        print(f"Marketing guard unavailable: {guard}. Set GOD_SOURCE_ROOT to the pipeline checkout.", file=sys.stderr)
        return 2
    env = {**os.environ, "OVERNIGHT_SITE": str(repo / "site")}
    return subprocess.run(
        [sys.executable, "-m", "pytest", str(guard), "-q", *sys.argv[1:]],
        cwd=platform, env=env, check=False,
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
