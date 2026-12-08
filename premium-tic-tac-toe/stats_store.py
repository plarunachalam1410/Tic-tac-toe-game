"""Small JSON-backed match statistics store."""

from __future__ import annotations

import json
from pathlib import Path

STATS_FILE = Path(__file__).resolve().parent / "data" / "stats.json"
DEFAULT_STATS = {"games_played": 0, "x_wins": 0, "o_wins": 0, "draws": 0}


def load_stats() -> dict[str, int]:
    """Load saved statistics, falling back safely when no file exists."""
    try:
        data = json.loads(STATS_FILE.read_text(encoding="utf-8"))
        return {key: int(data.get(key, value)) for key, value in DEFAULT_STATS.items()}
    except (OSError, json.JSONDecodeError, TypeError, ValueError):
        return DEFAULT_STATS.copy()


def save_stats(stats: dict[str, int]) -> None:
    """Persist statistics as readable JSON."""
    STATS_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATS_FILE.write_text(json.dumps(stats, indent=2), encoding="utf-8")


def clear_stats() -> dict[str, int]:
    """Reset and persist all counters."""
    stats = DEFAULT_STATS.copy()
    save_stats(stats)
    return stats
