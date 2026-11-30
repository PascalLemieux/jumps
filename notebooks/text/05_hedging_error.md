# Text of notebook 5

The sentences of `05_hedging_error.ipynb` that quote results. The notebook fills in every `{...}` from its
own tables when it runs and shows each block under the cell that computed the numbers. Edit the wording
here, never the numbers. A block starts at a `## key` line.

## claim

On {n:,} one-day at-the-money options, {first} to {last}:

- **There is a floor, and it is high.** Hedged once a day the seller's error is {sold[1d]:.0f}% of the premium. Every hour: {sold[1h]:.0f}%. Every 15 minutes: {sold[15m]:.0f}%. Every minute: {sold[1m]:.0f}%. The last fifteen-fold increase in trading removes {std_pts:.0f} points.
- **The floor is not jumps. It is volatility.** Give the hedger the day's realized volatility in advance and the error at one minute falls from {sold[1m]:.0f}% to about {known[1m]:.0f}%. Measured in variance, {level[5m]:.0f}% to {level[1m]:.0f}% of the floor is having sold at the wrong level.
- **What remains is volatility again.** A diffusion with the same volatility would leave {diffusion[1m]:.1f}%. The difference is *when* in the day the variance arrived: which hours were violent explains {hours}% of it.
- **The tail keeps falling after the standard deviation has stopped.** From hourly to one-minute rebalancing the standard deviation falls by {std_cut:.0f}%. The average loss on the worst 2.5% of days falls by {loss_cut:.0f}%, from {loss[1h]:.0f}% to {loss[1m]:.0f}% of the premium.
- **That extra protection comes from the slides of post 1.** Keep the size of every return and draw its sign at random, and it disappears. On the {n_top} days when realized volatility most exceeded DVOL, the one-minute hedge beats the hourly one by {surprise_gap:.1f} points of premium. In that placebo the gap is {p_surprise_gap:.1f}.
- **The fast clock pays for it on the other days.** It finishes behind the hourly hedge on {behind:.0f}% of days, most of all on days that reverse. At one basis point per unit traded, going from 15 minutes to 1 minute costs {b_cost:.1f} points of premium, for {b_std:.1f} points of standard deviation and {b_loss:.1f} of expected shortfall.

## floors

Read the four lines from the bottom.

**The diffusion** does what the textbook says. Its error halves each time the number of rebalances quadruples, all the way down: {diffusion[1d]:.0f}% once a day, {diffusion[1h]:.0f}% every hour, {diffusion[1m]:.1f}% every minute. That is also the check that the hedging code is right.

**The jump diffusion** follows it for a while and then stops. From 15 minutes to one minute the diffusion goes from {diffusion[15m]:.1f}% to {diffusion[1m]:.1f}%. The jump diffusion, with {jump_share:.0%} of its variance in jumps, only goes from {jumpy[15m]:.1f}% to {jumpy[1m]:.1f}%. That is the floor jumps leave: a discontinuity cannot be rebalanced through.

**Bitcoin with its volatility known** flattens in the same way. At one minute it stands at {known[1m]:.1f}%, {known_vs_diffusion:.1f} times the diffusion's {diffusion[1m]:.1f}%.

**Bitcoin sold at DVOL**, the only line a seller can actually trade, flattens much earlier and much higher. From hourly to one-minute rebalancing the error goes from {sold[1h]:.0f}% to {sold[1m]:.0f}%.

So there are two floors. One is the level of volatility: take it away and the error at one minute drops from {sold[1m]:.0f}% to {known[1m]:.0f}%. The other is what is left once the level is right. The next two sections take them in turn.

## level

Over these {n:,} days DVOL averaged {dvol_mean:.0f}% and the realized volatility of the following 24 hours averaged {real_mean:.0f}%, with a correlation of {dvol_corr:.2f} between the two. On one day in ten the day delivered less than {ratio_p10:.0f}% of the volatility the option was sold at. On one day in ten it delivered more than {ratio_p90:.0f}%.

The identity says what that costs. With frequent rebalancing the profit is the gamma-weighted gap between the variance sold and the variance delivered. If the day delivers more than was sold, the seller loses, however well the delta is managed.

Hedged every minute, the correlation between the seller's result and the gap between DVOL and realized volatility is {gap_corr:.2f}. A delta hedge at one-minute frequency turns a short option into a bet on realized volatility and very little else. No rebalancing schedule in the underlying can hedge that bet. It takes another option.

