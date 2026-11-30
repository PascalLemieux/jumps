# Text of notebook 7

The sentences of `07_smile_term_structure.ipynb` that quote results. The notebook fills in every `{...}` from
its own tables when it runs and shows each block under the cell that computed the numbers. Edit the wording
here, never the numbers. A block starts at a `## key` line.

## claim

- **The skew and the curvature follow power laws, steeper than roughness allows.** Across expiries from a day to a year, the at-the-money skew grows like the time to expiry to the power {skew[Exponent, median]:.2f} and the curvature to the power {curv[Exponent, median]:.2f}. The roughness of the path, H = {H_path:.2f}, predicts {skew_path:.2f} and {curv_path:.2f}. No rough volatility goes beyond -0.5 and -1.
- **Read as a Hurst exponent, the smile gives {H_skew:.2f} and {H_curv:.2f}.** A Hurst exponent cannot be negative. As in post 4, the estimator is answering another question.
- **It is not the measurement.** The variance clock of post 2, the exchange's marks in place of trade prices, and wider or narrower fits leave the skew exponent between {skew_lo:.2f} and {skew_hi:.2f}.
- **What the exponents say is simple.** In standard deviations the smile keeps one shape from a week to six months, and is more pronounced still at one day. One standard deviation from the money, curvature lifts implied volatility by {b[1 day]:.1f}% of its level at one day, {b[1 week]:.1f}% at one week and {b[3 months]:.1f}% at three months.
- **Implied volatility itself is rough at the short end.** The one-day implied volatility has H = {h[Implied, 1 day, weekday means and fit error removed]:.2f}, against {h[Implied, 1 month]:.2f} at one month.

## coverage

{n_smiles:,} smiles on {n_days:,} days, {per_day:.0f} expiries a day at the median. The smile is convex almost everywhere: {convex:.0f}% of the fitted curvatures are positive.

The skew is another matter. Its sign follows the regime. It was positive, calls dearer than puts, in {positive[2022]}% of the smiles of 2022 and in {positive[2024]}% of those of 2024. A skew that changes sign cannot be summarised by one power law, so the curvature is carried alongside it throughout.

## term_structure

Both term structures are close to straight lines on logarithmic scales. Day by day, the skew grows with an exponent of {skew[Exponent, median]:.2f} at the median, with quartiles of {skew[Lower quartile]:.2f} and {skew[Upper quartile]:.2f}. The curvature has {curv[Exponent, median]:.2f}, with quartiles of {curv[Lower quartile]:.2f} and {curv[Upper quartile]:.2f}. The sign rule leaves out {dropped:.0f}% of the {n_days:,} days for the skew. The curvature needs no such rule and uses nearly all of them.

The classical models are out: the skew does not level off as the expiry approaches. From {far_days:.0f} days to {short_days:.0f} day it is multiplied by {skew_ratio:.0f}, and the curvature by {curv_ratio:.0f}.

Rough volatility is the natural reading, and it does not fit either. With the H of the path, {H_path:.2f}, the skew would be multiplied by {skew_ratio_path:.0f} over the same stretch and the curvature by {curv_ratio_path:.0f}. The dashed lines on the chart are that prediction. Turned into a Hurst exponent, the skew gives {H_skew:.2f} and the curvature {H_curv:.2f}. A Hurst exponent lies between 0 and 1. This is the situation of post 4, where an index bounded by 2 came out at 3: the regression is sound, and the number is not what it is called.

The exponents sit at the edge of what any model can produce. In the limit of a vanishing time to expiry a skew cannot grow faster than the power -0.5, and that rate is what a jump process with no diffusion gives in many models. Over the range measured here, a day to a year, the smile is at that limit and a little beyond it.

## checks

None of the three moves the result. On the variance clock the exponents are {clock[Skew exponent]:.2f} and {clock[Curvature exponent]:.2f}, against {base[Skew exponent]:.2f} and {base[Curvature exponent]:.2f}. The clock stretches or shrinks a one-day option by a factor between {clock_lo:.2f} and {clock_hi:.2f}, and a regression across a year of maturities does not notice. With the exchange's marks in place of trade prices they are {mark[Skew exponent]:.2f} and {mark[Curvature exponent]:.2f}: the bounce is not what steepens the short end. The narrow window gives {narrow[Skew exponent]:.2f} and {narrow[Curvature exponent]:.2f}, the wide one {wide[Skew exponent]:.2f} and {wide[Curvature exponent]:.2f}.

