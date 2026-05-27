#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.capstone_syllabus import write_output


def main() -> None:
    out = ROOT / "outputs" / "GRADUATION_PROJECT_SYLLABUS.md"
    write_output(out)
    print(f"Wrote syllabus -> {out}")


if __name__ == "__main__":
    main()

