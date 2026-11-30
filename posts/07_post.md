# Post 7 draft

I measured how rough Bitcoin's volatility is from its option smile. The answer is a negative Hurst exponent.

Post 7 of a series that went looking for jumps in crypto and found fast volatility. Post 6 found a rough volatility on the path, H = 0.14. Does the option market price the same thing?

Short-dated smiles are steeper than classical models allow. Two explanations: jumps, or rough volatility. They differ in how fast the smile steepens as expiry approaches.

- Classical stochastic volatility, and jump diffusions: the at-the-money skew stays finite.
- Rough volatility: the skew grows like T^(H - 1/2), the curvature like T^(2H - 1).
- No model at all: faster than T^(-1/2).

I built 20,115 smiles from every BTC option trade on Deribit since 2021, all public, and regressed skew and curvature on time to expiry, day by day.

- Skew exponent: -0.56. The path's H predicts -0.36.
- Curvature exponent: -1.12. Predicted: -0.73.
- Implied H: -0.06 and -0.06.

A Hurst exponent cannot be negative. Same situation as post 4, where an index capped at 2 came out at 3.

Is it the measurement? I tried time on the volatility clock of post 2, the exchange's marks in place of trade prices, and wider and narrower fits. The skew exponent stays between -0.60 and -0.55.

What it means: in standard deviations the smile does not flatten as expiry approaches. One standard deviation out, curvature adds 10% to implied volatility on a one-day option and 5% on a three-month one. A rough model with the path's H would give 2% at one day.

Two side results.
- The market prices the week: a Saturday one-day option at 0.58 of weekday volatility. Realized: 0.66.
- One-day implied volatility is as rough as realized: H = 0.13. At one month: 0.38.

So, jumps or roughness? The path says roughness. The smile asks for more than that roughness can deliver. The short end is richer than the dynamics justify. Whether that is a premium is the next post.

In risk terms:

1. The number. From the weekly smile to the daily one, skew is multiplied by 3.0 and curvature by 8.9. A rough model at the path's H says 2.0 and 4.1.
2. What it changes. Mark short smiles by keeping their shape in standard deviations.
3. What it does not show. The wings, and the last day.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

References:
El Euch, Fukasawa, Gatheral and Rosenbaum (2019), Short-term at-the-money asymptotics under stochastic volatility models. https://arxiv.org/abs/1801.08675
Gerhold, Gülüm and Pinter (2016), Small-maturity asymptotics for the at-the-money implied volatility slope in Lévy models. https://arxiv.org/abs/1310.3061

#quant #volatility #crypto #derivatives

---

Images to attach, in order: figures/07_term_structure.png (hero). Equation images in figures/07_eq_*.png if a carousel is used.
