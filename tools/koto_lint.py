"""KOTO v1.0 structural linter. Python 3.9+, standard library only.

    python3 tools/koto_lint.py "親きり子。"          compact structure
    python3 tools/koto_lint.py --json "親きり子。"   full structure
    python3 tools/koto_lint.py --selftest

It reports structure only and never judges an interpretation. Source text is
not rewritten: decomposition and katakana folding are used for lookup only.
Open positions are listed as information, not as errors.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_core():
    data = json.loads((ROOT / 'spec/core-v1.0.json').read_text(encoding='utf-8'))
    rules = data['lookup']
    data['relations'] = {s: {'row': row['ja'][0], 'gloss_ja': row['ja'][i + 1],
                             'gloss_en': row['en'][i + 1]}
                         for row in data['rows'] for i, s in enumerate(row['symbols'])}
    if (rules['matching'] != 'longest' or rules['reference_scope'] != 'paragraph'
            or rules['quoted_text'] != 'literal' or rules['normalization_scope'] != 'kana'
            or not rules['preserve_source'] or not rules['katakana']['preserve_script']):
        raise ValueError('Unsupported lookup policy')
    return data


def tokenize(source, core):
    rules, ops = core['lookup'], core['operators']
    tokens, notes = [], []
    kana = rules['katakana']
    binding = rules['modifier_binding']
    special = sorted(rules['special_sequences'], key=lambda x: -x['priority'])
    compounds = sorted(rules['compound_symbols'], key=len, reverse=True)
    repeat = {k for k, v in ops.items() if v in ('repeat', 'repeat_reversed', 'vary', 'vary_reversed')}
    symbols = re.compile(r'[ぁ-ヿﾞﾟ。、・…「」々\s]')
    pending = None

    def fold(c):
        return chr(ord(c) + kana['offset']) if kana['first'] <= c <= kana['last'] else c

    def cancel():
        nonlocal pending
        if pending:
            notes.append(('ERROR', 'E01', f'{pending} の直後に関係記号がない'))
            pending = None

    i = 0
    while i < len(source):
        c = source[i]
        if c.isspace() and c != '\n':
            i += 1
            continue
        match = next(((item, form) for item in special for form in item['forms']
                      if source.startswith(form, i)), None)
        if match:
            item, raw = match
            token = dict(t='rel', sym=item['forms'][0], op=item['id'])
        elif ops.get(c) == 'quote_open':
            end = source.find('」', i + 1)
            if end == -1:
                notes.append(('ERROR', 'E05', '引用が閉じていない'))
                end = len(source)
            raw = source[i:end+1]
            token = dict(t='concept', v=source[i+1:end], quoted=True)
        elif not symbols.match(c):
            end = i + 1
            while end < len(source) and not symbols.match(source[end]):
                end += 1
            raw = source[i:end]
            token = dict(t='concept', v=raw)
        elif c == '\n':
            raw = c
            token = dict(t='break')
        elif c in repeat:
            raw = c
            token = dict(t='repeat', op=ops[c])
        else:
            raw = c
            parts = unicodedata.normalize(rules['normalization'], c) if 'ぁ' <= c <= 'ヺ' else c
            h = fold(parts[0])
            if binding.get(h) == 'next_relation':
                cancel()
                pending = c
                i += 1
                continue
            if h in binding or h == '」':
                cancel()
                notes.append(('ERROR', 'E01', f'結びつく先のない記号: {c}'))
                i += 1
                continue
            if h in ops:
                if source.startswith('……', i) and '……' in ops:
                    raw = h = '……'
                token = dict(t=h, op=ops[h])
            else:
                compound = next((s for s in compounds if
                                 ''.join(map(fold, source[i:i+len(s)])) == s), None)
                sym = compound or rules['small_kana_map'].get(h, h)
                if compound:
                    raw = source[i:i+len(compound)]
                if sym not in core['relations']:
                    notes.append(('EXTENSION', 'X01', f'v1.0 の定義外: {c}'))
                    token = dict(t='extension')
                else:
                    token = dict(t='rel', sym=sym, **core['relations'][sym])
                    if not compound and h != sym:
                        token['weak'] = True
                    if any(fold(ch) != ch for ch in raw):
                        token['katakana'] = True
                    for mark in parts[1:]:
                        if binding.get(mark) == 'previous_relation':
                            token[ops[mark]] = True
        i += len(raw)
        if token['t'] == 'rel':
            if pending:
                token[ops[fold(pending)]] = True
                raw = pending + raw
                pending = None
            while i < len(source) and binding.get(source[i]) == 'previous_relation':
                op = ops[source[i]]
                token[op] = token.get(op, 0) + 1 if op == 'extend' else True
                raw += source[i]
                i += 1
        else:
            cancel()
        tokens.append(dict(token, raw=raw))
    cancel()
    return tokens, notes


class Parser:
    def __init__(self, tokens, notes):
        self.tokens, self.notes, self.i = tokens, notes, 0
        self.bound = self.last = None

    def peek(self, n=0):
        return self.tokens[self.i + n]['t'] if self.i + n < len(self.tokens) else None

    def note(self, level, code, message):
        self.notes.append((level, code, message))

    def term(self):
        t = self.peek()
        if t not in ('ゐ', 'ゑ', 'ん', '々', 'わ', 'concept'):
            return None
        token = self.tokens[self.i]
        self.i += 1
        if t == 'ゐ':
            self.bound = self.term()
            if self.bound is None:
                self.note('ERROR', 'E03', 'ゐ の直後に項がない')
            return self.bound
        if t == 'ゑ':
            if self.bound is None:
                self.note('ERROR', 'E03', 'ゑ の参照先が登録されていない')
            return {'ref': self.bound}
        if t == 'ん':
            return {'unknown': True}
        if t == '々':
            if self.last is None:
                self.note('ERROR', 'E03', '々 の参照先がない')
            return {'concept': self.last}
        if t == 'わ':
            event = self.sequence(inner=True)
            if self.peek() == 'を':
                self.i += 1
            else:
                self.note('ERROR', 'E04', 'わ が を で閉じていない')
            return {'event': event}
        words = [token['v']]
        while self.peek() == '・' and self.peek(1) == 'concept':
            words.append(self.tokens[self.i + 1]['v'])
            self.i += 2
        self.last = '・'.join(words)
        return {'concept': self.last}

    def relations(self, left):
        if left and self.peek() == 'ん' and self.peek(1) in ('concept', 'わ', 'ゐ', 'ゑ'):
            self.i += 1
            return [{'sym': 'ん'}]
        found = []
        while self.peek() == 'rel':
            found.append({k: v for k, v in self.tokens[self.i].items() if k != 't'})
            self.i += 1
        return found

    def clause(self):
        left = self.term()
        rels = self.relations(left)
        clause = {'left': left, 'rels': rels}
        if self.peek() == 'repeat':
            clause['op'] = self.tokens[self.i]['op']
            self.i += 1
        elif rels:
            clause['right'] = self.term()
            if left and clause['right'] is None and self.peek() != 'extension':
                self.note('AMBIGUOUS', 'A01', '項の状態・変化、または相手を明示しない関係')
        elif left and self.peek() == 'ん':  # 起源ん
            self.i += 1
            clause['origin_unknown'] = True
        return clause

    def sequence(self, inner=False):
        clauses, fresh = [], True
        while self.peek() is not None:
            t = self.peek()
            if t == 'を':
                if inner:
                    break
                self.note('ERROR', 'E04', '対応する わ のない を')
                self.i += 1
            elif t in ('。', '、', '・', '…', '……', 'break', 'extension'):
                self.i, fresh = self.i + 1, True
            else:
                if not fresh:
                    self.note('WARNING', 'W01', '句の区切りがない。項の組が変わるなら句を分ける。'
                              '仮名を含む概念語なら「」で囲う')
                clauses.append(self.clause())
                fresh = False
        return clauses


def open_positions(clauses):
    found = []
    for c in clauses:
        for r in c['rels']:
            if r['sym'] == 'ん':
                found.append('関係の種類')
            if r['sym'] == 'ノﾞ':
                found.append('関係を立てることの妥当性')
        if 'op' not in c:
            if c.get('origin_unknown'):
                found.append('未知の項')
            elif not c['rels']:
                found.append('項のみ')
            elif not c['left'] and not c.get('right'):
                found.append('関係のみ')
            elif not c['left'] or not c.get('right'):
                found.append('項と関係')
        for side in (c['left'], c.get('right')):
            if side and side.get('unknown'):
                found.append('未知の項')
            if side and 'event' in side:
                found += open_positions(side['event'])
    return found


def inspect_structure(source, core):
    """Keep original spelling and boundaries alongside the compact clause view."""
    clauses, stream, findings = [], [], []
    for n, paragraph in enumerate(re.split(r'\n(?:[^\S\n]*\n)+', source)):
        if n:
            stream.append(dict(t='paragraph'))
        tokens, notes = tokenize(paragraph, core)
        stream.extend(tokens)
        clauses.extend(Parser(tokens, notes).sequence())
        findings.extend(notes)
    return dict(source=source, tokens=stream, clauses=clauses), findings


def lint(structure, findings):
    """Only a definite violation makes an input fail."""
    for level, code, message in findings:
        yield dict(level=level, code=code, message=message)
    for message in dict.fromkeys(open_positions(structure['clauses'])):
        yield dict(level='OPEN', code='O01', message=message)


def parse(source, core):
    structure, findings = inspect_structure(source, core)
    structure['diagnostics'] = list(lint(structure, findings))
    return structure


def shape(result):
    """Preserve notation, concept recurrence, quotation and overlay boundaries."""
    seen = {}
    return [(t['t'], t.get('quoted', False), seen.setdefault(t['v'], len(seen)))
            if t['t'] == 'concept' else (t['t'], t.get('raw'))
            for t in result['tokens']]


def show_term(t):
    if t is None:
        return '_'
    if 'event' in t:
        return '[' + show(t['event']) + ']'
    if 'ref' in t:
        return '=' + show_term(t['ref'])
    return 'ん' if t.get('unknown') else str(t['concept'])


def show_rel(r):
    arrow = '<->' if r.get('reciprocal') else '<-' if r.get('reverse') else '->'
    if r['sym'] in ('ん', 'ノﾞ'):
        arrow = '--'
    flags = [k for k in ('weak', 'abrupt', 'katakana') if r.get(k)]
    if r.get('extend'):
        flags.append('extend' + str(r['extend']))
    return r['sym'] + arrow + ('{' + ','.join(flags) + '}' if flags else '')


def show(clauses):
    out = []
    for c in clauses:
        bits = [] if c['left'] is None else [show_term(c['left'])]
        bits += [' + '.join(map(show_rel, c['rels']))] if c['rels'] else []
        if c.get('right'):
            bits.append(show_term(c.get('right')))
        bits += ['<' + c['op'] + '>'] if 'op' in c else []
        bits += ['ん'] if c.get('origin_unknown') else []
        out.append(' '.join(bits))
    return ' ; '.join(out)


CASES = [  # source, compact structure, diagnostic codes
    ('よらー。', 'よ-> + ら->{extend1}', ''),
    ('鏡。', '鏡', ''),
    ('親きり子。', '親 き-> + り-> 子', ''),
    ('わ親き子をはわ親り子を', '[親 き-> 子] は-> [親 り-> 子]', ''),
    ('人ば風', '人 は<- 風', ''),
    ('人は\u3099風', '人 は<- 風', ''),
    ('人ぱ森', '人 は<-> 森', ''),
    ('子ら\u3099親', '子 ら<- 親', ''),
    ('星っぴー星', '星 ひ<->{abrupt,extend1} 星', ''),
    ('光ぁー', '光 あ->{weak,extend1}', ''),
    ('差異ゃ', '差異 や->{weak}', ''),
    ('沈黙やぇ', '沈黙 やぇ->', ''),
    ('んやぇ沈黙', 'ん やぇ-> 沈黙', ''),
    ('沈黙やぇん', '沈黙 やぇ-> ん', ''),
    ('ゐ人間や鏡、鏡ヤゑ。', '人間 や-> 鏡 ; 鏡 や->{katakana} =人間', ''),
    ('星ん海', '星 ん-- 海', ''),
    ('星ノ\uff9e海', '星 ノﾞ-- 海', ''),
    ('星ノ\u3099海', '星 ノﾞ-- 海', ''),
    ('起源ん', '起源 ん', ''),
    ('鳥は森、ゞ', '鳥 は-> 森 ; <repeat_reversed>', ''),
    ('愛・慈悲・Liebeら人', '愛・慈悲・Liebe ら-> 人', ''),
    ('「偏り」ら人', '偏り ら-> 人', ''),
    ('人や偏り', '人 や-> 偏 ; り->', 'W01'),
    ('人は石は岸', '人 は-> 石 ; は-> 岸', 'W01'),
    ('神ばん人間', '神 は<- ん ; 人間', 'W01'),
    ('鏡ヤゑ', '鏡 や->{katakana} =_', 'E03'),
    ('わ子え', '[子 え->]', 'E04'),
    ('星っ。海お', '星 ; 海 お->', 'E01'),
    ('光っ。星え', '光 ; 星 え->', 'E01'),
    ('光ゎ', '光', 'X01'),
]


def selftest(core):
    failed = 0
    for source, expected, codes in CASES:
        p = parse(source, core)
        got = show(p['clauses']), ' '.join(d['code'] for d in p['diagnostics'] if d['level'] not in ('OPEN', 'AMBIGUOUS'))
        if got != (expected, codes):
            failed += 1
            print(f'{source}: expected {(expected, codes)}, got {got}')
    checks = [
        ('星、海', '星。海'), ('星…海', '星……海'), ('愛・慈悲ら人', '愛ら人'),
        ('「愛」ら人', '愛ら人'), ('親ら子', '親ラ子'), ('発光ち雷鳴。', '発光雷鳴ち。'),
        ('人ば風', '人は\u3099風'), ('星\n海', '星\n\n海'),
    ]
    for a, b in checks:
        if shape(parse(a, core)) == shape(parse(b, core)):
            print('unexpected match', a, b)
            failed += 1
    diagnostics = [
        ('よらー。', {'OPEN'}), ('沈黙やぇ', {'AMBIGUOUS', 'OPEN'}),
        ('星っ。海お', {'ERROR', 'AMBIGUOUS', 'OPEN'}),
        ('ゐ人間や鏡。\n鏡ヤゑ。', set()), ('ゐ人間や鏡。\n\n鏡ヤゑ。', {'ERROR'}),
        ('光ゎ', {'EXTENSION', 'OPEN'}), ('人は石は岸', {'WARNING', 'OPEN'}),
    ]
    for source, levels in diagnostics:
        result = parse(source, core)
        if result['source'] != source or {d['level'] for d in result['diagnostics']} != levels:
            print('unexpected diagnostic', source, result['diagnostics'])
            failed += 1
    total = len(CASES) + len(checks) + len(diagnostics)
    print(f'{total} cases, {failed} failed')
    return failed


def main(args):
    core = load_core()
    if args == ['--selftest']:
        return int(bool(selftest(core)))
    as_json = args[:1] == ['--json']
    status = 0
    for source in args[as_json:] or [sys.stdin.read()]:
        if not source.strip():
            continue
        p = parse(source, core)
        status |= any(d['level'] == 'ERROR' for d in p['diagnostics'])
        if as_json:
            print(json.dumps(p, ensure_ascii=False))
            continue
        print(source, '=>', show(p['clauses']))
        for d in p['diagnostics']:
            print(f'  {d["level"]} {d["code"]}: {d["message"]}')
    return int(status)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
