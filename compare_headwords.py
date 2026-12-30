"""Compare the exact first-column spellings of two pinned Yomitan archives (Python 3.10+)."""
from hashlib import sha256
import json
from pathlib import Path
import re
from sys import argv
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
UPSTREAM_SHA = "9872fc32d05e3f7ea9b5b70a253610e49d99b6eef7db519b96faad1bbec2b678"


def spellings(path, digest, *, supplement=False):
    """Read verified term banks without extracting the archives or normalizing spellings."""
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise SystemExit(f"Unexpected SHA-256 for {path.name}. Check the release version.")
    words, spoken = set(), set()
    with ZipFile(path) as archive:
        for name in archive.namelist():
            if not re.fullmatch(r"term_bank_[0-9]+\.json", name):
                continue
            bank = {row[0] for row in json.loads(archive.read(name))}
            words.update(bank)
            if supplement and name == "term_bank_46.json":
                spoken.update(bank)
    return words, spoken


if __name__ == "__main__":
    if len(argv) != 2:
        raise SystemExit("Usage: python3 compare_headwords.py PATH_TO_GREYINDEX_ZIP")
    checksum, filename = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").split()
    local, spoken = spellings(ROOT / filename, checksum, supplement=True)
    other, _ = spellings(Path(argv[1]), UPSTREAM_SHA)
    print(json.dumps({
        "local": len(local), "greyindex": len(other), "both": len(local & other),
        "local_only": len(local - other), "greyindex_only": len(other - local),
        "spoken_only_vs_greyindex": len(spoken - other)
    }, indent=2))
