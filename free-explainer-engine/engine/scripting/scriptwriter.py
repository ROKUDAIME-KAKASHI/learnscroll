import json
import re
from pathlib import Path
from typing import Any
from engine.research.researcher import ResearchBrief
from engine.scripting.retention import hook_score


REQUIRED_SCENE_KEYS = {
    "id",
    "hook",
    "heading",
    "narration",
    "visual_type",
    "animation",
    "camera",
    "caption",
    "music_mood",
}


# Step labels shown by diagram_flow / timeline scenes, per topic. Short (<= ~22 chars).
TOPIC_POINTS: list[tuple[tuple[str, ...], list[str]]] = [
    (("astronaut", "orbit", "zero gravity"), ["Gravity still ~90%", "28,000 km/h sideways", "Falling toward Earth", "Always missing it"]),
    (("formula 1", "tire", "tyre"), ["Grooves cut contact", "Slick = more rubber", "More grip in corners", "Wings add downforce"]),
    (("internet", "undersea", "cable", "fiber"), ["Your message", "Landing station", "Seafloor fiber", "Other continent"]),
    (("birthday", "23 people"), ["23 people", "253 pairs", "Each pair = a chance", "50.7% match"]),
    (("cleopatra", "pyramid"), ["2560 BCE: Pyramid", "69 BCE: Cleopatra", "2007 CE: iPhone"]),
    (("mona lisa",), ["1911: the theft", "Global headlines", "Crowds at empty wall", "An icon is born"]),
    (("visual hierarchy",), ["Size", "Contrast", "Position", "Whitespace"]),
    (("variable",), ["x = 10", "Label points to value", "y = x shares it", "Reassign moves label"]),
    (("xlookup", "vlookup"), ["Pick lookup value", "Search any column", "Return any column", "Exact match default"]),
    (("prompt",), ["Role", "Context", "Task", "Format"]),
    (("emergency fund",), ["3–6 months saved", "Kept in savings", "Then invest", "No forced selling"]),
    (("cac", "ltv"), ["CAC: cost to win", "LTV: value earned", "LTV ≥ 3× CAC", "Payback < 12 months"]),
    (("prep",), ["Point", "Reason", "Example", "Point again"]),
    (("first-principles", "first principles"), ["Question assumptions", "Break to basics", "Rebuild from truths", "New solution"]),
    (("xyz", "resume"), ["Accomplished X", "Measured by Y", "By doing Z", "Numbers win"]),
    (("2-minute", "procrastinat"), ["Pick the habit", "Shrink to 2 minutes", "Just start", "Momentum builds"]),
    (("coffee", "caffeine"), ["Wake: cortisol high", "Adenosine clears", "Coffee at ~90 min", "Smoother energy"]),
    (("active voice", "passive voice"), ["Subject", "Acts (verb)", "On object", "Clear & direct"]),
]


def _has(text: str, keys: tuple[str, ...]) -> bool:
    """Whole-word topic match: 'art' must not match 'startup', 'car' not 'career', 'ai' not 'waiting'."""
    for k in keys:
        tail = r"\b" if len(k) <= 4 else ""
        if re.search(r"\b" + re.escape(k) + tail, text):
            return True
    return False


def topic_points(topic: str) -> list[str] | None:
    t = topic.lower()
    for keys, pts in TOPIC_POINTS:
        if _has(t, keys):
            return list(pts)
    return None


