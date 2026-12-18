"""Concept tags for finished videos (the app uses them to find related lessons).

The tag list lives in ../web/src/data/clip-tags.json (clip id -> lowercase kebab-case tags).
A new video gets its tags from, in order:

1. an explicit line in its script section:  ``**Tags**: plate-tectonics, volcanoes, geology``
2. otherwise, automatic matching: the words already used as tags across the library are looked
   for in the title and narration, plus the broad field tag for the clip's theme prefix.
3. when that finds too little (a subject the library hasn't covered yet), the most distinctive words
   of the title and narration become new tags, so no video is left untagged.

Reusing the existing words is what makes "related" work: two videos are related when they share tags.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TAGS_FILE = ROOT.parent / "web" / "src" / "data" / "clip-tags.json"

# clip-<prefix>-N -> broad field tag (matches web/src/lib/tags.ts)
PREFIX_TAG = {
    "ai": "artificial-intelligence", "art": "art-history", "biz": "business", "career": "career",
    "cars": "cars", "code": "programming", "comm": "communication", "data": "data", "design": "design",
    "fin": "personal-finance", "health": "health", "hist": "history", "math": "math",
    "prod": "productivity", "psych": "psychology", "space": "space", "tech": "technology",
    "writing": "writing",
}
# too broad to be picked up from a passing mention in the narration
GENERIC = {"history", "technology", "business", "data", "design", "art", "writing", "career", "learning",
           "time", "light", "color", "speed", "energy", "water", "heat", "habits", "practice", "media",
           "fame", "food", "music", "numbers", "questions", "patterns", "focus", "strategy"}
TAG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_TAGS = 7


def load_tags(path: Path = TAGS_FILE) -> dict[str, list[str]]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def clean(tags) -> list[str]:
    out: list[str] = []
    for t in tags:
        t = re.sub(r"[^a-z0-9]+", "-", str(t).strip().lower()).strip("-")
        if t and TAG_RE.match(t) and len(t) <= 40 and t not in out:
            out.append(t)
    return out[:10]


def explicit_tags(section_text: str) -> list[str]:
    """Tags written in the script itself (``**Tags**: a, b, c``)."""
    m = re.search(r"\*\*Tags\*\*\s*:\s*(.+)", section_text)
    return clean(re.split(r"[,;]", m.group(1))) if m else []


def _variants(tag: str) -> list[str]:
    phrase = tag.replace("-", " ")
    out = {phrase, phrase + "s", phrase + "es"}
    if phrase.endswith("s") and len(phrase) > 4:
        out.add(phrase[:-1])
    if phrase.endswith("ies"):
        out.add(phrase[:-3] + "y")
    return sorted(out, key=len, reverse=True)


STOP = set("""a an the and or but if then so of to in on at by for with from into over under as is are was were be
been being it its this that these those you your we our they their he she his her them us i me my not no yes
just only also very more most less much many few each every all any some one two three four five six seven
eight nine ten what why how when where which who whom whose here there now than too can could would should
will shall may might must do does did done have has had having get gets got make makes made like into out
up down off again still even ever never always next thanks watching here's it's that's don't doesn't isn't""".split())


# title words that say nothing about the subject ("explain the difference between ...")
FILLER = set("""explain explained explaining explains difference differences between versus use uses used using
work works working happen happens happening interesting something someone about full benefits tell want
best better good great thing things way ways really total episode part form forms type types kind kinds
need needs know new old big small people person year years day days lot lots way world question answer
actually worth worthwhile benefit compare comparison case cases example examples reason reasons
instead while became become becomes help helps helped learn learns learned already buy buying bought test
tests based simple simply replace replaces replaced million billion cost costs first last same different
because through without within around after before during until since own another other others such
see seen look looks feel feels think thinks thought start starts started end ends keep keeps kept take
takes took give gives gave come comes came goes going went turn turns run runs right left high low long
short whole half less fast slow real true main key mean means meant called call says said point points
place places part parts set sets put puts""".split())


def _words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z][a-z0-9']+", text.lower()) if w not in STOP and len(w) > 2]


def _tfidf(docs: dict[str, str]) -> dict[str, dict[str, float]]:
    import math
    bags = {k: Counter(_words(v)) for k, v in docs.items()}
    df = Counter(w for bag in bags.values() for w in bag)
    n = max(1, len(bags))
    vecs = {}
    for k, bag in bags.items():
        vec = {w: (1 + math.log(c)) * math.log(1 + n / df[w]) for w, c in bag.items()}
        norm = math.sqrt(sum(x * x for x in vec.values())) or 1.0
        vecs[k] = {w: x / norm for w, x in vec.items()}
    return vecs


def _mentions(tag: str, head: str, text: str) -> float:
    hits = 0.0
    for v in _variants(tag):
        pat = rf"(?<![a-z0-9]){re.escape(v)}(?![a-z0-9])"
        hits += 2 * len(re.findall(pat, head)) + len(re.findall(pat, text))
    return hits


def auto_tags(clip_id: str, title: str, narration: str, library: dict[str, list[str]] | None = None,
              corpus: dict[str, str] | None = None) -> list[str]:
    """Pick tags for a video from the words the library already uses.

    Two signals: tags of the most similar already-tagged videos (by their script text, when ``corpus``
    holds it), and tags the title or narration mention directly.
    """
    library = load_tags() if library is None else library
    usage = Counter(t for tags in library.values() for t in tags)
    head, text = f" {title.lower()} ", f" {narration.lower()} "
    scores: dict[str, float] = Counter()

    # 1. borrow from the nearest neighbours
    docs = {k: v for k, v in (corpus or {}).items() if k in library and k != clip_id}
    me: dict[str, float] = {}
    if docs:
        vecs = _tfidf({**docs, clip_id: f"{title} {title} {narration}"})
        me = vecs.pop(clip_id)
        sims = sorted(((sum(me.get(w, 0.0) * x for w, x in vec.items()), k) for k, vec in vecs.items()), reverse=True)[:6]
        for sim, k in sims:
            if sim < 0.08:
                break
            for t in library[k]:
                scores[t] += 4 * sim

    # 2. direct mentions (specific words only; a passing mention of something generic means little)
    for tag in usage:
        if tag in GENERIC:
            continue
        hits = _mentions(tag, head, text)
        if hits >= 2:  # once in the title, or twice in the narration
            scores[tag] += min(hits, 3) * 0.35 + 1 / (1 + usage[tag])

    m = re.match(r"clip-([a-z]+)-", clip_id)
    broad = PREFIX_TAG.get(m.group(1)) if m else None
    ranked = [t for t, sc in sorted(scores.items(), key=lambda kv: -kv[1]) if sc >= 0.6 and t != broad]

    # 3. a subject the library hasn't covered: its own most distinctive words become new tags
    if len(ranked) < 4:
        ranked += [t for t in new_terms(title, narration, me) if t not in ranked and t != broad][: 5 - len(ranked)]
    return (([broad] if broad else []) + ranked)[:MAX_TAGS]


def new_terms(title: str, narration: str, weights: dict[str, float] | None = None) -> list[str]:
    """Distinctive words of a video as candidate tags: subject words of the title first, then words the
    narration keeps coming back to (weighted by how unusual they are across the library, when known)."""
    said = Counter(_words(narration))
    cands: Counter = Counter()
    # repeated two-word phrases ("passive income", "neural networks") stay together
    seq = [w for w in re.findall(r"[a-z][a-z0-9']+", f"{title} . {title} . {narration}".lower())]
    pairs = Counter(f"{a} {b}" for a, b in zip(seq, seq[1:])
                    if a not in STOP and b not in STOP and a not in FILLER and b not in FILLER
                    and len(a) > 2 and len(b) > 2 and not a.isdigit() and not b.isdigit())
    phrases = [ph for ph, c in pairs.items() if c >= 3]
    for ph in phrases:
        cands[ph.replace(" ", "-")] += 2 + pairs[ph]
    in_phrase = {w for ph in phrases for w in ph.split()}
    for w in dict.fromkeys(_words(title)):
        if w in in_phrase:
            continue
        if w not in FILLER and w not in GENERIC and not w.isdigit():
            cands[w] += 3 + said[w]
    for w, c in said.items():
        if c >= 3 and w not in in_phrase and w not in FILLER and w not in GENERIC and not w.isdigit():
            cands[w] += c * 0.4 * (1 + 8 * (weights or {}).get(w, 0.05))
    out: list[str] = []
    for w, _ in cands.most_common():
        # one form per word ("volcano" / "volcanoes")
        base = w[:-1] if w.endswith("s") and not w.endswith("ss") and w[:-1] in cands else w
        if base not in out and len(base) <= 30:
            out.append(base)
    return clean(out)


def tags_for_episode(clip_id: str, title: str, narration: str, section_text: str = "",
                     library: dict[str, list[str]] | None = None, corpus: dict[str, str] | None = None) -> list[str]:
    return explicit_tags(section_text) or auto_tags(clip_id, title, narration, library, corpus)


def save_tags(clip_id: str, tags: list[str], path: Path = TAGS_FILE, overwrite: bool = False) -> bool:
    """Add a clip's tags to clip-tags.json (keeps hand-edited tags unless overwrite). Caller holds a lock."""
    if not tags or not path.parent.exists():
        return False
    data = load_tags(path)
    if clip_id in data and not overwrite:
        return False
    data[clip_id] = tags
    path.write_text(json.dumps(dict(sorted(data.items())), indent=2) + "\n", encoding="utf-8")
    return True
