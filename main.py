"""Write the one-line entry."""
import os

LINE = 'One and a half stars: the hero spent 2026 treating every 15-minute refresh like a season finale, yet somehow the plot refused to pay out.'
assert 1 <= len(LINE) <= 160
assert "\n" not in LINE

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