Across the five rows the skew exponent stays between {skew_lo:.2f} and {skew_hi:.2f} and the curvature exponent between {curv_lo:.2f} and {curv_hi:.2f}. Every one of them is beyond what a rough volatility can produce.

## weekday

The market knows the week. A one-day option traded on a Saturday morning is priced at {implied[Saturday]:.2f} of the weekday volatility, and Bitcoin then realizes {realized[Saturday]:.2f} of it. On a Sunday the two figures are {implied[Sunday]:.2f} and {realized[Sunday]:.2f}. The rhythm that post 2 had to remove from a jump test is in the price of a one-day option.

## standard

From a week to six months the two terms hardly move. One standard deviation from the money, the curvature term lifts implied volatility by {b[1 week]:.1f}% of its level at one week, {b[1 month]:.1f}% at one month, {b[3 months]:.1f}% at three months and {b[6 months and over]:.1f}% beyond six. At one day it is larger still: {b[1 day]:.1f}%. The skew term goes from {a[1 day]:.1f}% at one day to {a[3 months]:.1f}% at three months.

A rough volatility with the path's H would shrink both as the expiry approaches. Starting from the three-month smile it gives {b_rough:.1f}% for the curvature term at one day, where the market has {b[1 day]:.1f}%, and {a_rough:.1f}% for the skew term, where the market has {a[1 day]:.1f}%.

So the option market prices a distribution of returns that keeps its shape, in units of its own standard deviation, from a week to six months, and that is further from a Gaussian at one day than at any longer horizon. Post 4 found the same on the path, one scale down: one tail, of index 3, at every clock from a second to a minute. Neither a jump diffusion nor a volatility as rough as the path produces a smile like that.

## carr_wu

There is nothing to test. In the last four hours of an option's life, beyond one daily standard deviation from the money, prints at five ticks or more come at a rate of {far_late:.1f} a day. Even between half and one standard deviation there are {near_late:.1f} a day in the last two hours. The options that would decide the question have stopped trading, or trade at the minimum price, hours before they expire. The test is left out. With quotes it could be run.

## dynamics

Implied volatility is rough at the short end and smooth further out. As measured, the one-day series gives H = {h[Implied, 1 day, as measured]:.2f}, but that is the week again: a Saturday priced at {implied[Saturday]:.2f} of a weekday, every week, reads as roughness, exactly as in post 6. With the weekday means removed it is {h[Implied, 1 day, weekday means removed]:.2f}, and {h[Implied, 1 day, weekday means and fit error removed]:.2f} once the error of the fit is removed. The realized volatility of the same 24-hour windows gives {h[Realized volatility of the same 24 hours, weekday means removed]:.2f}. The one-day option is about as rough as the day it prices.

At one week the estimate is {h[Implied, 1 week]:.2f}, at one month {h[Implied, 1 month]:.2f}, and Deribit's own 30-day index gives {h[DVOL, the exchange's 30-day index]:.2f}. A longer option averages the variance of more days, and averaging smooths. For a book, that puts the roughness in the gamma and at the short end of the surface, not in the 30-day vega.

## four

The first two rows agree: {four[Realized volatility, the path (post 6)]:.2f} for the path and {four[Implied volatility, one day]:.2f} for the one-day implied volatility. Volatility is rough, realized or implied, by about the same amount.

The last two do not belong on the same scale. {four[Term structure of the skew]:.2f} and {four[Term structure of the curvature]:.2f} are not rougher volatilities. They say that the smile does not change with the maturity the way a rough volatility of {four[Realized volatility, the path (post 6)]:.2f} would change it. The short end is richer than the dynamics of volatility justify, on the path or in the surface. Whether that excess is a premium, and who earns it, is post 8.

## takeaways

