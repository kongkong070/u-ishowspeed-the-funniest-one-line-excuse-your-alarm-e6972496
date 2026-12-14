# The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You

[![Bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![Rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/kongkong070/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![Reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/kongkong070/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

A deterministic program that writes one funny line — the alarm clock's own
excuse for not waking its owner — to `/output/entry.txt`. The line is a
single English sentence under the 200-character gate, built from concrete
alarm-clock detail: a 7 A.M. wake-up, six snoozes, being thrown across the
room, and a clock pun for the punchline.

## Run

```sh
python3 -P -s main.py
```

This writes `/output/entry.txt`. Set `OUTPUT_DIR` to write elsewhere when
testing locally. The program clears only the children of the output
directory (never the directory itself, which the grader bind-mounts) and
always produces byte-identical output.
