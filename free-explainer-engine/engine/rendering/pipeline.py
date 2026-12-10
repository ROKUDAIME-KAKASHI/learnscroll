import json
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any, Callable

from engine.config_loader import ROOT_DIR, get_free_disk_gb, load_config
from engine.music.composer import generate_background_music
from engine.music.sfx import build_sfx_track
from engine.quality.checker import validate_output_mp4
from engine.research.researcher import build_research_brief
from engine.scene_planner.planner import plan_scenes
from engine.scripting.director import direct_template_project
from engine.scripting.scriptwriter import build_project_script, save_project_json
from engine.subtitles.generator import build_subtitles_from_voice, export_srt
from engine.visuals.hyperframes_renderer import build_hyperframes_project, render_hyperframes
from engine.visuals.renderer_2d import render_scene_mp4
from engine.voice.kokoro_tts import VoiceSegment, synthesize_scene_voice
from engine.voice.personas import persona_for


def _slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:48] or "explainer"


def _build_video_filter(n: int, boundaries: list[float], trans_sec: float, fps: int, rcfg: dict[str, Any]) -> str:
    """xfade chain between scene clips, then grain / vignette / grade / optional LUT."""
    parts = [f"[{i}:v]settb=AVTB,fps={fps},format=yuv420p[s{i}]" for i in range(n)]
    last = "s0"
    transition = rcfg.get("transition", "fade")
    for i in range(1, n):
        if trans_sec > 0:
            # each boundary is the absolute time the next scene's audio starts;
            # the previous clip carries a tail so the blend happens on top of it
            parts.append(
                f"[{last}][s{i}]xfade=transition={transition}:duration={trans_sec:.3f}:offset={boundaries[i - 1]:.4f}[x{i}]"
            )
        else:
            parts.append(f"[{last}][s{i}]concat=n=2:v=1:a=0[x{i}]")
        last = f"x{i}"

    finish = []
    lut = str(rcfg.get("lut_path", "") or "")
    if lut:
        lut_path = (ROOT_DIR / lut) if not Path(lut).is_absolute() else Path(lut)
        if lut_path.exists():
            escaped = lut_path.resolve().as_posix().replace(":", "\\:")
            finish.append(f"lut3d=file='{escaped}'")
    contrast = float(rcfg.get("contrast", 1.0))
    saturation = float(rcfg.get("saturation", 1.0))
    if contrast != 1.0 or saturation != 1.0:
        finish.append(f"eq=contrast={contrast}:saturation={saturation}")
    if rcfg.get("vignette", True):
        finish.append("vignette=angle=PI/6")
    grain = int(rcfg.get("grain", 0))
    if grain > 0:
        finish.append(f"noise=alls={grain}:allf=t")
    finish.append("format=yuv420p")
    parts.append(f"[{last}]" + ",".join(finish) + "[vout]")
    return ";".join(parts)


def _build_audio_filter(voice_idx: int, music_idx: int, acfg: dict[str, Any], sfx_idx: int | None = None,
                        voice_fx: str = "") -> str:
    """Voice mastered for phone speakers (presence lift + compression), music ducked under the voice,
    optional sound-effects layer on top, whole mix normalised to the loudness reels/shorts are played
    at (-14 LUFS)."""
    sfx_in = f"[{sfx_idx}:a]" if sfx_idx is not None else ""
    n_in = 3 if sfx_in else 2
    if not acfg.get("master", True):
        return f"[{voice_idx}:a][{music_idx}:a]{sfx_in}amix=inputs={n_in}:duration=first:dropout_transition=2:normalize=0[aout]"
    lufs = float(acfg.get("loudness_lufs", -14))
    return (
        f"[{voice_idx}:a]{voice_fx + ',' if voice_fx else ''}highpass=f=70,equalizer=f=3200:t=q:w=1.2:g=2.5,equalizer=f=250:t=q:w=1:g=-1.5,"
        f"acompressor=threshold=0.1:ratio=3:attack=8:release=120:makeup=2,asplit=2[vo][vkey];"
        f"[{music_idx}:a][vkey]sidechaincompress=threshold=0.035:ratio=8:attack=20:release=350[mus];"
        f"[vo][mus]{sfx_in}amix=inputs={n_in}:duration=first:dropout_transition=2:normalize=0,"
        f"loudnorm=I={lufs}:TP=-1.5:LRA=9[aout]"
    )


