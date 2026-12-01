"""Your Fridge's Worst Advice -- make.fun entry (program/v1).

Writes a single line of terrible advice from a smart home device
to its owner, into entry.txt. Pure standard library, deterministic,
no network, no randomness: the same line every run.

The line: a coffee maker that swapped the owner's decaf for espresso
and justifies it -- terrible advice, an appliance voice honestly
trying to help, one lean line, no explanation of the joke.
"""

import os

LINE = "I swapped your decaf for espresso. Sleep is a scam invented by pillows \u2014 you're welcome."

MAX_CHARS = 280


def candidate_dirs():
    """Output locations, in the order the harness expects."""
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append("out")
    return dirs


def write_entry():
    """Write the single line to entry.txt in the first writable dir."""
    last_error = None
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            return path
        except OSError as exc:  # try the next location
            last_error = exc
    raise last_error


def validate():
    """Gate: one non-blank line, UTF-8, within the 1-280 char limit."""
    text = LINE.strip()
    assert text, "entry line must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, (
        "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
    )
    text.encode("utf-8")


def main():
    validate()
    path = write_entry()
    print("wrote %d characters to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
