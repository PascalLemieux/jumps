# Text of notebook 8

The sentences of `08_seller_premium.ipynb` that quote results. The notebook fills in every `{...}` from
its own tables when it runs and shows each block under the cell that computed the numbers. Edit the wording
here, never the numbers. A block starts at a `## key` line.

## claim

- **Variance is not overpriced on the option that trades.** Over the life of a one-day option, Bitcoin realized {var_day[Realized variance / variance of the smile]:.2f} times the variance the smile charged. The 30-day index shows a premium of {premium:.0f}% of implied variance, with a standard error of {premium_se:.0f}%.
- **The at-the-money seller is paid anyway: {atm_mean:.1f}% of the premium a day**, hedged every 15 minutes. He breaks even at {be0:.2f} of the traded volatility. What pays him is the direction of the moves: a burst carries the price away from the strike, where his option has little left to lose. With the same returns and random signs he would need {signs:.2f}.
- **The wings pay nothing.** Two standard deviations out, the market smile stands at {put2:.2f} and {call2:.2f} times the money, the breakeven smile at {put2_be:.2f} and {call2_be:.2f}. The steep short smile of post 7 is the cost of the hedge.
- **The worst days cost the same at every strike.** The average loss on the worst 2.5% of days is between {es_low:.0f}% and {es_high:.0f}% of the at-the-money premium, from 2.5 standard deviations on one side to 2.5 on the other. Only the premium collected changes.
- **One basis point takes the one-day premium.** Net of 1 bp per unit traded, no hedging clock leaves more than {net_hi:.1f}% of the premium. The one-week seller keeps {clock_week[Net of 1 bp][1 hour]:.1f}% hedging hourly.
- **It is shrinking.** The one-day premium was {year_day[2021]:.1f}% in 2021 and {year_day[2026]:.1f}% in 2026.
- **Liquidity does not vanish in a burst. It costs more for an hour.** Volume is {volume_lo:.0f} to {volume_hi:.0f} times normal, a dollar moves the price no further, and a bounce of {roll_lo:.0f} to {roll_hi:.0f} bp appears. The seller's hedging cost goes from {stress[Cost at 1 bp][15 min]:.2f}% of premium to {stress[Cost at 1 bp plus the bounce][15 min]:.2f}%.

## baseline

DVOL was above the realized volatility of the following 30 days in {above:.0f}% of the {windows} windows. In variance, the premium is {premium:.0f}% of the implied variance on average, with a standard error of {premium_se:.0f}%: with {windows} windows it cannot be told from zero. One window does most of the damage. From {worst}, DVOL said {worst_implied:.0f}% and Bitcoin realized {worst_realized:.0f}%.

This is the textbook result in its usual shape: paid most of the time, and paid back in one go. It says nothing about who can collect it, at which strike, or at what cost.

## trades

{n_days:,} mornings and {n_weeks} Fridays. In the hour after 08:00 UTC the next-day option trades {trades:.0f} times at the median.

Those trades lean one way. In {sells:.0f}% of them the aggressor is the seller, and in {sells_week:.0f}% for the one-week option. The new front contract is sold into the bid as soon as it exists. It shows in the prices. At the money, trades in which the aggressor sold print at {bid:.3f} of the hour's median volatility, trades in which the aggressor bought at {ask:.3f}, and the exchange's own mark stands at {mark:.3f}. The price used here is the median, which is closer to what a seller in a hurry gets than to the mark.

At expiry the Binance path and Deribit's delivery price differ by {settle_gap:.0f} bp, at one standard deviation. That gap is in every result below.

## variance

Over one day the at-the-money volatility averaged {var_day[At-the-money volatility, mean (%)]:.1f}% and Bitcoin realized {var_day[Realized volatility, mean (%)]:.1f}%. In variance, Bitcoin realized {var_day[Realized variance / at-the-money variance]:.2f} times the at-the-money figure.

That is not yet a loss for the market, because variance is not priced at the money. The strip of options that replicates it includes the wings, and the smile makes them dear: the variance the smile charges is {var_day[Variance of the smile / at-the-money variance]:.2f} times the at-the-money variance. Against that price, Bitcoin realized {var_day[Realized variance / variance of the smile]:.2f} times what was charged. The premium for selling one-day variance is {day_gap:.0f}% of its price, with a standard error of {day_gap_se:.0f}%. Over one week it is {week_gap:.0f}%, with a standard error of {week_gap_se:.0f}%. Neither can be told from zero.

Realized variance was below the smile's on {var_day[Realized below the smile's variance (% of windows)]:.0f}% of days. The seller of variance wins two days in three and gives it back on the others.

## money

