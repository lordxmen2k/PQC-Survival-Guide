#!/usr/bin/env python3
"""Generate the glossary chapter from references/glossary.md.

The glossary is the contract between the body of the book and the reader:
every term the book uses appears here with its plain-language meaning. It is
generated from the markdown so the two cannot drift apart.

Usage:  python3 build/make_glossary.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SRC = ROOT / 'references' / 'glossary.md'
OUT = ROOT / 'book' / 'source' / 'chapters' / 'glossary.tex'

BS = chr(92)
EMDASH = chr(8212)


def latexise(text):
    text = text.replace(EMDASH, '---')
    text = text.replace(chr(8211), '--')
    text = re.sub(r'[*]([^*]+)[*]', lambda m: BS + 'emph{' + m.group(1) + '}', text)
    return text


def parse_entry(line):
    if not line.startswith('**'):
        return None
    body = line[2:]
    idx = body.find('**')
    if idx < 0:
        return None
    term = body[:idx].strip()
    rest = body[idx + 2:].lstrip()
    if rest.startswith(EMDASH):
        rest = rest[1:].lstrip()
    elif rest.startswith('-'):
        rest = rest[1:].lstrip()
    return term, rest


def main():
    lines = SRC.read_text().split(chr(10))
    out = []
    out.append(BS + 'chapter{Glossary}')
    out.append(BS + 'label{ch:glossary}')
    out.append('')
    out.append('Every term this book uses, with its plain-language meaning. The')
    out.append('plain meaning is always given first, and the formal term in')
    out.append('brackets, because that is the order in which the body of the book')
    out.append('introduces them. If a term is not here, it does not belong in the')
    out.append('book.')
    out.append('')
    section = None
    count = 0
    for raw in lines:
        line = raw.rstrip()
        if not line:
            continue
        if line.startswith('## '):
            if section is not None:
                out.append(BS + 'end{glossarylist}')
                out.append('')
            section = line[3:].strip()
            out.append(BS + 'section{' + latexise(section) + '}')
            out.append('')
            out.append(BS + 'begin{glossarylist}')
            continue
        if line.startswith('# '):
            continue
        entry = parse_entry(line)
        if entry is None:
            continue
        term = latexise(entry[0])
        body = latexise(entry[1])
        out.append(BS + 'item[' + BS + 'textbf{' + term + '}] ' + body)
        count += 1
    if section is not None:
        out.append(BS + 'end{glossarylist}')
    out.append('')
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(chr(10).join(out) + chr(10))
    print('glossary written: ' + str(count) + ' terms, ' + str(len(out)) + ' lines')
    return 0


if __name__ == '__main__':
    sys.exit(main())