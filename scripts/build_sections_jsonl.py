"""Build sections.jsonl for the Hugging Face dataset: one record per section.

Usage: python3 scripts/build_sections_jsonl.py <repo folder> <output file>
"""
import json, os, re, sys

root, out = sys.argv[1], sys.argv[2]
base = "https://github.com/ProjectOneStory/Project-One-Story/blob/main/"
files = ["README.md"]
files += sorted(f for f in os.listdir(root) if re.match(r"\d\d-.*\.md$", f))
files += ["CONTRIBUTING.md"]

with open(out, "w", encoding="utf-8") as fh:
    for f in files:
        with open(os.path.join(root, f), encoding="utf-8") as src:
            text = src.read().strip()
        heading = re.search(r"^#{1,2} (.+)$", text, flags=re.M)
        record = {
            "id": f[:-3],
            "title": heading.group(1).strip() if heading else f[:-3],
            "source_url": base + f,
            "license": "CC-BY-4.0",
            "text": text,
        }
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")
print(f"{len(files)} records written to {out}")
