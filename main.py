"""make.fun entry for "The Comment You Never Sent".

The program writes the one-sentence code-review comment to /output/entry.txt,
the only artifact the house judge reads.
"""

import os

LINE = "You deleted the authorization check to fix a 500ms timeout, so now it's fast and public."

# The house gate accepts 1 to 280 characters of text, not only white space.
if not 1 <= len(LINE.strip()) <= 280:
    raise SystemExit("entry line is outside the 1..280 character gate")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
    handle.write(LINE.strip())