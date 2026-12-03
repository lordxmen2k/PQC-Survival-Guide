#!/usr/bin/env python3
"""Repair unbalanced trailing parentheses in a generated Python script.

The figure and chapter generators are written as arrays of source lines, and
a stray parenthesis is easy to introduce. This finds the syntax error the
interpreter reports and removes exactly one surplus closing parenthesis from
the offending line, repeating until the file parses.
"""
import pathlib
import sys


def main(argv):
    path = pathlib.Path(argv[0])
    for attempt in range(60):
        src = path.read_text()
        try:
            compile(src, str(path), 'exec')
            print('parses after ' + str(attempt) + ' repairs')
            return 0
        except SyntaxError as exc:
            lineno = exc.lineno or 0
            lines = src.split(chr(10))
            if lineno < 1 or lineno > len(lines):
                print('cannot locate the error: ' + str(exc))
                return 1
            line = lines[lineno - 1]
            print('line ' + str(lineno) + ': ' + line.strip()[:90])
            if "unmatched ')'" in str(exc) and line.rstrip().endswith(')'):
                lines[lineno - 1] = line.rstrip()[:-1]
                path.write_text(chr(10).join(lines))
                continue
            print('unhandled syntax error: ' + str(exc))
            return 1
    print('too many repairs')
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))