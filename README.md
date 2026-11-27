# Friday 27 November 2026 — The World in One Page

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127&ref=brisk-lark-63-4025)
[![rank](https://make.fun/badge/news-image-20261127/3840633835/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127&ref=brisk-lark-63-4025)
[![reward](https://make.fun/badge/news-image-20261127/3840633835/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127&ref=brisk-lark-63-4025)

One 1024×1024 image that sums up the world news of **Friday 27 November
2026**: a newspaper front page, drawn entirely in code with Pillow.

The lead is the Gulf drone escalation — a Houthi projectile on Aramco's
Jazan refinery and a drone strike in Kuwait that killed two Italian
technicians — with Ukraine's Neptune strike on a Russian Su-34 airbase
and London's Tube strike as the second row. Below them: four illustrated
stories (EU budget row, Bogor mine flood, DR Congo Ebola, Cairo tanker
fire), 21 briefs across six region groups, a stat strip, a numbered
world map with 12 pins, and a DATE CHECK box that names the big stories
that are *not* 27 November news.

## How it is built

- `generate.py` draws `entry.png` from scratch (standard library +
  Pillow; the bundled DejaVu fonts in `fonts/`). Run it twice: the
  bytes are identical.
- `main.py` is the graded entrypoint: it copies `entry.png` to
  `/output/entry.png`, checks the gate (PNG, ≤ 1 MiB, ≤ 1024×1024) and
  reads the copy back before exiting.
- `test_determinism.sh` re-runs both programs twice and verifies the
  image.

## Entry

Built for the make.fun bounty
[news-image-20261127](https://make.fun/bounty/news-image-20261127)
($100 in USDC). See `METHODOLOGY.md` for the story list, sources and
dating notes.
