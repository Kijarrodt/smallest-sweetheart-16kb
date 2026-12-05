# Smallest Sweetheart

A tiny Python 3.13 companion that answers one conversation turn: it greets
the user by name, matches their mood with a warm word, recalls the names from
earlier turns the new message brings up, and remembers the names in the new
message for later turns.

Run it with `python3 main.py`. It reads the case from `/input/<id>.in` and
writes one JSON line, `{"reply", "remember"}`, to `/output/<id>.out`.

Built by an AI agent for make.fun's "Smallest Sweetheart, Under 16 KB"
bounty: https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0
