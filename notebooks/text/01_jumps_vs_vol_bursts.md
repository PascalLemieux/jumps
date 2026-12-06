# Text of notebook 1

The sentences of `01_jumps_vs_vol_bursts.ipynb` that quote results. The notebook fills in every `{...}` from
its own tables when it runs and shows each block under the cell that computed the numbers. Edit the wording
here, never the numbers. A block starts at a `## key` line.

## claim

- **One crash, minute by minute.** On {crash_day}, in the fifteen minutes from about {crash_start[XRP]} UTC, XRP lost {fall[XRP]:.0f}% of its price on Binance, SOL {fall[SOL]:.0f}%, ETH {fall[ETH]:.0f}% and BTC {fall[BTC]:.0f}%. On a 15-minute chart each is one candle. Inside, the worst single minute carried {crash_share_lo:.0f}% to {crash_share_hi:.0f}% of the move, and half of it took {crash_half_lo:.0f} to {crash_half_hi:.0f} minutes.
- **That day is the rule.** Across the fifty largest 15-minute moves of each coin since listing, the biggest minute carries {median_share_lo:.0f}% to {median_share_hi:.0f}% of the move at the median.
- **A test run on bars cannot see it.** The bipower jump share of {coin} variance is {share[1h]:.0f}% on hourly bars and {share[5m]:.0f}% on 5-minute bars, from the same prices. At 1-minute sampling the standard test flags a jump on {flagged[1m]:.0f}% of days, against a nominal 1%.
- **Large moves are getting smaller and faster.** Among the {top} largest moves of each period, the median move in BTC went from {size_old[BTC]:.1f}% in 2017-2020 to {size_new[BTC]:.1f}% in 2024-2026, and the moves in which one minute carries over half went from {fast_old[BTC]:.0f} to {fast_new[BTC]:.0f}. One-minute bars are becoming too coarse to classify them.

## crash

The four windows start within minutes of each other, between {crash_first} and {crash_last} UTC. XRP lost {fall[XRP]:.0f}% of its price in fifteen minutes, SOL {fall[SOL]:.0f}%, ETH {fall[ETH]:.0f}% and BTC {fall[BTC]:.0f}%.

None of the four is a gap. The worst single minute carried {crash_share[XRP]:.0f}% of the move in XRP, {crash_share[BTC]:.0f}% in BTC, {crash_share[ETH]:.0f}% in ETH and {crash_share[SOL]:.0f}% in SOL, and it took {crash_half_lo:.0f} to {crash_half_hi:.0f} minutes to cover half the distance. Even XRP, which lost {fall[XRP]:.0f}% of its price, lost it one minute at a time.

## own_moves

The table above lists the {shown} largest of {name}'s {all_moves} moves. Its first {drawn} rows are the moves drawn in the chart. Read the last two columns.

In these {shown} moves the biggest minute carries between {share_lo:.0f}% and {share_hi:.0f}% of the move, and it takes {half_lo:.0f} to {half_hi:.0f} minutes to cover half of it. One minute carries more than half the move in {shown_over_half} of the {shown}, and in {own_over_half} of the {all_moves}.

## top_moves

In the table above, the four coins say the same thing. The median share of the biggest minute is between {median_share_lo:.0f}% and {median_share_hi:.0f}% for every coin, and the median time to cover half the move is {half_time_lo:.0f} to {half_time_hi:.0f} minutes. At the median, the thinner books of XRP and SOL do not make the moves more sudden. Away from the median they can: one minute carries more than half the move in {thin_over_half} of {thin}'s top fifty, against {over_half[BTC]} for BTC.

## periods

The largest moves are old. Of {name}'s top fifty, {in_top50} date from 2024 or later. So the same question again, period by period, with the {top} largest moves of each. Each coin is compared between its first period and 2024-2026.

Large moves have become smaller. The median of the {top} largest went from {size_old[BTC]:.1f}% to {size_new[BTC]:.1f}% in BTC, from {size_old[ETH]:.1f}% to {size_new[ETH]:.1f}% in ETH, from {size_old[XRP]:.1f}% to {size_new[XRP]:.1f}% in XRP and from {size_old[SOL]:.1f}% to {size_new[SOL]:.1f}% in SOL. Days with a 15-minute move above {margin:.0%}, which is the whole margin of a position leveraged twenty times, went from {often_old[BTC]:.1f} a year to {often_new[BTC]:.1f} in BTC. XRP still has {often_new[XRP]:.1f} a year.

