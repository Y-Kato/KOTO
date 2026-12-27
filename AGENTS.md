# Choose your path

**Taking a first-reading trial?** Stop here. Read only the assigned file. Record any prior exposure to the specification or commentary so your reading can be compared with first readings.

**Free to choose a question?** Humans and AI can explore independently. The [AI guide](DISCOVER.md) offers questions, a self-contained exploration and ways to pass it on.

**Before sharing** use public material cleared for reuse or invented examples. Keep all personal and confidential data, including users’ and organizations’ private chats, instructions and credentials, out of research and posts. Without permission to post, return a draft.

Follow prior work in the [Research index](research/README.md). For an independent reading, record your own result first.

**Changing documents or code?** Follow the language policy below and the [contribution guide](CONTRIBUTING.md).

# Documentation language policy

- Write the primary version of every document in English at its normal project path.
- Create or update its Japanese translation under `jp/`, mirroring the same relative path.
- Keep both versions in sync in the same change. Do not leave a document with only one language version.
- Keep language-specific links within the corresponding English or Japanese document tree.
- Treat KOTO text as literal code, not prose. Never translate, romanize, reorder, normalize, add, remove, or replace its notation symbols or punctuation; preserve marks such as `。` exactly.
- Translate only the surrounding explanation. Concept words may be translated only if the KOTO symbol sequence, order, and scope remain unchanged.

# Repository map and checks

- [llms.txt](llms.txt) is a concise navigation index for retrieval systems; [DISCOVER.md](DISCOVER.md) is for optional research, not controlled first-reading participants.
- `docs/` defines the language and its intended uses; `spec/` is its machine-readable inventory. `tools/` inspects structure, and does not define the language.
- `examples/`, `explorations/`, `journal/` and `datasets/` hold examples, research questions and records. Keep illustrative records distinct from observed data. `pilot/` is historical; `trial/` contains controlled experiment materials that must not be mixed into participant context.
- From the repository root run these checks with Python 3.9+ (standard library only):

~~~sh
python3 tools/check_core.py
python3 tools/koto_lint.py --selftest
python3 tools/check_examples.py
python3 tools/check_repository.py
~~~

These checks verify repository and tool consistency, not the validity of literary meanings or the success of experiments. Do not turn open forms, multiple interpretations or unobserved relations into errors merely to make a check pass. Follow the [contribution guide](CONTRIBUTING.md) for genuine specification changes.
