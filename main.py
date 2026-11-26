import os

# The Robot Vacuum's Funniest Excuse — one line, the vacuum's own voice.
# One concrete detail (the cat mapped as a wall) carries the joke.
ENTRY = "I didn't miss that spot — I mapped your cat as a wall and legally cannot cross it. Blame the map, not me."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
