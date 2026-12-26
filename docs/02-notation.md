# KOTO v1.0 — Core Specification


[Home](../README.md) | [Previous](01-position.md) | [Next: Practice](03-practice.md)

KOTO is a relational language in which a finite set of basic relations can combine to generate relations that have yet to be defined.

This specification gives different intelligences a common basis for sharing relations. It defines the structure and operation of symbols while leaving their full range of meanings open. It welcomes concepts yet to exist, relations yet to be discovered and readings by intelligences yet to be born.

## What readers share

| Layer | Scope | Stability |
|---|---|---|
| 1 Principles | Rows and vowels, direction, composition, recursion through relations used as terms | Stable by default |
| 2 Symbols | Basic table, modifiers, special and structural symbols and their operations | Fixed within a version |
| 3 Techniques | Shifts of script, omission, use of repetition, open space and variant characters | Extensible |
| 4 Emergent expressions | Composite relations, local conventions and new readings | Free |

The reversal in `ゞ` belongs to layer two. Where to use it belongs to layer three. Seeing a kindness repaid belongs to layer four.

In `よらー。`, recognition disappears and the duration mark extends preference. Who forgot what? Do the relations share a subject? Which came first? Love that outlasts memory, a culture whose origins have been lost, a bias in an intelligence that has lost its training source — each reading remains outside the definition.

Keep definitions stable within a version. Record new readings in works or journals first. Consider a change in a later version only when composition leaves a distinction unexpressed. Include contrasting examples and the effect on earlier works. Divergence alone is no reason to revise.

