from argparse import ArgumentParser
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import csv
import json
import re

from PIL import Image, UnidentifiedImageError

def main():
    parser = ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=218)
    parser.add_argument("--names", type=Path, help="JSON object mapping number to PNG basename")
    args = parser.parse_args()
    if not 1 <= args.start <= args.end <= 218:
        parser.error("Use a range between 1 and 218.")
    args.folder.mkdir(parents=True, exist_ok=True)
    rows = json.loads(Path(__file__).with_name("unicode-001-218.json").read_text(encoding="utf-8"))
    custom = json.loads(args.names.read_text(encoding="utf-8-sig")) if args.names else {}
    complete = []
    manifest = args.folder / "manifest.csv"
    used = set()
    with manifest.open("w", newline="", encoding="utf-8-sig") as target:
        writer = csv.writer(target)
        writer.writerow(("Number", "Emoji", "CLDR name", "Code points", "Filename", "Status"))
        for number, emoji, name, code in rows[args.start - 1:args.end]:
            label = str(custom.get(str(number), name))
            filename = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "-", label).strip(" .") + ".png"
            if filename.casefold() in used:
                parser.error(f"Filename collision for #{number}: {filename}")
            used.add(filename.casefold())
            file = args.folder / filename
            status = "missing"
            if file.is_file():
                status = "invalid"
                try:
                    with Image.open(file) as im:
                        valid = (im.format == "PNG" and im.size == (512, 512)
                                 and "A" in im.getbands()
                                 and im.getchannel("A").getextrema()[0] < 255
                                 and im.getchannel("A").getextrema()[1] > 0)
                        if valid:
                            status = "ready"
                            complete.append(file)
                except (OSError, UnidentifiedImageError):
                    pass
            writer.writerow((number, emoji, name, code, filename, status))
    expected = args.end - args.start + 1
    print(f"{len(complete)}/{expected} PNGs ready. See {manifest.name}.")
    if len(complete) != expected:
        return 2
    zip_path = args.folder / f"emoji-{args.start:03d}-{args.end:03d}.zip"
    with ZipFile(zip_path, "w", ZIP_DEFLATED) as z:
        for file in complete:
            z.write(file, f"PNG/{file.name}")
        z.write(manifest, manifest.name)
    with ZipFile(zip_path) as z:
        assert z.testzip() is None and len(z.namelist()) == expected + 1
    print(zip_path.name)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
