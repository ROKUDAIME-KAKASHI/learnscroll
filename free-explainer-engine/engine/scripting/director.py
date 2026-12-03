"""Script-driven videos: parse episodes written in the script.md format and direct every
scene's animation from its "scene-by-scene visual direction".

    episodes = parse_script_md(Path("../web/scripts/output/cars_space_scripts.md"))
    project = build_project_from_episode(episodes["clip-cars-1"])

Each of the 7 scenes keeps its narration (voiceover) and gets a visual_type + params chosen
by `direct_scene()` from the direction sentence. No scene is ever "text on screen": every
archetype is an animation, and on-screen words are limited to numbers and short tags.
"""
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import engine.visuals.hf_icons_extra  # noqa: F401  (extra icons + keyword rules)
from engine.visuals.hf_archetypes import pick_icon
from engine.visuals.plugins import PLUGIN_RULES, load_all_plugins

load_all_plugins()

STAGES = ["HOOK", "RELATABLE_CONNECTION", "CURIOSITY_BUILD_UP", "CORE_EXPLANATION", "BIG_REVEAL",
          "REAL_WORLD_APPLICATION", "STRONG_CLOSING"]
_TS = r"(\d+:\d{2})\s*[–—-]\s*(\d+:\d{2})"


@dataclass
class EpisodeScene:
    start: float
    end: float
    stage: str
    narration: str
    direction: str


@dataclass
class Episode:
    clip_id: str
    title: str
    scenes: list[EpisodeScene] = field(default_factory=list)


def _secs(ts: str) -> float:
    m, s = ts.split(":")
    return int(m) * 60 + int(s)


def _bullets(block: str) -> list[tuple[float, float, str, str]]:
    """Timestamped bullets in any of the three markdown styles used by the packs."""
    out = []
    for line in block.splitlines():
        raw = line.strip()
        if not raw.startswith("-"):
            continue
        clean = raw.lstrip("- ").replace("**", "")
        # styles: "`0:00–0:04`: x" | "0:00–0:04 (Hook): x" | "[0:00–0:05] Hook: x" | "0:00–0:05: x"
        m = re.match(r"`?\[?" + _TS + r"\]?`?", clean)
        if not m:
            continue
        start, end = m.group(1), m.group(2)
        rest = clean[m.end():].strip()
        stage = ""
        pm = re.match(r"\(([^)]*)\)\s*:?\s*", rest)
        if pm:
            stage, rest = pm.group(1), rest[pm.end():]
        else:
            nm = re.match(r"([A-Za-z][A-Za-z \-']{2,40}):\s+", rest)
            if nm:
                stage, rest = nm.group(1), rest[nm.end():]
        text = rest.lstrip(":").strip()
        out.append((_secs(start), _secs(end), stage.strip(), text))
    return out


def _section(ep_text: str, heading_pat: str) -> str:
    """Text from a heading (numbered bold item or ### heading) to the next one."""
    m = re.search(r"(?:^|\n)\s*(?:#+\s*)?(?:\d+\.\s*)?(?:\*\*)?[^\n]*" + heading_pat + r"[^\n]*\n(.*?)(?=\n\s*(?:#+\s*)?\d+\.\s*(?:\*\*)?[A-Z]|\n---|\Z)",
                  ep_text, re.S | re.I)
    return m.group(1) if m else ""


def parse_script_md(path: Path) -> dict[str, Episode]:
    text = Path(path).read_text(encoding="utf-8")
    episodes: dict[str, Episode] = {}
    for chunk in re.split(r"\n(?=## Episode )", text):
        head = re.match(r"## Episode \d+ \(`([^`]+)`\):\s*(.+)", chunk)
        if not head:
            continue
        cid, title = head.group(1), head.group(2).strip()
        vo = _bullets(_section(chunk, r"voiceover"))
        vd = _bullets(_section(chunk, r"visual direction"))
        scenes = []
        for i, (s, e, stage, narr) in enumerate(vo):
            direction = ""
            for (vs, ve, _, vtext) in vd:  # match by overlapping time window
                if vs <= s < ve or s <= vs < e:
                    direction = vtext
                    break
            if not direction and i < len(vd):
                direction = vd[i][3]
            st = re.sub(r"[^A-Z]+", "_", stage.upper()).strip("_") if stage else ""
            st = {"CURIOSITY_BUILD_UP": "CURIOSITY_BUILD_UP", "STRONG_CLOSING": "STRONG_CLOSING"}.get(st, st)
            scenes.append(EpisodeScene(s, e, st or STAGES[min(i, len(STAGES) - 1)], narr.strip(), direction))
        episodes[cid] = Episode(cid, title, scenes)
    return episodes


