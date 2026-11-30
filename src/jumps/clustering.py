"""Clustering of events in time: declustering, the aftershock curve and Hawkes processes.

A Hawkes process is a point process whose rate rises after each of its own
events::

    lambda(t) = mu(t) + sum over past events t_i of  phi(t - t_i)

``mu`` is the baseline, the rate of events that come from outside, and ``phi``
is the kernel. Its integral ``n`` is the branching ratio: the average number of
events that one event triggers directly, and the share of all events that were
triggered by another one. Here the kernel is a sum of exponentials,
``phi(t) = sum_m n_m * beta_m * exp(-beta_m * t)``, so that ``n = sum_m n_m``,
and the likelihood is computed exactly in one pass over the events.

Times are plain numbers in days throughout.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.optimize import minimize


def decluster(flags: pd.Series, gap_minutes: int = 30) -> pd.DatetimeIndex:
    """Times of the first detection of each cluster: detections less than ``gap_minutes`` apart are one event."""
    times = flags.index[flags.to_numpy(dtype=bool)]
    gaps = np.diff(times.values).astype("timedelta64[m]").astype(int)
    return times[np.r_[True, gaps > gap_minutes]]


def in_days(times: pd.DatetimeIndex, origin: pd.Timestamp) -> np.ndarray:
    """Event times as days since ``origin``, sorted."""
    return np.sort(np.asarray((times - origin) / pd.Timedelta(days=1), dtype=float))


def aftershock_curve(t: np.ndarray, span: float, edges: np.ndarray) -> np.ndarray:
    """Rate of events at each lag after an event, over the unconditional rate.

    ``t`` are sorted event times in days over a sample of ``span`` days, and
    ``edges`` the bounds of the lag bins in days. One means that an event tells
    nothing about what follows at that lag. The time each event is actually
    followed for is counted, so the end of the sample does not bias the ratio.
    """
    rate = len(t) / span
    out = np.empty(len(edges) - 1)
    for i, (a, b) in enumerate(zip(edges[:-1], edges[1:])):
        pairs = (np.searchsorted(t, t + b, side="left") - np.searchsorted(t, t + a, side="left")).sum()
        out[i] = pairs / (np.clip(span - t - a, 0.0, b - a).sum() * rate)
    return out


def shuffle_weeks(t: np.ndarray, span: float, within_weeks: int | None = None, seed: int = 0) -> np.ndarray:
    """Placebo event times: each event keeps its time of the week and moves to another week.

    The week is drawn from the whole sample, or from ``within_weeks`` weeks on
    either side of its own, which also keeps the slow drift of the event rate.
    """
    rng = np.random.default_rng(seed)
    week, inside = np.floor(t / 7.0), t % 7.0
    weeks = int(span // 7)
    if within_weeks is None:
        new = rng.integers(0, weeks, len(t))
    else:
        new = np.clip(week + rng.integers(-within_weeks, within_weeks + 1, len(t)), 0, weeks - 1)
    return np.sort(new * 7.0 + inside)


# --------------------------------------------------------------------------
# Hawkes processes
# --------------------------------------------------------------------------

def _excitation(t: np.ndarray, betas: np.ndarray) -> np.ndarray:
    """``sum over earlier events of beta * exp(-beta * (t_i - t_j))`` for each event and each ``beta``."""
    out = np.zeros((len(t), len(betas)))
    gaps = np.diff(t)
    carry = np.zeros(len(betas))
    for i in range(1, len(t)):
        carry = np.exp(-betas * gaps[i - 1]) * (1.0 + carry)
        out[i] = carry
    return out * betas


def hawkes_loglik(t: np.ndarray, span: float, baseline: np.ndarray, baseline_integral: float,
                  weights: np.ndarray, betas: np.ndarray) -> float:
    """Log-likelihood of a Hawkes process with a sum-of-exponentials kernel.

    ``baseline`` is ``mu`` at each event and ``baseline_integral`` its integral
    over the sample. ``weights`` are the ``n_m`` and ``betas`` the decay rates.
    """
    rate = baseline + _excitation(t, betas) @ weights
    compensator = baseline_integral + np.sum(weights * (1.0 - np.exp(-np.outer(span - t, betas))).sum(axis=0))
    return float(np.sum(np.log(rate)) - compensator)


def fit_hawkes(t: np.ndarray, span: float, shape: np.ndarray | None = None, shape_integral: np.ndarray | None = None,
               betas: np.ndarray | None = None) -> dict:
    """Maximum likelihood fit of a Hawkes process.

    The baseline is ``mu(t) = sum_k theta_k * shape_k(t)``. ``shape`` holds the
    value of each ``shape_k`` at each event (events x k) and ``shape_integral``
    its integral over the sample; left out, the baseline is one constant. With
    ``betas`` given, the kernel is a sum of exponentials at those fixed decay
    rates and their weights are fitted. Without, it is one exponential whose
    decay rate is fitted too.

    Returns the branching ratio ``n``, the ``weights`` and ``betas`` of the
    kernel, the baseline levels ``theta``, the share of events the baseline
    accounts for, and the log-likelihood.
    """
    if shape is None:
        shape, shape_integral = np.ones((len(t), 1)), np.array([span])
    k = shape.shape[1]
    free_beta = betas is None
    m = 1 if free_beta else len(betas)
    start_rate = 0.5 * len(t) / shape_integral.sum()

    def unpack(x):
        theta = np.exp(x[:k])
        weights = np.exp(x[k:k + m])
        return theta, weights, (np.exp(x[k + m:]) if free_beta else np.asarray(betas, dtype=float))

    def objective(x):
        theta, weights, b = unpack(x)
        if weights.sum() >= 0.999:
            return 1e12
        return -hawkes_loglik(t, span, shape @ theta, float(shape_integral @ theta), weights, b)

    x0 = np.r_[np.full(k, np.log(start_rate)), np.full(m, np.log(0.3 / m)), [np.log(2.0)] if free_beta else []]
    best = minimize(objective, x0, method="L-BFGS-B")
    theta, weights, b = unpack(best.x)
    return {"n": float(weights.sum()), "weights": weights, "betas": b, "theta": theta,
            "baseline_share": float(shape_integral @ theta) / len(t), "loglik": -float(best.fun),
            "half_life_hours": float(24 * np.log(2) / b[0]) if free_beta else np.nan}


def simulate_hawkes(mu: float, n: float, beta: float, span: float, seed: int = 0) -> np.ndarray:
    """A Hawkes process with a constant baseline and one exponential kernel, by its branching structure."""
    rng = np.random.default_rng(seed)
    generation = rng.uniform(0.0, span, rng.poisson(mu * span))
    events = [generation]
    while len(generation):
        children = np.repeat(generation, rng.poisson(n, len(generation)))
        generation = children + rng.exponential(1.0 / beta, len(children))
        generation = generation[generation < span]
        events.append(generation)
    return np.sort(np.concatenate(events))


def piecewise_baseline(t: np.ndarray, span: float, origin: pd.Timestamp, by_year: bool = False,
                       weekly: np.ndarray | None = None, tz: str = "America/New_York") -> tuple[np.ndarray, np.ndarray]:
    """Baseline shapes for :func:`fit_hawkes`: one level per calendar year, a weekly profile, or both.

    ``weekly`` is a profile over the 168 hours of the week on the clock of
    ``tz`` (Monday 00:00 first), of mean one: the baseline is multiplied by it.
    Returns the value of each shape at each event and the integral of each.
    """
    hours = pd.date_range(origin, origin + pd.Timedelta(days=span), freq="h")[:-1]
    local = hours.tz_convert(tz)
    profile = np.ones(len(hours)) if weekly is None else np.asarray(weekly)[local.dayofweek * 24 + local.hour]
    group = (hours.year - hours.year.min()) if by_year else np.zeros(len(hours), dtype=int)
    k = int(group.max()) + 1
    integral = np.array([profile[group == g].sum() / 24.0 for g in range(k)])          # in days
    at = np.clip((t * 24).astype(int), 0, len(hours) - 1)                               # hour of each event
    shape = np.zeros((len(t), k))
    shape[np.arange(len(t)), group[at]] = profile[at]
    return shape, integral


def weekly_profile(times: pd.DatetimeIndex, tz: str = "America/New_York") -> np.ndarray:
    """Relative frequency of events over the 168 hours of the week, of mean one."""
    local = times.tz_convert(tz)
    counts = np.bincount(local.dayofweek * 24 + local.hour, minlength=168).astype(float)
    return counts / counts.mean()
