# Vesperale Romanum

*Traditional Latin Vespers booklets, with Gregorian chant and English translation.*

Printable booklets for sung Vespers in the traditional Roman rite, Latin with English
alongside. They are typeset with LuaLaTeX,
with the Gregorian chant engraved by [Gregorio](https://gregorio-project.github.io/), and come
out as half-letter pages imposed for saddle-stitch printing on an ordinary office printer.

Each Sunday or feast has its own folder; inside it, two booklets share one `shared/` folder:

- **Vespers_cantores**: for the singers, with the full chant (antiphons, psalm tones, hymn,
  Magnificat), pointed psalms (accented syllables in bold, preparatory ones in italic) and
  the English beside the Latin;
- **Vespers_faithful**: for the congregation, text only in a two-column psalter style.

Ready-to-print PDFs are in each booklet folder: `*_booklet.pdf` is imposed two pages per
letter sheet, `*_print.pdf` / `vespers_*.pdf` have one page per page.

Available so far: Second Sunday of Advent.

```
Second_Sunday_of_Advent/
├── shared/                  used by both booklets
│   ├── images/              cover (kingdavid.png), back page (missal_assumption.png, emblem_papacy.png)
│   ├── macros.tex           red colour, Zallman, versicle/response signs, image path
│   ├── cover.tex            cover title, ornaments, picture, "Please leave the booklet…"
│   ├── back_page.tex        engraving, papal emblem, credits ("Made on \madeon")
│   └── booklet_tools.py     padding to a multiple of 4 + 2-up imposition (keeps metadata and links)
├── Vespers_cantores/        singers' booklet: chant (Gregorio .gabc), pointed psalms, English beside
│   ├── vespers_avent2.tex, imports.tex, print_frame.tex, make_booklet.py, ornament_img.png
│   └── Dia/ Ps1–Ps5/ Hym/ Mag/ Ben/   one folder per office part (.gabc + .tex)
└── Vespers_faithful/        faithful's booklet: text only, psalter style
    └── vespers_avent2_faithful.tex, ps1–ps5.tex, mag.tex, make_booklet.py
```

## Building (LuaLaTeX, with EB Garamond, Zallman and gregoriotex installed; Python with pypdf)

Singers' booklet (about 7–10 minutes the first time, while Gregorio compiles the chant):

```bash
cd Second_Sunday_of_Advent/Vespers_cantores
latexmk -lualatex vespers_avent2.tex     # vespers_avent2.pdf, the on-screen version
python3 make_booklet.py                  # vespers_avent2_print.pdf and vespers_avent2_booklet.pdf
```

Faithful's booklet (under a minute):

```bash
cd Second_Sunday_of_Advent/Vespers_faithful
python3 make_booklet.py                  # vespers_avent2_faithful.pdf and vespers_avent2_faithful_booklet.pdf
```

Print the `_booklet.pdf` files at 100 % ("Actual size"), double-sided, flipping on the long edge.

## Adding a Sunday

Copy `Second_Sunday_of_Advent/` to a new folder named in English (for example `Third_Sunday_of_Advent/`),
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

- Scripts and LaTeX code: [MIT](LICENSE).
- Booklet content prepared for this project (layout, chant arrangements, psalm pointing, PDFs):
  [CC BY-SA 4.0](LICENSE-CONTENT). You may print, share and adapt the booklets, also for your
  own parish, as long as you credit the source and share your changes under the same license.
- The liturgical texts, translations and images are not covered by these licenses; the
  licenses cover only the work added here.
