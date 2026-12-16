import os

ENTRY = "I hit snooze because my pillow was whispering a secret, and walking away mid-whisper felt illegal."


def main():
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, limit is 120"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
