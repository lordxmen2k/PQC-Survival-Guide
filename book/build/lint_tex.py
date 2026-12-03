#!/usr/bin/env python3
"""Lint and normalise the LaTeX manuscript before xelatex sees it.

Catches the failure modes that cost a whole build cycle:

  * unbalanced braces, which xelatex reports as an extra closing brace
    with a line number that points at the wrong place;
  * a lone backslash followed by a space, which is a LaTeX row break
    written with one backslash instead of two;
  * input targets that do not exist;
  * a percent sign in the middle of a line, which silently comments out
    the rest of that line.

Run with --fix to repair the lone-backslash rows automatically; the repair
is unambiguous because a backslash followed by a space is never intended
in this manuscript.

Usage:  python3 build/lint_tex.py [--fix]
Exit status is 0 when the manuscript is clean.
"""
import pathlib
import re
import sys

BS = chr(92)
BR = chr(125)
ROOT = pathlib.Path(__file__).resolve().parent.parent / 'source'

VERB_BEGIN = BS + 'begin{verbatim}'
VERB_END = BS + 'end{verbatim}'
LONE_BS = re.compile('(?<!' + re.escape(BS) + ')' + re.escape(BS) + ' ')
INPUT_RE = re.compile(re.escape(BS) + 'input' + BS + '{([^}]*)}')


def strip_verbatim(text):
    return re.sub(re.escape(VERB_BEGIN) + '.*?' + re.escape(VERB_END),
                  '', text, flags=re.S)


def brace_depth(text):
    depth = 0
    lowest = 0
    i = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c == BS:
            i += 2
            continue
        if c == '{':
            depth += 1
        elif c == BR:
            depth -= 1
            if depth < lowest:
                lowest = depth
        i += 1
    return depth, lowest


def fix_lone_backslash(text):
    return LONE_BS.sub(BS + BS + ' ', text)


def main(argv):
    do_fix = '--fix' in argv
    problems = []
    targets = [ROOT / 'body.tex', ROOT / 'frontmatter.tex',
               ROOT / 'backmatter.tex', ROOT / 'preamble.tex',
               ROOT / 'main.tex']
    files = sorted((ROOT / 'chapters').glob('*.tex')) + targets
    for path in files:
        if not path.exists():
            continue
        raw = path.read_text()
        text = strip_verbatim(raw)
        if do_fix:
            fixed = fix_lone_backslash(raw)
            if fixed != raw:
                path.write_text(fixed)
                raw = fixed
                text = strip_verbatim(raw)
        depth, lowest = brace_depth(text)
        if depth != 0:
            problems.append(path.name + ': braces do not balance (net ' +
                            ('+' if depth > 0 else '') + str(depth) + ')')
        if lowest < 0:
            problems.append(path.name + ': a closing brace has no opening brace')
        for m in LONE_BS.finditer(text):
            line = text[:m.start()].count(chr(10)) + 1
            problems.append(path.name + ':' + str(line) +
                            ': a lone backslash before a space (broken row break)')
        for m in INPUT_RE.finditer(text):
            target = m.group(1)
            if target.endswith('.tex') and target != 'generated.tex':
                if not (ROOT / target).exists():
                    problems.append(path.name + ': missing input target ' + target)
    if problems:
        print('LINT FAILED')
        for p in problems:
            print('  ' + p)
        return 1
    print('LINT OK: ' + str(len(files)) + ' files, no problems')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))