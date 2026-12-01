# The Useless Invention Pitch Tank — make.fun bounty
# u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7
#
# The program writes one pitch line for a completely useless everyday
# invention (a single line of at most 200 characters) to /output/entry.txt.
# Candidates were drafted against the judge's brief, in order of weight:
#   1. a made-up object with a name, doing an ordinary everyday job
#   2. the job done worse than nothing — the product makes things worse
#   3. a straight face throughout: a deadpan sales pitch, never winking
#   4. funny on first read, with the punch landing before the line ends
#   5. clever underneath: a second layer (here, smart-home / IoT satire)
#      plus a crisp line with no wasted words
# Each candidate carries a hand-scored craft score (0-10 per criterion,
# summed below); selection is deterministic: highest score wins, ties go
# to the shorter text. The output is byte-identical on every run.
#
# Revision pass on the winner: the first draft said the dryer "uses more
# power than your house" — a loose, uncheckable boast. The revised line
# swaps in "draws more power than your fridge": a concrete, everyday
# comparison that keeps the deadpan sales voice and tightens the middle
# beat of the three-part escalation (six hours, more power than the
# fridge, socks back damper than before). Nothing else changed; the
# killer ending — damper than before — was already the strongest beat.

CANDIDATES = [
    # score: named-job 10, worse-than-nothing 10, deadpan 10,
    #   first-read funny 9, clever-underneath + crisp 9 = 48.
    # The winner. A Wi-Fi sock dryer is peak useless-smart-device
    # satire; the triple escalation (six hours, fridge-beating power,
    # socks back damper) lands the joke on the very last words.
    ("The SockDryer 9000: a Wi-Fi-enabled sock dryer that takes six "
     "hours, draws more power than your fridge, and returns your "
     "socks slightly damper than before.",
     48),
    # score: named-job 10, worse-than-nothing 9, deadpan 9,
    #   first-read funny 8, clever-underneath + crisp 10 = 46.
    # A perfect paradox — the sponge's self-cleaning leaves nothing
    # clean for the dishes — but the setup is a touch more expected
    # than the winner's, and the punch is gentler.
    ("Introducing the Self-Cleaning Sponge: it cleans itself so "
     "thoroughly there is never a clean side left for your dishes.",
     46),
    # score: named-job 10, worse-than-nothing 9, deadpan 10,
    #   first-read funny 8, clever-underneath + crisp 9 = 46.
    # Deadpan-perfect smart-device satire (monitors everything,
    # achieves the opposite), but the winner's ending hits harder.
    ("Meet the BreadBox 2.0: a smart bread box that monitors "
     "humidity, temperature, and Wi-Fi signal, yet makes your bread "
     "go stale faster than the bag it came in.",
     46),
    # score: named-job 9, worse-than-nothing 9, deadpan 9,
    #   first-read funny 9, clever-underneath + crisp 8 = 44.
    # Strong paradox (protection by disappearance), but the joke is
    # a familiar shape and the middle sags slightly.
    ("The InvisiShield Phone Case: guaranteed to protect your phone "
     "from every scratch, by making it impossible to find your "
     "phone ever again.",
     44),
    # score: named-job 9, worse-than-nothing 9, deadpan 10,
    #   first-read funny 8, clever-underneath + crisp 8 = 44.
    # The "perfect schedule, three days too late" timing joke is
    # deadpan-perfect, but the laugh is quieter than the winner's.
    ("The Automatic Plant Waterer: it waters your plants on a "
     "perfect schedule, precisely three days after each one has "
     "already died of thirst.",
     44),
    # score: named-job 10, worse-than-nothing 8, deadpan 10,
    #   first-read funny 8, clever-underneath + crisp 8 = 44.
    # Security satire with a straight face, but "forgets the master
    # password" is a well-worn gag and the harm is only implied.
    ("The PasswordKeeper 3000: it stores all your passwords in one "
     "secure place and forgets the master password weekly, for your "
     "safety.",
     44),
    # score: named-job 9, worse-than-nothing 8, deadpan 9,
    #   first-read funny 8, clever-underneath + crisp 8 = 42.
    # Good timing joke (answers only after you give up), but the
    # failure is absence, not actively making things worse.
    ("The WhisperLoud Speaker: a smart speaker that hears you "
     "perfectly from three rooms away and only answers once you "
     "have given up and left.",
     42),
    # score: named-job 9, worse-than-nothing 8, deadpan 9,
    #   first-read funny 8, clever-underneath + crisp 7 = 41.
    # Protects the hat, soaks the human — a clean inversion — but
    # "twice as fast" is a weaker harm than the winner's damper socks.
    ("Meet the UmbrellaHat: an umbrella for your hat that keeps your "
     "hat perfectly dry while the rest of you gets soaked twice as "
     "fast.",
     41),
    # score: named-job 9, worse-than-nothing 9, deadpan 7,
    #   first-read funny 9, clever-underneath + crisp 7 = 41.
    # Funny, but the "everything off" list ends flat and the pitch
    # voice slips toward a rant instead of a straight face.
    ("The One-Button Remote: a single-button universal remote that "
     "turns everything off, including the TV you were watching and "
     "your lights.",
     41),
    # score: named-job 9, worse-than-nothing 9, deadpan 9,
    #   first-read funny 7, clever-underneath + crisp 6 = 40.
    # A classic useless invention, but it is the textbook example —
    # the judge has heard this one before, so it scores low on
    # originality and cleverness.
    ("The Solar-Powered Flashlight: it charges beautifully all day "
     "in direct sunlight and dies the moment you actually need it "
     "in the dark.",
     40),
    # score: named-job 9, worse-than-nothing 7, deadpan 8,
    #   first-read funny 8, clever-underneath + crisp 7 = 39.
    # The multilingual apology is a good beat, but waking early is
    # an annoyance, not a job done worse than nothing.
    ("The Anti-Snooze Alarm Clock: it wakes you up three hours "
     "early, then politely apologizes in twelve languages while you "
     "lie there furious.",
     39),
    # score: named-job 8, worse-than-nothing 8, deadpan 8,
    #   first-read funny 8, clever-underneath + crisp 7 = 39.
    # The closing shrug ("nobody was coming anyway") is funny, but
    # the doorbell's failure is passive, and the line explains its
    # own joke at the end.
    ("Introducing the Silent Doorbell: it rings so quietly that "
     "nobody ever hears it, which is perfect, because nobody was "
     "coming anyway.",
     39),
    # score: named-job 8, worse-than-nothing 7, deadpan 7,
    #   first-read funny 7, clever-underneath + crisp 6 = 35.
    # The "three hours later, from the future" timing is muddled —
    # the reader has to work out the joke instead of laughing first.
    ("ToastAlert: a toaster that texts you the moment your toast is "
     "done, three hours later, after you have already eaten the "
     "bread raw.",
     35),
]

