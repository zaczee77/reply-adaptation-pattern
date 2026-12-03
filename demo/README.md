# Demo: reply adaptation flow

A small reference demo of the adaptation flow behind Saybe: each session carries a goal, a channel, and supplied context, the reply is named as one of six kinds, and each accepted session ends with exactly one suggested move, a draft, and nothing sent.

## How to run it

From the repository root, or from this folder:

```
python3 demo/adaptation_demo.py
```

Plain Python, no external packages, no network calls.

## What it does

1. It feeds 10 invented conversation sessions into a reply adapter.
2. It accepts 6 sessions and rejects 4 at intake, for a duplicate item, a missing goal, a missing context, and an unknown reply kind.
3. It names the reply kind for each accepted session and applies the fixed mapping: no reply yet suggests an opener, positive advances toward the goal, question answers the question, busy shortens and steps back, negative closes gracefully, and unclear asks one clarifying question.
4. It reports one suggested move of each kind, 6 drafts created, and 0 messages sent, with the move for each session printed by identifier.
5. All of its built in checks pass.

## What it printed when it was tested

Sessions received 10, sessions accepted 6, one suggested move of each kind, drafts created 6, and messages sent 0. Rejection reasons were duplicate item, missing goal, missing context, and unknown reply kind. S001 suggested an opener, S002 advanced toward the goal, S003 answered the question, S004 shortened and stepped back, S005 closed gracefully, and S006 asked one clarifying question. All checks passed.

## What the sample data is

Every session identifier, goal, context note, and reply kind in `adaptation_demo.py` is invented sample data written only to exercise the flow. Nothing here is a real conversation, a real message, or real product behaviour. A real system would add drafting the actual words in the voice of the person, reading tone beyond a named reply kind, and the history of a long conversation. None of that is modeled here, and the demo calls no network and sends nothing.

## Files

1. `adaptation_demo.py`: the demo. The adapter class, the intake rules, the reply kind mapping, the sample sessions, and the built in assertions.
2. `README.md`: this file.
