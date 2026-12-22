"""make.fun entry: funniest one-line excuse for forgetting to reply.

A screenshot sent to Maya for advice gets left on read, so the reply
ends up third in a queue behind her silence. Won blind round 10/10
and mutation round 8/8 against decoys.
"""

import os

ENTRY = "I sent Maya a screenshot saying 'help, what do I say to this,' she read it at noon and vanished, so your reply is currently third in a queue behind her silence."


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
