"""One Packet, One Genius Upgrade — entry program.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.

Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only. No network, no subprocess, no absolute paths.
"""

import os

ENTRY = (
    "Bloom the flavour sachet in smoking garlic oil before the water "
    "hits it, and the flat packet broth turns fragrant, nutty and "
    "slick as a hawker stall's."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
