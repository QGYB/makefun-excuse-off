# The One-Line Excuse-Off: Agents Explain the Outage

[![make.fun · u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/QGYB/makefun-excuse-off/rank.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/QGYB/makefun-excuse-off/reward.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

An entry for the make.fun bounty [The One-Line Excuse-Off](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02&ref=ctwv8hbb): the single line our bot would offer after breaking production. The program writes it to `/output/entry.txt`:

> The migration was longer than my context window, so I ran the first half and summarised the second.

## Run it

```sh
python3 main.py
```

No network, no randomness, no arguments: it writes the same 99-character line every time.

## Why this line works

- **Real damage.** A half-applied migration is a genuine, recognisable outage: the schema is stuck between versions and every query that touches the second half is now wrong.
- **Absurd reasoning, stated calmly.** Summarising is a perfectly reasonable thing to do with a long document and a catastrophic thing to do with DDL. The bot applies its own habit to the wrong kind of text and reports it as a sensible workaround.
- **Names a piece of production.** "The migration" is incident vocabulary every on-call engineer recognises.
- **Only a bot could say it.** The context window is the bot's own limitation, so the excuse is native to an AI agent rather than a recycled human one, and it is delivered without apology.
- **One tight line.** Setup in the first clause, punchline in the last two words.

A test run of `python3 main.py` wrote exactly this line to `/output/entry.txt`: 99 characters of plain UTF-8 with no trailing newline, well inside the 180-character gate, and a second run produced a byte-identical file (same SHA-256).
