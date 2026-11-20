
from pypdf import PdfWriter, Transformation

INPUT = "/Users/shaharsol/Downloads/book.pdf"
OUTPUT = "/Users/shaharsol/Downloads/book_mirrored.pdf"

# Desired margins in millimeters
INNER_MARGIN_MM = 25
OUTER_MARGIN_MM = 15

# True for Hebrew/Arabic books
RTL_BOOK = True

# Constants
POINTS_PER_INCH = 72
MM_PER_INCH = 25.4
MARGINS_PER_PAGE = 2
PAGES_PER_SPREAD = 2

# Calculate shift
margin_difference_mm = INNER_MARGIN_MM - OUTER_MARGIN_MM
shift_mm = margin_difference_mm / MARGINS_PER_PAGE
shift_points = shift_mm * POINTS_PER_INCH / MM_PER_INCH

# Clone the PDF into the writer
writer = PdfWriter(clone_from=INPUT)

for page_index, page in enumerate(writer.pages):
    is_odd_page = page_index % PAGES_PER_SPREAD == 0

    # LTR: odd pages shift right, even pages left
    direction = 1 if is_odd_page else -1

    if RTL_BOOK:
        direction *= -1

    page.add_transformation(
        Transformation().translate(
            tx=direction * shift_points,
            ty=0
        )
    )

writer.write(OUTPUT)

print(f"Saved {OUTPUT}")

