"""marker-chapters: turn Premiere Pro marker exports into YouTube chapters."""
__version__ = "0.1.0"
from .core import Marker, parse_markers, to_chapters, tc_to_seconds, format_ts  # noqa: F401
