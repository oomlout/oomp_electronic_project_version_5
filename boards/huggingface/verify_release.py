"""Offline SHA-256 verification for one downloaded snapshot. Python 3.10+."""
import hashlib
from pathlib import Path
import sys


def verify(root):
    root=Path(root).resolve()
    entries=(root/"SHA256SUMS").read_text(encoding="utf-8").splitlines()
    seen=set()
    for line in entries:
        expected,name=line.split("  ",1)
        path=(root/name).resolve()
        if not path.is_relative_to(root) or path in seen:
            raise ValueError(f"Invalid manifest entry {name}")
        seen.add(path)
        sha=hashlib.sha256()
        with path.open("rb") as f:
            for chunk in iter(lambda:f.read(1024*1024),b""):
                sha.update(chunk)
        if sha.hexdigest()!=expected:
            raise ValueError(f"Checksum mismatch for {name}")
    if not seen:
        raise ValueError("No manifest entries")
    print(f"Verified {len(seen)} files.")


if __name__=="__main__":
    verify(sys.argv[1] if len(sys.argv)>1 else Path(__file__).resolve().parents[1])
