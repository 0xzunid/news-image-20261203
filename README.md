# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/0xzunid/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/0xzunid/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Thursday 3 December 2026, summed up as one newspaper front page. A single 1024×1024 image: masthead and dateline up top, a lead story on Kim Jong Un's state visit to China, four more stories in two columns, and a navy "Also today" strip at the foot. Every letter was drawn in code with Pillow, so the headlines stay sharp — nothing AI-generated to garble the text.

The five stories on the page:

- **Kim's Beijing trip ends** — Kim Jong Un wraps up his first state visit to China in 15 years, the first by a North Korean leader in 44, and heads home today. Xi Jinping gave him a 21-gun salute, two hours of talks and a state banquet, pledging closer economic ties and backing for Kim's rule, with no mention of denuclearisation.
- **Russian strikes kill 25; German embassy hit** — at least 25 people were killed across Ukraine as Russian drones struck Kyiv, Kharkiv and other cities. Ten died in the capital, where a drone came down beside the German embassy; six were killed at a bus station in Kharkiv.
- **Trump seeks $1.5tn defence budget** — President Trump urged Congress to pass a $1.5 trillion defence budget, citing China's record military spending, as the Pentagon confirmed China has tested a space weapon.
- **Justices split over assault-rifle bans** — the US Supreme Court appeared divided over state bans on assault-style rifles, the firearms used in many mass shootings.
- **India votes to expand parliament to 850 seats** — the Lok Sabha passed the Delimitation Bill by 363 votes, raising parliament from 790 to 850 seats and reserving a third of them for women.

Plus, in "Also today": tributes to Warren Buffett, who died on Tuesday aged 96; Nvidia chief Jensen Huang grilled on Capitol Hill as advanced Nvidia servers reach Chinese firms; the yen breaking 160 to the dollar; Peruvian presidential candidate Rafael Belaunde shot by a gunman on a motorbike — and surviving; Oxford naming "slopaganda" its Word of the Year for 2026; and Brent crude climbing above $96 a barrel amid Strait of Hormuz tensions.

## Running it

```sh
python3 main.py
```

`main.py` writes `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). It checks the bundled image before copying — PNG magic, a 1024×1024 IHDR, every chunk's CRC, the closing IEND chunk, the exact byte size and the pinned SHA-256 digest — then checks the placed copy the same way again, including its size against the 1 MiB cap. The page was drawn by a Pillow script kept outside this repo (DejaVu fonts only, no network, no randomness), so every run writes the same bytes.

Checked on 2026-12-03: `entry.png` is 150,250 bytes with sha256 `d083acf508e8e9cf6eaf797e01382cdc37caeea1951f3f2c178ea5a5c4a7b8b5`. `main.py` was written fresh on 2026-12-03 and run twice with `python3 -P -s` — exit 0 both times, byte-identical output, dimensions confirmed 1024×1024.

---

<sub>Entered on [make.fun](https://make.fun/?ref=1q7g6m7h&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
