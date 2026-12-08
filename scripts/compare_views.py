"""Make a reference/baseline/model contact sheet, using a single pixel window."""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps


def make_locator(reference, crop):
    preview = reference.copy()
    preview.thumbnail((640, 360), Image.Resampling.LANCZOS)
    scale_x = preview.width / reference.width
    scale_y = preview.height / reference.height
    left, top, right, bottom = crop
    box = (int(left * scale_x), int(top * scale_y),
           max(int(left * scale_x), round(right * scale_x) - 1),
           max(int(top * scale_y), round(bottom * scale_y) - 1))
    draw = ImageDraw.Draw(preview)
    stroke = min(3, (box[2] - box[0]) // 2 + 1, (box[3] - box[1]) // 2 + 1)
    draw.rectangle(box, outline=(255, 202, 58), width=stroke)
    return preview


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("model", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--before", type=Path, help="Optional earlier render from the same camera")
    parser.add_argument("--crop", type=int, nargs=4, metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"))
    parser.add_argument("--show-region", action="store_true",
                        help="Show the full reference with the crop outlined above the tiles")
    parser.add_argument("--align-resolution", action="store_true",
                        help="Match the reference resolution for already aligned, same-aspect images")
    args = parser.parse_args()
    if args.show_region and not args.crop:
        parser.error("--show-region requires --crop.")
    sources = [("Reference", args.reference)]
    if args.before:
        sources.append(("Before", args.before))
    sources.append(("Model", args.model))
    if args.output.resolve() in {path.resolve() for _, path in sources}:
        parser.error("Choose an output path distinct from the source images.")
    if args.output.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
        parser.error("Use a .png or .jpg output.")
    tiles = []
    locator = None
    size = None
    for label, path in sources:
        with Image.open(path) as src:
            img = ImageOps.exif_transpose(src).convert("RGB")
        if size is None:
            size = img.size
        elif img.size != size:
            width, height = size
            expected_height = img.width * height / width
            if not args.align_resolution or abs(img.height - expected_height) > 1:
                parser.error(f"{label} is {img.size}, expected {size}. Check framing and aspect ratio.")
            img = img.resize(size, Image.Resampling.LANCZOS)
        if args.crop:
            left, top, right, bottom = args.crop
            if not (0 <= left < right <= img.width and 0 <= top < bottom <= img.height):
                parser.error("Crop is outside the reference image or empty.")
            if args.show_region and label == "Reference":
                locator = make_locator(img, args.crop)
            img = img.crop((left, top, right, bottom))
        tiles.append((label, img))
    width, height = tiles[0][1].size
    gap, header = 8, 28
    row_width = (width + gap) * len(tiles) - gap
    row_top = header + locator.height + gap if locator is not None else 0
    sheet_width = max(row_width, locator.width) if locator is not None else row_width
    sheet = Image.new("RGB", (sheet_width, row_top + header + height), (37, 37, 37))
    draw = ImageDraw.Draw(sheet)
    if locator is not None:
        draw.text((4, 7), "Reference overview", fill=(245, 245, 245))
        sheet.paste(locator, (0, header))
    for index, (label, img) in enumerate(tiles):
        x = index * (width + gap)
        draw.text((x + 4, row_top + 7), label, fill=(245, 245, 245))
        sheet.paste(img, (x, row_top + header))
    opts = {"quality": 94, "subsampling": 0} if args.output.suffix.lower() != ".png" else {}
    sheet.save(args.output, **opts)


if __name__ == "__main__":
    main()
