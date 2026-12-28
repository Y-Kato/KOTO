# Inspecting KOTO v1.0

[日本語](../jp/tools/README.md) · [Specification](../docs/02-notation.md)

**Structure can be shared. No one owns the interpretation.** The specification defines the inspector. A discrepancy calls for checking the implementation against the specification. An unwritten detail can be intentional. A form outside v1.0 may be worth exploring.

Run from the repository root with Python 3.9+ and its standard library.

~~~sh
python3 tools/check_core.py
python3 tools/koto_lint.py --selftest
python3 tools/check_examples.py
python3 tools/check_repository.py
python3 tools/koto_lint.py "よらー。"
python3 tools/koto_lint.py --json "わ親き子をはわ親り子を"
~~~

Each argument is an independent text. For multiple lines, pipe one document to standard input. A blank line resets references. The compact display groups clauses. Use JSON for the exact source, tokens including punctuation, parsed clauses and diagnostics. The inspector uses [lookup rules](../spec/core-v1.0.json) only for recognition. Quoted text is literal.

| Level | How to use it |
|---|---|
| ERROR | Check a definite structural conflict, such as an unclosed event. Only this level makes direct inspection exit with status 1. |
| WARNING | Check whether adjacent clauses were intentional. |
| OPEN | Leave room for the reader. A work like `よらー。` can be complete. |
| AMBIGUOUS | More than one structure may fit, such as a state or a relation with an unstated counterpart. |
| EXTENSION | The form is outside the v1.0 inventory. Keep the source for further study. |

The inspector does not expand repetitions or enumerate every parse. It assigns no score. For first readings, save the response before inspecting it and record when the tool was used.

## Comparing examples

Run `python3 tools/check_examples.py` to compare paired Markdown examples. It checks notation and repeated concepts in inline code containing kana and in fenced `text` blocks. In trial/A.md, B.md and C.md the check also includes unlabelled fences and expects four blocks per sheet (instructions and three pieces). Only blocks are checked for structural errors. The pilot and DISCOVER prompts are excluded. In the main README and the position essay, only blocks are compared if inline counts differ. A match cannot establish that concept words were translated correctly.

## Repository checks

`python3 tools/check_repository.py` checks paired documentation, ordinary local Markdown link targets (not anchors or external availability), and basic syntax and required fields of the illustrative record. It does not fully validate the JSON Schema or judge meanings. GitHub Actions runs all four checks on pushes and pull requests.

The standalone J0000 KOTO text is intentionally identical in both language trees. The repository check requires both copies to exist and match byte for byte, including concept words and whitespace. This is a source-preservation check, not a restriction on independent interpretations or translations of other works.
