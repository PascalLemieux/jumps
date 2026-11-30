# Post 8 draft

Who is paid to sell Bitcoin options? I sold 1,990 of them at the price that traded. The wings paid nothing.

Post 8 of a series that went looking for jumps in crypto and found fast volatility. Post 7 found a short-dated smile steeper than the dynamics of volatility explain. Is that a premium?

The experiment, with no look-ahead. Every morning, read the smile of the option expiring the next day from Deribit's public trades between 08:00 and 09:00 UTC. Sell at 09:00. Delta-hedge on Binance. Settle on Deribit's delivery price.

1. Variance is not overpriced. Bitcoin realized 1.06 times the variance the smile charged.

2. The at-the-money seller is paid anyway: 3.9% of the premium a day, hedged every 15 minutes. Why? A burst is a move in one direction. It takes the price off the strike, and the rest of the burst hits an option with little gamma left. Same returns with random signs: he loses.

3. The wings pay nothing. Two standard deviations out, the market smile is at 1.28x and 1.18x the at-the-money volatility. The smile that breaks even on Bitcoin's own path: 1.30x and 1.22x. The steep smile is the cost of the hedge.

4. The bad day is the same at every strike: 83% to 116% of the at-the-money premium on the worst 2.5% of days. A 10-delta put collects 14% of that premium for it.

5. One basis point of hedging cost takes the one-day premium, at any clock. The one-week option pays 9.7% of its premium and keeps 8.2% net, hedged hourly.

6. It is shrinking: 9.4% a day in 2021, -4.4% in 2026. In 73% of the first hour's trades the aggressor is a seller.

And liquidity in a crash? On three days of stress, volume was 27 to 68 times normal, a dollar moved the price no further, and a spread of 3 to 11 bp appeared for an hour. It adds almost nothing to the hedger's cost.

In risk terms:

1. The number. 0.04 of mean result per unit of expected shortfall at the money over one day, 0.18 over one week, about zero in the wings.
2. What it changes. Limit short gamma on expected shortfall, not on premium sold.
3. What it does not show. Margin before expiry, and the hedger's own impact.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

References:
Carr and Wu (2009), Variance risk premiums. https://doi.org/10.1093/rfs/hhn038
Bakshi and Kapadia (2003), Delta-hedged gains and the negative market volatility risk premium. https://doi.org/10.1093/rfs/hhg002

#quant #volatility #crypto #options

---

Images to attach, in order: figures/08_breakeven_smile.png (hero), figures/08_clocks_and_costs.png. Equation images in figures/08_eq_*.png if a carousel is used.
