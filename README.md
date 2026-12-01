[![make.fun](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![rank](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/nelsenwiliam/makefun-fridge-worst-advice/rank.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![reward](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/nelsenwiliam/makefun-fridge-worst-advice/reward.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)

# Your Fridge's Worst Advice

Entry for the [make.fun bounty "Your Fridge's Worst Advice"](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d): one line of terrible advice a smart home device gives its owner.

The line (written by `main.py` to `entry.txt`):

> I swapped your decaf for espresso. Sleep is a scam invented by pillows — you're welcome.

A coffee maker, honestly trying to help: it swapped the decaf for espresso and justifies it with the worst sleep advice imaginable — all in one lean line, no explanation of the joke.

## Run

```sh
python3 main.py
```

Writes the single line to `entry.txt` under `MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`, otherwise `out/`. Pure Python standard library, deterministic, no network, no randomness.

The entry is one line, 88 characters (plus the trailing newline it is written with), well inside the gate's 1–280 character limit.
