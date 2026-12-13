"""Shared figure style for the series, sized for LinkedIn (1680 x 1200 px)."""

from __future__ import annotations

from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

FIGURES = Path(__file__).resolve().parents[2] / "figures"

SURFACE = "#fcfcfb"
INK = "#0b0b0b"
INK_2 = "#52514e"
MUTED = "#898781"
GRID = "#e1e0d9"
AXIS = "#c3c2b7"
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"

# Every chart is this size in inches: 1680 x 1200 px at 200 dpi. Change the
# width here and the side margins below, which are in inches, stay as they are.
FIGSIZE = (8.4, 6.0)
TITLE_LEFT = 0.48


def date_label(ts, fmt: str = "%-d %B %Y") -> str:
    """Format a date with an unpadded day of the month, e.g. "5 August 2024", on any platform.

    ``%-d`` is a Linux and macOS extension to ``strftime`` that Windows rejects
    with "Invalid format string"; here it is replaced by the day before formatting.
    """
    return ts.strftime(fmt.replace("%-d", str(ts.day)))


def set_style() -> None:
    """Apply the series style to matplotlib."""
    mpl.rcParams.update({
        "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
        "figure.dpi": 100, "savefig.dpi": 200,
        "font.family": "DejaVu Sans", "font.size": 11,
        "text.color": INK, "axes.labelcolor": INK_2,
        "xtick.color": MUTED, "ytick.color": MUTED,
        "xtick.labelcolor": INK_2, "ytick.labelcolor": INK_2,
        "axes.edgecolor": AXIS, "axes.linewidth": 0.8,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "axes.grid.axis": "y",
        "grid.color": GRID, "grid.linewidth": 0.8,
        "lines.linewidth": 2.0, "lines.markersize": 7,
        "legend.frameon": False, "mathtext.fontset": "cm",
    })


def save(fig: plt.Figure, name: str) -> Path:
    """Save a figure to ``figures/<name>.png`` at 200 dpi."""
    FIGURES.mkdir(exist_ok=True)
    path = FIGURES / f"{name}.png"
    fig.savefig(path)
    return path


def _frame(fig: plt.Figure, left: float, right: float, **kwargs) -> None:
    """Place the plot area with side margins in inches, so they hold at any figure width."""
    width = fig.get_figwidth()
    fig.subplots_adjust(left=left / width, right=1 - right / width, **kwargs)


def titled(fig: plt.Figure, title: str, subtitle: str) -> None:
    """Left-aligned title and subtitle above the plot area."""
    x = TITLE_LEFT / fig.get_figwidth()
    fig.text(x, 0.955, title, fontsize=16, fontweight="bold", color=INK, va="top")
    fig.text(x, 0.905, subtitle, fontsize=11, color=INK_2, va="top")


def render_equation(latex: str, name: str, caption: str | None = None, fontsize: int = 26) -> Path:
    """Render one equation as an image, since LinkedIn does not display LaTeX."""
    fig = plt.figure(figsize=(6, 2.2))
    fig.text(0.5, 0.58 if caption else 0.5, f"${latex}$", fontsize=fontsize,
             ha="center", va="center", color=INK)
    if caption:
        fig.text(0.5, 0.14, caption, fontsize=11, ha="center", va="center", color=INK_2)
    path = save(fig, name)
    plt.close(fig)
    return path


