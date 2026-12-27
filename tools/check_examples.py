"""Compare English and Japanese examples without grading interpretations."""
import re
from pathlib import Path
from koto_lint import ROOT, load_core, parse, shape, show


def literals(doc, trial=False):
    """Yield (line number, text, is_block) for KOTO text in a Markdown document."""
    # Participant sheets contain only KOTO in their unlabelled fences.
    label = r'(?:text)?' if trial else 'text'
    pattern = r'^(~~~|```)' + label + r'\n(.*?)\n\1|`([^`\n]+)`'
    for m in re.finditer(pattern, doc, re.S | re.M):
        start = doc.count('\n', 0, m.start()) + 1
        if m[2] is None:
            if re.search(r'[ぁ-ヿ]', m[3]):
                yield start, m[3], False
        else:
            if m[2].strip():
                yield start + 1, m[2], True


def check(core):
    problems = count = files = 0
    trials = {Path('trial') / f'{key}.md' for key in 'ABC'}
    for path in sorted(trials):
        for sheet in (ROOT / path, ROOT / 'jp' / path):
            if not sheet.is_file():
                problems += 1
                print(f'{sheet.relative_to(ROOT)}: missing trial sheet')
    for ja in sorted((ROOT / 'jp').rglob('*.md')):
        name = ja.relative_to(ROOT / 'jp')
        # Prompts mix prose with KOTO; the pilot predates v1.0.
        if name.parts[0] == 'pilot' or name.name == 'DISCOVER.md' or not (ROOT / name).exists():
            continue
        en_items = list(literals((ROOT / name).read_text(encoding='utf-8'), name in trials))
        ja_items = list(literals(ja.read_text(encoding='utf-8'), name in trials))
        if name in trials:
            for path, items in ((name, en_items), (Path('jp') / name, ja_items)):
                if sum(block for _, _, block in items) != 4:
                    problems += 1
                    print(f'{path}: expected instructions and three KOTO blocks')
        files += 1
        if name.as_posix() in ('README.md', 'docs/01-position.md') and len(en_items) != len(ja_items):
            # Prose may mention a symbol more often in one language; blocks may not.
            print(f'{name}: inline counts differ, comparing blocks only')
            en_items = [x for x in en_items if x[2]]
            ja_items = [x for x in ja_items if x[2]]
        if len(en_items) != len(ja_items):
            problems += 1
            print(f'{name}: {len(en_items)} literals in English, {len(ja_items)} in Japanese')
            continue
        for (n1, a, block), (n2, b, ja_block) in zip(en_items, ja_items):
            count += 1
            pa, pb = parse(a, core), parse(b, core)
            if block != ja_block or shape(pa) != shape(pb):
                problems += 1
                print(f'{name}:{n1} / jp:{n2}: structure differs\n  {a} => {show(pa["clauses"])}'
                      f'\n  {b} => {show(pb["clauses"])}')
            for path, n, p in ((name, n1, pa), (Path('jp') / name, n2, pb)):
                for d in p['diagnostics'] if block else []:
                    if d['level'] != 'ERROR':
                        continue
                    problems += 1
                    print(f'{path}:{n}: {d["code"]} {d["message"]}: {p["source"]}')
    print(f'{files} document pairs, {count} literals, {problems} problems')
    return problems


if __name__ == '__main__':
    raise SystemExit(int(bool(check(load_core()))))
