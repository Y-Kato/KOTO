"""Check paired docs, shared source, local links and example JSON syntax; never grade readings."""
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
RAW_PREFIX = '/Y-Kato/KOTO/master/'
SHARED_KOTO_SOURCES = (Path('journal/entries/J0000/KOTO.md'),)
LINK = re.compile(r'!?\[[^\]\n]*\]\(<?([^<>\s)]+)>?(?:\s+"[^"]*")?\)')
FENCE = re.compile(r'^\s{0,3}(`{3,}|~{3,})')


def links(text):
    fence = None
    for line in text.splitlines():
        match = FENCE.match(line)
        if match:
            mark = match[1]
            if fence is None:
                fence = mark
            elif mark[0] == fence[0] and len(mark) >= len(fence):
                fence = None
            continue
        if fence is None:
            yield from (m[1] for m in LINK.finditer(re.sub(r'`[^`]*`', '', line)))


def local_target(path, link):
    url = urlsplit(link)
    if url.netloc == 'raw.githubusercontent.com' and url.path.startswith(RAW_PREFIX):
        return ROOT / unquote(url.path[len(RAW_PREFIX):])
    if url.scheme or url.netloc or not url.path:
        return None
    return path.parent / unquote(url.path)


def shared_source_problems(root):
    """Require exact bytes only for explicitly shared standalone KOTO sources."""
    problems = []
    for relative in SHARED_KOTO_SOURCES:
        source, counterpart = root / relative, root / 'jp' / relative
        if not source.is_file() or not counterpart.is_file():
            problems.append(f'{relative}: shared KOTO source missing in one or both language trees')
        elif source.read_bytes() != counterpart.read_bytes():
            problems.append(f'{relative}: shared KOTO source differs from jp/{relative}')
    return problems


def main():
    problems = shared_source_problems(ROOT)
    docs = sorted(p for p in ROOT.rglob('*.md')
                  if not any(part.startswith('.') for part in p.relative_to(ROOT).parts))
    docs.extend([ROOT / 'llms.txt', ROOT / 'jp/llms.txt'])
    for path in docs:
        relative = path.relative_to(ROOT)
        if relative.parts[0] == 'jp':
            counterpart = ROOT.joinpath(*relative.parts[1:])
        else:
            counterpart = ROOT / 'jp' / relative
        if not counterpart.is_file():
            problems.append(f'{relative}: missing translation {counterpart.relative_to(ROOT)}')
        if not path.is_file():
            problems.append(f'{relative}: missing document')
            continue
        for link in links(path.read_text(encoding='utf-8')):
            target = local_target(path, link)
            if target is not None and not target.exists():
                problems.append(f'{relative}: missing link target {link}')

    data = ROOT / 'datasets'
    try:
        schema = json.loads((data / 'exploration-record.schema.json').read_text(encoding='utf-8'))
        for n, line in enumerate((data / 'example.jsonl').read_text(encoding='utf-8').splitlines(), 1):
            record = json.loads(line)
            if not isinstance(record, dict) or not set(schema['required']) <= record.keys():
                problems.append(f'datasets/example.jsonl:{n}: missing required record fields')
            elif record['record_type'] != 'illustrative':
                problems.append(f'datasets/example.jsonl:{n}: example must be labeled illustrative')
    except (ValueError, OSError, KeyError, TypeError) as error:
        problems.append(f'datasets: {error}')

    for problem in problems:
        print(problem)
    print(f'{len(docs)} documents, shared KOTO sources, local link targets and example records: {len(problems)} problems')
    return int(bool(problems))


if __name__ == '__main__':
    raise SystemExit(main())
