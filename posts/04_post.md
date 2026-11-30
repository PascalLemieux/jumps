# Post 4 draft

I measured the "jump activity index" of Bitcoin. The answer is 3. The maximum is 2.

Post 4 of a series that went looking for jumps in crypto and found fast volatility. Post 3 put the jump share of Bitcoin at zero. So what are the large returns?

The literature asks what kind of jumps a price has: rare and large (Merton), or an endless stream of small ones (variance gamma, CGMY). Its number for that is the Blumenthal-Getoor index, between 0 and 2. The classic estimate for large US stocks is about 1.5.

The estimator counts returns above a threshold. I ran it on nine years of 1-minute BTC bars and on every trade of four coins in October 2026.

- BTC, 1-minute bars: 2.99, with a standard error of 0.03.
- BTC, ETH, SOL, DOGE at 1, 5 and 15 seconds: between 2.6 and 3.9.
- A simulated process with index 1.5: 1.57.
- A simulated path with no jumps, only volatility bursts: 3.1.

An index above 2 is not an index. The estimator's authors say so: the assumption fails, possibly because there are no jumps to measure. What the 3 does describe is the cubic tail of returns, known since 1998. That tail is the number to keep: a Gaussian on local volatility expects 3 one-minute returns beyond 5 standard deviations in nine years. There are 17,040.

Could the tail be rare, large jumps? A 20 bps jump is a 20 bps return at any clock.

- BTC one-minute returns above 20 bps in October: 231.
- BTC one-second returns that large: 12.

Inside those moves the biggest second carries 25% of the move, and half of it takes 29 seconds. Slides again, one scale down.

Then three days of stress. On 5 August 2024 the test holds: 9 one-minute returns of 1% or more in BTC, 0 at one second. On 10 October 2025 it breaks: 7 and 4, with a move of 3.2% inside one second. When the book empties, the tape does gap.

What it changes: pure-jump models are out as descriptions of the path, and jump diffusions have little left to explain. The tail is in the volatility. A jump leaves risk no hedge can remove. A slide can be followed, at a price. That is the next post.

In risk terms:

1. The number. Returns beyond 5 local standard deviations arrive 6,213 times more often than a Gaussian says.
2. What it changes. Knowing the volatility does not fix the tail. A limit set in volatility units needs a tail of index 3 behind it.
3. What it does not show. How often the book breaks: three days of stress, one failure.

Notebook, code and data loaders: https://github.com/PascalLemieux/jumps

References:
Aït-Sahalia and Jacod (2009), Estimating the degree of activity of jumps in high frequency data. https://arxiv.org/abs/0908.3095
Gopikrishnan, Meyer, Amaral and Stanley (1998), Inverse cubic law for the probability distribution of stock price variations. https://arxiv.org/abs/cond-mat/9803374

#quant #volatility #crypto #derivatives

---

Images to attach, in order: figures/04_exceedances.png (hero), figures/04_clock_test.png. Equation images in figures/04_eq_*.png if a carousel is used.