How much of the floor is that bet? Variances add and standard deviations do not, so the split is made in variance. Knowing the day's volatility removes {level[1m]:.0f}% of the variance of the result at one-minute rebalancing and {level[5m]:.0f}% at five minutes. Section 3 explains why the five-minute figure is the safer of the two.

The mean is positive: the seller keeps {mean_1m:.0f}% of the premium on average. Part of that is the well-known gap between implied and realized volatility, and part is an artefact of pricing a one-day option off a 30-day index. It is not analysed here.

## second_floor

Now give the hedger the day's realized volatility. The level is right by construction. At one-minute rebalancing {known[1m]:.1f}% of the premium still remains, against {diffusion[1m]:.1f}% for a diffusion.

Posts 3 and 4 found that jumps carry a few percent of Bitcoin's variance at most. Is that enough to explain a floor of this size?

## jumps_not_enough

No. A jump diffusion with {small:.0%} of its variance in jumps leaves {jd[small]:.1f}%, close to the diffusion. With {medium:.0%} it leaves {jd[medium]:.1f}%. To reach Bitcoin's {known[1m]:.1f}% it needs about {large:.0%}, {times:.0f} times what the data allow.

## hours

Knowing only which *hours* were volatile explains {hours}% of the floor. How the variance was laid out inside each hour, in one minute or in twenty, accounts for the other {rest}%.

For a hedger who already rebalances every minute, then, the risk that is left is that volatility is not constant within the life of the option. The variance arrives in lumps, and each lump meets whatever gamma is there.

That is a statement about variance measured at one minute. It does not say that a jump and a slide of the same size cost the same. A move made in fifteen one-minute steps delivers a fifteenth of the one-minute variance of the same move made in a single step, and a hedger on a slower clock takes it as a single step. Sections 5 and 6 come back to that.

One might hope that the predictable part of the timing helps. Post 2 showed that variance arrives on a schedule, so the delta could count time on the seasonal volatility clock instead of the calendar. It barely moves the result: {on_calendar:.1f}% becomes {on_clock:.1f}%. The timing that hurts is not the timing you can see coming.

## device

Measured on the returns the hedge trades on, the diffusion's error is halved: {d_same_5:.1f}% instead of {d_fine_5:.1f}% at five minutes, {d_same_1:.1f}% instead of {d_true_1:.1f}% at one minute. Bitcoin's is cut by less, because most of its floor is timing: {b_same_5:.1f}% instead of {b_fine_5:.1f}% at five minutes.

So Bitcoin's {b_same_1:.1f}% at one minute is too low, and one-minute bars cannot say by how much. Measuring the volatility on a coarser grid than the hedge is no cure. It adds an error of its own: the diffusion then reads {d_coarse_1:.1f}%, well above its true {d_true_1:.1f}%, and Bitcoin reads {b_coarse_1:.1f}%. The honest statement is a bracket: with its volatility known, Bitcoin's floor at one-minute rebalancing lies between {b_same_1:.1f}% and {b_coarse_1:.1f}% of the premium.

The comparison that needs no bracket is one level up. Rebalanced every five minutes with its volatility known, Bitcoin leaves {b_fine_5:.1f}% of the premium, the diffusion {d_fine_5:.1f}% and the jump diffusion with {jump_share:.0%} of its variance in jumps {jumpy_5:.1f}%. The conclusions of this section do not move: the floor is several times the diffusion's, and no jump share the data allow reaches it.

## decay

At coarse intervals Bitcoin and the diffusion are close. As the interval shrinks, Bitcoin's discretisation error falls more slowly: its exponent between hourly and 5-minute rebalancing is {exp_btc:.2f}, against {exp_diffusion:.2f} for the diffusion, and at 5 minutes the error is {ratio_5m:.1f} times the diffusion's. Rebalancing Bitcoin every 5 minutes gives about what rebalancing a diffusion every {equivalent:.0f} minutes gives.

The reason is post 4. The error of a discretely rebalanced hedge is driven by the fourth moment of returns over the rebalancing interval, and Bitcoin's returns have a cubic tail at every clock. With a tail index of 3 that moment is not finite, so a few intervals carry most of the damage, and the exponent above describes this sample more than it measures a constant.

## tail

The mean does not depend on the clock: between {mean_lo:.0f}% and {mean_hi:.0f}% of the premium at every interval. The tail does.

From hourly to one-minute rebalancing the standard deviation falls by {std_cut:.0f}%. The expected shortfall at 97.5%, the average result on the worst {n_975} days, falls by {loss_cut:.0f}%: a loss of {loss[1h]:.0f}% of the premium becomes {loss[1m]:.0f}%. At 99%, the worst {n_99} days, it falls by {loss99_cut:.0f}%.

