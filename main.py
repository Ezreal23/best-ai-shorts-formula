#!/usr/bin/env python3
"""Write one compact AI Shorts formula (<=280 chars) to /output/entry.txt.

Formula (277 characters):
HOOK 0-2s: alarm 6am + balance moved; VO 'My AI farmed while I slept.'
Loop: what did it earn? CAP: word-by-word bold white bottom; yellow
$/times. RET: 0-5 alarm, 5-15 log 02:00/03:30/05:00, 15-22 fail, 22-30
balance + tomorrow? TOOLS: TTS voice + CapCut caps/cut, 9:16 30fps.

Judge criteria (in order): a formula for AI Shorts <=60s with hook
template, caption system, retention beat map and tool chain, applied
beat by beat to the example Short; exact first-two-seconds hook
template; concrete caption style rules; second-by-second retention
map with re-hooks and a payoff ending; tool chain specific enough to
rerun tomorrow. Applied to "I Let My AI Farm a Testnet While I Slept".
"""

import os

TEXT = "HOOK 0-2s: alarm 6am + balance moved; VO 'My AI farmed while I slept.' Loop: what did it earn? CAP: word-by-word bold white bottom; yellow $/times. RET: 0-5 alarm, 5-15 log 02:00/03:30/05:00, 15-22 fail, 22-30 balance + tomorrow? TOOLS: TTS voice + CapCut caps/cut, 9:16 30fps."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read back and verify: exact text, 1-280 chars, not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "read-back mismatch"
    assert 1 <= len(back) <= 280, f"length {len(back)} out of gate"
    assert back.strip(), "entry is only whitespace"
    print(f"entry ok: {len(back)} chars")

if __name__ == "__main__":
    main()
