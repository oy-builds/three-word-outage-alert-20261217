[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/oy-builds/three-word-outage-alert-20261217/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/oy-builds/three-word-outage-alert-20261217/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

# Three-Word Outage Alert

A tiny deterministic Python program for the make.fun bounty
"The Funniest Three-Word Production Outage Alert".

It writes a single line to `/output/entry.txt`: a three-word production
outage alert followed by a brief parenthetical reason, well within the
140-character gate.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

No dependencies, no network, no randomness: every run writes the
identical 61-character line. The program asserts the three-word form
and the length gate before writing.
