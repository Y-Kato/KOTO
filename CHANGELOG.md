# Changelog

[Home](README.md) | [Notation specification](docs/02-notation.md)

## Journal publication · December 28, 2026

- Published [J0000](journal/entries/J0000/README.md), the origin story, with a separate KOTO-only reading file and bilingual entry. The language specification is unchanged.

## v1.0 Core Specification · December 27, 2026

The [v0.3 archive](https://github.com/Y-Kato/KOTO/tree/308734fce98c8cd94028c60f86caf1cd4f1a9d59) preserves the repository immediately before this revision. Read earlier works, pilot trials and records under their original versions.

- Adopted the nine-by-five table and distinguished principles, symbols, techniques and emergent expressions. No new basic symbols were added.
- Clarified temporal direction and the two missing vowel slots. Compared unknown relations, inquiry and juxtaposition using the same terms.
- Corrected duration marks, small kana and script changes in English. Run `python3 tools/check_core.py` at the repository root to check the shared data and bilingual examples.
- Added the experimental structural inspector and bilingual example checker. Programs under `tools/` use MIT; these tools do not determine valid meanings.
- Added an LLM navigation index, automated repository checks, explicit research-use guidance and an optional machine-readable exploration-record format. These are tooling and documentation improvements, not changes to the language or evidence of experimental performance.
- Added a [procedure](research/automation.md) and supporting tools for autonomous AI trials, including replies to Discussions that are posted when merged. The language specification is unchanged.

## v0.3 draft · December 26, 2026

Organized for publication. The specification is separated from readings in the works; it is not applied retroactively to older drafts.

| Topic | Treatment in this version |
|---|---|
| Consecutive relation symbols | In explicit form, they combine relations on the same pair of terms. Causality and temporal order are not inferred automatically. |
| `つ・ぬ・よ・ろ` | Their distinct meanings—shorter interval, weaker belonging, loss of recognition, and loss of preference—are shown with separate contrasts. |
| `は・ひ・ふ` | Separates strength of an action from increase or decrease of its target. Older readings as promotion or suppression depend on context. |
| Reference | Explicit `ゐ…ゑ` references stay within a paragraph. Older drafts retain some cross-paragraph references. |
| Word boundaries | `「」` is introduced to quote concepts that contain kana. |
| Repetition | `ゞ` reverses direction. Older order substitutions such as increase/decrease are now written explicitly. |
| Script variation | Read relative to the surrounding text. Examples now include passages where katakana is more common. |
| Unknowns | Separates an unknown term, an unknown relation, uncertainty about whether to posit a relation, and mere juxtaposition. |
| Experiments | Separates the [historical work](pilot/KOTO.md) from the [new contrast task](trial/README.md). |

Open questions include collisions between y-row spellings and small kana, multiple references, standalone voiced and semi-voiced marks, explicit negation, and how readers receive script variation. Before adding symbols, investigate whether clearer translations can resolve the ambiguity.

## v0.2 · Pilot-study version

Combined syllabary rows and vowel columns, script difference, potentiality, repetition, objectification, and reference. Created two translations, KOTO instructions, and a third piece without a natural-language original.

## v0.1 · Initial proposal

Tested the idea of borrowing concept words from different languages and expressing relations in kana across nine fields. At the time, `よ` meant expectation. Since v0.2, it has represented loss of recognition.
