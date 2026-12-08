"""Build the faithful's booklet (text only, psalter style) and its print version.

The pages are print-safe at 100% / "Actual size": the red frame sits 0.2in (5 mm, the
printer's safe margin) from every edge, and the cover and back page keep 0.5in margins.

Writes NAME.pdf (one 5.5x8.5in page per page, from LuaLaTeX) and NAME_booklet.pdf
(imposed 2-up on letter, back sides turned for long-edge duplex). Blank pages are inserted
before the last page until the count is a multiple of 4, so the last page always lands on
the back cover. The PDFs keep the metadata and hyperlinks set in NAME.tex.

Usage: python3 make_booklet.py   (text only, no chant: the build takes well under a minute)
"""
import os, sys
from pypdf import PdfReader

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))
from booklet_tools import run, impose

NAME = "vespers_avent2_faithful"   # the main .tex file, without .tex

os.chdir(os.path.dirname(os.path.abspath(__file__)))
run("latexmk", "-lualatex", "-interaction=nonstopmode", NAME + ".tex")

reader = PdfReader(NAME + ".pdf")
n = len(reader.pages)
pad = impose(reader.pages, NAME + "_booklet.pdf", reader)
print(f"{n} pages + {pad} blank -> {NAME}.pdf, {NAME}_booklet.pdf")
