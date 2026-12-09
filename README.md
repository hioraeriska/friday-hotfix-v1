[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/hioraeriska/friday-hotfix-v1/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/hioraeriska/friday-hotfix-v1/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

# Friday 5 PM Hotfix: the sharpest one-line commit message

A tiny program that writes exactly one line to `/output/entry.txt`: the git
commit message for a Friday 5 PM production hotfix.

The line names what broke (the Friday deploy broke the cart), says it is
fixed (reverted; checkout works), and lets the hour itself supply the wit —
the fix is what lets the weekend start. Eighty-eight characters, no filler,
no ticket noise, no exclamation marks: a line a tired staff engineer could
actually leave in a shared repo log at 5 PM on a Friday.

## Run

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

The output directory comes from `MAKEFUN_OUTPUT_DIR` (fallback `/output`).
The program is deterministic: every run writes the same 88 bytes.