def event_panel(events, window_minutes: int, context_minutes: int,
                title: str, subtitle: str, labels: list[str] | None = None) -> plt.Figure:
    """Small multiples of the largest ``window_minutes`` moves, one panel per event.

    ``events`` is the frame returned by :func:`jumps.estimators.largest_moves`.
    Each panel draws the 1-minute path (blue) and, over the shaded window, the
    straight segment a ``window_minutes`` bar would show (orange). Panels are
    headed by the date of the event, or by ``labels`` when the panels show the
    same day in several assets.
    """
    n = len(events)
    ncols = 2
    nrows = int(np.ceil(n / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=FIGSIZE)
    left, right, gap = 0.60, 0.18, 0.68          # inches
    plot_width = fig.get_figwidth() - left - right
    _frame(fig, left=left, right=right, top=0.76, bottom=0.08, hspace=0.75,
           wspace=gap * ncols / (plot_width - gap * (ncols - 1)))
    minutes = np.arange(-context_minutes, window_minutes + context_minutes + 1)
    for k, (ax, (start, ev)) in enumerate(zip(axes.ravel(), events.iterrows())):
        path = ev["path_pct"]
        ax.axvspan(0, window_minutes, color=GRID, alpha=0.6, lw=0, zorder=0)
        ax.plot(minutes[: len(path)], path, color=BLUE, lw=1.4, zorder=3)
        ax.plot([0, window_minutes], [path[context_minutes], path[context_minutes + window_minutes]],
                color=ORANGE, lw=1.4, ls=(0, (3, 2)), marker="o", markersize=5,
                markeredgecolor=SURFACE, markeredgewidth=1.0, zorder=4)
        move = 100 * ev["window_return"]
        head = f"{labels[k]}, from {start:%H:%M} UTC" if labels else f"{start:%d %b %Y}, {start:%H:%M} UTC"
        ax.set_title(f"{head}\n"
                     f"{move:+.1f}% in {window_minutes} min, biggest minute {100 * ev['largest_minute_share']:.0f}%",
                     loc="left", fontsize=8, color=INK, linespacing=1.35)
        ax.set_xticks([-context_minutes, 0, window_minutes, window_minutes + context_minutes])
        ax.tick_params(labelsize=7.5, length=2)
        ax.yaxis.set_major_formatter(mpl.ticker.PercentFormatter(decimals=0))
        ax.yaxis.set_major_locator(mpl.ticker.MaxNLocator(4))
        ax.grid(axis="y", lw=0.6)
    for ax in axes.ravel()[n:]:
        ax.axis("off")
    for ax in axes[-1]:
        ax.set_xlabel("Minutes from window start", fontsize=8, color=INK_2)
    titled(fig, title, subtitle)
    handles = [mpl.lines.Line2D([], [], color=BLUE, lw=1.4, label="1-minute path"),
               mpl.lines.Line2D([], [], color=ORANGE, lw=1.4, ls=(0, (3, 2)), marker="o", markersize=5,
                                markeredgecolor=SURFACE, label=f"the same move as one {window_minutes}-minute bar")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.45 / fig.get_figwidth(), 0.865), ncol=2,
               fontsize=8.5, frameon=False, handlelength=2.0, columnspacing=1.5)
    return fig