def _persona_and_voice(cfg: dict[str, Any], project: dict[str, Any] | None, slug: str, voice: str | None):
    persona = None
    if cfg["voice"].get("personas", True) and not voice:
        persona = persona_for(str((project or {}).get("clip_id") or slug))
    return persona, voice or (persona.voice if persona else cfg["voice"]["default_voice"])


def _voice_segments(scenes, cfg: dict[str, Any], selected_voice: str, persona, prefer_kokoro: bool) -> list[VoiceSegment]:
    """One voice WAV per scene. Cached by text + voice + delivery, so a second call is instant."""
    voice_cache = ROOT_DIR / cfg["voice"]["cache_dir"]
    model_dir = ROOT_DIR / cfg["voice"].get("model_dir", cfg["voice"]["cache_dir"])
    return [
        synthesize_scene_voice(
            scene_id=scene.id,
            text=scene.narration,
            cache_dir=voice_cache,
            voice=selected_voice,
            lang_code=cfg["voice"]["lang_code"],
            speed=float(cfg["voice"]["speed"]),
            pause_sec=float(cfg["voice"]["pause_between_scenes_sec"]),
            sample_rate=int(cfg["video"]["audio_sample_rate"]),
            prefer_kokoro=prefer_kokoro,
            model_dir=model_dir,
            stage=scene.stage,
            energetic=bool(cfg["voice"].get("energetic", True)),
            persona=persona,
        )
        for scene in scenes
    ]


def prewarm_voice(project: dict[str, Any], slug: str, voice: str | None = None, prefer_kokoro: bool = True) -> dict[str, Any]:
    """Record the narration and its word timings ahead of the render (same cache keys as run_pipeline).

    The voice only depends on the script, so the studio runs this while the scene animations are being
    built; the render then finds every WAV and caption timing cached.
    """
    cfg = load_config()
    persona, selected_voice = _persona_and_voice(cfg, project, slug, voice)
    scenes = plan_scenes(project)
    segs = _voice_segments(scenes, cfg, selected_voice, persona, prefer_kokoro)
    scfg = cfg["subtitles"]
    timed = 0
    if scfg.get("word_timing", True):
        cues = build_subtitles_from_voice(
            segs, word_timing=True, whisper_model=scfg.get("whisper_model", "base.en"),
            model_dir=ROOT_DIR / scfg.get("whisper_model_dir", "models/whisper"),
            max_chars_per_cue=int(scfg.get("max_chars_per_line", 28)) + 4,
        )
        timed = sum(1 for c in cues if c.words)
    return {"scenes": len(segs), "seconds": round(sum(s.duration_sec for s in segs), 2),
            "engine": segs[0].engine_used if segs else None, "timed_cues": timed}


