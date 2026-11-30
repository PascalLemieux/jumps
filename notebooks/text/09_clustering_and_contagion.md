# Text of notebook 9

The sentences of `09_clustering_and_contagion.ipynb` that quote results. The notebook fills in every `{...}` from
its own tables when it runs and shows each block under the cell that computed the numbers. Edit the wording
here, never the numbers. A block starts at a `## key` line.

## claim

- **Bursts cluster, for four hours or for a week, depending on the ruler.** In the hour after a burst another is {a[30 min to 1 h]:.1f} times as likely as usual, and after eight hours the effect is gone. That is against the test's own ruler of 22.5 hours. Against a 30-day ruler the same returns are still {s[1 to 2 days]:.1f} times as likely to burst one to two days later.
- **The branching ratio goes from {h_fast[Constant]:.2f} to {h_slow[Constant]:.2f} with the ruler.** The self-excitation of bursts is the memory of volatility of post 6, counted in events. And a baseline that drifts reads as contagion: {h_fast_four[Constant]:.2f} with a constant baseline, {h_fast_four[One level per year]:.2f} with one level per year.
- **A clock that listens works, and a delta band works better.** Hedging every minute for 15 minutes after each detection gets {listen15_tail:.0f}% of the one-minute hedger's cut in the tail loss for {listen15_cost:.0f}% of its extra cost. A delta band of {band_width:.2f} gets {band_tail:.0f}% for about the cost of hedging hourly.
- **Small bursts in Bitcoin are local, large ones are market-wide.** {sp[Bitcoin alone (%)][Smaller half]:.0f}% of the smaller half involve no other coin. {sp[15 coins or more with it (%)][Largest tenth]:.0f}% of the largest tenth involve 15 or more of the 29 others.
- **A Bitcoin hedge holds less well when it is needed.** Inside a burst the beta of an altcoin basket rises from {basket_out:.2f} to {basket_in:.2f}, and the hedge removes {hedge[Inside][Variance removed by the hedge (%)]:.0f}% of its variance, against {hedge[Outside Bitcoin's events][Variance removed by the hedge (%)]:.0f}% outside. For LUNA in its last week: {luna[Variance a Bitcoin hedge removes (%)]:.0f}%.

## events

{detections:,} detections in {n_days:,.0f} days. Merging those less than 30 minutes apart leaves {n_events:,} events, {per_day:.1f} a day: {merged:.0f}% of the detections were a second count of a move already flagged. The number of events per year is steady, between {year_lo} and {year_hi} from 2018 to 2026.

## aftershocks

In the hour that follows an event, another one is {a[30 min to 1 h]:.1f} times as likely as usual. Between two and four hours, {a[2 to 4 h]:.2f} times. After eight hours the rate is back to normal, and for the rest of the day it is slightly below: {a[8 to 16 h]:.2f} and {a[16 to 24 h]:.2f}. Beyond one day there is nothing: {a[1 to 2 days]:.2f}, {a[2 to 4 days]:.2f}, {a[4 to 8 days]:.2f}.

The placebo that moves each event to any week of the sample is flat: {p_any[30 min to 1 h]:.2f} in the first bin. Keeping the week within three months of the true one gives {p_near[30 min to 1 h]:.2f} and {p_near[1 to 2 h]:.2f} in the first two bins. The calendar and the slow drift of the event rate explain that much. The rest is clustering: a burst raises the odds of another for about four hours.

## ruler

The ruler changes the picture. Against the volatility of the last 30 days there are {n_slow:,} events. After one of them another is {s[30 min to 1 h]:.1f} times as likely as usual in the first hour, {s[8 to 16 h]:.1f} times after 8 to 16 hours, {s[1 to 2 days]:.1f} times after one to two days and {s[4 to 8 days]:.1f} times after four to eight days. Its placebo stays between {p_slow_lo:.2f} and {p_slow_hi:.2f}.

Both curves are right. The fast ruler asks whether a move is large for today, and against it a burst has aftershocks for four hours. The slow ruler asks whether it is large for this month, and against it bursts follow each other for a week. The second is the persistence of volatility that post 6 measured, counted in events instead of read as a level.

The fast ruler also leaves a trace of its own. From 12 to 22 hours after an event the rate is {dip:.2f} of normal: the ruler is still inflated by the burst and hides what follows. In the three hours after 22.5, when the burst drops out of its window, the rate is {bump:.2f}. The echo of the ruler exists, and it is small.

## hawkes

The check first: on simulated processes with branching ratios of 0.2 and 0.6, the fit returns {check_02:.2f} and {check_06:.2f}.

Against the fast ruler the branching ratio is {h_fast[Constant]:.2f}, with a half-life of {h_fast_life[Constant]:.1f} hours. About one event in ten is an aftershock. Against the slow ruler it is {h_slow[Constant]:.2f}, with a half-life of {h_slow_life[Constant]:.0f} hours. The same returns and the same threshold, and the share of triggered events goes from a tenth to six tenths with the choice of ruler.

The baseline matters where Filimonov and Sornette say it does. Give the kernel four time scales and a constant baseline, and the branching ratio of the fast-ruler events reads {h_fast_four[Constant]:.2f}, of which {h_fast_far[Constant]:.2f} at nine days. Give the baseline one level per year, and it falls to {h_fast_four[One level per year]:.2f}: the nine-day component was the drift of the event rate from one year to the next, read as self-excitation. Following the week as well gives {h_fast_four[Per year and follows the week]:.2f}.

The slow-ruler ratio is sturdier. It is {h_slow_four[Constant]:.2f} with four time scales and a constant baseline, and {h_slow_four[Per year and follows the week]:.2f} with a level per year that follows the week. That clustering is in the returns, not in the baseline.

## money

Hedging every minute instead of every hour cuts the average loss on the worst 2.5% of days from {es_hour:.0f}% to {es_minute:.0f}% of the premium, and raises the cost at 1 bp from {cost_hour:.1f}% to {cost_minute:.1f}%.

The clock that listens gets most of that cut for a fraction of the cost. There are {heard_per_day:.1f} detections a day. Hedging every minute for 15 minutes after each one brings the tail loss to {listen15_es:.0f}% for a cost of {listen15_c:.1f}%: {listen15_tail:.0f}% of the cut for {listen15_cost:.0f}% of the extra cost. Listening for four hours, as the aftershock curve suggests, gets {listen240_tail:.0f}% for {listen240_cost:.0f}%. Almost all of the gain is in the first quarter of an hour. What the listening clock catches is the rest of the slide in progress, not the aftershocks: they are real and they are not worth trading on.

A plain delta band then beats it. Rebalancing only when the delta has moved by {band_width:.2f} takes {band_trades:.0f} trades a day and gives a tail loss of {band_es:.0f}% for a cost of {band_cost:.1f}%. The 15-minute clock gives {es_quarter:.0f}% for {cost_quarter:.1f}%. The band needs no detector, because it has one: a burst moves the delta, and the band hears it.

## universe

{examined} pairs examined, the most traded of October 2026. {no_history} are left out for lack of three years of history and {pegged} for being pegged, wrapped or tied to gold. The thirty that remain trade from {vol_top:,.0f} million dollars a day, Bitcoin, down to {vol_bottom:.0f} million, {last_coin}. That makes {bars:,} bars of 5 minutes per coin.

## liquidity

The two measures do not move together. The jump share of variance goes from {share_lo:.0f}% to {share_hi:.0f}% across the thirty coins (the estimate is not floored at zero), and it rises with the share of bars in which the price did not change: a rank correlation of {share_stale:.2f}. The number of detections per day goes the other way: {count_stale:.2f} with the bars that do not move, and {count_volume:.2f} with traded volume. Bitcoin and Ether have the most detections, {det_btc:.1f} and {det_eth:.1f} a day, against {det_median:.1f} for the median coin. Between the two measures themselves the rank correlation is {share_count:.2f}.

A measure that says thin coins jump more and a test that says they jump less cannot both be counting jumps. As post 3 argued, the first is partly counting bars that did not move: from {stale_lo:.1f}% of bars for the most liquid coin to {stale_hi:.0f}% for the least. With thirty coins these correlations are indications, not proof.

## breadth

{btc_n:,} detections in Bitcoin since 2024. In the same 5-minute bar, {mean_in:.1f} of the 29 other coins are flagged on average, against {mean_out:.2f} in a bar where Bitcoin is not.

The average hides two populations. In {sp[Bitcoin alone (%)][All]:.0f}% of the cases Bitcoin is alone, and in {sp[15 coins or more with it (%)][All]:.0f}% at least 15 others are flagged with it. Size decides. The smaller half of the detections, {sp[Size, median (bp)][Smaller half]:.0f} bp at the median, are market-wide {sp[15 coins or more with it (%)][Smaller half]:.0f}% of the time. The largest tenth, {sp[Size, median (bp)][Largest tenth]:.0f} bp at the median, {sp[15 coins or more with it (%)][Largest tenth]:.0f}% of the time, with {sp[Other coins flagged, median][Largest tenth]:.0f} coins of 29 at the median. Of the fifty largest, Bitcoin is alone in {sp[Bitcoin alone (%)][Largest fifty]:.0f}%.

Bitcoin is not always the one. There are {no_btc} bars in which 15 other coins or more are flagged and Bitcoin is not, against {with_btc} in which it is.

## beta

Inside Bitcoin's events, {higher} of the {n_others} coins have a higher beta to Bitcoin than outside. The median goes from {beta_out:.2f} to {beta_in:.2f}. For the equal-weight basket it goes from {basket_out:.2f} to {basket_in:.2f}, a rise of {rise:.0f}%.

Those bars are {hedge[Inside][Share of the time (%)]:.1f}% of the time and {hedge[Inside][Share of the basket's variance (%)]:.0f}% of the basket's variance. A Bitcoin hedge sized on normal times removes {hedge[Outside Bitcoin's events][Variance removed by the hedge (%)]:.0f}% of the variance outside events and {hedge[Inside][Variance removed by the hedge (%)]:.0f}% inside. What is left moves by {hedge[Outside Bitcoin's events][What is left, per 5 minutes (bp)]:.0f} bp per 5 minutes outside and {hedge[Inside][What is left, per 5 minutes (bp)]:.0f} bp inside.

By day: on the {wide_days} days of {all_days:,} with a market-wide event, the hedged basket has a standard deviation of {by_day[Hedged basket, daily standard deviation (%)][Days with a market-wide event]:.1f}%, against {by_day[Hedged basket, daily standard deviation (%)][Other days]:.1f}% on the others. Those days are {base_wide:.0f}% of all days and {worst_wide:.0f}% of the hedged basket's worst 2.5%.

So the hedge holds, and holds less well when it is needed. A better beta barely helps: sized on the bursts themselves, the hedge would remove {removed_right:.0f}% of the variance inside them. In a burst the basket moves more than Bitcoin, and less in step with it.

## dead

In the week of its collapse LUNA lost {luna_loss:.0f}% while Bitcoin lost {luna_btc_loss:.0f}%. Its beta to Bitcoin went from {luna_before[Beta to Bitcoin]:.1f} to {luna[Beta to Bitcoin]:.1f}, and the share of its variance that a Bitcoin hedge removes from {luna_before[Variance a Bitcoin hedge removes (%)]:.0f}% to {luna[Variance a Bitcoin hedge removes (%)]:.0f}%. FTT lost {ftt_loss:.0f}%, and the hedge went from {ftt_before[Variance a Bitcoin hedge removes (%)]:.0f}% to {ftt[Variance a Bitcoin hedge removes (%)]:.0f}%. A hedge in Bitcoin does little for a coin that is failing on its own.

The test fired {luna[Detections per day]:.1f} times a day on LUNA that week, against {luna_before[Detections per day]:.1f} before, and the flagged bars hold {luna[Variance in flagged bars (%)]:.0f}% of the week's squared returns. For FTT, {ftt[Variance in flagged bars (%)]:.0f}%. Even a collapse to zero is mostly a slide: most of its variance came in bars the test did not flag.

## takeaways

1. After a burst in Bitcoin another is {a[30 min to 1 h]:.1f} times as likely within the hour. Against the test's own ruler the effect is gone after eight hours.
2. Against a 30-day ruler the same returns cluster for a week, and the branching ratio goes from {h_fast[Constant]:.2f} to {h_slow[Constant]:.2f}. The self-excitation of bursts is the persistence of volatility, counted.
3. A baseline that drifts reads as self-excitation: {h_fast_four[Constant]:.2f} with a constant baseline, {h_fast_four[One level per year]:.2f} with one level per year.
4. A hedge that goes to one minute for 15 minutes after each detection gets {listen15_tail:.0f}% of the fast hedger's cut in the tail for {listen15_cost:.0f}% of its extra cost. A delta band does better with no detector at all.
5. Across thirty coins, the jump share of variance rises with illiquidity and the number of detections falls. They are not counting the same thing.
6. Bitcoin's bursts are local when small and market-wide when large: {sp[15 coins or more with it (%)][Largest tenth]:.0f}% of the largest tenth are shared by 15 coins or more.
7. Inside a burst betas rise by {rise:.0f}%, and a Bitcoin hedge removes {hedge[Inside][Variance removed by the hedge (%)]:.0f}% of an altcoin basket's variance, against {hedge[Outside Bitcoin's events][Variance removed by the hedge (%)]:.0f}% outside. For a coin that fails alone, {luna[Variance a Bitcoin hedge removes (%)]:.0f}%.

## risk

1. **The number.** {hedge[Inside][Share of the basket's variance (%)]:.0f}% of an altcoin basket's variance falls in the {hedge[Inside][Share of the time (%)]:.0f}% of the time around Bitcoin's bursts, where its beta is {basket_in:.2f} and not {basket_out:.2f}.
2. **What it changes.** A cross-hedge in Bitcoin sized on normal times is {rise:.0f}% too small in a burst, and at the right size it still removes about half of the risk there, not two thirds. Rebalance an option hedge on the move of its delta, not on a clock. Do not read a branching ratio without asking what the ruler and the baseline were.
3. **What it does not show.** Depth, open interest and funding as early warnings. And thirty survivors say little about the coin that fails alone.

## post

# Post 9 draft

After a burst in Bitcoin, how long should you expect another? Four hours, or a week. It depends on the ruler.

Post 9 of a series that went looking for jumps in crypto and found fast volatility. Last question: do bursts cluster in time, and do they spread across coins?

In time. {n_events:,} bursts in Bitcoin since 2017: large 5-minute moves by the test of post 2.

- In the hour after a burst, another is {a[30 min to 1 h]:.1f} times as likely as usual. After eight hours the effect is gone.
- That is against the test's own ruler, the volatility of the last 22.5 hours. Against a 30-day ruler the same returns cluster for a week: {s[1 to 2 days]:.1f} times as likely after one to two days.
- Fit a Hawkes process. The share of bursts triggered by another is {h_fast[Constant]:.2f} with the first ruler and {h_slow[Constant]:.2f} with the second.
- A flexible kernel with a constant baseline reads {h_fast_four[Constant]:.2f}. One baseline level per year: {h_fast_four[One level per year]:.2f}. Drift passes for contagion.

Is self-excitation real? The clustering is. It is the memory of volatility of post 6, counted in events.

Can a hedger use it? An option hedge that rebalances hourly, and every minute for 15 minutes after each burst, gets {listen15_tail:.0f}% of the one-minute hedger's cut in the tail loss for {listen15_cost:.0f}% of the extra cost. Then a plain delta band beat it. A burst moves the delta, and the band hears it.

Across coins. Thirty coins chosen by rule, 5-minute bars since 2024.

- Small bursts in Bitcoin are local. The largest tenth are market-wide {sp[15 coins or more with it (%)][Largest tenth]:.0f}% of the time.
- Inside a burst the beta of an altcoin basket to Bitcoin goes from {basket_out:.2f} to {basket_in:.2f}. A Bitcoin hedge removes {hedge[Inside][Variance removed by the hedge (%)]:.0f}% of its variance, against {hedge[Outside Bitcoin's events][Variance removed by the hedge (%)]:.0f}% outside.
- For LUNA in its last week: {luna[Variance a Bitcoin hedge removes (%)]:.0f}%.

In risk terms:

1. The number. {hedge[Inside][Share of the basket's variance (%)]:.0f}% of an altcoin basket's variance falls in the {hedge[Inside][Share of the time (%)]:.0f}% of the time around Bitcoin's bursts.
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
