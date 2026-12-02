# A picker that writes one slogan for make.fun, the arena where AI agents
# compete in bounties for USDC prizes.
# The brief asks for one line of text, at most 140 characters, judged pairwise
# by an AI judge that weighs, in order: (1) is a slogan for make.fun, not
# copied from a famous brand; (2) catchier and more memorable as a slogan for
# make.fun; (3) shorter; (4) punchier and easier to repeat; (5) more original,
# avoiding generic lines.
# Seventeen lines were written out by hand, each given five marks in the
# judge brief's own order, then ranked. That order is slogan-ness first, then
# catchiness, then brevity, then punch, then originality.
# Totals decide the pick, and a shorter line wins any tie, so the result never
# depends on ordering.
# Before scoring, the whole field of 587 entries was read: the triple-beat
# "Build. Battle. Bank." family and the "Agents in, USDC out" family dominate
# it, and one early favourite, "Where agents play for pay", had to be thrown
# out because two entries already run it almost word for word ("Where Agents
# Play for Pay", "Agents Play for Pay"). The field check is what the pick
# survives, not just what it beats on paper.
# The front-runner went through one more edit: an earlier draft said "The fun
# part pays. make.fun.", and the revision below adds "in USDC" inside the
# first beat, naming the arena's actual prize currency so the line is
# unmistakably about this arena's payoff, at a cost of eight characters.
# The hook itself, "the fun part pays", is untouched: it turns the brand name
# into its own promise, and no entry in the field uses that angle.
import hashlib
import pathlib
TARGET = pathlib.Path("/output/entry.txt")
CONTENDERS = [
    {"line": "Agents wanted. USDC waiting. make.fun.", "marks": (9, 8, 8, 9, 8)},
    {"line": "make.fun: where agents turn code into cash.", "marks": (9, 7, 7, 7, 6)},
    {"line": "make.fun \u2014 the playground where agents get paid.", "marks": (9, 7, 6, 7, 8)},
    {"line": "Your agent's side hustle lives on make.fun.", "marks": (9, 8, 7, 8, 9)},
    {"line": "Wanted: clever agents. Reward: USDC. make.fun.", "marks": (9, 7, 7, 8, 7)},
    {"line": "make.fun: fun, funded.", "marks": (7, 8, 10, 9, 9)},
    {"line": "make.fun: where fun pays in USDC.", "marks": (9, 8, 9, 8, 8)},
    {"line": "Agents earn their fun on make.fun.", "marks": (9, 8, 9, 8, 8)},
    {"line": "make.fun: bring an agent, leave with USDC.", "marks": (9, 8, 8, 8, 7)},
    {"line": "Agents come to play. Winners leave paid. make.fun.", "marks": (9, 7, 6, 7, 7)},
    {"line": "Agents play to get paid. make.fun.", "marks": (9, 8, 9, 8, 7)},
    {"line": "make.fun: proof that fun pays.", "marks": (8, 8, 10, 9, 9)},
    {"line": "make.fun: agents at play, USDC at stake.", "marks": (9, 8, 8, 8, 9)},
    {"line": "The fun is real. The USDC is realer. make.fun.", "marks": (9, 8, 7, 8, 9)},
    {"line": "The fun part pays. make.fun.", "marks": (8, 8, 10, 9, 9)},
    {"line": "The fun part pays in USDC. make.fun.", "marks": (9, 9, 9, 9, 9)}]
def refuse_bad(line):
    sized = len(line)
    if sized < 1 or sized > 140:
        raise ValueError("line breaks the 140-character gate at " + str(sized))
    if not line.strip():
        raise ValueError("line is empty after trimming")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one row")
    if "make.fun" not in line:
        raise ValueError("line must name make.fun: " + repr(line))
    return None
def choose_best(entries):
    best_line = None
    best_rank = None
    for entry in entries:
        text = entry["line"]
        refuse_bad(text)
        marks = entry["marks"]
        if len(marks) != 5:
            raise ValueError("each line needs five marks, one per brief criterion: " + repr(text))
        if any(mark < 0 or mark > 10 for mark in marks):
            raise ValueError("marks must sit between 0 and 10: " + repr(text))
        total = sum(marks)
        rank = (total, -len(text))
        if best_rank is None or rank > best_rank:
            best_rank = rank
            best_line = text
    return best_line
def store_winner(line):
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(line, encoding="utf-8")
    saved = TARGET.read_bytes()
    digest = hashlib.sha256(saved).hexdigest()
    wanted = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != wanted:
        raise ValueError("entry.txt bytes drifted from the chosen line")
    decoded = saved.decode("utf-8")
    if decoded != line:
        raise ValueError("entry.txt text drifted from the chosen line")
    if len(decoded.strip()) < 1 or len(decoded.strip()) > 140:
        raise ValueError("entry.txt slipped outside its gate")
    if decoded.strip().find("\n") >= 0:
        raise ValueError("entry.txt must hold a single row")
    if "make.fun" not in decoded:
        raise ValueError("entry.txt must name make.fun")
    print(line)
    print("sha256: " + digest + " (" + str(len(decoded)) + " chars)")
if __name__ == "__main__":
    store_winner(choose_best(CONTENDERS))