# =========================================================================== parameter extraction

_NUM = re.compile(r"([~+\-−]?)(\d[\d,]*(?:\.\d+)?)\s*(\+)?\s*(%|x\b|°c|°f|[a-zµ/]+(?:\s*/\s*[a-z]+)?(?:\s+[a-z]+)?)?", re.I)


_UNITS = (r"%|x|°c|°f|km(?:/h|/s)?|kph|mph|m/s|m|cm|mm|µm|nm|µs(?:/day)?|ms|s|sec|seconds?|minutes?|hours?|days?|"
          r"earth days|years?|yrs|rpm|g|kg|tons?|hp|kw|kwh|v|w|mb|gb|tb|tbps|gbps|billion(?: km)?|million|trillion|"
          r"digits|people|pairs|folds|times|degrees|°|light[- ]years?|au")


def extract_numbers(text: str) -> list[tuple[float, str]]:
    out = []
    for m in _NUM.finditer(text):
        sign, num, plus, unit = m.groups()
        try:
            v = float(num.replace(",", ""))
        except ValueError:
            continue
        if sign in ("-", "−"):
            v = -v
        unit = (unit or "").strip()
        if re.fullmatch(r"(bce|bc|ce|ad)", unit, re.I):
            continue  # years are handled separately
        if unit.lower().startswith("x"):
            unit = "x"
        # keep real units only ("1959 rigid sedan" must not become 1,959 "rigid")
        if unit and not re.fullmatch(_UNITS, unit.lower()):
            unit = ""
        if not unit and 1000 <= v <= 2100 and v == int(v) and "," not in num:
            continue  # a bare year is not a quantity
        out.append((v, unit))
    return out


def extract_years(text: str) -> list[tuple[int, str]]:
    out = []
    for m in re.finditer(r"(\d{1,4}(?:,\d{3})?)\s*(BCE|BC|CE|AD)\b", text):
        y = int(m.group(1).replace(",", ""))
        out.append((-y if m.group(2).upper() in ("BCE", "BC") else y, text[max(0, m.start() - 40): m.end() + 20]))
    for m in re.finditer(r"(?<![\d,.])(1[0-9]{3}|20[0-2][0-9])(?!\s*(?:BCE|BC|CE|AD|\d|%|km|m\b))", text):
        y = int(m.group(1))
        if all(abs(y - yy) > 0 for yy, _ in out):
            out.append((y, text[max(0, m.start() - 40): m.end() + 20]))
    return out


def _short(s: str, n: int = 3) -> str:
    words = [w for w in re.sub(r"[`*\"()]", "", s).split() if w.lower() not in ("a", "an", "the", "of", "into", "onto")]
    return " ".join(words[:n])


