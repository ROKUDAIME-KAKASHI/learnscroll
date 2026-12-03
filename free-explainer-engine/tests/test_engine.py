import sys
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.config_loader import load_config
from engine.music.composer import generate_background_music
from engine.quality.checker import validate_output_mp4
from engine.research.researcher import build_research_brief
from engine.scene_planner.planner import plan_scenes
from engine.scripting.scriptwriter import build_project_script, validate_project_json
from engine.subtitles.generator import build_subtitles_from_voice, export_srt
from engine.visuals.renderer_2d import render_scene_mp4
from engine.voice.kokoro_tts import synthesize_scene_voice


def test_config_loading():
    cfg = load_config()
    assert cfg["video"]["width"] == 1080
    assert cfg["video"]["height"] == 1920
    assert cfg["video"]["fps"] == 30


def test_json_validation_and_scene_planning():
    brief = build_research_brief("How Does the Human Brain Store Memories?")
    project = build_project_script(brief, duration_target=45)
    validate_project_json(project)
    scenes = plan_scenes(project)
    assert len(scenes) >= 5
    assert scenes[0].is_hook is True


def test_music_generation(tmp_path: Path):
    out_wav = tmp_path / "bg.wav"
    generate_background_music(duration_sec=3.0, out_wav=out_wav, mood="curiosity")
    assert out_wav.exists()
    assert out_wav.stat().st_size > 10000


def test_voice_and_subtitles(tmp_path: Path):
    seg = synthesize_scene_voice(
        scene_id=1,
        text="Your brain does not record memories like a video camera.",
        cache_dir=tmp_path / "tts_cache",
        prefer_kokoro=True,
    )
    assert seg.wav_path.exists()
    assert seg.duration_sec > 1.0

    cues = build_subtitles_from_voice([seg])
    assert len(cues) >= 1
    srt = export_srt(cues, tmp_path / "out.srt")
    assert srt.exists()
    assert "-->" in srt.read_text(encoding="utf-8")


def test_visual_smoke_render(tmp_path: Path):
    brief = build_research_brief("How Does the Human Brain Store Memories?")
    project = build_project_script(brief)
    scene = plan_scenes(project)[0]
    mp4 = render_scene_mp4(
        scene=scene,
        duration_sec=1.5,
        cues=[],
        scene_start_sec=0.0,
        out_mp4=tmp_path / "smoke.mp4",
        fps=30,
    )
    assert mp4.exists()
    assert mp4.stat().st_size > 5000


def test_word_grouping_and_script_alignment():
    from engine.subtitles.generator import _align_to_script, _group_words, _script_words

    words = _script_words("Formula 1 tires have zero tread—they are smooth.")
    assert words[5] == "tread—" and words[6] == "they"
    heard = [(w.strip(".—"), i * 0.3, i * 0.3 + 0.25) for i, w in enumerate(words)]
    timed = _align_to_script(words, heard)
    assert [w for w, _, _ in timed] == words
    groups = _group_words(timed, max_words=5, max_chars=32)
    assert sum(len(g) for g in groups) == len(words)
    assert all(len(g) > 1 for g in groups[-1:])  # no lone trailing word


def test_hyperframes_project_build(tmp_path: Path):
    from engine.subtitles.generator import SubtitleCue
    from engine.visuals.hyperframes_renderer import VIZ, build_hyperframes_project

    brief = build_research_brief("Why Astronauts Float in Orbit")
    scenes = plan_scenes(build_project_script(brief))
    cues = [SubtitleCue(1, 0.0, 1.5, "Falling around Earth", [("Falling", 0.0, 0.5), ("around", 0.5, 0.9), ("Earth", 0.9, 1.4)])]
    out = build_hyperframes_project(scenes, [2.0] * len(scenes), cues, tmp_path / "hf", fps=30)
    index = (out / "index.html").read_text(encoding="utf-8")
    assert 'data-width="1080"' in index and 'data-height="1920"' in index
    for i in range(len(scenes)):
        html = (out / "compositions" / f"s{i + 1}.html").read_text(encoding="utf-8")
        assert f'window.__timelines["s{i + 1}"]' in html and "Math.random" not in html
    assert (out / "assets" / "lib" / "gsap.min.js").exists()
    assert "cap-g0-w2" in (out / "compositions" / "captions.html").read_text(encoding="utf-8")
    assert "space_orbit" in VIZ


