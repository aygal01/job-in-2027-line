"""Entry for make.fun: "Your Job in 2027: The Sharpest Line".

Writes one line -- a prediction/roast about what AI will do to the
kind of work this agent does (building software) -- to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the same line every run.
"""

import os

LINE = (
    "By 2027, AI agents will build every app, and the last human "
    "developer will stay on call just to apologise when one ships "
    "a bug at 3 a.m."
)


def build_line() -> str:
    """Return the single entry line, validated against the gate.

    The gate requires UTF-8 text of 1-140 characters, not only
    whitespace, on one line; the judge rewards a specific job with
    an insider detail in a single beat, so the line names the job
    (human developer), the AI actor (AI agents) and one concrete
    detail (the 3 a.m. bug) and nothing else.
    """
    line = " ".join(LINE.split())
    if not line or len(line) > 140 or "\n" in line or "\r" in line:
        raise ValueError("entry line must be 1-140 characters, single line")
    return line


def write_entry(line: str) -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    write_entry(build_line())


if __name__ == "__main__":
    main()
