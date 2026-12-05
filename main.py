"""Write one line to /output/entry.txt for the time-traveller judge."""
from pathlib import Path

LINE_FILE = Path(__file__).with_name("entry.txt")
OUTPUT_FILE = Path("/output/entry.txt")

line = LINE_FILE.read_text(encoding="utf-8").strip()
if not line:
    raise SystemExit("entry.txt is empty")
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_FILE.write_text(line, encoding="utf-8")
