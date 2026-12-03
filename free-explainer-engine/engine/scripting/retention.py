"""Retention rules for short explainer scripts (reels / shorts, 30-60 s).

What the best short explainers do, written down as checks:
  * The first sentence IS the hook: a concrete, surprising claim, number or question in <= 14 words.
    No warm-up ("In this video", "Have you ever wondered", "Today we...").
  * It opens a loop the viewer needs closed (a contradiction, a "why", a stake).
  * A turn in the middle re-hooks attention ("But here's the twist...", "It turns out...").
  * Sentences are short and spoken, with zero hedging filler.
  * The ending pays off the hook (calls back its key word) in one crisp line.

`hook_score` ranks hook candidates; `lint_script` returns human-readable warnings.
"""
from __future__ import annotations

import re

BANNED_OPENERS = (
    "in this video", "today we", "today i", "today, we", "have you ever wondered", "did you know",
    "let's talk", "lets talk", "let's dive", "welcome", "hi ", "hey guys", "hello", "this video",
    "in this episode", "so today", "we are going to", "we're going to", "i'm going to",
)
FILLER = (
    "basically", "kind of", "sort of", "it is important to note", "it's important to note", "interestingly",
    "needless to say", "at the end of the day", "in today's world", "as we all know", "let's dive in",
)
CONTRAST = ("not", "never", "no", "actually", "but", "yet", "wrong", "myth", "instead", "zero", "only",
            "nothing", "backwards", "opposite", "lie", "secretly", "really", "isn't", "don't", "doesn't",
            "aren't", "won't", "can't", "nobody", "without")
STAKES = ("most", "every", "billion", "million", "thousand", "%", "percent", "fail", "lose", "save", "kill",
          "faster", "deadly", "broke", "bankrupt", "crash", "secret", "hidden", "impossible", "biggest",
          "fastest", "smallest", "first", "last", "free")
TURN = ("but", "here's", "here is", "twist", "turns out", "actually", "in fact", "so ", "the real",
        "instead", "secret", "that's why", "that is why", "which means", "?")
STOP = set("""a an the and or but so of to in on at for from by with as is are was were be been it its this that
these those you your we our they their he she his her i me my not no do does did have has had will would can could
just very really what why how when where who which than then there here up down out over into about more most
""".split())


def _words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9$%][A-Za-z0-9'’%,.$-]*", text.replace("—", " ").replace("–", " "))


def first_sentence(text: str) -> str:
    """The opening spoken unit. A tiny punch ('Six seconds.') is joined with the line that follows it."""
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    out = parts[0]
    if len(_words(out)) < 4 and len(parts) > 1:
        out += " " + parts[1]
    return out.strip()


def _has_any(text: str, keys) -> int:
    t = " " + text.lower().replace("’", "'") + " "
    n = 0
    for k in keys:
        pat = re.escape(k)
        if k[:1].isalpha():
            pat = r"(?<![a-z])" + pat
        if k[-1:].isalpha():
            pat += r"(?![a-z])"
        n += bool(re.search(pat, t))
    return n


def hook_score(text: str) -> int:
    """0-100: how hard a hook line grabs in the first ~2 seconds."""
    s = first_sentence(text)
    low = s.lower()
    n = len(_words(s))
    score = 30
    score += 20 if 5 <= n <= 16 else 5 if n <= 20 else -15
    if re.search(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|twelve|twice|double|triple|half|"
                 r"hundred|thousand|million|billion|trillion)\b", low):
        score += 15
    score += min(2, _has_any(s, CONTRAST)) * 8
    score += min(2, _has_any(s, STAKES)) * 5
    if s.endswith("?"):
        score += 10
    if re.search(r"\byou(r|'re)?\b", low):
        score += 8
    if any(low.startswith(b) for b in BANNED_OPENERS):
        score -= 35
    if re.match(r"(there (is|are)|it is|it's|this is)\b", low):
        score -= 10
    score -= 6 * _has_any(s, FILLER)
    return max(0, min(100, score))


def best_hook(candidates: list[str]) -> str:
    return max(candidates, key=hook_score)


def _keywords(text: str) -> set[str]:
    out = set()
    for w in _words(text.lower()):
        w = w.strip(".,'")
        if len(w) > 3 and w not in STOP:
            out.add(w.rstrip("s"))
    return out


def lint_script(scenes: list[tuple[str, str, float]]) -> list[str]:
    """scenes = [(stage, narration, seconds)] in order. Returns warnings (empty = strong script)."""
    warns: list[str] = []
    if not scenes:
        return ["no scenes"]
    hook = scenes[0][1].strip()
    hs = first_sentence(hook)
    low = hs.lower()
    if any(low.startswith(b) for b in BANNED_OPENERS):
        warns.append(f"hook opens with a warm-up ('{hs[:30]}...'); start on the surprising claim itself")
    if len(_words(hs)) > 20:
        warns.append(f"hook is {len(_words(hs))} words; cut it to <= 16 so it lands in 3-4 seconds")
    score = hook_score(hook)
    if score < 50:
        warns.append(f"hook scores {score}/100; add a number, a contradiction ('not', 'actually') or a direct question")

    for i, (stage, narr, _secs) in enumerate(scenes, 1):
        for sent in re.split(r"(?<=[.!?])\s+", narr.strip()):
            if len(_words(sent)) > 24:
                warns.append(f"scene {i}: a {len(_words(sent))}-word sentence; split it, spoken lines should be <= 20 words")
        for f in FILLER:
            if f in narr.lower():
                warns.append(f"scene {i}: filler '{f}', cut it")

    mid = [n for _, n, _ in scenes[1:-1]]
    if mid and not any(_has_any(n, TURN) for n in mid):
        warns.append("no mid-video turn; open the reveal with 'But...', 'Here's the twist...' or 'It turns out...'")

    payoff = first_sentence(scenes[-1][1])
    if len(scenes) > 2 and len(_words(payoff)) > 18:
        warns.append(f"closing payoff is {len(_words(payoff))} words; land it in one quotable line (<= 16 words), "
                     "ideally echoing the hook")

    total_words = sum(len(_words(n)) for _, n, _ in scenes)
    total_secs = sum(max(0.5, s) for _, _, s in scenes)
    if total_secs > 0 and total_words / total_secs < 2.0:
        warns.append(f"pace is {total_words / total_secs:.1f} words/sec; reels feel slow below ~2.3, tighten the lines")
    return warns
