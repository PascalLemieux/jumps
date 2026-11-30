# Post 1 draft

Most "jumps" in crypto are not jumps.

On 10 October 2025, from 21:05 UTC, XRP lost 45% of its price in fifteen minutes on Binance. SOL lost 11%, ETH 11%, BTC 10%. On a 15-minute chart each is one candle. To a jump test that only sees candles, one candle is a jump.

This is post 1 of a series that went looking for jumps in crypto and found fast volatility.

Inside each candle, at 1-minute resolution:

- XRP: worst minute 42% of the move, half the move took 14 minutes.
- BTC: 43%, 12 minutes.
- ETH: 33%, 11 minutes.
- SOL: 24%, 6 minutes.

Slides, not gaps. And that day is the rule. Across the 50 largest 15-minute moves of each coin since listing, the biggest minute carries 28% to 31% of the move at the median.

So the verdict of a jump test depends on the clock. Bipower-variation jump share of BTC variance, same 3,307 days:

- 1-hour bars: 15%
- 5-minute bars: 7%
- 1-minute bars: 7%

At 1 minute the Barndorff-Nielsen-Shephard test still flags a jump on 34% of days. Nominal size: 1%.

Why: bipower variation removes jumps only if volatility is roughly constant across adjacent returns. A move that unfolds over ten minutes inside one bar breaks that, and the whole move is booked as a jump.

A small simulation shows which way the curve should bend. For a continuous path with volatility bursts, the jump share falls as sampling gets finer. For a pure-jump variance gamma process it rises towards 100%. From 1 hour down to 5 minutes, BTC bends like the continuous path.

One thing is changing. Among the 20 largest moves of each period, BTC's median move went from 9.9% in 2017-2020 to 4.5% in 2024-2026, and the moves where one minute carries over half went from 1 to 5. Smaller and faster. One-minute bars are becoming too coarse to call them.

In risk terms:

1. The number. Days with a 15-minute move above 5%, the whole margin at 20 times leverage: 26.5 a year for BTC in 2017-2020, 2.5 in 2024-2026, still 19.4 for XRP.
2. What it changes. A jump-diffusion calibrated on hourly bars carries 2.3 times the jump variance of one calibrated on 5-minute bars. Same prices.
3. What it does not show. Whether the book was there during the slide.

On equity and FX tick data, Christensen, Oomen and Podolskij (JFE 2014) put the jump share at about 1%, an order of magnitude below bar-based estimates. https://arxiv.org/abs/2602.10925

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

Next: intraday seasonality, or why the test cries jump at the same hours every day.

#quant #volatility #crypto #marketmicrostructure

---

Images to attach, in order: figures/01_crash_panel.png (hero), figures/01_event_panel.png, figures/01_jump_share_by_sampling.png, figures/01_three_worlds.png. Equation images in figures/01_eq_*.png if a carousel is used.
