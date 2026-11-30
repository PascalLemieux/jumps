# Text of notebook 3

The sentences of `03_microstructure_noise.ipynb` that quote the results added after the first version: the
intervals, the days of stress, the risk box and the post draft. The notebook fills in every `{...}` from its own
tables when it runs. Edit the wording here, never the numbers. A block starts at a `## key` line.

## claim_stress

- **In a crash the noise changes sign.** On {crash}, Bitcoin's tick returns had an autocorrelation of {bad[Tick return autocorrelation, lag 1]:.2f}, against {calm[Tick return autocorrelation, lag 1]:.2f} in the calm month, and a spread, read from trades alone, of {bad[Roll spread (bps)]:.1f} basis points. Volatility computed from every trade was {bad[Every trade / pre-averaged]:.1f} times the noise-robust figure, where October 2026 gave {calm[Every trade / pre-averaged]:.2f} times. When the book empties, Bitcoin becomes the textbook.
- **And on that day the zero is no longer safe.** The pre-averaged jump share of BTC reads between {crash_btc_lo:.1f}% and {crash_btc_hi:.1f}%, depending on the averaging window.

## practical

The practical reading of this table. A volatility computed from every trade is {ticks_over_right[BTC]:.2f} times the right number for BTC and {ticks_over_right[PSG]:.1f} times for PSG. On 5-minute bars PSG is still {bars_over_right[PSG]:.1f} times too high and ACM {bars_over_right[ACM]:.1f} times. Whatever is built on that volatility, a haircut, a margin or a limit, inherits the factor.

## intervals

One month is 31 days, so these shares carry sampling error. Resampling the days, the pre-averaged jump share of BTC is {pre[BTC]:.1f}%, with a 95% interval of {pre_lo[BTC]:.1f}% to {pre_hi[BTC]:.1f}%. Across the five liquid coins the intervals run from {liquid_lo:.1f}% to {liquid_hi:.1f}%. For PSG and ACM they are {pre_lo[PSG]:.1f}% to {pre_hi[PSG]:.1f}% and {pre_lo[ACM]:.1f}% to {pre_hi[ACM]:.1f}%. On 5-minute bars the BTC share is {bars[BTC]:.1f}%, with an interval of {bars_lo[BTC]:.1f}% to {bars_hi[BTC]:.1f}%.

The intervals of BTC, ETH and SOL lie just below zero, which a share cannot be. The estimator carries a small negative bias on these data, of about a point. Zero remains the reading.

## stress_noise

In the calm month Bitcoin's tick returns had no bounce: an autocorrelation of {calm[Tick return autocorrelation, lag 1]:.2f}, and a volatility on every trade that was {calm[Every trade / pre-averaged]:.2f} times the robust one. On {crash} the autocorrelation is {bad[Tick return autocorrelation, lag 1]:.2f} and the Roll spread {bad[Roll spread (bps)]:.1f} basis points. Volatility computed from every trade reads {bad[Volatility, every trade (%)]:.0f}%, against {bad[Volatility, pre-averaged (%)]:.0f}% after averaging: {bad[Every trade / pre-averaged]:.1f} times too high. The two other days of stress show the same turn, less violently: autocorrelations of {days[Tick return autocorrelation, lag 1][5 August 2024]:.2f} and {days[Tick return autocorrelation, lag 1][5 December 2024]:.2f}.

So the sign of the noise is not a property of the coin. It is a property of the book. With a full book and a tick of a thousandth of a basis point, Bitcoin's price creeps from trade to trade. When the book empties, trades print on either side of a wide spread, and Bitcoin bounces like a fan token. The second table shows the crash day for all seven coins: every autocorrelation is negative, and volatility from every trade is up to {worst_ratio:.0f} times the robust figure, for {worst_coin}.

The noise is also a cost. Read from trades over the whole of that day, the spread is {bad[Roll spread (bps)]:.1f} basis points in BTC and {coins[Roll spread (bps)][DOGE]:.0f} in DOGE. That is what leaving cost, before any impact.

## stress_share

Does the zero survive? On 5 August 2024 and 5 December 2024 it does. Across the three windows the pre-averaged jump share of BTC, ETH, SOL and DOGE stays between {aug_lo:.1f}% and {aug_hi:.1f}% on the first day and between {dec_lo:.1f}% and {dec_hi:.1f}% on the second. One day is a small sample, and that spread is its sampling error.

On {crash} it does not. BTC reads {crash_btc[theta = 0.5]:.1f}%, {crash_btc[theta = 1.0]:.1f}% and {crash_btc[theta = 2.0]:.1f}% at the three windows, and the four liquid coins range from {crash_lo:.1f}% to {crash_hi:.1f}%. Section 6 gave the rule: a result that moves with the window should not be trusted. By that rule the crash day has no reliable jump share, small or large. What it has is a tape that broke, and post 4 looks at it one second at a time.

