#!/usr/bin/env python3
"""Check shrub.audio/guide for a new firmware version or changed sections.

    python tools/check_guide.py --previous .guide-cache/guide.txt --save .guide-cache/guide.txt --report report.md

Prints CHANGED or UNCHANGED. On a change, writes a Markdown report that names the firmware
version and the guide sections that were added, removed or edited (headings and line counts
only: the guide is (c) Xfer, so no guide text goes into the public issue).
"""
import argparse, difflib, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'https://shrub.audio/guide/'


def guide_text(html):
    t = re.sub(r'(?s)<(script|style).*?</\1>', '', html)
    t = re.sub(r'<(h[1-4])[^>]*>', r'\n\n## ', t)
    t = re.sub(r'<(br|p|li|tr|div)[^>]*>', '\n', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = re.sub(r'[ \t]+', ' ', t)
    return '\n'.join(l.strip() for l in t.splitlines() if l.strip()) + '\n'


def version(text):
    m = re.search(r'Firmware V(\d+(?:\.\d+)*)', text)
    return m.group(1) if m else None


def sections(text):
    out, name = {}, '(start)'
    for line in text.splitlines():
        if line.startswith('## '):
            name = line[3:].strip() or name
            while name in out:      # headings that repeat (e.g. "Page 2") stay apart
                name += ' ·'
            out[name] = []
        else:
            out.setdefault(name, []).append(line)
    return out


def report(old, new, book_version):
    lines, nv = [], version(new)
    lines.append(f'The SHRUB Operation Guide ({URL}) changed.\n')
    lines.append(f'- Firmware in the guide: **{nv}**' + (f' (was {version(old)})' if old and version(old) != nv else ''))
    lines.append(f'- This book is written for: **{book_version}**\n')
    if old is None:
        lines.append('No earlier copy of the guide was cached, so only the version is compared this time.\n')
    else:
        a, b = sections(old), sections(new)
        added = [s for s in b if s not in a]
        removed = [s for s in a if s not in b]
        edited = []
        for s in b:
            if s in a and a[s] != b[s]:
                d = list(difflib.unified_diff(a[s], b[s], lineterm='', n=0))
                n = sum(1 for x in d if x[:1] in '+-' and x[:3] not in ('+++', '---'))
                edited.append((s, n))
        for title, items in (('New sections', added), ('Removed sections', removed)):
            if items:
                lines.append(f'**{title}:**\n' + '\n'.join(f'- {s}' for s in items) + '\n')
        if edited:
            lines.append('**Edited sections** (changed lines):\n' + '\n'.join(f'- {s} ({n})' for s, n in edited) + '\n')
    lines.append(('Next: read the guide' if old is None else 'Next: read those sections in the guide') + ', update `content/en/*.yaml` and `SHRUB_VERSION` '
                 '(see CONTRIBUTING, "When SHRUB releases a new version"), then close this issue.')
    return '\n'.join(lines) + '\n'


def self_test():
    old = 'Firmware V1.0 for the FM-1\n## A\none\n## B\ntwo\n'
    new = 'Firmware V1.1 for the FM-1\n## A\none!\n## C\nthree\n'
    r = report(old, new, '1.0')
    assert '**1.1** (was 1.0)' in r and '- C' in r and '- B' in r and '- A (2)' in r, r
    assert 'three' not in r and 'one!' not in r, 'guide text must not leak into the report'
    print('self-test OK')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--previous'); ap.add_argument('--save'); ap.add_argument('--report')
    ap.add_argument('--html', help='read the guide from a file instead of the site')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.html:
        html = open(a.html, encoding='utf-8', errors='replace').read()
    else:
        req = urllib.request.Request(URL, headers={'User-Agent': 'synthlab-guide-check'})
        with urllib.request.urlopen(req, timeout=30) as r:
            html = r.read().decode('utf-8', 'replace')
    new = guide_text(html)
    if not version(new):
        sys.exit('could not find "Firmware V…" in the guide: the page layout may have changed')
    old = open(a.previous, encoding='utf-8').read() if a.previous and os.path.exists(a.previous) else None
    vals = dict(l.split('=', 1) for l in open(os.path.join(ROOT, 'SHRUB_VERSION')).read().split() if '=' in l)
    book = vals.get('version')
    # report each change once: against the last copy seen, or (first run) against the book's version
    changed = old != new if old is not None else version(new) != book
    if a.save:
        os.makedirs(os.path.dirname(a.save) or '.', exist_ok=True)
        open(a.save, 'w', encoding='utf-8').write(new)
    if changed and a.report:
        open(a.report, 'w', encoding='utf-8').write(report(old, new, book))
    print('CHANGED' if changed else 'UNCHANGED')


if __name__ == '__main__':
    main()
