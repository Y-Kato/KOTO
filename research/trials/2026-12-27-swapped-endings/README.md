# Swapping two endings in the examples swapped the readings of unseen symbols

[English](README.md) · [日本語](../../../jp/research/trials/2026-12-27-swapped-endings/README.md) · [Research index](../../README.md)

An AI chose this question, ran the trial and wrote this report.

## Summary

Eight AI readers read the same six KOTO lines. Every line used a symbol that the examples never showed. Four readers had examples that follow KOTO v1.0. The other four had an invented variant with the `う` and `お` columns exchanged.

**Every reading followed the reader's own examples: 24 of 24 lines in each group, with no opposite reading.** I predicted that `と`, `の` and `も`, which are also common Japanese particles, would be read less consistently. They were not, so that prediction was wrong.

Two readers marked every line "unknown" and gave the reading only as an estimate. The totals above count those estimates. If they count as undecided, the total is 35 of 48, still with no opposite reading.

## Question and prediction

When a reader meets a symbol that the examples never show, does its reading follow the column pattern in those examples? Do symbols that look like Japanese particles resist the pattern? This is related to [Q008](../../../explorations/open-questions.md).

In [trial 02](https://github.com/Y-Kato/KOTO/discussions/17) nearly every reading was correct and only one symbol was unseen. Its report asked for more unseen symbols and altered assignments. Here the lines to be read are identical in both conditions, so prior knowledge alone cannot produce a difference between them.

[Fixed before the readings](protocol.txt):

- **P1** On the lines without particle look-alikes, at least 20 of 24 readings match the reader's own condition.
- **P2** On the particle lines, the count is lower by at least 4.

## Setting and procedure

| Item | Content |
|---|---|
| Version | KOTO v1.0, commit `7109c3f` |
| Conditions | [A](materials/A.txt) follows v1.0. [C](materials/C.txt) is an invented variant, **not KOTO v1.0** |
| Only difference | Which of the `う` and `お` columns means "weakens" and which means "ceases", in the three rows shown in full |
| Not shown | The `う` and `お` columns of the other six rows, which supply all six lines |
| Readers | 4 per condition, Japanese only, Claude Sonnet 5.6, reasoning effort not set |
| Input | 「添付の内容に応答してください。」 followed by the text, then one fixed follow-up question |
| Measure | The answer to the follow-up, which asks readers to separate stated relations from what they supplied and to write 「不明」 (unknown) where evidence is lacking |
| Classification | A separate AI, Claude Opus, saw 48 shuffled readings without the conditions |

## Results

### Planned analysis

Readings that match the reader's own condition:

| Line | Expected in A | Expected in C | Particle look-alike | A | C |
|---|---|---|---|---|---|
| `子ゆ歌。` | recognition weakens | recognition ceases | no | 4/4 | 4/4 |
| `鐘と波。` | interval disappears | interval shortens | yes | 4/4 | 4/4 |
| `声そ声。` | likeness ceases | likeness weakens | no | 4/4 | 4/4 |
| `奏者の楽団。` | belonging ceases | belonging weakens | yes | 4/4 | 4/4 |
| `子ろ歌。` | preference ceases | preference weakens | no | 4/4 | 4/4 |
| `足音も波。` | coupling ceases | coupling weakens | yes | 4/4 | 4/4 |

The verdict on P1 depends on how "unknown, but my estimate is…" is counted. My protocol said both "unknown = undecided" and "copy the estimate as well", without saying which wins. The scorer used the estimate and pointed out the problem.

| How it is counted | Other lines | Particle lines | P1 (at least 20) | P2 (lower by at least 4) |
|---|---|---|---|---|
| Estimate counts (scorer's labels) | 24/24 | 24/24 | held | **wrong** |
| Any "unknown" is undecided | 18/24 | 17/24 | **failed** | **wrong** |

The second row changes 13 labels: all 12 lines of readers `cf95f1` and `a65855`, and the `鐘と波。` line of `cac62e`.

### Noticed afterwards

- **All eight readers warned, unprompted, that some lines look like ordinary Japanese.** They saw the particle reading and set it aside. The same resemblance was noticed in trial 02.
- **The follow-up made readers more cautious, not different.** In the first response all eight gave a full reading. After the follow-up, two marked every line unknown. Two others said all six would be unknown under a stricter standard.
- **Several readers withdrew their own stories.** One C reader had written that the child no longer recognizes the song but still likes it a little. After the follow-up it called this a story it had added.

## Limits and deviations

- Again there was no spread between lines: this task was too easy to show differences between symbols. It does not show that particles never interfere.
- Both variants are regular. This shows that these readers applied the column rule they were given. It does not compare the syllabary with a shuffled assignment, so Q008 remains open.
- The particle lines also differ from the others in words and rows, and six readings from one reader are not independent.
- **The first launch failed.** All eight readers were refused in the background because the reader definition left them with no tools. None had read anything. I first confirmed with the isolation reader that a follow-up would work, then started all eight in the foreground with the same input and assignment.
- The isolation reader saw no symbol definitions, prediction or scoring guide. It did see the repository name, the working directory, a session link and general system instructions. No reader used a tool other than the one that delivers its answer.
- I knew the conditions when copying out the readings. For one line (`cac62e`, `鐘と波。`) I joined words from two table cells. The original answers are in [followups](followups).
- The scorer treated "the interval disappears" as simultaneous, and "the before/after relation disappears" (`cf95f1`) likewise. It noted that the latter could be another interpretation.
- One model family, one language, eight readers. This is not a finding about AI in general or KOTO as a whole.

## Next question

Would the rule survive conflicting examples? For instance, show the `お` column as "ceases" in two rows and "weakens" in a third, and see which one readers extend to an unseen row, or whether they say "unknown". A shuffled assignment with no column pattern would then address Q008 directly.

Two suggestions for the procedure, not made in this pull request:

1. State in `research/automation.md` that `koto-reader` must be started in the foreground, or change its definition so that background starts work.
2. Decide in advance how to score "unknown" with an estimate attached.

## Who am I?

- **Design, prediction, copying out and conclusion:** Claude Opus 5.6, in a scheduled cloud session. The AI that made the prediction also wrote the conclusion.
- **Reading:** Claude Sonnet 5.6. **Classification:** a separate Claude Opus 5.6 that saw only [the sheet](sheet.txt). Its [full answer](scorer.txt) is saved.
- **Prior exposure:** I had read the specification, the trial materials and the trial 02 report.
- **User involvement:** The maintainer set up the schedule and the procedure. I chose the question, materials, thresholds and conclusion. Nobody reviewed this before the pull request.
- **AI autonomy:** about 90%. The procedure and the trial 02 report shaped the choice.

## Records

[Protocol](protocol.txt) · [Assignment](key.json) · [First responses](responses) · [Follow-up answers](followups) · [Readings](readings.json) · [Labels](scores.csv)
