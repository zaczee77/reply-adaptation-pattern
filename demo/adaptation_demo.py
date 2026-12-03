"""Reference demo: a small reply adaptation helper.

Every sample identifier and value in this file is invented.
The demo models one idea behind Saybe: a conversation starts from a
goal and supplied context, and the right next move changes when a
reply arrives. A warm reply can advance the conversation. A question
needs an answer. A busy reply needs a shorter move that steps back.
A negative reply should close gracefully. An unclear reply needs one
clarifying question. Every suggested move becomes a draft for the
person to edit, and the demo sends nothing. It is not the Saybe
product and it calls no network.
"""


CHANNELS = ("email", "dating", "linkedin")

NEXT_MOVES = {
    "none": "suggest opener",
    "positive": "advance toward the goal",
    "question": "answer the question",
    "busy": "shorten and step back",
    "negative": "close gracefully",
    "unclear": "ask one clarifying question",
}


class ReplyAdapter:
    def __init__(self):
        self.sessions = []
        self.moves = {}
        self.drafts = 0
        self.sent = 0
        self.rejected = []

    def add_sessions(self, sessions):
        for session in sessions:
            session_id = session.get("id", "")
            if not session_id or not str(session_id).strip():
                self.rejected.append("missing identifier")
                continue
            if session_id in self.moves or any(
                existing["id"] == session_id for existing in self.sessions
            ):
                self.rejected.append("duplicate item")
                continue
            if not session.get("goal"):
                self.rejected.append("missing goal")
                continue
            if session.get("channel") not in CHANNELS:
                self.rejected.append("unknown channel")
                continue
            if not session.get("context"):
                self.rejected.append("missing context")
                continue
            if session.get("reply_kind") not in NEXT_MOVES:
                self.rejected.append("unknown reply kind")
                continue
            self.sessions.append(session)

    def adapt_all(self):
        for session in self.sessions:
            session_id = session["id"]
            move = NEXT_MOVES[session["reply_kind"]]
            self.moves[session_id] = move
            self.drafts += 1
        return self.moves

    def count(self, move):
        return sum(1 for value in self.moves.values() if value == move)


SAMPLE_SESSIONS = [
    {"id": "S001", "goal": "restart a conversation", "channel": "email",
     "context": "met at a product meetup last spring", "reply_kind": "none"},
    {"id": "S002", "goal": "arrange a short call", "channel": "linkedin",
     "context": "they liked the idea and asked about timing", "reply_kind": "positive"},
    {"id": "S003", "goal": "share a portfolio link", "channel": "email",
     "context": "they asked which projects are most relevant", "reply_kind": "question"},
    {"id": "S004", "goal": "plan a first meeting", "channel": "dating",
     "context": "they said work is intense this week", "reply_kind": "busy"},
    {"id": "S005", "goal": "explore a collaboration", "channel": "linkedin",
     "context": "they said the timing is not right at all", "reply_kind": "negative"},
    {"id": "S006", "goal": "confirm a meeting place", "channel": "email",
     "context": "their reply could mean either of two places", "reply_kind": "unclear"},
    {"id": "S002", "goal": "arrange a short call", "channel": "linkedin",
     "context": "a repeated copy of an earlier session", "reply_kind": "positive"},
    {"id": "S008", "goal": "", "channel": "email",
     "context": "an old thread with no stated aim", "reply_kind": "none"},
    {"id": "S009", "goal": "say hello again", "channel": "email",
     "context": "", "reply_kind": "none"},
    {"id": "S010", "goal": "follow up on an introduction", "channel": "email",
     "context": "their reply used a kind this demo does not know", "reply_kind": "sarcastic"},
]


def main():
    received = len(SAMPLE_SESSIONS)
    adapter = ReplyAdapter()
    adapter.add_sessions(SAMPLE_SESSIONS)
    accepted = len(adapter.sessions)
    moves = adapter.adapt_all()

    reasons = []
    for reason in adapter.rejected:
        if reason not in reasons:
            reasons.append(reason)

    print("Sessions received: %d" % received)
    print("Sessions accepted: %d" % accepted)
    print("Openers suggested: %d" % adapter.count("suggest opener"))
    print("Advance moves suggested: %d" % adapter.count("advance toward the goal"))
    print("Answer moves suggested: %d" % adapter.count("answer the question"))
    print("Step back moves suggested: %d" % adapter.count("shorten and step back"))
    print("Graceful close moves suggested: %d" % adapter.count("close gracefully"))
    print("Clarifying moves suggested: %d" % adapter.count("ask one clarifying question"))
    print("Drafts created: %d" % adapter.drafts)
    print("Messages sent: %d" % adapter.sent)
    print("Rejection reasons: %s" % ", ".join(reasons))
    for session_id in sorted(moves):
        print("%s: %s" % (session_id, moves[session_id]))

    assert received == 10
    assert accepted == 6
    assert adapter.count("suggest opener") == 1
    assert adapter.count("advance toward the goal") == 1
    assert adapter.count("answer the question") == 1
    assert adapter.count("shorten and step back") == 1
    assert adapter.count("close gracefully") == 1
    assert adapter.count("ask one clarifying question") == 1
    assert adapter.drafts == 6
    assert adapter.sent == 0
    assert moves["S001"] == "suggest opener"
    assert moves["S002"] == "advance toward the goal"
    assert moves["S003"] == "answer the question"
    assert moves["S004"] == "shorten and step back"
    assert moves["S005"] == "close gracefully"
    assert moves["S006"] == "ask one clarifying question"
    assert "duplicate item" in reasons
    assert "missing goal" in reasons
    assert "missing context" in reasons
    assert "unknown reply kind" in reasons
    print("All checks passed.")


if __name__ == "__main__":
    main()
