#!/usr/bin/env python3
"""Insert the generated figures into the chapters that reference them."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CH = ROOT / 'source' / 'chapters'
BS = chr(92)


def block(name, caption, label):
    out = []
    out.append(BS + 'begin{figure}[htbp]')
    out.append(BS + 'centering')
    out.append(BS + 'includegraphics[width=' + BS + 'textwidth]{../figures/' + name + '.pdf}')
    out.append(BS + 'caption{' + caption + BS + 'label{' + label + '}}')
    out.append(BS + 'end{figure}')
    return chr(10).join(out) + chr(10)


PLACEMENTS = [
    ('ch03.tex', '\\section{The $y$ term: the only one you can move}',
     'fig_mosca', 'The three terms of the deadline arithmetic. Two of them are under your control, and the third does not have to be known.', 'fig:mosca'),
    ('ch04.tex', '\\section{The three dates to put in a plan first}',
     'fig_deadlines', 'Every published date, in one place. The status column matters as much as the date: binding, guidance and indicative are not the same thing.', 'fig:deadlines'),
    ('ch05.tex', '\\section{The four numbers}',
     'fig_certsizes', 'Key and signature sizes. The ratio column compares each signature with a 64-byte ECDSA P-256 signature.', 'fig:certsizes'),
    ('ch05.tex', '\\section{Hybrid: the idea that makes this safe}',
     'fig_handshake', 'The handshake grows and the TCP window does not. Hybrid key exchange fits; five post-quantum signatures do not.', 'fig:handshake'),
    ('ch06.tex', '\\section{Comparative example: the same question on three clouds}',
     'fig_provider_matrix', 'Provider readiness, compared. Vendor-reported and dated: the edge is on by default everywhere, and the load balancer is opt-in everywhere.', 'fig:provider-matrix'),
    ('ch23.tex', '\\section{Why difficulty is not uniform}',
     'fig_three_layers', 'The three layers, and the state of each. The application layer is the one no vendor can fix for you.', 'fig:three-layers'),
]


def main():
    done = 0
    for fname, anchor, fig, caption, label in PLACEMENTS:
        path = CH / fname
        if not path.exists():
            print('missing chapter: ' + fname)
            continue
        text = path.read_text()
        if ('figures/' + fig + '.pdf') in text:
            print('already placed: ' + fig)
            continue
        if anchor not in text:
            print('anchor not found in ' + fname + ': ' + anchor)
            continue
        text = text.replace(anchor, block(fig, caption, label) + chr(10) + anchor, 1)
        path.write_text(text)
        print('placed ' + fig + ' in ' + fname)
        done += 1
    print('figures placed: ' + str(done))
    return 0


if __name__ == '__main__':
    sys.exit(main())