# SYNTH LAB

**A hands-on manual for kids (and anyone new to synths) for the M-VAVE FM-1 running the [SHRUB](https://shrub.audio) firmware.**

SHRUB is a stripped-down version of Serum for the FM-1, by Steve Duda (Xfer). This book takes you from installing it to designing your own sounds: presets, oscillators, the filter, envelopes, LFOs, the matrix, macros, the effects rack, scales, one-finger chords, the arp, the motion sequencer and the drum machine. It ends with seven **sound recipes** built from INIT (supersaw, wobble bass, pluck, dreamy pad, acid line, pumping chords and an arp machine), six drum beats for the styles Serum is known for (dubstep, future bass, drum & bass, big room, trap, house), a fix-it page and a cheat sheet.

Every page has a drawing of the FM-1 with numbered, colour-coded dots, like a LEGO instruction book.

Written for **SHRUB 1.55**, the version the installer and the site's emulator run (the Operation Guide 1.0 covers 1.54 and doesn't document the drums yet; those pages come from the emulator). See [`SHRUB_VERSION`](SHRUB_VERSION).

> ⚠️ The steps follow the SHRUB Operation Guide, but they have not been checked on a real FM-1 yet, and the recipes' numbers are starting points. If a step doesn't work on yours, please [open an issue](../../issues/new?template=wrong-step.md) with the page number and your SHRUB version.

## How it's made

The book is generated from plain text, so anyone can fix a step, add a recipe or translate it.

```
content/en/          the words and steps, one YAML file per part (this is what you edit)
  strings.yaml       labels used on many pages (part names, TAP/HOLD, MISSION…)
  00-front.yaml … 06-help.yaml
synthlab/            the builder (Python): YAML → HTML → PDF
  panel.py           the FM-1 drawing and its numbered dots
theme/               style.css and fonts (OFL)
tools/
  fetch_assets.py    downloads SHRUB's screen images from shrub.audio
  check_translation.py  checks a translation matches the English structure
```

## Build it yourself

Needs Python 3.10+.

```sh
python3 -m venv .venv
source .venv/bin/activate               # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium   # the browser used to make the PDF
python tools/fetch_assets.py            # SHRUB screen images -> assets/shrub/
python -m synthlab                      # -> dist/synthlab-en.html and dist/synthlab-en.pdf
```

If you already have Chrome or Chromium, skip the `playwright install` step and point `BEATLAB_CHROME` at its binary.

`python -m synthlab en --html-only` skips the PDF and is much faster: open `dist/synthlab-en.html` in Chrome to preview.

## Contributing

Fixes, new recipes and translations are welcome. See **[CONTRIBUTING.md](CONTRIBUTING.md)** for the text format, the page blocks and how to point at controls on the FM-1 drawing.

## Credits and licences

- Text and illustrations: [CC BY-SA 4.0](LICENSE-content.md). Builder code: [MIT](LICENSE). Both adapted from [BEAT LAB](https://github.com/mateusz-michalik/beatlab-fm1).
- SHRUB is free firmware © 2026 Xfer Inc., all rights reserved. Its screen images are not stored here; `tools/fetch_assets.py` downloads them from shrub.audio at build time.
- Fonts: Fredoka, Poppins and Space Mono, all under the SIL Open Font License (see `theme/fonts/`).
- Serum is a trademark of Xfer Records. M-VAVE and FM-1 are trademarks of their owners. This project isn't affiliated with Xfer or M-VAVE.