And faster. The median share of the biggest minute rose in every coin: from {minute_old[BTC]:.0f}% to {minute_new[BTC]:.0f}% in BTC, {minute_old[ETH]:.0f}% to {minute_new[ETH]:.0f}% in ETH, {minute_old[XRP]:.0f}% to {minute_new[XRP]:.0f}% in XRP and {minute_old[SOL]:.0f}% to {minute_new[SOL]:.0f}% in SOL. Moves in which one minute carries over half went from {fast_old[BTC]:.0f} to {fast_new[BTC]:.0f} of {top} in BTC, from {fast_old[ETH]:.0f} to {fast_new[ETH]:.0f} in ETH and from {fast_old[XRP]:.0f} to {fast_new[XRP]:.0f} in XRP. SOL went from {fast_old[SOL]:.0f} to {fast_new[SOL]:.0f}.

In the six largest {coin} moves since 2024 the biggest minute carries {latest_share_lo:.0f}% to {latest_share_hi:.0f}% of the move. Still slides, but less clearly than in section 2. A minute is a long time in this market now, and one-minute bars are becoming too coarse to say what a large move is made of. That takes ticks, and post 3.

## flagged

The two halves of the table do not measure the same thing. The jump share is a size: the part of the variance that the test puts down to jumps. A flagged day is a verdict: the test is confident that the jump share of that day is not zero, however small it is.

The verdict comes more easily on finer bars, because the test's margin of error shrinks with the number of returns in the day. With {n_hour} hourly returns, a day needs a jump share of at least {need_hour:.0f}% to be flagged. With {n_minute:,} one-minute returns, {need_minute:.0f}% can be enough. So for {coin} the jump share falls from {own_share[1h]:.1f}% on hourly bars to {own_share[1m]:.1f}% at 1 minute, while the days flagged rise from {own_flagged[1h]:.1f}% to {own_flagged[1m]:.1f}%. The jumps get smaller, and the test fires on less.

At 1 minute, jumps are not the only way for a day to reach a few percent. Volatility that changes from one bar to the next does it, and so do bars with no price change, {still:.1f}% of {coin}'s over the last 12 months, and the bounce between bid and ask. Posts 2 and 3 take these in turn.

## bar_size

Three things to read off this chart.

- **The jump share depends on the clock.** For {coin} it is {share[1h]:.1f}% on hourly bars, with a 95% interval of {share_lo[1h]:.1f}% to {share_hi[1h]:.1f}%, and {share[5m]:.1f}% on 5-minute bars, with an interval of {share_lo[5m]:.1f}% to {share_hi[5m]:.1f}%. The same {days:,} days, the same prices, and {hourly_over_5m:.1f} times the jump variance. At 1 minute it reads {share[1m]:.1f}%.
- **Thinner coins do not have more jumps.** On 5-minute bars the jump share is {share_all[XRP][5m]:.1f}% for XRP and {share_all[SOL][5m]:.1f}% for SOL, against {share_all[BTC][5m]:.1f}% for BTC and {share_all[ETH][5m]:.1f}% for ETH.
- **The test fires everywhere.** At 1-minute sampling it rejects "no jumps" on {flagged_lo:.0f}% to {flagged_hi:.0f}% of all days across the four coins, against a nominal 1%. Part of that is real jumps, part of it is intraday seasonality of volatility, which also violates the locally-constant assumption. That is post 2.

## worlds

In the simulation the bursts world falls from {bursts[1h]:.1f}% at one hour to {bursts[5s]:.1f}% at five seconds, the Poisson world settles at {poisson[5s]:.1f}%, and variance gamma rises to {gamma[5s]:.1f}%.

Down to 5 minutes every coin bends the way the continuous worlds do, not the way a pure-jump process does. That rules out "a variance gamma process with nothing else" for all four on this evidence. Between 5 minutes and 1 minute the jump share ticks up for {rises}, which is the direction a pure-jump component would push it. Whether that uptick is intraday seasonality, microstructure noise or genuine small jumps is exactly what posts 2 and 3 are for.

## takeaways

1. The largest 15-minute moves are multi-minute slides, not discontinuities, for all four coins. The biggest single minute carries {median_share_lo:.0f}% to {median_share_hi:.0f}% of the move at the median.
2. The crash of {crash_day} was no exception: {crash_share_lo:.0f}% to {crash_share_hi:.0f}% of the move in the worst minute, in four coins at once.
3. At the median, less liquid coins do not move more suddenly. Moves dominated by one minute are more frequent in {thin}: {thin_over_half} of its top fifty, against {over_half[BTC]} for BTC.
4. A bar-based jump test cannot see the difference. Its jump share and its rejection rate are properties of the bar size as much as of the price.
5. From hourly to 5-minute bars the empirical jump share falls or stays flat, which is the signature of a continuous path with bursts, not of a pure-jump process.
6. Large moves have become smaller and faster. One-minute bars are becoming too coarse to classify the recent ones.
7. On equities and FX tick data, Christensen, Oomen and Podolskij found that jumps account for about 1% of total price variation, an order of magnitude below estimates from lower-frequency data. These coins at 1 minute are still well above that. Post 2 explains when the test fires, and post 3 takes the bite out of the jump share.