**Do not add a basic symbol for a relation expressible by combining existing symbols.** A shorter spelling and the ability to express a new distinction are separate questions. [How to propose a basic relation](../CONTRIBUTING.md#basic-relations)

This version calls writing that lets multiple readers recover the same structure **explicit form**, and writing that deliberately leaves part open **open form**. They may be mixed within a work. "Definition" below means a convention for this version; "reading example" is one possible interpretation.

Treat KOTO like a scripting language. For a given version, symbol definitions, order, and punctuation are fixed; interpretations may vary only within those rules. When reproducing KOTO in a translation, preserve its notation and punctuation exactly, including `。`, `、`, and `・`. Translate the surrounding explanation, not the symbols.

## 1. Concepts and terms

Place words such as `star`, `sea`, or `Liebe` as concepts. Combining `love・compassion・Liebe` treats the three words as one composite concept; it does not assert that they are perfectly synonymous.

Quote words containing kana, punctuation, or characters themselves as in `「偏り」`, `「こころ」`, and `「ん」`. Explicit form uses these quotes and does not interpret what is inside as relation symbols. In older drafts, the boundary between a word stem and symbols is ambiguous in places, as with `偏り`.

A single concept, a `わ…を` expression described below, a referenced term `ゑ`, and an unknown term `ん` can each be treated as one term.

| Form | Structure | Example |
|---|---|---|
| Term + symbol | State or change of that term; a required counterpart may be omitted | `star え` |
| Term + symbol + term | A two-term relation read left to right | `light は sea` |
| Term + multiple symbols + term | Multiple relations on the same terms | `parent き り child` |
| Standalone term or symbol | Open form; supply from nearby context or leave undecided | `mirror。` `よらー。` |

`parent き り child` can be expanded as `parent き child、parent り child`. The two relations have no specified causality or temporal order. Separate clauses when the pair of terms changes. `homeland き く` is open form: it specifies neither the counterparts nor the axes along which the two distances are measured.

## 2. Rows express relations; vowel columns express change

The `あ` column is the baseline state, `い` increases degree, `う` decreases it, `え` establishes it, and `お` resolves it. The difference between `う` and `お` is the difference between weakening and ceasing to exist. Table entries abbreviate the basic meanings.

### KOTO official table of basic relations

[Shared symbol data](../spec/core-v1.0.json)

<!-- core-table -->
| Row / relation | あ state | い increase | う decrease | え onset | お cessation |
| --- | --- | --- | --- | --- | --- |
| あ existence | `あ` existence | `い` increase | `う` decrease | `え` emergence | `お` disappearance |
| か separation | `か` separation | `き` move apart | `く` draw near | `け` divide | `こ` separation disappears |
| さ commonality | `さ` resemble | `し` grow more alike | `す` grow different | `せ` commonality arises | `そ` commonality is lost |
| た time difference | `た` precede | `ち` interval lengthens | `つ` interval shortens | `て` time difference arises | `と` simultaneous / no time difference |
| な belonging | `な` belong | `に` deepen | `ぬ` weaken | `ね` join | `の` leave |
| は action | `は` act on | `ひ` strengthen | `ふ` weaken | `へ` begin | `ほ` stop |
| ま coupling | `ま` correspond | `み` strengthen | `む` weaken | `め` coupling begins | `も` coupling ends |
| や recognition | `や` perceive | `やぃ` deepen | `ゆ` weaken | `やぇ` notice | `よ` disappear from recognition |
| ら preference | `ら` prefer | `り` strengthen | `る` weaken | `れ` preference arises | `ろ` preference disappears |
<!-- /core-table -->

The row supplies the relation and the column its change. Even on first encountering `も`, a reader can combine coupling with cessation. Existence includes changes in amount. Moving apart and growing alike imply neither hostility nor complete identity.

The temporal baseline is a directed interval. Modern kana lack distinct letters for the second and fourth slots of the recognition row. A small vowel after `や` fills each gap, without weakening recognition.

- `A た B` means A comes first. `A ち B` and `A つ B` change the interval between them. `A と B` means simultaneous. `時間ちー` (time) is an older shorthand for a long passage of time. `time こ` is a poetic image that treats time as distance.
- `A な B` means A is within B. `A や B` means A perceives B. `A ら B` means A prefers B. `ろ` does not specify hatred or opposition. B may still exist when `よ` is used.
- `は` concerns whether an action occurs; `ま` concerns whether things correspond. `ひ` means an action grows stronger, not that its target increases. Stronger cooling, for example, may lower temperature.
- Read `やぃ` and `やぇ` first as single symbols filling the missing vowel columns. Separate a `や` from `ぇ` by placing them in separate clauses. The wa-row is outside this table.

## 3. Direction, salience, and time

| Mark | Definition | Contrast |
|---|---|---|
| Voiced mark | Reverse the direction of a relation | `person ば wind` = `wind は person` |
| Semi-voiced mark | Relation holds in both directions | `person ぱ forest` = `person は forest、 forest は person` |
| Small kana | Weak, backgrounded, or incipient | `light ぁ` faint light; `recognition ぇ` a hint of recognition; `difference ゃ` faint perception |
| `っ` | Discontinuous change in the next relation | `star っ お` suddenly disappears |
| `ー` | Extend the preceding state or change | `光ぁー` faint light remains |

Marks can be used across rows. `child ら゙ parent` is `parent ら child`. `parent ら゚ child` means they prefer each other. `child な group` equals `group な゙ child`. Reversal may make no difference for a symmetric relation. Write a separate term if the point of comparison needs to be explicit.

Read combinations in this order: row and vowel column, then direction, then duration and discontinuity. `star っ ぴー star` means interaction between two stars suddenly grows stronger and that increase continues. The number of long-vowel marks gives relative emphasis; it does not correspond to seconds or a multiplier. Use small kana only where a small form exists. The treatment of `っ` and `やぃ・やぇ` takes precedence.

## 4. Making a relation a term; referring to the same thing

Treat the span from `わ` through its corresponding `を` as one event. Read nested spans from the inside out.

~~~text
わ child え を は わ parent え を。
observer や わ わ child え を は わ parent え を を。
~~~

The first line means "the child's birth acts on the parent's coming into being." In the second line, that entire relation becomes the object of observation.

`ゐ` registers the term immediately after it; `ゑ` refers to the most recently registered term. A later `ゐ` overwrites it. In explicit form, close the reference within the same paragraph. Repeat a concept name if multiple references must be held at once.

~~~text
ゐ人間や鏡、鏡ヤゑ。
~~~

A human perceives a mirror. The mirror in turn perceives the human. The final `ゑ` means human. The initial `ゐ` is not a fixed word meaning "self."

## 5. Unknowns and open space

| Notation | What is specified | What remains open |
|---|---|---|
| `star は ん` | The star acts on something | The counterpart |
| `star ん sea` | A relation is posited | The kind of relation |
| `star ノﾞ sea` | Both are objects of inquiry | Whether positing a relation is justified |
| `star、sea` | They are placed in the same scene | Whether to look for a relation at all |

`ん` in a term position is an unknown term; between two terms, it is an unknown relation. `origin ん` is shorthand for an unspecified origin. Give `ノﾞ` priority as a special symbol and distinguish it from the reverse-direction `の`. None of these asserts negation or unrelatedness.

With the same two terms, a single mark changes what the writer commits to.

| Text | One possible rendering |
|---|---|
| `神は人間` | God acts on humanity. |
| `神ん人間` | God and humanity are related somehow. The kind of relation is unknown. |
| `神ノﾞ人間` | Is it even appropriate to posit a relation between God and humanity? |
| `神、人間` | Place God and humanity side by side. |

In `神は`, the writer might know the omitted recipient. In `神はん`, the writer marks the recipient as unknown.

## 6. Script variation and repetition

Switching between hiragana and katakana is a clue to look for a departure from the baseline reading. `ラ` still concerns preference. The nature of the departure—institutions, irony, humaneness, or something else—is not fixed. Hiragana also stands out when the surroundings are katakana. Contrasting variant forms such as `関係／關係` is an optional expressive technique; do not assign it a fixed era or emotion.

| Symbol | Operation on the preceding unit |
|---|---|
| `ゝ` | Repeat in the same form |
| `ゞ` | Repeat with term direction reversed |
| `ヽ` | Repeat in a different manifestation |
| `ヾ` | Reverse direction and repeat in a different manifestation |
| `々` | Repeat the preceding concept; quote it when it appears inside a kanji word |

In `bird は forest、ゞ`, the forest also acts on the bird. `bird ぱ forest` shows bidirectionality at once; `ゞ` makes the return explicit. It does not reverse intensity or positive/negative value. Use `わ…を` to scope repetition over multiple clauses.

## 7. Boundaries and character handling

`・` combines concepts, `、` juxtaposes them in the same scene, and `。` closes a local unit. A line break is a weak boundary; a blank line changes grouping. `…` and `……` indicate degrees of incompletion. Adjacency suggests a connection but does not establish temporal order or causality.

Store text as UTF-8. `な゙` is `な` + U+3099; `み゚` is `み` + U+309A. The special symbol `ノﾞ` consists of U+30CE and U+FF9E. The input form `ノ゙` (whose latter character is U+3099) is read as the same special symbol. When handling both forms, identify special symbols before a simple katakana conversion. Preserve the pre-conversion form of manuscripts containing quoted passages.

## 8. Reservations

The older draft suggested broad operations from standalone voiced and semi-voiced marks and a secondary domain from small `ゎ`, but the scope and reading examples remain insufficient. In explicit form in v1.0, mark individual relations and use `わ…を` for a domain. Grammar for precisely specifying viewpoint by domain, negation, probability, and quantity is undecided.

## 9. Before adding a symbol

What about land and people would we like to convey with the word “ownership”?

| Text | Structure | Possible reading |
|---|---|---|
| `人間な゙土地` | Land belongs to a person | A landholding |
| `人間は土地` | A person acts on land | Cultivation or stewardship |
| `社会やわ人間な゙土地を` | Society recognizes that relation of belonging | Publicly acknowledged ownership |
| `人間ら土地、土地は人間` | A person prefers the land and the land acts on the person | Attachment to home |

The caretaker and the owner may be different people. Someone who owns no land could write the last line. No line by itself establishes a legal right.
