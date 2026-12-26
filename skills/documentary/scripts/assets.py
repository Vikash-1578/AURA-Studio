"""Explicitly fetch two pinned public NASA stills into inbox. Never overwrite an existing file."""
from hashlib import sha256
from pathlib import Path
import sys
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from documentary import ASSETS, checked


def fetch(folder):
    if folder.resolve()!=folder:
        raise ValueError("Redirected inbox")
    folder.mkdir(exist_ok=True)
    for name,(digest,url,credit) in ASSETS.items():
        dest = folder/name
        if dest.exists() or dest.is_symlink():
            path = checked(folder,name)
            if path.stat().st_size>8_000_000 or sha256(path.read_bytes()).hexdigest()!=digest:
                raise ValueError("Review the existing file: "+name)
        else:
            try:
                with urlopen(url,timeout=35) as response:
                    data = response.read(8_000_001)
            except OSError as exc:
                raise ValueError(f"NASA download failed for {name} ({type(exc).__name__}). "
                                 f"Retry online or put the original from {url} in inbox/{name}. "
                                 "Run this command again to check its hash.") from None
            if len(data)>8_000_000 or sha256(data).hexdigest()!=digest:
                raise ValueError("Archive digest changed: "+name)
            with dest.open("xb") as f:
                f.write(data)
        print("Verified",name,credit)


if __name__=="__main__":
    try:
        fetch(ROOT/"inbox")
    except (OSError,ValueError) as exc:
        raise SystemExit(f"AURA assets: {exc}") from None