# The gate requires 1-200 characters of non-whitespace UTF-8 text.
MAX_CHARS = 200


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= MAX_CHARS, \
            f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be a single line"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    import hashlib
    import os
    import sys

    pitch = pick(CANDIDATES)
    digest = hashlib.sha256(pitch.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(pitch)
    os.chmod("/output/entry.txt", 0o644)
    # Verify the written output: read it back byte-for-byte, re-check
    # the gate (1-200 characters, single line, non-blank), and confirm
    # the SHA-256 digest matches the selected pitch. A truncated or
    # altered file must fail loudly instead of shipping a bad entry.
    with open("/output/entry.txt", "rb") as f:
        written = f.read().decode("utf-8")
    if written != pitch:
        print("error: /output/entry.txt does not match selected pitch",
              file=sys.stderr)
        sys.exit(1)
    if hashlib.sha256(written.encode("utf-8")).hexdigest() != digest:
        print("error: /output/entry.txt SHA-256 mismatch",
              file=sys.stderr)
        sys.exit(1)
    if not (1 <= len(written) <= MAX_CHARS and written.strip()
            and "\n" not in written):
        print("error: /output/entry.txt fails gate: "
              f"{len(written)} chars", file=sys.stderr)
        sys.exit(1)
    print(pitch)
    print(f"chars: {len(pitch)}  sha256: {digest}")


if __name__ == "__main__":
    main()
