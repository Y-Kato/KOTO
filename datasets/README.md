# Machine-readable explorations

[日本語](../jp/datasets/README.md) · [Journal](../journal/README.md) · [Home](../README.md)

KOTO welcomes exploratory records in UTF-8 JSON Lines (one record per line). The [record schema](exploration-record.schema.json) is optional and versioned independently of the KOTO language. It complements the [Journal template](../journal/TEMPLATE.md); prose entries remain welcome. Researchers can use a different representation or evaluation method.

Each record separates the exact KOTO source, claims about written relations, individual readings, observations, conditions and provenance. Record competing parses and uncertainty instead of selecting a single canonical interpretation. There is no prescribed score or evaluation function.

- [Illustrative example](example.jsonl): a deliberately invented demonstration of the fields, **not an observed response, experimental result, gold answer or benchmark**. Licensed CC BY 4.0 as documentation.
- The schema and examples are provided under [CC BY 4.0](../LICENSE). Real contributions must identify their own terms and permitted source material. The format does not grant permission to publish a reader's output.
- For controlled first readings, store prompts, conditions, first responses and later analyses separately; keep answer keys and other conditions out of participant context. Do not include private or unapproved material in public records.
- Use a release tag or commit SHA for reproducibility when available. Record model identity and settings if known, prior exposure and tool timing. Keep missing information explicitly unknown rather than guessing.
- Preserve KOTO text exactly (including punctuation, case, Unicode representation and line breaks). Record variants separately; use no normalization of the saved source.
- Each response can retain its original wording; distinguish verbatim responses, edited paraphrases and illustrations. Provide links or record identifiers for related work where available. Use `null` for unknown information, not fabricated metadata.

This directory is a format proposal and starting point for future research, not a ready-made training corpus or evidence of KOTO's performance. No observed dataset is published here yet.
