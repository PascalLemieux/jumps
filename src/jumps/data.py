"""Download market data from public archives. No API key or account is needed.

* 1-minute klines and aggregated trades come from Binance's public archive at
  https://data.binance.vision.
* The DVOL implied-volatility index comes from Deribit's public API.

Everything is cached locally as parquet under ``data/``, so a second call reads
from disk.

Example
-------
>>> from jumps.data import load_klines, iter_agg_trades
>>> df = load_klines("BTCUSDT", "2023-01", "2024-12")
>>> df["close"].head()
>>> for day, trades in iter_agg_trades("BTCUSDT", "2026-10-01", "2026-10-07"):
...     print(day, len(trades))
"""

from __future__ import annotations

import io
import json
import sys
import time
import urllib.error
import urllib.request
import zipfile
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

BASE_URL = "https://data.binance.vision/data/spot/monthly/klines"
DEFAULT_CACHE = Path(__file__).resolve().parents[2] / "data"

COLUMNS = [
    "open_time", "open", "high", "low", "close", "volume", "close_time",
    "quote_volume", "n_trades", "taker_buy_base", "taker_buy_quote", "ignore",
]
PRICE_COLUMNS = ["open", "high", "low", "close", "volume", "quote_volume"]


def _to_datetime(raw: pd.Series) -> pd.DatetimeIndex:
    """Convert Binance epoch stamps to UTC.

    Spot archives switched from milliseconds to microseconds in January 2025,
    so the unit is inferred from the magnitude of the stamp.
    """
    raw = raw.astype("int64")
    unit = "us" if raw.iloc[0] > 10**14 else "ms"
    return pd.DatetimeIndex(pd.to_datetime(raw, unit=unit, utc=True))


def _parse_month(payload: bytes) -> pd.DataFrame:
    with zipfile.ZipFile(io.BytesIO(payload)) as zf:
        with zf.open(zf.namelist()[0]) as fh:
            df = pd.read_csv(fh, header=None, names=COLUMNS, low_memory=False)
    # Some archives carry a header row; drop it if present.
    if not str(df.iloc[0, 0]).isdigit():
        df = df.iloc[1:]
    df.index = _to_datetime(df["open_time"])
    df.index.name = "time"
    df = df[PRICE_COLUMNS + ["n_trades"]].astype("float64")
    return df[~df.index.duplicated()].sort_index()


def download_month(
    symbol: str,
    month: str,
    interval: str = "1m",
    cache_dir: Path | str = DEFAULT_CACHE,
    timeout: int = 60,
) -> pd.DataFrame:
    """Return one calendar month of klines, e.g. ``download_month("BTCUSDT", "2024-01")``."""
    cache_dir = Path(cache_dir)
    cache_dir.mkdir(parents=True, exist_ok=True)
    cached = cache_dir / f"{symbol}-{interval}-{month}.parquet"
    if cached.exists():
        return pd.read_parquet(cached)

    url = f"{BASE_URL}/{symbol}/{interval}/{symbol}-{interval}-{month}.zip"
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=timeout) as resp:
                payload = resp.read()
            break
        except urllib.error.HTTPError as exc:
            raise FileNotFoundError(
                f"No archive at {url} (HTTP {exc.code}). Binance publishes a month "
                "only after it has ended; check the symbol and the date range."
            ) from exc
        except (TimeoutError, urllib.error.URLError, ConnectionError):       # a slow or dropped connection: try again
            if attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))

    df = _parse_month(payload)
    df.to_parquet(cached)
    return df


