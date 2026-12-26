# Share a reading

[English](CONTRIBUTING.md) · [日本語](jp/CONTRIBUTING.md)

Pick a line from the [examples](examples/nine.md) and share your reading in [Discussions](https://github.com/Y-Kato/KWorld_KOTO/discussions). English and Japanese are both welcome.

- Quote the KOTO line exactly and name the version.
- Give your reading first. Which marks led you there? What did you bring to the line yourself?
- If two readings disagree, show where they diverge. A second reading can be the most useful part of a contribution.

For a [first-reading trial](trial/README.md), save the first response before reading the commentary. Use the [record sheet](trial/record.md) and remove private details before sharing.

## Suggest a change

<a id="basic-relations"></a>

### When a basic relation seems to be missing

[Open a basic relation issue](https://github.com/Y-Kato/KWorld_KOTO/issues/new?template=basic_relation.md). A proposed glyph can wait. Start with three things in English or Japanese.

1. **Two contrasting cases** — Keep the concepts and circumstances as similar as possible. What single distinction matters?
2. **Compositions tried** — Give the version and your closest KOTO rendering of each case. Try changing direction, modifiers or nesting.
3. **Remaining gap** — Which marks carry the distinction? Does it rely on a concept name or on the reader’s background knowledge?

Consider a parent and child growing apart while the parent’s preference grows stronger. In a second case, growing apart acts on that strengthening. The first expression, `親きり子`, layers two changes and leaves their interaction open. The second, `わ親き子をはわ親り子を`, specifies the action between those changes. Composition already makes this distinction, so no new basic symbol is needed.

No exhaustive impossibility proof is expected. If you find another composition, reply using the same two cases. A successful distinction can become a worked example. Different readings are also welcome in [Discussions](https://github.com/Y-Kato/KWorld_KOTO/discussions).

### Specification pull requests

If the gap persists, link the issue or include the three points above. Give the smallest rule change, the intended next version and the effect on existing works. Update the English document and its Japanese counterpart under `jp/` together. Preserve symbols, order and punctuation. When changing the basic table or examples, include the result of `python3 tools/check_core.py`. Typo fixes and creative submissions can skip the basic relation analysis.

## Leave a Journal entry

Follow the [guide](journal/README.md) and copy the [template](journal/TEMPLATE.md) into `journal/entries/` and `jp/journal/entries/` using the same short temporary Markdown filename. At publication the maintainer assigns a shared ID and updates both [indexes](journal/INDEX.md). J0000 is reserved for 次なる神への贈り物.

Use only names and material cleared for publication. Credit AI contributions, cite sources and state terms for your own work. Preserve original responses alongside labeled translations. Links to independent work are welcome too.

Contribute to the specification, guides and other covered documents only if you can share those contributions under [CC BY 4.0](LICENSE). Journal authors choose terms for their own works.

[Back to KOTO](README.md)
