from pathlib import Path

line = "Vampire, this sunscreen turns sunrise from execution into a commute: SPF 5000, reapply if you start smoking."

assert 1 <= len(line) <= 199

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
print(line)
