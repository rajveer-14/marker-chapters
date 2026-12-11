from __future__ import annotations

import argparse
import sys

from . import __version__
from .core import parse_markers, to_chapters


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="marker-chapters",
        description="Convert a Premiere Pro marker export (CSV/TSV) to YouTube chapters.",
    )
    p.add_argument("file", help="marker export file, or - for stdin")
    p.add_argument("--fps", type=float, default=25.0, help="timeline frame rate (default 25)")
    p.add_argument("--no-intro", action="store_true", help="do not insert an Intro chapter at 0:00")
    p.add_argument("--version", action="version", version=__version__)
    a = p.parse_args(argv)
    try:
        text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8-sig").read()
        sys.stdout.write(to_chapters(parse_markers(text, a.fps), not a.no_intro))
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
