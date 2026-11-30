# Post 2 draft

Bitcoin keeps New York hours. So does your jump test.

Post 2 of a series that went looking for jumps in crypto and found fast volatility. Post 1 showed that a jump test run on bars depends on the bar. It also depends on the hour.

In 2017-2020 the 09:30 New York slot ran at 1.2 times the volatility of the hours around it. In 2024-2026 it runs at 2.3 times, and the quietest slot of the week at 0.32. Bitcoin has become a US-hours asset.

Now run the standard intraday jump test (Lee-Mykland) on nine years of BTC at 5 minutes. It compares each return with the volatility of the previous 22.5 hours, as if that volatility were flat. It flags 6,429 jumps, and 29% of them fall in the four hours around the US open. Four hours out of 24 should get 17%.

So I estimated the weekly rhythm with a jump-robust estimator (Boudt, Croux, Laurent) and tested again.

- 1,746 jumps disappear, 27% of the original detections.
- 1,627 new ones appear, in the quiet hours.
- Busiest hour against quietest: 5.6 to 1 before, 1.5 to 1 after.
- The 09:30 slot drops from 65 detections to 10.
- The moves that change sides are small: about 57 bps at the median, against 84 for those both tests flag.

One slot survives: 08:30 in New York, the time of US data releases. It keeps 47 detections, 3.4 times an ordinary slot. Real news at a fixed time looks like seasonality. Only a robust estimator tells them apart.

The number that did not move is the total. With no jumps the test should flag about 33 returns in nine years. It flags 6,429 before and 6,310 after. The rhythm decides the hour. It does not decide the count.

And a jump depends on who is open. Since the spot ETFs launched, Bitcoin's return over a weekend, US close to next open, has a standard deviation of 3.4%, against 1.9% for a cash session. Worst case: 21% off the price. No gap on the tape. A gap for anyone who was closed.

In risk terms:

1. The number. The intraday volatility factor runs from 0.32 to 3.71 within a week.
2. What it changes. A margin built on flat intraday volatility is 2.3 times too low at the US open and 3.1 times too high in the quietest hour.
3. What it does not show. How fast the factor goes stale: it is estimated in sample.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

References:
Lee and Mykland (2008), Review of Financial Studies. https://doi.org/10.1093/rfs/hhm056
Boudt, Croux and Laurent (2011), Journal of Empirical Finance. https://doi.org/10.1016/j.jempfin.2010.11.005

Next: what the price is made of at trade level, and what the bid-ask bounce does to all of the above.

#quant #volatility #crypto #marketmicrostructure

---

Images to attach, in order: figures/02_weekly_seasonality.png (hero), figures/02_jumps_by_hour.png, figures/02_new_york_slots.png. Equation images in figures/02_eq_*.png if a carousel is used.
