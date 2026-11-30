"""The hedging engine: the extended version must leave the original experiment untouched."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from jumps import hedging as hg  # noqa: E402


def reference_hedge(paths, sigma, step, clock=None):
    """The engine as it was when notebook 5 was first built: at-the-money call, fixed step."""
    n = paths.shape[1] - 1
    strike = paths[:, 0]
    sig = np.asarray(sigma, dtype=float)
    idx = np.arange(0, n, step)
    s = paths[:, idx]
    if clock is None:
        tau = (n - idx)[None, :] / hg.MINUTES_PER_YEAR
    else:
        spent = np.c_[np.zeros(len(clock)), np.cumsum(clock, axis=1)]
        remaining = 1.0 - spent[:, idx] / spent[:, -1:]
        tau = remaining * n / hg.MINUTES_PER_YEAR
    delta = hg.bs_delta(s, strike[:, None], sig[:, None], tau)
    nxt = paths[:, np.r_[idx[1:], n]]
    premium = hg.bs_call(strike, strike, sig, np.full(len(strike), n / hg.MINUTES_PER_YEAR))
    pnl = premium - np.maximum(paths[:, -1] - strike, 0.0) + np.sum(delta * (nxt - s), axis=1)
    trades = np.abs(np.diff(delta, axis=1, prepend=0.0)) * s
    turnover = trades.sum(axis=1) + np.abs(delta[:, -1]) * paths[:, -1]
    return {"pnl": pnl, "premium": premium, "turnover": turnover}


def sample(windows=200, minutes=1440, seed=4):
    rng = np.random.default_rng(seed)
    sigma = rng.uniform(0.3, 1.2, windows)
    paths = hg.simulate_paths(rng.uniform(20_000, 90_000, windows), sigma, minutes, jump_share=0.2, seed=seed)
    return paths, sigma, rng


def test_default_behaviour_is_bit_identical():
    paths, sigma, rng = sample()
    clock = rng.uniform(0.2, 3.0, (len(paths), paths.shape[1] - 1))
    for step in (1, 5, 15, 60, 240, 720, 1440):
        for c in (None, clock):
            new, old = hg.hedge(paths, sigma, step, clock=c), reference_hedge(paths, sigma, step, clock=c)
            for key in old:
                assert np.array_equal(new[key], old[key]), (step, key)


def test_mask_reproduces_fixed_step():
    paths, sigma, _ = sample()
    n = paths.shape[1] - 1
    for step in (1, 15, 60):
        mask = np.zeros((len(paths), n), dtype=bool)
        mask[:, ::step] = True
        new, old = hg.hedge(paths, sigma, rebalance=mask), reference_hedge(paths, sigma, step)
        for key in old:
            assert np.allclose(new[key], old[key], rtol=1e-10, atol=1e-8), (step, key)


def test_fixed_step_matches_its_mask_for_any_option():
    paths, sigma, _ = sample()
    n = paths.shape[1] - 1
    rate = np.full((len(paths), n), 1e-4)
    rate[:, 700:] = 4e-4
    for step in (1, 15, 60):
        mask = np.zeros((len(paths), n), dtype=bool)
        mask[:, ::step] = True
        options = dict(strike=paths[:, 0] * 1.02, call=False, premium_sigma=sigma * 1.3, cost=rate, settle=paths[:, -1] * 0.999)
        quick, slow = hg.hedge(paths, sigma, step, **options), hg.hedge(paths, sigma, rebalance=mask, **options)
        for key in slow:
            assert np.allclose(quick[key], slow[key], rtol=1e-10, atol=1e-8), (step, key)


def test_put_and_call_hedge_to_the_same_result():
    paths, sigma, _ = sample()
    strike = paths[:, 0] * 1.03
    call = hg.hedge(paths, sigma, 5, strike=strike, call=True)
    put = hg.hedge(paths, sigma, 5, strike=strike, call=False)
    assert np.allclose(call["pnl"], put["pnl"], rtol=1e-9, atol=1e-6)            # same gamma, same hedged result
    assert np.allclose(call["premium"] - put["premium"], paths[:, 0] - strike)   # parity at zero rates


def test_premium_volatility_only_moves_the_premium():
    paths, sigma, _ = sample()
    base = hg.hedge(paths, sigma, 15, strike=paths[:, 0])
    dear = hg.hedge(paths, sigma, 15, strike=paths[:, 0], premium_sigma=1.2 * sigma)
    assert np.allclose(dear["pnl"] - base["pnl"], dear["premium"] - base["premium"])
    assert np.allclose(dear["turnover"], base["turnover"])


def test_cost_and_settlement():
    paths, sigma, _ = sample()
    flat = hg.hedge(paths, sigma, 15, cost=1e-4)
    assert np.allclose(flat["cost"], 1e-4 * flat["turnover"])
    wide = np.full((len(paths), paths.shape[1] - 1), 1e-4)
    wide[:, 600:] = 5e-4
    assert np.all(hg.hedge(paths, sigma, 15, cost=wide)["cost"] >= flat["cost"])
    settle = paths[:, -1] * 1.01
    moved = hg.hedge(paths, sigma, 15, settle=settle)
    payoff = lambda x: np.maximum(x - paths[:, 0], 0.0)                      # noqa: E731
    assert np.allclose(moved["pnl"] - flat["pnl"], payoff(paths[:, -1]) - payoff(settle))


def test_rules_that_react():
    paths, sigma, _ = sample()
    n = paths.shape[1] - 1
    # a band nobody can leave trades once; a band of zero width trades whenever the delta moves
    assert hg.delta_band(paths, sigma, 2.0).sum() == len(paths)
    assert hg.delta_band(paths, sigma, 0.0)[:, 1:].mean() > 0.99
    # with no event the listening clock is the slow clock; one event switches the next minutes on, in its window only
    import pandas as pd
    starts = pd.date_range("2024-01-01 08:00", periods=len(paths), freq="D", tz="UTC")
    quiet = hg.listening_clock(starts, n, pd.DatetimeIndex([], tz="UTC"), 30)
    assert quiet.sum() == len(paths) * (n // 60)
    event = pd.DatetimeIndex([starts[3] + pd.Timedelta(minutes=125)])
    heard = hg.listening_clock(starts, n, event, 30)
    assert heard[3, 125:155].all() and not heard[3, 155]
    assert heard.sum() - quiet.sum() == 30                         # minutes 125 to 154 hold none of the hourly ones
