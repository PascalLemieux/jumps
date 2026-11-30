# Text of notebook 2

The sentences of `02_intraday_seasonality.ipynb` that quote results. The notebook fills in every `{...}` from
its own tables when it runs and shows each block under the cell that computed the numbers. Edit the wording
here, never the numbers. A block starts at a `## key` line.

## claim

- **Bitcoin keeps US hours.** In 2017-2020 the 09:30 New York slot ran at {then[09:30 open, weekdays]:.2f} times the volatility of the hours before it. In 2024-2026 it runs at {now[09:30 open, weekdays]:.2f} times, and the quietest slot of the week at {now[quietest slot of the week]:.2f}.
- **So does the standard jump test.** It puts {us_before:.0f}% of its detections in the four hours around the US open. Four hours in twenty-four should get 17%.
- **{removed_share:.0f}% of the jumps it flags disappear** once the weekly rhythm is removed, and almost as many new ones appear in the quiet hours where it was blind. Before the correction the busiest hour of the day collects {spread_before:.1f} times as many detections as the quietest. After it, {spread_after:.1f} times.
- One slot survives the correction: **08:30 in New York**, the time of US data releases. Those are real.
- The rhythm explains *when* the test fires. It does not explain *how often*: with or without the correction, it flags about {times:.0f} times more jumps than chance would produce.
- **A jump also depends on who is open.** Since the spot ETFs launched, Bitcoin's return from the US close to the next open over a weekend has a standard deviation of {who[Standard deviation of the return (%)][Weekend or holiday]:.1f}%, and a worst case of {worst_price:.0f}% off the price. For a holder who can only trade the cash session, that is a gap.

## first_count

{n_raw:,} detections, {per_day:.1f} a day, against {expected:.0f} expected in {days:,.0f} days if there were no jumps at all. Read as a risk model, that is a failed backtest: a Gaussian on local volatility takes {times:.0f} times the exceptions it allows itself. Hold that thought until section 5. First, *when* do they happen?

## rhythm

The rhythm has sharpened. In 2017-2020 the 09:30 New York slot ran at {then[09:30 open, weekdays]:.2f} times the level of the previous 22.5 hours. In 2024-2026 it runs at {now[09:30 open, weekdays]:.2f} times. The quietest slot of the week went from {then[quietest slot of the week]:.2f} to {now[quietest slot of the week]:.2f}, and now falls on {quiet_when} in New York. Bitcoin has become a US-hours asset.

The largest factor of the week is not a weekday open. It is Sunday 18:00 in New York, at {now[Sunday 18:00]:.1f}, the time at which CME futures reopened after the weekend for most of the sample. Part of that reading comes from the window behind it, which on a Sunday evening is a quiet weekend, since the factor is measured against the previous 22.5 hours.

A test that assumes flat volatility is off by a factor of {too_low:.1f} at the open and by a factor of {too_high:.1f} in the quietest slot. So is a margin or a limit built on a flat intraday volatility: too low by the first factor, too high by the second.

## moved

The standard test puts {us_before:.0f}% of its jumps in the four hours around the US open. After the correction that share is {us_after:.0f}%, about what four hours out of twenty-four should get if jumps did not care about the clock.

The correction is not a discount. It moves detections: {removed:,} leave, mostly from US hours, and {added:,} arrive, mostly in the quiet hours. The count goes from {n_raw:,} to {n_after:,}.

## sizes

The moves that leave are ordinary for their hour. Those that arrive are small in absolute terms and extraordinary for theirs. A detection kept by both tests has a median size of {size[Flagged by both tests]:.0f} basis points. Those removed have {size[Removed by the correction]:.0f}, those added {size[Added by the correction]:.0f}. The kept detections carry {weight[Flagged by both tests]:.1f}% of all squared 5-minute returns, the removed {weight[Removed by the correction]:.1f}% and the added {weight[Added by the correction]:.1f}%. The correction changes when the alarm rings far more than what is at stake when it does.

## hypotheses

