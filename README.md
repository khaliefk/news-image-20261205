# The World's News — Saturday 5 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![make.fun rank](https://make.fun/badge/news-image-20261205/khaliefk/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205#leaderboard)
[![make.fun reward](https://make.fun/badge/news-image-20261205/khaliefk/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205#leaderboard)

One image summing up the world's news of **Saturday 5 December 2026**, built
for the make.fun bounty `news-image-20261205`.

`main.py` draws the 1024×1024 editorial image with Pillow when it is
available (supersampled 2×, then downscaled) and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). In a
standard-library-only sandbox it copies the bundled `entry.png` byte for
byte, so two runs always produce identical bytes.

## The stories

The selection follows the 5 December 2026 news cycle as reported in
Asia-Pacific morning editions of 5 December: Friday events in the Americas
and Europe fall on 5 December across Asia-Pacific time zones, while the
Reko Diq attack and the Australian heatwave are 5 December local stories.

1. **Lead — AI fear crashes the markets (global).** Bitcoin fell below
   $50,000 for the first time since August 2024, closing Friday at $48,688,
   after the NSA warned AI discoveries could affect today's encryption.
   Nvidia dropped about 9% and the Nasdaq about 2%; US payrolls fell by
   6,000 in November against forecasts of a 90,000 gain, days before the
   Federal Reserve's 9 December rate decision.
   Sources: [WSJ](https://www.wsj.com/finance/currencies/bitcoin-falls-on-mounting-encryption-security-concerns-cdb50de3),
   [Investopedia](https://www.investopedia.com/the-latest-cybersecurity-news-may-have-been-the-last-straw-for-crypto-investors-btc-12323411),
   [Reuters](https://www.reuters.com/business/view-soft-november-jobs-report-complicates-fed-math-2026-12-04/),
   [XTB daily summary](https://www.xtb.com/int/market-analysis/news-and-research/daily-summary-historic-sell-off-in-bitcoin-and-ai-stocks)
2. **Americas — Bolton jailed.** Former Trump national security adviser
   John Bolton was sentenced to six months in prison and a $2.25 million
   fine for mishandling classified information shared with his family.
   Source: [CNN](https://www.cnn.com/2026/12/04/politics/john-bolton-sentencing?cid=external-feeds_iluminar_meta)
3. **Asia — Mine hostages.** Militants attacked a camp at Barrick Mining's
   Reko Diq copper-gold project in Pakistan's Balochistan province and took
   several people hostage, including foreign nationals; security forces
   launched a rescue operation.
   Source: [Reuters](https://www.reuters.com/world/asia-pacific/militants-attack-barricks-reko-diq-project-pakistan-take-hostages-2026-12-04/)
4. **Middle East — Iran opens up.** Iranian President Masoud Pezeshkian
   said Iran is ready for dialogue and a peaceful resolution of its
   conflict with the United States; Pakistan's Prime Minister Shehbaz
   Sharif offered to host talks in Islamabad.
   Sources: [Reuters](https://www.reuters.com/world/asia-pacific/iranian-president-says-iran-is-ready-dialogue-with-us-2026-12-04/),
   [Reuters](https://www.reuters.com/world/asia-pacific/pakistan-pm-offers-host-iran-us-talks-islamabad-2026-12-04/)
5. **Europe — Lagarde leads Davos.** The World Economic Forum's board
   elected outgoing ECB President Christine Lagarde as its next chair,
   starting in the second half of March, succeeding founder Klaus Schwab.
   Sources: [Reuters](https://www.reuters.com/business/davos/christine-lagarde-elected-next-world-economic-forum-chair-2026-12-04/),
   [World Economic Forum](https://www.weforum.org/media/christine-lagarde-wef-chair-world-economic-forum)
6. **Climate — Australia bakes.** Sydney Airport and Richmond reached
   41.7°C as December heat records fell across New South Wales; record
   grid demand of 41.38 GW was met by a record 30.28 GW of wind and solar
   output with batteries supporting the grid.
   Sources: [The Guardian (syndicated)](https://dailyfoxnews.com/news/101577/scorcher-heatwave-across-australia-sees-temperature-in-sydney-top-41c-and),
   [RenewEconomy](https://reneweconomy.com.au/record-renewables-output-and-batteries-protect-grid-as-heatwave-sparks-highest-ever-demand-levels/)
7. **Sport — Chess (ticker).** Javokhir Sindarov drew Game 9 with world
   champion Gukesh Dommaraju in Geneva and leads the World Championship
   match 5.5–3.5, two points from the title with five games to play.
   Source: [Chess.com](https://www.chess.com/news/view/2026-fide-world-chess-championship-game-9?page=2)

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024×1024 PNG, under 1 MiB, identical on re-runs)
```
