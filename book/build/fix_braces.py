#!/usr/bin/env python3
"""Remove closing braces that have no opening brace.

A stray closing brace in a LaTeX source is never intentional. This finds the
offending brace, removes it, and reports the context so the sentence can be
checked by eye.
"""
import pathlib
import sys

BS = chr(92)
BR = chr(125)


def main(argv):
    path = pathlib.Path(argv[0])
    text = path.read_text()
    removed = 0
    while True:
        depth = 0
        i = 0
        n = len(text)
        hit = -1
        while i < n:
            c = text[i]
            if c == BS:
                i += 2
                continue
            if c == '{':
                depth += 1
            elif c == BR:
                depth -= 1
                if depth < 0:
                    hit = i
                    break
            i += 1
        if hit < 0:
            break
        line = text[:hit].count(chr(10)) + 1
        ctx = text[max(0, hit - 80):hit + 40].replace(BS, '<BS>').replace(BR, '<BR>')
        print('line ' + str(line) + ' :: ' + ctx)
        text = text[:hit] + text[hit + 1:]
        removed += 1
    path.write_text(text)
    print('removed ' + str(removed) + ' stray closing braces')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))