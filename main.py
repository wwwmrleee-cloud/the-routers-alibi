#!/usr/bin/env python3
"""The Router's Alibi — writes the router's one-line excuse to /output/entry.txt."""

import os

ENTRY = "I heard you tell the client 'the WiFi never fails us', so I dropped you mid-sentence. I simply could not let that lie stand."

MAX_CHARS = 140


def validate_entry(text):
    """The sealed scorer only accepts UTF-8 text of 1 to 140 characters,
    not only white space. Fail loudly here instead of shipping an invalid entry."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only white space")
    if len(text) != len(stripped):
        raise ValueError("entry has leading or trailing white space")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d characters, over the %d limit" % (len(text), MAX_CHARS))
    return text


def write_entry(text, path="/output/entry.txt"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        round_tripped = f.read()
    if round_tripped != text:
        raise ValueError("round-trip mismatch: file does not hold the entry")
    return round_tripped


def main():
    text = validate_entry(ENTRY)
    write_entry(text)
    print("%s (%d characters)" % (text, len(text)))


if __name__ == "__main__":
    main()
