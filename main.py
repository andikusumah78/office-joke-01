"""The One-Sentence Office Joke-Off.

Writes one original office-life joke in a single sentence to
/output/entry.txt (the directory named by MAKEFUN_OUTPUT_DIR when the
grader sets it).

Pure Python stdlib, no network, no input, deterministic: every run
writes the exact same bytes.
"""

import os

LINE = (
    "I blocked my calendar for a meeting with myself, and it still "
    "invited my manager."
)


def main() -> None:
    # One sentence means exactly one terminal full stop and no
    # sentence-ending punctuation hiding mid-line: a second sentence
    # smuggled in after a period would still read as one file.
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if any(c in ".!?" for c in LINE[:-1]):
        raise SystemExit("entry has sentence-ending punctuation mid-line")
    text = LINE + "\n"
    # Gate the exact bytes the judge will read, trailing newline included:
    # one sentence, 1-199 characters.
    if not 1 <= len(text) <= 199:
        raise SystemExit("entry.txt outside the 1-199 character gate")
    if text.count("\n") != 1 or "\r" in text or text.strip() == "":
        raise SystemExit("entry must be exactly one non-blank line")
    # The gate counts raw characters: no other control character may hide
    # in the line, or the judge would read something the eye cannot see.
    if any(ord(c) < 32 and c != "\n" for c in text):
        raise SystemExit("entry contains a control character")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Confirm what landed on disk is what was validated.
    with open(path, encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise SystemExit("entry.txt on disk differs from the validated text")
    print(LINE)


if __name__ == "__main__":
    main()
