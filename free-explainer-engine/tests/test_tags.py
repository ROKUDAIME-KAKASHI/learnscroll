import json

from engine.scripting import tags as T

LIB = {
    "clip-space-1": ["space", "gravity", "orbits", "astronauts", "physics"],
    "clip-space-12": ["space", "rockets", "orbits", "gravity", "physics"],
    "clip-cars-6": ["cars", "car-safety", "brakes", "friction", "grip", "physics"],
    "clip-hist-3": ["history", "ancient-rome", "concrete", "materials-science"],
}
CORPUS = {
    "clip-space-1": "Why astronauts float. Gravity still pulls the station; it falls sideways around Earth in orbit.",
    "clip-space-12": "Rockets tilt sideways to reach orbit. Gravity pulls them down unless they race sideways.",
    "clip-cars-6": "ABS stops skidding. Brakes pulse so tires keep grip and friction stays high.",
    "clip-hist-3": "Roman concrete heals itself. Volcanic ash and lime made concrete that lasts.",
}


def test_explicit_tags_line_wins_and_is_cleaned():
    section = "## Episode 1 (`clip-space-99`): X\n10. **Tags**: Orbits, Black Holes; gravity , gravity\n"
    assert T.explicit_tags(section) == ["orbits", "black-holes", "gravity"]
    got = T.tags_for_episode("clip-space-99", "X", "anything", section, library=LIB, corpus=CORPUS)
    assert got == ["orbits", "black-holes", "gravity"]


def test_auto_tags_borrow_from_similar_videos_and_mentions():
    text = "Satellites stay in orbit because gravity pulls them while they race sideways around Earth."
    got = T.auto_tags("clip-space-99", "How satellites stay in orbit", text, LIB, {**CORPUS, "clip-space-99": text})
    assert got[0] == "space"  # broad field from the clip id prefix comes first
    assert "orbits" in got and "gravity" in got
    assert "concrete" not in got and "brakes" not in got


def test_auto_tags_for_unknown_prefix_has_no_broad_tag():
    got = T.auto_tags("clip-custom-abc", "Why brakes need grip", "Brakes and grip. Brakes, grip, friction.", LIB, CORPUS)
    assert "space" not in got and "brakes" in got


def test_save_tags_keeps_hand_edits(tmp_path):
    f = tmp_path / "clip-tags.json"
    f.write_text(json.dumps({"clip-a": ["mine"]}), encoding="utf-8")
    assert T.save_tags("clip-a", ["auto"], path=f) is False
    assert T.save_tags("clip-b", ["auto"], path=f) is True
    assert json.loads(f.read_text(encoding="utf-8")) == {"clip-a": ["mine"], "clip-b": ["auto"]}


def test_new_subject_gets_its_own_tags():
    """A subject no tag in the library covers still gets tags, from its own distinctive words."""
    from engine.scripting.tags import auto_tags
    narration = ("Vaccines train the body before the real infection. Vaccines show the immune system a harmless "
                 "copy, so antibodies are ready. Passive income is not this. Antibodies remember. Antibodies "
                 "multiply fast when vaccines have taught them the shape.")
    tags = auto_tags("clip-custom-x1", "How vaccines help the body", narration, library={"clip-a": ["volcanoes"]})
    assert "vaccines" in tags and "antibodies" in tags
    assert not {"help", "how", "body-before"} & set(tags)
