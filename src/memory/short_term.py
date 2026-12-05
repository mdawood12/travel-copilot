"""short_term.py — session memory.



Har session ki aakhri chand baatein yaad rakhta hai, taake

follow-up sawal ("aur uski fee?") pehle wali baat se jur sake.

Sirf RAM mein rehta hai — disk par kuch nahi likhta.

"""

from collections import defaultdict



MAX_TURNS = 6



_sessions = defaultdict(list)



def add_turn(session_id, question, answer):

    turns = _sessions[session_id]

    turns.append({"question": question, "answer": answer})

    del turns[: -MAX_TURNS]



def get_history(session_id):

    return list(_sessions.get(session_id, []))



def clear_session(session_id):

    _sessions.pop(session_id, None)
