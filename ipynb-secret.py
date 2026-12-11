import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hush"))
import hush

def cells(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    chunks = []
    for cell in data.get("cells", []):
        src = cell.get("source", [])
        if isinstance(src, list):
            src = "".join(src)
        chunks.append(src)
        for out in cell.get("outputs", []):
            text = out.get("text", [])
            if isinstance(text, list):
                text = "".join(text)
            if text:
                chunks.append(text)
    return "\n".join(chunks)

def main():
    if len(sys.argv) != 2:
        print("usage: python ipynb-secret.py <notebook>", file=sys.stderr)
        return 2
    text = cells(sys.argv[1])
    _out, hits = hush.redact(text)
    if not hits:
        print("ipynb-secret: none")
        return 0
    print(f"ipynb-secret: {len(hits)} ({', '.join(hits)})")
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
