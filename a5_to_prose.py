import argparse
from pathlib import Path
from pypdf import PdfWriter
from pypdf.generic import RectangleObject

PT_PER_MM = 72 / 25.4


def convert(source, destination):
    source, destination = Path(source), Path(destination)
    if source.resolve() == destination.resolve():
        raise ValueError('Input and output must be different files.')

    writer = PdfWriter(clone_from=source)
    target_w = 135 * PT_PER_MM
    target_h = 210 * PT_PER_MM

    for number, page in enumerate(writer.pages, start=1):
        media = page.mediabox
        width, height = float(media.width), float(media.height)
        if (page.rotation % 360 != 0 or float(page.user_unit) != 1
                or abs(width / PT_PER_MM - 148) > 1
                or abs(height / PT_PER_MM - 210) > 1):
            raise ValueError(f'Page {number} is not a standard portrait A5 page.')

        x = float(media.left) + (width - target_w) / 2
        y = float(media.bottom) + (height - target_h) / 2
        bounds = (x, y, x + target_w, y + target_h)

        # Change page boundaries, not the text or graphics.
        for name in ('mediabox', 'cropbox', 'trimbox', 'bleedbox', 'artbox'):
            setattr(page, name, RectangleObject(bounds))

    writer.write(destination)
    print(f'Saved {len(writer.pages)} pages at 135 x 210 mm: {destination}')

# python a5_to_prose.py input.pdf output.pdf
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Crop A5 PDF to 135 x 210 mm.')
    parser.add_argument('source', help='Input A5 PDF')
    parser.add_argument('destination', help='Output PDF')
    args = parser.parse_args()
    convert(args.source, args.destination)
