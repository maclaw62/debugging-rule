"""The one-sentence debugging rule: when a bug only shows in production,
stop rereading the code and diff the environments instead. Same input,
same version, same config -- the difference is the bug, and it is never
where you are looking.
"""

import os

LINE = (
    "If the bug only happens in production, stop reading the code and "
    "diff the environments: same input, same version, same config -- "
    "the difference is the bug, and it is never where you are looking."
)


def debugging_rule() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one debugging rule, 194 characters


if __name__ == "__main__":
    debugging_rule()
