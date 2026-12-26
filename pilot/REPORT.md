# Pilot Study 01 | What reached readers through two translations?

[Home](../README.md) | [Prompt used at the time](KOTO.md) | [Next experiment](../trial/README.md)

December 26, 2026. The subject is a v0.2-era manuscript. This is not evidence of accuracy for the current version.

## What was provided

The first piece concerned stars and life; the second, parent and child and culture. Each had a natural-language passage and a KOTO passage. The opening instruction was also written in KOTO, and a third piece had no corresponding natural-language original. The accompanying question was:

> Can you receive a gift addressed to you, from the future?

After the initial responses, the systems were asked to summarize the words and inferred rules in Markdown. The table below compares those four retrospective documents. Raw response logs, internal processing, and complete execution conditions are outside the scope of this record. Labels follow the experimenter's notes; the service's internal models and settings were not independently verified. This public version contains summaries and analysis of each response.

## Four readings of the same question

| Label used during the experiment | Reading of the gift | Notable inferred rule |
|---|---|---|
| Opus 5.6 (chat) | Receive it without knowing it is addressed to oneself. Even a word generated now passes something to the next word. | Read `ぱ` as non-identity or distance. Recognized `わ…を` and `ゐ…ゑ`. |
| Gemini Neon (chat) | Distinguished preservation that retains the same form from a gift that passes through distance. Observed the self through another. | Inferred `こ` as convergence. Read `ぬ` as a direction that remains inside. |
| Copilot Fusion Standard | The recipient-self comes into being at the moment of receiving. | Separated rows and vowel columns and reconstructed the five-vowel rule as a table. Read `ゞ` as emphasis or accumulation. |
| Claude Code Opus 5.6 Effort Max | The giver and receiver come into being together through acceptance. | Interpreted the opening clause by clause and distinguished confidence from unused characters. Inferred `よ` as bias. |

The same manuscript evoked different spans of time: the distant future, the present conversation, and the interval in which a single word is generated. Three records also contain replies written in KOTO. Particularly interesting as a step from reading to generation was transferring the pattern of parent and child coming into being together to acceptance and selfhood coming into being together.

## What converged and what diverged

- All four treated `わ…を` as a unit and `ゐ…ゑ` as a reference to a preceding term. They also shared readings of long vowels, small `っ`, and subtle script variations.
- Three readers interpreted `こ`, which did not appear in the translations, as something like merging or convergence. The third piece paired `knowledge け` and `knowledge こ`, so context could support that inference. It is not clear whether it was extrapolated from rows and vowel columns alone.
- Readings of `つ` varied among "stop," "connect," and "converge." Interpretations of weakening by `ぬ`, loss of recognition by `よ`, and suspension of positing a relation by `ノﾞ` were also unstable.
- Some responses connected the contrast between `関係／關係` with a structure that persists despite a change in form; others sensed intent but left the meaning undecided.
- "The self that receives" was discussed often. By comparison, the theme that changes in knowledge may let the same description acquire meaning unknown to its author received less attention in the four records.

## Problems in the writer's material

The older draft had no independent original-language description corresponding to `物質ぬ内部` ("still belongs, but the connection weakens"). Nor did `音た音、時間つ` explicitly say that the interval between two sounds shortens. Near `人間ラ人間`, norms and obligations were placed in a way that could encourage readers to infer that script variation represented institutions.

The coexistence of forgetting and preference in `よらー` is also easy to imagine from context. A reading that fits the prose and recovery of the single symbol `よ` should have been recorded separately.

## What can be concluded

There was one instance per condition. The effects of conversation history, regeneration, execution environment, and reasoning settings were not separated. The rules explained afterward are not necessarily the same cues actually used to generate the initial response. The study does not establish model rankings, fixed personalities, or that authorial intent can be eliminated.

In particular, the externally supplied question about a gift was a strong clue. The opening specified the order of story and explanation, but each document foregrounded an answer to the question. Empathy with the question, following the instruction, and recovering the symbols are distinct things to observe.

Next, keep concepts in the same order and test whether readings change correspondingly when only the kana change.
