"""Known answers for the event tools: declustering, the aftershock curve and the Hawkes fit."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from jumps import clustering as cl  # noqa: E402


def test_decluster_merges_what_is_close():
    index = pd.date_range("2024-01-01", periods=100, freq="5min", tz="UTC")
    flags = pd.Series(False, index=index)
    flags.iloc[[10, 11, 14, 40, 47, 90]] = True                  # 10, 11 and 14 are one event; 40 and 47 are 35 minutes apart
    events = cl.decluster(flags, gap_minutes=30)
    assert list(events) == [index[10], index[40], index[47], index[90]]


def test_aftershock_curve_is_flat_for_a_poisson_process():
    rng = np.random.default_rng(0)
    t = np.sort(rng.uniform(0, 2000.0, 6000))
    curve = cl.aftershock_curve(t, 2000.0, np.array([0.02, 0.1, 0.5, 2.0, 10.0]))
    assert np.all(np.abs(curve - 1.0) < 0.08)


def test_fit_recovers_a_known_branching_ratio():
    t = cl.simulate_hawkes(mu=1.0, n=0.5, beta=4.0, span=1500.0, seed=1)
    fit = cl.fit_hawkes(t, 1500.0)
    assert abs(fit["n"] - 0.5) < 0.06 and abs(fit["half_life_hours"] - 24 * np.log(2) / 4.0) < 1.5
    assert abs(len(t) / 1500.0 - 1.0 / (1 - 0.5)) < 0.25             # the rate of a stationary process: mu / (1 - n)


def test_a_drifting_baseline_reads_as_self_excitation():
    rng = np.random.default_rng(2)
    slow, busy = np.sort(rng.uniform(0, 500.0, 250)), np.sort(rng.uniform(500.0, 1000.0, 1500))     # two Poisson regimes, nothing triggered
    t = np.r_[slow, busy]
    constant = cl.fit_hawkes(t, 1000.0, betas=np.array([4.0, 1 / 9]))
    shape = np.c_[t < 500.0, t >= 500.0].astype(float)
    stepped = cl.fit_hawkes(t, 1000.0, shape, np.array([500.0, 500.0]), betas=np.array([4.0, 1 / 9]))
    assert constant["n"] > 0.2 > stepped["n"]
