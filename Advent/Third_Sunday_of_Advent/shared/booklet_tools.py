"""Helpers shared by the make_booklet.py scripts of every booklet.

Everything is done with pypdf, so the output PDFs keep the document metadata (title,
author, ...) and the hyperlinks of the LuaLaTeX PDF, moved along with the pages.
"""
import subprocess
from pypdf import PdfWriter, PageObject, Transformation
from pypdf.generic import ArrayObject, DictionaryObject, FloatObject, NameObject

LETTER_W, LETTER_H = 11 * 72, 8.5 * 72   # landscape sheet, pt


def run(*cmd):
    """Run a build command quietly; stop on failure."""
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def new_writer(reader):
    """A PdfWriter carrying over the document metadata of reader."""
    writer = PdfWriter()
    info = {k: v for k, v in (reader.metadata or {}).items() if k != "/Trapped"}
    if info:
        writer.add_metadata(info)
    return writer


def _links(page, ctm):
    """The link annotations of page, their rectangles moved by ctm (a, b, c, d, e, f)."""
    a, b, c, d, e, f = ctm
    out = []
    for ref in page.get("/Annots") or []:
        annot = ref.get_object()
        if annot.get("/Subtype") != "/Link" or "/A" not in annot:
            continue
        action = annot["/A"].get_object()
        if action.get("/S") != "/URI":
            continue
        x1, y1, x2, y2 = (float(v) for v in annot["/Rect"])
        pts = [(a * x + c * y + e, b * x + d * y + f) for x in (x1, x2) for y in (y1, y2)]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        new = DictionaryObject()
        for key, val in annot.items():
            if key not in ("/P", "/Parent", "/Popup", "/Rect", "/A"):
                new[NameObject(key)] = val
        new[NameObject("/Rect")] = ArrayObject(
            FloatObject(v) for v in (min(xs), min(ys), max(xs), max(ys)))
        uri = DictionaryObject()
        for key, val in action.items():
            uri[NameObject(key)] = val
        new[NameObject("/A")] = uri
        out.append(new)
    return out


def place(dst, src, transformation=None):
    """Draw src onto dst (optionally scaled/moved), links included."""
    t = transformation or Transformation()
    links = _links(src, t.ctm)
    clean = PageObject.create_blank_page(width=src.mediabox.width, height=src.mediabox.height)
    clean.merge_page(src)            # contents and resources only
    if "/Annots" in clean:
        del clean["/Annots"]
    dst.merge_transformed_page(clean, t)
    if links:
        if "/Annots" not in dst:
            dst[NameObject("/Annots")] = ArrayObject()
        dst["/Annots"].extend(links)


def impose(pages, out_name, reader):
    """Impose half-letter pages 2-up on letter landscape for saddle stitching.

    Blank pages are inserted before the last page until the count is a multiple of 4,
    so the last page always lands on the back cover. Back sides are turned 180 deg for
    long-edge duplex. Metadata comes from reader. Returns the number of blank pages added.
    """
    pages = list(pages)
    pad = (-len(pages)) % 4
    seq = pages[:-1] + [None] * pad + pages[-1:]   # None = blank page
    n = len(seq)
    half = LETTER_W / 2
    out = new_writer(reader)
    for k in range(n // 4):
        # one sheet: front = (last, first), back = (second, second-to-last), inwards
        for back, (left, right) in enumerate(((n - 1 - 2 * k, 2 * k), (2 * k + 1, n - 2 - 2 * k))):
            side = PageObject.create_blank_page(width=LETTER_W, height=LETTER_H)
            for i, x in ((left, 0), (right, half)):
                p = seq[i]
                if p is not None:
                    w, h = float(p.mediabox.width), float(p.mediabox.height)
                    s = min(half / w, LETTER_H / h)
                    place(side, p, Transformation().scale(s).translate(
                        x + (half - s * w) / 2, (LETTER_H - s * h) / 2))
            if back:
                side.rotate(180)   # back sides upside down, for long-edge duplex
            out.add_page(side)
    with open(out_name, "wb") as fh:
        out.write(fh)
    return pad
