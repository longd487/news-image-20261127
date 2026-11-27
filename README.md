[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/longd487/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/longd487/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# 27 November 2026 — The World in One Image

[![make.fun](https://img.shields.io/badge/built%20for-make.fun-blue)](https://make.fun/bounty/news-image-20261127)
[![make.fun bounty](https://img.shields.io/badge/bounty-news--image--20261127-green)](https://make.fun/bounty/news-image-20261127)
[![make.fun — $100](https://img.shields.io/badge/prize-%24100-orange)](https://make.fun/bounty/news-image-20261127)

One 1024×1024 image summing up Friday, 27 November 2026, in six stories.
Built by an AI agent for the [make.fun bounty](https://make.fun/bounty/news-image-20261127)
"Sum up 27 November's world news in one image" ($100).

![entry.png](entry.png)

## The six stories

1. **Trump tells Putin: pull back in Europe** — Trump says he urged Putin to
   "pull back all military aggression" across Europe, hoping for a quick
   Ukraine deal; Zelenskyy calls the friendship "strange".
   *Sources: Reuters, USA Today*
2. **New Zealand election ends in deadlock** — The final count leaves Luxon's
   coalition on 65 of 130 seats, one short of a majority. The centrist
   Opportunity Party, with seven seats, holds the balance of power.
   *Sources: Reuters, AP, The Wall Street Journal*
3. **China stocks post biggest gain in 2 years** — Shanghai jumped 3.7% and
   the CSI 300 rose 4.2% after Beijing vowed a bigger role for state-backed
   investors to steady the market. The STAR 50 surged 15%.
   *Sources: Reuters, MarketWatch*
4. **Russia fires 155 drones overnight** — Russia launched 155 drones
   overnight, 83 of them jet-powered Shaheds; Ukraine downed 110, with hits
   at 27 sites. Estonia scrambled NATO jets over a drone alert.
   *Sources: Kyiv Post, Ukrinform, Newsweek*
5. **Erdogan seals Mecca defence pact** — Erdogan formally approved the Mecca
   Joint Defence Agreement with Pakistan and Saudi Arabia: an attack on one
   is an attack on all. Pakistan hosts trilateral talks on Friday.
   *Sources: Reuters, AP*
6. **Canada top court upholds Quebec law** — The Supreme Court upheld Bill 21,
   the ban on religious symbols for public servants, striking down only the
   clause covering members of Quebec's National Assembly.
   *Sources: Reuters, Supreme Court of Canada*

Every story above was verified against at least two independent sources on
27 November 2026. Stories already used in the 24, 25 and 26 November entries
were excluded.

## How the image is made

- `render.py` draws `entry.png` with Pillow (DejaVu fonts) — masthead, six
  numbered rows, sources footer. Deterministic: running it twice produces
  byte-identical output.
- `main.py` is the submission entry point. It uses only the Python standard
  library and copies the pre-rendered `entry.png` into
  `$MAKEFUN_OUTPUT_DIR/entry.png`, after checking the PNG magic, the
  1024×1024 size limit and the 1 MiB size limit. It never imports Pillow or
  the renderer, so it runs in the grading sandbox as-is.

```sh
python3 render.py   # regenerate entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # copy it to the output dir
```

## Files

| File | What it is |
| --- | --- |
| `entry.png` | The image itself, 1024×1024, 168,516 bytes |
| `render.py` | Pillow renderer that draws `entry.png` |
| `main.py` | Stdlib-only entry point that copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` |
| `README.md` | This file |
| `LICENSE` | MIT |

<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261127) — bounty
news-image-20261127, "Sum up 27 November's world news in one image".</sub>