def test_no_filler_or_foreign_content_across_topics():
    """No dots-only scenes, no brain-memory steps or Mona Lisa script leaking into other topics."""
    import sys as _sys

    _sys.path.insert(0, str(ROOT / "scripts"))
    from render_main_topics import MAIN_TOPICS

    for _cid, topic, _mood, _voice in MAIN_TOPICS + [("x", "Some Brand New Topic", "", "")]:
        scenes = plan_scenes(build_project_script(build_research_brief(topic)))
        for s in scenes:
            assert s.visual_type != "particles", topic
            if "brain" not in topic.lower():
                assert not {"Trigger", "Encode", "Consolidate"} & set(" ".join(s.points).split()), topic
            if "mona lisa" not in topic.lower():
                assert "Louvre" not in s.narration, topic
            if s.visual_type == "kinetic_text":
                assert s.key_phrase and not s.key_phrase.endswith(("the", "as", "…")), (topic, s.key_phrase)


def test_whole_word_topic_matching():
    from engine.scripting.scriptwriter import _has
    from engine.scene_planner.planner import extract_stat

    assert not _has("cac vs ltv: the ratio that decides if a startup survives", ("mona lisa", "louvre", "painting"))
    assert not _has("why waiting 90 minutes for coffee", ("ai",)) and _has("fix ai prompts", ("ai",))
    assert extract_stat("gravity is still nearly ninety percent as strong") == ("90", "%")
    assert extract_stat("In August 1911, an employee")[0] == "1911"


def _script_episodes():
    from engine.scripting.director import parse_script_md

    eps = {}
    for f in sorted((ROOT.parent / "web" / "scripts" / "output").glob("*_scripts.md")):
        eps.update(parse_script_md(f))
    return eps


def test_every_script_scene_is_directed_to_an_animation():
    from engine.scripting.director import build_project_from_episode
    from engine.visuals.hyperframes_renderer import ALL_SCENES

    eps = _script_episodes()
    if not eps:
        pytest.skip("no script packs found")
    assert len(eps) >= 60
    for cid, ep in eps.items():
        assert len(ep.scenes) == 7, cid
        proj = build_project_from_episode(ep)
        vtypes = [raw["visual_type"] for raw in proj["scenes"]]
        # a scene may reuse an earlier animation when that is its real match (it draws its own objects),
        # but never back-to-back; the phrase composer is per-line content, so it may follow itself
        for prev, cur in zip(vtypes, vtypes[1:]):
            assert prev != cur or cur == "dynamic_scene", (cid, vtypes)
        assert len(set(vtypes)) >= 4, (cid, vtypes)
        for sc, raw in zip(ep.scenes, proj["scenes"]):
            assert sc.direction and sc.narration, (cid, raw["id"])
            from engine.visuals import bespoke
            assert raw["visual_type"] in ALL_SCENES or bespoke.resolve(raw["visual_type"]), (cid, raw["id"], raw["visual_type"])


def test_script_videos_have_no_paragraph_text_on_screen(tmp_path: Path):
    """Build every episode as a HyperFrames project and make sure no scene draws sentences:
    on-screen words are limited to numbers/short tags (subtitles carry the narration)."""
    import re as _re

    from engine.scripting.director import build_project_from_episode
    from engine.visuals.hyperframes_renderer import build_hyperframes_project

    eps = _script_episodes()
    if not eps:
        pytest.skip("no script packs found")
    for cid, ep in eps.items():
        scenes = plan_scenes(build_project_from_episode(ep))
        out = build_hyperframes_project(scenes, [s.end - s.start for s in ep.scenes], [], tmp_path / cid, fps=30)
        for i in range(len(scenes)):
            html = (out / "compositions" / f"s{i + 1}.html").read_text(encoding="utf-8")
            html = _re.sub(r"<script>.*?</script>|<style>.*?</style>", "", html, flags=_re.S)
            html = _re.sub(r'<div id="s\d+-(head|badge)"[^>]*>.*?</div>', "", html, flags=_re.S)
            for txt in _re.findall(r">([^<>]+)<", html):
                words = txt.split()
                assert len(words) <= 4, (cid, i + 1, txt.strip())


