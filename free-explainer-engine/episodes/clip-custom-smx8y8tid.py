"""Bespoke animations for clip-custom-smx8y8tid: What Is RAG?

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE, HEX_GREEN, HEX_YEL, HEX_ORANGE, HEX_RED = "#38bdf8", "#34d399", "#facc15", "#f97316", "#ef4444"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Most AI chatbots don't actually know today's facts—they're just guessing the next word.
    Direction: A glowing chat bubble spits out a spinning die that morphs into a cracked question mark.
    """
    s = Scene(p, d, a)
    # Glowing chat bubble on the left
    s.add(f'<circle id="{s.id("aura")}" cx="320" cy="880" r="145" fill="{s.rgba(BLUE, 0.14)}" '
          f'stroke="{HEX_BLUE}" stroke-width="4" {s.glow}/>')
    s.icon("chat", "chat", 320, 880, 190, BLUE)
    s.enter("aura", {"scale": 0.4, "svgOrigin": "320 880"}, at=0.05, dur=0.45, ease="back.out(2)")
    s.enter("chat", {"scale": 0.4, "svgOrigin": "320 880"}, at=0.1, dur=0.45, ease="back.out(2)")
    s.loop("aura", {"scale": 1.08, "opacity": 0.5, "svgOrigin": "320 880"}, cycle=0.9, at=0.6)

    # Spinning die spits out from the chat bubble toward the right
    s.icon("dice", "die", 720, 880, 180, YEL)
    s.set("die", {"opacity": 0, "x": -360, "scale": 0.3, "rotation": 0, "transformOrigin": "50% 50%"}, 0)
    spin_end = max(1.1, d * 0.52)
    s.to("die", {"opacity": 1, "x": 0, "scale": 1.0, "rotation": 540, "transformOrigin": "50% 50%"},
         at=0.35, dur=spin_end - 0.35, ease="power2.out")

    # Cracked question mark replaces the spinning die
    s.add(f'<g id="{s.id("qm")}" opacity="0">'
          f'<text x="720" y="965" text-anchor="middle" font-size="250" font-weight="900" '
          f'font-family="system-ui,sans-serif" fill="{HEX_RED}" {s.glow}>?</text>'
          f'<path d="M685 815 L725 855 L695 895 L740 940" fill="none" stroke="#0f172a" '
          f'stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<path d="M685 815 L725 855 L695 895 L740 940" fill="none" stroke="{HEX_YEL}" '
          f'stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
          f'</g>')
    s.text("lbl", 720, 1100, "NEXT WORD?", 44, ORANGE, 800)
    s.set("lbl", {"opacity": 0}, 0)

    s.to("die", {"opacity": 0, "scale": 0.3, "rotation": 720, "transformOrigin": "50% 50%"},
         at=spin_end, dur=0.25, ease="power2.in")
    s.from_to("qm", {"opacity": 0, "scale": 0.4, "svgOrigin": "720 880"},
              {"opacity": 1, "scale": 1.0, "svgOrigin": "720 880"},
              at=spin_end + 0.1, dur=0.35, ease="back.out(3)")
    s.enter("lbl", {"y": 24}, at=spin_end + 0.25, dur=0.35)
    s.loop("qm", {"rotation": 5, "svgOrigin": "720 880"}, cycle=0.22, at=spin_end + 0.45, ease="none")
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Ask one about your company's new policy, and it might confidently invent an answer.
    Direction: A folder slides aside while a chatbot bubble stamps a shaky checkmark over blank paper.
    """
    s = Scene(p, d, a)
    # Policy folder on the left slides aside (ignored)
    s.add(f'<g id="{s.id("folder")}">'
          f'<path d="M120 790 L220 790 L250 825 L410 825 L410 1030 L120 1030 Z" '
          f'fill="{s.rgba(BLUE, 0.22)}" stroke="{HEX_BLUE}" stroke-width="8" stroke-linejoin="round"/>'
          f'<text x="265" y="945" text-anchor="middle" font-size="38" font-weight="800" '
          f'font-family="system-ui,sans-serif" fill="#e2e8f0">POLICY</text>'
          f'</g>')
    s.enter("folder", {"x": -80}, at=0.1, dur=0.4)
    s.to("folder", {"x": -240, "opacity": 0.25}, at=d * 0.28, dur=0.7, ease="power2.inOut")

    # Blank paper sheet in center-right
    s.add(f'<g id="{s.id("paper")}">'
          f'<rect x="440" y="720" width="380" height="500" rx="20" fill="#f8fafc" '
          f'stroke="#cbd5e1" stroke-width="8"/>'
          f'<path d="M740 720 L820 800 L740 800 Z" fill="#cbd5e1"/>'
          f'</g>')
    s.enter("paper", {"y": 60, "scale": 0.9, "svgOrigin": "630 970"}, at=0.15, dur=0.5)

    # Chatbot bubble above stamps a shaky checkmark onto the blank paper
    s.icon("chat", "bot", 630, 560, 150, BLUE)
    s.enter("bot", {"y": -50, "scale": 0.5, "svgOrigin": "630 560"}, at=0.3, dur=0.45, ease="back.out(2)")

    stamp_at = d * 0.48
    s.to("bot", {"y": 140}, at=stamp_at - 0.18, dur=0.18, ease="power2.in")
    s.to("bot", {"y": 0}, at=stamp_at, dur=0.28, ease="back.out(2)")

    s.add(f'<circle id="{s.id("ring")}" cx="630" cy="960" r="115" fill="none" '
          f'stroke="{HEX_ORANGE}" stroke-width="10" stroke-dasharray="18 10" opacity="0"/>')
    s.icon("check", "chk", 630, 960, 150, ORANGE)
    s.set("chk", {"opacity": 0, "scale": 1.6, "svgOrigin": "630 960"}, 0)
    s.text("inv", 630, 1145, "NO SOURCE", 42, RED, 900)
    s.set("inv", {"opacity": 0}, 0)

    s.to("chk", {"opacity": 1, "scale": 1.0, "svgOrigin": "630 960"}, at=stamp_at, dur=0.22, ease="back.out(3)")
    s.to("ring", {"opacity": 0.9}, at=stamp_at, dur=0.2)
    s.enter("inv", {"scale": 0.5, "svgOrigin": "630 1145"}, at=stamp_at + 0.2, dur=0.35, ease="back.out(2)")
    s.loop("chk", {"rotation": 7, "svgOrigin": "630 960"}, cycle=0.14, at=stamp_at + 0.25, ease="none")
    s.loop("ring", {"rotation": -6, "svgOrigin": "630 960"}, cycle=0.2, at=stamp_at + 0.25, ease="none")
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So how do you make an AI check real facts before it speaks?
    Direction: A magnifying glass sweeps across a dark gap between a brain icon and a locked filing cabinet.
    """
    s = Scene(p, d, a)
    # Brain on the left
    s.add(f'<circle id="{s.id("b_bg")}" cx="220" cy="900" r="120" fill="{s.rgba(BLUE, 0.14)}" '
          f'stroke="{HEX_BLUE}" stroke-width="5"/>')
    s.icon("brain", "brain", 220, 900, 155, BLUE)
    s.enter("b_bg", {"scale": 0.4, "svgOrigin": "220 900"}, at=0.1, dur=0.45)
    s.enter("brain", {"scale": 0.4, "svgOrigin": "220 900"}, at=0.15, dur=0.45, ease="back.out(2)")

    # Dark gap between brain and cabinet
    s.add(f'<rect id="{s.id("gap")}" x="360" y="770" width="340" height="260" rx="28" '
          f'fill="rgba(2,6,23,0.75)" stroke="rgba(255,255,255,0.18)" stroke-width="4" stroke-dasharray="14 12"/>')
    s.enter("gap", {"opacity": 0}, at=0.2, dur=0.4)

    # Locked filing cabinet on the right
    s.add(f'<g id="{s.id("cab")}">'
          f'<rect x="730" y="710" width="220" height="380" rx="18" fill="rgba(30,41,59,0.9)" '
          f'stroke="#94a3b8" stroke-width="8"/>'
          f'<rect x="755" y="740" width="170" height="90" rx="10" fill="rgba(255,255,255,0.08)" stroke="#64748b" stroke-width="4"/>'
          f'<rect x="755" y="855" width="170" height="90" rx="10" fill="rgba(255,255,255,0.08)" stroke="#64748b" stroke-width="4"/>'
          f'<rect x="755" y="970" width="170" height="90" rx="10" fill="rgba(255,255,255,0.08)" stroke="#64748b" stroke-width="4"/>'
          f'<line x1="815" y1="785" x2="865" y2="785" stroke="#cbd5e1" stroke-width="8" stroke-linecap="round"/>'
          f'<line x1="815" y1="900" x2="865" y2="900" stroke="#cbd5e1" stroke-width="8" stroke-linecap="round"/>'
          f'<line x1="815" y1="1015" x2="865" y2="1015" stroke="#cbd5e1" stroke-width="8" stroke-linecap="round"/>'
          f'</g>')
    s.icon("lock", "lock", 840, 650, 95, RED)
    s.enter("cab", {"x": 80}, at=0.2, dur=0.5, ease="power2.out")
    s.enter("lock", {"scale": 0.3, "svgOrigin": "840 650"}, at=0.4, dur=0.4, ease="back.out(3)")
    s.loop("lock", {"rotation": 6, "svgOrigin": "840 650"}, cycle=0.35, at=0.9)

    # Magnifying glass sweeps across the dark gap
    s.add(f'<circle id="{s.id("spot")}" cx="530" cy="900" r="95" fill="{s.rgba(YEL, 0.14)}" opacity="0"/>')
    s.icon("search", "mag", 530, 900, 170, YEL)
    s.set("mag", {"x": -130, "opacity": 0}, 0)
    s.set("spot", {"x": -130, "opacity": 0}, 0)
    s.to("mag", {"opacity": 1}, at=0.45, dur=0.3)
    s.to("spot", {"opacity": 1}, at=0.45, dur=0.3)
    s.loop("mag", {"x": 130}, cycle=1.1, at=0.65, ease="sine.inOut")
    s.loop("spot", {"x": 130}, cycle=1.1, at=0.65, ease="sine.inOut")
    s.text("q", 530, 1120, "CHECK FACTS?", 44, YEL, 800)
    s.enter("q", {"y": 20}, at=0.7, dur=0.4)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: That's RAG—Retrieval-Augmented Generation. First, it searches your trusted documents for matching passages. Then it drops those exact snippets into the AI's prompt.
    Direction: A query beam splits across a document index, pulls `3` glowing snippets, and slots them into a prompt box.
    """
    s = Scene(p, d, a)
    # RAG header + query node
    s.text("rag", 540, 490, "R A G", 64, BLUE, 900)
    s.add(f'<circle id="{s.id("qnode")}" cx="540" cy="565" r="24" fill="{HEX_YEL}" {s.glow}/>')
    s.enter("rag", {"y": -25}, at=0.05, dur=0.4)
    s.enter("qnode", {"scale": 0.2, "svgOrigin": "540 565"}, at=0.2, dur=0.35, ease="back.out(3)")

    # Prompt box at the bottom (added before snippets so snippets render on top)
    s.add(f'<g id="{s.id("pbox")}">'
          f'<rect x="190" y="1120" width="700" height="270" rx="28" fill="rgba(15,23,42,0.9)" '
          f'stroke="{HEX_BLUE}" stroke-width="8"/>'
          f'<text x="540" y="1178" text-anchor="middle" font-size="34" font-weight="800" '
          f'font-family="system-ui,sans-serif" fill="{HEX_BLUE}">PROMPT BOX</text>'
          f'</g>')
    s.enter("pbox", {"y": 50}, at=d * 0.45, dur=0.45)

    # 3 document cards in the index
    xs = [230, 540, 850]
    for i, cx in enumerate(xs):
        beam_len = 260 if i != 1 else 160
        s.add(f'<path id="{s.id(f"b{i}")}" d="M540 585 L{cx} 730" fill="none" stroke="{HEX_YEL}" '
              f'stroke-width="7" stroke-linecap="round" stroke-dasharray="{beam_len}" stroke-dashoffset="{beam_len}"/>')
        s.add(f'<g id="{s.id(f"doc{i}")}">'
              f'<rect x="{cx - 95}" y="730" width="190" height="230" rx="18" fill="rgba(30,41,59,0.9)" '
              f'stroke="#64748b" stroke-width="6"/>'
              f'<rect x="{cx - 65}" y="768" width="130" height="14" rx="7" fill="#475569"/>'
              f'<rect x="{cx - 65}" y="805" width="110" height="14" rx="7" fill="#475569"/>'
              f'<rect x="{cx - 65}" y="885" width="120" height="14" rx="7" fill="#475569"/>'
              f'</g>')
        s.enter(f"doc{i}", {"y": 30}, at=0.25 + i * 0.08, dur=0.4)
        s.draw(f"b{i}", beam_len, at=d * 0.2 + i * 0.12, dur=0.55)

        # Glowing snippet inside each doc that flies down into the prompt box
        s.add(f'<rect id="{s.id(f"snip{i}")}" x="{cx - 72}" y="838" width="144" height="32" rx="10" '
              f'fill="{HEX_GREEN}" opacity="0" {s.glow}/>')
        s.to(f"snip{i}", {"opacity": 1}, at=d * 0.38 + i * 0.12, dur=0.25)

    # Counter showing 3 matching snippets
    s.counter("cnt", 540, 1050, 3, at=d * 0.36, dur=0.9, suffix=" SNIPPETS", size=44, color=GREEN, start=0)

    # Drop the 3 glowing snippets into 3 stacked slots inside the prompt box
    slot_ys = [1205, 1260, 1315]
    for i, (cx, sy) in enumerate(zip(xs, slot_ys)):
        dx = 540 - cx
        dy = sy - 838
        s.to(f"snip{i}", {"x": dx, "y": dy, "scaleX": 2.6, "svgOrigin": f"{cx} 854"},
             at=d * 0.62 + i * 0.18, dur=0.55, ease="power2.inOut")

    s.loop("pbox", {"scale": 1.02, "svgOrigin": "540 1255"}, cycle=0.8, at=d * 0.82)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist—the AI doesn't memorize your files. It reads them like an open-book exam.
    Direction: A thick textbook snaps open in front of the AI core, lighting up highlighted lines as the reply forms.
    """
    s = Scene(p, d, a)
    # AI core at top
    s.add(f'<circle id="{s.id("cring")}" cx="540" cy="600" r="105" fill="{s.rgba(BLUE, 0.15)}" '
          f'stroke="{HEX_BLUE}" stroke-width="5" {s.glow}/>')
    s.icon("chip", "core", 540, 600, 145, BLUE)
    s.enter("cring", {"scale": 0.4, "svgOrigin": "540 600"}, at=0.1, dur=0.45)
    s.enter("core", {"scale": 0.4, "svgOrigin": "540 600"}, at=0.15, dur=0.45, ease="back.out(2)")
    s.loop("cring", {"scale": 1.09, "opacity": 0.55, "svgOrigin": "540 600"}, cycle=0.9, at=0.6)

    # Thick textbook snaps open in front of the core
    s.add(f'<g id="{s.id("book")}">'
          f'<path d="M540 790 L210 755 L210 1070 L540 1105 Z" fill="#1e293b" stroke="#e2e8f0" stroke-width="8" stroke-linejoin="round"/>'
          f'<path d="M540 790 L870 755 L870 1070 L540 1105 Z" fill="#1e293b" stroke="#e2e8f0" stroke-width="8" stroke-linejoin="round"/>'
          f'<line x1="540" y1="790" x2="540" y2="1105" stroke="{HEX_BLUE}" stroke-width="8"/>'
          f'<rect x="255" y="830" width="230" height="16" rx="8" fill="#475569"/>'
          f'<rect x="255" y="950" width="210" height="16" rx="8" fill="#475569"/>'
          f'<rect x="595" y="830" width="220" height="16" rx="8" fill="#475569"/>'
          f'<rect x="595" y="950" width="230" height="16" rx="8" fill="#475569"/>'
          f'</g>')
    s.enter("book", {"scaleX": 0.08, "svgOrigin": "540 930"}, at=d * 0.2, dur=0.5, ease="back.out(2.2)")

    # Highlighted lines light up across the open pages
    s.add(f'<rect id="{s.id("hl1")}" x="255" y="885" width="235" height="26" rx="10" fill="{HEX_YEL}" {s.glow}/>')
    s.add(f'<rect id="{s.id("hl2")}" x="595" y="885" width="235" height="26" rx="10" fill="{HEX_GREEN}" {s.glow}/>')
    s.set("hl1", {"scaleX": 0, "transformOrigin": "0% 50%"}, 0)
    s.set("hl2", {"scaleX": 0, "transformOrigin": "0% 50%"}, 0)
    s.to("hl1", {"scaleX": 1, "transformOrigin": "0% 50%"}, at=d * 0.42, dur=0.45, ease="power2.out")
    s.to("hl2", {"scaleX": 1, "transformOrigin": "0% 50%"}, at=d * 0.56, dur=0.45, ease="power2.out")

    # Grounded reply forms below
    s.add(f'<g id="{s.id("reply")}">'
          f'<rect x="260" y="1190" width="560" height="145" rx="28" fill="{s.rgba(GREEN, 0.16)}" '
          f'stroke="{HEX_GREEN}" stroke-width="7"/>'
          f'</g>')
    s.icon("check", "rchk", 335, 1262, 76, GREEN)
    s.text("rtxt", 585, 1277, "OPEN-BOOK EXAM", 42, WHITE, 800)
    s.enter("reply", {"y": 40, "scale": 0.85, "svgOrigin": "540 1262"}, at=d * 0.65, dur=0.45, ease="back.out(2)")
    s.enter("rchk", {"scale": 0.2, "svgOrigin": "335 1262"}, at=d * 0.72, dur=0.35, ease="back.out(3)")
    s.enter("rtxt", {"x": 25}, at=d * 0.74, dur=0.35)
    s.loop("reply", {"y": -8}, cycle=0.9, at=d * 0.82)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Support bots and coding assistants use RAG to cite real sources—not stale training data.
    Direction: Support chat and code editor windows light up as numbered source badges snap into place beside each answer.
    """
    s = Scene(p, d, a)
    # Top window: Support Bot
    s.add(f'<g id="{s.id("w1")}">'
          f'<rect x="150" y="510" width="780" height="360" rx="26" fill="rgba(15,23,42,0.92)" '
          f'stroke="{HEX_BLUE}" stroke-width="7"/>'
          f'<rect x="150" y="510" width="780" height="70" rx="26" fill="rgba(56,189,248,0.16)"/>'
          f'<rect x="300" y="640" width="410" height="24" rx="12" fill="#94a3b8"/>'
          f'<rect x="300" y="700" width="340" height="24" rx="12" fill="#64748b"/>'
          f'<rect x="300" y="760" width="280" height="24" rx="12" fill="#64748b"/>'
          f'</g>')
    s.icon("chat", "ic1", 225, 695, 100, BLUE)
    s.text("t1", 540, 558, "SUPPORT BOT", 34, WHITE, 800)
    s.enter("w1", {"x": -60}, at=0.1, dur=0.45)
    s.enter("ic1", {"scale": 0.3, "svgOrigin": "225 695"}, at=0.25, dur=0.35)
    s.enter("t1", {"y": -15}, at=0.2, dur=0.35)

    # Bottom window: Code Assistant
    s.add(f'<g id="{s.id("w2")}">'
          f'<rect x="150" y="950" width="780" height="360" rx="26" fill="rgba(15,23,42,0.92)" '
          f'stroke="{HEX_GREEN}" stroke-width="7"/>'
          f'<rect x="150" y="950" width="780" height="70" rx="26" fill="rgba(52,211,153,0.16)"/>'
          f'<rect x="300" y="1080" width="380" height="24" rx="12" fill="#94a3b8"/>'
          f'<rect x="300" y="1140" width="430" height="24" rx="12" fill="#64748b"/>'
          f'<rect x="300" y="1200" width="300" height="24" rx="12" fill="#64748b"/>'
          f'</g>')
    s.icon("code", "ic2", 225, 1135, 100, GREEN)
    s.text("t2", 540, 998, "CODE ASSISTANT", 34, WHITE, 800)
    s.enter("w2", {"x": 60}, at=0.25, dur=0.45)
    s.enter("ic2", {"scale": 0.3, "svgOrigin": "225 1135"}, at=0.4, dur=0.35)
    s.enter("t2", {"y": -15}, at=0.35, dur=0.35)

    # Numbered source badges snap into place beside each answer
    badges = [("b1", 815, 652, "[1]", HEX_GREEN, d * 0.45),
              ("b2", 815, 725, "[2]", HEX_YEL, d * 0.56),
              ("b3", 815, 1092, "[1]", HEX_GREEN, d * 0.67),
              ("b4", 815, 1165, "[2]", HEX_YEL, d * 0.78)]
    for key, bx, by, lbl, col, at_t in badges:
        s.add(f'<g id="{s.id(key)}">'
              f'<rect x="{bx - 52}" y="{by - 28}" width="104" height="56" rx="16" fill="{col}"/>'
              f'<text x="{bx}" y="{by + 12}" text-anchor="middle" font-size="34" font-weight="900" '
              f'font-family="system-ui,sans-serif" fill="#0f172a">{lbl}</text>'
              f'</g>')
        s.enter(key, {"scale": 0.2, "svgOrigin": f"{bx} {by}"}, at=at_t, dur=0.32, ease="back.out(3.2)")

    s.loop("b1", {"scale": 1.08, "svgOrigin": "815 652"}, cycle=0.7, at=d * 0.8)
    s.loop("b3", {"scale": 1.08, "svgOrigin": "815 1092"}, cycle=0.7, at=d * 0.85)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: RAG turns a guessing machine into a grounded researcher.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Next-episode card frame
    s.add(f'<rect id="{s.id("card")}" x="130" y="520" width="820" height="820" rx="40" '
          f'fill="rgba(15,23,42,0.92)" stroke="{HEX_BLUE}" stroke-width="8" {s.glow}/>')
    s.enter("card", {"scale": 0.88, "svgOrigin": "540 930"}, at=0.05, dur=0.5, ease="back.out(1.8)")

    s.text("next", 540, 620, "UP NEXT", 40, YEL, 900)
    s.enter("next", {"y": -20}, at=0.2, dur=0.35)

    # Book + search icon representing grounded research / next topic
    s.icon("book", "bk", 540, 820, 180, GREEN)
    s.icon("search", "sr", 620, 880, 105, YEL)
    s.enter("bk", {"scale": 0.4, "svgOrigin": "540 820"}, at=0.25, dur=0.45, ease="back.out(2)")
    s.enter("sr", {"scale": 0.3, "svgOrigin": "620 880"}, at=0.45, dur=0.4, ease="back.out(3)")

    s.text("t1", 540, 1060, "VECTOR EMBEDDINGS", 54, WHITE, 900)
    s.text("t2", 540, 1140, "WORDS AS COORDINATES", 38, BLUE, 700)
    s.enter("t1", {"y": 25}, at=0.5, dur=0.4)
    s.enter("t2", {"y": 25}, at=0.65, dur=0.4)

    s.loop("sr", {"y": -10, "rotation": 8, "svgOrigin": "620 880"}, cycle=0.9, at=0.9)
    s.loop("card", {"scale": 1.015, "svgOrigin": "540 930"}, cycle=1.2, at=0.9)
    return s.build()