def _sides(direction: str) -> tuple[dict, dict] | None:
    body = direction.split(":", 1)[1] if ":" in direction[:60] else direction
    # drop framing words so tags name the things, not the shot ("Split screen comparing ...")
    body = re.sub(r"^\s*(?:quick visual contrast|split[- ]screen|split view|split horizon|side-by-side|scale comparison|"
                  r"comparing|contrasting|diagram highlighting)\s*(?:comparing|of|showing|between)?\s*", "", body, flags=re.I)
    parts = re.split(r"\s+vs\.?\s+|\s+versus\s+|\s+beside\s+|\s+contrasted with\s+|\s+compared (?:to|with)\s+|\s+against\s+", body, maxsplit=1, flags=re.I)
    if len(parts) != 2:
        m = re.search(r"(.+?)\s+on (?:the )?left,?\s+(.+?)\s+on (?:the )?right", body, re.I)
        if not m:
            return None
        parts = [m.group(1), m.group(2)]
    out = []
    used: set[str] = set()
    for side in parts:
        ic = pick_icon(side.lower(), used)
        if ic:
            used.add(ic)
        nums = extract_numbers(side)
        v, u = (nums[0] if nums else (None, ""))
        out.append({"text": _short(side), "icon": ic, "value": v, "unit": u})
    return out[0], out[1]


def _shape(text: str) -> str:
    t = text.lower()
    for pat, shape in ((r"spike|sharp|peak", "spike"), (r"wide|low curve|gentle|spread", "wide"), (r"flat|wall|plateau", "flat"),
                       (r"arch|hump|bell", "arch"), (r"cube|v³|cubic", "cubic"), (r"decay|drop|fall|declin|shrink", "decay"),
                       (r"wobbl|oscillat|flicker", "wobble")):
        if re.search(pat, t):
            return shape
    return "growth"


def scene_icons(direction: str, narration: str, n: int = 3) -> list[str]:
    used: set[str] = set()
    out = []
    for chunk in re.split(r"[,.;:—]|\bvs\.?\b|->|→", direction.lower()) + re.split(r"[,.;:—]", narration.lower()):
        ic = pick_icon(chunk, used)
        if ic:
            used.add(ic)
            out.append(ic)
        if len(out) >= n:
            break
    return out


# =========================================================================== the director

