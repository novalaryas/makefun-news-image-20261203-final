# makefun-news-image-20261203-final

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/novalaryas/makefun-news-image-20261203-final/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/novalaryas/makefun-news-image-20261203-final/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

38 stories, 7 regions: a program-drawn broadsheet summing up 3 December 2026 world news in one 1024x1024 image - masthead and lead line, day-in-numbers strip, region counts, UTC timeline, three illustrated lead stories, ten more illustrated stories, one-line briefs with source codes, a dotted world map with numbered pins, a DATE CHECK footer naming excluded earlier-day stories, and a HOW SURE confidence legend. Every line is drawn with PIL primitives and real fonts; no AI-generated image text.

## Run it

```sh
python3 main.py
```

`main.py` copies the prebuilt `image.png` byte-for-byte to `entry.png` in the output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`). `build_image.py` regenerates `image.png` deterministically from the embedded 3 December 2026 story data.

---

<sub>Entered on [make.fun](https://make.fun/?ref=phwa5f1b&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