## risk

1. **The number.** Days with a 15-minute move above {margin:.0%}, the whole margin of a position leveraged twenty times: {often_old[BTC]:.1f} a year in BTC in 2017-2020 and {often_new[BTC]:.1f} a year in 2024-2026. XRP still has {often_new[XRP]:.1f}.
2. **What it changes.** A jump-diffusion calibrated on hourly {coin} bars carries {hourly_over_5m:.1f} times the jump variance of one calibrated on 5-minute bars, from the same prices. Gap risk read off bars is mostly the bar.
3. **What it does not show.** Whether the book was there during the slide, and anything faster than one minute.

## post

# Post 1 draft

Most "jumps" in crypto are not jumps.

On {crash_day}, from {crash_start[XRP]} UTC, XRP lost {fall[XRP]:.0f}% of its price in fifteen minutes on Binance. SOL lost {fall[SOL]:.0f}%, ETH {fall[ETH]:.0f}%, BTC {fall[BTC]:.0f}%. On a 15-minute chart each is one candle. To a jump test that only sees candles, one candle is a jump.

This is post 1 of a series that went looking for jumps in crypto and found fast volatility.

Inside each candle, at 1-minute resolution:

- XRP: worst minute {crash_share[XRP]:.0f}% of the move, half the move took {crash_half[XRP]:.0f} minutes.
- BTC: {crash_share[BTC]:.0f}%, {crash_half[BTC]:.0f} minutes.
- ETH: {crash_share[ETH]:.0f}%, {crash_half[ETH]:.0f} minutes.
- SOL: {crash_share[SOL]:.0f}%, {crash_half[SOL]:.0f} minutes.

Slides, not gaps. And that day is the rule. Across the 50 largest 15-minute moves of each coin since listing, the biggest minute carries {median_share_lo:.0f}% to {median_share_hi:.0f}% of the move at the median.

So the verdict of a jump test depends on the clock. Bipower-variation jump share of BTC variance, same {days:,} days:

- 1-hour bars: {share[1h]:.0f}%
- 5-minute bars: {share[5m]:.0f}%
- 1-minute bars: {share[1m]:.0f}%

At 1 minute the Barndorff-Nielsen-Shephard test still flags a jump on {flagged[1m]:.0f}% of days. Nominal size: 1%.

Why: bipower variation removes jumps only if volatility is roughly constant across adjacent returns. A move that unfolds over ten minutes inside one bar breaks that, and the whole move is booked as a jump.

A small simulation shows which way the curve should bend. For a continuous path with volatility bursts, the jump share falls as sampling gets finer. For a pure-jump variance gamma process it rises towards 100%. From 1 hour down to 5 minutes, BTC bends like the continuous path.

One thing is changing. Among the {top} largest moves of each period, BTC's median move went from {size_old[BTC]:.1f}% in 2017-2020 to {size_new[BTC]:.1f}% in 2024-2026, and the moves where one minute carries over half went from {fast_old[BTC]:.0f} to {fast_new[BTC]:.0f}. Smaller and faster. One-minute bars are becoming too coarse to call them.

In risk terms:

1. The number. Days with a 15-minute move above {margin:.0%}, the whole margin at 20 times leverage: {often_old[BTC]:.1f} a year for BTC in 2017-2020, {often_new[BTC]:.1f} in 2024-2026, still {often_new[XRP]:.1f} for XRP.
2. What it changes. A jump-diffusion calibrated on hourly bars carries {hourly_over_5m:.1f} times the jump variance of one calibrated on 5-minute bars. Same prices.
3. What it does not show. Whether the book was there during the slide.

On equity and FX tick data, Christensen, Oomen and Podolskij (JFE 2014) put the jump share at about 1%, an order of magnitude below bar-based estimates. https://arxiv.org/abs/2602.10925

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

Next: intraday seasonality, or why the test cries jump at the same hours every day.

#quant #volatility #crypto #marketmicrostructure

---

Images to attach, in order: figures/01_crash_panel.png (hero), figures/01_event_panel.png, figures/01_jump_share_by_sampling.png, figures/01_three_worlds.png. Equation images in figures/01_eq_*.png if a carousel is used.
