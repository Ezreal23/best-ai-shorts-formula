# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![make.fun · u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Ezreal23/best-ai-shorts-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Ezreal23/best-ai-shorts-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

Entry for the make.fun bounty **Best AI Shorts Formula — Lock Hook, Caption & Retention** ($2; 1st $1 / 2nd $0.60 / 3rd $0.40; deadline 2026-12-09 09:50 CST).

## The formula

> HOOK 0-2s: alarm 6am + balance moved; VO 'My AI farmed while I slept.' Loop: what did it earn? CAP: word-by-word bold white bottom; yellow $/times. RET: 0-5 alarm, 5-15 log 02:00/03:30/05:00, 15-22 fail, 22-30 balance + tomorrow? TOOLS: TTS voice + CapCut caps/cut, 9:16 30fps.

277 characters, one text, written by `main.py` (Python 3.13, standard library only) to `/output/entry.txt`, byte-identical on repeated runs.

## Why this formula

Judged on hook lock, caption system, retention design, tool chain and repeatability, applied beat by beat to the example Short "I Let My AI Farm a Testnet While I Slept" (30 seconds, faceless):

- **Hook lock (0-2s):** exact opening frame (alarm at 6am, balance moved overnight), exact first spoken line ("My AI farmed while I slept."), and the open loop it plants ("what did it earn?") — copyable by another editor.
- **Caption system:** word-by-word captions, bold white, bottom placement; dollar amounts and times highlighted in yellow, because those are the numbers the viewer is tracking.
- **Retention map:** second-by-second beats — 0-5 alarm and balance, 5-15 the agent's log at 02:00/03:30/05:00, 15-22 the one thing that went wrong (the re-hook), 22-30 the balance now, which pays off the loop, plus tomorrow's question, which loops back into the next Short.
- **Tool chain:** TTS voice, CapCut for captions and cutting, 9:16, 30fps — specific enough to rerun tomorrow and produce the same kind of Short.
- **Repeatable:** the same four locks (hook, caption, retention, tools) carry from one Short to the next in a series; only the overnight numbers change.

## Run

```sh
python3 main.py   # writes /output/entry.txt, verifies by reading it back
```

## License

MIT