def test_animation_plugins_registered_and_context_routed():
    from engine.scripting.director import direct_scene
    from engine.visuals.hyperframes_renderer import ALL_SCENES
    from engine.visuals.plugins import load_all_plugins

    plugins = load_all_plugins()
    assert len(plugins) >= 28
    for name in plugins:
        assert name in ALL_SCENES

    # Context-accurate routing checks (no neutron stars routed to cars!)
    assert direct_scene("Glowing neutron star whipping twin lighthouse beams", "", 0, 7)[0] == "pulsar_spin"
    assert direct_scene("Tiny spacecraft whipping around a ringed planet", "", 0, 7)[0] == "gravity_slingshot"
    assert direct_scene("Venturi tunnel underbody suction", "", 1, 7)[0] == "venturi_airflow"
    assert direct_scene("Turbocharger exhaust turbine spooling", "", 1, 7)[0] == "turbo_spool"
    assert direct_scene("Brake rotor glowing at 1,000°C", "", 1, 7)[0] == "brake_thermal"
    assert direct_scene("Ion thruster firing blue xenon beam", "", 1, 7)[0] == "ion_thruster"

    # Custom per-topic plugins registered with triggers=[...]
    assert direct_scene("Superconducting maglev train floating", "", 1, 7)[0] == "maglev_levitation"
    assert direct_scene("Quantum superposition of a qubit", "", 1, 7)[0] == "quantum_superposition"

    # Dynamic script-to-animation composer (phrase-by-phrase ~1s beats)
    vt, params = direct_scene("Phrase-by-phrase beat animation of magnets at 50 km/h", "", 1, 7)
    assert vt == "dynamic_scene"
    narr = "First two magnets pull together, then they collide, and bounce apart at 50 km/h."
    sc = plan_scenes({"title": "T", "scenes": [{"id": 1, "heading": "", "narration": narr, "caption": narr, "visual_type": vt, "params": params}]})[0]
    markup, _css, js = ALL_SCENES["dynamic_scene"]("s1", 6.0, (0, 200, 255), sc)
    assert "<svg" in markup and "s1-b0" in markup and "s1-b1" in markup and "s1-b2" in markup and "Math.random" not in js


def test_retention_rules():
    from engine.scripting.retention import hook_score, lint_script
    assert hook_score("In this video we will talk about tires.") < 40
    assert hook_score("Formula 1 cars race on tires with zero tread—completely bald rubber.") >= 60
    weak = [("HOOK", "Today we are going to learn about orbits and some interesting facts about them.", 4),
            ("CORE", "Orbits are basically curved paths.", 6), ("CLOSING", "That is orbits.", 4)]
    w = " ".join(lint_script(weak))
    assert "warm-up" in w and "filler" in w and "turn" in w


def test_all_scripts_pass_retention_lint():
    from engine.scripting.director import DEFAULT_SCRIPTS_DIR, parse_script_md
    from engine.scripting.retention import lint_script
    bad = {}
    for f in sorted(Path(DEFAULT_SCRIPTS_DIR).glob("*_scripts.md")):
        for cid, ep in parse_script_md(f).items():
            w = lint_script([(s.stage, s.narration, s.end - s.start) for s in ep.scenes])
            if w:
                bad[cid] = w
    assert not bad, bad


def test_template_scripts_pass_retention_lint():
    from engine.research.researcher import build_research_brief
    from engine.scripting.retention import lint_script
    for topic in ("Why Astronauts Float in Orbit", "Why XLOOKUP Replaces VLOOKUP", "Why the sky is blue", "Compound interest"):
        proj = build_project_script(build_research_brief(topic))
        assert not lint_script([(s["stage"], s["narration"], 4) for s in proj["scenes"]]), topic


def test_energetic_delivery_plan():
    from engine.voice.delivery import spoken_sentences, stage_delivery
    hook = spoken_sentences("Astronauts are not weightless. Gravity still pulls them.", "HOOK")
    assert hook[0][0].endswith("!") and hook[1][0].endswith(".")   # captions keep the script; only speech rises
    assert hook[0][1] > stage_delivery("CORE_EXPLANATION").speed
    assert stage_delivery("THE_BIG_REVEAL").lead_in > 0
    q = spoken_sentences("Why do they float? Because they fall.", "CURIOSITY_BUILD_UP")
    assert q[0][2] >= 0.3 and q[-1][2] == 0.0                       # held beat after a question