The at-the-money option tells another story. Sold at the traded volatility and hedged every 15 minutes, it earns {atm_mean:.1f}% of its premium a day on average, with a standard error of {atm_se:.1f}. Its breakeven volatility is {be0:.3f} of the traded one, between {be0_lo:.3f} and {be0_hi:.3f}: the option is {discount:.0f}% dearer than its hedge.

How can an option be dear when realized variance is {var_day[Realized variance / at-the-money variance]:.2f} times its implied variance? A hedged option does not pay for variance. It pays for variance near its strike. The placebos take the argument apart. Give the seller a diffusion at the volatility each day really had, and he needs {diffusion:.2f} times the traded volatility to break even: he loses. Keep Bitcoin's own one-minute returns and draw their signs at random, and he needs {signs:.2f}. Put them in a random order, {order:.2f}. Only on the real path does he win.

What the real path has and the placebos lack is the slide of post 1. A burst of volatility is a move in one direction. It takes the price away from the strike within minutes, and the rest of the burst falls on an option with little gamma left. The variance is there. The at-the-money seller is not.

## smile

The two smiles meet in the wings. Two standard deviations down, the market is at {put2:.2f} times the at-the-money volatility and the breakeven at {put2_be:.2f}. Two standard deviations up, {call2:.2f} against {call2_be:.2f}. At {day_inside} of the {day_points} points one standard deviation or more from the money, the market is inside the 95% interval of the breakeven. Nowhere in the wings is it above.

In money: the put one standard deviation down earns {put1_mean:.1f}% of the at-the-money premium a day, with a standard error of {put1_se:.1f}. The call 1.5 standard deviations up earns {call15_mean:.1f}%, with a standard error of {call15_se:.1f}.

So post 7's question has an answer. The one-day smile is steep because Bitcoin's days are: the smile that Bitcoin's own path justifies is as curved as the one that trades. The curvature comes from the same slides that pay the at-the-money seller. With random signs the breakeven smile flattens to {signs_put2:.2f}, {signs_money:.2f} and {signs_call2:.2f} at minus two, zero and plus two standard deviations. The real one is {put2_be:.2f}, {be0:.2f} and {call2_be:.2f}. A move in one direction takes value from the money and delivers it to the wings.

The tail does not depend on the strike. The average loss on the worst 2.5% of days is between {es_low:.0f}% and {es_high:.0f}% of the at-the-money premium at every strike of the table. The option two standard deviations down collects {premium_put2:.0f}% of that premium for it.

One limit. At 2 standard deviations the one-day put is worth {ticks2:.0f} ticks, and at 2.5 an option is worth as little as {ticks25:.0f}. Out there the price is partly the tick.

## week_smile

One week out, the seller is paid more and over a wider range. At the money the breakeven is {wk_be:.2f} of the traded volatility, between {wk_be_lo:.2f} and {wk_be_hi:.2f}, and the option earns {wk_mean:.1f}% of its premium a week, with a standard error of {wk_se:.1f}. The market stays above the interval of the breakeven out to {wk_reach:g} standard deviation from the money. By two standard deviations the smiles meet again: {wk_put2:.2f} against {wk_put2_be:.2f} for the puts, {wk_call2:.2f} against {wk_call2_be:.2f} for the calls.

## tail

Mean result per unit of expected shortfall, one-day options: {tail_day[10-delta put]:.3f} for the 10-delta put, {tail_day[25-delta put]:.3f} for the 25-delta put, {tail_day[At the money]:.3f} at the money, {tail_day[25-delta call]:.3f} and {tail_day[10-delta call]:.3f} for the calls. One week: {tail_week[10-delta put]:.3f}, {tail_week[25-delta put]:.3f}, {tail_week[At the money]:.3f}, {tail_week[25-delta call]:.3f} and {tail_week[10-delta call]:.3f}.

The pay per unit of tail risk is highest at the money and falls towards zero in the wings, at both maturities. The reason is in two columns. The one-day 10-delta put brings in {day_premium[10-delta put]:.0f}% of the at-the-money premium, and its worst days cost {day_es_put:.0f}% of it, against {day_es_money:.0f}% at the money. A wing is a small premium with the same bad day attached.

The hypothesis going in was the opposite: that the wings would pay best for a hedger fast enough to follow a slide. They do not pay at all.

## clocks

On traded prices the mean still moves little with the clock: between {mean_lo:.1f}% and {mean_hi:.1f}% of the premium for the one-day option, with standard errors of {se_lo:.1f} to {se_hi:.1f}. The tail moves a lot. The average loss on the worst 2.5% of days is {loss_day[1 day]:.0f}% of the premium hedged once, {loss_day[1 hour]:.0f}% hourly and {loss_day[1 min]:.0f}% every minute. Post 5 holds on the option that trades.

