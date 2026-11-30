# Text of notebook 6

The sentences of `06_rough_volatility.ipynb` that quote results. The notebook fills in every `{...}` from its
own tables when it runs and shows each block under the cell that computed the numbers. Edit the wording here,
never the numbers. A block starts at a `## key` line.

## claim

- **The clean line is there.** Daily realized volatility of BTC, 2017 to 2026: H = {H:.2f}. The original paper reports 0.14 for the S&P 500.
- **The number depends on how you measure.** Ignore the weekend and it reads {H_raw:.2f}. Build each day's volatility from fewer returns and it falls from {measured[1m]:.2f} to {measured[4h]:.2f}.
- **The sceptics' mechanism is real.** A simulated volatility that is smooth by construction reads {smooth[4h]:.2f} when measured with 4-hour returns. As rough as Bitcoin.
- **It does not explain Bitcoin.** Remove the estimation error, which is known, and the smooth simulation goes back to {smooth_clean_lo:.2f} or more at every sampling frequency. Bitcoin stays at {fine_lo:.2f} to {fine_hi:.2f}.
- **And the scaling runs deep.** On hourly volatility a single power law, H = {H_hour:.2f}, holds from one hour to one month.
- **So volatility risk barely grows with the horizon.** A typical change in log-volatility over a month is {month_over_day:.1f} times a change over a day. The square-root-of-time rule says {root_time:.1f} times.

## clean_line

There it is. Five straight lines fanning out from one point, R-squared of {r2_lo:.2f} to {r2_hi:.2f}, slopes proportional to q, and H = {H:.2f}. The original paper reports 0.14 for the S&P 500.

A random walk in log-volatility would give a variance ratio of 4 between a 4-day and a 1-day change. Bitcoin gives {ratio_4d:.1f}. Volatility changes a great deal from one day to the next and not much more from one week to the next.

And the first measurement effect has already shown up. Without the weekend adjustment the estimate is {H_raw:.2f} and the fit drops to an R-squared of about {r2_raw:.2f}. A Saturday that runs at {saturday:.2f} of the weekday volatility, every week, is not roughness. It is a calendar.

## ladder

The prediction holds. As measured, H for BTC falls steadily from {measured[1m]:.2f} with 1-minute returns to {measured[4h]:.2f} with 4-hour returns, and ETH stays within {eth_gap:.2f} of it at every step. With hourly returns {error_share[1h]:.0f}% of the variance of a one-day change in log-volatility is estimation error. The roughness you report is partly a property of your sampling frequency. On that, the sceptics are right.

The last column is the other half. The error variance is not a free parameter. It is known from the number of returns and from kappa, so it can be subtracted before fitting. If the error explained the roughness, the corrected estimate would climb towards 0.5. It does not. It sits at {fine_lo:.2f} to {fine_hi:.2f} for every sampling from 1 minute to 30 minutes, where the correction is small and well determined, and reads {cleaned[1h]:.2f} and {cleaned[2h]:.2f} at 1 and 2 hours, where the correction is most of the signal and its own uncertainty takes over.

One reservation about kappa. It is a ratio of fourth moments to squared second moments of one-minute returns, and post 4 found a tail index of 3, for which a fourth moment is driven by a handful of returns. The median day reads {kappa:.1f}, and the correction caps it. Where the correction is large, read it as an order of magnitude.

## placebo

The smooth world shows what Cont and Das describe. Observed without error it gives {smooth[observed without error]:.2f}, a little under 0.5 because it mean-reverts. Measured with 5-minute returns it gives {smooth[5m]:.2f}. With hourly returns, {smooth[1h]:.2f}. With 4-hour returns, {smooth[4h]:.2f}: a Brownian-driven volatility that reads as rough as Bitcoin.

Then the correction puts it back. With the estimation error removed the smooth world returns {smooth_clean_lo:.2f} to {smooth_clean_hi:.2f} at every sampling frequency, and the rough world returns its own {rough_clean:.2f}.

Bitcoin behaves like the rough world. Its corrected estimate does not move towards 0.5; it stays where the best measurement had put it. The difference between the two orange lines is the artefact. The gap between the dashed orange line and the dashed blue line is not.

## hourly

One line fits from an hour to a month, with H = {H_hour:.2f}. Volatility an hour apart differs almost as much as volatility a day apart: the variance of the change goes from {var_change[1]:.2f} at one hour to {var_change[24]:.2f} at one day and {var_change[720]:.2f} at thirty days. For a Brownian-driven volatility it would go up twenty-four-fold between an hour and a day. Here it is multiplied by {day_over_hour:.1f}.

Read as a rule for risk: the typical change in log-volatility is {sd_change[1]:.2f} over an hour, {sd_change[24]:.2f} over a day and {sd_change[720]:.2f} over a month. From a day to a month it grows {month_over_day:.1f} times. The square-root-of-time rule, which is what a volatility stress or a limit usually assumes from one horizon to another, says {root_time:.1f} times. Volatility risk is front-loaded: most of what can happen to volatility in a month can happen in a day.

The hourly estimate is lower than the daily {H:.2f}, and the original paper explains why: a daily realized variance is an average over the day, and averaging smooths. Their estimates from intraday volatility proxies are also lower than those from daily realized variance.

The fit is not perfect. The one-hour point sits below the line and the curve is slightly concave: the estimate is {H_short:.2f} from 1 to 24 hours and {H_long:.2f} from 1 to 30 days.

## caveats

