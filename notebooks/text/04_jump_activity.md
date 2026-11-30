# Text of notebook 4

The sentences of `04_jump_activity.ipynb` that quote results which can change on a re-run, and those added after
the first version: the nine years of bars, the simulation, the tails, the intervals, the days of stress, the risk
box and the post draft. The notebook fills in every `{...}` from its own tables when it runs. Edit the wording
here, never the numbers. A block starts at a `## key` line.

## claim_more

- **Read as a tail, the number matters.** Returns in units of local volatility have a tail index of {left:.1f} on the downside and {right:.1f} on the upside. A Gaussian on local volatility expects {expected:.0f} one-minute returns beyond 5 standard deviations in nine years of Bitcoin. There are {above:,}.
- **A crash can break the clock test.** On 5 August 2024 and 5 December 2024 large moves vanish on a fast clock, as they do in a calm month. On {crash} they do not: BTC had {bad[1m][BTC]} one-minute returns of 1% or more and {bad[1s][BTC]} one-second returns that large, and DOGE had more of them at one second than at one minute.

## sanity

The estimator does its job. On the stable process it returns {stable_lo:.2f} to {stable_hi:.2f} for a true value of 1.5, at every threshold. On Poisson jumps it returns no stable number: the estimate moves between {poisson_lo:.1f} and {poisson_hi:.1f} with the threshold, which is what "no power law in the small jumps" looks like. On the plain diffusion there is nothing above 5 standard deviations to count.

The third row is the one to remember. A path with no jumps at all, only volatility bursts, produces estimates between {bursts_lo:.1f} and {bursts_hi:.1f}. Above 2.

## bars

Between {beta_lo:.1f} and {beta_hi:.1f} everywhere, and {minute_lo:.1f} to {minute_hi:.1f} on the 1-minute bars where the sample is largest. The standard errors are a few hundredths: on BTC at 1 minute the estimate is {btc_beta:.2f} with a standard error of {btc_se:.2f}, which puts it {errors_above:.0f} standard errors above 2.

In size: {above:,} of the {n1:,} one-minute returns exceed 5 local standard deviations. A Gaussian would produce {expected:.0f}. A model that sets a limit at five standard deviations of local volatility is wrong by a factor of {times:,.0f}.

## tails

For Bitcoin the tail index is {left:.2f} on the downside, with a 95% interval of {left_lo:.2f} to {left_hi:.2f}, and {right:.2f} on the upside, with an interval of {right_lo:.2f} to {right_hi:.2f}. For Ether the two sides read {eth_left:.2f} and {eth_right:.2f}. In both coins the downside is the heavier tail.

A tail index of 3 has consequences that do not depend on what produces it. The variance of these returns exists and their fourth moment does not. Kurtosis and realized quarticity, wherever they are used, are driven by a handful of observations. And a quantile far in the tail sits much further out than a Gaussian puts it, even when the volatility is known.

## clock_notes

Two counts appear above, and they are not the same. The clock test counts the {fixed} one-minute returns above a fixed level of {level:.1f} basis points. The table of what is inside the moves takes the {local} one-minute returns beyond 5 times their own local volatility. The two sets overlap without coinciding.

The share of large one-minute returns that survive on a one-second clock is {survive[BTC]}% for BTC, with a 95% interval of {survive_lo[BTC]}% to {survive_hi[BTC]}% from resampling the days of the month. For ETH, SOL and DOGE it is {survive[ETH]}%, {survive[SOL]}% and {survive[DOGE]}%.

## clock_crash

On two of the three days the test reads as it does in a calm month, at {size_ratio:.0f} times the size. On 5 August 2024 BTC had {aug[1m][BTC]} one-minute returns of 1% or more and {aug[1s][BTC]} one-second returns that large. SOL had {aug[1m][SOL]} and {aug[1s][SOL]}. On 5 December 2024 BTC had {dec[1m][BTC]}, and no coin had a one-second return of 1%. Slides, at the scale of a crash.

{crash} is different. BTC had {bad[1m][BTC]} one-minute returns of 1% or more and {bad[1s][BTC]} one-second returns that large: {bad_btc_share:.0f}% survive, where the calm month gave {survive[BTC]}%. ETH had {bad[1m][ETH]} and {bad[1s][ETH]}. DOGE had {bad[1m][DOGE]} and {bad[1s][DOGE]}: more large returns on the fast clock than on the slow one. That is not what a slide does, which is to leave fewer. It is not what a jump does either, which is to leave the same number. It is what a broken book does. Post 3 found that on this day Bitcoin's trades bounced across a wide spread, and each bounce is a large return at one second and nothing at one minute.

The largest move within one second was {bad[Largest 1-second move (%)][BTC]:.1f}% in BTC and {bad[Largest 1-second move (%)][DOGE]:.1f}% in DOGE. So the worst quarter of an hour of this sample is the one place where the price did gap. A one-minute chart of that day still shows a slide, and post 1 stands at that resolution. But anyone following the slide traded through gaps of that size from one second to the next.

## companion

On the simulated series the statistic behaves in the right order. At the wider cutoff it reads {diffusion_s[cutoff 7 sd]:.2f} for the diffusion and {poisson_s[cutoff 7 sd]:.2f} for the Poisson jumps, and {stable_s[cutoff 7 sd]:.2f} for the stable process, on its way to 1.

