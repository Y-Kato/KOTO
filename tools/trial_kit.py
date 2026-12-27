"""Bookkeeping for KOTO trials: blind assignment, blind scoring sheet, tally. Python 3.9+.

    python3 tools/trial_kit.py prepare RUN --reps 2 ja-A=jp/trial/A.md ja-C=jp/trial/C.md
    python3 tools/trial_kit.py sheet RUN
    python3 tools/trial_kit.py tally RUN
    python3 tools/trial_kit.py check RUN
    python3 tools/trial_kit.py selftest

RUN is a directory such as research/trials/2027-01-05-example. The part of a label
after the last hyphen is its condition. Nothing here judges an interpretation.
"""
import csv
import hashlib
import json
import random
import secrets
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path

LABELS = set('PQBXH')


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


def prepare(run, reps, sources):
    if (run / 'key.json').exists():
        raise SystemExit('key.json exists; a trial is assigned only once')
    if reps < 1 or not sources:
        raise SystemExit('Give at least one label=path and one repetition')
    (run / 'inputs').mkdir(parents=True, exist_ok=True)
    jobs = [(label, path) for label, path in sources.items() for _ in range(reps)]
    random.SystemRandom().shuffle(jobs)
    key = {}
    for label, path in jobs:
        reader = secrets.token_hex(3)
        while reader in key:
            reader = secrets.token_hex(3)
        shutil.copyfile(path, run / 'inputs' / f'{reader}.txt')
        key[reader] = label
    write(run / 'key.json', key)
    digest = hashlib.sha256((run / 'key.json').read_bytes()).hexdigest()
    print('readers:', ' '.join(key))
    print('key sha256:', digest)


def sheet(run):
    readings, guide, key = (read(run / f'{n}.json') for n in ('readings', 'guide', 'key'))
    pairs = guide['pairs']
    if set(readings) - set(key):
        raise SystemExit('readings.json names an unknown reader')
    for reader, lines in readings.items():
        if len(lines) != len(pairs):
            raise SystemExit(f'{reader}: {len(lines)} readings for {len(pairs)} lines')
    rng = random.SystemRandom()
    items = [(r, i) for r in readings for i in range(len(pairs)) if readings[r][i] is not None]
    rng.shuffle(items)
    flips = [rng.random() < 0.5 for _ in pairs]
    out = ['# Pairs', '']
    for i, (pair, flip) in enumerate(zip(pairs, flips), 1):
        p, q = reversed(pair) if flip else pair
        out.append(f'- Pair {i}: P = {p} / Q = {q}')
    out += ['', '# Readings (number, pair, reading)', '']
    out += [f'{n}, pair {i + 1}, {readings[r][i]}' for n, (r, i) in enumerate(items, 1)]
    (run / 'sheet.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
    write(run / 'sheet_key.json', {'items': items, 'flips': flips})
    print(len(items), 'items')


def scores(run):
    guide, sheet_key = read(run / 'guide.json'), read(run / 'sheet_key.json')
    with open(run / 'scores.csv', encoding='utf-8', newline='') as f:
        rows = {int(n): label.strip() for n, label in csv.reader(f)}
    items = sheet_key['items']
    if set(rows) != set(range(1, len(items) + 1)) or not set(rows.values()) <= LABELS:
        raise SystemExit('scores.csv must hold one P/Q/B/X/H label for every item')
    first, second = guide['conditions']
    result = {}
    for n, (reader, i) in enumerate(items, 1):
        label = rows[n]
        if label in 'PQ':
            label = second if (label == 'P') == sheet_key['flips'][i] else first
        result[reader, i] = label
    return guide, result


def tally(run):
    guide, result = scores(run)
    key, first_second = read(run / 'key.json'), guide['conditions']
    print('| group | line | expected | opposite | B | X | H | no reading |')
    print('|---|---|---|---|---|---|---|---|')
    for group in sorted(set(key.values())):
        condition = group.rsplit('-', 1)[-1]
        if condition not in first_second:
            raise SystemExit(f'{group}: condition is not in guide.json')
        other = next(c for c in first_second if c != condition)
        readers = [r for r in key if key[r] == group]
        for i in range(len(guide['pairs'])):
            c = Counter(result.get((r, i)) for r in readers)
            print('|', ' | '.join(map(str, (group, i + 1, c[condition], c[other],
                                            c['B'], c['X'], c['H'], c[None]))), '|')


def check(run):
    problems = [f'missing {n}' for n in ('protocol.txt', 'key.json', 'README.md')
                if not (run / n).is_file()]
    if (run / 'key.json').is_file():
        for reader in read(run / 'key.json'):
            path = run / 'responses' / f'{reader}.txt'
            if not path.is_file() or not path.read_text(encoding='utf-8').strip():
                problems.append(f'missing responses/{reader}.txt')
    for problem in problems:
        print(problem)
    print(len(problems), 'problems')
    return bool(problems)


def selftest():
    with tempfile.TemporaryDirectory() as tmp:
        run, a, c = Path(tmp) / 'run', Path(tmp) / 'a', Path(tmp) / 'c'
        a.write_text('A text', encoding='utf-8')
        c.write_text('C text', encoding='utf-8')
        prepare(run, 2, {'ja-A': str(a), 'ja-C': str(c)})
        key = read(run / 'key.json')
        assert Counter(key.values()) == {'ja-A': 2, 'ja-C': 2}
        for r, label in key.items():
            assert (run / 'inputs' / f'{r}.txt').read_text(encoding='utf-8')[0] == label[-1]
        pairs = [['one', 'two'], ['three', 'four'], ['five', 'six']]
        write(run / 'guide.json', {'conditions': ['A', 'C'], 'pairs': pairs})
        write(run / 'readings.json', {r: [p[label[-1] == 'C'] for p in pairs] for r, label in key.items()})
        sheet(run)
        text = (run / 'sheet.txt').read_text(encoding='utf-8')
        assert not any(r in text for r in key) and 'ja-' not in text
        lines = text.splitlines()
        p_words = [line.split('P = ')[1].split(' / ')[0] for line in lines if line.startswith('- Pair')]
        rows = [line.split(', ') for line in lines if line[:1].isdigit()]
        (run / 'scores.csv').write_text(''.join(
            f"{n},{'P' if word in p_words else 'Q'}\n" for n, _, word in rows), encoding='utf-8')
        _, result = scores(run)
        assert len(result) == 12 and all(v == key[r][-1] for (r, _), v in result.items())
        tally(run)
        assert check(run)
    print('selftest passed')


def main(args):
    if args == ['selftest']:
        return selftest()
    if len(args) < 2 or args[0] not in ('prepare', 'sheet', 'tally', 'check'):
        raise SystemExit(__doc__)
    command, run, rest = args[0], Path(args[1]), args[2:]
    if command == 'prepare':
        reps = 1
        if rest[:1] == ['--reps']:
            reps, rest = int(rest[1]), rest[2:]
        return prepare(run, reps, dict(x.split('=', 1) for x in rest))
    return {'sheet': sheet, 'tally': tally, 'check': check}[command](run)


if __name__ == '__main__':
    raise SystemExit(int(bool(main(sys.argv[1:]))))
