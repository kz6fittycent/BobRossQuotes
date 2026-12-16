[![bobrossquotes](https://snapcraft.io/bobrossquotes/badge.svg)](https://snapcraft.io/bobrossquotes) [![🧪 Snap](https://github.com/kz6fittycent/BobRossQuotes/actions/workflows/snap.yml/badge.svg)](https://github.com/kz6fittycent/BobRossQuotes/actions/workflows/snap.yml)

# BobRossQuotes

A collection of quotes from Bob Ross: run it and get one of 73 quotes from The Joy of Painting in a speech bubble, with Bob in ASCII art.

![bobrossquotes in a terminal](store/screenshots/3-little-weird.png)

## To install:

`sudo snap install bobrossquotes`

Or use `pip` (PyPI still has 1.1, with the original 48 quotes):
`pip install bobross`

## To run:

From your terminal:

Snap command: `bobrossquotes`

If installed via `pip`: `bobross`

## Adding quotes

Quotes live one per line in `libbobross/data/quotes`.

## Releases

`.github/workflows/snap.yml` spell-checks, builds all five architectures, scans and reviews the snap on every pull request. On a push to `master`, every Monday and on a manual run it also uploads straight to `latest/stable`. The snap version is the newest git tag, so tag a release (`git tag -a v1.3`) and push the tag with the commit.

## Store assets

`store/` holds the snap listing art: `icon.svg`/`icon.png` (original art, 512×512), `banner.png` (2160×720, from `banner.py` + `term.txt`) and four screenshots in `store/screenshots/` (real xterm under Xvfb, see `shoot.sh`).

This is a fan project. It is not affiliated with or endorsed by Bob Ross Inc.

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=kz6fittycent/BobRossQuotes&type=Date)](https://star-history.com/#kz6fittycent/BobRossQuotes&Date)