- **The correction assumes the estimation error is the only noise** and that its variance is what the chi-squared approximation says. It ignores microstructure noise, which post 3 showed is negligible for BTC at 1 to 5 minutes in a calm month, and it treats kappa, itself estimated from 1-minute returns, as known. Where the correction is large, at hourly sampling and beyond, treat the corrected number as indicative.
- **Kappa is a fourth-moment ratio.** With the cubic tail of post 4, a handful of one-minute returns drive it. The correction uses its median over days and caps it.
- **Jumps are in realized variance.** With a jump share near zero (post 3) that matters little here. Bipower variation in place of realized variance gives {H_bv:.3f} instead of {H:.3f}.
- **The weekly adjustment is estimated in-sample** on three sub-periods. Without it the daily estimate is {H_raw:.2f} rather than {H:.2f}.
- **The placebo parameters are chosen by hand.** A smooth world with a shorter half-life mean-reverts inside the 30-day window and reads below {smooth[observed without error]:.2f} even without error. The placebo shows the mechanism and the correction, not a calibrated alternative.
- **One exchange, two coins.** The estimates for ETH are within {eth_gap:.2f} of those for BTC.

## takeaways

1. The famous regression works on Bitcoin: H = {H:.2f} on daily realized volatility, against the 0.14 reported for the S&P 500.
2. The estimate moves with the measurement. A weekend effect takes it to {H_raw:.2f}. Coarser intraday sampling takes it from {measured[1m]:.2f} down to {measured[4h]:.2f}. A reported H without its sampling scheme is not a number.
3. Estimation error can make a smooth volatility look rough, exactly as the sceptics say. A Brownian-driven simulation measured with 4-hour returns reads {smooth[4h]:.2f}.
4. Removing the known error restores the smooth simulation to {smooth_clean_lo:.2f} or more and leaves Bitcoin at {fine_lo:.2f} to {fine_hi:.2f}. The roughness is in the data.
5. The scaling holds from one hour to one month. Below an hour, where it would matter most, it cannot be measured with bars.
6. Volatility moves fast, and its risk does not grow with the square root of time: {month_over_day:.1f} times from a day to a month, not {root_time:.1f}.

## risk

1. **The number.** The typical change in Bitcoin's log-volatility is {sd_change[1]:.2f} over an hour, {sd_change[24]:.2f} over a day and {sd_change[720]:.2f} over a month.
2. **What it changes.** A volatility stress or a vega limit scaled from one day to one month with the square root of time is {root_time:.1f} times the daily figure. The data say {month_over_day:.1f} times. Scale with the horizon to the power H, not one half.
3. **What it does not show.** Whether a rough model forecasts volatility better, and anything about implied volatility. These are realized volatilities, under the real-world measure.

## post

# Post 6 draft

Is volatility rough? I ran the test both camps argue about, on Bitcoin. Both are partly right.

Post 6 of a series that went looking for jumps in crypto and found fast volatility. Post 5 found that what a hedge cannot remove is the level and the timing of volatility. So how fast does volatility move?

The claim (Gatheral, Jaisson, Rosenbaum): measure how big the changes of log-volatility are at lags of 1 to 30 days and you get a straight line on a log-log plot. Its slope gives a Hurst exponent near 0.1. A Brownian-driven volatility would give 0.5.

The reply (Cont, Das): you never observe volatility. You estimate it, and the estimation error alone makes a smooth volatility look rough.

Nine years of BTC, daily realized volatility from 5-minute returns: H = {H:.2f}, with an R-squared of {r2_hi:.2f}. The original paper reports 0.14 for the S&P 500.

Now the measurement.

1. The weekend. Saturday runs at {saturday:.2f} of weekday volatility. Leave that calendar effect in and H reads {H_raw:.2f}.
2. The sampling. Build each day's volatility from fewer returns and H falls: {measured[1m]:.2f} with 1-minute returns, {measured[1h]:.2f} with hourly, {measured[4h]:.2f} with 4-hour.
3. The placebo. A simulated volatility that is smooth by construction, true H of 0.5, reads {smooth[4h]:.2f} when measured with 4-hour returns. As rough as Bitcoin. The sceptics' mechanism is real.

But the size of the estimation error is known, so it can be removed.

- The smooth simulation goes back to {smooth_clean_lo:.2f} or more.
- Bitcoin stays at {fine_lo:.2f} to {fine_hi:.2f}.

And on hourly volatility one power law, H = {H_hour:.2f}, runs from one hour to one month.

So rough volatility is a fact about Bitcoin between an hour and a month. Measurement makes it look rougher than it is. It does not make it rough when it is not.

What the regression cannot tell you: what happens below an hour, and whether "rough" means a fractional kernel or simply a volatility with no single time scale.

In risk terms:

1. The number. A typical change in log-volatility is {sd_change[24]:.2f} over a day and {sd_change[720]:.2f} over a month.
2. What it changes. From a day to a month volatility risk grows {month_over_day:.1f} times. The square-root-of-time rule says {root_time:.1f}.
3. What it does not show. Whether a rough model forecasts better, and anything about implied volatility.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

References:
Gatheral, Jaisson and Rosenbaum, Volatility is rough. https://arxiv.org/abs/1410.3394
Cont and Das, Rough volatility: fact or artefact? https://arxiv.org/abs/2203.13820

#quant #volatility #crypto #derivatives

---

Images to attach, in order: figures/06_scaling.png (hero), figures/06_measurement.png, figures/06_hour_to_month.png. Equation images in figures/06_eq_*.png if a carousel is used.
