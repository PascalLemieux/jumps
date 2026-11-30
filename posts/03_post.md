# Post 3 draft

"Sample every 5 minutes to avoid microstructure noise." I tested that rule on 53 million crypto trades. It fails in both directions, and in a crash it flips.

Post 3 of a series that went looking for jumps in crypto and found fast volatility. Post 2 showed when a jump test fires. This one shows what it measures.

Every trade of seven coins on Binance in October 2026, from Bitcoin to two football fan tokens, against a noise-robust estimate (pre-averaging).

The fan tokens are the textbook, on steroids.
- Trade-to-trade return autocorrelation: -0.48. Pure bid-ask bounce is -0.50.
- Volatility from every trade: 261%. From 5-minute bars: 90%. The right number: 53%.

Bitcoin is the textbook, backwards.
- Autocorrelation: 0.00. No bounce.
- Volatility from every trade: 18.6%. From 5-minute bars: 33.1%. Pre-averaged: 33.1%.
- Orders come in runs and the price trends from trade to trade. Looking closer removes variance.

Either way, raw ticks wreck jump measures. Bipower variation puts 21% to 56% of variance in jumps, because more than half of tick returns are exactly zero. Average the noise out and the jump share of BTC, ETH, SOL and DOGE is between -1.9% and -0.4%: zero, to within the error of the method.

That closes post 1. The jump share of BTC against bar size is a U: coarse bars turn slides into jumps, fine sampling starves bipower of non-zero returns. The noise-robust answer sits below the bottom of the U.

Then the crash of 10 October 2025. Bitcoin's autocorrelation: -0.41. Its spread, read from trades: 7 basis points, on a coin whose tick is a thousandth of one. Volatility from every trade: 9 times too high. When the book empties, Bitcoin becomes a fan token. And its jump share stops being zero with any confidence: 1% to 13%, depending on the averaging window.

In risk terms:

1. The number. Volatility from raw ticks is 0.56 times the right figure for BTC in a calm month, 9 times in the crash, 4.9 times for a fan token.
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