On the coins it reads {s_lo:.1f} to {s_hi:.1f}, lower than the infinitely active simulation. Taken at face value: infinite activity.

I do not take it at face value. The same data give an "index" of 3 and, in post 3, a jump share of zero, and those cannot all hold for a process with infinitely active jumps. The last row of the table settles it. The burst world has no jump at all. It reads {bursts_s[cutoff 4 sd]:.2f} and {bursts_s[cutoff 7 sd]:.2f}, inside the range of the coins, and its "index" is {bursts_lo:.1f} to {bursts_hi:.1f}, as theirs is. A continuous path with a heavy-tailed volatility produces both readings.

The reason is in the statistic. A truncated fourth-power sum is dominated by the returns just under the cutoff. When those belong to a power-law tail produced by volatility, their number grows more slowly with the sampling interval than a Gaussian's, and the ratio falls below 2 without any jump. Like the counting estimator, the test is a statement about increments at a finite clock. The clock test is the only one of the three that asks the increments whether they are jumps.

## takeaways_more

6. As a tail index the 3 is the number to keep. A Gaussian on local volatility expects {expected:.0f} one-minute returns beyond 5 standard deviations in nine years of Bitcoin, and there are {above:,}.
7. A path with no jumps and a heavy-tailed volatility reproduces both the "index" of 3 and the reading of the companion test. Neither statistic can tell a jump from fast volatility.
8. The clock test survives two days of stress and fails on the third. On {crash} the tape itself gapped: {bad[Largest 1-second move (%)][BTC]:.1f}% within one second in BTC.

## risk

1. **The number.** With a tail index of 3, returns beyond 5 local standard deviations arrive {times:,.0f} times more often than a Gaussian says: {above:,} against {expected:.0f} in nine years of one-minute Bitcoin returns.
2. **What it changes.** Knowing the volatility does not fix the tail. A limit or a margin set as a multiple of local volatility needs a tail of index 3 behind it, not a Gaussian.
3. **What it does not show.** The tail beyond one minute, and how often the book breaks as it did on {crash}: three days of stress, one failure.

## post

# Post 4 draft

I measured the "jump activity index" of Bitcoin. The answer is 3. The maximum is 2.

Post 4 of a series that went looking for jumps in crypto and found fast volatility. Post 3 put the jump share of Bitcoin at zero. So what are the large returns?

The literature asks what kind of jumps a price has: rare and large (Merton), or an endless stream of small ones (variance gamma, CGMY). Its number for that is the Blumenthal-Getoor index, between 0 and 2. The classic estimate for large US stocks is about 1.5.

The estimator counts returns above a threshold. I ran it on nine years of 1-minute BTC bars and on every trade of four coins in October 2026.

- BTC, 1-minute bars: {btc_beta:.2f}, with a standard error of {btc_se:.2f}.
- BTC, ETH, SOL, DOGE at 1, 5 and 15 seconds: between {tick_lo:.1f} and {tick_hi:.1f}.
- A simulated process with index 1.5: {stable_5:.2f}.
- A simulated path with no jumps, only volatility bursts: {bursts_5:.1f}.

An index above 2 is not an index. The estimator's authors say so: the assumption fails, possibly because there are no jumps to measure. What the 3 does describe is the cubic tail of returns, known since 1998. That tail is the number to keep: a Gaussian on local volatility expects {expected:.0f} one-minute returns beyond 5 standard deviations in nine years. There are {above:,}.

Could the tail be rare, large jumps? A 20 bps jump is a 20 bps return at any clock.

- BTC one-minute returns above {level:.0f} bps in October: {fixed}.
- BTC one-second returns that large: {one_second}.

Inside those moves the biggest second carries {big_second}% of the move, and half of it takes {to_half} seconds. Slides again, one scale down.

Then three days of stress. On 5 August 2024 the test holds: {aug[1m][BTC]} one-minute returns of 1% or more in BTC, {aug[1s][BTC]} at one second. On {crash} it breaks: {bad[1m][BTC]} and {bad[1s][BTC]}, with a move of {bad[Largest 1-second move (%)][BTC]:.1f}% inside one second. When the book empties, the tape does gap.

What it changes: pure-jump models are out as descriptions of the path, and jump diffusions have little left to explain. The tail is in the volatility. A jump leaves risk no hedge can remove. A slide can be followed, at a price. That is the next post.

In risk terms:

1. The number. Returns beyond 5 local standard deviations arrive {times:,.0f} times more often than a Gaussian says.
2. What it changes. Knowing the volatility does not fix the tail. A limit set in volatility units needs a tail of index 3 behind it.
3. What it does not show. How often the book breaks: three days of stress, one failure.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

References:
Aït-Sahalia and Jacod (2009), Estimating the degree of activity of jumps in high frequency data. https://arxiv.org/abs/0908.3095
Gopikrishnan, Meyer, Amaral and Stanley (1998), Inverse cubic law for the probability distribution of stock price variations. https://arxiv.org/abs/cond-mat/9803374

#quant #volatility #crypto #derivatives

---

Images to attach, in order: figures/04_exceedances.png (hero), figures/04_clock_test.png. Equation images in figures/04_eq_*.png if a carousel is used.
