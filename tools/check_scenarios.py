#!/usr/bin/env python3
"""Check the scenario library against the book's editorial rules.

The rules are in BUILD_NOTES.md. This script enforces the mechanical ones:
that every scenario has the required sections, that no step asks the reader
to decide something the book should decide, and that every cross-reference
points at a file that exists.

Run from the repository root:  python3 tools/check_scenarios.py
Exits non-zero if any gate fails.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCENARIOS = ROOT / 'scenarios'

failures = []
notes = []


def fail(msg):
    failures.append(msg)


def note(msg):
    notes.append(msg)


# Phrases that hand a decision back to the reader. The book must decide.
BANNED = [
    'as appropriate',
    'as required',
    'where appropriate',
    'check with your vendor',
    'consult your vendor',
    'apply your risk appetite',
    'consider whether to',
    'you may wish to',
    'if you prefer, you can',
    'TBD',
    'to be determined',
    'insert here',
    'Lorem ipsum',
]

# Sections every scenario must carry.
REQUIRED = [
    'What this is, in ordinary words',
    'Why it matters to you',
    'The steps',
    'What this does not cover',
    'The trap',
    'The measurement',
]


def scenario_files():
    out = []
    for sub in ('deployment', 'organisation'):
        d = SCENARIOS / sub
        if d.is_dir():
            out.extend(sorted(d.glob('*.md')))
    return out


def main():
    files = scenario_files()
    print('Checking %d scenario files' % len(files))
    print()

    for path in files:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding='utf-8')

        # 1. Required sections.
        for section in REQUIRED:
            if section not in text:
                fail('%s: missing section %r' % (rel, section))

        # 2. No hand-back decisions.
        low = text.lower()
        for phrase in BANNED:
            if phrase.lower() in low:
                fail('%s: hands a decision back to the reader (%r)' % (rel, phrase))

        # 3. Numbered steps, where the scenario has steps.
        if 'The steps' in text:
            steps = re.findall(r'^###+ (?:Step|Phase) ', text, re.M)
            if len(steps) < 3:
                fail('%s: only %d steps' % (rel, len(steps)))

        # 4. At least one example or a note.
        if '**Note' not in text and 'Example' not in text:
            fail('%s: no clarity note and no example' % rel)

        # 5. Cross-references resolve.
        for ref in re.findall(r'`([a-z0-9_./-]+\.md)`', text):
            if not (ROOT / ref).exists():
                fail('%s: cross-reference to missing file %s' % (rel, ref))

    # 6. The scenario index lists every scenario file.
    index = (SCENARIOS / 'README.md').read_text(encoding='utf-8')
    for path in files:
        if path.name not in index:
            fail('scenarios/README.md: does not list %s' % path.name)

    # 7. Every platform sheet is linked from the platform index.
    platform_index = (ROOT / 'platform' / 'README.md').read_text(encoding='utf-8')
    for path in sorted((ROOT / 'platform').glob('*.md')):
        if path.name == 'README.md':
            continue
        if path.name not in platform_index:
            fail('platform/README.md: does not list %s' % path.name)

    # 8. Every example is linked from the examples index.
    examples_index = (ROOT / 'examples' / 'README.md').read_text(encoding='utf-8')
    for path in sorted((ROOT / 'examples').glob('*.md')):
        if path.name == 'README.md':
            continue
        if path.name not in examples_index:
            fail('examples/README.md: does not list %s' % path.name)

    # 9. The research base carries no placeholder text.
    research = (ROOT / 'research' / 'RESEARCH_BASE.md').read_text(encoding='utf-8')
    for marker in ('TBD', 'TODO', 'FIXME', 'Lorem ipsum', '[citation needed]'):
        if marker in research:
            fail('research/RESEARCH_BASE.md: contains %r' % marker)

    print('Checks complete')
    print()
    for n in notes:
        print('  note:', n)
    if failures:
        print('FAILED: %d check(s)' % len(failures))
        for f in failures:
            print('   -', f)
        return 1
    print('ALL CHECKS PASSED')
    return 0


if __name__ == '__main__':
    sys.exit(main())
