"""Deribit option trades from the public trade history. No API key or account is needed.

Every option trade on Deribit is published with the implied volatility of its
price, the mark price and the index price at that moment. That is enough to
rebuild a smile at any time of any day without quotes, and it is the only
option data this repo uses.

Prices are in units of the underlying, as Deribit quotes them: a price of 0.01
on a BTC option is one hundredth of a bitcoin.

Example
-------
>>> from jumps.options import load_option_trades
>>> trades = load_option_trades("BTC", "2025-10-09", "2025-10-11")
>>> trades[["instrument", "price", "iv", "index_price"]].head()
"""

from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import ndtr

from .data import DEFAULT_CACHE

HISTORY_URL = "https://history.deribit.com/api/v2/public"
EXPIRY_HOUR = 8                      # Deribit options expire at 08:00 UTC
PAGE = 10_000                        # the largest page the endpoint serves
MONTHS = {m: i + 1 for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split())}
_NAME = re.compile(r"^([A-Z_]+)-(\d{1,2})([A-Z]{3})(\d{2})-(\d+)-([CP])$")


def parse_instrument(name: str) -> tuple[str, pd.Timestamp, float, bool]:
    """Split a name such as ``BTC-10OCT25-123000-C`` into currency, expiry, strike and call flag."""
    m = _NAME.match(name)
    if m is None:
        raise ValueError(f"not a Deribit option name: {name!r}")
    currency, day, month, year, strike, kind = m.groups()
    expiry = pd.Timestamp(2000 + int(year), MONTHS[month], int(day), EXPIRY_HOUR, tz="UTC")
    return currency, expiry, float(strike), kind == "C"


def _get(url: str, timeout: int = 120, tries: int = 6) -> dict:
    """One call to the public API, retried with a pause when the server asks to slow down."""
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=timeout) as resp:
                return json.loads(resp.read())["result"]
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504) or attempt == tries - 1:
                raise
        except (urllib.error.URLError, TimeoutError):
            if attempt == tries - 1:
                raise
        time.sleep(2.0 * (attempt + 1))
    raise RuntimeError("unreachable")


def download_option_trades_day(currency: str, day: str, cache_dir: Path | str = DEFAULT_CACHE) -> pd.DataFrame:
    """Every option trade of one UTC day, e.g. ``("BTC", "2025-10-10")``.

    Columns: ``time`` (UTC), ``instrument``, ``expiry``, ``strike``, ``call``,
    ``price`` and ``mark_price`` (in units of the underlying), ``iv`` (annualised,
    as a fraction), ``index_price``, ``amount`` (contracts, in units of the
    underlying), ``buy`` (True when the taker bought) and ``block`` (True for a
    trade negotiated off the order book). Cached as one parquet file per day.
    """
    cache_dir = Path(cache_dir) / "deribit" / f"{currency}-option-trades"
    cache_dir.mkdir(parents=True, exist_ok=True)
    cached = cache_dir / f"{currency}-option-trades-{day}.parquet"
    if cached.exists():
        return pd.read_parquet(cached)

    start = int(pd.Timestamp(day, tz="UTC").timestamp() * 1000)
    end = start + 86_400_000 - 1
    rows: dict[str, dict] = {}
    cursor = start
    while True:
        url = (f"{HISTORY_URL}/get_last_trades_by_currency_and_time?currency={currency}&kind=option"
               f"&start_timestamp={cursor}&end_timestamp={end}&count={PAGE}&sorting=asc&include_old=true")
        result = _get(url)
        trades = result["trades"]
        for t in trades:
            rows[t["trade_id"]] = t
        if not result.get("has_more") or not trades:
            break
        last = trades[-1]["timestamp"]
        cursor = last if last > cursor else cursor + 1       # a page boundary can cut through one millisecond

    if rows:
        raw = pd.DataFrame(list(rows.values())).sort_values(["timestamp", "trade_seq"], kind="stable")
        parsed = {name: parse_instrument(name) for name in raw["instrument_name"].unique()}
        df = pd.DataFrame({
            "time": pd.to_datetime(raw["timestamp"].to_numpy(), unit="ms", utc=True),
            "instrument": raw["instrument_name"].to_numpy(),
            "expiry": pd.DatetimeIndex([parsed[n][1] for n in raw["instrument_name"]]),
            "strike": np.array([parsed[n][2] for n in raw["instrument_name"]]),
            "call": np.array([parsed[n][3] for n in raw["instrument_name"]]),
            "price": raw["price"].astype("float64").to_numpy(),
            "mark_price": raw["mark_price"].astype("float64").to_numpy(),
            "iv": raw["iv"].astype("float64").to_numpy() / 100.0,
            "index_price": raw["index_price"].astype("float64").to_numpy(),
            "amount": raw["amount"].astype("float64").to_numpy(),
            "buy": raw["direction"].eq("buy").to_numpy(),
            "block": (raw["block_trade_id"].notna().to_numpy() if "block_trade_id" in raw else np.zeros(len(raw), bool)),
        })
    else:
        df = pd.DataFrame({
            "time": pd.DatetimeIndex([], tz="UTC"), "instrument": pd.Series([], dtype="object"),
            "expiry": pd.DatetimeIndex([], tz="UTC"), "strike": pd.Series([], dtype="float64"),
            "call": pd.Series([], dtype="bool"), "price": pd.Series([], dtype="float64"),
            "mark_price": pd.Series([], dtype="float64"), "iv": pd.Series([], dtype="float64"),
            "index_price": pd.Series([], dtype="float64"), "amount": pd.Series([], dtype="float64"),
            "buy": pd.Series([], dtype="bool"), "block": pd.Series([], dtype="bool"),
        })
    df.to_parquet(cached, index=False)
    return df


