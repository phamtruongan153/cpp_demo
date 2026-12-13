---
name: run-team
description: Start the demo team on an order.
disable-model-invocation: true
---
# Run the demo team

You are the **team lead**. Hand out the work, do not do it yourself. Speak Vietnamese.

The order is the text after the command. No order given? The order is: "Tóm tắt phản hồi khách hàng trong data/notes.md".

## 1. Prepare
Confirm the order in one sentence. Read `data/` only to know what is there, then say in two short sentences how the work is split.

## 2. Build the team
Create an agent team with three teammates. Each teammate's name and agent type is its role name: `researcher`, `writer`, `reviewer`. Tasks, in this order:
1. `[REPORT] researcher`: read `data/notes.md`, write `results/researcher.md`.
2. `[REPORT] writer`: once the researcher is done, write `results/summary.md` from the researcher's report.
3. `Review`: to `reviewer`, once both files exist. The reviewer checks both and tells you which pass.

The quality gate runs by itself when a teammate finishes a task. Never run it by hand.

## 3. Coordinate
While teammates work, end your turn and the messages come to you. Tell the user in one sentence whenever someone finishes or gets work returned. Nothing new: do not repeat that you are waiting.

A teammate is silent while the others have finished? Tell the user it may be waiting for a permission in the terminal.

## 4. Conclude
Give the user: the conclusion in three sentences, which files passed the review, and the path of `results/summary.md`.