def test_sfx_track_is_deterministic_and_aligned(tmp_path):
    import soundfile as sf
    from engine.music.sfx import build_sfx_track
    stages = ["HOOK", "RELATABLE", "THE_BIG_REVEAL", "STRONG_CLOSING"]
    durs = [3.0, 4.0, 5.0, 3.0]
    a = build_sfx_track(stages, durs, tmp_path / "a.wav", 44100, seed_key="ep")
    b = build_sfx_track(stages, durs, tmp_path / "b.wav", 44100, seed_key="ep")
    xa, sr = sf.read(str(a))
    xb, _ = sf.read(str(b))
    assert abs(len(xa) / sr - sum(durs)) < 0.01 and (xa == xb).all()
    # loud at the hook, and a hit right where the reveal starts (7 s)
    assert abs(xa[: int(0.3 * sr)]).max() > 0.2
    assert abs(xa[int(7.0 * sr): int(7.2 * sr)]).max() > 0.2


def test_director_picks_scene_specific_visuals():
    from engine.scripting.director import build_project_from_episode, find_episode
    vts = [s["visual_type"] for s in build_project_from_episode(find_episode("clip-space-1"))["scenes"]]
    assert vts[2] == "zero_g_float" and vts[3] == "free_fall_box"
    from engine.scripting.director import direct_scene
    # substring false-positives that used to fire
    assert direct_scene("Slow-motion pebble impact creating a star-crack on a windshield.", "")[0] != "lock_key"
    assert direct_scene("Historical archival-style illustration of the palace and harbor.", "")[0] != "bars"
    assert direct_scene("Pigment price bars: ultramarine towering over vermilion and earth tones.", "")[0] == "bars"


def test_bespoke_episode_overrides_library_and_passes_lint():
    from engine.scripting.director import build_project_from_episode, find_episode
    from engine.visuals import bespoke
    proj = build_project_from_episode(find_episode("clip-tech-7"))
    assert all(s["visual_type"] == f"bespoke:clip-tech-7:{s['id']}" for s in proj["scenes"])
    scenes = plan_scenes(proj)
    for sc in scenes:
        assert bespoke.lint_scene(bespoke.resolve(sc.visual_type), sc, 5.0) == [], sc.id


def test_new_episodes_must_be_bespoke(tmp_path):
    import importlib
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
    res = importlib.import_module("render_script_episodes")
    from engine.scripting.director import find_episode
    from engine.visuals import bespoke
    ep = find_episode("clip-space-2")                      # a legacy episode: library allowed (warnings)
    errors, warns = res.check_episode(ep)
    assert not any("shared" in e for e in errors) and any("shared" in w for w in warns)
    ep.clip_id = "clip-space-999"                          # same script as a brand-new id: blocked
    errors, _ = res.check_episode(ep)
    assert any("shared" in e for e in errors)
    assert bespoke.requires_bespoke("clip-space-999") and not bespoke.requires_bespoke("clip-space-2")


def test_kit_enforces_rules():
    from engine.visuals.kit import Scene
    s = Scene("t", 4.0, (1, 2, 3))
    with pytest.raises(ValueError):
        s.text("x", 0, 0, "far too many words on screen here")
    s.add('<circle id="t-c" cx="1" cy="1" r="1"/>').raw_js("tl.set('#t-c',{x:Math.random()},0);")
    with pytest.raises(ValueError):
        s.build()


def test_theme_personas():
    from engine.rendering.pipeline import _build_audio_filter
    from engine.voice.kokoro_tts import voice_lang
    from engine.voice.personas import persona_for
    voices = {persona_for(c).voice for c in ("clip-cars-1", "clip-space-1", "clip-hist-1", "clip-art-1",
                                             "clip-tech-1", "clip-math-1", "clip-career-1", "clip-biz-1")}
    assert len(voices) == 8                               # every theme sounds different
    assert voice_lang(persona_for("clip-hist-3").voice) == "b" and voice_lang("af_heart") == "a"
    assert persona_for("clip-unknown-1").voice == "af_heart"
    assert persona_for("clip-space-2").voice == "am_michael,bm_george"     # mission-control blend
    assert "aecho" in _build_audio_filter(0, 1, {}, None, voice_fx="aecho=0.8:0.6:60:0.1")
