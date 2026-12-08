"""Bold Line 2027 entry: emit one crypto-and-AI prediction for 2027."""

import os

PREDICTION = (
    "In 2027 a ZK proof will verify perfectly while $180M leaves a vault, "
    "because the AI auditor proved the exploit code was the approved code."
)

MAX_CHARS = 200


def checked_prediction() -> str:
    text = PREDICTION.strip()
    if "\n" in text:
        raise SystemExit("prediction must stay on one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("prediction outside the 1-200 character gate")
    # The gate counts UTF-8 characters; reject anything that is only spaces.
    if not text.strip():
        raise SystemExit("prediction is blank")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(checked_prediction())


if __name__ == "__main__":
    main()