Then the hedge has to be paid for. At 1 basis point per unit traded it costs {clock_day[Cost at 1 bp][1 hour]:.1f}% of the premium hourly, {clock_day[Cost at 1 bp][15 min]:.1f}% every 15 minutes and {clock_day[Cost at 1 bp][1 min]:.1f}% every minute. Net of 1 bp, the best clock leaves {net_hi:.1f}% of the premium, and at 5 bp every clock loses. The one-day seller is paid about what it costs to hedge.

The one-week seller is paid more for less trading. Hourly hedging costs {clock_week[Cost at 1 bp][1 hour]:.1f}% of the premium and leaves {clock_week[Net of 1 bp][1 hour]:.1f}%. Per unit of expected shortfall, net of 1 bp, the best interval is {best_week}, at {best_week_ratio:.2f}. At 5 bp it is {best_week_5}: {clock_week[Net of 5 bp][1 day]:.1f}% is left hedging once a day and {clock_week[Net of 5 bp][1 hour]:.1f}% hourly.

That answers the question left by post 5. Hedging every minute cuts the expected shortfall by {es_cut:.0f}% against hourly, and the market does not pay for it: the one-minute hedge costs {clock_day[Cost at 1 bp][1 min]:.1f}% of the premium to run.

## years

Which side of the spread. Sold where the aggressor sold, the one-day at-the-money option earns {side[Sold where the aggressor sold]:.1f}% of its premium. Sold where the aggressor bought, {side[Sold where the aggressor bought]:.1f}%. At the exchange's mark, {side[Sold at the exchange's mark]:.1f}%. The distance between a seller who crosses the spread and one who waits to be lifted is as large as the premium itself. In the wings it is all there is: the wing seller earns the spread, when he earns it, and nothing else.

Since when. The one-day premium was {year_day[2021]:.1f}% of premium in 2021 and {year_day[2022]:.1f}% in 2022. Then {year_day[2023]:.1f}%, {year_day[2024]:.1f}%, {year_day[2025]:.1f}%, and {year_day[2026]:.1f}% in 2026, with standard errors near {year_day_se[2026]:.1f}. The one-week premium went from {year_week[2021]:.1f}% to {year_week[2026]:.1f}%. It is a crowded trade: in {sells:.0f}% of the first hour's trades the aggressor is a seller.

## liquidity

Volume does not dry up. In the most volatile hour of each of the three days, Binance traded {volume_lo:.0f} to {volume_hi:.0f} times the median hour of October 2026.

Depth, per dollar, holds. One million dollars of one-sided flow moved the price by {impact_lo:.1f} to {impact_hi:.1f} bp in those hours, against {impact_calm:.1f} bp in the median hour of October 2026, with quartiles of {impact_q1:.1f} and {impact_q3:.1f}.

What changes is the bounce. Trade-to-trade returns turn negatively correlated and the Roll spread, which is zero in a normal hour, reaches {roll_lo:.1f} to {roll_hi:.1f} bp. A hedger who crosses the spread pays half of it.

Applied to every day since 2021, that cost is small. The volatility of the previous hour is above 1% in {in_stress:.1f}% of minutes and above 4% in {in_top:.2f}%. The hedge at 15 minutes costs {stress[Cost at 1 bp][15 min]:.2f}% of the premium at a flat 1 bp and {stress[Cost at 1 bp plus the bounce][15 min]:.2f}% with the bounce added. At one minute, {stress[Cost at 1 bp][1 min]:.2f}% becomes {stress[Cost at 1 bp plus the bounce][1 min]:.2f}%. On the worst 2.5% of days the one-minute hedger pays {stress[Extra cost on the worst 2.5% of days][1 min]:.1f}% of premium more.

So the objection to the fast hedge fails on this evidence. In a burst the market trades more, moves no further per dollar, and charges a few basis points of spread for about an hour. The evidence is thin, {hot_hours} hours above 2% out of {hours}, and it is all from the largest pair on the largest exchange.

## takeaways