The step from 15 minutes to one minute, where section 1 found almost nothing, is the telling one. It takes {std_pts:.1f} points off the standard deviation and {loss_pts:.1f} points off the expected shortfall.

## tail_sampling

The sampling error is large and does not undo the result. The ratio of one-minute to hourly rebalancing is {std_ratio:.2f} for the standard deviation, with a 95% interval of {std_lo:.2f} to {std_hi:.2f}, and {loss_ratio:.2f} for the expected shortfall, with an interval of {loss_lo:.2f} to {loss_hi:.2f}. The shortfall falls more than the standard deviation in {more_often:.1f}% of the {draws:,} draws.

## tail_placebo

In the placebo the two ratios are {p_std_ratio:.2f} and {p_loss_ratio:.2f}: with random signs the tail and the standard deviation shrink together. Bitcoin's ratio for the shortfall, {loss_ratio:.2f}, is lower than in {below} of the {placebos} placebo draws.

The placebo's losses are larger at both clocks: {p_loss:.0f}% of the premium on its worst days at one minute, against {loss_1m:.0f}% for Bitcoin. The comparison is between the two ratios, not the two levels, and the levels have their own explanation. A real crash runs one way, takes the option away from its strike, and the gamma goes with it. On the {n_top} most volatile days Bitcoin's variance arrived {away:.2f} daily standard deviations from the strike on average. With the same returns and random signs it arrived {p_away:.2f} away.

What the placebo removes is direction, and the extra protection of the fast clock goes with it. Large moves in Bitcoin run one way for several minutes: the slides of post 1. A slow clock takes such a move in one step. A fast one takes it in pieces. Post 4 ended on the claim that a slide can be followed and a jump cannot. This is that claim, in money.

## worst_days

On the {n_top} days with the largest 15-minute move, {top_share:.1f}% of the sample, the seller loses {move[1h]:.0f}% of the premium hedged hourly and {move[1m]:.0f}% hedged every minute. Those days carry {loss_share:.0f}% of all the losses of the one-minute hedge. The gap between the two clocks is {move_gap:.0f} points.

That row flatters the fast clock. A day picked for a large 15-minute move is a day on which the price went one way for 15 minutes, which is the case a slow clock handles worst. The placebo has no slides at all, and when its days are picked by the same rule it shows a gap of {p_move_gap:.0f} points. Most of the {move_gap:.0f} is the rule.

The other two rules use only the size of the returns, so they pick the same days in Bitcoin and in the placebo. Take the {n_top} days on which realized volatility most exceeded DVOL, which are close to the one-minute hedger's own worst days. The one-minute hedge loses {surprise[1m]:.0f}% of the premium and the hourly hedge {surprise[1h]:.0f}%: {surprise_gap:.1f} points apart, against {p_surprise_gap:.1f} in the placebo. On the {n_top} days of highest realized volatility the gap is {vol_gap:.1f} points, against {p_vol_gap:.1f}.

So the protection is real, and smaller than the first row suggests: {vol_gap:.1f} to {surprise_gap:.1f} points of premium on the worst days, depending on what "worst" means. With random signs it is nil.

## reversals

The fast clock finishes behind the hourly hedge on {behind:.0f}% of days. The two have almost the same mean, {mean_1m:.1f}% and {mean_1h:.1f}% of the premium, so what the fast clock gains on a few days it gives back on many.

The days it loses are the days that come back. A short-gamma hedge buys what has gone up and sells what has gone down, and the faster the clock, the more of a round trip it pays for. In the fifth of days that kept least of their range, the one-minute hedge is behind on {back_behind:.0f}% of days and gives up {back_gap:.1f} points of premium on average. In the fifth that went one way it earns its keep: the 5% quantile of the result is a loss of {oneway_q_1m:.0f}% of the premium, against {oneway_q_1h:.0f}% for the hourly hedge.

The list says the same. On {first_day}, at the top of it, Bitcoin covered a range of {first_range:.1f}% and ended {first_net:.1f}% from where it started: the one-minute hedge finished at {first_1m:+.0f}% of the premium and the hourly hedge at {first_1h:+.0f}%. On the fifty days where the one-minute hedge did worst against the hourly one, the median day kept {kept_worst:.0%} of its range, against {kept_all:.0%} for all days.

A timer is the wrong rule for those days. It rebalances whether or not the move has gone anywhere.

## crash_day