1. From a day to a year, the at-the-money skew of Bitcoin options grows like the time to expiry to the power {skew[Exponent, median]:.2f} and the curvature to the power {curv[Exponent, median]:.2f}. Classical stochastic volatility and jump diffusions, which keep the skew finite, are out.
2. A volatility as rough as the path, H = {H_path:.2f}, predicts {skew_path:.2f} and {curv_path:.2f}. Between three months and one day the skew steepens {skew_gap:.1f} times more than that.
3. Read as a Hurst exponent the smile gives {H_skew:.2f} and {H_curv:.2f}, below zero. The exponents sit at the limit that any model allows.
4. It is not the calendar, the bounce or the window: five ways of measuring give skew exponents between {skew_lo:.2f} and {skew_hi:.2f}.
5. In standard deviations the smile has one shape from a week to six months and is more pronounced at one day. The market prices a distribution that does not flatten as the horizon shortens.
6. The market prices the week: a Saturday option at {implied[Saturday]:.2f} of a weekday, for a realized {realized[Saturday]:.2f}.
7. Implied volatility is as rough as realized volatility at one day, H = {four[Implied volatility, one day]:.2f}, and smooth at one month, {h[Implied, 1 month]:.2f}.

## risk

1. **The number.** From the weekly smile to the daily one the skew is multiplied by {skew_week:.1f} and the curvature by {curv_week:.1f}. A rough model fitted to the path says {skew_week_path:.1f} and {curv_week_path:.1f}.
2. **What it changes.** To mark a daily smile from the weekly one, keep its shape in standard deviations: the same percentage above the money at the same number of standard deviations. A model calibrated to the weekly smile with the roughness of the path marks the dailies too flat.
3. **What it does not show.** The wings, anything inside the last day, and whether the short end is paid for. That is post 8.

## post

# Post 7 draft

I measured how rough Bitcoin's volatility is from its option smile. The answer is a negative Hurst exponent.

Post 7 of a series that went looking for jumps in crypto and found fast volatility. Post 6 found a rough volatility on the path, H = {H_path:.2f}. Does the option market price the same thing?

Short-dated smiles are steeper than classical models allow. Two explanations: jumps, or rough volatility. They differ in how fast the smile steepens as expiry approaches.

- Classical stochastic volatility, and jump diffusions: the at-the-money skew stays finite.
- Rough volatility: the skew grows like T^(H - 1/2), the curvature like T^(2H - 1).
- No model at all: faster than T^(-1/2).

I built {n_smiles:,} smiles from every BTC option trade on Deribit since 2021, all public, and regressed skew and curvature on time to expiry, day by day.

- Skew exponent: {skew[Exponent, median]:.2f}. The path's H predicts {skew_path:.2f}.
- Curvature exponent: {curv[Exponent, median]:.2f}. Predicted: {curv_path:.2f}.
- Implied H: {H_skew:.2f} and {H_curv:.2f}.

A Hurst exponent cannot be negative. Same situation as post 4, where an index capped at 2 came out at 3.

Is it the measurement? I tried time on the volatility clock of post 2, the exchange's marks in place of trade prices, and wider and narrower fits. The skew exponent stays between {skew_lo:.2f} and {skew_hi:.2f}.

What it means: in standard deviations the smile does not flatten as expiry approaches. One standard deviation out, curvature adds {b[1 day]:.0f}% to implied volatility on a one-day option and {b[3 months]:.0f}% on a three-month one. A rough model with the path's H would give {b_rough:.0f}% at one day.

Two side results.
- The market prices the week: a Saturday one-day option at {implied[Saturday]:.2f} of weekday volatility. Realized: {realized[Saturday]:.2f}.
- One-day implied volatility is as rough as realized: H = {four[Implied volatility, one day]:.2f}. At one month: {h[Implied, 1 month]:.2f}.

So, jumps or roughness? The path says roughness. The smile asks for more than that roughness can deliver. The short end is richer than the dynamics justify. Whether that is a premium is the next post.

In risk terms:

1. The number. From the weekly smile to the daily one, skew is multiplied by {skew_week:.1f} and curvature by {curv_week:.1f}. A rough model at the path's H says {skew_week_path:.1f} and {curv_week_path:.1f}.
2. What it changes. Mark short smiles by keeping their shape in standard deviations.
3. What it does not show. The wings, and the last day.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

References:
El Euch, Fukasawa, Gatheral and Rosenbaum (2019), Short-term at-the-money asymptotics under stochastic volatility models. https://arxiv.org/abs/1801.08675
Gerhold, Gülüm and Pinter (2016), Small-maturity asymptotics for the at-the-money implied volatility slope in Lévy models. https://arxiv.org/abs/1310.3061

#quant #volatility #crypto #derivatives

---

Images to attach, in order: figures/07_term_structure.png (hero). Equation images in figures/07_eq_*.png if a carousel is used.