def load_option_trades(currency: str, start: str, end: str, cache_dir: Path | str = DEFAULT_CACHE,
                       workers: int = 4, columns: list[str] | None = None) -> pd.DataFrame:
    """Option trades for every UTC day from ``start`` to ``end`` inclusive, in time order.

    Missing days are downloaded first, a few at a time. ``columns`` keeps only
    some of the columns, which matters for memory over several years.
    """
    days = [d.strftime("%Y-%m-%d") for d in pd.date_range(start, end, freq="D")]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(lambda d: download_option_trades_day(currency, d, cache_dir) is None, days))
    folder = Path(cache_dir) / "deribit" / f"{currency}-option-trades"
    frames = [pd.read_parquet(folder / f"{currency}-option-trades-{d}.parquet", columns=columns) for d in days]
    return pd.concat(frames, ignore_index=True)


# --------------------------------------------------------------------------
# Instruments and settlement
# --------------------------------------------------------------------------

def load_instruments(currency: str = "BTC", cache_dir: Path | str = DEFAULT_CACHE) -> pd.DataFrame:
    """Every option Deribit has listed, expired ones included, with its tick size.

    Indexed by instrument name. ``tick`` is the smallest price step, in units of
    the underlying. Some instruments use a coarser step, ``step_tick``, for
    prices at or above ``step_above``; both are NaN when there is only one step.
    """
    cached = Path(cache_dir) / "deribit" / f"{currency}-option-instruments.parquet"
    if cached.exists():
        return pd.read_parquet(cached)
    cached.parent.mkdir(parents=True, exist_ok=True)
    rows = _get(f"{HISTORY_URL}/get_instruments?currency={currency}&kind=option&expired=true", timeout=300)
    df = pd.DataFrame({
        "expiry": pd.to_datetime([r["expiration_timestamp"] for r in rows], unit="ms", utc=True),
        "strike": [float(r["strike"]) for r in rows],
        "call": [r["option_type"] == "call" for r in rows],
        "tick": [float(r["tick_size"]) for r in rows],
        "step_above": [r["tick_size_steps"][0]["above_price"] if r["tick_size_steps"] else np.nan for r in rows],
        "step_tick": [r["tick_size_steps"][0]["tick_size"] if r["tick_size_steps"] else np.nan for r in rows],
    }, index=pd.Index([r["instrument_name"] for r in rows], name="instrument"))
    df = df[~df.index.duplicated()].sort_values(["expiry", "strike"])
    df.to_parquet(cached)
    return df


def price_in_ticks(trades: pd.DataFrame, instruments: pd.DataFrame) -> np.ndarray:
    """The price of each trade as a number of the smallest ticks of its instrument."""
    tick = instruments["tick"].reindex(trades["instrument"]).to_numpy()
    return trades["price"].to_numpy() / tick


