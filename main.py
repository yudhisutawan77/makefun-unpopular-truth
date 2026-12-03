"""One Sentence, One Unpopular Truth.

Writes a single brutal, honest sentence to the output file.
Python standard library only.
"""

import os
import sys


SENTENCE = (
    "Most people don't want the truth \u2014 they want a version of it "
    "that lets them keep doing exactly what they're already doing."
)


def resolve_output_path():
    """Resolve the output file path.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")

    if os.path.isdir("/output"):
        return "/output/entry.txt"

    return os.path.join(os.getcwd(), "entry.txt")


def emit_entry(path, sentence):
    """Write one sentence to the resolved output path."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")


def main():
    target = resolve_output_path()
    emit_entry(target, SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