RULES: list[tuple[str, str]] = [
    # --- High-specificity topic/structural rules ---
    (r"cannonball", "newton_cannon"),
    (r"gravity meter", "gravity_altitude"),
    (r"footprint|contact area|contact patch", "tire_contact"),
    (r"seafloor|undersea cable|ocean floor", "packet_journey"),
    (r"next-episode|next episode|end card|transition card|summary card|teaser card|quiz prompt|closing line|"
     r"transition to (?:the )?(?:episode|series)|rocket-launch transition|callout \+ next|transition arrow|wrap up|title card", "end_card"),
    (r"frame lifted|empty hooks|empty wall", "empty_wall"),
    (r"\bdoors\b|\bdoor [123]\b|\bgoat", "doors"),
    # --- Cars & mechanical engineering plugins (must precede generic 'compare'/'flow_chain') ---
    (r"venturi|ground[- ]effect|underbody|flat race floor|suction cup", "venturi_airflow"),
    (r"turbo|anti-lag|exhaust manifold|compressor wheel|boost gauge|spool", "turbo_spool"),
    (r"brake rotor|brake disc|carbon-ceramic|brake.*caliper|caliper.*brake|thermal shock", "brake_thermal"),
    (r"active suspension|pothole|speed bump|road-scan|wheel actuator", "active_suspension"),
    (r"two-stroke|four-stroke|piston|crank ?shaft|side ports|cylinder", "piston_cycle"),
    (r"wind tunnel|aerodynamic|laminar|wake vortex|streamlines.*car|drag.*air", "aerodynamic_drag"),
    (r"regenerative|regen brak|recharging.*battery|kinetic.*battery", "regen_braking"),
    (r"differential|inner wheel|outer wheel|axle.*corner", "differential_turn"),
    (r"crumple zone|safety cage|crash rail|accordion", "crumple_impact"),
    (r"tire.*asphalt|slick.*pores|wet-weather|tire tread", "tire_grip"),
    # --- Space & astrophysics plugins ---
    (r"slingshot|gravity assist|steal.*speed|whipping around a.*planet", "gravity_slingshot"),
    (r"gravity turn|sideways.*orbit|rocket.*horizon|vertical launch.*orbital", "rocket_gravity_turn"),
    (r"neutron star|pulsar|lighthouse beam|700.*rotations|spinning.*star", "pulsar_spin"),
    (r"lagrange|l1 to l5|\bl2\b|balance zone", "lagrange_points"),
    (r"ion thruster|ion exhaust|xenon|electric grid.*beam|ion beam", "ion_thruster"),
    (r"black hole|accretion|event horizon|m87|sagittarius|photon ring", "black_hole_lens"),
    (r"redshift|wavelength.*stretch|infrared.*stretch|cosmic stretch", "redshift_stretch"),
    (r"gold mirror|hexagonal.*mirror|jwst.*unfold|telescope mirror", "telescope_mirror"),
    (r"greenhouse|martian.*sunset|dust.*scatter|planet.*atmosphere", "planet_atmosphere"),
    (r"eclipse|transit.*star|light curve", "eclipse_transit"),
    # --- Science, math & tech plugins ---
    (r"pendulum|harmonic|resonance|metronome", "pendulum_oscillate"),
    (r"prism|rainbow.*spectrum|refract", "prism_spectrum"),
    (r"lithium|battery cell|anode|cathode|charging bar", "battery_charge"),
    (r"packet.*rout|multi-hop|latency|routing", "data_packet_route"),
    (r"\bdna\b|double helix|base pair", "dna_helix"),
    (r"doppler|moving emitter|compressed wavefront", "doppler_effect"),
    (r"heat engine|hot source|cold sink|carnot", "heat_engine"),
    (r"radar|lidar|sonar sweep", "radar_sweep"),
    # --- Structural & visual archetypes ---
    (r"^(?:quick )?icons?:|^quick icons", "icon_burst"),
    (r"lines connecting|connecting every|\bmesh\b|\bnodes\b", "network"),
    (r"number line|\bruler\b|milestones|\bfolds\b|mm caliper", "scale_ruler"),
    (r"\bgraphs?\b|\bcurves?\b|chart|\bplot\b|histogram|distribution", "line_graph"),
    (r"equation|formula|∝|identity|\b[a-z]\s*=\s*\S|`[^`]*=[^`]*`", "equation"),
    (r"timeline|date markers|date stamp|\bbce\b|centuries|multi-century|millenni", "timeline_scale"),
    (r"exploded|cross-section|\blayers?\b|\bstack|cutaway|\s\+\s", "layers"),
    (r"->|→", "flow_chain"),
    (r"\bvs\.?\b|versus|side-by-side|comparing|compared|contrasted with|juxtapos", "compare"),
    # --- General visual archetypes ---
    (r"drag-strip|swerv|chicane|go-kart|tight corner|parallel park", "vehicle_run"),
    (r"badges|icons of|icons? .*lighting up|pop in|\blogos\b|montage|quick cuts|flashes of|examples", "icon_burst"),
    (r"gauge|needle|speedometer|tachometer|thermometer|\bmeter\b|counter|timer|ticker|readout|\bdial\b|\bclock\b|stopwatch", "gauge"),
    (r"padlock|encrypt|cipher|private key|public key|ciphertext|\bvault\b|\bshield\b|protected", "lock_key"),
    (r"(?<!heat )(?<!mental-)\bmap\b|\bpin\b|gps dot|street corner|navigation", "map_pin"),
    (r"painting|canvas|museum|gallery|\bprints?\b|milkmaid|ambassadors|portrait|frieze|brushwork|fresco|sculptor|caricature|sketch", "artwork"),
    (r"\bwaves?\b|sine|wavelength|vibrat|sound|radio beam|frequency|eardrum", "waves"),
    (r"\bmorph(?:ing|s)?\b|turning into|snapping into|dissolving into|transforms? into", "morph"),
    (r"crash|impact|collision|shatter|crack|explosion|\bflash\b(?! cell| memory| storage)|smash|pebble|ripped|\btear\b", "impact"),
    (r"\bgears?\b|\baxle\b|gearbox|transmission|\bshaft\b|mechanism|reduction gear", "gears"),
    (r"spacetime|orbit|planet|satellite|\bearth\b(?! tones)|venus|mars|mercury|galax|\bstars?\b|"
     r"jwst|voyager|solar|\bmoon\b|cosmic|telescope|night sky|supernova|astronaut", "space"),
    (r"\bflow|pulse|arrows?|current|packet|hopping|\bbeam\b|travel|stream|channel|energy|\bhops?\b|route|relay|domino", "flow_chain"),
    (r"molecule|particle|\bair\b|oxygen|smoke|\brain\b|raindrops?|\bdust\b|\bheat\b|thermal|steam|\bgas\b|\bwind\b", "particle_field"),
    (r"spiral|fibonacci|golden|sunflower|nautilus|phyllotaxis|leaves|\bplant\b|\bseed\b|\bbud\b|meristem|\bstem\b", "spiral"),
    (r"\bgrid\b|tiles|pixel|\bqr\b|squares|modules|matrix", "grid"),
    (r"crowd|silhouettes|people|audience|soldiers|scholars|students|tourists|faces", "crowd"),
    (r"\bbars?\b|scale comparison|percentage|\bratio\b|\d+\s*%", "bars"),
]