## takeaway_stress

6. In a crash the noise changes sign. On {crash} Bitcoin bounced like a fan token, and volatility computed from every trade was {bad[Every trade / pre-averaged]:.1f} times too high. The direction of the bias follows the state of the book, not the coin.
7. The zero jump share holds in a calm month and on two days of stress. On the day of the crash the estimate moves with the window, from {crash_btc_lo:.1f}% to {crash_btc_hi:.1f}% for BTC, and settles nothing.

## risk

1. **The number.** A volatility computed from every trade is {ticks_over_right[BTC]:.2f} times the right figure for BTC in a calm month, {bad[Every trade / pre-averaged]:.1f} times on a crash day, and {ticks_over_right[PSG]:.1f} times for a fan token. On 5-minute bars the fan token is still {bars_over_right[PSG]:.1f} times too high.
2. **What it changes.** The sampling clock of a risk number has to fit the coin and the state of its book. A haircut or a margin built on the wrong clock carries that factor.
3. **What it does not show.** Quotes. The spread here is inferred from trades, over one calm month and three days of stress.

## post

# Post 3 draft

"Sample every 5 minutes to avoid microstructure noise." I tested that rule on {trades:.0f} million crypto trades. It fails in both directions, and in a crash it flips.

Post 3 of a series that went looking for jumps in crypto and found fast volatility. Post 2 showed when a jump test fires. This one shows what it measures.

Every trade of seven coins on Binance in October 2026, from Bitcoin to two football fan tokens, against a noise-robust estimate (pre-averaging).

The fan tokens are the textbook, on steroids.
- Trade-to-trade return autocorrelation: {ladder[Return autocorrelation, lag 1][PSG]:.2f}. Pure bid-ask bounce is -0.50.
- Volatility from every trade: {variance[Volatility, every trade (%)][PSG]:.0f}%. From 5-minute bars: {variance[Volatility, 5-minute bars (%)][PSG]:.0f}%. The right number: {variance[Volatility, pre-averaged (%)][PSG]:.0f}%.

Bitcoin is the textbook, backwards.
- Autocorrelation: {ladder[Return autocorrelation, lag 1][BTC]:.2f}. No bounce.
- Volatility from every trade: {variance[Volatility, every trade (%)][BTC]:.1f}%. From 5-minute bars: {variance[Volatility, 5-minute bars (%)][BTC]:.1f}%. Pre-averaged: {variance[Volatility, pre-averaged (%)][BTC]:.1f}%.
- Orders come in runs and the price trends from trade to trade. Looking closer removes variance.

Either way, raw ticks wreck jump measures. Bipower variation puts {raw_lo:.0f}% to {raw_hi:.0f}% of variance in jumps, because more than half of tick returns are exactly zero. Average the noise out and the jump share of BTC, ETH, SOL and DOGE is between {pre_lo4:.1f}% and {pre_hi4:.1f}%: zero, to within the error of the method.

That closes post 1. The jump share of BTC against bar size is a U: coarse bars turn slides into jumps, fine sampling starves bipower of non-zero returns. The noise-robust answer sits below the bottom of the U.

Then the crash of {crash}. Bitcoin's autocorrelation: {bad[Tick return autocorrelation, lag 1]:.2f}. Its spread, read from trades: {bad[Roll spread (bps)]:.0f} basis points, on a coin whose tick is a thousandth of one. Volatility from every trade: {bad[Every trade / pre-averaged]:.0f} times too high. When the book empties, Bitcoin becomes a fan token. And its jump share stops being zero with any confidence: {crash_btc_lo:.0f}% to {crash_btc_hi:.0f}%, depending on the averaging window.

In risk terms:

1. The number. Volatility from raw ticks is {ticks_over_right[BTC]:.2f} times the right figure for BTC in a calm month, {bad[Every trade / pre-averaged]:.0f} times in the crash, {ticks_over_right[PSG]:.1f} times for a fan token.
2. What it changes. The sampling clock of a risk number must fit the coin and the state of its book.
3. What it does not show. Quotes: the spread is inferred from trades.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

References:
Jacod, Li, Mykland, Podolskij and Vetter (2009), the pre-averaging approach. https://doi.org/10.1016/j.spa.2008.11.004
Christensen, Oomen and Podolskij (2014), Fact or friction. https://arxiv.org/abs/2602.10925

Next: if there are jumps, what kind? A few large ones, or an endless stream of small ones.

#quant #volatility #crypto #marketmicrostructure

---

Images to attach, in order: figures/03_btc_jump_share_curve.png (hero), figures/03_signature.png, figures/03_jump_share.png. Equation images in figures/03_eq_*.png if a carousel is used.
