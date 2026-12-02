#!/usr/bin/env python3
"""Fetch the SHRUB screen images used in the manual into assets/shrub/.

They come from shrub.audio. SHRUB and its images are (c) Xfer Inc., all rights reserved,
so they are not committed here: this script downloads them at build time.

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


def main():
    os.makedirs(OUT, exist_ok=True)
    items = {n: f'/art/screens/{n}.png' for n in SCREENS} | OTHER
    for name, path in items.items():
        im = get(path)
        im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
        im.save(os.path.join(OUT, name + '.png'))
    print(f'{len(items)} images -> {os.path.relpath(OUT, ROOT)}/')


if __name__ == '__main__':
    main()
