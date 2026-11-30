"""Delta hedging a short option along real price paths.

A short at-the-money call is sold at the start of a window and delta-hedged
with the underlying until expiry, rebalancing at a chosen interval. The model
enters only through the Black-Scholes delta; the path is whatever the market
did. Rates and carry are set to zero.

The hedged profit of the seller is

    premium - payoff + sum of delta_j * (S_{j+1} - S_j),

and its dispersion across windows is the hedging error.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.special import ndtr

MINUTES_PER_YEAR = 365 * 1440


def bs_call(spot: np.ndarray, strike: np.ndarray, sigma: np.ndarray, tau: np.ndarray) -> np.ndarray:
    """Black-Scholes call price with zero rates. ``tau`` in years; at ``tau = 0`` the payoff."""
    spot, strike, sigma, tau = np.broadcast_arrays(spot, strike, sigma, tau)
    out = np.maximum(spot - strike, 0.0).astype(float)
    live = tau > 0
    v = sigma[live] * np.sqrt(tau[live])
    d1 = np.log(spot[live] / strike[live]) / v + 0.5 * v
    out[live] = spot[live] * ndtr(d1) - strike[live] * ndtr(d1 - v)
    return out


def bs_delta(spot: np.ndarray, strike: np.ndarray, sigma: np.ndarray, tau: np.ndarray) -> np.ndarray:
    """Black-Scholes call delta with zero rates, for ``tau > 0``."""
    v = sigma * np.sqrt(tau)
    return ndtr(np.log(spot / strike) / v + 0.5 * v)


def bs_gamma(spot: np.ndarray, strike: np.ndarray, sigma: np.ndarray, tau: np.ndarray) -> np.ndarray:
    """Black-Scholes gamma with zero rates, for ``tau > 0``."""
    v = sigma * np.sqrt(tau)
    d1 = np.log(spot / strike) / v + 0.5 * v
    return np.exp(-0.5 * d1**2) / np.sqrt(2.0 * np.pi) / (spot * v)


def windows(close: pd.Series, days: int, start_hour: int = 8, weekday: int | None = None,
            first: str | None = None, last: str | None = None) -> tuple[pd.DatetimeIndex, np.ndarray]:
    """Non-overlapping price windows of ``days`` days on the 1-minute grid.

    Each window starts at ``start_hour`` UTC (08:00 is Deribit's expiry time),
    on every day for one-day windows or on the given ``weekday`` otherwise, and
    holds ``days * 1440 + 1`` prices. Gaps of up to five minutes are forward
    filled; windows with longer gaps are dropped. Returns the start times and
    the (window x minute) price matrix.
    """
    close = close.sort_index()
    grid = pd.date_range(close.index[0].ceil("D"), close.index[-1].floor("D"), freq="1min")
    # A bar stamped hh:mm closes one minute later, so the price *at* time t is the close of the bar before.
    px = close.reindex(grid - pd.Timedelta(minutes=1)).ffill(limit=5).to_numpy()
    n = days * 1440
    starts = pd.date_range(grid[0].floor("D") + pd.Timedelta(hours=start_hour), grid[-1], freq=f"{days}D")
    if weekday is not None:
        offset = (weekday - starts[0].dayofweek) % 7
        starts = pd.date_range(starts[0] + pd.Timedelta(days=offset), grid[-1], freq=f"{days}D")
    if first:
        starts = starts[starts >= pd.Timestamp(first, tz="UTC")]
    if last:
        starts = starts[starts <= pd.Timestamp(last, tz="UTC")]
    pos = ((starts - grid[0]) / pd.Timedelta(minutes=1)).astype(int).to_numpy()
    pos_ok = pos[(pos >= 0) & (pos + n < len(px))]
    block = np.stack([px[p: p + n + 1] for p in pos_ok])
    keep = np.isfinite(block).all(axis=1)
    return starts[(pos >= 0) & (pos + n < len(px))][keep], block[keep]


def realised_volatility(paths: np.ndarray, step: int = 1) -> np.ndarray:
    """Annualised volatility of each window from its ``step``-minute returns."""
    r = np.diff(np.log(paths[:, ::step]), axis=1)
    return np.sqrt(np.sum(r**2, axis=1) * MINUTES_PER_YEAR / (paths.shape[1] - 1))


def hedge(paths: np.ndarray, sigma: np.ndarray, step: int = 1, clock: np.ndarray | None = None, *,
          strike: np.ndarray | None = None, call: bool | np.ndarray = True,
          premium_sigma: np.ndarray | None = None, rebalance: np.ndarray | None = None,
          cost: float | np.ndarray | None = None, settle: np.ndarray | None = None) -> dict[str, np.ndarray]:
    """Sell one option on each path and delta-hedge it with the underlying.

    ``paths`` is (windows x minutes + 1); ``sigma`` is one annualised volatility
    per window, used for every delta and, unless ``premium_sigma`` says
    otherwise, for the premium. By default the option is an at-the-money call
    and the hedge is rebalanced every ``step`` minutes.

    ``clock``, if given, is a (windows x minutes) array of weights saying how
    the variance of each window is expected to be spread over its minutes; the
    delta then uses the share of variance still to come instead of the share of
    time.

    The keyword arguments open the experiment up:

    * ``strike`` (one per window) and ``call`` (True, False, or one flag per
      window) choose the option. A straddle or a strangle is the sum of two runs.
    * ``premium_sigma`` sells the option at one volatility and hedges it at
      another.
    * ``rebalance`` is a (windows x minutes) boolean array: True where the hedge
      is adjusted at the start of that minute. The first minute always trades.
      It replaces ``step``.
    * ``cost`` is a proportional cost per unit of notional traded, one number or
      one per window and minute, so that it can follow the state of the market.
    * ``settle`` is the price the option settles on, when it is not the last
      price of the path: an average, for example.

    Returns, per window, the seller's profit ``pnl`` before costs, the
    ``premium``, the ``turnover`` (notional traded in the underlying, including
    the first hedge and the final unwind) and, when ``cost`` is given, the
    ``cost`` paid.
    """
    n = paths.shape[1] - 1
    sig = np.asarray(sigma, dtype=float)
    plain = strike is None and premium_sigma is None and rebalance is None and cost is None and settle is None
    if plain and np.all(np.asarray(call)):
        strike_ = paths[:, 0]
        idx = np.arange(0, n, step)
        s = paths[:, idx]
        if clock is None:
            tau = (n - idx)[None, :] / MINUTES_PER_YEAR
        else:
            spent = np.c_[np.zeros(len(clock)), np.cumsum(clock, axis=1)]
            remaining = 1.0 - spent[:, idx] / spent[:, -1:]
            tau = remaining * n / MINUTES_PER_YEAR
        delta = bs_delta(s, strike_[:, None], sig[:, None], tau)
        nxt = paths[:, np.r_[idx[1:], n]]
        premium = bs_call(strike_, strike_, sig, np.full(len(strike_), n / MINUTES_PER_YEAR))
        pnl = premium - np.maximum(paths[:, -1] - strike_, 0.0) + np.sum(delta * (nxt - s), axis=1)
        trades = np.abs(np.diff(delta, axis=1, prepend=0.0)) * s
        turnover = trades.sum(axis=1) + np.abs(delta[:, -1]) * paths[:, -1]
        return {"pnl": pnl, "premium": premium, "turnover": turnover}

    windows_ = len(paths)
    strike_ = paths[:, 0] if strike is None else np.broadcast_to(np.asarray(strike, dtype=float), (windows_,))
    is_call = np.broadcast_to(np.asarray(call, dtype=bool), (windows_,))
    sold_at = sig if premium_sigma is None else np.asarray(premium_sigma, dtype=float)
    last = paths[:, -1] if settle is None else np.asarray(settle, dtype=float)
    full = np.full(windows_, n / MINUTES_PER_YEAR)
    premium = bs_call(paths[:, 0], strike_, sold_at, full) - np.where(is_call, 0.0, paths[:, 0] - strike_)
    payoff = np.where(is_call, np.maximum(last - strike_, 0.0), np.maximum(strike_ - last, 0.0))
    # With a fixed step the delta is only needed when it is traded; with a mask it is needed every minute.
    idx = np.arange(0, n, step) if rebalance is None else np.arange(n)
    s = paths[:, idx]
    if clock is None:
        tau = (n - idx)[None, :] / MINUTES_PER_YEAR
    else:
        spent = np.c_[np.zeros(len(clock)), np.cumsum(clock, axis=1)]
        tau = (1.0 - spent[:, idx] / spent[:, -1:]) * n / MINUTES_PER_YEAR
    held = bs_delta(s, strike_[:, None], sig[:, None], tau) - (~is_call)[:, None]
    if rebalance is not None:
        when = np.array(rebalance, dtype=bool)
        when[:, 0] = True
        held_from = np.maximum.accumulate(np.where(when, idx[None, :], 0), axis=1)
        held = np.take_along_axis(held, held_from, axis=1)          # the delta carried through each minute
    pnl = premium - payoff + np.sum(held * (paths[:, np.r_[idx[1:], n]] - s), axis=1)
    traded = np.abs(np.diff(held, axis=1, prepend=0.0)) * s
    unwind = np.abs(held[:, -1]) * paths[:, -1]
    out = {"pnl": pnl, "premium": premium, "turnover": traded.sum(axis=1) + unwind}
    if cost is not None:
        if np.ndim(cost):
            rate = np.broadcast_to(np.asarray(cost, dtype=float), (windows_, n))
            out["cost"] = (traded * rate[:, idx]).sum(axis=1) + unwind * rate[:, -1]
        else:
            out["cost"] = float(cost) * out["turnover"]
    return out


def simulate_paths(start: np.ndarray, sigma: np.ndarray, minutes: int, jump_share: float = 0.0,
                   jumps_per_day: float = 1.0, seed: int = 0, return_volatility: bool = False):
    """Benchmark paths on the 1-minute grid, one per entry of ``sigma``.

    Constant-volatility geometric Brownian motion with the given annualised
    volatility. With ``jump_share > 0`` that share of the variance comes from
    compound Poisson jumps with Gaussian sizes instead, a Merton jump diffusion
    with the same total variance on average.

    With ``return_volatility`` the function also returns the volatility each
    path delivered: the square root of its quadratic variation, annualised.
    That is ``sigma`` for the diffusion and depends on the jumps drawn
    otherwise. It is the simulated counterpart of "the day's realized
    volatility", known exactly instead of measured from the returns.
    """
    rng = np.random.default_rng(seed)
    sig = np.asarray(sigma, dtype=float)[:, None]
    dt = 1.0 / MINUTES_PER_YEAR
    r = sig * np.sqrt((1.0 - jump_share) * dt) * rng.standard_normal((len(sigma), minutes))
    variance = (1.0 - jump_share) * sig[:, 0] ** 2
    if jump_share > 0:
        lam = jumps_per_day / 1440.0
        jump_sd = sig * np.sqrt(jump_share * dt / lam)
        jumps = (rng.random(r.shape) < lam) * jump_sd * rng.standard_normal(r.shape)
        r = r + jumps
        variance = variance + np.sum(jumps**2, axis=1) / (minutes * dt)
    paths = np.asarray(start)[:, None] * np.exp(np.c_[np.zeros(len(sigma)), np.cumsum(r, axis=1)])
    return (paths, np.sqrt(variance)) if return_volatility else paths


def shuffle_signs(paths: np.ndarray, seed: int = 0) -> np.ndarray:
    """Placebo paths: the same absolute 1-minute returns, each given a random sign.

    The size of every return is kept, so the level of volatility and the time
    of day at which it arrived are untouched. What is removed is any link
    between the directions of successive minutes: no slides, no reversals.
    """
    rng = np.random.default_rng(seed)
    r = np.abs(np.diff(np.log(paths), axis=1))
    r = r * rng.choice([-1.0, 1.0], size=r.shape)
    return paths[:, :1] * np.exp(np.c_[np.zeros(len(r)), np.cumsum(r, axis=1)])


def largest_move(paths: np.ndarray, minutes: int = 15) -> np.ndarray:
    """Largest absolute log move over any span of ``minutes`` minutes inside each window."""
    lp = np.log(paths)
    return np.abs(lp[:, minutes:] - lp[:, :-minutes]).max(axis=1)


def expected_shortfall(x: np.ndarray, level: float = 0.975) -> float:
    """Mean of the worst ``1 - level`` share of outcomes: the average result on the worst days."""
    x = np.sort(np.asarray(x, dtype=float))
    return float(x[: max(1, int(round((1.0 - level) * len(x))))].mean())


def seasonal_clock(starts: pd.DatetimeIndex, minutes: int, factor: pd.Series) -> np.ndarray:
    """Expected share of variance of each minute of each window, from a seasonality factor.

    ``factor`` is the seasonality factor of 5-minute returns indexed by the end
    of each interval, as estimated in post 2. The weight of a minute is the
    squared factor of the 5-minute slot it falls in.
    """
    step = np.timedelta64(1, "m").astype(f"timedelta64[{starts.unit}]").astype(np.int64)
    ends = starts.asi8[:, None] + np.arange(1, minutes + 1, dtype=np.int64)[None, :] * step
    stamps = pd.DatetimeIndex(ends.ravel().astype(f"datetime64[{starts.unit}]"), tz="UTC").ceil("5min")
    w = factor.reindex(stamps).to_numpy().reshape(len(starts), minutes) ** 2
    return np.where(np.isfinite(w), w, 1.0)


def variance_timing(paths: np.ndarray, sigma: np.ndarray, block: int = 1) -> np.ndarray:
    """Profit of a continuously hedged short call implied by where the variance fell.

    ``0.5 * sum of gamma * S^2 * (sigma^2 dt - r^2)`` over the minutes of each
    window: the option was sold for a variance of ``sigma^2`` spread evenly over
    time, and pays for the variance that occurred, weighted by the gamma at
    that moment. With ``block > 1`` both the gamma and the variance are
    aggregated over blocks of that many minutes first, which keeps only the
    information of which block was volatile.
    """
    n = paths.shape[1] - 1
    s = paths[:, :-1]
    tau = (n - np.arange(n))[None, :] / MINUTES_PER_YEAR
    sig = np.asarray(sigma, dtype=float)[:, None]
    gamma = bs_gamma(s, paths[:, :1], sig, tau)
    gap = sig**2 * s**2 / MINUTES_PER_YEAR - np.diff(paths, axis=1) ** 2
    if block > 1:
        gamma = gamma.reshape(len(paths), -1, block).mean(axis=2)
        gap = gap.reshape(len(paths), -1, block).sum(axis=2)
    return 0.5 * np.sum(gamma * gap, axis=1)


def breakeven_multiplier(results: np.ndarray, multipliers: np.ndarray, draws: int = 0, seed: int = 0,
                         interval: float = 0.95) -> tuple[float, float, float]:
    """The multiplier at which the mean result crosses zero, with a bootstrap interval over windows.

    ``results`` is (multipliers x windows): the seller's result on every window
    when the option is sold and hedged at each multiple of a reference
    volatility. The mean is interpolated linearly between neighbouring
    multipliers. Returns the breakeven and the bounds of its interval, which
    are NaN when ``draws`` is zero.
    """
    def root(mean: np.ndarray) -> float:
        cross = np.where(np.sign(mean[:-1]) != np.sign(mean[1:]))[0]
        if not len(cross):
            return np.nan
        i = cross[0]
        return multipliers[i] - mean[i] * (multipliers[i + 1] - multipliers[i]) / (mean[i + 1] - mean[i])

    rng = np.random.default_rng(seed)
    n = results.shape[1]
    boots = [root(results[:, rng.integers(0, n, n)].mean(axis=1)) for _ in range(draws)]
    tail = (1 - interval) / 2
    lo, hi = np.nanquantile(boots, [tail, 1 - tail]) if draws else (np.nan, np.nan)
    return root(results.mean(axis=1)), float(lo), float(hi)


def shuffle_order(paths: np.ndarray, seed: int = 0) -> np.ndarray:
    """Placebo paths: the same 1-minute returns of each window, in a random order."""
    rng = np.random.default_rng(seed)
    r = rng.permuted(np.diff(np.log(paths), axis=1), axis=1)
    return paths[:, :1] * np.exp(np.c_[np.zeros(len(paths)), np.cumsum(r, axis=1)])


# --------------------------------------------------------------------------
# Rebalancing rules that react to the market
# --------------------------------------------------------------------------

def listening_clock(starts: pd.DatetimeIndex, minutes: int, events: pd.DatetimeIndex, listen: int,
                    base: int = 60) -> np.ndarray:
    """A rebalancing mask that follows a slow clock and switches to every minute after an event.

    ``starts`` are the start times of the windows and ``minutes`` their length.
    The hedge is rebalanced every ``base`` minutes, and every minute during the
    ``listen`` minutes that follow each of ``events``, which are the times at
    which an event became known. Returns the (windows x minutes) mask for
    :func:`hedge`.
    """
    origin = starts[0]
    total = int((starts[-1] - origin) / pd.Timedelta(minutes=1)) + minutes
    at = ((events - origin) / pd.Timedelta(minutes=1)).astype(int).to_numpy()
    at = at[(at >= 0) & (at < total)]
    switch = np.zeros(total + listen + 1, dtype=np.int64)
    np.add.at(switch, at, 1)
    np.add.at(switch, at + listen, -1)
    fast = np.cumsum(switch)[:total] > 0
    first = ((starts - origin) / pd.Timedelta(minutes=1)).astype(int).to_numpy()
    mask = np.stack([fast[p: p + minutes] for p in first])
    mask[:, ::base] = True
    return mask


def delta_band(paths: np.ndarray, sigma: np.ndarray, width: float, strike: np.ndarray | None = None) -> np.ndarray:
    """A rebalancing mask that trades when the delta has moved by more than ``width`` since the last trade.

    The delta is looked at every minute. Returns the (windows x minutes) mask
    for :func:`hedge`; the option is the call of :func:`hedge`, whose delta
    moves like the put's.
    """
    n = paths.shape[1] - 1
    strike_ = paths[:, 0] if strike is None else np.asarray(strike, dtype=float)
    tau = (n - np.arange(n))[None, :] / MINUTES_PER_YEAR
    delta = bs_delta(paths[:, :-1], strike_[:, None], np.asarray(sigma, dtype=float)[:, None], tau)
    mask = np.zeros(delta.shape, dtype=bool)
    mask[:, 0] = True
    held = delta[:, 0].copy()
    for j in range(1, n):
        move = np.abs(delta[:, j] - held) > width
        mask[:, j] = move
        held = np.where(move, delta[:, j], held)
    return mask
