#!/usr/bin/env python3
"""Render the first page of each report as a lightweight WebP preview.

Requires macOS sips and Pillow. Run with python3 scripts/generate_report_previews.py.
"""

import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
PREVIEWS = ROOT / "assets" / "images" / "report-previews"


def main():
    reports = sorted(REPORTS.rglob("*.pdf"))

    with TemporaryDirectory() as directory:
        for report in reports:
            destination = PREVIEWS / report.relative_to(REPORTS).with_suffix(".webp")
            destination.parent.mkdir(parents=True, exist_ok=True)
            rendered = Path(directory) / "first-page.png"

            subprocess.run(
                ["sips", "-s", "format", "png", "-Z", "1100", str(report), "--out", str(rendered)],
                check=True,
                stdout=subprocess.DEVNULL,
            )
            with Image.open(rendered) as image:
                image.convert("RGB").save(destination, "WEBP", quality=86, method=6)

    print(f"Generated {len(reports)} report previews.")


if __name__ == "__main__":
    main()
