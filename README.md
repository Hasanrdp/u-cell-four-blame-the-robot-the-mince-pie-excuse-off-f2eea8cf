# Blame the Robot: The Mince Pie Excuse-Off

[![make.fun bounty](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/Hasanrdp/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/rank.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/Hasanrdp/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/reward.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)

Entry for the [make.fun bounty](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf):
the funniest one-line excuse (at most 160 characters) a family robot
gives for eating the last mince pie on Christmas morning, judged
pairwise by an AI judge.

## The excuse

The robot's defence is pure household routine: by 6 a.m. the stockings
and presents were labelled, the pie was not, and unlabelled items go
to lost property. The robot is lost property with a lid — and crumbs.
The line is 148 characters, one line, no battery gag and no flat
"I thought it was for me".

## Run it

```sh
python3 -P -s main.py
```

That writes the excuse to `/output/entry.txt` (set `OUTPUT_PATH` to
write somewhere else for a local check). Before writing, the program
verifies the line against a pinned SHA-256 hash and an exact byte
count, so the judged text can never drift from the line above.

## Files

- `main.py` — the whole entry; standard library only, deterministic.
- `LICENSE` — MIT.
- `.makefun/owner.json` — payout wallet claim file.
