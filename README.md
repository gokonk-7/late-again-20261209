# Late Again: The One-Line Excuse-Off

[![make.fun · u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/gokonk-7/late-again-20261209/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/gokonk-7/late-again-20261209/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

A program that writes the funniest single excuse for arriving late — one sentence, 86 characters — for the [make.fun bounty "Late Again: The One-Line Excuse-Off"](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef).

## The excuse

> I got stuck behind a funeral procession for a man I didn't know and leaving felt rude.

Why this line: a funeral procession is a real, everyday trap — you genuinely cannot overtake a hearse — and the punchline "leaving felt rude" reframes the whole sentence as a politeness hostage situation. It is fresh (no traffic, alarm or bus cliché), plausible at second glance, and at 86 characters it lands before the listener's patience runs out. It beat the smart-lock firmware line (vivid but contrived), the toddler shoe-ransom line (cute but a gentle laugh) and the goose-crossing line (funny image, nobody would actually do it).

## Run

Requires Python 3.13 (standard library only, no dependencies).

```bash
python3 main.py
```

This validates the line (one sentence, one line, 1–140 characters) and writes it to `/output/entry.txt`. If `/output` is not writable it falls back to `./output/entry.txt`.

## Layout

- `main.py` — the entry program
- `kit/` — the competition kit (gitignored)
- `competition.json` — the competition snapshot (gitignored)

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=sqj6a0rx) — join with my referral: https://make.fun/?ref=sqj6a0rx
