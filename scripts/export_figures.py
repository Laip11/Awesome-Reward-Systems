"""Export the survey's illustration figures to JPEGs for the README.

Supports PNG, SVG (rendered via headless Chromium), and PDF (rendered via PyMuPDF)
sources in the survey's figures/ directory, saving high-quality progressive JPEGs
(4:4:4 chroma so labels stay sharp) at roughly 1/5 the size.

    python scripts/export_figures.py --survey /path/to/survey-latex [--quality 90] [--max-width 1800]

Needs Pillow, plus Chromium/Chrome (for SVG sources) or PyMuPDF (for PDF sources).
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIGURES = [
    "reward-system-illustration",
    "overview",
    "coevolution-illustration",
    "rsi-illustration",
]


def size_of(svg: Path) -> tuple[int, int]:
    head = svg.read_text(encoding="utf-8", errors="ignore")[:2000]
    m = re.search(r'viewBox="\s*[\d.]+\s+[\d.]+\s+([\d.]+)\s+([\d.]+)"', head)
    if not m:
        sys.exit(f"{svg}: no viewBox")
    return round(float(m.group(1))), round(float(m.group(2)))


def save_jpeg(img, dst: Path, quality: int, max_width: int) -> tuple[int, int]:
    from PIL import Image

    rgb = img.convert("RGB")
    if max_width and rgb.width > max_width:
        h = round(rgb.height * max_width / rgb.width)
        rgb = rgb.resize((max_width, h), Image.Resampling.LANCZOS)
    rgb.save(dst, quality=quality, subsampling=0, optimize=True, progressive=True)
    return rgb.size


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--survey", required=True, help="path to the survey LaTeX project")
    ap.add_argument("--quality", type=int, default=90)
    ap.add_argument("--max-width", type=int, default=1800)
    ap.add_argument("--chrome", help="Chromium/Chrome binary (for SVG sources)")
    ap.add_argument("--only", nargs="*", help="export only the named figures")
    args = ap.parse_args()

    from PIL import Image

    chrome = args.chrome or next((c for c in ("chromium", "chromium-browser", "google-chrome", "chrome")
                                  if shutil.which(c)), None)
    fig_dir = Path(args.survey) / "figures"
    out_dir = ROOT / "figures"
    out_dir.mkdir(exist_ok=True)
    targets = args.only or FIGURES

    with tempfile.TemporaryDirectory() as tmp:
        for name in targets:
            svg = fig_dir / f"{name}.svg"
            png_src = fig_dir / f"{name}.png"
            pdf_src = fig_dir / f"{name}.pdf"
            dst = out_dir / f"{name}.jpg"

            if png_src.exists():
                w, h = save_jpeg(Image.open(png_src), dst, args.quality, args.max_width)
            elif svg.exists():
                if not chrome:
                    sys.exit(f"{svg}: no Chromium/Chrome found; pass --chrome")
                w, h = size_of(svg)
                local = Path(tmp) / svg.name
                shutil.copy(svg, local)
                png = Path(tmp) / f"{name}.png"
                subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                                "--force-device-scale-factor=1", f"--window-size={w},{h}", "--virtual-time-budget=5000",
                                f"--screenshot={png}", local.as_uri()],
                               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
                w, h = save_jpeg(Image.open(png), dst, args.quality, args.max_width)
            elif pdf_src.exists():
                import fitz

                doc = fitz.open(pdf_src)
                page = doc[0]
                scale = (args.max_width / page.rect.width) if args.max_width else 2.0
                pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale))
                img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                w, h = save_jpeg(img, dst, args.quality, args.max_width)
            else:
                print(f"skip {name}: no .png, .svg, or .pdf found in {fig_dir}")
                continue
            print(f"{dst.relative_to(ROOT)}  {w}x{h}  {dst.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
