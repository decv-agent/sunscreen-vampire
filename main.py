from pathlib import Path

line = "She's a sunrise hiker. You're a vampire who combusts at sunrise. SPF 5000 sunscreen: keep the girl, survive the hike, reapply at the summit."

assert 1 <= len(line) <= 199

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
print(line)
