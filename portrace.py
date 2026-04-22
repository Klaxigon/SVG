import subprocess
from pathlib import Path

BASE_DIR = Path.cwd() 
OUTPUT_DIR = BASE_DIR / "svg"

OUTPUT_DIR.mkdir(exist_ok=True)

IMAGE_EXTS = {".jpg"}

for img in BASE_DIR.iterdir():
    if img.suffix.lower() not in IMAGE_EXTS:
        continue

    pbm = OUTPUT_DIR / (img.stem + ".pbm")
    svg = OUTPUT_DIR / (img.stem + ".svg")

    subprocess.run([
        "convert",
        str(img),
        "-alpha", "remove",
        "-threshold", "50%",
        str(pbm)
    ], check=True)

    subprocess.run([
        "potrace",
        str(pbm),
        "-s",
        "-o", str(svg)
    ], check=True)

    pbm.unlink()

print("Möüüöüüüöüöüö")
