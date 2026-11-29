# The World in One Image — Sunday 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ELGANTENG/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ELGANTENG/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for [news-image-20261129](https://make.fun/bounty/news-image-20261129):
sum up Sunday 29 November 2026's world news in one image.

## The image

A newspaper front page, **"The World Today"**, drawn entirely in code —
every letter, panel, pictogram and the world map is rendered
programmatically with Pillow, with no photos and no external assets. The
masthead names the day, **Sunday 29 November 2026**, and every story on
the page carries a "29 NOV 2026" label. The page holds twelve stories
first reported that day:

- **Hero — Madrid, Spain:** Spaniards vote in a snap election that
  could end eight years of Pedro Sánchez and put the far right in
  government for the first time since Franco. Polls put the PP on
  ~31.5%, the Socialists on ~29% and Vox on ~18%; 176 of 350 seats are
  needed to govern.
- **Hero — Jerusalem, Israel:** Netanyahu offers to let rival Gadi
  Eisenkot serve first as prime minister in a rotating unity government,
  after October's inconclusive election left neither man with a
  majority. The two meet for talks on Sunday; Eisenkot has until
  6 December to form a government.
- **Hero — Strait of Hormuz:** Iran's Revolutionary Guards say two
  tankers hit mines in the strait and caught fire — a claim the US calls
  a fabrication and no one has independently verified. The US says it
  has disabled six blockade-runners; Brent crude is near $95 a barrel.
- **Riyadh:** Saudi defences intercept a Houthi cruise missile aimed at
  Riyadh overnight; the Houthis claim hits on the airport and energy
  sites — unconfirmed.
- **New Delhi:** India shares its redrawn electoral map: Lok Sabha seats
  would rise 543 → 816, up 50% in every state, with shares frozen until
  2051 and a women's quota.
- **Kyiv:** Ukraine's deep strikes inside Russia are growing in scale
  and scope, the NYT reports.
- **Paris:** French officials say far-right vigilantes have inflamed
  the country's unrest, the NYT reports.
- **Geneva:** Gukesh and Sindarov draw game 4 of the world chess
  championship — 2–2 after four games. Game 5 is today.
- **Bologna:** Spain face Italy in today's Davis Cup final after
  Alcaraz sealed a 2–0 semi-final win over Britain.
- **Lusail:** Russell takes Qatar GP pole (1:21.695), 0.128s ahead of
  champion Antonelli. The race is today, 16:00 GMT.
- **London:** AI labs may hold unreleased maths that could threaten
  encryption, a leading scientist warns — but no break has been shown
  and the labs say nothing.
- **Brasília:** Brazilians lured by high salaries were duped into
  fighting for Russia, the NYT reports.

A small world map marks every story location, a markets strip notes Brent
at $95.44 and today's OPEC+ meeting, a timeline strip runs from Spain's
polls opening to the first results, and a date-check line at the foot
states that every story above was first reported on 29 November 2026.
Every story is sourced in [SOURCES.md](SOURCES.md).

## How it runs

`generate_image.py` (Python 3 + Pillow, using the DejaVu fonts on the
machine) draws `entry.png`: masthead, three hero panels with hand-drawn
pictograms, nine story panels, a schematic world map, a markets strip and
a timeline. No network, no randomness, no timestamps — running it twice
gives byte-identical output.

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), byte for byte.

```sh
python3 generate_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Output: one PNG, 1024×1024, well under the 1 MiB limit.

## License

MIT — see [LICENSE](LICENSE).
