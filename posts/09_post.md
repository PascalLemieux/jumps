# Post 9 draft

After a burst in Bitcoin, how long should you expect another? Four hours, or a week. It depends on the ruler.

Post 9 of a series that went looking for jumps in crypto and found fast volatility. Last question: do bursts cluster in time, and do they spread across coins?

In time. 4,622 bursts in Bitcoin since 2017: large 5-minute moves by the test of post 2.

- In the hour after a burst, another is 1.9 times as likely as usual. After eight hours the effect is gone.
- That is against the test's own ruler, the volatility of the last 22.5 hours. Against a 30-day ruler the same returns cluster for a week: 1.9 times as likely after one to two days.
- Fit a Hawkes process. The share of bursts triggered by another is 0.09 with the first ruler and 0.61 with the second.
- A flexible kernel with a constant baseline reads 0.23. One baseline level per year: 0.10. Drift passes for contagion.

Is self-excitation real? The clustering is. It is the memory of volatility of post 6, counted in events.

Can a hedger use it? An option hedge that rebalances hourly, and every minute for 15 minutes after each burst, gets 56% of the one-minute hedger's cut in the tail loss for 4% of the extra cost. Then a plain delta band beat it. A burst moves the delta, and the band hears it.

Across coins. Thirty coins chosen by rule, 5-minute bars since 2024.

- Small bursts in Bitcoin are local. The largest tenth are market-wide 65% of the time.
- Inside a burst the beta of an altcoin basket to Bitcoin goes from 1.27 to 1.55. A Bitcoin hedge removes 51% of its variance, against 63% outside.
- For LUNA in its last week: 9%.

In risk terms:

1. The number. 33% of an altcoin basket's variance falls in the 3% of the time around Bitcoin's bursts.
2. What it changes. Expect half, not two thirds, from a Bitcoin cross-hedge in a burst. Hedge options on the move of the delta, not on a clock.
3. What it does not show. Depth, open interest and funding as early warnings.

Nine posts looking for jumps. Each time the answer was volatility: fast, persistent and shared.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

References:
Filimonov and Sornette (2015), Apparent criticality and calibration issues in the Hawkes self-excited point process model. https://arxiv.org/abs/1308.6756
Bollerslev, Law and Tauchen (2008), Risk, jumps, and diversification. https://doi.org/10.1016/j.jeconom.2008.01.006

#quant #volatility #crypto #riskmanagement

---

Images to attach, in order: figures/09_aftershocks.png (hero), figures/09_hedging_rules.png, figures/09_breadth.png. Equation images in figures/09_eq_*.png if a carousel is used.