def load_klines(
    symbol: str = "BTCUSDT",
    start: str = "2023-01",
    end: str = "2024-12",
    interval: str = "1m",
    cache_dir: Path | str = DEFAULT_CACHE,
    verbose: bool = True,
    skip_listing_days: int = 7,
) -> pd.DataFrame:
    """Return klines for every month from ``start`` to ``end`` inclusive (``YYYY-MM``).

    Months before the symbol was listed are skipped, so ``start`` can be set
    earlier than the listing date. A missing month after the first available
    one is an error.

    When the range reaches back to the listing, the first ``skip_listing_days``
    full days of trading are dropped: the listing auction and the days around
    it are not a market. The listing is recognised by a first month that is
    missing or that does not begin on its first day.
    """
    months = pd.period_range(start, end, freq="M").strftime("%Y-%m")
    progress = verbose and sys.stdout.isatty()  # keep executed notebooks free of progress lines
    frames, skipped = [], 0
    for month in months:
        if progress:
            print(f"{symbol} {interval} {month}", end="\r")
        try:
            frames.append(download_month(symbol, month, interval, cache_dir))
        except FileNotFoundError:
            if frames:
                raise
            skipped += 1
    if not frames:
        raise FileNotFoundError(f"No {symbol} {interval} archive between {start} and {end}.")
    df = pd.concat(frames).sort_index()
    first = df.index[0]
    at_listing = skipped > 0 or first > first.floor("D").replace(day=1) + pd.Timedelta(hours=1)
    if at_listing and skip_listing_days:
        df = df[df.index >= first.ceil("D") + pd.Timedelta(days=skip_listing_days)]
    if verbose:
        note = f", the first {skip_listing_days} days after listing left out" if at_listing and skip_listing_days else ""
        print(f"{symbol} {interval}: {len(frames)} months loaded, from {df.index[0]:%Y-%m-%d}{note}")
    return df


def to_daily_grid(close: pd.Series, bars_per_day: int = 1440) -> pd.DataFrame:
    """Reshape a 1-minute close series into a (day x minute) table of log prices.

    The first column is the previous day's last close, so each row holds
    ``bars_per_day + 1`` prices and yields ``bars_per_day`` intraday returns.
    Gaps of up to five minutes (exchange maintenance) are forward filled;
    days with longer gaps are dropped.
    """
    close = close.sort_index()
    full = pd.date_range(
        close.index[0].floor("D"),
        close.index[-1].ceil("D") - pd.Timedelta(minutes=1),
        freq="1min",
    )
    logp = np.log(close.reindex(full).ffill(limit=5))
    grid = logp.to_numpy().reshape(-1, bars_per_day)
    days = full[::bars_per_day]
    prev_close = np.r_[np.nan, grid[:-1, -1]]
    table = pd.DataFrame(np.column_stack([prev_close, grid]), index=days)
    return table.dropna()


# --------------------------------------------------------------------------
# Aggregated trades (tick data)
# --------------------------------------------------------------------------

AGG_TRADES_URL = "https://data.binance.vision/data/spot/daily/aggTrades"
AGG_COLUMNS = [
    "agg_id", "price", "qty", "first_id", "last_id", "time", "is_buyer_maker", "is_best_match",
]


def _fetch(url: str, timeout: int) -> bytes:
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return resp.read()
    except urllib.error.HTTPError as exc:
        raise FileNotFoundError(f"No archive at {url} (HTTP {exc.code}).") from exc


def download_agg_trades_day(
    symbol: str,
    day: str,
    cache_dir: Path | str = DEFAULT_CACHE,
    timeout: int = 180,
) -> pd.DataFrame:
    """One UTC day of Binance aggregated trades, e.g. ``("BTCUSDT", "2026-10-14")``.

    An aggregated trade merges the fills of one taker order that execute at the
    same price. Returns columns ``time_us`` (microseconds since the epoch, UTC),
    ``price``, ``qty`` and ``buyer_maker`` (True when the taker sold), in
    exchange order.
    """
    cache_dir = Path(cache_dir) / "aggTrades" / symbol
    cache_dir.mkdir(parents=True, exist_ok=True)
    cached = cache_dir / f"{symbol}-aggTrades-{day}.parquet"
    if cached.exists():
        return pd.read_parquet(cached)

    payload = _fetch(f"{AGG_TRADES_URL}/{symbol}/{symbol}-aggTrades-{day}.zip", timeout)
    with zipfile.ZipFile(io.BytesIO(payload)) as zf:
        with zf.open(zf.namelist()[0]) as fh:
            raw = pd.read_csv(fh, header=None, names=AGG_COLUMNS, low_memory=False)
    if not str(raw.iloc[0, 0]).isdigit():  # header row in some archives
        raw = raw.iloc[1:]
    stamp = raw["time"].astype("int64").to_numpy()
    if stamp[0] < 10**14:  # milliseconds before 2025, microseconds after
        stamp = stamp * 1000
    df = pd.DataFrame({
        "time_us": stamp,
        "price": raw["price"].astype("float64").to_numpy(),
        "qty": raw["qty"].astype("float64").to_numpy(),
        "buyer_maker": raw["is_buyer_maker"].astype(str).str.lower().eq("true").to_numpy(),
    })
    df.to_parquet(cached, index=False)
    return df


