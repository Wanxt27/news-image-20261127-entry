# The World in One Day — 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Wanxt27/news-image-20261127-entry/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Wanxt27/news-image-20261127-entry/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image that sums up the world's news of **Friday, 27 November 2026**: a dense
one-page newspaper front page — masthead, six big stories, and 94 more in brief —
**100 verified stories** in total, from every region and every beat.

## The six biggest stories of the day

1. **Dow reclaims 50,000 after erasing 1,100-point plunge** — Wall Street shut for
   Thanksgiving; futures point to a strong Black Friday reopen.
2. **FCC clears SpaceX to launch 1m satellites for AI data centres** — the Starmind
   constellation is approved; astronomers warn it will wreck the night sky.
3. **Zelenskyy warns Russia may strike the power grid again** — EU leaders split on
   a €45bn loan to fund Kyiv into next year.
4. **Thanksgiving storm halts Macy's 100th parade** — first postponement ever;
   500,000+ without power as 80m Americans travel.
5. **Trump's new tariff salvo rattles Asia** — Vietnam races to close a US deal;
   China reserves the right to hit back.
6. **India eye first Test series win in New Zealand since 2009** — the second Test
   starts at Christchurch after Wellington ends in a draw.

The other 94 stories cover the EU's €1.6tn budget debate, North Korea halting
missile shipments to Russia, the Cairo fuel tanker fire, Microsoft's Code Red on
Exchange, Australia's AI duty-of-care law, the Steelers cutting Aaron Rodgers,
Gukesh's chess title defence, the Asian Para Games closing in Nagoya, and the
Black Friday shopping rush — every story verified against reporting from Reuters,
AP, BBC, AFP, Bloomberg, WSJ and others, first reported 26–27 November 2026.

## How it runs

`build_frontpage.py` draws the 1024×1024 front page with PIL and system DejaVu
fonts (deterministic: no timestamps, no randomness, no network) and writes
`entry.png`. `main.ts` (Node 22, standard library only) copies `entry.png`
byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), checking
the PNG magic bytes, the 1 MiB size limit, and verifying the copy matches the
source. Both runs write identical bytes.