_DIVERSE_FALLBACKS = (
    "flow_chain", "particle_field", "waves", "gauge", "bars",
    "layers", "line_graph", "impact", "morph", "grid",
    "radar_sweep", "pendulum_oscillate", "doppler_effect", "dynamic_scene",
)


def direct_scene(direction: str, narration: str, index: int = 0, total: int = 7,
                 exclude: set[str] | None = None, avoid: str = "") -> tuple[str, dict[str, Any]]:
    """Pick the animation for one scene and extract its parameters."""
    d = direction or narration
    t = d.lower()
    blocked = exclude or set()
    vtype = ""
    if index == total - 1 and re.search(r"\bcard\b|teaser|next-episode|next episode|quiz|transition", t):
        vtype = "end_card"  # the closing card always wins over any object it mentions
    else:
        reused = ""  # best match that was already used earlier in the episode
        for pat, name in [*PLUGIN_RULES, *RULES]:
            if re.search(pat, t):
                if name == "compare" and _sides(d) is None:
                    continue
                if name in blocked:
                    reused = reused or name
                    continue
                vtype = name
                break
        # A scene whose only match was used earlier keeps that animation (it still shows this
        # scene's own objects and numbers) instead of an unrelated one; only back-to-back repeats
        # are avoided.
        if not vtype and reused and reused != avoid:
            vtype = reused
    if not vtype and index == total - 1 and re.search(r"\bcard\b|takeaway|next", t):
        vtype = "end_card"
    if not vtype:
        # nothing in the direction names an animation: compose one from its own objects and verbs
        vtype = "dynamic_scene" if direction else "hero"
    params: dict[str, Any] = {"direction": direction, "icons": scene_icons(d, narration)}
    nums = extract_numbers(" ".join(re.findall(r"`([^`]+)`", d))) or extract_numbers(d) or extract_numbers(narration)
    params["numbers"] = nums
    years = extract_years(d) or extract_years(narration)
    if vtype == "timeline_scale":
        years = sorted({*extract_years(d), *extract_years(narration)}, key=lambda x: x[0])
    params["years"] = years
    forms = [f for f in re.findall(r"`([^`]+)`", d) if re.search(r"=|∝", f)]
    if forms:
        params["formula"] = forms[-1]
    elif vtype == "equation":
        m = re.search(r"([\w\s\^²³π∝×+\-*/.]+=[\w\s\^²³π∝×+\-*/.]+)", d)
        params["formula"] = (m.group(1).strip() if m else _short(d, 4))
    sides = _sides(d)
    if sides:
        params["left"], params["right"] = sides
    if re.search(r"->|→", d):
        parts = [p.strip(" .") for p in re.split(r"->|→", d.split(":", 1)[-1])]
        params["parts"] = [_short(p.split(" to ")[-1], 3) for p in parts if p][:4]
    elif re.search(r"\s\+\s", d):
        params["parts"] = [_short(p, 3) for p in re.split(r"\s\+\s", d.split(":", 1)[-1])][:4]

    if vtype == "morph":
        m = re.split(r"\bmorph(?:ing|s)?(?: into| from)?|turning into|snapping into|dissolving into|transforms? into|\bto\b", d, maxsplit=1, flags=re.I)
        used: set[str] = set()
        mi = []
        for side in m[:2]:
            ic = pick_icon(side.lower(), used)
            if ic:
                used.add(ic)
                mi.append(ic)
        params["morph_icons"] = mi
    if vtype == "icon_burst":
        tick = re.findall(r"`([^`]+)`", d)
        if tick:
            params["parts"] = [_short(x, 2) for x in tick][:6]
        else:
            body = re.split(r"\bof\b|:", d, maxsplit=1)[-1]
            params["parts"] = [_short(x, 2) for x in re.split(r",\s*|\s+and\s+", body) if x.strip()][:6]

    # variants
    if vtype == "gauge":
        params["variant"] = ("thermo" if re.search(r"thermo|temperature|°c", t)
                             else "timer" if re.search(r"timer|clock|ticker|counter|hours|µs|days|seconds", t) else "dial")
    elif vtype == "waves":
        params["variant"] = ("redshift" if re.search(r"redshift|stretch|longer", t) else "cancel" if re.search(r"cancel|anti|opposite|silence|flat ?line|colliding", t)
                             else "decay" if re.search(r"vacuum|disappear|dies|muted|pumped out", t) else "travel")
    elif vtype == "impact":
        params["variant"] = "burst" if re.search(r"explosion|\bflash\b|supernova|burst", t) else "hit"
        params["target_icon"] = "glass" if re.search(r"glass|windshield|window|pane", t) else ("car" if re.search(r"crash|car|sedan", t) else "shield")
        params["mover_icon"] = "car" if re.search(r"crash|sedan|car", t) else ("drop" if "pebble" in t else (params["icons"] or ["rocket"])[0])
    elif vtype == "space":
        params["variant"] = ("blackhole" if re.search(r"black hole|accretion|event horizon|m87|sagittarius", t)
                             else "spacetime" if re.search(r"spacetime|funnel|curved|warp", t)
                             else "solar" if re.search(r"solar system|line-up|lineup|mercury|venus|orbit rings", t)
                             else "sky" if re.search(r"night sky|twinkl|time-lapse|starlight hitting|stars above", t) else "orbits")
        params["highlight"] = [nm for nm in ("mercury", "venus", "earth", "mars") if nm in t]
    elif vtype == "particle_field":
        params["variant"] = ("rain" if re.search(r"\brain\b|raindrop|downpour|wet road", t) else "heat" if re.search(r"heat|thermal|\bhot\b|glow|fire|infrared", t)
                             else "molecules" if re.search(r"molecule|oxygen|cylinder|packing|compress|\bgas\b", t) else "air")
    elif vtype == "map_pin":
        params["variant"] = "drift" if re.search(r"drift|off-course|snap", t) else "drop"
    elif vtype == "lock_key":
        params["variant"] = "intercept" if re.search(r"hacker|intercept", t) else "send"
    elif vtype == "line_graph":
        if sides:
            params["shapes"] = [_shape(sides[0]["text"] + " " + d.split(" vs")[0]), _shape(sides[1]["text"] + " " + d.split(" vs")[-1])]
            params["tags"] = [sides[0]["text"], sides[1]["text"]]
        else:
            params["shapes"] = [_shape(d)]
    return vtype, params


