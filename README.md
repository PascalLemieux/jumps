<p align="center">
  <img src="figures/01_crash_panel.png" alt="The crash of 10 October 2025 in Bitcoin, Ether, XRP and Solana at 1-minute resolution: in each coin the largest 15-minute move of the day unfolds over many minutes, where a 15-minute bar shows one straight drop" width="520">
</p>

<h1 align="center">Jumps in financial time series</h1>

<p align="center">
  The code and notebooks behind a nine-part LinkedIn series that went looking for jumps in crypto<br>
  and found fast volatility: in the path, in the hedge, in the option smile and across coins.
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/pascal-lemieux/">Follow the series on LinkedIn</a> ·
  <a href="#the-series">Posts</a> ·
  <a href="#run-it-yourself">Run it</a> ·
  <a href="#how-the-code-is-organised">Code</a>
</p>

---

> Pascal Lemieux is a cross-asset quant with 20 years experience across J.P. Morgan, RBC, Société Générale, Numerix and First Abu Dhabi Bank, spanning structured products, derivatives pricing, volatility modelling and investment strategies. He now focuses on digital-asset derivatives: crypto options, volatility surfaces and hedging, including deep reinforcement learning for hedging and execution, work he began as co-founder of Affresco, a crypto-option market making startup. M.Sc. Financial Mathematics, Bayes Business School, and M.Sc. in Electrical and B.Eng. in Engineering Physics at Laval University.

This series tests what the jump literature claims against crypto market data, from 1-minute bars to tick trades and option trades. Every result is reproducible from the code in this repo. It went looking for jumps and found fast volatility. Every post asks the same question of a different effect: **is it real, or is it the
measurement?** Empirical evidence leads, with simulation kept to a small sanity check. Data
comes from the public archives of Binance and Deribit, which anyone can download without an account.

## The series

| # | Post | Question it answers | Code |
|:-:|------|---------------------|------|
| 1 | **Most "jumps" are not jumps** | Are the biggest moves discontinuities, or slides that bars cannot resolve? | [notebook](notebooks/01_jumps_vs_vol_bursts.ipynb) · [draft](posts/01_post.md) |
| 2 | **Intraday seasonality and false jumps** | How many detections are just the busy hours of the day? | [notebook](notebooks/02_intraday_seasonality.ipynb) · [draft](posts/02_post.md) |
| 3 | **Bid-ask bounce and microstructure noise** | What tick data does to jump tests, and how to average the noise out | [notebook](notebooks/03_microstructure_noise.ipynb) · [draft](posts/03_post.md) |
| 4 | **Finite or infinite activity** | A few big jumps, or an endless stream of small ones? | [notebook](notebooks/04_jump_activity.ipynb) · [draft](posts/04_post.md) |
| 5 | **What your hedge is really exposed to** | How much risk delta hedging can remove, how fast, and where the tail comes from | [notebook](notebooks/05_hedging_error.ipynb) · [draft](posts/05_post.md) |
| 6 | **Is volatility rough?** | Is the clean scaling line real, or a measurement artefact? | [notebook](notebooks/06_rough_volatility.ipynb) · [draft](posts/06_post.md) |
| 7 | **Jumps or roughness in the smile?** | Which one explains the short-dated skew? | [notebook](notebooks/07_smile_term_structure.ipynb) · [draft](posts/07_post.md) |
| 8 | **What the option seller is paid for** | Where the premium is, strike by strike, and what hedging costs leave of it | [notebook](notebooks/08_seller_premium.ipynb) · [draft](posts/08_post.md) |
| 9 | **Do volatility bursts cluster and spread?** | Aftershocks, Hawkes fits and their traps, a hedge that listens, and thirty coins in a burst | [notebook](notebooks/09_clustering_and_contagion.ipynb) · [draft](posts/09_post.md) |

### Post 1 in one picture

The largest moves in Bitcoin's history, seen at 1-minute resolution, are slides that
take minutes to unfold. On a 15-minute chart each is one candle, and the standard
bipower-variation jump test books the whole candle to the jump component. Its verdict
then depends on the bar size:

<p align="center">
  <img src="figures/01_jump_share_by_sampling.png" alt="Jump share of variance and share of days flagged by the BNS test, for BTC and ETH, at sampling intervals from 1 minute to 1 hour" width="520">
</p>

The estimators, for reference (LinkedIn does not render LaTeX, so these are exported as images from the notebook):

