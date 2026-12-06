# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/sundalamoonron-ux/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/sundalamoonron-ux/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One-page newspaper front page summing up Sunday 6 December 2026's world news: the Fort Hood shooter executed by firing squad, a tunnel fire killing 26 in Fujian, Trump naming Mike Waltz press secretary, gunmen storming the Reko Diq gold mine in Pakistan, Gukesh drawing Game 8 at the World Chess Championship — plus an IN NUMBERS box and an ALSO TODAY strip (Indonesia's $194bn pipeline, UNESCO henna, TSMC's fifth Arizona fab). Six featured stories, each with a drawn scene, body text, a named source and a source badge.

The image is rendered at build time by `draw.py` (Pillow + DejaVu Serif/Sans, run on the builder's machine, kept in the workdir) and shipped as `entry.png`; the graded program `main.py` (standard library only) copies it byte for byte to the output directory, so both runs write identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