_MOODS = {
    "cars": "curiosity", "space": "scientific", "hist": "documentary", "art": "ambient",
    "tech": "technology", "math": "educational", "code": "technology", "ai": "technology",
    "data": "technology", "fin": "educational", "biz": "documentary", "career": "educational",
    "comm": "curiosity", "psych": "curiosity", "prod": "ambient", "design": "curiosity",
    "health": "scientific", "writing": "educational",
}


def build_project_from_episode(ep: Episode, voice: str = "af_heart", mood: str | None = None, fps: int = 30) -> dict[str, Any]:
    pack = ep.clip_id.split("-")[1] if "-" in ep.clip_id else ""
    mood = mood or _MOODS.get(pack, "curiosity")
    scenes = []
    used_vtypes: set[str] = set()
    n = len(ep.scenes)
    for i, sc in enumerate(ep.scenes):
        prev = scenes[-1]["visual_type"] if scenes else ""
        vtype, params = direct_scene(sc.direction, sc.narration, i, n, exclude=used_vtypes, avoid=prev)
        used_vtypes.add(vtype)
        scenes.append({
            "id": i + 1,
            "hook": i == 0,
            "stage": sc.stage,
            # only the hook shows a title; every other scene is animation + subtitles
            "heading": ep.title if i == 0 else "",
            "narration": sc.narration,
            "visual_type": vtype,
            "params": params,
            "animation": "directed",
            "camera": ["slow_zoom_in", "static", "pan_up", "slow_zoom_in", "slow_zoom_out", "static", "slow_zoom_in"][i % 7],
            "caption": sc.narration,
            "music_mood": mood,
        })
    # bespoke per-episode animations (episodes/<clip-id>.py) replace the shared library scene by scene
    from engine.visuals import bespoke
    custom = bespoke.scene_functions(ep.clip_id)
    for raw in scenes:
        if raw["id"] in custom:
            raw["params"]["library_match"] = raw["visual_type"]
            raw["visual_type"] = bespoke.vtype_for(ep.clip_id, raw["id"])
    return {
        "title": ep.title,
        "clip_id": ep.clip_id,
        "duration_target": int(ep.scenes[-1].end) if ep.scenes else 38,
        "resolution": "1080x1920",
        "fps": fps,
        "language": "English",
        "voice": voice,
        "hooks": {"selected": {"style": "script", "text": ep.scenes[0].narration if ep.scenes else ""}},
        "scenes": scenes,
    }


