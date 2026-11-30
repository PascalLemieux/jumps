# Post 6 draft

Is volatility rough? I ran the test both camps argue about, on Bitcoin. Both are partly right.

Post 6 of a series that went looking for jumps in crypto and found fast volatility. Post 5 found that what a hedge cannot remove is the level and the timing of volatility. So how fast does volatility move?

The claim (Gatheral, Jaisson, Rosenbaum): measure how big the changes of log-volatility are at lags of 1 to 30 days and you get a straight line on a log-log plot. Its slope gives a Hurst exponent near 0.1. A Brownian-driven volatility would give 0.5.

The reply (Cont, Das): you never observe volatility. You estimate it, and the estimation error alone makes a smooth volatility look rough.

Nine years of BTC, daily realized volatility from 5-minute returns: H = 0.14, with an R-squared of 0.98. The original paper reports 0.14 for the S&P 500.

Now the measurement.

1. The weekend. Saturday runs at 0.51 of weekday volatility. Leave that calendar effect in and H reads 0.11.
2. The sampling. Build each day's volatility from fewer returns and H falls: 0.16 with 1-minute returns, 0.10 with hourly, 0.06 with 4-hour.
3. The placebo. A simulated volatility that is smooth by construction, true H of 0.5, reads 0.14 when measured with 4-hour returns. As rough as Bitcoin. The sceptics' mechanism is real.

But the size of the estimation error is known, so it can be removed.

- The smooth simulation goes back to 0.43 or more.
- Bitcoin stays at 0.15 to 0.16.

And on hourly volatility one power law, H = 0.09, runs from one hour to one month.

So rough volatility is a fact about Bitcoin between an hour and a month. Measurement makes it look rougher than it is. It does not make it rough when it is not.

What the regression cannot tell you: what happens below an hour, and whether "rough" means a fractional kernel or simply a volatility with no single time scale.

In risk terms:

1. The number. A typical change in log-volatility is 0.51 over a day and 0.69 over a month.
2. What it changes. From a day to a month volatility risk grows 1.4 times. The square-root-of-time rule says 5.5.
3. What it does not show. Whether a rough model forecasts better, and anything about implied volatility.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

References:
Gatheral, Jaisson and Rosenbaum, Volatility is rough. https://arxiv.org/abs/1410.3394
Cont and Das, Rough volatility: fact or artefact? https://arxiv.org/abs/2203.13820

#quant #volatility #crypto #derivatives

---

Images to attach, in order: figures/06_scaling.png (hero), figures/06_measurement.png, figures/06_hour_to_month.png. Equation images in figures/06_eq_*.png if a carousel is used.
