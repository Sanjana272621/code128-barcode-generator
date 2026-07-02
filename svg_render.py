from lookup import lookup_width
from encode import construct_barcode

MODULE_WIDTH = 3
BAR_HEIGHT = 80
QUIET_ZONE = 20
VERTICAL_GAP = 30


def draw_barcode(svg, values, y):
    x = QUIET_ZONE

    for value in values:

        pattern = lookup_width[value]

        black = True

        for digit in pattern:

            width = int(digit) * MODULE_WIDTH

            if black:
                svg.append(
                    f'<rect '
                    f'x="{x}" '
                    f'y="{y}" '
                    f'width="{width}" '
                    f'height="{BAR_HEIGHT}" '
                    f'fill="black"/>'
                )

            x += width
            black = not black

    return x


def render_svg_string(barcodes, filename="barcode_corrected.svg"):

    # Determine page width
    max_width = 0

    for values in barcodes:
        modules = 0
        for value in values:
            modules += sum(int(i) for i in lookup_width[value])

        width = modules * MODULE_WIDTH + QUIET_ZONE * 2

        max_width = max(max_width, width)

    page_height = (
        len(barcodes) * (BAR_HEIGHT + VERTICAL_GAP)
        + QUIET_ZONE
    )

    svg = []

    svg.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{max_width}" '
        f'height="{page_height}">'
    )

    y = QUIET_ZONE

    for values in barcodes:
        draw_barcode(svg, values, y)
        y += BAR_HEIGHT + VERTICAL_GAP

    svg.append("</svg>")

    return "\n".join(svg)
    # with open(filename, "w", encoding="utf-8") as f:
    #     f.write("\n".join(svg))


barcodes = [
    construct_barcode("shivanagu", "B"),
    construct_barcode("sanjana", "B"),
    construct_barcode("BPL MEDICAL", "A"),
    construct_barcode("Barcodes!", "B"),
    construct_barcode("123456789", "C"),
    construct_barcode("HELLO WORLD", "B"),
]

render_svg_string(barcodes)
