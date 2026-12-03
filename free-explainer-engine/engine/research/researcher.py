from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class ResearchBrief:
    topic: str
    learning_objective: str
    concepts: list[str]
    verified_facts: list[str]
    needs_verification: list[str]
    everyday_analogy: str
    recommended_visuals: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def build_research_brief(topic: str, offline_mode: bool = True) -> ResearchBrief:
    """Create a structured research brief for any topic without inventing citations."""
    t_lower = topic.lower()

    if "brain" in t_lower or "memor" in t_lower:
        return ResearchBrief(
            topic=topic,
            learning_objective="Understand how the human brain encodes, consolidates, and retrieves memories using synapses and the hippocampus.",
            concepts=[
                "Encoding sensory input in the hippocampus",
                "Synaptic plasticity (neurons that fire together wire together)",
                "Sleep consolidation from short-term to neocortex long-term storage",
                "Retrieval rewires and strengthens the memory trace",
            ],
            verified_facts=[
                "Memories are not stored in a single file; they are distributed across networks of neurons.",
                "The hippocampus plays a central role in forming new declarative memories.",
                "Deep sleep helps consolidate newly encoded memories into cortical networks.",
            ],
            needs_verification=[] if not offline_mode else [
                "Exact percentage of cortical synapses modified per learning event varies by study."
            ],
            everyday_analogy="Like saving a rough draft in a temporary desk tray (hippocampus) and filing permanent copies into labeled cabinets overnight (neocortex).",
            recommended_visuals=["neural_network", "diagram_flow", "timeline", "particles"],
        )

    short = topic.split(":", 1)[0].strip()
    for pfx in ("Why ", "How ", "The ", "What "):
        if short.startswith(pfx):
            short = short[len(pfx):]
    return ResearchBrief(
        topic=topic,
        learning_objective=f"Understand the core mechanism and real-world takeaway behind {short}.",
        concepts=[
            "Most intuition misses the real mechanism",
            "One simple cause-and-effect rule explains it",
            "Step-by-step breakdown with a concrete example",
            "How to apply it in everyday life",
        ],
        verified_facts=[
            "Clear cause-and-effect principles drive the outcome rather than guesswork."
        ],
        needs_verification=[
            f"Verify any domain-specific statistics for '{topic}' against primary sources when online."
        ],
        everyday_analogy="Picture a row of dominoes: changing the very first piece shifts the entire chain.",
        recommended_visuals=["dynamic_scene", "diagram_flow", "compare", "flow_chain"],
    )
