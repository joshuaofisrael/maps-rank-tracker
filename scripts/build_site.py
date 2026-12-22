#!/usr/bin/env python3
"""Build RankFootprint static pages and fail if the public site still sells scans."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(script: str) -> None:
    subprocess.check_call([sys.executable, str(ROOT / "scripts" / script)], cwd=ROOT / "scripts")


def main() -> None:
    run("build_hub.py")
    run("build_guides.py")
    run("build_tools.py")
    run("patch_legacy.py")
    print("build complete")


if __name__ == "__main__":
    main()
