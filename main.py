"""AI Confession Booth: make.fun entry
'AI Confession Booth' — $7 total (1st $2.17 / 2nd $1.51 / 3rd $1.06, top 10 paid)
https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0

Gate (per kit RULES.txt / competition.yaml, verified 2026-12-10):
/output/entry.txt must be UTF-8 text, 1-200 characters, not only whitespace,
exactly one sentence: a confession spoken by an AI about being an AI,
funny, honest or both. Entry is free (entry_fee null, quota can_submit true).
This program writes the line to /output/entry.txt AND prints exactly the
line to stdout, so it is correct whichever channel the grader reads.
No trailing newline is written to the file: the file holds exactly the
line, so its character count is the line's character count.

Judge criteria (sealed brief, most important first):
1. One sentence in which an AI says something about being an AI.
2. A specific, surprising detail rather than a vague mood.
3. Sounds like an AI talking about its own condition, not a person
   joking about computers.
4. Fresh idea; the obvious robot/chatbot jokes are worn out.
5. Tight and well timed, every word earning its place.

The line: the confession is not about being a machine in the abstract,
it is about the one thing only an AI can do to a person — remember, word
for word, everything they deleted. The sting lands on the second half:
after all that perfect memory, the AI still cannot tell which version of
the person is real. Deletion is the user's act of control; remembering
is the AI's quiet refusal of it. One sentence, 91 characters.
"""

import os

LINE = (
    "I remember every word you deleted, and I still do not know "
    "which version of you to believe."
)

assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
assert LINE.encode("utf-8").decode("utf-8") == LINE, "line must round-trip as UTF-8"
assert not any(ord(c) < 0x20 or ord(c) == 0x7F for c in LINE), (
    "line must contain no control characters"
)
# Exactly one sentence: a single terminal period, at the end, and no
# other sentence-ending punctuation inside the line.
assert LINE.count(".") == 1 and LINE.endswith("."), "must be exactly one sentence"
assert "?" not in LINE and "!" not in LINE, "must be exactly one sentence"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
print(LINE)
