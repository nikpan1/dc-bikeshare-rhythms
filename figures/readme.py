"""Generate the English and Polish charts for the project summaries."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

FIGURES = Path(__file__).resolve().parent
NAVY = "#17395B"
TEAL = "#00796E"
ORANGE = "#BE4F24"


def weekly_heatmap(rentals, *, polish=False):
    means = rentals.groupby([rentals["dteday"].dt.dayofweek, "hr"])["cnt"].mean().unstack()
    assert means.shape == (7, 24) and means.notna().all().all()
    palette = LinearSegmentedColormap.from_list(
        "rentals", ["#EDF4F7", "#B6E4DC", "#5FC4B0", "#148B82", "#115A69", "#102F4A"]
    )
    fig, ax = plt.subplots(figsize=(12, 4.1))
    fig.subplots_adjust(left=0.07, right=0.985, top=0.81, bottom=0.13)
    grid = ax.pcolormesh(means, cmap=palette, vmin=0, vmax=550, edgecolors="white", linewidth=2)
    ax.invert_yaxis()
    ax.axhline(5, color="white", linewidth=5)
    days = ["Pn", "Wt", "Śr", "Cz", "Pt", "So", "Nd"] if polish else [
        "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"
    ]
    ax.set_yticks(np.arange(7) + 0.5, days)
    ax.set_xticks(np.arange(24) + 0.5, [f"{hour:02d}" for hour in range(24)])
    ax.tick_params(length=0, pad=8, labelsize=12, colors=NAVY)
    ax.spines[:].set_visible(False)

    for day, hour in means.idxmax(axis=1).items():
        ax.text(hour + 0.5, day + 0.5, f"{means.loc[day, hour]:.0f}", ha="center",
                va="center", color="white", weight="bold", fontsize=12)

    title = "Średnia liczba wypożyczeń na godzinę" if polish else "Average rentals by day and hour"
    fig.text(0.07, 0.9, title, fontsize=16, weight="bold", color=NAVY)
    scale = fig.colorbar(grid, cax=fig.add_axes([0.60, 0.92, 0.37, 0.03]),
                         orientation="horizontal", ticks=[0, 100, 200, 300, 400, 500, 550])
    scale.outline.set_visible(False)
    scale.ax.tick_params(length=0, colors=NAVY, labelsize=10)
    fig.savefig(FIGURES / ("tydzien.png" if polish else "weekly-heatmap.png"), dpi=180)
    plt.close(fig)


def morning_comparison(rentals, *, polish=False):
    groups = ["registered", "casual"]
    mornings = rentals.loc[rentals["hr"].between(7, 9)]
    totals = mornings.groupby(["workingday", "dteday"])[groups].sum(min_count=3).dropna()
    medians = totals.groupby(level="workingday").median().loc[[1, 0]]

    fig, axes = plt.subplots(1, 2, figsize=(12, 2.7), sharey=True)
    fig.subplots_adjust(left=0.12, right=0.96, top=0.75, bottom=0.18, wspace=0.16)
    days = ["Dni robocze", "Weekendy"] if polish else ["Workdays", "Weekends"]
    titles = ["Zarejestrowani", "Okazjonalni"] if polish else ["Registered", "Casual"]
    for ax, group, title, color, step in zip(axes, groups, titles, [TEAL, ORANGE], [250, 20]):
        bars = ax.barh(days, medians[group], color=color, height=0.53)
        labels = [f"{value:g}" for value in medians[group]]
        if polish:
            labels = [label.replace(".", ",") for label in labels]
        ax.bar_label(bars, labels=labels, padding=6, fontsize=14, color=NAVY, weight="bold")
        ax.set_title(title, loc="left", fontsize=16, color=color, weight="bold", pad=10)
        ax.set_xticks(np.arange(5) * step)
        ax.set_xlim(0, 4.6 * step)
        ax.set_axisbelow(True)
        ax.grid(axis="x", color="#DFE9ED")
        ax.tick_params(length=0, pad=8, labelsize=12, colors=NAVY)
        ax.spines[:].set_visible(False)
    axes[0].invert_yaxis()
    fig.savefig(FIGURES / ("mediany.png" if polish else "morning-rentals.png"), dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    data = pd.read_csv(FIGURES.parent / "data/hour.csv", parse_dates=["dteday"])
    non_holidays = data.loc[data["holiday"].eq(0)]
    for polish in (False, True):
        weekly_heatmap(non_holidays, polish=polish)
        morning_comparison(non_holidays, polish=polish)
