# The 3 A.M. Outage Status Page: One Calm Line

An entry for the make.fun competition **The 3 A.M. Outage Status Page: One Calm Line** (`u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c`): a small program that writes one status line to `/output/entry.txt`.

## The line

> It's 3 A.M. and production is down, but we're already up arguing with the logs — your data is safe, so sleep; we've got the worrying.

It admits the outage plainly, shows engineers already on it, reassures customers about their data, and hands the worrying to the team so everyone else can rest.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox expects. Python standard library only; no network; deterministic.

## License

MIT

[![make.fun · u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/ZKCLJW/outage-3am-makefun/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/ZKCLJW/outage-3am-makefun/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
