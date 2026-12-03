"""One-off retention punch-up of weak lines in the episode packs (found by engine/scripting/retention.py).

Replaces each exact line everywhere it appears (voiceover + captions). Backs up each changed file first.
Run: .venv\Scripts\python.exe scripts\punch_up_scripts.py
"""
import shutil
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "web" / "scripts" / "output"
REWRITES = {
    # weak hooks -> number / contradiction / stakes in the first breath
    "There are 365 days in a year, yet just 23 people give a better than 50% chance of a shared birthday.":
        "Just 23 people in a room give a better-than-50% chance two share a birthday.",
    "Turn off the lights and watch a dark movie on an LCD screen—the black bars still glow grey.":
        "Your LCD screen can’t show true black—watch a dark movie and the bars glow grey.",
    "You can smudge, scratch, or even rip a QR code—and your phone camera still reads it instantly.":
        "Rip away 30% of a QR code—and your phone still reads it instantly.",
    "Count the spirals on a sunflower head and you will almost always land on a Fibonacci number.":
        "Sunflowers can’t count—yet their spirals almost always land on a Fibonacci number.",
    "Every time you fold a floppy slice of pizza, you are using a famous theorem by Carl Friedrich Gauss.":
        "Folding a pizza slice isn’t a habit—it’s a 200-year-old theorem by Gauss.",
    # missing mid-video turn -> explicit re-hook
    "Deeper in that gravity well, light loses energy and every tick takes longer.":
        "Here’s the twist: deeper in that gravity well, every tick of the clock takes longer.",
    "By the time the Aztec Triple Alliance formed in 1428, Oxford had taught for three centuries.":
        "Here’s the twist: when the Aztec Triple Alliance formed in 1428, Oxford had taught for three centuries.",
    "When water enters a crack, those clasts dissolve and recrystallize—literally healing the concrete.":
        "But here’s the trick: when water enters a crack, those clasts dissolve and recrystallize—healing the concrete.",
    # filler / long payoff
    "Cleopatra was basically a tourist to Old Kingdom ruins.":
        "Cleopatra was practically a tourist at Old Kingdom ruins.",
    "Treat your battery like a stretched rubber band: it lasts longest when it is not pulled to the extremes.":
        "Treat your battery like a rubber band: never stretch it to the extremes.",
}


def main() -> None:
    hits = {k: 0 for k in REWRITES}
    for f in sorted(OUT.glob("*_scripts.md")):
        text = f.read_text(encoding="utf-8")
        new = text
        for old, rep in REWRITES.items():
            hits[old] += new.count(old)
            new = new.replace(old, rep)
        if new != text:
            backup = OUT / "_backup_punch_up" / f.name
            backup.parent.mkdir(exist_ok=True)
            if not backup.exists():
                shutil.copy2(f, backup)
            f.write_text(new, encoding="utf-8")
            print(f"updated {f.name}")
    for old, n in hits.items():
        print(f"{n}x  {old[:70]}")


if __name__ == "__main__":
    main()
