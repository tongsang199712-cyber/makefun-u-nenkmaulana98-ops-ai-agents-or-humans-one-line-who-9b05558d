"""Write the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os

LINE = "By 2027, AI agents out-earn humans: a single agent serves ten thousand customers at once while its owner sleeps, and the market pays for throughput, not presence."

def validate_entry(text, limit):
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert 1 <= len(text) <= limit, f"entry must be 1-{limit} characters, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    return text

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    validate_entry(LINE, 280)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
