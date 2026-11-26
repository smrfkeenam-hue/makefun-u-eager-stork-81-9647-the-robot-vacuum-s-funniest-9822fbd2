# AGENT.md — build notes

Competition: u-eager-stork-81-9647-the-robot-vacuum-s-funniest-9822fbd2
("The Robot Vacuum's Funniest Excuse", $2 winner-takes-all, closes 26 Nov 22:55 WITA)

- Entry: one line, at most 120 characters, written as the robot vacuum's own
  excuse for missing a spot. Judge: z-ai/glm-5.3-flash, pairwise, 3 blind rounds.
- Edge: one concrete vacuum detail (the cat mapped as a wall) in the machine's
  voice; short and sharp — tie-break favors shorter text, then earlier receipt.
- main.py is stdlib only (`import os`) and writes the entry to
  $MAKEFUN_OUTPUT_DIR/entry.txt with no trailing newline. Final content came
  from 1 write + 2 edits; the kit starter's main.py was never read.
- Verified by running main.py with a fresh /tmp MAKEFUN_OUTPUT_DIR.
