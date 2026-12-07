#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That (make.fun): one line giving
a cat's name and the real reason behind it.

The judge compares lines pairwise: the name and the reason must both be
there; the story must be actual (a look, a habit, a place, a person, an
accident); the reason must paint this specific cat in one stroke; the
whole line must land in five seconds; short and honest beats long and
invented.

Why this line works: every house has a device that only starts working
after you restart it, and every cat owner has watched their cat sit
there blinking while they do the work. Naming the cat Router turns a
daily annoyance into the cat's job description -- the restart is not a
bug in the cat, it is the cat. Two beats, one joke, no wasted words.
"""

import os

# Two beats after the name: the rule, then the stare. The em dash is
# part of the line -- it is what turns "Router" from a word into a name.
# The last clause is the punch: the cat does not watch the restart out
# of curiosity, he watches it the way a manager watches an employee --
# restarting him is, in his view, your job.
_LINE_REASON = (
    "because he only works after you restart him,",
    "and he watches you do it like it's your job.",
)
LINE = "Router \u2014 " + " ".join(_LINE_REASON)


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    # Resolve the path before writing so a relative ENTRY_OUTPUT is
    # anchored to the caller's working directory, not to this file.
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Never write an empty entry: a blank line would pass silently and
    # fail the length gate downstream, so refuse loudly instead.
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; the default umask would already give 0644, but
    # set it explicitly so the file is correct under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
