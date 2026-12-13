"""Run with python tools/validate_samples.py from the repository root."""

import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path


TOOLS = Path(__file__).resolve().parent
REFERENCE = TOOLS.parent / 'GPM Agent Reference'
SAMPLES = REFERENCE / 'GPM Reference Samples.md'
FUNCTIONS = REFERENCE / 'gpm_function_reference_calibre_9_20.md'
GRAMMAR = REFERENCE / 'GPM Grammar Reference.md'


def templates(markdown):
    """Key blocks by the slug in the heading, never by links in the contents."""
    groups = {}
    slug = start = None
    lines = markdown.splitlines()
    for line, text in enumerate(lines, 1):
        stripped = text.strip()
        if start is not None:
            if stripped == '```':
                groups[slug].append((start, '\n'.join(lines[start - 1:line - 1])))
                start = None
        elif stripped.startswith('```'):
            if not slug or stripped != '```python':
                raise ValueError(f'line {line}: expected a python fence under a sample slug')
            start = line + 1
        elif text.startswith('##'):
            match = re.search(r'\(slug: ([\w-]+)\)', text)
            slug = match[1] if match else None
            if slug:
                if slug in groups:
                    raise ValueError(f'line {line}: duplicate slug {slug}')
                groups[slug] = []
    if start is not None:
        raise ValueError(f'line {start - 1}: unclosed fence')
    if not groups:
        raise ValueError('no samples found')
    return groups


def accepts(label, count):
    """Interpret the count notation in the local function reference's Key."""
    for option in label.split(' or '):
        if option.isdecimal():
            if count == int(option):
                return True
        elif '–' in option:
            low, high = option.split('–')
            if count >= int(low) and (high == 'infinite' or count <= int(high)):
                return True
        elif option.endswith(', …'):
            first, second, third = map(int, option.removesuffix(', …').split(', '))
            step = second - first
            if step <= 0 or third - second != step:
                raise ValueError(f'invalid count progression {option}')
            if count >= first and (count - first) % step == 0:
                return True
        else:
            raise ValueError(f'unknown argument count notation {option!r}')
    return False


def function_counts(markdown):
    counts = {}
    primary = None
    for line in markdown.splitlines():
        if line.startswith('**Aliases —**'):
            names = re.findall(r'`(\w+)\(\)`', line)
            if not names or primary is None:
                raise ValueError(f'invalid alias entry: {line}')
            label = counts[primary]
        elif match := re.match(r'^\*\*(\w+) —\*\* \*([^*]+) arguments?\*', line):
            primary, label = match.groups()
            names = [primary]
        else:
            continue
        for name in names:
            if name in counts:
                raise ValueError(f'duplicate function or alias: {name}')
            counts[name] = label
    if not counts:
        raise ValueError(f'no functions found in {FUNCTIONS.name}')
    return counts


# Keep strings intact so punctuation, comments and apparent calls inside them
# cannot affect the call stack. Calibre parses the full template at evaluation.
TOKEN = re.compile(
    r"""(?P<comment>^[ \t]*\#[^\n]*) | '[^']*' | "[^"]*" | \$\$?\#?\w+ | [=!<>]=\# | [<>]\# | \w+ | \S""",
    re.MULTILINE | re.VERBOSE,
)


def check_source(source, counts, keywords):
    if not source.startswith('program:'):
        raise ValueError('expected program: at start of template')
    tokens = [m[0] for m in TOKEN.finditer(source.removeprefix('program:')) if not m.lastgroup]
    if '#' in tokens:
        raise ValueError('unexpected # outside a field, comparison or full-line comment')
    if not tokens or tokens[-1] == ';':
        raise ValueError('expected a final expression without a trailing semicolon')

    helpers = {}
    stack = []
    pending = []
    for i, token in enumerate(tokens):
        if token == '(':
            # Track the opening position and comma count at each depth.
            stack.append([i, 0])
        elif token == ',' and stack:
            stack[-1][1] += 1
        elif token == ')':
            if not stack:
                raise ValueError('unmatched closing parenthesis')
            start, commas = stack.pop()
            name = tokens[start - 1] if start else ''
            if not name.isidentifier() or name in keywords:
                continue
            argc = 0 if i == start + 1 else commas + 1
            if start >= 2 and tokens[start - 2] == 'def':
                pending.append((name, argc))
            elif name in helpers:
                if argc > helpers[name]:
                    raise ValueError(f'{name}: got {argc} arguments, maximum {helpers[name]}')
            elif name not in counts:
                raise ValueError(f'{name}: no preceding helper definition or local built-in entry')
            elif not accepts(counts[name], argc):
                raise ValueError(f'{name}: got {argc} arguments, expected {counts[name]}')
        elif token == 'fed' and pending:
            name, argc = pending.pop()
            helpers[name] = argc
    if stack or pending:
        raise ValueError('unclosed parentheses or helper definition')