def load_delivery_prices(index_name: str = "btc_usd", cache_dir: Path | str = DEFAULT_CACHE,
                         refresh: bool = False) -> pd.Series:
    """Deribit's delivery price for each day: what contracts expiring that day at 08:00 UTC settle on.

    It is the average of the index over the half hour before expiry, published
    by the exchange. Indexed by the expiry time.
    """
    cached = Path(cache_dir) / "deribit" / f"{index_name}-delivery-prices.parquet"
    if cached.exists() and not refresh:
        return pd.read_parquet(cached)["delivery_price"]
    cached.parent.mkdir(parents=True, exist_ok=True)
    rows, offset = [], 0
    while True:
        result = _get(f"https://www.deribit.com/api/v2/public/get_delivery_prices?index_name={index_name}"
                      f"&offset={offset}&count=1000")
        rows += result["data"]
        offset += len(result["data"])
        if not result["data"] or offset >= result["records_total"]:
            break
    s = pd.Series({pd.Timestamp(r["date"], tz="UTC") + pd.Timedelta(hours=EXPIRY_HOUR): float(r["delivery_price"])
                   for r in rows}, name="delivery_price").sort_index()
    s.to_frame().to_parquet(cached)
    return s


# --------------------------------------------------------------------------
# Black prices in units of the forward, and what the trades say about the forward
# --------------------------------------------------------------------------

def black(k: np.ndarray, v: np.ndarray, call: np.ndarray) -> np.ndarray:
    """Option price in units of the forward. ``k = log(K / F)``, ``v = sigma * sqrt(T)``.

    This is how Deribit quotes: a price of 0.01 is one hundredth of the
    underlying. Rates are zero.
    """
    k, v, call = np.broadcast_arrays(np.asarray(k, float), np.asarray(v, float), np.asarray(call, bool))
    d1 = -k / v + 0.5 * v
    c = ndtr(d1) - np.exp(k) * ndtr(d1 - v)
    return np.where(call, c, c - 1.0 + np.exp(k))


def black_delta(k: np.ndarray, v: np.ndarray, call: np.ndarray) -> np.ndarray:
    """Delta with respect to the forward, of a price in currency units: ``N(d1)`` for a call."""
    d1 = -np.asarray(k, float) / v + 0.5 * v
    return np.where(call, ndtr(d1), ndtr(d1) - 1.0)


def implied_forward(price: np.ndarray, iv: np.ndarray, strike: np.ndarray, tau: np.ndarray, call: np.ndarray,
                    guess: np.ndarray, rounds: int = 30) -> np.ndarray:
    """The forward at which Black's formula gives ``price`` for the volatility the exchange reports.

    Each trade is published with its price and its implied volatility but not
    with the forward behind them. One equation, one unknown: solved by Newton's
    method on ``x = log(F / K)``, starting from ``guess``. NaN where the option
    has too little sensitivity to the forward to say anything.
    """
    v = np.asarray(iv, float) * np.sqrt(np.asarray(tau, float))
    x = np.log(np.asarray(guess, float) / np.asarray(strike, float))
    target = np.asarray(price, float)
    for _ in range(rounds):
        k = -x
        d1 = x / v + 0.5 * v
        c = ndtr(d1) - np.exp(k) * ndtr(d1 - v)
        value = np.where(call, c, c - 1.0 + np.exp(k))
        slope = np.exp(k) * np.where(call, ndtr(d1 - v), ndtr(d1 - v) - 1.0)       # d(price in units of F) / dx
        step = np.where(np.abs(slope) > 1e-4, (value - target) / slope, np.nan)
        x = x - np.clip(step, -0.2, 0.2)
    return np.asarray(strike, float) * np.exp(x)


def implied_volatility(price: np.ndarray, k: np.ndarray, tau: np.ndarray, call: np.ndarray,
                       rounds: int = 60) -> np.ndarray:
    """Black implied volatility of a price in units of the forward, by bisection. NaN outside the no-arbitrage bounds."""
    price, k, tau, call = (np.asarray(a) for a in np.broadcast_arrays(price, k, tau, call))
    lo, hi = np.full(price.shape, 1e-4), np.full(price.shape, 20.0)
    root = np.sqrt(tau.astype(float))
    for _ in range(rounds):
        mid = 0.5 * (lo + hi)
        high = black(k, mid * root, call) > price
        hi, lo = np.where(high, mid, hi), np.where(high, lo, mid)
    out = 0.5 * (lo + hi)
    intrinsic = np.where(call, np.maximum(1.0 - np.exp(k), 0.0), np.maximum(np.exp(k) - 1.0, 0.0))
    return np.where((price > intrinsic) & (out < 19.9) & (out > 2e-4), out, np.nan)


