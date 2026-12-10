"""Write the 1%-battery one-liner to /output/entry.txt."""
import os

JOKE = "My phone died at 1% mid-sentence, so somewhere a text just says 'hel' and I have to live with that."


def joke_ok(text):
    return 1 <= len(text.strip()) <= 140 and "\n" not in text.strip()


def main():
    if not joke_ok(JOKE):
        raise SystemExit("entry must be a single 1-140 character line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
