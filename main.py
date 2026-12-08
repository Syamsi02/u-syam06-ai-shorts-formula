import os

ENTRY = "HOOK 0-2s: alarm 06:00 + balance moved — 'My AI farmed while I slept.' CAPS: word-by-word, bold white, yellow on $/times. BEATS: 02:00/03:30/05:00 one line each; one fail; payoff balance + tomorrow's Q. CHAIN: Runway+ElevenLabs+CapCut. SERIES: same skeleton, swap numbers."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 chars"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
