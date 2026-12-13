# A Knight Reviews His Player

[![make.fun](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/ciio11/game-character-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/ciio11/game-character-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

An entry for the make.fun bounty
[Your Game Character's One-Line Yelp Review of How You Play](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153):
a single English line of at most 199 characters, written by a video
game character rating the player who controls them.

## The review

> ★☆☆☆☆ He steers me into walls for ten minutes, calls it exploring,
> then Googles the puzzle. I am a sworn knight, not a Roomba with
> trauma. Would not be controlled again.

The grievance is specific — ten minutes of wall-steering dressed up
as exploring, then a search engine doing the thinking — and the
knight's dignity is what makes the Roomba comparison sting. It closes
the way a bad Yelp review should: with a refusal to come back.

## Running it

```bash
node main.ts
```

The program checks the line against the brief (one line, 1–199
characters, opening with its star rating; this one is 169), then
writes it as UTF-8 to `/output/entry.txt`, the file the judges read.
`main.py` does the same in Python.

## License

MIT — see [LICENSE](LICENSE).