def with_forwards(trades: pd.DataFrame, near: tuple[float, float] = (0.25, 0.75)) -> pd.DataFrame:
    """Add to a set of trades the forward of each expiry and what follows from it.

    For every expiry the ratio of forward to index is the median, over trades
    with an absolute delta inside ``near``, of the forward each trade implies.
    New columns: ``tau`` (years, 365-day basis), ``forward``, ``k = log(K / F)``,
    ``d`` (``k`` in standard deviations to expiry, at the trade's own
    volatility), ``delta``, and ``mark_iv``: the implied volatility of the
    exchange's mark price for that option at the time of the trade, which is
    free of the bounce between bid and ask.
    """
    t = trades.copy()
    t["tau"] = (t["expiry"] - t["time"]).dt.total_seconds().to_numpy() / (365.0 * 86400.0)
    t = t[(t["tau"] > 0) & (t["iv"] > 0) & (t["price"] > 0)]
    v = t["iv"].to_numpy() * np.sqrt(t["tau"].to_numpy())
    rough_delta = black_delta(np.log(t["strike"].to_numpy() / t["index_price"].to_numpy()), v, t["call"].to_numpy())
    f = implied_forward(t["price"].to_numpy(), t["iv"].to_numpy(), t["strike"].to_numpy(), t["tau"].to_numpy(),
                        t["call"].to_numpy(), t["index_price"].to_numpy())
    ratio = pd.Series(f / t["index_price"].to_numpy(), index=t.index)
    usable = np.isfinite(ratio.to_numpy()) & (np.abs(rough_delta) > near[0]) & (np.abs(rough_delta) < near[1])
    basis = ratio[usable].groupby(t.loc[usable, "expiry"]).median()
    t["forward"] = t["index_price"] * t["expiry"].map(basis).fillna(1.0).to_numpy()
    t["k"] = np.log(t["strike"] / t["forward"])
    t["d"] = t["k"] / v
    t["delta"] = black_delta(t["k"].to_numpy(), v, t["call"].to_numpy())
    t["mark_iv"] = implied_volatility(t["mark_price"].to_numpy(), t["k"].to_numpy(), t["tau"].to_numpy(), t["call"].to_numpy())
    return t