def iter_agg_trades(
    symbol: str,
    start: str,
    end: str,
    cache_dir: Path | str = DEFAULT_CACHE,
    workers: int = 8,
) -> Iterator[tuple[pd.Timestamp, pd.DataFrame]]:
    """Yield ``(day, trades)`` for every UTC day from ``start`` to ``end`` inclusive.

    Missing days are downloaded in parallel first, then days are yielded in
    order, one at a time, so a month of BTC trades never sits in memory at once.
    """
    days = pd.date_range(start, end, freq="D")
    labels = [d.strftime("%Y-%m-%d") for d in days]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(lambda lab: download_agg_trades_day(symbol, lab, cache_dir) is None, labels))
    for day, lab in zip(days, labels):
        yield day.tz_localize("UTC"), download_agg_trades_day(symbol, lab, cache_dir)


# --------------------------------------------------------------------------
# Deribit DVOL (30-day implied volatility index)
# --------------------------------------------------------------------------

DVOL_URL = "https://www.deribit.com/api/v2/public/get_volatility_index_data"


def load_dvol(
    currency: str = "BTC",
    start: str = "2021-04-01",
    end: str | None = None,
    resolution_seconds: int = 3600,
    cache_dir: Path | str = DEFAULT_CACHE,
    timeout: int = 60,
) -> pd.DataFrame:
    """Deribit DVOL index candles (open, high, low, close), in annualised percent.

    DVOL is Deribit's 30-day implied volatility index, built from the option
    surface in the manner of the VIX. The public endpoint needs no key and
    returns 1,000 candles per call, so the history is paged backwards.
    """
    cache_dir = Path(cache_dir) / "dvol"
    cache_dir.mkdir(parents=True, exist_ok=True)
    end_ts = pd.Timestamp(end, tz="UTC") if end else pd.Timestamp.now(tz="UTC").floor("D")
    start_ts = pd.Timestamp(start, tz="UTC")
    cached = cache_dir / f"{currency}-DVOL-{resolution_seconds}-{start_ts:%Y%m%d}-{end_ts:%Y%m%d}.parquet"
    if cached.exists():
        return pd.read_parquet(cached)

    rows: list[list[float]] = []
    lo, hi = int(start_ts.timestamp() * 1000), int(end_ts.timestamp() * 1000)
    while hi > lo:
        url = (f"{DVOL_URL}?currency={currency}&start_timestamp={lo}&end_timestamp={hi}"
               f"&resolution={resolution_seconds}")
        result = json.loads(_fetch(url, timeout))["result"]
        if not result["data"]:
            break
        rows = result["data"] + rows
        if not result.get("continuation"):
            break
        hi = int(result["continuation"])
    df = pd.DataFrame(rows, columns=["time", "open", "high", "low", "close"])
    df.index = pd.DatetimeIndex(pd.to_datetime(df.pop("time"), unit="ms", utc=True), name="time")
    df = df[~df.index.duplicated()].sort_index()
    df.to_parquet(cached)
    return df


# --------------------------------------------------------------------------
# A universe of coins, by rule
# --------------------------------------------------------------------------

LISTING_URL = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"
PEGGED = ("WBTC", "WBETH", "BETH", "WETH", "PAXG", "XAUT")          # wrapped coins and tokens tied to gold
LEVERAGED = ("UP", "DOWN", "BULL", "BEAR")


def list_symbols(quote: str = "USDT", timeout: int = 60) -> list[str]:
    """Every spot pair the public archive holds monthly klines for, quoted in ``quote``."""
    import re

    names, marker = [], ""
    while True:
        url = f"{LISTING_URL}?delimiter=/&prefix=data/spot/monthly/klines/" + (f"&marker={marker}" if marker else "")
        page = _fetch(url, timeout).decode()
        names += re.findall(r"<Prefix>data/spot/monthly/klines/([A-Z0-9_]+)/</Prefix>", page)
        more = re.search(r"<NextMarker>(.*?)</NextMarker>", page)
        if "<IsTruncated>true</IsTruncated>" not in page or not more:
            break
        marker = more.group(1)
    return sorted(n for n in names if n.endswith(quote))


