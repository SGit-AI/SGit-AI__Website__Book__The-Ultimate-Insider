#!/usr/bin/env python3
"""LAB 84: the Bookvault paperback cover (the editor, 1 December 2026, brief 2026-12-01 01).

    python3 lab/experiments/84-bookvault-print/make_bookvault_cover.py [--pages 134] [--spine 7.37]

The KDP cover (LAB 44's make_print_cover.py, read only and reused) laid out for Bookvault's sizes: the trim 189 x 246 mm,
3 mm bleed on every edge, and the spine Bookvault's own calculator gives (POST /v4/title/calculate, nothing saved:
134 colour pages, White 80gsm Bond, Cover Board, matte: spine 7.37 mm, cover 391 x 252 mm). The art is the same: back,
spine and front; the back keeps its empty barcode area.
"""
import argparse, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "lab" / "experiments" / "44-designer-print-cover"))
import make_print_cover as kdp  # noqa: E402


def main():
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--pages", type=int, default=134)
    a.add_argument("--spine", type=float, default=7.37, help="mm, from Bookvault's calculator")
    o = a.parse_args()
    kdp.B, kdp.TRW, kdp.TRH = 3.0, 189.0, 246.0  # Bookvault: 3 mm bleed, the trim in whole millimetres
    kdp.cover_size.PER_PAGE["bookvault"] = o.spine / kdp.IN / o.pages
    svg, pages, sw, TW, TH, size = kdp.full_cover(o.pages, "bookvault")
    name = f"bookvault-cover-{pages}-white80"
    (HERE / f"{name}.svg").write_text(svg)
    w_in, h_in = TW / kdp.IN, TH / kdp.IN
    kdp.render(HERE / f"{name}.svg", w_in, h_in, pdf=HERE / f"{name}.pdf")
    kdp.exact_box(HERE / f"{name}.pdf", w_in, h_in)
    flatten(HERE / f"{name}.pdf", HERE / f"{name}.svg", TW, TH)
    guides = kdp.guides(svg, sw, TW, TH).replace("KDP barcode area", "barcode area")
    (HERE / f"{name}-guides.svg").write_text(guides)
    kdp.render(HERE / f"{name}-guides.svg", w_in, h_in, png=HERE / f"{name}-guides-preview.png", png_px=1800)
    print(f"written {name}.pdf ({TW:.2f} x {TH:.2f} mm; spine {sw:.2f} mm, spine text {size:.2f} mm)")



def flatten(pdf_path, svg_path, w_mm, h_mm, dpi=450):
    """Bookvault's checker reads Chromium's Type 3 fonts as unembedded ('Unknown', 1 December 2026): the cover is drawn
    again as one 450 dpi image (JPEG at quality 95) on a page of the exact size, so it carries no font at all."""
    from PIL import Image
    png = pdf_path.with_suffix(".png")
    kdp.render(svg_path, w_mm / kdp.IN, h_mm / kdp.IN, png=png, png_px=round(w_mm / kdp.IN * dpi))
    im = Image.open(png).convert("RGB")
    # Pillow writes an image-only PDF (no font resource); its page is the image at this resolution, then set exactly
    im.save(pdf_path, "PDF", resolution=im.size[0] / (w_mm / kdp.IN), quality=95)
    kdp.exact_box(pdf_path, w_mm / kdp.IN, h_mm / kdp.IN)
    png.unlink()


if __name__ == "__main__":
    main()
