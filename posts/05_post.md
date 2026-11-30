# Post 5 draft

Hedge a Bitcoin option every minute instead of every hour and the standard deviation of your result falls by 22%. Your worst days cost 36% less.

Post 4 ended on a claim: a jump cannot be hedged, a slide can be followed. Here it is tested with money. I sold a one-day at-the-money BTC call at 08:00 UTC, priced at DVOL, and delta-hedged it on the real path. 2,030 days, April 2021 to October 2026. One thing changes: how often the hedge is rebalanced.

Standard deviation of the seller's result, in % of the premium:

- once a day: 79
- every hour: 41
- every 15 minutes: 35
- every minute: 32

For a diffusion the textbook says: halve the error, quadruple the trades, without end. Bitcoin stops at 15 minutes. That floor is not jumps. Tell the hedger the day's realized volatility in advance and about 89% of the variance goes. A delta hedge turns a short option into a bet on realized volatility.

Now the tail. Average loss on the worst 2.5% of days:

- every hour: 116% of the premium
- every 15 minutes: 91%
- every minute: 74%

From hourly to one minute the standard deviation falls 22%. The tail falls 36%.

Is that Bitcoin, or arithmetic? A placebo: keep the size of every one-minute return and draw its sign at random. Same volatility, same hours, no slides. There the tail and the standard deviation shrink together. The extra protection comes from direction. Large moves run one way for minutes. A slow clock takes them in one step, a fast one in pieces.

One trap. On the 100 days with the largest 15-minute move, the one-minute hedge beats the hourly one by 20 points of premium. The placebo, picked the same way, shows 13. Picking days by a one-way move flatters the fast clock. Picked by volatility alone the gap is 6 to 16 points, and nil in the placebo.

The price:

- The one-minute hedge finishes behind the hourly one on 61% of days. It loses on days that reverse.
- From 15 minutes to 1 minute, costs rise by 5.7 points of premium at 1 bp. That buys 3.0 points of standard deviation and 16.5 of tail loss.

In risk terms:

1. The number. Sold at DVOL, the worst 2.5% of days cost 116% of the premium hedged hourly and 74% hedged every minute.
2. What it changes. The rebalancing clock is a decision about the tail, not about the variance.
3. What it does not show. A real one-day implied volatility, a rule smarter than a timer, spreads in a crash.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

Reference:
Bertsimas, Kogan and Lo (2000), When is time continuous? https://www.ssrn.com/abstract=116688

#quant #volatility #crypto #derivatives

---

Images to attach, in order: figures/05_risk_and_cost.png (hero), figures/05_hedging_error.png. Equation images in figures/05_eq_*.png if a carousel is used.
