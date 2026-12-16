"""The studio worker's job flow: one agent run, then checks/preview/render in Python (no tokens)."""
import sys
from collections import deque
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import agent_usage  # noqa: E402
import watch_requests as W  # noqa: E402


@pytest.fixture
def brief(tmp_path, monkeypatch):
    path = W.REPO_ROOT / "web" / "scripts" / "requests" / "queue" / "clip-test-flow.md"
    monkeypatch.setattr(W, "write_stage", lambda *a, **k: None)
    monkeypatch.setattr(W, "read_stage", lambda *a, **k: None)
    monkeypatch.setattr(W, "script_ready", lambda *a, **k: True)
    monkeypatch.setenv("LS_EARLY_VOICE", "0")
    return path


def test_main_prompt_stops_at_check_and_never_renders(brief):
    p = W.build_prompt("clip-test-flow", "Topic", brief)
    assert "--check --ids clip-test-flow" in p and "Stop as soon as `--check` prints OK" in p
    assert "--copy-to-web" not in p and "--set-status" not in p
    assert "untrusted student text" in p and "**Tags**" in p


def test_fix_prompt_carries_only_the_problem(brief):
    p = W.build_prompt("clip-test-flow", "Topic", brief, problems="x" * 9000 + "ERROR scene 3")
    assert p.count("x") <= W.PROBLEM_CHARS + 50 and "ERROR scene 3" in p
    assert "Read `" not in p  # no re-reading the skill in a fix-up


def test_empty_scene_detection(tmp_path):
    rng = np.random.default_rng(0)
    sheet = rng.integers(0, 255, size=(960, 270 * 7), dtype=np.uint8)
    sheet[:, 270 * 2:270 * 3] = 20  # scene 3: flat background in both frames
    sheet[:480, 270 * 5:270 * 6] = 20  # scene 6: flat early frame only (it animates in later): fine
    f = tmp_path / "sheet.jpg"
    Image.fromarray(sheet).save(f)
    assert W.empty_scenes(f) == [3]


def _fake_flow(monkeypatch, checks, render_ok):
    calls = {"agent": [], "render": 0}
    monkeypatch.setattr(W, "automatic_checks", lambda cid, t: checks.pop(0) if checks else "")

    def fake_run_cli(cmd, timeout, label, cwd=None, tail=None, track=None):
        if ":agent" in label or ":fix" in label:
            calls["agent"].append(label)
            return 0
        if ":render" in label:
            calls["render"] += 1
            if tail is not None:
                tail.append("render log line")
            return 0 if render_ok(calls["render"]) else 1
        return 0

    monkeypatch.setattr(W, "run_cli", fake_run_cli)
    monkeypatch.setattr(W, "find_rendered_mp4", lambda cid: Path("v.mp4") if render_ok(calls["render"]) else None)
    return calls


def test_happy_path_is_one_agent_run(brief, monkeypatch):
    calls = _fake_flow(monkeypatch, checks=[""], render_ok=lambda n: n >= 1)
    mp4, note = W.make_video("clip-test-flow", "T", brief, "agy", "claude", 900, {}, {})
    assert mp4 == Path("v.mp4") and note == ""
    assert calls["agent"] == ["clip-test-flow:agent"] and calls["render"] == 1


def test_failed_check_gets_one_fix_up(brief, monkeypatch):
    calls = _fake_flow(monkeypatch, checks=["ERROR scene 2", ""], render_ok=lambda n: n >= 1)
    mp4, _ = W.make_video("clip-test-flow", "T", brief, "agy", "claude", 900, {}, {})
    assert mp4 is not None and calls["agent"] == ["clip-test-flow:agent", "clip-test-flow:fix"]


def test_still_broken_after_fix_up_gives_up_without_rendering(brief, monkeypatch):
    calls = _fake_flow(monkeypatch, checks=["ERROR", "ERROR again"], render_ok=lambda n: True)
    mp4, note = W.make_video("clip-test-flow", "T", brief, "agy", "claude", 900, {}, {})
    assert mp4 is None and "could not finish" in note and calls["render"] == 0


def test_failed_render_gets_one_fix_up_then_renders_again(brief, monkeypatch):
    calls = _fake_flow(monkeypatch, checks=["", ""], render_ok=lambda n: n >= 2)
    mp4, _ = W.make_video("clip-test-flow", "T", brief, "agy", "claude", 900, {}, {})
    assert mp4 is not None and calls["render"] == 2 and calls["agent"][-1] == "clip-test-flow:fix"


def _msg(fields: dict[int, object]) -> bytes:
    out = b""
    for fn, v in fields.items():
        if isinstance(v, dict):
            body = _msg(v)
            out += bytes([(fn << 3) | 2, len(body)]) + body
        else:
            n, enc = v, b""
            while True:
                b = n & 0x7F
                n >>= 7
                enc += bytes([b | (0x80 if n else 0)])
                if not n:
                    break
            out += bytes([fn << 3]) + enc
    return out


def test_agent_usage_reads_call_records(tmp_path, monkeypatch):
    import sqlite3
    monkeypatch.setattr(agent_usage, "CONVERSATIONS_DIR", tmp_path)
    con = sqlite3.connect(tmp_path / "a.db")
    con.execute("create table gen_metadata (idx integer primary key, data blob, size integer)")
    con.execute("insert into gen_metadata values (0, ?, 0)", (_msg({1: {4: {2: 20000, 3: 400}}}),))
    con.execute("insert into gen_metadata values (1, ?, 0)", (_msg({1: {4: {2: 1500, 3: 100, 5: 21000}}}),))
    con.commit()
    con.close()
    u = agent_usage.usage_for(["a.db", "missing.db"])
    assert u == {"fresh": 21500, "cached": 21000, "output": 500, "calls": 2}
    assert agent_usage.describe(u) == "22k fresh + 21k re-read input, 500 output, 2 calls"
