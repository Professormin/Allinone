"""Extract YouTube title candidates from local Markdown exports. No network."""
import re, json, sys
from pathlib import Path

def extract(folder, pattern="*.md", section=""):
    rows = {}
    for path in sorted(Path(folder).glob(pattern)):
        active = not section
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            if section and line.startswith("## "):
                active = line.startswith("## " + section)
            if not active:
                continue
            for title, key in re.findall(r"\[([^\]]+)\]\(<?https?://(?:(?:www\.)?youtube\.com/watch\?v=|youtu\.be/)([\w-]{11})(?=[?&#>)])", line):
                if len(re.findall("[A-Za-z]", title)) < 3 or re.search("[一-鿿ぁ-ヿ가-힣]", title):
                    continue
                rows.setdefault(key, dict(title=title, source=path.name, url="https://www.youtube.com/watch?v="+key))
    return rows

if __name__ == "__main__":
    print(json.dumps(extract(*sys.argv[1:]), indent=2, ensure_ascii=True))
