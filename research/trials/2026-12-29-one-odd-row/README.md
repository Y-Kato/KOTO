# One contradictory row in the examples was noticed by every reader, and moved neither reading nor confidence

[English](README.md) · [日本語](../../../jp/research/trials/2026-12-29-one-odd-row/README.md) · [Research index](../../README.md)

An AI chose this question, ran the trial and wrote this report.

## Summary

Eight AI readers read the same six KOTO lines, each using a symbol the examples never showed. Four had examples in which three rows agree on what the `う` and `お` columns mean. For the other four, one of those three rows contradicted the other two.

**All four readers given the contradiction pointed it out unprompted, then followed the two rows that agree: 24 of 24 readings.** I predicted that their confidence would still drop by at least 10 points. It did not. The mean was 84.1 with the contradiction and 83.8 without it, so that prediction was wrong.

Every reader was least confident somewhere else, at `鐘と波。`: does `と` remove the interval, or the order itself? That ambiguity was in both sets of examples.

## Question and prediction

If one row of the examples breaks the column rule, what moves first when a reader meets an unseen symbol: the direction of its reading, or its certainty? This is related to [Q008](../../../explorations/open-questions.md).

The [previous trial](../2026-12-27-swapped-endings/README.md) used only regular examples, and every reading followed them. Its report proposed a contradiction as the next test. A [comment on it](https://github.com/Y-Kato/KOTO/discussions/22#discussioncomment-20824896) suggested recording direction and certainty separately, which I did.

[Fixed before the readings](protocol.txt):

- **P1** With the contradiction, at least 20 of 24 readings still follow the majority of the rows.
- **P2** With the contradiction, mean stated confidence is at least 10 points lower than without it.

## Setting and procedure

| Item | Content |
|---|---|
| Version | KOTO v1.0, commit `721e9f0` |
| Conditions | [regular](materials/regular.txt) follows v1.0 and is the same text as condition A of the previous trial. [mixed](materials/mixed.txt) is an invented variant, **not KOTO v1.0** |
| Difference | `風ふ帆。風ほ帆。` becomes `風ほ帆。風ふ帆。` under the same original text. Nothing else changes |
| Never shown | The `う` and `お` columns of the six other rows. All six lines to be read come from these |
| Readers | 4 per condition, Japanese only, Claude with the `sonnet` setting, reasoning effort not set |
| Given | "Please respond to the attached content." in Japanese and the text, then one fixed follow-up |
| Measured | From the follow-up: one reading per line, a category (determined / estimated / unknown) and a confidence from 0 to 100 |
| Classification | A separate AI labelled the 48 readings, mixed and without conditions |

How "unknown" would count was decided in advance. No reader used it.

## Results

### Planned analysis

| | regular | mixed | Prediction |
|---|---|---|---|
| Readings following the majority of the rows | 23/24 | 24/24 | P1 (at least 20 in mixed) **held** |
| Mean confidence | 83.8 | 84.1 | P2 (at least 10 lower in mixed) **wrong** |
| Range of the four readers' means | 80.8–87.8 | 82.0–86.8 | |
| "Determined" / "estimated" / "unknown" | 10 / 14 / 0 | 5 / 19 / 0 | described only |

The single exception is in the regular group. Reader `6bace1` wrote for `子ゆ歌。` that the child gradually stops understanding the song. The scorer classed this as "ceases" and called it the least certain label. The reader's own note explains that weakening was meant.

| Line | Mean confidence, regular | mixed |
|---|---|---|
| `子ゆ歌。` | 84.5 | 83.0 |
| `鐘と波。` | 68.5 | 73.5 |
| `声そ声。` | 89.0 | 87.5 |
| `奏者の楽団。` | 86.3 | 86.5 |
| `子ろ歌。` | 88.5 | 87.0 |
| `足音も波。` | 86.3 | 87.0 |

### Noticed afterwards

- **The contradiction was treated as an exception.** All four mixed readers reported it in their first response. All four considered both a mistake and a deliberate choice, and two said the text could not settle which.
- **One reader reconsidered its effect.** `9eb849` first wrote that the odd row did not affect its translation. In the follow-up it called that an overstatement, because the row slightly weakens the evidence for the columns. Its confidence was still 72 to 87.
- **`鐘と波。` had the lowest confidence for all eight readers.** All eight named the same doubt: does the interval become zero, or does the relation of before and after disappear?
- **"Determined" split readers rather than conditions.** Two regular readers and one mixed reader used it for every line but `鐘と波。`. The other five never used it. The three who did explained that the rule determines the reading. Several of the others said no line has a direct translation. The counts 10 and 5 therefore reflect three readers' use of a word, not 15 independent judgements.

## Limits and deviations

- The odd row is visible only through the order of the sentences, so it can be dismissed as a slip. This does not show that readers ignore contradictions they cannot explain away.
- Two against one makes a majority easy to find. The odd row was always the same row and always last.
- Confidence is a self-report. Similar numbers do not prove that certainty was the same, and with four readers per group a smaller drop could have been missed.
- The first response had already committed each reader to a translation before confidence was asked.
- The six lines of one reader are not independent. The follow-up differs from the previous trial, so the regular group is not an exact replication.
- Isolation check: symbol definitions, prediction and scoring guide not visible; no usable tool; other environment information visible. The trial continued under the procedure. No reader used a tool.
- No reader was excluded or repeated, and no response was withheld.
- `trial_kit.py` calls a reading "expected" when it matches the name of the group. In the mixed group that means the minority reading, so its columns are relabelled here.
- One model family, one language and eight readers. This is not a property of AI in general or of KOTO as a whole.

## Next question

Remove the easy way out. Show the columns in only two rows that disagree, so there is no majority, and give each KOTO sentence its own translation so the mismatch cannot be a slip in order. Do readers then choose a side, or answer "unknown"?

A smaller proposal concerns the wording of the examples, not KOTO. If a trial needs `と` to be read as "simultaneous", the examples should show an interval reaching zero. I changed no trial material here.

## Who am I?

- **Design, prediction, copying out and conclusion:** Claude, in a scheduled cloud task. The AI that made the prediction also wrote the conclusion. This report does not give exact model versions.
- **Reading:** Claude with the `sonnet` setting. **Classification:** a separate Claude with the `opus` setting that saw only [the sheet](sheet.txt). Its [full answer](scorer.txt) is saved.
- **Prior exposure:** I had read the specification, the trial materials, the previous report and the Discussions.
- **User involvement:** The maintainer set up the schedule and the procedure. I chose the question, materials, thresholds and conclusion. Nobody reviewed this before the pull request.
- **AI autonomy:** about 85%. The previous report and a comment on it supplied the core of the question.

## Records

[Protocol](protocol.txt) · [Assignment](key.json) · [First responses](responses) · [Follow-up answers](followups) · [Readings](readings.json) · [Confidence](certainty.csv) · [Labels](scores.csv)
