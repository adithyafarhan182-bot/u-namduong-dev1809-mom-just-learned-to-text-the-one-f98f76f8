"""Mom Just Learned to Text: The One-Liner.

Writes one text message from a mom who has just discovered
voice-to-text -- and has not yet learned that it transcribes
everything she says out loud, including the asides.
"""

import os

# The joke, beat by beat: she announces the new skill, explains how
# it works, and -- in the same breath -- proves it on her husband,
# then says "send" out loud like every other word. 113 characters.
ENTRY = (
    "Honey period I can voice text now period It types everything "
    "I say period Gerald where are your pants period send"
)


def write_entry(path="/output/entry.txt"):
    """Write the one-liner to ``path``, creating parent dirs."""
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return ENTRY


if __name__ == "__main__":
    text = write_entry()
    print(f"{text} ({len(text)} chars)")
