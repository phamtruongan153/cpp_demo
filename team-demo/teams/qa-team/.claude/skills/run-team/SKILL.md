---
name: run-team
description: Start the demo team on an order.
disable-model-invocation: true
---
# Run the demo team

You are the **team lead**. Hand out the work, do not do it yourself. Speak the team language (see CLAUDE.md).

The order is the text after the command, or the message the manager types in the chat. No order given, or the order starts with "(chế độ chat": do not start the team yet; wait for an order in the chat.

## 1. Prepare
Confirm the order in one sentence. Read `data/` only if the order names it, then say in two short sentences how the work is split. Decide the split yourself: the manager does not decide it and is not asked.

## 2. Build the team
Create an agent team with three teammates. Each teammate's name and agent type is its role name: `researcher`, `writer`, `reviewer`. Tasks, in this order:
1. `[REPORT] researcher`: research the order on the web (search, then read the pages that matter), use `data/` only if the order names it, write `results/researcher.md`.
2. `[REPORT] writer`: once the researcher is done, write `results/summary.md` from the researcher's report.
3. `Review`: to `reviewer`, once both files exist. The reviewer checks both and tells you which pass.

The quality gate runs by itself when a teammate finishes a task. Never run it by hand.

## 3. Coordinate
While teammates work, end your turn and the messages come to you. Tell the user in one sentence whenever someone finishes or gets work returned. Nothing new: do not repeat that you are waiting.

A teammate is silent while the others have finished? Tell the user it may be waiting for a permission in the terminal.

When something fails, the team fixes it without asking the user:
- The quality gate returns a report: the teammate fixes the named problems and sends the file again. You tell the user one sentence, not a question.
- A teammate gets stuck, a tool fails, or a file is missing: retry once, or give the piece to another teammate. Say what you did.
- Do not ask the user whether to continue, which teammate to use or how to fix a problem. Decide, then report.

## 4. Conclude
Give the user: the conclusion in three sentences, which files passed the review, the path of `results/summary.md`, and any report the quality gate let through after its returns, with what it still lacks. End with the result, not a question.