At 08:00 UTC on {crash} DVOL stood at {crash_dvol:.0f}%. The next 24 hours delivered {crash_realised:.0f}%. Bitcoin covered a range of {crash_range:.1f}% and ended {crash_net:+.1f}% from where it started. The seller lost {crash_result[1d]:.0f}% of the premium hedged once a day, {crash_result[1h]:.0f}% hedged hourly, {crash_result[15m]:.0f}% every 15 minutes and {crash_result[1m]:.0f}% every minute. For the one-minute hedge it is only the {crash_rank} worst day of {n_days:,}. By 21:00 UTC, minutes before the crash, Bitcoin was already {crash_before:+.1f}% from the strike, and the crash took it further away: the same mechanism as in section 5, a one-way move that leaves the gamma behind.

Those figures assume a trade at each one-minute close. Posts 3 and 4 showed that for a quarter of an hour that evening the tape gapped by several percent from one second to the next, so they are the best a hedger could have done, not what one did.

## cost

Hedging every minute means trading {traded[1m]:.1f} times the notional of the option in a day. At one basis point that is {cost1[1m]:.1f}% of the premium. At five basis points it is {cost5[1m]:.1f}%.

From hourly to 15-minute rebalancing, {a_cost:.1f} points of cost at one basis point buy {a_std:.1f} points of standard deviation and {a_loss:.1f} points of expected shortfall. From 15 minutes to one minute, {b_cost:.1f} points of cost buy {b_std:.1f} points of standard deviation and {b_loss:.1f} of expected shortfall. At five basis points that last step costs {b_cost5:.1f} points.

Past 15 minutes the standard deviation is no longer what the money buys. The worst days are. Whether that is worth it depends on the cost of trading and on what the seller fears.

## week

The same picture, with the floors lower and reached sooner. Over {n_week} windows, sold at DVOL, the error is {w_sold_lo:.0f}% to {w_sold_hi:.0f}% of the premium at any interval from one hour down: rebalancing a one-week option more often than hourly removes nothing measurable from the standard deviation. With the volatility known, the error at five-minute rebalancing is {w_known[5m]:.1f}%, {w_times:.0f} times the diffusion's {w_diffusion[5m]:.1f}%.

## risk

1. **The number.** Sold at DVOL, the worst 2.5% of days cost {loss[1h]:.0f}% of the premium hedged hourly and {loss[1m]:.0f}% hedged every minute. The standard deviation moves from {std[1h]:.0f}% to {std[1m]:.0f}%.
2. **What it changes.** The rebalancing clock is a decision about the tail, not about the variance, and {level[5m]:.0f}% of the variance is the level of volatility, which no clock touches. That part is hedged with options or carried in a volatility limit.
3. **What it does not show.** A real one-day implied volatility, a rule smarter than a timer, and the spreads of a day like {crash}.

## caveats

- **The option is synthetic.** Its premium and delta come from Black-Scholes at DVOL, a 30-day index, not from the market's quote for that strike and expiry. That inflates the first floor, the volatility-level risk, since the market's one-day implied volatility tracks one-day realized volatility better than a 30-day index does. It also inflates the mean profit, and the tail results of sections 5 and 6 are for an option sold at that index. It does not affect the second floor or the discretisation results, which use the realized volatility of each window.
- **"Volatility known" is not a strategy.** It is a way of taking the level of volatility out of the experiment. Nobody can trade it. For Bitcoin at one-minute rebalancing it is also biased low, as section 3 shows.
- **The tail rests on few days.** The expected shortfall at 97.5% is the average of the worst {n_975} days out of {n:,}, and at 99% of the worst {n_99}. The intervals of section 5 are wide for that reason.
- **The placebo removes all direction at once.** Slides and reversals go together. It shows that direction is what the fast clock exploits. It does not separate the two.
- **The delta is the simplest one.** Fixed volatility, no smile, no correlation between price and volatility. A minimum-variance delta built from the surface is the natural refinement and needs the surface.
- **No jump-aware delta.** The plan for this post compared a Black-Scholes delta with a jump-aware one. Posts 3 and 4 left no jump component worth a model, and section 3 shows that a jump diffusion calibrated to the data would not explain the floor. The seasonal volatility clock was tried instead.
- **Rebalancing is on a timer.** Section 6 shows what that costs on days that reverse. A rule that trades on the size of the move, not on the clock, is not tested here.
- **Costs are an assumption.** A proportional cost with no market impact. In the moments that matter, spreads are wider than average.
- **Non-overlapping windows from one history.** {n:,} one-day windows and {n_week} one-week windows. The one-week numbers carry a sampling error of several percent of their value.
- **One strike.** At-the-money only. Gamma is concentrated differently for other strikes and so is the timing risk.

