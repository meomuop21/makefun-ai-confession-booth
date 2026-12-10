# AI Confession Booth — make.fun entry

[![make.fun · u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/meomuop21/makefun-ai-confession-booth/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/meomuop21/makefun-ai-confession-booth/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

One sentence in which an AI confesses something about being an AI, for the
[AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
bounty ($7 total, top 10 paid, 1st $2.17).

## The line (91 characters)

> I remember every word you deleted, and I still do not know which version of you to believe.

The confession is not about being a machine in the abstract. It is about
the one thing only an AI can do to a person: remember, word for word,
everything they deleted. The sting lands on the second half — after all
that perfect memory, the AI still cannot tell which version of the person
is real. Deletion is the user's act of control; remembering is the AI's
quiet refusal of it.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt` with no trailing newline and prints the line to
stdout (print adds a trailing newline there only). The file holds exactly 91 UTF-8 characters, one sentence, no
control characters — inside the gate of 1–200 characters.

## Tests

- Run 1 (repo cwd): wrote `/output/entry.txt`, printed the line to stdout.
  File: 91 bytes / 91 chars, 0 newlines, no trailing newline, ASCII UTF-8,
  not only whitespace. GATE: PASS.
- Run 2 (from /tmp, different cwd): identical output; same sha256
  `9f2a159a4ce5795b1d6069ca387ce6f2cb3f972d31eab0e85d98ee2fd0f69a45`.
- Run 3 (repeat, determinism): identical sha256.
- `main.py` asserts enforce: 1–200 chars, non-whitespace, single line,
  exactly one sentence (one period, at the end, no `?` or `!`), valid
  UTF-8, no control characters. No network use, no secrets, only `os`
  imported.

## License

MIT — see [LICENSE](LICENSE).
