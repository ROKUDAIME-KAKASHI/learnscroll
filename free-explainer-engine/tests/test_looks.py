"""Visual looks: picked from the script, never the same twice in a row, applied by recolouring."""
import json

from engine.visuals import looks
from engine.visuals.looks import LOOKS, assign_look, choose_look, look_for, recolor, role_of


def test_roles():
    assert role_of((255, 255, 255)) == "ink"
    assert role_of((10, 14, 24)) == "panel"
    assert role_of((148, 163, 184)) == "mid"
    assert role_of((250, 204, 21)) == "yellow"
    assert role_of((239, 68, 68)) == "red"
    assert role_of((96, 165, 250)) == "blue"
    assert role_of((52, 211, 153)) == "green"


def test_recolor_maps_every_colour_form_and_keeps_alpha():
    chalk = LOOKS["chalkboard"]
    src = ('<path stroke="#facc15" fill="rgba(255,255,255,0.08)"/><text fill="white">x</text>'
           'tl.to("#s1-dot",{backgroundColor:"rgb(239, 68, 68)"})')
    out = recolor(src, chalk)
    y, r, ink = chalk.hues["yellow"], chalk.hues["red"], chalk.ink
    assert f'stroke="#{y[0]:02x}{y[1]:02x}{y[2]:02x}"' in out
    assert f"rgba({ink[0]},{ink[1]},{ink[2]},0.08)" in out
    assert f'fill="rgb({ink[0]},{ink[1]},{ink[2]})"' in out
    assert f"rgb({r[0]},{r[1]},{r[2]})" in out
    assert '"#s1-dot"' in out  # element ids are untouched
    assert recolor(src, LOOKS["midnight"]) == src and recolor(src, None) == src


def test_light_look_turns_white_ink_dark():
    paper = LOOKS["pencil"]
    out = recolor('fill="#ffffff"', paper)
    assert sum(int(out[7 + i:9 + i], 16) for i in (0, 2, 4)) < 3 * 100


def test_choice_follows_the_script():
    reg = {}
    assert choose_look("clip-math-s1", "solve the equation: a formula for the probability, a fraction and an angle", reg) == "chalkboard"
    assert choose_look("clip-code-s1", "an algorithm in code: the program, the server and the database", reg) == "terminal"
    assert choose_look("clip-hist-s1", "the ancient empire, a king, a battle and a medieval castle", reg) == "woodcut"


def test_no_back_to_back_repeats_and_choice_is_kept(tmp_path):
    reg = tmp_path / "looks.json"
    text = "solve the equation: a formula for the probability, a fraction and an angle"
    seq = []
    for i in range(8):
        seq.append(assign_look(f"clip-math-s{i}", text, path=reg).id)
        data = json.loads(reg.read_text())
        data[f"clip-math-s{i}"]["at"] = f"2026-01-01T00:00:{i:02d}"
        reg.write_text(json.dumps(data))
    assert all(a != b for a, b in zip(seq, seq[1:]))
    assert seq.count("chalkboard") >= 2  # the best fit still comes back
    assert assign_look("clip-math-s3", "anything else", path=reg).id == seq[3]  # stored choice wins
    assert assign_look("clip-math-s3", "", path=reg, look_id="swiss").id == "swiss"  # manual override


def test_old_videos_keep_the_classic_look(tmp_path, monkeypatch):
    monkeypatch.delenv("LS_LOOK", raising=False)
    assert look_for("clip-space-1", path=tmp_path / "none.json") is None
    monkeypatch.setenv("LS_LOOK", "blueprint")
    assert look_for("clip-space-1", path=tmp_path / "none.json").id == "blueprint"


def test_brief_line_names_the_look():
    line = looks.brief_line(LOOKS["blueprint"])
    assert line.startswith("LOOK: Blueprint") and "kit colours" in line
