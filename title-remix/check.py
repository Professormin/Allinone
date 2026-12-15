"""Check structural provenance only. Source keys must be canonical IDs."""
import json, sys, re
from pathlib import Path

def norm(s):
    return re.sub(r"[\W_]+", "", s.casefold())

def check(data):
    sources = data["sources"]
    originals = {norm(s) for s in sources.values()}
    seen = set()
    if len(data["titles"]) != 5:
        raise ValueError("Expected five titles")
    for i, row in enumerate(data["titles"], 1):
        title, parts = row["title"], row["parts"]
        if not norm(title) or norm(title) in seen | originals:
            raise ValueError(f"{i}: empty, copied or repeated title")
        seen.add(norm(title))
        roles, refs, outputs = set(), set(), set()
        for key, role, old, new in parts:
            source = sources[key]
            if not all(map(norm, [key, role, old, new])) or old not in source or new not in title:
                raise ValueError(f"{i}: invalid fragment mapping")
            roles.add(norm(role))
            refs.add(norm(source))
            outputs.add(norm(new))
        if min(map(len, [roles, refs, outputs])) < 2:
            raise ValueError(f"{i}: need independent sources, roles and fragments")

if __name__ == "__main__":
    check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")))
    print("PASS: structure only")
