#!/usr/bin/env python3
"""Verification gates for the manuscript of The PQC Survival Guide.

Run from the repository root:  python3 book/build/verify.py

Every gate here corresponds to a rule the book states about itself. A chapter
that fails a gate is not finished, whatever it looks like on the page.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
BOOK = ROOT / 'book'
CH = BOOK / 'source' / 'chapters'
DOI = '10.5281/zenodo.24787405'

NOTES = ['takeaway', 'mythbox', 'trapbox', 'measurebox', 'evidencebox',
         'scopebox', 'contextbox', 'workedbox']


def main():
    fails = []
    warns = []

    chapters = sorted(CH.glob('ch*.tex'))
    if len(chapters) < 28:
        fails.append('expected 28 chapters, found ' + str(len(chapters)))

    for path in chapters:
        text = path.read_text()
        name = path.name
        if (BS := chr(92)) + 'chapter{' not in text:
            fails.append(name + ': no chapter heading')
        if name + '.label' not in text and (BS + 'label{ch:') not in text:
            fails.append(name + ': no chapter label')
        if (BS + 'begin{keytakeaways}') not in text:
            fails.append(name + ': no key takeaways block')
        found = False
        for box in NOTES:
            if (BS + 'begin{' + box + '}') in text:
                found = True
                break
        if not found:
            fails.append(name + ': no clarity note in the chapter')
        for bad in ['TODO', 'FIXME', 'PLACEHOLDER', 'Lorem ipsum', 'XXX']:
            if bad in text:
                fails.append(name + ': contains ' + bad)
        for m in re.finditer(re.escape(BS) + 'includegraphics', text):
            tail = text[m.end():m.end() + 120]
            mm = re.search(r'\{([^}]*)\}', tail)
            if mm:
                target = (CH.parent / mm.group(1)).resolve()
                if not target.exists():
                    fails.append(name + ': missing figure ' + mm.group(1))

    # The seven DOI placements
    placements = {
        'preamble.tex': BOOK / 'source' / 'preamble.tex',
        'copyright page': BOOK / 'source' / 'frontmatter.tex',
        'colophon': BOOK / 'source' / 'backmatter.tex',
        'cover artwork': BOOK / 'source' / 'cover_front.tex',
        'README.md': ROOT / 'README.md',
        'ZENODO_METADATA.md': ROOT / 'ZENODO_METADATA.md',
        'source ledger': ROOT / 'research' / 'source_ledger.md',
    }
    for label, path in placements.items():
        if not path.exists():
            fails.append('DOI placement missing file: ' + label)
            continue
        content = path.read_text()
        macro = chr(92) + 'bookDOI'
        if DOI not in content and macro not in content:
            fails.append('DOI placement missing the DOI: ' + label)

    # The bibliography
    back = (BOOK / 'source' / 'backmatter.tex').read_text()
    if 'begin{thebibliography}' not in back:
        fails.append('backmatter.tex: no reference list')
    nbib = back.count('bibitem')
    if nbib < 30:
        fails.append('reference list has only ' + str(nbib) + ' entries')

    # The glossary
    gloss = (CH / 'glossary.tex').read_text()
    nterms = gloss.count('item[')
    if nterms < 60:
        fails.append('glossary has only ' + str(nterms) + ' terms')

    # The figures
    report = BOOK / 'figures' / 'layout_report.json'
    if not report.exists():
        fails.append('figures/layout_report.json is missing')
    else:
        import json
        data = json.loads(report.read_text())
        if not data.get('all_passed'):
            fails.append('figure layout gate did not pass')
        if data.get('figures', 0) < 8:
            fails.append('expected at least 8 figures, found ' + str(data.get('figures')))

    for p in warns:
        print('WARN: ' + p)
    if fails:
        print('VERIFY FAILED')
        for f in fails:
            print('  ' + f)
        return 1
    print('VERIFY OK: ' + str(len(chapters)) + ' chapters, ' + str(nbib) +
          ' references, ' + str(nterms) + ' glossary terms, all seven DOI placements present')
    return 0


if __name__ == '__main__':
    sys.exit(main())