DEFAULT_SCRIPTS_DIR = Path(__file__).resolve().parents[3] / "web" / "scripts" / "output"


def find_episode(topic: str, scripts_dir: Path | None = None, min_ratio: float = 0.72) -> Episode | None:
    """Find a script episode whose title (or clip id) matches the topic, so `main.py --topic`
    renders the written script with its directed animations instead of a generic template."""
    import difflib

    folder = scripts_dir or DEFAULT_SCRIPTS_DIR
    if not folder.exists():
        return None
    norm = lambda s: re.sub(r"[^a-z0-9 ]+", " ", s.lower()).split()  # noqa: E731
    want = " ".join(norm(topic))
    best, best_r = None, 0.0
    for f in sorted(folder.glob("*_scripts.md")):
        for cid, ep in parse_script_md(f).items():
            if topic.strip().lower() == cid:
                return ep
            r = difflib.SequenceMatcher(None, want, " ".join(norm(ep.title))).ratio()
            if r > best_r:
                best, best_r = ep, r
    return best if best_r >= min_ratio else None


GENERIC_TEMPLATE_VISUALS = {"stickmen_dialogue", "diagram_flow", "timeline", "kinetic_text", "icon_process", "icon_hero", "particles", "compare"}


def direct_template_project(project: dict[str, Any]) -> dict[str, Any]:
    """Upgrade a built-in template project: scenes that use a generic template visual are
    re-directed from their own narration (hand-made topic visuals are kept, no repeats)."""
    scenes = project["scenes"]
    used = {sc.get("visual_type") for sc in scenes if sc.get("visual_type") not in GENERIC_TEMPLATE_VISUALS}
    for i, sc in enumerate(scenes):
        if sc.get("visual_type") not in GENERIC_TEMPLATE_VISUALS or sc.get("params"):
            continue
        vtype, params = direct_scene(sc["narration"], sc["narration"], i, len(scenes), exclude=used)
        if vtype not in ("hero", "end_card"):
            sc["visual_type"], sc["params"] = vtype, params
            used.add(vtype)
    return project
