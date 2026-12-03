from pathlib import Path

text = "I tried to wake you, but your snooze button hit me with a pillow and said, 'Five more minutes.'"
assert 1 <= len(text) <= 100
assert "\n" not in text and "\r" not in text

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(text, encoding="utf-8")
