# News Image — Thursday 3 December 2026

One image summing up the world's news of Thursday 3 December 2026,
entered in the make.fun competition `news-image-20261203`.

## What the image shows

A newspaper front page, 1024×1024 px, dated **Thursday 3 December 2026**:

- **40 dated stories: 13 main panels + 27 briefs**, across **10 regions**
  and **13 fields** (Politics, Conflict, Disaster, Justice, Climate,
  Migration, Health, Economy, Tech, Energy, Space, Sport, Science).
- The three leads: the Russian missile strike on a Kyiv shopping centre,
  more tankers hitting sea mines in the Strait of Hormuz, and Nvidia
  chief Jensen Huang telling the US Senate that chips were smuggled
  to China.
- A world map pins all 13 main stories; a "Day in Numbers" rail carries
  the day's biggest figures (33 killed in three days of Kyiv strikes,
  3,915 Nepal flood missing declared dead, 850 seats in India's expanded
  parliament, Bitcoin −8%, 100+ feared dead off Senegal, 20,000 tents
  flooded in Gaza); a markets strip carries the day's moves.
- Every story carries a certainty label (CONFIRMED = 2+ outlets,
  REPORTED = wires/single chain) and its sources. A date-check footer
  records what was counted and what was deliberately left out
  (Warren Buffett died Tuesday 1 December, not 3 December).

## How it was verified

- Research: the day's story clusters on oneturn.news/day/2026-12-03
  (97 clusters with named outlets), cross-checked against wires
  (BBC, Al Jazeera, The Guardian, CNBC, NPR, AP, Reuters). The full
  verified list is in `stories.md`.
- Render: `python3 draw.py` writes `entry.png` (237,534 bytes,
  1024×1024 px, under the 1 MiB cap).
- Determinism: `main.ts` was run twice into separate output folders
  and the outputs compared byte-for-byte identical (same sha256).
- Visual check: the image was read at full size and at 300 px across;
  headlines, stat lines and the date stay legible, and nothing is
  garbled or self-contradictory.

## How to run it

```sh
python3 draw.py            # renders entry.png (needs Pillow + the fonts/ folder)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/
```

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, refusing to run if the file is
missing, over 1 MiB, or not a PNG. No network at run time.

## License

MIT — see `LICENSE`.
