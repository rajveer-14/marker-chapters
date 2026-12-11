"""Core parsing and formatting logic. Standard library only."""
from __future__ import annotations

import csv
import io
import re
from dataclasses import dataclass

_TC = re.compile(r"^\s*(\d+):(\d{2}):(\d{2})[:;.](\d+)\s*$")
_NAME_KEYS = ("marker name", "name")
_IN_KEYS = ("in", "start", "marker in")


@dataclass(frozen=True)
class Marker:
    name: str
    seconds: float


def tc_to_seconds(tc: str, fps: float = 25.0) -> float:
    """Convert HH:MM:SS:FF (or ;/. separated) timecode to seconds."""
    m = _TC.match(tc)
    if not m:
        raise ValueError(f"not a timecode: {tc!r}")
    h, mi, s, f = (int(x) for x in m.groups())
    if mi > 59 or s > 59:
        raise ValueError(f"invalid timecode: {tc!r}")
    if fps <= 0:
        raise ValueError("fps must be positive")
    return h * 3600 + mi * 60 + s + f / fps


def format_ts(seconds: float, force_hours: bool = False) -> str:
    """Format seconds as M:SS or H:MM:SS (YouTube chapter style, floor to second)."""
    total = int(seconds)
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    if h or force_hours:
        return f"{h}:{m:02d}:{s:02d}"
    return f"{m}:{s:02d}"


def _find(header: list[str], keys: tuple[str, ...]) -> int:
    norm = [h.strip().lower() for h in header]
    for k in keys:
        if k in norm:
            return norm.index(k)
    raise ValueError(f"missing column; expected one of {keys}, got {header}")


def parse_markers(text: str, fps: float = 25.0) -> list[Marker]:
    """Parse a Premiere-style marker export (tab- or comma-separated) with a header row."""
    text = text.lstrip("\ufeff")
    first = text.splitlines()[0] if text.strip() else ""
    delim = "\t" if first.count("\t") >= first.count(",") and "\t" in first else ","
    rows = list(csv.reader(io.StringIO(text), delimiter=delim))
    rows = [r for r in rows if any(c.strip() for c in r)]
    if not rows:
        return []
    header, body = rows[0], rows[1:]
    ni, ti = _find(header, _NAME_KEYS), _find(header, _IN_KEYS)
    out = []
    for r in body:
        if len(r) <= max(ni, ti):
            continue
        name = r[ni].strip()
        if not name:
            continue
        out.append(Marker(name, tc_to_seconds(r[ti], fps)))
    return sorted(out, key=lambda m: m.seconds)


def to_chapters(markers: list[Marker], first_at_zero: bool = True) -> str:
    """Render YouTube chapter lines. YouTube needs the first chapter at 0:00."""
    if not markers:
        return ""
    ms = list(markers)
    if first_at_zero and ms[0].seconds >= 1:
        ms.insert(0, Marker("Intro", 0.0))
    force = ms[-1].seconds >= 3600
    return "\n".join(f"{format_ts(m.seconds, force)} {m.name}" for m in ms) + "\n"
