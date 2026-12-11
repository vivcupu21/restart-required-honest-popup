"""Write the honest restart popup: bad timing, lost tab, trivial update."""

import os

MAX_CHARS = 199
LINE = "Restart required: [Restart now] [Remind me mid-screen-share] — we'll restore all 40 tabs except the unsaved one with the answer, just to move an icon you'll never find again."

def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.strip()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
