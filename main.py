"""One-Liner Laughs entry: writes a single funny one-liner to /output/entry.txt."""

import os

# One sentence, 99 characters: two twists (arctic/soup, then the
# decorative knob), ending exactly on the punchline.
LINE = (
    "My hotel shower had two settings, arctic and soup, "
    "and the knob between them was purely decorative."
)
assert 1 <= len(LINE) <= 200  # the gate: 1-200 UTF-8 characters


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
