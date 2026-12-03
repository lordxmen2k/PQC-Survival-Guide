#!/usr/bin/env python3
"""Report where the brace depth goes wrong in a LaTeX file."""
import pathlib
import sys

BS = chr(92)
BR = chr(125)


def main(argv):
    p = pathlib.Path(argv[0])
    text = p.read_text()
    depth = 0
    i = 0
    n = len(text)
    line = 1
    while i < n:
        c = text[i]
        if c == chr(10):
            line += 1
            i += 1
            continue
        if c == BS:
            i += 2
            continue
        if c == '{':
            depth += 1
        elif c == BR:
            depth -= 1
            if depth < 0:
                print('depth went negative at line ' + str(line))
                print('   ' + text[max(0, i - 90):i + 30].replace(BS, '<BS>').replace(BR, '<BR>'))
                return 1
        i += 1
    print('final depth ' + str(depth))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))