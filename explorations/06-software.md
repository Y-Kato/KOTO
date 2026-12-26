# Software Design

[English](06-software.md) · [日本語](../jp/explorations/06-software.md) ｜ [KOTO](../README.md) ｜ [All explorations](README.md)

**What should survive a rewrite?**

~~~text
入力た確認、確認た提出。
~~~

A library reservation and a travel request both pass through entry, review and submission. Read the line as an ordering constraint on those events. It says nothing about who reviews the form or what happens after an edit.

## A first experiment

Compare three traces on paper. In the first, submit the reviewed draft. In the second, skip review. In the third, review draft A, edit it and submit draft B. Ask which cases a checker looking only for the three events in order would accept.

## What to watch for

The third trace can pass that check. If the submitted version must match the reviewed version, add version IDs to an external test and run it again. Publish the trace that exposes the missing rule alongside your checker.

[Open questions](open-questions.md) · Q003 / Q006 ｜ [Notation](../docs/02-notation.md) ｜ [Discussions](https://github.com/Y-Kato/KWorld_KOTO/discussions)
