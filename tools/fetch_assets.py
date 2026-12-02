#!/usr/bin/env python3
"""Fetch the SHRUB screen images used in the manual into assets/shrub/.

They come from shrub.audio. SHRUB and its images are (c) Xfer Inc., all rights reserved,
so they are not committed here: this script downloads them at build time. The drum screens
aren't published as images, so they are captured from the site's own emulator (shrub.audio/play).

    python tools/fetch_assets.py
"""
import io, os, urllib.request
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'shrub')
SITE = 'https://shrub.audio'
SCREENS = ['presets', 'save', 'wavetables-in-3d', 'serum-2-filters', 'serum-envelopes', 'lfos', 'fx-rack',
           'distortion', 'chorus', 'delay', 'compressor', 'reverb', 'scales', 'algo-arp', 'motion-sequencer']
OTHER = {'title': '/art/title.png', 'tree': '/art/tree.png', 'installer': '/guide/img/installer.png',
         'editor-osc': '/guide/img/editor-osc.png'}


def get(path):
    req = urllib.request.Request(SITE + path, headers={'User-Agent': 'synthlab-build'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return Image.open(io.BytesIO(r.read()))


def capture_drums():
    """Drive shrub.audio/play like a user (computer keys 1-0 are the buttons, A W S E D... the keys)."""
    from playwright.sync_api import sync_playwright
    chrome = os.environ.get('BEATLAB_CHROME')
    clip = {'x': 500, 'y': 75, 'width': 540, 'height': 540}  # the screen, in the page's 1600x1000 layout
    with sync_playwright() as p:
        b = p.chromium.launch(**({'executable_path': chrome} if chrome else {}))
        pg = b.new_page(viewport={'width': 1600, 'height': 1000})
        pg.goto(SITE + '/play', wait_until='networkidle', timeout=60000)
        pg.get_by_role('button', name='Start', exact=True).first.click()
        pg.wait_for_timeout(6000)
        k = pg.keyboard

        def shot(name):
            pg.wait_for_timeout(700)
            pg.screenshot(path=os.path.join(OUT, name + '.png'), clip=clip)

        def seq_home():  # hold SEQ (0), press HOME (7)
            k.down('0'); pg.wait_for_timeout(250); k.press('7'); pg.wait_for_timeout(250); k.up('0')

        seq_home()
        for key in 'agl':      # KICK 1 on steps 5, 9 and 13
            k.press(key); pg.wait_for_timeout(150)
        shot('drums-xox')
        k.down('g'); pg.wait_for_timeout(300)   # hold step 9 and turn KNOB 1: a step lock
        pg.mouse.move(1107, 177); pg.mouse.wheel(0, -400); shot('drums-lock'); k.up('g')
        k.down('0'); shot('drums-seq'); k.up('0')   # SEQ held on the drum page
        seq_home(); shot('drums-pads')
        b.close()
    return 4


def main():
    os.makedirs(OUT, exist_ok=True)
    items = {n: f'/art/screens/{n}.png' for n in SCREENS} | OTHER
    for name, path in items.items():
        im = get(path)
        im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
        im.save(os.path.join(OUT, name + '.png'))
    n = len(items) + capture_drums()
    print(f'{n} images -> {os.path.relpath(OUT, ROOT)}/')


if __name__ == '__main__':
    main()