def generate_hooks(brief: ResearchBrief) -> dict[str, Any]:
    """Generate 5 hook styles and pick the strongest one."""
    t_lower = brief.topic.lower()
    if "brain" in t_lower or "memor" in t_lower:
        candidates = [
            {"style": "curiosity", "text": "Where does a memory actually live inside your three-pound brain?"},
            {"style": "contradiction", "text": "Your brain does not record memories like a video camera—it rebuilds them from scratch."},
            {"style": "mystery", "text": "Why can you remember a song from ten years ago, yet forget why you walked into a room?"},
            {"style": "relatable", "text": "Think of your favorite childhood moment—right now, your brain is literally rewiring it."},
            {"style": "surprising_fact", "text": "Every time you recall a memory, you physically alter the connections storing it."},
        ]
        selected = candidates[1]
        rationale = "Contradiction breaks the common 'video camera' myth in the first 3 seconds."
    else:
        import hashlib
        short = brief.topic.split(":", 1)[0].strip()
        for pfx in ("Why ", "How ", "The ", "What "):
            if short.startswith(pfx):
                short = short[len(pfx):]
        # Every candidate opens on the claim itself (no warm-up), carries a contradiction or stake,
        # and leaves a loop open. The strongest by retention.hook_score wins; ties rotate by topic.
        question = re.match(r"(why|how|what) ", brief.topic.strip(), re.I)
        candidates = [] if not question else [
            {"style": "wrong_answer", "text": f"Ask anyone {brief.topic.strip().rstrip('?').lower()}, and you'll actually hear the wrong answer."},
            {"style": "not_taught", "text": f"{brief.topic.strip().rstrip('?')}? The real answer is not what you were taught."},
        ]
        if question:
            short = brief.topic.strip().rstrip("?")
        elif len(short) > 1 and short[1].islower():
            short = short[0].lower() + short[1:]
        candidates += [] if question else [
            {"style": "myth_break", "text": f"Almost everyone gets {short} backwards—and it actually costs them."},
            {"style": "hidden_rule", "text": f"One hidden rule controls {short}, and most people never notice it."},
            {"style": "direct_question", "text": f"Why does {short} really work? The answer is not what you think."},
            {"style": "everyday_blindspot", "text": f"You see {short} every day, but you've never seen how it really works."},
            {"style": "stakes", "text": f"Get {short} wrong and you lose more than you think. Here's why."},
        ]
        salt = int.from_bytes(hashlib.sha256(brief.topic.encode("utf-8")).digest()[:2], "little")
        ranked = sorted(range(len(candidates)),
                        key=lambda i: (-hook_score(candidates[i]["text"]), (i + salt) % len(candidates)))
        selected = candidates[ranked[0]]
        rationale = f"'{selected['style']}' scored {hook_score(selected['text'])}/100 (retention.hook_score)."

    return {
        "candidates": candidates,
        "selected": selected,
        "rationale": rationale,
    }


def validate_project_json(project: dict[str, Any]) -> None:
    for key in ("title", "duration_target", "resolution", "fps", "language", "voice", "scenes"):
        if key not in project:
            raise ValueError(f"Project JSON missing required field: {key}")
    scenes = project["scenes"]
    if not isinstance(scenes, list) or len(scenes) == 0:
        raise ValueError("Project JSON 'scenes' must be a non-empty list.")
    for idx, scene in enumerate(scenes):
        missing = REQUIRED_SCENE_KEYS - set(scene.keys())
        if missing:
            raise ValueError(f"Scene {idx} missing keys: {sorted(missing)}")
        if not str(scene["narration"]).strip():
            raise ValueError(f"Scene {idx} has empty narration.")


