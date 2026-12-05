# The World in One Page — Friday 4 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![make.fun rank](https://make.fun/badge/news-image-20261204/brianchang0215-ai/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![make.fun reward](https://make.fun/badge/news-image-20261204/brianchang0215-ai/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

## What the picture shows

One front page for one day, Friday 4 December 2026, with fifteen
stories that were checked against news reports of that day:

- A masthead that names the day, above a row of six numbers from
  the day's stories, each number pointing at the story it came from.
- The largest story, at the top: three tankers reported hit by mines
  in the Strait of Hormuz, beside a small schematic map of the strait
  with Iran, Oman and the three tankers marked. The claim is labelled
  CLAIM, because it had not been independently verified.
- Six stories in cards: the Kyiv shopping-mall strike, the missile
  intercepted over Riyadh (where accounts of the officers' deaths
  differ, so it is labelled DISPUTED), Nvidia's chief telling the
  US Senate that its chips were being smuggled into China, the
  Papua riots, flooding in Gaza and a planned stabilisation force,
  and the strongest El Nino on record according to the WMO.
- Six short items under "In brief", and two more in the footer,
  covering the Sarov blast, the US clemency signings, Kim Jong Un's
  return from China, India's rate rise, Pakistan's offer to host
  US-Iran talks, the tariff-refund lawsuit, the OECD growth
  forecast and Nepal's flood dead.
- Every story names its source and carries one status tag:
  CLAIM, DISPUTED, REPORTED, ON RECORD or OFFICIAL.

## How to run it

```sh
python3 main.py
```

The program reads `entry.png.b64`, decodes it, checks that the
result is a PNG within the size limit, and writes it to
`/output/entry.png`. It makes no network requests, and it writes
exactly the same bytes on every run.

## The finished picture

- A PNG of 1024 by 1024 pixels, 175,608 bytes, so under the
  1 MiB limit.
- Checked by running the program twice and comparing the two
  outputs byte for byte; both runs matched the verified picture.

Bounty page: [Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204)
