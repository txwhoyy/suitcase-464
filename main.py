import os
from pathlib import Path

ENTRY = "You packed 3 jumpers for Bali, bought a 4kg wooden frog in Ubud, then left me by the door for 9 days — I still smell of sunscreen and betrayal."

def main():
    line = " ".join(ENTRY.split())
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry length {len(line)} outside 1-160")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = out_dir / ".entry.txt.tmp"
    tmp.write_text(line + "\n", encoding="utf-8")
    tmp.replace(target)

if __name__ == "__main__":
    main()