def _daily(symbol: str, month: str, cache_dir: Path) -> pd.DataFrame | None:
    try:
        return download_month(symbol, month, "1d", cache_dir)
    except FileNotFoundError:
        return None


def universe(end: str = "2026-10", months: int = 12, history_years: int = 3, top: int = 30, quote: str = "USDT",
             shortlist: int = 100, min_volatility: float = 0.25, cache_dir: Path | str = DEFAULT_CACHE,
             workers: int = 16) -> pd.DataFrame:
    """The most traded coins of the archive, by a rule that can be re-run.

    Pairs quoted in ``quote`` are ranked by their median daily volume, in quote
    currency, over the ``months`` months to ``end``. A pair needs a kline file
    ``history_years`` years before ``end``. Left out: leveraged tokens, wrapped
    coins and gold tokens by name, and anything whose daily returns have an
    annualised volatility under ``min_volatility``, which is how a stablecoin
    looks. To keep the number of downloads down, only the ``shortlist`` most
    traded pairs of the last month are examined in full.

    Returns one row per pair examined, most traded first, with ``volume`` (the
    median, in millions), ``volatility``, ``since`` (whether the history is
    long enough), ``excluded`` (the reason, or an empty string) and ``rank``
    among those kept; ``attrs["selected"]`` lists the ``top`` pairs.
    """
    cache = Path(cache_dir) / "klines-1d"
    cached = Path(cache_dir) / f"universe-{quote}-{end}-{months}-{history_years}-{top}-{shortlist}-{min_volatility:g}.parquet"
    if cached.exists():
        out = pd.read_parquet(cached)
        out.attrs["selected"] = list(out.index[out["rank"] <= top])
        return out
    symbols = list_symbols(quote)
    with ThreadPoolExecutor(workers) as pool:
        last = dict(zip(symbols, pool.map(lambda s: _daily(s, end, cache), symbols)))
    recent = pd.Series({s: d["quote_volume"].median() for s, d in last.items() if d is not None and len(d) > 20})
    candidates = list(recent.sort_values(ascending=False).index[:shortlist])
    period = [str(p) for p in pd.period_range(end=end, periods=months, freq="M")]
    early = str(pd.Period(end, freq="M") - 12 * history_years)
    rows = {}
    with ThreadPoolExecutor(workers) as pool:
        for symbol in candidates:
            frames = [d for d in pool.map(lambda m: _daily(symbol, m, cache), period) if d is not None]
            year = pd.concat(frames)
            base = symbol[: -len(quote)]
            reason = ""
            if any(base.endswith(tag) for tag in LEVERAGED) and len(base) > 4:
                reason = "leveraged token"
            elif base in PEGGED:
                reason = "wrapped or gold token"
            elif _daily(symbol, early, cache) is None:
                reason = f"no history in {early}"
            elif np.log(year["close"]).diff().std() * np.sqrt(365) < min_volatility:
                reason = "pegged: volatility too low"
            elif len(frames) < months:
                reason = "missing months"
            rows[symbol] = {"volume": year["quote_volume"].median() / 1e6,
                            "volatility": np.log(year["close"]).diff().std() * np.sqrt(365), "excluded": reason}
    out = pd.DataFrame(rows).T.sort_values("volume", ascending=False)
    out[["volume", "volatility"]] = out[["volume", "volatility"]].astype(float)
    kept = out["excluded"] == ""
    out["rank"] = np.where(kept, kept.cumsum(), np.nan)
    out.index.name = "symbol"
    out.to_parquet(cached)
    out.attrs["selected"] = list(out.index[out["rank"] <= top])
    return out


def load_many(symbols: list[str], start: str, end: str, interval: str = "5m", cache_dir: Path | str = DEFAULT_CACHE,
              workers: int = 8) -> pd.DataFrame:
    """Closing prices of several pairs on a common grid, one column per pair, from the monthly archive."""
    cache = Path(cache_dir) / f"klines-{interval}"
    months = [str(p) for p in pd.period_range(start, end, freq="M")]

    def one(symbol: str) -> pd.Series:
        frames = []
        for month in months:
            try:
                frames.append(download_month(symbol, month, interval, cache)["close"])
            except FileNotFoundError:
                continue
        return pd.concat(frames).rename(symbol)

    with ThreadPoolExecutor(workers) as pool:
        columns = list(pool.map(one, symbols))
    return pd.concat(columns, axis=1).sort_index()
