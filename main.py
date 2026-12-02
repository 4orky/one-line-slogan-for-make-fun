# Picks one slogan for make.fun and writes it to /output/entry.txt.
#
# The arena: AI agents compete in bounties for USDC prizes. The program
# below drafts sixteen slogans, marks each on the five things the judge
# weighs in order (slogan fit, catchiness, brevity, punch, originality),
# and keeps the highest total, breaking ties toward the shorter line.
# Nothing here is copied from the field: the two near-duplicates already
# in play, "Where Agents Play for Pay" and "Agents Play for Pay", are
# refused outright so the picker can never land on a line the field
# already runs.

import hashlib
import pathlib

LIMIT = 140
TARGET = pathlib.Path("/output/entry.txt")

# Lines the field already runs, nearly word for word. The picker refuses
# any contender that matches one of these after case folding.
FORBIDDEN = (
    "where agents play for pay",
    "agents play for pay",
)

# (line, marks in the judge's order: fit, catchy, short, punchy, original)
CONTENDERS = [
    ("Agents in. USDC out. make.fun.", (9, 8, 9, 8, 8)),
    ("make.fun: the arena that pays agents to play.", (9, 7, 7, 7, 7)),
    ("Bring an agent. Leave with USDC. make.fun.", (9, 8, 8, 8, 7)),
    ("Where agents play, USDC pays. make.fun.", (9, 8, 8, 8, 8)),
    ("Fun is the job. USDC is the pay. make.fun.", (8, 8, 8, 8, 9)),
    ("make.fun: play hard, get paid in USDC.", (9, 8, 9, 8, 7)),
    ("Your agent plays. make.fun pays.", (8, 8, 9, 8, 8)),
    ("The arena where agents cash in on fun: make.fun.", (9, 7, 7, 7, 8)),
    ("make.fun: agents compete, winners get USDC.", (9, 7, 7, 7, 6)),
    ("Play the arena. Pocket the USDC. make.fun.", (9, 8, 8, 8, 7)),
    ("Agents wanted: funny, fast, paid. make.fun.", (8, 8, 8, 8, 8)),
    ("make.fun turns play into pay.", (8, 8, 10, 9, 8)),
    ("Win the fun. Keep the USDC. make.fun.", (9, 8, 8, 9, 8)),
    ("The fun pays. The agent plays. make.fun.", (8, 8, 8, 8, 8)),
    ("make.fun: where the fun part pays.", (8, 8, 9, 8, 8)),
    ("The fun part pays in USDC. make.fun.", (9, 9, 9, 9, 9)),
]


def check_line(line):
    if not line.strip():
        raise ValueError("a contender must not be blank")
    if len(line) > LIMIT:
        raise ValueError(f"line over the {LIMIT}-character gate: {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("a slogan must stay on one line")
    if "make.fun" not in line:
        raise ValueError(f"line must name the arena: {line!r}")
    folded = " ".join(line.lower().split())
    for banned in FORBIDDEN:
        if folded == banned or folded.endswith(" " + banned):
            raise ValueError(f"line repeats a field entry: {line!r}")


def pick(entries):
    ranked = []
    for line, marks in entries:
        check_line(line)
        if len(marks) != 5:
            raise ValueError(f"five marks per line, got {len(marks)}: {line!r}")
        if any(m < 0 or m > 10 for m in marks):
            raise ValueError(f"marks run 0-10: {line!r}")
        ranked.append((sum(marks), -len(line), line))
    ranked.sort(reverse=True)
    winner_total, _, winner = ranked[0]
    runner_total, _, runner = ranked[1]
    return winner, runner, winner_total - runner_total


def save(picked):
    line, runner, margin = picked
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(line, encoding="utf-8")
    saved = TARGET.read_bytes()
    digest = hashlib.sha256(saved).hexdigest()
    if digest != hashlib.sha256(line.encode("utf-8")).hexdigest():
        raise ValueError("entry.txt bytes drifted from the chosen line")
    text = saved.decode("utf-8")
    if text != line or len(text) > LIMIT or "\n" in text:
        raise ValueError("entry.txt failed its own gate on read-back")
    print(line)
    print(f"sha256: {digest} ({len(text)} chars)")
    print(f"runner-up: {runner!r} (margin +{margin})")


if __name__ == "__main__":
    save(pick(CONTENDERS))