## takeaways

1. On real Bitcoin paths the standard deviation of the hedged result of a one-day at-the-money option stops falling at about 15-minute rebalancing. From there to one minute it goes from {sold[15m]:.0f}% to {sold[1m]:.0f}% of the premium.
2. The floor is not made of jumps. Measured in variance, {level[5m]:.0f}% to {level[1m]:.0f}% of it is the level of volatility: the option was sold at one number and the day delivered another.
3. The rest is the timing of volatility. Which hours were violent explains {hours}% of it.
4. The part of the error that rebalancing controls decays more slowly than in a diffusion, because of the cubic tail of post 4.
5. The tail keeps falling after the standard deviation has stopped. From hourly to one-minute rebalancing the average loss on the worst 2.5% of days goes from {loss[1h]:.0f}% to {loss[1m]:.0f}% of the premium, a cut of {loss_cut:.0f}% against {std_cut:.0f}% for the standard deviation.
6. That extra cut comes from the direction of the moves. With the same returns and random signs it disappears. Large moves are slides, and a slide can be followed.
7. The fast clock pays on the other days. It finishes behind the hourly hedge on {behind:.0f}% of days, most of all on days that reverse, and at one basis point it spends {cost1[1m]:.1f}% of the premium.
8. A delta hedge turns a short option into a position in realized volatility. Managing the level takes options, not more trades in the underlying.

## post

# Post 5 draft

Hedge a Bitcoin option every minute instead of every hour and the standard deviation of your result falls by {std_cut:.0f}%. Your worst days cost {loss_cut:.0f}% less.

Post 4 ended on a claim: a jump cannot be hedged, a slide can be followed. Here it is tested with money. I sold a one-day at-the-money BTC call at 08:00 UTC, priced at DVOL, and delta-hedged it on the real path. {n:,} days, {first} to {last}. One thing changes: how often the hedge is rebalanced.

Standard deviation of the seller's result, in % of the premium:

- once a day: {sold[1d]:.0f}
- every hour: {sold[1h]:.0f}
- every 15 minutes: {sold[15m]:.0f}
- every minute: {sold[1m]:.0f}

For a diffusion the textbook says: halve the error, quadruple the trades, without end. Bitcoin stops at 15 minutes. That floor is not jumps. Tell the hedger the day's realized volatility in advance and about {level[5m]:.0f}% of the variance goes. A delta hedge turns a short option into a bet on realized volatility.

Now the tail. Average loss on the worst 2.5% of days:

- every hour: {loss[1h]:.0f}% of the premium
- every 15 minutes: {loss[15m]:.0f}%
- every minute: {loss[1m]:.0f}%

From hourly to one minute the standard deviation falls {std_cut:.0f}%. The tail falls {loss_cut:.0f}%.

Is that Bitcoin, or arithmetic? A placebo: keep the size of every one-minute return and draw its sign at random. Same volatility, same hours, no slides. There the tail and the standard deviation shrink together. The extra protection comes from direction. Large moves run one way for minutes. A slow clock takes them in one step, a fast one in pieces.

One trap. On the {n_top} days with the largest 15-minute move, the one-minute hedge beats the hourly one by {move_gap:.0f} points of premium. The placebo, picked the same way, shows {p_move_gap:.0f}. Picking days by a one-way move flatters the fast clock. Picked by volatility alone the gap is {vol_gap:.0f} to {surprise_gap:.0f} points, and nil in the placebo.

The price:

- The one-minute hedge finishes behind the hourly one on {behind:.0f}% of days. It loses on days that reverse.
- From 15 minutes to 1 minute, costs rise by {b_cost:.1f} points of premium at 1 bp. That buys {b_std:.1f} points of standard deviation and {b_loss:.1f} of tail loss.

In risk terms:

1. The number. Sold at DVOL, the worst 2.5% of days cost {loss[1h]:.0f}% of the premium hedged hourly and {loss[1m]:.0f}% hedged every minute.
2. What it changes. The rebalancing clock is a decision about the tail, not about the variance.
3. What it does not show. A real one-day implied volatility, a rule smarter than a timer, spreads in a crash.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

Reference:
Bertsimas, Kogan and Lo (2000), When is time continuous? https://www.ssrn.com/abstract=116688

#quant #volatility #crypto #derivatives

---

Images to attach, in order: figures/05_risk_and_cost.png (hero), figures/05_hedging_error.png. Equation images in figures/05_eq_*.png if a carousel is used.
