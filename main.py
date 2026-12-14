"""One line to your boss you'd never send.

The joke stacks two exact boss moments: the 2 a.m. forward of your own
email back to you, and your deck reappearing under the boss's name at
Monday's all-hands. "Per my last email" is the corporate-polite wrapper
that makes the no-consequences honesty land harder.
"""

import os

LINE = (
    "Per my last email — the one you forwarded back to me at 2 a.m. "
    "asking if I'd seen it — yes, I wrote it, same as the deck you "
    "presented as yours at Monday's all-hands."
)


def write_entry(text: str) -> str:
    """Write the entry text where the grader reads it."""
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


if __name__ == "__main__":
    assert 1 <= len(LINE) <= 200, len(LINE)
    print(write_entry(LINE))
    print(LINE)
