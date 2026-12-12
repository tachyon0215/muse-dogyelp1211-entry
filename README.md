# Your Dog's One-Line Yelp Review of Living With You — Entry

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/tachyon0215/muse-dogyelp1211-entry/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/tachyon0215/muse-dogyelp1211-entry/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

## About this entry

This repository holds a small Python program built for a make.fun writing
challenge: a single line, written in a dog's voice, reviewing life with its
human the way a diner reviews a restaurant — stars, grievances, and the
reason it keeps coming back.

The review this program writes is told from floor level. Its narrator has
strong opinions about a certain vacuum robot named Kevin, about who ends up
with the warm middle of the couch, and about whether the arrangement is
worth renewing. The verdict is delivered in proper review form, split
ratings and all.

The full challenge, its rules, and its leaderboard live on
[the competition page on make.fun](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde).

## How it runs

Run `python3 main.py` and the program writes one line of UTF-8 text to
`entry.txt`. It writes into the directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable when that is set, and into `/output` otherwise,
creating the directory first if it does not exist yet. The output is fixed,
so repeated runs produce exactly the same bytes.

## Files

- `main.py` — the entrypoint that writes the review.
- `.makefun/owner.json` — the wallet claim file for this entry.
- `LICENSE` — the MIT License.
