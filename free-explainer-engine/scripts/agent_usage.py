"""Token use of Antigravity (agy) agent runs, read from the CLI's own conversation records.

agy keeps one SQLite file per conversation in ~/.gemini/antigravity-cli/conversations/<id>.db. Its
`gen_metadata` table has one protobuf row per model call; field 1.4 holds that call's usage:
  1.4.2 fresh input tokens   1.4.5 cached (re-read) input tokens   1.4.3 output tokens (incl. thinking)
These numbers were matched against agy's own context-size field (1.9.10.1) on real runs.
There is no schema, so the decoder below is a small generic protobuf walker; if agy changes the format,
`usage_for` just returns zeros and nothing else breaks.
"""
from __future__ import annotations

import sqlite3
from pathlib import Path

CONVERSATIONS_DIR = Path.home() / ".gemini" / "antigravity-cli" / "conversations"


def _varint(b: bytes, i: int) -> tuple[int, int]:
    r = s = 0
    while True:
        x = b[i]
        i += 1
        r |= (x & 0x7F) << s
        s += 7
        if not x & 0x80:
            return r, i


def _walk(b: bytes, depth: int = 0, path: str = "") -> list[tuple[str, int]] | None:
    """All varint fields of a protobuf message as ("1.4.2", value) pairs; None if `b` isn't a message."""
    i, out = 0, []
    try:
        while i < len(b):
            key, i = _varint(b, i)
            fn, wt = key >> 3, key & 7
            if wt == 0:
                v, i = _varint(b, i)
                out.append((path + str(fn), v))
            elif wt == 2:
                ln, i = _varint(b, i)
                sub = b[i:i + ln]
                i += ln
                if depth < 6:
                    inner = _walk(sub, depth + 1, f"{path}{fn}.")
                    if inner:
                        out += inner
            elif wt == 1:
                i += 8
            elif wt == 5:
                i += 4
            else:
                return None
        if i != len(b):
            return None
    except IndexError:
        return None
    return out


def conversation_files() -> set[str]:
    """Names of agy's conversation files right now (to spot the one a new run creates)."""
    if not CONVERSATIONS_DIR.exists():
        return set()
    return {p.name for p in CONVERSATIONS_DIR.glob("*.db")}


def usage_for(names: list[str]) -> dict[str, int]:
    """Summed usage of the given conversation files: fresh, cached, output tokens and model calls."""
    total = {"fresh": 0, "cached": 0, "output": 0, "calls": 0}
    for name in names:
        path = CONVERSATIONS_DIR / name
        if not path.exists():
            continue
        try:
            con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
            try:
                rows = con.execute("select data from gen_metadata order by idx").fetchall()
            finally:
                con.close()
        except sqlite3.Error:
            continue
        for (data,) in rows:
            fields = dict(kv for kv in (_walk(data or b"") or []))
            if "1.4.2" not in fields and "1.4.3" not in fields:
                continue
            total["fresh"] += fields.get("1.4.2", 0)
            total["cached"] += fields.get("1.4.5", 0)
            total["output"] += fields.get("1.4.3", 0)
            total["calls"] += 1
    return total


def describe(u: dict[str, int]) -> str:
    k = lambda n: f"{n / 1000:.0f}k" if n >= 1000 else str(n)  # noqa: E731
    return f"{k(u['fresh'])} fresh + {k(u['cached'])} re-read input, {k(u['output'])} output, {u['calls']} calls"
