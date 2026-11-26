# THE WORLD — Wednesday 25 November 2026

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/dhamskie-ai/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/dhamskie-ai/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

One image that sums up Wednesday 25 November 2026's world news, in the style of
a dense classic broadsheet: **THE WORLD**.

## What's on the front page

- **Lead 1 — Markets' wildest day:** Wall Street lived two sessions in one day —
  a morning crash (S&P 500 −3.2%, Nasdaq −4.6%, Dow −1,100 points) then a
  dramatic comeback; the Dow erased it all and closed at a record 50,182.95
  (+0.33%), the S&P down just 0.25% to 7,182.78.
- **Lead 2 — War in Europe:** Ukraine struck deep overnight — Syzran and
  Kuibyshev refineries in Samara, Savasleyka airfield (five jets disabled), and
  its Blysk combat laser destroyed a Russian Geran drone. Poland will create a
  no-fly zone near the Ukraine border.
- **Lead 3 — Middle East on edge:** a Houthi missile hit Riyadh's tallest tower
  (11 wounded, the second such attack in a week); the Houthis also claim a strike
  on Saudi Arabia's largest oil refinery, pushing oil up 3%.
- **Stories 4–35:** Trump's new tariffs on 14 economies, Huawei's conviction,
  Nvidia's Huang reinstated as CEO, the DOJ's 800-defendant anti-scam crackdown,
  the CIA/ODNI breach, Shenzhou-24 docking at Tiangong, the Netanyahu bribery
  case, the Cairo fuel fire, Bangladesh's 36% wage rise, Lille stunning Bayern
  and LeBron's first 76ers triple-double — and more.

## Date discipline

Every story is dated Wednesday 25 November 2026. Market figures are Wednesday's
close, reported the same day. Nothing in the image is invented; all 35 stories
and all market figures come from verified reporting (Reuters, Barchart,
Investopedia, Motley Fool, ISW, UEFA, AP, Daily Summary, Finnhub, 10 Things).

## Run it

```sh
python3 main.py
```

Copies `entry.png` (1024×1024, ≤1 MiB) to `/output/entry.png` after
validating it: PNG magic bytes, IHDR 1024×1024 / depth 8 / colour type 2 or 6,
CRC of every chunk, non-empty IDAT, empty IEND as the final chunk, size
≤1 MiB, and an embedded SHA-256 match.

## How the image was made

`entry.png` is rendered deterministically with Pillow (DejaVu Serif/Sans)
from a fixed script — no timestamps, no randomness, no network — so two runs
produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
