# Reply adaptation pattern

## The idea in one paragraph

A conversation is not one script. It is a sequence of moments, and each reply changes what the next moment should do. The pattern names the kind of reply first and then maps that kind to exactly one kind of move: an opener when nothing has been said yet, an advance when the reply is warm, an answer when the reply asks something, a shorter step back when the reply says busy, a graceful close when the reply says no, and one clarifying question when the reply cannot be read with confidence. The pattern is drawn from Saybe, a writing agent that suggests what to say from a stated goal and supplied context, adapts as replies arrive, and never sends for the person.

## Why the reply is named before the move is chosen

Drafting straight from the raw reply invites the loudest sentence in it to set the plan. Naming the kind first slows that down. Once a reply is named as a question, the move is settled: answer it. Once it is named as busy, the move is settled the other way: shorten and step back. The naming step is small, and it is what keeps the suggestion honest about what the other person actually did, instead of what the sender hoped they did.

## Why busy gets a shorter move, not a stronger one

The instinct when someone is busy is to add reasons, as if the problem were persuasion. Usually the problem is load. A shorter move respects the stated limit, leaves the door open, and keeps the relationship intact for a better week. The pattern therefore treats busy as a signal to reduce, never to escalate.

## Why negative ends the plan

A negative reply is information, not an obstacle. Continuing to plan advances after a clear no turns a writing helper into pressure. The graceful close is a real move in the pattern, with the same standing as an advance. It thanks, it releases, and it stops. Any later restart would be a new conversation with a new goal, not a continuation of this one.

## Why unclear gets exactly one question

An unclear reply tempts a long message that covers every reading at once. That message is hard to answer and usually answers nothing. One clarifying question, aimed at the exact ambiguity, is cheaper for both sides and keeps the conversation moving. The pattern caps the move at one question on purpose.

## Rules the demo enforces

1. Intake accepts each session identifier once. A repeated identifier is rejected as a duplicate item.
2. A session with no goal is rejected as a missing goal, and a session with no context is rejected as a missing context. A suggestion needs both.
3. The channel must be email, dating, or LinkedIn, the three channels Saybe serves. Anything else is rejected as an unknown channel.
4. The reply kind must be one of six named kinds: none, positive, question, busy, negative, or unclear. Anything else is rejected as an unknown reply kind.
5. Each accepted session receives exactly one move from the fixed mapping, and each move creates one draft.
6. The adapter sends nothing. Its sent count starts at zero and never moves.

## What the demo shows, and what it does not show

The demo shows the adaptation at miniature scale: 10 sessions received, 6 accepted, 4 rejected at intake, 6 moves suggested with one of each kind, 6 drafts created, 0 messages sent, and all checks passing. It does not show the Saybe product, real drafting in the voice of a person, tone reading beyond the named reply kinds, or any real conversation, and it claims no usage or quality result. It is a reference implementation of the adaptation flow, written in plain Python with no external packages.

## Where the pattern fits

The pattern fits any setting where a person writes replies that matter and wants help that respects the other side of the conversation: outreach, follow ups, introductions, and everyday threads across email, dating, and LinkedIn. Saybe is the example on his record. The same shape would fit support replies, recruiting threads, and sales follow ups, anywhere the next move should follow the reply rather than the script.

## Links

1. Saybe case study: https://github.com/zaczee77/saybe-writing-agent
2. Saybe live: https://saybe-writing-agent.replit.app
3. Portfolio: https://nirmeetrao.com
4. GitHub: https://github.com/Zaczee77
5. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
