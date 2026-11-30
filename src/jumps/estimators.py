"""Realized measures and the Barndorff-Nielsen-Shephard jump test.

All functions take ``r``, an array of intraday log returns with shape
``(n_days, n_intraday)``, and return one value per day.

References
----------
Barndorff-Nielsen & Shephard (2004, 2006); Huang & Tauchen (2005).
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.special import gamma
from scipy.stats import norm

MU_1 = np.sqrt(2.0 / np.pi)                              # E|Z|
MU_43 = 2.0 ** (2.0 / 3.0) * gamma(7.0 / 6.0) / gamma(0.5)  # E|Z|^(4/3)
THETA = (np.pi / 2.0) ** 2 + np.pi - 5.0                 # ~0.609


def subsample_returns(logp: np.ndarray, step: int) -> np.ndarray:
    """Log returns from a (days x prices) table, keeping every ``step``-th price."""
    return np.diff(np.asarray(logp)[:, ::step], axis=1)


def realized_variance(r: np.ndarray) -> np.ndarray:
    """RV = sum r_i^2. Converges to integrated variance plus squared jumps."""
    return np.sum(r**2, axis=1)


def bipower_variation(r: np.ndarray) -> np.ndarray:
    """BV = mu_1^-2 sum |r_i||r_{i-1}|. Converges to integrated variance only."""
    n = r.shape[1]
    a = np.abs(r)
    return (n / (n - 1)) * np.sum(a[:, 1:] * a[:, :-1], axis=1) / MU_1**2


def tripower_quarticity(r: np.ndarray) -> np.ndarray:
    """Jump-robust estimate of integrated quarticity."""
    n = r.shape[1]
    a = np.abs(r) ** (4.0 / 3.0)
    s = np.sum(a[:, 2:] * a[:, 1:-1] * a[:, :-2], axis=1)
    return n * (n / (n - 2)) * s / MU_43**3


def bns_jump_test(r: np.ndarray) -> dict[str, np.ndarray]:
    """Ratio-form BNS test with the Huang-Tauchen max adjustment.

    Under the null of no jumps on a day, ``z`` is asymptotically N(0, 1).
    Large positive values reject. Returns RV, BV, the relative jump measure
    ``rj = (RV - BV) / RV``, the statistic ``z`` and its one-sided p-value.
    """
    n = r.shape[1]
    rv = realized_variance(r)
    bv = bipower_variation(r)
    tq = tripower_quarticity(r)
    rj = (rv - bv) / rv
    z = rj / np.sqrt(THETA / n * np.maximum(1.0, tq / bv**2))
    return {"rv": rv, "bv": bv, "rj": rj, "z": z, "pvalue": norm.sf(z)}


def jump_summary(logp: np.ndarray, steps: list[int], alpha: float = 0.01,
                 draws: int = 0, seed: int = 0) -> dict[str, np.ndarray]:
    """Jump share of variance and share of days flagged, per sampling step.

    ``steps`` are multiples of the base grid of ``logp``. The jump share is
    ``1 - sum(BV) / sum(RV)`` over all days, so it is not floored at zero and
    stays unbiased when the true share is zero.

    With ``draws > 0`` the result also holds 95% intervals from a bootstrap
    that resamples whole days: ``jump_share_lo``, ``jump_share_hi``,
    ``days_flagged_lo`` and ``days_flagged_hi``.
    """
    rng = np.random.default_rng(seed)
    out: dict[str, list] = {k: [] for k in ("jump_share", "days_flagged", "jump_share_lo", "jump_share_hi",
                                            "days_flagged_lo", "days_flagged_hi")}
    for step in steps:
        res = bns_jump_test(subsample_returns(logp, step))
        flag = res["pvalue"] < alpha
        out["jump_share"].append(1.0 - res["bv"].sum() / res["rv"].sum())
        out["days_flagged"].append(np.mean(flag))
        if draws:
            pick = rng.integers(0, len(flag), size=(draws, len(flag)))
            share = 1.0 - res["bv"][pick].sum(axis=1) / res["rv"][pick].sum(axis=1)
            out["jump_share_lo"].append(np.quantile(share, 0.025))
            out["jump_share_hi"].append(np.quantile(share, 0.975))
            out["days_flagged_lo"].append(np.quantile(flag[pick].mean(axis=1), 0.025))
            out["days_flagged_hi"].append(np.quantile(flag[pick].mean(axis=1), 0.975))
    return {k: np.array(v) for k, v in out.items() if v}


def largest_moves(
    logp: pd.Series,
    window_minutes: int = 15,
    top: int = 6,
    context_minutes: int = 15,
) -> pd.DataFrame:
    """Find the largest absolute ``window_minutes`` log returns in a 1-minute series.

    The window rolls over every start minute, not only clock-aligned bars, and at
    most one event is kept per UTC day, the largest on that day. Windows with a
    missing minute are skipped.

    Returns one row per event with the window start and end, the window return,
    the largest single 1-minute return inside it, its share of the window return,
    and the 1-minute path from ``context_minutes`` before the window to
    ``context_minutes`` after it as a cumulative return in percent.
    """

    logp = logp.sort_index()
    full = pd.date_range(logp.index[0].ceil("min"), logp.index[-1].floor("min"), freq="1min")
    lp = logp.reindex(full)
    r1 = lp.diff()
    # Window return over the last `window_minutes` minutes ending at t; NaN if any minute is missing.
    rw = lp - lp.shift(window_minutes)
    rw[r1.rolling(window_minutes).count() < window_minutes] = np.nan
    cand = rw.abs().dropna()
    daily_best = cand.groupby(cand.index.floor("D")).idxmax()
    ends = cand.loc[daily_best].sort_values(ascending=False).index[:top]

    rows = []
    for end in ends:
        start = end - pd.Timedelta(minutes=window_minutes)
        inside = r1.loc[start + pd.Timedelta(minutes=1) : end]
        biggest = inside.loc[inside.abs().idxmax()]
        ctx = lp.loc[start - pd.Timedelta(minutes=context_minutes) : end + pd.Timedelta(minutes=context_minutes)]
        rows.append({
            "start": start, "end": end,
            "window_return": rw.loc[end],
            "largest_minute": biggest,
            "largest_minute_share": abs(biggest) / abs(rw.loc[end]),
            "minutes_to_half": int((inside.cumsum().abs() >= 0.5 * abs(rw.loc[end])).to_numpy().argmax()) + 1,
            "path_pct": 100.0 * (ctx - lp.loc[start]).to_numpy(),
        })
    return pd.DataFrame(rows).set_index("start")
