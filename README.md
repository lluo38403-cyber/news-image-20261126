# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/lluo38403-cyber/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/lluo38403-cyber/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

make.fun entry: sum up Thursday 26 November 2026's world news in one image. See the bounty at https://make.fun/bounty/news-image-20261126.

## The image

`entry.png` (1024×1024, PNG) is a one-page newspaper front page drawn by
`draw_news.py` (Pillow, deterministic, no network). Six stories, all
reported on 26 November 2026:

1. Storm postpones Macy's 100th Thanksgiving parade in New York (US)
2. US proposes new tariffs on Brazilian imports, including 10% on aircraft (Trade)
3. Bangkok oil depot explosion injures nine, three critically (Asia)
4. UK net migration falls to 77,000, lowest since 1997 (UK)
5. Iranian drone strike in Kuwait kills two Italians (Middle East)
6. China launches the Shenzhou-24 crewed spaceship (Space)

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`) after
checking the PNG magic, the 1024×1024 IHDR size, the IEND chunk and the
1 MiB cap, so both graded runs write identical bytes.

Regenerate the image with:

```sh
python3 draw_news.py
```

## License

MIT — see `LICENSE`.
