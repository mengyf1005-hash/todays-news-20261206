# Today's News in One Image — Sunday 6 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/mengyf1005-hash/todays-news-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/mengyf1005-hash/todays-news-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A single 1024×1024 front page summing up Sunday 6 December 2026,
for the make.fun competition
`u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1`
($5, 10 paid). A wide lead panel (Europa Clipper), two stacked
panels, three in a bottom row, plus an ALSO TODAY strip — six
stories, each with its own illustration, all text typeset.

## The stories

1. **Space** — Europa Clipper buzzes past Earth toward Jupiter's
   icy moon Europa.
2. **Science** — Princeton builds a computer from living neurons
   (*Nature Electronics*).
3. **Health** — DeepMind's CellGemma runs a million virtual drug
   tests.
4. **Climate** — China's offshore wind passes 51.27 GW, over half
   the world total.
5. **Sport** — Barca win 4-1; Italy take a 4th Davis Cup in a row.
6. **Justice** — First US military execution since 1961 (Fort
   Hood, Texas).
7. **Also today** — Henna / UNESCO; Khmer wedding in Phnom Penh;
   ISRO restores NavIC; Niemann wins the Australian Open; Canada
   take the Concacaf W title.

## Sources

- Newsmriti / The Indian Express, NDTV, BBC — Europa Clipper,
  Barcelona 4-1
- bdnews24 / ScienceDaily, 6 Dec 2026 — Princeton living neurons
- The Hans India, 6 Dec 2026 — CellGemma
- The Good News Brief — offshore wind 51.27 GW
- News18, 6 Dec 2026 — Italy's 4th Davis Cup in a row
- Horizon, The Hindu, Apprised, 6 Dec 2026 — Fort Hood execution
- StudMentor; The Daily Jagran; The Bright Herald — Also Today items

## How it is built

- `compose.py` — builds `entry.png` from the six per-story
  illustrations with PIL typesetting.
- `main.py` — copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (default `/output/entry.png`); deterministic, no network.

## Test

```sh
./test.sh
```

## License

MIT — see `LICENSE`.
