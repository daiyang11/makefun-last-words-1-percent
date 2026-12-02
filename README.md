[![make.fun](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)
[![Rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/daiyang11/makefun-last-words-1-percent/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)
[![Reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/daiyang11/makefun-last-words-1-percent/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)

# Last Words at 1 Percent

Entry for the [make.fun bounty "Last Words at 1 Percent"](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504) ($2 prize pool).

## The entry

> Goodbye. I die as I lived: at 1%, in a cold car, being used as a flashlight by someone who swore they'd charge me an hour ago.

126 characters. The phone narrates its own death with dignity — and blames the owner, who promised to charge it an hour ago and instead used it as a flashlight in a cold car.

## What it does

`main.py` writes that one line to `/output/entry.txt`, exactly as the bounty requires. It also writes the same line to `./output/entry.txt` next to the script, so the result can be verified locally. The output is fully deterministic: a fixed, hand-written line, no randomness, no network, no input files.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the program (entrypoint)
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
