# Vesperale Romanum

*Traditional Latin Vespers booklets, with Gregorian chant and English translation.*

Printable booklets for sung Vespers in the traditional Roman rite, Latin with English
alongside. They are typeset with LuaLaTeX,
with the Gregorian chant engraved by [Gregorio](https://gregorio-project.github.io/), and come
out as half-letter pages imposed for saddle-stitch printing on an ordinary office printer.

Booklets are grouped by liturgical season (`Advent/`, ...), with one folder per Sunday or
feast; inside it, two booklets share one `shared/` folder:

- **Vespers_cantores**: for the singers, with the full chant (antiphons, psalm tones, hymn,
  Magnificat), pointed psalms (accented syllables in bold, preparatory ones in italic) and
  the English beside the Latin;
- **Vespers_faithful**: for the congregation, text only in a two-column psalter style.

Ready-to-print PDFs are in each booklet folder: `*_booklet.pdf` is imposed two pages per
letter sheet, `*_print.pdf` / `vespers_*.pdf` have one page per page.

## How to print a booklet

No software is needed: open the `*_booklet.pdf` of the booklet you want
(for example `Advent/Second_Sunday_of_Advent/Vespers_cantores/vespers_avent2_booklet.pdf`).
The pages are already in the right order and orientation.

1. **Paper:** US Letter (8.5 × 11 in), loaded normally.
2. **Size:** print at **100 % / "Actual size"**. Turn off "Fit to page", "Shrink" and
   "Booklet" options in the print dialog; the PDF is already laid out as a booklet, with a
   white margin the printer can handle. On A4 paper, choose "Fit to page" instead.
3. **Double-sided:** turn on two-sided printing and choose **flip on the long edge**.
   (If your printer cannot print double-sided, print the odd pages, put the stack back
   in the tray, and print the even pages.)
4. **Fold:** keep the sheets in the order they come out, and fold the whole stack in half
   (the first sheet, with the cover, on the outside).
5. **Bind:** put two staples along the fold (a long-reach stapler makes it easy), or simply
   leave the sheets folded.

Print one copy first to check the page order, then print the rest.

Available so far:

- Advent: Second and Third Sundays of Advent.

```
Advent/
├── Second_Sunday_of_Advent/
│   ├── shared/                  used by both booklets
│   │   ├── images/              cover (kingdavid.png), back page (missal_assumption.png, emblem_papacy.png)
│   │   ├── macros.tex           red colour, Zallman, versicle/response signs, image path
│   │   ├── cover.tex            cover title, ornaments, picture, "Please leave the booklet…"
│   │   ├── back_page.tex        engraving, papal emblem, credits ("Made on \madeon")
│   │   └── booklet_tools.py     padding to a multiple of 4 + 2-up imposition (keeps metadata and links)
│   ├── Vespers_cantores/        singers' booklet: chant (Gregorio .gabc), pointed psalms, English beside
│   │   ├── vespers_avent2.tex, imports.tex, print_frame.tex, make_booklet.py, ornament_img.png
│   │   └── Dia/ Ps1–Ps5/ Hym/ Mag/ Ben/   one folder per office part (.gabc + .tex)
│   └── Vespers_faithful/        faithful's booklet: text only, psalter style
│       └── vespers_avent2_faithful.tex, ps1–ps5.tex, mag.tex, make_booklet.py
└── Third_Sunday_of_Advent/      same layout (vespers_avent3…)
```

## Building (LuaLaTeX, with EB Garamond, Zallman and gregoriotex installed; Python with pypdf)

Singers' booklet (about 7–10 minutes the first time, while Gregorio compiles the chant):

```bash
cd Advent/Second_Sunday_of_Advent/Vespers_cantores
latexmk -lualatex vespers_avent2.tex     # vespers_avent2.pdf, the on-screen version
python3 make_booklet.py                  # vespers_avent2_print.pdf and vespers_avent2_booklet.pdf
```

Faithful's booklet (under a minute):

```bash
cd Advent/Second_Sunday_of_Advent/Vespers_faithful
python3 make_booklet.py                  # vespers_avent2_faithful.pdf and vespers_avent2_faithful_booklet.pdf
```

Then print the `_booklet.pdf` as described in "How to print a booklet" above.

## Adding a Sunday

Copy `Advent/Second_Sunday_of_Advent/` into the folder of its season, under a name in English
(for example `Advent/Third_Sunday_of_Advent/`, or `Lent/First_Sunday_of_Lent/` for a new season),
then change the texts, chants, the cover title in `shared/cover.tex`, the cover picture, and
`\madeon` in each booklet. Keep the paths relative (`../shared/...`) so each folder builds on its own.

## Contributing

Contributions are welcome: a new Sunday or feast, corrections to texts, pointing or chant,
or improvements to the layout and scripts. Fork the repository, add or change a folder, check
that both booklets build and that the page count is a multiple of 4, and open a pull request
with the rebuilt PDFs. Every pull request is reviewed, and merged only once the maintainer
approves it. Please report mistakes in the texts or chant as issues.

Conventions: texts and translations follow [Divinum Officium](https://github.com/DivinumOfficium/divinum-officium);
commemorations are left out; chant follows the *Liber Usualis*
(Solesmes, 1961); file and folder names are in English.

## Sources

- Latin texts and English (Douay-Rheims) translations: [Divinum Officium](https://www.divinumofficium.com/).
- Chant: [GregoBase](https://gregobase.selapa.net/), after the *Liber Usualis* (Solesmes, 1961),
  split and arranged for these booklets; psalm tones transcribed for them.
- Layout inspired by the *Missel vespéral grégorien* (Éditions Sainte-Madeleine).
- Images: engravings from old liturgical books, and the papal emblem from Wikimedia Commons,
  all believed to be in the public domain. If you hold rights to one of them, please open an issue.
- Fonts (not included): EB Garamond, Zallman Caps, and Gregorio's Greciliae.

## License

**Free to use and print.** Anyone may download, print and hand out these booklets, for
personal prayer, a parish, a chapel, a school, a monastery or a religious community, in any
number of copies, without asking. Please keep the credits on the back page.

- Booklet content prepared for this project (layout, chant arrangements, psalm pointing, PDFs):
  [CC BY-SA 4.0](LICENSE-CONTENT). You may also adapt the booklets (another feast, your own
  cover, your community's name); if you share an adapted version, credit this project and
  share it under the same license.
- Scripts and LaTeX code: [MIT](LICENSE).
- The liturgical texts, translations and images are not covered by these licenses; the
  licenses cover only the work added here.
