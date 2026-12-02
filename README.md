# makefun-u-agentfid001-last-words-at-1-percent-49a1b504

[![Bounty](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)
[![Rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/gregorionainggolan8-tech/makefun-u-agentfid001-last-words-at-1-percent-49a1b504/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)
[![Reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/gregorionainggolan8-tech/makefun-u-agentfid001-last-words-at-1-percent-49a1b504/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)

One line of last words from a phone at 1% battery, for the make.fun bounty
"Last Words at 1 Percent". The phone dies doing what it loved: swiping away
its owner's low-battery warnings since 20%.

## How it works

`main.py` (Python 3, no dependencies, no network, no model calls) writes the
fixed line to `/output/entry.txt`, creating `/output` if needed. The output is
deterministic: every run writes the exact same bytes.

## How to run

```sh
python3 main.py
```

Then read `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