def sampling_curves(curves: dict, labels: list[str], title: str, subtitle: str,
                    top_label: str = "Share of variance attributed to jumps",
                    bottom_label: str = "Days flagged by the BNS test at 1%") -> plt.Figure:
    """Two stacked panels: jump share and days flagged, against sampling interval.

    ``curves`` maps a series name to ``{"x", "jump_share", "days_flagged", "color", "marker"}``
    with values in percent and ``x`` positions into ``labels``.
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=FIGSIZE, sharex=True)
    _frame(fig, left=0.72, right=0.96, top=0.77, bottom=0.09, hspace=0.32)
    for ax, key, ylab in ((ax1, "jump_share", top_label), (ax2, "days_flagged", bottom_label)):
        for name, c in curves.items():
            ax.plot(c["x"], c[key], color=c["color"], marker=c.get("marker", "o"),
                    markeredgecolor=SURFACE, markeredgewidth=1.5, label=name, zorder=3)
        ax.set_title(ylab, loc="left", fontsize=10.5, color=INK)
        ax.yaxis.set_major_formatter(mpl.ticker.PercentFormatter(decimals=0))
        ax.set_ylim(bottom=0)
        _end_labels(ax, {name: (list(c["x"])[-1], list(c[key])[-1]) for name, c in curves.items()})
    ax2.axhline(1, color=MUTED, lw=1.0, ls=(0, (4, 3)), zorder=1)
    ax2.text(len(labels) - 0.65, 1, "nominal 1%", fontsize=8.5, color=INK_2, va="bottom", ha="right")
    ax2.set_xticks(range(len(labels)), labels)
    ax2.set_xlim(-0.4, len(labels) - 0.6)
    ax2.set_xlabel("Sampling interval")
    ax1.legend(loc="upper left", bbox_to_anchor=(0.0, 1.36), ncol=len(curves), fontsize=9,
               handlelength=1.6, columnspacing=1.2, borderaxespad=0)
    titled(fig, title, subtitle)
    return fig


def worlds_plot(series: list[dict], labels: list[str], title: str, subtitle: str) -> plt.Figure:
    """Jump share against sampling interval for simulated worlds, with an empirical overlay.

    ``series`` items: ``{"name", "x", "y", "color", "marker", "ls", "dy"}``; ``y`` in percent.
    """
    fig, ax = plt.subplots(figsize=FIGSIZE)
    _frame(fig, left=0.72, right=1.32, top=0.76, bottom=0.10)
    for s in series:
        ax.plot(s["x"], s["y"], color=s["color"], marker=s.get("marker", "o"), ls=s.get("ls", "-"),
                markeredgecolor=SURFACE, markeredgewidth=1.5, label=s["name"], zorder=3)
        i = s.get("label_at", -1)
        ax.annotate(s["name"], (list(s["x"])[i], list(s["y"])[i]), xytext=(9, s.get("dy", 0)),
                    textcoords="offset points", fontsize=9.5, color=INK, va="center")
    ax.set_xticks(range(len(labels)), labels)
    ax.set_xlim(-0.4, len(labels) - 0.6)
    ax.set_ylim(-3, 103)
    ax.set_xlabel("Sampling interval")
    ax.set_ylabel("Estimated jump share of variance")
    ax.yaxis.set_major_formatter(mpl.ticker.PercentFormatter(decimals=0))
    ax.legend(loc="upper left", bbox_to_anchor=(0.0, 1.14), ncol=2, fontsize=9,
              handlelength=1.8, columnspacing=1.2, borderaxespad=0)
    titled(fig, title, subtitle)
    return fig


def _end_labels(ax, points: dict, min_gap_pt: float = 11.0) -> None:
    """Direct labels at the last point of each series, pushed apart if they collide."""
    names = sorted(points, key=lambda k: points[k][1])
    y_pix = [ax.transData.transform((points[k][0], points[k][1]))[1] for k in names]
    offsets = [0.0] * len(names)
    dpi_scale = ax.figure.dpi / 72.0
    for j in range(1, len(names)):
        gap = (y_pix[j] + offsets[j]) - (y_pix[j - 1] + offsets[j - 1])
        if gap < min_gap_pt * dpi_scale:
            offsets[j] += min_gap_pt * dpi_scale - gap
    for name, off in zip(names, offsets):
        x, y = points[name]
        ax.annotate(name, (x, y), xytext=(9, off / dpi_scale), textcoords="offset points",
                    fontsize=9.5, color=INK, va="center")


# --------------------------------------------------------------------------
# Post 2: intraday seasonality
# --------------------------------------------------------------------------

def before_after_bars(before, after, labels, title: str, subtitle: str,
                      before_name: str = "Before", after_name: str = "After",
                      xlabel: str = "", ylabel: str = "", tick_every: int = 3,
                      notes: list[dict] | None = None) -> plt.Figure:
    """Paired bars for two counts over the same categories, e.g. hours of the day.

    ``notes`` items: ``{"x", "y", "text"}`` place a short annotation in data units.
    """
    x = np.arange(len(labels))
    fig, ax = plt.subplots(figsize=FIGSIZE)
    _frame(fig, left=0.72, right=0.24, top=0.78, bottom=0.11)
    w = 0.40
    ax.bar(x - w / 2, before, width=w - 0.04, color="#d07c5e", label=before_name, zorder=3)
    ax.bar(x + w / 2, after, width=w - 0.04, color=BLUE, label=after_name, zorder=3)
    ax.set_xticks(x[::tick_every], [labels[i] for i in range(0, len(labels), tick_every)])
    ax.set_xlim(-0.7, len(labels) - 0.3)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.tick_params(axis="x", length=0)
    for n in notes or []:
        ax.annotate(n["text"], (n["x"], n["y"]), xytext=n.get("offset", (0, 6)),
                    textcoords="offset points", fontsize=9, color=INK_2,
                    ha=n.get("ha", "center"), va="bottom")
    ax.legend(loc="upper left", bbox_to_anchor=(0.0, 1.10), ncol=2, fontsize=9.5,
              handlelength=1.2, columnspacing=1.6, borderaxespad=0)
    titled(fig, title, subtitle)
    return fig


def week_panels(panels: list[dict], minutes: int, title: str, subtitle: str,
                xlabel: str = "Day of the week", notes: list[dict] | None = None) -> plt.Figure:
    """One stacked panel per period: a statistic for every slot of the week.

    ``panels`` items: ``{"name", "y", "color"}`` with one value per slot, Monday
    first. ``notes`` items: ``{"panel", "x", "y", "text", "offset", "ha"}``.
    """
    per_day = 1440 // minutes
    fig, axes = plt.subplots(len(panels), 1, figsize=FIGSIZE, sharex=True, sharey=True)
    _frame(fig, left=0.60, right=0.24, top=0.80, bottom=0.10, hspace=0.30)
    axes = np.atleast_1d(axes)
    top = max(float(np.nanmax(p["y"])) for p in panels)
    for ax, p in zip(axes, panels):
        for d in range(1, 7):
            ax.axvline(d * per_day, color=GRID, lw=0.8, zorder=1)
        ax.axhline(1.0, color=MUTED, lw=1.0, ls=(0, (4, 3)), zorder=2)
        ax.plot(np.arange(len(p["y"])), p["y"], color=p["color"], lw=0.9, zorder=3)
        ax.set_title(p["name"], loc="left", fontsize=10.5, color=INK)
        ax.set_ylim(0, top * 1.12)
        ax.set_xlim(0, 7 * per_day)
        ax.tick_params(axis="x", length=0)
        ax.grid(axis="y", lw=0.6)
    for n in notes or []:
        axes[n["panel"]].annotate(n["text"], (n["x"], n["y"]), xytext=n.get("offset", (0, 6)),
                                  textcoords="offset points", fontsize=8.5, color=INK_2,
                                  ha=n.get("ha", "center"), va="bottom")
    axes[-1].set_xticks((np.arange(7) + 0.5) * per_day, ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
    axes[-1].set_xlabel(xlabel)
    titled(fig, title, subtitle)
    return fig


def slot_panels(panels: list[dict], labels: list[str], title: str, subtitle: str,
                marks: list[dict] | None = None, tick_every: int = 12, xlabel: str = "") -> plt.Figure:
    """Stacked bar panels over the same intraday slots, sharing both axes.

    ``panels`` items: ``{"name", "y", "color"}``. ``marks`` items: ``{"slot", "text"}``
    label a slot in every panel.
    """
    n = len(panels)
    fig, axes = plt.subplots(n, 1, figsize=FIGSIZE, sharex=True, sharey=True)
    _frame(fig, left=0.66, right=0.24, top=0.80, bottom=0.11, hspace=0.30)
    x = np.arange(len(labels))
    top = max(float(np.max(p["y"])) for p in panels)
    for ax, p in zip(np.atleast_1d(axes), panels):
        ax.bar(x, p["y"], width=0.8, color=p["color"], zorder=3)
        ax.set_title(p["name"], loc="left", fontsize=10.5, color=INK)
        ax.set_ylim(0, top * 1.18)
        ax.tick_params(axis="x", length=0)
        for m in marks or []:
            ax.axvline(m["slot"], color=MUTED, lw=0.8, ls=(0, (2, 2)), zorder=1)
            ax.text(m["slot"], top * 1.16, m["text"], fontsize=8.5, color=INK_2, ha="center", va="top",
                    bbox=dict(facecolor=SURFACE, edgecolor="none", pad=1.5))
    last = np.atleast_1d(axes)[-1]
    last.set_xticks(x[::tick_every], [labels[i] for i in range(0, len(labels), tick_every)])
    last.set_xlim(-1, len(labels))
    last.set_xlabel(xlabel)
    titled(fig, title, subtitle)
    return fig


# --------------------------------------------------------------------------
# Post 3: microstructure noise
# --------------------------------------------------------------------------

def signature_plot(series: list[dict], labels: list[str], title: str, subtitle: str,
                   ylabel: str = "", xlabel: str = "Sampling interval",
                   yticks: list[float] | None = None, reference: float | None = 1.0,
                   reference_label: str | None = None,
                   log: bool = True, percent: bool = False, ymin: float | None = None,
                   legend: bool = False, left: float = 0.72) -> plt.Figure:
    """A statistic against sampling interval, one line per asset, labelled at the right end.

    ``series`` items: ``{"name", "y", "color", "marker", "lw"}`` with one value
    per label. Lines that end close together have their labels pushed apart.
    ``left`` is the left margin in inches, to widen when the tick labels are long.
    """
    fig, ax = plt.subplots(figsize=FIGSIZE)
    _frame(fig, left=left, right=0.84, top=0.80, bottom=0.12)
    x = np.arange(len(labels))
    if reference is not None:
        ax.axhline(reference, color=MUTED, lw=1.0, ls=(0, (4, 3)), zorder=1)
        if reference_label:
            ax.annotate(reference_label, (len(labels) - 1, reference), xytext=(0, 5), textcoords="offset points",
                        fontsize=8.5, color=INK_2, va="bottom", ha="right",
                        bbox=dict(facecolor=SURFACE, edgecolor="none", pad=1.5), zorder=4)
    for s in series:
        ax.plot(x, s["y"], color=s["color"], lw=s.get("lw", 1.8), ls=s.get("ls", "-"), marker=s.get("marker", "o"),
                markersize=s.get("ms", 5), markeredgecolor=SURFACE, markeredgewidth=1.0, zorder=3)
    if log:
        ax.set_yscale("log")
    if yticks:
        ax.set_yticks(yticks)
        ax.set_yticklabels([f"{v:g}" + ("%" if percent else "x") for v in yticks])
        ax.minorticks_off()
    elif percent:
        ax.yaxis.set_major_formatter(mpl.ticker.PercentFormatter(decimals=0))
    ax.set_xticks(x, labels)
    ax.tick_params(axis="x", labelsize=9)
    ax.set_xlim(-0.4, len(labels) - 0.6)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if ymin is not None:
        ax.set_ylim(bottom=ymin)
    if legend:
        _frame(fig, left=left, right=0.30, top=0.74)
        handles = [mpl.lines.Line2D([], [], color=s["color"], lw=s.get("lw", 1.8), ls=s.get("ls", "-"),
                                    marker=s.get("marker", "o"), markersize=5, markeredgecolor=SURFACE,
                                    label=s["name"]) for s in series]
        ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, 1.20), ncol=2, fontsize=9,
                  handlelength=2.4, columnspacing=1.6, borderaxespad=0, labelspacing=0.4)
    else:
        fig.canvas.draw()
        _end_labels(ax, {s["name"]: (x[-1], s["y"][-1]) for s in series})
    titled(fig, title, subtitle)
    return fig


def grouped_bars(groups: list[str], series: list[dict], title: str, subtitle: str,
                 ylabel: str = "", percent: bool = True) -> plt.Figure:
    """Bars for several measures (``series``: ``{"name", "y", "color"}``) over the same groups."""
    fig, ax = plt.subplots(figsize=FIGSIZE)
    _frame(fig, left=0.72, right=0.24, top=0.78, bottom=0.09)
    x = np.arange(len(groups))
    w = 0.8 / len(series)
    for j, s in enumerate(series):
        ax.bar(x - 0.4 + (j + 0.5) * w, s["y"], width=w - 0.04, color=s["color"], label=s["name"], zorder=3)
    ax.axhline(0, color=AXIS, lw=0.8, zorder=2)
    ax.set_xticks(x, groups)
    ax.tick_params(axis="x", length=0)
    ax.set_ylabel(ylabel)
    if percent:
        ax.yaxis.set_major_formatter(mpl.ticker.PercentFormatter(decimals=0))
    ax.legend(loc="upper left", bbox_to_anchor=(0.0, 1.10), ncol=len(series), fontsize=9,
              handlelength=1.2, columnspacing=1.4, borderaxespad=0)
    titled(fig, title, subtitle)
    return fig


# --------------------------------------------------------------------------
# Post 4: jump activity
# --------------------------------------------------------------------------

def tail_plot(series: list[dict], title: str, subtitle: str, xlabel: str, ylabel: str,
              guides: list[dict] | None = None, xticks: list[float] | None = None,
              yticks: list[float] | None = None, xticklabels: list[str] | None = None) -> plt.Figure:
    """Exceedance counts against threshold on log-log axes, with a legend above the plot.

    ``series`` items: ``{"name", "x", "y", "color", "lw", "ls", "marker"}``;
    series that share a name share one legend entry. ``guides`` items:
    ``{"slope", "x0", "y0", "x1", "text"}`` draw a dashed reference line of the
    given log-log slope through ``(x0, y0)`` up to ``x1``.
    """
    fig, ax = plt.subplots(figsize=FIGSIZE)
    _frame(fig, left=0.90, right=0.30, top=0.70, bottom=0.11)
    for g in guides or []:
        xs = np.array([g["x0"], g["x1"]])
        ax.plot(xs, g["y0"] * (xs / g["x0"]) ** g["slope"], color=MUTED, lw=1.0, ls=(0, (4, 3)), zorder=2)
    for s in series:
        ok = np.asarray(s["y"]) > 0
        ax.plot(np.asarray(s["x"])[ok], np.asarray(s["y"])[ok], color=s["color"], lw=s.get("lw", 1.8),
                ls=s.get("ls", "-"), marker=s.get("marker"), markersize=s.get("ms", 4.5),
                markeredgecolor=SURFACE, markeredgewidth=0.8, zorder=s.get("zorder", 3))
    ax.set_xscale("log")
    ax.set_yscale("log")
    if xticks:
        ax.set_xticks(xticks)
        ax.set_xticklabels(xticklabels or [f"{v:g}" for v in xticks])
    if yticks:
        ax.set_yticks(yticks)
        ax.set_yticklabels([f"{v:,.0f}" if v >= 1 else f"{v:g}" for v in yticks])
    ax.minorticks_off()
    ax.grid(axis="x", lw=0.6)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    handles, seen = [], set()
    for s in series:
        if s["name"] not in seen:
            seen.add(s["name"])
            handles.append(mpl.lines.Line2D([], [], color=s["color"], lw=s.get("lw", 1.8), ls=s.get("ls", "-"),
                                            marker=s.get("marker"), markersize=s.get("ms", 4.5),
                                            markeredgecolor=SURFACE, label=s["name"]))
    for g in guides or []:
        if g.get("text"):                                   # a guide without text shares the entry of another
            handles.append(mpl.lines.Line2D([], [], color=MUTED, lw=1.0, ls=(0, (4, 3)), label=g["text"]))
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, 1.17), ncol=1, fontsize=9,
              handlelength=2.0, borderaxespad=0, labelspacing=0.35)
    titled(fig, title, subtitle)
    return fig


# --------------------------------------------------------------------------
# Post 6: rough volatility
# --------------------------------------------------------------------------

def scaling_fan(lags: np.ndarray, moments: dict[float, np.ndarray], title: str, subtitle: str,
                xlabel: str = "Lag, days", ylabel: str = "", note: str | None = None) -> plt.Figure:
    """``m(q, lag) / m(q, 1)`` against the lag on log-log axes for several ``q``, with fitted lines.

    ``moments`` maps ``q`` to ``m(q, lag)``. Dividing by the value at lag 1
    makes every curve start at one, so they fan out with slopes ``q * H``.
    Larger ``q`` is drawn darker and labelled at the right end.
    """
    fig, ax = plt.subplots(figsize=FIGSIZE)
    _frame(fig, left=0.72, right=0.84, top=0.80, bottom=0.11)
    base, light = np.array(mpl.colors.to_rgb(BLUE)), np.array(mpl.colors.to_rgb(SURFACE))
    weights = np.linspace(0.35, 1.0, len(moments))
    lx = np.log(lags)
    ends = {}
    for (q, m), w in zip(moments.items(), weights):
        colour = tuple(w * base + (1 - w) * light)
        y = m / m[0]
        slope, intercept = np.polyfit(lx, np.log(y), 1)
        ax.plot(lags, np.exp(intercept + slope * lx), color=colour, lw=1.3, zorder=2)
        ax.plot(lags, y, ls="none", marker="o", markersize=4, color=colour,
                markeredgecolor=SURFACE, markeredgewidth=0.6, zorder=3)
        ends[f"q = {q:g}"] = (lags[-1], np.exp(intercept + slope * lx[-1]))
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xticks([1, 2, 5, 10, 20, 30])
    ax.set_xticklabels(["1", "2", "5", "10", "20", "30"])
    ax.set_yticks([1, 1.5, 2, 3, 4])
    ax.set_yticklabels(["1x", "1.5x", "2x", "3x", "4x"])
    ax.minorticks_off()
    ax.grid(axis="x", lw=0.6)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if note:
        ax.text(0.03, 0.97, note, transform=ax.transAxes, fontsize=10, color=INK, va="top", ha="left")
    fig.canvas.draw()
    _end_labels(ax, ends)
    titled(fig, title, subtitle)
    return fig


# --------------------------------------------------------------------------
# Posts 8 and 9: lines on a numeric axis
# --------------------------------------------------------------------------

def line_plot(series: list[dict], title: str, subtitle: str, xlabel: str, ylabel: str,
              bands: list[dict] | None = None, reference: float | None = None,
              xticks: list[float] | None = None, xticklabels: list[str] | None = None,
              yticks: list[float] | None = None, yformat: str = "{:g}", logx: bool = False, logy: bool = False,
              left: float = 0.90, vlines: list[dict] | None = None, ylim: tuple | None = None,
              xlim: tuple | None = None) -> plt.Figure:
    """Lines against a numeric axis, with the legend above the plot.

    ``series`` items: ``{"name", "x", "y", "color", "lw", "ls", "marker", "ms",
    "labels", "offset", "offsets"}``. ``labels``, one string per point, writes
    each beside its point: a path through named states. ``offset`` moves all
    the labels of a series, ``offsets`` each one, in points. ``bands`` items: ``{"x", "lo", "hi",
    "color"}`` shade an interval around a line. ``vlines`` items: ``{"x",
    "text"}`` mark a place on the horizontal axis.
    """
    fig, ax = plt.subplots(figsize=FIGSIZE)
    rows = len({s["name"] for s in series})
    _frame(fig, left=left, right=0.34, top=0.78 - 0.035 * max(rows - 2, 0), bottom=0.12)
    for b in bands or []:
        ax.fill_between(b["x"], b["lo"], b["hi"], color=b["color"], alpha=0.16, lw=0, zorder=1)
    if reference is not None:
        ax.axhline(reference, color=MUTED, lw=1.0, ls=(0, (4, 3)), zorder=1)
    for v in vlines or []:
        ax.axvline(v["x"], color=MUTED, lw=1.0, ls=(0, (2, 3)), zorder=1)
        ax.annotate(v["text"], (v["x"], 1.0), xycoords=("data", "axes fraction"), xytext=(4, -4),
                    textcoords="offset points", fontsize=8.5, color=INK_2, va="top", ha="left")
    for s in series:
        ax.plot(s["x"], s["y"], color=s["color"], lw=s.get("lw", 2.0), ls=s.get("ls", "-"), marker=s.get("marker"),
                markersize=s.get("ms", 6), markeredgecolor=SURFACE, markeredgewidth=1.0, zorder=s.get("zorder", 3))
        offsets = s.get("offsets") or [s.get("offset", (7, 6))] * len(s.get("labels", []))
        for x, y, label, offset in zip(s["x"], s["y"], s.get("labels", []), offsets):
            if not label:
                continue
            ax.annotate(label, (x, y), xytext=offset, textcoords="offset points", fontsize=9,
                        color=INK_2, va="center", ha="left", zorder=5,
                        bbox=dict(facecolor=SURFACE, edgecolor="none", pad=1.0, alpha=0.85))
    if logx:
        ax.set_xscale("log")
    if logy:
        ax.set_yscale("log")
    if xticks is not None:
        ax.set_xticks(xticks)
        ax.set_xticklabels(xticklabels or [f"{v:g}" for v in xticks])
        ax.minorticks_off()
    if yticks is not None:
        ax.set_yticks(yticks)
        ax.minorticks_off()
    ax.yaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda v, _: yformat.format(v)))
    if ylim:
        ax.set_ylim(*ylim)
    if xlim:
        ax.set_xlim(*xlim)
    ax.grid(axis="x", lw=0.6)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    handles, seen = [], set()
    for s in series:
        if s["name"] not in seen:
            seen.add(s["name"])
            handles.append(mpl.lines.Line2D([], [], color=s["color"], lw=s.get("lw", 2.0), ls=s.get("ls", "-"),
                                            marker=s.get("marker"), markersize=s.get("ms", 6),
                                            markeredgecolor=SURFACE, label=s["name"]))
    ax.legend(handles=handles, loc="lower left", bbox_to_anchor=(0.0, 1.03), ncol=1, fontsize=9,
              handlelength=2.2, borderaxespad=0, labelspacing=0.35)
    titled(fig, title, subtitle)
    return fig
