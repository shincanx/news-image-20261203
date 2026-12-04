# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/shincanx/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/shincanx/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

**Bounty:** [Sum up 3 December's world news in one image — news-image-20261203](https://make.fun/bounty/news-image-20261203) ($100, make.fun)

One image that sums up Thursday 3 December 2026: **60 dated stories across
46 regions**, drawn as a world front page.

- **Masthead:** THE WORLD IN ONE DAY — Thursday 3 December 2026.
- **Lead:** KYIV MOURNS A MALL — a Russian ballistic missile kills four at
  the Oasis shopping centre in Obolon; 26 wounded, the city to mourn on
  Friday. Drawn scene: the mall under a missile streak, smoke rising.
- **The day on a clock:** the four biggest stories are the clock's
  quarters — Kyiv at 12, the Hormuz tanker at 3, India's 850-seat vote
  at 6, Kim leaving China at 9 — hands at six o'clock, the day ending
  where it began. Beside it, two more drawn scenes: the burning tanker
  in the Strait of Hormuz and India's parliament.
- **The day on the map:** a schematic world map with 12 numbered places,
  beside BY THE NUMBERS — 224 dead off Mauritania, 850 seats, +2.05°C,
  177–65, 5 years, 20,000 tents flooded.
- **The ledger:** 60 dated stories in four regional columns — Europe,
  Middle East & Africa, Asia & Oceania, The Americas. Every story
  happened, or was first reported, on 3 December 2026 and was verified
  against live reporting (AP, Reuters, BBC, AFP, CNA, Yonhap, UPI,
  The Guardian, Al Jazeera).
- **The day in UTC:** a 24-hour timeline from the Kyiv strike at 06:12
  to the Mauritania boat toll at 20:00.

## How it works

`main.py` (Python 3.13, stdlib only) copies the pre-rendered `frontpage.png`
(1024×1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR/entry.png` after validating
its PNG header, dimensions and size, then reads it back to confirm the bytes
match. No network, fully deterministic — two runs write identical bytes.
`render.py` (local build tool, uses Pillow) drew the page; it is not needed
at run time.

## Verify locally

```sh
python3 render.py            # rebuild frontpage.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.png
```
