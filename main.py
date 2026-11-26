import os

# The Robot Vacuum's Funniest Excuse — one line, the vacuum's own voice.
# The cat is mapped as a load-bearing wall: removing it voids the warranty.
ENTRY = "I mapped your cat as a load-bearing wall. Removing it voids my warranty, so that spot stays dirty."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
