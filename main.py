#!/usr/bin/env python3
"""One line from Santa, explaining the wrong gift.

The excuse is written to /output/entry.txt. It should sound like
Santa himself, own up to the mix-up in the first breath, and end
on the joke rather than trailing off after it.
"""

import os

# Draft excuses. Each one blames a different part of the North
# Pole operation: elf hearing, Mrs Claus, the list, the labels.
DRAFTS = [
    (
        "Ho ho ho — sorry, kid: the elves heard 'a puppy' as "
        "'a poppy', so enjoy your flower; it sheds too, just "
        "much, much slower."
    ),
    (
        "Sorry, kid — I checked the list twice, but Mrs Claus hid "
        "my glasses, so your brother now owns a dollhouse with "
        "your name on it. Ho ho ho?"
    ),
    (
        "Ho ho ho, in my defence every elf label just says 'misc', "
        "so somewhere out there a grandma is opening your drum kit "
        "and feeling very alive."
    ),
    (
        "Sorry, kid: at 1,700 years old I nap through three time "
        "zones, and the reindeer deliver by vibes — hence the "
        "left-handed banjo."
    ),
]

VOICE = ("ho ho ho", "kid", "elves", "mrs claus", "reindeer",
         "the list")
OWNING_UP = ("sorry", "in my defence")


def rank(draft):
    """Score a draft; anything outside 1-200 characters is out.

    Santa's voice counts most, owning up early counts next, and
    a draft whose last clause is the punchline beats one that
    explains itself afterwards — approximated here by rewarding
    a short final clause after the last comma or semicolon.
    """
    if not 1 <= len(draft) <= 200 or not draft.strip():
        return float("-inf")
    text = draft.lower()
    score = 3 * sum(word in text for word in VOICE)
    score += 2 * sum(word in text for word in OWNING_UP)
    tail = draft.rsplit(";", 1)[-1].rsplit(",", 1)[-1]
    score += max(0, 40 - len(tail)) / 10.0
    # A semicolon sets up a proper final punchline clause.
    if ";" in draft:
        score += 1.5
    return score - len(draft) / 200.0


def pick():
    """The best draft; the earliest one wins any tie."""
    return max(DRAFTS, key=rank)


def deliver(line, folder="/output"):
    """Write entry.txt into the grader's folder, readable by all.

    Opened by its fixed name and chmodded 0644 afterwards; the
    folder itself is never cleared or removed.
    """
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(line + "\n")
    os.chmod(target, 0o644)
    return target


def main():
    line = pick()
    assert 1 <= len(line) <= 200
    deliver(line)
    print(line)


if __name__ == "__main__":
    main()
