"""Run with Python 3.9+ from any directory. No normalization of KOTO text."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'spec/core-v1.0.json').read_text(encoding='utf-8'))
START, END = '<!-- core-table -->', '<!-- /core-table -->'


def table(lang):
    header = ['行・関係' if lang == 'ja' else 'Row / relation']
    header.extend(c['symbol'] + ' ' + c[lang] for c in DATA['columns'])
    lines = [header, ['---'] * 6]
    for row in DATA['rows']:
        cells = [row['symbols'][0] + ' ' + row[lang][0]]
        cells.extend(f"`{s}` {label}" for s, label in zip(row['symbols'], row[lang][1:]))
        lines.append(cells)
    return '\n'.join('| ' + ' | '.join(line) + ' |' for line in lines)


def sequences(doc):
    # Concept words can differ. Keep each literal separate, including combining marks.
    for m in re.finditer(r'~~~text\n(.*?)\n~~~|`([^`\n]+)`', doc, re.S):
        for line in (m[1] or m[2]).splitlines():
            symbols = ''.join(re.findall(r'[ぁ-ヿﾞﾟ。、々…「」]', line))
            if symbols:
                yield symbols


def check():
    rows = DATA['rows']
    symbols = [s for row in rows for s in row['symbols']]
    if (len(rows) != 9 or len(set(symbols)) != 45 or len(DATA['columns']) != 5
            or any(len(r['symbols']) != 5 or len(r['ja']) != 6 or len(r['en']) != 6 for r in rows)):
        raise SystemExit('Invalid core matrix')
    for name in ['docs/02-notation.md', 'docs/03-practice.md', 'examples/nine.md']:
        versions = []
        for lang, folder in [('en', ROOT), ('ja', ROOT / 'jp')]:
            doc = (folder / name).read_text(encoding='utf-8')
            if name == 'docs/02-notation.md':
                if doc.count(START) != 1 or START + '\n' + table(lang) + '\n' + END not in doc:
                    raise SystemExit(f'{lang}: core table differs from JSON')
                for token in DATA['operators']:
                    if token not in doc:
                        raise SystemExit(f'{lang}: missing {token!r}')
                for literal in DATA['reference_examples']:
                    if literal not in doc:
                        raise SystemExit(f'{lang}: missing {literal!r}')
            versions.append(list(sequences(doc)))
        if versions[0] != versions[1]:
            from difflib import ndiff
            raise SystemExit(name + '\n' + '\n'.join(x for x in ndiff(*versions) if x[0] != ' '))
        print(name, len(versions[0]), 'matching symbol sequences')


if __name__ == '__main__':
    check()
