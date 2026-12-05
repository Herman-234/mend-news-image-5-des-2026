# The World in One Day — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Herman-234/mend-news-image-5-des-2026/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Herman-234/mend-news-image-5-des-2026/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the [make.fun bounty "Sum up 5 December's world news in one image"](https://make.fun/bounty/news-image-20261205) — a program that writes one 1024×1024 newspaper-style front page summing up Saturday 5 December 2026: **9 stories, 12 headlines, 6 regions**.

![entry.png](entry.png)

## The day's news in the picture

1. **Firing squad at Fort Hood (lead, USA)** — Supreme Court clears the way; first U.S. military execution in 65 years. Nidal Hasan, who killed 13 in the 2009 attack, set to die at 1 p.m. CT.
2. **Bitcoin below $50,000 (markets)** — slide deepens on encryption-security fears; crypto fear at a record low.
3. **Kyiv under fire (Ukraine)** — Russian strikes kill 25 and damage the German embassy; Berlin summons the envoy.
4. **Blast at Sarov (Russia)** — five dead in explosion at the nuclear research centre; officials say no radiation risk.
5. **Papua unrest: 62 dead (Indonesia)** — death toll rises after independence-anniversary violence.
6. **Bolton jailed (USA)** — ex-Trump adviser sentenced to six months for mishandling classified files.
7. **RBI lifts rate to 6% (India)** — central bank raises the repo rate 50 points to tame inflation.
8. **Four cheetah cubs (India)** — born at Kuno National Park; India's cheetah total now 66.
9. **Chess: Game 9 drawn (sport)** — Gukesh holds Sindarov to a draw; the Uzbek leads the title match by two points.

Also today: Lebanon attack wounds 3 soldiers, Gaza camps flooded by winter rains, Kim ends his China visit, World Soil Day. Sources: Reuters, BBC, USA TODAY, Wall Street Journal, Al Jazeera, The Hindu — all checked against public reporting on 5 December 2026.

## How it works

`gen_image.py` draws the front page with Pillow (run locally to regenerate `entry.png`). `main.py` is pure Python 3 standard library — no network, no clock, no randomness — and copies `entry.png` to `MAKEFUN_OUTPUT_DIR` (probed first), falling back to `/output` and then `./output`. Two runs write byte-identical files.

Run it:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
