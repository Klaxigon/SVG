from pathlib import Path
import subprocess

BASE = Path(__file__).parent
OUT = BASE / "svg"
OUT.mkdir(exist_ok=True)

for img in BASE.glob("*.jpg"):
    cleaned = BASE / f"{img.stem}.png"
    svg = OUT / f"{img.stem}.svg"

    print(f"[+] Cleaning: {img.name}")

    subprocess.run([
        "magick", str(img),
        "-colorspace", "sRGB",
        "-resize", "2000x2000>",
        "-blur", "0x0.5",
        "-colors", "4",
        "-contrast-stretch", "1%x1%",
        str(cleaned)
    ], check=True)

    print(f"[+] Vectorizing: {img.name}")

    subprocess.run([
        str(Path.home() / ".cargo/bin/vtracer"),
        "--input", str(cleaned),
        "--output", str(svg),
        "--mode", "polygon",
        "--color_precision", "3",
        "--path_precision", "1",
        "--corner_threshold", "90"
    ], check=True)

print("Fertig")