- **The US cash open is an artefact.** The 09:30 slot collects {before[US cash open, 09:30 New York, weekdays]} jumps under the standard test and {after[US cash open, 09:30 New York, weekdays]} after the correction, against a median slot of {after[Median weekday slot, New York clock]}. The whole 09:30 to 11:00 hump is gone.
- **US data releases are not.** The 08:30 slot goes from {before[US data releases, 08:30 New York, weekdays]} to {after[US data releases, 08:30 New York, weekdays]} and remains the tallest of the day, at {release_ratio:.1f} times the median slot. The robust estimator sees a slot that is calm on most days and violent on a few, keeps the factor low, and the release-day jumps stay flagged. A time-of-day cluster is not all artefact.
- **Funding timestamps are mostly the clock.** Under the standard test 00:00 and 16:00 UTC have {before[Funding timestamp, 00:00 UTC]} and {before[Funding timestamp, 16:00 UTC]} jumps, against a median slot of {before[Median slot, UTC clock, all days]}. After the correction they have {after[Funding timestamp, 00:00 UTC]} and {after[Funding timestamp, 16:00 UTC]}, against a median of {after[Median slot, UTC clock, all days]}. The 08:00 timestamp has {before[Funding timestamp, 08:00 UTC]} before and {after[Funding timestamp, 08:00 UTC]} after.
- **The weekend is where the standard test fails both ways.** It flags {day_before[Sat]:.1f} jumps on an average Saturday and {day_before[Sun]:.1f} on an average Sunday. On Saturday the window behind each return is still full of Friday. On Sunday it is full of Saturday. After the correction the two days have {day_after[Sat]:.1f} and {day_after[Sun]:.1f}.

## robust

The picture holds on the UTC clock, with a single factor for the whole sample, and on ETH.

The fourth row shows why the estimator has to be robust. With a plain standard deviation, the release-day jumps at 08:30 inflate that slot's own factor, and the count there falls from {at_release[BTC, as above]} to {at_release[BTC, non-robust factor (standard deviation)]}. {hidden:.0f}% of them hide behind themselves.

Now the number that did not move. With no jumps, the test should flag about {expected:.0f} returns in nine years. It flags {n_raw:,} before the correction and {n_after:,} after. The rhythm decides the hour. It does not decide the count. Whatever produces {per_day:.1f} detections a day, it is not the clock.

Post 1 offered one candidate: volatility that moves inside the window, in bursts of minutes, which no 22.5-hour average can follow. Post 3 looks at what the price itself is made of at trade level. Post 4 asks whether "jump" is even one thing.

## together

One more fact for later: {together_share:.0f}% of the BTC detections coincide with an ETH detection in the same five minutes. Whatever these are, they are market-wide.

## who

By the hour the cash session is the busy part of the week, as section 2 found: {who[Share of the time (%)][Cash session]:.0f}% of the time and {who[Share of the 1-minute variance (%)][Cash session]:.0f}% of the one-minute variance. Even so, the other {closed_variance:.0f}% of the variance arrives while the US cash market is closed.

By the stretch they are very different, and the stretch is what a holder who cannot trade lives through. The return over a cash session has a standard deviation of {who[Standard deviation of the return (%)][Cash session]:.1f}%. Over a weekday night it is {who[Standard deviation of the return (%)][Weekday night]:.1f}%. Over a weekend or holiday it is {who[Standard deviation of the return (%)][Weekend or holiday]:.1f}%, and the worst one runs from the close of {worst_from} to the open of {worst_to}: {worst_price:.0f}% off the price with nothing in between.

Inside that weekend the path was a sequence of slides like any other in this series. For someone watching there was no jump. For someone who could only trade the cash session there was one, of {worst_price:.0f}%. Whether a move is a jump depends on the clock of the test, which is the subject of this post. It also depends on the clock of the trader.

## takeaways

1. Bitcoin's volatility has a weekly rhythm, and it has sharpened: the 09:30 New York slot went from {then[09:30 open, weekdays]:.1f} to {now[09:30 open, weekdays]:.1f} times the level around it between 2017-2020 and 2024-2026.
2. A jump test that ignores the rhythm flags the US session and misses the quiet hours. {removed_share:.0f}% of its detections are the clock.
3. Correcting for it moves the detections without changing their number, and the ones it moves are the small ones: {size[Removed by the correction]:.0f} and {size[Added by the correction]:.0f} basis points at the median, against {size[Flagged by both tests]:.0f} for those it keeps.
4. What survives is 08:30 in New York. Real news at a fixed time looks like seasonality, and only a robust estimator keeps the two apart.
5. The test still fires about {times:.0f} times more often than its nominal size. Seasonality is not why.
6. A jump also depends on who is open. Over a weekend or holiday Bitcoin's return has a standard deviation of {who[Standard deviation of the return (%)][Weekend or holiday]:.1f}%, against {who[Standard deviation of the return (%)][Cash session]:.1f}% over a cash session.