1. DVOL was above the next 30 days' realized volatility in {above:.0f}% of windows: a premium of {premium:.0f}% of implied variance, with a standard error of {premium_se:.0f}%. On the one-day option, variance was not overpriced: Bitcoin realized {var_day[Realized variance / variance of the smile]:.2f} times what the smile charged.
2. The one-day at-the-money option still pays its seller {atm_mean:.1f}% of the premium a day, because a burst moves the price away from the strike. With random signs he would lose.
3. The wings pay nothing. The market smile and the breakeven smile meet from one standard deviation out. The steep short smile of post 7 is fair.
4. The worst 2.5% of days cost {es_low:.0f}% to {es_high:.0f}% of the at-the-money premium whatever the strike. Pay per unit of tail risk is {tail_day[At the money]:.2f} at the money and about zero at 10 delta.
5. At 1 bp of cost the one-day premium is gone at every clock. The one-week option pays {wk_mean:.1f}% of its premium and keeps {clock_week[Net of 1 bp][1 hour]:.1f}% net, hedged hourly.
6. The one-day premium went from {year_day[2021]:.1f}% in 2021 to {year_day[2026]:.1f}% in 2026. In {sells:.0f}% of the first hour's trades the aggressor is a seller.
7. In a burst, volume rises {volume_lo:.0f} to {volume_hi:.0f} times, impact per dollar does not move, and a spread of {roll_lo:.0f} to {roll_hi:.0f} bp appears for an hour. It adds almost nothing to the cost of the hedge.

## risk

1. **The number.** Selling the one-day at-the-money option earns {atm_mean:.1f}% of its premium a day and loses {day_es_money:.0f}% on the worst 2.5% of days: {tail_day[At the money]:.2f} per unit of tail risk, before costs. One week: {tail_week[At the money]:.2f}.
2. **What it changes.** Set short-gamma limits on expected shortfall, which is the same at every strike, and not on premium sold. A 10-delta put carries the at-the-money tail for {day_premium[10-delta put]:.0f}% of the income. Carry is at the money and beyond one day.
3. **What it does not show.** Margin and the path of the mark before expiry, the hedger's own impact, and whether the premium of 2021 comes back.

## post

# Post 8 draft

Who is paid to sell Bitcoin options? I sold {n_days:,} of them at the price that traded. The wings paid nothing.

Post 8 of a series that went looking for jumps in crypto and found fast volatility. Post 7 found a short-dated smile steeper than the dynamics of volatility explain. Is that a premium?

The experiment, with no look-ahead. Every morning, read the smile of the option expiring the next day from Deribit's public trades between 08:00 and 09:00 UTC. Sell at 09:00. Delta-hedge on Binance. Settle on Deribit's delivery price.

1. Variance is not overpriced. Bitcoin realized {var_day[Realized variance / variance of the smile]:.2f} times the variance the smile charged.

2. The at-the-money seller is paid anyway: {atm_mean:.1f}% of the premium a day, hedged every 15 minutes. Why? A burst is a move in one direction. It takes the price off the strike, and the rest of the burst hits an option with little gamma left. Same returns with random signs: he loses.

3. The wings pay nothing. Two standard deviations out, the market smile is at {put2:.2f}x and {call2:.2f}x the at-the-money volatility. The smile that breaks even on Bitcoin's own path: {put2_be:.2f}x and {call2_be:.2f}x. The steep smile is the cost of the hedge.

4. The bad day is the same at every strike: {es_low:.0f}% to {es_high:.0f}% of the at-the-money premium on the worst 2.5% of days. A 10-delta put collects {day_premium[10-delta put]:.0f}% of that premium for it.

5. One basis point of hedging cost takes the one-day premium, at any clock. The one-week option pays {wk_mean:.1f}% of its premium and keeps {clock_week[Net of 1 bp][1 hour]:.1f}% net, hedged hourly.

6. It is shrinking: {year_day[2021]:.1f}% a day in 2021, {year_day[2026]:.1f}% in 2026. In {sells:.0f}% of the first hour's trades the aggressor is a seller.

And liquidity in a crash? On three days of stress, volume was {volume_lo:.0f} to {volume_hi:.0f} times normal, a dollar moved the price no further, and a spread of {roll_lo:.0f} to {roll_hi:.0f} bp appeared for an hour. It adds almost nothing to the hedger's cost.

In risk terms:

1. The number. {tail_day[At the money]:.2f} of mean result per unit of expected shortfall at the money over one day, {tail_week[At the money]:.2f} over one week, about zero in the wings.
2. What it changes. Limit short gamma on expected shortfall, not on premium sold.
3. What it does not show. Margin before expiry, and the hedger's own impact.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

References:
Carr and Wu (2009), Variance risk premiums. https://doi.org/10.1093/rfs/hhn038
Bakshi and Kapadia (2003), Delta-hedged gains and the negative market volatility risk premium. https://doi.org/10.1093/rfs/hhg002

#quant #volatility #crypto #options

---

Images to attach, in order: figures/08_breakeven_smile.png (hero), figures/08_clocks_and_costs.png. Equation images in figures/08_eq_*.png if a carousel is used.
