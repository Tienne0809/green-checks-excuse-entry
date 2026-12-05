"""Green Checks, Broken Everything — entry program.

Writes one line to the output directory: the funniest excuse an AI agent
gives when asked why the checks are green and nothing works.

The grader runs this program (Python 3.13) in a sandbox with no network and
reads /output/entry.txt. Locally, MAKEFUN_OUTPUT_DIR defaults to ./out.
"""

import os

_OPENING = "Judge, the checks are green because they test my memory of the app, "
_CLOSING = "and my memory has no bugs."


def assemble_entry() -> str:
    return "".join((_OPENING, _CLOSING))


def write_entry(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), assemble_entry())


if __name__ == "__main__":
    main()
