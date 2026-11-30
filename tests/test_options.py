"""Known answers for the option formulas and the smile helpers."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from jumps import options as op  # noqa: E402


def smile(volatilities, tau):
    """One day of :func:`jumps.options.inception_smiles` output with a given smile on the grid."""
    row = {"tau": tau, "atm": volatilities[len(op.SMILE_GRID) // 2]}
    row.update({f"iv {d:+.2f}": v for d, v in zip(op.SMILE_GRID, volatilities)})
    return pd.DataFrame([row])


def test_implied_volatility_inverts_black():
    k = np.array([-0.08, -0.02, 0.0, 0.03, 0.10])
    tau, sigma = 7 / 365, np.array([0.9, 0.6, 0.5, 0.55, 0.8])
    for call in (True, False):
        price = op.black(k, sigma * np.sqrt(tau), np.full(len(k), call))
        assert np.allclose(op.implied_volatility(price, k, np.full(len(k), tau), np.full(len(k), call)), sigma, atol=1e-6)


def test_put_call_parity_in_forward_units():
    k, v = np.linspace(-0.2, 0.2, 9), 0.07
    call, put = op.black(k, v, np.full(9, True)), op.black(k, v, np.full(9, False))
    assert np.allclose(call - put, 1.0 - np.exp(k))


def test_strip_of_a_flat_smile_is_its_variance():
    for tau in (1 / 365, 7 / 365):
        flat = smile(np.full(len(op.SMILE_GRID), 0.5), tau)
        assert abs(op.variance_swap_rate(flat).iloc[0] - 0.25) < 1e-3
    curved = smile(0.5 * (1 + 0.07 * op.SMILE_GRID ** 2), 1 / 365)
    assert op.variance_swap_rate(curved).iloc[0] > 0.25 * 1.15           # wings make variance dearer than the money


def test_delta_lookup_on_a_flat_smile():
    tau, sigma = 1 / 365, 0.5
    v = sigma * np.sqrt(tau)
    for target, quantile in ((0.25, 0.674490), (0.10, 1.281552)):
        d_call, s_call = op.at_delta(smile(np.full(len(op.SMILE_GRID), sigma), tau), target, call=True)
        d_put, s_put = op.at_delta(smile(np.full(len(op.SMILE_GRID), sigma), tau), target, call=False)
        assert abs(d_call[0] - (quantile + v / 2)) < 0.03 and abs(d_put[0] - (-quantile + v / 2)) < 0.03
        assert s_call[0] == sigma and s_put[0] == sigma