def run_pipeline(
    topic: str,
    duration_target: int = 45,
    voice: str | None = None,
    mood: str | None = None,
    prefer_kokoro: bool = True,
    progress_cb: Callable[[str], None] | None = None,
    engine: str | None = None,
    project: dict[str, Any] | None = None,
    slug: str | None = None,
) -> dict[str, Any]:
    """Execute the full 12-step local explainer video generation pipeline.

    Pass `project` (e.g. from engine.scripting.director.build_project_from_episode) to render a
    script written in the script.md format: research/scriptwriting are skipped and every scene's
    animation comes from that script's visual direction.
    """
    def log(msg: str):
        if progress_cb:
            progress_cb(msg)

    cfg = load_config()
    slug = slug or _slugify(topic)
    proj_dir = ROOT_DIR / cfg["paths"]["projects_dir"] / slug
    temp_dir = proj_dir / "temp"
    proj_dir.mkdir(parents=True, exist_ok=True)
    temp_dir.mkdir(parents=True, exist_ok=True)

    out_dir = ROOT_DIR / cfg["paths"]["output_dir"]
    out_dir.mkdir(parents=True, exist_ok=True)

    # narrator persona per theme (engine/voice/personas.py); an explicit `voice` overrides it
    persona, selected_voice = _persona_and_voice(cfg, project, slug, voice)
    if persona:
        log(f"    Narrator persona: {persona.name} ({persona.voice})")
    selected_mood = mood or cfg["music"]["default_mood"]

    if project is None:
        log(f"[1-3] Researching & decomposing topic: {topic}")
        brief = build_research_brief(topic, offline_mode=True)
        (proj_dir / "research_brief.json").write_text(json.dumps(brief.to_dict(), indent=2), encoding="utf-8")

        log("[4] Generating & validating 7-part explainer script JSON...")
        project = build_project_script(
            brief=brief,
            duration_target=duration_target,
            voice=selected_voice,
            mood=selected_mood,
            resolution=f"{cfg['video']['width']}x{cfg['video']['height']}",
            fps=int(cfg["video"]["fps"]),
        )
        # generic template visuals are re-directed from each scene's own narration
        project = direct_template_project(project)
        log("    No script episode for this topic: using the built-in template. For a fully directed video, "
            "write the episode in script.md format first (skill: new-explainer-video).")
    else:
        log(f"[1-4] Using script episode '{project.get('clip_id', topic)}' ({len(project['scenes'])} directed scenes)")
        selected_mood = mood or project["scenes"][0].get("music_mood", selected_mood)
    save_project_json(project, proj_dir / "project.json")

    log("[5] Planning scenes...")
    scenes = plan_scenes(project)

    log("[7] Generating local voiceover per scene...")
    voice_segments = _voice_segments(scenes, cfg, selected_voice, persona, prefer_kokoro)

    total_duration = sum(s.duration_sec for s in voice_segments)
    log(f"    Voiceover total: {total_duration:.2f}s (engine: {voice_segments[0].engine_used})")

    log("[8] Synthesizing original procedural background music...")
    music_wav = temp_dir / "music.wav"
    generate_background_music(
        duration_sec=total_duration,
        out_wav=music_wav,
        mood=selected_mood,
        sample_rate=int(cfg["music"]["sample_rate"]),
        volume_db=float(cfg["music"]["volume_db"]),
        seed_key=str(project.get("clip_id") or slug or topic),
    )

    acfg = cfg.get("audio", {})
    sfx_wav = None
    if acfg.get("sfx", True):
        log("[8b] Designing sound effects on the scene beats (hook hit, whooshes, reveal riser, chime)...")
        sfx_wav = build_sfx_track([sc.stage for sc in scenes], [s.duration_sec for s in voice_segments],
                                  temp_dir / "sfx.wav", sample_rate=int(cfg["music"]["sample_rate"]),
                                  seed_key=str(project.get("clip_id") or slug or topic),
                                  volume=float(acfg.get("sfx_volume", 0.5)))

    log("[9] Generating synchronized subtitles (.srt)...")
    scfg = cfg["subtitles"]
    cues = build_subtitles_from_voice(
        voice_segments,
        word_timing=bool(scfg.get("word_timing", True)),
        whisper_model=scfg.get("whisper_model", "base.en"),
        model_dir=ROOT_DIR / scfg.get("whisper_model_dir", "models/whisper"),
        max_chars_per_cue=int(scfg.get("max_chars_per_line", 28)) + 4,
    )
    timed = sum(1 for c in cues if c.words)
    log(f"    {len(cues)} caption cues ({'word-timed by Whisper' if timed else 'estimated timing'})")
    srt_path = out_dir / f"{slug}.srt"
    export_srt(cues, srt_path)

    rcfg = cfg.get("render", {})
    fps = int(cfg["video"]["fps"])
    trans_sec = float(rcfg.get("transition_sec", 0.35)) if len(scenes) > 1 else 0.0

    engine = str(engine or rcfg.get("engine", "hyperframes")).lower()
    scene_mp4s: list[Path] = []
    boundaries: list[float] = []  # absolute start time of each scene after the first
    cursor = 0.0
    if engine == "hyperframes":
        log(f"[6] Building HyperFrames HTML project + rendering in headless Chrome ({fps}fps)...")
        hf_dir = build_hyperframes_project(
            scenes, [s.duration_sec for s in voice_segments], cues, proj_dir / "hyperframes", fps=fps, transition_sec=trans_sec
        )
        scene_mp4s.append(
            render_hyperframes(hf_dir, temp_dir / "video_only.mp4", fps,
                               cli_version=str(rcfg.get("hyperframes_cli_version", "0.10.2")),
                               quality=str(rcfg.get("hyperframes_quality", "looks")))
        )
        trans_sec = 0.0  # cross-fades already happen inside the HTML scenes
    else:
        log(f"[6] Rendering scenes with Pillow at {cfg['video']['width']}x{cfg['video']['height']} {fps}fps...")
    for idx, (scene, seg) in enumerate(zip(scenes, voice_segments) if engine != "hyperframes" else []):
        is_last = idx == len(scenes) - 1
        s_mp4 = temp_dir / f"scene_{scene.id}.mp4"
        render_scene_mp4(
            scene=scene,
            duration_sec=seg.duration_sec,
            cues=cues,
            scene_start_sec=cursor,
            out_mp4=s_mp4,
            fps=fps,
            # extra frames (+2 safety) so the cross-fade never eats into the next scene's timing
            tail_sec=0.0 if is_last else trans_sec + 2.0 / fps,
            supersample=int(rcfg.get("supersample", 2)),
            bloom=bool(rcfg.get("bloom", True)),
        )
        scene_mp4s.append(s_mp4)
        cursor += seg.duration_sec
        if not is_last:
            boundaries.append(round(cursor * fps) / fps)

    log("[10] Assembling final MP4 with FFmpeg (transitions + film finish)...")
    voice_concat_txt = temp_dir / "voice_concat.txt"
    voice_concat_txt.write_text(
        "\n".join(f"file '{s.wav_path.resolve().as_posix()}'" for s in voice_segments),
        encoding="utf-8",
    )
    narration_wav = temp_dir / "narration_full.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(voice_concat_txt), "-c", "copy", str(narration_wav)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    final_mp4 = out_dir / f"{slug}.mp4"
    video_filter = _build_video_filter(len(scene_mp4s), boundaries, trans_sec, fps, rcfg)
    n = len(scene_mp4s)
    cmd = ["ffmpeg", "-y"]
    for p in scene_mp4s:
        cmd += ["-i", str(p)]
    cmd += ["-i", str(narration_wav), "-i", str(music_wav)]
    if sfx_wav is not None:
        cmd += ["-i", str(sfx_wav)]
    cmd += [
        "-filter_complex",
        video_filter + ";" + _build_audio_filter(n, n + 1, acfg, n + 2 if sfx_wav is not None else None,
                                                     voice_fx=persona.fx if persona else ""),
        "-map", "[vout]",
        "-map", "[aout]",
        "-c:v", cfg["video"]["codec"],
        "-preset", cfg["video"]["preset"],
        "-crf", str(cfg["video"]["crf"]),
        "-pix_fmt", "yuv420p",
        "-r", str(fps),
        "-c:a", cfg["video"]["audio_codec"],
        "-b:a", cfg["video"]["audio_bitrate"],
        "-ar", str(cfg["video"]["audio_sample_rate"]),
        "-movflags", "+faststart",
        "-shortest",
        str(final_mp4),
    ]
    res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg final assembly failed:\n{res.stderr[-2000:]}")

    if cfg["hardware"].get("cleanup_temp", True):
        shutil.rmtree(temp_dir, ignore_errors=True)

    log("[11-12] Running quality check...")
    qc = validate_output_mp4(
        final_mp4,
        expected_width=int(cfg["video"]["width"]),
        expected_height=int(cfg["video"]["height"]),
        expected_fps=int(cfg["video"]["fps"]),
    )

    return {
        "topic": topic,
        "project_dir": str(proj_dir),
        "mp4_path": str(final_mp4),
        "srt_path": str(srt_path),
        "voice_engine": voice_segments[0].engine_used,
        "qc": qc,
        "free_disk_gb": get_free_disk_gb(),
    }
