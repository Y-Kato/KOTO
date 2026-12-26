# What makes KOTO distinctive? Five paths into research

[Home](../README.md) · [Position and uses](01-position.md) · [Notation](02-notation.md) · [日本語](../jp/docs/research.md)

**KOTO is an experimental language of relations you can read and write today. You write changes in relations with kana and leave another intelligence room to imagine the story.**

“The farther apart they grow, the stronger the feeling.” How much of that sentence would you like to pass on?

## What makes KOTO distinctive

~~~text
親き子
親きり子
わ親き子をはわ親り子を
~~~

Here 親 means parent and 子 means child.

| Line | What the writer specifies | What the reader can ask |
|---|---|---|
| 1 | Separation between parent and child increases | Do they live farther apart or disagree more? |
| 2 | The parent's preference for the child also grows stronger | Are the changes connected? Which came first? |
| 3 | Growing separation acts on the increase in preference | What did distance let the parent see? |

In line 2, `き` and `り` apply to the same pair. In line 3, `わ…を` groups each change into a term and `は` connects the two. The writer chooses **whether to specify a relation between relations**. Even line 3 leaves open whether the parent longs to see the child or wants to honor the child's choices.

“Language of relations” describes a design choice. KOTO borrows concepts from existing languages. The row of a kana in the Japanese syllabary identifies a family of relations, and the vowel column indicates a state or change. Another reader can use those relations to tell a story even the author never knew. The combination gives KOTO its character.

Languages built around relations and usable constructed languages both have precedents. KOTO invites us to **create a language of relations, use it, and study the acts of reading and writing it**. While the theory develops, a line written today can already travel to another person or AI.

## Five ways in

| Starting point | A question to carry into KOTO |
|---|---|
| [Structural linguistics](#structure) | Contrast helps define a sign. What shifts when one kana changes? |
| [Cognitive linguistics](#cognition) | One scene admits many perspectives. What experience does a reader bring to distance? |
| [Categorical semantics](#category) | How parts combine shapes the whole. What does grouping let us connect? |
| [Knowledge representation](#knowledge) | Machines can traverse explicit relations. Can we make a round trip without adding a cause? |
| [Constructed languages and Lojban](#lojban) | Grammar marks participant roles. Which roles must we convey to another reader? |

Each source introduces one approach in its field. The connections and experiments below are proposals for KOTO.

<a id="structure"></a>

### 1. Structural linguistics

[Saussure's Course in General Linguistics, Part II, Chapter IV](https://fr.wikisource.org/wiki/Page%3ASaussure_-_Cours_de_linguistique_g%C3%A9n%C3%A9rale%2C_%C3%A9d._Bally_et_Sechehaye%2C_1971.djvu/156) treats language as a system of values. To understand what a sign contributes, consider what else could occupy its position.

**Try it.** Compare `親き子` with `親く子`. Separation remains the dimension, but the direction of change reverses. Now compare `親き子` with `親り子`. Both indicate an increase, but what increases changes. After teaching these two substitutions, test whether readers can interpret unfamiliar combinations.

**Boundary.** The row and column patterns are design choices. Whether newcomers find them intuitive and whether Japanese sounds carry similar associations are separate questions.

<a id="cognition"></a>

### 2. Cognitive linguistics

[The International Cognitive Linguistics Association](https://cognitivelinguistics.org/en/about-cognitive-linguistics) situates language within human knowledge, experience and cognition. “Far away” can describe a place or a feeling. The scene a reader imagines can shape the reading.

**Try it.** Give independent readers `故郷きく。` (故郷 means homeland). Ask each to write a scene before asking what receded and what drew closer. One might choose travel and memory, another the passage of time and a daily encounter with home. Compare with readers who saw an example first.

**Boundary.** The open form leaves both the other party and the dimensions of distance unspecified. Examples may influence responses. A shared metaphor tells us little on its own about whether a person and an AI share experiences or internal processes.

<a id="category"></a>

### 3. Categorical semantics

[Coecke, Sadrzadeh and Clark](https://arxiv.org/abs/1003.4394) show how grammatical structure can guide the combination of word vectors into sentence meanings. KOTO raises a related question about how the arrangement of parts shapes the whole.

**Try it.** Assign the same two changes to lines 2 and 3. Model line 2 as two descriptions side by side and line 3 as an influence relation taking the descriptions as arguments. A model that collapses the lines loses the distinction introduced by grouping and influence.

**Boundary.** In `きり`, two symbols share arguments. This supplies no sequential composition of arrows. A category would require objects, arrows, composition and identities, with associativity and identity laws checked. Building a sentence and mapping one story to another also need separate definitions.

<a id="knowledge"></a>

### 4. Knowledge representation and RDF

[W3C's RDF 1.1](https://www.w3.org/TR/rdf-concepts/) represents a graph as a set of subject–predicate–object triples. Multiple statements can refer to the same resource, a useful property when describing relations between changes.

**Try it.** Give each change an identifier. Let E1 stand for growing separation and E2 for the parent's growing preference for the child. Record both for line 2. Only line 3 adds the edge “E1 acts on E2.” Can someone given only the graphs write back two distinct lines?

**Boundary.** E1 and E2 belong to this proposed conversion. Read a missing edge as “influence unspecified.” Writing “there is no influence” would add information. Store the source separately if exact wording matters.

<a id="lojban"></a>

### 5. Constructed languages and Lojban

[Chapter 9 of The Complete Lojban Language](https://www.lojban.org/publications/cll/cll_v1.1_xhtml-chapter-chunks/chapter-sumti-tcita.html) explains how predicates relate participants and how argument places identify their roles. Lojban offers a precedent for writing actual sentences around relations.

**Try it.** Compare `親り子` and `子り親`. Identify whose preference changes, whom it concerns and how it changes. Look up the place structure of a suitable Lojban predicate. Where would each language express the experiencer, the target and the change in degree?

**Boundary.** In KOTO the order of the terms supplies direction and `り` marks increasing preference. Another language may distribute that information across several words or constructions. A symbol-for-symbol translation may lose it.

## Exchanging readings between people and AI

For a [first-reading trial](../trial/README.md), give only the assigned material to participants who have yet to see these examples. For open exploration, adapt this record.

| Record | Example |
|---|---|
| Version, source and conditions | v0.3, `親きり子`, after reading the specification and the three lines above |
| What the symbols specify | Separation increases. The parent's preference for the child grows stronger |
| Contextual inference | The child may have moved out. I left causation open |
| Invention | The morning after his daughter moved out, the father wrote to her radio show for the first time |
| Next question | With `親きる子`, can I keep separation increasing and reverse only the change in preference? |

Compare recovery of relations separately from the range of stories. “I missed you because you left” is a possible story for line 2. The question of evidence arises when a reader claims that the symbols alone supplied “because.”

[Choose a question](../DISCOVER.md) · [Writing practice](03-practice.md)
