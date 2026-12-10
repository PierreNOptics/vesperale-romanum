"""Make the print versions of the singers' booklet, safe to print at 100% / "Actual size".

Every page gets the same white BORDER on all four sides (fold side included), so after
folding each page sits centred on its half sheet.

Writes NAME_print.pdf (one 5.5x8.5in page per page) and NAME_booklet.pdf (imposed 2-up on
letter, back sides turned for long-edge duplex). Blank pages are inserted before the last
page until the count is a multiple of 4. Both keep the metadata and hyperlinks set in
NAME.tex. NAME.pdf itself (the on-screen version) is built with: latexmk -lualatex NAME.tex

Usage: python3 make_booklet.py   (rebuilds the frame-less pages and the frame first;
                                  after a text change that build takes several minutes)
"""
import os, sys
from pypdf import PdfReader, PageObject, Transformation

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from booklet_tools import run, impose, new_writer, place

NAME = "vespers_avent3"          # the main .tex file, without .tex
BORDER_IN = 0.2                  # white on every side, inches: office printers cannot print the outer ~4-5 mm
W_IN, H_IN = 5.5, 8.5
SCALE = (W_IN - 2 * BORDER_IN) / W_IN   # contents and frame ornaments shrink by this much

os.chdir(os.path.dirname(os.path.abspath(__file__)))
run("latexmk", "-lualatex", "-interaction=nonstopmode", "-jobname=" + NAME + "_content",
    r"-usepretex=\def\noframe{}", NAME + ".tex")
content = PdfReader(NAME + "_content.pdf")
n = len(content.pages)
pre = r"\def\border{%gin}\def\framescale{%.4f}\def\npages{%d}" % (BORDER_IN, SCALE, n)
# -g: always rebuild, since latexmk does not notice a changed BORDER_IN (it is not in a file)
run("latexmk", "-g", "-lualatex", "-interaction=nonstopmode", "-usepretex=" + pre, "print_frame.tex")

frame = PdfReader("print_frame.pdf").pages
W, H = W_IN * 72, H_IN * 72
dx, dy = (W - SCALE * W) / 2, (H - SCALE * H) / 2

single = new_writer(content)
for c, f in zip(content.pages, frame):
    page = PageObject.create_blank_page(width=W, height=H)
    place(page, c, Transformation().scale(SCALE).translate(dx, dy))
    if c.extract_text().strip():
        page.merge_page(f)   # no frame on a blank page
    single.add_page(page)
with open(NAME + "_print.pdf", "wb") as fh:
    single.write(fh)

pad = impose(single.pages, NAME + "_booklet.pdf", content)

print(f"border {BORDER_IN}in, scale {SCALE:.3f}; {n} pages + {pad} blank -> "
      f"{NAME}_print.pdf, {NAME}_booklet.pdf")