| Realized variance | Bipower variation | Relative jump measure | Variance gamma |
|:-:|:-:|:-:|:-:|
| ![RV](figures/01_eq_rv.png) | ![BV](figures/01_eq_bv.png) | ![RJ](figures/01_eq_rj.png) | ![VG](figures/01_eq_vg.png) |

## Run it yourself

```bash
git clone https://github.com/PascalLemieux/jumps.git && cd jumps
conda create -n jumps python=3.12 -y && conda activate jumps   # or any virtualenv
pip install -r requirements.txt
jupyter lab notebooks/
```

The first run of a notebook downloads 1-minute bars from Binance's public archive at
[`data.binance.vision`](https://data.binance.vision) (no API key) and caches them as
parquet under `data/`, which is git-ignored. The full BTC and ETH history, August 2017
to date, is about 440 MB and takes a few minutes. Post 1 also downloads XRP and SOL.

Later posts add to it, from public sources again, and every notebook reads the same cache,
so nothing is downloaded twice. Posts 3 and 4 use tick trades from the same archive for
October 2026 and three days of stress (post 3 adds CHZ, PSG and ACM). Posts 5, 7 and 8
use Deribit's DVOL index, a small download. Posts 7 to 9 use every BTC option trade on
Deribit since 2021, from the exchange's public trade history: about half an hour to
download and 600 MB on disk. Post 9 adds 5-minute bars for thirty coins, chosen by a rule
from the archive's own listing.

```python
from jumps.data import load_klines, to_daily_grid
from jumps.estimators import bns_jump_test, subsample_returns

btc = load_klines("BTCUSDT", "2023-01", "2024-12")        # 1-minute OHLCV, UTC index
grid = to_daily_grid(btc["close"])                         # (day x minute) log prices
res = bns_jump_test(subsample_returns(grid.to_numpy(), 5)) # 5-minute returns
res["rj"]                                                  # jump share of variance, per day
```

To use your own data, build a `pd.Series` of 1-minute closes indexed by UTC time and
pass it to `to_daily_grid`.

## How the code is organised

```
notebooks/   one notebook per post; each regenerates its figures and its post draft
  text/      the sentences that quote results, filled in from the tables when the notebook runs
posts/       the LinkedIn post drafts, written by the notebooks
figures/     exported charts and equation images, sized for LinkedIn (1680 x 1200)
tests/       known-answer tests for the hedging engine, the option helpers and the event tools (python -m pytest tests)
tools/       stamp_headers.py rewrites the shared header of every notebook
src/jumps/
  data.py         Binance archive: klines, tick trades, a universe of coins by rule; Deribit's DVOL index
  options.py      Deribit option trades, forwards, smiles and the variance strip
  simulate.py     paths with known jump content: volatility bursts, Poisson jumps, variance gamma
  estimators.py   realized variance, bipower variation, BNS test, largest-move scanner
  seasonality.py  the Lee-Mykland test and the weekly rhythm of volatility
  noise.py        tick data: Roll spread, pre-averaging, the cost of trading hour by hour
  activity.py     counting large increments: the activity index and the clock test
  hedging.py      delta hedging a short option on real paths: clocks, costs, bands, breakevens
  roughness.py    scaling of log-volatility, and what measurement does to it
  clustering.py   declustering, the aftershock curve, Hawkes fits
  series.py       the list of posts, the notebook header, text written from tables
  plotting.py     the series' figure style and chart helpers
```

The package is deliberately small and dependency-light (numpy, pandas, scipy, matplotlib,
pyarrow). It is not published on PyPI; the notebooks add `src/` to the path.

## References

- Christensen, K., Oomen, R. C. A. and Podolskij, M. (2014). Fact or friction: Jumps at ultra high frequency. *Journal of Financial Economics*, 114(3), 576-599. [arXiv:2602.10925](https://arxiv.org/abs/2602.10925)
- Barndorff-Nielsen, O. E. and Shephard, N. (2004). Power and bipower variation with stochastic volatility and jumps. *Journal of Financial Econometrics*, 2(1), 1-37. [doi:10.1093/jjfinec/nbh001](https://doi.org/10.1093/jjfinec/nbh001)
- Huang, X. and Tauchen, G. (2005). The relative contribution of jumps to total price variance. *Journal of Financial Econometrics*, 3(4), 456-499. [RePEc](https://ideas.repec.org/a/oup/jfinec/v3y2005i4p456-499.html)

## License

MIT. See [LICENSE](LICENSE). If you use the code or figures, a link back is appreciated.