def build_project_script(
    brief: ResearchBrief,
    duration_target: int = 45,
    voice: str = "af_heart",
    mood: str = "curiosity",
    resolution: str = "1080x1920",
    fps: int = 30,
) -> dict[str, Any]:
    """Generate a validated Section-9 JSON script following the 7-part storytelling framework."""
    hooks = generate_hooks(brief)
    t_lower = brief.topic.lower()

    if "brain" in t_lower or "memor" in t_lower:
        scenes = [
            {
                "id": 1,
                "hook": True,
                "stage": "HOOK",
                "heading": "Not a video camera",
                "narration": hooks["selected"]["text"],
                "visual_type": "neural_network",
                "animation": "nodes_connecting",
                "camera": "slow_zoom_in",
                "caption": "Your brain is not a video camera",
                "music_mood": mood,
            },
            {
                "id": 2,
                "hook": False,
                "stage": "RELATABLE_CONNECTION",
                "heading": "Why details fade",
                "narration": "Think about what you ate for lunch last Tuesday. Most of the picture is already gone, yet a single smell can bring back a moment from years ago.",
                "visual_type": "kinetic_text",
                "animation": "drift_pulse",
                "camera": "pan_up",
                "caption": "One trigger can unlock years",
                "music_mood": mood,
            },
            {
                "id": 3,
                "hook": False,
                "stage": "CURIOSITY_GAP",
                "heading": "No single folder",
                "narration": "So where do memories actually go if there is no hard drive inside your skull?",
                "visual_type": "diagram_flow",
                "points": ["Input", "Encode", "Store", "Recall"],
                "animation": "flow_steps",
                "camera": "static",
                "caption": "Where do memories actually live?",
                "music_mood": "scientific",
            },
            {
                "id": 4,
                "hook": False,
                "stage": "CORE_EXPLANATION",
                "heading": "Fire together, wire together",
                "narration": "When you experience something new, neurons fire in a specific pattern across your hippocampus. Repeat that pattern, and the gaps between them, called synapses, grow stronger.",
                "visual_type": "neural_network",
                "animation": "synapse_strengthen",
                "camera": "slow_zoom_in",
                "caption": "Neurons that fire together wire together",
                "music_mood": "scientific",
            },
            {
                "id": 5,
                "hook": False,
                "stage": "BIG_REVEAL",
                "heading": "Sleep files the copy",
                "narration": "Here is the twist. While you sleep, your brain replays those daytime patterns and shifts them into long-term networks across your cortex.",
                "visual_type": "timeline",
                "points": ["Day: neurons fire", "Night: replay", "Shift to cortex", "Long-term memory"],
                "animation": "sleep_consolidation",
                "camera": "pan_right",
                "caption": "Deep sleep moves memories to long-term storage",
                "music_mood": "ambient",
            },
            {
                "id": 6,
                "hook": False,
                "stage": "REAL_WORLD_APPLICATION",
                "heading": "Use active recall",
                "narration": "That is why testing yourself over several days beats cramming in one night. Every recall strengthens the neural bridge.",
                "visual_type": "diagram_flow",
                "points": ["Learn it", "Test yourself", "Sleep on it", "Test again"],
                "animation": "bar_growth",
                "camera": "static",
                "caption": "Testing yourself strengthens the bridge",
                "music_mood": "educational",
            },
            {
                "id": 7,
                "hook": False,
                "stage": "MEMORABLE_CLOSING",
                "heading": "Rebuilt every time",
                "narration": "You do not just store your past. Every time you remember, you actively reshape it.",
                "visual_type": "neural_network",
                "animation": "glow_resolve",
                "camera": "slow_zoom_out",
                "caption": "Every recall reshapes the trace",
                "music_mood": mood,
            },
        ]
    else:
        if _has(t_lower, ("formula 1", "f1", "tire", "tyre", "downforce")):
            v_seq = ["car_aero", "tire_contact", "car_aero", "icon_process", "car_aero"]
            lines = [
                "Formula 1 cars race on tires with zero tread—completely bald rubber.",
                "On a dry track, grooves actually reduce the rubber touching the asphalt.",
                "Smooth slicks put more rubber on the road, so they grip harder in high-speed corners.",
                "But here's the twist: upside-down wings push the car down harder than its own weight.",
                "Less tread, more grip. That is why the fastest tires on Earth are bald.",
            ]
        elif _has(t_lower, ("astronaut", "orbit", "zero gravity", "free fall")):
            v_seq = ["space_orbit", "gravity_altitude", "space_orbit", "newton_cannon", "space_orbit"]
            lines = [
                "Astronauts on the Space Station do not float because gravity is zero.",
                "At orbital altitude, Earth's gravity is still nearly ninety percent as strong as on the ground.",
                "So why do they float? Because the station is moving sideways at 28,000 kilometers per hour.",
                "They are in continuous free fall—falling toward Earth, but always missing the horizon.",
                "Orbit is not escaping gravity. It is falling fast enough to miss the planet.",
            ]
        elif _has(t_lower, ("undersea", "cable", "fiber", "internet traffic")):
            v_seq = ["undersea_cables", "packet_journey", "undersea_cables", "icon_process", "undersea_cables"]
            lines = [
                "Ninety-nine percent of international internet traffic does not use satellites—it travels under the ocean.",
                "Every message you send crosses thousands of kilometers of seafloor fiber-optic cable.",
                "Inside glass strands thinner than a human hair, lasers pulse billions of bits per second.",
                "Here's the twist: satellites add delay, while undersea fiber moves data at nearly light speed.",
                "Your cloud is not in the sky—it is resting on the ocean floor.",
            ]
        elif _has(t_lower, ("birthday", "23 people")):
            v_seq = ["math_paradox", "stickmen_dialogue", "math_paradox", "stickmen_dialogue", "math_paradox"]
            lines = [
                "Put just 23 random people in a room, and there is a 50 percent chance two share a birthday.",
                "Wait—with 365 days in a year, how can 23 people hit a fifty-fifty match?",
                "Your brain checks only your own birthday against 22 others. That feels unlikely.",
                "But 23 people create 253 unique pairs! Every pair is another coin flip for a match.",
                "By 70 people, a shared birthday becomes 99.9 percent certain.",
            ]
        elif _has(t_lower, ("cleopatra", "pyramid")):
            v_seq = ["history_timeline", "time_scale", "history_timeline", "icon_process", "history_timeline"]
            lines = [
                "Cleopatra lived closer in time to the iPhone than to the building of the Great Pyramid.",
                "We lump ancient Egypt into one era, but it spanned more than three thousand years.",
                "The Great Pyramid was built around 2560 BCE—already ancient ruins when Cleopatra was born.",
                "Here's the twist: she ruled around 50 BCE, closer to smartphones than to the pyramid builders.",
                "History is much deeper than our timelines make it look.",
            ]
        elif _has(t_lower, ("mona lisa", "louvre", "painting")):
            v_seq = ["art_gallery", "empty_wall", "art_gallery", "icon_process", "art_gallery"]
            lines = [
                "For centuries, the Mona Lisa was a respected painting—not the most famous artwork on Earth.",
                "In August 1911, an employee walked out of the Louvre with the portrait hidden under his coat.",
                "Empty hooks on the museum wall sparked global front-page headlines for two years.",
                "Here's the twist: crowds lined up just to stare at the empty wall where it used to hang.",
                "Visual storytelling and curiosity turned a quiet portrait into a cultural icon.",
            ]
        elif _has(t_lower, ("variable",)):
            v_seq = ["code_pointers", "diagram_flow", "dynamic_scene", "compare", "flow_chain"]
            lines = [
                "Beginners picture a variable as a box holding a number—and that breaks everything.",
                "In Python and JavaScript, a variable is actually a sticky note, not a container.",
                "When you write x equals ten, the label points straight to ten in memory.",
                "Here's the twist: set y equal to x, and both tags point to the exact same object.",
                "Reassign x later, and only that label moves—your old data stays untouched.",
            ]
        elif _has(t_lower, ("emergency fund",)):
            v_seq = ["finance_chart", "bars", "dynamic_scene", "flow_chain", "battery_charge"]
            lines = [
                "Why should you park months of cash in savings before buying a single stock?",
                "One surprise car repair or layoff can force you to sell investments at a loss.",
                "A three-to-six-month cash buffer acts like a shock absorber for your finances.",
                "Here's the payoff: with bills covered, you never panic-sell during a market crash.",
                "Protect your downside first, and your long-term investments can compound in peace.",
            ]
        elif _has(t_lower, ("prep",)):
            v_seq = ["diagram_flow", "flow_chain", "dynamic_scene", "bars", "compare"]
            lines = [
                "Ever start answering a question and realize halfway through you lost your own point?",
                "Rambling happens when you build up to your conclusion instead of leading with it.",
                "The PREP framework flips the order: Point, Reason, Example, then Point again.",
                "Here's the secret: state your takeaway in one crisp sentence, then back it up with a story.",
                "Lead with the punchline, and people will actually remember what you said.",
            ]
        elif _has(t_lower, ("prompt",)):
            v_seq = ["neural_network", "diagram_flow", "dynamic_scene", "compare", "lock_key"]
            lines = [
                "Why do vague AI prompts spit out generic fluff you immediately have to rewrite?",
                "Typing a single wishy-washy sentence forces the model to guess your goal and audience.",
                "Give it four clear pieces instead: Role, Context, Task, and exact Output Format.",
                "Here's the secret: telling it who to act as and what rules to follow narrows the search fast.",
                "Better inputs beat longer retries—structure the prompt once and get sharp results.",
            ]
        elif _has(t_lower, ("first-principles", "first principles")):
            v_seq = ["compare", "layers", "dynamic_scene", "flow_chain", "morph"]
            lines = [
                "Most decisions copy what everyone else already does—and inherit all their flaws.",
                "Reasoning by analogy tweaks existing ideas, which only gets you small improvements.",
                "First-principles thinking strips a problem down to its undeniable physical truths.",
                "Here's the twist: once you see the raw building blocks, you can rebuild a far cheaper path.",
                "Question the inherited rules first, and breakthroughs suddenly look obvious.",
            ]
        elif _has(t_lower, ("xyz", "resume")):
            v_seq = ["bars", "diagram_flow", "dynamic_scene", "compare", "gauge"]
            lines = [
                "Listing daily duties on a resume makes you blend into a stack of a hundred clones.",
                "Recruiters already know what a job title does—they want to know what changed because of you.",
                "Use the XYZ formula: Accomplished X, as measured by Y, by doing Z.",
                "Here's the difference: swap 'managed social media' for 'grew reach 40 percent with weekly videos.'",
                "Specific numbers prove impact in three seconds flat.",
            ]
        elif _has(t_lower, ("2-minute", "procrastinat")):
            v_seq = ["gauge", "flow_chain", "dynamic_scene", "line_graph", "pendulum_oscillate"]
            lines = [
                "Procrastination is rarely laziness—it is your brain flinching at a task that feels too big.",
                "Staring at a two-hour workout or a blank report triggers instant mental friction.",
                "Shrink any habit down until it takes less than two minutes just to start.",
                "Here's the secret: put on your running shoes or write one messy sentence. Momentum does the rest.",
                "Master the art of showing up, and consistency stops feeling like a battle.",
            ]
        elif _has(t_lower, ("visual hierarchy",)):
            v_seq = ["grid", "compare", "dynamic_scene", "flow_chain", "bars"]
            lines = [
                "If every element on a screen shouts for attention, the viewer notices nothing at all.",
                "Without structure, eyes bounce randomly around a page and leave within seconds.",
                "Visual hierarchy guides attention using size, contrast, position, and whitespace.",
                "Here's the trick: make the main action bold and spacious, and let everything else step back.",
                "Design is not decoration—it is steering where someone looks first, second, and third.",
            ]
        elif _has(t_lower, ("cac", "ltv")):
            v_seq = ["finance_chart", "compare", "dynamic_scene", "line_graph", "bars"]
            lines = [
                "A startup can double its users every month and still sprint straight toward bankruptcy.",
                "Growth looks thrilling until you realize every new customer costs more than they pay back.",
                "Compare Customer Acquisition Cost against Lifetime Value—the total profit one user brings.",
                "Here's the rule: Lifetime Value should be at least three times what it cost to win them.",
                "Track that ratio early, because scaling a leaky bucket only empties it faster.",
            ]
        elif _has(t_lower, ("coffee", "caffeine", "90 minutes")):
            v_seq = ["line_graph", "waves", "dynamic_scene", "gauge", "battery_charge"]
            lines = [
                "Reaching for coffee the second your alarm rings might be causing your afternoon crash.",
                "Right after waking, your body naturally surges cortisol to clear out sleepiness.",
                "Flooding your system with caffeine too early masks that wave and builds rapid tolerance.",
                "Waiting about ninety minutes lets natural alertness peak first, so coffee lifts you cleanly.",
                "Delay that first cup slightly, and your energy stays steady all afternoon.",
            ]
        elif _has(t_lower, ("xlookup", "vlookup")):
            v_seq = ["compare", "data_packet_route", "dynamic_scene", "grid", "flow_chain"]
            lines = [
                "For decades, one fragile spreadsheet formula broke every time someone inserted a column.",
                "VLOOKUP forces you to count column numbers by hand and can only search to the right.",
                "XLOOKUP lets you pick the lookup column and the return column independently.",
                "Here's the bonus: it defaults to an exact match and handles missing values cleanly.",
                "Switch once, and your spreadsheets stop breaking whenever layouts change.",
            ]
        elif _has(t_lower, ("active voice", "passive voice")):
            v_seq = ["compare", "flow_chain", "dynamic_scene", "morph", "bars"]
            lines = [
                "Why do some sentences feel punchy and alive while others drag like legal fine print?",
                "Passive writing hides the doer at the end, forcing readers to untangle who acted.",
                "Active voice puts Subject, Verb, and Object in a straight, natural line.",
                "Here's the fix: change 'the bug was fixed by Maya' to 'Maya fixed the bug.'",
                "Put the actor up front, and your writing immediately gains energy.",
            ]
        else:
            # No researched content for this topic (offline): a structurally strong arc only.
            # For a real video, write the episode in script.md format (skill: new-explainer-video).
            short = brief.topic.split(":", 1)[0].strip().rstrip("?")
            v_seq = ["dynamic_scene", "compare", "flow_chain", "diagram_flow", "end_card"]
            lines = [
                hooks["selected"]["text"],
                "The usual explanation sounds right, but it skips the real mechanism.",
                "Here's the twist: one simple cause-and-effect rule drives the whole thing.",
                brief.everyday_analogy,
                "Spot that rule once, and you will never see it the same way again.",
            ]

        stages = ["HOOK", "RELATABLE_CONNECTION", "CORE_EXPLANATION", "BIG_REVEAL", "MEMORABLE_CLOSING"]
        headings = [brief.topic, "Here is why", "How it works", "The big reveal", "Takeaway"]
        cameras = ["slow_zoom_in", "pan_up", "static", "slow_zoom_in", "slow_zoom_out"]
        scenes = []
        for idx, (st, hd, nar, vt, cam) in enumerate(zip(stages, headings, lines, v_seq, cameras), 1):
            scenes.append({
                "id": idx,
                "hook": idx == 1,
                "stage": st,
                "heading": hd,
                "narration": nar,
                "visual_type": vt,
                "animation": "kinetic",
                "camera": cam,
                "caption": nar,
                "music_mood": mood,
            })

    pts = topic_points(brief.topic)
    for sc in scenes:
        if pts and sc.get("visual_type") in ("diagram_flow", "timeline", "icon_process") and not sc.get("points"):
            sc["points"] = pts

    project = {
        "title": brief.topic,
        "duration_target": duration_target,
        "resolution": resolution,
        "fps": fps,
        "language": "English",
        "voice": voice,
        "hooks": hooks,
        "scenes": scenes,
    }
    validate_project_json(project)
    return project


def save_project_json(project: dict[str, Any], path: Path) -> None:
    validate_project_json(project)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(project, indent=2), encoding="utf-8")