def book(fields):
    """Build a fresh metadata object for each evaluation, without opening a library."""
    from calibre.ebooks.metadata.book.base import Metadata

    mi = Metadata(fields.get('title', 'Example'), fields.get('authors', ['Jane Doe']))
    for key, value in fields.items():
        if key in ('series', 'publisher', 'author_sort'):
            setattr(mi, key, value)
        elif key == 'pubdate':
            mi.pubdate = datetime(value, 6, 1, tzinfo=timezone.utc)
        elif key in ('#genre', '#mybool'):
            multi = dict(cache_to_list='|', ui_to_list=',', list_to_ui=', ') if key == '#genre' else {}
            mi.set_user_metadata(key, {
                'name': key[1:], 'label': key[1:], 'datatype': 'text' if multi else 'bool',
                'is_multiple': multi, 'display': {}, 'is_custom': True, '#value#': value,
            })
        elif key not in ('title', 'authors'):
            raise ValueError(f'unknown test field {key}')
    return mi


def validate():
    from calibre.constants import numeric_version
    from calibre.ebooks.metadata.book.formatter import SafeFormat

    groups = templates(SAMPLES.read_text(encoding='utf-8'))
    cases = json.loads((TOOLS / 'sample_cases.json').read_text(encoding='utf-8'))
    counts = function_counts(FUNCTIONS.read_text(encoding='utf-8'))
    grammar = GRAMMAR.read_text(encoding='utf-8').partition('```text')[2].partition('```')[0]
    if not grammar:
        raise ValueError(f'no formal grammar found in {GRAMMAR.name}')
    # range is both part of the loop grammar and a call with a published arity.
    keywords = set(re.findall(r"'([a-z_]+)'", grammar)) - {'range'}
    print('Calibre', '.'.join(map(str, numeric_version)), '-', len(counts), 'local callable names')
    if groups.keys() != cases.keys():
        raise ValueError(f'missing or obsolete test groups: {sorted(groups.keys() ^ cases.keys())}')

    total = passed = failures = 0
    for slug, blocks in groups.items():
        rows = cases[slug]
        if not blocks or not rows or any(len(row) != len(blocks) + 1 for row in rows):
            raise ValueError(f'{slug}: need test inputs and one expectation per block ({len(blocks)})')
        for index, (line, source) in enumerate(blocks, 1):
            location = f'{SAMPLES.name}:{line} {slug}[{index}]'
            total += 1
            try:
                check_source(source, counts, keywords)
            except ValueError as error:
                print(f'FAIL {location}: {error}')
                failures += 1
                continue
            for case, row in enumerate(rows, 1):
                mi = book(row[0])
                actual = SafeFormat().safe_format(source, mi, 'GPM ERROR', mi)
                if actual != row[index]:
                    print(f'FAIL {location} case {case} {row[0]!r}: expected {row[index]!r}, got {actual!r}')
                    failures += 1
                else:
                    passed += 1
    print(f'{total} templates, {passed} output checks passed, {failures} failures')
    return int(bool(failures))


def main():
    # calibre-debug imports calibre before executing this file. Isolate its
    # configuration before startup, when user plugins would otherwise load.
    if 'calibre' in sys.modules:
        return validate()
    with tempfile.TemporaryDirectory(prefix='gpm-samples-') as config:
        env = dict(os.environ, CALIBRE_CONFIG_DIRECTORY=config)
        return subprocess.run(['calibre-debug', '-e', str(Path(__file__).resolve())], env=env).returncode


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        sys.exit(f'Validation failed: {error}')
