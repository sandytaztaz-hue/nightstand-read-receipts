"""Write one 3 A.M. cat text to /output/entry.txt."""

import os

TEXT = (
    "hey. i pushed your water glass off the nightstand so you'd have "
    "a reason to get up and feed me. you're welcome."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
