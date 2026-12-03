# Reply adaptation pattern

A pattern note and a small runnable reference demo for adapting the next move in a conversation to the reply that just arrived, so the suggestion always fits what the other person actually said. The pattern is drawn from Saybe, a writing agent built by Nirmeet Rao and live at saybe-writing-agent.replit.app. Saybe helps a person know what to say in a conversation. It starts from what the person wants the conversation to do and the context they bring, suggests a natural opener in their voice, and adapts the next move as replies change what is possible. It never sends for the person, and every word stays theirs to edit and send. It works across email, dating, and LinkedIn. He builds AI native products across healthcare, payments, and enterprise SaaS.

## The problem

Most drafting help treats a conversation as one fixed script. The first message is planned, and everything after it is improvised. That breaks the moment a reply arrives, because a reply changes what the next message should do. A warm reply invites the conversation forward. A question asks to be answered before anything else. A busy reply needs less, not more. A reply that closes the door should be met with grace, not with another push. One plan cannot serve all five moments.

The fix is to name the kind of reply first, then choose the move that fits that kind. No reply yet means the move is an opener, shaped by the goal and the context. After that, each kind of reply maps to exactly one kind of move, chosen the same way every time. The person still writes the final words, and nothing is ever sent on their behalf.

## What the pattern requires

1. Every session carries a goal, a channel, and the context the person supplied. Intake rejects a session with no goal and a session with no context, because a suggestion with neither would be a guess.
2. The channel must be one the product serves. Saybe works across email, dating, and LinkedIn, and the demo accepts exactly those three.
3. A repeated session is rejected as a duplicate item, so one conversation never receives two competing plans.
4. The reply is named before any move is chosen. The demo knows six kinds: no reply yet, positive, question, busy, negative, and unclear. A kind outside that list is rejected as an unknown reply kind.
5. Each kind maps to one move. No reply yet suggests an opener. Positive advances toward the goal. Question answers the question. Busy shortens and steps back. Negative closes gracefully. Unclear asks one clarifying question.
6. Every suggested move becomes a draft for the person to edit. The count of messages sent stays at zero, always.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented conversation sessions into a reply adapter. Six sessions are accepted, and four are rejected, for a duplicate item, a missing goal, a missing context, and an unknown reply kind. Each accepted session receives exactly one suggested move, one of each kind. Six drafts are created and zero messages are sent. All of its built in checks pass.

The docs folder holds the pattern note: why the reply is named before the move is chosen, why a busy reply needs a shorter move rather than a stronger one, why a negative reply ends the plan instead of restarting it, and what the demo does and does not model.

## What this is not

This demo is not the Saybe product and it does not draft real messages. It works on invented session identifiers in memory only, holds no real conversations, and sends nothing anywhere. No metrics, users, or outcomes are claimed for Saybe here, and all sample sessions are labelled invented. A real system would add the steps this demo does not model, such as drafting the actual words in the voice of the person, reading tone beyond a named reply kind, and keeping the history of a long conversation. None of those are modeled here.

## Links

1. Saybe case study: https://github.com/zaczee77/saybe-writing-agent
2. Saybe live: https://saybe-writing-agent.replit.app
3. Portfolio: https://nirmeetrao.com
4. GitHub: https://github.com/Zaczee77
5. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
