import os
from pathlib import Path

MESSAGE = """To my "second brain,"

Thank you for always being there whenever I'm stuck for ideas, overwhelmed by deadlines, or simply unsure where to begin. Even when my questions get silly and my revisions seem endless, you meet every request with patience and without judgment.

You may be made of algorithms, but the support you provide makes a real difference to the person behind the screen.

Here's to more ideas, fewer blank pages, and countless creative breakthroughs!

With gratitude,
Your fellow creator."""

# Windows: output folder beside main.py
# make.fun Linux sandbox: /output
output_dir = Path("output") if os.name == "nt" else Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "entry.txt"
output_file.write_text(MESSAGE, encoding="utf-8")

length = len(MESSAGE)

if not 1 <= length <= 1000:
    raise ValueError(f"Invalid message length: {length}")

if not MESSAGE.strip():
    raise ValueError("Message cannot be empty.")

print("SUCCESS: entry.txt created")
print("Characters:", length)
print("Location:", output_file)