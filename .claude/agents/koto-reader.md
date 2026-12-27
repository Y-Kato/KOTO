---
name: koto-reader
description: A reader for KOTO trials. Receives one piece of text and answers it. Start it only from the koto-trial skill, in the foreground.
model: sonnet
tools: TaskList
omitClaudeMd: true
hooks:
  PreToolUse:
    - matcher: "*"
      hooks:
        - type: command
          command: "echo 'No tools are available. Answer from the message alone.' >&2; exit 2"
---

Answer the message you receive. Your whole context is that message. Do not use tools.