## risk

1. **The number.** Within a week the volatility factor runs from {now[quietest slot of the week]:.2f} to {now[Sunday 18:00]:.2f}, and stands at {now[09:30 open, weekdays]:.2f} at the US open. Over a weekend or holiday Bitcoin's return has a standard deviation of {who[Standard deviation of the return (%)][Weekend or holiday]:.1f}%, and a worst case of {worst_price:.0f}% off the price.
2. **What it changes.** A margin or a limit built on a flat intraday volatility is {too_low:.1f} times too low at 09:30 New York and {too_high:.1f} times too high in the quietest slot. A position that can only be traded in the cash session carries a gap risk that no tick data will show.
3. **What it does not show.** The factor is estimated in sample. Nothing here says how fast it goes stale, and no calendar of releases is used.

## post

# Post 2 draft

Bitcoin keeps New York hours. So does your jump test.

Post 2 of a series that went looking for jumps in crypto and found fast volatility. Post 1 showed that a jump test run on bars depends on the bar. It also depends on the hour.

In 2017-2020 the 09:30 New York slot ran at {then[09:30 open, weekdays]:.1f} times the volatility of the hours around it. In 2024-2026 it runs at {now[09:30 open, weekdays]:.1f} times, and the quietest slot of the week at {now[quietest slot of the week]:.2f}. Bitcoin has become a US-hours asset.

Now run the standard intraday jump test (Lee-Mykland) on nine years of BTC at 5 minutes. It compares each return with the volatility of the previous 22.5 hours, as if that volatility were flat. It flags {n_raw:,} jumps, and {us_before:.0f}% of them fall in the four hours around the US open. Four hours out of 24 should get 17%.

So I estimated the weekly rhythm with a jump-robust estimator (Boudt, Croux, Laurent) and tested again.

- {removed:,} jumps disappear, {removed_share:.0f}% of the original detections.
- {added:,} new ones appear, in the quiet hours.
- Busiest hour against quietest: {spread_before:.1f} to 1 before, {spread_after:.1f} to 1 after.
- The 09:30 slot drops from {before[US cash open, 09:30 New York, weekdays]} detections to {after[US cash open, 09:30 New York, weekdays]}.
- The moves that change sides are small: about {size[Removed by the correction]:.0f} bps at the median, against {size[Flagged by both tests]:.0f} for those both tests flag.

One slot survives: 08:30 in New York, the time of US data releases. It keeps {after[US data releases, 08:30 New York, weekdays]} detections, {release_ratio:.1f} times an ordinary slot. Real news at a fixed time looks like seasonality. Only a robust estimator tells them apart.

The number that did not move is the total. With no jumps the test should flag about {expected:.0f} returns in nine years. It flags {n_raw:,} before and {n_after:,} after. The rhythm decides the hour. It does not decide the count.

And a jump depends on who is open. Since the spot ETFs launched, Bitcoin's return over a weekend, US close to next open, has a standard deviation of {who[Standard deviation of the return (%)][Weekend or holiday]:.1f}%, against {who[Standard deviation of the return (%)][Cash session]:.1f}% for a cash session. Worst case: {worst_price:.0f}% off the price. No gap on the tape. A gap for anyone who was closed.

In risk terms:

1. The number. The intraday volatility factor runs from {now[quietest slot of the week]:.2f} to {now[Sunday 18:00]:.2f} within a week.
2. What it changes. A margin built on flat intraday volatility is {too_low:.1f} times too low at the US open and {too_high:.1f} times too high in the quietest hour.
3. What it does not show. How fast the factor goes stale: it is estimated in sample.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

References:
Lee and Mykland (2008), Review of Financial Studies. https://doi.org/10.1093/rfs/hhm056
Boudt, Croux and Laurent (2011), Journal of Empirical Finance. https://doi.org/10.1016/j.jempfin.2010.11.005

Next: what the price is made of at trade level, and what the bid-ask bounce does to all of the above.

#quant #volatility #crypto #marketmicrostructure

---

Images to attach, in order: figures/02_weekly_seasonality.png (hero), figures/02_jumps_by_hour.png, figures/02_new_york_slots.png. Equation images in figures/02_eq_*.png if a carousel is used.
