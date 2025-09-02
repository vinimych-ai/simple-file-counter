import argparse
import os
from pathlib import Path 

parser = argparse.ArgumentParser(description="Simple file explorer")
parser.add_argument("--path", help="Folder path", required=True)
args = parser.parse_args()

p = Path(args.path)

if not p.exists():
    print("Path does not exist")
else:
    files = [f for f in p.iterdir() if f.is_file()]
    dirs = [d for d in p.iterdir() if d.is_dir()]
    print(f"{p} contains {len(files)} files and {len(dirs)} folders")