def smile_snapshot(trades: pd.DataFrame, width: float = 1.0, min_trades: int = 15, min_strikes: int = 4,
                   column: str = "iv") -> pd.DataFrame:
    """At-the-money volatility, skew and curvature of each expiry, from the trades of one window.

    ``trades`` must carry the columns added by :func:`with_forwards`. For each
    expiry the implied volatilities of out-of-the-money trades within ``width``
    standard deviations of the forward are fitted by a quadratic in
    log-moneyness, ``iv = atm + skew * k + 0.5 * curvature * k^2``, by least
    squares with weights that fall to zero at the edge of the window and a
    second pass that discards the trades furthest from the first fit. One row
    per expiry: ``tau`` (median over the window), ``atm``, ``skew``,
    ``curvature``, their standard errors, and the trades and strikes used.
    ``column`` chooses the volatility that is fitted: ``"iv"``, that of the
    trade price, or ``"mark_iv"``, that of the exchange's mark.
    """
    rows = {}
    otm = trades[(trades["call"] & (trades["k"] >= 0)) | (~trades["call"] & (trades["k"] <= 0))]
    for expiry, g in otm.groupby("expiry"):
        g = g[np.abs(g["d"]) <= width]
        if len(g) < min_trades or g["strike"].nunique() < min_strikes:
            continue
        g = g[np.isfinite(g[column])]
        if len(g) < min_trades or g["strike"].nunique() < min_strikes:
            continue
        k, y = g["k"].to_numpy(), g[column].to_numpy()
        w = (1.0 - (np.abs(g["d"].to_numpy()) / width) ** 3) ** 3                 # tricube
        X = np.column_stack([np.ones_like(k), k, 0.5 * k**2])
        keep = np.ones(len(k), bool)
        for _ in range(2):
            sw = np.sqrt(w * keep)
            beta, *_ = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None)
            resid = y - X @ beta
            scale = 1.4826 * np.median(np.abs(resid[keep]))
            keep = np.abs(resid) <= 3.0 * max(scale, 1e-6)
        sw = np.sqrt(w * keep)
        A = X * sw[:, None]
        dof = max(int(keep.sum()) - 3, 1)
        cov = np.linalg.pinv(A.T @ A) * float(np.sum((sw * resid) ** 2) / dof)
        rows[expiry] = {"time": g["time"].iloc[len(g) // 2], "tau": float(np.median(g["tau"])),
                        "atm": beta[0], "skew": beta[1], "curvature": beta[2],
                        "atm_se": np.sqrt(cov[0, 0]), "skew_se": np.sqrt(cov[1, 1]), "curvature_se": np.sqrt(cov[2, 2]),
                        "trades": int(keep.sum()), "strikes": int(g.loc[keep, "strike"].nunique())}
    out = pd.DataFrame.from_dict(rows, orient="index").rename_axis("expiry")
    if len(out):
        numbers = [c for c in out.columns if c != "time"]
        out[numbers] = out[numbers].astype(float)
    return out if len(out) else pd.DataFrame(columns=["time", "tau", "atm", "skew", "curvature", "atm_se", "skew_se",
                                                      "curvature_se", "trades", "strikes"]).rename_axis("expiry")


def daily_smiles(currency: str, start: str, end: str, cache_dir: Path | str = DEFAULT_CACHE,
                 short_hours: tuple[int, int] = (8, 12), long_hours: tuple[int, int] = (8, 20),
                 split_days: float = 10.0, width: float = 1.0, column: str = "iv") -> pd.DataFrame:
    """One smile per expiry and per day: at-the-money volatility, skew and curvature.

    Expiries less than ``split_days`` away are fitted on the trades of
    ``short_hours`` (UTC), where there are plenty and where a few hours matter
    to an option with a day to live. Longer expiries, which trade less, use
    ``long_hours``. Trades negotiated off the order book are left out. Each
    trade is measured against the forward of its own expiry at its own time.
    Indexed by day and expiry; cached under ``data/deribit``.
    """
    name = (f"{currency}-smiles-{start}-{end}-{short_hours[0]}-{short_hours[1]}-{long_hours[0]}-{long_hours[1]}"
            f"-{split_days:g}-{width:g}-{column}.parquet")
    cached = Path(cache_dir) / "deribit" / name
    if cached.exists():
        return pd.read_parquet(cached)
    frames = {}
    for day in pd.date_range(start, end, freq="D"):
        t = download_option_trades_day(currency, day.strftime("%Y-%m-%d"), cache_dir)
        t = with_forwards(t[~t["block"]])
        hour, life = t["time"].dt.hour, 365.0 * t["tau"]
        short = t[(hour >= short_hours[0]) & (hour < short_hours[1]) & (life < split_days)]
        long_ = t[(hour >= long_hours[0]) & (hour < long_hours[1]) & (life >= split_days)]
        fit = pd.concat([smile_snapshot(short, width, column=column), smile_snapshot(long_, width, column=column)])
        if len(fit):
            frames[day.tz_localize("UTC")] = fit
    out = pd.concat(frames, names=["day", "expiry"])
    out = out.astype({c: float for c in out.columns if c != "time"})
    out.to_parquet(cached)
    return out


# --------------------------------------------------------------------------
# The smile at the moment an option is sold
# --------------------------------------------------------------------------

def strike_table(trades: pd.DataFrame, instruments: pd.DataFrame | None = None) -> pd.DataFrame:
    """One row per strike from the out-of-the-money trades of one expiry and one window.

    ``trades`` must come from :func:`with_forwards`. Columns: ``k`` (median
    log-moneyness of the trades), ``iv`` (median volatility of the trade
    prices), ``mark_iv`` (of the exchange's mark), ``bid`` and ``ask`` (median
    volatility of the trades in which the aggressor sold, and bought),
    ``trades`` and, when ``instruments`` is given, ``ticks``: the median price
    in ticks.
    """
    t = trades[(trades["call"] & (trades["k"] > 0)) | (~trades["call"] & (trades["k"] <= 0))]
    if instruments is not None:
        t = t.assign(ticks=price_in_ticks(t, instruments))
    g = t.groupby("strike")
    out = pd.DataFrame({"k": g["k"].median(), "iv": g["iv"].median(), "mark_iv": g["mark_iv"].median(),
                        "bid": t[~t["buy"]].groupby("strike")["iv"].median(),
                        "ask": t[t["buy"]].groupby("strike")["iv"].median(), "trades": g.size()})
    if instruments is not None:
        out["ticks"] = g["ticks"].median()
    return out.sort_values("k")


def _along(x: np.ndarray, y: np.ndarray, at: np.ndarray, max_gap: float) -> np.ndarray:
    """Straight lines between the points that exist; NaN outside them and across gaps wider than ``max_gap``."""
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    if len(x) < 2:
        return np.full(len(at), np.nan)
    out = np.interp(at, x, y, left=np.nan, right=np.nan)
    right = np.clip(np.searchsorted(x, at), 1, len(x) - 1)
    return np.where(x[right] - x[right - 1] > max_gap, np.nan, out)


SMILE_GRID = np.round(np.arange(-3.0, 3.01, 0.25), 2)


def inception_smiles(currency: str, start: str, end: str, days: int = 1, weekday: int | None = None,
                     hours: tuple[int, int] = (8, 9), grid: np.ndarray = SMILE_GRID, max_gap: float = 1.25,
                     cache_dir: Path | str = DEFAULT_CACHE) -> pd.DataFrame:
    """The smile of the option that expires ``days`` days later, read from the trades of one window of each day.

    Nothing is fitted. For each strike the volatility is the median over its
    out-of-the-money trades in the window, and the smile is those points joined
    by straight lines. It is read on ``grid``: distances from the forward in
    standard deviations to expiry, at the at-the-money volatility of that day,
    ``d = log(K / F) / (atm * sqrt(tau))``. A point is missing where no strike
    traded beyond it, or where the two strikes around it are more than
    ``max_gap`` standard deviations apart.

    One row per day (each day, or each ``weekday`` when given). ``time`` is the
    end of the window, when the option can be sold with no look-ahead;
    ``forward`` and ``tau`` are measured there. ``atm`` is the at-the-money
    volatility and ``sells`` the share of the trades in which the aggressor
    sold. Then four volatilities at each grid point ``d``:
    ``iv d``, ``mark d``, ``bid d`` and ``ask d``, as in :func:`strike_table`,
    and ``ticks d``, the price in ticks.
    """
    cached = (Path(cache_dir) / "deribit" /
              f"{currency}-inception-{start}-{end}-{days}-{weekday}-{hours[0]}-{hours[1]}-{len(grid)}-{max_gap:g}.parquet")
    if cached.exists():
        return pd.read_parquet(cached)
    instruments = load_instruments(currency, cache_dir)
    rows = {}
    for day in pd.date_range(start, end, freq="D", tz="UTC"):
        if weekday is not None and day.dayofweek != weekday:
            continue
        t = download_option_trades_day(currency, f"{day:%Y-%m-%d}", cache_dir)
        opens, closes = day + pd.Timedelta(hours=hours[0]), day + pd.Timedelta(hours=hours[1])
        t = t[(t["time"] >= opens) & (t["time"] < closes) & ~t["block"]]
        expiry = day + pd.Timedelta(days=days, hours=8)
        mine = t[t["expiry"] == expiry]
        if len(mine) < 10:
            continue
        mine = with_forwards(mine)
        table = strike_table(mine, instruments)
        tau = (expiry - closes) / pd.Timedelta(days=365)
        k = table["k"].to_numpy()
        atm = _along(k, table["iv"].to_numpy(), np.zeros(1), np.inf)[0]
        if not np.isfinite(atm):
            continue
        d = k / (atm * np.sqrt(tau))
        row = {"time": closes, "expiry": expiry, "tau": tau, "atm": atm, "trades": float(len(mine)), "strikes": float(len(table)),
               "sells": float((~mine["buy"]).mean()),
               "forward": float(t["index_price"].iloc[-1] * (mine["forward"] / mine["index_price"]).median())}
        for name, column in (("iv", "iv"), ("mark", "mark_iv"), ("bid", "bid"), ("ask", "ask"), ("ticks", "ticks")):
            values = _along(d, table[column].to_numpy(), grid, max_gap)
            row.update({f"{name} {g:+.2f}": v for g, v in zip(grid, values)})
        rows[day] = row
    out = pd.DataFrame(rows).T
    out = out.astype({c: float for c in out.columns if c not in ("time", "expiry")})
    out["time"], out["expiry"] = pd.to_datetime(out["time"], utc=True), pd.to_datetime(out["expiry"], utc=True)
    out.index.name = "day"
    out.to_parquet(cached)
    return out


def smile_columns(table: pd.DataFrame, name: str, grid: np.ndarray = SMILE_GRID) -> pd.DataFrame:
    """The ``name`` columns of :func:`inception_smiles` as a (day x d) table."""
    out = table[[f"{name} {g:+.2f}" for g in grid]]
    out.columns = pd.Index(grid, name="d")
    return out


def seller_windows(smiles: pd.DataFrame, close: pd.Series, delivery: pd.Series, days: int = 1,
                   weekday: int | None = None) -> tuple[pd.DataFrame, np.ndarray, np.ndarray]:
    """What the seller of each option of :func:`inception_smiles` lived through.

    Returns the smiles that have a complete path, the 1-minute price path from
    the moment of the sale to the expiry, and the price the option settles on.
    The path is the hedging market's (``close``, Binance) rescaled to start at
    the option's forward, so that strikes and deltas are on the option's scale;
    the settlement is the exchange's own delivery price.
    """
    from .hedging import windows
    starts, paths = windows(close, days, start_hour=8, weekday=weekday, first=f"{smiles.index[0]:%Y-%m-%d}")
    common = smiles.index.intersection(starts.normalize())
    smiles, paths = smiles.loc[common], paths[np.isin(starts.normalize(), common)]
    skip = int((smiles["time"].iloc[0] - smiles.index[0]) / pd.Timedelta(minutes=1)) - 8 * 60
    paths = paths[:, skip:]
    settle = delivery.reindex(smiles["expiry"]).to_numpy()
    keep = np.isfinite(settle)
    smiles, paths, settle = smiles[keep], paths[keep], settle[keep]
    return smiles, paths * (smiles["forward"].to_numpy() / paths[:, 0])[:, None], settle


def at_delta(smiles: pd.DataFrame, target: float, call: bool, name: str = "iv",
             grid: np.ndarray = SMILE_GRID) -> tuple[np.ndarray, np.ndarray]:
    """The out-of-the-money option whose delta is ``target`` in absolute value, on each day's smile.

    Returns its distance from the forward ``d`` (in standard deviations at the
    at-the-money volatility) and its volatility; NaN on days when the smile
    does not reach that far.
    """
    atm, root = smiles["atm"].to_numpy(), np.sqrt(smiles["tau"].to_numpy())
    vol = smile_columns(smiles, name, grid).to_numpy()
    delta = np.abs(black_delta(grid[None, :] * (atm * root)[:, None], vol * root[:, None], call))
    side = (grid >= 0) if call else (grid <= 0)
    d, sigma = np.full(len(smiles), np.nan), np.full(len(smiles), np.nan)
    for i in range(len(smiles)):
        ok = side & np.isfinite(delta[i])
        if ok.sum() < 2 or not delta[i][ok].min() <= target <= delta[i][ok].max():
            continue
        order = np.argsort(delta[i][ok])
        d[i] = np.interp(target, delta[i][ok][order], grid[ok][order])
        sigma[i] = np.interp(d[i], grid[ok], vol[i][ok])
    return d, sigma


def variance_swap_rate(smiles: pd.DataFrame, name: str = "iv", reach: float = 2.0, grid: np.ndarray = SMILE_GRID) -> pd.Series:
    """The variance the whole smile charges, per day: the price of the strip of options that replicates variance.

    ``2 / T`` times the integral over log-moneyness of the out-of-the-money
    option price in units of the forward, weighted by ``exp(-k)`` (Carr and
    Wu, 2009). The smile is the one of :func:`inception_smiles`; beyond its
    last strike the volatility is held at its last value, which understates
    the wings. NaN on days when the smile does not reach ``reach`` standard
    deviations on both sides. Returned as a variance, annualised.
    """
    vol = smile_columns(smiles, name, grid).to_numpy()
    atm, tau = smiles["atm"].to_numpy(), smiles["tau"].to_numpy()
    fine = np.linspace(-8.0, 8.0, 801)
    out = np.full(len(smiles), np.nan)
    for i in range(len(smiles)):
        ok = np.isfinite(vol[i])
        if not ok.any() or grid[ok].min() > -reach or grid[ok].max() < reach:
            continue
        sigma = np.interp(fine, grid[ok], vol[i][ok])                   # flat beyond the last strike
        k = fine * atm[i] * np.sqrt(tau[i])
        price = black(k, sigma * np.sqrt(tau[i]), fine > 0)
        out[i] = 2.0 * np.trapezoid(price * np.exp(-k), k) / tau[i]
    return pd.Series(out, index=smiles.index)
